"""Synthetic-only evidence fixtures for direct Z_T isolation contract tests."""
from __future__ import annotations
from dataclasses import replace
from datetime import datetime, timezone
import hashlib
import hmac
import json

from c10s_direct_zt_isolation_evidence import SCHEMA

AS_OF = datetime(2026, 12, 1, 12, tzinfo=timezone.utc)
TEST_ISSUER_HMAC_KEY = b"TGCV-C10S-TEST-ONLY-KEY-DO-NOT-USE-IN-PRODUCTION-2026"
TRUSTED_FIXTURE_ISSUERS = {
    "TEST-REGISTRY": frozenset({
        "CLUSTER_MEMBERSHIP", "DEPLOYMENT_OPPORTUNITY",
        "SINGLETON_NON_RIVALITY", "CROSS_CLUSTER_ISOLATION",
    })
}

def _artifact(ref, kind, subject, *, claims, members=(), opportunity=None,
              resources=(), resource_manifest=None, cluster_ids=(), q_x_support=None):
    doc = {
        "schema": SCHEMA, "issuer_id": "TEST-REGISTRY",
        "evidence_type": kind, "subject_id": subject,
        "issued_at": "2026-12-01T00:00:00Z",
        "valid_until": "2027-12-01T00:00:00Z",
        "claims": list(claims), "service_unit_ids": list(members),
        "opportunity_id": opportunity, "resource_ids": list(resources),
        "resource_manifest_sha256": resource_manifest,
        "interference_cluster_ids": list(cluster_ids), "q_x_support_sha256": q_x_support,
    }
    payload = json.dumps(doc, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode("utf-8")
    doc["signature_hmac_sha256"] = hmac.new(TEST_ISSUER_HMAC_KEY, payload, hashlib.sha256).hexdigest()
    raw = json.dumps(doc, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode("utf-8")
    return ref, raw, hashlib.sha256(raw).hexdigest()

def synthetic_isolation_fixture(roster):
    """Return a hash-consistent roster plus fixture-only verifier arguments."""
    evidence, clusters = {}, []
    for cluster in roster.clusters:
        cid, members = cluster.interference_cluster_id, cluster.member_service_unit_ids
        mref, mraw, msha = _artifact(
            cluster.membership_evidence_ref, "CLUSTER_MEMBERSHIP", cid,
            claims=("MEMBERSHIP_COMPLETE",), members=members,
            resources=(f"QUEUE:{cid}", f"OPERATOR:{cid}"),
            resource_manifest=cluster.resource_manifest_sha256,
        )
        oref, oraw, osha = _artifact(
            cluster.opportunity_evidence_ref, "DEPLOYMENT_OPPORTUNITY", cid,
            claims=("PREEXISTING_OPPORTUNITY", "OWNER_EXCLUSIVE_TO_CLUSTER"),
            members=members, opportunity=cluster.opportunity_id,
            resources=(f"SLOT:{cluster.opportunity_id}",),
        )
        evidence[mref], evidence[oref] = mraw, oraw
        sref, ssha = cluster.singleton_non_rivality_evidence_ref, cluster.singleton_non_rivality_evidence_sha256
        if len(members) == 1:
            if not sref:
                sref = f"TEST-SINGLETON-NON-RIVALITY#{cid}"
            sref, sraw, ssha = _artifact(
                sref, "SINGLETON_NON_RIVALITY", cid,
                claims=("NON_RIVAL", "NO_SPILLOVER"), members=members,
            )
            evidence[sref] = sraw
        clusters.append(replace(
            cluster, membership_evidence_sha256=msha,
            opportunity_evidence_sha256=osha,
            singleton_non_rivality_evidence_ref=sref,
            singleton_non_rivality_evidence_sha256=ssha,
        ))
    bound_roster = replace(roster, clusters=tuple(clusters))
    iref, iraw, isha = _artifact(
        bound_roster.cross_cluster_isolation_verification_ref,
        "CROSS_CLUSTER_ISOLATION", bound_roster.design_id,
        claims=("NO_CROSS_CLUSTER_INTERFERENCE", "RESOURCE_ALLOCATION_INVARIANT"),
        members=bound_roster.service_unit_ids,
        resource_manifest=bound_roster.resource_allocation_manifest_sha256,
        cluster_ids=tuple(row.interference_cluster_id for row in bound_roster.clusters),
        q_x_support=bound_roster.q_x_support_sha256,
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
    }
    return bound_roster, kwargs
