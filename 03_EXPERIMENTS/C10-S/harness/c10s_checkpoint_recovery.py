"""Fail-closed recovery validation for C10-S partition checkpoints.

This module validates persisted evidence only. It never executes assignments.
"""
from __future__ import annotations

import hashlib
import json
from typing import Any, Iterable, Mapping


class CheckpointRecoveryError(ValueError):
    """Invalid checkpoint identity, committed prefix, or provenance segments."""



def _stable_decision_binding(binding: Mapping[str, Any]) -> dict:
    """Scientific identity excluding runner and sidecar provenance."""
    return {key: value for key, value in binding.items()
            if key not in {"runner_implementation", "sidecar_sha256"}}


def same_scientific_binding(historical: Mapping[str, Any], current: Mapping[str, Any]) -> bool:
    """Require exact decision/design/bank/DGP/pipeline identity across revisions."""
    return _stable_decision_binding(historical) == _stable_decision_binding(current)

V1_SCHEMA = "TGCV-C10S-THETA-A-PARTITION-CHECKPOINT-1"
V2_SCHEMA = "TGCV-C10S-THETA-A-PARTITION-CHECKPOINT-2"


def _canonical_json(value: Any) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)


def _assignment_key(row: Mapping[str, Any]) -> tuple:
    try:
        return (row["scenario_id"], row["scenario_version"], row["n_units"],
                row["outer_world_id"], row["assignment_replicate"])
    except (KeyError, TypeError) as exc:
        raise CheckpointRecoveryError("record is missing its exact scenario×N×M×R key") from exc


def _assignment_index(assignments: Iterable[Any]) -> dict[tuple, Any]:
    index = {}
    for item in assignments:
        row = item if isinstance(item, Mapping) else vars(item)
        key = _assignment_key(row)
        if key in index:
            raise CheckpointRecoveryError("seed-bank assignments contain duplicate keys")
        index[key] = row
    return index


def _validate_records(payload: bytes, count: int, expected: Mapping, family: str, outer: str) -> tuple:
    if not payload.endswith(b"\n"):
        raise CheckpointRecoveryError("committed JSONL prefix must end at a complete record boundary")
    try:
        lines = payload.decode("utf-8").splitlines()
        if any(not line.strip() for line in lines):
            raise CheckpointRecoveryError("committed JSONL prefix cannot contain blank records")
        rows = tuple(json.loads(line) for line in lines)
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise CheckpointRecoveryError(f"committed JSONL prefix is invalid: {exc}") from exc
    if len(rows) != count:
        raise CheckpointRecoveryError("manifest count differs from committed JSONL record count")
    expected_order = list(expected)
    if count > len(expected_order):
        raise CheckpointRecoveryError("committed count exceeds the declared partition assignment roster")
    actual_order = [_assignment_key(row) for row in rows if isinstance(row, dict)]
    if actual_order != expected_order[:count]:
        raise CheckpointRecoveryError("committed records are not the exact ordered prefix of the frozen partition plan")
    seen = set()
    for row in rows:
        if not isinstance(row, dict):
            raise CheckpointRecoveryError("every committed JSONL record must be an object")
        key = _assignment_key(row)
        if key not in expected or key in seen:
            raise CheckpointRecoveryError("committed records contain an undeclared or duplicate assignment")
        assignment = expected[key]
        if (row.get("outer_world_id") != outer or assignment.get("world_family_id") != family
                or assignment.get("outer_world_id") != outer):
            raise CheckpointRecoveryError("record or seed assignment belongs to another partition")
        salt_hash = hashlib.sha256(
            _canonical_json(assignment["randomization_salt"]).encode("utf-8")
        ).hexdigest()
        if (row.get("world_id") != assignment.get("world_id")
                or row.get("run_id") != assignment.get("run_id")
                or row.get("dgp_profile_sha256") != assignment.get("dgp_profile_sha256")
                or row.get("assignment_randomization_sha256") != salt_hash):
            raise CheckpointRecoveryError("record provenance differs from its exact frozen seed assignment")
        seen.add(key)
    return rows


