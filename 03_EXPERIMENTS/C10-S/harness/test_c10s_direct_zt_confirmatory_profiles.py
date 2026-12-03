"""Baseline-only technical checks; no potential outcomes or assignments."""
import unittest
from c10s_direct_zt_calibration_builder import build_native_direct_zt_experiment_plan
from c10s_direct_zt_confirmatory_design import CELLS, candidate_identity_inventory, conditional_radius, directional_disposition
from c10s_direct_zt_confirmatory_profiles import apply_candidate_profile

class ConfirmatoryProfileTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base = build_native_direct_zt_experiment_plan(
            n_units=16, root_seed_hex="ab"*32, issuer_hmac_key=b"t"*32,
            dgp_replicate_id="TECHNICAL-PROFILE-FIXTURE")

    def test_inventory(self):
        identities = candidate_identity_inventory()
        self.assertEqual(len(identities), 1800)
        self.assertEqual(len(set(identities)), 1800)
        self.assertAlmostEqual(conditional_radius(), 0.0355784882)

    def test_profiles_preserve_baseline_contracts(self):
        for cell in CELLS:
            with self.subTest(cell=cell.cell_id):
                p = apply_candidate_profile(self.base, cell.cell_id)
                self.assertEqual(p.design, self.base.design)
                self.assertEqual(p.world, self.base.world)
                self.assertEqual(p.enabled_state_by_unit, self.base.enabled_state_by_unit)
                self.assertEqual(p.initial_functional_state_by_unit, self.base.initial_functional_state_by_unit)
                self.assertEqual(p.common_r_fingerprint_by_unit, self.base.common_r_fingerprint_by_unit)
                self.assertEqual(p.source_configuration, self.base.source_configuration)
                p.reach_config.validate()
                p.trajectory_config.validate(p.reach_config, p.design.design_id)
                p.deployment_config.validate()
                self.assertEqual({r.route_id for r in p.routes},
                                 {r.route_id for r in p.reach_config.route_templates})
                for route in p.routes:
                    route.validate()

    def test_directional_rules(self):
        self.assertEqual(directional_disposition(-1,1,identified=True,measurement_complete=True),"DIRECTION_UNCERTAIN")
        self.assertEqual(directional_disposition(1,2,identified=False,measurement_complete=True),"NOT_IDENTIFIED")
        self.assertEqual(directional_disposition(1,2,identified=True,measurement_complete=False),"INDETERMINATE_MEASUREMENT")

if __name__ == "__main__":
    unittest.main()
