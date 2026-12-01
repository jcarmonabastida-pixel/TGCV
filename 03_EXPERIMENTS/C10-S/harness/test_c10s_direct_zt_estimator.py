"""Unit tests for the observed-data direct-Z_T HT accumulator."""
from __future__ import annotations

import unittest

from decimal import Decimal
from dataclasses import replace

from c10s_synthetic_components import (
    ContractError, EventHistoryGenerationSpec, FunctionalState,
    FunctionalStateChange, IntervalGrid, SyntheticWorldBuilder,
    digest, generate_event_history,
)
from c10s_direct_zt_pipeline import DirectZTClusterAssignment
from c10s_direct_zt_estimator import (
    DirectZTObservedClusterContribution, estimate_direct_zt_theta_t_ht,
)
from c10s_direct_zt_qx_weighting import (
    build_direct_zt_qx_weighted_observed_cluster_contributions,
    project_direct_zt_assigned_interval_s3_observations,
    build_direct_zt_qx_weighted_observed_cluster_contributions_from_s3,
)
from theta_a_interval_observation import (
    IntervalMonitorConfig, IntervalS3Emission, IntervalS3KernelRow,
    interval_truth_sequence, summarize_interval_truth_path,
)
from theta_a_calibration_dgp import ThetaACalibrationDGPFactory
from c10s_direct_zt_value_bridge import (
    DirectZTAttributionBridgeResult, compute_direct_zt_vcont_truth,
)
from c10s_direct_zt_pipeline import DirectZTClusterAssignment
from c10s_direct_zt_estimator import (
    DirectZTObservedClusterContribution,
    estimate_direct_zt_theta_t_ht,
)


class DirectZTObservedEstimatorTests(unittest.TestCase):
    def assignment(self, cluster, z_t, members):
        return DirectZTClusterAssignment(
            "DIRECT-ZT-001", "001", "REP-1", cluster, tuple(members),
            z_t, 0.5, "STRATUM-1", ("a" if cluster == "C1" else "b") * 64,
        )

    def test_ht_uses_preweighted_observed_cluster_mass(self):
        records = (
            DirectZTObservedClusterContribution(
                self.assignment("C1", 1, ("U1", "U2")),
                0.38, "QX-WEIGHTER#C1", "OBS#C1",
            ),
            DirectZTObservedClusterContribution(
                self.assignment("C2", 0, ("U3",)),
                0.20, "QX-WEIGHTER#C2", "OBS#C2",
            ),
        )
        result = estimate_direct_zt_theta_t_ht(records)
        self.assertAlmostEqual(result.theta_t_hat, 0.36)
        self.assertEqual(result.cluster_count, 2)
        self.assertEqual(result.service_unit_count, 3)
        self.assertEqual(
            result.input_boundary,
            "OBSERVED_CLUSTER_ASSIGNMENT_PLUS_RESTRICTED_QX_WEIGHTED_OUTCOME_MASS",
        )
        self.assertEqual(
            result.variance_status,
            "NOT_SPECIFIED_PENDING_FROZEN_CLUSTER_DESIGN",
        )

    def test_duplicate_interference_cluster_is_rejected(self):
        first = DirectZTObservedClusterContribution(
            self.assignment("C1", 1, ("U1",)), 0.2, "W1", "O1",
        )
        second = DirectZTObservedClusterContribution(
            self.assignment("C1", 0, ("U2",)), 0.1, "W2", "O2",
        )
        with self.assertRaises(ContractError):
            estimate_direct_zt_theta_t_ht((first, second))

    def test_invalid_assignment_probability_is_rejected(self):
        with self.assertRaises(ContractError):
            DirectZTClusterAssignment(
                "DIRECT-ZT-001", "001", "REP-1", "C1", ("U1",),
                1, 0.0, "STRATUM-1", "c" * 64,
            ).validate()



