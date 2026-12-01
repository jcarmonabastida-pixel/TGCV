"""Fail-closed accessibility-to-B1-VCONT causal attribution bridge.

This module adjudicates a bounded synthetic policy contrast. It does not
estimate real-world effects and does not execute a scientific experiment.
"""
from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Sequence

from c10s_synthetic_components import ContractError, JointPolicyHistory, digest


@dataclass(frozen=True)
class AccessibilityValueBridgeResult:
    world_id: str
    world_version: str
    dgp_id: str
    dgp_version: str
    estimand_id: str
    estimand_version: str
    outcome_id: str
    outcome_version: str
    q_x_fingerprint: str
    g_a0_fingerprint: str
    g_a1_fingerprint: str
    per_history_q_x_mass: tuple[tuple[str, float], ...]
    q_x_weighted_contribution_sum: float
    policy_truth_binding_valid: bool
    q_x_support_valid: bool
    q_x_weighting_valid: bool
    event_history_support_valid: bool
    theta_a_policy_contrast: float
    classification: str
    accessibility_policy_changed: bool
    per_history_policy_accessibility_changed: tuple[tuple[str, bool], ...]
    trajectory_policy_changed: bool
    per_history_policy_trajectory_changed: tuple[tuple[str, bool], ...]
    per_history_vcont_contrast: tuple[tuple[str, float], ...]
    per_history_vcont_attribution_supported: tuple[tuple[str, bool], ...]
    mapping_id: str
    mapping_version: str
    mapping_sha256s: tuple[str, ...]
    mapping_vector_indices: tuple[int, ...]
    non_mapping_policy_coordinates_fixed: bool
    structural_outcome_common_r_linkage_valid: bool
    direct_path_rule_ids: tuple[str, ...]
    mapping_targets: tuple[tuple[str, str, str, str], ...]
    accessibility_bundle_sha256: str
    result_sha256: str

    def validate(self) -> None:
        if self.classification not in {
            "ACCESSIBILITY_POLICY_EFFECT_IDENTIFIED_WITHIN_SYNTHETIC_DGP",
            "ZERO_OR_ADVERSE_WITHIN_SYNTHETIC_DGP",
            "NOT_IDENTIFIED_OR_MAPPING_NOT_SPECIFIC",
        }:
            raise ContractError("unsupported accessibility-to-VCONT bridge classification")
        if not all((self.world_id, self.world_version, self.dgp_id, self.dgp_version,
                    self.estimand_id, self.estimand_version, self.outcome_id,
                    self.outcome_version, self.q_x_fingerprint, self.g_a0_fingerprint,
                    self.g_a1_fingerprint, self.mapping_id, self.mapping_version,
                    self.accessibility_bundle_sha256)):
            raise ContractError("accessibility-to-VCONT bridge identity is incomplete")
        if (not math.isfinite(self.theta_a_policy_contrast)
                or not math.isfinite(self.q_x_weighted_contribution_sum)):
            raise ContractError("accessibility-to-VCONT bridge contrasts must be finite")
        if any(type(value) is not bool for value in (
            self.policy_truth_binding_valid, self.q_x_support_valid,
            self.q_x_weighting_valid, self.event_history_support_valid,
            self.structural_outcome_common_r_linkage_valid,
        )):
            raise ContractError("accessibility-to-VCONT bridge integrity flags must be Boolean")
        mass_map = dict(self.per_history_q_x_mass)
        contrast_map = dict(self.per_history_vcont_contrast)
        if (len(mass_map) != len(self.per_history_q_x_mass)
                or len(contrast_map) != len(self.per_history_vcont_contrast)
                or set(mass_map) != set(contrast_map) or not mass_map):
            raise ContractError("per-history q_X masses and VCONT contrasts must have exact unique support")
        if any(not math.isfinite(mass) or mass <= 0.0 for mass in mass_map.values()):
            raise ContractError("per-history q_X masses must be finite and positive")
        if abs(sum(mass_map.values()) - 1.0) > 1e-12:
            raise ContractError("per-history q_X masses must sum to one")
        recomputed_weighted = sum(
            mass_map[history_ref] * contrast
            for history_ref, contrast in contrast_map.items()
        )
        if abs(recomputed_weighted - self.q_x_weighted_contribution_sum) > 1e-12:
            raise ContractError("reported q_X weighted contribution sum is inconsistent")
        if self.q_x_weighting_valid and abs(
            self.q_x_weighted_contribution_sum - self.theta_a_policy_contrast
        ) > 1e-12:
            raise ContractError("valid q_X weighting must reproduce the theta_A aggregate exactly")
        payload = {
            "world_id": self.world_id, "world_version": self.world_version,
            "dgp_id": self.dgp_id, "dgp_version": self.dgp_version,
            "estimand_id": self.estimand_id, "estimand_version": self.estimand_version,
            "outcome_id": self.outcome_id, "outcome_version": self.outcome_version,
            "q_x_fingerprint": self.q_x_fingerprint,
            "g_a0_fingerprint": self.g_a0_fingerprint,
            "g_a1_fingerprint": self.g_a1_fingerprint,
            "per_history_q_x_mass": self.per_history_q_x_mass,
            "q_x_weighted_contribution_sum": self.q_x_weighted_contribution_sum,
            "policy_truth_binding_valid": self.policy_truth_binding_valid,
            "q_x_support_valid": self.q_x_support_valid,
            "q_x_weighting_valid": self.q_x_weighting_valid,
            "event_history_support_valid": self.event_history_support_valid,
            "theta_a_policy_contrast": self.theta_a_policy_contrast,
            "classification": self.classification,
            "accessibility_policy_changed": self.accessibility_policy_changed,
            "per_history_policy_accessibility_changed": self.per_history_policy_accessibility_changed,
            "trajectory_policy_changed": self.trajectory_policy_changed,
            "per_history_policy_trajectory_changed": self.per_history_policy_trajectory_changed,
            "per_history_vcont_contrast": self.per_history_vcont_contrast,
            "per_history_vcont_attribution_supported": self.per_history_vcont_attribution_supported,
            "mapping_id": self.mapping_id, "mapping_version": self.mapping_version,
            "mapping_sha256s": self.mapping_sha256s,
            "mapping_vector_indices": self.mapping_vector_indices,
            "non_mapping_policy_coordinates_fixed": self.non_mapping_policy_coordinates_fixed,
            "structural_outcome_common_r_linkage_valid": self.structural_outcome_common_r_linkage_valid,
            "direct_path_rule_ids": self.direct_path_rule_ids,
            "mapping_targets": self.mapping_targets,
            "accessibility_bundle_sha256": self.accessibility_bundle_sha256,
        }
        if self.result_sha256 != digest(payload):
            raise ContractError("accessibility-to-VCONT bridge result hash is invalid")


