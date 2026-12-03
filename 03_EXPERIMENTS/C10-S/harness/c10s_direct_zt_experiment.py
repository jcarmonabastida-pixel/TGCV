"""Single-entry orchestration for the direct-Z_T C10-S experiment.

The potential-outcome chain is composed from explicit inputs. Assignment
materialization remains a separate explicit operation; importing or calling
the potential-chain runner never draws assignments or performs calibration.
"""
from __future__ import annotations

from dataclasses import dataclass
import hashlib
from datetime import datetime
from decimal import Decimal
from typing import Callable, Mapping, Sequence

from c10s_synthetic_components import (
    ContractError, D2PotentialStage, D2ReachGenerationConfig, EvidenceStateSnapshot,
    EventHistory, FunctionalState, IntervalGrid, StructuralRoute, StructuralSnapshot,
    SyntheticWorldBundle, TransformationalStateSnapshot, digest,
)
from c10s_direct_zt_pipeline import (
    DirectZTAccessibilityPairResult, DirectZTClusterAssignment, DirectZTClusterRosterManifest,
    DirectZTDeploymentGenerationConfig, DirectZTDesignContract, DirectZTRandomizationConfig,
    DirectZTReachPotential, DirectZTStructuralPotential,
    DirectZTTrajectoryGenerationConfig, DirectZTTrajectoryPotential,
    build_direct_zt_potential_key, build_direct_zt_post_structural_snapshot,
    evaluate_direct_zt_accessibility_pair, evaluate_direct_zt_reach,
    evaluate_direct_zt_structural_potential, evaluate_direct_zt_trajectory,
    generate_direct_zt_deployment_cluster_potentials, generate_direct_zt_cluster_assignments,
)
from c10s_direct_zt_dgp_sources import (
    DirectZTSourceConfiguration, DirectZTSourceMaterialization,
    DirectZTRosterBuildResult, build_direct_zt_cluster_roster,
    materialize_direct_zt_sources,
)
from c10s_functional_history import (
    FunctionalHistoryDGPConfig, FunctionalHistoryRule, generate_direct_zt_event_history_potentials,
)
from c10s_direct_zt_need_pre_z import (
    DirectZTNeedPreZStipulation, DirectZTNeedPreZTruthCensus,
    build_direct_zt_need_pre_z_census,
)
from c10s_direct_zt_value_bridge import (
    DirectZTAttributionBridgeResult, DirectZTValueTruthBundle,
    compute_direct_zt_vcont_truth, evaluate_direct_zt_value_attribution,
)
from c10s_direct_zt_qx_weighting import (
    DirectZTMeasurementAbstention,
    build_direct_zt_qx_weighted_observed_cluster_contributions_from_s3,
    project_direct_zt_assigned_interval_s3_observations,
)
from c10s_direct_zt_estimator import (
    DirectZTHTEstimate, DirectZTObservedClusterContribution,
    estimate_direct_zt_theta_t_ht,
)
from theta_a_interval_observation import IntervalMonitorConfig, IntervalS3Observation


DIRECT_ZT_T0 = Decimal("0")
DIRECT_ZT_TSTAR = Decimal("3")
DIRECT_ZT_INTERVAL_WIDTH = Decimal("1")
DIRECT_ZT_PRIMARY_BOUNDARIES = (
    Decimal("0"), Decimal("1"), Decimal("2"), Decimal("3"),
)
DIRECT_ZT_OPPORTUNITY_TIME = Decimal("1")
DIRECT_ZT_ATTEMPT_TIME = Decimal("1.5")
DIRECT_ZT_CONTROLLER_TIME = Decimal("2")


@dataclass(frozen=True)
class DirectZTExperimentPlan:
    """All design, DGP, evidence and measurement inputs are explicit."""

    world: SyntheticWorldBundle
    design: DirectZTDesignContract
    source_configuration: DirectZTSourceConfiguration
    need_pre_z_stipulations: tuple[DirectZTNeedPreZStipulation, ...]
    issuer_id: str
    issuer_hmac_key: bytes
    evidence_issued_at: str
    evidence_valid_until: str
    evidence_as_of: datetime
    target_state_by_unit: Mapping[str, str]
    common_r_fingerprint_by_unit: Mapping[str, str]
    transformational_baseline_by_unit_arm: Mapping[tuple[str, int], TransformationalStateSnapshot]
    structural_baseline_by_unit_arm: Mapping[tuple[str, int], StructuralSnapshot]
    evidence_baseline_by_unit_arm: Mapping[tuple[str, int], EvidenceStateSnapshot]
    evidence_post_by_unit_arm: Mapping[tuple[str, int], EvidenceStateSnapshot]
    reach_enumeration_complete_by_unit_arm: Mapping[tuple[str, int], bool]
    reach_search_truncated_by_unit_arm: Mapping[tuple[str, int], bool]
    routes: tuple[StructuralRoute, ...]
    reach_config: D2ReachGenerationConfig
    trajectory_config: DirectZTTrajectoryGenerationConfig
    trajectory_seed_commitment_sha256: str
    deployment_config: DirectZTDeploymentGenerationConfig
    deployment_seed_commitment_sha256: str
    enabled_state_by_unit: Mapping[str, bool]
    enabled_state_source_ref_by_unit: Mapping[str, str]
    enabled_state_sha256_by_unit: Mapping[str, str]
    initial_functional_state_by_unit: Mapping[str, FunctionalState]
    common_d2_stage_by_unit: Mapping[str, D2PotentialStage]
    functional_history_config: FunctionalHistoryDGPConfig
    attribution_rules: tuple[FunctionalHistoryRule, ...]
    interval_grid: IntervalGrid


