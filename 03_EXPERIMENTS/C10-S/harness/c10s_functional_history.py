"""Explicit functional DGP bridge from D2/g_A/trajectory mechanisms to EventHistory.

No accessibility-to-admission equivalence is built in. Every state transition
requires a versioned rule authored in FunctionalHistoryDGPConfig.
"""
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import Literal, Sequence

from c10s_synthetic_components import (
    ContractError, D2PotentialStage, EventHistory, EventHistoryGenerationSpec,
    FunctionalState, FunctionalStateChange, JointPolicyHistory, RCommonPairCertificate,
    SyntheticWorldBundle, Vector4, D2PotentialTrajectory, digest, generate_event_history,
)

Source = Literal["D2", "G_A", "G_M", "TRAJECTORY", "DEPLOYMENT"]


@dataclass(frozen=True)
class DirectZTTrajectoryPotential:
    """Trajectory outcome keyed to the direct cluster-level Z_T potential."""

    design_id: str
    design_version: str
    interference_cluster_id: str
    cluster_membership_digest: str
    cluster_roster_sha256: str
    unit_id: str
    z_t: int
    target_state: str
    common_r_fingerprint: str
    reach_state: Literal[0, 1, "?"]
    selection_state: Literal[0, 1, "?"]
    selected_route_id: str | None
    execution_state: Literal[0, 1, "?"]
    trajectory_status: Literal[
        "COMPLETED", "PARTIAL", "NOT_SELECTED", "EXECUTION_FAILED",
        "NOT_REACHABLE", "UNKNOWN",
    ]

    def validate(self) -> None:
        if not all((self.design_id, self.design_version, self.interference_cluster_id,
                    self.unit_id, self.target_state)):
            raise ContractError("direct Z_T trajectory requires complete design, cluster, unit and target identity")
        if (len(self.common_r_fingerprint) != 64
                or any(char not in "0123456789abcdef" for char in self.common_r_fingerprint)
                or len(self.cluster_membership_digest) != 64
                or any(char not in "0123456789abcdef" for char in self.cluster_membership_digest)
                or len(self.cluster_roster_sha256) != 64
                or any(char not in "0123456789abcdef" for char in self.cluster_roster_sha256)):
            raise ContractError("direct Z_T trajectory requires R_common, cluster-membership and cluster-roster SHA-256 identities")
        if self.z_t not in (0, 1):
            raise ContractError("direct Z_T trajectory arm must be 0 or 1")
        for value in (self.reach_state, self.selection_state, self.execution_state):
            if value not in (0, 1, "?") or isinstance(value, bool):
                raise ContractError("direct Z_T trajectory states must be 0, 1 or ?")
        if self.selection_state == 1 and not self.selected_route_id:
            raise ContractError("selected direct Z_T trajectory must identify its route")
        if self.selection_state != 1 and self.selected_route_id is not None:
            raise ContractError("unselected/unknown direct Z_T trajectory cannot identify a route")
        if self.trajectory_status == "COMPLETED" and self.execution_state != 1:
            raise ContractError("completed direct Z_T trajectory requires successful execution")
        if self.trajectory_status == "PARTIAL" and self.execution_state != 0:
            raise ContractError("partial direct Z_T trajectory requires failed execution")
        if self.trajectory_status in ("NOT_SELECTED", "EXECUTION_FAILED", "NOT_REACHABLE", "UNKNOWN") and self.execution_state == 1:
            raise ContractError("non-completed direct Z_T trajectory cannot claim successful execution")

    @property
    def potential_id(self) -> str:
        return digest((
            self.design_id, self.design_version, self.interference_cluster_id,
            self.cluster_membership_digest, self.cluster_roster_sha256,
            self.unit_id, self.z_t, self.target_state, self.common_r_fingerprint,
        ))


