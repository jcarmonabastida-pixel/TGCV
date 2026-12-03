"""Direct cluster-randomized Z_T structural/accessibility pipeline.

This module defines a distinct Z_T identity and an explicitly invoked,
domain-separated cluster assignment materializer. Importing it creates no
assignments and runs no scientific experiment. It does not alias D2-Z or g_A.
"""
from __future__ import annotations

from dataclasses import dataclass, replace
from decimal import Decimal
import hashlib
import math
import re
from typing import Literal, Sequence

from c10s_functional_history import (
    DirectZTDeploymentRealizationPotential, DirectZTTrajectoryPotential,
    validate_direct_zt_deployment_pair,
)
from c10s_direct_zt_isolation_evidence import verify_direct_zt_roster_isolation
from c10s_synthetic_components import (
    ContractError,
    D2ReachGenerationConfig,
    EvidenceStateSnapshot,
    ReachabilityResult,
    StructuralReachabilityEngine,
    StructuralRoute,
    StructuralSnapshot,
    StructuralAtom,
    StructuralIdentityMatch,
    TransformationalDelta,
    TransformationalDeltaEngine,
    TransformationalStateSnapshot,
    digest,
    _dgp_uniform,
)


def _is_sha256(value: str) -> bool:
    return isinstance(value, str) and re.fullmatch(r"[0-9a-f]{64}", value) is not None


@dataclass(frozen=True)
class DirectZTInterferenceCluster:
    """Evidence-backed membership of one deployment-opportunity interference cluster."""

    interference_cluster_id: str
    member_service_unit_ids: tuple[str, ...]
    opportunity_id: str
    opportunity_owner_cluster_id: str
    resource_manifest_sha256: str
    membership_evidence_ref: str
    membership_evidence_sha256: str
    opportunity_evidence_ref: str
    opportunity_evidence_sha256: str
    singleton_non_rivality_evidence_ref: str | None = None
    singleton_non_rivality_evidence_sha256: str | None = None

    def validate(self) -> None:
        if not all((
            self.interference_cluster_id, self.opportunity_id,
            self.opportunity_owner_cluster_id, self.membership_evidence_ref,
            self.opportunity_evidence_ref,
        )):
            raise ContractError("interference cluster requires cluster, opportunity and evidence identities")
        if self.opportunity_owner_cluster_id != self.interference_cluster_id:
            raise ContractError("pre-existing opportunity must be owned by exactly its randomization cluster")
        if (not self.member_service_unit_ids
                or tuple(sorted(set(self.member_service_unit_ids))) != self.member_service_unit_ids
                or any(not item for item in self.member_service_unit_ids)):
            raise ContractError("cluster members must be nonempty, unique and canonically ordered")
        for value in (
            self.resource_manifest_sha256,
            self.membership_evidence_sha256,
            self.opportunity_evidence_sha256,
        ):
            if not _is_sha256(value):
                raise ContractError("cluster resource, membership and opportunity evidence require SHA-256 digests")
        if len(self.member_service_unit_ids) == 1:
            if (not self.singleton_non_rivality_evidence_ref
                    or not _is_sha256(self.singleton_non_rivality_evidence_sha256 or "")):
                raise ContractError("singleton service-unit clusters require explicit non-rivality/no-spillover evidence")
        elif (self.singleton_non_rivality_evidence_ref is None) != (
            self.singleton_non_rivality_evidence_sha256 is None
        ):
            raise ContractError("optional singleton non-rivality evidence reference and digest must be supplied together")

    @property
    def membership_digest(self) -> str:
        self.validate()
        return digest((
            "TGCV-C10S-DIRECT-ZT-INTERFERENCE-CLUSTER-v1",
            self.interference_cluster_id,
            self.member_service_unit_ids,
            self.opportunity_id,
            self.opportunity_owner_cluster_id,
            self.resource_manifest_sha256,
            self.membership_evidence_ref,
            self.membership_evidence_sha256,
            self.opportunity_evidence_ref,
            self.opportunity_evidence_sha256,
            self.singleton_non_rivality_evidence_ref,
            self.singleton_non_rivality_evidence_sha256,
        ))


@dataclass(frozen=True)
class DirectZTClusterRosterManifest:
    """Frozen q_X service-unit partition with evidence for between-cluster isolation."""

    design_id: str
    design_version: str
    world_id: str
    world_version: str
    dgp_id: str
    dgp_version: str
    service_unit_ids: tuple[str, ...]
    clusters: tuple[DirectZTInterferenceCluster, ...]
    q_x_support_sha256: str
    resource_allocation_manifest_sha256: str
    dgp_graph_manifest_sha256: str
    cross_cluster_isolation_status: Literal["ESTABLISHED", "UNRESOLVED", "FAILED"]
    cross_cluster_isolation_verification_ref: str
    cross_cluster_isolation_verification_sha256: str

    def validate(self) -> None:
        if not all((
            self.design_id, self.design_version, self.world_id, self.world_version,
            self.dgp_id, self.dgp_version, self.cross_cluster_isolation_verification_ref,
        )):
            raise ContractError("direct Z_T cluster roster requires design, world and isolation-verification identity")
        if (not self.service_unit_ids
                or tuple(sorted(set(self.service_unit_ids))) != self.service_unit_ids
                or any(not item for item in self.service_unit_ids)):
            raise ContractError("q_X service-unit roster must be nonempty, unique and canonically ordered")
        if not self.clusters:
            raise ContractError("direct Z_T cluster roster must contain at least one interference cluster")
        cluster_ids = tuple(row.interference_cluster_id for row in self.clusters)
        if cluster_ids != tuple(sorted(set(cluster_ids))):
            raise ContractError("interference clusters must be unique and canonically ordered")
        for value in (
            self.q_x_support_sha256,
            self.resource_allocation_manifest_sha256,
            self.dgp_graph_manifest_sha256,
            self.cross_cluster_isolation_verification_sha256,
        ):
            if not _is_sha256(value):
                raise ContractError("q_X, resource-allocation and cross-cluster-isolation evidence require SHA-256 digests")
        if self.cross_cluster_isolation_status != "ESTABLISHED":
            raise ContractError("assignment is blocked until no-between-cluster-interference is evidence-established")
        observed_members: list[str] = []
        opportunity_ids = []
        for cluster in self.clusters:
            cluster.validate()
            observed_members.extend(cluster.member_service_unit_ids)
            opportunity_ids.append(cluster.opportunity_id)
        if len(observed_members) != len(set(observed_members)):
            raise ContractError("a service unit cannot appear in more than one interference cluster")
        if tuple(sorted(observed_members)) != self.service_unit_ids:
            raise ContractError("cluster membership must partition the exact frozen q_X service-unit universe")
        if len(opportunity_ids) != len(set(opportunity_ids)):
            raise ContractError("a deployment opportunity cannot be shared across different randomization clusters")

    @property
    def cluster_members_by_id(self) -> dict[str, tuple[str, ...]]:
        self.validate()
        return {
            row.interference_cluster_id: row.member_service_unit_ids
            for row in self.clusters
        }

    @property
    def cluster_roster_sha256(self) -> str:
        self.validate()
        return digest((
            "TGCV-C10S-DIRECT-ZT-CLUSTER-ROSTER-MANIFEST-v1",
            self.design_id, self.design_version, self.world_id, self.world_version,
            self.dgp_id, self.dgp_version, self.service_unit_ids,
            tuple(row.membership_digest for row in self.clusters),
            self.q_x_support_sha256,
            self.resource_allocation_manifest_sha256,
            self.dgp_graph_manifest_sha256,
            self.cross_cluster_isolation_status,
            self.cross_cluster_isolation_verification_ref,
            self.cross_cluster_isolation_verification_sha256,
        ))


@dataclass(frozen=True)
class DirectZTClusterAssignment:
    """Observed assignment bound to the evidence-backed interference-cluster roster."""

    design_id: str
    design_version: str
    replicate_id: str
    interference_cluster_id: str
    member_service_unit_ids: tuple[str, ...]
    z_t: int
    p_c: float
    stratum_id: str
    r_assign_fingerprint: str
    randomization_namespace: str
    seed_commitment_sha256: str
    cluster_roster_sha256: str
    cluster_membership_digest: str

    def validate(self) -> None:
        if not all((self.design_id, self.design_version, self.replicate_id,
                    self.interference_cluster_id, self.stratum_id)):
            raise ContractError("direct Z_T assignment requires complete design, replicate, cluster and stratum identity")
        if not _is_sha256(self.r_assign_fingerprint):
            raise ContractError("R_assign fingerprint must be a lowercase SHA-256 digest")
        if self.randomization_namespace != f"C10S-DIRECT-ZT:{self.design_id}:R_ASSIGN":
            raise ContractError("assignment record requires its exact domain-separated R_assign namespace")
        if (not _is_sha256(self.seed_commitment_sha256)
                or not _is_sha256(self.cluster_roster_sha256)
                or not _is_sha256(self.cluster_membership_digest)):
            raise ContractError("assignment record requires seed, cluster-roster and cluster-membership SHA-256 identities")
        if (not self.member_service_unit_ids
                or tuple(sorted(set(self.member_service_unit_ids))) != self.member_service_unit_ids
                or any(not item for item in self.member_service_unit_ids)):
            raise ContractError("direct Z_T assignment requires canonically ordered, nonempty cluster membership")
        if self.z_t not in (0, 1):
            raise ContractError("direct Z_T cluster assignment must be 0 or 1")
        if not math.isfinite(self.p_c) or not 0 < self.p_c < 1:
            raise ContractError("direct Z_T cluster assignment probability must satisfy 0 < p_c < 1")