@dataclass(frozen=True)
class DirectZTDGPParameterizationManifest:
    """Evaluator-only, content-addressed inventory of every direct-Z_T DGP input."""

    schema_id: str
    schema_version: str
    design_id: str
    design_version: str
    world_id: str
    world_version: str
    dgp_id: str
    dgp_version: str
    world_sha256: str
    design_contract_sha256: str
    q_x_sha256: str
    cluster_roster_sha256: str
    evidence_issuer_sha256: str
    target_state_map_sha256: str
    transformational_baseline_map_sha256: str
    structural_baseline_map_sha256: str
    evidence_baseline_map_sha256: str
    evidence_post_map_sha256: str
    reach_enumeration_complete_map_sha256: str
    reach_search_truncated_map_sha256: str
    need_pre_z_census_sha256: str
    source_configuration_sha256: str
    route_catalog_sha256: str
    reach_configuration_sha256: str
    trajectory_configuration_sha256: str
    deployment_configuration_sha256: str
    functional_history_configuration_sha256: str
    attribution_rules_sha256: str
    enabled_state_map_sha256: str
    initial_functional_state_map_sha256: str
    common_d2_map_sha256: str
    r_common_map_sha256: str
    interval_grid_sha256: str
    trajectory_seed_commitment_sha256: str
    deployment_seed_commitment_sha256: str
    probability_parameters: tuple[tuple[str, float], ...]
    unit_count: int
    cluster_count: int
    route_count: int
    functional_rule_count: int
    visibility: str
    parameterization_sha256: str

    def _payload(self) -> tuple[object, ...]:
        return tuple(
            getattr(self, field)
            for field in self.__dataclass_fields__
            if field != "parameterization_sha256"
        )

    def validate(self) -> None:
        if self.schema_id != "TGCV-C10S-DIRECT-ZT-DGP-PARAMETERIZATION" or self.schema_version != "001":
            raise ContractError("unsupported direct Z_T DGP parameterization manifest schema")
        if self.visibility != "EVALUATOR_ONLY":
            raise ContractError("direct Z_T DGP parameterization manifest is evaluator-only")
        if not all((
            self.design_id, self.design_version, self.world_id, self.world_version,
            self.dgp_id, self.dgp_version,
        )):
            raise ContractError("direct Z_T DGP parameterization identity is incomplete")
        sha_values = (
            self.world_sha256, self.design_contract_sha256, self.q_x_sha256,
            self.cluster_roster_sha256, self.evidence_issuer_sha256,
            self.target_state_map_sha256, self.transformational_baseline_map_sha256,
            self.structural_baseline_map_sha256, self.evidence_baseline_map_sha256,
            self.evidence_post_map_sha256, self.reach_enumeration_complete_map_sha256,
            self.reach_search_truncated_map_sha256, self.need_pre_z_census_sha256,
            self.source_configuration_sha256,
            self.route_catalog_sha256, self.reach_configuration_sha256,
            self.trajectory_configuration_sha256, self.deployment_configuration_sha256,
            self.functional_history_configuration_sha256, self.attribution_rules_sha256,
            self.enabled_state_map_sha256, self.initial_functional_state_map_sha256,
            self.common_d2_map_sha256, self.r_common_map_sha256,
            self.interval_grid_sha256, self.trajectory_seed_commitment_sha256,
            self.deployment_seed_commitment_sha256, self.parameterization_sha256,
        )
        if any(
            len(value) != 64 or any(char not in "0123456789abcdef" for char in value)
            for value in sha_values
        ):
            raise ContractError("direct Z_T DGP parameterization requires complete lowercase SHA-256 identities")
        if min(self.unit_count, self.cluster_count, self.route_count) < 1 or self.functional_rule_count < 0:
            raise ContractError("direct Z_T DGP parameterization support counts are invalid")
        expected_names = (
            "attempt_realization_probability", "installation_probability",
            "configuration_probability", "activation_probability",
            "controller_operational_probability", "controller_error_probability",
        )
        if tuple(name for name, _ in self.probability_parameters) != expected_names:
            raise ContractError("direct Z_T DGP probability parameters must be complete and canonically ordered")
        if any(not isinstance(value, (int, float)) or not 0.0 <= value <= 1.0
               for _, value in self.probability_parameters):
            raise ContractError("direct Z_T DGP probabilities must be explicit values in [0,1]")
        if digest(self._payload()) != self.parameterization_sha256:
            raise ContractError("direct Z_T DGP parameterization manifest digest mismatch")


