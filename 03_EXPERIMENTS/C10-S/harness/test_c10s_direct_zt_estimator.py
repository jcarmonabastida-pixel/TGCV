"""Unit tests for the observed-data direct-Z_T HT accumulator."""
from __future__ import annotations

import unittest

from decimal import Decimal

from c10s_synthetic_components import (
    ContractError, EventHistoryGenerationSpec, FunctionalState,
    FunctionalStateChange, IntervalGrid, SyntheticWorldBuilder, generate_event_history,
)
from theta_a_calibration_dgp import ThetaACalibrationDGPFactory
from c10s_direct_zt_value_bridge import compute_direct_zt_vcont_truth
from c10s_direct_zt_pipeline import DirectZTClusterAssignment
from c10s_direct_zt_estimator import (
    DirectZTObservedClusterContribution,
    estimate_direct_zt_theta_t_ht,
)


class DirectZTObservedEstimatorTests(unittest.TestCase):
    def assignment(self, cluster, z_t, members):
        return DirectZTClusterAssignment(
            "DIRECT-ZT-001", "001", "REP-1", cluster, tuple(members),
            z_t, 0.5, "STRATUM-1", ("a" if cluster == "C1" else "b") * 64,
        )

    def test_ht_uses_preweighted_observed_cluster_mass(self):
        records = (
            DirectZTObservedClusterContribution(
                self.assignment("C1", 1, ("U1", "U2")),
                0.38, "QX-WEIGHTER#C1", "OBS#C1",
            ),
            DirectZTObservedClusterContribution(
                self.assignment("C2", 0, ("U3",)),
                0.20, "QX-WEIGHTER#C2", "OBS#C2",
            ),
        )
        result = estimate_direct_zt_theta_t_ht(records)
        self.assertAlmostEqual(result.theta_t_hat, 0.36)
        self.assertEqual(result.cluster_count, 2)
        self.assertEqual(result.service_unit_count, 3)
        self.assertEqual(
            result.input_boundary,
            "OBSERVED_CLUSTER_ASSIGNMENT_PLUS_RESTRICTED_QX_WEIGHTED_OUTCOME_MASS",
        )
        self.assertEqual(
            result.variance_status,
            "NOT_SPECIFIED_PENDING_FROZEN_CLUSTER_DESIGN",
        )

    def test_duplicate_interference_cluster_is_rejected(self):
        first = DirectZTObservedClusterContribution(
            self.assignment("C1", 1, ("U1",)), 0.2, "W1", "O1",
        )
        second = DirectZTObservedClusterContribution(
            self.assignment("C1", 0, ("U2",)), 0.1, "W2", "O2",
        )
        with self.assertRaises(ContractError):
            estimate_direct_zt_theta_t_ht((first, second))

    def test_invalid_assignment_probability_is_rejected(self):
        with self.assertRaises(ContractError):
            DirectZTClusterAssignment(
                "DIRECT-ZT-001", "001", "REP-1", "C1", ("U1",),
                1, 0.0, "STRATUM-1", "c" * 64,
            ).validate()



class DirectZTValueTruthTests(unittest.TestCase):
    def setUp(self):
        fixture = ThetaACalibrationDGPFactory().build_fixture("positive", n_units=2)
        self.world = SyntheticWorldBuilder().generate(
            fixture["world_config"], fixture["d2_config"],
        )
        self.design_id = "DIRECT-ZT-TRUTH-TEST"
        self.design_version = "001"
        self.cluster_by_unit = {unit.unit_id: "CLUSTER-1" for unit in self.world.units}
        self.common_r = {
            ("CLUSTER-1", unit.unit_id): "b" * 64 for unit in self.world.units
        }
        self.grid = IntervalGrid(
            boundaries=(Decimal("0"), Decimal("1"), Decimal("2")),
            grid_id="GRID-DIRECT-ZT-TRUTH",
            grid_version="001",
        )

    def histories(self):
        result = {}
        for index, unit in enumerate(sorted(self.world.units, key=lambda row: row.unit_id)):
            cluster = self.cluster_by_unit[unit.unit_id]
            common_r = self.common_r[(cluster, unit.unit_id)]
            for z_t in (0, 1):
                initial = FunctionalState(
                    True, "NO_ADMISSION", "STANDARD", "PROFILE-1", "001",
                )
                changes = ()
                if index == 0 and z_t == 1:
                    changes = (
                        FunctionalStateChange(
                            Decimal("1"),
                            FunctionalState(True, "ADMIT", "STANDARD", "PROFILE-1", "001"),
                            "PKG_FOCAL_CONTROLLER", "TEST-CONTROLLER-EVENT", None,
                        ),
                    )
                potential_id = (
                    f"{self.design_id}:{self.design_version}:{cluster}:"
                    f"{unit.unit_id}:Z_T{z_t}:R:{common_r}"
                )
                run_id = "RUN-DIRECT-ZT-TRUTH-001"
                history = generate_event_history(EventHistoryGenerationSpec(
                    history_id=f"{run_id}:{potential_id}",
                    history_version="001", run_id=run_id,
                    world_id=self.world.world_id, world_version=self.world.world_version,
                    dgp_version=self.world.dgp_version, unit_id=unit.unit_id,
                    potential_id=potential_id,
                    adjudication_rules_version="B1-GATE154-001",
                    support_start=Decimal("0"), support_end=Decimal("2"),
                    initial_post_z_state=initial, changes=changes,
                    profile_config_id="PROFILE-1", profile_config_version="001",
                ))
                result[(cluster, unit.unit_id, z_t)] = history
        return result

    def test_theta_t_truth_is_qx_weighted_cluster_effect_on_admission_continuity(self):
        histories = self.histories()
        bundle = compute_direct_zt_vcont_truth(
            design_id=self.design_id, design_version=self.design_version,
            world=self.world, histories_by_cluster_unit_z_t=histories,
            interference_cluster_id_by_unit=self.cluster_by_unit,
            common_r_fingerprint_by_cluster_unit=self.common_r,
            grid=self.grid,
        )
        q_x_by_history = {row.history_ref: row.mass for row in self.world.q_x}
        first_unit = sorted(self.world.units, key=lambda row: row.unit_id)[0]
        expected = 0.5 * q_x_by_history[first_unit.d2_baseline.baseline_history_ref]
        self.assertAlmostEqual(bundle.theta_t_truth, expected)
        self.assertEqual(bundle.value_construct_id, "TGCV_VALUE")
        self.assertEqual(bundle.value_dimension_id, "ADMISSION_CONTINUITY")
        self.assertEqual(bundle.outcome_id, "V_CONT")
        self.assertEqual(bundle.visibility, "EVALUATOR_ONLY")
        self.assertEqual(bundle.cluster_contributions[0].member_service_unit_ids,
                         tuple(sorted(self.cluster_by_unit)))
        bundle.validate()

    def test_theta_t_truth_rejects_missing_potential_history(self):
        histories = self.histories()
        histories.pop(next(iter(histories)))
        with self.assertRaises(ContractError):
            compute_direct_zt_vcont_truth(
                design_id=self.design_id, design_version=self.design_version,
                world=self.world, histories_by_cluster_unit_z_t=histories,
                interference_cluster_id_by_unit=self.cluster_by_unit,
                common_r_fingerprint_by_cluster_unit=self.common_r,
                grid=self.grid,
            )


if __name__ == "__main__":
    unittest.main()