def validate_legacy_checkpoint_v1(
    manifest: Mapping[str, Any], record_bytes: bytes, assignments: Iterable[Any], *,
    world_family_id: str, outer_world_id: str, bank_identity: Mapping[str, Any],
    decision_binding: Mapping[str, Any], source_commit: str,
) -> dict:
    """Validate only the committed prefix of a historical v1 checkpoint."""
    exact = {
        "schema": V1_SCHEMA, "world_family_id": world_family_id,
        "outer_world_id": outer_world_id, "evaluation_seed_bank": dict(bank_identity),
        "decision_binding": dict(decision_binding), "execution_source_commit": source_commit,
    }
    if any(manifest.get(key) != value for key, value in exact.items()):
        raise CheckpointRecoveryError("legacy checkpoint identity differs from the frozen partition contract")
    count, byte_count = manifest.get("completed_record_count"), manifest.get("record_file_bytes")
    planned = manifest.get("planned_record_count")
    if (type(count) is not int or count < 1 or type(byte_count) is not int or byte_count < 1
            or type(planned) is not int or planned < count):
        raise CheckpointRecoveryError("legacy checkpoint count/byte length/planned count is invalid")
    if len(record_bytes) < byte_count:
        raise CheckpointRecoveryError("record payload is shorter than its committed checkpoint prefix")
    committed = record_bytes[:byte_count]
    actual_sha = hashlib.sha256(committed).hexdigest()
    if actual_sha != manifest.get("record_file_sha256"):
        raise CheckpointRecoveryError("legacy committed-prefix SHA-256 differs")
    expected = _assignment_index(assignments)
    if planned != len(expected) or manifest.get("record_file") != f"replicate-records-{world_family_id}-{outer_world_id}.jsonl":
        raise CheckpointRecoveryError("legacy planned roster or record filename differs from the exact partition")
    rows = _validate_records(committed, count, expected, world_family_id, outer_world_id)
    binding = decision_binding
    legacy_segment = {
        "record_start_index": 0, "record_end_index_exclusive": count,
        "source_commit": source_commit,
        "runner_commit": binding["runner_implementation"]["commit_sha"],
        "runner_blob_sha1": binding["runner_implementation"]["git_blob_sha1"],
        "adapter_sha256": None,
        "dgp_implementation": dict(binding["dgp_implementation"]),
        "world_pipeline_implementation": dict(binding["world_pipeline_implementation"]),
        "provenance_kind": "HISTORICAL_CHECKPOINT_V1",
    }
    return {
        "committed_payload": committed, "records": rows, "record_count": count,
        "record_sha256": actual_sha, "ignored_tail_bytes": len(record_bytes) - byte_count,
        "legacy_segment": legacy_segment,
    }


def validate_execution_segments(segments: Iterable[Mapping[str, Any]], record_count: int) -> tuple:
    """Require ordered, contiguous, non-overlapping implementation provenance."""
    rows = tuple(dict(row) for row in segments)
    if not rows or type(record_count) is not int or record_count < 1:
        raise CheckpointRecoveryError("at least one provenance segment and a positive record count are required")
    cursor = 0
    for row in rows:
        start, end = row.get("record_start_index"), row.get("record_end_index_exclusive")
        if type(start) is not int or type(end) is not int or start != cursor or end <= start:
            raise CheckpointRecoveryError("execution segments must be contiguous, ordered and non-overlapping")
        for field in ("source_commit", "runner_commit", "runner_blob_sha1"):
            value = row.get(field)
            if not isinstance(value, str) or len(value) != 40 or any(c not in "0123456789abcdef" for c in value):
                raise CheckpointRecoveryError(f"execution segment has invalid {field}")
        value = row.get("adapter_sha256")
        if row.get("provenance_kind") == "HISTORICAL_CHECKPOINT_V1":
            if value is not None:
                raise CheckpointRecoveryError("historical v1 segment must not claim a recovery adapter")
        elif not isinstance(value, str) or len(value) != 64 or any(c not in "0123456789abcdef" for c in value):
            raise CheckpointRecoveryError("new execution segment requires a valid adapter_sha256")
        cursor = end
    if cursor != record_count:
        raise CheckpointRecoveryError("execution segments do not cover the committed record prefix exactly")
    return rows


def build_checkpoint_v2_manifest(*, legacy_manifest: Mapping[str, Any], recovery: Mapping[str, Any]) -> dict:
    """Wrap a verified v1 prefix in v2 without relabelling historical records."""
    count = recovery["record_count"]
    segment = dict(recovery["legacy_segment"])
    segments = validate_execution_segments((segment,), count)
    return {
        "schema": V2_SCHEMA,
        "world_family_id": legacy_manifest["world_family_id"],
        "outer_world_id": legacy_manifest["outer_world_id"],
        "planned_record_count": legacy_manifest["planned_record_count"],
        "completed_record_count": count,
        "evaluation_seed_bank": legacy_manifest["evaluation_seed_bank"],
        "decision_binding": legacy_manifest["decision_binding"],
        "record_file": legacy_manifest["record_file"],
        "record_file_bytes": len(recovery["committed_payload"]),
        "record_file_sha256": recovery["record_sha256"],
        "historical_checkpoint": {
            "schema": V1_SCHEMA,
            "source_commit": legacy_manifest["execution_source_commit"],
            "completed_record_count": count,
            "record_file_bytes": legacy_manifest["record_file_bytes"],
            "record_file_sha256": recovery["record_sha256"],
        },
        "execution_segments": list(segments),
        "ignored_legacy_tail_bytes": recovery["ignored_tail_bytes"],
    }


