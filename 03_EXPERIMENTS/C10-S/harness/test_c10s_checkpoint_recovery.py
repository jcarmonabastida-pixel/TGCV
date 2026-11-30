from __future__ import annotations

import hashlib
import json
import unittest

from c10s_checkpoint_recovery_audit import same_scientific_binding

from c10s_checkpoint_recovery import (
    CheckpointRecoveryError,
    V1_SCHEMA,
    build_checkpoint_v2_manifest,
    extend_checkpoint_v2_manifest,
    validate_checkpoint_v2_manifest,
    validate_execution_segments,
    validate_legacy_checkpoint_v1,
)


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)


def fixture():
    assignment = {
        "scenario_id": "SYNTH", "scenario_version": "1", "n_units": 4,
        "outer_world_id": "outer-000000", "assignment_replicate": 0,
        "world_family_id": "FAMILY", "world_id": "WORLD", "run_id": "RUN",
        "dgp_profile_sha256": "a" * 64, "randomization_salt": "salt-0",
    }
    salt_sha = hashlib.sha256(canonical("salt-0").encode()).hexdigest()
    record = {key: assignment[key] for key in (
        "scenario_id", "scenario_version", "n_units", "outer_world_id",
        "assignment_replicate", "world_id", "run_id", "dgp_profile_sha256",
    )}
    record["assignment_randomization_sha256"] = salt_sha
    payload = (canonical(record) + "\n").encode()
    bank = {"zip_sha256": "1" * 64, "row_count": 1}
    binding = {
        "decision_id": "DEC-C10-S-THETAA-REF-001",
        "runner_implementation": {"commit_sha": "2" * 40, "git_blob_sha1": "3" * 40},
        "dgp_implementation": {"commit_sha": "4" * 40, "git_blob_sha1": "5" * 40},
        "world_pipeline_implementation": {"commit_sha": "6" * 40, "git_blob_sha1": "7" * 40},
    }
    manifest = {
        "schema": V1_SCHEMA, "world_family_id": "FAMILY",
        "outer_world_id": "outer-000000", "evaluation_seed_bank": bank,
        "decision_binding": binding, "execution_source_commit": "8" * 40,
        "completed_record_count": 1, "record_file_bytes": len(payload),
        "record_file_sha256": hashlib.sha256(payload).hexdigest(),
        "record_file": "replicate-records-FAMILY-outer-000000.jsonl", "planned_record_count": 2,
    }
    return assignment, record, payload, bank, binding, manifest


class HistoricalBindingCompatibilityTests(unittest.TestCase):
    def test_historical_runner_and_sidecar_are_preserved_but_scientific_identity_matches(self):
        historical = {"decision_id": "DEC-C10-S-THETAA-REF-001", "scope_label": "BOUNDED_SYNTHETIC_REFERENCE_CASE", "confirmatory_design": {"n": 738, "m": 2, "r": 1000}, "evaluation_seed_bank": {"payload_sha256": "a" * 64}, "runner_implementation": {"commit_sha": "1" * 40}, "sidecar_sha256": "2" * 64, "dgp_implementation": {"git_blob_sha1": "3" * 40}, "world_pipeline_implementation": {"git_blob_sha1": "4" * 40}}
        current = {**historical, "runner_implementation": {"commit_sha": "5" * 40}, "sidecar_sha256": "6" * 64}
        self.assertTrue(same_scientific_binding(historical, current))

    def test_historical_binding_rejects_decision_design_or_bank_drift(self):
        baseline = {"decision_id": "DEC-C10-S-THETAA-REF-001", "confirmatory_design": {"n": 738, "m": 2, "r": 1000}, "evaluation_seed_bank": {"payload_sha256": "a" * 64}, "runner_implementation": {"commit_sha": "1" * 40}, "sidecar_sha256": "2" * 64}
        candidates = [{**baseline, "decision_id": "OTHER"}, {**baseline, "confirmatory_design": {"n": 739, "m": 2, "r": 1000}}, {**baseline, "evaluation_seed_bank": {"payload_sha256": "b" * 64}}]
        for candidate in candidates:
            with self.subTest(candidate=candidate):
                self.assertFalse(same_scientific_binding(baseline, candidate))


