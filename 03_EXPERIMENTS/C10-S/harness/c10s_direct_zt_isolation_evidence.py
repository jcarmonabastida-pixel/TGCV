"""Evidence-backed validation for direct-Z_T interference-cluster rosters.

Technical verifier only: it never creates rosters, assignments, seed material,
calibration data or scientific outcomes.
"""
from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime, timezone
import hashlib, hmac, json
from typing import Mapping
from c10s_synthetic_components import ContractError, digest

SCHEMA = "TGCV-C10S-ISOLATION-EVIDENCE-v2"
DGP_GRAPH_SCHEMA = "TGCV-C10S-DGP-INTERFERENCE-GRAPH-v2"
_COVERAGE = frozenset({"COMPLETE", "PARTIAL", "NONE"})
_RESOURCE_EDGE_TYPES = frozenset({"ALLOCATES_RESOURCE", "USES_RESOURCE", "CONSUMES_RESOURCE", "USES_OPPORTUNITY"})
_RESOURCE_NODE_TYPES = frozenset({"RESOURCE", "QUEUE", "OPERATOR", "AGENT", "CHANNEL", "MUTABLE_STATE", "DEPLOYMENT_OPPORTUNITY"})


@dataclass(frozen=True)
class DGPInterferenceNode:
    node_id: str
    node_type: str
    service_unit_id: str | None = None
    resource_class: str | None = None
    interference_relevant: bool | None = None
    rivality: bool | None = None
    opportunity_id: str | None = None
    created_at: str | None = None


@dataclass(frozen=True)
class DGPInterferenceEdge:
    edge_id: str
    source_node_id: str
    target_node_id: str
    relation_type: str
    resource_allocation: bool = False
    interference_potential: bool | None = None
    active_from: str | None = None
    active_until: str | None = None


@dataclass(frozen=True)
class DGPInterferenceRoute:
    route_id: str
    node_path: tuple[str, ...]
    edge_ids: tuple[str, ...]
    interference_potential: bool | None
    active_from: str
    active_until: str


