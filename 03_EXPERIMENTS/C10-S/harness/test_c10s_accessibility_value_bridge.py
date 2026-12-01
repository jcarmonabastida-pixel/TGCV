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
