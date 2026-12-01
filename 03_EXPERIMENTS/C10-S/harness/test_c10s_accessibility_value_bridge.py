"""Focused tests for fail-closed accessibility-to-B1-VCONT attribution."""
from dataclasses import replace
from decimal import Decimal
import unittest

from c10s_accessibility_evidence_bundle import build_accessibility_evidence_bundle
from c10s_accessibility_value_bridge import (
    _history_level_outcome_linkage,
    adjudicate_accessibility_to_vcont,
)
from c10s_synthetic_components import ContractError, digest
from c10s_functional_history import FunctionalHistoryRule
from theta_a_calibration_dgp import ThetaACalibrationDGPFactory
from theta_a_calibration_protocol import ThetaACalibrationDGPProfile, ThetaACalibrationScenario


class AccessibilityValueBridgeTests(unittest.TestCase):
    def setUp(self):
        self.factory = ThetaACalibrationDGPFactory()

    def _run(self, mode):
        fixture = self.factory.build_fixture(mode, n_units=4)
        result = self.factory.run_pipeline(fixture)
        adapter = build_accessibility_evidence_bundle(
            result, fixture, self.factory._static_component_cache,
        )
        return fixture, adapter

    def _run_null_mediated_fixture(self):
        # Development-only test fixture: reuse the frozen positive DGP and add
        # a second trajectory-state response so both potential trajectories
        # interrupt admission. Accessibility and trajectory distributions
        # still differ, while B1 VCONT is equal across policy arms.
        fixture = self.factory.build_fixture("positive", n_units=4)
        compensating_rule = FunctionalHistoryRule(
            rule_id="TEST-GA-FOCAL-COMPLETED-ALSO-INTERRUPTS-ADMISSION",
            source="TRAJECTORY",
            event_time=Decimal("1"),
            causal_family="TEST_NULL_MEDIATED_TRAJECTORY_PATH",
            provenance_ref="SOFTWARE-CONTRACT-TEST#NULL-MEDIATED",
            set_admission="NO_ADMISSION",
            trajectory_target_state="TARGET",
            trajectory_field="trajectory_status",
            trajectory_axis="G_A",
            trajectory_value="COMPLETED",
        )
        fixture["functional_config"] = replace(
            fixture["functional_config"],
            mechanism_id="TEST-NULL-MEDIATED-MECHANISM",
            run_id="RUN-TEST-NULL-MEDIATED",
            rules=fixture["functional_config"].rules + (compensating_rule,),
        )
        result = self.factory.run_pipeline(fixture)
        adapter = build_accessibility_evidence_bundle(
            result, fixture, self.factory._static_component_cache,
        )
        return fixture, adapter

    def test_positive_mapping_identifies_bounded_synthetic_accessibility_policy_effect(self):
        fixture, adapter = self._run("positive")
        bridge = adjudicate_accessibility_to_vcont(adapter, fixture["g_a0"], fixture["g_a1"])
        self.assertEqual(bridge.classification, "ACCESSIBILITY_POLICY_EFFECT_IDENTIFIED_WITHIN_SYNTHETIC_DGP")
        self.assertTrue(bridge.accessibility_policy_changed)
        self.assertTrue(bridge.trajectory_policy_changed)
        self.assertEqual(bridge.mapping_vector_indices, (0,))
        self.assertTrue(bridge.non_mapping_policy_coordinates_fixed)
        self.assertTrue(bridge.structural_outcome_common_r_linkage_valid)
        nonzero = {h for h, contrast in bridge.per_history_vcont_contrast if abs(contrast) > 1e-12}
        support = dict(bridge.per_history_vcont_attribution_supported)
        self.assertTrue(nonzero)
        self.assertTrue(all(support[h] for h in nonzero))
        self.assertGreater(bridge.theta_a_policy_contrast, 0)
        self.assertEqual(bridge.direct_path_rule_ids, ())
        bridge.validate()

    def test_negative_accessibility_path_is_classified_as_adverse_not_positive(self):
        fixture, adapter = self._run("negative")
        bridge = adjudicate_accessibility_to_vcont(adapter, fixture["g_a0"], fixture["g_a1"])
        self.assertEqual(bridge.classification, "ZERO_OR_ADVERSE_WITHIN_SYNTHETIC_DGP")
        self.assertTrue(bridge.accessibility_policy_changed)
        self.assertTrue(bridge.trajectory_policy_changed)
        self.assertLess(bridge.theta_a_policy_contrast, 0)
        nonzero = {h for h, contrast in bridge.per_history_vcont_contrast if abs(contrast) > 1e-12}
        support = dict(bridge.per_history_vcont_attribution_supported)
        self.assertTrue(nonzero)
        self.assertTrue(all(support[h] for h in nonzero))
        self.assertEqual(bridge.direct_path_rule_ids, ())
        bridge.validate()

    def test_zero_vcont_effect_with_accessibility_and_trajectory_changes_is_classified_null(self):
        fixture, adapter = self._run_null_mediated_fixture()
        bridge = adjudicate_accessibility_to_vcont(adapter, fixture["g_a0"], fixture["g_a1"])
        self.assertEqual(bridge.classification, "ZERO_OR_ADVERSE_WITHIN_SYNTHETIC_DGP")
        self.assertTrue(bridge.accessibility_policy_changed)
        self.assertTrue(bridge.trajectory_policy_changed)
        self.assertAlmostEqual(bridge.theta_a_policy_contrast, 0.0, delta=1e-12)
        self.assertTrue(all(abs(value) <= 1e-12 for _, value in bridge.per_history_vcont_contrast))
        self.assertTrue(all(supported for _, supported in bridge.per_history_vcont_attribution_supported))
        self.assertEqual(bridge.direct_path_rule_ids, ())
        bridge.validate()

    def test_missing_target_history_in_policy_support_forces_nonidentification(self):
        fixture, adapter = self._run("positive")
        bridge = adjudicate_accessibility_to_vcont(adapter, fixture["g_a0"], fixture["g_a1"][:-1])
        self.assertEqual(bridge.classification, "NOT_IDENTIFIED_OR_MAPPING_NOT_SPECIFIC")

    def test_typed_target_only_population_support_forces_bundle_abstention(self):
        fixture = self.factory.build_fixture("positive", n_units=4)
        profile = ThetaACalibrationDGPProfile(
            profile_id="TEST-TARGET-ONLY-SUPPORT",
            profile_version="1",
            structural_support_contract_id="TEST-TARGET-ONLY-CONTRACT",
            structural_support_contract_version="1",
            support_relation="TARGET_HAS_UNSUPPORTED_HISTORIES",
            target_unsupported_history_masses=(("TARGET-ONLY-HISTORY-TEST", 0.2),),
            expected_abstention_reason="TARGET_HISTORY_OUTSIDE_SOURCE_SUPPORT",
            generator_variant="positive_target_only",
            expected_theta_a_truth=None,
        )
        scenario = ThetaACalibrationScenario(
            scenario_id="TEST-TARGET-ONLY-SCENARIO",
            scenario_version="1",
            world_version="1",
            dgp_id="DGP-INTERVAL-INTEGRATION-INTERACTION",
            dgp_version="1",
            roster_version="1",
            unit_id_prefix="U",
            expected_identification="NOT_IDENTIFIED",
            unit_independence_certified=False,
            dgp_profile=profile,
        )
        fixture = self.factory.configure_target_only_support_fixture(fixture, scenario)
        result = self.factory.run_pipeline(fixture)
        adapter = build_accessibility_evidence_bundle(
            result, fixture, self.factory._static_component_cache,
        )
        self.assertEqual(adapter.g_a_accessibility_sha256, "")
        bridge = adjudicate_accessibility_to_vcont(adapter, fixture["g_a0"], fixture["g_a1"])
        self.assertEqual(bridge.classification, "NOT_IDENTIFIED_OR_MAPPING_NOT_SPECIFIC")
        self.assertFalse(bridge.accessibility_policy_changed)
        self.assertFalse(bridge.trajectory_policy_changed)

    def test_target_history_outside_source_qx_support_fails_closed_at_bundle_boundary(self):
        fixture, adapter = self._run("positive")
        from dataclasses import replace as dc_replace
        altered_world = dc_replace(adapter.world, q_x=adapter.world.q_x[:-1])
        altered_result = dc_replace(adapter.base_result, world=altered_world)
        incomplete = build_accessibility_evidence_bundle(
            altered_result, fixture, self.factory._static_component_cache,
        )
        self.assertEqual(incomplete.g_a_accessibility_sha256, "")
        bridge = adjudicate_accessibility_to_vcont(incomplete, fixture["g_a0"], fixture["g_a1"])
        self.assertEqual(bridge.classification, "NOT_IDENTIFIED_OR_MAPPING_NOT_SPECIFIC")
        self.assertFalse(bridge.accessibility_policy_changed)
        self.assertFalse(bridge.trajectory_policy_changed)

    def test_non_accessibility_vector_coordinate_change_forces_nonidentification(self):
        fixture, adapter = self._run("positive")
        changed_first_policy = replace(
            fixture["g_a1"][0],
            distribution=(((1.0, 1.0, 0.0, 0.0), 1.0),),
        )
        altered_g_a1 = (changed_first_policy,) + fixture["g_a1"][1:]
        bridge = adjudicate_accessibility_to_vcont(adapter, fixture["g_a0"], altered_g_a1)
        self.assertFalse(bridge.non_mapping_policy_coordinates_fixed)
        self.assertEqual(bridge.classification, "NOT_IDENTIFIED_OR_MAPPING_NOT_SPECIFIC")

    def test_positive_bridge_exposes_exact_qx_masses_and_reproduces_weighted_aggregate(self):
        fixture, adapter = self._run("positive")
        bridge = adjudicate_accessibility_to_vcont(adapter, fixture["g_a0"], fixture["g_a1"])
        self.assertTrue(bridge.policy_truth_binding_valid)
        self.assertTrue(bridge.q_x_support_valid)
        self.assertTrue(bridge.q_x_weighting_valid)
        self.assertTrue(bridge.event_history_support_valid)
        masses = dict(bridge.per_history_q_x_mass)
        contrasts = dict(bridge.per_history_vcont_contrast)
        self.assertEqual(set(masses), set(contrasts))
        self.assertAlmostEqual(
            sum(masses[h] * contrasts[h] for h in contrasts),
            bridge.theta_a_policy_contrast,
            delta=1e-12,
        )

    def test_policy_vectors_not_bound_to_vcont_truth_force_nonidentification(self):
        fixture, adapter = self._run("positive")
        changed_first_policy = replace(
            fixture["g_a1"][0],
            distribution=(((1.0, 0.0, 1.0, 0.0), 1.0),),
        )
        altered_g_a1 = (changed_first_policy,) + fixture["g_a1"][1:]
        bridge = adjudicate_accessibility_to_vcont(adapter, fixture["g_a0"], altered_g_a1)
        self.assertFalse(bridge.policy_truth_binding_valid)
        self.assertEqual(bridge.classification, "NOT_IDENTIFIED_OR_MAPPING_NOT_SPECIFIC")

    def test_qx_mass_tampering_is_detected_even_when_masses_still_sum_to_one(self):
        fixture, adapter = self._run("positive")
        truth_bundle = adapter.theta_a_truth
        truth = truth_bundle.theta_a_truth
        rows = list(truth.contributions)
        rows[0] = replace(rows[0], q_x_mass=rows[0].q_x_mass + 0.01)
        rows[1] = replace(rows[1], q_x_mass=rows[1].q_x_mass - 0.01)
        tampered_truth = replace(truth, contributions=tuple(rows))
        bundle_payload = {
            "world_id": truth_bundle.world_id,
            "world_version": truth_bundle.world_version,
            "dgp_id": truth_bundle.dgp_id,
            "dgp_version": truth_bundle.dgp_version,
            "theta_a_truth": tampered_truth,
            "grid_id": truth_bundle.grid_id,
            "grid_version": truth_bundle.grid_version,
            "event_history_manifest": truth_bundle.event_history_manifest,
        }
        tampered_bundle = replace(
            truth_bundle,
            theta_a_truth=tampered_truth,
            result_sha256=digest(bundle_payload),
        )
        tampered_base = replace(adapter.base_result, theta_a_truth=tampered_bundle)
        tampered_adapter = replace(adapter, base_result=tampered_base)
        bridge = adjudicate_accessibility_to_vcont(
            tampered_adapter, fixture["g_a0"], fixture["g_a1"],
        )
        self.assertFalse(bridge.q_x_weighting_valid)
        self.assertEqual(bridge.classification, "NOT_IDENTIFIED_OR_MAPPING_NOT_SPECIFIC")

    def test_alternative_direct_g_a_path_forces_nonidentification_of_accessibility_attribution(self):
        fixture, adapter = self._run("alternative")
        bridge = adjudicate_accessibility_to_vcont(adapter, fixture["g_a0"], fixture["g_a1"])
        self.assertEqual(bridge.classification, "NOT_IDENTIFIED_OR_MAPPING_NOT_SPECIFIC")
        self.assertTrue(bridge.direct_path_rule_ids)
        bridge.validate()

    def test_identical_positive_fixture_replays_to_identical_bridge_hash(self):
        fixture_a, adapter_a = self._run("positive")
        fixture_b, adapter_b = self._run("positive")
        bridge_a = adjudicate_accessibility_to_vcont(adapter_a, fixture_a["g_a0"], fixture_a["g_a1"])
        bridge_b = adjudicate_accessibility_to_vcont(adapter_b, fixture_b["g_a0"], fixture_b["g_a1"])
        self.assertEqual(bridge_a.result_sha256, bridge_b.result_sha256)
        self.assertEqual(bridge_a.theta_a_policy_contrast, bridge_b.theta_a_policy_contrast)

    def test_structural_common_r_mismatch_against_vcont_truth_forces_nonidentification(self):
        fixture, adapter = self._run("positive")
        suffix = "-OTHER-COMMON-R"
        structural = tuple(
            ((key[0], key[1], key[2] + suffix),
             replace(row, r_common_fingerprint=row.r_common_fingerprint + suffix))
            for key, row in adapter.g_a_structural_potentials
        )
        reach = tuple(
            ((key[0], key[1], key[2] + suffix),
             replace(row, r_common_fingerprint=row.r_common_fingerprint + suffix))
            for key, row in adapter.g_a_reach_potentials
        )
        trajectories = tuple(
            ((key[0], key[1], key[2] + suffix, key[3]),
             replace(row, r_common_fingerprint=row.r_common_fingerprint + suffix))
            for key, row in adapter.g_a_trajectory_potentials
        )
        tampered = replace(
            adapter,
            g_a_structural_potentials=structural,
            g_a_reach_potentials=reach,
            g_a_trajectory_potentials=trajectories,
            g_a_accessibility_sha256="",
        )
        from c10s_synthetic_components import digest
        payload = (
            tampered.world.world_id, tampered.world.world_version,
            tampered.world.dgp_id, tampered.world.dgp_version,
            digest(tampered.world.q_x), tampered.g_a_structural_mapping_id,
            tampered.g_a_structural_mapping_version,
            tuple(sorted({row.mapping_sha256 for _, row in structural})),
            structural, reach, trajectories,
            tuple(sorted(tampered.g_a_direct_path_rule_ids)),
            tuple(sorted(tampered.g_a_mapping_targets)),
            tampered.g_a_mapping_vector_indices,
        )
        tampered = replace(tampered, g_a_accessibility_sha256=digest(payload))
        tampered.validate()
        bridge = adjudicate_accessibility_to_vcont(tampered, fixture["g_a0"], fixture["g_a1"])
        self.assertFalse(bridge.structural_outcome_common_r_linkage_valid)
        self.assertEqual(bridge.classification, "NOT_IDENTIFIED_OR_MAPPING_NOT_SPECIFIC")

    def test_history_level_linkage_rejects_vcont_effect_outside_accessibility_trajectory_support(self):
        valid, support = _history_level_outcome_linkage(
            (("h1", 0.25), ("h2", 0.0)),
            (("h1", True), ("h2", True)),
            (("h1", False), ("h2", True)),
            tolerance=1e-12,
        )
        self.assertFalse(valid)
        self.assertEqual(dict(support), {"h1": False, "h2": True})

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
        fixture, adapter = self._run("positive")
        truth = adapter.theta_a_truth
        payload = {
            "world_id": "OTHER-WORLD", "world_version": truth.world_version,
            "dgp_id": truth.dgp_id, "dgp_version": truth.dgp_version,
            "theta_a_truth": truth.theta_a_truth, "grid_id": truth.grid_id,
            "grid_version": truth.grid_version,
            "event_history_manifest": truth.event_history_manifest,
        }
        tampered_truth = replace(truth, world_id="OTHER-WORLD", result_sha256=digest(payload))
        tampered_base = replace(adapter.base_result, theta_a_truth=tampered_truth)
        tampered_adapter = replace(adapter, base_result=tampered_base)
        with self.assertRaisesRegex(
            ContractError, "theta_A VCONT truth world/DGP identity differs from accessibility evidence world",
        ):
            adjudicate_accessibility_to_vcont(tampered_adapter, fixture["g_a0"], fixture["g_a1"])

    def test_missing_bundle_fails_closed(self):
        fixture, adapter = self._run("null")
        missing = replace(adapter, g_a_accessibility_sha256="")
        bridge = adjudicate_accessibility_to_vcont(missing, fixture["g_a0"], fixture["g_a1"])
        self.assertEqual(bridge.classification, "NOT_IDENTIFIED_OR_MAPPING_NOT_SPECIFIC")
        self.assertFalse(bridge.accessibility_policy_changed)


if __name__ == "__main__":
    unittest.main()