@dataclass(frozen=True)
class DGPInterferenceGraphManifest:
    schema: str
    world_id: str
    world_version: str
    dgp_id: str
    dgp_version: str
    service_unit_ids: tuple[str, ...]
    q_x_support_sha256: str
    declared_at: str
    baseline_snapshot_id: str
    baseline_snapshot_at: str
    randomization_at: str
    interference_window_start: str
    interference_window_end: str
    node_coverage: str
    edge_coverage: str
    resource_coverage: str
    transmission_coverage: str
    temporal_coverage: str
    route_coverage: str
    nodes: tuple[DGPInterferenceNode, ...]
    edges: tuple[DGPInterferenceEdge, ...]
    routes: tuple[DGPInterferenceRoute, ...]

    def validate(self) -> None:
        if self.schema != DGP_GRAPH_SCHEMA:
            raise ContractError("unsupported DGP interference graph schema")
        if not all((self.world_id, self.world_version, self.dgp_id, self.dgp_version,
                    self.baseline_snapshot_id)):
            raise ContractError("DGP graph must bind world, DGP and baseline snapshot identities")
        if (not self.service_unit_ids
                or tuple(sorted(set(self.service_unit_ids))) != self.service_unit_ids):
            raise ContractError("DGP graph service-unit support must be nonempty, unique and sorted")
        if len(self.q_x_support_sha256) != 64:
            raise ContractError("DGP graph requires exact q_X support SHA-256")
        try:
            int(self.q_x_support_sha256, 16)
        except ValueError as exc:
            raise ContractError("DGP graph q_X support digest must be hexadecimal") from exc
        for label, value in (
            ("node", self.node_coverage), ("edge", self.edge_coverage),
            ("resource", self.resource_coverage), ("transmission", self.transmission_coverage),
            ("temporal", self.temporal_coverage), ("route", self.route_coverage),
        ):
            if value not in _COVERAGE:
                raise ContractError(f"invalid {label} coverage state")
        node_ids = tuple(row.node_id for row in self.nodes)
        edge_ids = tuple(row.edge_id for row in self.edges)
        if not node_ids or len(node_ids) != len(set(node_ids)):
            raise ContractError("DGP graph node IDs must be nonempty and unique")
        if len(edge_ids) != len(set(edge_ids)):
            raise ContractError("DGP graph edge IDs must be unique")
        route_ids = tuple(row.route_id for row in self.routes)
        if len(route_ids) != len(set(route_ids)):
            raise ContractError("DGP graph route IDs must be unique")
        nodes = {row.node_id: row for row in self.nodes}
        unit_nodes = [row for row in self.nodes if row.node_type == "LOGICAL_SERVICE_UNIT"]
        unit_ids = tuple(sorted(row.service_unit_id or "" for row in unit_nodes))
        if unit_ids != self.service_unit_ids:
            raise ContractError("DGP graph must contain exactly one logical service-unit node per q_X unit")
        for node in self.nodes:
            if not node.node_id or not node.node_type:
                raise ContractError("DGP graph nodes require identity and type")
            if node.node_type == "LOGICAL_SERVICE_UNIT":
                if not node.service_unit_id or node.resource_class is not None:
                    raise ContractError("logical service-unit node fields are malformed")
            elif node.service_unit_id is not None:
                raise ContractError("non-service-unit graph nodes cannot claim a service-unit identity")
            if node.node_type in _RESOURCE_NODE_TYPES and not node.resource_class:
                raise ContractError("resource-bearing DGP graph nodes require resource_class")
            if node.node_type == "DEPLOYMENT_OPPORTUNITY":
                if not node.opportunity_id or not node.created_at:
                    raise ContractError("deployment opportunity requires identity and creation time")
                if node.interference_relevant is not True or node.rivality is not True:
                    raise ContractError("deployment opportunity must be explicitly mutable/rival for assignment clustering")
        for edge in self.edges:
            if (not edge.edge_id or edge.source_node_id not in nodes
                    or edge.target_node_id not in nodes or edge.source_node_id == edge.target_node_id
                    or not edge.relation_type or not edge.active_from or not edge.active_until):
                raise ContractError("DGP graph edge endpoints, identity and active window are required")
            if _graph_time(edge.active_from) >= _graph_time(edge.active_until):
                raise ContractError("DGP graph edge active window must have positive duration")
            source, target = nodes[edge.source_node_id], nodes[edge.target_node_id]
            if edge.resource_allocation:
                if edge.relation_type not in _RESOURCE_EDGE_TYPES:
                    raise ContractError("resource-allocation edge uses an undeclared relation type")
                if edge.interference_potential is not None:
                    raise ContractError("resource-allocation edge interference is derived from its resource node")
                if not (
                    (source.node_type == "LOGICAL_SERVICE_UNIT" and target.node_type in _RESOURCE_NODE_TYPES)
                    or (target.node_type == "LOGICAL_SERVICE_UNIT" and source.node_type in _RESOURCE_NODE_TYPES)
                ):
                    raise ContractError("resource-allocation edge must join a service unit and a resource node")
            elif edge.interference_potential not in (True, False, None):
                raise ContractError("transmission edge requires explicit TRUE/FALSE/UNKNOWN state")
        edge_by_id = {row.edge_id: row for row in self.edges}
        for route in self.routes:
            if (not route.route_id or len(route.node_path) < 2
                    or len(route.edge_ids) != len(route.node_path) - 1
                    or any(node_id not in nodes for node_id in route.node_path)
                    or any(edge_id not in edge_by_id for edge_id in route.edge_ids)
                    or not route.active_from or not route.active_until):
                raise ContractError("DGP graph route must bind a complete ordered node/edge path and active window")
            if _graph_time(route.active_from) >= _graph_time(route.active_until):
                raise ContractError("DGP graph route active window must have positive duration")
            for index, edge_id in enumerate(route.edge_ids):
                edge = edge_by_id[edge_id]
                if (edge.source_node_id, edge.target_node_id) != (
                    route.node_path[index], route.node_path[index + 1]
                ):
                    raise ContractError("DGP graph route edge sequence does not match its ordered node path")


@dataclass(frozen=True)
class DGPDerivedInterferenceCluster:
    member_service_unit_ids: tuple[str, ...]
    opportunity_id: str
    resource_ids: tuple[str, ...]
    interference_resource_ids: tuple[str, ...]
    resource_manifest_sha256: str