@dataclass(frozen=True)
class DirectZTRandomizationConfig:
    """Predeclared independent-Bernoulli cluster assignment design."""

    design_id: str
    design_version: str
    replicate_id: str
    randomization_namespace: str
    seed_commitment_sha256: str
    cluster_roster_sha256: str
    probability_by_cluster: tuple[tuple[str, float], ...]
    stratum_by_cluster: tuple[tuple[str, str], ...]

    def validate(
        self,
        cluster_roster: DirectZTClusterRosterManifest,
        *,
        seed_material: str,
    ) -> None:
        cluster_roster.validate()
        if not all((self.design_id, self.design_version, self.replicate_id)):
            raise ContractError("direct Z_T randomization requires design and replicate identity")
        if (self.design_id, self.design_version) != (
            cluster_roster.design_id, cluster_roster.design_version
        ):
            raise ContractError("randomization design identity differs from the evidence-backed cluster roster")
        expected_namespace = f"C10S-DIRECT-ZT:{self.design_id}:R_ASSIGN"
        if self.randomization_namespace != expected_namespace:
            raise ContractError("direct Z_T assignment requires a domain-separated R_assign namespace")
        if not _is_sha256(self.seed_commitment_sha256):
            raise ContractError("direct Z_T assignment requires a lowercase SHA-256 seed commitment")
        if not _is_sha256(seed_material):
            raise ContractError("direct Z_T seed material must be a 256-bit lowercase hexadecimal value")
        observed_commitment = hashlib.sha256(bytes.fromhex(seed_material)).hexdigest()
        if observed_commitment != self.seed_commitment_sha256:
            raise ContractError("direct Z_T seed material does not match its precommitted SHA-256")
        if self.cluster_roster_sha256 != cluster_roster.cluster_roster_sha256:
            raise ContractError("randomization config is not bound to the exact evidence-backed cluster roster")
        cluster_ids = set(cluster_roster.cluster_members_by_id)
        probabilities = dict(self.probability_by_cluster)
        strata = dict(self.stratum_by_cluster)
        if (len(probabilities) != len(self.probability_by_cluster)
                or set(probabilities) != cluster_ids
                or tuple(key for key, _ in self.probability_by_cluster)
                    != tuple(sorted(cluster_ids))):
            raise ContractError("p_c must be declared exactly once for every cluster in canonical order")
        if (len(strata) != len(self.stratum_by_cluster)
                or set(strata) != cluster_ids
                or tuple(key for key, _ in self.stratum_by_cluster)
                    != tuple(sorted(cluster_ids))):
            raise ContractError("stratum identity must be declared exactly once for every cluster in canonical order")
        if any(not math.isfinite(value) or not 0 < value < 1 for value in probabilities.values()):
            raise ContractError("every positive-mass cluster requires a known assignment probability 0 < p_c < 1")
        if any(not isinstance(value, str) or not value for value in strata.values()):
            raise ContractError("every cluster requires an explicit randomization stratum label")


def generate_direct_zt_cluster_assignments(
    *,
    config: DirectZTRandomizationConfig,
    cluster_roster: DirectZTClusterRosterManifest,
    seed_material: str,
    isolation_evidence_by_ref: dict[str, bytes],
    trusted_isolation_issuers: dict[str, frozenset[str]],
    issuer_hmac_keys,
    isolation_verification_time,
    dgp_graph_manifest,
) -> tuple[DirectZTClusterAssignment, ...]:
    """Materialize cluster assignments only after content-level isolation verification.

    This is a technical assignment primitive, not an experiment runner. It
    creates no roster, potential outcomes, observations or scientific result.
    A declared ESTABLISHED flag is insufficient: every referenced evidence
    object must be present, digest-valid, trusted, authenticated, current and
    bound to the exact q_X membership, opportunities, resource manifests and
    interference-cluster set. Any failure aborts before the first assignment.
    """
    verify_direct_zt_roster_isolation(
        cluster_roster,
        evidence_by_ref=isolation_evidence_by_ref,
        trusted_issuers=trusted_isolation_issuers,
        issuer_hmac_keys=issuer_hmac_keys,
        as_of=isolation_verification_time,
        dgp_graph_manifest=dgp_graph_manifest,
    )
    config.validate(cluster_roster, seed_material=seed_material)
    cluster_members_by_id = cluster_roster.cluster_members_by_id
    probabilities = dict(config.probability_by_cluster)
    strata = dict(config.stratum_by_cluster)
    assignments = []
    cluster_record_by_id = {
        row.interference_cluster_id: row for row in cluster_roster.clusters
    }
    for cluster_id in sorted(cluster_members_by_id):
        members = cluster_members_by_id[cluster_id]
        cluster_membership_digest = cluster_record_by_id[cluster_id].membership_digest
        p_c = probabilities[cluster_id]
        stratum_id = strata[cluster_id]
        draw = _dgp_uniform(
            "TGCV-C10S-DIRECT-ZT-R-ASSIGN-v1",
            config.randomization_namespace,
            config.design_id,
            config.design_version,
            config.replicate_id,
            cluster_roster.cluster_roster_sha256,
            cluster_id,
            members,
            seed_material,
        )
        z_t = 1 if draw < p_c else 0
        fingerprint = digest((
            "TGCV-C10S-DIRECT-ZT-R-ASSIGN-RECORD-v1",
            config.randomization_namespace,
            config.design_id,
            config.design_version,
            config.replicate_id,
            cluster_roster.cluster_roster_sha256,
            cluster_membership_digest,
            cluster_id,
            members,
            p_c,
            stratum_id,
            config.seed_commitment_sha256,
            draw,
            z_t,
        ))
        assignment = DirectZTClusterAssignment(
            design_id=config.design_id,
            design_version=config.design_version,
            replicate_id=config.replicate_id,
            interference_cluster_id=cluster_id,
            member_service_unit_ids=members,
            z_t=z_t,
            p_c=p_c,
            stratum_id=stratum_id,
            r_assign_fingerprint=fingerprint,
            randomization_namespace=config.randomization_namespace,
            seed_commitment_sha256=config.seed_commitment_sha256,
            cluster_roster_sha256=cluster_roster.cluster_roster_sha256,
            cluster_membership_digest=cluster_membership_digest,
        )
        assignment.validate()
        assignments.append(assignment)
    return tuple(assignments)


PTAU_BASELINE_CONDITION_IDS = ("K1", "K2", "K3", "K4", "K5", "K6")


@dataclass(frozen=True)
class DirectZTDesignContract:
    """Frozen scope inputs for an independently defined bounded U_tau and P_tau.

    K1-K6 are currently typed transport identifiers, not a substitute for the
    canonical S/C/L field-source mapping. A DGP source adapter must bind each
    leaf to its frozen semantic field, evidence source and evaluation time;
    opaque IDs or digests alone do not establish that mapping.
    """

    design_id: str
    design_version: str
    universe_version: str
    u_tau: tuple[str, ...]
    required_condition_ids: tuple[str, ...]

    def validate(self) -> None:
        if not all((self.design_id, self.design_version, self.universe_version)):
            raise ContractError("direct Z_T design and universe versions are mandatory")
        if not self.u_tau or any(not item for item in self.u_tau):
            raise ContractError("U_tau must be nonempty and explicitly enumerable")
        if len(set(self.u_tau)) != len(self.u_tau):
            raise ContractError("U_tau transformation identities must be unique")
        if tuple(self.required_condition_ids) != PTAU_BASELINE_CONDITION_IDS:
            raise ContractError("direct Z_T P_tau requires the six invariant K1-K6 leaves; K7 is derived separately")
        if len(set(self.required_condition_ids)) != len(self.required_condition_ids):
            raise ContractError("P_tau condition identities must be unique")


@dataclass(frozen=True)
class DirectZTConditionEvidence:
    condition_id: str
    state: Literal[0, 1, "?"]
    source_ref: str
    source_sha256: str
    evidence_version: str

    def validate(self) -> None:
        if not all((self.condition_id, self.source_ref, self.evidence_version)):
            raise ContractError("P_tau condition evidence requires source and version provenance")
        if not _is_sha256(self.source_sha256):
            raise ContractError("P_tau evidence source digest must be a lowercase SHA-256 value")
        if self.state not in (0, 1, "?") or isinstance(self.state, bool):
            raise ContractError("P_tau condition evidence state must be 0, 1 or ?")


