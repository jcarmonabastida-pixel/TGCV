"""Direct cluster-randomized Z_T structural/accessibility pipeline.

This module defines a distinct Z_T identity. It does not alias D2-Z or g_A,
does not generate assignments, and does not run a scientific experiment.
"""
from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Literal, Sequence

from c10s_functional_history import DirectZTTrajectoryPotential
from c10s_synthetic_components import (
    ContractError,
    D2ReachGenerationConfig,
    D2TrajectoryGenerationConfig,
    EvidenceStateSnapshot,
    ReachabilityResult,
    StructuralReachabilityEngine,
    StructuralRoute,
    StructuralSnapshot,
    TransformationalDelta,
    TransformationalDeltaEngine,
    TransformationalStateSnapshot,
    _dgp_uniform,
)


@dataclass(frozen=True)
class DirectZTClusterAssignment:
    """Observed assignment at the deployment-opportunity interference-cluster level."""

    design_id: str
    design_version: str
    replicate_id: str
    interference_cluster_id: str
    member_service_unit_ids: tuple[str, ...]
    z_t: int
    p_c: float
    stratum_id: str

    def validate(self) -> None:
        if not all((self.design_id, self.design_version, self.replicate_id,
                    self.interference_cluster_id, self.stratum_id)):
            raise ContractError("direct Z_T assignment requires complete design, replicate, cluster and stratum identity")
        if not self.member_service_unit_ids or any(not item for item in self.member_service_unit_ids):
            raise ContractError("direct Z_T assignment requires nonempty cluster membership")
        if len(set(self.member_service_unit_ids)) != len(self.member_service_unit_ids):
            raise ContractError("direct Z_T cluster membership must be unique")
        if self.z_t not in (0, 1):
            raise ContractError("direct Z_T cluster assignment must be 0 or 1")
        if not math.isfinite(self.p_c) or not 0 < self.p_c < 1:
            raise ContractError("direct Z_T cluster assignment probability must satisfy 0 < p_c < 1")


@dataclass(frozen=True)
class DirectZTDesignContract:
    """Frozen scope inputs for an independently defined bounded U_tau and P_tau."""

    design_id: str
    design_version: str
    universe_version: str
    u_tau: tuple[str, ...]
    required_condition_ids: tuple[str, ...]

    def validate(self) -> None:
        if not all((self.design_id, self.design_version, self.universe_version)):
            raise ContractError("direct Z_T design and universe versions are mandatory")
        if not self.u_tau or any(not item for item in self.u_tau):
            raise ContractError("U_tau must be nonempty and explicitly enumerable")
        if len(set(self.u_tau)) != len(self.u_tau):
            raise ContractError("U_tau transformation identities must be unique")
        if not self.required_condition_ids or any(not item for item in self.required_condition_ids):
            raise ContractError("P_tau requires a nonempty frozen condition set")
        if len(set(self.required_condition_ids)) != len(self.required_condition_ids):
            raise ContractError("P_tau condition identities must be unique")


@dataclass(frozen=True)
class DirectZTConditionEvidence:
    condition_id: str
    state: Literal[0, 1, "?"]
    source_ref: str
    source_sha256: str
    evidence_version: str

    def validate(self) -> None:
        if not all((self.condition_id, self.source_ref, self.source_sha256, self.evidence_version)):
            raise ContractError("P_tau condition evidence requires source and version provenance")
        if self.state not in (0, 1, "?") or isinstance(self.state, bool):
            raise ContractError("P_tau condition evidence state must be 0, 1 or ?")


