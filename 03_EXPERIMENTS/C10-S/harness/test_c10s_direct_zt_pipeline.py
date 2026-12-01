"""Unit tests for direct-Z_T identity, K1-K7 and structural projection."""
from __future__ import annotations

import unittest

from c10s_synthetic_components import (
    ContractError, StructuralSnapshot, StructuralTransformation,
    StructuralAtom, TransformationalStateSnapshot, EvidenceStateSnapshot,
)
from c10s_direct_zt_pipeline import (
    PTAU_BASELINE_CONDITION_IDS,
    DirectZTArmEntitlementEvidence,
    DirectZTClusterAssignment,
    DirectZTConditionEvidence,
    DirectZTDesignContract,
    DirectZTPotentialKey,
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
        return evaluate_direct_zt_accessibility_pair(
            self.design(), interference_cluster_id="CLUSTER-1",
            invariant_k1_k6_evidence=self.k1_k6(),
            k7_evidence_z_t0=self.k7(0, "ABSENT_CONFIRMED"),
            k7_evidence_z_t1=self.k7(1, "PRESENT_VALID"),
        )

    def test_primary_pair_changes_only_k7_and_derives_tacc(self):
        result = self.pair()
        self.assertEqual(result.z_t0.t_acc, ())
        self.assertEqual(result.z_t1.t_acc, ("TAU-FOCAL",))
        self.assertEqual(result.delta_t_acc, (("TAU-FOCAL",), ()))

    def test_primary_support_rejects_non_true_invariant_k1_k6(self):
        with self.assertRaises(ContractError):
            evaluate_direct_zt_accessibility_pair(
                self.design(), interference_cluster_id="CLUSTER-1",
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
                self.design(), interference_cluster_id="CLUSTER-1",
                potential_arm=1, evidence_by_transformation=self.k1_k6(),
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
        key = DirectZTPotentialKey(
            "DIRECT-ZT-001", "001", "CLUSTER-1", "SERVICE-1", 1,
            "TARGET-1", "b" * 64,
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
        key = DirectZTPotentialKey(
            "DIRECT-ZT-001", "001", "CLUSTER-1", "SERVICE-1", 1,
            "TARGET-1", "b" * 64,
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
        )
        assignment.validate()
        with self.assertRaises(ContractError):
            DirectZTClusterAssignment(
                "DIRECT-ZT-001", "001", "REP-1", "CLUSTER-1",
                ("SERVICE-1", "SERVICE-2"), 1, 1.0, "STRATUM-1", "d" * 64,
            ).validate()


if __name__ == "__main__":
    unittest.main()