@dataclass(frozen=True)
class DirectZTConditionState:
    transformation_id: str
    condition_id: str
    state: Literal[0, 1, "?"]
    evidence_ref: str
    evidence_sha256: str
    opportunity_id: str | None = None

    def validate(self) -> None:
        if not self.transformation_id or not self.condition_id or not self.evidence_ref:
            raise ContractError("direct Z_T condition state requires transformation and evidence identity")
        if type(self.state) is bool or self.state not in (0, 1, "?"):
            raise ContractError("direct Z_T condition state must be 0, 1 or unresolved")
        if not _is_sha256(self.evidence_sha256):
            raise ContractError("direct Z_T condition evidence requires a lowercase SHA-256 digest")
        if self.condition_id == "K7":
            if not self.opportunity_id:
                raise ContractError("K7 condition state must retain its pre-existing opportunity identity")
        elif self.opportunity_id is not None:
            raise ContractError("only K7 may carry a deployment opportunity identity")


@dataclass(frozen=True)
class DirectZTArmEntitlementEvidence:
    """Evidence-backed K7 projection; the assignment label is not a predicate input.

    ``issuer_authorized`` means that the token issuer may issue this narrowly
    scoped claim-entitlement token. It is not K4 installation authorization,
    which remains an invariant K1-K6 condition with its own evidence source,
    authority and installer consumer.
    """

    design_id: str
    design_version: str
    interference_cluster_id: str
    transformation_id: str
    potential_arm: int
    opportunity_id: str
    opportunity_owner_cluster_id: str
    status: Literal["PRESENT_VALID", "ABSENT_CONFIRMED", "PRESENT_INVALID", "UNKNOWN"]
    registry_complete: bool
    registry_snapshot_ref: str
    evidence_ref: str
    evidence_sha256: str
    token_id: str | None = None
    preexisting_opportunity: bool | None = None
    scope_matches: bool | None = None
    token_not_expired: bool | None = None
    issuer_authorized: bool | None = None
    claim_only_scope: bool | None = None
    non_transferable: bool | None = None
    grants_compute: bool = False
    grants_storage: bool = False
    grants_network: bool = False
    grants_personnel: bool = False
    grants_authorization: bool = False
    grants_privilege: bool = False
    grants_priority: bool = False
    grants_capacity: bool = False

    def validate(self, design: DirectZTDesignContract, cluster_id: str, arm: int) -> None:
        if (self.design_id, self.design_version) != (design.design_id, design.design_version):
            raise ContractError("K7 entitlement evidence belongs to a different direct Z_T design")
        if (self.interference_cluster_id, self.opportunity_owner_cluster_id) != (cluster_id, cluster_id):
            raise ContractError("K7 opportunity owner must be the randomized interference cluster")
        if not all((self.transformation_id, self.opportunity_id,
                    self.registry_snapshot_ref, self.evidence_ref)):
            raise ContractError("K7 evidence requires transformation, opportunity and registry provenance")
        if not _is_sha256(self.evidence_sha256):
            raise ContractError("K7 evidence bundle requires a lowercase SHA-256 digest")
        if self.potential_arm != arm or arm not in (0, 1):
            raise ContractError("K7 evidence potential arm differs from requested counterfactual arm")
        if self.status not in ("PRESENT_VALID", "ABSENT_CONFIRMED", "PRESENT_INVALID", "UNKNOWN"):
            raise ContractError("unsupported K7 entitlement evidence status")
        if type(self.registry_complete) is not bool:
            raise ContractError("K7 registry completeness must be explicit")
        if self.status == "ABSENT_CONFIRMED":
            if not self.registry_complete or self.token_id is not None:
                raise ContractError("confirmed K7 absence requires a complete registry and no token")
            if self.preexisting_opportunity is not True:
                raise ContractError("K7 absence must concern the same pre-existing opportunity")
        elif self.status == "PRESENT_INVALID":
            if not self.registry_complete or not self.token_id:
                raise ContractError("invalid K7 token requires complete registry evidence and token identity")
        elif self.status == "PRESENT_VALID":
            required_true = (
                self.registry_complete, self.preexisting_opportunity, self.scope_matches,
                self.token_not_expired, self.issuer_authorized, self.claim_only_scope,
                self.non_transferable,
            )
            if not self.token_id or any(value is not True for value in required_true):
                raise ContractError("valid K7 requires a verified, current, scoped, claim-only non-transferable token")
            if any((
                self.grants_compute, self.grants_storage, self.grants_network,
                self.grants_personnel, self.grants_authorization, self.grants_privilege,
                self.grants_priority, self.grants_capacity,
            )):
                raise ContractError("K7 token cannot grant resources, authority, privilege, priority or capacity")

    @property
    def k7_state(self) -> Literal[0, 1, "?"]:
        if self.status in ("ABSENT_CONFIRMED", "PRESENT_INVALID"):
            return 0
        if self.status == "PRESENT_VALID":
            return 1
        return "?"


@dataclass(frozen=True)
class DirectZTPredicateResult:
    transformation_id: str
    predicate_state: int | None
    status: Literal["ESTABLISHED_TRUE", "ESTABLISHED_FALSE", "UNRESOLVED"]
    evidence_refs: tuple[str, ...]

    def validate(self) -> None:
        if not self.transformation_id or not self.evidence_refs:
            raise ContractError("P_tau result requires transformation and evidence identity")
        if self.status == "ESTABLISHED_TRUE" and self.predicate_state != 1:
            raise ContractError("ESTABLISHED_TRUE P_tau must have binary value 1")
        if self.status == "ESTABLISHED_FALSE" and self.predicate_state != 0:
            raise ContractError("ESTABLISHED_FALSE P_tau must have binary value 0")
        if self.status == "UNRESOLVED" and self.predicate_state is not None:
            raise ContractError("UNRESOLVED P_tau cannot be coerced to binary 0 or 1")


@dataclass(frozen=True)
class DirectZTAccessibilityResult:
    design_id: str
    design_version: str
    universe_version: str
    interference_cluster_id: str
    cluster_membership_digest: str
    cluster_roster_sha256: str
    potential_arm: int
    predicate_results: tuple[DirectZTPredicateResult, ...]
    condition_states: tuple[DirectZTConditionState, ...]
    t_acc: tuple[str, ...] | None
    unresolved_transformations: tuple[str, ...]

    @property
    def identified(self) -> bool:
        return not self.unresolved_transformations

    def validate(self, design: DirectZTDesignContract) -> None:
        design.validate()
        if (self.design_id, self.design_version, self.universe_version) != (
            design.design_id, design.design_version, design.universe_version
        ):
            raise ContractError("T_acc result identity differs from direct Z_T design")
        if not self.interference_cluster_id or self.potential_arm not in (0, 1):
            raise ContractError("T_acc result must bind its interference cluster and potential arm")
        if not _is_sha256(self.cluster_membership_digest) or not _is_sha256(self.cluster_roster_sha256):
            raise ContractError("T_acc result must bind exact cluster membership and q_X roster SHA-256 identities")
        results = {row.transformation_id: row for row in self.predicate_results}
        if set(results) != set(design.u_tau) or len(results) != len(self.predicate_results):
            raise ContractError("P_tau results must cover the exact bounded U_tau")
        for row in self.predicate_results:
            row.validate()
        condition_map = {
            (row.transformation_id, row.condition_id): row
            for row in self.condition_states
        }
        expected_conditions = {
            (transformation_id, condition_id)
            for transformation_id in design.u_tau
            for condition_id in (*PTAU_BASELINE_CONDITION_IDS, "K7")
        }
        if len(condition_map) != len(self.condition_states) or set(condition_map) != expected_conditions:
            raise ContractError("direct Z_T result must retain every K1-K7 condition leaf exactly once")
        for row in self.condition_states:
            row.validate()
        for transformation_id, predicate in results.items():
            states = [
                condition_map[(transformation_id, condition_id)].state
                for condition_id in (*PTAU_BASELINE_CONDITION_IDS, "K7")
            ]
            expected_state = 0 if 0 in states else (None if "?" in states else 1)
            if predicate.predicate_state != expected_state:
                raise ContractError("aggregate P_tau state differs from its retained K1-K7 condition leaves")
        unresolved = tuple(sorted(
            row.transformation_id for row in self.predicate_results
            if row.status == "UNRESOLVED"
        ))
        if tuple(sorted(self.unresolved_transformations)) != unresolved:
            raise ContractError("unresolved P_tau list differs from predicate evidence")
        if unresolved and self.t_acc is not None:
            raise ContractError("T_acc cannot be represented as a complete set while P_tau is unresolved")
        if not unresolved:
            expected = tuple(sorted(
                row.transformation_id for row in self.predicate_results
                if row.predicate_state == 1
            ))
            if self.t_acc != expected:
                raise ContractError("T_acc membership does not equal U_tau filtered by P_tau=1")