def extend_checkpoint_v2_manifest(
    manifest: Mapping[str, Any], full_record_bytes: bytes, *,
    new_record_count: int, new_segment: Mapping[str, Any],
) -> dict:
    """Append a later implementation segment without rewriting the legacy prefix."""
    if manifest.get("schema") != V2_SCHEMA:
        raise CheckpointRecoveryError("only a v2 checkpoint can be extended")
    old_count, old_bytes = manifest.get("completed_record_count"), manifest.get("record_file_bytes")
    if type(old_count) is not int or type(old_bytes) is not int or type(new_record_count) is not int or new_record_count < 1:
        raise CheckpointRecoveryError("existing v2 counters or appended count are invalid")
    if len(full_record_bytes) <= old_bytes:
        raise CheckpointRecoveryError("new segment must append at least one complete record")
    appended = full_record_bytes[old_bytes:]
    if not appended.endswith(b"\n"):
        raise CheckpointRecoveryError("appended segment must end at a complete JSONL record boundary")
    try:
        appended_rows = [json.loads(line) for line in appended.decode("utf-8").splitlines()]
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise CheckpointRecoveryError(f"appended segment is invalid JSONL: {exc}") from exc
    if len(appended_rows) != new_record_count or any(not isinstance(row, dict) for row in appended_rows):
        raise CheckpointRecoveryError("appended JSONL record count differs from the declared new segment count")
    if hashlib.sha256(full_record_bytes[:old_bytes]).hexdigest() != manifest.get("record_file_sha256"):
        raise CheckpointRecoveryError("append operation changed the historical committed prefix")
    if not full_record_bytes.endswith(b"\n"):
        raise CheckpointRecoveryError("new checkpoint must end at a complete JSONL record boundary")
    segment = dict(new_segment)
    segment.update({"record_start_index": old_count, "record_end_index_exclusive": old_count + new_record_count})
    segments = validate_execution_segments(
        tuple(manifest.get("execution_segments", ())) + (segment,), old_count + new_record_count,
    )
    updated = dict(manifest)
    updated.update({
        "completed_record_count": old_count + new_record_count,
        "record_file_bytes": len(full_record_bytes),
        "record_file_sha256": hashlib.sha256(full_record_bytes).hexdigest(),
        "execution_segments": list(segments),
    })
    return updated


def validate_checkpoint_v2_manifest(
    manifest: Mapping[str, Any], record_bytes: bytes, assignments: Iterable[Any], *,
    world_family_id: str, outer_world_id: str, bank_identity: Mapping[str, Any],
    decision_binding: Mapping[str, Any],
) -> dict:
    """Validate a v2 prefix, every assignment identity, and provenance coverage."""
    exact = {
        "schema": V2_SCHEMA, "world_family_id": world_family_id,
        "outer_world_id": outer_world_id, "evaluation_seed_bank": dict(bank_identity),
    }
    if (any(manifest.get(key) != value for key, value in exact.items())
            or not isinstance(manifest.get("decision_binding"), Mapping)
            or not same_scientific_binding(manifest["decision_binding"], decision_binding)):
        raise CheckpointRecoveryError("v2 checkpoint identity differs from the frozen partition/scientific contract")
    count, byte_count = manifest.get("completed_record_count"), manifest.get("record_file_bytes")
    planned = manifest.get("planned_record_count")
    if (type(count) is not int or count < 1 or type(byte_count) is not int or byte_count < 1
            or type(planned) is not int or planned < count or len(record_bytes) < byte_count):
        raise CheckpointRecoveryError("v2 count/byte length/planned count is invalid or payload is truncated")
    if manifest.get("record_file") != f"replicate-records-{world_family_id}-{outer_world_id}.jsonl":
        raise CheckpointRecoveryError("v2 record filename differs from the exact partition")
    committed = record_bytes[:byte_count]
    actual_sha = hashlib.sha256(committed).hexdigest()
    if actual_sha != manifest.get("record_file_sha256"):
        raise CheckpointRecoveryError("v2 committed-prefix SHA-256 differs")
    expected = _assignment_index(assignments)
    if planned != len(expected):
        raise CheckpointRecoveryError("v2 planned count differs from the exact partition assignment roster")
    rows = _validate_records(committed, count, expected, world_family_id, outer_world_id)
    segments = validate_execution_segments(manifest.get("execution_segments", ()), count)
    historical = manifest.get("historical_checkpoint", {})
    first = segments[0]
    historical_count = historical.get("completed_record_count")
    historical_bytes = historical.get("record_file_bytes")
    if (historical.get("schema") != V1_SCHEMA
            or type(historical_count) is not int or historical_count != first["record_end_index_exclusive"]
            or historical.get("source_commit") != first["source_commit"]
            or first.get("provenance_kind") != "HISTORICAL_CHECKPOINT_V1"
            or type(historical_bytes) is not int or historical_bytes < 1 or historical_bytes > byte_count
            or hashlib.sha256(committed[:historical_bytes]).hexdigest() != historical.get("record_file_sha256")
            or len(committed[:historical_bytes].splitlines()) != historical_count):
        raise CheckpointRecoveryError("v2 historical segment does not preserve exact legacy prefix provenance")
    return {
        "committed_payload": committed, "records": rows, "record_count": count,
        "record_sha256": actual_sha, "segments": segments,
        "ignored_tail_bytes": len(record_bytes) - byte_count,
    }
