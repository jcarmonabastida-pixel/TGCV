"""Adversarial technical fixtures for DGP-derived direct Z_T interference partitions."""
from dataclasses import replace
from datetime import datetime, timezone
import hashlib, json, unittest

from c10s_synthetic_components import ContractError, digest
from c10s_direct_zt_pipeline import (
    DirectZTInterferenceCluster, DirectZTClusterRosterManifest,
    DirectZTRandomizationConfig, generate_direct_zt_cluster_assignments,
)
from c10s_direct_zt_isolation_evidence import (
    verify_direct_zt_roster_isolation, derive_dgp_interference_partition,
    DGPInterferenceEdge, DGPInterferenceRoute,
)
from c10s_direct_zt_isolation_test_support import (
    synthetic_isolation_fixture, graph_fixture_for_roster,
    TEST_ISSUER_HMAC_KEY, TRUSTED_FIXTURE_ISSUERS,
)

NOW = datetime(2026, 12, 1, 12, tzinfo=timezone.utc)


def resign(raw):
    doc = json.loads(raw)
    doc.pop("signature_hmac_sha256", None)
    from c10s_direct_zt_isolation_test_support import _artifact
    # Reuse the fixture-only issuer/signing contract with the exact mutated payload.
    import hmac
    payload = json.dumps(doc, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode()
    doc["signature_hmac_sha256"] = hmac.new(TEST_ISSUER_HMAC_KEY, payload, hashlib.sha256).hexdigest()
    return json.dumps(doc, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode()


class DirectZTIsolationEvidenceTests(unittest.TestCase):
    def fixture(self):
        clusters = (
            DirectZTInterferenceCluster(
                "C1", ("U1", "U2"), "OPP:C1", "C1", "2" * 64,
                "MEMBERSHIP:C1", "3" * 64, "OPPORTUNITY:C1", "4" * 64,
            ),
            DirectZTInterferenceCluster(
                "C2", ("U3",), "OPP:C2", "C2", "5" * 64,
                "MEMBERSHIP:C2", "6" * 64, "OPPORTUNITY:C2", "7" * 64,
                "SINGLETON:C2", "8" * 64,
            ),
        )
        base = DirectZTClusterRosterManifest(
            design_id="DESIGN-1", design_version="001",
            world_id="WORLD-1", world_version="001",
            dgp_id="DGP-TEST-ONLY", dgp_version="001",
            service_unit_ids=("U1", "U2", "U3"), clusters=clusters,
            q_x_support_sha256="a" * 64,
            resource_allocation_manifest_sha256="b" * 64,
            dgp_graph_manifest_sha256="c" * 64,
            cross_cluster_isolation_status="ESTABLISHED",
            cross_cluster_isolation_verification_ref="CROSS-ISOLATION",
            cross_cluster_isolation_verification_sha256="d" * 64,
        )
        roster, kwargs = synthetic_isolation_fixture(base)
        return roster, kwargs["isolation_evidence_by_ref"], kwargs["dgp_graph_manifest"]

    def verify(self, roster, evidence, graph, key=TEST_ISSUER_HMAC_KEY):
        return verify_direct_zt_roster_isolation(
            roster, evidence_by_ref=evidence, trusted_issuers=TRUSTED_FIXTURE_ISSUERS,
            issuer_hmac_keys={"TEST-REGISTRY": key}, as_of=NOW,
            dgp_graph_manifest=graph,
        )

    def test_valid_fixture_verifies_dgp_partition_and_all_references(self):
        roster, evidence, graph = self.fixture()
        report = self.verify(roster, evidence, graph)
        self.assertEqual(report.status, "DGP_GRAPH_PARTITION_AND_SIGNED_DECLARATIONS_MATCHED")
        self.assertIn("GENERATOR_HARNESS_FIDELITY_NOT_ESTABLISHED", report.verification_scope)
        self.assertEqual(report.cluster_count, 2)
        self.assertEqual(len(report.checked_refs), 6)

    def test_missing_evidence_fails_even_if_manifest_declares_established(self):
        roster, evidence, graph = self.fixture()
        del evidence["CROSS-ISOLATION"]
        with self.assertRaises(ContractError):
            self.verify(roster, evidence, graph)

    def test_digest_mismatch_fails(self):
        roster, evidence, graph = self.fixture()
        evidence["MEMBERSHIP:C1"] += b"tampered"
        with self.assertRaises(ContractError):
            self.verify(roster, evidence, graph)

    def test_authentication_failure_fails(self):
        roster, evidence, graph = self.fixture()
        with self.assertRaises(ContractError):
            self.verify(roster, evidence, graph, b"WRONG-KEY-THAT-IS-LONG-ENOUGH-TO-BE-TEST-ONLY")

    def test_signature_is_required_even_when_digest_matches(self):
        roster, evidence, graph = self.fixture()
        doc = json.loads(evidence["MEMBERSHIP:C1"])
        doc.pop("signature_hmac_sha256")
        raw = json.dumps(doc, sort_keys=True, separators=(",", ":")).encode()
        evidence["MEMBERSHIP:C1"] = raw
        cluster = replace(roster.clusters[0], membership_evidence_sha256=hashlib.sha256(raw).hexdigest())
        roster = replace(roster, clusters=(cluster, roster.clusters[1]))
        with self.assertRaises(ContractError):
            self.verify(roster, evidence, graph)

    def test_noncanonical_json_fails_even_with_recomputed_digest(self):
        roster, evidence, graph = self.fixture()
        raw = evidence["MEMBERSHIP:C1"] + b" "
        evidence["MEMBERSHIP:C1"] = raw
        cluster = replace(roster.clusters[0], membership_evidence_sha256=hashlib.sha256(raw).hexdigest())
        roster = replace(roster, clusters=(cluster, roster.clusters[1]))
        with self.assertRaises(ContractError):
            self.verify(roster, evidence, graph)

    def test_expired_evidence_fails(self):
        roster, evidence, graph = self.fixture()
        doc = json.loads(evidence["MEMBERSHIP:C1"])
        doc["valid_until"] = "2026-11-30T00:00:00Z"
        raw = resign(json.dumps(doc, sort_keys=True, separators=(",", ":")).encode())
        evidence["MEMBERSHIP:C1"] = raw
        cluster = replace(roster.clusters[0], membership_evidence_sha256=hashlib.sha256(raw).hexdigest())
        roster = replace(roster, clusters=(cluster, roster.clusters[1]))
        with self.assertRaises(ContractError):
            self.verify(roster, evidence, graph)

    def test_cross_cluster_shared_resource_declaration_fails(self):
        roster, evidence, graph = self.fixture()
        doc = json.loads(evidence["MEMBERSHIP:C2"])
        doc["resource_ids"].append("QUEUE:C1")
        raw = resign(json.dumps(doc, sort_keys=True, separators=(",", ":")).encode())
        evidence["MEMBERSHIP:C2"] = raw
        cluster = replace(roster.clusters[1], membership_evidence_sha256=hashlib.sha256(raw).hexdigest())
        roster = replace(roster, clusters=(roster.clusters[0], cluster))
        with self.assertRaises(ContractError):
            self.verify(roster, evidence, graph)

    def test_membership_must_match_exact_roster(self):
        roster, evidence, graph = self.fixture()
        doc = json.loads(evidence["MEMBERSHIP:C1"])
        doc["service_unit_ids"] = ["U1"]
        raw = resign(json.dumps(doc, sort_keys=True, separators=(",", ":")).encode())
        evidence["MEMBERSHIP:C1"] = raw
        cluster = replace(roster.clusters[0], membership_evidence_sha256=hashlib.sha256(raw).hexdigest())
        roster = replace(roster, clusters=(cluster, roster.clusters[1]))
        with self.assertRaises(ContractError):
            self.verify(roster, evidence, graph)

    def test_cross_cluster_evidence_must_bind_exact_qx_and_graph_digests(self):
        roster, evidence, graph = self.fixture()
        doc = json.loads(evidence["CROSS-ISOLATION"])
        doc["dgp_graph_manifest_sha256"] = "0" * 64
        raw = resign(json.dumps(doc, sort_keys=True, separators=(",", ":")).encode())
        evidence["CROSS-ISOLATION"] = raw
        roster = replace(roster, cross_cluster_isolation_verification_sha256=hashlib.sha256(raw).hexdigest())
        with self.assertRaises(ContractError):
            self.verify(roster, evidence, graph)

    def test_opportunity_requires_preexistence_and_exclusive_owner_claims(self):
        roster, evidence, graph = self.fixture()
        doc = json.loads(evidence["OPPORTUNITY:C1"])
        doc["claims"] = ["OWNER_EXCLUSIVE_TO_CLUSTER"]
        raw = resign(json.dumps(doc, sort_keys=True, separators=(",", ":")).encode())
        evidence["OPPORTUNITY:C1"] = raw
        cluster = replace(roster.clusters[0], opportunity_evidence_sha256=hashlib.sha256(raw).hexdigest())
        roster = replace(roster, clusters=(cluster, roster.clusters[1]))
        with self.assertRaises(ContractError):
            self.verify(roster, evidence, graph)

    def test_incomplete_graph_coverage_returns_unresolved_and_blocks(self):
        roster, evidence, graph = self.fixture()
        partial = replace(graph, resource_coverage="PARTIAL")
        route_partial = replace(graph, route_coverage="PARTIAL")
        self.assertEqual(derive_dgp_interference_partition(partial).status, "UNRESOLVED")
        self.assertEqual(derive_dgp_interference_partition(route_partial).status, "UNRESOLVED")
        with self.assertRaises(ContractError):
            self.verify(roster, evidence, partial)
        with self.assertRaises(ContractError):
            self.verify(roster, evidence, route_partial)

    def test_unknown_transmission_edge_returns_unresolved_and_blocks(self):
        roster, evidence, graph = self.fixture()
        unknown = graph_fixture_for_roster(roster, unknown_transmission=True)
        self.assertEqual(derive_dgp_interference_partition(unknown).status, "UNRESOLVED")
        with self.assertRaises(ContractError):
            self.verify(roster, evidence, unknown)

    def test_shared_mutable_resource_merges_declared_clusters(self):
        roster, evidence, graph = self.fixture()
        shared = graph_fixture_for_roster(roster, shared_resource_between=(0, 1, "SHARED:QUEUE"))
        partition = derive_dgp_interference_partition(shared)
        self.assertEqual(partition.status, "UNRESOLVED")
        self.assertIn("CLUSTER_MUST_BIND_EXACTLY_ONE_PREEXISTING_OPPORTUNITY", partition.reason_codes)
        with self.assertRaises(ContractError):
            self.verify(roster, evidence, shared)


    def test_shared_immutable_non_rival_resource_does_not_merge_clusters(self):
        roster, evidence, graph = self.fixture()
        shared = graph_fixture_for_roster(
            roster, shared_resource_between=(0, 1, "SHARED:IMMUTABLE", False, False),
        )
        partition = derive_dgp_interference_partition(shared)
        self.assertEqual(partition.status, "DGP_GRAPH_PARTITION_DERIVED")
        self.assertEqual(len(partition.clusters), 2)
        for cluster in partition.clusters:
            self.assertIn("SHARED:IMMUTABLE", cluster.resource_ids)
            self.assertNotIn("SHARED:IMMUTABLE", cluster.interference_resource_ids)

    def test_partition_manifests_match_reference_full_scan_for_shared_immutable_resource(self):
        roster, evidence, _ = self.fixture()
        graph = graph_fixture_for_roster(
            roster, shared_resource_between=(0, 1, "SHARED:IMMUTABLE", False, False),
        )
        partition = derive_dgp_interference_partition(graph)
        self.assertEqual(partition.status, "DGP_GRAPH_PARTITION_DERIVED")
        self.assertEqual(len(partition.clusters), 2)

        # Reference the former full-scan assembly so resource membership,
        # non-rival cross-component sharing and canonical cluster digests
        # remain byte-for-byte equivalent after indexing.
        nodes = {row.node_id: row for row in graph.nodes}
        allocation_edges = [row for row in graph.edges if row.resource_allocation]
        resource_members = {}
        for edge in allocation_edges:
            source, target = nodes[edge.source_node_id], nodes[edge.target_node_id]
            unit_node = source if source.node_type == "LOGICAL_SERVICE_UNIT" else target
            resource_node = target if unit_node is source else source
            resource_members.setdefault(resource_node.node_id, set()).add(unit_node.service_unit_id)

        for cluster in partition.clusters:
            member_set = set(cluster.member_service_unit_ids)
            resources = []
            interference_resources = []
            for resource_node_id, associated in resource_members.items():
                if member_set & associated:
                    node = nodes[resource_node_id]
                    resources.append(resource_node_id)
                    if node.interference_relevant or node.rivality:
                        interference_resources.append(resource_node_id)
            cluster_edges = [
                edge for edge in allocation_edges
                if (
                    nodes[edge.source_node_id].service_unit_id in member_set
                    if nodes[edge.source_node_id].node_type == "LOGICAL_SERVICE_UNIT"
                    else nodes[edge.target_node_id].service_unit_id in member_set
                )
            ]
            cluster_nodes = tuple(sorted((nodes[item] for item in resources), key=lambda x: x.node_id))
            cluster_edge_payload = tuple(sorted(cluster_edges, key=lambda x: x.edge_id))
            self.assertEqual(cluster.resource_ids, tuple(sorted(resources)))
            self.assertEqual(cluster.interference_resource_ids, tuple(sorted(interference_resources)))
            self.assertEqual(cluster.resource_manifest_sha256, digest((cluster_nodes, cluster_edge_payload)))
            self.assertIn("SHARED:IMMUTABLE", cluster.resource_ids)
            self.assertNotIn("SHARED:IMMUTABLE", cluster.interference_resource_ids)

    def test_shared_resource_with_unknown_mutability_is_unresolved(self):
        roster, evidence, graph = self.fixture()
        shared = graph_fixture_for_roster(
            roster, shared_resource_between=(0, 1, "SHARED:UNKNOWN", None, False),
        )
        self.assertEqual(derive_dgp_interference_partition(shared).status, "UNRESOLVED")

    def test_graph_must_match_exact_dgp_identity_and_version(self):
        roster, evidence, graph = self.fixture()
        wrong = replace(graph, dgp_id="DGP-OTHER")
        with self.assertRaises(ContractError):
            self.verify(roster, evidence, wrong)


    def test_assignment_entrypoint_fails_before_first_draw_when_graph_is_unresolved(self):
        roster, evidence, graph = self.fixture()
        seed = "ab" * 32
        config = DirectZTRandomizationConfig(
            design_id=roster.design_id, design_version=roster.design_version,
            replicate_id="REP-UNRESOLVED-GRAPH",
            randomization_namespace="C10S-DIRECT-ZT:TEST:R_ASSIGN",
            seed_commitment_sha256=hashlib.sha256(bytes.fromhex(seed)).hexdigest(),
            cluster_roster_sha256=roster.cluster_roster_sha256,
            probability_by_cluster=tuple(
                (row.interference_cluster_id, 0.5) for row in roster.clusters
            ),
            stratum_by_cluster=tuple(
                (row.interference_cluster_id, "STRATUM-TEST") for row in roster.clusters
            ),
        )
        partial = replace(graph, transmission_coverage="PARTIAL")
        with self.assertRaises(ContractError):
            generate_direct_zt_cluster_assignments(
                config=config, cluster_roster=roster, seed_material=seed,
                isolation_evidence_by_ref=evidence,
                trusted_isolation_issuers=TRUSTED_FIXTURE_ISSUERS,
                issuer_hmac_keys={"TEST-REGISTRY": TEST_ISSUER_HMAC_KEY},
                isolation_verification_time=NOW, dgp_graph_manifest=partial,
            )


    def test_unknown_ug_route_returns_unresolved(self):
        roster, evidence, graph = self.fixture()
        edge = DGPInterferenceEdge(
            edge_id="ROUTE-EDGE-U1-U3",
            source_node_id="UNIT:U1", target_node_id="UNIT:U3",
            relation_type="POTENTIAL-TRANSMISSION",
            resource_allocation=False, interference_potential=False,
            active_from="2026-12-01T10:00:00Z",
            active_until="2026-12-01T18:00:00Z",
        )
        route = DGPInterferenceRoute(
            route_id="ROUTE-UNKNOWN",
            node_path=("UNIT:U1", "UNIT:U3"),
            edge_ids=(edge.edge_id,), interference_potential=None,
            active_from="2026-12-01T10:00:00Z",
            active_until="2026-12-01T18:00:00Z",
        )
        with_route = replace(graph, edges=graph.edges + (edge,), routes=(route,))
        self.assertEqual(derive_dgp_interference_partition(with_route).status, "UNRESOLVED")
        with self.assertRaises(ContractError):
            self.verify(roster, evidence, with_route)

    def test_opportunity_created_after_baseline_is_rejected(self):
        roster, evidence, graph = self.fixture()
        late = graph_fixture_for_roster(roster, opportunity_created_at="2026-12-01T09:30:00Z")
        with self.assertRaises(ContractError):
            derive_dgp_interference_partition(late)


if __name__ == "__main__":
    unittest.main()
