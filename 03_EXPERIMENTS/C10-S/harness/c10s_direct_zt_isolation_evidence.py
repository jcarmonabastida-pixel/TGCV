"""Evidence-backed validation for direct-Z_T interference-cluster rosters.

Technical verifier only: it never creates rosters, assignments, seed material,
calibration data or scientific outcomes.
"""
from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime, timezone
import hashlib, hmac, json
from typing import Mapping
from c10s_synthetic_components import ContractError

SCHEMA = "TGCV-C10S-ISOLATION-EVIDENCE-v1"

@dataclass(frozen=True)
class IsolationVerificationReport:
    status: str
    checked_refs: tuple[str, ...]
    cluster_count: int
    reason_codes: tuple[str, ...]
    verification_scope: str = "TECHNICAL_FIXTURE_OR_SUPPLIED_EVIDENCE_ONLY"

@dataclass(frozen=True)
class _Evidence:
    ref: str
    evidence_type: str
    subject_id: str
    claims: tuple[str, ...]
    service_unit_ids: tuple[str, ...]
    opportunity_id: str | None
    resource_ids: tuple[str, ...]
    resource_manifest_sha256: str | None
    interference_cluster_ids: tuple[str, ...]
    q_x_support_sha256: str | None

def _time(value: str) -> datetime:
    try:
        result = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except (TypeError, ValueError) as exc:
        raise ContractError("evidence timestamps must be ISO-8601 with timezone") from exc
    if result.tzinfo is None:
        raise ContractError("evidence timestamps must include an explicit timezone")
    return result.astimezone(timezone.utc)