class DirectZTValueTruthTests(unittest.TestCase):
    def setUp(self):
        fixture = ThetaACalibrationDGPFactory().build_fixture("positive", n_units=2)
        self.world = SyntheticWorldBuilder().generate(
            fixture["world_config"], fixture["d2_config"],
        )
        self.design_id = "DIRECT-ZT-TRUTH-TEST"
        self.design_version = "001"
        self.cluster_by_unit = {unit.unit_id: "CLUSTER-1" for unit in self.world.units}
        self.common_r = {
            ("CLUSTER-1", unit.unit_id): "b" * 64 for unit in self.world.units
        }
        self.grid = IntervalGrid(
            boundaries=(Decimal("0"), Decimal("1"), Decimal("2")),
            grid_id="GRID-DIRECT-ZT-TRUTH",
            grid_version="001",
        )

    def histories(self):
        result = {}
        for index, unit in enumerate(sorted(self.world.units, key=lambda row: row.unit_id)):
            cluster = self.cluster_by_unit[unit.unit_id]
            common_r = self.common_r[(cluster, unit.unit_id)]
            for z_t in (0, 1):
                initial = FunctionalState(
                    True, "NO_ADMISSION", "STANDARD", "PROFILE-1", "001",
                )
                changes = ()
                if index == 0 and z_t == 1:
                    changes = (
                        FunctionalStateChange(
                            Decimal("1"),
                            FunctionalState(True, "ADMIT", "STANDARD", "PROFILE-1", "001"),
                            "PKG_FOCAL_CONTROLLER", "TEST-CONTROLLER-EVENT", None,
                        ),
                    )
                potential_id = (
                    f"{self.design_id}:{self.design_version}:{cluster}:"
                    f"{unit.unit_id}:Z_T{z_t}:R:{common_r}"
                )
                run_id = "RUN-DIRECT-ZT-TRUTH-001"
                history = generate_event_history(EventHistoryGenerationSpec(
                    history_id=f"{run_id}:{potential_id}",
                    history_version="001", run_id=run_id,
                    world_id=self.world.world_id, world_version=self.world.world_version,
                    dgp_version=self.world.dgp_version, unit_id=unit.unit_id,
                    potential_id=potential_id,
                    adjudication_rules_version="B1-GATE154-001",
                    support_start=Decimal("0"), support_end=Decimal("2"),
                    initial_post_z_state=initial, changes=changes,
                    profile_config_id="PROFILE-1", profile_config_version="001",
                ))
                result[(cluster, unit.unit_id, z_t)] = history
        return result

    def test_theta_t_truth_is_qx_weighted_cluster_effect_on_admission_continuity(self):
        histories = self.histories()
        bundle = compute_direct_zt_vcont_truth(
            design_id=self.design_id, design_version=self.design_version,
            world=self.world, histories_by_cluster_unit_z_t=histories,
            interference_cluster_id_by_unit=self.cluster_by_unit,
            common_r_fingerprint_by_cluster_unit=self.common_r,
            grid=self.grid,
        )
        q_x_by_history = {row.history_ref: row.mass for row in self.world.q_x}
        first_unit = sorted(self.world.units, key=lambda row: row.unit_id)[0]
        expected = 0.5 * q_x_by_history[first_unit.d2_baseline.baseline_history_ref]
        self.assertAlmostEqual(bundle.theta_t_truth, expected)
        self.assertEqual(bundle.value_construct_id, "TGCV_VALUE")
        self.assertEqual(bundle.value_dimension_id, "ADMISSION_CONTINUITY")
        self.assertEqual(bundle.outcome_id, "V_CONT")
        self.assertEqual(bundle.visibility, "EVALUATOR_ONLY")
        self.assertEqual(bundle.cluster_contributions[0].member_service_unit_ids,
                         tuple(sorted(self.cluster_by_unit)))
        bundle.validate()

    def test_theta_t_truth_rejects_missing_potential_history(self):
        histories = self.histories()
        histories.pop(next(iter(histories)))
        with self.assertRaises(ContractError):
            compute_direct_zt_vcont_truth(
                design_id=self.design_id, design_version=self.design_version,
                world=self.world, histories_by_cluster_unit_z_t=histories,
                interference_cluster_id_by_unit=self.cluster_by_unit,
                common_r_fingerprint_by_cluster_unit=self.common_r,
                grid=self.grid,
            )


