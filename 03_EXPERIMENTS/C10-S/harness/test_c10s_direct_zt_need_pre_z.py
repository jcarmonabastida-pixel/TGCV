from __future__ import annotations

import unittest

from c10s_synthetic_components import ContractError
from c10s_direct_zt_need_pre_z import (
    DirectZTNeedPreZStipulation, build_direct_zt_need_pre_z_census,
)


class DirectZTNeedPreZCensusTests(unittest.TestCase):
    RANDOMIZATION_AT = "2026-01-02T00:00:00Z"
    PACKAGES = {"U1": ("PKG-FOCAL-v1", "001"), "U2": ("PKG-FOCAL-v1", "001")}

    def rows(self):
        return (
            DirectZTNeedPreZStipulation(
                "U1", "B1-UE-1", "PKG-FOCAL-v1", "001",
                "B1-FOCAL-ADMISSION", "B1-SERVICE-SCOPE-001", True,
                "EXPLICIT_INCLUSION", "STIP-U1", "001",
                "2026-01-01T00:00:00Z", "RESERVED#U1", "a" * 64,
            ),
            DirectZTNeedPreZStipulation(
                "U2", "B1-UE-2", "PKG-FOCAL-v1", "001",
                "B1-FOCAL-ADMISSION", "B1-SERVICE-SCOPE-001", True,
                "EXPLICIT_EXCLUSION", "STIP-U2", "001",
                "2026-01-01T00:00:00Z", "RESERVED#U2", "b" * 64,
            ),
        )

    def build(self, rows=None, packages=None):
        return build_direct_zt_need_pre_z_census(
            census_id="DIRECT-ZT-NEED-CENSUS",
            census_version="001",
            stipulations=self.rows() if rows is None else rows,
            package_by_service_unit=self.PACKAGES if packages is None else packages,
            randomization_at=self.RANDOMIZATION_AT,
        )

    def test_explicit_truth_mapping_and_census_binary_support(self):
        result = self.build()
        self.assertEqual(result.truth_1_count, 1)
        self.assertEqual(result.truth_0_count, 1)
        self.assertEqual(result.truth_unknown_count, 0)
        self.assertEqual(
            tuple(row.need_truth_state for row in result.records), (1, 0),
        )
        self.assertEqual(result.visibility, "EVALUATOR_ONLY")
        result.validate_binary_support()

    def test_semantic_indeterminacy_is_preserved_as_question_mark(self):
        rows = list(self.rows())
        rows[1] = DirectZTNeedPreZStipulation(
            "U2", "B1-UE-2", "PKG-FOCAL-v1", "001",
            "B1-FOCAL-ADMISSION", "B1-SERVICE-SCOPE-001", False,
            "SEMANTICALLY_INDETERMINATE", "STIP-U2", "001",
            "2026-01-01T00:00:00Z", "RESERVED#U2", "b" * 64,
        )
        result = self.build(rows=tuple(rows))
        self.assertEqual((result.truth_1_count, result.truth_0_count, result.truth_unknown_count), (1, 0, 1))
        with self.assertRaisesRegex(ContractError, "validation cohort requires binary truth=1 and truth=0 support"):
            result.validate_binary_support()

    def test_absent_stipulation_is_not_relabelled_unknown(self):
        with self.assertRaisesRegex(ContractError, "exact package-bound service-unit support"):
            self.build(rows=self.rows()[:1])

    def test_exclusion_requires_closed_scope(self):
        rows = list(self.rows())
        rows[1] = DirectZTNeedPreZStipulation(
            "U2", "B1-UE-2", "PKG-FOCAL-v1", "001",
            "B1-FOCAL-ADMISSION", "B1-SERVICE-SCOPE-001", False,
            "EXPLICIT_EXCLUSION", "STIP-U2", "001",
            "2026-01-01T00:00:00Z", "RESERVED#U2", "b" * 64,
        )
        with self.assertRaisesRegex(ContractError, "closed B1-service objective scope"):
            self.build(rows=tuple(rows))

    def test_post_assignment_stipulation_is_rejected(self):
        rows = list(self.rows())
        rows[0] = DirectZTNeedPreZStipulation(
            "U1", "B1-UE-1", "PKG-FOCAL-v1", "001",
            "B1-FOCAL-ADMISSION", "B1-SERVICE-SCOPE-001", True,
            "EXPLICIT_INCLUSION", "STIP-U1", "001",
            "2026-01-03T00:00:00Z", "RESERVED#U1", "a" * 64,
        )
        with self.assertRaisesRegex(ContractError, "strictly before direct Z_T assignment"):
            self.build(rows=tuple(rows))

    def test_duplicate_ue_binding_is_rejected(self):
        rows = list(self.rows())
        rows[1] = DirectZTNeedPreZStipulation(
            "U2", "B1-UE-1", "PKG-FOCAL-v1", "001",
            "B1-FOCAL-ADMISSION", "B1-SERVICE-SCOPE-001", True,
            "EXPLICIT_EXCLUSION", "STIP-U2", "001",
            "2026-01-01T00:00:00Z", "RESERVED#U2", "b" * 64,
        )
        with self.assertRaisesRegex(ContractError, "one-to-one"):
            self.build(rows=tuple(rows))




