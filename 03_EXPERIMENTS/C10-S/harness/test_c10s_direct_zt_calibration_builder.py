from __future__ import annotations

import unittest

from c10s_direct_zt_calibration_builder import (
    build_native_direct_zt_experiment_plan,
    default_calibration_design_plan,
    build_direct_zt_controller_error_effect_curve,
)
from c10s_direct_zt_scenario_grid import (
    build_direct_zt_joint_boundary_scenarios,
    build_direct_zt_probability_sensitivity_grid,
)
from c10s_direct_zt_experiment import run_direct_zt_potential_chain
from c10s_direct_zt_need_pre_z import build_direct_zt_statistical_preflight, validate_direct_zt_balanced_factorial_support
from c10s_synthetic_components import digest
from run_c10s_direct_zt_calibration import (
    STATISTICAL_OUTPUT_CONTRACT, summarize_operating_characteristics,
)


class CalibrationOperatingCharacteristicContractTests(unittest.TestCase):
    def row(self, lower, upper, *, estimate=None, covered=False, disposition="IDENTIFIED"):
        return {
            "ci_lower": lower, "ci_upper": upper,
            "estimate_theta_t_qx": estimate,
            "covered": covered, "disposition": disposition,
        }

    def test_positive_truth_reports_point_estimator_recovery_and_interval_diagnostics(self):
        rows = (
            self.row(0.10, 0.40, estimate=0.20, covered=True),
            self.row(-0.40, -0.10, estimate=-0.10),
            self.row(-0.10, 0.20, estimate=0.00),
            self.row(None, None, disposition="MEASUREMENT_INDETERMINATE"),
        )
        result = summarize_operating_characteristics(rows, 0.25)
        self.assertEqual(result["hoeffding_interval_excludes_zero_diagnostic_rate"], 0.5)
        self.assertEqual(result["hoeffding_interval_directional_recovery_diagnostic_rate"], 0.25)
        self.assertEqual(result["hoeffding_interval_wrong_direction_exclusion_diagnostic_rate"], 0.25)
        self.assertEqual(result["point_estimate_sign_recovery_rate"], 0.25)
        self.assertEqual(result["point_estimate_wrong_direction_rate"], 0.25)
        self.assertAlmostEqual(result["mean_estimate"], 1/30)
        self.assertAlmostEqual(result["mean_absolute_error"], 0.65/3)
        self.assertAlmostEqual(result["root_mean_squared_error"], 0.25)
        self.assertEqual(result["measurement_abstention_rate"], 0.25)
        self.assertEqual(result["empirical_interval_coverage_diagnostic"], 0.25)

    def test_negative_truth_uses_negative_direction_for_point_recovery(self):
        rows = (
            self.row(-0.40, -0.10, estimate=-0.20, covered=True),
            self.row(0.10, 0.40, estimate=0.10),
            self.row(-0.10, 0.20, estimate=0.00),
            self.row(None, None, disposition="MEASUREMENT_INDETERMINATE"),
        )
        result = summarize_operating_characteristics(rows, -0.25)
        self.assertEqual(result["point_estimate_sign_recovery_rate"], 0.25)
        self.assertEqual(result["point_estimate_wrong_direction_rate"], 0.25)
        self.assertEqual(result["hoeffding_interval_directional_recovery_diagnostic_rate"], 0.25)
        self.assertEqual(result["hoeffding_interval_wrong_direction_exclusion_diagnostic_rate"], 0.25)

    def test_null_truth_reports_interval_exclusion_only_as_diagnostic(self):
        rows = (
            self.row(0.10, 0.40, estimate=0.10),
            self.row(-0.40, -0.10, estimate=-0.10),
            self.row(-0.10, 0.20, estimate=0.00, covered=True),
            self.row(None, None, disposition="MEASUREMENT_INDETERMINATE"),
        )
        result = summarize_operating_characteristics(rows, 0.0)
        self.assertEqual(result["hoeffding_interval_null_exclusion_diagnostic_rate"], 0.5)
        self.assertIsNone(result["point_estimate_sign_recovery_rate"])
        self.assertIsNone(result["point_estimate_wrong_direction_rate"])

    def test_candidate_thresholds_remain_explicitly_unaccepted(self):
        thresholds = STATISTICAL_OUTPUT_CONTRACT["candidate_decision_thresholds"]
        self.assertEqual(thresholds["status"], "NOT_ACCEPTED")
        self.assertIsNone(thresholds["minimum_relevant_effect"])
        self.assertEqual(thresholds["values"], [])
        self.assertTrue(STATISTICAL_OUTPUT_CONTRACT["abstentions_count_as_non_recoveries"])