@dataclass(frozen=True)
class DirectZTDeploymentRealizationPotential:
    """Downstream claim/install/configure/activate/controller potential."""

    design_id: str
    design_version: str
    interference_cluster_id: str
    cluster_membership_digest: str
    cluster_roster_sha256: str
    unit_id: str
    z_t: int
    common_r_fingerprint: str
    trajectory_target_state: str
    trajectory_potential_id: str
    trajectory_status: str
    claim_schedule_id: str
    claim_schedule_version: str
    scheduled_request_id: str
    scheduled_opportunity_time: Decimal
    attempt_initiated: bool
    actual_attempt_id: str | None
    actual_attempt_time: Decimal | None
    claim_decision_state: Literal[
        "ACCEPTED", "REJECTED_NO_ENTITLEMENT", "NOT_ATTEMPTED", "UNKNOWN"
    ]
    controller_scheduled_time: Decimal
    enabled_state_at_controller_time: bool
    enabled_state_source_ref: str
    enabled_state_sha256: str
    installation_state: Literal["SUCCESS", "FAILED", "NOT_ATTEMPTED", "UNKNOWN"]
    configuration_state: Literal["SUCCESS", "FAILED", "NOT_ATTEMPTED", "UNKNOWN"]
    activation_state: Literal["SUCCESS", "FAILED", "NOT_ATTEMPTED", "UNKNOWN"]
    controller_state: Literal["OPERATIONAL", "FAILED", "NOT_ACTIVATED", "UNKNOWN"]
    controller_event_id: str | None
    controller_event_time: Decimal | None
    controller_output: Literal["ADMIT", "NO_ADMISSION"] | None

    def validate(self) -> None:
        if not all((self.design_id, self.design_version, self.interference_cluster_id,
                    self.unit_id, self.trajectory_target_state, self.trajectory_potential_id,
                    self.claim_schedule_id, self.claim_schedule_version, self.scheduled_request_id)):
            raise ContractError("direct Z_T deployment realization identity/schedule is incomplete")
        if self.z_t not in (0, 1):
            raise ContractError("direct Z_T deployment potential arm must be 0 or 1")
        if (len(self.common_r_fingerprint) != 64
                or any(char not in "0123456789abcdef" for char in self.common_r_fingerprint)
                or len(self.cluster_membership_digest) != 64
                or any(char not in "0123456789abcdef" for char in self.cluster_membership_digest)
                or len(self.cluster_roster_sha256) != 64
                or any(char not in "0123456789abcdef" for char in self.cluster_roster_sha256)):
            raise ContractError("deployment realization requires R_common, cluster-membership and cluster-roster SHA-256 identities")
        if not isinstance(self.scheduled_opportunity_time, Decimal):
            raise ContractError("scheduled deployment opportunity time must be Decimal")
        if (not isinstance(self.controller_scheduled_time, Decimal)
                or self.controller_scheduled_time < self.scheduled_opportunity_time):
            raise ContractError("controller read schedule must be Decimal and cannot precede the deployment opportunity")
        if type(self.enabled_state_at_controller_time) is not bool:
            raise ContractError("controller must retain the independent ENABLED state as explicit Boolean input")
        if not self.enabled_state_source_ref or (
            len(self.enabled_state_sha256) != 64
            or any(char not in "0123456789abcdef" for char in self.enabled_state_sha256)
        ):
            raise ContractError("controller ENABLED input requires immutable evidence provenance")
        if type(self.attempt_initiated) is not bool:
            raise ContractError("attempt_initiated must be explicit Boolean")
        if self.trajectory_status not in (
            "COMPLETED", "PARTIAL", "NOT_SELECTED", "EXECUTION_FAILED", "NOT_REACHABLE", "UNKNOWN"
        ):
            raise ContractError("deployment realization has unsupported trajectory status")
        if not self.attempt_initiated:
            if (self.actual_attempt_id is not None or self.actual_attempt_time is not None
                    or self.claim_decision_state != "NOT_ATTEMPTED"
                    or self.installation_state != "NOT_ATTEMPTED"
                    or self.configuration_state != "NOT_ATTEMPTED"
                    or self.activation_state != "NOT_ATTEMPTED"
                    or self.controller_state != "NOT_ACTIVATED"
                    or any(value is not None for value in (
                        self.controller_event_id, self.controller_event_time, self.controller_output
                    ))):
                raise ContractError("no-attempt potential cannot contain claim, installation or controller outcomes")
        else:
            if (not self.actual_attempt_id or not isinstance(self.actual_attempt_time, Decimal)
                    or self.actual_attempt_time < self.scheduled_opportunity_time):
                raise ContractError("attempted deployment requires a downstream attempt identity/time")
            expected_claim = "REJECTED_NO_ENTITLEMENT" if self.z_t == 0 else "ACCEPTED"
            if self.claim_decision_state != expected_claim:
                raise ContractError("claim decision must reflect only the arm-specific K7 entitlement")
            if self.z_t == 0 and (
                any(value != "NOT_ATTEMPTED" for value in (
                    self.installation_state, self.configuration_state, self.activation_state
                ))
                or self.controller_state != "NOT_ACTIVATED"
                or any(value is not None for value in (
                    self.controller_event_id, self.controller_event_time, self.controller_output
                ))
            ):
                raise ContractError("rejected control-arm claim cannot proceed to installation/configuration/activation/controller operation")
        if self.installation_state == "SUCCESS" and self.trajectory_status != "COMPLETED":
            raise ContractError("installation cannot succeed without a completed transformation trajectory")
        if self.configuration_state == "SUCCESS" and self.installation_state != "SUCCESS":
            raise ContractError("configuration cannot succeed before installation")
        if self.activation_state == "SUCCESS" and self.configuration_state != "SUCCESS":
            raise ContractError("activation cannot succeed before configuration")
        if self.controller_state == "OPERATIONAL":
            if self.activation_state != "SUCCESS":
                raise ContractError("controller cannot operate before successful activation")
            if (not self.controller_event_id or not isinstance(self.controller_event_time, Decimal)
                    or self.controller_output not in ("ADMIT", "NO_ADMISSION")):
                raise ContractError("operational controller requires an explicit admission-output event")
            if self.actual_attempt_time is None or self.controller_event_time < self.actual_attempt_time:
                raise ContractError("controller event cannot precede the deployment attempt")
            if self.controller_event_time != self.controller_scheduled_time:
                raise ContractError("controller output must occur at its pre-specified common read time")
        elif any(value is not None for value in (
            self.controller_event_id, self.controller_event_time, self.controller_output
        )):
            raise ContractError("non-operational controller cannot emit an admission-output event")


def validate_direct_zt_deployment_pair(
    control: DirectZTDeploymentRealizationPotential,
    treatment: DirectZTDeploymentRealizationPotential,
) -> None:
    control.validate()
    treatment.validate()
    if (control.z_t, treatment.z_t) != (0, 1):
        raise ContractError("direct Z_T deployment pair must be ordered control then treatment")
    common_fields = (
        "design_id", "design_version", "interference_cluster_id",
        "cluster_membership_digest", "cluster_roster_sha256", "unit_id",
        "common_r_fingerprint", "trajectory_target_state", "claim_schedule_id",
        "claim_schedule_version", "scheduled_request_id", "scheduled_opportunity_time",
        "controller_scheduled_time", "enabled_state_at_controller_time",
        "enabled_state_source_ref", "enabled_state_sha256",
        "attempt_initiated", "actual_attempt_id", "actual_attempt_time",
    )
    if any(getattr(control, field) != getattr(treatment, field) for field in common_fields):
        raise ContractError("paired arms must share the same ex-ante claim schedule and actual attempt process")
    if control.attempt_initiated:
        if (control.claim_decision_state, treatment.claim_decision_state) != (
            "REJECTED_NO_ENTITLEMENT", "ACCEPTED"
        ):
            raise ContractError("common attempt must be rejected in control and accepted under valid treatment entitlement")
    elif (control.claim_decision_state, treatment.claim_decision_state) != (
        "NOT_ATTEMPTED", "NOT_ATTEMPTED"
    ):
        raise ContractError("a non-attempted common schedule cannot acquire an arm-specific claim decision")

D2_FIELDS = {
    "w_programmed", "w_attempt", "receipt", "s_install",
    "c_dep_star", "a_f_post", "d_f_opening",
}


