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