class DirectZTAttributionBridgeResultTests(unittest.TestCase):
    def result(self, classification, no_direct_path=True, theta=0.25, alternative_rules=()):
        provisional = DirectZTAttributionBridgeResult(
            design_id="DIRECT-ZT-TEST", design_version="001",
            estimand_id="THETA_T_QX_DIRECT_ZT_VCONT", theta_t_truth=theta,
            tolerance=1e-12, classification=classification,
            first_stage_valid=True, no_direct_assignment_path=no_direct_path,
            deployment_attempt_invariant=True, common_d2_background_invariant=True,
            event_history_controller_linkage_valid=True,
            alternative_direct_path_rule_ids=tuple(alternative_rules),
            reach_changed_unit_count=1, trajectory_status_changed_unit_count=1,
            installation_success_unit_count=1, controller_operational_unit_count=1,
            mediator_decomposition_status="DIAGNOSTIC_ONLY_NOT_ESTIMATED",
            observed_estimator_status="NOT_EVALUATED",
            value_construct_id="TGCV_VALUE", value_dimension_id="ADMISSION_CONTINUITY",
            outcome_id="V_CONT",
            scope_limit="V_CONT is the admission-continuity operationalization only.",
            result_sha256="",
        )
        return DirectZTAttributionBridgeResult(
            **{**provisional.__dict__, "result_sha256": digest(provisional._payload())}
        )

    def test_positive_attribution_requires_every_identification_gate(self):
        result = self.result("POSITIVE_CAUSAL_CONTRIBUTION_TO_ADMISSION_CONTINUITY")
        result.validate()
        self.assertTrue(result.causal_attribution_supported)

    def test_alternative_direct_path_is_not_identified(self):
        result = self.result(
            "NOT_IDENTIFIED", no_direct_path=False,
            alternative_rules=("DIRECT-TRAJECTORY-TO-ADMISSION",),
        )
        result.validate()
        self.assertFalse(result.causal_attribution_supported)

    def test_negative_and_null_truth_are_distinguished(self):
        adverse = self.result("ADVERSE_CAUSAL_EFFECT_ON_ADMISSION_CONTINUITY", theta=-0.25)
        null = self.result("ZERO_OR_NEGLIGIBLE_EFFECT", theta=0.0)
        adverse.validate()
        null.validate()
        self.assertFalse(adverse.causal_attribution_supported)
        self.assertFalse(null.causal_attribution_supported)