@dataclass(frozen=True)
class FunctionalHistoryRule:
    """One explicit DGP rule with a D2-stage or joint-vector predicate."""
    rule_id: str
    source: Source
    event_time: Decimal
    causal_family: str
    provenance_ref: str
    set_enabled: bool | None = None
    set_admission: Literal["ADMIT", "NO_ADMISSION"] | None = None
    d2_field: str | None = None
    d2_value: bool | None = None
    vector_index: int | None = None
    vector_value: object | None = None
    # Conjunctive joint-vector predicates permit explicit interaction rules.
    # The legacy single-component pair remains supported unchanged.
    vector_predicates: tuple[tuple[int, object], ...] | None = None
    factor_m_value: bool | None = None
    trajectory_target_state: str | None = None
    trajectory_field: Literal["trajectory_status", "execution_state"] | None = None
    trajectory_value: object | None = None
    # Legacy trajectory rules default to the D2 potential axis; g_A rules
    # must declare their axis explicitly to avoid cross-path contamination.
    trajectory_axis: Literal["D2", "G_A", "Z_T"] = "D2"
    deployment_field: Literal["controller_output"] | None = None
    deployment_value: Literal["ADMIT", "NO_ADMISSION"] | None = None
    suborder: int | None = None

    def validate(self) -> None:
        if not all((self.rule_id, self.causal_family, self.provenance_ref)):
            raise ContractError("functional rule identity and causal provenance are mandatory")
        if not isinstance(self.event_time, Decimal):
            raise ContractError("functional rule event_time must be Decimal")
        if self.set_enabled is None and self.set_admission is None:
            raise ContractError("functional rule must change ENABLED and/or admission explicitly")
        if self.set_enabled is not None and type(self.set_enabled) is not bool:
            raise ContractError("set_enabled must be Boolean when supplied")
        if self.set_admission not in (None, "ADMIT", "NO_ADMISSION"):
            raise ContractError("unsupported admission state in functional rule")
        if self.source != "DEPLOYMENT" and (
            self.deployment_field is not None or self.deployment_value is not None
        ):
            raise ContractError("only a downstream DEPLOYMENT rule may contain controller-output predicates")
        if self.source == "D2":
            if self.d2_field not in D2_FIELDS or type(self.d2_value) is not bool:
                raise ContractError("D2 rule requires an allowlisted stage field and Boolean trigger value")
            if (self.vector_index is not None or self.vector_value is not None
                    or self.vector_predicates is not None or self.factor_m_value is not None
                    or self.trajectory_target_state is not None
                    or self.trajectory_field is not None or self.trajectory_value is not None):
                raise ContractError("D2 rule cannot also contain a g_A vector predicate")
        elif self.source == "G_A":
            if (self.d2_field is not None or self.d2_value is not None or self.factor_m_value is not None
                    or self.trajectory_target_state is not None
                    or self.trajectory_field is not None or self.trajectory_value is not None):
                raise ContractError("g_A rule cannot contain a D2-stage or factor-M predicate")
            if self.vector_predicates is None:
                if type(self.vector_index) is not int or self.vector_index not in range(4) or self.vector_value is None:
                    raise ContractError("g_A rule requires one vector component index [0..3] and value")
            else:
                if (not isinstance(self.vector_predicates, tuple)
                        or not self.vector_predicates
                        or any(not isinstance(item, tuple) or len(item) != 2
                               for item in self.vector_predicates)
                        or any(item[1] is None for item in self.vector_predicates)):
                    raise ContractError("g_A conjunctive predicates must be a non-empty tuple of (index, value) pairs")
                indices = [item[0] for item in self.vector_predicates]
                if (self.vector_index is not None or self.vector_value is not None
                        or any(type(index) is not int or index not in range(4) for index in indices)
                        or len(indices) != len(set(indices))):
                    raise ContractError("g_A conjunctive predicates require unique component indices [0..3]")
        elif self.source == "G_M":
            if (self.d2_field is not None or self.d2_value is not None
                    or self.vector_index is not None or self.vector_value is not None
                    or self.vector_predicates is not None or type(self.factor_m_value) is not bool
                    or self.trajectory_target_state is not None
                    or self.trajectory_field is not None or self.trajectory_value is not None):
                raise ContractError("G_M rule requires only an explicit Boolean factor_m_value predicate")
        elif self.source == "TRAJECTORY":
            if self.trajectory_axis not in ("D2", "G_A", "Z_T"):
                raise ContractError("trajectory rule must declare the D2, G_A or Z_T potential axis")
            if (not self.trajectory_target_state
                    or self.trajectory_field not in ("trajectory_status", "execution_state")
                    or self.trajectory_value is None):
                raise ContractError("trajectory rule requires target, allowlisted field and explicit value")
            if self.trajectory_field == "trajectory_status" and self.trajectory_value not in (
                "COMPLETED", "PARTIAL", "NOT_SELECTED", "EXECUTION_FAILED",
                "NOT_REACHABLE", "UNKNOWN",
            ):
                raise ContractError("trajectory_status rule value is outside the declared status vocabulary")
            if self.trajectory_field == "execution_state" and (
                self.trajectory_value not in (1, 0, "?")
                or isinstance(self.trajectory_value, bool)
            ):
                raise ContractError("trajectory execution_state rule value must be 1, 0 or ?")
            if any(value is not None for value in (
                self.d2_field, self.d2_value, self.vector_index, self.vector_value,
                self.vector_predicates, self.factor_m_value,
            )):
                raise ContractError("trajectory rule cannot also contain D2, g_A or G_M predicates")
        elif self.source == "DEPLOYMENT":
            if (self.set_enabled is not None
                    or self.set_admission not in ("ADMIT", "NO_ADMISSION")
                    or self.deployment_field != "controller_output"
                    or self.deployment_value not in ("ADMIT", "NO_ADMISSION")
                    or self.set_admission != self.deployment_value):
                raise ContractError("deployment rule may only map an actual controller output to admission; it cannot set ENABLED")
            if any(value is not None for value in (
                self.d2_field, self.d2_value, self.vector_index, self.vector_value,
                self.vector_predicates, self.factor_m_value, self.trajectory_target_state,
                self.trajectory_field, self.trajectory_value,
            )):
                raise ContractError("deployment rule cannot also contain D2, g_A, G_M or trajectory predicates")
        else:
            raise ContractError("functional rule source must be D2, G_A, G_M, TRAJECTORY or DEPLOYMENT")


@dataclass(frozen=True)
class FunctionalHistoryDGPConfig:
    dgp_id: str
    dgp_version: str
    mechanism_id: str
    mechanism_version: str
    run_id: str
    history_version: str
    adjudication_rules_version: str
    support_start: Decimal
    support_end: Decimal
    profile_config_id: str
    profile_config_version: str
    rules: tuple[FunctionalHistoryRule, ...]

    def validate(self, world: SyntheticWorldBundle) -> None:
        world.validate()
        if (self.dgp_id, self.dgp_version) != (world.dgp_id, world.dgp_version):
            raise ContractError("functional-history DGP identity differs from synthetic world")
        if not all((self.mechanism_id, self.mechanism_version, self.run_id,
                    self.history_version, self.adjudication_rules_version,
                    self.profile_config_id, self.profile_config_version)):
            raise ContractError("functional-history generator identity/version fields are mandatory")
        if not isinstance(self.support_start, Decimal) or not isinstance(self.support_end, Decimal):
            raise ContractError("functional-history support must use Decimal coordinates")
        if self.support_start >= self.support_end:
            raise ContractError("functional-history support must have positive duration")
        ids = [rule.rule_id for rule in self.rules]
        if len(ids) != len(set(ids)):
            raise ContractError("functional rule IDs must be unique")
        for rule in self.rules:
            rule.validate()
            if rule.event_time < self.support_start or rule.event_time > self.support_end:
                raise ContractError("functional rule event_time falls outside declared support")
        # Empty rule subsets are meaningful null-effect mechanisms. They are
        # not silently replaced by an accessibility/admission mapping.


