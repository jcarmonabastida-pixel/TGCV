"""Non-confirmatory C10-S runner-loop and checkpoint I/O cost diagnostic.

Uses a small, separately namespaced synthetic calibration seed plan (never the
frozen evaluation bank) to measure DGP/Analyzer/Evaluator and record-capture
costs. A separate byte-for-byte representative JSONL workload compares the
runner's current per-record fsync policy with checkpoint-cadence fsync. It
never imports or invokes theta_a_confirmatory_runner.
"""
from __future__ import annotations

from dataclasses import asdict
import hashlib
import json
import os
from pathlib import Path
import platform
import tempfile
import sys
import time

from theta_a_calibration_dgp import ThetaACalibrationDGPFactory
from theta_a_calibration_protocol import (
    OuterWorldSamplingContract,
    ThetaACalibrationDesign,
    build_theta_a_candidate_scenario_roster,
    build_theta_a_seed_bank,
    capture_theta_a_replicate,
    theta_a_pipeline_inference_options,
)


N_UNITS = 738
DIAGNOSTIC_REPLICATES = 2
PENDING_BY_PARTITION = {
    ("THETA_A_NEGATIVE_BASE_V1", "outer-000000"): 575,
    ("THETA_A_NEGATIVE_BASE_V1", "outer-000001"): 375,
    ("THETA_A_NULL_BASE_V1", "outer-000000"): 550,
    ("THETA_A_NULL_BASE_V1", "outer-000001"): 425,
    ("THETA_A_INTERACTION_BASE_V1", "outer-000000"): 2350,
    ("THETA_A_INTERACTION_BASE_V1", "outer-000001"): 2375,
}


def _checkpoint(path: Path, record_path: Path, count: int) -> float:
    started = time.perf_counter()
    payload = record_path.read_bytes()
    manifest = {
        "schema": "TGCV-C10S-NONCONFIRMATORY-IO-CHECKPOINT-1",
        "completed_record_count": count,
        "record_file_bytes": len(payload),
        "record_file_sha256": hashlib.sha256(payload).hexdigest(),
    }
    temporary = path.with_suffix(".json.tmp")
    temporary.write_text(
        json.dumps(manifest, sort_keys=True, indent=2) + "\n",
        encoding="utf-8",
    )
    os.replace(temporary, path)
    return time.perf_counter() - started


def profile_storage(record: dict, record_count: int, *, sync_every_record: bool) -> dict:
    """Exercise representative JSONL serialization, fsync and atomic checkpoints."""
    if record_count < 1:
        raise ValueError("record_count must be positive")
    with tempfile.TemporaryDirectory(prefix="c10s-runner-io-") as directory:
        root = Path(directory)
        record_path = root / "replicate-records.jsonl"
        checkpoint_path = root / "checkpoint-manifest.json"
        serialization_seconds = 0.0
        write_seconds = 0.0
        fsync_seconds = 0.0
        checkpoint_seconds = 0.0
        fsync_calls = 0
        checkpoint_calls = 0
        with record_path.open("w", encoding="utf-8", newline="\n") as stream:
            for index in range(record_count):
                serial_started = time.perf_counter()
                row = dict(record)
                row["assignment_replicate"] = index
                line = json.dumps(
                    row, sort_keys=True, separators=(",", ":"),
                    ensure_ascii=False, allow_nan=False,
                ) + "\n"
                serialization_seconds += time.perf_counter() - serial_started

                write_started = time.perf_counter()
                stream.write(line)
                write_seconds += time.perf_counter() - write_started

                checkpoint_due = index == 0 or (index + 1) % 25 == 0
                sync_due = sync_every_record or checkpoint_due or index == record_count - 1
                if sync_due:
                    sync_started = time.perf_counter()
                    stream.flush()
                    os.fsync(stream.fileno())
                    fsync_seconds += time.perf_counter() - sync_started
                    fsync_calls += 1
                if checkpoint_due:
                    checkpoint_seconds += _checkpoint(
                        checkpoint_path, record_path, index + 1,
                    )
                    checkpoint_calls += 1

        payload = record_path.read_bytes()
        manifest = json.loads(checkpoint_path.read_text(encoding="utf-8")) if checkpoint_path.exists() else {}
        return {
            "record_count": record_count,
            "record_file_bytes": len(payload),
            "record_file_sha256": hashlib.sha256(payload).hexdigest(),
            "serialization_seconds": round(serialization_seconds, 6),
            "write_seconds": round(write_seconds, 6),
            "flush_fsync_seconds": round(fsync_seconds, 6),
            "flush_fsync_calls": fsync_calls,
            "checkpoint_seconds": round(checkpoint_seconds, 6),
            "checkpoint_calls": checkpoint_calls,
            "final_checkpoint_count": manifest.get("completed_record_count"),
            "final_checkpoint_sha256": manifest.get("record_file_sha256"),
            "total_seconds": round(
                serialization_seconds + write_seconds + fsync_seconds + checkpoint_seconds, 6,
            ),
            "seconds_per_record": round(
                (serialization_seconds + write_seconds + fsync_seconds + checkpoint_seconds) / record_count,
                8,
            ),
        }