def _load(ref, expected_sha256, evidence_by_ref, trusted_issuers, issuer_hmac_keys, as_of):
    raw = evidence_by_ref.get(ref)
    if not isinstance(raw, bytes):
        raise ContractError(f"evidence missing or not raw bytes: {ref}")
    if hashlib.sha256(raw).hexdigest() != expected_sha256:
        raise ContractError(f"evidence digest mismatch: {ref}")
    try:
        doc = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ContractError(f"evidence is not valid UTF-8 JSON: {ref}") from exc
    if not isinstance(doc, dict) or doc.get("schema") != SCHEMA:
        raise ContractError(f"unsupported evidence schema: {ref}")
    issuer, kind = doc.get("issuer_id"), doc.get("evidence_type")
    if not isinstance(issuer, str) or kind not in trusted_issuers.get(issuer, frozenset()):
        raise ContractError(f"issuer is not trusted for evidence type: {ref}")
    signature = doc.pop("signature_hmac_sha256", None)
    if not isinstance(signature, str) or len(signature) != 64:
        raise ContractError(f"evidence issuer signature is missing or malformed: {ref}")
    try:
        int(signature, 16)
    except ValueError as exc:
        raise ContractError(f"evidence issuer signature is not hexadecimal: {ref}") from exc
    canonical_payload = json.dumps(doc, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode("utf-8")
    signed_doc = dict(doc)
    signed_doc["signature_hmac_sha256"] = signature
    canonical_document = json.dumps(signed_doc, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode("utf-8")
    if raw != canonical_document:
        raise ContractError(f"evidence document is not canonical JSON: {ref}")
    key = issuer_hmac_keys.get(issuer)
    if not isinstance(key, bytes) or len(key) < 32:
        raise ContractError(f"issuer trust key is missing or too short: {ref}")
    expected_signature = hmac.new(key, canonical_payload, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(signature, expected_signature):
        raise ContractError(f"evidence issuer authentication failed: {ref}")
    issued, expires = _time(doc.get("issued_at", "")), _time(doc.get("valid_until", ""))
    now = as_of.astimezone(timezone.utc)
    if issued > now or expires < now or expires < issued:
        raise ContractError(f"evidence is not temporally valid: {ref}")
    claims, members, resources = doc.get("claims"), doc.get("service_unit_ids", []), doc.get("resource_ids", [])
    cluster_ids = doc.get("interference_cluster_ids", [])
    if (not isinstance(claims, list) or any(not isinstance(x, str) for x in claims)
        or not isinstance(members, list) or any(not isinstance(x, str) for x in members)
        or not isinstance(resources, list) or any(not isinstance(x, str) for x in resources)
        or not isinstance(cluster_ids, list) or any(not isinstance(x, str) for x in cluster_ids)):
        raise ContractError(f"evidence claims, membership or resources are malformed: {ref}")
    if len(set(members)) != len(members) or len(set(resources)) != len(resources):
        raise ContractError(f"evidence contains duplicate members or resources: {ref}")
    return _Evidence(ref, kind, str(doc.get("subject_id", "")), tuple(claims),
        tuple(sorted(members)), doc.get("opportunity_id"), tuple(sorted(resources)),
        doc.get("resource_manifest_sha256"), tuple(sorted(cluster_ids)), doc.get("q_x_support_sha256"))

def verify_direct_zt_roster_isolation(roster: DirectZTClusterRosterManifest, *,
    evidence_by_ref: Mapping[str, bytes], trusted_issuers: Mapping[str, frozenset[str]],
    issuer_hmac_keys: Mapping[str, bytes], as_of: datetime
) -> IsolationVerificationReport:
    """Verify provenance, authentication, content, scope, time and resource separation.

    The issuer keyring must arrive through a trusted configuration channel, not
    inside the evidence. Synthetic fixture keys are never production trust anchors.
    """
    roster.validate()
    if as_of.tzinfo is None:
        raise ContractError("verification time must be timezone-aware")
    checked, resources_by_cluster = [], {}
    for cluster in roster.clusters:
        membership = _load(cluster.membership_evidence_ref, cluster.membership_evidence_sha256,
            evidence_by_ref, trusted_issuers, issuer_hmac_keys, as_of)
        opportunity = _load(cluster.opportunity_evidence_ref, cluster.opportunity_evidence_sha256,
            evidence_by_ref, trusted_issuers, issuer_hmac_keys, as_of)
        if membership.evidence_type != "CLUSTER_MEMBERSHIP" or membership.subject_id != cluster.interference_cluster_id:
            raise ContractError("membership evidence type or subject does not match cluster")
        if membership.service_unit_ids != cluster.member_service_unit_ids or "MEMBERSHIP_COMPLETE" not in membership.claims:
            raise ContractError("membership evidence does not prove exact, complete cluster membership")
        if membership.resource_manifest_sha256 != cluster.resource_manifest_sha256:
            raise ContractError("membership evidence resource-manifest digest does not match cluster record")
        if opportunity.evidence_type != "DEPLOYMENT_OPPORTUNITY" or opportunity.subject_id != cluster.interference_cluster_id:
            raise ContractError("opportunity evidence type or subject does not match cluster")
        if opportunity.opportunity_id != cluster.opportunity_id:
            raise ContractError("opportunity evidence does not identify the roster opportunity")
        if opportunity.service_unit_ids != cluster.member_service_unit_ids:
            raise ContractError("opportunity evidence does not bind the exact cluster membership")
        if not {"PREEXISTING_OPPORTUNITY", "OWNER_EXCLUSIVE_TO_CLUSTER"}.issubset(opportunity.claims):
            raise ContractError("pre-existing and exclusive opportunity claims are required")
        resources_by_cluster[cluster.interference_cluster_id] = set(membership.resource_ids) | set(opportunity.resource_ids)
        checked.extend((membership.ref, opportunity.ref))
        if len(cluster.member_service_unit_ids) == 1:
            ref, sha = cluster.singleton_non_rivality_evidence_ref, cluster.singleton_non_rivality_evidence_sha256
            if not ref or not sha:
                raise ContractError("singleton cluster lacks non-rivality evidence")
            singleton = _load(ref, sha, evidence_by_ref, trusted_issuers, issuer_hmac_keys, as_of)
            if (singleton.evidence_type != "SINGLETON_NON_RIVALITY"
                or singleton.subject_id != cluster.interference_cluster_id
                or singleton.service_unit_ids != cluster.member_service_unit_ids
                or not {"NON_RIVAL", "NO_SPILLOVER"}.issubset(singleton.claims)):
                raise ContractError("singleton non-rivality evidence is insufficient")
            checked.append(ref)
    isolation = _load(roster.cross_cluster_isolation_verification_ref,
        roster.cross_cluster_isolation_verification_sha256, evidence_by_ref,
        trusted_issuers, issuer_hmac_keys, as_of)
    if isolation.evidence_type != "CROSS_CLUSTER_ISOLATION" or isolation.subject_id != roster.design_id:
        raise ContractError("cross-cluster evidence does not bind the design")
    if isolation.resource_manifest_sha256 != roster.resource_allocation_manifest_sha256:
        raise ContractError("cross-cluster evidence does not bind the exact resource-allocation manifest")
    if isolation.q_x_support_sha256 != roster.q_x_support_sha256:
        raise ContractError("cross-cluster evidence does not bind the exact q_X support digest")
    if not {"NO_CROSS_CLUSTER_INTERFERENCE", "RESOURCE_ALLOCATION_INVARIANT"}.issubset(isolation.claims):
        raise ContractError("cross-cluster isolation claims are incomplete")
    if set(isolation.service_unit_ids) != set(roster.service_unit_ids):
        raise ContractError("cross-cluster evidence does not cover exact q_X population")
    if isolation.interference_cluster_ids != tuple(sorted(row.interference_cluster_id for row in roster.clusters)):
        raise ContractError("cross-cluster evidence does not bind the exact interference-cluster set")
    ids = sorted(resources_by_cluster)
    for i, left in enumerate(ids):
        for right in ids[i + 1:]:
            if resources_by_cluster[left] & resources_by_cluster[right]:
                raise ContractError(f"mutable/rival resources cross cluster boundary: {left} / {right}")
    checked.append(isolation.ref)
    return IsolationVerificationReport("ESTABLISHED", tuple(sorted(set(checked))),
        len(roster.clusters), ())
