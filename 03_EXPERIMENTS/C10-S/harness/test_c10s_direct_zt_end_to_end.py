"""Integrated direct-Z_T causal-chain contract tests.

Deterministic software-contract fixtures only; this module is not a confirmatory
DGP runner. It exercises P_tau -> Delta T_acc -> Reach -> trajectory ->
deployment/controller -> B1 EventHistory -> V_CONT truth -> attribution, and
the assigned-arm S3 -> q_X -> HT observation boundary.
"""
from __future__ import annotations

import hashlib
import unittest
from datetime import datetime, timezone
from dataclasses import replace
from decimal import Decimal

from c10s_synthetic_components import (
    ContractError, D2PotentialStage, D2ReachGenerationConfig,
    D2ReachRouteTemplate, D2ReachStepTemplate, EvidenceStateSnapshot,
    FunctionalState, FunctionalTransition, IntervalGrid, StructuralAtom, StructuralRoute,
    StructuralRouteStep, StructuralSnapshot, StructuralTransformation,
    TransformationalStateSnapshot, SyntheticWorldBuilder, digest,
)
from theta_a_calibration_dgp import ThetaACalibrationDGPFactory
from theta_a_interval_observation import (
    IntervalMonitorConfig, IntervalS3Emission, IntervalS3KernelRow,
    interval_truth_sequence, summarize_interval_truth_path,
)
from c10s_direct_zt_isolation_test_support import synthetic_isolation_fixture
from c10s_direct_zt_pipeline import (
    PTAU_BASELINE_CONDITION_IDS, DirectZTArmEntitlementEvidence,
    DirectZTClusterRosterManifest, DirectZTConditionEvidence,
    DirectZTDesignContract, DirectZTDeploymentGenerationConfig,
    DirectZTInterferenceCluster, DirectZTRandomizationConfig,
    DirectZTTrajectoryGenerationConfig, build_direct_zt_potential_key,
    build_direct_zt_post_structural_snapshot,
    evaluate_direct_zt_accessibility_pair, evaluate_direct_zt_reach,
    evaluate_direct_zt_structural_potential, evaluate_direct_zt_trajectory,
    generate_direct_zt_cluster_assignments,
    generate_direct_zt_deployment_cluster_potentials,
)
from c10s_functional_history import (
    FunctionalHistoryDGPConfig, FunctionalHistoryRule,
    generate_direct_zt_event_history_potentials,
)
from c10s_direct_zt_value_bridge import (
    compute_direct_zt_vcont_truth, evaluate_direct_zt_value_attribution,
    _group_cluster_unit_members,
)
from c10s_direct_zt_qx_weighting import (
    project_direct_zt_assigned_interval_s3_observations,
    build_direct_zt_qx_weighted_observed_cluster_contributions_from_s3,
)
from c10s_direct_zt_estimator import estimate_direct_zt_theta_t_ht
from c10s_direct_zt_dgp_sources import (
    DirectZTConditionSource, DirectZTUnitBaselineSource, DirectZTOpportunitySource,
    DirectZTSourceCoverage, DirectZTSourceConfiguration,
    direct_zt_generator_dependency_fingerprint,
)
from c10s_direct_zt_experiment import DirectZTExperimentPlan, run_direct_zt_potential_chain, materialize_direct_zt_assignments, estimate_direct_zt_observed_arm, build_direct_zt_dgp_parameterization_manifest
from c10s_direct_zt_need_pre_z import DirectZTNeedPreZStipulation
from c10s_direct_zt_scenario_grid import (
    build_direct_zt_probability_sensitivity_grid,
    build_direct_zt_joint_boundary_scenarios,
)


