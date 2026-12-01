"""Cache-backed g_A evidence adapter that preserves the frozen C10-S pipeline."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Mapping

from c10s_synthetic_components import ContractError, digest


@dataclass(frozen=True)
class AccessibilityAugmentedWorldResult:
    """Read-only adapter: original theta_A result plus its exact cached g_A objects."""
    base_result: object
    g_a_structural_potentials: tuple
    g_a_reach_potentials: tuple
    g_a_trajectory_potentials: tuple
    g_a_structural_mapping_id: str
    g_a_structural_mapping_version: str
    g_a_direct_path_rule_ids: tuple[str, ...]
    g_a_mapping_targets: tuple[tuple[str, str, str, str], ...]
    g_a_mapping_vector_indices: tuple[int, ...]
    g_a_accessibility_sha256: str

    @property
    def world(self):
        return self.base_result.world

    @property
    def theta_a_truth(self):
        return self.base_result.theta_a_truth

    def validate(self) -> None:
        if not self.g_a_accessibility_sha256:
            if any((self.g_a_structural_potentials, self.g_a_reach_potentials,
                    self.g_a_trajectory_potentials)):
                raise ContractError("incomplete accessibility bundle must fail closed")
            return
        truth_bundle = self.theta_a_truth
        truth_bundle.validate()
        world = self.world
        if (truth_bundle.world_id, truth_bundle.world_version,
                truth_bundle.dgp_id, truth_bundle.dgp_version) != (
            world.world_id, world.world_version, world.dgp_id, world.dgp_version,
        ):
            raise ContractError("accessibility bundle world/DGP identity differs from theta_A result")
        structural = dict(self.g_a_structural_potentials)
        reach = dict(self.g_a_reach_potentials)
        trajectories = dict(self.g_a_trajectory_potentials)
        if any(key != (row.history_ref, row.vector_sha256, row.r_common_fingerprint)
               for key, row in structural.items()):
            raise ContractError("accessibility structural potential is stored under a mismatched history/vector/common-R key")
        if any(key != (row.history_ref, row.vector_sha256, row.r_common_fingerprint)
               for key, row in reach.items()):
            raise ContractError("accessibility Reach potential is stored under a mismatched history/vector/common-R key")
        if any(key != (row.history_ref, row.vector_sha256, row.r_common_fingerprint, row.target_state)
               for key, row in trajectories.items()):
            raise ContractError("accessibility trajectory is stored under a mismatched history/vector/common-R/target key")
        if not structural or set(structural) != set(reach):
            raise ContractError("accessibility bundle structural/Reach supports differ or are empty")
        expected_trajectory_keys = {
            (key[0], key[1], key[2], target)
            for key, row in reach.items()
            for target, _ in row.post.target_states
        }
        if set(trajectories) != expected_trajectory_keys:
            raise ContractError("accessibility bundle trajectory support differs from exact Reach targets")
        mapping_ids = {row.mapping_id for row in structural.values()}
        mapping_versions = {row.mapping_version for row in structural.values()}
        if mapping_ids != {self.g_a_structural_mapping_id} or mapping_versions != {
            self.g_a_structural_mapping_version
        }:
            raise ContractError("accessibility bundle mapping identity is inconsistent")
        if (not self.g_a_mapping_vector_indices
                or len(set(self.g_a_mapping_vector_indices)) != len(self.g_a_mapping_vector_indices)
                or any(type(index) is not int or index not in range(4)
                       for index in self.g_a_mapping_vector_indices)):
            raise ContractError("accessibility bundle mapping vector indices are invalid or incomplete")
        expected_sha = digest((
            world.world_id, world.world_version, world.dgp_id, world.dgp_version,
            digest(world.q_x), self.g_a_structural_mapping_id,
            self.g_a_structural_mapping_version,
            tuple(sorted({row.mapping_sha256 for row in structural.values()})),
            self.g_a_structural_potentials, self.g_a_reach_potentials,
            self.g_a_trajectory_potentials,
            tuple(sorted(self.g_a_direct_path_rule_ids)),
            tuple(sorted(self.g_a_mapping_targets)),
            self.g_a_mapping_vector_indices,
        ))
        if self.g_a_accessibility_sha256 != expected_sha:
            raise ContractError("accessibility bundle content hash is invalid")


def build_accessibility_evidence_bundle(
    complete_world_result,
    fixture: Mapping[str, object],
    static_component_cache: dict,
) -> AccessibilityAugmentedWorldResult:
    """Attach the exact objects already built by the frozen pipeline cache.

    No structural, Reach or trajectory potential is regenerated. If the
    exact cache entry or target support is unavailable, the adapter contains
    no bundle and downstream adjudication must abstain.
    """
    world = complete_world_result.world
    functional_config = fixture["functional_config"]
    trajectory_rules_declared = any(
        rule.source == "TRAJECTORY" and rule.trajectory_axis == "G_A"
        for rule in functional_config.rules
    )
    mapping_id = fixture.get("g_a_structural_mapping_id") or "MISSING-GA-MAPPING"
    mapping_version = fixture.get("g_a_structural_mapping_version") or "MISSING-GA-MAPPING-VERSION"
    direct_path_ids = tuple(sorted(
        rule.rule_id for rule in functional_config.rules if rule.source == "G_A"
    ))
    mapping_targets = tuple(sorted(
        (rule.atom.component, rule.atom.semantic_type, rule.atom.canonical_id, rule.action)
        for rule in fixture["g_a_structural_rules"]
    ))
    mapping_vector_indices = tuple(sorted({
        index
        for rule in fixture["g_a_structural_rules"]
        for index, _value in rule.vector_predicates
    }))

    def empty():
        return AccessibilityAugmentedWorldResult(
            complete_world_result, (), (), (), mapping_id, mapping_version,
            direct_path_ids, mapping_targets, mapping_vector_indices, "",
        )

    if (not trajectory_rules_declared or not isinstance(static_component_cache, dict)):
        return empty()
    source_refs = {row.history_ref for row in world.q_x}
    target_refs = {
        row.history_ref for row in complete_world_result.theta_a_truth.theta_a_truth.contributions
    }
    if not target_refs or not target_refs.issubset(source_refs):
        return empty()

    g_a0 = tuple(row for row in fixture["g_a0"] if row.history_ref in source_refs)
    g_a1 = tuple(row for row in fixture["g_a1"] if row.history_ref in source_refs)
    feasible = {
        history_ref: vectors for history_ref, vectors in fixture["feasible"].items()
        if history_ref in source_refs
    }
    r_common = tuple(row for row in fixture["r_common"] if row.history_ref in source_refs)
    world_cache_identity = (
        world.world_id, world.world_version, world.dgp_id, world.dgp_version,
        world.configuration_sha256, world.seed_commitment_sha256,
        world.d2_mechanism_sha256, digest(world.q_x),
    )
    static_fingerprint = digest((
        world_cache_identity, fixture["structural_config"], g_a0, g_a1,
        feasible, r_common, fixture["g_a_structural_rules"], mapping_id, mapping_version,
    ))
    structural = static_component_cache.get(("g_a_structural_potentials", static_fingerprint))
    if structural is None:
        return empty()
    reach_fingerprint = digest((static_fingerprint, structural, fixture["reach_config"]))
    reach = static_component_cache.get(("g_a_structural_reachability", reach_fingerprint))
    if reach is None:
        return empty()
    trajectory_fingerprint = digest((
        reach_fingerprint, reach, fixture["reach_config"], fixture["trajectory_config"],
    ))
    trajectories = static_component_cache.get(("g_a_potential_trajectories", trajectory_fingerprint))
    if trajectories is None:
        return empty()

    structural_rows = tuple(sorted(structural.items()))
    reach_rows = tuple(sorted(reach.items()))
    trajectory_rows = tuple(sorted(trajectories.items()))
    sha = digest((
        world.world_id, world.world_version, world.dgp_id, world.dgp_version,
        digest(world.q_x), mapping_id, mapping_version,
        tuple(sorted({row.mapping_sha256 for row in structural.values()})),
        structural_rows, reach_rows, trajectory_rows,
        tuple(sorted(direct_path_ids)), tuple(sorted(mapping_targets)),
        mapping_vector_indices,
    ))
    adapter = AccessibilityAugmentedWorldResult(
        complete_world_result, structural_rows, reach_rows, trajectory_rows,
        mapping_id, mapping_version, direct_path_ids, mapping_targets,
        mapping_vector_indices, sha,
    )
    adapter.validate()
    return adapter
