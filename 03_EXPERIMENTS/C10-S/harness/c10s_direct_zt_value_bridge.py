"""Evaluator-only direct-Z_T truth for the V_CONT admission-continuity Value dimension.

This module computes the finite q_X-weighted potential-outcome contrast from
paired direct-Z_T EventHistory records. It is not an observed-data estimator
and its exact q_X masses must never be passed to the Analyzer.
"""
from __future__ import annotations

from dataclasses import dataclass
import math

from c10s_synthetic_components import (
    ContractError, EventHistory, IntervalGrid, SyntheticWorldBundle,
    adjudicate_intervals, digest,
)


def _sha256(value: str) -> bool:
    return isinstance(value, str) and len(value) == 64 and all(
        char in "0123456789abcdef" for char in value
    )


@dataclass(frozen=True)
class DirectZTUnitVContTruth:
    interference_cluster_id: str
    service_unit_id: str
    q_x_mass: float
    common_r_fingerprint: str
    history_id_z_t0: str
    history_id_z_t1: str
    history_sha256_z_t0: str
    history_sha256_z_t1: str
    interval_truth_z_t0: tuple[int, ...]
    interval_truth_z_t1: tuple[int, ...]
    v_cont_z_t0: float
    v_cont_z_t1: float

    @property
    def contrast(self) -> float:
        return self.v_cont_z_t1 - self.v_cont_z_t0

    def validate(self) -> None:
        if not self.interference_cluster_id or not self.service_unit_id:
            raise ContractError("direct Z_T unit truth requires cluster and service-unit identity")
        if not math.isfinite(self.q_x_mass) or self.q_x_mass <= 0:
            raise ContractError("direct Z_T q_X mass must be finite and positive")
        if not _sha256(self.common_r_fingerprint):
            raise ContractError("direct Z_T unit truth requires an R_common SHA-256 fingerprint")
        if not all((self.history_id_z_t0, self.history_id_z_t1)):
            raise ContractError("direct Z_T unit truth requires both potential EventHistory identities")
        if not all((_sha256(self.history_sha256_z_t0), _sha256(self.history_sha256_z_t1))):
            raise ContractError("direct Z_T EventHistory content digests must be SHA-256")
        if len(self.interval_truth_z_t0) != len(self.interval_truth_z_t1) or not self.interval_truth_z_t0:
            raise ContractError("paired V_CONT truth must use the same nonempty interval grid")
        if any(value not in (0, 1) for value in (*self.interval_truth_z_t0, *self.interval_truth_z_t1)):
            raise ContractError("B1 interval truth must be binary after complete adjudication")
        for value in (self.v_cont_z_t0, self.v_cont_z_t1):
            if not math.isfinite(value) or not 0 <= value <= 1:
                raise ContractError("V_CONT potential truth must lie in [0,1]")
        if abs(self.v_cont_z_t0 - sum(self.interval_truth_z_t0) / len(self.interval_truth_z_t0)) > 1e-12:
            raise ContractError("Z_T=0 V_CONT differs from its interval truth")
        if abs(self.v_cont_z_t1 - sum(self.interval_truth_z_t1) / len(self.interval_truth_z_t1)) > 1e-12:
            raise ContractError("Z_T=1 V_CONT differs from its interval truth")


@dataclass(frozen=True)
class DirectZTClusterVContTruth:
    interference_cluster_id: str
    member_service_unit_ids: tuple[str, ...]
    q_c_mass: float
    y_z_t0: float
    y_z_t1: float
    theta_component: float

    def validate(self) -> None:
        if not self.interference_cluster_id or not self.member_service_unit_ids:
            raise ContractError("direct Z_T cluster truth requires cluster and member identities")
        if tuple(sorted(set(self.member_service_unit_ids))) != self.member_service_unit_ids:
            raise ContractError("cluster member service-unit IDs must be unique and canonically ordered")
        if not math.isfinite(self.q_c_mass) or self.q_c_mass <= 0:
            raise ContractError("q_c mass must be finite and positive")
        for value in (self.y_z_t0, self.y_z_t1):
            if not math.isfinite(value) or not 0 <= value <= 1:
                raise ContractError("cluster V_CONT mean must lie in [0,1]")
        if abs(self.theta_component - self.q_c_mass * (self.y_z_t1 - self.y_z_t0)) > 1e-12:
            raise ContractError("cluster theta component differs from q_c-weighted potential-outcome contrast")


