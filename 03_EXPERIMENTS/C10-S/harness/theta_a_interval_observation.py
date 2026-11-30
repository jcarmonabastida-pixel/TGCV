"""Passive, vectorial and imperfect interval S3 projection for focal theta_A.

The monitor emits fixed-width ENABLED/admission/PROFILE interval summaries through
a versioned joint sequence kernel. Latent EventHistory paths remain Generator-only;
event_time is not exported as an S3 signal. observation_time, capture_time and
ingestion_time are distinct. Missingness, censoring, delay and invalidity remain
separate observation-channel states. Uncalibrated imperfect measurement forces
Analyzer abstention; only the explicitly ideal complete fixture supports point analysis.
"""
from __future__ import annotations

from dataclasses import dataclass, fields, is_dataclass
from functools import cached_property
from decimal import Decimal
import hashlib
import json
import random
from typing import Literal



def _json_value_without_deepcopy(value):
    """Match dataclasses.asdict's JSON shape without recursively deep-copying leaves."""
    if is_dataclass(value) and not isinstance(value, type):
        return {item.name: _json_value_without_deepcopy(getattr(value, item.name)) for item in fields(value)}
    if isinstance(value, dict):
        return type(value)((_json_value_without_deepcopy(key), _json_value_without_deepcopy(item)) for key, item in value.items())
    if isinstance(value, (tuple, list)):
        converted = (_json_value_without_deepcopy(item) for item in value)
        return type(value)(*converted) if isinstance(value, tuple) and hasattr(value, "_fields") else type(value)(converted)
    return value

from c10s_synthetic_components import (
    ContractError, EventHistory, IntervalGrid, digest,
)


@dataclass(frozen=True)
class IntervalS3Emission:
    """One passive vector emission; missingness and censoring are distinct."""
    enabled: bool | None
    admission_behavior: str | None
    profile_value: str | None
    enabled_status: Literal["OBSERVED", "MISSING", "CENSORED"]
    admission_status: Literal["OBSERVED", "MISSING", "CENSORED"]
    profile_status: Literal["OBSERVED", "MISSING", "CENSORED"]
    observation_status: Literal["OBSERVED", "MISSING", "DELAYED", "INVALID"]


@dataclass(frozen=True)
class IntervalS3KernelRow:
    """One latent interval-vector path and its joint sequence emission law."""
    truth_sequence: tuple[tuple[tuple[bool, str, str], ...], ...]
    observed_sequences: tuple[tuple[tuple[IntervalS3Emission, ...], float], ...]


