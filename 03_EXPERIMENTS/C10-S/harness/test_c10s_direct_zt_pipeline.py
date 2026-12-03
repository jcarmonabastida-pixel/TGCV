"""Unit tests for direct-Z_T identity, K1-K7 and structural projection."""
from __future__ import annotations

import hashlib
import unittest
from dataclasses import replace
from decimal import Decimal

from c10s_functional_history import DirectZTTrajectoryPotential
from c10s_synthetic_components import (
    ContractError, StructuralSnapshot, StructuralTransformation,
    StructuralAtom, TransformationalStateSnapshot, EvidenceStateSnapshot,
)
from c10s_direct_zt_isolation_test_support import synthetic_isolation_fixture
from c10s_direct_zt_pipeline import (
    PTAU_BASELINE_CONDITION_IDS,
    DirectZTArmEntitlementEvidence,
    DirectZTClusterAssignment,
    DirectZTConditionEvidence,
    DirectZTDesignContract,
    DirectZTDeploymentGenerationConfig,
    DirectZTPotentialKey,
    build_direct_zt_potential_key,
    generate_direct_zt_deployment_cluster_potentials,
    DirectZTInterferenceCluster,
    DirectZTClusterRosterManifest,
    DirectZTRandomizationConfig,
    generate_direct_zt_cluster_assignments as _run_assignment_primitive,
    build_direct_zt_post_structural_snapshot,
    evaluate_direct_zt_accessibility,
    evaluate_direct_zt_accessibility_pair,
    evaluate_direct_zt_structural_potential,
)


