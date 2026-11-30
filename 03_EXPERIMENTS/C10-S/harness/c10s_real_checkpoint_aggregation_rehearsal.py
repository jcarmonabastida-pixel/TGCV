from __future__ import annotations

import argparse
from dataclasses import asdict, replace
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile
from unittest import mock

import theta_a_confirmatory_runner as runner


def _key(row):
    return (
        row.scenario_id, row.scenario_version, row.n_units,
        row.outer_world_id, row.assignment_replicate,
    )


def rehearse(seed_bank_zip, sidecar, audit_path, artifact_root, report_path):
    design, assignments, bank_manifest, bank_identity = runner.verify_evaluation_seed_bank_archive(seed_bank_zip)
    binding = runner.validate_decision_binding_sidecar(sidecar, bank_identity)
    audit = json.loads(Path(audit_path).read_text(encoding="utf-8"))
    if (
        audit.get("status") != "PASS"
        or audit.get("committed_record_count") != 3350
        or audit.get("unique_assignment_key_count") != 3350
        or audit.get("pending_record_count") != 6650
        or audit.get("scientific_assignments_executed") != 0
        or len(audit.get("partitions", [])) != 6
    ):
        raise RuntimeError("the read-only six-checkpoint audit does not meet the exact 3,350/6,650 contract")

    current_commit = os.environ.get("GITHUB_SHA") or subprocess.check_output(
        ["git", "rev-parse", "HEAD"], text=True
    ).strip()
    groups = {}
    for assignment in assignments:
        groups.setdefault((assignment.world_family_id, assignment.outer_world_id), []).append(assignment)
    if len(groups) != 6:
        raise RuntimeError("frozen bank does not contain exactly six world-family×M partitions")

    provenance = []
    with tempfile.TemporaryDirectory(prefix="c10s-real-prefix-aggregation-") as temp:
        root = Path(temp) / "partitions"
        root.mkdir()
        for partition in audit["partitions"]:
            family = partition["world_family_id"]
            outer = partition["outer_world_id"]
            suffix = f"{family}-{outer}"
            source = Path(artifact_root) / suffix / f"replicate-records-{suffix}.jsonl"
            if not source.is_file():
                raise RuntimeError(f"missing historical checkpoint records for {suffix}")
            committed_bytes = source.read_bytes()[:partition["committed_prefix_bytes"]]
            prefix_sha = hashlib.sha256(committed_bytes).hexdigest()
            if prefix_sha != partition["committed_prefix_sha256"]:
                raise RuntimeError(f"historical committed prefix hash mismatch for {suffix}")
            historical_rows = [
                runner.ThetaAReplicateRecord(**json.loads(line))
                for line in committed_bytes.decode("utf-8").splitlines() if line.strip()
            ]
            historical_keys = {_key(row) for row in historical_rows}
            if len(historical_rows) != partition["committed_record_count"] or len(historical_keys) != len(historical_rows):
                raise RuntimeError(f"historical prefix count/identity mismatch for {suffix}")
            selected = groups[(family, outer)]
            selected_keys = {_key(row) for row in selected}
            if not historical_keys.issubset(selected_keys):
                raise RuntimeError(f"historical prefix contains identities outside the frozen bank for {suffix}")
            pending = [row for row in selected if _key(row) not in historical_keys]
            if len(pending) != partition["pending_record_count"]:
                raise RuntimeError(f"pending suffix count mismatch for {suffix}")
            if not historical_rows:
                raise RuntimeError(f"no historical row available as a schema template for {suffix}")
            template = historical_rows[0]
            synthetic_rows = [
                replace(
                    template,
                    scenario_id=row.scenario_id,
                    scenario_version=row.scenario_version,
                    n_units=row.n_units,
                    outer_world_id=row.outer_world_id,
                    assignment_replicate=row.assignment_replicate,
                    world_id=row.world_id,
                    run_id=row.run_id,
                )
                for row in pending
            ]
            for row in synthetic_rows:
                row.validate()
            combined_bytes = committed_bytes + b"".join(
                (json.dumps(asdict(row), sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n").encode("utf-8")
                for row in synthetic_rows
            )
            record_name = f"records-{suffix}.jsonl"
            record_path = root / record_name
            record_path.write_bytes(combined_bytes)
            all_rows = historical_rows + synthetic_rows
            all_keys = {_key(row) for row in all_rows}
            if len(all_rows) != len(selected) or all_keys != selected_keys:
                raise RuntimeError(f"combined historical+synthetic partition does not exactly reconcile for {suffix}")
            scenario_ids = [
                spec.scenario_id for spec in design.scenario_specs
                if spec.world_family_id == family
            ]
            manifest = {
                "schema": "TGCV-C10S-THETA-A-CONFIRMATORY-PARTITION-2",
                "world_family_id": family,
                "outer_world_id": outer,
                "evaluation_seed_bank": bank_identity,
                "decision_binding": binding,
                "base_world_bundle_materializations": 1,
                "scenario_ids": scenario_ids,
                "planned_R_per_scenario": design.assignment_replicates_r,
                "record_file": record_name,
                "record_file_sha256": hashlib.sha256(combined_bytes).hexdigest(),
                "planned_record_count": len(selected),
                "captured_record_count": len(all_rows),
                "elapsed_seconds": 0.0,
                "execution_source_commit": current_commit,
                "test_fixture": "HISTORICAL_PREFIX_PLUS_SYNTHETIC_NONSCIENTIFIC_SUFFIX",
            }
            (root / f"partition-manifest-{family}-{outer}.json").write_text(
                json.dumps(manifest, sort_keys=True, indent=2) + "\n", encoding="utf-8"
            )
            provenance.append({
                "artifact_id": partition["artifact_id"],
                "world_family_id": family,
                "outer_world_id": outer,
                "historical_committed_records": len(historical_rows),
                "synthetic_nonconfirmatory_suffix_records": len(synthetic_rows),
                "historical_prefix_sha256": prefix_sha,
                "combined_partition_sha256": hashlib.sha256(combined_bytes).hexdigest(),
                "historical_bytes_preserved_exactly": combined_bytes[:len(committed_bytes)] == committed_bytes,
            })

        result_dir = Path(temp) / "aggregated-result"
        with (
            mock.patch.object(runner, "summarize_theta_a_calibration", return_value=[]),
            mock.patch.object(runner, "compute_confirmatory_decisions", return_value={"nonconfirmatory_fixture": True}),
            mock.patch.dict(os.environ, {"GITHUB_SHA": current_commit}),
        ):
            result = runner.aggregate_confirmatory_partitions(
                seed_bank_zip, root, result_dir, sidecar
            )
        if result.get("status") != "PASS" or result.get("replicate_records") != 10000:
            raise RuntimeError("actual partition aggregator did not produce exactly 10,000 records")
        manifest = json.loads((result_dir / "result_manifest.json").read_text(encoding="utf-8"))
        combined_rows = [
            json.loads(line)
            for line in (result_dir / "replicate_records.jsonl").read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        combined_keys = {
            (row["scenario_id"], row["scenario_version"], row["n_units"],
             row["outer_world_id"], row["assignment_replicate"])
            for row in combined_rows
        }
        expected_keys = {_key(row) for row in assignments}
        if (
            len(combined_rows) != 10000
            or len(combined_keys) != 10000
            or combined_keys != expected_keys
            or manifest["execution_counts"]["planned_assignments"] != 10000
            or manifest["execution_counts"]["captured_replicate_records"] != 10000
            or manifest["decision_binding"] != binding
        ):
            raise RuntimeError("result package failed exact 10,000-identity or provenance reconciliation")
        report = {
            "schema": "TGCV-C10S-REAL-HISTORICAL-PREFIX-AGGREGATION-REHEARSAL-1",
            "status": "PASS",
            "scientific_assignments_executed": 0,
            "historical_prefix_records": 3350,
            "synthetic_nonconfirmatory_suffix_records": 6650,
            "combined_records": len(combined_rows),
            "unique_assignment_identities": len(combined_keys),
            "omitted_assignment_identities": len(expected_keys - combined_keys),
            "duplicate_assignment_identities": len(combined_rows) - len(combined_keys),
            "execution_source_commit": current_commit,
            "decision_id": binding["decision_id"],
            "scope_label": binding["scope_label"],
            "result_manifest_sha256": hashlib.sha256((result_dir / "result_manifest.json").read_bytes()).hexdigest(),
            "combined_records_sha256": hashlib.sha256((result_dir / "replicate_records.jsonl").read_bytes()).hexdigest(),
            "partitions": provenance,
            "fixture_limit": "The 6,650 suffix rows are schema-valid synthetic placeholders used only to exercise aggregation; they are not experiment outcomes and no confirmatory assignment was executed.",
        }
    Path(report_path).parent.mkdir(parents=True, exist_ok=True)
    Path(report_path).write_text(json.dumps(report, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, sort_keys=True, indent=2))
    return report


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed-bank-zip", required=True)
    parser.add_argument("--decision-binding-sidecar", required=True)
    parser.add_argument("--checkpoint-audit", required=True)
    parser.add_argument("--artifact-root", required=True)
    parser.add_argument("--report", required=True)
    args = parser.parse_args()
    rehearse(
        args.seed_bank_zip, args.decision_binding_sidecar, args.checkpoint_audit,
        args.artifact_root, args.report,
    )


if __name__ == "__main__":
    main()