def build_direct_zt_dgp_parameterization_manifest(
    *,
    plan: DirectZTExperimentPlan,
    cluster_roster: DirectZTClusterRosterManifest,
    need_pre_z_census: DirectZTNeedPreZTruthCensus,
    invariant_digest_cache: dict | None = None,
) -> DirectZTDGPParameterizationManifest:
    world = plan.world

    def invariant_digest(label: str, value) -> str:
        if invariant_digest_cache is None:
            return digest(value)
        if label not in invariant_digest_cache:
            invariant_digest_cache[label] = digest(value)
        return invariant_digest_cache[label]

    q_x_sha = invariant_digest(
        "q_x", tuple(sorted(world.q_x, key=lambda row: row.history_ref)),
    )
    probability_parameters = (
        ("attempt_realization_probability", plan.deployment_config.attempt_realization_probability),
        ("installation_probability", plan.deployment_config.installation_probability),
        ("configuration_probability", plan.deployment_config.configuration_probability),
        ("activation_probability", plan.deployment_config.activation_probability),
        ("controller_operational_probability", plan.deployment_config.controller_operational_probability),
        ("controller_error_probability", plan.deployment_config.controller_error_probability),
    )
    provisional = DirectZTDGPParameterizationManifest(
        "TGCV-C10S-DIRECT-ZT-DGP-PARAMETERIZATION", "001",
        plan.design.design_id, plan.design.design_version,
        world.world_id, world.world_version, world.dgp_id, world.dgp_version,
        invariant_digest("world", world), invariant_digest("design", plan.design), q_x_sha, cluster_roster.cluster_roster_sha256,
        invariant_digest("issuer", (plan.issuer_id, plan.evidence_issued_at, plan.evidence_valid_until,
                plan.evidence_as_of.isoformat())),
        invariant_digest("target_state", tuple(sorted(plan.target_state_by_unit.items()))),
        invariant_digest("transformational_baselines", tuple(sorted(plan.transformational_baseline_by_unit_arm.items()))),
        invariant_digest("structural_baselines", tuple(sorted(plan.structural_baseline_by_unit_arm.items()))),
        invariant_digest("evidence_baselines", tuple(sorted(plan.evidence_baseline_by_unit_arm.items()))),
        invariant_digest("evidence_post", tuple(sorted(plan.evidence_post_by_unit_arm.items()))),
        invariant_digest("reach_complete", tuple(sorted(plan.reach_enumeration_complete_by_unit_arm.items()))),
        invariant_digest("reach_truncated", tuple(sorted(plan.reach_search_truncated_by_unit_arm.items()))),
        need_pre_z_census.census_sha256, invariant_digest("source_configuration", plan.source_configuration),
        invariant_digest("routes", tuple(sorted(plan.routes, key=lambda row: row.route_id))),
        invariant_digest("reach_config", plan.reach_config), digest(plan.trajectory_config),
        digest(plan.deployment_config), invariant_digest("functional_history_config", plan.functional_history_config),
        invariant_digest("attribution_rules", plan.attribution_rules),
        invariant_digest("enabled_state", tuple(sorted(plan.enabled_state_by_unit.items()))),
        invariant_digest("initial_state", tuple(sorted(plan.initial_functional_state_by_unit.items()))),
        invariant_digest("common_d2", tuple(sorted(plan.common_d2_stage_by_unit.items()))),
        invariant_digest("common_r", tuple(sorted(plan.common_r_fingerprint_by_unit.items()))),
        invariant_digest("interval_grid", plan.interval_grid), plan.trajectory_seed_commitment_sha256,
        plan.deployment_seed_commitment_sha256, probability_parameters,
        len(world.units), len(cluster_roster.clusters), len(plan.routes),
        len(plan.functional_history_config.rules), "EVALUATOR_ONLY", "",
    )
    result = DirectZTDGPParameterizationManifest(
        **{**provisional.__dict__, "parameterization_sha256": digest(provisional._payload())}
    )
    result.validate()
    return result


