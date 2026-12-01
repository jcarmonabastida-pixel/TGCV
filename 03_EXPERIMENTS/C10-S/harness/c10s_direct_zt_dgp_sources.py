"""DGP-derived direct-Z_T baseline, dependency graph and interference partition.

This module consumes an already materialized SyntheticWorldBundle plus explicit,
versioned direct-Z_T source records. It never infers K1-K6 from D2 fields and
never creates assignments, calibration data or scientific outcomes.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
import hashlib, hmac, inspect, json, math
from typing import Literal, Mapping

from c10s_synthetic_components import ContractError, SyntheticWorldBundle, digest
from c10s_direct_zt_pipeline import (
    PTAU_BASELINE_CONDITION_IDS, DirectZTDesignContract, DirectZTConditionEvidence,
    DirectZTClusterRosterManifest,
    DirectZTInterferenceCluster, DirectZTArmEntitlementEvidence,
    generate_direct_zt_deployment_cluster_potentials,
)
from c10s_direct_zt_isolation_evidence import (
    DGP_GRAPH_SCHEMA,
    DGPInterferenceEdge,
    DGPInterferenceGraphManifest,
    DGPInterferenceNode,
    DGPInterferenceRoute,
    DGPInterferencePartition,
    derive_dgp_interference_partition, verify_direct_zt_roster_isolation, _load as _load_evidence,
)

_RESOURCE_NODE_TYPES = frozenset({
    "RESOURCE", "QUEUE", "OPERATOR", "AGENT", "CHANNEL", "MUTABLE_STATE",
})
_RESOURCE_EDGE_TYPES = frozenset({
    "ALLOCATES_RESOURCE", "USES_RESOURCE", "CONSUMES_RESOURCE",
})

def _aware_time(value: str, label: str) -> datetime:
    try:
        result = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except (TypeError, ValueError) as exc:
        raise ContractError(f"{label} must be an ISO-8601 timestamp") from exc
    if result.tzinfo is None:
        raise ContractError(f"{label} must include a timezone")
    return result.astimezone(timezone.utc)


DIRECT_ZT_GENERATOR_DEPENDENCY_REF = (
    "python-source:TGCV-C10S-DIRECT-ZT-FULL-PIPELINE-DEPENDENCIES-v2"
)
DIRECT_ZT_SHARED_GENERATOR_STATES = (
    "COMMON-REQUEST-ATTEMPT",
    "CLUSTER-TRAJECTORY-COMPLETENESS",
    "CLUSTER-INSTALL",
    "CLUSTER-CONFIGURE",
    "CLUSTER-ACTIVATE",
    "CLUSTER-CONTROLLER-OPERATION",
)


def _validate_and_fingerprint_baseline_population(world: SyntheticWorldBundle) -> str:
    """Validate only X/H0/C_c and q_X anchors; never inspect D2 potentials/conditions."""
    required_identity = (
        getattr(world, "world_id", None), getattr(world, "world_version", None),
        getattr(world, "dgp_id", None), getattr(world, "dgp_version", None),
        getattr(world, "roster_sha256", None),
    )
    if any(not value for value in required_identity):
        raise ContractError("baseline population requires source-world identity and roster fingerprint")
    units = tuple(getattr(world, "units", ()))
    q_x = tuple(getattr(world, "q_x", ()))
    unit_ids = tuple(unit.unit_id for unit in units)
    if not units or len(unit_ids) != len(set(unit_ids)):
        raise ContractError("baseline population requires a nonempty uniquely keyed service-unit roster")
    if len(q_x) != len(units):
        raise ContractError("baseline population q_X must bind exactly one history per service unit")
    baseline_refs = []
    payload = []
    qx_by_history = {row.history_ref: row for row in q_x}
    if len(qx_by_history) != len(q_x):
        raise ContractError("baseline population q_X history references must be unique")
    for unit in units:
        # Only the historical identity anchor is read from D2Baseline. No D2
        # accessibility, authorization, resource, capacity or potential fields
        # enter the direct-Z_T baseline contract.
        baseline = getattr(unit, "d2_baseline", None)
        if baseline is None or baseline.unit_id != unit.unit_id or not baseline.baseline_history_ref:
            raise ContractError("baseline population lacks its stable unit/history identity anchor")
        qx = qx_by_history.get(baseline.baseline_history_ref)
        if qx is None or (qx.x_ref, qx.h0_ref, qx.c_c_ref) != (
            unit.x_ref, unit.h0_ref, unit.c_c_ref
        ):
            raise ContractError("baseline population q_X X/H0/C_c anchors do not match the exact service unit")
        if not unit.x or not unit.h0 or not unit.c_c:
            raise ContractError("baseline population X/H0/C_c values must be materialized")
        if not math.isfinite(qx.mass) or qx.mass <= 0:
            raise ContractError("baseline population q_X masses must be finite and positive")
        baseline_refs.append(baseline.baseline_history_ref)
        payload.append({
            "unit_id": unit.unit_id, "x_ref": unit.x_ref, "h0_ref": unit.h0_ref,
            "c_c_ref": unit.c_c_ref, "x": unit.x, "h0": unit.h0, "c_c": unit.c_c,
            "history_ref": qx.history_ref, "q_x_mass": qx.mass,
        })
    if set(baseline_refs) != set(qx_by_history) or abs(sum(row.mass for row in q_x) - 1.0) > 1e-12:
        raise ContractError("baseline population q_X support must equal the exact service-unit history roster and sum to one")
    return digest(tuple(sorted(payload, key=lambda row: row["unit_id"])))


def direct_zt_generator_dependency_fingerprint() -> tuple[str, str]:
    """Fingerprint the executable source closure for every direct-Z_T stage.

    This is a declared stage-level source manifest, not a proof of every
    transitive Python dependency or a substitute for the DGP graph.
    """
    from c10s_direct_zt_pipeline import (
        evaluate_direct_zt_accessibility_pair,
        build_direct_zt_post_transformational_snapshot,
        build_direct_zt_post_structural_snapshot,
        evaluate_direct_zt_reach, evaluate_direct_zt_trajectory,
        generate_direct_zt_deployment_cluster_potentials,
    )
    from c10s_functional_history import (
        generate_direct_zt_event_history_potentials,
        validate_direct_zt_deployment_pair,
    )
    from c10s_direct_zt_value_bridge import (
        compute_direct_zt_vcont_truth, evaluate_direct_zt_value_attribution,
    )
    from c10s_direct_zt_qx_weighting import (
        project_direct_zt_assigned_interval_s3_observations,
        build_direct_zt_qx_weighted_observed_cluster_contributions_from_s3,
    )
    from c10s_direct_zt_estimator import estimate_direct_zt_theta_t_ht
    from c10s_direct_zt_experiment import (
        run_direct_zt_potential_chain, materialize_direct_zt_assignments,
        estimate_direct_zt_observed_arm, build_direct_zt_dgp_parameterization_manifest,
    )
    from c10s_direct_zt_need_pre_z import build_direct_zt_need_pre_z_census
    from c10s_direct_zt_scenario_grid import (
        build_direct_zt_probability_sensitivity_grid,
        build_direct_zt_joint_boundary_scenarios,
    )
    from c10s_synthetic_components import StructuralReachabilityEngine, adjudicate_intervals
    from theta_a_interval_observation import project_interval_s3

    stages = (
        ("source.materialize", materialize_direct_zt_sources),
        ("need_pre_z.census", build_direct_zt_need_pre_z_census),
        ("scenario_grid.probability_sensitivity", build_direct_zt_probability_sensitivity_grid),
        ("scenario_grid.joint_boundaries", build_direct_zt_joint_boundary_scenarios),
        ("source.roster", build_direct_zt_cluster_roster),
        ("accessibility.p_tau", evaluate_direct_zt_accessibility_pair),
        ("structural.delta_t_acc", build_direct_zt_post_transformational_snapshot),
        ("structural.snapshot", build_direct_zt_post_structural_snapshot),
        ("reach", evaluate_direct_zt_reach),
        ("trajectory", evaluate_direct_zt_trajectory),
        ("deployment", generate_direct_zt_deployment_cluster_potentials),
        ("deployment.pair_validation", validate_direct_zt_deployment_pair),
        ("event_history.b1", generate_direct_zt_event_history_potentials),
        ("b1.adjudication", adjudicate_intervals),
        ("value.truth", compute_direct_zt_vcont_truth),
        ("value.attribution", evaluate_direct_zt_value_attribution),
        ("s3.projection", project_interval_s3),
        ("s3.assigned_arm", project_direct_zt_assigned_interval_s3_observations),
        ("qx.observed_weighting", build_direct_zt_qx_weighted_observed_cluster_contributions_from_s3),
        ("ht.estimator", estimate_direct_zt_theta_t_ht),
        ("reach.engine", StructuralReachabilityEngine.evaluate),
        ("orchestrator.potential_chain", run_direct_zt_potential_chain),
        ("orchestrator.parameterization_manifest", build_direct_zt_dgp_parameterization_manifest),
        ("orchestrator.assignment_boundary", materialize_direct_zt_assignments),
        ("orchestrator.observed_arm", estimate_direct_zt_observed_arm),
    )
    manifest = []
    for stage_id, function in stages:
        source = inspect.getsource(function)
        if not source.strip():
            raise ContractError(f"direct Z_T dependency source is empty for stage {stage_id}")
        manifest.append((stage_id, hashlib.sha256(source.encode("utf-8")).hexdigest()))
    payload = json.dumps(
        manifest, sort_keys=False, separators=(",", ":"),
        ensure_ascii=False, allow_nan=False,
    ).encode("utf-8")
    return DIRECT_ZT_GENERATOR_DEPENDENCY_REF, hashlib.sha256(payload).hexdigest()


@dataclass(frozen=True)
class DirectZTConditionSource:
    """One explicit, pre-assignment K1-K6 source; no D2 alias is accepted."""

    condition_id: str
    state: Literal[0, 1, "?"]
    source_ref: str
    source_sha256: str
    evidence_version: str
    evaluated_at: str

    def validate(self) -> None:
        if self.condition_id not in PTAU_BASELINE_CONDITION_IDS:
            raise ContractError("direct Z_T baseline source must identify one frozen K1-K6 leaf")
        if type(self.state) is bool or self.state not in (0, 1, "?"):
            raise ContractError("K1-K6 source state must be 0, 1 or unresolved")
        if not self.source_ref or not self.evidence_version or not self.evaluated_at:
            raise ContractError("K1-K6 source requires evidence reference, version and evaluation time")
        if len(self.source_sha256) != 64:
            raise ContractError("K1-K6 source requires SHA-256 evidence identity")
        try:
            int(self.source_sha256, 16)
        except ValueError as exc:
            raise ContractError("K1-K6 source digest must be hexadecimal") from exc


@dataclass(frozen=True)
class DirectZTUnitBaselineSource:
    service_unit_id: str
    target_system_id: str
    package_id: str
    package_version: str
    baseline_snapshot_id: str
    baseline_snapshot_at: str
    conditions: tuple[DirectZTConditionSource, ...]

    def validate(self) -> None:
        if not all((self.service_unit_id, self.target_system_id, self.package_id,
                    self.package_version, self.baseline_snapshot_id, self.baseline_snapshot_at)):
            raise ContractError("direct Z_T baseline requires target/package and snapshot identities")
        ids = tuple(row.condition_id for row in self.conditions)
        if ids != PTAU_BASELINE_CONDITION_IDS:
            raise ContractError("direct Z_T baseline must contain K1-K6 exactly once in canonical order")
        for row in self.conditions:
            row.validate()
        baseline_time = _aware_time(self.baseline_snapshot_at, "baseline snapshot time")
        if any(_aware_time(row.evaluated_at, "K1-K6 evidence time") > baseline_time for row in self.conditions):
            raise ContractError("K1-K6 evidence must be evaluated no later than the frozen baseline snapshot")


@dataclass(frozen=True)
class DirectZTResourceSource:
    resource_id: str
    resource_class: str
    node_type: str
    service_unit_ids: tuple[str, ...]
    interference_relevant: bool
    rivality: bool
    evidence_ref: str
    evidence_sha256: str

    def validate(self, service_unit_ids: tuple[str, ...]) -> None:
        if not all((self.resource_id, self.resource_class, self.evidence_ref)):
            raise ContractError("DGP resource source requires identity, class and evidence")
        if self.node_type not in _RESOURCE_NODE_TYPES:
            raise ContractError("unsupported DGP resource node type")
        if (not self.service_unit_ids
                or tuple(sorted(set(self.service_unit_ids))) != self.service_unit_ids
                or not set(self.service_unit_ids).issubset(service_unit_ids)):
            raise ContractError("DGP resource membership must be a sorted subset of the exact q_X support")
        if type(self.interference_relevant) is not bool or type(self.rivality) is not bool:
            raise ContractError("resource interference and rivality must be explicit Booleans")
        if len(self.evidence_sha256) != 64:
            raise ContractError("DGP resource source requires SHA-256 evidence identity")
        try:
            int(self.evidence_sha256, 16)
        except ValueError as exc:
            raise ContractError("DGP resource digest must be hexadecimal") from exc


@dataclass(frozen=True)
class DirectZTOpportunitySource:
    opportunity_id: str
    service_unit_ids: tuple[str, ...]
    created_at: str
    evidence_ref: str
    evidence_sha256: str

    def validate(self, service_unit_ids: tuple[str, ...], baseline_at: str) -> None:
        if not self.opportunity_id or not self.evidence_ref:
            raise ContractError("pre-existing deployment opportunity requires identity and evidence")
        if (not self.service_unit_ids
                or tuple(sorted(set(self.service_unit_ids))) != self.service_unit_ids
                or not set(self.service_unit_ids).issubset(service_unit_ids)):
            raise ContractError("opportunity membership must be a sorted subset of the q_X support")
        if _aware_time(self.created_at, "deployment opportunity creation time") >= _aware_time(baseline_at, "baseline snapshot time"):
            raise ContractError("deployment opportunity must pre-exist the direct-Z_T baseline")
        if len(self.evidence_sha256) != 64:
            raise ContractError("deployment opportunity requires SHA-256 evidence identity")
        try:
            int(self.evidence_sha256, 16)
        except ValueError as exc:
            raise ContractError("opportunity digest must be hexadecimal") from exc


@dataclass(frozen=True)
class DirectZTTransmissionSource:
    edge_id: str
    source_node_id: str
    target_node_id: str
    relation_type: str
    interference_potential: bool | None
    active_from: str
    active_until: str

    def validate(self) -> None:
        if not all((self.edge_id, self.source_node_id, self.target_node_id,
                    self.relation_type, self.active_from, self.active_until)):
            raise ContractError("transmission source requires endpoints, relation and active window")
        if self.source_node_id == self.target_node_id:
            raise ContractError("transmission source cannot be a self-loop")
        if self.interference_potential not in (True, False, None):
            raise ContractError("transmission interference state must be TRUE, FALSE or UNKNOWN")


@dataclass(frozen=True)
class DirectZTSourceCoverage:
    """Explicit source inventory; UNKNOWN/PARTIAL coverage blocks partitioning."""

    node_coverage: Literal["COMPLETE", "PARTIAL", "NONE"]
    edge_coverage: Literal["COMPLETE", "PARTIAL", "NONE"]
    resource_coverage: Literal["COMPLETE", "PARTIAL", "NONE"]
    transmission_coverage: Literal["COMPLETE", "PARTIAL", "NONE"]
    temporal_coverage: Literal["COMPLETE", "PARTIAL", "NONE"]
    route_coverage: Literal["COMPLETE", "PARTIAL", "NONE"]
    generator_dependency_manifest_ref: str
    generator_dependency_manifest_sha256: str

    def validate(self) -> None:
        values = (self.node_coverage, self.edge_coverage, self.resource_coverage,
                  self.transmission_coverage, self.temporal_coverage, self.route_coverage)
        if any(value not in ("COMPLETE", "PARTIAL", "NONE") for value in values):
            raise ContractError("DGP source coverage values are invalid")
        if not self.generator_dependency_manifest_ref:
            raise ContractError("executable Generator dependency inventory is mandatory")
        if len(self.generator_dependency_manifest_sha256) != 64:
            raise ContractError("Generator dependency inventory requires SHA-256")
        try:
            int(self.generator_dependency_manifest_sha256, 16)
        except ValueError as exc:
            raise ContractError("Generator dependency inventory digest must be hexadecimal") from exc


@dataclass(frozen=True)
class DirectZTSourceConfiguration:
    design_id: str
    design_version: str
    universe_version: str
    dgp_id: str
    dgp_version: str
    source_world_dgp_id: str
    source_world_dgp_version: str
    declared_at: str
    randomization_at: str
    interference_window_start: str
    interference_window_end: str
    unit_sources: tuple[DirectZTUnitBaselineSource, ...]
    opportunities: tuple[DirectZTOpportunitySource, ...]
    resources: tuple[DirectZTResourceSource, ...]
    transmissions: tuple[DirectZTTransmissionSource, ...]
    routes: tuple[DGPInterferenceRoute, ...]
    coverage: DirectZTSourceCoverage

    def validate(self, world: SyntheticWorldBundle) -> None:
        _validate_and_fingerprint_baseline_population(world)
        if (self.source_world_dgp_id, self.source_world_dgp_version) != (world.dgp_id, world.dgp_version):
            raise ContractError("direct Z_T baseline population source must bind the exact source-world DGP identity")
        if not self.dgp_id or not self.dgp_version:
            raise ContractError("direct Z_T experiment DGP requires its own independent identity/version")
        if not self.design_id or not self.design_version or not self.universe_version:
            raise ContractError("direct Z_T source configuration requires frozen design and universe identity")
        unit_ids = tuple(sorted(unit.unit_id for unit in world.units))
        source_ids = tuple(sorted(row.service_unit_id for row in self.unit_sources))
        if source_ids != unit_ids or len(source_ids) != len(set(source_ids)):
            raise ContractError("direct Z_T K1-K6 source records must cover the exact world roster")
        for row in self.unit_sources:
            row.validate()
        if len({row.baseline_snapshot_id for row in self.unit_sources}) != 1:
            raise ContractError("all q_X units must bind the same frozen baseline snapshot identity")
        if len({row.baseline_snapshot_at for row in self.unit_sources}) != 1:
            raise ContractError("all q_X units must bind the same baseline snapshot time")
        baseline_at = self.unit_sources[0].baseline_snapshot_at
        declared_at = _aware_time(self.declared_at, "DGP declaration time")
        baseline_time = _aware_time(baseline_at, "baseline snapshot time")
        randomization_at = _aware_time(self.randomization_at, "randomization time")
        window_start = _aware_time(self.interference_window_start, "interference window start")
        window_end = _aware_time(self.interference_window_end, "interference window end")
        if not (declared_at <= baseline_time < randomization_at <= window_start < window_end):
            raise ContractError("direct Z_T source, baseline, randomization and interference-window order is invalid")
        for row in self.opportunities:
            row.validate(unit_ids, baseline_at)
        if not self.opportunities or len({row.opportunity_id for row in self.opportunities}) != len(self.opportunities):
            raise ContractError("pre-existing opportunities must be nonempty and uniquely identified")
        opportunity_members = [unit for row in self.opportunities for unit in row.service_unit_ids]
        if len(opportunity_members) != len(set(opportunity_members)) or tuple(sorted(opportunity_members)) != unit_ids:
            raise ContractError("pre-existing opportunities must partition the exact q_X service-unit support")
        resource_ids = [row.resource_id for row in self.resources]
        if len(resource_ids) != len(set(resource_ids)):
            raise ContractError("DGP resource identities must be unique")
        for row in self.resources:
            row.validate(unit_ids)
        for row in self.transmissions:
            row.validate()
        self.coverage.validate()
        expected_ref, expected_sha = direct_zt_generator_dependency_fingerprint()
        if (self.coverage.generator_dependency_manifest_ref,
                self.coverage.generator_dependency_manifest_sha256) != (expected_ref, expected_sha):
            raise ContractError("source-coverage manifest must fingerprint the exact executable direct Z_T Generator")


@dataclass(frozen=True)
class DirectZTSourceMaterialization:
    world_id: str
    world_version: str
    world_roster_sha256: str
    baseline_population_sha256: str
    q_x_support_sha256: str
    design_id: str
    design_version: str
    universe_version: str
    dgp_id: str
    dgp_version: str
    source_world_dgp_id: str
    source_world_dgp_version: str
    baseline_sources: tuple[DirectZTUnitBaselineSource, ...]
    cluster_k1_k6_evidence: tuple[tuple[str, tuple[DirectZTConditionEvidence, ...]], ...]
    graph: DGPInterferenceGraphManifest
    partition: DGPInterferencePartition
    source_configuration_sha256: str
    source_configuration: DirectZTSourceConfiguration

    def validate(self, world: SyntheticWorldBundle) -> None:
        baseline_population_sha256 = _validate_and_fingerprint_baseline_population(world)
        self.source_configuration.validate(world)
        if self.baseline_population_sha256 != baseline_population_sha256:
            raise ContractError("direct Z_T baseline population fingerprint differs from its X/H0/C_c and q_X source")
        expected_source_sha = digest({
            "source_configuration": self.source_configuration,
            "baseline_population_sha256": self.baseline_population_sha256,
            "world_identity": (self.world_id, self.world_version, self.world_roster_sha256),
            "baseline_sources": self.baseline_sources,
            "cluster_k1_k6_evidence": self.cluster_k1_k6_evidence,
            "graph": self.graph,
            "partition": self.partition,
        })
        if self.source_configuration_sha256 != expected_source_sha:
            raise ContractError("direct Z_T source materialization fingerprint does not match retained contents")
        if (self.dgp_id, self.dgp_version) != (self.graph.dgp_id, self.graph.dgp_version):
            raise ContractError("direct Z_T materialization DGP identity differs from its graph")
        if (self.dgp_id, self.dgp_version) != (
            self.source_configuration.dgp_id, self.source_configuration.dgp_version
        ) or (self.design_id, self.design_version, self.universe_version) != (
            self.source_configuration.design_id, self.source_configuration.design_version,
            self.source_configuration.universe_version,
        ):
            raise ContractError("direct Z_T source configuration and materialization identities differ")
        expected_qx_sha = digest(tuple(sorted(world.q_x, key=lambda row: row.history_ref)))
        if self.q_x_support_sha256 != expected_qx_sha:
            raise ContractError("direct Z_T source materialization q_X digest differs from the baseline population")
        if self.baseline_sources != tuple(sorted(
            self.source_configuration.unit_sources, key=lambda row: row.service_unit_id
        )):
            raise ContractError("direct Z_T materialization K1-K6 sources differ from retained source configuration")
        if (self.source_world_dgp_id, self.source_world_dgp_version) != (
            world.dgp_id, world.dgp_version
        ):
            raise ContractError("direct Z_T materialization source-world DGP identity differs from its baseline population")
        if (self.world_id, self.world_version, self.world_roster_sha256) != (
            world.world_id, world.world_version, world.roster_sha256
        ):
            raise ContractError("direct Z_T materialization is not bound to the exact SyntheticWorldBundle")
        if self.q_x_support_sha256 != self.graph.q_x_support_sha256:
            raise ContractError("direct Z_T graph and source materialization q_X digests differ")
        if self.partition.graph_sha256 != digest(self.graph):
            raise ContractError("direct Z_T partition is not derived from the retained exact graph")
        if self.partition.status != "DGP_GRAPH_PARTITION_DERIVED":
            raise ContractError("direct Z_T source materialization cannot accept unresolved graph partition")
        evidence_by_opportunity = dict(self.cluster_k1_k6_evidence)
        expected_opportunities = {row.opportunity_id for row in self.partition.clusters}
        if set(evidence_by_opportunity) != expected_opportunities:
            raise ContractError("cluster K1-K6 evidence must cover the exact derived opportunity partition")
        for rows in evidence_by_opportunity.values():
            if tuple(row.condition_id for row in rows) != PTAU_BASELINE_CONDITION_IDS:
                raise ContractError("cluster K1-K6 composite evidence must preserve the exact invariant leaf set")
            for row in rows:
                row.validate()

    def k1_k6_for_cluster(self, opportunity_id: str) -> dict[str, tuple[DirectZTConditionEvidence, ...]]:
        evidence = dict(self.cluster_k1_k6_evidence).get(opportunity_id)
        if evidence is None:
            raise ContractError("cluster K1-K6 evidence is absent for the requested opportunity")
        return {"TAU-FOCAL": evidence}


def materialize_direct_zt_sources(
    world: SyntheticWorldBundle,
    config: DirectZTSourceConfiguration,
) -> DirectZTSourceMaterialization:
    """Build K1-K6 provenance, U_G and the interference partition from one source."""
    config.validate(world)
    baseline_population_sha256 = _validate_and_fingerprint_baseline_population(world)
    unit_ids = tuple(sorted(unit.unit_id for unit in world.units))
    q_x_support_sha256 = digest(tuple(sorted(world.q_x, key=lambda row: row.history_ref)))
    baseline = config.unit_sources[0]
    nodes: list[DGPInterferenceNode] = []
    edges: list[DGPInterferenceEdge] = []
    for unit_id in unit_ids:
        nodes.append(DGPInterferenceNode(
            node_id=f"UNIT::{unit_id}", node_type="LOGICAL_SERVICE_UNIT",
            service_unit_id=unit_id,
        ))
    for opportunity in sorted(config.opportunities, key=lambda row: row.opportunity_id):
        # The executable deployment Generator has one cluster-shared request,
        # trajectory-completeness gate and install/configure/activate/controller
        # state. These mutable states are explicit U_G resources.
        for state_id in DIRECT_ZT_SHARED_GENERATOR_STATES:
            state_node_id = f"DGPSTATE::{opportunity.opportunity_id}::{state_id}"
            nodes.append(DGPInterferenceNode(
                node_id=state_node_id, node_type="MUTABLE_STATE",
                resource_class=f"DIRECT_ZT_GENERATOR::{state_id}",
                interference_relevant=True, rivality=True,
            ))
            for unit_id in opportunity.service_unit_ids:
                edges.append(DGPInterferenceEdge(
                    edge_id=f"EDGE::{unit_id}::{state_node_id}",
                    source_node_id=f"UNIT::{unit_id}", target_node_id=state_node_id,
                    relation_type="USES_RESOURCE", resource_allocation=True,
                    active_from=config.interference_window_start,
                    active_until=config.interference_window_end,
                ))
        # Common random numbers correlate paired potential outcomes; they are
        # recorded as a shared immutable input, not treated as interference.
        common_r_node_id = f"COMMON-R::{opportunity.opportunity_id}"
        nodes.append(DGPInterferenceNode(
            node_id=common_r_node_id, node_type="RESOURCE",
            resource_class="DIRECT_ZT_COMMON_RANDOM_STREAM",
            interference_relevant=False, rivality=False,
        ))
        for unit_id in opportunity.service_unit_ids:
            edges.append(DGPInterferenceEdge(
                edge_id=f"EDGE::{unit_id}::{common_r_node_id}",
                source_node_id=f"UNIT::{unit_id}", target_node_id=common_r_node_id,
                relation_type="USES_RESOURCE", resource_allocation=True,
                active_from=config.interference_window_start,
                active_until=config.interference_window_end,
            ))
        node_id = f"OPPORTUNITY::{opportunity.opportunity_id}"
        nodes.append(DGPInterferenceNode(
            node_id=node_id, node_type="DEPLOYMENT_OPPORTUNITY",
            resource_class="DIRECT_ZT_DEPLOYMENT_OPPORTUNITY",
            interference_relevant=True, rivality=True,
            opportunity_id=opportunity.opportunity_id, created_at=opportunity.created_at,
        ))
        for unit_id in opportunity.service_unit_ids:
            edges.append(DGPInterferenceEdge(
                edge_id=f"EDGE::{unit_id}::{opportunity.opportunity_id}",
                source_node_id=f"UNIT::{unit_id}", target_node_id=node_id,
                relation_type="USES_OPPORTUNITY", resource_allocation=True,
                active_from=config.interference_window_start,
                active_until=config.interference_window_end,
            ))
    # Controller-error draws are service-unit-specific, so they are
    # represented explicitly but do not merge otherwise separate units.
    for unit_id in unit_ids:
        error_node_id = f"DGPSTATE::{unit_id}::SERVICE-CONTROLLER-ERROR"
        nodes.append(DGPInterferenceNode(
            node_id=error_node_id, node_type="MUTABLE_STATE",
            resource_class="DIRECT_ZT_GENERATOR::SERVICE-CONTROLLER-ERROR",
            interference_relevant=False, rivality=False,
        ))
        edges.append(DGPInterferenceEdge(
            edge_id=f"EDGE::{unit_id}::{error_node_id}",
            source_node_id=f"UNIT::{unit_id}", target_node_id=error_node_id,
            relation_type="USES_RESOURCE", resource_allocation=True,
            active_from=config.interference_window_start,
            active_until=config.interference_window_end,
        ))
    for resource in sorted(config.resources, key=lambda row: row.resource_id):
        node_id = f"RESOURCE::{resource.resource_id}"
        nodes.append(DGPInterferenceNode(
            node_id=node_id, node_type=resource.node_type,
            resource_class=resource.resource_class,
            interference_relevant=resource.interference_relevant,
            rivality=resource.rivality,
        ))
        for unit_id in resource.service_unit_ids:
            edges.append(DGPInterferenceEdge(
                edge_id=f"EDGE::{unit_id}::{resource.resource_id}",
                source_node_id=f"UNIT::{unit_id}", target_node_id=node_id,
                relation_type="USES_RESOURCE", resource_allocation=True,
                active_from=config.interference_window_start,
                active_until=config.interference_window_end,
            ))
    for row in config.transmissions:
        edges.append(DGPInterferenceEdge(
            edge_id=row.edge_id, source_node_id=row.source_node_id,
            target_node_id=row.target_node_id, relation_type=row.relation_type,
            resource_allocation=False, interference_potential=row.interference_potential,
            active_from=row.active_from, active_until=row.active_until,
        ))
    graph = DGPInterferenceGraphManifest(
        schema=DGP_GRAPH_SCHEMA,
        world_id=world.world_id, world_version=world.world_version,
        dgp_id=config.dgp_id, dgp_version=config.dgp_version,
        service_unit_ids=unit_ids, q_x_support_sha256=q_x_support_sha256,
        declared_at=config.declared_at,
        baseline_snapshot_id=baseline.baseline_snapshot_id,
        baseline_snapshot_at=baseline.baseline_snapshot_at,
        randomization_at=config.randomization_at,
        interference_window_start=config.interference_window_start,
        interference_window_end=config.interference_window_end,
        node_coverage=config.coverage.node_coverage,
        edge_coverage=config.coverage.edge_coverage,
        resource_coverage=config.coverage.resource_coverage,
        transmission_coverage=config.coverage.transmission_coverage,
        temporal_coverage=config.coverage.temporal_coverage,
        route_coverage=config.coverage.route_coverage,
        nodes=tuple(sorted(nodes, key=lambda row: row.node_id)),
        edges=tuple(sorted(edges, key=lambda row: row.edge_id)),
        routes=tuple(config.routes),
    )
    graph.validate()
    partition = derive_dgp_interference_partition(graph)
    source_by_unit = {row.service_unit_id: row for row in config.unit_sources}
    cluster_evidence = []
    for cluster in partition.clusters:
        member_sources = tuple(source_by_unit[unit_id] for unit_id in cluster.member_service_unit_ids)
        identities = {
            (row.target_system_id, row.package_id, row.package_version)
            for row in member_sources
        }
        if len(identities) != 1:
            raise ContractError("all service units sharing one deployment opportunity must bind the same target/package identity")
        rows = []
        for condition_id in PTAU_BASELINE_CONDITION_IDS:
            condition_sources = tuple(
                next(item for item in unit.conditions if item.condition_id == condition_id)
                for unit in member_sources
            )
            states = {item.state for item in condition_sources}
            if len(states) != 1:
                raise ContractError("cluster-level P_tau requires identical K1-K6 truth states across opportunity members")
            rows.append(DirectZTConditionEvidence(
                condition_id=condition_id,
                state=condition_sources[0].state,
                source_ref=f"urn:tgcv:c10s:{config.design_id}:{cluster.opportunity_id}:{condition_id}",
                source_sha256=digest(tuple(
                    (item.source_ref, item.source_sha256, item.evidence_version, item.evaluated_at)
                    for item in condition_sources
                )),
                evidence_version="DIRECT-ZT-CLUSTER-COMPOSITE-v1",
            ))
        cluster_evidence.append((cluster.opportunity_id, tuple(rows)))
    baseline_sources = tuple(sorted(config.unit_sources, key=lambda row: row.service_unit_id))
    cluster_k1_k6_evidence = tuple(cluster_evidence)
    source_sha = digest({
        "source_configuration": config,
        "baseline_population_sha256": baseline_population_sha256,
        "world_identity": (world.world_id, world.world_version, world.roster_sha256),
        "baseline_sources": baseline_sources,
        "cluster_k1_k6_evidence": cluster_k1_k6_evidence,
        "graph": graph,
        "partition": partition,
    })
    result = DirectZTSourceMaterialization(
        world_id=world.world_id, world_version=world.world_version,
        world_roster_sha256=world.roster_sha256,
        baseline_population_sha256=baseline_population_sha256,
        q_x_support_sha256=q_x_support_sha256,
        design_id=config.design_id, design_version=config.design_version,
        universe_version=config.universe_version,
        dgp_id=config.dgp_id, dgp_version=config.dgp_version,
        source_world_dgp_id=world.dgp_id, source_world_dgp_version=world.dgp_version,
        baseline_sources=baseline_sources,
        cluster_k1_k6_evidence=cluster_k1_k6_evidence,
        graph=graph, partition=partition,
        source_configuration_sha256=source_sha,
        source_configuration=config,
    )
    if partition.status != "DGP_GRAPH_PARTITION_DERIVED":
        raise ContractError("DGP-derived interference partition is unresolved; direct Z_T roster cannot be built")
    result.validate(world)
    return result


@dataclass(frozen=True)
class DirectZTRosterBuildResult:
    roster: DirectZTClusterRosterManifest
    evidence_by_ref: Mapping[str, bytes]
    k7_evidence_by_ref: Mapping[str, bytes]
    k7_by_cluster_arm: Mapping[tuple[str, int], DirectZTArmEntitlementEvidence]
    trusted_issuers: Mapping[str, frozenset[str]]
    verification_report: object


def _signed_source_evidence(
    *, ref: str, issuer_id: str, evidence_type: str, subject_id: str,
    issued_at: str, valid_until: str, claims: tuple[str, ...],
    service_unit_ids: tuple[str, ...], opportunity_id: str | None,
    resource_ids: tuple[str, ...], resource_manifest_sha256: str,
    interference_cluster_ids: tuple[str, ...] = (),
    q_x_support_sha256: str | None = None,
    dgp_graph_manifest_sha256: str | None = None,
    issuer_hmac_key: bytes,
) -> bytes:
    doc = {
        "schema": "TGCV-C10S-ISOLATION-EVIDENCE-v2",
        "issuer_id": issuer_id, "evidence_type": evidence_type,
        "subject_id": subject_id, "issued_at": issued_at,
        "valid_until": valid_until, "claims": list(claims),
        "service_unit_ids": list(service_unit_ids),
        "opportunity_id": opportunity_id, "resource_ids": list(resource_ids),
        "resource_manifest_sha256": resource_manifest_sha256,
        "interference_cluster_ids": list(interference_cluster_ids),
        "q_x_support_sha256": q_x_support_sha256,
        "dgp_graph_manifest_sha256": dgp_graph_manifest_sha256,
    }
    payload = json.dumps(doc, sort_keys=True, separators=(",", ":"),
                         ensure_ascii=False, allow_nan=False).encode("utf-8")
    doc["signature_hmac_sha256"] = hmac.new(
        issuer_hmac_key, payload, hashlib.sha256,
    ).hexdigest()
    return json.dumps(doc, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False, allow_nan=False).encode("utf-8")


def build_direct_zt_cluster_roster(
    world: SyntheticWorldBundle,
    materialization: DirectZTSourceMaterialization,
    *,
    issuer_id: str,
    issuer_hmac_key: bytes,
    issued_at: str,
    valid_until: str,
    as_of: datetime,
) -> DirectZTRosterBuildResult:
    """Create and authenticate a roster exclusively from the derived U_G partition.

    The issuer key is an explicit trusted-channel input and is never embedded
    in the returned evidence or materialization. No assignment is generated.
    """
    materialization.validate(world)
    if not issuer_id or not isinstance(issuer_hmac_key, bytes) or len(issuer_hmac_key) < 32:
        raise ContractError("a trusted synthetic DGP issuer and >=32-byte external HMAC key are required")
    if as_of.tzinfo is None:
        raise ContractError("roster evidence verification time must be timezone-aware")
    if not issued_at or not valid_until:
        raise ContractError("roster evidence requires explicit issue and expiry times")
    from datetime import datetime as _datetime
    try:
        issued = _datetime.fromisoformat(issued_at.replace("Z", "+00:00"))
        expires = _datetime.fromisoformat(valid_until.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ContractError("roster evidence issue/expiry times must be ISO-8601") from exc
    now = as_of.astimezone(timezone.utc)
    if issued.tzinfo is None or expires.tzinfo is None or not (
        issued.astimezone(timezone.utc) <= now <= expires.astimezone(timezone.utc)
    ):
        raise ContractError("roster evidence issue/expiry window does not contain verification time")
    graph = materialization.graph
    partition = materialization.partition
    evidence_by_ref: dict[str, bytes] = {}
    k7_evidence_by_ref: dict[str, bytes] = {}
    k7_by_cluster_arm: dict[tuple[str, int], DirectZTArmEntitlementEvidence] = {}
    clusters: list[DirectZTInterferenceCluster] = []
    cluster_ids = tuple(
        f"C10S-DIRECT-ZT-{index:06d}"
        for index, _ in enumerate(partition.clusters, start=1)
    )
    for index, derived in enumerate(partition.clusters):
        cluster_id = cluster_ids[index]
        members = derived.member_service_unit_ids
        opportunity_id = derived.opportunity_id
        membership_ref = f"urn:tgcv:c10s:{materialization.design_id}:{cluster_id}:membership"
        opportunity_ref = f"urn:tgcv:c10s:{materialization.design_id}:{cluster_id}:opportunity"
        membership_raw = _signed_source_evidence(
            ref=membership_ref, issuer_id=issuer_id, evidence_type="CLUSTER_MEMBERSHIP",
            subject_id=cluster_id, issued_at=issued_at, valid_until=valid_until,
            claims=("MEMBERSHIP_COMPLETE",), service_unit_ids=members,
            opportunity_id=opportunity_id, resource_ids=derived.resource_ids,
            resource_manifest_sha256=derived.resource_manifest_sha256,
            issuer_hmac_key=issuer_hmac_key,
        )
        opportunity_raw = _signed_source_evidence(
            ref=opportunity_ref, issuer_id=issuer_id, evidence_type="DEPLOYMENT_OPPORTUNITY",
            subject_id=cluster_id, issued_at=issued_at, valid_until=valid_until,
            claims=("PREEXISTING_OPPORTUNITY", "OWNER_EXCLUSIVE_TO_CLUSTER"),
            service_unit_ids=members, opportunity_id=opportunity_id,
            resource_ids=derived.resource_ids,
            resource_manifest_sha256=derived.resource_manifest_sha256,
            issuer_hmac_key=issuer_hmac_key,
        )
        evidence_by_ref[membership_ref] = membership_raw
        evidence_by_ref[opportunity_ref] = opportunity_raw
        singleton_ref = None
        singleton_sha = None
        if len(members) == 1:
            singleton_ref = f"urn:tgcv:c10s:{materialization.design_id}:{cluster_id}:singleton"
            singleton_raw = _signed_source_evidence(
                ref=singleton_ref, issuer_id=issuer_id,
                evidence_type="SINGLETON_NON_RIVALITY", subject_id=cluster_id,
                issued_at=issued_at, valid_until=valid_until,
                claims=("NON_RIVAL", "NO_SPILLOVER"), service_unit_ids=members,
                opportunity_id=opportunity_id, resource_ids=derived.resource_ids,
                resource_manifest_sha256=derived.resource_manifest_sha256,
                issuer_hmac_key=issuer_hmac_key,
            )
            evidence_by_ref[singleton_ref] = singleton_raw
            singleton_sha = hashlib.sha256(singleton_raw).hexdigest()
        registry_ref = f"urn:tgcv:c10s:{materialization.design_id}:{cluster_id}:k7-registry"
        registry_raw = _signed_source_evidence(
            ref=registry_ref, issuer_id=issuer_id,
            evidence_type="K7_ENTITLEMENT_REGISTRY", subject_id=cluster_id,
            issued_at=issued_at, valid_until=valid_until,
            claims=("REGISTRY_SNAPSHOT_COMPLETE", "PREEXISTING_OPPORTUNITY"),
            service_unit_ids=members, opportunity_id=opportunity_id,
            resource_ids=(), resource_manifest_sha256=derived.resource_manifest_sha256,
            issuer_hmac_key=issuer_hmac_key,
        )
        k7_evidence_by_ref[registry_ref] = registry_raw
        for arm in (0, 1):
            token_id = (
                f"TOKEN:{materialization.design_id}:{cluster_id}:TAU-FOCAL"
                if arm == 1 else None
            )
            k7_ref = f"urn:tgcv:c10s:{materialization.design_id}:{cluster_id}:k7-arm-{arm}"
            k7_raw = _signed_source_evidence(
                ref=k7_ref, issuer_id=issuer_id,
                evidence_type="K7_ENTITLEMENT_REGISTRY",
                subject_id=cluster_id, issued_at=issued_at, valid_until=valid_until,
                claims=(("ENTITLEMENT_ABSENCE_CONFIRMED",) if arm == 0 else
                        ("SCOPED_CLAIM_ENTITLEMENT_VALID", "NON_TRANSFERABLE", "RESOURCE_NEUTRAL")),
                service_unit_ids=members, opportunity_id=opportunity_id,
                resource_ids=(), resource_manifest_sha256=derived.resource_manifest_sha256,
                issuer_hmac_key=issuer_hmac_key,
            )
            k7_evidence_by_ref[k7_ref] = k7_raw
            k7_by_cluster_arm[(cluster_id, arm)] = DirectZTArmEntitlementEvidence(
                design_id=materialization.design_id,
                design_version=materialization.design_version,
                interference_cluster_id=cluster_id,
                transformation_id="TAU-FOCAL",
                potential_arm=arm,
                opportunity_id=opportunity_id,
                opportunity_owner_cluster_id=cluster_id,
                status="ABSENT_CONFIRMED" if arm == 0 else "PRESENT_VALID",
                registry_complete=True,
                registry_snapshot_ref=registry_ref,
                evidence_ref=k7_ref,
                evidence_sha256=hashlib.sha256(k7_raw).hexdigest(),
                token_id=token_id,
                preexisting_opportunity=True,
                scope_matches=True if arm == 1 else None,
                token_not_expired=True if arm == 1 else None,
                issuer_authorized=True if arm == 1 else None,
                claim_only_scope=True if arm == 1 else None,
                non_transferable=True if arm == 1 else None,
            )
        clusters.append(DirectZTInterferenceCluster(
            interference_cluster_id=cluster_id,
            member_service_unit_ids=members,
            opportunity_id=opportunity_id,
            opportunity_owner_cluster_id=cluster_id,
            resource_manifest_sha256=derived.resource_manifest_sha256,
            membership_evidence_ref=membership_ref,
            membership_evidence_sha256=hashlib.sha256(membership_raw).hexdigest(),
            opportunity_evidence_ref=opportunity_ref,
            opportunity_evidence_sha256=hashlib.sha256(opportunity_raw).hexdigest(),
            singleton_non_rivality_evidence_ref=singleton_ref,
            singleton_non_rivality_evidence_sha256=singleton_sha,
        ))
    isolation_ref = f"urn:tgcv:c10s:{materialization.design_id}:cross-cluster-isolation"
    isolation_raw = _signed_source_evidence(
        ref=isolation_ref, issuer_id=issuer_id, evidence_type="CROSS_CLUSTER_ISOLATION",
        subject_id=materialization.design_id, issued_at=issued_at, valid_until=valid_until,
        claims=("NO_CROSS_CLUSTER_INTERFERENCE", "RESOURCE_ALLOCATION_INVARIANT"),
        service_unit_ids=tuple(sorted(unit.unit_id for unit in world.units)),
        opportunity_id=None, resource_ids=(), 
        resource_manifest_sha256=partition.resource_allocation_manifest_sha256,
        interference_cluster_ids=tuple(sorted(cluster_ids)),
        q_x_support_sha256=materialization.q_x_support_sha256,
        dgp_graph_manifest_sha256=partition.graph_sha256,
        issuer_hmac_key=issuer_hmac_key,
    )
    evidence_by_ref[isolation_ref] = isolation_raw
    roster = DirectZTClusterRosterManifest(
        design_id=materialization.design_id, design_version=materialization.design_version,
        world_id=world.world_id, world_version=world.world_version,
        dgp_id=materialization.dgp_id, dgp_version=materialization.dgp_version,
        service_unit_ids=tuple(sorted(unit.unit_id for unit in world.units)),
        clusters=tuple(clusters),
        q_x_support_sha256=materialization.q_x_support_sha256,
        resource_allocation_manifest_sha256=partition.resource_allocation_manifest_sha256,
        dgp_graph_manifest_sha256=partition.graph_sha256,
        cross_cluster_isolation_status="ESTABLISHED",
        cross_cluster_isolation_verification_ref=isolation_ref,
        cross_cluster_isolation_verification_sha256=hashlib.sha256(isolation_raw).hexdigest(),
    )
    trusted_issuers = {
        issuer_id: frozenset({
            "CLUSTER_MEMBERSHIP", "DEPLOYMENT_OPPORTUNITY",
            "SINGLETON_NON_RIVALITY", "CROSS_CLUSTER_ISOLATION",
            "K7_ENTITLEMENT_REGISTRY",
        })
    }
    report = verify_direct_zt_roster_isolation(
        roster, evidence_by_ref=evidence_by_ref,
        trusted_issuers=trusted_issuers,
        issuer_hmac_keys={issuer_id: issuer_hmac_key},
        as_of=as_of, dgp_graph_manifest=graph,
    )
    if report.status != "DGP_GRAPH_PARTITION_AND_SIGNED_DECLARATIONS_MATCHED":
        raise ContractError("direct Z_T roster evidence verification did not establish the derived partition")
    for cluster in roster.clusters:
        registry_ref = f"urn:tgcv:c10s:{materialization.design_id}:{cluster.interference_cluster_id}:k7-registry"
        registry = _load_evidence(
            registry_ref, hashlib.sha256(k7_evidence_by_ref[registry_ref]).hexdigest(),
            k7_evidence_by_ref, trusted_issuers, {issuer_id: issuer_hmac_key}, as_of,
        )
        if (registry.evidence_type, registry.subject_id, registry.opportunity_id) != (
            "K7_ENTITLEMENT_REGISTRY", cluster.interference_cluster_id, cluster.opportunity_id
        ) or "REGISTRY_SNAPSHOT_COMPLETE" not in registry.claims:
            raise ContractError("K7 registry snapshot does not authenticate the exact pre-existing opportunity")
        for arm in (0, 1):
            record = k7_by_cluster_arm[(cluster.interference_cluster_id, arm)]
            record.validate(
                DirectZTDesignContract(
                    roster.design_id, roster.design_version, materialization.universe_version,
                    ("TAU-FOCAL",), PTAU_BASELINE_CONDITION_IDS,
                ), cluster.interference_cluster_id, arm,
            )
            signed = _load_evidence(
                record.evidence_ref, record.evidence_sha256, k7_evidence_by_ref,
                trusted_issuers, {issuer_id: issuer_hmac_key}, as_of,
            )
            expected_claim = "ENTITLEMENT_ABSENCE_CONFIRMED" if arm == 0 else "SCOPED_CLAIM_ENTITLEMENT_VALID"
            if (signed.evidence_type, signed.subject_id, signed.opportunity_id) != (
                "K7_ENTITLEMENT_REGISTRY", cluster.interference_cluster_id, cluster.opportunity_id
            ) or expected_claim not in signed.claims:
                raise ContractError("paired K7 evidence does not authenticate the exact potential entitlement state")
    return DirectZTRosterBuildResult(
        roster, evidence_by_ref, k7_evidence_by_ref, k7_by_cluster_arm,
        trusted_issuers, report,
    )