class DirectZTQXWeightingTests(unittest.TestCase):
    def setUp(self):
        fixture = ThetaACalibrationDGPFactory().build_fixture("positive", n_units=2)
        self.world = SyntheticWorldBuilder().generate(
            fixture["world_config"], fixture["d2_config"],
        )
        self.units = sorted(self.world.units, key=lambda row: row.unit_id)
        self.cluster_by_unit = {unit.unit_id: "CLUSTER-1" for unit in self.units}
        self.qx_by_unit = {
            unit.unit_id: next(
                row.mass for row in self.world.q_x
                if row.history_ref == unit.d2_baseline.baseline_history_ref
            ) for unit in self.units
        }
        self.grid = IntervalGrid(
            boundaries=(Decimal("0"), Decimal("1"), Decimal("2")),
            grid_id="GRID-DIRECT-ZT-OBSERVED", grid_version="001",
        )

    def observed_histories(self):
        histories = {}
        for unit in self.units:
            initial = FunctionalState(True, "NO_ADMISSION", "STANDARD", "PROFILE-1", "001")
            change = FunctionalStateChange(
                Decimal("1"), FunctionalState(True, "ADMIT", "STANDARD", "PROFILE-1", "001"),
                "OBSERVED_CONTROLLER", f"OBSERVED#{unit.unit_id}", None,
            )
            histories[unit.unit_id] = generate_event_history(EventHistoryGenerationSpec(
                history_id=f"OBSERVED-RUN:{unit.unit_id}",
                history_version="001", run_id="OBSERVED-RUN",
                world_id=self.world.world_id, world_version=self.world.world_version,
                dgp_version=self.world.dgp_version, unit_id=unit.unit_id,
                potential_id=f"OBSERVED:{unit.unit_id}",
                adjudication_rules_version="B1-GATE154-001",
                support_start=Decimal("0"), support_end=Decimal("2"),
                initial_post_z_state=initial, changes=(change,),
                profile_config_id="PROFILE-1", profile_config_version="001",
            ))
        return histories

    def test_restricted_weighting_emits_only_cluster_mass_for_ht(self):
        assignment = DirectZTClusterAssignment(
            design_id="DIRECT-ZT-OBSERVED", design_version="001",
            replicate_id="REP-1", interference_cluster_id="CLUSTER-1",
            member_service_unit_ids=tuple(sorted(self.cluster_by_unit)),
            z_t=1, p_c=0.5, stratum_id="BERNOULLI-TEST",
            r_assign_fingerprint="c" * 64,
        )
        contributions = build_direct_zt_qx_weighted_observed_cluster_contributions(
            q_x_mass_by_unit=self.qx_by_unit,
            observed_histories_by_unit=self.observed_histories(),
            interference_cluster_id_by_unit=self.cluster_by_unit,
            assignments=(assignment,), grid=self.grid,
            weighting_provenance_ref="RESTRICTED-QX-SNAPSHOT#TEST",
            observation_bundle_ref="OBSERVATION-BUNDLE#TEST",
        )
        self.assertEqual(len(contributions), 1)
        self.assertAlmostEqual(contributions[0].qx_weighted_observed_vcont_mass, 0.5)
        self.assertFalse(hasattr(contributions[0], "q_x_mass_by_unit"))
        estimate = estimate_direct_zt_theta_t_ht(contributions)
        self.assertAlmostEqual(estimate.theta_t_hat, 1.0)
        self.assertEqual(estimate.variance_status, "NOT_SPECIFIED_PENDING_FROZEN_CLUSTER_DESIGN")

    def test_restricted_weighting_rejects_missing_unit_history(self):
        histories = self.observed_histories()
        histories.pop(self.units[0].unit_id)
        assignment = DirectZTClusterAssignment(
            design_id="DIRECT-ZT-OBSERVED", design_version="001",
            replicate_id="REP-1", interference_cluster_id="CLUSTER-1",
            member_service_unit_ids=tuple(sorted(self.cluster_by_unit)),
            z_t=1, p_c=0.5, stratum_id="BERNOULLI-TEST",
            r_assign_fingerprint="c" * 64,
        )
        with self.assertRaises(ContractError):
            build_direct_zt_qx_weighted_observed_cluster_contributions(
                q_x_mass_by_unit=self.qx_by_unit,
                observed_histories_by_unit=histories,
                interference_cluster_id_by_unit=self.cluster_by_unit,
                assignments=(assignment,), grid=self.grid,
                weighting_provenance_ref="RESTRICTED-QX-SNAPSHOT#TEST",
                observation_bundle_ref="OBSERVATION-BUNDLE#TEST",
            )


