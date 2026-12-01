"""Adversarial technical fixtures for evidence-backed Z_T roster isolation."""
from dataclasses import replace
from datetime import datetime, timezone
import hashlib, hmac, json, unittest
from c10s_synthetic_components import ContractError
from c10s_direct_zt_pipeline import DirectZTInterferenceCluster, DirectZTClusterRosterManifest
from c10s_direct_zt_isolation_evidence import SCHEMA, verify_direct_zt_roster_isolation

NOW = datetime(2026, 12, 1, 12, tzinfo=timezone.utc)
TEST_ISSUER_HMAC_KEY = b"TGCV-C10S-TEST-ONLY-KEY-DO-NOT-USE-IN-PRODUCTION-2026"
TRUST = {"TEST-REGISTRY": frozenset({"CLUSTER_MEMBERSHIP","DEPLOYMENT_OPPORTUNITY","SINGLETON_NON_RIVALITY","CROSS_CLUSTER_ISOLATION"})}

def artifact(ref, kind, subject, *, claims, members=(), opportunity=None, resources=(), resource_manifest=None, cluster_ids=(), q_x_support=None):
    doc = {"schema":SCHEMA,"issuer_id":"TEST-REGISTRY","evidence_type":kind,"subject_id":subject,
        "issued_at":"2026-12-01T00:00:00Z","valid_until":"2027-12-01T00:00:00Z",
        "claims":list(claims),"service_unit_ids":list(members),"opportunity_id":opportunity,"resource_ids":list(resources),
        "resource_manifest_sha256":resource_manifest,"interference_cluster_ids":list(cluster_ids),"q_x_support_sha256":q_x_support}
    payload=json.dumps(doc,sort_keys=True,separators=(",",":"),ensure_ascii=False,allow_nan=False).encode()
    doc["signature_hmac_sha256"]=hmac.new(TEST_ISSUER_HMAC_KEY,payload,hashlib.sha256).hexdigest()
    raw=json.dumps(doc,sort_keys=True,separators=(",",":"),ensure_ascii=False,allow_nan=False).encode()
    return ref,raw,hashlib.sha256(raw).hexdigest()

def resign(doc):
    payload=dict(doc); payload.pop("signature_hmac_sha256",None)
    canonical=json.dumps(payload,sort_keys=True,separators=(",",":"),ensure_ascii=False,allow_nan=False).encode()
    payload["signature_hmac_sha256"]=hmac.new(TEST_ISSUER_HMAC_KEY,canonical,hashlib.sha256).hexdigest()
    return json.dumps(payload,sort_keys=True,separators=(",",":"),ensure_ascii=False,allow_nan=False).encode()