def evaluate_direct_zt_accessibility(
    design: DirectZTDesignContract,
    *,
    cluster_roster: DirectZTClusterRosterManifest,
    interference_cluster_id: str,
    potential_arm: int,
    evidence_by_transformation: dict[str, tuple[DirectZTConditionEvidence, ...]],
    entitlement_evidence_by_transformation: dict[str, DirectZTArmEntitlementEvidence],
    cluster_record: DirectZTInterferenceCluster | None = None,
    roster_prevalidated: bool = False,
) -> DirectZTAccessibilityResult:
    """Evaluate K1-K6 plus separately verified K7; never read realized Z_T assignment."""
    design.validate()
    if not roster_prevalidated:
        cluster_roster.validate()
    elif cluster_record is None:
        raise ContractError("prevalidated roster fast path requires the exact cluster record")
    if (design.design_id, design.design_version) != (
        cluster_roster.design_id, cluster_roster.design_version
    ):
        raise ContractError("P_tau design differs from the evidence-backed cluster roster")
    if cluster_record is None:
        cluster_by_id = {
            row.interference_cluster_id: row for row in cluster_roster.clusters
        }
        cluster_record = cluster_by_id.get(interference_cluster_id)
    if cluster_record is None or cluster_record.interference_cluster_id != interference_cluster_id:
        raise ContractError("P_tau cluster is absent from the evidence-backed cluster roster")
    if not interference_cluster_id or potential_arm not in (0, 1):
        raise ContractError("direct Z_T predicate evaluation requires cluster and counterfactual arm identity")
    if set(evidence_by_transformation) != set(design.u_tau):
        raise ContractError("K1-K6 evidence must cover the exact bounded U_tau")
    if set(entitlement_evidence_by_transformation) != set(design.u_tau):
        raise ContractError("K7 entitlement evidence must cover the exact bounded U_tau")
    results = []
    condition_states = []
    for transformation_id in design.u_tau:
        rows = evidence_by_transformation[transformation_id]
        mapping = {row.condition_id: row for row in rows}
        if len(mapping) != len(rows) or set(mapping) != set(PTAU_BASELINE_CONDITION_IDS):
            raise ContractError("K1-K6 evidence must cover every invariant leaf exactly once")
        for row in rows:
            row.validate()
        entitlement = entitlement_evidence_by_transformation[transformation_id]
        entitlement.validate(design, interference_cluster_id, potential_arm)
        if (entitlement.opportunity_id, entitlement.opportunity_owner_cluster_id) != (
            cluster_record.opportunity_id, cluster_record.interference_cluster_id
        ):
            raise ContractError("K7 entitlement must refer to the exact pre-existing opportunity owned by this roster cluster")
        if entitlement.transformation_id != transformation_id:
            raise ContractError("K7 entitlement transformation identity differs from U_tau member")
        for key in PTAU_BASELINE_CONDITION_IDS:
            row = mapping[key]
            condition_states.append(DirectZTConditionState(
                transformation_id, key, row.state, row.source_ref, row.source_sha256,
            ))
        condition_states.append(DirectZTConditionState(
            transformation_id, "K7", entitlement.k7_state,
            entitlement.evidence_ref, entitlement.evidence_sha256,
            entitlement.opportunity_id,
        ))
        states = [mapping[key].state for key in PTAU_BASELINE_CONDITION_IDS]
        states.append(entitlement.k7_state)
        refs = tuple(mapping[key].source_ref for key in PTAU_BASELINE_CONDITION_IDS) + (
            entitlement.evidence_ref,
        )
        if any(state == 0 for state in states):
            results.append(DirectZTPredicateResult(
                transformation_id, 0, "ESTABLISHED_FALSE", refs,
            ))
        elif any(state == "?" for state in states):
            results.append(DirectZTPredicateResult(
                transformation_id, None, "UNRESOLVED", refs,
            ))
        else:
            results.append(DirectZTPredicateResult(
                transformation_id, 1, "ESTABLISHED_TRUE", refs,
            ))
    unresolved = tuple(sorted(
        row.transformation_id for row in results if row.status == "UNRESOLVED"
    ))
    result = DirectZTAccessibilityResult(
        design.design_id, design.design_version, design.universe_version,
        interference_cluster_id, cluster_record.membership_digest,
        cluster_roster.cluster_roster_sha256, potential_arm,
        tuple(results), tuple(condition_states),
        None if unresolved else tuple(sorted(
            row.transformation_id for row in results if row.predicate_state == 1
        )),
        unresolved,
    )
    result.validate(design)
    return result


@dataclass(frozen=True)
class DirectZTAccessibilityPairResult:
    design_id: str
    design_version: str
    interference_cluster_id: str
    cluster_membership_digest: str
    cluster_roster_sha256: str
    z_t0: DirectZTAccessibilityResult
    z_t1: DirectZTAccessibilityResult

    def validate(self, design: DirectZTDesignContract) -> None:
        design.validate()
        if (self.design_id, self.design_version) != (design.design_id, design.design_version):
            raise ContractError("paired T_acc result differs from design identity")
        self.z_t0.validate(design)
        self.z_t1.validate(design)
        if not _is_sha256(self.cluster_membership_digest) or not _is_sha256(self.cluster_roster_sha256):
            raise ContractError("paired T_acc result must bind cluster membership and q_X roster")
        if (self.z_t0.cluster_membership_digest, self.z_t1.cluster_membership_digest) != (
            self.cluster_membership_digest, self.cluster_membership_digest
        ) or (self.z_t0.cluster_roster_sha256, self.z_t1.cluster_roster_sha256) != (
            self.cluster_roster_sha256, self.cluster_roster_sha256
        ):
            raise ContractError("paired T_acc arms must share exact cluster membership and q_X roster identity")
        if (self.z_t0.interference_cluster_id, self.z_t0.potential_arm) != (self.interference_cluster_id, 0):
            raise ContractError("Z_T=0 accessibility result has the wrong cluster/arm identity")
        if (self.z_t1.interference_cluster_id, self.z_t1.potential_arm) != (self.interference_cluster_id, 1):
            raise ContractError("Z_T=1 accessibility result has the wrong cluster/arm identity")
        left = {(row.transformation_id, row.condition_id): row for row in self.z_t0.condition_states}
        right = {(row.transformation_id, row.condition_id): row for row in self.z_t1.condition_states}
        for transformation_id in design.u_tau:
            for condition_id in PTAU_BASELINE_CONDITION_IDS:
                a = left[(transformation_id, condition_id)]
                b = right[(transformation_id, condition_id)]
                if (a.state, a.evidence_ref, a.evidence_sha256) != (
                    b.state, b.evidence_ref, b.evidence_sha256
                ):
                    raise ContractError("K1-K6 evidence must be byte-identical across paired Z_T arms")
                if a.state != 1:
                    raise ContractError("primary q_X support requires K1-K6 established TRUE")
            k7_control = left[(transformation_id, "K7")]
            k7_treatment = right[(transformation_id, "K7")]
            if (k7_control.state, k7_treatment.state) != (0, 1):
                raise ContractError("isolated direct Z_T intervention must change only K7 from 0 to 1")
            if k7_control.opportunity_id != k7_treatment.opportunity_id:
                raise ContractError("paired K7 leaves must refer to the same pre-existing opportunity")

    @property
    def delta_t_acc(self) -> tuple[tuple[str, ...], tuple[str, ...]] | None:
        if not self.z_t0.identified or not self.z_t1.identified:
            return None
        before, after = set(self.z_t0.t_acc or ()), set(self.z_t1.t_acc or ())
        return tuple(sorted(after - before)), tuple(sorted(before - after))