@dataclass(frozen=True)
class DGPInterferencePartition:
    status: str
    clusters: tuple[DGPDerivedInterferenceCluster, ...]
    graph_sha256: str
    resource_allocation_manifest_sha256: str
    q_x_support_sha256: str
    reason_codes: tuple[str, ...]
    verification_scope: str = "DGP_DECLARED_GRAPH_ONLY_NOT_HARNESS_FIDELITY"


def _graph_time(value: str) -> datetime:
    try:
        result = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except (TypeError, ValueError) as exc:
        raise ContractError("DGP graph times must be ISO-8601 with timezone") from exc
    if result.tzinfo is None:
        raise ContractError("DGP graph times must include timezone")
    return result.astimezone(timezone.utc)


def _graph_resource_payload(nodes, edges):
    return (
        tuple(sorted((row for row in nodes if row.node_type in _RESOURCE_NODE_TYPES), key=lambda x: x.node_id)),
        tuple(sorted((row for row in edges if row.resource_allocation), key=lambda x: x.edge_id)),
    )


def derive_dgp_interference_partition(graph: DGPInterferenceGraphManifest) -> DGPInterferencePartition:
    """Derive conservative interference components from a versioned DGP/U_G graph projection.

    This validates the declared graph and derives a partition; it does not prove
    that the executable Generator materializes every declared dependency.
    """
    graph.validate()
    reasons = []
    coverage = (
        graph.node_coverage, graph.edge_coverage, graph.resource_coverage,
        graph.transmission_coverage, graph.temporal_coverage, graph.route_coverage,
    )
    if any(value != "COMPLETE" for value in coverage):
        return DGPInterferencePartition(
            "UNRESOLVED", (), digest(graph), digest(_graph_resource_payload(graph.nodes, graph.edges)),
            graph.q_x_support_sha256, ("DGP_GRAPH_COVERAGE_INCOMPLETE",),
        )
    declared_at = _graph_time(graph.declared_at)
    baseline_at = _graph_time(graph.baseline_snapshot_at)
    randomization_at = _graph_time(graph.randomization_at)
    window_start = _graph_time(graph.interference_window_start)
    window_end = _graph_time(graph.interference_window_end)
    if not (declared_at <= baseline_at < randomization_at <= window_start < window_end):
        raise ContractError("DGP graph declaration, baseline, randomization and interference-window order is invalid")
    window_start = _graph_time(graph.interference_window_start)
    window_end = _graph_time(graph.interference_window_end)
    active_edges = tuple(
        edge for edge in graph.edges
        if _graph_time(edge.active_from or "") < window_end
        and _graph_time(edge.active_until or "") > window_start
    )
    nodes = {row.node_id: row for row in graph.nodes}
    unit_node_by_id = {
        row.service_unit_id: row.node_id for row in graph.nodes
        if row.node_type == "LOGICAL_SERVICE_UNIT"
    }
    parent = {node_id: node_id for node_id in nodes}

    def find(item):
        while parent[item] != item:
            parent[item] = parent[parent[item]]
            item = parent[item]
        return item

    def union(left, right):
        a, b = find(left), find(right)
        if a != b:
            parent[max(a, b)] = min(a, b)

    allocation_edges = [row for row in active_edges if row.resource_allocation]
    resource_members = {}
    for edge in allocation_edges:
        source, target = nodes[edge.source_node_id], nodes[edge.target_node_id]
        unit_node = source if source.node_type == "LOGICAL_SERVICE_UNIT" else target
        resource_node = target if unit_node is source else source
        resource_members.setdefault(resource_node.node_id, set()).add(unit_node.service_unit_id)

    for node_id, member_ids in resource_members.items():
        node = nodes[node_id]
        if node.node_type == "DEPLOYMENT_OPPORTUNITY":
            created = _graph_time(node.created_at or "")
            if created > baseline_at or created >= randomization_at:
                raise ContractError("deployment opportunity was not demonstrably pre-existing at baseline")
        if len(member_ids) > 1:
            if node.interference_relevant is None or node.rivality is None:
                return DGPInterferencePartition(
                    "UNRESOLVED", (), digest(graph), digest(_graph_resource_payload(graph.nodes, graph.edges)),
                    graph.q_x_support_sha256, ("SHARED_RESOURCE_RIVALITY_OR_MUTABILITY_UNKNOWN",),
                )
            if node.interference_relevant or node.rivality:
                for unit_id in sorted(member_ids):
                    union(unit_node_by_id[unit_id], node_id)

    for edge in active_edges:
        if edge.resource_allocation:
            continue
        if edge.interference_potential is None:
            return DGPInterferencePartition(
                "UNRESOLVED", (), digest(graph), digest(_graph_resource_payload(graph.nodes, graph.edges)),
                graph.q_x_support_sha256, ("TRANSMISSION_EDGE_UNRESOLVED",),
            )
        if edge.interference_potential:
            union(edge.source_node_id, edge.target_node_id)

    active_routes = tuple(
        route for route in graph.routes
        if _graph_time(route.active_from) < window_end
        and _graph_time(route.active_until) > window_start
    )
    for route in active_routes:
        if route.interference_potential is None:
            return DGPInterferencePartition(
                "UNRESOLVED", (), digest(graph), digest(_graph_resource_payload(graph.nodes, graph.edges)),
                graph.q_x_support_sha256, ("TRANSMISSION_ROUTE_UNRESOLVED",),
            )
        if route.interference_potential:
            for node_id in route.node_path[1:]:
                union(route.node_path[0], node_id)

    members_by_component = {}
    component_by_unit = {}
    for unit_id, node_id in unit_node_by_id.items():
        component_id = find(node_id)
        members_by_component.setdefault(component_id, []).append(unit_id)
        component_by_unit[unit_id] = component_id
    components = sorted(
        (tuple(sorted(values)) for values in members_by_component.values()),
        key=lambda values: values,
    )

    # Index resource and allocation-edge membership once. The previous
    # component-by-component full scans were O(C * (R + E)) and dominated
    # large populations despite the partition itself being near-linear.
    resources_by_component = {}
    for resource_node_id, associated in resource_members.items():
        for unit_id in associated:
            component_id = component_by_unit.get(unit_id)
            if component_id is not None:
                resources_by_component.setdefault(component_id, set()).add(resource_node_id)

    allocation_edges_by_component = {}
    for edge in allocation_edges:
        source = nodes[edge.source_node_id]
        unit_node = source if source.node_type == "LOGICAL_SERVICE_UNIT" else nodes[edge.target_node_id]
        component_id = component_by_unit.get(unit_node.service_unit_id)
        if component_id is not None:
            allocation_edges_by_component.setdefault(component_id, []).append(edge)

    result_clusters = []
    for members in components:
        component_id = component_by_unit[members[0]]
        resources = resources_by_component.get(component_id, set())
        opportunities = [
            nodes[resource_node_id].opportunity_id
            for resource_node_id in resources
            if nodes[resource_node_id].node_type == "DEPLOYMENT_OPPORTUNITY"
        ]
        if len(opportunities) != 1:
            return DGPInterferencePartition(
                "UNRESOLVED", (), digest(graph), digest(_graph_resource_payload(graph.nodes, graph.edges)),
                graph.q_x_support_sha256, ("CLUSTER_MUST_BIND_EXACTLY_ONE_PREEXISTING_OPPORTUNITY",),
            )
        interference_resources = {
            resource_node_id for resource_node_id in resources
            if nodes[resource_node_id].interference_relevant or nodes[resource_node_id].rivality
        }
        cluster_edges = allocation_edges_by_component.get(component_id, ())
        cluster_nodes = tuple(sorted((nodes[item] for item in resources), key=lambda x: x.node_id))
        cluster_edge_payload = tuple(sorted(cluster_edges, key=lambda x: x.edge_id))
        cluster_digest = digest((cluster_nodes, cluster_edge_payload))
        result_clusters.append(DGPDerivedInterferenceCluster(
            members, opportunities[0], tuple(sorted(resources)),
            tuple(sorted(interference_resources)), cluster_digest,
        ))
    resource_payload = _graph_resource_payload(graph.nodes, graph.edges)
    return DGPInterferencePartition(
        "DGP_GRAPH_PARTITION_DERIVED", tuple(result_clusters), digest(graph),
        digest(resource_payload), graph.q_x_support_sha256, tuple(reasons),
    )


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
    dgp_graph_manifest_sha256: str | None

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
        doc.get("resource_manifest_sha256"), tuple(sorted(cluster_ids)), doc.get("q_x_support_sha256"),
        doc.get("dgp_graph_manifest_sha256"))

