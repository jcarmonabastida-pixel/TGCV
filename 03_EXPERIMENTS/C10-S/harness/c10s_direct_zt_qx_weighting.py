"""Restricted q_X weighting boundary for observed direct-Z_T V_CONT outcomes.

This component receives exact q_X unit masses and observed B1 EventHistory
records. It emits only one weighted outcome mass per randomized interference
cluster; individual q_X weights and unit-level outcomes do not cross into the
Analyzer-facing HT accumulator.
"""
from __future__ import annotations

import math
from typing import Sequence

from c10s_synthetic_components import (
    ContractError, EventHistory, IntervalGrid, adjudicate_intervals,
)
from c10s_direct_zt_pipeline import DirectZTClusterAssignment
from c10s_direct_zt_estimator import DirectZTObservedClusterContribution


def build_direct_zt_qx_weighted_observed_cluster_contributions(
    *,
    q_x_mass_by_unit: dict[str, float],
    observed_histories_by_unit: dict[str, EventHistory],
    interference_cluster_id_by_unit: dict[str, str],
    assignments: Sequence[DirectZTClusterAssignment],
    grid: IntervalGrid,
    weighting_provenance_ref: str,
    observation_bundle_ref: str,
) -> tuple[DirectZTObservedClusterContribution, ...]:
    """Adjudicate observed B1/V_CONT and collapse q_X masses to cluster totals.

    Missing/incomplete histories are rejected. No imputation, evaluator truth,
    unobserved potential outcome, or Need_preZ filtering is performed here.
    """
    grid.validate()
    unit_ids = set(q_x_mass_by_unit)
    if not unit_ids or set(observed_histories_by_unit) != unit_ids:
        raise ContractError("restricted q_X weighting requires exact observed-history support for every target unit")
    if set(interference_cluster_id_by_unit) != unit_ids:
        raise ContractError("restricted q_X weighting requires exact cluster membership for every target unit")
    if any(not unit_id or not cluster_id for unit_id, cluster_id in interference_cluster_id_by_unit.items()):
        raise ContractError("restricted q_X weighting requires nonempty unit and cluster IDs")
    if any(not math.isfinite(mass) or mass <= 0 for mass in q_x_mass_by_unit.values()):
        raise ContractError("restricted q_X unit masses must be finite and positive")
    if abs(sum(q_x_mass_by_unit.values()) - 1.0) > 1e-9:
        raise ContractError("restricted q_X target masses must sum to one")
    if not weighting_provenance_ref or not observation_bundle_ref:
        raise ContractError("restricted q_X weighting requires provenance for weights and observations")
    if not assignments:
        raise ContractError("restricted q_X weighting requires observed cluster assignments")

    assignment_by_cluster = {}
    assignment_identities = set()
    for assignment in assignments:
        assignment.validate()
        if assignment.interference_cluster_id in assignment_by_cluster:
            raise ContractError("restricted q_X weighting received duplicate cluster assignments")
        assignment_by_cluster[assignment.interference_cluster_id] = assignment
        assignment_identities.add((assignment.design_id, assignment.design_version, assignment.replicate_id))
    if len(assignment_identities) != 1:
        raise ContractError("observed cluster assignments must share design and replicate identity")

    expected_clusters = set(interference_cluster_id_by_unit.values())
    if set(assignment_by_cluster) != expected_clusters:
        raise ContractError("observed assignments must cover every and only q_X target cluster")
    for cluster_id, assignment in assignment_by_cluster.items():
        expected_members = tuple(sorted(
            unit_id for unit_id, value in interference_cluster_id_by_unit.items()
            if value == cluster_id
        ))
        if assignment.member_service_unit_ids != expected_members:
            raise ContractError("assignment membership differs from restricted q_X cluster membership")

    run_ids = set()
    result = []
    for cluster_id, assignment in sorted(assignment_by_cluster.items()):
        weighted_mass = 0.0
        for unit_id in assignment.member_service_unit_ids:
            history = observed_histories_by_unit[unit_id]
            history.validate(require_complete=True)
            if history.unit_id != unit_id:
                raise ContractError("observed EventHistory unit identity differs from q_X weighting roster")
            if history.support_start != grid.boundaries[0] or history.support_end != grid.boundaries[-1]:
                raise ContractError("observed EventHistory must cover the exact V_CONT interval grid")
            run_ids.add(history.run_id)
            observed_vcont = adjudicate_intervals(history, grid).v_cont_truth
            if not math.isfinite(observed_vcont) or not 0 <= observed_vcont <= 1:
                raise ContractError("observed V_CONT must lie in [0,1]")
            weighted_mass += q_x_mass_by_unit[unit_id] * observed_vcont
        result.append(DirectZTObservedClusterContribution(
            assignment=assignment,
            qx_weighted_observed_vcont_mass=weighted_mass,
            weighting_provenance_ref=weighting_provenance_ref,
            observation_bundle_ref=observation_bundle_ref,
        ))
    if len(run_ids) != 1:
        raise ContractError("observed q_X cluster outcomes must share one observation run identity")
    return tuple(result)
