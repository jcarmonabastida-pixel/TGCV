from __future__ import annotations

import math
import os
import json
import hashlib
from dataclasses import dataclass
from pathlib import Path
import tempfile
import unittest
from unittest import mock
from types import SimpleNamespace

from theta_a_calibration_protocol import (
    OuterWorldSamplingContract,
    ThetaACalibrationDesign,
    build_theta_a_candidate_scenario_roster,
    build_theta_a_seed_bank,
    ThetaAReplicateRecord,
)
from theta_a_confirmatory_runner import (
    ConfirmatoryRunnerError,
    _decision_row,
    _canonical_json,
    compute_confirmatory_decisions,
    aggregate_confirmatory_partitions,
    write_result_package,
    run_confirmatory_partition,
    verify_evaluation_seed_bank_archive,
    validate_decision_binding_sidecar,
    EXPECTED_DECISION_ID,
    EXPECTED_SCOPE_LABEL,
    EXPECTED_DECISION_PATH,
    EXPECTED_DECISION_COMMIT,
    EXPECTED_DECISION_BLOB,
    EXPECTED_SEED_BANK_ARTIFACT_ID,
    EXPECTED_SEED_BANK_RUN_ID,
    EXPECTED_BANK_ZIP_SHA256,
    EXPECTED_BANK_MANIFEST_SHA256,
    EXPECTED_BANK_PAYLOAD_SHA256,
    EXPECTED_SOURCE_COMMIT,
    EXPECTED_PROTOCOL_BLOB,
    EXPECTED_PROTOCOL_PATH,
    EXPECTED_RUNNER_PATH,
    EXPECTED_DGP_PATH,
    EXPECTED_DGP_COMMIT,
    EXPECTED_DGP_BLOB,
    EXPECTED_WORLD_PIPELINE_PATH,
    EXPECTED_WORLD_PIPELINE_COMMIT,
    EXPECTED_WORLD_PIPELINE_BLOB,
    EXPECTED_SCENARIO_IDS,
)


