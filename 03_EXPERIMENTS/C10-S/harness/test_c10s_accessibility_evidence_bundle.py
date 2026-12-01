"""Focused contract tests for the cache-backed g_A accessibility evidence bundle."""
from dataclasses import replace
import unittest

from c10s_accessibility_evidence_bundle import build_accessibility_evidence_bundle
from c10s_synthetic_components import ContractError
from theta_a_calibration_dgp import ThetaACalibrationDGPFactory


class AccessibilityEvidenceBundleTests(unittest.TestCase):
    def setUp(self):
        self.factory = ThetaACalibrationDGPFactory()

    def _result(self):
        fixture = self.factory.build_fixture("positive", n_units=4)
        result = self.factory.run_pipeline(fixture)
        adapter = build_accessibility_evidence_bundle(
            result, fixture, self.factory._static_component_cache,
        )
        self.assertTrue(adapter.g_a_accessibility_sha256)
        return fixture, adapter

    def test_bundle_exposes_exact_cached_g_a_structural_reach_and_trajectory_potentials(self):
        fixture, adapter = self._result()
        structural = dict(adapter.g_a_structural_potentials)
        reach = dict(adapter.g_a_reach_potentials)
        trajectories = dict(adapter.g_a_trajectory_potentials)
        self.assertTrue(structural)
        self.assertEqual(set(structural), set(reach))
        self.assertEqual(
            set(trajectories),
            {(key[0], key[1], key[2], target)
             for key, row in reach.items() for target, _ in row.post.target_states},
        )
        self.assertEqual(
            {row.mapping_id for row in structural.values()},
            {fixture["g_a_structural_mapping_id"]},
        )
        self.assertEqual(
            {row.mapping_version for row in structural.values()},
            {fixture["g_a_structural_mapping_version"]},
        )
        adapter.validate()

    def test_bundle_rejects_tampered_content_digest(self):
        fixture, adapter = self._result()
        tampered = replace(adapter, g_a_accessibility_sha256="0" * 64)
        with self.assertRaisesRegex(ContractError, "content hash"):
            tampered.validate()

    def test_bundle_rejects_missing_reach_potential(self):
        fixture, adapter = self._result()
        tampered = replace(adapter, g_a_reach_potentials=adapter.g_a_reach_potentials[:-1])
        with self.assertRaisesRegex(ContractError, "supports differ"):
            tampered.validate()


if __name__ == "__main__":
    unittest.main()