@dataclass(frozen=True)
class IntervalMonitorConfig:
    monitor_id: str
    monitor_version: str
    coverage_mode: Literal["CONTINUOUS_EVENT_COVERAGE"]
    missing_probability: float
    observation_lag: Decimal
    capture_lag: Decimal
    ingestion_lag: Decimal
    measurement_mode: Literal["IDEAL_PERFECT_COMPLETE", "IMPERFECT_UNCALIBRATED"]
    joint_kernel: tuple[IntervalS3KernelRow, ...] = ()

    def validate(self) -> None:
        if not self.monitor_id or not self.monitor_version:
            raise ContractError("interval monitor identity/version are mandatory")
        if self.coverage_mode != "CONTINUOUS_EVENT_COVERAGE":
            raise ContractError("strict V_cont requires certified continuous event coverage")
        if self.missing_probability != 0.0:
            raise ContractError("legacy independent missing_probability is retired; encode missingness in the joint S3 kernel")
        if (not isinstance(self.observation_lag, Decimal)
                or not isinstance(self.capture_lag, Decimal)
                or not isinstance(self.ingestion_lag, Decimal)
                or not self.observation_lag.is_finite() or not self.capture_lag.is_finite()
                or not self.ingestion_lag.is_finite()
                or self.observation_lag < 0 or self.capture_lag < 0 or self.ingestion_lag < 0):
            raise ContractError("interval observation/capture/ingestion lags must be non-negative Decimal values")
        if self.measurement_mode not in ("IDEAL_PERFECT_COMPLETE", "IMPERFECT_UNCALIBRATED"):
            raise ContractError("interval S3 measurement mode must be explicit")
        if not self.joint_kernel:
            raise ContractError("interval S3 requires an explicit versioned joint vector-emission kernel")
        keys = [row.truth_sequence for row in self.joint_kernel]
        if len(keys) != len(set(keys)):
            raise ContractError("interval S3 joint kernel contains duplicate latent paths")
        for row in self.joint_kernel:
            if not row.truth_sequence:
                raise ContractError("interval S3 kernel latent path cannot be empty")
            for interval_vector in row.truth_sequence:
                if not interval_vector:
                    raise ContractError("interval latent vector must retain at least one within-interval state")
                for enabled, behavior, profile in interval_vector:
                    if type(enabled) is not bool or behavior not in ("ADMIT", "NO_ADMISSION") or profile not in ("STANDARD", "READ_ONLY", "DISABLED"):
                        raise ContractError("invalid interval latent ENABLED/admission/PROFILE vector")
            if not row.observed_sequences:
                raise ContractError("interval S3 kernel row requires joint emission outcomes")
            total = 0.0
            for sequence, probability in row.observed_sequences:
                if len(sequence) != len(row.truth_sequence):
                    raise ContractError("interval S3 emitted sequence must cover the exact latent interval path")
                if not isinstance(probability, (int, float)) or isinstance(probability, bool) or not __import__("math").isfinite(probability) or probability <= 0:
                    raise ContractError("interval S3 joint emission probabilities must be finite and positive")
                total += probability
                for emission in sequence:
                    for value, status, allowed, label in (
                        (emission.enabled, emission.enabled_status, (True, False), "ENABLED"),
                        (emission.admission_behavior, emission.admission_status, ("ADMIT", "NO_ADMISSION"), "admission"),
                        (emission.profile_value, emission.profile_status, ("STANDARD", "READ_ONLY", "DISABLED", "MIXED"), "PROFILE"),
                    ):
                        if status not in ("OBSERVED", "MISSING", "CENSORED"):
                            raise ContractError(f"invalid {label} observation status")
                        if (status == "OBSERVED") != (value is not None):
                            raise ContractError(f"{label} value/status mismatch in joint kernel")
                        if value is not None and value not in allowed:
                            raise ContractError(f"invalid observed {label} signal")
            for sequence, _probability in row.observed_sequences:
                for emission in sequence:
                    if emission.observation_status not in ("OBSERVED", "MISSING", "DELAYED", "INVALID"):
                        raise ContractError("invalid interval S3 record status")
                    if emission.observation_status == "OBSERVED" and (
                        emission.enabled_status != "OBSERVED" or emission.admission_status != "OBSERVED"
                    ):
                        raise ContractError("OBSERVED interval S3 requires observed ENABLED and admission signals")
                    if emission.observation_status == "MISSING" and (
                        emission.enabled_status == "OBSERVED" and emission.admission_status == "OBSERVED"
                    ):
                        raise ContractError("MISSING interval S3 requires an unavailable compliance signal")
            if abs(total - 1.0) > 1e-12:
                raise ContractError("interval S3 joint emission probabilities must sum to one")
        if self.measurement_mode == "IDEAL_PERFECT_COMPLETE":
            for row in self.joint_kernel:
                if len(row.observed_sequences) != 1 or abs(row.observed_sequences[0][1] - 1.0) > 1e-12:
                    raise ContractError("ideal interval S3 requires one deterministic joint emission path")
                for index, emission in enumerate(row.observed_sequences[0][0]):
                    expected = summarize_interval_truth_path(row.truth_sequence[index])
                    if (
                        emission.observation_status != "OBSERVED"
                        or emission.enabled_status != "OBSERVED"
                        or emission.admission_status != "OBSERVED"
                        or (emission.enabled, emission.admission_behavior, emission.profile_value) != expected
                    ):
                        raise ContractError("ideal interval S3 must be perfect and complete by explicit kernel construction")


    @cached_property
    def joint_kernel_sha256(self) -> str:
        payload = tuple(_json_value_without_deepcopy(row) for row in self.joint_kernel)
        raw = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False)
        return hashlib.sha256(raw.encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class IntervalS3Observation:
    observation_id: str
    unit_id: str
    history_id: str
    history_version: str
    interval_index: int
    interval_start: Decimal
    interval_end: Decimal
    observation_time: Decimal
    observed_compliance: bool | None
    observation_status: Literal["OBSERVED", "MISSING", "DELAYED", "INVALID"]
    coverage_mode: Literal["CONTINUOUS_EVENT_COVERAGE"]
    capture_time: Decimal
    ingestion_time: Decimal
    monitor_id: str
    monitor_version: str
    grid_id: str
    grid_version: str
    enabled_observed: bool | None
    admission_behavior_observed: str | None
    profile_value_observed: str | None
    enabled_status: Literal["OBSERVED", "MISSING", "CENSORED"]
    admission_status: Literal["OBSERVED", "MISSING", "CENSORED"]
    profile_status: Literal["OBSERVED", "MISSING", "CENSORED"]
    censoring_status: Literal["NOT_CENSORED", "CENSORED"]
    profile_config_id: str
    profile_config_version: str
    kernel_sha256: str
    measurement_mode: str


def _interval_truth_vector(
    history: EventHistory, left: Decimal, right: Decimal, *, final: bool,
) -> tuple[tuple[bool, str, str], ...]:
    """Generator-only within-interval state path; never copied to S3 evidence."""
    current = history.initial_post_z_state
    for event in history.transitions:
        if event.event_time < left:
            current = event.state_after
        else:
            break
    interval_events = [
        event for event in history.transitions
        if event.event_time >= left and (event.event_time <= right if final else event.event_time < right)
    ]
    states = []
    if not any(event.event_time == left for event in interval_events):
        states.append(current)
    states.extend(event.state_after for event in interval_events)
    if not states:
        states = [current]
    return tuple((state.enabled, state.admission_behavior, state.profile) for state in states)


def summarize_interval_truth_path(
    states: tuple[tuple[bool, str, str], ...],
) -> tuple[bool, str, str]:
    """Project a complete latent path to fixed-width ENABLED/admission/PROFILE signals."""
    if not states:
        raise ContractError("interval truth path cannot be empty")
    enabled_any = any(state[0] for state in states)
    all_admission_rules_hold = all(
        (enabled and behavior == "ADMIT") or (not enabled and behavior == "NO_ADMISSION")
        for enabled, behavior, _profile in states
    )
    if all_admission_rules_hold:
        behavior = "ADMIT" if enabled_any else "NO_ADMISSION"
    else:
        behavior = "NO_ADMISSION" if enabled_any else "ADMIT"
    profiles = {state[2] for state in states}
    profile = next(iter(profiles)) if len(profiles) == 1 else "MIXED"
    return enabled_any, behavior, profile

def interval_truth_sequence(history: EventHistory, grid: IntervalGrid) -> tuple[tuple[tuple[bool, str, str], ...], ...]:
    """Return Generator-side interval vectors for building a sealed synthetic kernel."""
    history.validate(require_complete=True)
    grid.validate()
    if grid.boundaries[0] != history.support_start or grid.boundaries[-1] != history.support_end:
        raise ContractError("interval monitor grid must cover exact EventHistory support")
    final_index = len(grid.boundaries) - 2
    return tuple(
        _interval_truth_vector(history, left, right, final=(index == final_index))
        for index, (left, right) in enumerate(zip(grid.boundaries, grid.boundaries[1:]))
    )


def project_interval_s3(
    history: EventHistory,
    grid: IntervalGrid,
    config: IntervalMonitorConfig,
    *,
    seed: int,
) -> tuple[IntervalS3Observation, ...]:
    """Project interval truth vectors through one joint, passive S3 kernel.

    The kernel samples the entire vector/time sequence jointly. It can encode
    differential errors, cross-signal dependence, temporal dependence,
    channel-specific missingness and channel-specific censoring. No truth,
    potential outcome, seed or latent path is emitted.
    """
    history.validate(require_complete=True)
    grid.validate()
    config.validate()
    if grid.boundaries[0] != history.support_start or grid.boundaries[-1] != history.support_end:
        raise ContractError("interval monitor grid must cover exact EventHistory support")
    truth_sequence = interval_truth_sequence(history, grid)
    kernel = {row.truth_sequence: row.observed_sequences for row in config.joint_kernel}
    outcomes = kernel.get(truth_sequence)
    if outcomes is None:
        raise ContractError("interval S3 joint kernel does not cover the generated latent vector path")
    rng = random.Random(seed)
    draw = rng.random()
    cumulative = 0.0
    selected = outcomes[-1][0]
    for sequence, probability in outcomes:
        cumulative += probability
        if draw < cumulative:
            selected = sequence
            break
    records = []
    for index, (left, right, emission) in enumerate(zip(grid.boundaries, grid.boundaries[1:], selected)):
        channel_statuses = (emission.enabled_status, emission.admission_status, emission.profile_status)
        available = all(status == "OBSERVED" for status in channel_statuses[:2])
        observation_status = emission.observation_status
        observed_compliance = (
            (emission.enabled is True and emission.admission_behavior == "ADMIT")
            or (emission.enabled is False and emission.admission_behavior == "NO_ADMISSION")
        ) if available and observation_status == "OBSERVED" else None
        censoring_status = "CENSORED" if "CENSORED" in channel_statuses else "NOT_CENSORED"
        observation_time = right + config.observation_lag
        capture_time = observation_time + config.capture_lag
        ingestion_time = capture_time + config.ingestion_lag
        identity = digest((
            history.run_id, history.unit_id, history.history_id, config.monitor_id,
            config.monitor_version, grid.grid_id, grid.grid_version, index, seed,
        ))[:24]
        records.append(IntervalS3Observation(
            observation_id=f"IS3-{identity}", unit_id=history.unit_id,
            history_id=history.history_id, history_version=history.history_version,
            interval_index=index, interval_start=left, interval_end=right,
            observation_time=observation_time,
            observed_compliance=observed_compliance, observation_status=observation_status,
            coverage_mode=config.coverage_mode, capture_time=capture_time,
            ingestion_time=ingestion_time, monitor_id=config.monitor_id,
            monitor_version=config.monitor_version, grid_id=grid.grid_id,
            grid_version=grid.grid_version, enabled_observed=emission.enabled,
            admission_behavior_observed=emission.admission_behavior,
            profile_value_observed=emission.profile_value,
            enabled_status=emission.enabled_status,
            admission_status=emission.admission_status,
            profile_status=emission.profile_status, censoring_status=censoring_status,
            profile_config_id=history.profile_config_id,
            profile_config_version=history.profile_config_version,
            kernel_sha256=config.joint_kernel_sha256,
            measurement_mode=config.measurement_mode,
        ))
    return tuple(records)


def validate_interval_s3_observations(
    records: tuple[IntervalS3Observation, ...],
    history: EventHistory,
    grid: IntervalGrid,
    config: IntervalMonitorConfig,
) -> None:
    """Validate schema/provenance only; never compare emissions with truth."""
    config.validate()
    if not records or len(records) != len(grid.boundaries) - 1:
        raise ContractError("interval S3 observations must cover every declared grid interval")
    if len({row.observation_id for row in records}) != len(records):
        raise ContractError("interval S3 observation IDs must be unique")
    for index, row in enumerate(records):
        if (row.unit_id, row.history_id, row.history_version) != (
            history.unit_id, history.history_id, history.history_version
        ):
            raise ContractError("interval S3 observation history binding mismatch")
        if (row.interval_index, row.interval_start, row.interval_end) != (
            index, grid.boundaries[index], grid.boundaries[index + 1]
        ):
            raise ContractError("interval S3 observations must exactly cover ordered grid cells")
        if row.coverage_mode != config.coverage_mode:
            raise ContractError("interval S3 coverage declaration differs from monitor config")
        statuses = (row.enabled_status, row.admission_status, row.profile_status)
        values = (row.enabled_observed, row.admission_behavior_observed, row.profile_value_observed)
        allowed = ((True, False), ("ADMIT", "NO_ADMISSION"), ("STANDARD", "READ_ONLY", "DISABLED", "MIXED"))
        for value, status, valid_values in zip(values, statuses, allowed):
            if status not in ("OBSERVED", "MISSING", "CENSORED"):
                raise ContractError("invalid interval S3 channel status")
            if (status == "OBSERVED") != (value is not None):
                raise ContractError("interval S3 channel value/status mismatch")
            if value is not None and value not in valid_values:
                raise ContractError("invalid interval S3 channel signal")
        if row.observation_status not in ("OBSERVED", "MISSING", "DELAYED", "INVALID"):
            raise ContractError("invalid interval S3 aggregate observation status")
        available = all(status == "OBSERVED" for status in statuses[:2])
        expected_compliance = (
            (row.enabled_observed is True and row.admission_behavior_observed == "ADMIT")
            or (row.enabled_observed is False and row.admission_behavior_observed == "NO_ADMISSION")
        ) if available else None
        if row.observation_status == "OBSERVED":
            if not available or row.observed_compliance != expected_compliance:
                raise ContractError("OBSERVED interval compliance must derive from available ENABLED/admission signals")
        elif row.observed_compliance is not None:
            raise ContractError("MISSING/DELAYED/INVALID interval records are not admissible for point analysis")
        if row.observation_status == "MISSING" and available:
            raise ContractError("MISSING interval status requires an unavailable compliance signal")
        expected_censoring = "CENSORED" if "CENSORED" in statuses else "NOT_CENSORED"
        if row.censoring_status != expected_censoring:
            raise ContractError("interval censoring status must remain distinct from missingness")
        if (row.observation_time < row.interval_end
                or row.capture_time < row.observation_time
                or row.ingestion_time < row.capture_time):
            raise ContractError("interval S3 observation/capture/ingestion chronology is invalid")
        if (row.monitor_id, row.monitor_version, row.grid_id, row.grid_version) != (
            config.monitor_id, config.monitor_version, grid.grid_id, grid.grid_version
        ):
            raise ContractError("interval S3 monitor/grid identity mismatch")
        if (row.profile_config_id, row.profile_config_version) != (
            history.profile_config_id, history.profile_config_version
        ):
            raise ContractError("interval S3 PROFILE configuration identity/version mismatch")
        if row.kernel_sha256 != config.joint_kernel_sha256:
            raise ContractError("interval S3 observation is detached from the configured joint kernel hash")
        if row.measurement_mode != config.measurement_mode:
            raise ContractError("interval S3 measurement mode differs from the configured monitor")
        if (row.observation_time != row.interval_end + config.observation_lag
                or row.capture_time != row.observation_time + config.capture_lag
                or row.ingestion_time != row.capture_time + config.ingestion_lag):
            raise ContractError("interval S3 capture/ingestion lags differ from monitor config")


@dataclass(frozen=True)
class ThetaAIntervalObservationRecord:
    """Realized direct-g_A assignment joined to one interval-only S3 record."""
    run_id: str
    unit_id: str
    history_ref: str
    assignment_bundle_sha256: str
    q_x_sha256: str
    g_a0_sha256: str
    g_a1_sha256: str
    r_common_sha256: str
    assigned_arm: int
    assignment_probability: float
    assigned_vector_sha256: str
    policy_fingerprint: str
    r_common_fingerprint: str
    history_id: str
    history_version: str
    history_content_sha256: str
    observation_id: str
    interval_index: int
    interval_start: Decimal
    interval_end: Decimal
    observation_time: Decimal
    observed_compliance: bool | None
    observation_status: Literal["OBSERVED", "MISSING", "DELAYED", "INVALID"]
    coverage_mode: Literal["CONTINUOUS_EVENT_COVERAGE"]
    capture_time: Decimal
    ingestion_time: Decimal
    monitor_id: str
    monitor_version: str
    grid_id: str
    grid_version: str
    temporal_resolution: Literal["INTERVAL_LEVEL"] = "INTERVAL_LEVEL"
    enabled_observed: bool | None = None
    admission_behavior_observed: str | None = None
    profile_value_observed: str | None = None
    enabled_status: str = "MISSING"
    admission_status: str = "MISSING"
    profile_status: str = "MISSING"
    censoring_status: str = "NOT_CENSORED"
    profile_config_id: str = ""
    profile_config_version: str = ""
    kernel_sha256: str = ""
    measurement_mode: str = ""


def compose_theta_a_interval_s3_records(
    assignments,
    selection,
    histories,
    grids_by_history_ref,
    monitor_configs_by_history_ref,
    seeds_by_unit,
):
    """Compose assignment -> selected realized history -> interval S3, without truth export."""
    if selection.assignment_bundle_sha256 != assignments.result_sha256:
        raise ContractError("interval S3 selection is detached from direct-g_A assignment bundle")
    history_by_id = {history.history_id: history for history in histories}
    if len(history_by_id) != len(histories):
        raise ContractError("duplicate EventHistory IDs in interval S3 composition")
    selected = {unit: (hid, sha, pid) for unit, hid, sha, pid in selection.selected_history_manifest}
    if set(selected) != {row.unit_id for row in assignments.assignments}:
        raise ContractError("interval S3 selection must cover the exact assignment roster")
    if set(seeds_by_unit) != set(selected):
        raise ContractError("one interval-monitor seed is required per assigned unit")
    records = []
    for assignment in assignments.assignments:
        history_id, history_sha, potential_id = selected[assignment.unit_id]
        history = history_by_id.get(history_id)
        if history is None or (
            history.unit_id, history.history_id, history.content_sha256, history.potential_id,
            history.world_id, history.world_version, history.dgp_version,
        ) != (
            assignment.unit_id, history_id, history_sha, potential_id,
            assignments.world_id, assignments.world_version, assignments.dgp_version,
        ):
            raise ContractError("interval S3 selected history does not match realized assignment provenance")
        grid = grids_by_history_ref.get(assignment.history_ref)
        config = monitor_configs_by_history_ref.get(assignment.history_ref)
        if grid is None or config is None:
            raise ContractError("one exact interval grid and monitor config is required per q_X history")
        projected = project_interval_s3(history, grid, config, seed=seeds_by_unit[assignment.unit_id])
        probability = assignment.probability_a1 if assignment.assigned_arm == 1 else assignment.probability_a0
        for row in projected:
            records.append(ThetaAIntervalObservationRecord(
                run_id=history.run_id, unit_id=assignment.unit_id,
                history_ref=assignment.history_ref,
                assignment_bundle_sha256=assignments.result_sha256,
                q_x_sha256=assignments.q_x_sha256, g_a0_sha256=assignments.g_a0_sha256,
                g_a1_sha256=assignments.g_a1_sha256, r_common_sha256=assignments.r_common_sha256,
                assigned_arm=assignment.assigned_arm, assignment_probability=probability,
                assigned_vector_sha256=assignment.assigned_vector_sha256,
                policy_fingerprint=assignment.policy_fingerprint,
                r_common_fingerprint=assignment.r_common_fingerprint,
                history_id=history.history_id, history_version=history.history_version,
                history_content_sha256=history.content_sha256, observation_id=row.observation_id,
                interval_index=row.interval_index, interval_start=row.interval_start,
                interval_end=row.interval_end, observation_time=row.observation_time,
                observed_compliance=row.observed_compliance,
                observation_status=row.observation_status, coverage_mode=row.coverage_mode,
                capture_time=row.capture_time, ingestion_time=row.ingestion_time,
                monitor_id=row.monitor_id, monitor_version=row.monitor_version,
                grid_id=row.grid_id, grid_version=row.grid_version,
                enabled_observed=row.enabled_observed,
                admission_behavior_observed=row.admission_behavior_observed,
                profile_value_observed=row.profile_value_observed,
                enabled_status=row.enabled_status, admission_status=row.admission_status,
                profile_status=row.profile_status, censoring_status=row.censoring_status,
                profile_config_id=row.profile_config_id,
                profile_config_version=row.profile_config_version,
                kernel_sha256=row.kernel_sha256,
                measurement_mode=row.measurement_mode,
            ))
    return tuple(records)


def candidate_from_theta_a_interval_records(records):
    from dataclasses import asdict
    from theta_a_observation_harness import ThetaAEvidenceCandidate
    if not records:
        raise ContractError("cannot construct interval theta_A evidence from empty records")
    run_ids = {row.run_id for row in records}
    if len(run_ids) != 1:
        raise ContractError("interval theta_A records contain multiple run identities")
    return ThetaAEvidenceCandidate(next(iter(run_ids)), tuple(asdict(row) for row in records))