def evaluate_direct_zt_accessibility_pair(
    design: DirectZTDesignContract,
    *,
    cluster_roster: DirectZTClusterRosterManifest,
    interference_cluster_id: str,
    invariant_k1_k6_evidence: dict[str, tuple[DirectZTConditionEvidence, ...]],
    k7_evidence_z_t0: dict[str, DirectZTArmEntitlementEvidence],
    k7_evidence_z_t1: dict[str, DirectZTArmEntitlementEvidence],
    cluster_record: DirectZTInterferenceCluster | None = None,
    roster_prevalidated: bool = False,
) -> DirectZTAccessibilityPairResult:
    """Evaluate both potential intervention states using common K1-K6 and arm-specific K7."""
    design.validate()
    if not roster_prevalidated:
        cluster_roster.validate()
    elif cluster_record is None:
        raise ContractError("prevalidated roster fast path requires the exact cluster record")
    if (design.design_id, design.design_version) != (
        cluster_roster.design_id, cluster_roster.design_version
    ):
        raise ContractError("paired P_tau design differs from evidence-backed cluster roster")
    if cluster_record is None:
        cluster_by_id = {
            row.interference_cluster_id: row for row in cluster_roster.clusters
        }
        cluster_record = cluster_by_id.get(interference_cluster_id)
    if cluster_record is None or cluster_record.interference_cluster_id != interference_cluster_id:
        raise ContractError("paired P_tau cluster is absent from evidence-backed cluster roster")
    if set(invariant_k1_k6_evidence) != set(design.u_tau):
        raise ContractError("primary q_X support must cover the exact bounded U_tau")
    for transformation_id in design.u_tau:
        baseline_rows = invariant_k1_k6_evidence[transformation_id]
        baseline_map = {row.condition_id: row for row in baseline_rows}
        if set(baseline_map) != set(PTAU_BASELINE_CONDITION_IDS) or any(
            baseline_map[key].state != 1 for key in PTAU_BASELINE_CONDITION_IDS
        ):
            raise ContractError("primary q_X positive support requires all invariant K1-K6 leaves established TRUE")
        left_k7 = k7_evidence_z_t0[transformation_id]
        right_k7 = k7_evidence_z_t1[transformation_id]
        if left_k7.status != "ABSENT_CONFIRMED" or right_k7.status != "PRESENT_VALID":
            raise ContractError("primary direct Z_T intervention requires confirmed K7 absence in arm 0 and valid claim-only entitlement in arm 1")
        if left_k7.opportunity_id != right_k7.opportunity_id:
            raise ContractError("paired Z_T arms must reference the same pre-existing deployment opportunity")
        if (left_k7.opportunity_id, left_k7.opportunity_owner_cluster_id) != (
            cluster_record.opportunity_id, cluster_record.interference_cluster_id
        ) or (right_k7.opportunity_id, right_k7.opportunity_owner_cluster_id) != (
            cluster_record.opportunity_id, cluster_record.interference_cluster_id
        ):
            raise ContractError("paired K7 evidence must bind the exact pre-existing opportunity in the cluster roster")
    left = evaluate_direct_zt_accessibility(
        design, cluster_roster=cluster_roster,
        interference_cluster_id=interference_cluster_id, potential_arm=0,
        evidence_by_transformation=invariant_k1_k6_evidence,
        entitlement_evidence_by_transformation=k7_evidence_z_t0,
        cluster_record=cluster_record, roster_prevalidated=roster_prevalidated,
    )
    right = evaluate_direct_zt_accessibility(
        design, cluster_roster=cluster_roster,
        interference_cluster_id=interference_cluster_id, potential_arm=1,
        evidence_by_transformation=invariant_k1_k6_evidence,
        entitlement_evidence_by_transformation=k7_evidence_z_t1,
        cluster_record=cluster_record, roster_prevalidated=roster_prevalidated,
    )
    result = DirectZTAccessibilityPairResult(
        design.design_id, design.design_version, interference_cluster_id,
        cluster_record.membership_digest, cluster_roster.cluster_roster_sha256,
        left, right,
    )
    result.validate(design)
    return result

@dataclass(frozen=True)
class DirectZTDeploymentGenerationConfig:
    design_id: str
    design_version: str
    claim_schedule_id: str
    claim_schedule_version: str
    scheduled_request_id: str
    scheduled_opportunity_time: Decimal
    scheduled_attempt_time: Decimal
    controller_scheduled_time: Decimal
    attempt_realization_probability: float
    installation_probability: float
    configuration_probability: float
    activation_probability: float
    controller_operational_probability: float
    controller_error_probability: float
    randomization_namespace: str
    randomization_salt: str

    def validate(self) -> None:
        if not all((
            self.design_id, self.design_version, self.claim_schedule_id,
            self.claim_schedule_version, self.scheduled_request_id,
            self.randomization_namespace, self.randomization_salt,
        )):
            raise ContractError("direct Z_T deployment DGP config identity/schedule is incomplete")
        if self.randomization_namespace != (
            f"C10S-DIRECT-ZT:{self.design_id}:DEPLOYMENT-DGP"
        ) or "theta_a" in self.randomization_salt.lower():
            raise ContractError("deployment DGP requires a direct-Z_T domain-separated random stream")
        if not all(isinstance(value, Decimal) for value in (
            self.scheduled_opportunity_time, self.scheduled_attempt_time,
            self.controller_scheduled_time,
        )):
            raise ContractError("direct Z_T deployment schedule times must be Decimal")
        if not (
            self.scheduled_opportunity_time <= self.scheduled_attempt_time
            <= self.controller_scheduled_time
        ):
            raise ContractError("deployment attempt/controller schedule must follow the pre-existing opportunity")
        probabilities = (
            self.attempt_realization_probability, self.installation_probability,
            self.configuration_probability, self.activation_probability,
            self.controller_operational_probability, self.controller_error_probability,
        )
        if any(not math.isfinite(value) or not 0 <= value <= 1 for value in probabilities):
            raise ContractError("direct Z_T deployment DGP probabilities must lie in [0,1]")