def _apply_rules(
    *, source: Source, initial: FunctionalState, rules: Sequence[FunctionalHistoryRule],
    mechanism: D2PotentialStage | Vector4, factor_m: bool | None = None,
    trajectories_by_target: dict[str, D2PotentialTrajectory] | None = None,
) -> tuple[FunctionalStateChange, ...]:
    if any(rule.source == "DEPLOYMENT" for rule in rules):
        raise ContractError("DEPLOYMENT rules are reserved for the direct-Z_T composite EventHistory path")
    current = initial
    changes = []
    selected_rules = (
        r for r in rules
        if r.source == source
        or (source == "G_A" and r.source == "G_M")
        or (source == "G_A" and r.source == "TRAJECTORY"
            and r.trajectory_axis == "G_A" and trajectories_by_target is not None)
        or (source == "D2" and r.source == "TRAJECTORY"
            and r.trajectory_axis == "D2")
    )
    for rule in sorted(
        selected_rules,
        key=lambda r: (r.event_time, -1 if r.suborder is None else r.suborder, r.rule_id),
    ):
        if rule.source == "D2":
            triggered = getattr(mechanism, rule.d2_field) is rule.d2_value
        elif rule.source == "TRAJECTORY":
            if trajectories_by_target is None or rule.trajectory_target_state not in trajectories_by_target:
                raise ContractError("functional EventHistory trajectory rule lacks its exact target-potential trajectory")
            trajectory = trajectories_by_target[rule.trajectory_target_state]
            triggered = getattr(trajectory, rule.trajectory_field) == rule.trajectory_value
        elif rule.source == "G_A":
            if rule.vector_predicates is None:
                triggered = mechanism[rule.vector_index] == rule.vector_value
            else:
                triggered = all(
                    mechanism[index] == value
                    for index, value in rule.vector_predicates
                )
        else:
            if factor_m is None:
                raise ContractError("G_M functional rules require an explicit factorial M potential")
            triggered = factor_m is rule.factor_m_value
        if not triggered:
            continue
        after = FunctionalState(
            enabled=current.enabled if rule.set_enabled is None else rule.set_enabled,
            admission_behavior=current.admission_behavior if rule.set_admission is None else rule.set_admission,
            profile=current.profile,
            profile_config_id=current.profile_config_id,
            profile_config_version=current.profile_config_version,
        )
        if after == current:
            continue
        changes.append(FunctionalStateChange(
            event_time=rule.event_time, state_after=after,
            causal_family=rule.causal_family,
            provenance_ref=rule.provenance_ref,
            suborder=rule.suborder,
        ))
        current = after
    by_time: dict[Decimal, list[int]] = {}
    for index, change in enumerate(changes):
        by_time.setdefault(change.event_time, []).append(index)
    for indices in by_time.values():
        if len(indices) == 1:
            index = indices[0]
            if changes[index].suborder is not None:
                row = changes[index]
                changes[index] = FunctionalStateChange(
                    row.event_time, row.state_after, row.causal_family,
                    row.provenance_ref, None,
                )
        else:
            supplied = [changes[index].suborder for index in indices]
            if all(value is None for value in supplied):
                for order, index in enumerate(indices):
                    row = changes[index]
                    changes[index] = FunctionalStateChange(
                        row.event_time, row.state_after, row.causal_family,
                        row.provenance_ref, order,
                    )
            elif any(value is None for value in supplied):
                raise ContractError("same-time functional rules must declare all suborders or none")
    return tuple(changes)



def _direct_zt_enabled_state_at_controller_time(
    *,
    initial: FunctionalState,
    rules: Sequence[FunctionalHistoryRule],
    common_d2_stage: D2PotentialStage,
    controller_scheduled_time: Decimal,
) -> bool:
    current_enabled = initial.enabled
    d2_rules = []
    for rule in rules:
        if rule.source != "D2":
            continue
        rule.validate()
        if getattr(common_d2_stage, rule.d2_field) is rule.d2_value and rule.event_time <= controller_scheduled_time:
            d2_rules.append(rule)
    same_time_writes = [
        rule for rule in d2_rules
        if rule.event_time == controller_scheduled_time and rule.set_enabled is not None
    ]
    if any(rule.suborder is None for rule in same_time_writes):
        raise ContractError("D2 ENABLED writes at controller read time require explicit suborder")
    for rule in sorted(
        d2_rules,
        key=lambda row: (row.event_time, -1 if row.suborder is None else row.suborder, row.rule_id),
    ):
        if rule.set_enabled is not None:
            current_enabled = rule.set_enabled
    return current_enabled


def _apply_direct_zt_composite_rules(
    *,
    initial: FunctionalState,
    rules: Sequence[FunctionalHistoryRule],
    common_d2_stage: D2PotentialStage,
    deployment_outcome: DirectZTDeploymentRealizationPotential,
) -> tuple[FunctionalStateChange, ...]:
    """Apply common D2 rules and downstream controller events, never trajectory/assignment shortcuts."""
    deployment_outcome.validate()
    enabled_at_read = _direct_zt_enabled_state_at_controller_time(
        initial=initial, rules=rules, common_d2_stage=common_d2_stage,
        controller_scheduled_time=deployment_outcome.controller_scheduled_time,
    )
    if enabled_at_read != deployment_outcome.enabled_state_at_controller_time:
        raise ContractError("PKG-FOCAL controller input differs from the common independent ENABLED process")
    if any(rule.source not in ("D2", "DEPLOYMENT") for rule in rules):
        raise ContractError("direct Z_T EventHistory permits only common D2 and downstream DEPLOYMENT rules")
    triggered: list[FunctionalHistoryRule] = []
    for rule in rules:
        rule.validate()
        if rule.source == "D2":
            is_triggered = getattr(common_d2_stage, rule.d2_field) is rule.d2_value
        else:
            is_triggered = (
                deployment_outcome.controller_event_id is not None
                and deployment_outcome.controller_output == rule.deployment_value
            )
            if is_triggered and rule.event_time != deployment_outcome.controller_event_time:
                raise ContractError("controller-output rule time differs from the realized downstream event time")
            if is_triggered:
                same_time_enabled_rules = [
                    other for other in rules
                    if other.source == "D2" and other.set_enabled is not None
                    and other.event_time == rule.event_time
                    and getattr(common_d2_stage, other.d2_field) is other.d2_value
                ]
                if same_time_enabled_rules and (
                    rule.suborder is None
                    or any(other.suborder is None or other.suborder >= rule.suborder for other in same_time_enabled_rules)
                ):
                    raise ContractError("controller output must be ordered after same-time common ENABLED updates")
        if is_triggered:
            triggered.append(rule)

    writes: dict[tuple[Decimal, str], list[FunctionalHistoryRule]] = {}
    for rule in triggered:
        fields = []
        if rule.set_enabled is not None:
            fields.append("enabled")
        if rule.set_admission is not None:
            fields.append("admission_behavior")
        for field in fields:
            writes.setdefault((rule.event_time, field), []).append(rule)
    for (event_time, field), rows in writes.items():
        if len(rows) > 1:
            orders = [row.suborder for row in rows]
            if any(order is None for order in orders) or len(set(orders)) != len(orders):
                raise ContractError(
                    f"same-time direct Z_T rules writing {field} require explicit unique suborders"
                )

    current = initial
    changes: list[FunctionalStateChange] = []
    for rule in sorted(
        triggered,
        key=lambda row: (row.event_time, -1 if row.suborder is None else row.suborder, row.rule_id),
    ):
        after = FunctionalState(
            enabled=current.enabled if rule.set_enabled is None else rule.set_enabled,
            admission_behavior=(
                current.admission_behavior if rule.set_admission is None else rule.set_admission
            ),
            profile=current.profile,
            profile_config_id=current.profile_config_id,
            profile_config_version=current.profile_config_version,
        )
        if after == current:
            continue
        changes.append(FunctionalStateChange(
            event_time=rule.event_time,
            state_after=after,
            causal_family=rule.causal_family,
            provenance_ref=(
                rule.provenance_ref
                if rule.source == "D2"
                else f"{rule.provenance_ref}#{deployment_outcome.controller_event_id}"
            ),
            suborder=rule.suborder,
        ))
        current = after

    # A declared rule suborder is conditional on the corresponding state
    # transition actually occurring. When sibling rules are not triggered (or
    # are functionally neutral), the surviving transition is the only event at
    # that time and must not retain a dangling suborder. For multiple surviving
    # same-time transitions, compact the declared ordering after neutral rows
    # have been removed while preserving their relative order.
    by_time: dict[Decimal, list[FunctionalStateChange]] = {}
    for change in changes:
        by_time.setdefault(change.event_time, []).append(change)
    normalized: list[FunctionalStateChange] = []
    for event_time in sorted(by_time):
        rows = by_time[event_time]
        if len(rows) == 1:
            row = rows[0]
            normalized.append(FunctionalStateChange(
                row.event_time, row.state_after, row.causal_family,
                row.provenance_ref, None,
            ))
            continue
        rows = sorted(
            rows,
            key=lambda row: (-1 if row.suborder is None else row.suborder),
        )
        # Some causal precedence constraints are structural rather than
        # user-authored suborders (notably common ENABLED state before the
        # controller's same-time admission response). Preserve the already
        # deterministic rule order: unspecific structural predecessors first,
        # then explicit suborders. Compact the effective sequence to 0..m-1.
        normalized.extend(
            FunctionalStateChange(
                row.event_time, row.state_after, row.causal_family,
                row.provenance_ref, index,
            )
            for index, row in enumerate(rows)
        )
    return tuple(normalized)