@dataclass(frozen=True)
class DirectZTExperimentRun:
    """Evaluator-side potential chain; truth remains separate from observed data."""

    world: SyntheticWorldBundle
    interval_grid: IntervalGrid
    source_materialization: DirectZTSourceMaterialization
    roster_build: DirectZTRosterBuildResult
    need_pre_z_census: DirectZTNeedPreZTruthCensus
    parameterization_manifest: DirectZTDGPParameterizationManifest
    accessibility_pairs_by_cluster: Mapping[str, DirectZTAccessibilityPairResult]
    structural_potentials: Mapping[tuple[str, str, int], DirectZTStructuralPotential]
    reach_potentials: Mapping[tuple[str, str, int, str], DirectZTReachPotential]
    trajectories: Mapping[tuple[str, str, int, str], DirectZTTrajectoryPotential]
    deployment_outcomes: Mapping[tuple[str, str, int], object]
    event_histories: Mapping[tuple[str, str, int], EventHistory]
    value_truth: DirectZTValueTruthBundle
    attribution: DirectZTAttributionBridgeResult


@dataclass(frozen=True)
class DirectZTObservedRun:
    """Observed-arm outputs; no evaluator truth or unassigned potential arm."""

    observations_by_unit: Mapping[str, tuple[IntervalS3Observation, ...]]
    weighted_cluster_contributions: tuple[DirectZTObservedClusterContribution, ...]
    estimate: DirectZTHTEstimate | None
    measurement_mode: str
    monitor_id: str
    monitor_version: str
    monitor_kernel_sha256: str
    observation_seed_commitment_sha256: str
    interval_grid_sha256: str
    measurement_status: str
    measurement_abstention_reason: str | None


def _exact_keys(mapping: Mapping, expected: set, label: str) -> None:
    if set(mapping) != expected:
        raise ContractError(f"{label} must cover the exact required support")