def generate_direct_zt_deployment_cluster_potentials(
    *,
    design: DirectZTDesignContract,
    cluster_roster: DirectZTClusterRosterManifest,
    interference_cluster_id: str,
    member_service_unit_ids: tuple[str, ...],
    trajectory_target_state_by_unit: dict[str, str],
    trajectories_by_unit_z_t_target: dict[tuple[str, int, str], DirectZTTrajectoryPotential],
    common_r_fingerprint_by_unit: dict[str, str],
    enabled_state_by_unit: dict[str, bool],
    enabled_state_source_ref_by_unit: dict[str, str],
    enabled_state_sha256_by_unit: dict[str, str],
    config: DirectZTDeploymentGenerationConfig,
    seed_commitment_sha256: str,
    cluster_record: DirectZTInterferenceCluster | None = None,
    roster_prevalidated: bool = False,
) -> dict[tuple[str, str, int], DirectZTDeploymentRealizationPotential]:
    """Generate paired deployment potentials under one cluster-shared opportunity.

    The request/attempt draw is common to both potential arms and the whole
    cluster. K7 changes only whether the same attempted claim is accepted.
    Install/configure/activate/controller draws are cluster-shared; controller
    error draws are service-unit-specific. No assignment is generated here.
    """
    design.validate()
    if not roster_prevalidated:
        cluster_roster.validate()
    elif cluster_record is None:
        raise ContractError("prevalidated roster fast path requires the exact cluster record")
    config.validate()
    if (design.design_id, design.design_version) != (
        cluster_roster.design_id, cluster_roster.design_version
    ):
        raise ContractError("deployment DGP design differs from evidence-backed cluster roster")
    if cluster_record is None:
        cluster_by_id = {
            row.interference_cluster_id: row for row in cluster_roster.clusters
        }
        cluster_record = cluster_by_id.get(interference_cluster_id)
    if cluster_record is None or cluster_record.interference_cluster_id != interference_cluster_id:
        raise ContractError("deployment DGP cluster is absent from the evidence-backed cluster roster")
    cluster_membership_digest = cluster_record.membership_digest
    cluster_roster_sha256 = cluster_roster.cluster_roster_sha256
    if (config.design_id, config.design_version) != (design.design_id, design.design_version):
        raise ContractError("deployment DGP config differs from direct Z_T design identity")
    if (len(seed_commitment_sha256) != 64
            or any(char not in "0123456789abcdef" for char in seed_commitment_sha256)):
        raise ContractError("direct Z_T deployment DGP requires a new committed SHA-256 seed")
    if not interference_cluster_id:
        raise ContractError("direct Z_T deployment DGP requires an interference-cluster ID")
    members = tuple(sorted(set(member_service_unit_ids)))
    if not members or members != member_service_unit_ids:
        raise ContractError("cluster member service-unit IDs must be unique and canonically ordered")
    if members != cluster_record.member_service_unit_ids:
        raise ContractError("deployment DGP member list differs from the evidence-backed cluster roster")
    required_maps = (
        trajectory_target_state_by_unit, common_r_fingerprint_by_unit,
        enabled_state_by_unit, enabled_state_source_ref_by_unit,
        enabled_state_sha256_by_unit,
    )
    if any(set(mapping) != set(members) for mapping in required_maps):
        raise ContractError("deployment DGP input maps must cover the exact cluster membership")
    if any(type(enabled_state_by_unit[unit_id]) is not bool for unit_id in members):
        raise ContractError("independent ENABLED input must be explicit Boolean for every cluster member")
    if any(not enabled_state_source_ref_by_unit[unit_id] for unit_id in members):
        raise ContractError("independent ENABLED input requires a source reference for every member")
    if any(
        len(enabled_state_sha256_by_unit[unit_id]) != 64
        or any(char not in "0123456789abcdef" for char in enabled_state_sha256_by_unit[unit_id])
        for unit_id in members
    ):
        raise ContractError("independent ENABLED input evidence requires SHA-256 for every member")
    common_r_values = {common_r_fingerprint_by_unit[unit_id] for unit_id in members}
    if len(common_r_values) != 1 or any(
        len(value) != 64 or any(char not in "0123456789abcdef" for char in value)
        for value in common_r_values
    ):
        raise ContractError("one shared deployment opportunity requires one common R_common stream identity")
    common_r = next(iter(common_r_values))
    expected_trajectory_keys = {
        (unit_id, z_t, trajectory_target_state_by_unit[unit_id])
        for unit_id in members for z_t in (0, 1)
    }
    if set(trajectories_by_unit_z_t_target) != expected_trajectory_keys:
        raise ContractError("deployment DGP requires exact member × potential-arm × target trajectory support")
    trajectories = {}
    for unit_id, z_t, target in sorted(expected_trajectory_keys):
        trajectory = trajectories_by_unit_z_t_target[(unit_id, z_t, target)]
        trajectory.validate()
        if (
            trajectory.design_id, trajectory.design_version,
            trajectory.interference_cluster_id, trajectory.unit_id,
            trajectory.z_t, trajectory.target_state, trajectory.common_r_fingerprint,
            trajectory.cluster_membership_digest, trajectory.cluster_roster_sha256,
        ) != (
            design.design_id, design.design_version, interference_cluster_id,
            unit_id, z_t, target, common_r, cluster_membership_digest,
            cluster_roster_sha256,
        ):
            raise ContractError("deployment DGP trajectory identity differs from cluster/unit/arm/target support")
        trajectories[(unit_id, z_t)] = trajectory

    def draw(label: str, *parts: object) -> float:
        return _dgp_uniform(
            seed_commitment_sha256, config.randomization_namespace,
            config.randomization_salt, common_r, interference_cluster_id,
            config.scheduled_request_id, label, *parts,
        )

    # Crucially, this attempt draw contains no Z_T value.
    attempt_initiated = draw("COMMON-REQUEST-ATTEMPT") < config.attempt_realization_probability
    actual_attempt_id = (
        f"{design.design_id}:{interference_cluster_id}:{config.scheduled_request_id}:ATTEMPT"
        if attempt_initiated else None
    )
    actual_attempt_time = config.scheduled_attempt_time if attempt_initiated else None

    treatment_trajectories_complete = all(
        trajectories[(unit_id, 1)].trajectory_status == "COMPLETED"
        for unit_id in members
    )
    installation_state = "NOT_ATTEMPTED"
    configuration_state = "NOT_ATTEMPTED"
    activation_state = "NOT_ATTEMPTED"
    controller_state = "NOT_ACTIVATED"
    if attempt_initiated and treatment_trajectories_complete:
        installation_state = (
            "SUCCESS" if draw("CLUSTER-INSTALL") < config.installation_probability else "FAILED"
        )
        if installation_state == "SUCCESS":
            configuration_state = (
                "SUCCESS" if draw("CLUSTER-CONFIGURE") < config.configuration_probability else "FAILED"
            )
        if configuration_state == "SUCCESS":
            activation_state = (
                "SUCCESS" if draw("CLUSTER-ACTIVATE") < config.activation_probability else "FAILED"
            )
        if activation_state == "SUCCESS":
            controller_state = (
                "OPERATIONAL"
                if draw("CLUSTER-CONTROLLER-OPERATION") < config.controller_operational_probability
                else "FAILED"
            )

    result = {}
    for unit_id in members:
        target = trajectory_target_state_by_unit[unit_id]
        for z_t in (0, 1):
            trajectory = trajectories[(unit_id, z_t)]
            if not attempt_initiated:
                claim_state = "NOT_ATTEMPTED"
            else:
                claim_state = "REJECTED_NO_ENTITLEMENT" if z_t == 0 else "ACCEPTED"
            if z_t == 0 or not attempt_initiated:
                install, configure, activate = "NOT_ATTEMPTED", "NOT_ATTEMPTED", "NOT_ATTEMPTED"
                controller = "NOT_ACTIVATED"
            else:
                install, configure, activate = (
                    installation_state, configuration_state, activation_state
                )
                controller = controller_state
            event_id = None
            event_time = None
            output = None
            if z_t == 1 and controller == "OPERATIONAL":
                event_id = (
                    f"{design.design_id}:{interference_cluster_id}:"
                    f"{config.scheduled_request_id}:{unit_id}:CONTROLLER"
                )
                event_time = config.controller_scheduled_time
                expected_output = (
                    "ADMIT" if enabled_state_by_unit[unit_id] else "NO_ADMISSION"
                )
                if draw("SERVICE-CONTROLLER-ERROR", unit_id) < config.controller_error_probability:
                    output = "NO_ADMISSION" if expected_output == "ADMIT" else "ADMIT"
                else:
                    output = expected_output
            record = DirectZTDeploymentRealizationPotential(
                design_id=design.design_id, design_version=design.design_version,
                interference_cluster_id=interference_cluster_id,
                cluster_membership_digest=cluster_membership_digest,
                cluster_roster_sha256=cluster_roster_sha256,
                unit_id=unit_id, z_t=z_t, common_r_fingerprint=common_r,
                trajectory_target_state=target,
                trajectory_potential_id=trajectory.potential_id,
                trajectory_status=trajectory.trajectory_status,
                claim_schedule_id=config.claim_schedule_id,
                claim_schedule_version=config.claim_schedule_version,
                scheduled_request_id=config.scheduled_request_id,
                scheduled_opportunity_time=config.scheduled_opportunity_time,
                attempt_initiated=attempt_initiated,
                actual_attempt_id=actual_attempt_id,
                actual_attempt_time=actual_attempt_time,
                claim_decision_state=claim_state,
                controller_scheduled_time=config.controller_scheduled_time,
                enabled_state_at_controller_time=enabled_state_by_unit[unit_id],
                enabled_state_source_ref=enabled_state_source_ref_by_unit[unit_id],
                enabled_state_sha256=enabled_state_sha256_by_unit[unit_id],
                installation_state=install, configuration_state=configure,
                activation_state=activate, controller_state=controller,
                controller_event_id=event_id, controller_event_time=event_time,
                controller_output=output,
            )
            record.validate()
            result[(interference_cluster_id, unit_id, z_t)] = record
        validate_direct_zt_deployment_pair(
            result[(interference_cluster_id, unit_id, 0)],
            result[(interference_cluster_id, unit_id, 1)],
        )
    return result


@dataclass(frozen=True)
class DirectZTPotentialKey:
    design_id: str
    design_version: str
    interference_cluster_id: str
    service_unit_id: str
    z_t: int
    target_state: str
    common_r_fingerprint: str
    cluster_membership_digest: str
    cluster_roster_sha256: str

    def validate(self) -> None:
        if not all((self.design_id, self.design_version, self.interference_cluster_id,
                    self.service_unit_id, self.target_state)):
            raise ContractError("direct Z_T potential key requires complete design, cluster, unit and target identity")
        if not all(_is_sha256(value) for value in (
            self.common_r_fingerprint, self.cluster_membership_digest,
            self.cluster_roster_sha256,
        )):
            raise ContractError("direct Z_T potential key requires R_common, cluster-membership and cluster-roster SHA-256 identities")
        if self.z_t not in (0, 1):
            raise ContractError("direct Z_T potential arm must be 0 or 1")


def build_direct_zt_potential_key(
    *,
    design: DirectZTDesignContract,
    cluster_roster: DirectZTClusterRosterManifest,
    interference_cluster_id: str,
    service_unit_id: str,
    z_t: int,
    target_state: str,
    common_r_fingerprint: str,
    cluster_record: DirectZTInterferenceCluster | None = None,
    roster_prevalidated: bool = False,
) -> DirectZTPotentialKey:
    """Bind a direct potential key to the frozen cluster membership and q_X roster."""
    design.validate()
    if not roster_prevalidated:
        cluster_roster.validate()
    elif cluster_record is None:
        raise ContractError("prevalidated roster fast path requires the exact cluster record")
    if (design.design_id, design.design_version) != (
        cluster_roster.design_id, cluster_roster.design_version
    ):
        raise ContractError("direct potential design differs from the evidence-backed cluster roster")
    if cluster_record is None:
        cluster_by_id = {
            row.interference_cluster_id: row for row in cluster_roster.clusters
        }
        cluster_record = cluster_by_id.get(interference_cluster_id)
    cluster = cluster_record
    if (cluster is None or cluster.interference_cluster_id != interference_cluster_id
            or service_unit_id not in cluster.member_service_unit_ids):
        raise ContractError("direct potential service unit is outside its evidence-backed interference cluster")
    key = DirectZTPotentialKey(
        design_id=design.design_id,
        design_version=design.design_version,
        interference_cluster_id=interference_cluster_id,
        service_unit_id=service_unit_id,
        z_t=z_t,
        target_state=target_state,
        common_r_fingerprint=common_r_fingerprint,
        cluster_membership_digest=cluster.membership_digest,
        cluster_roster_sha256=cluster_roster.cluster_roster_sha256,
    )
    key.validate()
    return key


def evaluate_direct_zt_structural_delta(
    baseline: TransformationalStateSnapshot,
    post: TransformationalStateSnapshot,
    *,
    identity_matches=(),
    evidence_baseline: EvidenceStateSnapshot,
    evidence_post: EvidenceStateSnapshot,
) -> TransformationalDelta:
    """Reuse the shared atom-delta engine under a distinct Z_T potential axis."""
    baseline.validate()
    post.validate()
    if baseline.potential_axis != "Z_T" or post.potential_axis != "Z_T":
        raise ContractError("direct Z_T structural delta requires the Z_T potential axis")
    if baseline.potential_z != post.potential_z:
        raise ContractError("direct Z_T baseline/post snapshots must bind the same potential arm")
    return TransformationalDeltaEngine().evaluate(
        baseline, post, identity_matches=identity_matches,
        evidence_baseline=evidence_baseline, evidence_post=evidence_post,
    )