def profile_synthetic_compute() -> tuple[list[dict], dict]:
    """Run a tiny, namespaced synthetic plan through the DGP pipeline, not the runner."""
    design = ThetaACalibrationDesign(
        scenario_specs=build_theta_a_candidate_scenario_roster(),
        n_grid=(N_UNITS,),
        outer_worlds_m=2,
        assignment_replicates_r=DIAGNOSTIC_REPLICATES,
        confidence_level=0.95,
        namespace="C10S-RUNNER-OVERHEAD-NONCONFIRMATORY-DIAGNOSTIC-1",
        outer_world_sampling=OuterWorldSamplingContract(
            mode="FIXED_FINITE_SET",
            contract_id="C10S-RUNNER-OVERHEAD-DIAGNOSTIC-FIXED-WORLDS",
            contract_version="1",
            target_distribution_id="C10S-RUNNER-OVERHEAD-DIAGNOSTIC-M2",
            target_distribution_version="1",
        ),
    )
    assignments = build_theta_a_seed_bank(design, bank="calibration")
    scenarios = {
        (scenario.scenario_id, scenario.scenario_version): scenario
        for scenario in design.scenario_specs
    }
    rows = []
    family_world_stats = []
    for family_id in sorted({scenario.world_family_id for scenario in design.scenario_specs}):
        for outer_id in ("outer-000000", "outer-000001"):
            factory = ThetaACalibrationDGPFactory()
            selected = [
                assignment for assignment in assignments
                if assignment.world_family_id == family_id
                and assignment.outer_world_id == outer_id
            ]
            if not selected:
                continue
            for assignment in selected:
                scenario = scenarios[(assignment.scenario_id, assignment.scenario_version)]
                inference = theta_a_pipeline_inference_options(design, scenario)
                fixture_key = (
                    assignment.scenario_id, assignment.scenario_version,
                    assignment.n_units, assignment.outer_world_id,
                )
                cache_hit_before = fixture_key in factory._fixture_cache
                pipeline_started = time.perf_counter()
                result = factory.execute_calibration_scenario(
                    assignment, scenario, inference,
                )
                pipeline_seconds = time.perf_counter() - pipeline_started

                capture_started = time.perf_counter()
                record = capture_theta_a_replicate(
                    result, assignment, scenario,
                    requested_confidence_level=inference["theta_a_confidence_level"],
                )
                capture_seconds = time.perf_counter() - capture_started
                rows.append({
                    "world_family_id": family_id,
                    "outer_world_id": outer_id,
                    "scenario_id": assignment.scenario_id,
                    "assignment_replicate": assignment.assignment_replicate,
                    "fixture_cache_hit_before": cache_hit_before,
                    "pipeline_seconds": round(pipeline_seconds, 6),
                    "record_capture_seconds": round(capture_seconds, 6),
                    "record": asdict(record),
                })
            if len(factory._world_bundle_cache) != 1:
                raise RuntimeError("diagnostic partition did not reuse exactly one immutable base world")
            family_world_stats.append({
                "world_family_id": family_id,
                "outer_world_id": outer_id,
                "synthetic_assignment_count": len(selected),
                "base_world_bundle_materializations": len(factory._world_bundle_cache),
                "static_component_cache_entries": len(factory._static_component_cache),
                "fixture_cache_entries": len(factory._fixture_cache),
                "static_component_cache": {
                    key: dict(value)
                    for key, value in factory._static_component_cache.get("__stats__", {}).items()
                },
            })
    if len(rows) != len(assignments):
        raise RuntimeError("diagnostic did not execute its exact small synthetic assignment plan")
    return rows, {
        "synthetic_calibration_plan_assignments": len(assignments),
        "n_units": N_UNITS,
        "m_worlds": 2,
        "r_per_scenario_world": DIAGNOSTIC_REPLICATES,
        "frozen_evaluation_bank_loaded": False,
        "decision_binding_sidecar_loaded": False,
        "confirmatory_seed_assignment_used": False,
        "confirmatory_runner_invoked": False,
        "family_world_cache_stats": family_world_stats,
    }


