from __future__ import annotations

import unittest

from c10s_direct_zt_calibration_preflight import (
    build_pre_dispatch_audit, verify_calibration_dispatch_eligibility,
)


class NativeDirectZTCalibrationPreflightTests(unittest.TestCase):
    def test_read_only_preflight_covers_all_sizes_without_assignments_or_outcomes(self):
        result = build_pre_dispatch_audit(
            root_seed_hex="22" * 32,
            issuer_key_hex=("33" * 32),
        )
        self.assertEqual(result["disposition"], "PASS")
        self.assertEqual(result["scope"], "READ_ONLY_PRE_DISPATCH_NO_POTENTIAL_OUTCOMES_NO_ASSIGNMENTS")
        self.assertEqual(
            [row["n_units"] for row in result["population_audits"]],
            [16, 64, 256, 744, 11808],
        )
        self.assertTrue(all(
            all(row["checks"].values()) for row in result["population_audits"]
        ))
        self.assertTrue(result["seed_domains_unique"])
        self.assertEqual(result["dispatch_eligibility"], "BLOCKED")
        self.assertEqual(result["dispatch_gate_status"]["1_dgp_source_fidelity"], "PASS")
        self.assertEqual(result["dispatch_gate_status"]["2_population_and_support"], "PASS")
        self.assertEqual(result["dispatch_gate_status"]["7_resource_budget"], "BLOCKED")
        self.assertEqual(result["dispatch_gate_status"]["8_workflow_identity"], "BLOCKED")
        self.assertEqual(result["dispatch_gate_status"]["9_read_only_audit"], "PARTIAL")
        self.assertEqual(result["clean_assignment_identity_audit"]["assignment_identity_count"], 7400)
        self.assertEqual(result["clean_assignment_identity_audit"]["unique_assignment_identity_count"], 7400)
        self.assertEqual(result["clean_assignment_identity_audit"]["assignment_seed_commitment_count"], 7400)
        self.assertEqual(result["clean_assignment_identity_audit"]["historical_records_imported"], 0)
        with self.assertRaises(PermissionError):
            verify_calibration_dispatch_eligibility(result)

        self.assertFalse(result["potential_outcomes_generated"])
        self.assertFalse(result["assignment_draws_generated"])
        self.assertFalse(result["confirmatory_execution_authorized"])
        self.assertFalse(result["legacy_theta_a_bank_consumed"])


if __name__ == "__main__":
    unittest.main()
