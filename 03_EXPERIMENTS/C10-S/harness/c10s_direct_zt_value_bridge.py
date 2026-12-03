"""Evaluator-only direct-Z_T truth for the V_CONT admission-continuity Value dimension.

This module computes the finite q_X-weighted potential-outcome contrast from
paired direct-Z_T EventHistory records. It is not an observed-data estimator
and its exact q_X masses must never be passed to the Analyzer.
"""
from __future__ import annotations

from dataclasses import dataclass, replace
import math

from c10s_synthetic_components import (
    ContractError, D2PotentialStage, EventHistory, IntervalGrid,
    SyntheticWorldBundle, adjudicate_intervals, digest,
)
from c10s_direct_zt_pipeline import (
    DirectZTDesignContract, DirectZTReachPotential, DirectZTStructuralPotential,
)
from c10s_functional_history import (
    DirectZTDeploymentRealizationPotential, DirectZTTrajectoryPotential,
    FunctionalHistoryRule, validate_direct_zt_deployment_pair,
    _direct_zt_enabled_state_at_controller_time,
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
    cluster_roster_sha256: str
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
            self.cluster_roster_sha256, self.r_common_fingerprint_digest, self.unit_contributions,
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
            self.cluster_roster_sha256, self.r_common_fingerprint_digest, self.result_sha256,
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


def _group_cluster_unit_members(cluster_unit_pairs):
    """Index service units by interference cluster in one deterministic pass."""
    members_by_cluster = {}
    for cluster_id, unit_id in cluster_unit_pairs:
        members_by_cluster.setdefault(cluster_id, []).append(unit_id)
    for members in members_by_cluster.values():
        members.sort()
    return members_by_cluster


def compute_direct_zt_vcont_truth(
    *,
    design_id: str,
    design_version: str,
    world: SyntheticWorldBundle,
    histories_by_cluster_unit_z_t: dict[tuple[str, str, int], EventHistory],
    cluster_roster: DirectZTClusterRosterManifest,
    common_r_fingerprint_by_cluster_unit: dict[tuple[str, str], str],
    grid: IntervalGrid,
) -> DirectZTValueTruthBundle:
    """Compute evaluator-only theta_T(q_X) over complete q_X support, without Need_preZ filtering."""
    world.validate()
    grid.validate()
    if not design_id or not design_version:
        raise ContractError("direct Z_T truth computation requires frozen design identity")
    cluster_roster.validate()
    if (cluster_roster.design_id, cluster_roster.design_version) != (design_id, design_version):
        raise ContractError("direct Z_T truth design differs from the evidence-backed cluster roster")
    if (cluster_roster.world_id, cluster_roster.world_version) != (world.world_id, world.world_version):
        raise ContractError("direct Z_T truth world differs from the evidence-backed cluster roster")
    unit_history_ref = {
        unit.unit_id: unit.d2_baseline.baseline_history_ref for unit in world.units
    }
    unit_ids = set(unit_history_ref)
    if set(cluster_roster.service_unit_ids) != unit_ids:
        raise ContractError("direct Z_T cluster roster must cover the exact service-unit universe")
    interference_cluster_id_by_unit = {
        unit_id: cluster_id
        for cluster_id, members in cluster_roster.cluster_members_by_id.items()
        for unit_id in members
    }
    cluster_record_by_id = {
        row.interference_cluster_id: row for row in cluster_roster.clusters
    }
    cluster_roster_sha256 = cluster_roster.cluster_roster_sha256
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
    # Index once instead of rescanning every unit/cluster pair for each cluster.
    members_by_cluster = _group_cluster_unit_members(cluster_unit_pairs)
    for cluster_id, members in members_by_cluster.items():
        fingerprints = {
            common_r_fingerprint_by_cluster_unit[(cluster_id, unit_id)]
            for unit_id in members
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
            cluster_record = cluster_record_by_id[cluster_id]
            expected_potential_id = (
                f"{design_id}:{design_version}:{cluster_id}:{unit_id}:Z_T{z_t}:R:{common_r}:"
                f"MEMBERS:{cluster_record.membership_digest}:ROSTER:{cluster_roster_sha256}"
            )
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
    cluster_fingerprint = digest((
        cluster_roster_sha256,
        tuple(sorted(
            (unit_id, cluster_id, cluster_record_by_id[cluster_id].membership_digest)
            for unit_id, cluster_id in interference_cluster_id_by_unit.items()
        )),
    ))
    r_common_digest = digest(tuple(sorted(common_r_fingerprint_by_cluster_unit.items())))
    manifest = tuple(sorted(event_manifest))
    provisional = DirectZTValueTruthBundle(
        design_id, design_version, world.world_id, world.world_version,
        world.dgp_version, next(iter(run_ids)), grid.grid_id, grid.grid_version,
        next(iter(adjudication_versions)), "TGCV_VALUE", "ADMISSION_CONTINUITY",
        "V_CONT", "THETA_T_QX_DIRECT_ZT_VCONT", "EVALUATOR_ONLY",
        "V_CONT is the admission-continuity operationalization only; it is not total or general TGCV Value.",
        q_x_total, qx_fingerprint, cluster_fingerprint, cluster_roster_sha256,
        r_common_digest, tuple(unit_rows), tuple(cluster_rows), manifest, theta, "",
    )
    result = DirectZTValueTruthBundle(
        **{**provisional.__dict__, "result_sha256": digest(provisional._payload())}
    )
    result.validate()
    return result


@dataclass(frozen=True)
class DirectZTAttributionBridgeResult:
    design_id: str
    design_version: str
    cluster_roster_sha256: str
    estimand_id: str
    theta_t_truth: float
    tolerance: float
    classification: str
    first_stage_valid: bool
    no_direct_assignment_path: bool
    deployment_attempt_invariant: bool
    common_d2_background_invariant: bool
    event_history_controller_linkage_valid: bool
    alternative_direct_path_rule_ids: tuple[str, ...]
    reach_changed_unit_count: int
    trajectory_status_changed_unit_count: int
    installation_success_unit_count: int
    controller_operational_unit_count: int
    mediator_decomposition_status: str
    observed_estimator_status: str
    value_construct_id: str
    value_dimension_id: str
    outcome_id: str
    scope_limit: str
    result_sha256: str

    @property
    def causal_attribution_supported(self) -> bool:
        return (
            self.classification == "POSITIVE_CAUSAL_CONTRIBUTION_TO_ADMISSION_CONTINUITY"
            and self.first_stage_valid and self.no_direct_assignment_path
            and self.deployment_attempt_invariant and self.common_d2_background_invariant
            and self.event_history_controller_linkage_valid
        )

    def _payload(self) -> tuple[object, ...]:
        return (
            self.design_id, self.design_version, self.cluster_roster_sha256,
            self.estimand_id, self.theta_t_truth,
            self.tolerance, self.classification, self.first_stage_valid,
            self.no_direct_assignment_path, self.deployment_attempt_invariant,
            self.common_d2_background_invariant, self.event_history_controller_linkage_valid,
            self.alternative_direct_path_rule_ids, self.reach_changed_unit_count,
            self.trajectory_status_changed_unit_count, self.installation_success_unit_count,
            self.controller_operational_unit_count, self.mediator_decomposition_status,
            self.observed_estimator_status, self.value_construct_id,
            self.value_dimension_id, self.outcome_id, self.scope_limit,
        )

    def validate(self) -> None:
        if not all((self.design_id, self.design_version, self.estimand_id, self.scope_limit)):
            raise ContractError("direct Z_T attribution bridge identity/scope is incomplete")
        if not _sha256(self.cluster_roster_sha256):
            raise ContractError("direct Z_T attribution bridge must bind the evidence-backed cluster roster")
        if self.estimand_id != "THETA_T_QX_DIRECT_ZT_VCONT":
            raise ContractError("direct Z_T attribution bridge cannot relabel theta_A or package effects")
        if not math.isfinite(self.theta_t_truth) or not math.isfinite(self.tolerance) or self.tolerance < 0:
            raise ContractError("direct Z_T attribution bridge requires finite truth and nonnegative tolerance")
        if (self.value_construct_id, self.value_dimension_id, self.outcome_id) != (
            "TGCV_VALUE", "ADMISSION_CONTINUITY", "V_CONT"
        ):
            raise ContractError("attribution result must preserve the bounded Value/V_CONT construct mapping")
        if self.mediator_decomposition_status != "DIAGNOSTIC_ONLY_NOT_ESTIMATED":
            raise ContractError("Reach/trajectory diagnostics must not be presented as a mediation estimate")
        if self.observed_estimator_status != "NOT_EVALUATED":
            raise ContractError("oracle truth adjudication cannot claim Analyzer point recovery")
        if self.classification == "POSITIVE_CAUSAL_CONTRIBUTION_TO_ADMISSION_CONTINUITY":
            if not self.causal_attribution_supported or self.theta_t_truth <= self.tolerance:
                raise ContractError("positive attribution requires all identification gates and positive theta_T truth")
        elif self.classification == "ADVERSE_CAUSAL_EFFECT_ON_ADMISSION_CONTINUITY":
            if not all((self.first_stage_valid, self.no_direct_assignment_path,
                        self.deployment_attempt_invariant, self.common_d2_background_invariant,
                        self.event_history_controller_linkage_valid)) or self.theta_t_truth >= -self.tolerance:
                raise ContractError("adverse causal classification requires all gates and negative theta_T truth")
        elif self.classification == "ZERO_OR_NEGLIGIBLE_EFFECT":
            if not all((self.first_stage_valid, self.no_direct_assignment_path,
                        self.deployment_attempt_invariant, self.common_d2_background_invariant,
                        self.event_history_controller_linkage_valid)) or abs(self.theta_t_truth) > self.tolerance:
                raise ContractError("null classification requires all gates and negligible theta_T truth")
        elif self.classification == "NOT_IDENTIFIED":
            if all((self.first_stage_valid, self.no_direct_assignment_path,
                    self.deployment_attempt_invariant, self.common_d2_background_invariant,
                    self.event_history_controller_linkage_valid)):
                raise ContractError("NOT_IDENTIFIED requires at least one failed causal-attribution gate")
        else:
            raise ContractError("unsupported direct Z_T attribution classification")
        if digest(self._payload()) != self.result_sha256:
            raise ContractError("direct Z_T attribution bridge digest mismatch")


def _baseline_pair_signature(snapshot) -> str:
    return digest(replace(snapshot, snapshot_id="DIRECT-ZT-PAIRED-BASELINE", potential_z=0))


def _d2_transition_signature(history: EventHistory, d2_provenance_refs: set[str]) -> tuple[tuple[object, ...], ...]:
    return tuple(
        (row.event_time, row.state_after, row.causal_family, row.provenance_ref, row.suborder)
        for row in history.transitions if row.provenance_ref in d2_provenance_refs
    )


def evaluate_direct_zt_value_attribution(
    *,
    design: DirectZTDesignContract,
    truth_bundle: DirectZTValueTruthBundle,
    world: SyntheticWorldBundle,
    histories_by_cluster_unit_z_t: dict[tuple[str, str, int], EventHistory],
    cluster_roster: DirectZTClusterRosterManifest,
    common_r_fingerprint_by_cluster_unit: dict[tuple[str, str], str],
    grid: IntervalGrid,
    structural_potentials_by_cluster_unit_z_t: dict[tuple[str, str, int], DirectZTStructuralPotential],
    reach_potentials_by_cluster_unit_z_t_target: dict[
        tuple[str, str, int, str], DirectZTReachPotential
    ],
    trajectories_by_cluster_unit_z_t_target: dict[
        tuple[str, str, int, str], DirectZTTrajectoryPotential
    ],
    deployment_outcomes_by_cluster_unit_z_t: dict[
        tuple[str, str, int], DirectZTDeploymentRealizationPotential
    ],
    common_d2_stage_by_unit: dict[str, D2PotentialStage],
    functional_rules: tuple[FunctionalHistoryRule, ...],
    tolerance: float = 1e-12,
) -> DirectZTAttributionBridgeResult:
    """Adjudicate oracle causal attribution from direct structural intervention to V_CONT.

    The intervention is the randomized claim-only K7 entitlement that changes
    T_acc. Reach and trajectory are retained as mechanism diagnostics; this
    function does not estimate a mediated effect or claim total TGCV Value.
    """
    design.validate()
    cluster_roster.validate()
    if (design.design_id, design.design_version) != (
        cluster_roster.design_id, cluster_roster.design_version
    ):
        raise ContractError("direct Z_T attribution design differs from evidence-backed cluster roster")
    if (cluster_roster.world_id, cluster_roster.world_version) != (world.world_id, world.world_version):
        raise ContractError("direct Z_T attribution world differs from evidence-backed cluster roster")
    interference_cluster_id_by_unit = {
        unit_id: cluster_id
        for cluster_id, members in cluster_roster.cluster_members_by_id.items()
        for unit_id in members
    }
    cluster_record_by_id = {
        row.interference_cluster_id: row for row in cluster_roster.clusters
    }
    cluster_roster_sha256 = cluster_roster.cluster_roster_sha256
    truth_bundle.validate()
    if (truth_bundle.design_id, truth_bundle.design_version) != (
        design.design_id, design.design_version
    ):
        raise ContractError("direct Z_T Value truth belongs to a different design")
    if truth_bundle.cluster_roster_sha256 != cluster_roster_sha256:
        raise ContractError("direct Z_T Value truth belongs to a different cluster roster")
    recomputed_truth = compute_direct_zt_vcont_truth(
        design_id=design.design_id, design_version=design.design_version,
        world=world, histories_by_cluster_unit_z_t=histories_by_cluster_unit_z_t,
        cluster_roster=cluster_roster,
        common_r_fingerprint_by_cluster_unit=common_r_fingerprint_by_cluster_unit,
        grid=grid,
    )
    if recomputed_truth.result_sha256 != truth_bundle.result_sha256:
        raise ContractError("supplied direct Z_T truth bundle does not match the supplied EventHistory support")

    unit_ids = {unit.unit_id for unit in world.units}
    expected = {
        (interference_cluster_id_by_unit[unit_id], unit_id, z_t)
        for unit_id in unit_ids for z_t in (0, 1)
    }
    if set(structural_potentials_by_cluster_unit_z_t) != expected:
        raise ContractError("direct Z_T structural potentials must cover exact cluster/unit/arm support")
    if set(deployment_outcomes_by_cluster_unit_z_t) != expected:
        raise ContractError("direct Z_T deployment potentials must cover exact cluster/unit/arm support")
    if set(common_d2_stage_by_unit) != unit_ids:
        raise ContractError("direct Z_T attribution requires one common D2 background stage per service unit")
    for unit_id, stage in common_d2_stage_by_unit.items():
        if stage.unit_id != unit_id:
            raise ContractError("common D2 stage identity differs from service-unit identity")

    alternative_rule_ids = tuple(sorted(
        rule.rule_id for rule in functional_rules if rule.source not in ("D2", "DEPLOYMENT")
    ))
    for rule in functional_rules:
        rule.validate()
    no_direct_path = not alternative_rule_ids

    expected_trajectory_keys = set()
    for cluster_id, unit_id in {(c, u) for c, u, _ in expected}:
        control = deployment_outcomes_by_cluster_unit_z_t[(cluster_id, unit_id, 0)]
        treatment = deployment_outcomes_by_cluster_unit_z_t[(cluster_id, unit_id, 1)]
        for z_t, outcome in ((0, control), (1, treatment)):
            expected_trajectory_keys.add((cluster_id, unit_id, z_t, outcome.trajectory_target_state))
    if set(trajectories_by_cluster_unit_z_t_target) != expected_trajectory_keys:
        raise ContractError("direct Z_T trajectory support differs from deployment-potential target support")
    if set(reach_potentials_by_cluster_unit_z_t_target) != expected_trajectory_keys:
        raise ContractError("direct Z_T Reach support differs from deployment-potential target support")

    first_stage_valid = True
    attempt_invariant = True
    d2_invariant = True
    controller_linkage_valid = True
    reach_changed = 0
    trajectory_changed = 0
    installation_success = 0
    controller_operational = 0
    d2_provenance_refs = {rule.provenance_ref for rule in functional_rules if rule.source == "D2"}
    truth_units = {row.service_unit_id: row for row in truth_bundle.unit_contributions}

    for cluster_id, unit_id in sorted({(c, u) for c, u, _ in expected}):
        structural = {
            z_t: structural_potentials_by_cluster_unit_z_t[(cluster_id, unit_id, z_t)]
            for z_t in (0, 1)
        }
        deployment = {
            z_t: deployment_outcomes_by_cluster_unit_z_t[(cluster_id, unit_id, z_t)]
            for z_t in (0, 1)
        }
        trajectories = {}
        reach_states = {}
        for z_t in (0, 1):
            potential = structural[z_t]
            potential.validate(design)
            key = potential.key
            if (key.design_id, key.design_version, key.interference_cluster_id,
                key.service_unit_id, key.z_t) != (
                design.design_id, design.design_version, cluster_id, unit_id, z_t
            ):
                raise ContractError("direct Z_T structural potential key differs from the randomized cluster/unit/arm")
            cluster_record = cluster_record_by_id[cluster_id]
            if (key.cluster_membership_digest, key.cluster_roster_sha256) != (
                cluster_record.membership_digest, cluster_roster_sha256
            ):
                raise ContractError("structural potential key differs from the evidence-backed cluster membership/roster")
            if key.common_r_fingerprint != common_r_fingerprint_by_cluster_unit[(cluster_id, unit_id)]:
                raise ContractError("structural potential R_common identity differs from truth bundle")
            target_key = (cluster_id, unit_id, z_t, deployment[z_t].trajectory_target_state)
            reach_potential = reach_potentials_by_cluster_unit_z_t_target[target_key]
            reach_potential.validate(reach_potential.snapshot)
            if reach_potential.key != structural[z_t].key:
                raise ContractError("Reach potential key differs from the direct structural potential")
            if structural[z_t].accessibility.t_acc is None:
                raise ContractError("unidentified P_tau membership cannot validate a downstream Reach snapshot")
            reach_snapshot_atoms = {
                row.transformation_id: row
                for row in reach_potential.snapshot.transformations
            }
            expected_t_acc = set(structural[z_t].accessibility.t_acc)
            for transformation_id in design.u_tau:
                atom = reach_snapshot_atoms.get(transformation_id)
                if atom is None or atom.accessible_state != (
                    1 if transformation_id in expected_t_acc else 0
                ):
                    raise ContractError("Reach source snapshot does not materialize the exact P_tau-derived T_acc membership")
            reach_state = dict(reach_potential.reach.target_states)[deployment[z_t].trajectory_target_state]
            trajectory = trajectories_by_cluster_unit_z_t_target[target_key]
            trajectory.validate()
            if trajectory.reach_state != reach_state:
                raise ContractError("trajectory input Reach state differs from the canonical Reach result")
            reach_states[z_t] = reach_state
            if (trajectory.potential_id, trajectory.common_r_fingerprint, trajectory.trajectory_status) != (
                deployment[z_t].trajectory_potential_id, deployment[z_t].common_r_fingerprint,
                deployment[z_t].trajectory_status,
            ):
                raise ContractError("deployment realization is not bound to the exact trajectory potential")
            if (trajectory.design_id, trajectory.design_version, trajectory.interference_cluster_id,
                trajectory.unit_id, trajectory.z_t) != (
                design.design_id, design.design_version, cluster_id, unit_id, z_t
            ):
                raise ContractError("trajectory potential identity differs from direct Z_T assignment unit")
            if (trajectory.cluster_membership_digest, trajectory.cluster_roster_sha256) != (
                cluster_record.membership_digest, cluster_roster_sha256
            ):
                raise ContractError("trajectory potential differs from the evidence-backed cluster membership/roster")
            if key.target_state != trajectory.target_state:
                raise ContractError("structural and trajectory potential target identities differ")
            trajectories[z_t] = trajectory

        # The paired baseline must be identical except for the potential-arm label and snapshot ID.
        if _baseline_pair_signature(structural[0].baseline) != _baseline_pair_signature(structural[1].baseline):
            first_stage_valid = False

        access = {z_t: structural[z_t].accessibility for z_t in (0, 1)}
        condition_maps = {
            z_t: {
                (row.transformation_id, row.condition_id): row
                for row in access[z_t].condition_states
            } for z_t in (0, 1)
        }
        for transformation_id in design.u_tau:
            for condition_id in ("K1", "K2", "K3", "K4", "K5", "K6"):
                a = condition_maps[0][(transformation_id, condition_id)]
                b = condition_maps[1][(transformation_id, condition_id)]
                if (a.state, a.evidence_ref, a.evidence_sha256) != (
                    b.state, b.evidence_ref, b.evidence_sha256
                ) or a.state != 1:
                    first_stage_valid = False
            if (
                condition_maps[0][(transformation_id, "K7")].state,
                condition_maps[1][(transformation_id, "K7")].state,
            ) != (0, 1):
                first_stage_valid = False
            if condition_maps[0][(transformation_id, "K7")].opportunity_id != (
                condition_maps[1][(transformation_id, "K7")].opportunity_id
            ):
                first_stage_valid = False
        if access[0].t_acc != () or access[1].t_acc != tuple(sorted(design.u_tau)):
            first_stage_valid = False

        for z_t in (0, 1):
            delta = structural[z_t].delta
            if z_t == 0 and delta.delta_state != 0:
                first_stage_valid = False
            if z_t == 1 and delta.delta_state != 1:
                first_stage_valid = False
            changed_u = {
                row.baseline_id or row.post_id
                for row in delta.delta_u if row.change_state == 1
            }
            if any(row.change_state not in (0, 1) for row in delta.delta_u):
                first_stage_valid = False
            if z_t == 0 and (changed_u or any(row.change_state != 0 for row in delta.delta_u)):
                first_stage_valid = False
            if z_t == 1 and changed_u != set(design.u_tau):
                first_stage_valid = False
            if any(row.change_state != 0 for rows in (
                delta.delta_r, delta.delta_c, delta.delta_x
            ) for row in rows):
                first_stage_valid = False

        try:
            validate_direct_zt_deployment_pair(deployment[0], deployment[1])
        except ContractError:
            attempt_invariant = False
        for z_t in (0, 1):
            if (deployment[z_t].design_id, deployment[z_t].design_version,
                deployment[z_t].interference_cluster_id, deployment[z_t].unit_id,
                deployment[z_t].z_t) != (
                design.design_id, design.design_version, cluster_id, unit_id, z_t
            ):
                raise ContractError("deployment potential identity differs from direct Z_T design/cluster/unit/arm support")
            if (deployment[z_t].interference_cluster_id, deployment[z_t].unit_id,
                deployment[z_t].z_t) != (cluster_id, unit_id, z_t):
                raise ContractError("deployment potential identity differs from direct Z_T support")
            if (deployment[z_t].cluster_membership_digest, deployment[z_t].cluster_roster_sha256) != (
                cluster_record_by_id[cluster_id].membership_digest, cluster_roster_sha256
            ):
                raise ContractError("deployment potential differs from the evidence-backed cluster membership/roster")
            if deployment[z_t].common_r_fingerprint != common_r_fingerprint_by_cluster_unit[(cluster_id, unit_id)]:
                raise ContractError("deployment R_common identity differs from direct Z_T support")
        if reach_states[0] != reach_states[1]:
            reach_changed += 1
        if trajectories[0].trajectory_status != trajectories[1].trajectory_status:
            trajectory_changed += 1
        if deployment[1].installation_state == "SUCCESS":
            installation_success += 1
        if deployment[1].controller_state == "OPERATIONAL":
            controller_operational += 1

        history0 = histories_by_cluster_unit_z_t[(cluster_id, unit_id, 0)]
        history1 = histories_by_cluster_unit_z_t[(cluster_id, unit_id, 1)]
        if history0.initial_post_z_state != history1.initial_post_z_state:
            d2_invariant = False
        for z_t in (0, 1):
            if _direct_zt_enabled_state_at_controller_time(
                initial=histories_by_cluster_unit_z_t[(cluster_id, unit_id, z_t)].initial_post_z_state,
                rules=functional_rules,
                common_d2_stage=common_d2_stage_by_unit[unit_id],
                controller_scheduled_time=deployment[z_t].controller_scheduled_time,
            ) != deployment[z_t].enabled_state_at_controller_time:
                d2_invariant = False
        # The same frozen D2 stage and rule set are applied to both arms.
        # A D2 rule may be a no-op in one arm because the controller changed
        # state earlier; that interaction is downstream, not a D2 cointervention.
        expected_d2_refs = {
            rule.provenance_ref for rule in functional_rules
            if rule.source == "D2"
            and getattr(common_d2_stage_by_unit[unit_id], rule.d2_field) is rule.d2_value
        }
        for history in (history0, history1):
            observed_d2_refs = {
                change.provenance_ref for change in history.transitions
                if change.provenance_ref in d2_provenance_refs
            }
            if not observed_d2_refs.issubset(expected_d2_refs):
                d2_invariant = False

        for z_t in (0, 1):
            outcome = deployment[z_t]
            history = histories_by_cluster_unit_z_t[(cluster_id, unit_id, z_t)]
            if outcome.controller_event_id is None:
                continue
            matching_rules = [
                rule for rule in functional_rules
                if rule.source == "DEPLOYMENT"
                and rule.deployment_value == outcome.controller_output
                and rule.event_time == outcome.controller_event_time
            ]
            if len(matching_rules) != 1:
                controller_linkage_valid = False
                continue
            expected_provenance = f"{matching_rules[0].provenance_ref}#{outcome.controller_event_id}"
            linked = [
                change for change in history.transitions
                if change.provenance_ref == expected_provenance
            ]
            if linked and (
                len(linked) != 1
                or linked[0].event_time != outcome.controller_event_time
                or linked[0].state_after.admission_behavior != outcome.controller_output
            ):
                controller_linkage_valid = False

    # A cluster shares one deployment slot and one installation/configuration/activation result.
    # Index once: repeatedly filtering all unit contributions per cluster is O(C*N).
    members_by_cluster = _group_cluster_unit_members(
        (row.interference_cluster_id, row.service_unit_id)
        for row in truth_bundle.unit_contributions
    )
    for cluster_id in sorted(members_by_cluster):
        members = members_by_cluster[cluster_id]
        for z_t in (0, 1):
            rows = [
                deployment_outcomes_by_cluster_unit_z_t[(cluster_id, unit_id, z_t)]
                for unit_id in members
            ]
            shared = (
                "claim_schedule_id", "claim_schedule_version", "scheduled_request_id",
                "scheduled_opportunity_time", "attempt_initiated", "actual_attempt_id",
                "actual_attempt_time", "claim_decision_state", "installation_state",
                "configuration_state", "activation_state", "controller_state",
                "controller_scheduled_time", "controller_event_time",
            )
            first = rows[0]
            if any(
                any(getattr(row, field) != getattr(first, field) for field in shared)
                for row in rows[1:]
            ):
                attempt_invariant = False

    if (truth_bundle.value_construct_id, truth_bundle.value_dimension_id, truth_bundle.outcome_id) != (
        "TGCV_VALUE", "ADMISSION_CONTINUITY", "V_CONT"
    ):
        raise ContractError("direct Z_T truth outcome is outside the frozen Value dimension mapping")

    if not first_stage_valid or not attempt_invariant or not d2_invariant or not controller_linkage_valid or not no_direct_path:
        classification = "NOT_IDENTIFIED"
    elif truth_bundle.theta_t_truth > tolerance:
        classification = "POSITIVE_CAUSAL_CONTRIBUTION_TO_ADMISSION_CONTINUITY"
    elif truth_bundle.theta_t_truth < -tolerance:
        classification = "ADVERSE_CAUSAL_EFFECT_ON_ADMISSION_CONTINUITY"
    else:
        classification = "ZERO_OR_NEGLIGIBLE_EFFECT"

    provisional = DirectZTAttributionBridgeResult(
        design.design_id, design.design_version, cluster_roster_sha256,
        truth_bundle.estimand_id, truth_bundle.theta_t_truth, tolerance, classification,
        first_stage_valid, no_direct_path, attempt_invariant, d2_invariant,
        controller_linkage_valid, alternative_rule_ids,
        reach_changed, trajectory_changed, installation_success,
        controller_operational, "DIAGNOSTIC_ONLY_NOT_ESTIMATED", "NOT_EVALUATED",
        "TGCV_VALUE", "ADMISSION_CONTINUITY", "V_CONT",
        "V_CONT is the admission-continuity operationalization only; it is not total or general TGCV Value.",
        "",
    )
    result = DirectZTAttributionBridgeResult(
        **{**provisional.__dict__, "result_sha256": digest(provisional._payload())}
    )
    result.validate()
    return result