def _group_cluster_unit_members(cluster_unit_pairs):
    """Index service units by interference cluster in one deterministic pass."""
    members_by_cluster = {}
    for cluster_id, unit_id in cluster_unit_pairs:
        members_by_cluster.setdefault(cluster_id, []).append(unit_id)
    for members in members_by_cluster.values():
        members.sort()
    return members_by_cluster


def generate_direct_zt_event_history_potentials(
    world: SyntheticWorldBundle,
    config: FunctionalHistoryDGPConfig,
    cluster_roster,
    initial_state_by_cluster_unit_z_t: dict[tuple[str, str, int], FunctionalState],
    common_d2_stage_by_unit: dict[str, D2PotentialStage],
    common_r_fingerprint_by_cluster_unit: dict[tuple[str, str], str],
    trajectories_by_cluster_unit_z_t_target: dict[
        tuple[str, str, int, str], DirectZTTrajectoryPotential
    ],
    deployment_outcomes_by_cluster_unit_z_t: dict[
        tuple[str, str, int], DirectZTDeploymentRealizationPotential
    ],
) -> dict[tuple[str, str, int], EventHistory]:
    """Generate direct-Z_T histories from common D2 plus downstream deployment/controller outcomes."""
    config.validate(world)
    cluster_roster.validate()
    unit_ids = {unit.unit_id for unit in world.units}
    if (cluster_roster.world_id, cluster_roster.world_version) != (
        world.world_id, world.world_version
    ):
        raise ContractError("direct Z_T cluster roster belongs to a different synthetic world")
    if set(cluster_roster.service_unit_ids) != unit_ids:
        raise ContractError("direct Z_T cluster roster must cover the exact synthetic-world/q_X service-unit universe")
    interference_cluster_id_by_unit = {
        unit_id: cluster_id
        for cluster_id, members in cluster_roster.cluster_members_by_id.items()
        for unit_id in members
    }
    cluster_record_by_id = {
        row.interference_cluster_id: row for row in cluster_roster.clusters
    }
    cluster_roster_sha256 = cluster_roster.cluster_roster_sha256
    if set(common_d2_stage_by_unit) != unit_ids:
        raise ContractError("direct Z_T requires one frozen common D2 background stage per service unit")
    for unit_id, stage in common_d2_stage_by_unit.items():
        if stage.unit_id != unit_id or stage.z not in (0, 1):
            raise ContractError("common D2 stage identity must match its service unit and retain its source Z")
    expected = {
        (interference_cluster_id_by_unit[unit.unit_id], unit.unit_id, z_t)
        for unit in world.units for z_t in (0, 1)
    }
    cluster_unit_pairs = {(cluster_id, unit_id) for cluster_id, unit_id, _ in expected}
    if set(initial_state_by_cluster_unit_z_t) != expected:
        raise ContractError("direct Z_T initial states must cover exact cluster × service-unit × arm support")
    if set(deployment_outcomes_by_cluster_unit_z_t) != expected:
        raise ContractError("direct Z_T deployment outcomes must cover exact cluster × service-unit × arm support")
    if set(common_r_fingerprint_by_cluster_unit) != cluster_unit_pairs:
        raise ContractError("direct Z_T R_common fingerprints must cover every cluster/service-unit pair")
    for key, fingerprint in common_r_fingerprint_by_cluster_unit.items():
        if (len(fingerprint) != 64
                or any(char not in "0123456789abcdef" for char in fingerprint)):
            raise ContractError(f"invalid direct Z_T R_common fingerprint for {key}")

    for cluster_id, unit_id, _ in expected:
        left = initial_state_by_cluster_unit_z_t[(cluster_id, unit_id, 0)]
        right = initial_state_by_cluster_unit_z_t[(cluster_id, unit_id, 1)]
        left.validate()
        right.validate()
        if digest(left) != digest(right):
            raise ContractError("paired direct Z_T arms must share the exact initial FunctionalState")
        if (left.profile_config_id, left.profile_config_version) != (
            config.profile_config_id, config.profile_config_version
        ):
            raise ContractError("direct Z_T initial PROFILE identity/version differs from config")

    # A shared deployment slot is one cluster-level resource: all members share
    # the same claim attempt and package installation/configuration/activation.
    # Index once; filtering the full pair set once per cluster was O(C*N).
    members_by_cluster = _group_cluster_unit_members(cluster_unit_pairs)
    for cluster_id in sorted(members_by_cluster):
        members = members_by_cluster[cluster_id]
        fingerprints = {common_r_fingerprint_by_cluster_unit[(cluster_id, unit_id)] for unit_id in members}
        if len(fingerprints) != 1:
            raise ContractError("members sharing one deployment opportunity must share one R_common stream identity")
        for z_t in (0, 1):
            rows = [
                deployment_outcomes_by_cluster_unit_z_t[(cluster_id, unit_id, z_t)]
                for unit_id in members
            ]
            shared_fields = (
                "claim_schedule_id", "claim_schedule_version", "scheduled_request_id",
                "scheduled_opportunity_time", "attempt_initiated", "actual_attempt_id",
                "actual_attempt_time", "claim_decision_state", "installation_state",
                "configuration_state", "activation_state", "controller_state",
                "controller_scheduled_time", "controller_event_time",
            )
            first = rows[0]
            if any(
                any(getattr(row, field) != getattr(first, field) for field in shared_fields)
                for row in rows[1:]
            ):
                raise ContractError("shared deployment opportunity must have one cluster-level claim/install/activation outcome")
            event_ids = [row.controller_event_id for row in rows if row.controller_event_id is not None]
            if len(event_ids) != len(set(event_ids)):
                raise ContractError("controller event identities must be unique per service unit within a cluster")

    required_trajectory_keys = set()
    for cluster_id, unit_id in cluster_unit_pairs:
        left = deployment_outcomes_by_cluster_unit_z_t[(cluster_id, unit_id, 0)]
        right = deployment_outcomes_by_cluster_unit_z_t[(cluster_id, unit_id, 1)]
        validate_direct_zt_deployment_pair(left, right)
        if left.common_r_fingerprint != common_r_fingerprint_by_cluster_unit[(cluster_id, unit_id)]:
            raise ContractError("control deployment R_common differs from the paired baseline certificate")
        if right.common_r_fingerprint != common_r_fingerprint_by_cluster_unit[(cluster_id, unit_id)]:
            raise ContractError("treatment deployment R_common differs from the paired baseline certificate")
        if left.trajectory_target_state != right.trajectory_target_state:
            raise ContractError("paired direct Z_T arms must share the same trajectory target")
        for z_t, deployment in ((0, left), (1, right)):
            cluster_record = cluster_record_by_id[cluster_id]
            if (deployment.interference_cluster_id, deployment.unit_id, deployment.z_t) != (
                cluster_id, unit_id, z_t
            ):
                raise ContractError("deployment potential identity differs from cluster/unit/arm roster")
            if (deployment.cluster_membership_digest, deployment.cluster_roster_sha256) != (
                cluster_record.membership_digest, cluster_roster_sha256
            ):
                raise ContractError("deployment potential is not bound to the exact evidence-backed cluster membership/roster")
            required_trajectory_keys.add((
                cluster_id, unit_id, z_t, deployment.trajectory_target_state,
            ))

    if set(trajectories_by_cluster_unit_z_t_target) != required_trajectory_keys:
        raise ContractError("direct Z_T trajectories must cover exact deployment-target potential support")
    for key, trajectory in trajectories_by_cluster_unit_z_t_target.items():
        trajectory.validate()
        if (
            trajectory.interference_cluster_id, trajectory.unit_id,
            trajectory.z_t, trajectory.target_state,
        ) != key:
            raise ContractError("direct Z_T trajectory identity differs from its declared potential key")
        deployment = deployment_outcomes_by_cluster_unit_z_t[key[:3]]
        if (trajectory.cluster_membership_digest, trajectory.cluster_roster_sha256) != (
            deployment.cluster_membership_digest, deployment.cluster_roster_sha256
        ):
            raise ContractError("trajectory and deployment potential bind different cluster membership/roster identities")
        if (trajectory.design_id, trajectory.design_version) != (
            deployment.design_id, deployment.design_version
        ):
            raise ContractError("deployment and trajectory potentials belong to different design versions")
        if (trajectory.potential_id, trajectory.common_r_fingerprint, trajectory.trajectory_status) != (
            deployment.trajectory_potential_id, deployment.common_r_fingerprint,
            deployment.trajectory_status,
        ):
            raise ContractError("deployment realization does not bind to its exact direct-Z_T trajectory potential")

    result: dict[tuple[str, str, int], EventHistory] = {}
    for cluster_id, unit_id, z_t in sorted(expected):
        initial = initial_state_by_cluster_unit_z_t[(cluster_id, unit_id, z_t)]
        deployment = deployment_outcomes_by_cluster_unit_z_t[(cluster_id, unit_id, z_t)]
        common_r = common_r_fingerprint_by_cluster_unit[(cluster_id, unit_id)]
        changes = _apply_direct_zt_composite_rules(
            initial=initial, rules=config.rules,
            common_d2_stage=common_d2_stage_by_unit[unit_id],
            deployment_outcome=deployment,
        )
        spec = EventHistoryGenerationSpec(
            history_id=(
                f"{config.run_id}:{deployment.design_id}:{deployment.design_version}:"
                f"{cluster_id}:{unit_id}:Z_T{z_t}:R:{common_r}:"
                f"MEMBERS:{deployment.cluster_membership_digest}:ROSTER:{deployment.cluster_roster_sha256}"
            ),
            history_version=config.history_version,
            run_id=config.run_id,
            world_id=world.world_id,
            world_version=world.world_version,
            dgp_version=world.dgp_version,
            unit_id=unit_id,
            potential_id=(
                f"{deployment.design_id}:{deployment.design_version}:{cluster_id}:"
                f"{unit_id}:Z_T{z_t}:R:{common_r}:"
                f"MEMBERS:{deployment.cluster_membership_digest}:ROSTER:{deployment.cluster_roster_sha256}"
            ),
            adjudication_rules_version=config.adjudication_rules_version,
            support_start=config.support_start,
            support_end=config.support_end,
            initial_post_z_state=initial,
            changes=changes,
            profile_config_id=config.profile_config_id,
            profile_config_version=config.profile_config_version,
        )
        result[(cluster_id, unit_id, z_t)] = generate_event_history(spec)
    return result