class DirectZTPipelineTests(unittest.TestCase):
    def design(self):
        return DirectZTDesignContract(
            "DIRECT-ZT-001", "001", "U-TAU-001",
            ("TAU-FOCAL",), PTAU_BASELINE_CONDITION_IDS,
        )

    def k1_k6(self, state=1):
        return {
            "TAU-FOCAL": tuple(
                DirectZTConditionEvidence(
                    condition_id, state, f"BASELINE#{condition_id}",
                    "a" * 64, "001",
                )
                for condition_id in PTAU_BASELINE_CONDITION_IDS
            )
        }

    def k7(self, arm, status):
        return {
            "TAU-FOCAL": DirectZTArmEntitlementEvidence(
                design_id="DIRECT-ZT-001", design_version="001",
                interference_cluster_id="CLUSTER-1",
                transformation_id="TAU-FOCAL", potential_arm=arm,
                opportunity_id="OPPORTUNITY-1",
                opportunity_owner_cluster_id="CLUSTER-1",
                status=status, registry_complete=True,
                registry_snapshot_ref=f"REGISTRY-Z{arm}",
                evidence_ref=f"K7-EVIDENCE-Z{arm}",
                evidence_sha256="c" * 64,
                token_id="TOKEN-1" if status == "PRESENT_VALID" else None,
                preexisting_opportunity=True,
                scope_matches=True if status == "PRESENT_VALID" else None,
                token_not_expired=True if status == "PRESENT_VALID" else None,
                issuer_authorized=True if status == "PRESENT_VALID" else None,
                claim_only_scope=True if status == "PRESENT_VALID" else None,
                non_transferable=True if status == "PRESENT_VALID" else None,
            )
        }

    def pair(self):
        roster = self.cluster_roster({"CLUSTER-1": ("SERVICE-1",)})
        return evaluate_direct_zt_accessibility_pair(
            self.design(), cluster_roster=roster, interference_cluster_id="CLUSTER-1",
            invariant_k1_k6_evidence=self.k1_k6(),
            k7_evidence_z_t0=self.k7(0, "ABSENT_CONFIRMED"),
            k7_evidence_z_t1=self.k7(1, "PRESENT_VALID"),
        )

    def test_unresolved_p_tau_remains_unknown_and_blocks_tacc(self):
        result = evaluate_direct_zt_accessibility(
            self.design(),
            cluster_roster=self.cluster_roster({"CLUSTER-1": ("SERVICE-1",)}),
            interference_cluster_id="CLUSTER-1", potential_arm=0,
            evidence_by_transformation=self.k1_k6(state="?"),
            entitlement_evidence_by_transformation=self.k7(0, "ABSENT_CONFIRMED"),
        )
        self.assertEqual(result.predicate_results[0].status, "UNRESOLVED")
        self.assertIsNone(result.predicate_results[0].predicate_state)
        self.assertIsNone(result.t_acc)
        self.assertEqual(result.unresolved_transformations, ("TAU-FOCAL",))

    def test_primary_pair_changes_only_k7_and_derives_tacc(self):
        result = self.pair()
        self.assertEqual(result.z_t0.t_acc, ())
        self.assertEqual(result.z_t1.t_acc, ("TAU-FOCAL",))
        self.assertEqual(result.delta_t_acc, (("TAU-FOCAL",), ()))

    def test_primary_support_rejects_non_true_invariant_k1_k6(self):
        with self.assertRaises(ContractError):
            evaluate_direct_zt_accessibility_pair(
                self.design(),
                cluster_roster=self.cluster_roster({"CLUSTER-1": ("SERVICE-1",)}),
                interference_cluster_id="CLUSTER-1",
                invariant_k1_k6_evidence=self.k1_k6(state="?"),
                k7_evidence_z_t0=self.k7(0, "ABSENT_CONFIRMED"),
                k7_evidence_z_t1=self.k7(1, "PRESENT_VALID"),
            )

    def test_k7_valid_token_cannot_grant_capacity(self):
        bad = self.k7(1, "PRESENT_VALID")
        bad["TAU-FOCAL"] = DirectZTArmEntitlementEvidence(
            **{**bad["TAU-FOCAL"].__dict__, "grants_capacity": True}
        )
        with self.assertRaises(ContractError):
            evaluate_direct_zt_accessibility(
                self.design(),
                cluster_roster=self.cluster_roster({"CLUSTER-1": ("SERVICE-1",)}),
                interference_cluster_id="CLUSTER-1", potential_arm=1, evidence_by_transformation=self.k1_k6(),
                entitlement_evidence_by_transformation=bad,
            )

    def test_post_snapshot_projects_only_tacc_accessibility(self):
        pair = self.pair()
        baseline = StructuralSnapshot(
            snapshot_id="S0", snapshot_version="001",
            world_id="WORLD-1", world_version="001",
            dgp_id="DGP-1", dgp_version="001", unit_id="SERVICE-1",
            potential_z=1, boundary_id="BOUNDARY-1", context_id="CONTEXT-1",
            horizon=10.0,
            transformations=(
                StructuralTransformation("TAU-FOCAL", "001", "S0", 0),
            ),
            universe_exhaustive=True, relations_exhaustive=True,
            conditions_exhaustive=True, resources_exhaustive=True,
            catalog_version="CAT-1", potential_axis="Z_T",
        )
        roster = self.cluster_roster({"CLUSTER-1": ("SERVICE-1",)})
        key = build_direct_zt_potential_key(
            design=self.design(), cluster_roster=roster,
            interference_cluster_id="CLUSTER-1", service_unit_id="SERVICE-1",
            z_t=1, target_state="TARGET-1", common_r_fingerprint="b" * 64,
        )
        post = build_direct_zt_post_structural_snapshot(
            baseline, self.design(), pair.z_t1,
            potential_key=key, post_snapshot_id="S1",
        )
        self.assertEqual(post.snapshot_id, "S1")
        self.assertEqual(post.transformations[0].accessible_state, 1)
        self.assertEqual(baseline.transformations[0].accessible_state, 0)


    def test_ptau_tacc_materializes_direct_delta_tacc_on_u_only(self):
        pair = self.pair()
        baseline = TransformationalStateSnapshot(
            snapshot_id="TS-B", snapshot_version="001",
            world_id="WORLD-1", world_version="001",
            dgp_id="DGP-1", dgp_version="001",
            unit_id="SERVICE-1", potential_z=1, timepoint="BASELINE",
            boundary_id="BOUNDARY-1", context_id="CONTEXT-1",
            catalog_version="CAT-1",
            atoms=(
                StructuralAtom("U", "TAU-FOCAL", "TRANSFORMATION", "001", 0, (("role", "FOCAL"),)),
                StructuralAtom("R", "REL-1", "RELATION", "001", 1, (("from", "S0"), ("to", "S1"))),
                StructuralAtom("C", "COND-1", "CONDITION", "001", 1, (("rule", "K1-K6"),)),
                StructuralAtom("X", "CTX-1", "CONTEXT", "001", 1, (("boundary", "B1"),)),
            ),
            component_complete=(("U", True), ("R", True), ("C", True), ("X", True)),
            potential_axis="Z_T",
        )
        roster = self.cluster_roster({"CLUSTER-1": ("SERVICE-1",)})
        key = build_direct_zt_potential_key(
            design=self.design(), cluster_roster=roster,
            interference_cluster_id="CLUSTER-1", service_unit_id="SERVICE-1",
            z_t=1, target_state="TARGET-1", common_r_fingerprint="b" * 64,
        )
        evidence = EvidenceStateSnapshot(
            "EVIDENCE-1", ("K1-K7-REGISTRY",), "COMPLETE", "VALID",
            "a" * 64, "001", "001",
        )
        potential = evaluate_direct_zt_structural_potential(
            key, self.design(), pair.z_t1, baseline,
            post_snapshot_id="TS-P",
            evidence_baseline=evidence, evidence_post=evidence,
        )
        self.assertEqual(potential.delta.delta_state, 1)
        self.assertEqual(len(potential.delta.delta_u), 1)
        self.assertEqual(potential.delta.delta_u[0].change_kind, "MODIFIED")
        self.assertEqual(potential.delta.delta_u[0].change_state, 1)
        self.assertTrue(all(
            row.change_state == 0
            for rows in (potential.delta.delta_r, potential.delta.delta_c, potential.delta.delta_x)
            for row in rows
        ))
        self.assertFalse(potential.delta.evidence_delta.changed)

    def test_assignment_is_cluster_level_and_requires_r_assign_identity(self):
        assignment = DirectZTClusterAssignment(
            "DIRECT-ZT-001", "001", "REP-1", "CLUSTER-1",
            ("SERVICE-1", "SERVICE-2"), 1, 0.5, "STRATUM-1", "d" * 64,
            "C10S-DIRECT-ZT:DIRECT-ZT-001:R_ASSIGN", "e" * 64, "f" * 64, "a" * 64,
        )
        assignment.validate()
        with self.assertRaises(ContractError):
            DirectZTClusterAssignment(
                "DIRECT-ZT-001", "001", "REP-1", "CLUSTER-1",
                ("SERVICE-1", "SERVICE-2"), 1, 1.0, "STRATUM-1", "d" * 64,
                "C10S-DIRECT-ZT:DIRECT-ZT-001:R_ASSIGN", "e" * 64, "f" * 64, "a" * 64,
            ).validate()


    def cluster_roster(self, members):
        clusters = []
        for index, (cluster_id, member_ids) in enumerate(sorted(members.items()), start=1):
            singleton_ref = f"SINGLETON-NON-RIVALITY#{cluster_id}" if len(member_ids) == 1 else None
            singleton_sha = (str(index) * 64) if len(member_ids) == 1 else None
            clusters.append(DirectZTInterferenceCluster(
                interference_cluster_id=cluster_id,
                member_service_unit_ids=tuple(sorted(member_ids)),
                opportunity_id=("OPPORTUNITY-1" if cluster_id == "CLUSTER-1" else f"OPPORTUNITY-{cluster_id}"),
                opportunity_owner_cluster_id=cluster_id,
                resource_manifest_sha256=str(index + 1) * 64,
                membership_evidence_ref=f"MEMBERSHIP#{cluster_id}",
                membership_evidence_sha256=str(index + 2) * 64,
                opportunity_evidence_ref=f"OPPORTUNITY-EVIDENCE#{cluster_id}",
                opportunity_evidence_sha256=str(index + 3) * 64,
                singleton_non_rivality_evidence_ref=singleton_ref,
                singleton_non_rivality_evidence_sha256=singleton_sha,
            ))
        roster = DirectZTClusterRosterManifest(
            design_id="DIRECT-ZT-001", design_version="001",
            world_id="WORLD-1", world_version="001",
            dgp_id="DGP-TEST-ONLY", dgp_version="001",
            service_unit_ids=tuple(sorted(
                unit_id for member_ids in members.values() for unit_id in member_ids
            )),
            clusters=tuple(clusters),
            q_x_support_sha256="a" * 64,
            resource_allocation_manifest_sha256="b" * 64,
            dgp_graph_manifest_sha256="d" * 64,
            cross_cluster_isolation_status="ESTABLISHED",
            cross_cluster_isolation_verification_ref="CROSS-CLUSTER-ISOLATION#EVIDENCE",
            cross_cluster_isolation_verification_sha256="c" * 64,
        )
        return synthetic_isolation_fixture(roster)[0]

    def generate_assignments(self, *, config, cluster_roster, seed_material):
        verified_roster, evidence_kwargs = synthetic_isolation_fixture(cluster_roster)
        self.assertEqual(verified_roster, cluster_roster)
        return _run_assignment_primitive(
            config=config, cluster_roster=cluster_roster,
            seed_material=seed_material, **evidence_kwargs,
        )

    def randomization_config(self, roster, seed_material="ab" * 32, replicate_id="REP-1"):
        return DirectZTRandomizationConfig(
            design_id="DIRECT-ZT-001",
            design_version="001",
            replicate_id=replicate_id,
            randomization_namespace="C10S-DIRECT-ZT:DIRECT-ZT-001:R_ASSIGN",
            seed_commitment_sha256=hashlib.sha256(bytes.fromhex(seed_material)).hexdigest(),
            cluster_roster_sha256=roster.cluster_roster_sha256,
            probability_by_cluster=(("CLUSTER-1", 0.5), ("CLUSTER-2", 0.7)),
            stratum_by_cluster=(("CLUSTER-1", "STRATUM-A"), ("CLUSTER-2", "STRATUM-B")),
        )

    def test_cluster_randomizer_is_deterministic_and_domain_separated(self):
        members = {
            "CLUSTER-1": ("SERVICE-1", "SERVICE-2"),
            "CLUSTER-2": ("SERVICE-3",),
        }
        seed = "ab" * 32
        roster = self.cluster_roster(members)
        config = self.randomization_config(roster, seed)
        first = self.generate_assignments(
            config=config, cluster_roster=roster, seed_material=seed,
        )
        replay = self.generate_assignments(
            config=config, cluster_roster=roster, seed_material=seed,
        )
        self.assertEqual(first, replay)
        self.assertEqual(tuple(row.interference_cluster_id for row in first), ("CLUSTER-1", "CLUSTER-2"))
        self.assertEqual(first[0].member_service_unit_ids, ("SERVICE-1", "SERVICE-2"))
        self.assertEqual(first[0].p_c, 0.5)
        self.assertEqual(first[1].p_c, 0.7)
        self.assertNotEqual(first[0].r_assign_fingerprint, first[1].r_assign_fingerprint)
        self.assertTrue(all(row.z_t in (0, 1) for row in first))

        other_replicate = self.generate_assignments(
            config=self.randomization_config(roster, seed, "REP-2"),
            cluster_roster=roster, seed_material=seed,
        )
        self.assertNotEqual(
            tuple(row.r_assign_fingerprint for row in first),
            tuple(row.r_assign_fingerprint for row in other_replicate),
        )

    def test_randomizer_blocks_declared_established_roster_without_verified_evidence(self):
        roster = self.cluster_roster({
            "CLUSTER-1": ("SERVICE-1", "SERVICE-2"),
            "CLUSTER-2": ("SERVICE-3",),
        })
        config = self.randomization_config(roster)
        _, evidence_kwargs = synthetic_isolation_fixture(roster)
        del evidence_kwargs["isolation_evidence_by_ref"][
            roster.cross_cluster_isolation_verification_ref
        ]
        with self.assertRaises(ContractError):
            _run_assignment_primitive(
                config=config, cluster_roster=roster,
                seed_material="ab" * 32, **evidence_kwargs,
            )

    def test_cluster_roster_requires_isolation_and_singleton_non_rivality_evidence(self):
        roster = self.cluster_roster({"CLUSTER-1": ("SERVICE-1",)})
        with self.assertRaises(ContractError):
            replace(roster, cross_cluster_isolation_status="UNRESOLVED").validate()
        incomplete_singleton = replace(
            roster.clusters[0],
            singleton_non_rivality_evidence_ref=None,
            singleton_non_rivality_evidence_sha256=None,
        )
        with self.assertRaises(ContractError):
            replace(roster, clusters=(incomplete_singleton,)).validate()

    def test_cluster_randomizer_rejects_seed_or_roster_mismatch(self):
        members = {"CLUSTER-1": ("SERVICE-1",), "CLUSTER-2": ("SERVICE-2",)}
        roster = self.cluster_roster(members)
        config = self.randomization_config(roster)
        with self.assertRaises(ContractError):
            self.generate_assignments(
                config=config, cluster_roster=roster, seed_material="cd" * 32,
            )
        with self.assertRaises(ContractError):
            self.cluster_roster({
                "CLUSTER-1": ("SERVICE-1", "SERVICE-2"),
                "CLUSTER-2": ("SERVICE-2",),
            }).validate()
        with self.assertRaises(ContractError):
            self.generate_assignments(
                config=replace(config, cluster_roster_sha256="0" * 64),
                cluster_roster=roster, seed_material="ab" * 32,
            )
        with self.assertRaises(ContractError):
            self.generate_assignments(
                config=DirectZTRandomizationConfig(
                    design_id="DIRECT-ZT-001", design_version="001",
                    replicate_id="REP-1",
                    randomization_namespace="C10S-DIRECT-ZT:DIRECT-ZT-001:R_ASSIGN",
                    seed_commitment_sha256=config.seed_commitment_sha256,
                    cluster_roster_sha256=roster.cluster_roster_sha256,
                    probability_by_cluster=(("CLUSTER-1", 1.0), ("CLUSTER-2", 0.7)),
                    stratum_by_cluster=(("CLUSTER-1", "STRATUM-A"), ("CLUSTER-2", "STRATUM-B")),
                ),
                cluster_roster=roster, seed_material="ab" * 32,
            )

    def deployment_config(self, **overrides):
        values = dict(
            design_id="DIRECT-ZT-001", design_version="001",
            claim_schedule_id="CLAIM-SCHEDULE-1", claim_schedule_version="001",
            scheduled_request_id="REQUEST-1",
            scheduled_opportunity_time=Decimal("1"),
            scheduled_attempt_time=Decimal("1.5"),
            controller_scheduled_time=Decimal("2"),
            attempt_realization_probability=1.0,
            installation_probability=1.0, configuration_probability=1.0,
            activation_probability=1.0, controller_operational_probability=1.0,
            controller_error_probability=0.0,
            randomization_namespace="C10S-DIRECT-ZT:DIRECT-ZT-001:DEPLOYMENT-DGP",
            randomization_salt="UNIT-TEST-SALT",
        )
        values.update(overrides)
        return DirectZTDeploymentGenerationConfig(**values)

    def deployment_potentials(self, config, enabled_by_unit=None):
        members = ("SERVICE-1", "SERVICE-2")
        enabled = enabled_by_unit or {"SERVICE-1": True, "SERVICE-2": False}
        targets = {unit_id: "TARGET-1" for unit_id in members}
        common_r = {unit_id: "b" * 64 for unit_id in members}
        enabled_refs = {unit_id: f"ENABLED-SNAPSHOT#{unit_id}" for unit_id in members}
        enabled_hashes = {unit_id: "d" * 64 for unit_id in members}
        roster = self.cluster_roster({"CLUSTER-1": members})
        cluster_membership_digest = roster.clusters[0].membership_digest
        cluster_roster_sha256 = roster.cluster_roster_sha256
        trajectories = {}
        for unit_id in members:
            for z_t in (0, 1):
                reachable = z_t == 1
                trajectories[(unit_id, z_t, "TARGET-1")] = DirectZTTrajectoryPotential(
                    design_id="DIRECT-ZT-001", design_version="001",
                    interference_cluster_id="CLUSTER-1",
                    cluster_membership_digest=cluster_membership_digest,
                    cluster_roster_sha256=cluster_roster_sha256,
                    unit_id=unit_id, z_t=z_t, target_state="TARGET-1",
                    common_r_fingerprint="b" * 64,
                    reach_state=1 if reachable else 0,
                    selection_state=1 if reachable else 0,
                    selected_route_id="ROUTE-1" if reachable else None,
                    execution_state=1 if reachable else 0,
                    trajectory_status="COMPLETED" if reachable else "NOT_REACHABLE",
                )
        return generate_direct_zt_deployment_cluster_potentials(
            design=self.design(), cluster_roster=roster,
            interference_cluster_id="CLUSTER-1", member_service_unit_ids=members,
            trajectory_target_state_by_unit=targets,
            trajectories_by_unit_z_t_target=trajectories,
            common_r_fingerprint_by_unit=common_r,
            enabled_state_by_unit=enabled,
            enabled_state_source_ref_by_unit=enabled_refs,
            enabled_state_sha256_by_unit=enabled_hashes,
            config=config, seed_commitment_sha256="e" * 64,
        )

    def test_cluster_deployment_dgp_preserves_common_attempt_and_claim_only_contrast(self):
        potentials = self.deployment_potentials(self.deployment_config())
        for unit_id, enabled in (("SERVICE-1", True), ("SERVICE-2", False)):
            control = potentials[("CLUSTER-1", unit_id, 0)]
            treatment = potentials[("CLUSTER-1", unit_id, 1)]
            self.assertTrue(control.attempt_initiated)
            self.assertEqual(control.actual_attempt_id, treatment.actual_attempt_id)
            self.assertEqual(control.actual_attempt_time, treatment.actual_attempt_time)
            self.assertEqual(control.claim_decision_state, "REJECTED_NO_ENTITLEMENT")
            self.assertEqual(treatment.claim_decision_state, "ACCEPTED")
            self.assertEqual(control.installation_state, "NOT_ATTEMPTED")
            self.assertEqual(treatment.installation_state, "SUCCESS")
            self.assertEqual(treatment.controller_state, "OPERATIONAL")
            self.assertEqual(treatment.enabled_state_at_controller_time, enabled)
            self.assertEqual(
                treatment.controller_output, "ADMIT" if enabled else "NO_ADMISSION"
            )

    def test_cluster_deployment_dgp_supports_null_when_common_attempt_does_not_occur(self):
        potentials = self.deployment_potentials(
            self.deployment_config(attempt_realization_probability=0.0)
        )
        for record in potentials.values():
            self.assertFalse(record.attempt_initiated)
            self.assertEqual(record.claim_decision_state, "NOT_ATTEMPTED")
            self.assertEqual(record.installation_state, "NOT_ATTEMPTED")
            self.assertEqual(record.controller_state, "NOT_ACTIVATED")

    def test_cluster_deployment_dgp_does_not_force_install_or_controller_success(self):
        install_failure = self.deployment_potentials(
            self.deployment_config(installation_probability=0.0)
        )
        for unit_id in ("SERVICE-1", "SERVICE-2"):
            treatment = install_failure[("CLUSTER-1", unit_id, 1)]
            self.assertEqual(treatment.installation_state, "FAILED")
            self.assertEqual(treatment.configuration_state, "NOT_ATTEMPTED")
            self.assertEqual(treatment.controller_state, "NOT_ACTIVATED")

        controller_failure = self.deployment_potentials(
            self.deployment_config(controller_operational_probability=0.0)
        )
        for unit_id in ("SERVICE-1", "SERVICE-2"):
            treatment = controller_failure[("CLUSTER-1", unit_id, 1)]
            self.assertEqual(treatment.installation_state, "SUCCESS")
            self.assertEqual(treatment.configuration_state, "SUCCESS")
            self.assertEqual(treatment.activation_state, "SUCCESS")
            self.assertEqual(treatment.controller_state, "FAILED")
            self.assertIsNone(treatment.controller_event_id)

    def test_cluster_deployment_dgp_preserves_adverse_controller_behavior(self):
        potentials = self.deployment_potentials(
            self.deployment_config(controller_error_probability=1.0),
            enabled_by_unit={"SERVICE-1": False, "SERVICE-2": False},
        )
        for unit_id in ("SERVICE-1", "SERVICE-2"):
            treatment = potentials[("CLUSTER-1", unit_id, 1)]
            self.assertEqual(treatment.enabled_state_at_controller_time, False)
            self.assertEqual(treatment.controller_output, "ADMIT")


if __name__ == "__main__":
    unittest.main()