@dataclass(frozen=True)
class DirectZTValueTruthBundle:
    design_id: str
    design_version: str
    world_id: str
    world_version: str
    dgp_version: str
    run_id: str
    grid_id: str
    grid_version: str
    adjudication_rules_version: str
    value_construct_id: str
    value_dimension_id: str
    outcome_id: str
    estimand_id: str
    visibility: str
    scope_limit: str
    q_x_total_mass: float
    q_x_fingerprint: str
    cluster_membership_fingerprint: str
    r_common_fingerprint_digest: str
    unit_contributions: tuple[DirectZTUnitVContTruth, ...]
    cluster_contributions: tuple[DirectZTClusterVContTruth, ...]
    event_history_manifest: tuple[tuple[str, str, int, str, str, str], ...]
    theta_t_truth: float
    result_sha256: str

    def _payload(self) -> tuple[object, ...]:
        return (
            self.design_id, self.design_version, self.world_id, self.world_version,
            self.dgp_version, self.run_id, self.grid_id, self.grid_version,
            self.adjudication_rules_version, self.value_construct_id,
            self.value_dimension_id, self.outcome_id, self.estimand_id,
            self.visibility, self.scope_limit, self.q_x_total_mass,
            self.q_x_fingerprint, self.cluster_membership_fingerprint,
            self.r_common_fingerprint_digest, self.unit_contributions,
            self.cluster_contributions, self.event_history_manifest, self.theta_t_truth,
        )

    def validate(self) -> None:
        if not all((
            self.design_id, self.design_version, self.world_id, self.world_version,
            self.dgp_version, self.run_id, self.grid_id, self.grid_version,
            self.adjudication_rules_version, self.value_construct_id,
            self.value_dimension_id, self.outcome_id, self.estimand_id, self.scope_limit,
        )):
            raise ContractError("direct Z_T Value truth bundle identity/scope is incomplete")
        if (self.value_construct_id, self.value_dimension_id, self.outcome_id, self.estimand_id) != (
            "TGCV_VALUE", "ADMISSION_CONTINUITY", "V_CONT", "THETA_T_QX_DIRECT_ZT_VCONT"
        ):
            raise ContractError("direct Z_T truth must retain the bounded TGCV Value/V_CONT construct mapping")
        if self.visibility != "EVALUATOR_ONLY":
            raise ContractError("exact q_X potential-outcome truth is evaluator-only")
        if not math.isfinite(self.q_x_total_mass) or abs(self.q_x_total_mass - 1.0) > 1e-9:
            raise ContractError("direct Z_T q_X target mass must sum to one")
        for fingerprint in (
            self.q_x_fingerprint, self.cluster_membership_fingerprint,
            self.r_common_fingerprint_digest, self.result_sha256,
        ):
            if not _sha256(fingerprint):
                raise ContractError("direct Z_T Value truth fingerprints must be lowercase SHA-256 digests")
        if not self.unit_contributions or not self.cluster_contributions:
            raise ContractError("direct Z_T Value truth requires unit and cluster potential-outcome contributions")
        unit_ids = [row.service_unit_id for row in self.unit_contributions]
        if len(unit_ids) != len(set(unit_ids)):
            raise ContractError("direct Z_T Value truth has duplicate service-unit contributions")
        for row in self.unit_contributions:
            row.validate()
        if abs(sum(row.q_x_mass for row in self.unit_contributions) - self.q_x_total_mass) > 1e-9:
            raise ContractError("unit q_X masses do not reconcile to target population mass")
        by_cluster: dict[str, list[DirectZTUnitVContTruth]] = {}
        for row in self.unit_contributions:
            by_cluster.setdefault(row.interference_cluster_id, []).append(row)
        if set(by_cluster) != {row.interference_cluster_id for row in self.cluster_contributions}:
            raise ContractError("cluster truth support differs from unit-level q_X support")
        expected_clusters = []
        for cluster_id, rows in sorted(by_cluster.items()):
            q_c = sum(row.q_x_mass for row in rows)
            y0 = sum(row.q_x_mass * row.v_cont_z_t0 for row in rows) / q_c
            y1 = sum(row.q_x_mass * row.v_cont_z_t1 for row in rows) / q_c
            expected_clusters.append(DirectZTClusterVContTruth(
                cluster_id, tuple(sorted(row.service_unit_id for row in rows)),
                q_c, y0, y1, q_c * (y1 - y0),
            ))
        if tuple(expected_clusters) != self.cluster_contributions:
            raise ContractError("cluster V_CONT potential outcomes do not reconcile to q_X-weighted unit outcomes")
        for row in self.cluster_contributions:
            row.validate()
        theta = sum(row.theta_component for row in self.cluster_contributions)
        if abs(theta - self.theta_t_truth) > 1e-12:
            raise ContractError("theta_T truth does not equal the q_X-weighted cluster contrast")
        expected_manifest = {
            (row.interference_cluster_id, row.service_unit_id, 0,
             row.history_id_z_t0, row.history_sha256_z_t0, row.common_r_fingerprint)
            for row in self.unit_contributions
        } | {
            (row.interference_cluster_id, row.service_unit_id, 1,
             row.history_id_z_t1, row.history_sha256_z_t1, row.common_r_fingerprint)
            for row in self.unit_contributions
        }
        if set(self.event_history_manifest) != expected_manifest or len(self.event_history_manifest) != len(expected_manifest):
            raise ContractError("direct Z_T EventHistory manifest differs from paired unit potential support")
        if digest(self._payload()) != self.result_sha256:
            raise ContractError("direct Z_T Value truth result digest mismatch")