@dataclass(frozen=True)
class DirectZTPredicateResult:
    transformation_id: str
    predicate_state: int | None
    status: Literal["ESTABLISHED_TRUE", "ESTABLISHED_FALSE", "UNRESOLVED"]
    evidence_refs: tuple[str, ...]

    def validate(self) -> None:
        if not self.transformation_id or not self.evidence_refs:
            raise ContractError("P_tau result requires transformation and evidence identity")
        if self.status == "ESTABLISHED_TRUE" and self.predicate_state != 1:
            raise ContractError("ESTABLISHED_TRUE P_tau must have binary value 1")
        if self.status == "ESTABLISHED_FALSE" and self.predicate_state != 0:
            raise ContractError("ESTABLISHED_FALSE P_tau must have binary value 0")
        if self.status == "UNRESOLVED" and self.predicate_state is not None:
            raise ContractError("UNRESOLVED P_tau cannot be coerced to binary 0 or 1")


@dataclass(frozen=True)
class DirectZTAccessibilityResult:
    design_id: str
    design_version: str
    universe_version: str
    predicate_results: tuple[DirectZTPredicateResult, ...]
    t_acc: tuple[str, ...] | None
    unresolved_transformations: tuple[str, ...]

    @property
    def identified(self) -> bool:
        return not self.unresolved_transformations

    def validate(self, design: DirectZTDesignContract) -> None:
        design.validate()
        if (self.design_id, self.design_version, self.universe_version) != (
            design.design_id, design.design_version, design.universe_version
        ):
            raise ContractError("T_acc result identity differs from direct Z_T design")
        results = {row.transformation_id: row for row in self.predicate_results}
        if set(results) != set(design.u_tau) or len(results) != len(self.predicate_results):
            raise ContractError("P_tau results must cover the exact bounded U_tau")
        for row in self.predicate_results:
            row.validate()
        unresolved = tuple(sorted(
            row.transformation_id for row in self.predicate_results
            if row.status == "UNRESOLVED"
        ))
        if tuple(sorted(self.unresolved_transformations)) != unresolved:
            raise ContractError("unresolved P_tau list differs from predicate evidence")
        if unresolved and self.t_acc is not None:
            raise ContractError("T_acc cannot be represented as a complete set while P_tau is unresolved")
        if not unresolved:
            expected = tuple(sorted(
                row.transformation_id for row in self.predicate_results
                if row.predicate_state == 1
            ))
            if self.t_acc != expected:
                raise ContractError("T_acc membership does not equal U_tau filtered by P_tau=1")


def evaluate_direct_zt_accessibility(
    design: DirectZTDesignContract,
    evidence_by_transformation: dict[str, tuple[DirectZTConditionEvidence, ...]],
) -> DirectZTAccessibilityResult:
    """Evaluate P_tau ex ante; unknown evidence remains unresolved, never false."""
    design.validate()
    if set(evidence_by_transformation) != set(design.u_tau):
        raise ContractError("P_tau evidence must cover the exact bounded U_tau")
    results = []
    for transformation_id in design.u_tau:
        rows = evidence_by_transformation[transformation_id]
        mapping = {row.condition_id: row for row in rows}
        if len(mapping) != len(rows) or set(mapping) != set(design.required_condition_ids):
            raise ContractError("P_tau evidence must cover every frozen condition exactly once")
        for row in rows:
            row.validate()
        ordered = tuple(mapping[key] for key in design.required_condition_ids)
        refs = tuple(row.source_ref for row in ordered)
        if any(row.state == "?" for row in ordered):
            results.append(DirectZTPredicateResult(
                transformation_id, None, "UNRESOLVED", refs,
            ))
        else:
            value = int(all(row.state == 1 for row in ordered))
            results.append(DirectZTPredicateResult(
                transformation_id, value,
                "ESTABLISHED_TRUE" if value == 1 else "ESTABLISHED_FALSE",
                refs,
            ))
    unresolved = tuple(sorted(
        row.transformation_id for row in results if row.status == "UNRESOLVED"
    ))
    result = DirectZTAccessibilityResult(
        design.design_id, design.design_version, design.universe_version,
        tuple(results),
        None if unresolved else tuple(sorted(
            row.transformation_id for row in results if row.predicate_state == 1
        )),
        unresolved,
    )
    result.validate(design)
    return result


