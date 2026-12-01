"""Focused tests for fail-closed accessibility-to-B1-VCONT attribution."""
from dataclasses import replace
import unittest

from c10s_accessibility_value_bridge import (
    _history_level_outcome_linkage,
    adjudicate_accessibility_to_vcont,
)
from c10s_synthetic_components import ContractError, digest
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
        nonzero_histories = {history_ref for history_ref, contrast
                             in bridge.per_history_vcont_contrast if abs(contrast) > 1e-12}
        attribution_support = dict(bridge.per_history_vcont_attribution_supported)
        self.assertTrue(nonzero_histories)
        self.assertTrue(all(attribution_support[history_ref]
                            for history_ref in nonzero_histories))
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

    def test_history_level_linkage_rejects_vcont_effect_outside_accessibility_trajectory_support(self):
        valid, support = _history_level_outcome_linkage(
            (("h1", 0.25), ("h2", 0.0)),
            (("h1", True), ("h2", True)),
            (("h1", False), ("h2", True)),
            tolerance=1e-12,
        )
        self.assertFalse(valid)
        self.assertEqual(dict(support), {"h1": True, "h2": False})

    def test_history_level_linkage_accepts_zero_effect_only_with_mechanism_support(self):
        valid, support = _history_level_outcome_linkage(
            (("h1", 0.0), ("h2", 0.0)),
            (("h1", True), ("h2", False)),
            (("h1", True), ("h2", False)),
            tolerance=1e-12,
        )
        self.assertTrue(valid)
        self.assertEqual(dict(support), {"h1": True, "h2": False})

    def test_truth_world_identity_mismatch_is_rejected(self):
        fixture, result = self._run("positive")
        bundle = result.theta_a_truth
        payload = {
            "world_id": "OTHER-WORLD",
            "world_version": bundle.world_version,
            "dgp_id": bundle.dgp_id,
            "dgp_version": bundle.dgp_version,
            "theta_a_truth": bundle.theta_a_truth,
            "grid_id": bundle.grid_id,
            "grid_version": bundle.grid_version,
            "event_history_manifest": bundle.event_history_manifest,
        }
        tampered_bundle = replace(
            bundle, world_id="OTHER-WORLD", result_sha256=digest(payload),
        )
        tampered_result = replace(result, theta_a_truth=tampered_bundle)
        with self.assertRaisesRegex(
            ContractError, "world/DGP identity differs from accessibility evidence world",
        ):
            adjudicate_accessibility_to_vcont(
                tampered_result, fixture["g_a0"], fixture["g_a1"],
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
