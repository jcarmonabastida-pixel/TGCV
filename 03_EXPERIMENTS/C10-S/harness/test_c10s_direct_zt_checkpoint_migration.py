import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import c10s_direct_zt_checkpoint_migration as migration
from c10s_direct_zt_calibration_checkpoint import canonical_sha


class CheckpointMigrationTests(unittest.TestCase):
    def make_checkpoint(self):
        n = 16
        scenario = "DIRECT-ZT-CENTRAL-REFERENCE"
        row = {
            "assignment_replicate_id": f"CAL-{n:06d}-{scenario}-00000",
            "n_units": n,
            "scenario_id": scenario,
            "scenario_sha256": "a" * 64,
            "parameterization_sha256": "b" * 64,
            "roster_sha256": "c" * 64,
            "seed_commitment_sha256": "d" * 64,
            "cluster_count": 4,
            "effective_cluster_count": 4.0,
            "hoeffding_radius_95": 2.7,
            "estimate_theta_t_qx": 0.0,
            "ci_lower": -1.0,
            "ci_upper": 1.0,
            "covered": True,
            "measurement_status": "POINT_IDENTIFIED_UNDER_IDEAL_COMPLETE_S3",
            "disposition": "INCLUDES_ZERO",
            "truth_theta_t_qx": 0.0,
            "dgp_replicate_id": "DGP-N000016-001",
            "scope": "CALIBRATION_ONLY_NON_CONFIRMATORY",
        }
        payload = {
            "identity": {
                "schema": "TGCV-C10S-DIRECT-ZT-CHECKPOINT-001",
                "n_units": n,
                "scenario_id": scenario,
                "scenario_sha256": "a" * 64,
                "plan_sha256": migration.PLAN_SHA256,
                "root_seed_commitment_sha256": migration.ROOT_SEED_COMMITMENT,
                "source_closure_sha256": migration.HISTORICAL_SOURCE_CLOSURE,
                "audit_sha256": migration.HISTORICAL_AUDIT,
                "assignment_replicates": 100,
            },
            "rows": [row],
            "completed": False,
            "last_block": 1,
            "elapsed_seconds": 10.0,
        }
        payload["checkpoint_sha256"] = canonical_sha(payload)
        return payload


    def test_historical_audit_digest_matches_frozen_64_character_identity(self):
        self.assertEqual(migration.HISTORICAL_AUDIT, "2e949e4789c5c80a03a88eadd030e6469ab841981ea6ecb681139a7d58a887f0")
        self.assertEqual(len(migration.HISTORICAL_AUDIT), 64)

    def test_derivative_changes_only_two_identity_bindings_and_self_digest(self):
        original = self.make_checkpoint()
        derivative = migration._derive_checkpoint(original, "e" * 64, "f" * 64)
        self.assertEqual(derivative["rows"], original["rows"])
        self.assertEqual(derivative["completed"], original["completed"])
        self.assertEqual(derivative["last_block"], original["last_block"])
        self.assertEqual(derivative["elapsed_seconds"], original["elapsed_seconds"])
        for key, value in original["identity"].items():
            if key not in ("source_closure_sha256", "audit_sha256"):
                self.assertEqual(derivative["identity"][key], value)
        self.assertEqual(derivative["identity"]["source_closure_sha256"], "e" * 64)
        self.assertEqual(derivative["identity"]["audit_sha256"], "f" * 64)
        self.assertEqual(
            derivative["checkpoint_sha256"],
            canonical_sha({k: v for k, v in derivative.items() if k != "checkpoint_sha256"}),
        )
        self.assertNotEqual(derivative["checkpoint_sha256"], original["checkpoint_sha256"])

    def test_original_checkpoint_verification_rejects_tampered_rows(self):
        payload = self.make_checkpoint()
        raw = json.dumps(payload).encode()
        parsed = migration._checkpoint(
            raw, expected_n=16, expected_scenario="DIRECT-ZT-CENTRAL-REFERENCE"
        )
        self.assertEqual(parsed["rows"], payload["rows"])
        payload["rows"][0]["covered"] = False
        with self.assertRaisesRegex(ValueError, "self-digest"):
            migration._checkpoint(
                json.dumps(payload).encode(),
                expected_n=16, expected_scenario="DIRECT-ZT-CENTRAL-REFERENCE"
            )

    def test_checkpoint_verification_rejects_unexpected_assignment_id(self):
        payload = self.make_checkpoint()
        payload["rows"][0]["assignment_replicate_id"] = "CAL-000016-DIRECT-ZT-CENTRAL-REFERENCE-00001"
        payload["checkpoint_sha256"] = canonical_sha(
            {k: v for k, v in payload.items() if k != "checkpoint_sha256"}
        )
        with self.assertRaisesRegex(ValueError, "assignment identity"):
            migration._checkpoint(
                json.dumps(payload).encode(),
                expected_n=16, expected_scenario="DIRECT-ZT-CENTRAL-REFERENCE"
            )

    def test_derivative_budget_ledger_preserves_historical_elapsed_and_binds_target(self):
        historical = {
            "identity": {
                "schema": "TGCV-C10S-DIRECT-ZT-BUDGET-LEDGER-001",
                "source_closure_sha256": migration.HISTORICAL_SOURCE_CLOSURE,
                "audit_sha256": migration.HISTORICAL_AUDIT,
                "root_seed_commitment_sha256": migration.ROOT_SEED_COMMITMENT,
                "maximum_wall_seconds": migration.HISTORICAL_BUDGET_MAXIMUM_SECONDS,
            },
            "elapsed_seconds": migration.HISTORICAL_BUDGET_ELAPSED_SECONDS,
        }
        historical["ledger_sha256"] = canonical_sha(historical)
        derivative = migration._derive_budget_ledger(historical, "e" * 64, "f" * 64)
        self.assertEqual(derivative["elapsed_seconds"], 3043.131721383)
        self.assertEqual(derivative["identity"]["source_closure_sha256"], "e" * 64)
        self.assertEqual(derivative["identity"]["audit_sha256"], "f" * 64)
        self.assertEqual(derivative["identity"]["maximum_wall_seconds"], 9900)
        self.assertFalse(derivative["provenance"]["elapsed_time_reset"])
        self.assertEqual(derivative["provenance"]["historical_ledger_sha256"], historical["ledger_sha256"])
        self.assertEqual(derivative["ledger_sha256"], canonical_sha({k:v for k,v in derivative.items() if k != "ledger_sha256"}))

    def test_derivative_budget_ledger_rejects_elapsed_reset_or_identity_drift(self):
        historical = {
            "identity": {
                "schema": "TGCV-C10S-DIRECT-ZT-BUDGET-LEDGER-001",
                "source_closure_sha256": migration.HISTORICAL_SOURCE_CLOSURE,
                "audit_sha256": migration.HISTORICAL_AUDIT,
                "root_seed_commitment_sha256": migration.ROOT_SEED_COMMITMENT,
                "maximum_wall_seconds": migration.HISTORICAL_BUDGET_MAXIMUM_SECONDS,
            },
            "elapsed_seconds": migration.HISTORICAL_BUDGET_ELAPSED_SECONDS + 1,
        }
        historical["ledger_sha256"] = canonical_sha(historical)
        with self.assertRaisesRegex(ValueError, "elapsed time"):
            migration._derive_budget_ledger(historical, "e" * 64, "f" * 64)

    def test_budget_ledger_runtime_preserves_derivation_provenance(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "budget-ledger.json"
            provenance = {"elapsed_time_reset": False, "historical_elapsed_seconds": 3043.131721383}
            identity = {
                "schema": "TGCV-C10S-DIRECT-ZT-BUDGET-LEDGER-001",
                "source_closure_sha256": "e" * 64,
                "audit_sha256": "f" * 64,
                "root_seed_commitment_sha256": migration.ROOT_SEED_COMMITMENT,
                "maximum_wall_seconds": 9900,
            }
            payload = {"identity": identity, "elapsed_seconds": 3043.131721383, "provenance": provenance}
            payload["ledger_sha256"] = canonical_sha(payload)
            path.write_text(json.dumps(payload), encoding="utf-8")
            from c10s_direct_zt_calibration_checkpoint import RunBudgetLedger
            ledger = RunBudgetLedger(path, source_closure_sha256="e" * 64, audit_sha256="f" * 64,
                seed_commitment=migration.ROOT_SEED_COMMITMENT, maximum_wall_seconds=9900)
            ledger.save(3044.0)
            persisted = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(persisted["provenance"], provenance)
            self.assertEqual(persisted["elapsed_seconds"], 3044.0)
            self.assertEqual(persisted["ledger_sha256"], canonical_sha({k:v for k,v in persisted.items() if k != "ledger_sha256"}))


    def test_recovery_adapter_imports_exactly_nine_checkpoints_and_ledger(self):
        from c10s_direct_zt_checkpoint_recovery import restore
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            migration_dir = root / "migration"
            migration_dir.mkdir()
            source = "e" * 64
            audit = "f" * 64
            mappings = []
            for n, scenarios in migration.SCENARIOS.items():
                for scenario in scenarios:
                    row = {
                        "assignment_replicate_id": f"CAL-{n:06d}-{scenario}-00000",
                        "n_units": n, "scenario_id": scenario, "scenario_sha256": "a" * 64,
                        "parameterization_sha256": "b" * 64, "roster_sha256": "c" * 64,
                        "seed_commitment_sha256": "d" * 64, "cluster_count": 4,
                        "effective_cluster_count": 4.0, "hoeffding_radius_95": 2.7,
                        "estimate_theta_t_qx": 0.0, "measurement_status": "POINT_IDENTIFIED",
                    }
                    identity = {
                        "schema": "TGCV-C10S-DIRECT-ZT-CHECKPOINT-001",
                        "n_units": n, "scenario_id": scenario, "scenario_sha256": "a" * 64,
                        "plan_sha256": migration.PLAN_SHA256,
                        "root_seed_commitment_sha256": migration.ROOT_SEED_COMMITMENT,
                        "source_closure_sha256": source, "audit_sha256": audit,
                        "assignment_replicates": 100,
                    }
                    checkpoint = {"identity": identity, "rows": [row], "completed": False,
                                   "last_block": 1, "elapsed_seconds": 1.0}
                    checkpoint["checkpoint_sha256"] = canonical_sha(checkpoint)
                    relative = f"direct-zt-migrated/checkpoints/N{n:06d}/{scenario}.checkpoint.json"
                    target = migration_dir / relative
                    target.parent.mkdir(parents=True, exist_ok=True)
                    raw = (json.dumps(checkpoint, sort_keys=True, separators=(",", ":")) + "\n").encode()
                    target.write_bytes(raw)
                    mappings.append({
                        "derivative_path": relative, "derivative_file_sha256": __import__("hashlib").sha256(raw).hexdigest(),
                        "assignment_replicate_id": row["assignment_replicate_id"], "n_units": n,
                        "scenario_id": scenario, "row_payload_sha256": canonical_sha([row]),
                        "scenario_sha256": row["scenario_sha256"],
                        "parameterization_sha256": row["parameterization_sha256"],
                        "roster_sha256": row["roster_sha256"],
                        "seed_commitment_sha256": row["seed_commitment_sha256"],
                        "cluster_count": row["cluster_count"],
                        "effective_cluster_count": row["effective_cluster_count"],
                        "hoeffding_radius_95": row["hoeffding_radius_95"],
                    })
            budget = {
                "identity": {
                    "schema": "TGCV-C10S-DIRECT-ZT-BUDGET-LEDGER-001",
                    "source_closure_sha256": source, "audit_sha256": audit,
                    "root_seed_commitment_sha256": migration.ROOT_SEED_COMMITMENT,
                    "maximum_wall_seconds": 9900,
                },
                "elapsed_seconds": 3043.131721383,
                "provenance": {
                    "historical_run_id": migration.HISTORICAL_RUN_ID,
                    "historical_source_commit": migration.HISTORICAL_COMMIT,
                    "historical_source_closure_sha256": migration.HISTORICAL_SOURCE_CLOSURE,
                    "historical_audit_sha256": migration.HISTORICAL_AUDIT,
                    "historical_ledger_sha256": "9" * 64,
                    "historical_elapsed_seconds": 3043.131721383, "elapsed_time_reset": False,
                },
            }
            budget["ledger_sha256"] = canonical_sha(budget)
            budget_raw = (json.dumps(budget, sort_keys=True, separators=(",", ":")) + "\n").encode()
            (migration_dir / "direct-zt-migrated").mkdir(exist_ok=True)
            (migration_dir / "direct-zt-migrated/budget-ledger.json").write_bytes(budget_raw)
            manifest = {
                "schema": "TGCV-C10S-DIRECT-ZT-CHECKPOINT-MIGRATION-001",
                "scope": "NON_EXECUTING_CHECKPOINT_MIGRATION",
                "migration_run": {
                    "run_id": 123, "run_attempt": 1,
                    "branch": "research/c10-s-accessibility-value-prototype",
                    "commit": "1" * 40,
                    "workflow_path": ".github/workflows/c10-s-direct-zt-checkpoint-migration.yml",
                },
                "historical_origin": {
                    "run_id": migration.HISTORICAL_RUN_ID,
                    "source_commit": migration.HISTORICAL_COMMIT,
                    "source_closure_sha256": migration.HISTORICAL_SOURCE_CLOSURE,
                    "audit_sha256": migration.HISTORICAL_AUDIT,
                },
                "target_binding": {
                    "source_closure_sha256": source, "audit_sha256": audit,
                    "plan_sha256": migration.PLAN_SHA256,
                    "root_seed_commitment_sha256": migration.ROOT_SEED_COMMITMENT,
                    "preflight_disposition": "PASS",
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
                "checkpoint_mappings": mappings,
                "derivative_budget_ledger": {
                    "path": "direct-zt-migrated/budget-ledger.json",
                    "file_sha256": __import__("hashlib").sha256(budget_raw).hexdigest(),
                    "ledger_sha256": budget["ledger_sha256"],
                    "historical_ledger_sha256": "9" * 64,
                    "elapsed_seconds": 3043.131721383,
                    "maximum_wall_seconds": 9900,
                    "elapsed_time_reset": False,
                },
            }
            manifest["manifest_sha256"] = migration._manifest_digest(manifest)
            (migration_dir / "migration-manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
            checkpoint_out = root / "primary/checkpoints"
            ledger_out = root / "primary/budget-ledger.json"
            result = restore(
                migration_dir=migration_dir, primary_checkpoint_dir=checkpoint_out,
                budget_ledger_path=ledger_out, expected_manifest_sha256=manifest["manifest_sha256"],
                expected_source_closure_sha256=source, expected_audit_sha256=audit,
                expected_commit="1" * 40, expected_run_id=123,
            )
            self.assertEqual(result["disposition"], "PASS")
            self.assertEqual(result["imported_checkpoint_count"], 9)
            self.assertEqual(len(list(checkpoint_out.rglob("*.checkpoint.json"))), 9)
            self.assertEqual(json.loads(ledger_out.read_text())["elapsed_seconds"], 3043.131721383)

    def test_recovery_adapter_rejects_path_traversal(self):
        from c10s_direct_zt_checkpoint_recovery import _safe_artifact_path
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            with self.assertRaisesRegex(ValueError, "unsafe"):
                _safe_artifact_path(root, "../escape.json")

    def test_manifest_digest_detects_mutation(self):
        manifest = {"schema": "test", "accounting": {"remaining": 7391}}
        manifest["manifest_sha256"] = migration._manifest_digest(manifest)
        self.assertEqual(manifest["manifest_sha256"], migration._manifest_digest(manifest))
        manifest["accounting"]["remaining"] = 7390
        self.assertNotEqual(manifest["manifest_sha256"], migration._manifest_digest(manifest))

    def test_zip_reader_fails_closed_on_hash_or_entry_mismatch(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bundle.zip"
            import zipfile
            with zipfile.ZipFile(path, "w") as archive:
                archive.writestr("expected.json", "{}")
            raw = path.read_bytes()
            import hashlib
            digest = hashlib.sha256(raw).hexdigest()
            self.assertEqual(
                migration._read_zip(path, digest, {"expected.json"})["expected.json"], b"{}"
            )
            with self.assertRaisesRegex(ValueError, "SHA-256"):
                migration._read_zip(path, "0" * 64, {"expected.json"})
            with self.assertRaisesRegex(ValueError, "entry set"):
                migration._read_zip(path, digest, {"other.json"})


if __name__ == "__main__":
    unittest.main()