def _accessible_signature(potential, *, transformation_ids: set[str]):
    """Return exact accessible-U transformation IDs, or None if U is incomplete."""
    complete = dict(potential.post.component_complete)
    if complete.get("U") is not True:
        return None
    atoms = {
        atom.canonical_id: atom
        for atom in potential.post.atoms
        if atom.component == "U" and atom.semantic_type == "TRANSFORMATION"
    }
    signature = []
    for transformation_id in sorted(transformation_ids):
        atom = atoms.get(transformation_id)
        if atom is None:
            continue  # U is exhaustive, so absence is known inaccessible.
        if atom.state == "?":
            return None
        if atom.state == 1:
            signature.append(transformation_id)
    return tuple(signature)


def _history_level_outcome_linkage(
    per_history_vcont_contrast: Sequence[tuple[str, float]],
    per_history_accessibility_changed: Sequence[tuple[str, bool]],
    per_history_trajectory_changed: Sequence[tuple[str, bool]],
    *,
    tolerance: float,
) -> tuple[bool, tuple[tuple[str, bool], ...]]:
    """Require every non-zero VCONT history contrast to share the policy-induced mechanism path."""
    accessibility = dict(per_history_accessibility_changed)
    trajectory = dict(per_history_trajectory_changed)
    if (len(accessibility) != len(per_history_accessibility_changed)
            or len(trajectory) != len(per_history_trajectory_changed)):
        return False, ()
    linked = {
        history_ref for history_ref in accessibility
        if accessibility[history_ref] and trajectory.get(history_ref, False)
    }
    outcome_histories = {history_ref for history_ref, contrast in per_history_vcont_contrast
                         if abs(contrast) > tolerance}
    supported = tuple(
        (history_ref, history_ref in linked)
        for history_ref, _contrast in per_history_vcont_contrast
    )
    return bool(linked) and outcome_histories.issubset(linked), supported


