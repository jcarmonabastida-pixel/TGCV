"""Unit tests for composite D2-background plus direct-Z_T EventHistory rules."""
from __future__ import annotations

import unittest
from decimal import Decimal

from c10s_synthetic_components import ContractError, D2PotentialStage, FunctionalState
from c10s_functional_history import (
    DirectZTTrajectoryPotential,
    FunctionalHistoryRule,
    _apply_direct_zt_composite_rules,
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

    def trajectory(self, status="COMPLETED", execution=1):
        return DirectZTTrajectoryPotential(
            design_id="DIRECT-ZT-001", design_version="001",
            interference_cluster_id="CLUSTER-1", unit_id="SERVICE-1",
            z_t=1, target_state="TARGET-1", reach_state=1,
            selection_state=1, selected_route_id="ROUTE-1",
            execution_state=execution, trajectory_status=status,
        )

    def test_composite_applies_common_d2_and_direct_zt_trajectory_rules(self):
        initial = FunctionalState(False, "NO_ADMISSION")
        d2_rule = FunctionalHistoryRule(
            rule_id="D2-COMMON-ENABLE", source="D2",
            event_time=Decimal("1"), causal_family="COMMON_D2",
            provenance_ref="DGP#D2-COMMON", set_enabled=True,
            d2_field="d_f_opening", d2_value=True,
        )
        trajectory_rule = FunctionalHistoryRule(
            rule_id="ZT-TRAJECTORY-ADMIT", source="TRAJECTORY",
            event_time=Decimal("2"), causal_family="ZT_TRAJECTORY",
            provenance_ref="DGP#ZT-TRAJECTORY", set_admission="ADMIT",
            trajectory_target_state="TARGET-1",
            trajectory_field="trajectory_status", trajectory_value="COMPLETED",
            trajectory_axis="Z_T",
        )
        changes = _apply_direct_zt_composite_rules(
            initial=initial, rules=(d2_rule, trajectory_rule),
            common_d2_stage=self.stage(),
            trajectories_by_target={"TARGET-1": self.trajectory()},
        )
        self.assertEqual(len(changes), 2)
        self.assertTrue(changes[0].state_after.enabled)
        self.assertEqual(changes[0].state_after.admission_behavior, "NO_ADMISSION")
        self.assertEqual(changes[1].state_after.admission_behavior, "ADMIT")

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
                trajectories_by_target={},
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
                trajectories_by_target={},
            )

    def test_direct_trajectory_requires_valid_potential_identity(self):
        with self.assertRaises(ContractError):
            DirectZTTrajectoryPotential(
                design_id="DIRECT-ZT-001", design_version="001",
                interference_cluster_id="CLUSTER-1", unit_id="SERVICE-1",
                z_t=0, target_state="TARGET-1", reach_state=1,
                selection_state=1, selected_route_id=None,
                execution_state=1, trajectory_status="COMPLETED",
            ).validate()


if __name__ == "__main__":
    unittest.main()