def _materialize(
    *, world: SyntheticWorldBundle, config: FunctionalHistoryDGPConfig,
    unit_id: str, potential_id: str, history_id: str,
    initial_state: FunctionalState, source: Source,
    mechanism: D2PotentialStage | Vector4, factor_m: bool | None = None,
    trajectories_by_target: dict[str, D2PotentialTrajectory] | None = None,
) -> EventHistory:
    initial_state.validate()
    if (initial_state.profile_config_id, initial_state.profile_config_version) != (
        config.profile_config_id, config.profile_config_version
    ):
        raise ContractError("initial functional state PROFILE identity/version differs from DGP config")
    initial = initial_state
    changes = _apply_rules(
        source=source, initial=initial,
        rules=config.rules, mechanism=mechanism, factor_m=factor_m,
        trajectories_by_target=trajectories_by_target,
    )
    spec = EventHistoryGenerationSpec(
        history_id=history_id, history_version=config.history_version,
        run_id=config.run_id, world_id=world.world_id, world_version=world.world_version,
        dgp_version=world.dgp_version, unit_id=unit_id, potential_id=potential_id,
        adjudication_rules_version=config.adjudication_rules_version,
        support_start=config.support_start, support_end=config.support_end,
        initial_post_z_state=initial, changes=changes,
        profile_config_id=config.profile_config_id,
        profile_config_version=config.profile_config_version,
    )
    return generate_event_history(spec)


