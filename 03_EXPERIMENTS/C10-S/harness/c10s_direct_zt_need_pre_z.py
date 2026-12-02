"""Reserved, deterministic Need_preZ truth census for direct-Z_T C10-S.

This module implements the DEC-C10-095/096 truth-stipulation boundary only.
It does not generate Need stochastically, expose truth to the Analyzer, or
create the separate observable E1/E2 evidence/adjudication package.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Literal, Mapping, Sequence

from c10s_synthetic_components import ContractError, digest


def _aware_time(value: str, label: str) -> datetime:
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except Exception as exc:
        raise ContractError(f"{label} must be an ISO-8601 timestamp") from exc
    if parsed.tzinfo is None:
        raise ContractError(f"{label} must be timezone-aware")
    return parsed


def _is_sha256(value: str) -> bool:
    return (
        isinstance(value, str) and len(value) == 64
        and all(char in "0123456789abcdef" for char in value)
    )


@dataclass(frozen=True)
class DirectZTNeedPreZStipulation:
    service_unit_id: str
    b1_ue_id: str
    package_id: str
    package_version: str
    focal_objective_id: str
    objective_scope_id: str
    scope_closed: bool
    stipulation_state: Literal[
        "EXPLICIT_INCLUSION", "EXPLICIT_EXCLUSION", "SEMANTICALLY_INDETERMINATE"
    ]
    stipulation_id: str
    stipulation_version: str
    stipulated_at: str
    source_ref: str
    source_sha256: str

    @property
    def need_truth_state(self) -> Literal[1, 0, "?"]:
        return {
            "EXPLICIT_INCLUSION": 1,
            "EXPLICIT_EXCLUSION": 0,
            "SEMANTICALLY_INDETERMINATE": "?",
        }[self.stipulation_state]

    def validate(
        self, *, expected_package: tuple[str, str], randomization_at: str,
    ) -> None:
        if not all((
            self.service_unit_id, self.b1_ue_id, self.package_id,
            self.package_version, self.focal_objective_id,
            self.objective_scope_id, self.stipulation_id,
            self.stipulation_version, self.source_ref,
        )):
            raise ContractError("Need_preZ stipulation identity, scope and source are mandatory")
        if (self.package_id, self.package_version) != expected_package:
            raise ContractError("Need_preZ stipulation package identity differs from the bound B1 service package")
        if type(self.scope_closed) is not bool:
            raise ContractError("Need_preZ objective scope closure must be explicit Boolean")
        if self.stipulation_state not in (
            "EXPLICIT_INCLUSION", "EXPLICIT_EXCLUSION", "SEMANTICALLY_INDETERMINATE"
        ):
            raise ContractError("unsupported Need_preZ stipulation state")
        if self.stipulation_state == "EXPLICIT_EXCLUSION" and not self.scope_closed:
            raise ContractError("Need_preZ truth=0 requires an affirmatively closed B1-service objective scope")
        if not _is_sha256(self.source_sha256):
            raise ContractError("Need_preZ reserved stipulation requires a lowercase SHA-256 source digest")
        if _aware_time(self.stipulated_at, "Need_preZ stipulation time") >= _aware_time(
            randomization_at, "direct Z_T randomization time"
        ):
            raise ContractError("Need_preZ stipulation must be fixed strictly before direct Z_T assignment")


@dataclass(frozen=True)
class DirectZTNeedPreZTruthCensus:
    census_id: str
    census_version: str
    visibility: str
    service_unit_ids: tuple[str, ...]
    b1_ue_ids: tuple[str, ...]
    records: tuple[DirectZTNeedPreZStipulation, ...]
    truth_1_count: int
    truth_0_count: int
    truth_unknown_count: int
    census_sha256: str

    def validate(self) -> None:
        if not self.census_id or not self.census_version:
            raise ContractError("Need_preZ census identity/version is mandatory")
        if self.visibility != "EVALUATOR_ONLY":
            raise ContractError("Need_preZ truth census must remain evaluator-only")
        if not self.records or len(self.records) != len(self.service_unit_ids):
            raise ContractError("Need_preZ census must cover every applicable service unit exactly once")
        if len(set(self.service_unit_ids)) != len(self.service_unit_ids):
            raise ContractError("Need_preZ census service-unit identities must be unique")
        if len(set(self.b1_ue_ids)) != len(self.b1_ue_ids):
            raise ContractError("Need_preZ B1/UE identities must be unique")
        if tuple(sorted(row.service_unit_id for row in self.records)) != self.service_unit_ids:
            raise ContractError("Need_preZ census records must bind the exact canonical service-unit order")
        if tuple(row.b1_ue_id for row in self.records) != self.b1_ue_ids:
            raise ContractError("Need_preZ census B1/UE order differs from its reserved records")
        counts = (
            sum(row.need_truth_state == 1 for row in self.records),
            sum(row.need_truth_state == 0 for row in self.records),
            sum(row.need_truth_state == "?" for row in self.records),
        )
        if counts != (self.truth_1_count, self.truth_0_count, self.truth_unknown_count):
            raise ContractError("Need_preZ census class counts differ from reserved truth records")
        payload = (
            self.census_id, self.census_version, self.visibility,
            self.service_unit_ids, self.b1_ue_ids, self.records, counts,
        )
        if digest(payload) != self.census_sha256:
            raise ContractError("Need_preZ census digest mismatch")

    def validate_binary_support(self) -> None:
        """Apply DEC-C10-096 only when this census is the designated validation cohort."""
        self.validate()
        if self.truth_1_count < 1 or self.truth_0_count < 1:
            raise ContractError("Need_preZ validation cohort requires binary truth=1 and truth=0 support")


def build_direct_zt_need_pre_z_census(
    *,
    census_id: str,
    census_version: str,
    stipulations: Sequence[DirectZTNeedPreZStipulation],
    package_by_service_unit: Mapping[str, tuple[str, str]],
    randomization_at: str,
) -> DirectZTNeedPreZTruthCensus:
    """Build the complete reserved truth census; no truth/evidence is imputed."""
    expected_units = set(package_by_service_unit)
    by_unit = {row.service_unit_id: row for row in stipulations}
    if len(by_unit) != len(stipulations) or set(by_unit) != expected_units:
        raise ContractError("Need_preZ stipulations must cover the exact package-bound service-unit support")
    records = tuple(by_unit[unit_id] for unit_id in sorted(expected_units))
    for row in records:
        row.validate(
            expected_package=package_by_service_unit[row.service_unit_id],
            randomization_at=randomization_at,
        )
    focal_objective_ids = {row.focal_objective_id for row in records}
    if len(focal_objective_ids) != 1:
        raise ContractError("Need_preZ census must bind one common focal B1 objective across the target context")
    b1_ue_ids = tuple(row.b1_ue_id for row in records)
    if len(set(b1_ue_ids)) != len(b1_ue_ids):
        raise ContractError("B1/UE-to-service-unit binding must be one-to-one within the direct Z_T roster")
    counts = (
        sum(row.need_truth_state == 1 for row in records),
        sum(row.need_truth_state == 0 for row in records),
        sum(row.need_truth_state == "?" for row in records),
    )
    provisional_payload = (
        census_id, census_version, "EVALUATOR_ONLY",
        tuple(sorted(expected_units)), b1_ue_ids, records, counts,
    )
    result = DirectZTNeedPreZTruthCensus(
        census_id, census_version, "EVALUATOR_ONLY",
        tuple(sorted(expected_units)), b1_ue_ids, records,
        counts[0], counts[1], counts[2], digest(provisional_payload),
    )
    result.validate()
    return result


# --- DEC-C10-105 accepted Layer-B and statistical preflight integration ---

import math
from dataclasses import dataclass

@dataclass(frozen=True)
class DirectZTLayerBPostSeal:
    seal_id: str
    identity: tuple[str, str, str]
    input_hashes: tuple[str, ...]
    seal_sha256: str

    def payload(self):
        return (self.seal_id, self.identity, self.input_hashes)

    def validate(self):
        if not self.seal_id or len(self.input_hashes) != 7 or any(not _is_sha256(x) for x in self.input_hashes):
            raise ContractError("Layer-B post-seal bindings are incomplete")
        if not _is_sha256(self.seal_sha256) or digest(self.payload()) != self.seal_sha256:
            raise ContractError("Layer-B post-seal digest mismatch")


def _layer_b_input_hashes(analyzer_result, observations, assignments, qx, cluster_map, census, grid, monitor):
    return (
        census.census_sha256, digest(analyzer_result),
        digest(tuple((u, tuple(observations[u])) for u in sorted(observations))),
        digest(tuple(sorted(assignments, key=lambda a: a.interference_cluster_id))),
        digest(tuple(sorted(qx.items()))), digest(tuple(sorted(cluster_map.items()))),
        digest((grid, monitor)),
    )


def seal_direct_zt_layer_b_inputs(*, seal_id, analyzer_result, observations_by_unit,
                                  assignments, q_x_mass_by_unit, need_pre_z_census,
                                  interference_cluster_id_by_unit, grid, monitor_config):
    from c10s_direct_zt_estimator import DirectZTHTEstimate
    need_pre_z_census.validate()
    grid.validate()
    monitor_config.validate()
    if not isinstance(analyzer_result, DirectZTHTEstimate) or not assignments or not seal_id:
        raise ContractError("Layer-B seal requires completed Analyzer output and assignments")
    units = set(need_pre_z_census.service_unit_ids)
    members = [u for a in assignments for u in a.member_service_unit_ids]
    if set(members) != units or len(members) != len(units):
        raise ContractError("Layer-B assignments must partition the census population")
    if any(set(x) != units for x in (observations_by_unit, q_x_mass_by_unit, interference_cluster_id_by_unit)):
        raise ContractError("Layer-B seal requires exact q_X, cluster and observation support")
    if any(not math.isfinite(q) or q <= 0 for q in q_x_mass_by_unit.values()) or abs(sum(q_x_mass_by_unit.values()) - 1) > 1e-9:
        raise ContractError("Layer-B q_X masses must be positive and sum to one")
    amap = {u: a.interference_cluster_id for a in assignments for u in a.member_service_unit_ids}
    if amap != dict(interference_cluster_id_by_unit):
        raise ContractError("Layer-B cluster map differs from assignment membership")
    ids = {(a.design_id, a.design_version, a.replicate_id) for a in assignments}
    if len(ids) != 1:
        raise ContractError("Layer-B assignments must share design and replicate")
    identity = next(iter(ids))
    if (analyzer_result.design_id, analyzer_result.design_version, analyzer_result.replicate_id) != identity:
        raise ContractError("Layer-B Analyzer identity differs from assignment")
    if (analyzer_result.cluster_count, analyzer_result.service_unit_count) != (len(assignments), len(units)):
        raise ContractError("Layer-B Analyzer support counts differ from assignment/census")
    for a in assignments:
        a.validate()
    if any(not rows or any(r.unit_id != u for r in rows) for u, rows in observations_by_unit.items()):
        raise ContractError("Layer-B observation bundle is empty or cross-unit")
    provisional = DirectZTLayerBPostSeal(
        seal_id, identity,
        _layer_b_input_hashes(analyzer_result, observations_by_unit, assignments, q_x_mass_by_unit,
                              interference_cluster_id_by_unit, need_pre_z_census, grid, monitor_config),
        "",
    )
    sealed = DirectZTLayerBPostSeal(**{**provisional.__dict__, "seal_sha256": digest(provisional.payload())})
    sealed.validate()
    return sealed


@dataclass(frozen=True)
class DirectZTLayerBResult:
    status: str
    visibility: str
    estimand_id: str
    need_1_count: int
    need_0_count: int
    need_unknown_count: int
    q_x_plus_mass: float
    theta_t_hat: float | None
    ci_lower: float | None
    ci_upper: float | None
    target_cluster_count: int
    target_unit_count: int
    seal_sha256: str
    result_sha256: str

    def payload(self):
        return tuple(getattr(self, f) for f in self.__dataclass_fields__ if f != "result_sha256")

    def validate(self):
        if (self.visibility, self.estimand_id) != ("EVALUATOR_ONLY", "THETA_T_QX_PLUS_DIRECT_ZT_VCONT"):
            raise ContractError("Layer-B must remain evaluator-only and use the accepted secondary estimand")
        if not _is_sha256(self.seal_sha256) or not _is_sha256(self.result_sha256):
            raise ContractError("Layer-B result provenance is incomplete")
        if self.status == "UNDEFINED_NO_NEED_PREZ_ONE_MASS":
            if self.need_1_count or self.q_x_plus_mass or any(v is not None for v in (self.theta_t_hat, self.ci_lower, self.ci_upper)):
                raise ContractError("undefined Layer-B must not contain imputed estimates")
        elif self.status != "ESTIMATED" or not self.need_1_count or not 0 < self.q_x_plus_mass <= 1:
            raise ContractError("invalid Layer-B estimate/support")
        if digest(self.payload()) != self.result_sha256:
            raise ContractError("Layer-B result digest mismatch")


def evaluate_direct_zt_layer_b_post_seal(*, seal, analyzer_result, observations_by_unit,
                                         assignments, q_x_mass_by_unit, need_pre_z_census,
                                         interference_cluster_id_by_unit, grid, monitor_config):
    from c10s_direct_zt_estimator import DirectZTObservedClusterContribution, estimate_direct_zt_theta_t_ht
    from c10s_direct_zt_qx_weighting import DirectZTMeasurementAbstention
    seal.validate()
    need_pre_z_census.validate()
    actual = _layer_b_input_hashes(analyzer_result, observations_by_unit, assignments, q_x_mass_by_unit,
                                   interference_cluster_id_by_unit, need_pre_z_census, grid, monitor_config)
    if actual != seal.input_hashes or seal.identity != (
        analyzer_result.design_id, analyzer_result.design_version, analyzer_result.replicate_id
    ):
        raise ContractError("Layer-B input differs from post-seal content hash")
    amap = {u: a.interference_cluster_id for a in assignments for u in a.member_service_unit_ids}
    if amap != dict(interference_cluster_id_by_unit):
        raise ContractError("Layer-B cluster map differs from sealed assignment membership")
    need = {r.service_unit_id: r.need_truth_state for r in need_pre_z_census.records}
    selected = tuple(sorted(u for u, state in need.items() if state == 1))
    n0, nu = sum(v == 0 for v in need.values()), sum(v == "?" for v in need.values())
    qplus = sum(q_x_mass_by_unit[u] for u in selected)
    common = dict(
        visibility="EVALUATOR_ONLY", estimand_id="THETA_T_QX_PLUS_DIRECT_ZT_VCONT",
        need_1_count=len(selected), need_0_count=n0, need_unknown_count=nu,
        q_x_plus_mass=qplus, target_cluster_count=len(assignments),
        target_unit_count=len(selected), seal_sha256=seal.seal_sha256,
    )
    if not selected or qplus <= 0:
        provisional = DirectZTLayerBResult(
            status="UNDEFINED_NO_NEED_PREZ_ONE_MASS", theta_t_hat=None, ci_lower=None,
            ci_upper=None, result_sha256="", **common,
        )
    else:
        qplus_i = {u: q_x_mass_by_unit[u] / qplus for u in selected}
        assignment_by_cluster = {a.interference_cluster_id: a for a in assignments}
        # Preserve every randomized cluster, including clusters with no Need=1
        # members. Such clusters contribute observed zero mass but remain in
        # the HT randomization denominator and Hoeffding envelope.
        by_cluster = {c: [] for c in assignment_by_cluster}
        for u in selected:
            by_cluster[amap[u]].append(u)
        qc = {c: sum(qplus_i[u] for u in us) for c, us in by_cluster.items()}
        range_sq = 16.0 * sum(x*x for x in qc.values())
        contributions = []
        for c, units in sorted(by_cluster.items()):
            assignment = assignment_by_cluster[c]
            if assignment.p_c != 0.5 or assignment.stratum_id != "UNSTRATIFIED":
                raise ContractError("Layer-B requires unstratified Bernoulli(0.5) assignments")
            if monitor_config.measurement_mode != "IDEAL_PERFECT_COMPLETE" or any((
                monitor_config.observation_lag != 0, monitor_config.capture_lag != 0, monitor_config.ingestion_lag != 0
            )):
                raise DirectZTMeasurementAbstention("Layer-B requires ideal complete zero-lag S3")
            weighted = 0.0
            for u in units:
                rows = observations_by_unit[u]
                if len(rows) != len(grid.boundaries) - 1:
                    raise DirectZTMeasurementAbstention("Layer-B S3 is incomplete")
                for i, r in enumerate(rows):
                    expected = ((r.enabled_observed is True and r.admission_behavior_observed == "ADMIT")
                                or (r.enabled_observed is False and r.admission_behavior_observed == "NO_ADMISSION"))
                    if ((r.unit_id, r.interval_index, r.interval_start, r.interval_end) !=
                        (u, i, grid.boundaries[i], grid.boundaries[i+1])
                        or r.observation_status != "OBSERVED" or r.enabled_status != "OBSERVED"
                        or r.admission_status != "OBSERVED" or type(r.enabled_observed) is not bool
                        or r.admission_behavior_observed not in ("ADMIT", "NO_ADMISSION")
                        or type(r.observed_compliance) is not bool or r.observed_compliance is not expected
                        or r.censoring_status != "NOT_CENSORED" or r.coverage_mode != "CONTINUOUS_EVENT_COVERAGE"
                        or r.observation_time != r.interval_end or r.capture_time != r.observation_time
                        or r.ingestion_time != r.capture_time
                        or (r.monitor_id, r.monitor_version, r.grid_id, r.grid_version, r.kernel_sha256, r.measurement_mode)
                           != (monitor_config.monitor_id, monitor_config.monitor_version, grid.grid_id,
                               grid.grid_version, monitor_config.joint_kernel_sha256, "IDEAL_PERFECT_COMPLETE")):
                        raise DirectZTMeasurementAbstention("Layer-B S3 is missing, delayed, censored or unresolved")
                weighted += qplus_i[u] * sum(float(r.observed_compliance) for r in rows) / len(rows)
            contributions.append(DirectZTObservedClusterContribution(
                assignment=assignment, qx_weighted_observed_vcont_mass=weighted,
                weighting_provenance_ref=f"{seal.seal_id}#EVALUATOR-QX-PLUS",
                observation_bundle_ref=f"{seal.seal_id}#SEALED-S3",
                measurement_mode=monitor_config.measurement_mode,
                monitor_id=monitor_config.monitor_id, monitor_version=monitor_config.monitor_version,
                monitor_kernel_sha256=monitor_config.joint_kernel_sha256,
                grid_id=grid.grid_id, grid_version=grid.grid_version,
                inference_protocol_id="DIRECT-ZT-CLUSTER-HT-HOEFFDING",
                inference_protocol_version="001", confidence_level=0.95,
                hoeffding_range_width_sum_sq=range_sq,
                range_bound_provenance_ref=f"{seal.seal_id}#LAYER-B-HOEFFDING:{range_sq:.17g}",
            ))
        est = estimate_direct_zt_theta_t_ht(tuple(contributions))
        provisional = DirectZTLayerBResult(
            status="ESTIMATED", theta_t_hat=est.theta_t_hat, ci_lower=est.ci_lower,
            ci_upper=est.ci_upper, result_sha256="", **common,
        )
    result = DirectZTLayerBResult(**{**provisional.__dict__, "result_sha256": digest(provisional.payload())})
    result.validate()
    return result


@dataclass(frozen=True)
class DirectZTStatisticalPreflight:
    unit_count: int
    cluster_count: int
    effective_cluster_count: float
    hoeffding_radius_95: float
    minimum_effective_clusters_by_radius: tuple[tuple[float, int], ...]
    q_x_sha256: str
    cluster_map_sha256: str


def build_direct_zt_statistical_preflight(*, q_x_mass_by_unit, interference_cluster_id_by_unit,
                                          target_radii=(0.20, 0.10)):
    units = set(q_x_mass_by_unit)
    if not units or set(interference_cluster_id_by_unit) != units:
        raise ContractError("preflight requires exact q_X and cluster support")
    if any(not math.isfinite(q) or q <= 0 for q in q_x_mass_by_unit.values()) or abs(sum(q_x_mass_by_unit.values()) - 1) > 1e-9:
        raise ContractError("preflight q_X masses must be positive and sum to one")
    masses = {}
    for u, q in q_x_mass_by_unit.items():
        c = interference_cluster_id_by_unit[u]
        if not c:
            raise ContractError("preflight cluster IDs cannot be empty")
        masses[c] = masses.get(c, 0.0) + q
    ceff = 1.0 / sum(q*q for q in masses.values())
    radii = tuple(sorted(set(float(x) for x in target_radii), reverse=True))
    if not radii or any(not math.isfinite(r) or r <= 0 for r in radii):
        raise ContractError("preflight target radii must be finite and positive")
    return DirectZTStatisticalPreflight(
        len(units), len(masses), ceff, math.sqrt(8.0 * math.log(40.0) / ceff),
        tuple((r, math.ceil(8.0 * math.log(40.0) / r**2)) for r in radii),
        digest(tuple(sorted(q_x_mass_by_unit.items()))),
        digest(tuple(sorted(interference_cluster_id_by_unit.items()))),
    )


def validate_direct_zt_balanced_factorial_support(*, q_x_mass_by_unit, enabled_and_initial_admission_by_unit,
                                                   tolerance=1e-9):
    expected = {(False, "NO_ADMISSION"), (False, "ADMIT"), (True, "NO_ADMISSION"), (True, "ADMIT")}
    if not math.isfinite(tolerance) or tolerance < 0 or set(q_x_mass_by_unit) != set(enabled_and_initial_admission_by_unit):
        raise ContractError("factorial support requires exact inputs and nonnegative tolerance")
    if set(enabled_and_initial_admission_by_unit.values()) != expected:
        raise ContractError("factorial support must contain all four ENABLED × initial-admission cells")
    masses = {cell: 0.0 for cell in expected}
    for u, q in q_x_mass_by_unit.items():
        if not math.isfinite(q) or q <= 0:
            raise ContractError("factorial q_X masses must be finite and positive")
        masses[enabled_and_initial_admission_by_unit[u]] += q
    if abs(sum(masses.values()) - 1) > tolerance or any(abs(q - 0.25) > tolerance for q in masses.values()):
        raise ContractError("accepted factorial requires q_X mass 0.25 in each cell")
    return tuple((e, a, masses[(e, a)]) for e, a in sorted(expected))