class DirectZTEndToEndCausalChainTests(unittest.TestCase):
    DESIGN_ID = "DIRECT-ZT-E2E"
    DESIGN_VERSION = "001"
    CLUSTER_ID = "CLUSTER-1"
    TRANSFORMATION_ID = "TAU-FOCAL"
    TARGET_STATE = "TARGET-1"
    COMMON_R = "b" * 64
    GRID = IntervalGrid(
        boundaries=(Decimal("0"), Decimal("1"), Decimal("2"), Decimal("3")),
        grid_id="GRID-DIRECT-ZT-E2E", grid_version="001",
    )

    def setUp(self):
        fixture = ThetaACalibrationDGPFactory().build_fixture("positive", n_units=2)
        self.world = SyntheticWorldBuilder().generate(
            fixture["world_config"], fixture["d2_config"],
        )
        self.units = tuple(sorted(self.world.units, key=lambda row: row.unit_id))
        self.member_ids = tuple(unit.unit_id for unit in self.units)
        self.design = DirectZTDesignContract(
            self.DESIGN_ID, self.DESIGN_VERSION, "U-TAU-FOCAL-001",
            (self.TRANSFORMATION_ID,), PTAU_BASELINE_CONDITION_IDS,
        )
        cluster = DirectZTInterferenceCluster(
            interference_cluster_id=self.CLUSTER_ID,
            member_service_unit_ids=self.member_ids,
            opportunity_id="OPPORTUNITY-PREEXISTING-1",
            opportunity_owner_cluster_id=self.CLUSTER_ID,
            resource_manifest_sha256="1" * 64,
            membership_evidence_ref="TEST-EVIDENCE#CLUSTER-MEMBERSHIP",
            membership_evidence_sha256="2" * 64,
            opportunity_evidence_ref="TEST-EVIDENCE#PREEXISTING-OPPORTUNITY",
            opportunity_evidence_sha256="3" * 64,
        )
        self.roster = DirectZTClusterRosterManifest(
            design_id=self.DESIGN_ID, design_version=self.DESIGN_VERSION,
            world_id=self.world.world_id, world_version=self.world.world_version,
            dgp_id=self.world.dgp_id, dgp_version=self.world.dgp_version,
            service_unit_ids=self.member_ids, clusters=(cluster,),
            q_x_support_sha256=digest(tuple(sorted(
                self.world.q_x, key=lambda row: row.history_ref,
            ))),
            resource_allocation_manifest_sha256="4" * 64,
            dgp_graph_manifest_sha256="6" * 64,
            cross_cluster_isolation_status="ESTABLISHED",
            cross_cluster_isolation_verification_ref="TEST-EVIDENCE#CROSS-CLUSTER-ISOLATION",
            cross_cluster_isolation_verification_sha256="5" * 64,
        )
        self.roster, self.isolation_kwargs = synthetic_isolation_fixture(self.roster)
        self.roster.validate()
        self.common_r = {
            (self.CLUSTER_ID, unit_id): self.COMMON_R
            for unit_id in self.member_ids
        }
        self.design.validate()

    def _k1_k6(self):
        return {
            self.TRANSFORMATION_ID: tuple(
                DirectZTConditionEvidence(
                    condition_id=condition_id, state=1,
                    source_ref=f"PRE-Z-BASELINE#{condition_id}",
                    source_sha256="a" * 64, evidence_version="001",
                )
                for condition_id in PTAU_BASELINE_CONDITION_IDS
            )
        }

    def _k7(self, arm):
        return {
            self.TRANSFORMATION_ID: DirectZTArmEntitlementEvidence(
                design_id=self.DESIGN_ID, design_version=self.DESIGN_VERSION,
                interference_cluster_id=self.CLUSTER_ID,
                transformation_id=self.TRANSFORMATION_ID, potential_arm=arm,
                opportunity_id="OPPORTUNITY-PREEXISTING-1",
                opportunity_owner_cluster_id=self.CLUSTER_ID,
                status="ABSENT_CONFIRMED" if arm == 0 else "PRESENT_VALID",
                registry_complete=True,
                registry_snapshot_ref=f"REGISTRY-SNAPSHOT#Z{arm}",
                evidence_ref=f"K7-EVIDENCE#Z{arm}",
                evidence_sha256="c" * 64,
                token_id=None if arm == 0 else "CLAIM-ONLY-TOKEN-1",
                preexisting_opportunity=True,
                scope_matches=None if arm == 0 else True,
                token_not_expired=None if arm == 0 else True,
                issuer_authorized=None if arm == 0 else True,
                claim_only_scope=None if arm == 0 else True,
                non_transferable=None if arm == 0 else True,
            )
        }

    def _stage(self, unit_id):
        return D2PotentialStage(
            unit_id=unit_id, z=0, policy_id="COMMON-D2-POLICY",
            policy_version="001", policy_artifact_ref="COMMON-D2-ARTIFACT",
            actor_id="COMMON-D2-ACTOR", w_programmed=True, w_attempt=True,
            receipt=True, s_install=True, c_install=True, c_integrity=True,
            c_compat=True, c_oper=True, c_dep_star=True, a_f_post=True,
            d_f_opening=True, provenance_sha256="d" * 64,
        )

    def _structural_snapshot(self, unit_id, z_t):
        snapshot_id = f"STRUCT-BASE-{unit_id}-ZT{z_t}"
        return StructuralSnapshot(
            snapshot_id=snapshot_id, snapshot_version="001",
            world_id=self.world.world_id, world_version=self.world.world_version,
            dgp_id=self.world.dgp_id, dgp_version=self.world.dgp_version,
            unit_id=unit_id, potential_z=z_t, boundary_id="BOUNDARY-B1",
            context_id="CONTEXT-FOCAL", horizon=5.0,
            transformations=(StructuralTransformation(
                self.TRANSFORMATION_ID, "001", snapshot_id, 0,
            ),),
            universe_exhaustive=True, relations_exhaustive=True,
            conditions_exhaustive=True, resources_exhaustive=True,
            catalog_version="CATALOG-001", potential_axis="Z_T",
        )

    def _transformational_baseline(self, unit_id, z_t):
        return TransformationalStateSnapshot(
            snapshot_id=f"TRANSFORM-BASE-{unit_id}-ZT{z_t}",
            snapshot_version="001",
            world_id=self.world.world_id, world_version=self.world.world_version,
            dgp_id=self.world.dgp_id, dgp_version=self.world.dgp_version,
            unit_id=unit_id, potential_z=z_t, timepoint="BASELINE",
            boundary_id="BOUNDARY-B1", context_id="CONTEXT-FOCAL",
            catalog_version="CATALOG-001",
            atoms=(
                StructuralAtom("U", self.TRANSFORMATION_ID, "TRANSFORMATION", "001", 0, (("role", "FOCAL"),)),
                StructuralAtom("R", "REL-FOCAL", "RELATION", "001", 1, (("route", "FOCAL"),)),
                StructuralAtom("C", "COND-K1-K6", "CONDITION", "001", 1, (("authorization", "true"),)),
                StructuralAtom("X", "CTX-FOCAL", "CONTEXT", "001", 1, (("boundary", "B1"),)),
            ),
            component_complete=(("U", True), ("R", True), ("C", True), ("X", True)),
            potential_axis="Z_T",
        )

    def _reach_config(self):
        return D2ReachGenerationConfig(
            "REACH-DIRECT-ZT-E2E", "001", 5.0,
            (self.TRANSFORMATION_ID,), (self.TARGET_STATE,),
            (D2ReachRouteTemplate(
                "ROUTE-FOCAL", self.TARGET_STATE,
                (D2ReachStepTemplate(
                    self.TRANSFORMATION_ID, "S0", "S1", 1,
                ),),
                (), 1, "FOCAL",
            ),),
            True, True, True, True, True, False,
        )

    def _trajectory_config(self):
        return DirectZTTrajectoryGenerationConfig(
            config_id="TRAJECTORY-DIRECT-ZT-E2E", config_version="001",
            randomization_namespace=f"C10S-DIRECT-ZT:{self.DESIGN_ID}:R_COMMON",
            randomization_salt="E2E-TECHNICAL-CONTRACT-TEST",
            selection_probability_by_target=((self.TARGET_STATE, 1.0),),
            route_selection_weight=(("ROUTE-FOCAL", 1.0),),
            route_execution_probability=(("ROUTE-FOCAL", 1.0),),
            step_execution_probability=((self.TRANSFORMATION_ID, 1.0),),
        )

    def _build_scenario(self, *, enabled, attempt_probability, controller_error_probability):
        pair = evaluate_direct_zt_accessibility_pair(
            self.design, cluster_roster=self.roster,
            interference_cluster_id=self.CLUSTER_ID,
            invariant_k1_k6_evidence=self._k1_k6(),
            k7_evidence_z_t0=self._k7(0), k7_evidence_z_t1=self._k7(1),
        )
        self.assertEqual(pair.z_t0.t_acc, ())
        self.assertEqual(pair.z_t1.t_acc, (self.TRANSFORMATION_ID,))

        structural, reach, trajectories = {}, {}, {}
        reach_config = self._reach_config()
        trajectory_config = self._trajectory_config()
        structural_route = StructuralRoute(
            "ROUTE-FOCAL", self.TARGET_STATE,
            (StructuralRouteStep(
                self.TRANSFORMATION_ID, "S0", "S1", 1, duration=1.0,
            ),),
            (), 1, "FOCAL",
        )
        evidence = EvidenceStateSnapshot(
            "EVIDENCE-DIRECT-ZT-E2E", ("K1-K7-REGISTRY",),
            "COMPLETE", "VALID", "e" * 64, "001", "001",
        )

        for unit_id in self.member_ids:
            for z_t, accessibility in ((0, pair.z_t0), (1, pair.z_t1)):
                key = build_direct_zt_potential_key(
                    design=self.design, cluster_roster=self.roster,
                    interference_cluster_id=self.CLUSTER_ID,
                    service_unit_id=unit_id, z_t=z_t,
                    target_state=self.TARGET_STATE,
                    common_r_fingerprint=self.COMMON_R,
                )
                structural[(self.CLUSTER_ID, unit_id, z_t)] = evaluate_direct_zt_structural_potential(
                    key, self.design, accessibility,
                    self._transformational_baseline(unit_id, z_t),
                    post_snapshot_id=f"TRANSFORM-POST-{unit_id}-ZT{z_t}",
                    evidence_baseline=evidence, evidence_post=evidence,
                )
                post = build_direct_zt_post_structural_snapshot(
                    self._structural_snapshot(unit_id, z_t), self.design,
                    accessibility, potential_key=key,
                    post_snapshot_id=f"STRUCT-POST-{unit_id}-ZT{z_t}",
                )
                self.assertEqual(post.transformations[0].accessible_state, z_t)
                reach_potential = evaluate_direct_zt_reach(
                    key, post, (structural_route,), enumeration_complete=True,
                    target_states=(self.TARGET_STATE,),
                )
                reach[(self.CLUSTER_ID, unit_id, z_t, self.TARGET_STATE)] = reach_potential
                trajectories[(self.CLUSTER_ID, unit_id, z_t, self.TARGET_STATE)] = (
                    evaluate_direct_zt_trajectory(
                        key=key, reach_potential=reach_potential, snapshot=post,
                        reach_config=reach_config, trajectory_config=trajectory_config,
                        seed_commitment_sha256="f" * 64,
                    )
                )

        enabled_by_unit = {unit_id: enabled for unit_id in self.member_ids}
        deployment_config = DirectZTDeploymentGenerationConfig(
            design_id=self.DESIGN_ID, design_version=self.DESIGN_VERSION,
            claim_schedule_id="CLAIM-SCHEDULE-E2E", claim_schedule_version="001",
            scheduled_request_id="REQUEST-E2E",
            scheduled_opportunity_time=Decimal("1"),
            scheduled_attempt_time=Decimal("1.5"),
            controller_scheduled_time=Decimal("2"),
            attempt_realization_probability=attempt_probability,
            installation_probability=1.0, configuration_probability=1.0,
            activation_probability=1.0, controller_operational_probability=1.0,
            controller_error_probability=controller_error_probability,
            randomization_namespace=f"C10S-DIRECT-ZT:{self.DESIGN_ID}:DEPLOYMENT-DGP",
            randomization_salt="E2E-DEPLOYMENT-TECHNICAL-TEST",
        )
        deployment = generate_direct_zt_deployment_cluster_potentials(
            design=self.design, cluster_roster=self.roster,
            interference_cluster_id=self.CLUSTER_ID,
            member_service_unit_ids=self.member_ids,
            trajectory_target_state_by_unit={
                unit_id: self.TARGET_STATE for unit_id in self.member_ids
            },
            trajectories_by_unit_z_t_target={
                (unit_id, z_t, self.TARGET_STATE): trajectories[
                    (self.CLUSTER_ID, unit_id, z_t, self.TARGET_STATE)
                ]
                for unit_id in self.member_ids for z_t in (0, 1)
            },
            common_r_fingerprint_by_unit={
                unit_id: self.COMMON_R for unit_id in self.member_ids
            },
            enabled_state_by_unit=enabled_by_unit,
            enabled_state_source_ref_by_unit={
                unit_id: f"INDEPENDENT-ENABLED-SNAPSHOT#{unit_id}"
                for unit_id in self.member_ids
            },
            enabled_state_sha256_by_unit={
                unit_id: "9" * 64 for unit_id in self.member_ids
            },
            config=deployment_config, seed_commitment_sha256="8" * 64,
        )

        functional_rules = (FunctionalHistoryRule(
            rule_id="PKG-FOCAL-CONTROLLER-ADMIT", source="DEPLOYMENT",
            event_time=Decimal("2"), causal_family="PKG-FOCAL-CONTROLLER",
            provenance_ref="E2E-DGP#PKG-FOCAL-CONTROLLER",
            set_admission="ADMIT", deployment_field="controller_output",
            deployment_value="ADMIT",
        ),)
        history_config = FunctionalHistoryDGPConfig(
            dgp_id=self.world.dgp_id, dgp_version=self.world.dgp_version,
            mechanism_id="DIRECT-ZT-E2E-FUNCTIONAL-DGP", mechanism_version="001",
            run_id="RUN-DIRECT-ZT-E2E-TECHNICAL", history_version="001",
            adjudication_rules_version="B1-GATE154-001",
            support_start=Decimal("0"), support_end=Decimal("3"),
            profile_config_id="PROFILE-1", profile_config_version="001",
            rules=functional_rules,
        )
        initial_states = {
            (self.CLUSTER_ID, unit_id, z_t): FunctionalState(
                enabled, "NO_ADMISSION", "STANDARD", "PROFILE-1", "001",
            )
            for unit_id in self.member_ids for z_t in (0, 1)
        }
        common_d2 = {unit_id: self._stage(unit_id) for unit_id in self.member_ids}
        histories = generate_direct_zt_event_history_potentials(
            self.world, history_config, self.roster,
            initial_state_by_cluster_unit_z_t=initial_states,
            common_d2_stage_by_unit=common_d2,
            common_r_fingerprint_by_cluster_unit=self.common_r,
            trajectories_by_cluster_unit_z_t_target=trajectories,
            deployment_outcomes_by_cluster_unit_z_t=deployment,
        )
        truth = compute_direct_zt_vcont_truth(
            design_id=self.DESIGN_ID, design_version=self.DESIGN_VERSION,
            world=self.world, histories_by_cluster_unit_z_t=histories,
            cluster_roster=self.roster,
            common_r_fingerprint_by_cluster_unit=self.common_r,
            grid=self.GRID,
        )
        return {
            "structural": structural, "reach": reach, "trajectories": trajectories,
            "deployment": deployment, "histories": histories, "truth": truth,
            "common_d2": common_d2, "functional_rules": functional_rules,
        }

    def _adjudicate(self, scenario, functional_rules=None):
        return evaluate_direct_zt_value_attribution(
            design=self.design, truth_bundle=scenario["truth"],
            world=self.world, histories_by_cluster_unit_z_t=scenario["histories"],
            cluster_roster=self.roster,
            common_r_fingerprint_by_cluster_unit=self.common_r, grid=self.GRID,
            structural_potentials_by_cluster_unit_z_t=scenario["structural"],
            reach_potentials_by_cluster_unit_z_t_target=scenario["reach"],
            trajectories_by_cluster_unit_z_t_target=scenario["trajectories"],
            deployment_outcomes_by_cluster_unit_z_t=scenario["deployment"],
            common_d2_stage_by_unit=scenario["common_d2"],
            functional_rules=(
                scenario["functional_rules"] if functional_rules is None
                else functional_rules
            ),
        )

    def test_positive_full_chain_reaches_value_truth_and_observed_ht_boundary(self):
        scenario = self._build_scenario(
            enabled=True, attempt_probability=1.0,
            controller_error_probability=0.0,
        )
        result = self._adjudicate(scenario)
        self.assertTrue(result.first_stage_valid)
        self.assertTrue(result.deployment_attempt_invariant)
        self.assertTrue(result.common_d2_background_invariant)
        self.assertTrue(result.event_history_controller_linkage_valid)
        self.assertTrue(result.no_direct_assignment_path)
        self.assertGreater(result.theta_t_truth, 0.0)
        self.assertEqual(result.classification, "POSITIVE_CAUSAL_CONTRIBUTION_TO_ADMISSION_CONTINUITY")
        self.assertEqual((result.value_construct_id, result.value_dimension_id, result.outcome_id),
                         ("TGCV_VALUE", "ADMISSION_CONTINUITY", "V_CONT"))

        seed_material = "ab" * 32
        randomization = DirectZTRandomizationConfig(
            design_id=self.DESIGN_ID, design_version=self.DESIGN_VERSION,
            replicate_id="REP-E2E-OBSERVED",
            randomization_namespace=f"C10S-DIRECT-ZT:{self.DESIGN_ID}:R_ASSIGN",
            seed_commitment_sha256=hashlib.sha256(bytes.fromhex(seed_material)).hexdigest(),
            cluster_roster_sha256=self.roster.cluster_roster_sha256,
            probability_by_cluster=((self.CLUSTER_ID, 0.5),),
            stratum_by_cluster=((self.CLUSTER_ID, "UNSTRATIFIED"),),
        )
        assignments = generate_direct_zt_cluster_assignments(
            config=randomization, cluster_roster=self.roster,
            seed_material=seed_material, **self.isolation_kwargs,
        )
        q_x_by_history = {row.history_ref: row.mass for row in self.world.q_x}
        q_x_mass_by_unit = {
            unit.unit_id: q_x_by_history[unit.d2_baseline.baseline_history_ref]
            for unit in self.units
        }
        rows_by_truth = {}
        for history in scenario["histories"].values():
            interval_truth = interval_truth_sequence(history, self.GRID)
            emissions = tuple(
                IntervalS3Emission(
                    *summarize_interval_truth_path(interval),
                    "OBSERVED", "OBSERVED", "OBSERVED", "OBSERVED",
                )
                for interval in interval_truth
            )
            rows_by_truth[interval_truth] = IntervalS3KernelRow(
                interval_truth, ((emissions, 1.0),),
            )
        monitor = IntervalMonitorConfig(
            "MONITOR-DIRECT-ZT-E2E", "001", "CONTINUOUS_EVENT_COVERAGE", 0.0,
            Decimal("0"), Decimal("0"), Decimal("0"),
            "IDEAL_PERFECT_COMPLETE", tuple(rows_by_truth.values()),
        )
        observations = project_direct_zt_assigned_interval_s3_observations(
            histories_by_cluster_unit_z_t=scenario["histories"],
            assignments=assignments, grid=self.GRID, monitor_config=monitor,
            observation_seed_material="cd" * 32,
        )
        contributions = build_direct_zt_qx_weighted_observed_cluster_contributions_from_s3(
            q_x_mass_by_unit=q_x_mass_by_unit, observations_by_unit=observations,
            interference_cluster_id_by_unit={
                unit_id: self.CLUSTER_ID for unit_id in self.member_ids
            },
            assignments=assignments, grid=self.GRID, monitor_config=monitor,
            weighting_provenance_ref="E2E-TEST#QX-WEIGHTS",
            observation_bundle_ref="E2E-TEST#ASSIGNED-S3",
        )
        estimate = estimate_direct_zt_theta_t_ht(contributions)
        self.assertEqual((estimate.cluster_count, estimate.service_unit_count),
                         (1, len(self.member_ids)))
        self.assertTrue(float("-inf") < estimate.theta_t_hat < float("inf"))
        self.assertEqual(
            estimate.input_boundary,
            "OBSERVED_CLUSTER_ASSIGNMENT_PLUS_RESTRICTED_QX_WEIGHTED_OUTCOME_MASS_AND_RANGE_ENVELOPE",
        )
        self.assertEqual(estimate.inference_status, "FINITE_SAMPLE_HOEFFDING_95_CI")
        self.assertEqual(estimate.inference_method, "HOEFFDING_TWO_SIDED_FINITE_SAMPLE")
        self.assertLessEqual(estimate.ci_lower, estimate.theta_t_hat)
        self.assertGreaterEqual(estimate.ci_upper, estimate.theta_t_hat)

    def test_no_common_attempt_produces_zero_vcont_effect_not_forced_success(self):
        scenario = self._build_scenario(
            enabled=True, attempt_probability=0.0,
            controller_error_probability=0.0,
        )
        self.assertTrue(all(
            not row.attempt_initiated
            and row.installation_state == "NOT_ATTEMPTED"
            and row.controller_state == "NOT_ACTIVATED"
            for row in scenario["deployment"].values()
        ))
        result = self._adjudicate(scenario)
        self.assertAlmostEqual(result.theta_t_truth, 0.0, places=12)
        self.assertEqual(result.classification, "ZERO_OR_NEGLIGIBLE_EFFECT")

    def test_adverse_controller_behavior_yields_negative_value_dimension_effect(self):
        scenario = self._build_scenario(
            enabled=False, attempt_probability=1.0,
            controller_error_probability=1.0,
        )
        result = self._adjudicate(scenario)
        self.assertLess(result.theta_t_truth, 0.0)
        self.assertEqual(
            result.classification,
            "ADVERSE_CAUSAL_EFFECT_ON_ADMISSION_CONTINUITY",
        )

    def test_alternative_direct_trajectory_path_blocks_positive_attribution(self):
        scenario = self._build_scenario(
            enabled=True, attempt_probability=1.0,
            controller_error_probability=0.0,
        )
        alternative = FunctionalHistoryRule(
            rule_id="ALT-DIRECT-TRAJECTORY-TO-ADMISSION",
            source="TRAJECTORY", event_time=Decimal("2"),
            causal_family="ALTERNATIVE-DIRECT-PATH",
            provenance_ref="E2E-TEST#ALTERNATIVE-DIRECT-PATH",
            set_admission="ADMIT", trajectory_target_state=self.TARGET_STATE,
            trajectory_field="trajectory_status", trajectory_value="COMPLETED",
            trajectory_axis="Z_T",
        )
        result = self._adjudicate(
            scenario, scenario["functional_rules"] + (alternative,),
        )
        self.assertGreater(result.theta_t_truth, 0.0)
        self.assertFalse(result.no_direct_assignment_path)
        self.assertEqual(result.alternative_direct_path_rule_ids, (alternative.rule_id,))
        self.assertEqual(result.classification, "NOT_IDENTIFIED")



    def test_d2_cointervention_in_one_potential_blocks_attribution(self):
        scenario = self._build_scenario(
            enabled=True, attempt_probability=1.0,
            controller_error_probability=0.0,
        )
        unit_id = self.member_ids[0]
        key = (self.CLUSTER_ID, unit_id, 1)
        history = scenario["histories"][key]
        stage = scenario["common_d2"][unit_id]
        opposite_trigger = not getattr(stage, "w_programmed")
        provenance = "E2E-TEST#UNAUTHORIZED-D2-COINTERVENTION"
        rule = FunctionalHistoryRule(
            rule_id="UNAUTHORIZED-D2-COINTERVENTION",
            source="D2", event_time=Decimal("1"),
            causal_family="D2-COINTERVENTION",
            provenance_ref=provenance,
            d2_field="w_programmed", d2_value=opposite_trigger,
            set_enabled=not history.initial_post_z_state.enabled,
        )
        first = history.transitions[0]
        injected_state = replace(
            history.initial_post_z_state,
            enabled=not history.initial_post_z_state.enabled,
        )
        injected = FunctionalTransition(
            "UNAUTHORIZED-D2-COINTERVENTION-EVENT", Decimal("1"),
            history.initial_post_z_state, injected_state,
            "D2-COINTERVENTION", provenance,
        )
        continued_first = replace(
            first, state_before=injected_state,
            state_after=replace(first.state_after, enabled=injected_state.enabled),
        )
        transitions = (injected, continued_first, *history.transitions[1:])
        scenario["histories"][key] = replace(
            history, transitions=transitions,
            expected_transition_ids=tuple(row.transition_id for row in transitions),
        )
        scenario["truth"] = compute_direct_zt_vcont_truth(
            design_id=self.DESIGN_ID, design_version=self.DESIGN_VERSION,
            world=self.world, histories_by_cluster_unit_z_t=scenario["histories"],
            cluster_roster=self.roster,
            common_r_fingerprint_by_cluster_unit=self.common_r, grid=self.GRID,
        )
        result = self._adjudicate(
            scenario, scenario["functional_rules"] + (rule,),
        )
        self.assertFalse(result.common_d2_background_invariant)
        self.assertEqual(result.classification, "NOT_IDENTIFIED")

    def test_single_entry_orchestrator_connects_source_to_truth_and_observed_ht(self):
        dependency_ref, dependency_sha = direct_zt_generator_dependency_fingerprint()
        baseline_at = "2025-12-01T00:00:00Z"
        unit_sources = tuple(
            DirectZTUnitBaselineSource(
                service_unit_id=unit_id,
                target_system_id="SYSTEM-FOCAL",
                package_id="PKG-FOCAL-v1",
                package_version="001",
                baseline_snapshot_id="BASELINE-FOCAL-001",
                baseline_snapshot_at=baseline_at,
                conditions=tuple(
                    DirectZTConditionSource(
                        condition_id=condition_id, state=1,
                        source_ref=f"BASELINE-K1-K6#{unit_id}#{condition_id}",
                        source_sha256="a" * 64, evidence_version="001",
                        evaluated_at="2025-11-30T00:00:00Z",
                    )
                    for condition_id in PTAU_BASELINE_CONDITION_IDS
                ),
            )
            for unit_id in self.member_ids
        )
        source_configuration = DirectZTSourceConfiguration(
            design_id=self.DESIGN_ID, design_version=self.DESIGN_VERSION,
            universe_version="U-TAU-FOCAL-001",
            dgp_id="C10S-DIRECT-ZT-E2E-DGP", dgp_version="001",
            source_world_dgp_id=self.world.dgp_id,
            source_world_dgp_version=self.world.dgp_version,
            declared_at="2025-11-01T00:00:00Z",
            randomization_at="2026-01-02T00:00:00Z",
            interference_window_start="2026-01-03T00:00:00Z",
            interference_window_end="2026-01-04T00:00:00Z",
            unit_sources=unit_sources,
            opportunities=(DirectZTOpportunitySource(
                "OPPORTUNITY-PREEXISTING-1", self.member_ids,
                "2025-11-30T00:00:00Z", "E2E#OPPORTUNITY", "b" * 64,
            ),),
            resources=(), transmissions=(), routes=(),
            coverage=DirectZTSourceCoverage(
                "COMPLETE", "COMPLETE", "COMPLETE", "COMPLETE", "COMPLETE", "COMPLETE",
                dependency_ref, dependency_sha,
            ),
        )
        evidence_baseline = EvidenceStateSnapshot(
            "EVIDENCE-DIRECT-ZT-ORCHESTRATOR-BASELINE", ("K1-K6-REGISTRY",),
            "COMPLETE", "VALID", "e" * 64, "001", "001",
        )
        evidence_post = EvidenceStateSnapshot(
            "EVIDENCE-DIRECT-ZT-ORCHESTRATOR-POST", ("K1-K7-REGISTRY",),
            "COMPLETE", "VALID", "d" * 64, "001", "001",
        )
        route = StructuralRoute(
            "ROUTE-FOCAL", self.TARGET_STATE,
            (StructuralRouteStep(
                self.TRANSFORMATION_ID, "S0", "S1", 1, duration=1.0,
            ),),
            (), 1, "FOCAL",
        )
        rule = FunctionalHistoryRule(
            rule_id="PKG-FOCAL-CONTROLLER-ADMIT", source="DEPLOYMENT",
            event_time=Decimal("2"), causal_family="PKG-FOCAL-CONTROLLER",
            provenance_ref="E2E-DGP#PKG-FOCAL-CONTROLLER",
            set_admission="ADMIT", deployment_field="controller_output",
            deployment_value="ADMIT",
        )
        history_config = FunctionalHistoryDGPConfig(
            dgp_id=self.world.dgp_id, dgp_version=self.world.dgp_version,
            mechanism_id="DIRECT-ZT-ORCHESTRATOR-FUNCTIONAL-DGP", mechanism_version="001",
            run_id="RUN-DIRECT-ZT-ORCHESTRATOR-TEST", history_version="001",
            adjudication_rules_version="B1-GATE154-001",
            support_start=Decimal("0"), support_end=Decimal("3"),
            profile_config_id="PROFILE-1", profile_config_version="001",
            rules=(rule,),
        )
        deployment_config = DirectZTDeploymentGenerationConfig(
            design_id=self.DESIGN_ID, design_version=self.DESIGN_VERSION,
            claim_schedule_id="CLAIM-SCHEDULE-ORCH", claim_schedule_version="001",
            scheduled_request_id="REQUEST-ORCH",
            scheduled_opportunity_time=Decimal("1"),
            scheduled_attempt_time=Decimal("1.5"),
            controller_scheduled_time=Decimal("2"),
            attempt_realization_probability=1.0,
            installation_probability=1.0, configuration_probability=1.0,
            activation_probability=1.0, controller_operational_probability=1.0,
            controller_error_probability=0.0,
            randomization_namespace=f"C10S-DIRECT-ZT:{self.DESIGN_ID}:DEPLOYMENT-DGP",
            randomization_salt="ORCHESTRATOR-INTEGRATION-TEST",
        )
        plan = DirectZTExperimentPlan(
            world=self.world, design=self.design,
            source_configuration=source_configuration,
            need_pre_z_stipulations=tuple(
                DirectZTNeedPreZStipulation(
                    service_unit_id=unit_id,
                    b1_ue_id=f"B1-UE-{index + 1}",
                    package_id="PKG-FOCAL-v1", package_version="001",
                    focal_objective_id="B1-FOCAL-ADMISSION",
                    objective_scope_id="B1-SERVICE-SCOPE-001",
                    scope_closed=True,
                    stipulation_state=(
                        "EXPLICIT_INCLUSION" if index == 0 else "EXPLICIT_EXCLUSION"
                    ),
                    stipulation_id=f"NEED-PREZ-{unit_id}",
                    stipulation_version="001",
                    stipulated_at="2026-01-01T00:00:00Z",
                    source_ref=f"RESERVED-NEED-STIPULATION#{unit_id}",
                    source_sha256=("a" if index == 0 else "b") * 64,
                )
                for index, unit_id in enumerate(self.member_ids)
            ),
            issuer_id="C10S-DGP-ORCHESTRATOR-TEST-ISSUER",
            issuer_hmac_key=b"direct-z-t-orchestrator-test-key-2026",
            evidence_issued_at="2025-12-01T00:00:00Z",
            evidence_valid_until="2027-12-01T00:00:00Z",
            evidence_as_of=datetime(2026, 1, 1, tzinfo=timezone.utc),
            target_state_by_unit={unit_id: self.TARGET_STATE for unit_id in self.member_ids},
            common_r_fingerprint_by_unit={unit_id: self.COMMON_R for unit_id in self.member_ids},
            transformational_baseline_by_unit_arm={
                (unit_id, z_t): self._transformational_baseline(unit_id, z_t)
                for unit_id in self.member_ids for z_t in (0, 1)
            },
            structural_baseline_by_unit_arm={
                (unit_id, z_t): self._structural_snapshot(unit_id, z_t)
                for unit_id in self.member_ids for z_t in (0, 1)
            },
            evidence_baseline_by_unit_arm={
                (unit_id, z_t): evidence_baseline
                for unit_id in self.member_ids for z_t in (0, 1)
            },
            evidence_post_by_unit_arm={
                (unit_id, z_t): evidence_post
                for unit_id in self.member_ids for z_t in (0, 1)
            },
            reach_enumeration_complete_by_unit_arm={
                (unit_id, z_t): True
                for unit_id in self.member_ids for z_t in (0, 1)
            },
            reach_search_truncated_by_unit_arm={
                (unit_id, z_t): False
                for unit_id in self.member_ids for z_t in (0, 1)
            },
            routes=(route,), reach_config=self._reach_config(),
            trajectory_config=self._trajectory_config(),
            trajectory_seed_commitment_sha256="f" * 64,
            deployment_config=deployment_config,
            deployment_seed_commitment_sha256="8" * 64,
            enabled_state_by_unit={unit_id: True for unit_id in self.member_ids},
            enabled_state_source_ref_by_unit={
                unit_id: f"INDEPENDENT-ENABLED#{unit_id}" for unit_id in self.member_ids
            },
            enabled_state_sha256_by_unit={unit_id: "9" * 64 for unit_id in self.member_ids},
            initial_functional_state_by_unit={
                unit_id: FunctionalState(True, "NO_ADMISSION", "STANDARD", "PROFILE-1", "001")
                for unit_id in self.member_ids
            },
            common_d2_stage_by_unit={
                unit_id: self._stage(unit_id) for unit_id in self.member_ids
            },
            functional_history_config=history_config, attribution_rules=(rule,), interval_grid=self.GRID,
        )
        original_attempt_probability = plan.deployment_config.attempt_realization_probability
        scenario_grid = build_direct_zt_probability_sensitivity_grid(plan)
        self.assertEqual(len(scenario_grid), 19)
        self.assertEqual(scenario_grid[0].role, "CENTRAL_REFERENCE")
        self.assertEqual(scenario_grid[0].level, 0.5)
        self.assertTrue(all(row.scenario_sha256 for row in scenario_grid))
        self.assertEqual(
            {row.factor_id for row in scenario_grid[1:]},
            {
                "attempt_realization_probability", "installation_probability",
                "configuration_probability", "activation_probability",
                "controller_operational_probability", "controller_error_probability",
                "selection_probability_by_target", "route_execution_probability",
                "step_execution_probability",
            },
        )
        self.assertEqual(
            plan.deployment_config.attempt_realization_probability,
            original_attempt_probability,
        )
        boundary_scenarios = build_direct_zt_joint_boundary_scenarios(plan)
        self.assertEqual(len(boundary_scenarios), 8)
        self.assertTrue(all(row.role == "JOINT_BOUNDARY" for row in boundary_scenarios))
        self.assertEqual(
            {row.scenario_id for row in boundary_scenarios},
            {
                "DIRECT-ZT-BOUNDARY-ALL-SUCCESS-NO-ERROR",
                "DIRECT-ZT-BOUNDARY-NO-ATTEMPT",
                "DIRECT-ZT-BOUNDARY-NO-REACH",
                "DIRECT-ZT-BOUNDARY-NO-TRAJECTORY",
                "DIRECT-ZT-BOUNDARY-ADVERSE-CONTROLLER",
                "DIRECT-ZT-INTERACTION-ATTEMPT-INSTALLATION",
                "DIRECT-ZT-INTERACTION-ACTIVATION-CONTROLLER",
                "DIRECT-ZT-INTERACTION-CONTROLLER-ERROR-BASELINE",
            },
        )
        experiment = run_direct_zt_potential_chain(plan)
        self.assertEqual(len(experiment.source_materialization.partition.clusters), 1)
        self.assertEqual(len(experiment.accessibility_pairs_by_cluster), 1)
        self.assertEqual(len(experiment.structural_potentials), len(self.member_ids) * 2)
        self.assertEqual(len(experiment.reach_potentials), len(self.member_ids) * 2)
        self.assertEqual(len(experiment.trajectories), len(self.member_ids) * 2)
        self.assertEqual(len(experiment.deployment_outcomes), len(self.member_ids) * 2)
        self.assertEqual(len(experiment.event_histories), len(self.member_ids) * 2)
        self.assertGreater(experiment.value_truth.theta_t_truth, 0.0)
        self.assertTrue(experiment.attribution.causal_attribution_supported)
        self.assertEqual(experiment.need_pre_z_census.truth_1_count, 1)
        self.assertEqual(experiment.need_pre_z_census.truth_0_count, 1)
        self.assertEqual(experiment.need_pre_z_census.visibility, "EVALUATOR_ONLY")
        experiment.parameterization_manifest.validate()
        changed_parameterization = build_direct_zt_dgp_parameterization_manifest(
            plan=replace(
                plan,
                deployment_config=replace(
                    plan.deployment_config, installation_probability=0.5,
                ),
            ),
            cluster_roster=experiment.roster_build.roster,
            need_pre_z_census=experiment.need_pre_z_census,
        )
        self.assertNotEqual(
            experiment.parameterization_manifest.parameterization_sha256,
            changed_parameterization.parameterization_sha256,
        )
        swapped_need = tuple(
            replace(
                row,
                stipulation_state=(
                    "EXPLICIT_EXCLUSION"
                    if row.stipulation_state == "EXPLICIT_INCLUSION"
                    else "EXPLICIT_INCLUSION"
                ),
            )
            for row in plan.need_pre_z_stipulations
        )
        swapped_need_experiment = run_direct_zt_potential_chain(
            replace(plan, need_pre_z_stipulations=swapped_need)
        )
        self.assertEqual(
            swapped_need_experiment.value_truth.theta_t_truth,
            experiment.value_truth.theta_t_truth,
        )
        self.assertNotEqual(
            swapped_need_experiment.need_pre_z_census.census_sha256,
            experiment.need_pre_z_census.census_sha256,
        )

        # The observed estimator is wired end-to-end but remains an explicit
        # call with technical fixture assignments; the potential runner above
        # did not create assignments.
        cluster = experiment.roster_build.roster.clusters[0]
        seed_material = "ab" * 32
        randomization = DirectZTRandomizationConfig(
            design_id=self.DESIGN_ID, design_version=self.DESIGN_VERSION,
            replicate_id="REP-ORCHESTRATOR-OBSERVED",
            randomization_namespace=f"C10S-DIRECT-ZT:{self.DESIGN_ID}:R_ASSIGN",
            seed_commitment_sha256=hashlib.sha256(bytes.fromhex(seed_material)).hexdigest(),
            cluster_roster_sha256=experiment.roster_build.roster.cluster_roster_sha256,
            probability_by_cluster=((cluster.interference_cluster_id, 0.5),),
            stratum_by_cluster=((cluster.interference_cluster_id, "UNSTRATIFIED"),),
        )
        with self.assertRaisesRegex(ContractError, "Bernoulli\\(0.5\\)"):
            materialize_direct_zt_assignments(
                experiment=experiment,
                randomization_config=replace(
                    randomization,
                    probability_by_cluster=((cluster.interference_cluster_id, 0.4),),
                ),
                seed_material=seed_material,
                issuer_hmac_keys={plan.issuer_id: plan.issuer_hmac_key},
                verification_time=plan.evidence_as_of,
            )
        assignments = materialize_direct_zt_assignments(
            experiment=experiment, randomization_config=randomization,
            seed_material=seed_material,
            issuer_hmac_keys={plan.issuer_id: plan.issuer_hmac_key},
            verification_time=plan.evidence_as_of,
        )
        kernel_rows = {}
        for history in experiment.event_histories.values():
            path = interval_truth_sequence(history, self.GRID)
            emissions = tuple(
                IntervalS3Emission(
                    *summarize_interval_truth_path(interval),
                    "OBSERVED", "OBSERVED", "OBSERVED", "OBSERVED",
                )
                for interval in path
            )
            kernel_rows[path] = IntervalS3KernelRow(path, ((emissions, 1.0),))
        monitor = IntervalMonitorConfig(
            "MONITOR-DIRECT-ZT-ORCHESTRATOR", "001",
            "CONTINUOUS_EVENT_COVERAGE", 0.0,
            Decimal("0"), Decimal("0"), Decimal("0"),
            "IDEAL_PERFECT_COMPLETE", tuple(kernel_rows.values()),
        )
        observed = estimate_direct_zt_observed_arm(
            experiment=experiment, assignments=assignments,
            monitor_config=monitor, observation_seed_material="cd" * 32,
            weighting_provenance_ref="ORCHESTRATOR-TEST#QX",
            observation_bundle_ref="ORCHESTRATOR-TEST#ASSIGNED-S3",
        )
        self.assertEqual(observed.estimate.cluster_count, 1)
        self.assertEqual(observed.estimate.service_unit_count, len(self.member_ids))
        self.assertEqual(
            observed.estimate.input_boundary,
            "OBSERVED_CLUSTER_ASSIGNMENT_PLUS_RESTRICTED_QX_WEIGHTED_OUTCOME_MASS_AND_RANGE_ENVELOPE",
        )
        self.assertEqual(observed.measurement_status, "POINT_IDENTIFIED_UNDER_IDEAL_COMPLETE_S3")
        self.assertEqual(observed.measurement_mode, "IDEAL_PERFECT_COMPLETE")
        self.assertEqual(observed.monitor_kernel_sha256, monitor.joint_kernel_sha256)
        self.assertEqual(observed.observation_seed_commitment_sha256, hashlib.sha256(bytes.fromhex("cd" * 32)).hexdigest())
        self.assertEqual(observed.interval_grid_sha256, digest(experiment.interval_grid))
        imperfect_observed = estimate_direct_zt_observed_arm(
            experiment=experiment, assignments=assignments,
            monitor_config=replace(monitor, measurement_mode="IMPERFECT_UNCALIBRATED"),
            observation_seed_material="cd" * 32,
            weighting_provenance_ref="ORCHESTRATOR-TEST#QX-IMPERFECT",
            observation_bundle_ref="ORCHESTRATOR-TEST#ASSIGNED-S3-IMPERFECT",
        )
        self.assertIsNone(imperfect_observed.estimate)
        self.assertEqual(imperfect_observed.weighted_cluster_contributions, ())
        self.assertEqual(imperfect_observed.measurement_status, "MEASUREMENT_INDETERMINATE")
        self.assertEqual(imperfect_observed.measurement_mode, "IMPERFECT_UNCALIBRATED")
        self.assertTrue(imperfect_observed.measurement_abstention_reason)

        bad_grid_plan = replace(
            plan,
            interval_grid=IntervalGrid(
                (Decimal("0"), Decimal("1"), Decimal("3")),
                "GRID-DIRECT-ZT-BAD", "001",
            ),
        )
        with self.assertRaises(ContractError):
            run_direct_zt_potential_chain(bad_grid_plan)

        null_plan = replace(
            plan,
            deployment_config=replace(
                plan.deployment_config, attempt_realization_probability=0.0,
            ),
        )
        null_run = run_direct_zt_potential_chain(null_plan)
        self.assertAlmostEqual(null_run.value_truth.theta_t_truth, 0.0, places=12)
        self.assertEqual(null_run.attribution.classification, "ZERO_OR_NEGLIGIBLE_EFFECT")

        adverse_plan = replace(
            plan,
            deployment_config=replace(
                plan.deployment_config, controller_error_probability=1.0,
            ),
            initial_functional_state_by_unit={
                unit_id: FunctionalState(False, "NO_ADMISSION", "STANDARD", "PROFILE-1", "001")
                for unit_id in self.member_ids
            },
            enabled_state_by_unit={unit_id: False for unit_id in self.member_ids},
            enabled_state_source_ref_by_unit={
                unit_id: f"INDEPENDENT-ENABLED-ADVERSE#{unit_id}" for unit_id in self.member_ids
            },
            enabled_state_sha256_by_unit={unit_id: "7" * 64 for unit_id in self.member_ids},
        )
        adverse_run = run_direct_zt_potential_chain(adverse_plan)
        self.assertLess(adverse_run.value_truth.theta_t_truth, 0.0)
        self.assertEqual(
            adverse_run.attribution.classification,
            "ADVERSE_CAUSAL_EFFECT_ON_ADMISSION_CONTINUITY",
        )

        alternative_rule = FunctionalHistoryRule(
            rule_id="ALT-DIRECT-TRAJECTORY-TO-ADMISSION",
            source="TRAJECTORY", event_time=Decimal("2"),
            causal_family="ALTERNATIVE-DIRECT-PATH",
            provenance_ref="ORCHESTRATOR-TEST#ALTERNATIVE-DIRECT-PATH",
            set_admission="ADMIT", trajectory_target_state=self.TARGET_STATE,
            trajectory_field="trajectory_status", trajectory_value="COMPLETED",
            trajectory_axis="Z_T",
        )
        nonidentified_plan = replace(
            plan, attribution_rules=plan.attribution_rules + (alternative_rule,),
        )
        nonidentified_run = run_direct_zt_potential_chain(nonidentified_plan)
        self.assertGreater(nonidentified_run.value_truth.theta_t_truth, 0.0)
        self.assertFalse(nonidentified_run.attribution.no_direct_assignment_path)
        self.assertEqual(nonidentified_run.attribution.classification, "NOT_IDENTIFIED")


class DirectZTValueClusterIndexPerformanceContractTests(unittest.TestCase):
    def test_cluster_member_index_matches_reference_filter_and_is_sorted(self):
        pairs = {("C2", "U4"), ("C1", "U3"), ("C1", "U1"), ("C2", "U2")}
        optimized = _group_cluster_unit_members(pairs)
        reference = {
            cluster_id: sorted(unit_id for c_id, unit_id in pairs if c_id == cluster_id)
            for cluster_id in sorted({c_id for c_id, _ in pairs})
        }
        self.assertEqual(optimized, reference)
        self.assertEqual(optimized, {"C1": ["U1", "U3"], "C2": ["U2", "U4"]})


if __name__ == "__main__":
    unittest.main()
