"""Provenance-preserving, non-executing migration of nine historical Direct-ZT checkpoints.

This module never imports or invokes the calibration runner. It only validates ZIP
artifacts, rewrites two checkpoint identity bindings, and independently verifies
the resulting derivative package.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import zipfile

from c10s_direct_zt_calibration_checkpoint import canonical_sha

HISTORICAL_RUN_ID = 46934444309
HISTORICAL_COMMIT = "1f3bed8fdd38134d3c1b4f9aa45c288f8ac54e7c"
HISTORICAL_SOURCE_CLOSURE = "59d9c5747e4e7bf82813106f1b0c26bd09878f540c9c34e632cd4eb08b2d8d27"
HISTORICAL_AUDIT = "2e949e4789c5c80a03a88eadd030e6469ab841981ea6ecb681139a7d58a887f0"
PLAN_SHA256 = "6abbe996220e364e2ffe44a2ed8aba8bf0b0d90c648f50864b7014cadaafc204"
ROOT_SEED_COMMITMENT = "40cdcb996159075eb0d124ab1ebdb4aba5f8ae39b4c4d5afdce124c123475c85"
CHECKPOINT_ZIP_SHA256 = "26d406ec3253816ddcb5fc3c87cd64e55a0f2329a70b52ebd968323fc90f4e69"
PAYLOAD_ZIP_SHA256 = "79a6e001b80facd1afe8199e6d944baed2fde6f3635a64bf76d2541ceca66f52"
IDENTITY_AUDIT_ZIP_SHA256 = "fba5bd794348d9549abc967218e2831b869c9c78948da9efe7729c7caa741971"
CHECKPOINT_ARTIFACT_ID = 15640794048
PAYLOAD_ARTIFACT_ID = 15641441736
IDENTITY_AUDIT_ARTIFACT_ID = 15676706416
SCENARIOS = {
    16: ("DIRECT-ZT-BOUNDARY-ADVERSE-CONTROLLER", "DIRECT-ZT-CENTRAL-REFERENCE"),
    64: ("DIRECT-ZT-BOUNDARY-ADVERSE-CONTROLLER", "DIRECT-ZT-CENTRAL-REFERENCE"),
    256: ("DIRECT-ZT-BOUNDARY-ADVERSE-CONTROLLER", "DIRECT-ZT-CENTRAL-REFERENCE"),
    744: ("DIRECT-ZT-BOUNDARY-ADVERSE-CONTROLLER", "DIRECT-ZT-CENTRAL-REFERENCE"),
    11808: ("DIRECT-ZT-CENTRAL-REFERENCE",),
}
CHECKPOINT_PREFIX = "direct-zt-primary/checkpoints/"
EXPECTED_CHECKPOINT_PATHS = tuple(
    f"{CHECKPOINT_PREFIX}N{n:06d}/{scenario}.checkpoint.json"
    for n, scenarios in SCENARIOS.items() for scenario in scenarios
)
BUDGET_PATH = "direct-zt-budget/budget-ledger.json"
DERIVATIVE_BUDGET_PATH = "direct-zt-migrated/budget-ledger.json"
HISTORICAL_BUDGET_ELAPSED_SECONDS = 3043.131721383
HISTORICAL_BUDGET_MAXIMUM_SECONDS = 9900
PREFLIGHT_PATH = "direct-zt-preflight.json"
HISTORICAL_AUDIT_PATH = "c10s-checkpoint-identity-audit-historical.json"
OPTIMIZED_AUDIT_PATH = "c10s-checkpoint-identity-audit-optimized.json"


def _file_sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _read_zip(path: Path, expected_sha: str, expected_names: set[str]) -> dict[str, bytes]:
    raw = path.read_bytes()
    if _file_sha(raw) != expected_sha:
        raise ValueError(f"artifact ZIP SHA-256 mismatch: {path.name}")
    with zipfile.ZipFile(path) as archive:
        names = [item.filename for item in archive.infolist() if not item.is_dir()]
        if len(names) != len(set(names)) or set(names) != expected_names:
            raise ValueError(f"artifact ZIP entry set mismatch: {path.name}")
        if any(name.startswith("/") or ".." in Path(name).parts for name in names):
            raise ValueError("unsafe archive path")
        return {name: archive.read(name) for name in names}


def _checkpoint(raw: bytes, *, expected_n: int, expected_scenario: str) -> dict:
    payload = json.loads(raw)
    if not isinstance(payload, dict):
        raise ValueError("checkpoint must be a JSON object")
    supplied = payload.get("checkpoint_sha256")
    unsigned = {k: v for k, v in payload.items() if k != "checkpoint_sha256"}
    if supplied != canonical_sha(unsigned):
        raise ValueError("checkpoint self-digest mismatch")
    identity = payload.get("identity")
    if not isinstance(identity, dict):
        raise ValueError("checkpoint identity missing")
    if identity.get("schema") != "TGCV-C10S-DIRECT-ZT-CHECKPOINT-001":
        raise ValueError("unknown checkpoint schema")
    if identity.get("n_units") != expected_n or identity.get("scenario_id") != expected_scenario:
        raise ValueError("checkpoint path and identity disagree")
    if identity.get("source_closure_sha256") != HISTORICAL_SOURCE_CLOSURE:
        raise ValueError("checkpoint does not carry the expected historical source closure")
    if identity.get("audit_sha256") != HISTORICAL_AUDIT:
        raise ValueError("checkpoint does not carry the expected historical audit")
    if identity.get("plan_sha256") != PLAN_SHA256:
        raise ValueError("checkpoint plan digest mismatch")
    if identity.get("root_seed_commitment_sha256") != ROOT_SEED_COMMITMENT:
        raise ValueError("checkpoint root-seed commitment mismatch")
    if identity.get("assignment_replicates") != 100:
        raise ValueError("checkpoint replicate contract mismatch")
    rows = payload.get("rows")
    if not isinstance(rows, list) or len(rows) != 1:
        raise ValueError("each recovered checkpoint must contain exactly one durable row")
    row = rows[0]
    expected_id = f"CAL-{expected_n:06d}-{expected_scenario}-00000"
    if row.get("assignment_replicate_id") != expected_id:
        raise ValueError("unexpected historical assignment identity")
    if row.get("n_units") != expected_n or row.get("scenario_id") != expected_scenario:
        raise ValueError("row and checkpoint scenario binding mismatch")
    if row.get("scenario_sha256") != identity.get("scenario_sha256"):
        raise ValueError("row and checkpoint scenario digest mismatch")
    for key in ("parameterization_sha256", "roster_sha256", "seed_commitment_sha256",
                "cluster_count", "effective_cluster_count", "hoeffding_radius_95"):
        if key not in row:
            raise ValueError(f"required provenance field missing from row: {key}")
    if payload.get("completed") is not False:
        raise ValueError("historical one-record checkpoint completion flag is unexpected")
    return payload


def _validate_identity_audit(raw_zip: Path) -> tuple[dict, dict]:
    entries = _read_zip(raw_zip, IDENTITY_AUDIT_ZIP_SHA256,
                        {HISTORICAL_AUDIT_PATH, OPTIMIZED_AUDIT_PATH})
    historical = json.loads(entries[HISTORICAL_AUDIT_PATH])
    optimized = json.loads(entries[OPTIMIZED_AUDIT_PATH])
    for report, implementation in ((historical, "historical"), (optimized, "optimized")):
        if report.get("disposition") != "PASS" or report.get("implementation") != implementation:
            raise ValueError("historical/optimized identity audit did not PASS")
        if report.get("checkpoint_count") != 9 or report.get("unique_assignment_identities") != 9:
            raise ValueError("identity audit does not cover exactly nine checkpoints")
        if report.get("historical_run_id") != HISTORICAL_RUN_ID:
            raise ValueError("identity audit historical run mismatch")
        if report.get("historical_commit") != HISTORICAL_COMMIT:
            raise ValueError("identity audit historical commit mismatch")
        if report.get("historical_source_closure_sha256") != HISTORICAL_SOURCE_CLOSURE:
            raise ValueError("identity audit historical source closure mismatch")
        if report.get("audit_sha256") != HISTORICAL_AUDIT or report.get("plan_sha256") != PLAN_SHA256:
            raise ValueError("identity audit digest or plan mismatch")
        if report.get("root_seed_commitment_sha256") != ROOT_SEED_COMMITMENT:
            raise ValueError("identity audit root seed commitment mismatch")
        for flag in ("assignment_seed_commitments_verified", "scenario_digests_recomputed",
                     "parameterization_digests_recomputed", "roster_digests_recomputed",
                     "statistical_support_bindings_recomputed"):
            if report.get(flag) is not True:
                raise ValueError(f"identity audit did not verify {flag}")
        if report.get("assignment_draws_generated") or report.get("potential_outcomes_generated") or report.get("observations_generated"):
            raise ValueError("identity audit artifact reports forbidden generation")
    if historical.get("records") != optimized.get("records") or historical.get("populations") != optimized.get("populations"):
        raise ValueError("historical and optimized identity audit reports disagree")
    return historical, optimized


def _audit_record_index(report: dict) -> tuple[dict, dict]:
    records = {row["assignment_replicate_id"]: row for row in report["records"]}
    scenarios = {}
    for population in report["populations"]:
        for scenario in population["scenarios"]:
            key = (population["n_units"], scenario["scenario_id"])
            if not all(scenario.get(k) is True for k in (
                "scenario_digest_verified", "parameterization_digest_verified", "roster_digest_verified"
            )):
                raise ValueError("identity audit scenario binding is incomplete")
            scenarios[key] = scenario
    return records, scenarios


def _derive_checkpoint(original: dict, target_source_closure: str, target_audit: str) -> dict:
    derivative = json.loads(json.dumps(original))
    derivative["identity"]["source_closure_sha256"] = target_source_closure
    derivative["identity"]["audit_sha256"] = target_audit
    derivative.pop("checkpoint_sha256", None)
    derivative["checkpoint_sha256"] = canonical_sha(derivative)
    return derivative


def _manifest_digest(manifest: dict) -> str:
    return canonical_sha({k: v for k, v in manifest.items() if k != "manifest_sha256"})


def _derive_budget_ledger(historical_budget: dict, target_source: str, target_audit: str) -> dict:
    supplied = historical_budget.get("ledger_sha256")
    if supplied != canonical_sha({k: v for k, v in historical_budget.items() if k != "ledger_sha256"}):
        raise ValueError("historical budget ledger self-digest mismatch")
    old_identity = historical_budget.get("identity", {})
    if (old_identity.get("source_closure_sha256") != HISTORICAL_SOURCE_CLOSURE
            or old_identity.get("audit_sha256") != HISTORICAL_AUDIT
            or old_identity.get("root_seed_commitment_sha256") != ROOT_SEED_COMMITMENT
            or old_identity.get("maximum_wall_seconds") != HISTORICAL_BUDGET_MAXIMUM_SECONDS):
        raise ValueError("historical budget ledger identity mismatch")
    elapsed = historical_budget.get("elapsed_seconds")
    if elapsed != HISTORICAL_BUDGET_ELAPSED_SECONDS:
        raise ValueError("historical cumulative elapsed time differs from the frozen recovery record")
    if not isinstance(target_source, str) or len(target_source) != 64:
        raise ValueError("target source-closure digest is invalid")
    if not isinstance(target_audit, str) or len(target_audit) != 64:
        raise ValueError("target audit digest is invalid")
    ledger = {
        "identity": {
            "schema": "TGCV-C10S-DIRECT-ZT-BUDGET-LEDGER-001",
            "source_closure_sha256": target_source,
            "audit_sha256": target_audit,
            "root_seed_commitment_sha256": ROOT_SEED_COMMITMENT,
            "maximum_wall_seconds": HISTORICAL_BUDGET_MAXIMUM_SECONDS,
        },
        "elapsed_seconds": elapsed,
        "provenance": {
            "schema": "TGCV-C10S-DIRECT-ZT-BUDGET-LEDGER-DERIVATION-001",
            "historical_run_id": HISTORICAL_RUN_ID,
            "historical_source_commit": HISTORICAL_COMMIT,
            "historical_source_closure_sha256": HISTORICAL_SOURCE_CLOSURE,
            "historical_audit_sha256": HISTORICAL_AUDIT,
            "historical_ledger_sha256": supplied,
            "historical_elapsed_seconds": elapsed,
            "historical_maximum_wall_seconds": HISTORICAL_BUDGET_MAXIMUM_SECONDS,
            "target_source_closure_sha256": target_source,
            "target_audit_sha256": target_audit,
            "elapsed_time_reset": False,
        },
    }
    ledger["ledger_sha256"] = canonical_sha(ledger)
    return ledger


def migrate(*, checkpoint_zip: Path, payload_zip: Path, identity_audit_zip: Path,
            target_preflight_path: Path, output_dir: Path, root_seed_hex: str,
            run_id: int, run_attempt: int, branch: str, commit: str,
            workflow_path: str) -> dict:
    if branch != "research/c10-s-accessibility-value-prototype" or commit == "":
        raise ValueError("migration must run on the named research branch at an exact commit")
    root = bytes.fromhex(root_seed_hex)
    if len(root) != 32 or _file_sha(root) != ROOT_SEED_COMMITMENT:
        raise ValueError("migration root seed does not match historical root-seed commitment")
    checkpoint_names = set(EXPECTED_CHECKPOINT_PATHS) | {BUDGET_PATH}
    checkpoints = _read_zip(checkpoint_zip, CHECKPOINT_ZIP_SHA256, checkpoint_names)
    payload_names = set(EXPECTED_CHECKPOINT_PATHS) | {PREFLIGHT_PATH}
    payload = _read_zip(payload_zip, PAYLOAD_ZIP_SHA256, payload_names)
    if any(checkpoints[name] != payload[name] for name in EXPECTED_CHECKPOINT_PATHS):
        raise ValueError("checkpoint and payload ZIP copies are not byte-identical")
    budget = json.loads(checkpoints[BUDGET_PATH])
    derivative_budget = _derive_budget_ledger(budget, "0" * 64, "0" * 64)
    budget_identity = budget.get("identity", {})
    old_preflight = json.loads(payload[PREFLIGHT_PATH])
    if old_preflight.get("audit_sha256") != HISTORICAL_AUDIT:
        raise ValueError("historical payload preflight audit digest mismatch")
    if old_preflight.get("source_closure_sha256") != HISTORICAL_SOURCE_CLOSURE:
        raise ValueError("historical payload source closure mismatch")
    if old_preflight.get("plan_sha256") != PLAN_SHA256:
        raise ValueError("historical payload plan digest mismatch")

    historical_report, optimized_report = _validate_identity_audit(identity_audit_zip)
    record_index, scenario_index = _audit_record_index(historical_report)
    target = json.loads(target_preflight_path.read_text(encoding="utf-8"))
    from c10s_direct_zt_calibration_preflight import verify_pre_dispatch_audit
    verify_pre_dispatch_audit(target)
    target_source = target["source_closure_sha256"]
    target_audit = target["audit_sha256"]
    if target["plan_sha256"] != PLAN_SHA256:
        raise ValueError("target preflight plan differs from frozen historical plan")
    if target_source == HISTORICAL_SOURCE_CLOSURE or target_audit == HISTORICAL_AUDIT:
        raise ValueError("target preflight did not establish a distinct optimized source identity")
    if target.get("assignment_draws_generated") or target.get("potential_outcomes_generated") or target.get("confirmatory_execution_authorized"):
        raise ValueError("target preflight is not read-only")
    derivative_budget = _derive_budget_ledger(budget, target_source, target_audit)

    output_dir.mkdir(parents=True, exist_ok=False)
    mapping = []
    derivative_root = output_dir / "direct-zt-migrated" / "checkpoints"
    for relative in EXPECTED_CHECKPOINT_PATHS:
        parts = Path(relative).parts
        n = int(parts[2][1:])
        scenario = parts[3].removesuffix(".checkpoint.json")
        source_raw = checkpoints[relative]
        original = _checkpoint(source_raw, expected_n=n, expected_scenario=scenario)
        row = original["rows"][0]
        assignment_id = row["assignment_replicate_id"]
        if assignment_id not in record_index or record_index[assignment_id].get("seed_commitment_verified") is not True:
            raise ValueError("historical audit does not independently verify this assignment identity")
        audit_scenario = scenario_index.get((n, scenario))
        if audit_scenario is None:
            raise ValueError("historical audit lacks the checkpoint scenario")
        if (row["cluster_count"] != audit_scenario["cluster_count"]
                or abs(row["effective_cluster_count"] - audit_scenario["effective_cluster_count"]) > 1e-10
                or abs(row["hoeffding_radius_95"] - audit_scenario["hoeffding_radius_95"]) > 1e-10):
            raise ValueError("row statistical-support fields differ from independent audit")
        derivative = _derive_checkpoint(original, target_source, target_audit)
        # Re-opened verifier, not the writer's source object, checks these bytes below.
        target_relative = relative.replace("direct-zt-primary/checkpoints/", "direct-zt-migrated/checkpoints/")
        target_path = output_dir / target_relative
        target_path.parent.mkdir(parents=True, exist_ok=True)
        derivative_raw = (json.dumps(derivative, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n").encode()
        target_path.write_bytes(derivative_raw)
        mapping.append({
            "source_path": relative,
            "source_file_sha256": _file_sha(source_raw),
            "source_checkpoint_sha256": original["checkpoint_sha256"],
            "derivative_path": target_relative,
            "derivative_file_sha256": _file_sha(derivative_raw),
            "derivative_checkpoint_sha256": derivative["checkpoint_sha256"],
            "row_payload_sha256": canonical_sha(original["rows"]),
            "assignment_replicate_id": assignment_id,
            "n_units": n,
            "scenario_id": scenario,
            "scenario_sha256": original["identity"]["scenario_sha256"],
            "parameterization_sha256": row["parameterization_sha256"],
            "roster_sha256": row["roster_sha256"],
            "seed_commitment_sha256": row["seed_commitment_sha256"],
            "cluster_count": row["cluster_count"],
            "effective_cluster_count": row["effective_cluster_count"],
            "hoeffding_radius_95": row["hoeffding_radius_95"],
            "measurement_status": row.get("measurement_status"),
        })

    if len(mapping) != 9 or len({x["assignment_replicate_id"] for x in mapping}) != 9:
        raise ValueError("migration did not preserve exactly nine unique historical identities")
    derivative_budget_path = output_dir / DERIVATIVE_BUDGET_PATH
    derivative_budget_path.parent.mkdir(parents=True, exist_ok=True)
    derivative_budget_raw = (json.dumps(derivative_budget, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\\n").encode()
    derivative_budget_path.write_bytes(derivative_budget_raw)
    manifest = {
        "schema": "TGCV-C10S-DIRECT-ZT-CHECKPOINT-MIGRATION-001",
        "scope": "NON_EXECUTING_CHECKPOINT_MIGRATION",
        "migration_run": {
            "run_id": run_id, "run_attempt": run_attempt, "branch": branch,
            "commit": commit, "workflow_path": workflow_path,
        },
        "historical_origin": {
            "run_id": HISTORICAL_RUN_ID, "source_commit": HISTORICAL_COMMIT,
            "checkpoint_artifact_id": CHECKPOINT_ARTIFACT_ID,
            "checkpoint_zip_sha256": CHECKPOINT_ZIP_SHA256,
            "payload_artifact_id": PAYLOAD_ARTIFACT_ID,
            "payload_zip_sha256": PAYLOAD_ZIP_SHA256,
            "identity_audit_artifact_id": IDENTITY_AUDIT_ARTIFACT_ID,
            "identity_audit_zip_sha256": IDENTITY_AUDIT_ZIP_SHA256,
            "budget_ledger_file_sha256": _file_sha(checkpoints[BUDGET_PATH]),
            "budget_ledger_sha256": budget["ledger_sha256"],
            "budget_elapsed_seconds": budget["elapsed_seconds"],
            "source_closure_sha256": HISTORICAL_SOURCE_CLOSURE,
            "audit_sha256": HISTORICAL_AUDIT,
        },
        "target_binding": {
            "source_closure_sha256": target_source, "audit_sha256": target_audit,
            "plan_sha256": PLAN_SHA256, "root_seed_commitment_sha256": ROOT_SEED_COMMITMENT,
            "preflight_schema": target["schema"], "preflight_disposition": target["disposition"],
        },
        "derivative_budget_ledger": {
            "path": DERIVATIVE_BUDGET_PATH,
            "file_sha256": _file_sha(derivative_budget_raw),
            "ledger_sha256": derivative_budget["ledger_sha256"],
            "elapsed_seconds": derivative_budget["elapsed_seconds"],
            "maximum_wall_seconds": derivative_budget["identity"]["maximum_wall_seconds"],
            "elapsed_time_reset": False,
            "historical_ledger_sha256": budget["ledger_sha256"],
        },
        "accounting": {
            "source_checkpoint_count": 9, "derivative_checkpoint_count": 9,
            "unique_assignment_identity_count": 9, "records_counted_within_authorized_total": 9,
            "authorized_total": 7400, "remaining_unique_assignment_records": 7391,
        },
        "side_effects": {
            "assignment_draws_generated": False, "potential_outcomes_generated": False,
            "observations_generated": False, "calibration_executed": False,
            "confirmatory_execution_executed": False,
        },
        "checkpoint_mappings": mapping,
    }
    manifest["manifest_sha256"] = _manifest_digest(manifest)
    manifest_path = output_dir / "migration-manifest.json"
    manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    return manifest


def verify(*, checkpoint_zip: Path, payload_zip: Path, identity_audit_zip: Path,
           target_preflight_path: Path, output_dir: Path, root_seed_hex: str,
           expected_run_id: int, expected_run_attempt: int, expected_commit: str, expected_branch: str) -> dict:
    root = bytes.fromhex(root_seed_hex)
    if len(root) != 32 or _file_sha(root) != ROOT_SEED_COMMITMENT:
        raise ValueError("verification root seed mismatch")
    checkpoint_names = set(EXPECTED_CHECKPOINT_PATHS) | {BUDGET_PATH}
    checkpoints = _read_zip(checkpoint_zip, CHECKPOINT_ZIP_SHA256, checkpoint_names)
    payload_names = set(EXPECTED_CHECKPOINT_PATHS) | {PREFLIGHT_PATH}
    payload = _read_zip(payload_zip, PAYLOAD_ZIP_SHA256, payload_names)
    if any(checkpoints[name] != payload[name] for name in EXPECTED_CHECKPOINT_PATHS):
        raise ValueError("original checkpoint copies differ")
    old_preflight = json.loads(payload[PREFLIGHT_PATH])
    if (old_preflight.get("audit_sha256") != HISTORICAL_AUDIT
            or old_preflight.get("source_closure_sha256") != HISTORICAL_SOURCE_CLOSURE
            or old_preflight.get("plan_sha256") != PLAN_SHA256
            or old_preflight.get("assignment_draws_generated") is not False
            or old_preflight.get("potential_outcomes_generated") is not False):
        raise ValueError("historical payload preflight identity or read-only flags mismatch")
    budget = json.loads(checkpoints[BUDGET_PATH])
    if budget.get("ledger_sha256") != canonical_sha({k: v for k, v in budget.items() if k != "ledger_sha256"}):
        raise ValueError("historical budget ledger self-digest mismatch")
    budget_identity = budget.get("identity", {})
    if (budget_identity.get("source_closure_sha256") != HISTORICAL_SOURCE_CLOSURE
            or budget_identity.get("audit_sha256") != HISTORICAL_AUDIT
            or budget_identity.get("root_seed_commitment_sha256") != ROOT_SEED_COMMITMENT
            or budget_identity.get("maximum_wall_seconds") != 9900):
        raise ValueError("historical budget ledger identity mismatch")
    historical_report, optimized_report = _validate_identity_audit(identity_audit_zip)
    record_index, scenario_index = _audit_record_index(historical_report)
    target = json.loads(target_preflight_path.read_text(encoding="utf-8"))
    from c10s_direct_zt_calibration_preflight import verify_pre_dispatch_audit
    verify_pre_dispatch_audit(target)
    manifest_path = output_dir / "migration-manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("schema") != "TGCV-C10S-DIRECT-ZT-CHECKPOINT-MIGRATION-001":
        raise ValueError("unknown migration manifest schema")
    if manifest.get("manifest_sha256") != _manifest_digest(manifest):
        raise ValueError("migration manifest self-digest mismatch")
    run = manifest["migration_run"]
    if (run["run_id"] != expected_run_id or run["run_attempt"] != expected_run_attempt
            or run["commit"] != expected_commit or run["branch"] != expected_branch):
        raise ValueError("migration manifest workflow identity mismatch")
    if run["workflow_path"] != ".github/workflows/c10-s-direct-zt-checkpoint-migration.yml":
        raise ValueError("migration workflow path mismatch")
    if manifest["historical_origin"]["checkpoint_zip_sha256"] != CHECKPOINT_ZIP_SHA256:
        raise ValueError("manifest historical checkpoint ZIP binding mismatch")
    if manifest["historical_origin"]["payload_zip_sha256"] != PAYLOAD_ZIP_SHA256:
        raise ValueError("manifest historical payload ZIP binding mismatch")
    if manifest["historical_origin"]["identity_audit_zip_sha256"] != IDENTITY_AUDIT_ZIP_SHA256:
        raise ValueError("manifest identity-audit ZIP binding mismatch")
    if manifest["historical_origin"]["budget_ledger_file_sha256"] != _file_sha(checkpoints[BUDGET_PATH]):
        raise ValueError("manifest historical budget-ledger file hash mismatch")
    if manifest["historical_origin"]["budget_ledger_sha256"] != budget["ledger_sha256"]:
        raise ValueError("manifest historical budget-ledger digest mismatch")
    if manifest["target_binding"]["source_closure_sha256"] != target["source_closure_sha256"]:
        raise ValueError("manifest target source closure mismatch")
    if manifest["target_binding"]["audit_sha256"] != target["audit_sha256"]:
        raise ValueError("manifest target audit digest mismatch")
    if manifest["target_binding"]["plan_sha256"] != PLAN_SHA256:
        raise ValueError("manifest target plan digest mismatch")
    derivative_budget_path = output_dir / DERIVATIVE_BUDGET_PATH
    derivative_budget_raw = derivative_budget_path.read_bytes()
    derivative_budget = json.loads(derivative_budget_raw)
    expected_budget = _derive_budget_ledger(
        budget, target["source_closure_sha256"], target["audit_sha256"]
    )
    budget_manifest = manifest.get("derivative_budget_ledger", {})
    if (derivative_budget != expected_budget
            or _file_sha(derivative_budget_raw) != budget_manifest.get("file_sha256")
            or derivative_budget.get("ledger_sha256") != budget_manifest.get("ledger_sha256")
            or budget_manifest.get("path") != DERIVATIVE_BUDGET_PATH
            or budget_manifest.get("elapsed_seconds") != HISTORICAL_BUDGET_ELAPSED_SECONDS
            or budget_manifest.get("maximum_wall_seconds") != HISTORICAL_BUDGET_MAXIMUM_SECONDS
            or budget_manifest.get("elapsed_time_reset") is not False
            or budget_manifest.get("historical_ledger_sha256") != budget["ledger_sha256"]):
        raise ValueError("derivative cumulative budget ledger provenance or continuity mismatch")
    if manifest["side_effects"] != {
        "assignment_draws_generated": False, "potential_outcomes_generated": False,
        "observations_generated": False, "calibration_executed": False,
        "confirmatory_execution_executed": False,
    }:
        raise ValueError("migration manifest side-effect flags are not all false")
    mappings = manifest.get("checkpoint_mappings")
    if not isinstance(mappings, list) or len(mappings) != 9:
        raise ValueError("migration manifest must contain exactly nine mappings")
    if len({x["assignment_replicate_id"] for x in mappings}) != 9:
        raise ValueError("migration manifest contains duplicate assignment identities")
    seen_source, seen_target = set(), set()
    for item in mappings:
        source_path, target_path = item["source_path"], item["derivative_path"]
        if source_path not in EXPECTED_CHECKPOINT_PATHS or source_path in seen_source:
            raise ValueError("unexpected or duplicate source mapping")
        expected_target = source_path.replace("direct-zt-primary/checkpoints/", "direct-zt-migrated/checkpoints/")
        if target_path != expected_target or target_path in seen_target:
            raise ValueError("unexpected or duplicate derivative mapping")
        seen_source.add(source_path); seen_target.add(target_path)
        source_raw = checkpoints[source_path]
        if _file_sha(source_raw) != item["source_file_sha256"]:
            raise ValueError("source checkpoint file hash mismatch")
        n = int(Path(source_path).parts[2][1:])
        scenario = Path(source_path).parts[3].removesuffix(".checkpoint.json")
        original = _checkpoint(source_raw, expected_n=n, expected_scenario=scenario)
        row = original["rows"][0]
        assignment_id = row["assignment_replicate_id"]
        if assignment_id != item["assignment_replicate_id"] or assignment_id not in record_index:
            raise ValueError("source row assignment identity mismatch")
        scenario_audit = scenario_index[(n, scenario)]
        if (row["cluster_count"] != scenario_audit["cluster_count"]
                or abs(row["effective_cluster_count"] - scenario_audit["effective_cluster_count"]) > 1e-10
                or abs(row["hoeffding_radius_95"] - scenario_audit["hoeffding_radius_95"]) > 1e-10):
            raise ValueError("source row statistical support mismatch")
        derivative_path = output_dir / target_path
        derivative_raw = derivative_path.read_bytes()
        if _file_sha(derivative_raw) != item["derivative_file_sha256"]:
            raise ValueError("derivative file hash mismatch")
        derivative = json.loads(derivative_raw)
        if derivative.get("checkpoint_sha256") != canonical_sha({k: v for k, v in derivative.items() if k != "checkpoint_sha256"}):
            raise ValueError("derivative checkpoint self-digest mismatch")
        expected = _derive_checkpoint(original, target["source_closure_sha256"], target["audit_sha256"])
        if derivative != expected:
            raise ValueError("derivative changed historical content beyond the two authorized identity bindings")
        if item["source_checkpoint_sha256"] != original["checkpoint_sha256"]:
            raise ValueError("manifest original checkpoint digest mismatch")
        if item["derivative_checkpoint_sha256"] != derivative["checkpoint_sha256"]:
            raise ValueError("manifest derivative checkpoint digest mismatch")
        if item["row_payload_sha256"] != canonical_sha(original["rows"]):
            raise ValueError("manifest row payload digest mismatch")
        for key, value in (("parameterization_sha256", row["parameterization_sha256"]),
                           ("roster_sha256", row["roster_sha256"]),
                           ("seed_commitment_sha256", row["seed_commitment_sha256"]),
                           ("scenario_sha256", row["scenario_sha256"])):
            if item[key] != value:
                raise ValueError(f"manifest {key} mismatch")
    if seen_source != set(EXPECTED_CHECKPOINT_PATHS) or len(seen_target) != 9:
        raise ValueError("migration does not map exactly the nine expected historical checkpoints")
    accounting = manifest["accounting"]
    if accounting != {
        "source_checkpoint_count": 9, "derivative_checkpoint_count": 9,
        "unique_assignment_identity_count": 9, "records_counted_within_authorized_total": 9,
        "authorized_total": 7400, "remaining_unique_assignment_records": 7391,
    }:
        raise ValueError("migration accounting mismatch")
    return {"disposition": "PASS", "scope": "NON_EXECUTING_CHECKPOINT_MIGRATION",
            "source_checkpoints_verified": 9, "derivative_checkpoints_verified": 9,
            "unique_assignment_identities": 9, "new_assignments_generated": 0,
            "remaining_unique_assignment_records": 7391,
            "historical_elapsed_seconds_preserved": HISTORICAL_BUDGET_ELAPSED_SECONDS,
            "derivative_budget_ledger_sha256": derivative_budget["ledger_sha256"],
            "manifest_sha256": manifest["manifest_sha256"]}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("migrate", "verify"))
    parser.add_argument("--checkpoint-zip", required=True)
    parser.add_argument("--payload-zip", required=True)
    parser.add_argument("--identity-audit-zip", required=True)
    parser.add_argument("--target-preflight", required=True)
    parser.add_argument("--output-dir", required=True)
    parser.add_argument("--root-seed-hex", required=True)
    parser.add_argument("--run-id", type=int, required=True)
    parser.add_argument("--run-attempt", type=int, default=1)
    parser.add_argument("--branch", required=True)
    parser.add_argument("--commit", required=True)
    parser.add_argument("--workflow-path", default=".github/workflows/c10-s-direct-zt-checkpoint-migration.yml")
    args = parser.parse_args()
    common = dict(
        checkpoint_zip=Path(args.checkpoint_zip), payload_zip=Path(args.payload_zip),
        identity_audit_zip=Path(args.identity_audit_zip), target_preflight_path=Path(args.target_preflight),
        output_dir=Path(args.output_dir), root_seed_hex=args.root_seed_hex,
    )
    if args.mode == "migrate":
        result = migrate(**common, run_id=args.run_id, run_attempt=args.run_attempt,
                         branch=args.branch, commit=args.commit, workflow_path=args.workflow_path)
    else:
        result = verify(**common, expected_run_id=args.run_id, expected_run_attempt=args.run_attempt,
                        expected_commit=args.commit, expected_branch=args.branch)
    print(json.dumps(result, sort_keys=True, indent=2, allow_nan=False))
    if result.get("disposition") != "PASS" and args.mode == "verify":
        raise SystemExit(2)


if __name__ == "__main__":
    main()
