import unittest

from run_c10s_direct_zt_calibration import (
    HISTORICAL_RECORDS_BY_N,
    NEW_PILOT_RECORDS_BY_N,
    benchmark_replicate_limit,
    project_runtime_budget,
)


class CalibrationResumeContractTests(unittest.TestCase):
    def test_benchmark_adds_one_replicate_after_zero_or_one_historical_rows(self):
        self.assertEqual(benchmark_replicate_limit(0, 100), 1)
        self.assertEqual(benchmark_replicate_limit(1, 100), 2)
        with self.assertRaisesRegex(ValueError, "empty or one-row"):
            benchmark_replicate_limit(2, 100)

    def test_historical_and_new_pilot_identity_accounting_is_frozen(self):
        self.assertEqual(sum(HISTORICAL_RECORDS_BY_N.values()), 9)
        self.assertEqual(sum(NEW_PILOT_RECORDS_BY_N.values()), 10)
        self.assertEqual(HISTORICAL_RECORDS_BY_N, {16: 2, 64: 2, 256: 2, 744: 2, 11808: 1})
        self.assertEqual(NEW_PILOT_RECORDS_BY_N, {16: 2, 64: 2, 256: 2, 744: 2, 11808: 2})

    def test_projection_counts_7381_primary_and_7400_clean_replay_with_history(self):
        scenario_counts = {16: 34, 64: 10, 256: 10, 744: 10, 11808: 10}
        measurements = []
        for n in scenario_counts:
            for scenario in ("CENTRAL", "ADVERSE"):
                measurements.append({
                    "n_units": n, "scenario_id": scenario, "replicate_count": 1,
                    "builder_seconds": 1.0, "scenario_catalog_seconds": 2.0,
                    "scenario_setup_seconds": 3.0, "replicate_seconds": 4.0,
                })
        result = project_runtime_budget(
            measurements, scenario_counts, assignment_replicates=100,
            elapsed_before_projection=3043.131721383,
        )
        self.assertEqual(result["historical_recovered_records"], 9)
        self.assertEqual(result["new_pilot_records"], 10)
        self.assertEqual(result["records_counted_after_pilot"], 19)
        self.assertEqual(result["remaining_after_pilot"], 7381)
        self.assertEqual(result["primary_remaining_records"], 7381)
        self.assertEqual(result["clean_replay_records"], 7400)
        self.assertEqual(result["historical_elapsed_seconds"], 3043.131721383)
        self.assertGreater(result["projected_total_seconds"], result["historical_elapsed_seconds"])
        self.assertEqual(sum(x["primary_remaining_records"] for x in result["population_projections"].values()), 7381)
        self.assertEqual(sum(x["clean_replay_records"] for x in result["population_projections"].values()), 7400)

    def test_projection_rejects_missing_or_double_counted_pilot_measurements(self):
        scenario_counts = {16: 34, 64: 10, 256: 10, 744: 10, 11808: 10}
        with self.assertRaisesRegex(ValueError, "two newly measured"):
            project_runtime_budget([], scenario_counts)


if __name__ == "__main__":
    unittest.main()
