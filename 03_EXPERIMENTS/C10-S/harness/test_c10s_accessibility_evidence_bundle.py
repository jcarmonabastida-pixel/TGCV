"""Focused contract tests for the g_A accessibility evidence exposure.

These are software-contract tests only; they do not execute or confirm a
scientific experiment.
"""
from dataclasses import replace
import unittest

from c10s_synthetic_components import ContractError, digest
from theta_a_calibration_dgp import ThetaACalibrationDGPFactory


class AccessibilityEvidenceBundleTests(unittest.TestCase):
    def setUp(self):
        self.factory = ThetaACalibrationDGPFactory()

    def _result(self):
        fixture = self.factory.build_fixture("positive", n_units=4)
        return fixture, self.factory.run_pipeline(fixture)

    def test_pipeline_exposes_exact_cached_g_a_structural_reach_and_trajectory_potentials(self):
        fixture, result = self._result()
        structural = dict(result.g_a_structural_potentials)
        reach = dict(result.g_a_reach_potentials)
        trajectories = dict(result.g_a_trajectory_potentials)

        self.assertTrue(structural)
        self.assertEqual(set(structural), set(reach))
        self.assertEqual(
            set(trajectories),
            {
                (key[0], key[1], key[2], target)
                for key, row in reach.items()
                for target, _ in row.post.target_states
            },
        )
        self.assertEqual(
            {row.mapping_id for row in structural.values()},
            {fixture["g_a_structural_mapping_id"]},
        )
        self.assertEqual(
            {row.mapping_version for row in structural.values()},
            {fixture["g_a_structural_mapping_version"]},
        )
        self.assertTrue(result.g_a_accessibility_sha256)
        result.validate(
            grid=fixture["grid"],
            reach_config=fixture["reach_config"],
            g_a0=fixture["g_a0"],
            g_a1=fixture["g_a1"],
            assignment_config=fixture["assignment_config"],
            feasible_vectors_by_history=fixture["feasible"],
            r_common_certificates=fixture["r_common"],
        )

    def test_bundle_rejects_tampered_content_digest(self):
        fixture, result = self._result()
        tampered = replace(result, g_a_accessibility_sha256="0" * 64)
        with self.assertRaisesRegex(ContractError, "content hash"):
            tampered.validate(
                grid=fixture["grid"],
                reach_config=fixture["reach_config"],
                g_a0=fixture["g_a0"],
                g_a1=fixture["g_a1"],
                assignment_config=fixture["assignment_config"],
                feasible_vectors_by_history=fixture["feasible"],
                r_common_certificates=fixture["r_common"],
            )

    def test_bundle_rejects_missing_reach_potential(self):
        fixture, result = self._result()
        tampered = replace(result, g_a_reach_potentials=result.g_a_reach_potentials[:-1])
        with self.assertRaisesRegex(ContractError, "supports differ"):
            tampered.validate(
                grid=fixture["grid"],
                reach_config=fixture["reach_config"],
                g_a0=fixture["g_a0"],
                g_a1=fixture["g_a1"],
                assignment_config=fixture["assignment_config"],
                feasible_vectors_by_history=fixture["feasible"],
                r_common_certificates=fixture["r_common"],
            )


if __name__ == "__main__":
    unittest.main()