def generate_d2_event_history_potentials(
    world: SyntheticWorldBundle, config: FunctionalHistoryDGPConfig,
    initial_state_by_unit_z: dict[tuple[str, int], FunctionalState],
    trajectories_by_unit_z_target: dict[tuple[str, int, str], D2PotentialTrajectory] | None = None,
) -> dict[tuple[str, int], EventHistory]:
    """Generate D2 functional histories with optional explicit trajectory-outcome rules."""
    config.validate(world)
    expected = {(unit.unit_id, z) for unit in world.units for z in (0, 1)}
    if set(initial_state_by_unit_z) != expected:
        raise ContractError("D2 initial functional states must cover exact unit × Z potential roster")
    trajectory_rules = tuple(
        rule for rule in config.rules
        if rule.source == "TRAJECTORY" and rule.trajectory_axis == "D2"
    )
    trajectories_by_unit_z: dict[tuple[str, int], dict[str, D2PotentialTrajectory]] = {}
    if trajectory_rules:
        if trajectories_by_unit_z_target is None:
            raise ContractError("trajectory-driven D2 EventHistory requires generated potential trajectories")
        targets = {key[2] for key in trajectories_by_unit_z_target}
        required_targets = {rule.trajectory_target_state for rule in trajectory_rules}
        if not required_targets.issubset(targets):
            raise ContractError("trajectory bundle omits a target referenced by a functional rule")
        expected_trajectory_keys = {
            (unit_id, z, target) for unit_id, z in expected for target in targets
        }
        if set(trajectories_by_unit_z_target) != expected_trajectory_keys:
            raise ContractError("trajectory potentials must cover exact unit × Z × target support")
        for key, trajectory in trajectories_by_unit_z_target.items():
            trajectory.validate()
            if (trajectory.unit_id, trajectory.z, trajectory.target_state) != key:
                raise ContractError("trajectory potential identity differs from its declared key")
            trajectories_by_unit_z.setdefault((key[0], key[1]), {})[key[2]] = trajectory
    elif trajectories_by_unit_z_target is not None:
        raise ContractError("trajectory inputs were supplied but no trajectory-driven functional rule is declared")
    result = {}
    for unit in world.units:
        for stage in unit.d2_potentials.potentials_by_z:
            key = (unit.unit_id, stage.z)
            history = _materialize(
                world=world, config=config, unit_id=unit.unit_id,
                potential_id=f"{unit.unit_id}:D2:Z{stage.z}",
                history_id=f"{config.run_id}:{unit.unit_id}:D2:Z{stage.z}",
                initial_state=initial_state_by_unit_z[key],
                source="D2", mechanism=stage,
                trajectories_by_target=trajectories_by_unit_z.get(key),
            )
            result[key] = history
    return result


def generate_factorial_event_history_potentials(
    world: SyntheticWorldBundle, config: FunctionalHistoryDGPConfig,
    g_a0: Sequence[JointPolicyHistory], g_a1: Sequence[JointPolicyHistory],
    r_common_certificates: Sequence[RCommonPairCertificate],
    initial_state_by_history: dict[str, FunctionalState],
    *, factor_m_id: str, factor_m_version: str,
    trajectories_by_history_vector_target: dict[tuple[str, str, str, str], object] | None = None,
) -> dict[tuple[str, str, str, int], EventHistory]:
    """Generate the four A×M potential histories within one fixed synthetic world.

    A is represented by the existing direct-g_A joint-policy vector. M is a
    separate Boolean DGP intervention, never a Vector4 coordinate. Every
    supported vector is materialized under both M potentials and the same
    certified r_common regime.
    """
    config.validate(world)
    if not factor_m_id or not factor_m_version:
        raise ContractError("factor M identity and version are mandatory")
    qx_by_ref = {row.history_ref: row for row in world.q_x}
    expected_refs = set(qx_by_ref)
    if set(initial_state_by_history) != expected_refs:
        raise ContractError("factorial initial functional states must cover q_X* exactly")
    certs = {row.history_ref: row for row in r_common_certificates}
    if len(certs) != len(r_common_certificates) or set(certs) != expected_refs:
        raise ContractError("factorial generation requires one r_common certificate per q_X* history")
    policy_maps = []
    for policy_rows, label in ((g_a0, "g_A0"), (g_a1, "g_A1")):
        mapping = {row.history_ref: row for row in policy_rows}
        if len(mapping) != len(policy_rows) or set(mapping) != expected_refs:
            raise ContractError(f"{label} must cover q_X* histories exactly")
        policy_maps.append(mapping)
    if any(cert.status != "COMMON_FIXED" or not cert.regime_id or not cert.regime_version
           or not cert.g_a0_fingerprint or cert.g_a0_fingerprint != cert.g_a1_fingerprint
           for cert in certs.values()):
        raise ContractError("factorial generation requires certified common fixed r_common")
    trajectory_rules = tuple(
        rule for rule in config.rules
        if rule.source == "TRAJECTORY" and rule.trajectory_axis == "G_A"
    )
    trajectories_by_history_vector: dict[tuple[str, str, str], dict[str, object]] = {}
    expected_trajectory_keys = set()
    for history_ref in sorted(expected_refs):
        cert = certs[history_ref]
        vectors = {
            digest(vector): vector
            for policy_map in policy_maps
            for vector, probability in policy_map[history_ref].distribution
            if probability > 0
        }
        for vector_sha in vectors:
            for rule in trajectory_rules:
                expected_trajectory_keys.add((
                    history_ref, vector_sha, cert.g_a0_fingerprint,
                    rule.trajectory_target_state,
                ))
    if trajectory_rules:
        if trajectories_by_history_vector_target is None:
            raise ContractError("factorial EventHistory trajectory rules require exact g_A potential trajectories")
        if set(trajectories_by_history_vector_target) != expected_trajectory_keys:
            raise ContractError("factorial trajectory inputs must cover exact q_X* × vector × r_common × target support")
        for key, trajectory in trajectories_by_history_vector_target.items():
            if (trajectory.history_ref, trajectory.vector_sha256,
                    trajectory.r_common_fingerprint, trajectory.target_state) != key:
                raise ContractError("factorial trajectory identity differs from its declared potential key")
            trajectories_by_history_vector.setdefault(key[:3], {})[key[3]] = trajectory
    elif trajectories_by_history_vector_target is not None:
        raise ContractError("factorial trajectories supplied without a declared TRAJECTORY EventHistory rule")
    result = {}
    for history_ref in sorted(expected_refs):
        cert = certs[history_ref]
        unit = next(u for u in world.units if u.d2_baseline.baseline_history_ref == history_ref)
        vectors = {}
        for policy_map in policy_maps:
            for vector, probability in policy_map[history_ref].distribution:
                if probability > 0:
                    vectors[digest(vector)] = vector
        for m_arm in (0, 1):
            for vector_sha, vector in sorted(vectors.items()):
                key = (history_ref, vector_sha, cert.g_a0_fingerprint, m_arm)
                result[key] = _materialize(
                    world=world, config=config, unit_id=unit.unit_id,
                    potential_id=(f"{unit.unit_id}:G_AxM:{factor_m_id}:{factor_m_version}:"
                                  f"{vector_sha}:{cert.g_a0_fingerprint}:M{m_arm}"),
                    history_id=(f"{config.run_id}:{unit.unit_id}:G_AxM:"
                                f"{factor_m_id}:{factor_m_version}:{vector_sha}:M{m_arm}"),
                    initial_state=initial_state_by_history[history_ref],
                    source="G_A", mechanism=vector, factor_m=bool(m_arm),
                    trajectories_by_target=trajectories_by_history_vector.get(
                        (history_ref, vector_sha, cert.g_a0_fingerprint),
                    ),
                )
    return result


