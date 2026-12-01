"""Focused tests for fail-closed accessibility-to-B1-VCONT attribution."""
from dataclasses import replace
import unittest

from c10s_accessibility_value_bridge import adjudicate_accessibility_to_vcont
from theta_a_calibration_dgp import ThetaACalibrationDGPFactory


class AccessibilityValueBridgeTests(unittest.TestCase):
    def setUp(self):
        self.factory = ThetaACalibrationDGPFactory()

    def _run(self, mode):
        fixture = self.factory.build_fixture(mode, n_units=4)
        result = self.factory.run_pipeline(fixture)
        return fixture, result

    def test_positive_mapping_identifies_bounded_synthetic_accessibility_policy_effect(self):
        fixture, result = self._run("positive")
        bridge = adjudicate_accessibility_to_vcont(
            result, fixture["g_a0"], fixture["g_a1"],
        )
        self.assertEqual(
            bridge.classification,
            "ACCESSIBILITY_POLICY_EFFECT_IDENTIFIED_WITHIN_SYNTHETIC_DGP",
        )
        self.assertTrue(bridge.accessibility_policy_changed)
        self.assertTrue(bridge.trajectory_policy_changed)
        self.assertGreater(bridge.theta_a_policy_contrast, 0)
        self.assertEqual(bridge.direct_path_rule_ids, ())
        bridge.validate()

    def test_alternative_direct_g_a_path_forces_nonidentification_of_accessibility_attribution(self):
        fixture, result = self._run("alternative")
        bridge = adjudicate_accessibility_to_vcont(
            result, fixture["g_a0"], fixture["g_a1"],
        )
        self.assertEqual(
            bridge.classification,
            "NOT_IDENTIFIED_OR_MAPPING_NOT_SPECIFIC",
        )
        self.assertTrue(bridge.direct_path_rule_ids)
        bridge.validate()

    def test_identical_positive_fixture_replays_to_identical_bridge_hash(self):
        fixture_a, result_a = self._run("positive")
        fixture_b, result_b = self._run("positive")
        bridge_a = adjudicate_accessibility_to_vcont(
            result_a, fixture_a["g_a0"], fixture_a["g_a1"],
        )
        bridge_b = adjudicate_accessibility_to_vcont(
            result_b, fixture_b["g_a0"], fixture_b["g_a1"],
        )
        self.assertEqual(bridge_a.result_sha256, bridge_b.result_sha256)
        self.assertEqual(bridge_a.theta_a_policy_contrast, bridge_b.theta_a_policy_contrast)

    def test_common_r_mismatch_forces_nonidentification(self):
        fixture, result = self._run("positive")
        structural = list(result.g_a_structural_potentials)
        key, potential = structural[0]
        structural[0] = ((key[0], key[1], key[2] + "-MISMATCH"), potential)
        tampered = replace(
            result, g_a_structural_potentials=tuple(structural),
        )
        bridge = adjudicate_accessibility_to_vcont(
            tampered, fixture["g_a0"], fixture["g_a1"],
        )
        self.assertEqual(
            bridge.classification,
            "NOT_IDENTIFIED_OR_MAPPING_NOT_SPECIFIC",
        )

    def test_missing_bundle_fails_closed(self):
        fixture, result = self._run("null")
        bridge = adjudicate_accessibility_to_vcont(
            result, fixture["g_a0"], fixture["g_a1"],
        )
        self.assertEqual(
            bridge.classification,
            "NOT_IDENTIFIED_OR_MAPPING_NOT_SPECIFIC",
        )
        self.assertFalse(bridge.accessibility_policy_changed)


if __name__ == "__main__":
    unittest.main()