def verify_direct_zt_roster_isolation(roster: DirectZTClusterRosterManifest, *,
    evidence_by_ref: Mapping[str, bytes], trusted_issuers: Mapping[str, frozenset[str]],
    issuer_hmac_keys: Mapping[str, bytes], as_of: datetime,
    dgp_graph_manifest: DGPInterferenceGraphManifest,
) -> IsolationVerificationReport:
    """Verify provenance, authentication, content, scope, time and resource separation.

    The issuer keyring must arrive through a trusted configuration channel, not
    inside the evidence. Synthetic fixture keys are never production trust anchors.
    """
    roster.validate()
    partition = derive_dgp_interference_partition(dgp_graph_manifest)
    if partition.status != "DGP_GRAPH_PARTITION_DERIVED":
        raise ContractError("DGP graph partition is unresolved; assignment must fail closed")
    if (dgp_graph_manifest.world_id != roster.world_id
            or dgp_graph_manifest.world_version != roster.world_version
            or dgp_graph_manifest.dgp_id != roster.dgp_id
            or dgp_graph_manifest.dgp_version != roster.dgp_version
            or dgp_graph_manifest.service_unit_ids != roster.service_unit_ids
            or dgp_graph_manifest.q_x_support_sha256 != roster.q_x_support_sha256):
        raise ContractError("DGP graph world identity or q_X support does not match the cluster roster")
    if (partition.graph_sha256 != roster.dgp_graph_manifest_sha256
            or partition.resource_allocation_manifest_sha256 != roster.resource_allocation_manifest_sha256):
        raise ContractError("DGP graph or resource-allocation manifest digest does not match the cluster roster")
    derived_by_members = {row.member_service_unit_ids: row for row in partition.clusters}
    if len(derived_by_members) != len(partition.clusters):
        raise ContractError("DGP graph produced duplicate interference components")
    for cluster in roster.clusters:
        derived = derived_by_members.get(cluster.member_service_unit_ids)
        if derived is None or derived.opportunity_id != cluster.opportunity_id:
            raise ContractError("roster cluster membership/opportunity differs from DGP-derived partition")
        if derived.resource_manifest_sha256 != cluster.resource_manifest_sha256:
            raise ContractError("cluster resource-manifest digest differs from DGP-derived resources")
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
        if opportunity.resource_manifest_sha256 != cluster.resource_manifest_sha256:
            raise ContractError("opportunity evidence resource-manifest digest does not match cluster record")
        if not {"PREEXISTING_OPPORTUNITY", "OWNER_EXCLUSIVE_TO_CLUSTER"}.issubset(opportunity.claims):
            raise ContractError("pre-existing and exclusive opportunity claims are required")
        declared_resources = set(membership.resource_ids) | set(opportunity.resource_ids)
        if declared_resources != set(derived_by_members[cluster.member_service_unit_ids].resource_ids):
            raise ContractError("signed resource inventory does not match the DGP-derived cluster resource inventory")
        resources_by_cluster[cluster.interference_cluster_id] = set(
            derived_by_members[cluster.member_service_unit_ids].interference_resource_ids
        )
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
    if isolation.dgp_graph_manifest_sha256 != roster.dgp_graph_manifest_sha256:
        raise ContractError("cross-cluster evidence does not bind the exact DGP graph manifest digest")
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
    return IsolationVerificationReport(
        "DGP_GRAPH_PARTITION_AND_SIGNED_DECLARATIONS_MATCHED",
        tuple(sorted(set(checked))), len(roster.clusters), (),
        "DGP_DECLARED_GRAPH_PLUS_AUTHENTICATED_DECLARATIONS_ONLY; GENERATOR_HARNESS_FIDELITY_NOT_ESTABLISHED",
    )