def _non_mapping_policy_coordinates_fixed(
    g_a0: Sequence[JointPolicyHistory],
    g_a1: Sequence[JointPolicyHistory],
    mapping_vector_indices: Sequence[int],
    *,
    tolerance: float,
) -> bool:
    """Require the joint distribution of every non-mapped vector coordinate to stay fixed."""
    mapped = set(mapping_vector_indices)
    if not mapped or any(type(index) is not int or index not in range(4) for index in mapped):
        return False
    maps = []
    for rows in (g_a0, g_a1):
        policy_map = {row.history_ref: row for row in rows}
        if len(policy_map) != len(rows):
            return False
        maps.append(policy_map)
    if set(maps[0]) != set(maps[1]):
        return False
    non_mapped = tuple(index for index in range(4) if index not in mapped)
    for history_ref in maps[0]:
        projected = []
        for policy_map in maps:
            row = policy_map[history_ref]
            masses = {}
            total = 0.0
            for vector, probability in row.distribution:
                if (len(vector) != 4 or not math.isfinite(probability)
                        or probability < 0.0):
                    return False
                projection = tuple(vector[index] for index in non_mapped)
                masses[projection] = masses.get(projection, 0.0) + probability
                total += probability
            if abs(total - 1.0) > tolerance:
                return False
            projected.append(masses)
        keys = set(projected[0]) | set(projected[1])
        if any(abs(projected[0].get(key, 0.0) - projected[1].get(key, 0.0)) > tolerance
               for key in keys):
            return False
    return True


