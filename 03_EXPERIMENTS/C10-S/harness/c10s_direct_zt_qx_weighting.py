"""Restricted q_X weighting and S3 observation boundary for direct-Z_T outcomes.

The Analyzer-facing path consumes assigned-arm interval S3 records, not latent
EventHistory or evaluator truth. Only the explicitly ideal/complete measurement
fixture supports a point estimate; imperfect uncalibrated measurement abstains.
No EventHistory-to-V_CONT truth shortcut is exposed from this module.
"""
from __future__ import annotations

import math
from typing import Sequence

from c10s_synthetic_components import (
    ContractError, EventHistory, IntervalGrid, digest,
)
from theta_a_interval_observation import (
    IntervalMonitorConfig, IntervalS3Observation, project_interval_s3,
    validate_interval_s3_observations,
)
from c10s_direct_zt_pipeline import DirectZTClusterAssignment
from c10s_direct_zt_estimator import DirectZTObservedClusterContribution


class DirectZTMeasurementAbstention(ContractError):
    """Explicit measurement-indeterminate disposition; not a technical integrity failure."""

    status_code = "MEASUREMENT_INDETERMINATE"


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
    randomization_contracts = {
        (row.randomization_namespace, row.seed_commitment_sha256, row.cluster_roster_sha256)
        for row in assignments
    }
    if len(randomization_contracts) != 1:
        raise ContractError("direct Z_T S3 assignments must share one seed commitment and exact cluster roster")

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
                expected_identity_suffix = (
                    f":MEMBERS:{assignment.cluster_membership_digest}:"
                    f"ROSTER:{assignment.cluster_roster_sha256}"
                )
                if (history.unit_id != unit_id
                        or not history.potential_id.startswith(expected_prefix)
                        or not history.potential_id.endswith(expected_identity_suffix)):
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
        raise DirectZTMeasurementAbstention(
            "uncalibrated imperfect S3 measurement: point V_CONT is not identified"
        )
    if any((
        monitor_config.observation_lag != 0,
        monitor_config.capture_lag != 0,
        monitor_config.ingestion_lag != 0,
    )):
        raise DirectZTMeasurementAbstention(
            "primary direct Z_T measurement requires zero-lag complete S3 at the frozen analysis boundary"
        )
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
    randomization_contracts = {
        (row.randomization_namespace, row.seed_commitment_sha256, row.cluster_roster_sha256)
        for row in assignments
    }
    if len(randomization_contracts) != 1:
        raise ContractError("direct Z_T S3 weighting requires one seed commitment and exact cluster roster")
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
            expected_compliance = (
                (row.enabled_observed is True and row.admission_behavior_observed == "ADMIT")
                or (row.enabled_observed is False and row.admission_behavior_observed == "NO_ADMISSION")
            )
            if (
                row.observation_status != "OBSERVED"
                or row.enabled_status != "OBSERVED"
                or row.admission_status != "OBSERVED"
                or type(row.enabled_observed) is not bool
                or row.admission_behavior_observed not in ("ADMIT", "NO_ADMISSION")
                or type(row.observed_compliance) is not bool
                or row.observed_compliance is not expected_compliance
                or row.censoring_status != "NOT_CENSORED"
                or row.coverage_mode != "CONTINUOUS_EVENT_COVERAGE"
                or row.observation_time != row.interval_end
                or row.capture_time != row.observation_time
                or row.ingestion_time != row.capture_time
            ):
                raise DirectZTMeasurementAbstention(
                    "missing, delayed, invalid, censored, lagged or unresolved S3 interval blocks point V_CONT estimation"
                )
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

    cluster_qx_mass = {
        cluster_id: sum(q_x_mass_by_unit[unit_id] for unit_id in assignment.member_service_unit_ids)
        for cluster_id, assignment in assignment_by_cluster.items()
    }
    if any(not math.isfinite(value) or value <= 0 for value in cluster_qx_mass.values()):
        raise ContractError("every randomized direct Z_T cluster must have positive q_X mass")
    if any(
        assignment.p_c != 0.5 or assignment.stratum_id != "UNSTRATIFIED"
        for assignment in assignment_by_cluster.values()
    ):
        raise ContractError("primary direct Z_T inference requires independent Bernoulli(0.5), unstratified cluster assignment")
    range_width_sum_sq = sum(
        (cluster_qx_mass[cluster_id] / (assignment.p_c * (1.0 - assignment.p_c))) ** 2
        for cluster_id, assignment in assignment_by_cluster.items()
    )
    if not math.isfinite(range_width_sum_sq) or range_width_sum_sq <= 0:
        raise ContractError("direct Z_T Hoeffding range envelope is invalid")

    contributions = []
    for cluster_id, assignment in sorted(assignment_by_cluster.items()):
        weighted_mass = sum(
            q_x_mass_by_unit[unit_id] * v_cont_by_unit[unit_id]
            for unit_id in assignment.member_service_unit_ids
        )
        if weighted_mass > cluster_qx_mass[cluster_id] + 1e-12:
            raise ContractError("observed V_CONT mass exceeds the restricted q_X cluster mass")
        contributions.append(DirectZTObservedClusterContribution(
            assignment=assignment,
            qx_weighted_observed_vcont_mass=weighted_mass,
            weighting_provenance_ref=weighting_provenance_ref,
            observation_bundle_ref=observation_bundle_ref,
            measurement_mode=monitor_config.measurement_mode,
            monitor_id=monitor_config.monitor_id,
            monitor_version=monitor_config.monitor_version,
            monitor_kernel_sha256=monitor_config.joint_kernel_sha256,
            grid_id=grid.grid_id,
            grid_version=grid.grid_version,
            inference_protocol_id="DIRECT-ZT-CLUSTER-HT-HOEFFDING",
            inference_protocol_version="001",
            confidence_level=0.95,
            hoeffding_range_width_sum_sq=range_width_sum_sq,
            range_bound_provenance_ref=(
                f"{weighting_provenance_ref}#HOEFFDING-RANGE-SUMSQ:{range_width_sum_sq:.17g}"
            ),
        ))
    return tuple(contributions)