@dataclass(frozen=True)
class DirectZTPotentialKey:
    design_id: str
    design_version: str
    interference_cluster_id: str
    service_unit_id: str
    z_t: int
    target_state: str
    common_r_fingerprint: str

    def validate(self) -> None:
        if not all((self.design_id, self.design_version, self.interference_cluster_id,
                    self.service_unit_id, self.target_state, self.common_r_fingerprint)):
            raise ContractError("direct Z_T potential key requires complete identity and common-R fingerprint")
        if self.z_t not in (0, 1):
            raise ContractError("direct Z_T potential arm must be 0 or 1")


def evaluate_direct_zt_structural_delta(
    baseline: TransformationalStateSnapshot,
    post: TransformationalStateSnapshot,
    *,
    identity_matches=(),
    evidence_baseline: EvidenceStateSnapshot,
    evidence_post: EvidenceStateSnapshot,
) -> TransformationalDelta:
    """Reuse the shared atom-delta engine under a distinct Z_T potential axis."""
    baseline.validate()
    post.validate()
    if baseline.potential_axis != "Z_T" or post.potential_axis != "Z_T":
        raise ContractError("direct Z_T structural delta requires the Z_T potential axis")
    if baseline.potential_z != post.potential_z:
        raise ContractError("direct Z_T baseline/post snapshots must bind the same potential arm")
    return TransformationalDeltaEngine().evaluate(
        baseline, post, identity_matches=identity_matches,
        evidence_baseline=evidence_baseline, evidence_post=evidence_post,
    )


@dataclass(frozen=True)
class DirectZTReachPotential:
    key: DirectZTPotentialKey
    snapshot_id: str
    reach: ReachabilityResult

    def validate(self, snapshot: StructuralSnapshot) -> None:
        self.key.validate()
        snapshot.validate()
        if snapshot.potential_axis != "Z_T" or snapshot.potential_z != self.key.z_t:
            raise ContractError("direct Z_T Reach snapshot does not match its potential key")
        if snapshot.unit_id != self.key.service_unit_id or snapshot.snapshot_id != self.snapshot_id:
            raise ContractError("direct Z_T Reach snapshot identity differs from potential key")
        self.reach.validate()
        if self.reach.snapshot_id != snapshot.snapshot_id:
            raise ContractError("direct Z_T Reach result belongs to a different structural snapshot")


def evaluate_direct_zt_reach(
    key: DirectZTPotentialKey,
    snapshot: StructuralSnapshot,
    routes: Sequence[StructuralRoute],
    *,
    enumeration_complete: bool,
    search_truncated: bool = False,
    target_states: Sequence[str] = (),
) -> DirectZTReachPotential:
    """Evaluate direct-Z_T Reach using the shared structural route engine."""
    key.validate()
    snapshot.validate()
    if snapshot.potential_axis != "Z_T" or snapshot.potential_z != key.z_t:
        raise ContractError("direct Z_T Reach requires a matching Z_T structural snapshot")
    if snapshot.unit_id != key.service_unit_id:
        raise ContractError("direct Z_T Reach service-unit identity mismatch")
    result = StructuralReachabilityEngine().evaluate(
        snapshot, routes, enumeration_complete=enumeration_complete,
        search_truncated=search_truncated, target_states=target_states,
    )
    potential = DirectZTReachPotential(key, snapshot.snapshot_id, result)
    potential.validate(snapshot)
    return potential