class CheckpointRecoveryTests(unittest.TestCase):
    def _recover(self):
        assignment, _, payload, bank, binding, manifest = fixture()
        second = dict(
            assignment, assignment_replicate=1, randomization_salt="salt-1", run_id="RUN-1",
        )
        recovered = validate_legacy_checkpoint_v1(
            manifest, payload, [assignment, second], world_family_id="FAMILY",
            outer_world_id="outer-000000", bank_identity=bank,
            decision_binding=binding, source_commit="8" * 40,
        )
        return assignment, payload, bank, binding, manifest, recovered

    def test_v1_uses_only_exact_committed_prefix_and_ignores_tail(self):
        assignment, _, payload, bank, binding, manifest = fixture()
        tail = b'{"uncommitted":true}\n'
        result = validate_legacy_checkpoint_v1(
            manifest, payload + tail, [assignment, dict(
                assignment, assignment_replicate=1, randomization_salt="salt-1", run_id="RUN-1",
            )], world_family_id="FAMILY",
            outer_world_id="outer-000000", bank_identity=bank,
            decision_binding=binding, source_commit="8" * 40,
        )
        self.assertEqual(result["record_count"], 1)
        self.assertEqual(result["committed_payload"], payload)
        self.assertEqual(result["ignored_tail_bytes"], len(tail))

    def test_v1_rejects_mutated_prefix_wrong_count_and_wrong_source(self):
        assignment, _, payload, bank, binding, manifest = fixture()
        mutated = bytearray(payload)
        mutated[5] ^= 1
        cases = [
            (manifest, bytes(mutated), "8" * 40),
            (dict(manifest, completed_record_count=2), payload, "8" * 40),
            (manifest, payload, "9" * 40),
        ]
        for candidate, raw, source in cases:
            with self.subTest(source=source, count=candidate["completed_record_count"]):
                with self.assertRaises(CheckpointRecoveryError):
                    validate_legacy_checkpoint_v1(
                        candidate, raw, [assignment, dict(
                            assignment, assignment_replicate=1, randomization_salt="salt-1", run_id="RUN-1",
                        )], world_family_id="FAMILY",
                        outer_world_id="outer-000000", bank_identity=bank,
                        decision_binding=binding, source_commit=source,
                    )

    def test_v1_rejects_a_valid_record_that_is_not_the_next_prefix_assignment(self):
        assignment, record, payload, bank, binding, manifest = fixture()
        later_assignment = dict(
            assignment, assignment_replicate=1, randomization_salt="salt-1", run_id="RUN-1",
        )
        later_record = dict(record, assignment_replicate=1, run_id="RUN-1")
        later_record["assignment_randomization_sha256"] = hashlib.sha256(
            canonical("salt-1").encode()
        ).hexdigest()
        later_payload = (canonical(later_record) + "\n").encode()
        later_manifest = dict(
            manifest, completed_record_count=1, record_file_bytes=len(later_payload),
            record_file_sha256=hashlib.sha256(later_payload).hexdigest(),
        )
        with self.assertRaises(CheckpointRecoveryError):
            validate_legacy_checkpoint_v1(
                later_manifest, later_payload, [assignment, later_assignment],
                world_family_id="FAMILY", outer_world_id="outer-000000",
                bank_identity=bank, decision_binding=binding, source_commit="8" * 40,
            )

    def test_v1_rejects_duplicate_and_undeclared_assignments(self):
        assignment, record, payload, bank, binding, manifest = fixture()
        duplicate = (canonical(record) + "\n" + canonical(record) + "\n").encode()
        duplicate_manifest = dict(
            manifest, completed_record_count=2, record_file_bytes=len(duplicate),
            record_file_sha256=hashlib.sha256(duplicate).hexdigest(),
        )
        with self.assertRaises(CheckpointRecoveryError):
            validate_legacy_checkpoint_v1(
                duplicate_manifest, duplicate, [assignment, dict(
                    assignment, assignment_replicate=1, randomization_salt="salt-1", run_id="RUN-1",
                )], world_family_id="FAMILY",
                outer_world_id="outer-000000", bank_identity=bank,
                decision_binding=binding, source_commit="8" * 40,
            )
        with self.assertRaises(CheckpointRecoveryError):
            validate_legacy_checkpoint_v1(
                manifest, payload, [], world_family_id="FAMILY",
                outer_world_id="outer-000000", bank_identity=bank,
                decision_binding=binding, source_commit="8" * 40,
            )

    def test_v2_preserves_historical_segment_and_accepts_new_segment(self):
        assignment, payload, bank, binding, legacy, recovered = self._recover()
        v2 = build_checkpoint_v2_manifest(legacy_manifest=legacy, recovery=recovered)
        second_assignment = dict(
            assignment, assignment_replicate=1, randomization_salt="salt-1", run_id="RUN-1",
        )
        _, record, _, _, _, _ = fixture()
        second_record = dict(record, assignment_replicate=1, run_id="RUN-1")
        second_record["assignment_randomization_sha256"] = hashlib.sha256(
            canonical("salt-1").encode()
        ).hexdigest()
        full_payload = payload + (canonical(second_record) + "\n").encode()
        new_segment = {
            "source_commit": "9" * 40, "runner_commit": "a" * 40,
            "runner_blob_sha1": "b" * 40, "adapter_sha256": "c" * 64,
            "provenance_kind": "RECOVERY_IMPLEMENTATION",
        }
        extended = extend_checkpoint_v2_manifest(
            v2, full_payload, new_record_count=1, new_segment=new_segment,
        )
        checked = validate_checkpoint_v2_manifest(
            extended, full_payload, [assignment, second_assignment],
            world_family_id="FAMILY", outer_world_id="outer-000000",
            bank_identity=bank, decision_binding=binding,
        )
        self.assertEqual(checked["record_count"], 2)
        self.assertEqual(checked["segments"][0]["source_commit"], "8" * 40)
        self.assertEqual(checked["segments"][1]["source_commit"], "9" * 40)

    def test_v2_extension_rejects_declared_count_mismatch_and_invalid_jsonl(self):
        assignment, payload, _, _, legacy, recovered = self._recover()
        v2 = build_checkpoint_v2_manifest(legacy_manifest=legacy, recovery=recovered)
        _, record, _, _, _, _ = fixture()
        second_record = dict(record, assignment_replicate=1, run_id="RUN-1")
        second_record["assignment_randomization_sha256"] = hashlib.sha256(
            canonical("salt-1").encode()
        ).hexdigest()
        valid_line = (canonical(second_record) + "\n").encode()
        segment = {
            "source_commit": "9" * 40, "runner_commit": "a" * 40,
            "runner_blob_sha1": "b" * 40, "adapter_sha256": "c" * 64,
            "provenance_kind": "RECOVERY_IMPLEMENTATION",
        }
        with self.assertRaises(CheckpointRecoveryError):
            extend_checkpoint_v2_manifest(
                v2, payload + valid_line, new_record_count=2, new_segment=segment,
            )
        with self.assertRaises(CheckpointRecoveryError):
            extend_checkpoint_v2_manifest(
                v2, payload + b'not-json\n', new_record_count=1, new_segment=segment,
            )

    def test_historical_segment_cannot_claim_a_recovery_adapter(self):
        _, payload, _, _, legacy, recovered = self._recover()
        v2 = build_checkpoint_v2_manifest(legacy_manifest=legacy, recovery=recovered)
        corrupted = dict(v2)
        corrupted["execution_segments"] = [
            dict(v2["execution_segments"][0], adapter_sha256="c" * 64)
        ]
        assignment, *_ = fixture()
        second = dict(
            assignment, assignment_replicate=1, randomization_salt="salt-1", run_id="RUN-1",
        )
        with self.assertRaises(CheckpointRecoveryError):
            validate_checkpoint_v2_manifest(
                corrupted, payload, [assignment, second],
                world_family_id="FAMILY", outer_world_id="outer-000000",
                bank_identity=legacy["evaluation_seed_bank"],
                decision_binding=legacy["decision_binding"],
            )

    def test_v2_rejects_legacy_prefix_rewrite_and_segment_gap(self):
        _, payload, _, _, legacy, recovered = self._recover()
        v2 = build_checkpoint_v2_manifest(legacy_manifest=legacy, recovery=recovered)
        with self.assertRaises(CheckpointRecoveryError):
            extend_checkpoint_v2_manifest(
                v2, b"x" + payload, new_record_count=1,
                new_segment={
                    "source_commit": "9" * 40, "runner_commit": "a" * 40,
                    "runner_blob_sha1": "b" * 40, "adapter_sha256": "c" * 64,
                },
            )
        with self.assertRaises(CheckpointRecoveryError):
            validate_execution_segments(
                [dict(v2["execution_segments"][0], record_start_index=1)], 1,
            )

    def test_segments_reject_overlap_invalid_hash_and_incomplete_coverage(self):
        good = {
            "record_start_index": 0, "record_end_index_exclusive": 1,
            "source_commit": "1" * 40, "runner_commit": "2" * 40,
            "runner_blob_sha1": "3" * 40, "adapter_sha256": "4" * 64,
        }
        self.assertEqual(len(validate_execution_segments([good], 1)), 1)
        bad_rows = [
            [dict(good, record_end_index_exclusive=2), dict(
                good, record_start_index=1, record_end_index_exclusive=3,
            )],
            [dict(good, runner_blob_sha1="x" * 40)],
            [dict(good, record_end_index_exclusive=0)],
        ]
        for rows in bad_rows:
            with self.subTest(rows=rows):
                with self.assertRaises(CheckpointRecoveryError):
                    validate_execution_segments(rows, 1)


if __name__ == "__main__":
    unittest.main()
