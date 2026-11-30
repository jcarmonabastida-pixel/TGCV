from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile

import theta_a_confirmatory_runner as runner


class _ReachedFirstPending(Exception):
    pass


class _NoExecutionFactory:
    def __init__(self):
        self._world_bundle_cache = {}

    def execute_calibration_scenario(self, assignment, scenario, inference_options):
        raise _ReachedFirstPending((
            assignment.scenario_id, assignment.scenario_version, assignment.n_units,
            assignment.outer_world_id, assignment.assignment_replicate,
        ))


def _key(row):
    return (
        row.scenario_id, row.scenario_version, row.n_units,
        row.outer_world_id, row.assignment_replicate,
    )


def rehearse(archive, sidecar, audit_path, artifact_root, output_root):
    _, assignments, _, _ = runner.verify_evaluation_seed_bank_archive(archive)
    audit = json.loads(Path(audit_path).read_text(encoding="utf-8"))
    if audit.get("status") != "PASS" or audit.get("committed_record_count") != 3350 or audit.get("pending_record_count") != 6650:
        raise RuntimeError("the read-only checkpoint audit is not the expected 3,350/6,650 PASS")
    if audit.get("scientific_assignments_executed") != 0:
        raise RuntimeError("the source checkpoint audit reports scientific assignment execution")

    results = []
    original_factory = runner.ThetaACalibrationDGPFactory
    try:
        runner.ThetaACalibrationDGPFactory = _NoExecutionFactory
        for partition in audit["partitions"]:
            family = partition["world_family_id"]
            outer = partition["outer_world_id"]
            suffix = f"{family}-{outer}"
            resume_dir = Path(artifact_root) / suffix
            record_path = resume_dir / f"replicate-records-{suffix}.jsonl"
            if not record_path.is_file():
                raise RuntimeError(f"missing real checkpoint records for {suffix}")
            # The artifact may contain a trailing, uncommitted tail. Recovery
            # must use only the byte prefix committed by the checkpoint manifest.
            committed_bytes = record_path.read_bytes()[:partition["committed_prefix_bytes"]]
            if hashlib.sha256(committed_bytes).hexdigest() != partition["committed_prefix_sha256"]:
                raise RuntimeError(f"{suffix}: committed prefix hash differs from the read-only audit")
            committed_rows = [
                json.loads(line) for line in committed_bytes.decode("utf-8").splitlines()
                if line.strip()
            ]
            committed_keys = {
                (r["scenario_id"], r["scenario_version"], r["n_units"],
                 r["outer_world_id"], r["assignment_replicate"])
                for r in committed_rows
            }
            selected = [
                row for row in assignments
                if row.world_family_id == family and row.outer_world_id == outer
            ]
            expected_first = next(_key(row) for row in selected if _key(row) not in committed_keys)
            observed = None
            output_dir = Path(output_root) / suffix
            try:
                runner.run_confirmatory_partition(
                    archive, output_dir, world_family_id=family, outer_world_id=outer,
                    execution_authorized=True, decision_binding_path=sidecar,
                    resume_dir=resume_dir,
                )
            except _ReachedFirstPending as signal:
                observed = signal.args[0]
            if observed != expected_first:
                raise RuntimeError(f"{suffix}: runner first pending identity {observed!r} != expected {expected_first!r}")
            if len(committed_keys) != partition["committed_record_count"]:
                raise RuntimeError(f"{suffix}: committed prefix count changed during rehearsal")
            output_records = output_dir / f"replicate-records-{suffix}.jsonl"
            if not output_records.is_file() or output_records.read_bytes() != committed_bytes:
                raise RuntimeError(f"{suffix}: runner did not preserve the exact committed prefix in its isolated output")
            output_checkpoint = output_dir / f"checkpoint-manifest-{suffix}.json"
            manifest = json.loads(output_checkpoint.read_text(encoding="utf-8"))
            if manifest.get("completed_record_count") != len(committed_keys):
                raise RuntimeError(f"{suffix}: read-only v2 wrapper count differs from committed prefix")
            results.append({
                "world_family_id": family,
                "outer_world_id": outer,
                "committed_record_count": len(committed_keys),
                "pending_record_count": partition["pending_record_count"],
                "first_pending_identity": list(observed),
                "prefix_sha256": hashlib.sha256(output_records.read_bytes()).hexdigest(),
                "read_only_resume_v2_wrapper": manifest.get("schema"),
                "assignment_execution_invoked": False,
            })
    finally:
        runner.ThetaACalibrationDGPFactory = original_factory

    if sum(row["committed_record_count"] for row in results) != 3350:
        raise RuntimeError("six rehearsals do not preserve exactly 3,350 historical records")
    if sum(row["pending_record_count"] for row in results) != 6650:
        raise RuntimeError("six rehearsals do not account for exactly 6,650 pending identities")
    report = {
        "schema": "TGCV-C10S-READ-ONLY-REAL-CHECKPOINT-RESUME-REHEARSAL-1",
        "status": "PASS",
        "source_checkpoint_audit": str(audit_path),
        "partition_count": len(results),
        "committed_record_count": 3350,
        "pending_record_count": 6650,
        "assignment_execution_invoked": False,
        "partitions": results,
    }
    return report


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed-bank-zip", required=True)
    parser.add_argument("--decision-binding-sidecar", required=True)
    parser.add_argument("--checkpoint-audit", required=True)
    parser.add_argument("--artifact-root", required=True)
    parser.add_argument("--output-root", required=True)
    parser.add_argument("--report", required=True)
    args = parser.parse_args()
    result = rehearse(
        args.seed_bank_zip, args.decision_binding_sidecar, args.checkpoint_audit,
        args.artifact_root, args.output_root,
    )
    Path(args.report).write_text(json.dumps(result, sort_keys=True, indent=2) + "\\n", encoding="utf-8")
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
