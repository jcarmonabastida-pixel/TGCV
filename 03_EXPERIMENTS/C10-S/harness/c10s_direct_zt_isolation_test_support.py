"""Synthetic-only evidence fixtures for direct Z_T isolation contract tests."""
from __future__ import annotations
from datetime import datetime, timezone
import hashlib
import json

from c10s_direct_zt_isolation_evidence import SCHEMA

AS_OF = datetime(2026, 12, 1, 12, tzinfo=timezone.utc)
TRUSTED_FIXTURE_ISSUERS = {
    "TEST-REGISTRY": frozenset({
        "CLUSTER_MEMBERSHIP", "DEPLOYMENT_OPPORTUNITY",
        "SINGLETON_NON_RIVALITY", "CROSS_CLUSTER_ISOLATION",
    })
}

def _artifact(ref, kind, subject, *, claims, members=(), opportunity=None,
              resources=(), resource_manifest=None, cluster_ids=()):
    doc = {
        "schema": SCHEMA, "issuer_id": "TEST-REGISTRY",
        "evidence_type": kind, "subject_id": subject,
        "issued_at": "2026-12-01T00:00:00Z",
        "valid_until": "2027-12-01T00:00:00Z",
        "claims": list(claims), "service_unit_ids": list(members),
        "opportunity_id": opportunity, "resource_ids": list(resources),
        "resource_manifest_sha256": resource_manifest,
        "interference_cluster_ids": list(cluster_ids),
    }
    raw = json.dumps(doc, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return ref, raw, hashlib.sha256(raw).hexdigest()

def synthetic_isolation_verification_kwargs(roster):
    """Build deterministic test-only evidence; never suitable for real rosters."""
    evidence = {}
    for cluster in roster.clusters:
        cid, members = cluster.interference_cluster_id, cluster.member_service_unit_ids
        ref, raw, sha = _artifact(
            cluster.membership_evidence_ref, "CLUSTER_MEMBERSHIP", cid,
            claims=("MEMBERSHIP_COMPLETE",), members=members,
            resources=(f"QUEUE:{cid}", f"OPERATOR:{cid}"),
            resource_manifest=cluster.resource_manifest_sha256,
        )
        if sha != cluster.membership_evidence_sha256:
            raise AssertionError("test roster membership digest must be generated from fixture evidence")
        evidence[ref] = raw
        ref, raw, sha = _artifact(
            cluster.opportunity_evidence_ref, "DEPLOYMENT_OPPORTUNITY", cid,
            claims=("PREEXISTING_OPPORTUNITY", "OWNER_EXCLUSIVE_TO_CLUSTER"),
            members=members, opportunity=cluster.opportunity_id,
            resources=(f"SLOT:{cluster.opportunity_id}",),
        )
        if sha != cluster.opportunity_evidence_sha256:
            raise AssertionError("test roster opportunity digest must be generated from fixture evidence")
        evidence[ref] = raw
        if len(members) == 1:
            ref, raw, sha = _artifact(
                cluster.singleton_non_rivality_evidence_ref, "SINGLETON_NON_RIVALITY", cid,
                claims=("NON_RIVAL", "NO_SPILLOVER"), members=members,
            )
            if sha != cluster.singleton_non_rivality_evidence_sha256:
                raise AssertionError("test roster singleton digest must be generated from fixture evidence")
            evidence[ref] = raw
    ref, raw, sha = _artifact(
        roster.cross_cluster_isolation_verification_ref, "CROSS_CLUSTER_ISOLATION",
        roster.design_id,
        claims=("NO_CROSS_CLUSTER_INTERFERENCE", "RESOURCE_ALLOCATION_INVARIANT"),
        members=roster.service_unit_ids,
        resource_manifest=roster.resource_allocation_manifest_sha256,
        cluster_ids=tuple(row.interference_cluster_id for row in roster.clusters),
    )
    if sha != roster.cross_cluster_isolation_verification_sha256:
        raise AssertionError("test roster cross-cluster digest must be generated from fixture evidence")
    evidence[ref] = raw

    return {
        "isolation_evidence_by_ref": evidence,
        "trusted_isolation_issuers": TRUSTED_FIXTURE_ISSUERS,
        "authenticate_isolation_evidence": lambda _ref, _raw, doc: doc.get("issuer_id") == "TEST-REGISTRY",
        "isolation_verification_time": AS_OF,
    }