@dataclass(frozen=True)
class UnidentifiedTrajectoryPotential:
    """Explicit UNKNOWN placeholder for target histories outside source support.

    It carries no realized route or execution claim. Trajectory-driven rules
    therefore cannot fire for a structurally unsupported target history.
    """
    history_ref: str
    unit_id: str
    vector_sha256: str
    r_common_fingerprint: str
    target_state: str
    trajectory_status: str = "UNKNOWN"
    execution_state: str = "?"


def generate_g_a_event_history_potentials(
    world: SyntheticWorldBundle, config: FunctionalHistoryDGPConfig,
    g_a0: Sequence[JointPolicyHistory], g_a1: Sequence[JointPolicyHistory],
    r_common_certificates: Sequence[RCommonPairCertificate],
    initial_state_by_history: dict[str, FunctionalState],
    *, unit_id_by_history: dict[str, str] | None = None,
    trajectories_by_history_vector_target: dict[tuple[str, str, str, str], object] | None = None,
) -> dict[tuple[str, str, str], EventHistory]:
    """Generate one functional potential per supported joint vector and common regime.

    Keys match the existing theta_A oracle contract:
    (history_ref, digest(vector), r_common_fingerprint). Structural trajectories
    are keyed by (history_ref, vector_sha, r_common_fingerprint, target_state).
    Target-only histories receive an explicit UNKNOWN trajectory placeholder;
    no route or execution is imputed beyond source support.
    """
    config.validate(world)
    expected_refs = set(initial_state_by_history)
    if not expected_refs:
        raise ContractError("g_A target functional-history support must be nonempty")
    unit_ids = unit_id_by_history or {
        unit.d2_baseline.baseline_history_ref: unit.unit_id for unit in world.units
    }
    if (set(unit_ids) != expected_refs or any(not value for value in unit_ids.values())
            or len(set(unit_ids.values())) != len(unit_ids)):
        raise ContractError("g_A target unit identities must cover exact target-history support")
    certs = {row.history_ref: row for row in r_common_certificates}
    if len(certs) != len(r_common_certificates) or set(certs) != expected_refs:
        raise ContractError("g_A generation requires one r_common certificate per target q_X* history")
    policy_maps = []
    for policy_rows in (g_a0, g_a1):
        mapping = {row.history_ref: row for row in policy_rows}
        if len(mapping) != len(policy_rows) or set(mapping) != expected_refs:
            raise ContractError("each g_A policy must cover target q_X* histories exactly")
        policy_maps.append(mapping)

    trajectory_rules = tuple(
        rule for rule in config.rules
        if rule.source == "TRAJECTORY" and rule.trajectory_axis == "G_A"
    )
    source_refs = {row.history_ref for row in world.q_x}
    trajectory_by_history_vector: dict[tuple[str, str, str], dict[str, object]] = {}
    expected_source_trajectory_keys = set()
    vectors_by_history: dict[str, dict[str, Vector4]] = {}
    for history_ref in sorted(expected_refs):
        vectors = {}
        for policy_map in policy_maps:
            for vector, probability in policy_map[history_ref].distribution:
                if probability > 0:
                    vectors[digest(vector)] = vector
        vectors_by_history[history_ref] = vectors
        if history_ref in source_refs:
            for vector_sha in vectors:
                for rule in trajectory_rules:
                    expected_source_trajectory_keys.add((
                        history_ref, vector_sha, certs[history_ref].g_a0_fingerprint,
                        rule.trajectory_target_state,
                    ))

    if trajectory_rules:
        if trajectories_by_history_vector_target is None:
            raise ContractError("trajectory-driven g_A EventHistory requires structural potential trajectories")
        if set(trajectories_by_history_vector_target) != expected_source_trajectory_keys:
            raise ContractError(
                "structural trajectory inputs must cover exact source q_X × supported vector × r_common × target support"
            )
        for key, trajectory in trajectories_by_history_vector_target.items():
            if (trajectory.history_ref, trajectory.vector_sha256,
                    trajectory.r_common_fingerprint, trajectory.target_state) != key:
                raise ContractError("structural trajectory identity differs from its declared g_A potential key")
            trajectory_by_history_vector.setdefault(key[:3], {})[key[3]] = trajectory
    elif trajectories_by_history_vector_target is not None:
        raise ContractError("structural trajectories supplied without a declared TRAJECTORY EventHistory rule")

    result = {}
    for history_ref in sorted(expected_refs):
        cert = certs[history_ref]
        if cert.status != "COMMON_FIXED" or not cert.regime_id or not cert.regime_version:
            raise ContractError("functional g_A generation requires a certified common fixed regime")
        unit_id = unit_ids[history_ref]
        for vector_sha, vector in sorted(vectors_by_history[history_ref].items()):
            key = (history_ref, vector_sha, cert.g_a0_fingerprint)
            trajectories = trajectory_by_history_vector.get(key)
            if trajectory_rules and history_ref not in source_refs:
                trajectories = {
                    rule.trajectory_target_state: UnidentifiedTrajectoryPotential(
                        history_ref, unit_id, vector_sha, cert.g_a0_fingerprint,
                        rule.trajectory_target_state,
                    )
                    for rule in trajectory_rules
                }
            history = _materialize(
                world=world, config=config, unit_id=unit_id,
                potential_id=f"{unit_id}:G_A:{vector_sha}:{cert.g_a0_fingerprint}",
                history_id=f"{config.run_id}:{unit_id}:G_A:{vector_sha}",
                initial_state=initial_state_by_history[history_ref],
                source="G_A", mechanism=vector,
                trajectories_by_target=trajectories,
            )
            result[key] = history
    return result