def adjudicate_accessibility_to_vcont(
    complete_world_result,
    g_a0: Sequence[JointPolicyHistory],
    g_a1: Sequence[JointPolicyHistory],
    *,
    tolerance: float = 1e-12,
) -> AccessibilityValueBridgeResult:
    """Adjudicate whether the existing theta_A truth is specifically accessibility-mediated.

    The numerical outcome contrast is reused from evaluator-only theta_A truth.
    Attribution is withheld unless the only declared g_A-to-functional-history
    pathway is the versioned structural U/TRANSFORMATION -> Reach -> trajectory
    route, with exact common support and complete structural snapshots.
    """
    if hasattr(complete_world_result, "validate"):
        complete_world_result.validate()
    bundle_sha = complete_world_result.g_a_accessibility_sha256
    structural = dict(complete_world_result.g_a_structural_potentials)
    reach = dict(complete_world_result.g_a_reach_potentials)
    trajectories = dict(complete_world_result.g_a_trajectory_potentials)
    truth_bundle = complete_world_result.theta_a_truth
    truth_bundle.validate()
    if (truth_bundle.world_id, truth_bundle.world_version,
            truth_bundle.dgp_id, truth_bundle.dgp_version) != (
        complete_world_result.world.world_id, complete_world_result.world.world_version,
        complete_world_result.world.dgp_id, complete_world_result.world.dgp_version,
    ):
        raise ContractError("theta_A VCONT truth world/DGP identity differs from accessibility evidence world")
    truth = truth_bundle.theta_a_truth
    contribution_rows = tuple(truth.contributions)
    contributions = {row.history_ref: row for row in contribution_rows}
    if len(contributions) != len(contribution_rows):
        raise ContractError("theta_A VCONT truth contains duplicate history contributions")
    policy_maps = []
    for rows, label in ((g_a0, "g_A0"), (g_a1, "g_A1")):
        mapping = {row.history_ref: row for row in rows}
        if len(mapping) != len(rows):
            raise ContractError(f"{label} contains duplicate history policies")
        policy_maps.append(mapping)

    source_q_x = tuple(complete_world_result.world.q_x)
    source_q_x_by_history = {row.history_ref: row for row in source_q_x}
    policy_truth_binding_valid = (
        truth.g_a0_fingerprint == digest(tuple(g_a0))
        and truth.g_a1_fingerprint == digest(tuple(g_a1))
    )
    q_x_support_valid = (
        truth.q_x_fingerprint == digest(source_q_x)
        and set(contributions) == set(source_q_x_by_history)
        and set(policy_maps[0]) == set(source_q_x_by_history)
        and set(policy_maps[1]) == set(source_q_x_by_history)
    )
    per_history_q_x_mass = tuple(sorted(
        (row.history_ref, float(row.q_x_mass)) for row in contribution_rows
    ))
    q_x_weighted_contribution_sum = sum(
        float(row.q_x_mass) * float(row.contrast) for row in contribution_rows
    )
    contribution_rows_valid = all(
        math.isfinite(row.q_x_mass) and row.q_x_mass > 0.0
        and math.isfinite(row.mean_under_g_a0) and 0.0 <= row.mean_under_g_a0 <= 1.0
        and math.isfinite(row.mean_under_g_a1) and 0.0 <= row.mean_under_g_a1 <= 1.0
        and math.isfinite(row.contrast)
        and abs((row.mean_under_g_a1 - row.mean_under_g_a0) - row.contrast) <= tolerance
        for row in contribution_rows
    )
    source_mass_matches = q_x_support_valid and all(
        abs(float(contributions[history_ref].q_x_mass) - float(source_row.mass)) <= tolerance
        for history_ref, source_row in source_q_x_by_history.items()
    )
    q_x_weighting_valid = (
        q_x_support_valid and contribution_rows_valid and source_mass_matches
        and abs(sum(row.q_x_mass for row in contribution_rows) - 1.0) <= tolerance
        and abs(q_x_weighted_contribution_sum - float(truth.theta_a_truth)) <= tolerance
    )
    expected_manifest_keys = set()
    for history_ref, contribution in contributions.items():
        for policy_map in policy_maps:
            policy_row = policy_map.get(history_ref)
            if policy_row is None:
                continue
            for vector, _probability in policy_row.distribution:
                expected_manifest_keys.add((
                    history_ref, digest(vector), contribution.r_common_fingerprint,
                ))
    manifest_rows = tuple(truth_bundle.event_history_manifest)
    actual_manifest_keys = tuple(
        (row[0], row[1], row[2]) for row in manifest_rows if len(row) == 5
    )
    event_history_support_valid = (
        len(actual_manifest_keys) == len(manifest_rows)
        and len(set(actual_manifest_keys)) == len(actual_manifest_keys)
        and set(actual_manifest_keys) == expected_manifest_keys
    )

    mapping_targets = tuple(complete_world_result.g_a_mapping_targets)
    mapping_vector_indices = tuple(complete_world_result.g_a_mapping_vector_indices)
    non_mapping_policy_coordinates_fixed = _non_mapping_policy_coordinates_fixed(
        g_a0, g_a1, mapping_vector_indices, tolerance=tolerance,
    )
    direct_path_ids = tuple(complete_world_result.g_a_direct_path_rule_ids)
    mapping_is_accessibility_specific = bool(mapping_targets) and all(
        component == "U" and semantic_type == "TRANSFORMATION"
        and action in {"ADD", "REMOVE", "MODIFY"}
        for component, semantic_type, _canonical_id, action in mapping_targets
    )
    mapping_ids = {row.mapping_id for row in structural.values()}
    mapping_versions = {row.mapping_version for row in structural.values()}
    mapping_sha256s = tuple(sorted({row.mapping_sha256 for row in structural.values()}))
    mapping_id = next(iter(mapping_ids), "MISSING-GA-MAPPING")
    mapping_version = next(iter(mapping_versions), "MISSING-GA-MAPPING-VERSION")

    changed_by_history = []
    trajectory_changed_by_history = []
    contrast_by_history = []
    structural_outcome_common_r_linkage_valid = True
    expected_bundle_sha = None
    if bundle_sha and structural and reach and trajectories:
        expected_bundle_sha = digest((
            complete_world_result.world.world_id,
            complete_world_result.world.world_version,
            complete_world_result.world.dgp_id,
            complete_world_result.world.dgp_version,
            digest(complete_world_result.world.q_x),
            complete_world_result.g_a_structural_mapping_id,
            complete_world_result.g_a_structural_mapping_version,
            tuple(sorted({row.mapping_sha256 for row in structural.values()})),
            complete_world_result.g_a_structural_potentials,
            complete_world_result.g_a_reach_potentials,
            complete_world_result.g_a_trajectory_potentials,
            tuple(sorted(direct_path_ids)),
            tuple(sorted(mapping_targets)),
            mapping_vector_indices,
        ))
    support_valid = bool(
        bundle_sha and bundle_sha == expected_bundle_sha
        and policy_truth_binding_valid and q_x_support_valid
        and q_x_weighting_valid and event_history_support_valid
        and structural and reach and trajectories
        and set(structural) == set(reach)
        and len(mapping_ids) == 1 and len(mapping_versions) == 1
        and mapping_is_accessibility_specific
        and non_mapping_policy_coordinates_fixed
        and structural_outcome_common_r_linkage_valid
        and not direct_path_ids
    )
    for history_ref, contribution in sorted(contributions.items()):
        contrast_by_history.append((history_ref, contribution.contrast))
        policy_signatures = []
        policy_trajectory_signatures = []
        if history_ref not in policy_maps[0] or history_ref not in policy_maps[1]:
            support_valid = False
            changed_by_history.append((history_ref, False))
            trajectory_changed_by_history.append((history_ref, False))
            continue
        history_structural = {
            key: row for key, row in structural.items() if key[0] == history_ref
        }
        r_fingerprints = {key[2] for key in history_structural}
        if len(r_fingerprints) != 1:
            support_valid = False
            changed_by_history.append((history_ref, False))
            trajectory_changed_by_history.append((history_ref, False))
            continue
        r_fingerprint = next(iter(r_fingerprints))
        if contribution.r_common_fingerprint != r_fingerprint:
            structural_outcome_common_r_linkage_valid = False
            support_valid = False
            changed_by_history.append((history_ref, False))
            trajectory_changed_by_history.append((history_ref, False))
            continue
        baseline_signatures = set()
        history_ok = True
        for arm, policy in enumerate(policy_maps):
            row = policy[history_ref]
            signature_mass = {}
            trajectory_signature_mass = {}
            total = 0.0
            for vector, probability in row.distribution:
                if not math.isfinite(probability) or probability < 0:
                    history_ok = False
                    break
                key = (history_ref, digest(vector), r_fingerprint)
                potential = history_structural.get(key)
                if potential is None:
                    history_ok = False
                    break
                baseline_sig = _accessible_signature(
                    type("BaselineView", (), {"post": potential.baseline})(),
                    transformation_ids={target[2] for target in mapping_targets},
                )
                post_sig = _accessible_signature(
                    potential, transformation_ids={target[2] for target in mapping_targets},
                )
                if baseline_sig is None or post_sig is None:
                    history_ok = False
                    break
                baseline_signatures.add(baseline_sig)
                signature_mass[post_sig] = signature_mass.get(post_sig, 0.0) + probability
                reach_potential = reach.get(key)
                if reach_potential is None:
                    history_ok = False
                    break
                target_trajectory_signatures = []
                for target_state, _reach_state in reach_potential.post.target_states:
                    trajectory_key = (history_ref, key[1], key[2], target_state)
                    trajectory = trajectories.get(trajectory_key)
                    if trajectory is None:
                        history_ok = False
                        break
                    steps = tuple((step.transformation_id, step.state_before,
                                   step.state_after, step.executed_state, step.duration)
                                  for step in trajectory.executed_steps)
                    target_trajectory_signatures.append((
                        target_state, trajectory.reach_state, trajectory.selection_state,
                        trajectory.selected_route_id, trajectory.execution_state,
                        trajectory.trajectory_status, steps, trajectory.terminal_state,
                    ))
                if not history_ok:
                    break
                trajectory_signature = tuple(sorted(target_trajectory_signatures))
                trajectory_signature_mass[trajectory_signature] = (
                    trajectory_signature_mass.get(trajectory_signature, 0.0) + probability
                )
                total += probability
            if not history_ok or abs(total - 1.0) > tolerance:
                history_ok = False
                break
            policy_signatures.append(signature_mass)
            policy_trajectory_signatures.append(trajectory_signature_mass)
        if len(baseline_signatures) != 1:
            history_ok = False
        changed = False
        trajectory_changed = False
        if history_ok and len(policy_signatures) == 2 and len(policy_trajectory_signatures) == 2:
            keys = set(policy_signatures[0]) | set(policy_signatures[1])
            changed = any(
                abs(policy_signatures[0].get(key, 0.0)
                    - policy_signatures[1].get(key, 0.0)) > tolerance
                for key in keys
            )
            trajectory_keys = set(policy_trajectory_signatures[0]) | set(policy_trajectory_signatures[1])
            trajectory_changed = any(
                abs(policy_trajectory_signatures[0].get(key, 0.0)
                    - policy_trajectory_signatures[1].get(key, 0.0)) > tolerance
                for key in trajectory_keys
            )
        else:
            support_valid = False
        changed_by_history.append((history_ref, changed))
        trajectory_changed_by_history.append((history_ref, trajectory_changed))

    any_accessibility_change = any(value for _, value in changed_by_history)
    any_trajectory_change = any(value for _, value in trajectory_changed_by_history)
    outcome_linkage_valid, per_history_attribution = _history_level_outcome_linkage(
        contrast_by_history, changed_by_history, trajectory_changed_by_history,
        tolerance=tolerance,
    )
    theta = float(truth.theta_a_truth)
    if not math.isfinite(theta):
        raise ContractError("reserved theta_A truth is not finite")
    if (support_valid and any_accessibility_change and any_trajectory_change
            and outcome_linkage_valid):
        classification = (
            "ACCESSIBILITY_POLICY_EFFECT_IDENTIFIED_WITHIN_SYNTHETIC_DGP"
            if theta > tolerance
            else "ZERO_OR_ADVERSE_WITHIN_SYNTHETIC_DGP"
        )
    else:
        classification = "NOT_IDENTIFIED_OR_MAPPING_NOT_SPECIFIC"

    payload = {
        "world_id": truth_bundle.world_id, "world_version": truth_bundle.world_version,
        "dgp_id": truth_bundle.dgp_id, "dgp_version": truth_bundle.dgp_version,
        "estimand_id": truth.estimand_id, "estimand_version": truth.estimand_version,
        "outcome_id": truth.outcome_id, "outcome_version": truth.outcome_version,
        "q_x_fingerprint": truth.q_x_fingerprint,
        "g_a0_fingerprint": truth.g_a0_fingerprint,
        "g_a1_fingerprint": truth.g_a1_fingerprint,
        "per_history_q_x_mass": per_history_q_x_mass,
        "q_x_weighted_contribution_sum": q_x_weighted_contribution_sum,
        "policy_truth_binding_valid": policy_truth_binding_valid,
        "q_x_support_valid": q_x_support_valid,
        "q_x_weighting_valid": q_x_weighting_valid,
        "event_history_support_valid": event_history_support_valid,
        "theta_a_policy_contrast": theta, "classification": classification,
        "accessibility_policy_changed": any_accessibility_change,
        "per_history_policy_accessibility_changed": tuple(changed_by_history),
        "trajectory_policy_changed": any_trajectory_change,
        "per_history_policy_trajectory_changed": tuple(trajectory_changed_by_history),
        "per_history_vcont_contrast": tuple(contrast_by_history),
        "per_history_vcont_attribution_supported": per_history_attribution,
        "mapping_id": mapping_id, "mapping_version": mapping_version,
        "mapping_sha256s": mapping_sha256s,
        "mapping_vector_indices": mapping_vector_indices,
        "non_mapping_policy_coordinates_fixed": non_mapping_policy_coordinates_fixed,
        "structural_outcome_common_r_linkage_valid": structural_outcome_common_r_linkage_valid,
        "direct_path_rule_ids": direct_path_ids,
        "mapping_targets": mapping_targets,
        "accessibility_bundle_sha256": bundle_sha or "MISSING-ACCESSIBILITY-BUNDLE",
    }
    result = AccessibilityValueBridgeResult(
        **payload, result_sha256=digest(payload),
    )
    result.validate()
    return result
