from __future__ import annotations

import math
from pathlib import Path
import tempfile
import unittest
from types import SimpleNamespace

from theta_a_calibration_protocol import (
    OuterWorldSamplingContract,
    ThetaACalibrationDesign,
    build_theta_a_candidate_scenario_roster,
)
from theta_a_confirmatory_runner import (
    ConfirmatoryRunnerError,
    _decision_row,
    compute_confirmatory_decisions,
    run_confirmatory_partition,
    verify_evaluation_seed_bank_archive,
)


class ThetaAConfirmatoryRunnerTests(unittest.TestCase):
    def _design(self):
        return ThetaACalibrationDesign(
            scenario_specs=build_theta_a_candidate_scenario_roster(),
            n_grid=(4,),
            outer_worlds_m=2,
            assignment_replicates_r=2,
            confidence_level=0.95,
            namespace="CONFIRMATORY-RUNNER-TEST",
            outer_world_sampling=OuterWorldSamplingContract(
                mode="FIXED_FINITE_SET",
                contract_id="TEST-FIXED-WORLDS",
                contract_version="1",
                target_distribution_id="TEST-M2",
                target_distribution_version="1",
            ),
        )

    def _fixtures(self, design, missing_interval=False):
        assignments = []
        records = []
        for scenario in design.scenario_specs:
            for m in range(design.outer_worlds_m):
                outer_id = f"outer-{m:06d}"
                for r in range(design.assignment_replicates_r):
                    assignments.append(SimpleNamespace(
                        scenario_id=scenario.scenario_id,
                        scenario_version=scenario.scenario_version,
                        n_units=4,
                        outer_world_id=outer_id,
                        assignment_replicate=r,
                    ))
                    if scenario.scenario_id == "THETA_A_POSITIVE_V1":
                        lower, upper = 0.1, 0.9
                        identification = "IDENTIFIED"
                        reason = None
                    elif scenario.scenario_id == "THETA_A_NEGATIVE_V1":
                        lower, upper = -0.9, -0.1
                        identification = "IDENTIFIED"
                        reason = None
                    elif scenario.scenario_id in (
                        "THETA_A_NULL_V1", "THETA_A_ALTERNATIVE_COMMON_V1",
                    ):
                        lower, upper = ((0.1, 0.9) if r == 0 else (-0.5, 0.5))
                        identification = "IDENTIFIED"
                        reason = None
                    else:
                        lower, upper = None, None
                        identification = "NOT_IDENTIFIED"
                        reason = scenario.dgp_profile.expected_abstention_reason
                    if missing_interval and scenario.scenario_id == "THETA_A_POSITIVE_V1" and r == 0:
                        lower, upper = None, None
                    records.append(SimpleNamespace(
                        scenario_id=scenario.scenario_id,
                        scenario_version=scenario.scenario_version,
                        n_units=4,
                        outer_world_id=outer_id,
                        assignment_replicate=r,
                        analyzer_identification=identification,
                        inference_lower_bound=lower,
                        inference_upper_bound=upper,
                        inference_covered=True if lower is not None else None,
                        inference_width=(upper - lower) if lower is not None else None,
                        point_estimate=0.5 if lower is not None else None,
                        truth=scenario.dgp_profile.expected_theta_a_truth or 0.0,
                        observed_abstention_reason=reason,
                    ))
        return tuple(assignments), tuple(records)

    def test_decision_rules_are_per_world_and_alternative_matches_null_event(self):
        design = self._design()
        assignments, records = self._fixtures(design)
        result = compute_confirmatory_decisions(design, assignments, records)
        decisions = {
            (row["scenario_id"], row["outer_world_id"], row["metric"]): row
            for row in result["decisions"]
        }
        positive = decisions[("THETA_A_POSITIVE_V1", "outer-000000", "directional_recovery_rate")]
        negative = decisions[("THETA_A_NEGATIVE_V1", "outer-000000", "directional_recovery_rate")]
        null = decisions[("THETA_A_NULL_V1", "outer-000000", "false_directional_attribution_rate")]
        alternative = decisions[("THETA_A_ALTERNATIVE_COMMON_V1", "outer-000000", "false_direct_attribution_rate")]
        nonidentified = decisions[("THETA_A_TARGET_SUPPORT_NONIDENTIFIED_V1", "outer-000000", "correct_abstention_rate")]
        self.assertEqual(positive["status"], "PASS")
        self.assertEqual(negative["status"], "PASS")
        self.assertEqual(null["rate"], 0.5)
        self.assertEqual(alternative["rate"], null["rate"])
        self.assertEqual(null["status"], "FAIL")
        self.assertEqual(alternative["status"], "FAIL")
        self.assertEqual(nonidentified["rate"], 1.0)
        self.assertEqual(nonidentified["status"], "PASS")
        self.assertEqual(result["type_i_error"], "NOT_DEFINED_NO_TEST_PROCEDURE")
        self.assertEqual(result["power"], "NOT_DEFINED_NO_TEST_PROCEDURE")

    def test_missing_interval_fails_closed_without_complete_case_denominator(self):
        design = self._design()
        assignments, records = self._fixtures(design, missing_interval=True)
        result = compute_confirmatory_decisions(design, assignments, records)
        positive = next(
            row for row in result["decisions"]
            if row["scenario_id"] == "THETA_A_POSITIVE_V1"
            and row["outer_world_id"] == "outer-000000"
            and row["metric"] == "directional_recovery_rate"
        )
        self.assertEqual(positive["denominator_planned_R"], 2)
        self.assertIsNone(positive["rate"])
        self.assertEqual(positive["status"], "NOT_EVALUABLE")

    def test_report_only_metric_does_not_require_a_decision_threshold(self):
        row = _decision_row(
            "S", "outer-000000", "coverage", "truth covered", 9, 10,
            None, "REPORT_ONLY", True,
        )
        self.assertEqual(row["status"], "REPORTED")
        self.assertEqual(row["rate"], 0.9)
        self.assertIsNotNone(row["mcse_binomial_within_fixed_world"])

    def test_scientific_execution_guard_precedes_file_access(self):
        with self.assertRaises(ConfirmatoryRunnerError):
            run_confirmatory_partition(
                "missing-seed-bank.zip", "unused-output",
                world_family_id="THETA_A_INTERACTION_BASE_V1",
                outer_world_id="outer-000000",
                execution_authorized=False,
            )

    def test_wrong_archive_hash_is_rejected_before_parsing(self):
        with tempfile.TemporaryDirectory() as directory:
            archive = Path(directory) / "wrong.zip"
            archive.write_bytes(b"not the frozen bank")
            with self.assertRaises(ConfirmatoryRunnerError):
                verify_evaluation_seed_bank_archive(archive)


if __name__ == "__main__":
    unittest.main()