class DirectZTIsolationEvidenceTests(unittest.TestCase):
    def fixture(self):
        evidence, clusters = {}, []
        for index,(cid,members) in enumerate((("C1",("U1","U2")),("C2",("U3",))),start=1):
            mref,mraw,msha=artifact(f"MEMBERSHIP:{cid}","CLUSTER_MEMBERSHIP",cid,
                claims=("MEMBERSHIP_COMPLETE",),members=members,resources=(f"QUEUE:{cid}",f"OPERATOR:{cid}"),resource_manifest=str(index+1)*64)
            oref,oraw,osha=artifact(f"OPPORTUNITY:{cid}","DEPLOYMENT_OPPORTUNITY",cid,
                claims=("PREEXISTING_OPPORTUNITY","OWNER_EXCLUSIVE_TO_CLUSTER"),
                members=members, opportunity=f"OPP:{cid}",resources=(f"SLOT:{cid}",))
            evidence[mref],evidence[oref]=mraw,oraw
            sref=ssha=None
            if len(members)==1:
                sref,sraw,ssha=artifact(f"SINGLETON:{cid}","SINGLETON_NON_RIVALITY",cid,claims=("NON_RIVAL","NO_SPILLOVER"),members=members)
                evidence[sref]=sraw
            clusters.append(DirectZTInterferenceCluster(cid,members,f"OPP:{cid}",cid,
                str(index+1)*64,mref,msha,oref,osha,sref,ssha))
        iref,iraw,isha=artifact("CROSS-ISOLATION","CROSS_CLUSTER_ISOLATION","DESIGN-1",
            claims=("NO_CROSS_CLUSTER_INTERFERENCE","RESOURCE_ALLOCATION_INVARIANT"),members=("U1","U2","U3"),resource_manifest="b"*64,cluster_ids=("C1","C2"),q_x_support="a"*64)
        evidence[iref]=iraw
        roster=DirectZTClusterRosterManifest("DESIGN-1","001","WORLD-1","001",("U1","U2","U3"),
            tuple(clusters),"a"*64,"b"*64,"ESTABLISHED",iref,isha)
        return roster,evidence

    def verify(self,roster,evidence):
        return verify_direct_zt_roster_isolation(roster,evidence_by_ref=evidence,
            trusted_issuers=TRUST,issuer_hmac_keys={"TEST-REGISTRY":TEST_ISSUER_HMAC_KEY},as_of=NOW)

    def test_valid_fixture_verifies_content_and_all_references(self):
        roster,evidence=self.fixture(); report=self.verify(roster,evidence)
        self.assertEqual(report.status,"ESTABLISHED"); self.assertEqual(report.cluster_count,2)
        self.assertEqual(len(report.checked_refs),6)

    def test_missing_evidence_fails_even_if_manifest_declares_established(self):
        roster,evidence=self.fixture(); del evidence["CROSS-ISOLATION"]
        with self.assertRaises(ContractError): self.verify(roster,evidence)

    def test_digest_mismatch_fails(self):
        roster,evidence=self.fixture(); evidence["MEMBERSHIP:C1"]+=b"tampered"
        with self.assertRaises(ContractError): self.verify(roster,evidence)

    def test_authentication_failure_fails(self):
        roster,evidence=self.fixture()
        with self.assertRaises(ContractError):
            verify_direct_zt_roster_isolation(roster,evidence_by_ref=evidence,trusted_issuers=TRUST,
                issuer_hmac_keys={"TEST-REGISTRY":b"WRONG-KEY-THAT-IS-LONG-ENOUGH-TO-BE-TEST-ONLY"},as_of=NOW)

    def test_signature_is_required_even_when_digest_matches(self):
        roster,evidence=self.fixture(); doc=json.loads(evidence["MEMBERSHIP:C1"])
        doc.pop("signature_hmac_sha256"); raw=json.dumps(doc,sort_keys=True,separators=(",",":")).encode()
        evidence["MEMBERSHIP:C1"]=raw
        cluster=replace(roster.clusters[0],membership_evidence_sha256=hashlib.sha256(raw).hexdigest())
        roster=replace(roster,clusters=(cluster,roster.clusters[1]))
        with self.assertRaises(ContractError): self.verify(roster,evidence)

    def test_noncanonical_json_fails_even_with_recomputed_digest(self):
        roster,evidence=self.fixture(); raw=evidence["MEMBERSHIP:C1"]+b" "
        evidence["MEMBERSHIP:C1"]=raw
        cluster=replace(roster.clusters[0],membership_evidence_sha256=hashlib.sha256(raw).hexdigest())
        roster=replace(roster,clusters=(cluster,roster.clusters[1]))
        with self.assertRaises(ContractError): self.verify(roster,evidence)

    def test_expired_evidence_fails(self):
        roster,evidence=self.fixture(); doc=json.loads(evidence["MEMBERSHIP:C1"])
        doc["valid_until"]="2026-11-30T00:00:00Z"; raw=resign(doc)
        evidence["MEMBERSHIP:C1"]=raw
        cluster=replace(roster.clusters[0],membership_evidence_sha256=hashlib.sha256(raw).hexdigest())
        roster=replace(roster,clusters=(cluster,roster.clusters[1]))
        with self.assertRaises(ContractError): self.verify(roster,evidence)

    def test_cross_cluster_shared_resource_fails(self):
        roster,evidence=self.fixture(); doc=json.loads(evidence["MEMBERSHIP:C2"])
        doc["resource_ids"].append("QUEUE:C1"); raw=resign(doc)
        evidence["MEMBERSHIP:C2"]=raw
        cluster=replace(roster.clusters[1],membership_evidence_sha256=hashlib.sha256(raw).hexdigest())
        roster=replace(roster,clusters=(roster.clusters[0],cluster))
        with self.assertRaises(ContractError): self.verify(roster,evidence)

    def test_membership_must_match_exact_roster(self):
        roster,evidence=self.fixture(); doc=json.loads(evidence["MEMBERSHIP:C1"])
        doc["service_unit_ids"]=["U1"]; raw=resign(doc)
        evidence["MEMBERSHIP:C1"]=raw
        cluster=replace(roster.clusters[0],membership_evidence_sha256=hashlib.sha256(raw).hexdigest())
        roster=replace(roster,clusters=(cluster,roster.clusters[1]))
        with self.assertRaises(ContractError): self.verify(roster,evidence)

    def test_cross_cluster_evidence_must_bind_exact_qx_support_digest(self):
        roster,evidence=self.fixture(); doc=json.loads(evidence["CROSS-ISOLATION"])
        doc["q_x_support_sha256"]="0"*64
        raw=resign(doc)
        evidence["CROSS-ISOLATION"]=raw
        roster=replace(roster,cross_cluster_isolation_verification_sha256=hashlib.sha256(raw).hexdigest())
        with self.assertRaises(ContractError): self.verify(roster,evidence)

    def test_opportunity_requires_preexistence_and_exclusive_owner_claims(self):
        roster,evidence=self.fixture(); doc=json.loads(evidence["OPPORTUNITY:C1"])
        doc["claims"]=["OWNER_EXCLUSIVE_TO_CLUSTER"]; raw=resign(doc)
        evidence["OPPORTUNITY:C1"]=raw
        cluster=replace(roster.clusters[0],opportunity_evidence_sha256=hashlib.sha256(raw).hexdigest())
        roster=replace(roster,clusters=(cluster,roster.clusters[1]))
        with self.assertRaises(ContractError): self.verify(roster,evidence)

if __name__=="__main__": unittest.main()
