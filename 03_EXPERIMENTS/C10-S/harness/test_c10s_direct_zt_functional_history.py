"""Unit tests for composite D2-background plus direct-Z_T EventHistory rules."""
from __future__ import annotations

import unittest
from decimal import Decimal

from c10s_synthetic_components import ContractError, D2PotentialStage, FunctionalState
from c10s_functional_history import (
    DirectZTTrajectoryPotential,
    DirectZTDeploymentRealizationPotential,
    validate_direct_zt_deployment_pair,
    FunctionalHistoryRule,
    _apply_direct_zt_composite_rules,
    _group_cluster_unit_members,
)


class DirectZTCompositeFunctionalHistoryTests(unittest.TestCase):
    def stage(self):
        return D2PotentialStage(
            unit_id="SERVICE-1", z=0, policy_id="P1", policy_version="001",
            policy_artifact_ref="ARTIFACT-1", actor_id="ACTOR-1",
            w_programmed=True, w_attempt=True, receipt=True, s_install=True,
            c_install=True, c_integrity=True, c_compat=True, c_oper=True,
            c_dep_star=True, a_f_post=True, d_f_opening=True,
            provenance_sha256="a" * 64,
        )

    def trajectory(self, status="COMPLETED", execution=1, z_t=1):
        return DirectZTTrajectoryPotential(
            design_id="DIRECT-ZT-001", design_version="001",
            interference_cluster_id="CLUSTER-1",
            cluster_membership_digest="c" * 64, cluster_roster_sha256="d" * 64,
            unit_id="SERVICE-1", z_t=z_t, target_state="TARGET-1", common_r_fingerprint="b" * 64, reach_state=1,
            selection_state=1, selected_route_id="ROUTE-1",
            execution_state=execution, trajectory_status=status,
        )

    def deployment(self, z_t=1, attempted=True, controller_output="ADMIT", enabled_state=True):
        return DirectZTDeploymentRealizationPotential(
            design_id="DIRECT-ZT-001", design_version="001",
            interference_cluster_id="CLUSTER-1",
            cluster_membership_digest="c" * 64, cluster_roster_sha256="d" * 64,
            unit_id="SERVICE-1", z_t=z_t, common_r_fingerprint="b" * 64,
            trajectory_target_state="TARGET-1",
            trajectory_potential_id=self.trajectory(z_t=z_t).potential_id,
            trajectory_status="COMPLETED",
            claim_schedule_id="CLAIM-SCHEDULE-1",
            claim_schedule_version="001",
            scheduled_request_id="SCHEDULED-REQUEST-1",
            scheduled_opportunity_time=Decimal("1"),
            controller_scheduled_time=Decimal("2"),
            enabled_state_at_controller_time=enabled_state,
            enabled_state_source_ref="ENABLED-SNAPSHOT#SERVICE-1",
            enabled_state_sha256="d" * 64,
            attempt_initiated=attempted,
            actual_attempt_id="ATTEMPT-1" if attempted else None,
            actual_attempt_time=Decimal("1.5") if attempted else None,
            claim_decision_state=(
                ("ACCEPTED" if z_t == 1 else "REJECTED_NO_ENTITLEMENT")
                if attempted else "NOT_ATTEMPTED"
            ),
            installation_state="SUCCESS" if attempted and z_t == 1 else "NOT_ATTEMPTED",
            configuration_state="SUCCESS" if attempted and z_t == 1 else "NOT_ATTEMPTED",
            activation_state="SUCCESS" if attempted and z_t == 1 else "NOT_ATTEMPTED",
            controller_state="OPERATIONAL" if attempted and z_t == 1 else "NOT_ACTIVATED",
            controller_event_id="CONTROLLER-EVENT-1" if attempted and z_t == 1 else None,
            controller_event_time=Decimal("2") if attempted and z_t == 1 else None,
            controller_output=controller_output if attempted and z_t == 1 else None,
        )

    def test_composite_applies_common_d2_and_downstream_controller_event(self):
        initial = FunctionalState(False, "NO_ADMISSION")
        d2_rule = FunctionalHistoryRule(
            rule_id="D2-COMMON-ENABLE", source="D2",
            event_time=Decimal("1"), causal_family="COMMON_D2",
            provenance_ref="DGP#D2-COMMON", set_enabled=True,
            d2_field="d_f_opening", d2_value=True,
        )
        deployment_rule = FunctionalHistoryRule(
            rule_id="ZT-CONTROLLER-ADMIT", source="DEPLOYMENT",
            event_time=Decimal("2"), causal_family="PKG-FOCAL-CONTROLLER",
            provenance_ref="DGP#CONTROLLER-EVENT", set_admission="ADMIT",
            deployment_field="controller_output", deployment_value="ADMIT",
        )
        changes = _apply_direct_zt_composite_rules(
            initial=initial, rules=(d2_rule, deployment_rule),
            common_d2_stage=self.stage(),
            deployment_outcome=self.deployment(),
        )
        self.assertEqual(len(changes), 2)
        self.assertTrue(changes[0].state_after.enabled)
        self.assertEqual(changes[0].state_after.admission_behavior, "NO_ADMISSION")
        self.assertEqual(changes[1].state_after.admission_behavior, "ADMIT")

    def test_single_surviving_transition_drops_conditional_suborder(self):
        rule = FunctionalHistoryRule(
            rule_id="D2-CONDITIONAL-ENABLE", source="D2",
            event_time=Decimal("1"), causal_family="COMMON_D2",
            provenance_ref="DGP#D2-CONDITIONAL", set_enabled=True,
            d2_field="d_f_opening", d2_value=True, suborder=1,
        )
        changes = _apply_direct_zt_composite_rules(
            initial=FunctionalState(False, "NO_ADMISSION"),
            rules=(rule,), common_d2_stage=self.stage(),
            deployment_outcome=self.deployment(attempted=False),
        )
        self.assertEqual(len(changes), 1)
        self.assertIsNone(changes[0].suborder)

    def test_g_a_or_g_m_rule_is_rejected_from_primary_composite_path(self):
        rule = FunctionalHistoryRule(
            rule_id="GA-FORBIDDEN", source="G_A", event_time=Decimal("1"),
            causal_family="GA", provenance_ref="DGP#GA",
            set_enabled=True, vector_index=0, vector_value=1,
        )
        with self.assertRaises(ContractError):
            _apply_direct_zt_composite_rules(
                initial=FunctionalState(False, "NO_ADMISSION"),
                rules=(rule,), common_d2_stage=self.stage(),
                deployment_outcome=self.deployment(enabled_state=False),
            )

    def test_same_time_conflicting_writes_require_explicit_unique_suborders(self):
        rules = (
            FunctionalHistoryRule(
                rule_id="D2-ENABLE", source="D2", event_time=Decimal("1"),
                causal_family="D2-A", provenance_ref="DGP#A",
                set_enabled=True, d2_field="d_f_opening", d2_value=True,
            ),
            FunctionalHistoryRule(
                rule_id="D2-DISABLE", source="D2", event_time=Decimal("1"),
                causal_family="D2-B", provenance_ref="DGP#B",
                set_enabled=False, d2_field="d_f_opening", d2_value=True,
            ),
        )
        with self.assertRaises(ContractError):
            _apply_direct_zt_composite_rules(
                initial=FunctionalState(False, "NO_ADMISSION"),
                rules=rules, common_d2_stage=self.stage(),
                deployment_outcome=self.deployment(attempted=False),
            )

    def test_trajectory_status_cannot_write_admission_directly(self):
        trajectory_rule = FunctionalHistoryRule(
            rule_id="ZT-TRAJECTORY-SHORTCUT", source="TRAJECTORY",
            event_time=Decimal("2"), causal_family="ZT_TRAJECTORY",
            provenance_ref="DGP#ZT-TRAJECTORY", set_admission="ADMIT",
            trajectory_target_state="TARGET-1",
            trajectory_field="trajectory_status", trajectory_value="COMPLETED",
            trajectory_axis="Z_T",
        )
        with self.assertRaises(ContractError):
            _apply_direct_zt_composite_rules(
                initial=FunctionalState(False, "NO_ADMISSION"),
                rules=(trajectory_rule,), common_d2_stage=self.stage(),
                deployment_outcome=self.deployment(enabled_state=False),
            )

    def test_controller_must_read_the_common_independent_enabled_state(self):
        with self.assertRaises(ContractError):
            _apply_direct_zt_composite_rules(
                initial=FunctionalState(False, "NO_ADMISSION"),
                rules=(), common_d2_stage=self.stage(),
                deployment_outcome=self.deployment(enabled_state=True),
            )

    def test_attempt_schedule_is_common_and_claim_decision_is_arm_specific(self):
        control = self.deployment(z_t=0)
        treatment = self.deployment(z_t=1)
        validate_direct_zt_deployment_pair(control, treatment)
        no_attempt_control = self.deployment(z_t=0, attempted=False)
        no_attempt_treatment = self.deployment(z_t=1, attempted=False)
        validate_direct_zt_deployment_pair(no_attempt_control, no_attempt_treatment)
        mismatched_enabled_control = self.deployment(z_t=0, enabled_state=False)
        with self.assertRaises(ContractError):
            validate_direct_zt_deployment_pair(mismatched_enabled_control, treatment)
        with self.assertRaises(ContractError):
            validate_direct_zt_deployment_pair(no_attempt_control, treatment)

    def test_direct_trajectory_requires_valid_potential_identity(self):
        with self.assertRaises(ContractError):
            DirectZTTrajectoryPotential(
                design_id="DIRECT-ZT-001", design_version="001",
                interference_cluster_id="CLUSTER-1",
                cluster_membership_digest="c" * 64, cluster_roster_sha256="d" * 64,
                unit_id="SERVICE-1", z_t=0, target_state="TARGET-1", common_r_fingerprint="b" * 64, reach_state=1,
                selection_state=1, selected_route_id=None,
                execution_state=1, trajectory_status="COMPLETED",
            ).validate()


class DirectZTClusterIndexPerformanceContractTests(unittest.TestCase):
    def test_cluster_member_index_matches_reference_filter_and_is_sorted(self):
        pairs = {("C2", "U4"), ("C1", "U3"), ("C1", "U1"), ("C2", "U2")}
        optimized = _group_cluster_unit_members(pairs)
        reference = {
            cluster_id: sorted(unit_id for c_id, unit_id in pairs if c_id == cluster_id)
            for cluster_id in sorted({c_id for c_id, _ in pairs})
        }
        self.assertEqual(optimized, reference)
        self.assertEqual(optimized, {"C1": ["U1", "U3"], "C2": ["U2", "U4"]})


if __name__ == "__main__":
    unittest.main()