def compute_direct_zt_vcont_truth(
    *,
    design_id: str,
    design_version: str,
    world: SyntheticWorldBundle,
    histories_by_cluster_unit_z_t: dict[tuple[str, str, int], EventHistory],
    interference_cluster_id_by_unit: dict[str, str],
    common_r_fingerprint_by_cluster_unit: dict[tuple[str, str], str],
    grid: IntervalGrid,
) -> DirectZTValueTruthBundle:
    """Compute evaluator-only theta_T(q_X) over complete q_X support, without Need_preZ filtering."""
    world.validate()
    grid.validate()
    if not design_id or not design_version:
        raise ContractError("direct Z_T truth computation requires frozen design identity")
    unit_history_ref = {
        unit.unit_id: unit.d2_baseline.baseline_history_ref for unit in world.units
    }
    unit_ids = set(unit_history_ref)
    if set(interference_cluster_id_by_unit) != unit_ids:
        raise ContractError("direct Z_T cluster membership must cover the exact service-unit universe")
    q_x_by_history = {row.history_ref: row.mass for row in world.q_x}
    if len(q_x_by_history) != len(world.q_x) or set(q_x_by_history) != set(unit_history_ref.values()):
        raise ContractError("direct Z_T q_X support must map one-to-one to the complete service-unit universe")
    q_x_total = sum(q_x_by_history.values())
    if abs(q_x_total - 1.0) > 1e-9:
        raise ContractError("direct Z_T q_X target population mass must sum to one")

    cluster_unit_pairs = {
        (interference_cluster_id_by_unit[unit_id], unit_id) for unit_id in unit_ids
    }
    if any(not cluster_id for cluster_id, _ in cluster_unit_pairs):
        raise ContractError("direct Z_T interference-cluster IDs must be nonempty")
    if set(common_r_fingerprint_by_cluster_unit) != cluster_unit_pairs:
        raise ContractError("direct Z_T R_common fingerprints must cover every cluster/service-unit pair")
    for cluster_id in {row[0] for row in cluster_unit_pairs}:
        fingerprints = {
            common_r_fingerprint_by_cluster_unit[(cluster_id, unit_id)]
            for c_id, unit_id in cluster_unit_pairs if c_id == cluster_id
        }
        if len(fingerprints) != 1 or any(not _sha256(value) for value in fingerprints):
            raise ContractError("members sharing a deployment opportunity must share one valid R_common stream identity")

    expected = {
        (interference_cluster_id_by_unit[unit_id], unit_id, z_t)
        for unit_id in unit_ids for z_t in (0, 1)
    }
    if set(histories_by_cluster_unit_z_t) != expected:
        raise ContractError("direct Z_T truth requires exact cluster × service-unit × potential-arm EventHistory support")

    unit_rows = []
    event_manifest = []
    run_ids = set()
    adjudication_versions = set()
    for unit_id in sorted(unit_ids):
        cluster_id = interference_cluster_id_by_unit[unit_id]
        common_r = common_r_fingerprint_by_cluster_unit[(cluster_id, unit_id)]
        vcont_by_arm, intervals_by_arm, histories_by_arm = {}, {}, {}
        for z_t in (0, 1):
            history = histories_by_cluster_unit_z_t[(cluster_id, unit_id, z_t)]
            history.validate(require_complete=True)
            expected_potential_id = f"{design_id}:{design_version}:{cluster_id}:{unit_id}:Z_T{z_t}:R:{common_r}"
            if (
                history.world_id, history.world_version, history.dgp_version,
                history.unit_id, history.potential_id,
            ) != (
                world.world_id, world.world_version, world.dgp_version,
                unit_id, expected_potential_id,
            ):
                raise ContractError("direct Z_T EventHistory world/unit/potential identity mismatch")
            if history.support_start != grid.boundaries[0] or history.support_end != grid.boundaries[-1]:
                raise ContractError("direct Z_T EventHistory must cover the exact V_CONT interval grid")
            if history.history_id != f"{history.run_id}:{expected_potential_id}":
                raise ContractError("direct Z_T EventHistory ID does not bind run and potential identity")
            run_ids.add(history.run_id)
            adjudication_versions.add(history.adjudication_rules_version)
            adjudication = adjudicate_intervals(history, grid)
            vcont_by_arm[z_t] = adjudication.v_cont_truth
            intervals_by_arm[z_t] = adjudication.interval_truth
            histories_by_arm[z_t] = history
            event_manifest.append((
                cluster_id, unit_id, z_t, history.history_id,
                history.content_sha256, common_r,
            ))
        unit_rows.append(DirectZTUnitVContTruth(
            cluster_id, unit_id, q_x_by_history[unit_history_ref[unit_id]], common_r,
            histories_by_arm[0].history_id, histories_by_arm[1].history_id,
            histories_by_arm[0].content_sha256, histories_by_arm[1].content_sha256,
            intervals_by_arm[0], intervals_by_arm[1],
            vcont_by_arm[0], vcont_by_arm[1],
        ))
    if len(run_ids) != 1 or len(adjudication_versions) != 1:
        raise ContractError("paired direct Z_T histories must share one run and B1 adjudication-rule version")

    cluster_rows = []
    by_cluster: dict[str, list[DirectZTUnitVContTruth]] = {}
    for row in unit_rows:
        by_cluster.setdefault(row.interference_cluster_id, []).append(row)
    for cluster_id, rows in sorted(by_cluster.items()):
        q_c = sum(row.q_x_mass for row in rows)
        y0 = sum(row.q_x_mass * row.v_cont_z_t0 for row in rows) / q_c
        y1 = sum(row.q_x_mass * row.v_cont_z_t1 for row in rows) / q_c
        cluster_rows.append(DirectZTClusterVContTruth(
            cluster_id, tuple(sorted(row.service_unit_id for row in rows)),
            q_c, y0, y1, q_c * (y1 - y0),
        ))
    theta = sum(row.theta_component for row in cluster_rows)
    qx_fingerprint = digest(tuple(sorted(world.q_x, key=lambda row: row.history_ref)))
    cluster_fingerprint = digest(tuple(sorted(interference_cluster_id_by_unit.items())))
    r_common_digest = digest(tuple(sorted(common_r_fingerprint_by_cluster_unit.items())))
    manifest = tuple(sorted(event_manifest))
    provisional = DirectZTValueTruthBundle(
        design_id, design_version, world.world_id, world.world_version,
        world.dgp_version, next(iter(run_ids)), grid.grid_id, grid.grid_version,
        next(iter(adjudication_versions)), "TGCV_VALUE", "ADMISSION_CONTINUITY",
        "V_CONT", "THETA_T_QX_DIRECT_ZT_VCONT", "EVALUATOR_ONLY",
        "V_CONT is the admission-continuity operationalization only; it is not total or general TGCV Value.",
        q_x_total, qx_fingerprint, cluster_fingerprint, r_common_digest,
        tuple(unit_rows), tuple(cluster_rows), manifest, theta, "",
    )
    result = DirectZTValueTruthBundle(
        **{**provisional.__dict__, "result_sha256": digest(provisional._payload())}
    )
    result.validate()
    return result
