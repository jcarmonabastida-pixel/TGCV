"""Read-only audit of the six persisted C10-S Run 46406849827 checkpoints."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import zipfile

from c10s_checkpoint_recovery import validate_legacy_checkpoint_v1, same_scientific_binding
from theta_a_confirmatory_runner import (
    validate_decision_binding_sidecar,
    verify_evaluation_seed_bank_archive,
)


SOURCE_COMMIT = "d16f4255a57393f75319b1e51b39a853cfaf24a3"
EXPECTED = {
    15384083591: ("THETA_A_NEGATIVE_BASE_V1", "outer-000000", 425,
                  "ed8d2aca35a652237329dba3f94da7f036fd4fbdb69b9c62e681101be01bc9eb"),
    15385265384: ("THETA_A_NEGATIVE_BASE_V1", "outer-000001", 625,
                  "a1e6b52c24262f8201ec41f128c0dc3c0e224d15747edcafe8ed608af3747f8d"),
    15384559263: ("THETA_A_NULL_BASE_V1", "outer-000000", 450,
                  "70dd0e778c9f0374153bb75e5db231d0b569ca11499450d5491add13b601632f"),
    15384863438: ("THETA_A_NULL_BASE_V1", "outer-000001", 575,
                  "e139dc5588179c955aad7289400ce1b038649f6695014136e14eb3da79fc2873"),
    15386000577: ("THETA_A_INTERACTION_BASE_V1", "outer-000000", 650,
                  "3e09abfc99ec1e767259e9b68c00dd67dce6d14ec366b4aab0c057c8b890f5dc"),
    15384959020: ("THETA_A_INTERACTION_BASE_V1", "outer-000001", 625,
                  "14479a8bd5f547ff0dd706d87f3285fd2e397f3a25eae26f959cd81deee3bb7f"),
}


def audit(seed_bank_zip: Path, sidecar: Path, artifact_dir: Path) -> dict:
    _, assignments, _, bank_identity = verify_evaluation_seed_bank_archive(seed_bank_zip)
    decision_binding = validate_decision_binding_sidecar(sidecar, bank_identity)
    all_keys = set()
    partitions = []
    for artifact_id, (family, outer, expected_count, expected_zip_sha) in EXPECTED.items():
        archive_path = artifact_dir / f"checkpoint-{artifact_id}.zip"
        if not archive_path.is_file():
            raise ValueError(f"missing historical checkpoint artifact {artifact_id}")
        zip_sha = hashlib.sha256(archive_path.read_bytes()).hexdigest()
        if zip_sha != expected_zip_sha:
            raise ValueError(f"artifact {artifact_id} ZIP SHA-256 differs from GitHub artifact metadata")
        with zipfile.ZipFile(archive_path, "r") as archive:
            names = tuple(sorted(archive.namelist()))
            manifest_names = [name for name in names if name.startswith("checkpoint-manifest-")]
            record_names = [name for name in names if name.startswith("replicate-records-")]
            if len(names) != 2 or len(manifest_names) != 1 or len(record_names) != 1:
                raise ValueError(f"artifact {artifact_id} has an unexpected ZIP inventory")
            manifest = json.loads(archive.read(manifest_names[0]))
            record_bytes = archive.read(record_names[0])
        historical_binding = manifest.get("decision_binding")
        if (
            manifest.get("world_family_id") != family
            or manifest.get("outer_world_id") != outer
            or manifest.get("completed_record_count") != expected_count
            or not isinstance(historical_binding, dict)
            or not same_scientific_binding(historical_binding, decision_binding)
            or manifest.get("execution_source_commit") != SOURCE_COMMIT
        ):
            raise ValueError(f"artifact {artifact_id} manifest differs from its pinned partition/scientific identity")
        selected = tuple(
            row for row in assignments
            if row.world_family_id == family and row.outer_world_id == outer
        )
        recovered = validate_legacy_checkpoint_v1(
            manifest, record_bytes, selected,
            world_family_id=family, outer_world_id=outer,
            bank_identity=bank_identity, decision_binding=historical_binding,
            source_commit=SOURCE_COMMIT,
        )
        keys = {
            (row["scenario_id"], row["scenario_version"], row["n_units"],
             row["outer_world_id"], row["assignment_replicate"])
            for row in recovered["records"]
        }
        if len(keys) != expected_count or all_keys.intersection(keys):
            raise ValueError(f"artifact {artifact_id} contains duplicate assignment identities")
        all_keys.update(keys)
        planned_keys = {
            (row.scenario_id, row.scenario_version, row.n_units,
             row.outer_world_id, row.assignment_replicate)
            for row in selected
        }
        pending_keys = planned_keys - keys
        if len(planned_keys) != manifest["planned_record_count"] or len(pending_keys) != manifest["planned_record_count"] - expected_count:
            raise ValueError(f"artifact {artifact_id} pending identity roster does not reconcile exactly")
        pending_payload = json.dumps([list(key) for key in sorted(pending_keys)], separators=(",", ":"), ensure_ascii=False).encode("utf-8")
        tail = record_bytes[manifest["record_file_bytes"]:]
        partitions.append({
            "artifact_id": artifact_id,
            "world_family_id": family,
            "outer_world_id": outer,
            "planned_record_count": manifest["planned_record_count"],
            "committed_record_count": recovered["record_count"],
            "pending_record_count": len(pending_keys),
            "pending_assignment_keys_sha256": hashlib.sha256(pending_payload).hexdigest(),
            "committed_prefix_sha256": recovered["record_sha256"],
            "committed_prefix_bytes": manifest["record_file_bytes"],
            "ignored_tail_bytes": len(tail),
            "ignored_tail_lines": sum(1 for line in tail.splitlines() if line.strip()),
            "artifact_zip_sha256": zip_sha,
            "execution_source_commit": SOURCE_COMMIT,
        })
    total = sum(row["committed_record_count"] for row in partitions)
    pending_total = sum(row["pending_record_count"] for row in partitions)
    expected_pending = {
        ("THETA_A_NEGATIVE_BASE_V1", "outer-000000"): 575,
        ("THETA_A_NEGATIVE_BASE_V1", "outer-000001"): 375,
        ("THETA_A_NULL_BASE_V1", "outer-000000"): 550,
        ("THETA_A_NULL_BASE_V1", "outer-000001"): 425,
        ("THETA_A_INTERACTION_BASE_V1", "outer-000000"): 2350,
        ("THETA_A_INTERACTION_BASE_V1", "outer-000001"): 2375,
    }
    actual_pending = {(row["world_family_id"], row["outer_world_id"]): row["pending_record_count"] for row in partitions}
    if total != 3350 or len(all_keys) != total:
        raise ValueError("the six verified prefixes do not reconcile to exactly 3,350 unique assignments")
    if pending_total != 6650 or actual_pending != expected_pending:
        raise ValueError("the six partitions do not reconcile to the exact 6,650 pending assignment identities")
    return {
        "schema": "TGCV-C10S-CHECKPOINT-RECOVERY-AUDIT-1",
        "status": "PASS",
        "operation": "READ_ONLY_HISTORICAL_CHECKPOINT_AUDIT",
        "scientific_assignments_executed": 0,
        "decision_id": decision_binding["decision_id"],
        "source_commit": SOURCE_COMMIT,
        "evaluation_seed_bank": bank_identity,
        "partition_count": len(partitions),
        "committed_record_count": total,
        "pending_record_count": pending_total,
        "unique_assignment_key_count": len(all_keys),
        "partitions": partitions,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed-bank-zip", required=True, type=Path)
    parser.add_argument("--decision-binding-sidecar", required=True, type=Path)
    parser.add_argument("--artifact-dir", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    result = audit(args.seed_bank_zip, args.decision_binding_sidecar, args.artifact_dir)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