class NativeDirectZTCalibrationBuilderTests(unittest.TestCase):
    def setUp(self):
        self.plan = build_native_direct_zt_experiment_plan(
            n_units=16,
            root_seed_hex="11" * 32,
            issuer_hmac_key=b"TGCV-native-direct-ZT-calibration-key-001",
            dgp_replicate_id="TEST-DGP-0001",
        )

    def test_native_population_is_independent_of_theta_a_fixture_factory(self):
        self.assertEqual(len(self.plan.world.units), 16)
        self.assertEqual(len(self.plan.world.q_x), 16)
        self.assertTrue(all(abs(row.mass - 1 / 16) < 1e-12 for row in self.plan.world.q_x))
        self.assertTrue(self.plan.world.dgp_id.startswith("C10S-DIRECT-ZT-CALIBRATION-DGP"))
        self.assertEqual(self.plan.source_configuration.source_world_dgp_id, self.plan.world.dgp_id)
        self.assertEqual(len(self.plan.source_configuration.opportunities), 4)
        self.assertEqual(
            len({row.opportunity_id for row in self.plan.source_configuration.opportunities}),
            4,
        )

    def test_factorial_support_and_statistical_preflight_use_source_derived_clusters(self):
        unit_ids = [unit.unit_id for unit in self.plan.world.units]
        qx = {
            unit.unit_id: 1 / 16
            for unit in self.plan.world.units
        }
        cells = {
            unit.unit_id: (
                self.plan.enabled_state_by_unit[unit.unit_id],
                self.plan.initial_functional_state_by_unit[unit.unit_id].admission_behavior,
            )
            for unit in self.plan.world.units
        }
        validate_direct_zt_balanced_factorial_support(
            q_x_mass_by_unit=qx, enabled_and_initial_admission_by_unit=cells,
        )
        from c10s_direct_zt_dgp_sources import materialize_direct_zt_sources, build_direct_zt_cluster_roster
        source = materialize_direct_zt_sources(self.plan.world, self.plan.source_configuration)
        roster_build = build_direct_zt_cluster_roster(
            self.plan.world, source, issuer_id=self.plan.issuer_id,
            issuer_hmac_key=self.plan.issuer_hmac_key,
            issued_at=self.plan.evidence_issued_at,
            valid_until=self.plan.evidence_valid_until,
            as_of=self.plan.evidence_as_of,
        )
        cluster_by_unit = {
            unit_id: cluster.interference_cluster_id
            for cluster in roster_build.roster.clusters
            for unit_id in cluster.member_service_unit_ids
        }
        preflight = build_direct_zt_statistical_preflight(
            q_x_mass_by_unit=qx,
            interference_cluster_id_by_unit=cluster_by_unit,
        )
        self.assertEqual(preflight.unit_count, 16)
        self.assertEqual(preflight.cluster_count, 4)
        self.assertAlmostEqual(preflight.effective_cluster_count, 4.0)
        self.assertTrue(all(len(cluster.member_service_unit_ids) == 4 for cluster in roster_build.roster.clusters))
        self.assertTrue(all(cluster.interference_resource_ids for cluster in source.partition.clusters))

    def test_all_27_scenarios_are_parameter_plans_and_native_chain_runs(self):
        one_factor = build_direct_zt_probability_sensitivity_grid(self.plan)
        boundaries = build_direct_zt_joint_boundary_scenarios(self.plan)
        self.assertEqual(len(one_factor), 19)
        self.assertEqual(len(boundaries), 8)
        self.assertEqual(len({row.scenario_id for row in one_factor + boundaries}), 27)
        run = run_direct_zt_potential_chain(self.plan)
        self.assertEqual(len(run.roster_build.roster.clusters), 4)
        self.assertEqual(len(run.accessibility_pairs_by_cluster), 4)
        self.assertEqual(len(run.structural_potentials), 32)
        self.assertEqual(len(run.reach_potentials), 32)
        self.assertEqual(len(run.trajectories), 32)
        self.assertEqual(len(run.deployment_outcomes), 32)
        self.assertEqual(len(run.event_histories), 32)
        self.assertEqual(run.need_pre_z_census.truth_1_count, 8)
        self.assertEqual(run.need_pre_z_census.truth_0_count, 8)
        run.parameterization_manifest.validate()


    def test_scenario_cache_reuses_only_invariant_chain_layers(self):
        scenarios = build_direct_zt_controller_error_effect_curve(self.plan)
        first_plan = scenarios[0].plan
        scenario_plan = scenarios[1].plan
        cache = {}

        first = run_direct_zt_potential_chain(first_plan, prepared_cache=cache)
        reused = run_direct_zt_potential_chain(scenario_plan, prepared_cache=cache)
        fresh = run_direct_zt_potential_chain(scenario_plan)

        self.assertIs(first.source_materialization, reused.source_materialization)
        self.assertIs(first.roster_build, reused.roster_build)
        self.assertIs(first.structural_potentials, reused.structural_potentials)
        self.assertIs(first.reach_potentials, reused.reach_potentials)
        self.assertIs(first.trajectories, reused.trajectories)
        self.assertEqual(reused.trajectories, fresh.trajectories)
        self.assertEqual(reused.deployment_outcomes, fresh.deployment_outcomes)
        self.assertEqual(reused.event_histories, fresh.event_histories)
        self.assertEqual(reused.value_truth, fresh.value_truth)
        self.assertEqual(reused.parameterization_manifest, fresh.parameterization_manifest)
        self.assertNotEqual(
            first.parameterization_manifest.parameterization_sha256,
            reused.parameterization_manifest.parameterization_sha256,
        )

    def test_known_truth_effect_curve_is_predeclared_and_domain_validated(self):
        curve = build_direct_zt_controller_error_effect_curve(self.plan)
        expected = default_calibration_design_plan().effect_grid_for_reporting
        self.assertEqual(tuple(row.level for row in curve), expected)
        self.assertEqual(len(curve), 7)
        for row in curve:
            row.validate()
            error = row.plan.deployment_config.controller_error_probability
            self.assertAlmostEqual(error, 0.5 - 3.0 * row.level)
            self.assertEqual(row.role, "EFFECT_CURVE")
            self.assertEqual(row.factor_id, "CONTROLLER_ERROR_TO_KNOWN_TRUTH_EFFECT")
        self.assertEqual(curve[0].plan.deployment_config.attempt_realization_probability, 1.0)
        self.assertEqual(curve[0].plan.trajectory_config.route_execution_probability[0][1], 1.0)

    def test_calibration_plan_is_bounded_and_confirmatory_scope_is_absent(self):
        plan = default_calibration_design_plan()
        self.assertEqual(plan.population_sizes, (16, 64, 256, 744))
        self.assertEqual(plan.assignment_replicates_per_cell, 100)
        self.assertEqual(plan.target_radii, (0.40,))
        self.assertEqual(plan.maximum_wall_minutes, 360)
        self.assertEqual(plan.maximum_parallel_jobs, 1)
        self.assertNotIn("theta_a", repr(plan).lower())
        self.assertNotIn("confirmatory", plan.scenario_policy.lower())


if __name__ == "__main__":
    unittest.main()