class ThetaAConfirmatoryRunnerTests(unittest.TestCase):
    def _design(self):
        return ThetaACalibrationDesign(
            scenario_specs=build_theta_a_candidate_scenario_roster(),
            n_grid=(4,),
            outer_worlds_m=2,
            assignment_replicates_r=2,
            confidence_level=0.95,
            namespace="CONFIRMATORY-RUNNER-TEST",
            outer_world_sampling=OuterWorldSamplingContract(
                mode="FIXED_FINITE_SET",
                contract_id="TEST-FIXED-WORLDS",
                contract_version="1",
                target_distribution_id="TEST-M2",
                target_distribution_version="1",
            ),
        )

    def _fixtures(self, design, missing_interval=False):
        assignments = []
        records = []
        for scenario in design.scenario_specs:
            for m in range(design.outer_worlds_m):
                outer_id = f"outer-{m:06d}"
                for r in range(design.assignment_replicates_r):
                    assignments.append(SimpleNamespace(
                        scenario_id=scenario.scenario_id,
                        scenario_version=scenario.scenario_version,
                        n_units=4,
                        outer_world_id=outer_id,
                        assignment_replicate=r,
                    ))
                    if scenario.scenario_id == "THETA_A_POSITIVE_V1":
                        lower, upper = 0.1, 0.9
                        identification = "IDENTIFIED"
                        reason = None
                    elif scenario.scenario_id == "THETA_A_NEGATIVE_V1":
                        lower, upper = -0.9, -0.1
                        identification = "IDENTIFIED"
                        reason = None
                    elif scenario.scenario_id in (
                        "THETA_A_NULL_V1", "THETA_A_ALTERNATIVE_COMMON_V1",
                    ):
                        lower, upper = ((0.1, 0.9) if r == 0 else (-0.5, 0.5))
                        identification = "IDENTIFIED"
                        reason = None
                    else:
                        lower, upper = None, None
                        identification = "NOT_IDENTIFIED"
                        reason = scenario.dgp_profile.expected_abstention_reason
                    if missing_interval and scenario.scenario_id == "THETA_A_POSITIVE_V1" and r == 0:
                        lower, upper = None, None
                    records.append(SimpleNamespace(
                        scenario_id=scenario.scenario_id,
                        scenario_version=scenario.scenario_version,
                        n_units=4,
                        outer_world_id=outer_id,
                        assignment_replicate=r,
                        analyzer_identification=identification,
                        inference_lower_bound=lower,
                        inference_upper_bound=upper,
                        inference_covered=True if lower is not None else None,
                        inference_width=(upper - lower) if lower is not None else None,
                        point_estimate=0.5 if lower is not None else None,
                        truth=scenario.dgp_profile.expected_theta_a_truth or 0.0,
                        observed_abstention_reason=reason,
                    ))
        return tuple(assignments), tuple(records)

    def test_decision_rules_are_per_world_and_alternative_matches_null_event(self):
        design = self._design()
        assignments, records = self._fixtures(design)
        result = compute_confirmatory_decisions(design, assignments, records)
        decisions = {
            (row["scenario_id"], row["outer_world_id"], row["metric"]): row
            for row in result["decisions"]
        }
        positive = decisions[("THETA_A_POSITIVE_V1", "outer-000000", "directional_recovery_rate")]
        negative = decisions[("THETA_A_NEGATIVE_V1", "outer-000000", "directional_recovery_rate")]
        null = decisions[("THETA_A_NULL_V1", "outer-000000", "false_directional_attribution_rate")]
        alternative = decisions[("THETA_A_ALTERNATIVE_COMMON_V1", "outer-000000", "false_direct_attribution_rate")]
        nonidentified = decisions[("THETA_A_TARGET_SUPPORT_NONIDENTIFIED_V1", "outer-000000", "correct_abstention_rate")]
        self.assertEqual(positive["status"], "PASS")
        self.assertEqual(negative["status"], "PASS")
        self.assertEqual(null["rate"], 0.5)
        self.assertEqual(alternative["rate"], null["rate"])
        self.assertEqual(null["status"], "FAIL")
        self.assertEqual(alternative["status"], "FAIL")
        self.assertEqual(nonidentified["rate"], 1.0)
        self.assertEqual(nonidentified["status"], "PASS")
        self.assertEqual(result["type_i_error"], "NOT_DEFINED_NO_TEST_PROCEDURE")
        self.assertEqual(result["power"], "NOT_DEFINED_NO_TEST_PROCEDURE")

    def test_missing_interval_fails_closed_without_complete_case_denominator(self):
        design = self._design()
        assignments, records = self._fixtures(design, missing_interval=True)
        result = compute_confirmatory_decisions(design, assignments, records)
        positive = next(
            row for row in result["decisions"]
            if row["scenario_id"] == "THETA_A_POSITIVE_V1"
            and row["outer_world_id"] == "outer-000000"
            and row["metric"] == "directional_recovery_rate"
        )
        self.assertEqual(positive["denominator_planned_R"], 2)
        self.assertIsNone(positive["rate"])
        self.assertEqual(positive["status"], "NOT_EVALUABLE")

    def test_report_only_metric_does_not_require_a_decision_threshold(self):
        row = _decision_row(
            "S", "outer-000000", "coverage", "truth covered", 9, 10,
            None, "REPORT_ONLY", True,
        )
        self.assertEqual(row["status"], "REPORTED")
        self.assertEqual(row["rate"], 0.9)
        self.assertIsNotNone(row["mcse_binomial_within_fixed_world"])

    def _decision_binding_fixture(self, directory, runner_path):
        import hashlib
        runner_bytes = runner_path.read_bytes()
        framed = b"blob " + str(len(runner_bytes)).encode("ascii") + b"\0" + runner_bytes
        runner_blob = hashlib.sha1(framed).hexdigest()
        return {
            "schema": "TGCV-C10S-THETA-A-DECISION-BINDING-1",
            "canonical_decision": {
                "decision_id": EXPECTED_DECISION_ID,
                "scope_label": EXPECTED_SCOPE_LABEL,
                "status": "ACCEPTED — BOUNDED REFERENCE-CASE EXCEPTION ONLY",
                "path": EXPECTED_DECISION_PATH,
                "commit_sha": EXPECTED_DECISION_COMMIT,
                "blob_sha": EXPECTED_DECISION_BLOB,
            },
            "evaluation_seed_bank": {
                "artifact_id": EXPECTED_SEED_BANK_ARTIFACT_ID,
                "workflow_run_id": EXPECTED_SEED_BANK_RUN_ID,
                "zip_sha256": EXPECTED_BANK_ZIP_SHA256,
                "manifest_sha256": EXPECTED_BANK_MANIFEST_SHA256,
                "payload_sha256": EXPECTED_BANK_PAYLOAD_SHA256,
                "row_count": 10000,
            },
            "source_baseline": {
                "commit_sha": EXPECTED_SOURCE_COMMIT,
                "protocol_path": EXPECTED_PROTOCOL_PATH,
                "protocol_git_blob_sha": EXPECTED_PROTOCOL_BLOB,
            },
            "runner_implementation": {
                "path": EXPECTED_RUNNER_PATH,
                "commit_sha": "973a1c6c80c62e1bbd1ecc6c488f13b811cd40de",
                "git_blob_sha1": runner_blob,
            },
            "dgp_implementation": {
                "path": EXPECTED_DGP_PATH,
                "commit_sha": EXPECTED_DGP_COMMIT,
                "git_blob_sha1": EXPECTED_DGP_BLOB,
            },
            "world_pipeline_implementation": {
                "path": EXPECTED_WORLD_PIPELINE_PATH,
                "commit_sha": EXPECTED_WORLD_PIPELINE_COMMIT,
                "git_blob_sha1": EXPECTED_WORLD_PIPELINE_BLOB,
            },
            "confirmatory_design": {
                "scenario_ids": list(EXPECTED_SCENARIO_IDS),
                "n": 738,
                "m": 2,
                "r": 1000,
                "confidence_level": 0.95,
                "estimand": "THETA_A_QX_GA_RCOMMON_VCONT",
                "outcome": "B1_SCALAR_VCONT",
                "primary_s3_observation": "IDEAL_PERFECT_COMPLETE",
                "outer_world_sampling": "FIXED_FINITE_SET",
            },
            "interpretation_limits": {
                "ab_06_07": "OPEN_FOR_BROADER_MATERIAL_SYSTEM_CLAIMS",
                "general_value_claim": False,
                "transportability_claim": False,
                "causal_delta_t_acc_to_delta_v_claim": False,
                "empirical_calibration_claim": False,
            },
        }

    def test_decision_binding_sidecar_accepts_exact_canonical_identities(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            runner = root / "runner.py"
            runner.write_text("exact runner source\\n", encoding="utf-8")
            sidecar = root / "decision-binding.json"
            sidecar.write_text(
                __import__("json").dumps(self._decision_binding_fixture(root, runner)),
                encoding="utf-8",
            )
            identity = {
                "zip_sha256": EXPECTED_BANK_ZIP_SHA256,
                "manifest_sha256": EXPECTED_BANK_MANIFEST_SHA256,
                "payload_sha256": EXPECTED_BANK_PAYLOAD_SHA256,
                "row_count": 10000,
            }
            dgp = Path(__file__).with_name("theta_a_calibration_dgp.py")
            pipeline = Path(__file__).with_name("c10s_world_pipeline.py")
            result = validate_decision_binding_sidecar(
                sidecar, identity, runner_file_path=runner,
                dgp_file_path=dgp, world_pipeline_file_path=pipeline,
            )
            self.assertEqual(result["decision_id"], EXPECTED_DECISION_ID)
            self.assertEqual(result["scope_label"], EXPECTED_SCOPE_LABEL)
            self.assertEqual(result["runner_implementation"]["git_blob_sha1"], self._decision_binding_fixture(root, runner)["runner_implementation"]["git_blob_sha1"])
            self.assertEqual(len(result["sidecar_sha256"]), 64)
            self.assertEqual(result["evaluation_seed_bank"]["artifact_id"], "15341979150")
            self.assertEqual(result["evaluation_seed_bank"]["manifest_sha256"], EXPECTED_BANK_MANIFEST_SHA256)
            self.assertEqual(result["confirmatory_design"]["n"], 738)
            self.assertEqual(result["confirmatory_design"]["m"], 2)
            self.assertEqual(result["confirmatory_design"]["r"], 1000)
            self.assertEqual(
                result["interpretation_limits"]["ab_06_07"],
                "OPEN_FOR_BROADER_MATERIAL_SYSTEM_CLAIMS",
            )
            self.assertFalse(result["interpretation_limits"]["general_value_claim"])
            self.assertFalse(result["interpretation_limits"]["causal_delta_t_acc_to_delta_v_claim"])

    def test_result_manifest_carries_decision_scope_seed_bank_and_limits(self):
        import json
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            runner = root / "runner.py"
            runner.write_text("exact runner source\\n", encoding="utf-8")
            payload = self._decision_binding_fixture(root, runner)
            sidecar = root / "decision-binding.json"
            sidecar.write_text(json.dumps(payload), encoding="utf-8")
            bank_identity = {
                "zip_sha256": EXPECTED_BANK_ZIP_SHA256,
                "manifest_sha256": EXPECTED_BANK_MANIFEST_SHA256,
                "payload_sha256": EXPECTED_BANK_PAYLOAD_SHA256,
                "row_count": 10000,
            }
            binding = validate_decision_binding_sidecar(
                sidecar, bank_identity, runner_file_path=runner,
                dgp_file_path=Path(__file__).with_name("theta_a_calibration_dgp.py"),
                world_pipeline_file_path=Path(__file__).with_name("c10s_world_pipeline.py"),
            )
            output = root / "result"
            write_result_package(
                output, self._design(), (), (), (), {"decisions": []},
                {"artifact_payload": {"sha256": EXPECTED_BANK_PAYLOAD_SHA256}}, {}, 0.0,
                base_world_bundle_materializations=6,
                decision_binding=binding,
            )
            manifest = json.loads((output / "result_manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["governing_decision"]["decision_id"], EXPECTED_DECISION_ID)
            self.assertEqual(manifest["governing_decision"]["scope_label"], EXPECTED_SCOPE_LABEL)
            self.assertEqual(
                manifest["evaluation_seed_bank_provenance"]["artifact_payload"]["sha256"],
                EXPECTED_BANK_PAYLOAD_SHA256,
            )
            self.assertEqual(
                manifest["interpretation_limits"]["ab_06_07"],
                "OPEN_FOR_BROADER_MATERIAL_SYSTEM_CLAIMS",
            )
            self.assertFalse(manifest["synthetic_reference_case_stipulations"]["general_value_claim"])
            self.assertFalse(manifest["synthetic_reference_case_stipulations"]["causal_delta_t_acc_to_delta_v_claim"])
            self.assertEqual(manifest["decision_binding"]["sidecar_sha256"], binding["sidecar_sha256"])

    def test_decision_binding_sidecar_rejects_scope_or_seed_bank_drift(self):
        import json
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            runner = root / "runner.py"
            runner.write_text("exact runner source\\n", encoding="utf-8")
            payload = self._decision_binding_fixture(root, runner)
            sidecar = root / "decision-binding.json"
            identity = {
                "zip_sha256": EXPECTED_BANK_ZIP_SHA256,
                "manifest_sha256": EXPECTED_BANK_MANIFEST_SHA256,
                "payload_sha256": EXPECTED_BANK_PAYLOAD_SHA256,
                "row_count": 10000,
            }
            payload["canonical_decision"]["scope_label"] = "UNBOUNDED"
            sidecar.write_text(json.dumps(payload), encoding="utf-8")
            with self.assertRaises(ConfirmatoryRunnerError):
                validate_decision_binding_sidecar(sidecar, identity, runner_file_path=runner)
            payload = self._decision_binding_fixture(root, runner)
            sidecar.write_text(json.dumps(payload), encoding="utf-8")
            identity["payload_sha256"] = "0" * 64
            with self.assertRaises(ConfirmatoryRunnerError):
                validate_decision_binding_sidecar(sidecar, identity, runner_file_path=runner)

    def test_decision_binding_sidecar_rejects_runner_blob_drift(self):
        import json
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            runner = root / "runner.py"
            runner.write_text("changed runner source\\n", encoding="utf-8")
            payload = self._decision_binding_fixture(root, runner)
            payload["runner_implementation"]["git_blob_sha1"] = "0" * 40
            sidecar = root / "decision-binding.json"
            sidecar.write_text(json.dumps(payload), encoding="utf-8")
            identity = {
                "zip_sha256": EXPECTED_BANK_ZIP_SHA256,
                "manifest_sha256": EXPECTED_BANK_MANIFEST_SHA256,
                "payload_sha256": EXPECTED_BANK_PAYLOAD_SHA256,
                "row_count": 10000,
            }
            with self.assertRaises(ConfirmatoryRunnerError):
                validate_decision_binding_sidecar(sidecar, identity, runner_file_path=runner)

    def test_decision_binding_sidecar_rejects_dgp_or_pipeline_drift(self):
        import json
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            runner = root / "runner.py"
            runner.write_text("exact runner source\\n", encoding="utf-8")
            payload = self._decision_binding_fixture(root, runner)
            sidecar = root / "decision-binding.json"
            sidecar.write_text(json.dumps(payload), encoding="utf-8")
            identity = {
                "zip_sha256": EXPECTED_BANK_ZIP_SHA256,
                "manifest_sha256": EXPECTED_BANK_MANIFEST_SHA256,
                "payload_sha256": EXPECTED_BANK_PAYLOAD_SHA256,
                "row_count": 10000,
            }
            dgp = Path(__file__).with_name("theta_a_calibration_dgp.py")
            pipeline = Path(__file__).with_name("c10s_world_pipeline.py")
            changed_dgp = root / "changed-dgp.py"
            changed_dgp.write_text("not the frozen DGP\\n", encoding="utf-8")
            with self.assertRaises(ConfirmatoryRunnerError):
                validate_decision_binding_sidecar(
                    sidecar, identity, runner_file_path=runner,
                    dgp_file_path=changed_dgp, world_pipeline_file_path=pipeline,
                )
            changed_pipeline = root / "changed-pipeline.py"
            changed_pipeline.write_text("not the frozen pipeline\\n", encoding="utf-8")
            with self.assertRaises(ConfirmatoryRunnerError):
                validate_decision_binding_sidecar(
                    sidecar, identity, runner_file_path=runner,
                    dgp_file_path=dgp, world_pipeline_file_path=changed_pipeline,
                )

    def test_partition_checkpoint_resumes_only_identity_matched_committed_records(self):
        @dataclass(frozen=True)
        class CheckpointRecord:
            scenario_id: str
            scenario_version: str
            n_units: int
            outer_world_id: str
            assignment_replicate: int
            world_id: str
            run_id: str
            dgp_profile_sha256: str
            assignment_randomization_sha256: str

            def validate(self):
                if not self.scenario_id or not self.scenario_version or self.n_units <= 0:
                    raise ValueError("invalid checkpoint test record")

        class FakeFactory:
            def __init__(self):
                self._world_bundle_cache = {"one-world": object()}
                self._static_component_cache = {}

            def execute_calibration_scenario(self, assignment, scenario, options):
                return object()

        design = self._design()
        assignments = build_theta_a_seed_bank(design, "evaluation")
        identity = {"zip_sha256": "bank-zip-test", "row_count": len(assignments)}
        binding = {
            "decision_id": "DEC-C10-S-THETAA-REF-001",
            "scope": "BOUNDED_SYNTHETIC_REFERENCE_CASE",
            "runner_implementation": {"commit_sha": "d" * 40, "git_blob_sha1": "e" * 40},
            "sidecar_sha256": "4" * 64,
            "dgp_implementation": {"commit_sha": "f" * 40, "git_blob_sha1": "1" * 40},
            "world_pipeline_implementation": {"commit_sha": "2" * 40, "git_blob_sha1": "3" * 40},
        }
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            first_output = root / "first-attempt"
            resumed_output = root / "resumed-attempt"
            selected = [
                row for row in assignments
                if row.world_family_id == "THETA_A_INTERACTION_BASE_V1"
                and row.outer_world_id == "outer-000000"
            ]
            first_assignment = selected[0]

            def make_record(_result, assignment, _scenario, requested_confidence_level):
                return CheckpointRecord(
                    assignment.scenario_id, assignment.scenario_version,
                    assignment.n_units, assignment.outer_world_id,
                    assignment.assignment_replicate, assignment.world_id,
                    assignment.run_id, assignment.dgp_profile_sha256,
                    hashlib.sha256(
                        _canonical_json(assignment.randomization_salt).encode("utf-8")
                    ).hexdigest(),
                )

            with (
                mock.patch("theta_a_confirmatory_runner.verify_evaluation_seed_bank_archive",
                                    return_value=(design, assignments, {}, identity)),
                mock.patch("theta_a_confirmatory_runner.validate_decision_binding_sidecar",
                                    return_value=binding),
                mock.patch("theta_a_confirmatory_runner.ThetaACalibrationDGPFactory", FakeFactory),
                mock.patch("theta_a_confirmatory_runner.theta_a_pipeline_inference_options",
                                    return_value={"theta_a_confidence_level": 0.95}),
                mock.patch("theta_a_confirmatory_runner.capture_theta_a_replicate",
                                    side_effect=[make_record(None, first_assignment, None, 0.95), RuntimeError("simulated interruption")]),
                mock.patch("theta_a_confirmatory_runner.ThetaAReplicateRecord", CheckpointRecord),
            ):
                with self.assertRaisesRegex(RuntimeError, "simulated interruption"):
                    run_confirmatory_partition(
                        "unused-bank.zip", first_output,
                        world_family_id="THETA_A_INTERACTION_BASE_V1",
                        outer_world_id="outer-000000",
                        execution_authorized=True,
                        decision_binding_path="unused-sidecar.json",
                    )

            checkpoint_files = list(first_output.glob("checkpoint-manifest-*.json"))
            record_files = list(first_output.glob("replicate-records-*.jsonl"))
            self.assertEqual(len(checkpoint_files), 1)
            self.assertEqual(len(record_files), 1)
            checkpoint = json.loads(checkpoint_files[0].read_text(encoding="utf-8"))
            self.assertEqual(checkpoint["completed_record_count"], 1)
            # Simulate a historical checkpoint produced by an earlier runner commit.
            checkpoint["execution_source_commit"] = "a" * 40
            checkpoint_files[0].write_text(
                json.dumps(checkpoint, sort_keys=True, indent=2) + "\n",
                encoding="utf-8",
            )

            current_binding = {
                **binding,
                "runner_implementation": {"commit_sha": "c" * 40, "git_blob_sha1": "5" * 40},
                "sidecar_sha256": "6" * 64,
            }
            with (
                mock.patch.dict("os.environ", {"GITHUB_SHA": "b" * 40}),
                mock.patch("theta_a_confirmatory_runner.verify_evaluation_seed_bank_archive",
                                    return_value=(design, assignments, {}, identity)),
                mock.patch("theta_a_confirmatory_runner.validate_decision_binding_sidecar",
                                    return_value=current_binding),
                mock.patch("theta_a_confirmatory_runner.ThetaACalibrationDGPFactory", FakeFactory),
                mock.patch("theta_a_confirmatory_runner.theta_a_pipeline_inference_options",
                                    return_value={"theta_a_confidence_level": 0.95}),
                mock.patch("theta_a_confirmatory_runner.capture_theta_a_replicate", side_effect=make_record),
                mock.patch("theta_a_confirmatory_runner.ThetaAReplicateRecord", CheckpointRecord),
            ):
                result = run_confirmatory_partition(
                    "unused-bank.zip", resumed_output,
                    world_family_id="THETA_A_INTERACTION_BASE_V1",
                    outer_world_id="outer-000000",
                    execution_authorized=True,
                    decision_binding_path="unused-sidecar.json",
                    resume_dir=first_output,
                )

            manifest_path = next(resumed_output.glob("partition-manifest-*.json"))
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            self.assertEqual(result["records"], 6)
            self.assertEqual(manifest["captured_record_count"], 6)
            self.assertEqual(manifest["resumed_record_count"], 1)
            resumed_checkpoint = json.loads(
                next(resumed_output.glob("checkpoint-manifest-*.json")).read_text(encoding="utf-8")
            )
            self.assertEqual(
                resumed_checkpoint["schema"],
                "TGCV-C10S-THETA-A-PARTITION-CHECKPOINT-2",
            )
            segments = resumed_checkpoint["execution_segments"]
            self.assertEqual(segments[0]["source_commit"], "a" * 40)
            self.assertEqual(segments[0]["provenance_kind"], "HISTORICAL_CHECKPOINT_V1")
            self.assertEqual(segments[1]["source_commit"], "b" * 40)
            self.assertEqual(segments[1]["provenance_kind"], "RECOVERY_IMPLEMENTATION")

            # A subsequent runner commit must be able to consume the v2 checkpoint.
            third_output = root / "third-attempt"
            with (
                mock.patch.dict("os.environ", {"GITHUB_SHA": "c" * 40}),
                mock.patch("theta_a_confirmatory_runner.verify_evaluation_seed_bank_archive",
                           return_value=(design, assignments, {}, identity)),
                mock.patch("theta_a_confirmatory_runner.validate_decision_binding_sidecar",
                           return_value=current_binding),
                mock.patch("theta_a_confirmatory_runner.ThetaACalibrationDGPFactory", FakeFactory),
                mock.patch("theta_a_confirmatory_runner.theta_a_pipeline_inference_options",
                           return_value={"theta_a_confidence_level": 0.95}),
                mock.patch("theta_a_confirmatory_runner.capture_theta_a_replicate",
                           side_effect=AssertionError("complete v2 resume must not execute assignments")),
                mock.patch("theta_a_confirmatory_runner.ThetaAReplicateRecord", CheckpointRecord),
            ):
                third_result = run_confirmatory_partition(
                    "unused-bank.zip", third_output,
                    world_family_id="THETA_A_INTERACTION_BASE_V1",
                    outer_world_id="outer-000000",
                    execution_authorized=True,
                    decision_binding_path="unused-sidecar.json",
                    resume_dir=resumed_output,
                )
            self.assertEqual(third_result["records"], 6)
            self.assertEqual(third_result["resumed_record_count"], 6)
            third_checkpoint = json.loads(
                next(third_output.glob("checkpoint-manifest-*.json")).read_text(encoding="utf-8")
            )
            self.assertEqual(third_checkpoint["schema"], "TGCV-C10S-THETA-A-PARTITION-CHECKPOINT-2")
            self.assertEqual(len(third_checkpoint["execution_segments"]), 2)

    def test_scientific_execution_guard_precedes_file_access(self):
        with self.assertRaises(ConfirmatoryRunnerError):
            run_confirmatory_partition(
                "missing-seed-bank.zip", "unused-output",
                world_family_id="THETA_A_INTERACTION_BASE_V1",
                outer_world_id="outer-000000",
                execution_authorized=False,
            )

    def test_nonconfirmatory_aggregation_reconciles_all_10000_assignment_identities(self):
        """Exercise the real six-partition aggregator with a synthetic 10k identity bank."""
        import hashlib
        import json
        from dataclasses import asdict

        design = ThetaACalibrationDesign(
            scenario_specs=build_theta_a_candidate_scenario_roster(),
            n_grid=(4,),
            outer_worlds_m=2,
            assignment_replicates_r=1000,
            confidence_level=0.95,
            namespace="NONCONFIRMATORY-AGGREGATION-RECONCILIATION",
            outer_world_sampling=OuterWorldSamplingContract(
                mode="FIXED_FINITE_SET",
                contract_id="TEST-FIXED-WORLDS",
                contract_version="1",
                target_distribution_id="TEST-M2",
                target_distribution_version="1",
            ),
        )
        assignments = build_theta_a_seed_bank(design, "evaluation")
        self.assertEqual(len(assignments), 10000)
        bank_identity = {"synthetic_fixture": True, "row_count": 10000}
        bank_manifest = {"source": {}, "workflow": {}, "artifact_payload": {}}
        binding = {
            "decision_id": EXPECTED_DECISION_ID,
            "scope_label": EXPECTED_SCOPE_LABEL,
            "decision_record": {
                "path": EXPECTED_DECISION_PATH,
                "commit_sha": EXPECTED_DECISION_COMMIT,
                "blob_sha": EXPECTED_DECISION_BLOB,
            },
            "interpretation_limits": {
                "ab_06_07": "OPEN_FOR_BROADER_MATERIAL_SYSTEM_CLAIMS",
                "general_value_claim": False,
                "transportability_claim": False,
                "causal_delta_t_acc_to_delta_v_claim": False,
                "empirical_calibration_claim": False,
            },
        }
        source_commit = "NONCONFIRMATORY-AGGREGATION-TEST-COMMIT"
        hash_value = "a" * 64

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "partitions"
            root.mkdir()
            groups = {}
            for assignment in assignments:
                groups.setdefault(
                    (assignment.world_family_id, assignment.outer_world_id), []
                ).append(assignment)

            for (family, outer_id), expected_rows in groups.items():
                record_name = f"records-{family}-{outer_id}.jsonl"
                record_path = root / record_name
                rows = []
                for assignment in expected_rows:
                    rows.append(ThetaAReplicateRecord(
                        scenario_id=assignment.scenario_id,
                        scenario_version=assignment.scenario_version,
                        n_units=assignment.n_units,
                        outer_world_id=assignment.outer_world_id,
                        assignment_replicate=assignment.assignment_replicate,
                        world_id=f"synthetic-{outer_id}",
                        run_id=assignment.run_id,
                        estimand_id="THETA_A_QX_GA_RCOMMON_VCONT",
                        estimand_version="1",
                        outcome_id="V_CONT",
                        outcome_version="1",
                        expected_identification="IDENTIFIED",
                        analyzer_identification="IDENTIFIED",
                        truth=0.1,
                        point_estimate=0.1,
                        inference_lower_bound=0.0,
                        inference_upper_bound=0.2,
                        inference_covered=True,
                        inference_width=0.2,
                        requested_confidence_level=0.95,
                        world_configuration_sha256=hash_value,
                        policy_design_sha256=hash_value,
                        assignment_randomization_sha256=hash_value,
                        evidence_sha256=hash_value,
                        analyzer_output_sha256=hash_value,
                        dgp_profile_sha256=hash_value,
                        target_q_x_sha256=hash_value,
                        source_q_x_sha256=hash_value,
                        structural_support_contract_sha256=None,
                        expected_abstention_reason=None,
                        observed_abstention_reason=None,
                        target_unsupported_mass=0.0,
                        evaluator_truth_within_bounds=True,
                        evaluator_correct_adjudication=True,
                        evaluator_disposition="POINT_RECOVERED",
                    ))
                payload = "".join(
                    json.dumps(asdict(row), sort_keys=True, separators=(",", ":")) + "\n"
                    for row in rows
                )
                record_path.write_text(payload, encoding="utf-8")
                scenario_ids = [
                    spec.scenario_id for spec in design.scenario_specs
                    if spec.world_family_id == family
                ]
                manifest = {
                    "schema": "TGCV-C10S-THETA-A-CONFIRMATORY-PARTITION-2",
                    "world_family_id": family,
                    "outer_world_id": outer_id,
                    "evaluation_seed_bank": bank_identity,
                    "decision_binding": binding,
                    "base_world_bundle_materializations": 1,
                    "scenario_ids": scenario_ids,
                    "planned_R_per_scenario": design.assignment_replicates_r,
                    "record_file": record_name,
                    "record_file_sha256": hashlib.sha256(record_path.read_bytes()).hexdigest(),
                    "planned_record_count": len(expected_rows),
                    "captured_record_count": len(rows),
                    "elapsed_seconds": 1.0,
                    "execution_source_commit": source_commit,
                }
                (root / f"partition-manifest-{family}-{outer_id}.json").write_text(
                    json.dumps(manifest, sort_keys=True), encoding="utf-8"
                )

            output = Path(directory) / "result"
            with (
                mock.patch("theta_a_confirmatory_runner.verify_evaluation_seed_bank_archive",
                           return_value=(design, assignments, bank_manifest, bank_identity)),
                mock.patch("theta_a_confirmatory_runner.validate_decision_binding_sidecar",
                           return_value=binding),
                mock.patch("theta_a_confirmatory_runner.summarize_theta_a_calibration",
                           return_value=[]),
                mock.patch("theta_a_confirmatory_runner.compute_confirmatory_decisions",
                           return_value={"decisions": []}),
                mock.patch.dict(os.environ, {"GITHUB_SHA": source_commit}),
            ):
                result = aggregate_confirmatory_partitions(
                    "synthetic-bank.zip", root, output, "synthetic-sidecar.json"
                )

            self.assertEqual(result["status"], "PASS")
            self.assertEqual(result["replicate_records"], 10000)
            self.assertEqual(result["base_world_bundle_materializations"], 6)
            manifest = json.loads((output / "result_manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["execution_counts"]["planned_assignments"], 10000)
            self.assertEqual(manifest["execution_counts"]["captured_replicate_records"], 10000)
            self.assertEqual(manifest["execution_source_commit"], source_commit)
            combined = [
                json.loads(line)
                for line in (output / "replicate_records.jsonl").read_text(encoding="utf-8").splitlines()
            ]
            identity_keys = {
                (row["scenario_id"], row["scenario_version"], row["n_units"],
                 row["outer_world_id"], row["assignment_replicate"])
                for row in combined
            }
            self.assertEqual(len(combined), 10000)
            self.assertEqual(len(identity_keys), 10000)

    def test_wrong_archive_hash_is_rejected_before_parsing(self):
        with tempfile.TemporaryDirectory() as directory:
            archive = Path(directory) / "wrong.zip"
            archive.write_bytes(b"not the frozen bank")
            with self.assertRaises(ConfirmatoryRunnerError):
                verify_evaluation_seed_bank_archive(archive)


if __name__ == "__main__":
    unittest.main()