def build_report() -> dict:
    compute_rows, compute_meta = profile_synthetic_compute()
    representative_record = compute_rows[0]["record"]
    current = profile_storage(representative_record, 1000, sync_every_record=True)
    batched = profile_storage(representative_record, 1000, sync_every_record=False)
    if current["record_file_sha256"] != batched["record_file_sha256"]:
        raise RuntimeError("current and checkpoint-cadence persistence produced different record bytes")
    if current["final_checkpoint_sha256"] != batched["final_checkpoint_sha256"]:
        raise RuntimeError("current and checkpoint-cadence checkpoint hashes differ")

    by_partition = {}
    for family_id, outer_id in PENDING_BY_PARTITION:
        selected = [
            row for row in compute_rows
            if row["world_family_id"] == family_id and row["outer_world_id"] == outer_id
        ]
        mean_pipeline = sum(row["pipeline_seconds"] for row in selected) / len(selected)
        mean_capture = sum(row["record_capture_seconds"] for row in selected) / len(selected)
        pending = PENDING_BY_PARTITION[(family_id, outer_id)]
        estimated = pending * (
            mean_pipeline + mean_capture + batched["seconds_per_record"]
        )
        by_partition[f"{family_id}/{outer_id}"] = {
            "diagnostic_assignments": len(selected),
            "pending_assignments_from_audited_checkpoint": pending,
            "mean_pipeline_seconds_per_assignment": round(mean_pipeline, 6),
            "mean_record_capture_seconds_per_assignment": round(mean_capture, 6),
            "estimated_remaining_compute_and_persistence_seconds": round(estimated, 3),
            "estimate_scope": "linear diagnostic estimate; excludes workflow setup, queueing, final aggregation and upload",
        }
    projected_seconds = sum(
        item["estimated_remaining_compute_and_persistence_seconds"]
        for item in by_partition.values()
    )
    pipeline_values = [row["pipeline_seconds"] for row in compute_rows]
    capture_values = [row["record_capture_seconds"] for row in compute_rows]
    return {
        "schema": "TGCV-C10S-RUNNER-OVERHEAD-DIAGNOSTIC-1",
        "scope": "NONCONFIRMATORY_SYNTHETIC_PIPELINE_AND_IO_BENCHMARK",
        "scientific_execution": False,
        "confirmatory_execution": False,
        "confirmatory_runner_invoked": False,
        "frozen_seed_bank_loaded": False,
        "decision_binding_sidecar_loaded": False,
        "historical_checkpoint_artifacts_modified": False,
        "frozen_bank_modified": False,
        "compute": {
            **compute_meta,
            "pipeline_seconds_mean": round(sum(pipeline_values) / len(pipeline_values), 6),
            "pipeline_seconds_min": round(min(pipeline_values), 6),
            "pipeline_seconds_max": round(max(pipeline_values), 6),
            "record_capture_seconds_mean": round(sum(capture_values) / len(capture_values), 6),
            "assignment_observations": [
                {key: value for key, value in row.items() if key != "record"}
                for row in compute_rows
            ],
        },
        "persistence": {
            "synthetic_jsonl_records": 1000,
            "checkpoint_cadence": "first record and every 25 records",
            "current_runner_policy": current,
            "checkpoint_cadence_sync_policy": batched,
            "record_bytes_identical": True,
            "checkpoint_hashes_identical": True,
            "projected_remaining_assignments": sum(PENDING_BY_PARTITION.values()),
            "projected_remaining_seconds_compute_and_persistence": round(projected_seconds, 3),
            "projected_remaining_minutes_compute_and_persistence": round(projected_seconds / 60.0, 3),
            "projection_limits": [
                "linear extrapolation from two synthetic replicates per scenario and fixed world",
                "excludes per-job bank/sidecar verification, workflow queue/setup, aggregation and artifact upload",
                "not a scientific result and not an execution authorization",
            ],
            "partition_estimates": by_partition,
        },
        "runtime": {
            "python": sys.version,
            "platform": platform.platform(),
        },
    }


def main() -> None:
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    report = build_report()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(report, indent=2, sort_keys=True, allow_nan=False) + "\n",
        encoding="utf-8",
    )
    print(json.dumps({
        "scope": report["scope"],
        "synthetic_assignments": report["compute"]["synthetic_calibration_plan_assignments"],
        "pipeline_mean_seconds": report["compute"]["pipeline_seconds_mean"],
        "current_fsync_seconds_per_record": report["persistence"]["current_runner_policy"]["seconds_per_record"],
        "batched_fsync_seconds_per_record": report["persistence"]["checkpoint_cadence_sync_policy"]["seconds_per_record"],
        "projected_remaining_minutes": report["persistence"]["projected_remaining_minutes_compute_and_persistence"],
        "output": str(args.output),
    }, indent=2))


if __name__ == "__main__":
    main()
