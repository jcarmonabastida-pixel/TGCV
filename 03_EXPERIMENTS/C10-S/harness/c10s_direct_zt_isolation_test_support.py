"""Synthetic-only DGP graph and signed-evidence fixtures for direct Z_T tests."""
from __future__ import annotations
from dataclasses import replace
from datetime import datetime, timezone
import hashlib
import hmac
import json

from c10s_direct_zt_isolation_evidence import (
    SCHEMA, DGP_GRAPH_SCHEMA, DGPInterferenceNode, DGPInterferenceEdge,
    DGPInterferenceGraphManifest, derive_dgp_interference_partition,
)

AS_OF = datetime(2026, 12, 1, 12, tzinfo=timezone.utc)
TEST_ISSUER_HMAC_KEY = b"TGCV-C10S-TEST-ONLY-KEY-DO-NOT-USE-IN-PRODUCTION-2026"
TRUSTED_FIXTURE_ISSUERS = {
    "TEST-REGISTRY": frozenset({
        "CLUSTER_MEMBERSHIP", "DEPLOYMENT_OPPORTUNITY",
        "SINGLETON_NON_RIVALITY", "CROSS_CLUSTER_ISOLATION",
    })
}


def _artifact(ref, kind, subject, *, claims, members=(), opportunity=None,
              resources=(), resource_manifest=None, cluster_ids=(), q_x_support=None,
              dgp_graph_manifest=None):
    doc = {
        "schema": SCHEMA, "issuer_id": "TEST-REGISTRY",
        "evidence_type": kind, "subject_id": subject,
        "issued_at": "2026-12-01T00:00:00Z",
        "valid_until": "2027-12-01T00:00:00Z",
        "claims": list(claims), "service_unit_ids": list(members),
        "opportunity_id": opportunity, "resource_ids": list(resources),
        "resource_manifest_sha256": resource_manifest,
        "interference_cluster_ids": list(cluster_ids),
        "q_x_support_sha256": q_x_support,
        "dgp_graph_manifest_sha256": dgp_graph_manifest,
    }
    payload = json.dumps(doc, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode("utf-8")
    doc["signature_hmac_sha256"] = hmac.new(TEST_ISSUER_HMAC_KEY, payload, hashlib.sha256).hexdigest()
    raw = json.dumps(doc, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode("utf-8")
    return ref, raw, hashlib.sha256(raw).hexdigest()


def graph_fixture_for_roster(roster, *, coverage="COMPLETE", unknown_transmission=False,
                              opportunity_created_at="2026-12-01T08:00:00Z",
                              shared_resource_between=None):
    """Build a deterministic test-only U_G interference projection from a test cluster plan."""
    nodes = [
        DGPInterferenceNode(f"UNIT:{unit_id}", "LOGICAL_SERVICE_UNIT", service_unit_id=unit_id)
        for unit_id in roster.service_unit_ids
    ]
    edges = []
    for cluster in roster.clusters:
        cid = cluster.interference_cluster_id
        resource_specs = (
            (f"QUEUE:{cid}", "QUEUE", None),
            (f"OPERATOR:{cid}", "OPERATOR", None),
            (f"SLOT:{cluster.opportunity_id}", "DEPLOYMENT_OPPORTUNITY", cluster.opportunity_id),
        )
        for node_id, node_type, opportunity_id in resource_specs:
            nodes.append(DGPInterferenceNode(
                node_id=node_id, node_type=node_type, resource_class=node_type,
                interference_relevant=True, rivality=True,
                opportunity_id=opportunity_id,
                created_at=opportunity_created_at if node_type == "DEPLOYMENT_OPPORTUNITY" else None,
            ))
            relation = "USES_OPPORTUNITY" if node_type == "DEPLOYMENT_OPPORTUNITY" else "USES_RESOURCE"
            for member in cluster.member_service_unit_ids:
                edges.append(DGPInterferenceEdge(
                    edge_id=f"{relation}:{member}:{node_id}",
                    source_node_id=f"UNIT:{member}", target_node_id=node_id,
                    relation_type=relation, resource_allocation=True,
                    active_from="2026-12-01T10:00:00Z", active_until="2026-12-01T18:00:00Z",
                ))
    if shared_resource_between:
        left, right, resource_id, *flags = shared_resource_between
        interference_relevant, rivality = flags if flags else (True, True)
        nodes.append(DGPInterferenceNode(
            resource_id, "RESOURCE", resource_class="SHARED-RESOURCE",
            interference_relevant=interference_relevant, rivality=rivality,
        ))
        for member in tuple(roster.clusters[left].member_service_unit_ids) + tuple(roster.clusters[right].member_service_unit_ids):
            edges.append(DGPInterferenceEdge(
                f"SHARED:{member}:{resource_id}", f"UNIT:{member}", resource_id,
                "USES_RESOURCE", resource_allocation=True,
                active_from="2026-12-01T10:00:00Z", active_until="2026-12-01T18:00:00Z",
            ))
    if unknown_transmission:
        nodes.extend((
            DGPInterferenceNode("CHANNEL:UNKNOWN", "CHANNEL", resource_class="CHANNEL"),
            DGPInterferenceNode("STATE:UNKNOWN", "MUTABLE_STATE", resource_class="MUTABLE_STATE"),
        ))
        edges.append(DGPInterferenceEdge(
            "UNKNOWN-TRANSMISSION", "CHANNEL:UNKNOWN", "STATE:UNKNOWN",
            "TRANSMITS_STATE", interference_potential=None,
            active_from="2026-12-01T10:00:00Z", active_until="2026-12-01T18:00:00Z",
        ))
    return DGPInterferenceGraphManifest(
        schema=DGP_GRAPH_SCHEMA, world_id=roster.world_id, world_version=roster.world_version,
        dgp_id=roster.dgp_id, dgp_version=roster.dgp_version,
        service_unit_ids=roster.service_unit_ids, q_x_support_sha256=roster.q_x_support_sha256,
        declared_at="2026-12-01T08:00:00Z", baseline_snapshot_id="PRE-Z-BASELINE",
        baseline_snapshot_at="2026-12-01T09:00:00Z",
        randomization_at="2026-12-01T10:00:00Z",
        interference_window_start="2026-12-01T10:00:00Z",
        interference_window_end="2026-12-01T18:00:00Z",
        node_coverage=coverage, edge_coverage=coverage, resource_coverage=coverage,
        transmission_coverage=coverage, temporal_coverage=coverage,
        route_coverage=coverage, nodes=tuple(nodes), edges=tuple(edges), routes=(),
    )


def synthetic_isolation_fixture(roster):
    """Return a graph-bound roster plus fixture-only verifier arguments."""
    graph = graph_fixture_for_roster(roster)
    partition = derive_dgp_interference_partition(graph)
    if partition.status != "DGP_GRAPH_PARTITION_DERIVED":
        raise AssertionError(f"fixture graph did not derive: {partition.reason_codes}")
    derived_by_members = {row.member_service_unit_ids: row for row in partition.clusters}
    clusters = []
    evidence = {}
    for cluster in roster.clusters:
        derived = derived_by_members[cluster.member_service_unit_ids]
        membership_resources = tuple(
            item for item in derived.resource_ids if not item.startswith("SLOT:")
        )
        opportunity_resources = tuple(
            item for item in derived.resource_ids if item.startswith("SLOT:")
        )
        mref, mraw, msha = _artifact(
            cluster.membership_evidence_ref, "CLUSTER_MEMBERSHIP",
            cluster.interference_cluster_id, claims=("MEMBERSHIP_COMPLETE",),
            members=cluster.member_service_unit_ids, resources=membership_resources,
            resource_manifest=derived.resource_manifest_sha256,
        )
        oref, oraw, osha = _artifact(
            cluster.opportunity_evidence_ref, "DEPLOYMENT_OPPORTUNITY",
            cluster.interference_cluster_id,
            claims=("PREEXISTING_OPPORTUNITY", "OWNER_EXCLUSIVE_TO_CLUSTER"),
            members=cluster.member_service_unit_ids, opportunity=cluster.opportunity_id,
            resources=opportunity_resources,
            resource_manifest=derived.resource_manifest_sha256,
        )
        evidence[mref], evidence[oref] = mraw, oraw
        sref, ssha = cluster.singleton_non_rivality_evidence_ref, cluster.singleton_non_rivality_evidence_sha256
        if len(cluster.member_service_unit_ids) == 1:
            if not sref:
                sref = f"TEST-SINGLETON-NON-RIVALITY#{cluster.interference_cluster_id}"
            sref, sraw, ssha = _artifact(
                sref, "SINGLETON_NON_RIVALITY", cluster.interference_cluster_id,
                claims=("NON_RIVAL", "NO_SPILLOVER"), members=cluster.member_service_unit_ids,
            )
            evidence[sref] = sraw
        clusters.append(replace(
            cluster, resource_manifest_sha256=derived.resource_manifest_sha256,
            membership_evidence_sha256=msha, opportunity_evidence_sha256=osha,
            singleton_non_rivality_evidence_ref=sref,
            singleton_non_rivality_evidence_sha256=ssha,
        ))
    bound_roster = replace(
        roster, clusters=tuple(clusters),
        resource_allocation_manifest_sha256=partition.resource_allocation_manifest_sha256,
        dgp_graph_manifest_sha256=partition.graph_sha256,
    )
    iref, iraw, isha = _artifact(
        bound_roster.cross_cluster_isolation_verification_ref,
        "CROSS_CLUSTER_ISOLATION", bound_roster.design_id,
        claims=("NO_CROSS_CLUSTER_INTERFERENCE", "RESOURCE_ALLOCATION_INVARIANT"),
        members=bound_roster.service_unit_ids,
        resource_manifest=bound_roster.resource_allocation_manifest_sha256,
        cluster_ids=tuple(row.interference_cluster_id for row in bound_roster.clusters),
        q_x_support=bound_roster.q_x_support_sha256,
        dgp_graph_manifest=bound_roster.dgp_graph_manifest_sha256,
    )
    evidence[iref] = iraw
    bound_roster = replace(
        bound_roster, cross_cluster_isolation_verification_sha256=isha,
    )
    kwargs = {
        "isolation_evidence_by_ref": evidence,
        "trusted_isolation_issuers": TRUSTED_FIXTURE_ISSUERS,
        "issuer_hmac_keys": {"TEST-REGISTRY": TEST_ISSUER_HMAC_KEY},
        "isolation_verification_time": AS_OF,
        "dgp_graph_manifest": graph,
    }
    return bound_roster, kwargs