def evaluate_direct_zt_trajectory(
    *,
    key: DirectZTPotentialKey,
    reach_potential: DirectZTReachPotential,
    snapshot: StructuralSnapshot,
    reach_config: D2ReachGenerationConfig,
    trajectory_config: D2TrajectoryGenerationConfig,
    seed_commitment_sha256: str,
) -> DirectZTTrajectoryPotential:
    """Generate a Z_T trajectory using paired common draws, without implying execution."""
    key.validate()
    reach_potential.validate(snapshot)
    reach_config.validate()
    trajectory_config.validate(reach_config)
    if not seed_commitment_sha256:
        raise ContractError("direct Z_T trajectory requires a seed commitment")
    if reach_potential.key != key:
        raise ContractError("direct Z_T Reach and trajectory potential keys differ")
    if set(dict(reach_potential.reach.target_states)) != set(reach_config.target_states):
        raise ContractError("direct Z_T Reach target universe differs from trajectory route config")
    target = key.target_state
    if target not in reach_config.target_states:
        raise ContractError("direct Z_T trajectory target is outside the frozen route universe")

    selection_probability = dict(trajectory_config.selection_probability_by_target)
    route_weights = dict(trajectory_config.route_selection_weight)
    route_execution = dict(trajectory_config.route_execution_probability)
    step_execution = dict(trajectory_config.step_execution_probability)
    target_reach = dict(reach_potential.reach.target_states)[target]
    candidates = [
        row for row in reach_potential.reach.route_evaluations
        if row.target_state == target
    ]
    confirmed = [row for row in candidates if row.route_state == 1]
    unknown = [row for row in candidates if row.route_state == "?"]
    common = (
        key.design_id, trajectory_config.randomization_salt,
        key.interference_cluster_id, key.service_unit_id, target,
    )
    if confirmed:
        total_weight = sum(route_weights[row.route_id] for row in confirmed)
        draw = _dgp_uniform(seed_commitment_sha256, *common, "selection-route")
        cumulative = 0.0
        selected = confirmed[-1]
        for candidate in sorted(confirmed, key=lambda row: row.route_id):
            cumulative += route_weights[candidate.route_id] / total_weight
            if draw < cumulative:
                selected = candidate
                break
        selected_flag = (
            _dgp_uniform(seed_commitment_sha256, *common, "selection")
            < selection_probability[target]
        )
        if not selected_flag:
            result = DirectZTTrajectoryPotential(
                key.design_id, key.design_version, key.interference_cluster_id,
                key.service_unit_id, key.z_t, target, target_reach, 0, None, 0,
                "NOT_SELECTED",
            )
        else:
            route_template = next(
                route for route in reach_config.route_templates
                if route.route_id == selected.route_id
            )
            if _dgp_uniform(
                seed_commitment_sha256, *common, selected.route_id, "route-execution"
            ) >= route_execution[selected.route_id]:
                result = DirectZTTrajectoryPotential(
                    key.design_id, key.design_version, key.interference_cluster_id,
                    key.service_unit_id, key.z_t, target, target_reach, 1,
                    selected.route_id, 0, "EXECUTION_FAILED",
                )
            else:
                executed = []
                failed = False
                for index, step in enumerate(route_template.steps):
                    success = _dgp_uniform(
                        seed_commitment_sha256, *common, selected.route_id, index,
                        step.transformation_id, "step-execution",
                    ) < step_execution[step.transformation_id]
                    if not success:
                        failed = True
                        break
                    executed.append(step.transformation_id)
                if failed:
                    status = "PARTIAL" if executed else "EXECUTION_FAILED"
                    execution_state = 0
                else:
                    status = "COMPLETED"
                    execution_state = 1
                result = DirectZTTrajectoryPotential(
                    key.design_id, key.design_version, key.interference_cluster_id,
                    key.service_unit_id, key.z_t, target, target_reach, 1,
                    selected.route_id, execution_state, status,
                )
    elif target_reach == 0 and not unknown:
        result = DirectZTTrajectoryPotential(
            key.design_id, key.design_version, key.interference_cluster_id,
            key.service_unit_id, key.z_t, target, 0, 0, None, 0, "NOT_REACHABLE",
        )
    elif target_reach == "?":
        result = DirectZTTrajectoryPotential(
            key.design_id, key.design_version, key.interference_cluster_id,
            key.service_unit_id, key.z_t, target, "?", "?", None, "?", "UNKNOWN",
        )
    else:
        raise ContractError("Reach=1 requires at least one confirmed direct Z_T route")
    result.validate()
    return result
