"""Fail-closed import of a verified Direct-ZT migration artifact into primary recovery paths.

This adapter copies immutable migrated checkpoints and the cumulative budget ledger.
It does not import the calibration runner or generate assignments, outcomes or observations.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import tempfile

from c10s_direct_zt_calibration_checkpoint import canonical_sha

BRANCH = "research/c10-s-accessibility-value-prototype"
WORKFLOW_PATH = ".github/workflows/c10-s-direct-zt-checkpoint-migration.yml"
HISTORICAL_RUN_ID = 46934444309
HISTORICAL_COMMIT = "1f3bed8fdd38134d3c1b4f9aa45c288f8ac54e7c"
HISTORICAL_SOURCE_CLOSURE = "59d9c5747e4e7bf82813106f1b0c26bd09878f540c9c34e632cd4eb08b2d8d27"
HISTORICAL_AUDIT = "2e949e4789c5c80a03a88eadd030e6469ab841981ea6ecb681139a7d58a887f0"
PLAN_SHA256 = "6abbe996220e364e2ffe44a2ed8aba8bf0b0d90c648f50864b7014cadaafc204"
ROOT_SEED_COMMITMENT = "40cdcb996159075eb0d124ab1ebdb4aba5f8ae39b4c4d5afdce124c123475c85"
HISTORICAL_ELAPSED_SECONDS = 3043.131721383
MAXIMUM_WALL_SECONDS = 9900
CHECKPOINT_PREFIX = "direct-zt-migrated/checkpoints/"
BUDGET_PATH = "direct-zt-migrated/budget-ledger.json"
SCENARIOS = {
    16: ("DIRECT-ZT-BOUNDARY-ADVERSE-CONTROLLER", "DIRECT-ZT-CENTRAL-REFERENCE"),
    64: ("DIRECT-ZT-BOUNDARY-ADVERSE-CONTROLLER", "DIRECT-ZT-CENTRAL-REFERENCE"),
    256: ("DIRECT-ZT-BOUNDARY-ADVERSE-CONTROLLER", "DIRECT-ZT-CENTRAL-REFERENCE"),
    744: ("DIRECT-ZT-BOUNDARY-ADVERSE-CONTROLLER", "DIRECT-ZT-CENTRAL-REFERENCE"),
    11808: ("DIRECT-ZT-CENTRAL-REFERENCE",),
}
EXPECTED_PATHS = tuple(
    f"{CHECKPOINT_PREFIX}N{n:06d}/{scenario}.checkpoint.json"
    for n, scenarios in SCENARIOS.items() for scenario in scenarios
)


def _sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def _read_json(path: Path) -> tuple[dict, bytes]:
    raw = path.read_bytes()
    value = json.loads(raw)
    if not isinstance(value, dict):
        raise ValueError(f"expected JSON object: {path}")
    return value, raw


def _safe_artifact_path(root: Path, relative: str) -> Path:
    item = PurePosixPath(relative)
    if item.is_absolute() or not item.parts or ".." in item.parts or "\\" in relative:
        raise ValueError("unsafe migration artifact path")
    path = root.joinpath(*item.parts)
    if root.resolve() not in path.resolve().parents:
        raise ValueError("migration artifact path escapes its root")
    return path


def _atomic_write(path: Path, raw: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix=path.name + ".", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(raw)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def restore(*, migration_dir: Path, primary_checkpoint_dir: Path, budget_ledger_path: Path,
            expected_manifest_sha256: str, expected_source_closure_sha256: str,
            expected_audit_sha256: str, expected_commit: str, expected_run_id: int,
            expected_branch: str = BRANCH) -> dict:
    migration_root = migration_dir
    if not (migration_root / "migration-manifest.json").is_file() and (migration_root / "migration-output" / "migration-manifest.json").is_file():
        migration_root = migration_root / "migration-output"
    manifest_path = migration_root / "migration-manifest.json"
    manifest, _ = _read_json(manifest_path)
    if manifest.get("schema") != "TGCV-C10S-DIRECT-ZT-CHECKPOINT-MIGRATION-001":
        raise ValueError("unknown migration manifest schema")
    if manifest.get("scope") != "NON_EXECUTING_CHECKPOINT_MIGRATION":
        raise ValueError("migration manifest scope mismatch")
    if manifest.get("manifest_sha256") != canonical_sha(
        {k: v for k, v in manifest.items() if k != "manifest_sha256"}
    ):
        raise ValueError("migration manifest self-digest mismatch")
    if manifest["manifest_sha256"] != expected_manifest_sha256:
        raise ValueError("migration manifest does not match the reviewed digest")
    run = manifest.get("migration_run", {})
    if (run.get("run_id") != expected_run_id or run.get("branch") != expected_branch
            or run.get("commit") != expected_commit or run.get("workflow_path") != WORKFLOW_PATH):
        raise ValueError("migration workflow run identity mismatch")
    target = manifest.get("target_binding", {})
    if (target.get("source_closure_sha256") != expected_source_closure_sha256
            or target.get("audit_sha256") != expected_audit_sha256
            or target.get("plan_sha256") != PLAN_SHA256
            or target.get("root_seed_commitment_sha256") != ROOT_SEED_COMMITMENT
            or target.get("preflight_disposition") != "PASS"):
        raise ValueError("migration target binding mismatch")
    if manifest.get("side_effects") != {
        "assignment_draws_generated": False, "potential_outcomes_generated": False,
        "observations_generated": False, "calibration_executed": False,
        "confirmatory_execution_executed": False,
    }:
        raise ValueError("migration side-effect flags are not all false")
    if manifest.get("accounting") != {
        "source_checkpoint_count": 9, "derivative_checkpoint_count": 9,
        "unique_assignment_identity_count": 9, "records_counted_within_authorized_total": 9,
        "authorized_total": 7400, "remaining_unique_assignment_records": 7391,
    }:
        raise ValueError("migration accounting mismatch")

    historical = manifest.get("historical_origin", {})
    if (historical.get("run_id") != HISTORICAL_RUN_ID
            or historical.get("source_commit") != HISTORICAL_COMMIT
            or historical.get("source_closure_sha256") != HISTORICAL_SOURCE_CLOSURE
            or historical.get("audit_sha256") != HISTORICAL_AUDIT):
        raise ValueError("migration historical-origin provenance mismatch")
    expected_files = {"migration-manifest.json", BUDGET_PATH} | set(EXPECTED_PATHS)
    actual_files = {
        item.relative_to(migration_root).as_posix()
        for item in migration_root.rglob("*") if item.is_file()
    }
    if actual_files != expected_files:
        raise ValueError("migration output contains missing or unrecognized files")
    mappings = manifest.get("checkpoint_mappings")
    if not isinstance(mappings, list) or len(mappings) != 9:
        raise ValueError("migration manifest must contain exactly nine checkpoint mappings")
    if {item.get("derivative_path") for item in mappings} != set(EXPECTED_PATHS):
        raise ValueError("migration checkpoint path set mismatch")
    if len({item.get("assignment_replicate_id") for item in mappings}) != 9:
        raise ValueError("duplicate assignment identity in migration manifest")

    staged = []
    for item in mappings:
        relative = item["derivative_path"]
        source_path = _safe_artifact_path(migration_root, relative)
        derivative, raw = _read_json(source_path)
        if _sha(raw) != item.get("derivative_file_sha256"):
            raise ValueError("derivative checkpoint file digest mismatch")
        if derivative.get("checkpoint_sha256") != canonical_sha(
            {k: v for k, v in derivative.items() if k != "checkpoint_sha256"}
        ):
            raise ValueError("derivative checkpoint self-digest mismatch")
        identity = derivative.get("identity", {})
        n = item.get("n_units")
        scenario = item.get("scenario_id")
        if (identity.get("source_closure_sha256") != expected_source_closure_sha256
                or identity.get("audit_sha256") != expected_audit_sha256
                or identity.get("plan_sha256") != PLAN_SHA256
                or identity.get("root_seed_commitment_sha256") != ROOT_SEED_COMMITMENT
                or identity.get("n_units") != n or identity.get("scenario_id") != scenario):
            raise ValueError("derivative checkpoint target identity mismatch")
        rows = derivative.get("rows")
        expected_id = f"CAL-{n:06d}-{scenario}-00000"
        if (not isinstance(rows, list) or len(rows) != 1
                or rows[0].get("assignment_replicate_id") != expected_id
                or expected_id != item.get("assignment_replicate_id")
                or canonical_sha(rows) != item.get("row_payload_sha256")):
            raise ValueError("historical checkpoint row identity or payload mismatch")
        row = rows[0]
        provenance_pairs = {
            "identity.scenario_sha256": (identity.get("scenario_sha256"), item.get("scenario_sha256")),
            "row.scenario_sha256": (row.get("scenario_sha256"), item.get("scenario_sha256")),
            "parameterization_sha256": (row.get("parameterization_sha256"), item.get("parameterization_sha256")),
            "roster_sha256": (row.get("roster_sha256"), item.get("roster_sha256")),
            "seed_commitment_sha256": (row.get("seed_commitment_sha256"), item.get("seed_commitment_sha256")),
            "cluster_count": (row.get("cluster_count"), item.get("cluster_count")),
            "effective_cluster_count": (row.get("effective_cluster_count"), item.get("effective_cluster_count")),
            "hoeffding_radius_95": (row.get("hoeffding_radius_95"), item.get("hoeffding_radius_95")),
        }
        mismatches = {key: pair for key, pair in provenance_pairs.items() if pair[0] != pair[1]}
        if mismatches:
            raise ValueError(f"checkpoint row provenance differs from the migration manifest: {mismatches}")
        expected_destination = PurePosixPath(relative).relative_to(CHECKPOINT_PREFIX)
        staged.append((primary_checkpoint_dir.joinpath(*expected_destination.parts), raw))

    budget_meta = manifest.get("derivative_budget_ledger", {})
    budget_path = _safe_artifact_path(migration_root, budget_meta.get("path", ""))
    budget, budget_raw = _read_json(budget_path)
    if (_sha(budget_raw) != budget_meta.get("file_sha256")
            or budget.get("ledger_sha256") != budget_meta.get("ledger_sha256")
            or budget.get("ledger_sha256") != canonical_sha(
                {k: v for k, v in budget.items() if k != "ledger_sha256"}
            )):
        raise ValueError("derivative cumulative budget ledger digest mismatch")
    budget_identity = budget.get("identity", {})
    provenance = budget.get("provenance", {})
    if (budget_identity.get("source_closure_sha256") != expected_source_closure_sha256
            or budget_identity.get("audit_sha256") != expected_audit_sha256
            or budget_identity.get("root_seed_commitment_sha256") != ROOT_SEED_COMMITMENT
            or budget_identity.get("maximum_wall_seconds") != MAXIMUM_WALL_SECONDS
            or budget.get("elapsed_seconds") != HISTORICAL_ELAPSED_SECONDS
            or provenance.get("historical_run_id") != HISTORICAL_RUN_ID
            or provenance.get("historical_source_commit") != HISTORICAL_COMMIT
            or provenance.get("historical_source_closure_sha256") != HISTORICAL_SOURCE_CLOSURE
            or provenance.get("historical_audit_sha256") != HISTORICAL_AUDIT
            or provenance.get("historical_elapsed_seconds") != HISTORICAL_ELAPSED_SECONDS
            or provenance.get("historical_ledger_sha256") != budget_meta.get("historical_ledger_sha256")
            or provenance.get("elapsed_time_reset") is not False
            or budget_meta.get("elapsed_time_reset") is not False
            or budget_meta.get("maximum_wall_seconds") != MAXIMUM_WALL_SECONDS):
        raise ValueError("derivative cumulative budget ledger continuity mismatch")

    destinations = [path for path, _ in staged] + [budget_ledger_path]
    if len({str(path.resolve()) for path in destinations}) != len(destinations):
        raise ValueError("recovery destination collision")
    if any(path.exists() for path in destinations):
        raise FileExistsError("recovery destination already contains data; refusing overwrite")
    for path, raw in staged:
        _atomic_write(path, raw)
    _atomic_write(budget_ledger_path, budget_raw)
    return {
        "disposition": "PASS",
        "scope": "NON_EXECUTING_MIGRATED_CHECKPOINT_IMPORT",
        "imported_checkpoint_count": 9,
        "unique_assignment_identities": 9,
        "new_assignments_generated": 0,
        "potential_outcomes_generated": 0,
        "observations_generated": 0,
        "historical_elapsed_seconds_preserved": HISTORICAL_ELAPSED_SECONDS,
        "budget_ledger_sha256": budget["ledger_sha256"],
        "manifest_sha256": manifest["manifest_sha256"],
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--migration-dir", required=True)
    parser.add_argument("--primary-checkpoint-dir", required=True)
    parser.add_argument("--budget-ledger-path", required=True)
    parser.add_argument("--expected-manifest-sha256", required=True)
    parser.add_argument("--expected-source-closure-sha256", required=True)
    parser.add_argument("--expected-audit-sha256", required=True)
    parser.add_argument("--expected-commit", required=True)
    parser.add_argument("--expected-run-id", type=int, required=True)
    parser.add_argument("--expected-branch", default=BRANCH)
    args = parser.parse_args()
    result = restore(
        migration_dir=Path(args.migration_dir),
        primary_checkpoint_dir=Path(args.primary_checkpoint_dir),
        budget_ledger_path=Path(args.budget_ledger_path),
        expected_manifest_sha256=args.expected_manifest_sha256,
        expected_source_closure_sha256=args.expected_source_closure_sha256,
        expected_audit_sha256=args.expected_audit_sha256,
        expected_commit=args.expected_commit,
        expected_run_id=args.expected_run_id,
        expected_branch=args.expected_branch,
    )
    print(json.dumps(result, sort_keys=True, indent=2))
    if result["disposition"] != "PASS":
        raise SystemExit(2)


if __name__ == "__main__":
    main()
