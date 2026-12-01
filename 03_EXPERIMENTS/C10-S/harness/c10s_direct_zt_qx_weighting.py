"""Restricted q_X weighting and S3 observation boundary for direct-Z_T outcomes.

The Analyzer-facing path consumes assigned-arm interval S3 records, not latent
EventHistory or evaluator truth. Only the explicitly ideal/complete measurement
fixture supports a point estimate; imperfect uncalibrated measurement abstains.
"""
from __future__ import annotations

import math
from typing import Sequence

from c10s_synthetic_components import (
    ContractError, EventHistory, IntervalGrid, adjudicate_intervals, digest,
)
from theta_a_interval_observation import (
    IntervalMonitorConfig, IntervalS3Observation, project_interval_s3,
    validate_interval_s3_observations,
)
from c10s_direct_zt_pipeline import DirectZTClusterAssignment
from c10s_direct_zt_estimator import DirectZTObservedClusterContribution



def project_direct_zt_assigned_interval_s3_observations(
    *,
    histories_by_cluster_unit_z_t: dict[tuple[str, str, int], EventHistory],
    assignments: Sequence[DirectZTClusterAssignment],
    grid: IntervalGrid,
    monitor_config: IntervalMonitorConfig,
    observation_seed_material: str,
) -> dict[str, tuple[IntervalS3Observation, ...]]:
    """Project only the assigned cluster arm through the passive interval S3 kernel.

    The projector is generator-side and may inspect the paired potential
    EventHistory objects. Its output contains only assigned-arm observations;
    the unassigned arm, latent state path and seed material are not emitted.
    """
    grid.validate()
    monitor_config.validate()
    if (len(observation_seed_material) != 64
            or any(char not in "0123456789abcdef" for char in observation_seed_material)):
        raise ContractError("direct Z_T S3 projection requires 256-bit lowercase hexadecimal seed material")
    if not assignments:
        raise ContractError("direct Z_T S3 projection requires observed cluster assignments")
    assignment_by_cluster = {}
    identities = set()
    for assignment in assignments:
        assignment.validate()
        if assignment.interference_cluster_id in assignment_by_cluster:
            raise ContractError("direct Z_T S3 projection received duplicate cluster assignments")
        assignment_by_cluster[assignment.interference_cluster_id] = assignment
        identities.add((assignment.design_id, assignment.design_version, assignment.replicate_id))
    if len(identities) != 1:
        raise ContractError("direct Z_T S3 assignments must share design and replicate identity")

    expected_keys = {
        (cluster_id, unit_id, z_t)
        for cluster_id, assignment in assignment_by_cluster.items()
        for unit_id in assignment.member_service_unit_ids
        for z_t in (0, 1)
    }
    if set(histories_by_cluster_unit_z_t) != expected_keys:
        raise ContractError("direct Z_T S3 projection requires exact paired cluster × unit × arm EventHistory support")

    result: dict[str, tuple[IntervalS3Observation, ...]] = {}
    for cluster_id, assignment in sorted(assignment_by_cluster.items()):
        for unit_id in assignment.member_service_unit_ids:
            for z_t in (0, 1):
                history = histories_by_cluster_unit_z_t[(cluster_id, unit_id, z_t)]
                history.validate(require_complete=True)
                expected_prefix = (
                    f"{assignment.design_id}:{assignment.design_version}:"
                    f"{cluster_id}:{unit_id}:Z_T{z_t}:R:"
                )
                if history.unit_id != unit_id or not history.potential_id.startswith(expected_prefix):
                    raise ContractError("direct Z_T EventHistory identity differs from cluster/unit/potential-arm assignment support")
                if (history.support_start, history.support_end) != (
                    grid.boundaries[0], grid.boundaries[-1]
                ):
                    raise ContractError("direct Z_T S3 grid must cover the exact paired EventHistory support")
            selected = histories_by_cluster_unit_z_t[(cluster_id, unit_id, assignment.z_t)]
            seed = int(digest((
                "TGCV-C10S-DIRECT-ZT-OBSERVATION-v1",
                assignment.design_id, assignment.design_version,
                assignment.replicate_id, cluster_id, unit_id,
                monitor_config.monitor_id, monitor_config.monitor_version,
                grid.grid_id, grid.grid_version, observation_seed_material,
            ))[:16], 16)
            records = project_interval_s3(
                selected, grid, monitor_config, seed=seed,
            )
            validate_interval_s3_observations(records, selected, grid, monitor_config)
            result[unit_id] = records
    if len(result) != sum(len(row.member_service_unit_ids) for row in assignments):
        raise ContractError("direct Z_T S3 projection did not emit exactly one observed history per assigned service unit")
    return result