def run_direct_zt_potential_chain(
    plan: DirectZTExperimentPlan,
    *,
    prepared_cache: dict | None = None,
    progress_callback: Callable[[str], None] | None = None,
) -> DirectZTExperimentRun:
    """Run source/K1-K7/P_tau → ΔT_acc → Reach → trajectory → deployment
    → EventHistory/B1 → q_X truth → attribution. No assignment draws occur.
    """
    world, design = plan.world, plan.design
    design.validate()
    plan.interval_grid.validate()
    plan.reach_config.validate()
    plan.trajectory_config.validate(plan.reach_config, design.design_id)
    plan.deployment_config.validate()
    plan.functional_history_config.validate(world)
    if tuple(plan.interval_grid.boundaries) != DIRECT_ZT_PRIMARY_BOUNDARIES:
        raise ContractError("primary direct Z_T measurement grid is frozen at t0=0, T*=3, K=3, Delta=1 synthetic time units")
    if (plan.functional_history_config.support_start, plan.functional_history_config.support_end) != (
        DIRECT_ZT_T0, DIRECT_ZT_TSTAR
    ):
        raise ContractError("direct Z_T EventHistory support must cover the exact frozen V_CONT window [0,3]")
    if (
        plan.deployment_config.scheduled_opportunity_time,
        plan.deployment_config.scheduled_attempt_time,
        plan.deployment_config.controller_scheduled_time,
    ) != (
        DIRECT_ZT_OPPORTUNITY_TIME, DIRECT_ZT_ATTEMPT_TIME, DIRECT_ZT_CONTROLLER_TIME
    ):
        raise ContractError("direct Z_T opportunity/attempt/controller schedule differs from the frozen synthetic temporal protocol")
    attribution_rule_ids = tuple(rule.rule_id for rule in plan.attribution_rules)
    if (len(attribution_rule_ids) != len(set(attribution_rule_ids))
            or any(rule not in plan.attribution_rules for rule in plan.functional_history_config.rules)):
        raise ContractError("attribution audit rules must uniquely include every executable EventHistory rule")
    for rule in plan.attribution_rules:
        rule.validate()
    if (design.design_id, design.design_version, design.universe_version) != (
        plan.source_configuration.design_id,
        plan.source_configuration.design_version,
        plan.source_configuration.universe_version,
    ):
        raise ContractError("design identity differs from the frozen direct Z_T source configuration")
    if set(design.u_tau) != {"TAU-FOCAL"}:
        raise ContractError("current source adapter is frozen to U_tau={TAU-FOCAL}")

    cache_key = tuple(id(value) for value in (
        plan.world, plan.design, plan.source_configuration,
        plan.need_pre_z_stipulations, plan.target_state_by_unit,
        plan.common_r_fingerprint_by_unit, plan.transformational_baseline_by_unit_arm,
        plan.structural_baseline_by_unit_arm, plan.evidence_baseline_by_unit_arm,
        plan.evidence_post_by_unit_arm, plan.reach_enumeration_complete_by_unit_arm,
        plan.reach_search_truncated_by_unit_arm, plan.routes, plan.reach_config,
        plan.interval_grid, plan.functional_history_config, plan.attribution_rules,
        plan.initial_functional_state_by_unit, plan.enabled_state_by_unit,
        plan.enabled_state_source_ref_by_unit, plan.enabled_state_sha256_by_unit,
        plan.common_d2_stage_by_unit,
    ))
    cached = prepared_cache.get(cache_key) if prepared_cache is not None else None
    if cached is not None:
        need_pre_z_census = cached["need_pre_z_census"]
        materialization = cached["materialization"]
        roster_build = cached["roster_build"]
        accessibility_pairs = cached["accessibility_pairs"]
        structural = cached["structural"]
        reach = cached["reach"]
        post_snapshots = cached["post_snapshots"]
        unit_ids = cached["unit_ids"]
        cluster_by_id = cached["cluster_by_id"]
        unit_to_cluster = cached["unit_to_cluster"]
    else:
        unit_ids = {unit.unit_id for unit in world.units}
        pair_keys = {(unit_id, z_t) for unit_id in unit_ids for z_t in (0, 1)}
        for mapping, expected, label in (
            (plan.target_state_by_unit, unit_ids, "target-state map"),
            (plan.common_r_fingerprint_by_unit, unit_ids, "R_common map"),
            (plan.enabled_state_by_unit, unit_ids, "independent ENABLED map"),
            (plan.enabled_state_source_ref_by_unit, unit_ids, "ENABLED source map"),
            (plan.enabled_state_sha256_by_unit, unit_ids, "ENABLED digest map"),
            (plan.initial_functional_state_by_unit, unit_ids, "initial FunctionalState map"),
            (plan.common_d2_stage_by_unit, unit_ids, "common D2 background map"),
            (plan.transformational_baseline_by_unit_arm, pair_keys, "transformational baselines"),
            (plan.structural_baseline_by_unit_arm, pair_keys, "structural baselines"),
            (plan.evidence_baseline_by_unit_arm, pair_keys, "baseline evidence snapshots"),
            (plan.evidence_post_by_unit_arm, pair_keys, "post-intervention evidence snapshots"),
            (plan.reach_enumeration_complete_by_unit_arm, pair_keys, "Reach enumeration-completeness declarations"),
            (plan.reach_search_truncated_by_unit_arm, pair_keys, "Reach search-truncation declarations"),
        ):
            _exact_keys(mapping, expected, label)
        if set(plan.reach_config.target_states) != set(plan.target_state_by_unit.values()):
            raise ContractError("Reach target universe differs from the exact per-unit target map")
        route_by_id = {row.route_id: row for row in plan.routes}
        template_by_id = {row.route_id: row for row in plan.reach_config.route_templates}
        if not route_by_id or len(route_by_id) != len(plan.routes) or set(route_by_id) != set(template_by_id):
            raise ContractError("executable Reach routes must match the exact frozen route-template catalog")
        for route_id, route in route_by_id.items():
            template = template_by_id[route_id]
            if (route.target_state, tuple(step.transformation_id for step in route.steps)) != (
                template.target_state, tuple(step.transformation_id for step in template.steps)
            ):
                raise ContractError("executable Reach route differs from its frozen route-template target/steps")
        if any(type(value) is not bool for value in plan.enabled_state_by_unit.values()):
            raise ContractError("independent ENABLED state must be explicit Boolean for every unit")
        if any(type(value) is not bool for value in plan.reach_enumeration_complete_by_unit_arm.values()):
            raise ContractError("Reach enumeration completeness must be explicit Boolean for every unit/arm")
        if any(type(value) is not bool for value in plan.reach_search_truncated_by_unit_arm.values()):
            raise ContractError("Reach search truncation must be explicit Boolean for every unit/arm")
        for unit_id, state in plan.initial_functional_state_by_unit.items():
            state.validate()
            if state.enabled is not plan.enabled_state_by_unit[unit_id]:
                raise ContractError("initial FunctionalState ENABLED differs from the independent ENABLED source")
            if (state.profile_config_id, state.profile_config_version) != (
                plan.functional_history_config.profile_config_id,
                plan.functional_history_config.profile_config_version,
            ):
                raise ContractError("initial PROFILE identity differs from functional-history configuration")
        for unit_id, stage in plan.common_d2_stage_by_unit.items():
            if stage.unit_id != unit_id:
                raise ContractError("common D2 background identity differs from service-unit identity")

        package_by_service_unit = {
            row.service_unit_id: (row.package_id, row.package_version)
            for row in plan.source_configuration.unit_sources
        }
        need_pre_z_census = build_direct_zt_need_pre_z_census(
            census_id=f"{design.design_id}:NEED-PREZ-CENSUS",
            census_version=design.design_version,
            stipulations=plan.need_pre_z_stipulations,
            package_by_service_unit=package_by_service_unit,
            randomization_at=plan.source_configuration.randomization_at,
        )

        materialization = materialize_direct_zt_sources(world, plan.source_configuration)
        roster_build = build_direct_zt_cluster_roster(
            world, materialization, issuer_id=plan.issuer_id,
            issuer_hmac_key=plan.issuer_hmac_key,
            issued_at=plan.evidence_issued_at,
            valid_until=plan.evidence_valid_until,
            as_of=plan.evidence_as_of,
        )
        roster = roster_build.roster
        roster.validate()
        if set(roster.service_unit_ids) != unit_ids:
            raise ContractError("source-derived roster differs from exact q_X service-unit support")
        cluster_by_id = {row.interference_cluster_id: row for row in roster.clusters}
        unit_to_cluster = {
            unit_id: cluster_id
            for cluster_id, members in roster.cluster_members_by_id.items()
            for unit_id in members
        }
        for cluster in cluster_by_id.values():
            if len({plan.common_r_fingerprint_by_unit[u] for u in cluster.member_service_unit_ids}) != 1:
                raise ContractError("members sharing one opportunity must share one R_common identity")

        accessibility_pairs = {}
        for cluster_id, cluster in sorted(cluster_by_id.items()):
            accessibility_pairs[cluster_id] = evaluate_direct_zt_accessibility_pair(
                design, cluster_roster=roster, interference_cluster_id=cluster_id,
                invariant_k1_k6_evidence=materialization.k1_k6_for_cluster(cluster.opportunity_id),
                k7_evidence_z_t0={"TAU-FOCAL": roster_build.k7_by_cluster_arm[(cluster_id, 0)]},
                k7_evidence_z_t1={"TAU-FOCAL": roster_build.k7_by_cluster_arm[(cluster_id, 1)]},
                cluster_record=cluster, roster_prevalidated=True,
            )

        structural, reach, post_snapshots = {}, {}, {}
        for unit_id in sorted(unit_ids):
            cluster_id = unit_to_cluster[unit_id]
            pair = accessibility_pairs[cluster_id]
            for z_t, accessibility in ((0, pair.z_t0), (1, pair.z_t1)):
                key = build_direct_zt_potential_key(
                    design=design, cluster_roster=roster,
                    interference_cluster_id=cluster_id, service_unit_id=unit_id,
                    z_t=z_t, target_state=plan.target_state_by_unit[unit_id],
                    common_r_fingerprint=plan.common_r_fingerprint_by_unit[unit_id],
                    cluster_record=cluster_by_id[cluster_id], roster_prevalidated=True,
                )
                structural_key = (cluster_id, unit_id, z_t)
                evidence_baseline = plan.evidence_baseline_by_unit_arm[(unit_id, z_t)]
                evidence_post = plan.evidence_post_by_unit_arm[(unit_id, z_t)]
                structural[structural_key] = evaluate_direct_zt_structural_potential(
                    key, design, accessibility,
                    plan.transformational_baseline_by_unit_arm[(unit_id, z_t)],
                    post_snapshot_id=f"{design.design_id}:{cluster_id}:{unit_id}:ZT{z_t}:TRANSFORM-POST",
                    evidence_baseline=evidence_baseline, evidence_post=evidence_post,
                )
                post_snapshot = build_direct_zt_post_structural_snapshot(
                    plan.structural_baseline_by_unit_arm[(unit_id, z_t)],
                    design, accessibility, potential_key=key,
                    post_snapshot_id=f"{design.design_id}:{cluster_id}:{unit_id}:ZT{z_t}:STRUCT-POST",
                )
                target = plan.target_state_by_unit[unit_id]
                reach_key = (cluster_id, unit_id, z_t, target)
                reach[reach_key] = evaluate_direct_zt_reach(
                    key, post_snapshot, plan.routes,
                    enumeration_complete=plan.reach_enumeration_complete_by_unit_arm[(unit_id, z_t)],
                    search_truncated=plan.reach_search_truncated_by_unit_arm[(unit_id, z_t)],
                    target_states=plan.reach_config.target_states,
                )
                post_snapshots[reach_key] = post_snapshot


        if prepared_cache is not None:
            prepared_cache[cache_key] = {
                "need_pre_z_census": need_pre_z_census,
                "materialization": materialization,
                "roster_build": roster_build,
                "accessibility_pairs": accessibility_pairs,
                "structural": structural,
                "reach": reach,
                "post_snapshots": post_snapshots,
                "unit_ids": unit_ids,
                "cluster_by_id": cluster_by_id,
                "unit_to_cluster": unit_to_cluster,
            }

    roster = roster_build.roster
    if progress_callback is not None:
        progress_callback(
            "shared_preparation_reused" if cached is not None
            else "shared_preparation_ready"
        )

    # This manifest intentionally remains scenario-specific: its identity binds
    # the exact trajectory/deployment parameterization and their seed commitments.
    manifest_digest_cache = None
    if prepared_cache is not None:
        manifest_digest_cache = prepared_cache.setdefault(
            "__manifest_digest_cache__", {},
        ).setdefault(cache_key, {})
    parameterization_manifest = build_direct_zt_dgp_parameterization_manifest(
        plan=plan, cluster_roster=roster_build.roster,
        need_pre_z_census=need_pre_z_census,
        invariant_digest_cache=manifest_digest_cache,
    )
    # Trajectory, deployment, EventHistory and value are scenario-dependent.
    # Only invariant source/roster/accessibility/structural/Reach layers are reused.
    trajectory_cache = (
        prepared_cache.setdefault("__trajectory_cache__", {})
        if prepared_cache is not None else {}
    )
    trajectory_cache_key = (
        cache_key, digest(plan.trajectory_config),
        plan.trajectory_seed_commitment_sha256,
    )
    trajectories = trajectory_cache.get(trajectory_cache_key)
    if trajectories is None:
        trajectories = {}
        for unit_id in sorted(unit_ids):
            cluster_id = unit_to_cluster[unit_id]
            for z_t in (0, 1):
                target = plan.target_state_by_unit[unit_id]
                reach_key = (cluster_id, unit_id, z_t, target)
                key = build_direct_zt_potential_key(
                    design=design, cluster_roster=roster_build.roster,
                    interference_cluster_id=cluster_id, service_unit_id=unit_id,
                    z_t=z_t, target_state=target,
                    common_r_fingerprint=plan.common_r_fingerprint_by_unit[unit_id],
                    cluster_record=cluster_by_id[cluster_id], roster_prevalidated=True,
                )
                trajectories[reach_key] = evaluate_direct_zt_trajectory(
                    key=key, reach_potential=reach[reach_key],
                    snapshot=post_snapshots[reach_key],
                    reach_config=plan.reach_config,
                    trajectory_config=plan.trajectory_config,
                    seed_commitment_sha256=plan.trajectory_seed_commitment_sha256,
                )
        # Retain only the most recent trajectory variant to bound peak memory.
        trajectory_cache.clear()
        trajectory_cache[trajectory_cache_key] = trajectories
    if progress_callback is not None:
        progress_callback("trajectory_ready")

    deployment = {}
    for cluster_id, cluster in sorted(cluster_by_id.items()):
        members = cluster.member_service_unit_ids
        trajectories_for_cluster = {
            (unit_id, z_t, plan.target_state_by_unit[unit_id]): trajectories[
                (cluster_id, unit_id, z_t, plan.target_state_by_unit[unit_id])
            ]
            for unit_id in members for z_t in (0, 1)
        }
        deployment.update(generate_direct_zt_deployment_cluster_potentials(
            design=design, cluster_roster=roster,
            interference_cluster_id=cluster_id, member_service_unit_ids=members,
            trajectory_target_state_by_unit={u: plan.target_state_by_unit[u] for u in members},
            trajectories_by_unit_z_t_target=trajectories_for_cluster,
            common_r_fingerprint_by_unit={u: plan.common_r_fingerprint_by_unit[u] for u in members},
            enabled_state_by_unit={u: plan.enabled_state_by_unit[u] for u in members},
            enabled_state_source_ref_by_unit={u: plan.enabled_state_source_ref_by_unit[u] for u in members},
            enabled_state_sha256_by_unit={u: plan.enabled_state_sha256_by_unit[u] for u in members},
            config=plan.deployment_config,
            seed_commitment_sha256=plan.deployment_seed_commitment_sha256,
            cluster_record=cluster_by_id[cluster_id], roster_prevalidated=True,
        ))

    if progress_callback is not None:
        progress_callback("deployment_ready")

    initial_states = {
        (unit_to_cluster[u], u, z_t): plan.initial_functional_state_by_unit[u]
        for u in unit_ids for z_t in (0, 1)
    }
    common_r_by_cluster_unit = {
        (unit_to_cluster[u], u): plan.common_r_fingerprint_by_unit[u] for u in unit_ids
    }
    histories = generate_direct_zt_event_history_potentials(
        world, plan.functional_history_config, roster,
        initial_state_by_cluster_unit_z_t=initial_states,
        common_d2_stage_by_unit=dict(plan.common_d2_stage_by_unit),
        common_r_fingerprint_by_cluster_unit=common_r_by_cluster_unit,
        trajectories_by_cluster_unit_z_t_target=trajectories,
        deployment_outcomes_by_cluster_unit_z_t=deployment,
    )
    if progress_callback is not None:
        progress_callback("event_history_ready")

    truth = compute_direct_zt_vcont_truth(
        design_id=design.design_id, design_version=design.design_version,
        world=world, histories_by_cluster_unit_z_t=histories,
        cluster_roster=roster,
        common_r_fingerprint_by_cluster_unit=common_r_by_cluster_unit,
        grid=plan.interval_grid,
    )
    if progress_callback is not None:
        progress_callback("value_truth_ready")

    attribution = evaluate_direct_zt_value_attribution(
        design=design, truth_bundle=truth, world=world,
        histories_by_cluster_unit_z_t=histories, cluster_roster=roster,
        common_r_fingerprint_by_cluster_unit=common_r_by_cluster_unit,
        grid=plan.interval_grid,
        structural_potentials_by_cluster_unit_z_t=structural,
        reach_potentials_by_cluster_unit_z_t_target=reach,
        trajectories_by_cluster_unit_z_t_target=trajectories,
        deployment_outcomes_by_cluster_unit_z_t=deployment,
        common_d2_stage_by_unit=dict(plan.common_d2_stage_by_unit),
        functional_rules=plan.attribution_rules,
    )
    if progress_callback is not None:
        progress_callback("attribution_ready")

    return DirectZTExperimentRun(
        world, plan.interval_grid, materialization, roster_build, need_pre_z_census,
        parameterization_manifest, accessibility_pairs, structural, reach, trajectories, deployment,
        histories, truth, attribution,
    )


