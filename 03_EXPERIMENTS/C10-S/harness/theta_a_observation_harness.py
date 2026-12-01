"""Focal g_A observation evidence firewall for C10-S.

This module seals only passive S3 records linked to a realized, directly
assigned joint g_A policy. It does not estimate theta_A and does not expose
DGP truth, q_X target masses, potential outcomes, or latent states.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from decimal import Decimal
import hashlib
import json
from typing import Any, Sequence

from c10s_synthetic_components import ThetaAS3ObservationRecord, ContractError


SCHEMA = "C10S-THETA-A-S3-OBSERVATION-001"
ALLOWED_FIELDS = frozenset(ThetaAS3ObservationRecord.__dataclass_fields__)


def _plain(value: Any) -> Any:
    if isinstance(value, Decimal):
        return str(value)
    if isinstance(value, dict):
        return {str(k): _plain(v) for k, v in sorted(value.items())}
    if isinstance(value, (tuple, list)):
        return [_plain(v) for v in value]
    return value


def _hash(value: Any) -> str:
    raw = json.dumps(_plain(value), sort_keys=True, separators=(",", ":"),
                     ensure_ascii=False, allow_nan=False)
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class ThetaAEvidenceCandidate:
    run_id: str
    rows: tuple[dict[str, Any], ...]


@dataclass(frozen=True)
class SealedThetaAEvidence:
    run_id: str
    rows: tuple[dict[str, Any], ...]
    manifest: dict[str, Any]
    sha256: str


class ThetaASealer:
    """Strict allow-list, identity, timing, and assignment-consistency checks."""

    version = "c10s-theta-a-sealer-0.1"

    def seal(self, candidate: ThetaAEvidenceCandidate) -> SealedThetaAEvidence:
        if not candidate.run_id or not candidate.rows:
            raise ContractError("theta_A evidence requires run identity and non-empty rows")
        seen_observations: set[str] = set()
        unit_contracts: dict[str, tuple[Any, ...]] = {}
        normalised_rows: list[dict[str, Any]] = []
        for row in candidate.rows:
            if set(row) != ALLOWED_FIELDS:
                raise ContractError("theta_A row violates the S3 evidence allow-list")
            if row["run_id"] != candidate.run_id:
                raise ContractError("theta_A row run_id mismatch")
            required_strings = ("unit_id", "history_ref", "assignment_bundle_sha256",
                                "q_x_sha256", "g_a0_sha256", "g_a1_sha256", "r_common_sha256",
                                "assigned_vector_sha256",
                                "policy_fingerprint", "r_common_fingerprint", "history_id",
                                "observation_id", "profile_config_id", "profile_config_version",
                                "s3_config_id", "s3_config_version")
            if any(not isinstance(row[k], str) or not row[k] for k in required_strings):
                raise ContractError("theta_A evidence contains missing identity or version fields")
            if type(row["assigned_arm"]) is not int or row["assigned_arm"] not in (0, 1):
                raise ContractError("theta_A assigned_arm must be 0 or 1")
            probability = row["assignment_probability"]
            if (not isinstance(probability, (int, float)) or isinstance(probability, bool)
                    or not 0.0 < probability <= 1.0):
                raise ContractError("theta_A assignment probability must be in (0,1]")
            if row["temporal_resolution"] != "POINT_SAMPLE":
                raise ContractError("unsupported temporal resolution in theta_A evidence")
            if row["enabled_status"] not in ("OBSERVED", "MISSING"):
                raise ContractError("invalid ENABLED missingness status")
            if row["admission_status"] not in ("OBSERVED", "MISSING"):
                raise ContractError("invalid admission missingness status")
            if row["profile_status"] not in ("OBSERVED", "MISSING"):
                raise ContractError("invalid PROFILE missingness status")
            for value, status, label in (
                (row["enabled_observed"], row["enabled_status"], "ENABLED"),
                (row["admission_behavior_observed"], row["admission_status"], "admission"),
                (row["profile_value_observed"], row["profile_status"], "PROFILE"),
            ):
                if (status == "MISSING") != (value is None):
                    raise ContractError(f"{label} value and missingness status disagree")
            times = (row["observation_time"], row["capture_time"], row["ingestion_time"])
            if any(not isinstance(t, Decimal) or not t.is_finite() for t in times):
                raise ContractError("theta_A observation timestamps must be finite Decimal values")
            if not times[0] <= times[1] <= times[2]:
                raise ContractError("theta_A observation/capture/ingestion times are not ordered")
            oid = row["observation_id"]
            if oid in seen_observations:
                raise ContractError("duplicate theta_A observation_id")
            seen_observations.add(oid)
            unit = row["unit_id"]
            assignment_contract = (row["assignment_bundle_sha256"], row["q_x_sha256"],
                                   row["g_a0_sha256"], row["g_a1_sha256"],
                                   row["r_common_sha256"], row["assigned_arm"],
                                   row["assigned_vector_sha256"], row["policy_fingerprint"],
                                   row["r_common_fingerprint"], row["history_ref"], row["history_id"])
            if unit in unit_contracts and unit_contracts[unit] != assignment_contract:
                raise ContractError("inconsistent g_A assignment/history across a unit's observations")
            unit_contracts[unit] = assignment_contract
            normalised_rows.append(dict(row))
        # Do not reject a sparse realized arm at sealing time. Randomized
        # assignment positivity is a design property; realized sample support
        # is an Analyzer identification condition and must yield abstention,
        # not a sealing crash.
        manifest = {"run_id": candidate.run_id, "schema": SCHEMA,
                    "sealer_version": self.version, "row_count": len(normalised_rows),
                    "unit_count": len(unit_contracts),
                    "temporal_resolution": "POINT_SAMPLE"}
        payload = {"manifest": manifest, "rows": normalised_rows}
        return SealedThetaAEvidence(candidate.run_id, tuple(normalised_rows),
                                    manifest, _hash(payload))


def candidate_from_s3_records(
    records: Sequence[ThetaAS3ObservationRecord],
) -> ThetaAEvidenceCandidate:
    if not records:
        raise ContractError("cannot construct theta_A evidence from empty S3 records")
    run_ids = {record.run_id for record in records}
    if len(run_ids) != 1:
        raise ContractError("theta_A S3 records contain multiple run identities")
    return ThetaAEvidenceCandidate(next(iter(run_ids)),
                                   tuple(asdict(record) for record in records))


class ThetaAIntervalSealer:
    """Seal interval-level focal S3 observations behind a strict evidence allow-list."""
    version = "c10s-theta-a-interval-sealer-0.2"

    def seal(self, candidate: ThetaAEvidenceCandidate) -> SealedThetaAEvidence:
        from theta_a_interval_observation import ThetaAIntervalObservationRecord
        allowed = frozenset(ThetaAIntervalObservationRecord.__dataclass_fields__)
        if not candidate.run_id or not candidate.rows:
            raise ContractError("interval theta_A evidence requires run identity and rows")
        seen_ids = set()
        units = {}
        normalised = []
        for row in candidate.rows:
            if set(row) != allowed or row.get("temporal_resolution") != "INTERVAL_LEVEL":
                raise ContractError("interval theta_A row violates its closed schema")
            if row["run_id"] != candidate.run_id:
                raise ContractError("interval theta_A run identity mismatch")
            strings = ("unit_id", "history_ref", "assignment_bundle_sha256", "q_x_sha256",
                       "g_a0_sha256", "g_a1_sha256", "r_common_sha256",
                       "assigned_vector_sha256", "policy_fingerprint", "r_common_fingerprint",
                       "history_id", "history_version", "history_content_sha256",
                       "observation_id", "monitor_id", "monitor_version",
                       "grid_id", "grid_version", "profile_config_id",
                       "profile_config_version", "kernel_sha256", "measurement_mode")
            if any(not isinstance(row[k], str) or not row[k] for k in strings):
                raise ContractError("interval theta_A identity/version fields are mandatory")
            if type(row["assigned_arm"]) is not int or row["assigned_arm"] not in (0, 1):
                raise ContractError("interval theta_A assigned arm must be binary")
            p = row["assignment_probability"]
            if not isinstance(p, (int, float)) or isinstance(p, bool) or not 0.0 < p <= 1.0:
                raise ContractError("interval theta_A assignment probability must be in (0,1]")
            if row["coverage_mode"] != "CONTINUOUS_EVENT_COVERAGE":
                raise ContractError("strict interval continuity requires certified continuous coverage")
            vector_values = (
                row["enabled_observed"], row["admission_behavior_observed"], row["profile_value_observed"],
            )
            vector_statuses = (
                row["enabled_status"], row["admission_status"], row["profile_status"],
            )
            vector_allowed = (
                (True, False), ("ADMIT", "NO_ADMISSION"), ("STANDARD", "READ_ONLY", "DISABLED", "MIXED"),
            )
            for value, status, allowed_values in zip(vector_values, vector_statuses, vector_allowed):
                if status not in ("OBSERVED", "MISSING", "CENSORED"):
                    raise ContractError("invalid interval S3 vector-channel status")
                if (status == "OBSERVED") != (value is not None):
                    raise ContractError("interval S3 vector-channel value/status mismatch")
                if value is not None and value not in allowed_values:
                    raise ContractError("invalid interval S3 channel signal")
            vector_available = all(status == "OBSERVED" for status in vector_statuses[:2])
            derived_compliance = (
                (row["enabled_observed"] is True and row["admission_behavior_observed"] == "ADMIT")
                or (row["enabled_observed"] is False and row["admission_behavior_observed"] == "NO_ADMISSION")
            ) if vector_available and row["observation_status"] == "OBSERVED" else None
            if row["observed_compliance"] != derived_compliance:
                raise ContractError("interval compliance is not derived from admissible ENABLED/admission signals")
            if row["observation_status"] not in ("OBSERVED", "MISSING", "DELAYED", "INVALID"):
                raise ContractError("invalid interval S3 record status")
            if row["observation_status"] == "OBSERVED" and not vector_available:
                raise ContractError("OBSERVED interval status requires observed ENABLED/admission channels")
            if row["observation_status"] == "MISSING" and vector_available:
                raise ContractError("MISSING interval status requires an unavailable compliance channel")
            expected_censoring = "CENSORED" if "CENSORED" in vector_statuses else "NOT_CENSORED"
            if row["censoring_status"] != expected_censoring:
                raise ContractError("interval censoring must remain distinct from missingness")
            if row["observation_status"] not in ("OBSERVED", "MISSING"):
                raise ContractError("invalid interval observation status")
            value = row["observed_compliance"]
            if (row["observation_status"] == "OBSERVED") != (type(value) is bool):
                raise ContractError("only OBSERVED interval records may carry point compliance")
            if value is not None and type(value) is not bool:
                raise ContractError("interval compliance observation must be Boolean or missing")
            if type(row["interval_index"]) is not int or row["interval_index"] < 0:
                raise ContractError("interval index must be a non-negative integer")
            times = (row["interval_start"], row["interval_end"], row["observation_time"], row["capture_time"], row["ingestion_time"])
            if any(not isinstance(t, Decimal) or not t.is_finite() for t in times):
                raise ContractError("interval observation times must be finite Decimal values")
            if not times[0] < times[1] <= times[2] <= times[3] <= times[4]:
                raise ContractError("interval/capture/ingestion chronology is invalid")
            if row["observation_id"] in seen_ids:
                raise ContractError("duplicate interval observation ID")
            seen_ids.add(row["observation_id"])
            unit = row["unit_id"]
            assignment = tuple(row[k] for k in (
                "assignment_bundle_sha256", "q_x_sha256", "g_a0_sha256", "g_a1_sha256",
                "r_common_sha256", "assigned_arm", "assignment_probability",
                "assigned_vector_sha256", "policy_fingerprint", "r_common_fingerprint",
                "history_ref", "history_id", "history_version", "history_content_sha256",
                "profile_config_id", "profile_config_version", "kernel_sha256", "measurement_mode",
            ))
            contract = units.setdefault(unit, {"assignment": assignment, "rows": []})
            if contract["assignment"] != assignment:
                raise ContractError("interval observations vary in unit-level assignment/history provenance")
            contract["rows"].append(row)
            normalised.append(dict(row))
        common_grid = None
        common_intervals = None
        for unit, contract in units.items():
            rows = sorted(contract["rows"], key=lambda x: x["interval_index"])
            if [x["interval_index"] for x in rows] != list(range(len(rows))):
                raise ContractError(f"interval coverage has gaps or duplicate indices for unit {unit}")
            grid = (rows[0]["grid_id"], rows[0]["grid_version"])
            bounds = tuple((x["interval_start"], x["interval_end"]) for x in rows)
            if any((x["grid_id"], x["grid_version"]) != grid for x in rows):
                raise ContractError("grid identity changes within a unit")
            if common_grid is None:
                common_grid, common_intervals = grid, bounds
            elif grid != common_grid or bounds != common_intervals:
                raise ContractError("all q_X units must share the exact same interval grid")
            if any(a[1] != b[0] for a, b in zip(bounds, bounds[1:])):
                raise ContractError("interval coverage must be contiguous without gaps or overlaps")
        kernel_hashes = {row["kernel_sha256"] for row in normalised}
        measurement_modes = {row["measurement_mode"] for row in normalised}
        if len(kernel_hashes) != 1 or any(len(value) != 64 for value in kernel_hashes):
            raise ContractError("interval theta_A evidence must bind one SHA-256 joint-kernel identity")
        if len(measurement_modes) != 1 or not measurement_modes.issubset({"IDEAL_PERFECT_COMPLETE", "IMPERFECT_UNCALIBRATED"}):
            raise ContractError("interval theta_A evidence must bind one explicit measurement mode")
        if "IDEAL_PERFECT_COMPLETE" in measurement_modes and any(
            row["observation_status"] != "OBSERVED"
            or row["enabled_status"] != "OBSERVED"
            or row["admission_status"] != "OBSERVED"
            or row["profile_status"] != "OBSERVED"
            or row["censoring_status"] == "CENSORED"
            for row in normalised
        ):
            raise ContractError("ideal complete S3 evidence cannot contain missing/delayed/invalid/censored rows")
        manifest = {"run_id": candidate.run_id, "schema": "C10S-THETA-A-S3-INTERVAL-002",
                    "sealer_version": self.version, "row_count": len(normalised),
                    "unit_count": len(units), "temporal_resolution": "INTERVAL_LEVEL",
                    "grid_id": common_grid[0], "grid_version": common_grid[1],
                    "interval_count_per_unit": len(common_intervals),
                    "kernel_sha256": next(iter(kernel_hashes)),
                    "measurement_mode": next(iter(measurement_modes))}
        payload = {"manifest": manifest, "rows": normalised}
        return SealedThetaAEvidence(candidate.run_id, tuple(normalised), manifest, _hash(payload))