def build_direct_zt_qx_weighted_observed_cluster_contributions_from_s3(
    *,
    q_x_mass_by_unit: dict[str, float],
    observations_by_unit: dict[str, tuple[IntervalS3Observation, ...]],
    interference_cluster_id_by_unit: dict[str, str],
    assignments: Sequence[DirectZTClusterAssignment],
    grid: IntervalGrid,
    monitor_config: IntervalMonitorConfig,
    weighting_provenance_ref: str,
    observation_bundle_ref: str,
) -> tuple[DirectZTObservedClusterContribution, ...]:
    """Build Analyzer-safe q_X cluster masses from observed interval S3 only.

    Gate-131-compatible point estimation is limited to the explicit
    IDEAL_PERFECT_COMPLETE fixture. IMPERFECT_UNCALIBRATED measurement forces
    abstention; missing, delayed, invalid or censored ENABLED/admission
    channels are never imputed or converted to zero.
    """
    grid.validate()
    monitor_config.validate()
    if monitor_config.measurement_mode != "IDEAL_PERFECT_COMPLETE":
        raise ContractError("uncalibrated imperfect S3 measurement requires Analyzer abstention; point V_CONT is not identified")
    unit_ids = set(q_x_mass_by_unit)
    if (not unit_ids or set(observations_by_unit) != unit_ids
            or set(interference_cluster_id_by_unit) != unit_ids):
        raise ContractError("direct Z_T S3 weighting requires exact q_X, observation and cluster-member support")
    if any(not math.isfinite(value) or value <= 0 for value in q_x_mass_by_unit.values()):
        raise ContractError("direct Z_T q_X unit masses must be finite and positive")
    if abs(sum(q_x_mass_by_unit.values()) - 1.0) > 1e-9:
        raise ContractError("direct Z_T q_X target masses must sum to one")
    if not weighting_provenance_ref or not observation_bundle_ref:
        raise ContractError("direct Z_T S3 weighting requires weight and observation provenance")

    assignment_by_cluster = {}
    identities = set()
    for assignment in assignments:
        assignment.validate()
        if assignment.interference_cluster_id in assignment_by_cluster:
            raise ContractError("direct Z_T S3 weighting received duplicate cluster assignments")
        assignment_by_cluster[assignment.interference_cluster_id] = assignment
        identities.add((assignment.design_id, assignment.design_version, assignment.replicate_id))
    if not assignments or len(identities) != 1:
        raise ContractError("direct Z_T S3 weighting requires one coherent assignment replicate")
    expected_clusters = set(interference_cluster_id_by_unit.values())
    if set(assignment_by_cluster) != expected_clusters:
        raise ContractError("direct Z_T S3 assignments must cover every and only q_X target cluster")

    v_cont_by_unit: dict[str, float] = {}
    seen_observation_ids: set[str] = set()
    for unit_id in sorted(unit_ids):
        records = observations_by_unit[unit_id]
        if len(records) != len(grid.boundaries) - 1:
            raise ContractError("direct Z_T S3 observations must cover every V_CONT interval")
        if len({row.observation_id for row in records}) != len(records):
            raise ContractError("direct Z_T S3 observation IDs must be unique within service unit")
        for index, row in enumerate(records):
            if row.observation_id in seen_observation_ids:
                raise ContractError("direct Z_T S3 observation IDs must be globally unique")
            seen_observation_ids.add(row.observation_id)
            if (row.unit_id, row.interval_index, row.interval_start, row.interval_end) != (
                unit_id, index, grid.boundaries[index], grid.boundaries[index + 1]
            ):
                raise ContractError("direct Z_T S3 observation identity/order differs from the frozen interval grid")
            if (row.monitor_id, row.monitor_version, row.grid_id, row.grid_version,
                    row.kernel_sha256, row.measurement_mode, row.coverage_mode) != (
                monitor_config.monitor_id, monitor_config.monitor_version,
                grid.grid_id, grid.grid_version, monitor_config.joint_kernel_sha256,
                "IDEAL_PERFECT_COMPLETE", monitor_config.coverage_mode,
            ):
                raise ContractError("direct Z_T S3 record provenance differs from the frozen monitor/grid contract")
            if (row.observation_status != "OBSERVED"
                    or row.enabled_status != "OBSERVED"
                    or row.admission_status != "OBSERVED"
                    or type(row.observed_compliance) is not bool):
                raise ContractError("incomplete or non-observed B1 interval blocks point V_CONT estimation")
        v_cont_by_unit[unit_id] = sum(
            1.0 if row.observed_compliance else 0.0 for row in records
        ) / len(records)

    for cluster_id, assignment in assignment_by_cluster.items():
        expected_members = tuple(sorted(
            unit_id for unit_id, value in interference_cluster_id_by_unit.items()
            if value == cluster_id
        ))
        if assignment.member_service_unit_ids != expected_members:
            raise ContractError("direct Z_T S3 assignment membership differs from q_X cluster support")

    contributions = []
    for cluster_id, assignment in sorted(assignment_by_cluster.items()):
        weighted_mass = sum(
            q_x_mass_by_unit[unit_id] * v_cont_by_unit[unit_id]
            for unit_id in assignment.member_service_unit_ids
        )
        contributions.append(DirectZTObservedClusterContribution(
            assignment=assignment,
            qx_weighted_observed_vcont_mass=weighted_mass,
            weighting_provenance_ref=weighting_provenance_ref,
            observation_bundle_ref=observation_bundle_ref,
        ))
    return tuple(contributions)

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