def materialize_direct_zt_assignments(
    *,
    experiment: DirectZTExperimentRun,
    randomization_config: DirectZTRandomizationConfig,
    seed_material: str,
    issuer_hmac_keys: Mapping[str, bytes],
    verification_time: datetime,
) -> tuple[DirectZTClusterAssignment, ...]:
    """Explicit assignment boundary using the source-derived, authenticated roster.

    This operation draws cluster assignments. It must only be invoked after
    the applicable scientific-execution authorization and pre-dispatch gates.
    The potential-chain runner never calls it.
    """
    if verification_time.tzinfo is None:
        raise ContractError("direct Z_T assignment verification time must be timezone-aware")
    if any(value != 0.5 for _, value in randomization_config.probability_by_cluster):
        raise ContractError("primary direct Z_T design requires Bernoulli(0.5) assignment in every cluster")
    if any(value != "UNSTRATIFIED" for _, value in randomization_config.stratum_by_cluster):
        raise ContractError("primary direct Z_T design is unstratified; all cluster labels must be UNSTRATIFIED")
    return generate_direct_zt_cluster_assignments(
        config=randomization_config,
        cluster_roster=experiment.roster_build.roster,
        seed_material=seed_material,
        isolation_evidence_by_ref=dict(experiment.roster_build.evidence_by_ref),
        trusted_isolation_issuers=dict(experiment.roster_build.trusted_issuers),
        issuer_hmac_keys=dict(issuer_hmac_keys),
        isolation_verification_time=verification_time,
        dgp_graph_manifest=experiment.source_materialization.graph,
    )


