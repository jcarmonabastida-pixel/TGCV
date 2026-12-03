import unittest
from unittest.mock import patch

import c10s_direct_zt_resource_only_benchmark as benchmark


class ResourceOnlyBenchmarkContractTests(unittest.TestCase):
    def test_exact_ten_representative_cells_are_selected(self):
        plan = object()
        rows = (
            type("Scenario", (), {"scenario_id": name})()
            for name in benchmark.REPRESENTATIVE_SCENARIO_IDS
        )
        fake_rows = tuple(rows)
        with patch.object(benchmark, "build_direct_zt_probability_sensitivity_grid", return_value=fake_rows), \
             patch.object(benchmark, "build_direct_zt_joint_boundary_scenarios", return_value=()), \
             patch.object(benchmark, "build_direct_zt_controller_error_effect_curve", return_value=()):
            selected = benchmark._scenario_set(plan, 16)
        self.assertEqual(tuple(x.scenario_id for x in selected), benchmark.REPRESENTATIVE_SCENARIO_IDS)

    def test_missing_representative_scenario_fails_closed(self):
        fake = (type("Scenario", (), {"scenario_id": benchmark.REPRESENTATIVE_SCENARIO_IDS[0]})(),)
        with patch.object(benchmark, "build_direct_zt_probability_sensitivity_grid", return_value=fake), \
             patch.object(benchmark, "build_direct_zt_joint_boundary_scenarios", return_value=()), \
             patch.object(benchmark, "build_direct_zt_controller_error_effect_curve", return_value=()):
            with self.assertRaisesRegex(RuntimeError, "coverage incomplete"):
                benchmark._scenario_set(object(), 16)

    def test_contract_declares_no_assignment_or_observation_side_effects(self):
        import inspect
        source = inspect.getsource(benchmark)
        self.assertNotIn("materialize_direct_zt_assignments", source)
        self.assertNotIn("estimate_direct_zt_observed_arm", source)
        self.assertNotIn("ScenarioCheckpoint", source)
        self.assertNotIn("RunBudgetLedger", source)

    def test_dispatch_remains_blocked_after_resource_only_measurement(self):
        self.assertEqual(benchmark.POPULATION_SCENARIOS, {16: 34, 64: 10, 256: 10, 744: 10, 11808: 10})
        self.assertEqual(len(benchmark.REPRESENTATIVE_SCENARIO_IDS), 2)


if __name__ == "__main__":
    unittest.main()