import math
from dataclasses import replace
from c10s_direct_zt_need_pre_z import (
    DirectZTNeedPreZStipulation, build_direct_zt_need_pre_z_census,
    seal_direct_zt_layer_b_inputs, evaluate_direct_zt_layer_b_post_seal,
    build_direct_zt_statistical_preflight, validate_direct_zt_balanced_factorial_support,
)
from c10s_direct_zt_estimator import estimate_direct_zt_theta_t_ht
from c10s_direct_zt_qx_weighting import build_direct_zt_qx_weighted_observed_cluster_contributions_from_s3
from test_c10s_direct_zt_estimator import DirectZTObservedS3PathTests


class DirectZTLayerBAndPreflightTests(unittest.TestCase):
    def setUp(self):
        self.fx = DirectZTObservedS3PathTests()
        self.fx.setUp()
        self.qx = {"SERVICE-1": 0.25, "SERVICE-2": 0.75}
        self.clusters = {"SERVICE-1": "CLUSTER-1", "SERVICE-2": "CLUSTER-1"}
        self.observations = self.fx.observed_records()
        rows = build_direct_zt_qx_weighted_observed_cluster_contributions_from_s3(
            q_x_mass_by_unit=self.qx, observations_by_unit=self.observations,
            interference_cluster_id_by_unit=self.clusters, assignments=(self.fx.assignment,),
            grid=self.fx.grid, monitor_config=self.fx.monitor,
            weighting_provenance_ref="LAYER-A-QX", observation_bundle_ref="LAYER-A-S3",
        )
        self.analyzer = estimate_direct_zt_theta_t_ht(rows)

    def census(self, states=("EXPLICIT_INCLUSION", "EXPLICIT_EXCLUSION")):
        rows = tuple(DirectZTNeedPreZStipulation(
            unit, f"B1-UE-{i+1}", "PKG-FOCAL-v1", "001",
            "B1-FOCAL-ADMISSION", "B1-SERVICE-SCOPE-001", True, state,
            f"STIP-{i+1}", "001", "2026-01-01T00:00:00Z",
            f"RESERVED#{unit}", ("a" if i == 0 else "b") * 64,
        ) for i, (unit, state) in enumerate(zip(("SERVICE-1", "SERVICE-2"), states)))
        return build_direct_zt_need_pre_z_census(
            census_id="LAYER-B-CENSUS", census_version="001", stipulations=rows,
            package_by_service_unit={
                "SERVICE-1": ("PKG-FOCAL-v1", "001"),
                "SERVICE-2": ("PKG-FOCAL-v1", "001"),
            }, randomization_at="2026-01-02T00:00:00Z",
        )

    def seal(self, census, obs=None):
        return seal_direct_zt_layer_b_inputs(
            seal_id="LAYER-B-SEAL", analyzer_result=self.analyzer,
            observations_by_unit=obs or self.observations, assignments=(self.fx.assignment,),
            q_x_mass_by_unit=self.qx, need_pre_z_census=census,
            interference_cluster_id_by_unit=self.clusters,
            grid=self.fx.grid, monitor_config=self.fx.monitor,
        )

    def evaluate(self, census, seal, obs=None):
        return evaluate_direct_zt_layer_b_post_seal(
            seal=seal, analyzer_result=self.analyzer,
            observations_by_unit=obs or self.observations, assignments=(self.fx.assignment,),
            q_x_mass_by_unit=self.qx, need_pre_z_census=census,
            interference_cluster_id_by_unit=self.clusters,
            grid=self.fx.grid, monitor_config=self.fx.monitor,
        )

    def test_layer_b_uses_need_one_subset_and_preserves_original_cluster(self):
        census = self.census()
        result = self.evaluate(census, self.seal(census))
        self.assertEqual(result.status, "ESTIMATED")
        self.assertEqual(result.visibility, "EVALUATOR_ONLY")
        self.assertEqual((result.need_1_count, result.need_0_count, result.need_unknown_count), (1, 1, 0))
        self.assertAlmostEqual(result.q_x_plus_mass, 0.25)
        self.assertAlmostEqual(result.theta_t_hat, 2.0)
        self.assertEqual(result.target_cluster_count, 1)
        result.validate()

    def test_unknown_need_is_not_imputed_and_zero_qplus_abstains(self):
        census = self.census(("EXPLICIT_INCLUSION", "SEMANTICALLY_INDETERMINATE"))
        result = self.evaluate(census, self.seal(census))
        self.assertEqual((result.need_1_count, result.need_0_count, result.need_unknown_count), (1, 0, 1))
        empty = self.census(("EXPLICIT_EXCLUSION", "EXPLICIT_EXCLUSION"))
        undefined = self.evaluate(empty, self.seal(empty))
        self.assertEqual(undefined.status, "UNDEFINED_NO_NEED_PREZ_ONE_MASS")
        self.assertIsNone(undefined.theta_t_hat)

    def test_post_seal_observation_mutation_is_rejected(self):
        census = self.census()
        seal = self.seal(census)
        changed = dict(self.observations)
        changed["SERVICE-1"] = (
            replace(changed["SERVICE-1"][0], observed_compliance=False),
            *changed["SERVICE-1"][1:],
        )
        with self.assertRaisesRegex(ContractError, "post-seal content hash"):
            self.evaluate(census, seal, changed)

    def test_preflight_precision_and_effective_cluster_math(self):
        result = build_direct_zt_statistical_preflight(
            q_x_mass_by_unit={f"U{i}": 0.25 for i in range(4)},
            interference_cluster_id_by_unit={f"U{i}": f"C{i}" for i in range(4)},
        )
        self.assertAlmostEqual(result.effective_cluster_count, 4)
        self.assertAlmostEqual(result.hoeffding_radius_95, math.sqrt(8 * math.log(40) / 4))
        self.assertEqual(result.minimum_effective_clusters_by_radius, ((0.2, 738), (0.1, 2952)))

    def test_balanced_factorial_support_is_verified_not_generated(self):
        qx = {f"U{i}": 0.25 for i in range(4)}
        cells = {
            "U0": (False, "NO_ADMISSION"), "U1": (False, "ADMIT"),
            "U2": (True, "NO_ADMISSION"), "U3": (True, "ADMIT"),
        }
        self.assertEqual(len(validate_direct_zt_balanced_factorial_support(
            q_x_mass_by_unit=qx, enabled_and_initial_admission_by_unit=cells,
        )), 4)

if __name__ == "__main__":
    unittest.main()