def estimate_direct_zt_observed_arm(
    *,
    experiment: DirectZTExperimentRun,
    assignments: Sequence[DirectZTClusterAssignment],
    monitor_config: IntervalMonitorConfig,
    observation_seed_material: str,
    weighting_provenance_ref: str,
    observation_bundle_ref: str,
) -> DirectZTObservedRun:
    """Observed-only S3 → restricted q_X weighting → HT boundary.

    Assignments are supplied by the caller. This function never generates
    them and never passes the evaluator truth bundle to the HT estimator.
    """
    world, roster = experiment.world, experiment.roster_build.roster
    roster.validate()
    if (roster.world_id, roster.world_version) != (world.world_id, world.world_version):
        raise ContractError("observed estimator world differs from the source-derived roster")
    cluster_by_unit = {
        unit_id: cluster_id
        for cluster_id, members in roster.cluster_members_by_id.items()
        for unit_id in members
    }
    qx_by_history = {row.history_ref: row.mass for row in world.q_x}
    qx_mass_by_unit = {
        unit.unit_id: qx_by_history[unit.d2_baseline.baseline_history_ref]
        for unit in world.units
    }
    observations = project_direct_zt_assigned_interval_s3_observations(
        histories_by_cluster_unit_z_t=dict(experiment.event_histories),
        assignments=assignments, grid=experiment.interval_grid,
        monitor_config=monitor_config,
        observation_seed_material=observation_seed_material,
    )
    measurement_manifest = (
        monitor_config.measurement_mode, monitor_config.monitor_id,
        monitor_config.monitor_version, monitor_config.joint_kernel_sha256,
        hashlib.sha256(bytes.fromhex(observation_seed_material)).hexdigest(),
        digest(experiment.interval_grid),
    )
    try:
        contributions = build_direct_zt_qx_weighted_observed_cluster_contributions_from_s3(
            q_x_mass_by_unit=qx_mass_by_unit,
            observations_by_unit=observations,
            interference_cluster_id_by_unit=cluster_by_unit,
            assignments=assignments, grid=experiment.interval_grid,
            monitor_config=monitor_config,
            weighting_provenance_ref=weighting_provenance_ref,
            observation_bundle_ref=observation_bundle_ref,
        )
    except DirectZTMeasurementAbstention as exc:
        return DirectZTObservedRun(
            observations, (), None, *measurement_manifest,
            exc.status_code, str(exc),
        )
    estimate = estimate_direct_zt_theta_t_ht(contributions)
    return DirectZTObservedRun(
        observations, contributions, estimate, *measurement_manifest,
        "POINT_IDENTIFIED_UNDER_IDEAL_COMPLETE_S3", None,
    )