def build_direct_zt_post_transformational_snapshot(
    baseline: TransformationalStateSnapshot,
    design: DirectZTDesignContract,
    accessibility: DirectZTAccessibilityResult,
    *,
    potential_key: DirectZTPotentialKey,
    post_snapshot_id: str,
) -> TransformationalStateSnapshot:
    """Materialize P_tau-derived T_acc in the canonical U/R/C/X atom snapshot."""
    baseline.validate()
    design.validate()
    accessibility.validate(design)
    potential_key.validate()
    if (potential_key.design_id, potential_key.design_version) != (design.design_id, design.design_version):
        raise ContractError("direct Z_T structural potential belongs to a different design")
    if (baseline.potential_axis, baseline.potential_z, baseline.unit_id, baseline.timepoint) != (
        "Z_T", potential_key.z_t, potential_key.service_unit_id, "BASELINE"
    ):
        raise ContractError("direct Z_T atom snapshot must match the potential key and be BASELINE")
    if (accessibility.interference_cluster_id, accessibility.potential_arm) != (
        potential_key.interference_cluster_id, potential_key.z_t
    ):
        raise ContractError("P_tau/T_acc evidence belongs to a different cluster or potential arm")
    if not post_snapshot_id or post_snapshot_id == baseline.snapshot_id:
        raise ContractError("direct Z_T post atom snapshot requires a new snapshot identity")
    if not accessibility.identified or accessibility.t_acc is None:
        raise ContractError("unresolved P_tau evidence blocks ΔT_acc* atom snapshot construction")
    if not dict(baseline.component_complete)["U"]:
        raise ContractError("U-component completeness is required to materialize direct T_acc membership")
    atoms_by_id = {atom.canonical_id: atom for atom in baseline.atoms}
    if len(atoms_by_id) != len(baseline.atoms):
        raise ContractError("baseline atom identities must be unique")
    for transformation_id in design.u_tau:
        atom = atoms_by_id.get(transformation_id)
        if atom is None or atom.component != "U" or atom.semantic_type != "TRANSFORMATION":
            raise ContractError("baseline U atom catalog must contain every candidate transformation")
        if atom.state != 0:
            raise ContractError("pre-Z candidate transformations must be inaccessible in the baseline U atoms")
    accessible = set(accessibility.t_acc)
    candidate_ids = set(design.u_tau)
    post_atoms = tuple(
        replace(atom, state=(1 if atom.canonical_id in accessible else 0))
        if atom.component == "U" and atom.canonical_id in candidate_ids else atom
        for atom in baseline.atoms
    )
    post = replace(baseline, snapshot_id=post_snapshot_id, timepoint="POST", atoms=post_atoms)
    post.validate()
    return post


@dataclass(frozen=True)
class DirectZTStructuralPotential:
    key: DirectZTPotentialKey
    accessibility: DirectZTAccessibilityResult
    baseline: TransformationalStateSnapshot
    post: TransformationalStateSnapshot
    delta: TransformationalDelta

    def validate(self, design: DirectZTDesignContract) -> None:
        self.key.validate()
        self.accessibility.validate(design)
        if (self.accessibility.interference_cluster_id, self.accessibility.potential_arm) != (
            self.key.interference_cluster_id, self.key.z_t
        ):
            raise ContractError("direct Z_T structural potential has mismatched P_tau identity")
        if (self.accessibility.cluster_membership_digest, self.accessibility.cluster_roster_sha256) != (
            self.key.cluster_membership_digest, self.key.cluster_roster_sha256
        ):
            raise ContractError("direct Z_T structural potential and P_tau evidence bind different cluster rosters")
        for snapshot, timepoint in ((self.baseline, "BASELINE"), (self.post, "POST")):
            snapshot.validate()
            if (snapshot.potential_axis, snapshot.potential_z, snapshot.unit_id, snapshot.timepoint) != (
                "Z_T", self.key.z_t, self.key.service_unit_id, timepoint
            ):
                raise ContractError("direct Z_T structural potential snapshot identity mismatch")
        self.delta.validate()
        if (self.delta.potential_axis, self.delta.potential_z, self.delta.unit_id) != (
            "Z_T", self.key.z_t, self.key.service_unit_id
        ):
            raise ContractError("direct Z_T ΔT_acc* identity differs from its potential key")


def evaluate_direct_zt_structural_potential(
    key: DirectZTPotentialKey,
    design: DirectZTDesignContract,
    accessibility: DirectZTAccessibilityResult,
    baseline: TransformationalStateSnapshot,
    *,
    post_snapshot_id: str,
    identity_matches: Sequence[StructuralIdentityMatch] = (),
    evidence_baseline: EvidenceStateSnapshot,
    evidence_post: EvidenceStateSnapshot,
) -> DirectZTStructuralPotential:
    """Complete the P_tau → T_acc → ΔT_acc* structural first-stage path."""
    post = build_direct_zt_post_transformational_snapshot(
        baseline, design, accessibility,
        potential_key=key, post_snapshot_id=post_snapshot_id,
    )
    delta = evaluate_direct_zt_structural_delta(
        baseline, post, identity_matches=identity_matches,
        evidence_baseline=evidence_baseline, evidence_post=evidence_post,
    )
    potential = DirectZTStructuralPotential(key, accessibility, baseline, post, delta)
    potential.validate(design)
    return potential


@dataclass(frozen=True)
class DirectZTReachPotential:
    key: DirectZTPotentialKey
    snapshot_id: str
    reach: ReachabilityResult
    snapshot: StructuralSnapshot

    def validate(self, snapshot: StructuralSnapshot) -> None:
        self.key.validate()
        snapshot.validate()
        self.snapshot.validate()
        if snapshot != self.snapshot:
            raise ContractError("direct Z_T Reach validation snapshot differs from its retained source snapshot")
        if snapshot.potential_axis != "Z_T" or snapshot.potential_z != self.key.z_t:
            raise ContractError("direct Z_T Reach snapshot does not match its potential key")
        if snapshot.unit_id != self.key.service_unit_id or snapshot.snapshot_id != self.snapshot_id:
            raise ContractError("direct Z_T Reach snapshot identity differs from potential key")
        self.reach.validate()
        if self.reach.snapshot_id != snapshot.snapshot_id:
            raise ContractError("direct Z_T Reach result belongs to a different structural snapshot")
        if self.key.target_state not in dict(self.reach.target_states):
            raise ContractError("direct Z_T Reach result omits the potential key target")


def evaluate_direct_zt_reach(
    key: DirectZTPotentialKey,
    snapshot: StructuralSnapshot,
    routes: Sequence[StructuralRoute],
    *,
    enumeration_complete: bool,
    search_truncated: bool = False,
    target_states: Sequence[str] = (),
) -> DirectZTReachPotential:
    """Evaluate direct-Z_T Reach using the shared structural route engine."""
    key.validate()
    snapshot.validate()
    if snapshot.potential_axis != "Z_T" or snapshot.potential_z != key.z_t:
        raise ContractError("direct Z_T Reach requires a matching Z_T structural snapshot")
    if snapshot.unit_id != key.service_unit_id:
        raise ContractError("direct Z_T Reach service-unit identity mismatch")
    result = StructuralReachabilityEngine().evaluate(
        snapshot, routes, enumeration_complete=enumeration_complete,
        search_truncated=search_truncated, target_states=target_states,
    )
    potential = DirectZTReachPotential(key, snapshot.snapshot_id, result, snapshot)
    potential.validate(snapshot)
    return potential