class DirectZTObservedS3PathTests(unittest.TestCase):
    def setUp(self):
        self.grid = IntervalGrid(
            (Decimal("0"), Decimal("1"), Decimal("2")),
            "GRID-DIRECT-ZT-S3", "001",
        )
        self.assignment = DirectZTClusterAssignment(
            "DIRECT-ZT-001", "001", "REP-S3", "CLUSTER-1",
            ("SERVICE-1", "SERVICE-2"), 1, 0.5, "STRATUM-1", "f" * 64,
        )
        self.histories = {
            ("CLUSTER-1", "SERVICE-1", 0): self.history("SERVICE-1", 0, False),
            ("CLUSTER-1", "SERVICE-1", 1): self.history("SERVICE-1", 1, True),
            ("CLUSTER-1", "SERVICE-2", 0): self.history("SERVICE-2", 0, True),
            ("CLUSTER-1", "SERVICE-2", 1): self.history("SERVICE-2", 1, False),
        }
        self.monitor = self.ideal_monitor(self.histories.values())

    def history(self, unit_id, arm, compliant):
        return generate_event_history(EventHistoryGenerationSpec(
            history_id=f"H-{unit_id}-ZT{arm}", history_version="001",
            run_id="RUN-DIRECT-ZT-S3", world_id="WORLD-DIRECT-ZT",
            world_version="001", dgp_version="DGP-DIRECT-ZT",
            unit_id=unit_id,
            potential_id=(
                f"DIRECT-ZT-001:001:CLUSTER-1:{unit_id}:Z_T{arm}:R:"
                f"{'b' * 64}"
            ),
            adjudication_rules_version="B1-001",
            support_start=Decimal("0"), support_end=Decimal("2"),
            initial_post_z_state=FunctionalState(
                True, "ADMIT" if compliant else "NO_ADMISSION",
            ),
            changes=(),
        ))

    def ideal_monitor(self, histories):
        rows_by_truth = {}
        for history in histories:
            truth = interval_truth_sequence(history, self.grid)
            emissions = tuple(
                IntervalS3Emission(
                    *summarize_interval_truth_path(interval),
                    "OBSERVED", "OBSERVED", "OBSERVED", "OBSERVED",
                )
                for interval in truth
            )
            rows_by_truth[truth] = IntervalS3KernelRow(
                truth, ((emissions, 1.0),),
            )
        return IntervalMonitorConfig(
            "MONITOR-DIRECT-ZT", "001", "CONTINUOUS_EVENT_COVERAGE", 0.0,
            Decimal("0"), Decimal("0"), Decimal("0"),
            "IDEAL_PERFECT_COMPLETE", tuple(rows_by_truth.values()),
        )

    def observed_records(self, monitor=None):
        return project_direct_zt_assigned_interval_s3_observations(
            histories_by_cluster_unit_z_t=self.histories,
            assignments=(self.assignment,),
            grid=self.grid,
            monitor_config=monitor or self.monitor,
            observation_seed_material="ab" * 32,
        )

    def test_assigned_arm_only_flows_to_observed_s3_and_qx_ht(self):
        observations = self.observed_records()
        self.assertEqual(
            [row.observed_compliance for row in observations["SERVICE-1"]],
            [True, True],
        )
        self.assertEqual(
            [row.observed_compliance for row in observations["SERVICE-2"]],
            [False, False],
        )
        self.assertFalse(hasattr(observations["SERVICE-1"][0], "potential_id"))
        contributions = build_direct_zt_qx_weighted_observed_cluster_contributions_from_s3(
            q_x_mass_by_unit={"SERVICE-1": 0.25, "SERVICE-2": 0.75},
            observations_by_unit=observations,
            interference_cluster_id_by_unit={
                "SERVICE-1": "CLUSTER-1", "SERVICE-2": "CLUSTER-1",
            },
            assignments=(self.assignment,),
            grid=self.grid,
            monitor_config=self.monitor,
            weighting_provenance_ref="QX-SNAPSHOT#DIRECT-ZT",
            observation_bundle_ref="S3-BUNDLE#DIRECT-ZT",
        )
        self.assertEqual(len(contributions), 1)
        self.assertAlmostEqual(
            contributions[0].qx_weighted_observed_vcont_mass, 0.25,
        )
        estimate = estimate_direct_zt_theta_t_ht(contributions)
        self.assertAlmostEqual(estimate.theta_t_hat, 0.5)
        self.assertEqual(estimate.variance_status, "NOT_SPECIFIED_PENDING_FROZEN_CLUSTER_DESIGN")

    def test_uncalibrated_imperfect_s3_forces_abstention(self):
        imperfect = replace(self.monitor, measurement_mode="IMPERFECT_UNCALIBRATED")
        observations = self.observed_records(imperfect)
        with self.assertRaises(ContractError):
            build_direct_zt_qx_weighted_observed_cluster_contributions_from_s3(
                q_x_mass_by_unit={"SERVICE-1": 0.25, "SERVICE-2": 0.75},
                observations_by_unit=observations,
                interference_cluster_id_by_unit={
                    "SERVICE-1": "CLUSTER-1", "SERVICE-2": "CLUSTER-1",
                },
                assignments=(self.assignment,),
                grid=self.grid,
                monitor_config=imperfect,
                weighting_provenance_ref="QX-SNAPSHOT#DIRECT-ZT",
                observation_bundle_ref="S3-BUNDLE#DIRECT-ZT",
            )

    def test_wrong_potential_arm_history_identity_is_rejected(self):
        wrong = self.history("SERVICE-1", 1, True)
        histories = dict(self.histories)
        histories[("CLUSTER-1", "SERVICE-1", 0)] = wrong
        with self.assertRaises(ContractError):
            project_direct_zt_assigned_interval_s3_observations(
                histories_by_cluster_unit_z_t=histories,
                assignments=(self.assignment,),
                grid=self.grid,
                monitor_config=self.monitor,
                observation_seed_material="ab" * 32,
            )


if __name__ == "__main__":
    unittest.main()