@dataclass(frozen=True)
class DirectZTTrajectoryGenerationConfig:
    """Direct-Z_T-specific trajectory settings and common-randomness namespace."""

    config_id: str
    config_version: str
    randomization_namespace: str
    randomization_salt: str
    selection_probability_by_target: tuple[tuple[str, float], ...]
    route_selection_weight: tuple[tuple[str, float], ...]
    route_execution_probability: tuple[tuple[str, float], ...]
    step_execution_probability: tuple[tuple[str, float], ...]

    def validate(self, reach_config: D2ReachGenerationConfig, design_id: str) -> None:
        if not all((self.config_id, self.config_version, self.randomization_namespace,
                    self.randomization_salt)):
            raise ContractError("direct Z_T trajectory config identity and randomness namespace are mandatory")
        if self.randomization_namespace != f"C10S-DIRECT-ZT:{design_id}:R_COMMON":
            raise ContractError("direct Z_T trajectories require their own design-specific R_common namespace")
        for rows, label in (
            (self.selection_probability_by_target, "selection probability"),
            (self.route_selection_weight, "route selection weight"),
            (self.route_execution_probability, "route execution probability"),
            (self.step_execution_probability, "step execution probability"),
        ):
            keys = [key for key, _ in rows]
            if len(keys) != len(set(keys)) or any(not key for key in keys):
                raise ContractError(f"direct Z_T {label} keys must be nonempty and unique")
            if any(not math.isfinite(value) for _, value in rows):
                raise ContractError(f"direct Z_T {label} values must be finite")
        selection = dict(self.selection_probability_by_target)
        weights = dict(self.route_selection_weight)
        route_exec = dict(self.route_execution_probability)
        step_exec = dict(self.step_execution_probability)
        if set(selection) != set(reach_config.target_states):
            raise ContractError("direct Z_T selection probabilities must cover the exact target universe")
        if any(not 0 <= value <= 1 for value in selection.values()):
            raise ContractError("direct Z_T selection probabilities must lie in [0,1]")
        route_ids = {route.route_id for route in reach_config.route_templates}
        if set(weights) != route_ids or set(route_exec) != route_ids:
            raise ContractError("direct Z_T route weights/execution probabilities must cover exact route catalog")
        if any(value <= 0 for value in weights.values()):
            raise ContractError("direct Z_T route weights must be positive")
        if any(not 0 <= value <= 1 for value in route_exec.values()):
            raise ContractError("direct Z_T route execution probabilities must lie in [0,1]")
        step_ids = {
            step.transformation_id
            for route in reach_config.route_templates for step in route.steps
        }
        if set(step_exec) != step_ids or any(not 0 <= value <= 1 for value in step_exec.values()):
            raise ContractError("direct Z_T step execution probabilities must cover exact steps in [0,1]")


def build_direct_zt_post_structural_snapshot(
    baseline: StructuralSnapshot,
    design: DirectZTDesignContract,
    accessibility: DirectZTAccessibilityResult,
    *,
    potential_key: DirectZTPotentialKey,
    post_snapshot_id: str,
) -> StructuralSnapshot:
    """Project identified P_tau membership into only the accessibility field."""
    baseline.validate()
    design.validate()
    accessibility.validate(design)
    potential_key.validate()
    if (potential_key.design_id, potential_key.design_version) != (design.design_id, design.design_version):
        raise ContractError("direct Z_T structural key belongs to a different design")
    if (baseline.potential_axis, baseline.potential_z, baseline.unit_id) != (
        "Z_T", potential_key.z_t, potential_key.service_unit_id
    ):
        raise ContractError("direct Z_T post-snapshot requires a matching baseline arm and service unit")
    if (accessibility.interference_cluster_id, accessibility.potential_arm) != (
        potential_key.interference_cluster_id, potential_key.z_t
    ):
        raise ContractError("direct Z_T accessibility evidence belongs to a different cluster or potential arm")
    if potential_key.target_state == "" or not post_snapshot_id or post_snapshot_id == baseline.snapshot_id:
        raise ContractError("direct Z_T post-snapshot requires arm 0/1 and a new snapshot identity")
    if not accessibility.identified or accessibility.t_acc is None:
        raise ContractError("unresolved P_tau evidence blocks structural accessibility snapshot construction")
    transformations = {row.transformation_id: row for row in baseline.transformations}
    if not set(design.u_tau).issubset(transformations):
        raise ContractError("baseline structural catalog omits a member of bounded U_tau")
    if any(transformations[item].accessible_state != 0 for item in design.u_tau):
        raise ContractError("pre-Z focal transformations must be structurally inaccessible in the baseline")
    accessible = set(accessibility.t_acc)
    post_rows = tuple(
        replace(
            row,
            snapshot_id=post_snapshot_id,
            accessible_state=(1 if row.transformation_id in accessible else 0),
        ) if row.transformation_id in design.u_tau
        else replace(row, snapshot_id=post_snapshot_id)
        for row in baseline.transformations
    )
    post = replace(
        baseline,
        snapshot_id=post_snapshot_id,
        transformations=post_rows,
    )
    post.validate()
    return post


def evaluate_direct_zt_trajectory(
    *,
    key: DirectZTPotentialKey,
    reach_potential: DirectZTReachPotential,
    snapshot: StructuralSnapshot,
    reach_config: D2ReachGenerationConfig,
    trajectory_config: DirectZTTrajectoryGenerationConfig,
    seed_commitment_sha256: str,
) -> DirectZTTrajectoryPotential:
    """Generate a Z_T trajectory using paired common draws, without implying execution."""
    key.validate()
    reach_potential.validate(snapshot)
    reach_config.validate()
    trajectory_config.validate(reach_config, key.design_id)
    if not _is_sha256(seed_commitment_sha256):
        raise ContractError("direct Z_T trajectory requires a lowercase SHA-256 seed commitment")
    if reach_potential.key != key:
        raise ContractError("direct Z_T Reach and trajectory potential keys differ")
    if set(dict(reach_potential.reach.target_states)) != set(reach_config.target_states):
        raise ContractError("direct Z_T Reach target universe differs from trajectory route config")
    target = key.target_state
    if target not in reach_config.target_states:
        raise ContractError("direct Z_T trajectory target is outside the frozen route universe")

    selection_probability = dict(trajectory_config.selection_probability_by_target)
    route_weights = dict(trajectory_config.route_selection_weight)
    route_execution = dict(trajectory_config.route_execution_probability)
    step_execution = dict(trajectory_config.step_execution_probability)
    target_reach = dict(reach_potential.reach.target_states)[target]
    candidates = [
        row for row in reach_potential.reach.route_evaluations
        if row.target_state == target
    ]
    confirmed = [row for row in candidates if row.route_state == 1]
    unknown = [row for row in candidates if row.route_state == "?"]
    common = (
        key.design_id, trajectory_config.randomization_namespace,
        trajectory_config.randomization_salt, key.common_r_fingerprint,
        key.interference_cluster_id, key.service_unit_id, target,
    )
    if confirmed:
        total_weight = sum(route_weights[row.route_id] for row in confirmed)
        draw = _dgp_uniform(seed_commitment_sha256, *common, "selection-route")
        cumulative = 0.0
        selected = confirmed[-1]
        for candidate in sorted(confirmed, key=lambda row: row.route_id):
            cumulative += route_weights[candidate.route_id] / total_weight
            if draw < cumulative:
                selected = candidate
                break
        selected_flag = (
            _dgp_uniform(seed_commitment_sha256, *common, "selection")
            < selection_probability[target]
        )
        if not selected_flag:
            result = DirectZTTrajectoryPotential(
                key.design_id, key.design_version, key.interference_cluster_id,
                key.cluster_membership_digest, key.cluster_roster_sha256,
                key.service_unit_id, key.z_t, target, key.common_r_fingerprint,
                target_reach, 0, None, 0, "NOT_SELECTED",
            )
        else:
            route_template = next(
                route for route in reach_config.route_templates
                if route.route_id == selected.route_id
            )
            if _dgp_uniform(
                seed_commitment_sha256, *common, selected.route_id, "route-execution"
            ) >= route_execution[selected.route_id]:
                result = DirectZTTrajectoryPotential(
                    key.design_id, key.design_version, key.interference_cluster_id,
                    key.cluster_membership_digest, key.cluster_roster_sha256,
                    key.service_unit_id, key.z_t, target, key.common_r_fingerprint, target_reach, 1,
                    selected.route_id, 0, "EXECUTION_FAILED",
                )
            else:
                executed = []
                failed = False
                for index, step in enumerate(route_template.steps):
                    success = _dgp_uniform(
                        seed_commitment_sha256, *common, selected.route_id, index,
                        step.transformation_id, "step-execution",
                    ) < step_execution[step.transformation_id]
                    if not success:
                        failed = True
                        break
                    executed.append(step.transformation_id)
                if failed:
                    status = "PARTIAL" if executed else "EXECUTION_FAILED"
                    execution_state = 0
                else:
                    status = "COMPLETED"
                    execution_state = 1
                result = DirectZTTrajectoryPotential(
                    key.design_id, key.design_version, key.interference_cluster_id,
                    key.cluster_membership_digest, key.cluster_roster_sha256,
                    key.service_unit_id, key.z_t, target, key.common_r_fingerprint,
                    target_reach, 1, selected.route_id, execution_state, status,
                )
    elif target_reach == 0 and not unknown:
        result = DirectZTTrajectoryPotential(
            key.design_id, key.design_version, key.interference_cluster_id,
            key.cluster_membership_digest, key.cluster_roster_sha256,
            key.service_unit_id, key.z_t, target, key.common_r_fingerprint, 0, 0, None, 0, "NOT_REACHABLE",
        )
    elif target_reach == "?":
        result = DirectZTTrajectoryPotential(
            key.design_id, key.design_version, key.interference_cluster_id,
            key.cluster_membership_digest, key.cluster_roster_sha256,
            key.service_unit_id, key.z_t, target, key.common_r_fingerprint,
            "?", "?", None, "?", "UNKNOWN",
        )
    else:
        raise ContractError("Reach=1 requires at least one confirmed direct Z_T route")
    result.validate()
    return result
