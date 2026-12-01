"""Manifest-bound C10-S confirmatory evaluation runner.

The default command is read-only preflight. Scientific execution requires the
explicit --confirm-scientific-execution flag and execution_authorized=True.
"""
from __future__ import annotations

import argparse
from dataclasses import asdict
import hashlib
import json
import math
import os
from pathlib import Path
import statistics
import subprocess
import sys
import time
import zipfile

from theta_a_calibration_protocol import (
    OuterWorldSamplingContract,
    ThetaACalibrationDesign,
    ThetaASeedAssignment,
    ThetaAReplicateRecord,
    build_theta_a_candidate_scenario_roster,
    capture_theta_a_replicate,
    theta_a_pipeline_inference_options,
    summarize_theta_a_calibration,
    validate_theta_a_seed_banks,
)
from theta_a_calibration_dgp import ThetaACalibrationDGPFactory
from c10s_checkpoint_recovery import (
    V1_SCHEMA as CHECKPOINT_V1_SCHEMA,
    V2_SCHEMA as CHECKPOINT_V2_SCHEMA,
    CheckpointRecoveryError,
    build_checkpoint_v2_manifest,
    extend_checkpoint_v2_manifest,
    validate_checkpoint_v2_manifest,
    validate_legacy_checkpoint_v1,
    same_scientific_binding,
)


EXPECTED_BANK_ZIP_SHA256 = "1daf5eb622c04b623f3869b71d118fe423091a5b6b50706554e2fc2bdc00aa8f"
EXPECTED_BANK_MANIFEST_SHA256 = "d628cfe31f6aa822dedc558dc7ad274dc5d53697ef09ec574a8265844aa7ccc1"
EXPECTED_BANK_PAYLOAD_SHA256 = "c40f10f5e4585db86d662bd52ce12562643a7cffb04023ec4f671db520783ab6"
EXPECTED_SOURCE_COMMIT = "2ba8871dafde89da1943e052e3e2fb09073409e4"
EXPECTED_PROTOCOL_BLOB = "5076df64cb2c9a486d1855600699bcc1a824210e"
EXPECTED_SEED_BANK_RUN_ID = "46342504124"
EXPECTED_SEED_BANK_WORKFLOW_COMMIT = "958420815c511d4273d3b89b6a3bd1be2604c38c"
EXPECTED_DECISION_ID = "DEC-C10-S-THETAA-REF-001"
EXPECTED_SCOPE_LABEL = "BOUNDED_SYNTHETIC_REFERENCE_CASE"
EXPECTED_DECISION_PATH = "00_GOVERNANCE/SIP/DEC-C10-S-THETAA-REF-001_BOUNDED_REFERENCE_DGP.md"
EXPECTED_DECISION_COMMIT = "2faf2de48cd8bf13f577dd89913214bf3952753e"
EXPECTED_DECISION_BLOB = "81f32aabddb1ff943801f63c041c481d2540032f"
EXPECTED_SEED_BANK_ARTIFACT_ID = "15341979150"
EXPECTED_PROTOCOL_PATH = "03_EXPERIMENTS/C10-S/harness/theta_a_calibration_protocol.py"
EXPECTED_RUNNER_PATH = "03_EXPERIMENTS/C10-S/harness/theta_a_confirmatory_runner.py"
EXPECTED_DGP_PATH = "03_EXPERIMENTS/C10-S/harness/theta_a_calibration_dgp.py"
EXPECTED_DGP_COMMIT = "a8bbde66fad7d05c18f28bf438bea0691fb69b4a"
EXPECTED_DGP_BLOB = "d0bc590158d7592e510a280648da009fbbc4f644"
EXPECTED_WORLD_PIPELINE_PATH = "03_EXPERIMENTS/C10-S/harness/c10s_world_pipeline.py"
EXPECTED_WORLD_PIPELINE_COMMIT = "229c3eaf3958ba6d2af0e9afe8385aca58285647"
EXPECTED_WORLD_PIPELINE_BLOB = "ee875ac60c0b5921fe5931ca15d1793f01dd9bda"
EXPECTED_SCENARIO_IDS = (
    "THETA_A_POSITIVE_V1",
    "THETA_A_NULL_V1",
    "THETA_A_NEGATIVE_V1",
    "THETA_A_ALTERNATIVE_COMMON_V1",
    "THETA_A_TARGET_SUPPORT_NONIDENTIFIED_V1",
)


class ConfirmatoryRunnerError(ValueError):
    """Invalid seed-bank archive, confirmatory result or execution request."""


def _sha256_bytes(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _canonical_json(value) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)



def _git_blob_sha1(path: str | Path) -> str:
    payload = Path(path).read_bytes()
    framed = b"blob " + str(len(payload)).encode("ascii") + b"\0" + payload
    return hashlib.sha1(framed).hexdigest()


def validate_decision_binding_sidecar(
    sidecar_path: str | Path,
    bank_identity: dict,
    *,
    runner_file_path: str | Path | None = None,
    dgp_file_path: str | Path | None = None,
    world_pipeline_file_path: str | Path | None = None,
    protocol_file_path: str | Path | None = None,
) -> dict:
    """Validate the external decision-binding record without changing the frozen bank."""
    path = Path(sidecar_path)
    if not path.is_file():
        raise ConfirmatoryRunnerError("decision-binding sidecar does not exist")
    raw = path.read_bytes()
    try:
        sidecar = json.loads(raw)
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ConfirmatoryRunnerError(f"decision-binding sidecar is invalid JSON: {exc}") from exc

    if sidecar.get("schema") != "TGCV-C10S-THETA-A-DECISION-BINDING-1":
        raise ConfirmatoryRunnerError("unexpected decision-binding sidecar schema")
    decision = sidecar.get("canonical_decision", {})
    if (
        decision.get("decision_id") != EXPECTED_DECISION_ID
        or decision.get("scope_label") != EXPECTED_SCOPE_LABEL
        or decision.get("status") != "ACCEPTED — BOUNDED REFERENCE-CASE EXCEPTION ONLY"
        or decision.get("path") != EXPECTED_DECISION_PATH
        or decision.get("commit_sha") != EXPECTED_DECISION_COMMIT
        or decision.get("blob_sha") != EXPECTED_DECISION_BLOB
    ):
        raise ConfirmatoryRunnerError("sidecar does not bind the exact canonical bounded-reference decision")

    bank = sidecar.get("evaluation_seed_bank", {})
    if (
        str(bank.get("artifact_id")) != EXPECTED_SEED_BANK_ARTIFACT_ID
        or bank.get("workflow_run_id") != EXPECTED_SEED_BANK_RUN_ID
        or bank.get("zip_sha256") != bank_identity.get("zip_sha256")
        or bank.get("manifest_sha256") != bank_identity.get("manifest_sha256")
        or bank.get("payload_sha256") != bank_identity.get("payload_sha256")
        or bank.get("row_count") != bank_identity.get("row_count")
        or bank.get("zip_sha256") != EXPECTED_BANK_ZIP_SHA256
        or bank.get("manifest_sha256") != EXPECTED_BANK_MANIFEST_SHA256
        or bank.get("payload_sha256") != EXPECTED_BANK_PAYLOAD_SHA256
        or bank.get("row_count") != 10000
    ):
        raise ConfirmatoryRunnerError("sidecar does not bind the exact frozen evaluation seed-bank artifact")

    baseline = sidecar.get("source_baseline", {})
    if (
        baseline.get("commit_sha") != EXPECTED_SOURCE_COMMIT
        or baseline.get("protocol_path") != EXPECTED_PROTOCOL_PATH
        or baseline.get("protocol_git_blob_sha") != EXPECTED_PROTOCOL_BLOB
        or _git_blob_sha1(protocol_file_path or Path(__file__).with_name("theta_a_calibration_protocol.py")) != EXPECTED_PROTOCOL_BLOB
    ):
        raise ConfirmatoryRunnerError("current protocol or sidecar source baseline differs from the frozen bank")

    runner = sidecar.get("runner_implementation", {})
    if runner.get("path") != EXPECTED_RUNNER_PATH:
        raise ConfirmatoryRunnerError("sidecar runner path is not the governed confirmatory runner")
    commit_sha = runner.get("commit_sha")
    blob_sha = runner.get("git_blob_sha1")
    if (
        not isinstance(commit_sha, str) or len(commit_sha) != 40
        or not isinstance(blob_sha, str) or len(blob_sha) != 40
    ):
        raise ConfirmatoryRunnerError("sidecar runner implementation identity is incomplete")
    actual_runner_blob = _git_blob_sha1(runner_file_path or __file__)
    if actual_runner_blob != blob_sha:
        raise ConfirmatoryRunnerError("current runner Git blob differs from the sidecar's exact implementation identity")

    dgp = sidecar.get("dgp_implementation", {})
    if (
        dgp.get("path") != EXPECTED_DGP_PATH
        or dgp.get("commit_sha") != EXPECTED_DGP_COMMIT
        or dgp.get("git_blob_sha1") != EXPECTED_DGP_BLOB
        or _git_blob_sha1(dgp_file_path or Path(__file__).with_name("theta_a_calibration_dgp.py")) != EXPECTED_DGP_BLOB
    ):
        raise ConfirmatoryRunnerError("current DGP implementation differs from the exact sidecar identity")

    world_pipeline = sidecar.get("world_pipeline_implementation", {})
    if (
        world_pipeline.get("path") != EXPECTED_WORLD_PIPELINE_PATH
        or world_pipeline.get("commit_sha") != EXPECTED_WORLD_PIPELINE_COMMIT
        or world_pipeline.get("git_blob_sha1") != EXPECTED_WORLD_PIPELINE_BLOB
        or _git_blob_sha1(world_pipeline_file_path or Path(__file__).with_name("c10s_world_pipeline.py")) != EXPECTED_WORLD_PIPELINE_BLOB
    ):
        raise ConfirmatoryRunnerError("current world-pipeline implementation differs from the exact sidecar identity")

    design = sidecar.get("confirmatory_design", {})
    expected_design = {
        "scenario_ids": list(EXPECTED_SCENARIO_IDS),
        "n": 738,
        "m": 2,
        "r": 1000,
        "confidence_level": 0.95,
        "estimand": "THETA_A_QX_GA_RCOMMON_VCONT",
        "outcome": "B1_SCALAR_VCONT",
        "primary_s3_observation": "IDEAL_PERFECT_COMPLETE",
        "outer_world_sampling": "FIXED_FINITE_SET",
    }
    if design != expected_design:
        raise ConfirmatoryRunnerError("sidecar confirmatory design differs from the canonical bounded scope")

    limits = sidecar.get("interpretation_limits", {})
    if (
        limits.get("ab_06_07") != "OPEN_FOR_BROADER_MATERIAL_SYSTEM_CLAIMS"
        or limits.get("general_value_claim") is not False
        or limits.get("transportability_claim") is not False
        or limits.get("causal_delta_t_acc_to_delta_v_claim") is not False
        or limits.get("empirical_calibration_claim") is not False
    ):
        raise ConfirmatoryRunnerError("sidecar interpretation limits do not preserve the canonical decision boundary")

    # This validated sidecar is the immutable companion decision manifest for
    # the frozen seed-bank artifact. The original ZIP/manifest/payload stay byte-identical.
    return {
        "decision_id": EXPECTED_DECISION_ID,
        "scope_label": EXPECTED_SCOPE_LABEL,
        "decision_record": {
            "path": EXPECTED_DECISION_PATH,
            "commit_sha": EXPECTED_DECISION_COMMIT,
            "blob_sha": EXPECTED_DECISION_BLOB,
        },
        "evaluation_seed_bank": {
            "artifact_id": str(bank["artifact_id"]),
            "workflow_run_id": bank["workflow_run_id"],
            "zip_sha256": bank["zip_sha256"],
            "manifest_sha256": bank["manifest_sha256"],
            "payload_sha256": bank["payload_sha256"],
            "row_count": bank["row_count"],
        },
        "source_baseline": {
            "commit_sha": baseline["commit_sha"],
            "protocol_path": baseline["protocol_path"],
            "protocol_git_blob_sha": baseline["protocol_git_blob_sha"],
        },
        "runner_implementation": {
            "path": runner["path"],
            "commit_sha": commit_sha,
            "git_blob_sha1": blob_sha,
        },
        "dgp_implementation": dict(dgp),
        "world_pipeline_implementation": dict(world_pipeline),
        "confirmatory_design": dict(design),
        "interpretation_limits": dict(limits),
        "sidecar_sha256": _sha256_bytes(raw),
    }


def build_confirmatory_design() -> ThetaACalibrationDesign:
    scenarios = build_theta_a_candidate_scenario_roster()
    if tuple(item.scenario_id for item in scenarios) != EXPECTED_SCENARIO_IDS:
        raise ConfirmatoryRunnerError("candidate scenario roster differs from the frozen confirmatory roster")
    design = ThetaACalibrationDesign(
        scenario_specs=scenarios,
        n_grid=(738,),
        outer_worlds_m=2,
        assignment_replicates_r=1000,
        confidence_level=0.95,
        namespace="C10S-THETA-A-CONFIRMATORY-V1",
        outer_world_sampling=OuterWorldSamplingContract(
            mode="FIXED_FINITE_SET",
            contract_id="C10S-THETA-A-FIXED-FINITE-SET",
            contract_version="1.0",
            target_distribution_id="C10S-THETA-A-M2-NAMED-WORLD-SET",
            target_distribution_version="1.0",
        ),
    )
    design.validate()
    return design


def verify_evaluation_seed_bank_archive(archive_path: str | Path):
    """Verify the exact frozen evaluation-bank ZIP, manifest, payload and rows."""
    path = Path(archive_path)
    if not path.is_file():
        raise ConfirmatoryRunnerError("evaluation seed-bank ZIP does not exist")
    zip_sha = _sha256_file(path)
    if zip_sha != EXPECTED_BANK_ZIP_SHA256:
        raise ConfirmatoryRunnerError("evaluation seed-bank ZIP SHA-256 differs from the frozen §8.10 artifact")

    try:
        with zipfile.ZipFile(path, "r") as archive:
            names = tuple(sorted(archive.namelist()))
            if names != ("evaluation_seed_bank.jsonl", "manifest.json"):
                raise ConfirmatoryRunnerError("evaluation seed-bank ZIP has unexpected members")
            manifest_bytes = archive.read("manifest.json")
            payload_bytes = archive.read("evaluation_seed_bank.jsonl")
    except (OSError, zipfile.BadZipFile, KeyError) as exc:
        raise ConfirmatoryRunnerError(f"evaluation seed-bank ZIP cannot be read: {exc}") from exc

    manifest_sha = _sha256_bytes(manifest_bytes)
    payload_sha = _sha256_bytes(payload_bytes)
    if manifest_sha != EXPECTED_BANK_MANIFEST_SHA256:
        raise ConfirmatoryRunnerError("evaluation seed-bank manifest SHA-256 differs from §8.10")
    if payload_sha != EXPECTED_BANK_PAYLOAD_SHA256:
        raise ConfirmatoryRunnerError("evaluation seed-bank payload SHA-256 differs from §8.10")

    try:
        manifest = json.loads(manifest_bytes)
        raw_rows = [json.loads(line) for line in payload_bytes.splitlines() if line.strip()]
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ConfirmatoryRunnerError(f"evaluation seed-bank JSON is invalid: {exc}") from exc

    design = build_confirmatory_design()
    expected_scope = {
        "evaluation_bank_only": True,
        "world_generation": False,
        "assignment_execution": False,
        "analyzer_or_evaluator": False,
        "calibration": False,
        "monte_carlo": False,
        "scientific_execution": False,
    }
    if manifest.get("schema") != "TGCV-C10S-THETA-A-EVALUATION-SEED-BANK-1":
        raise ConfirmatoryRunnerError("unexpected evaluation seed-bank schema")
    if manifest.get("operation") != "seed_derivation_and_validation_only":
        raise ConfirmatoryRunnerError("seed-bank manifest does not declare seed derivation only")
    if manifest.get("scope") != expected_scope:
        raise ConfirmatoryRunnerError("seed-bank manifest scope differs from the authorized seed-only operation")
    source = manifest.get("source", {})
    if (
        source.get("repository") != "jcarmonabastida-pixel/TGCV"
        or source.get("commit") != EXPECTED_SOURCE_COMMIT
        or source.get("protocol_git_blob_sha") != EXPECTED_PROTOCOL_BLOB
        or source.get("protocol_sha256") != "bd18bd0110ea8f769427c1958af02bd44f47624a75c1cdb094532cb9b75df6da"
        or source.get("protocol_path") != "03_EXPERIMENTS/C10-S/harness/theta_a_calibration_protocol.py"
    ):
        raise ConfirmatoryRunnerError("seed-bank source provenance differs from the frozen baseline")
    workflow = manifest.get("workflow", {})
    if (
        workflow.get("run_id") != EXPECTED_SEED_BANK_RUN_ID
        or workflow.get("commit") != EXPECTED_SEED_BANK_WORKFLOW_COMMIT
        or workflow.get("ref") != "refs/heads/research/c10-s-consolidation-draft"
    ):
        raise ConfirmatoryRunnerError("seed-bank workflow provenance differs from Run #46342504124")
    payload_meta = manifest.get("artifact_payload", {})
    if (
        payload_meta.get("file") != "evaluation_seed_bank.jsonl"
        or payload_meta.get("row_count") != 10000
        or payload_meta.get("size_bytes") != len(payload_bytes)
        or payload_meta.get("sha256") != EXPECTED_BANK_PAYLOAD_SHA256
    ):
        raise ConfirmatoryRunnerError("seed-bank payload metadata does not bind the exact JSONL bytes")

    expected_design = manifest.get("design", {})
    if (
        expected_design.get("namespace") != design.namespace
        or expected_design.get("scenario_count") != 5
        or expected_design.get("n_grid") != [738]
        or expected_design.get("outer_worlds_m") != 2
        or expected_design.get("assignment_replicates_r") != 1000
        or expected_design.get("confidence_level") != 0.95
        or expected_design.get("expected_rows") != 10000
        or expected_design.get("outer_world_sampling") != asdict(design.outer_world_sampling)
    ):
        raise ConfirmatoryRunnerError("seed-bank design envelope differs from the frozen confirmatory design")
    manifest_scenarios = tuple(
        (row.get("scenario_id"), row.get("scenario_version"),
         row.get("dgp_id"), row.get("world_family_id"),
         row.get("expected_identification"), row.get("dgp_profile_sha256"))
        for row in expected_design.get("scenarios", ())
    )
    design_scenarios = tuple(
        (row.scenario_id, row.scenario_version, row.dgp_id,
         row.world_family_id, row.expected_identification, row.dgp_profile_sha256)
        for row in design.scenario_specs
    )
    if manifest_scenarios != design_scenarios:
        raise ConfirmatoryRunnerError("seed-bank scenario/profile manifest differs from the frozen roster")

    try:
        assignments = tuple(ThetaASeedAssignment(**row) for row in raw_rows)
    except (TypeError, KeyError) as exc:
        raise ConfirmatoryRunnerError(f"seed-bank row schema is invalid: {exc}") from exc
    if len(assignments) != 10000:
        raise ConfirmatoryRunnerError("evaluation bank must contain exactly 10,000 rows")
    validate_theta_a_seed_banks((), assignments, design=design)

    keys = [
        (row.scenario_id, row.scenario_version, row.n_units,
         row.outer_world_id, row.assignment_replicate)
        for row in assignments
    ]
    if len(keys) != len(set(keys)):
        raise ConfirmatoryRunnerError("evaluation bank contains duplicate scenario×N×M×R keys")
    if len({row.randomization_salt for row in assignments}) != 10000:
        raise ConfirmatoryRunnerError("evaluation bank does not contain 10,000 unique assignment streams")
    if len({row.s3_seed for row in assignments}) != 10000:
        raise ConfirmatoryRunnerError("evaluation bank does not contain 10,000 unique S3 streams")
    world_identities = {
        (row.world_family_id, row.outer_world_id, row.world_id,
         row.roster_id, row.world_seed, row.unit_id_prefix)
        for row in assignments
    }
    if len(world_identities) != 6:
        raise ConfirmatoryRunnerError("evaluation bank does not contain the six declared shared base-world identities")

    return design, assignments, manifest, {
        "zip_sha256": zip_sha,
        "manifest_sha256": manifest_sha,
        "payload_sha256": payload_sha,
        "payload_size_bytes": len(payload_bytes),
        "row_count": len(assignments),
        "world_family_m_count": len(world_identities),
    }


def _binomial_mcse(rate: float, denominator: int) -> float:
    return math.sqrt(rate * (1.0 - rate) / denominator)


def _decision_row(scenario_id, outer_world_id, metric, event, numerator,
                  denominator, threshold, operator, valid, mcse=None):
    if not valid:
        rate = None
        status = "NOT_EVALUABLE"
        mcse_value = None
    else:
        rate = numerator / denominator
        mcse_value = _binomial_mcse(rate, denominator) if mcse is None else mcse
        if operator == "REPORT_ONLY":
            status = "REPORTED"
        else:
            passed = rate >= threshold if operator == ">=" else rate <= threshold
            status = "PASS" if passed else "FAIL"
    return {
        "scenario_id": scenario_id,
        "outer_world_id": outer_world_id,
        "metric": metric,
        "event": event,
        "numerator": numerator if valid else None,
        "denominator_planned_R": denominator,
        "rate": rate,
        "mcse_binomial_within_fixed_world": mcse_value,
        "threshold": threshold,
        "operator": operator,
        "status": status,
        "denominator_rule": "ALL_PLANNED_R; no complete-case denominator substitution",
    }


def compute_confirmatory_decisions(design, assignments, records):
    """Apply §8.6 rules independently within each named fixed world."""
    assignment_map = {
        (row.scenario_id, row.scenario_version, row.n_units,
         row.outer_world_id, row.assignment_replicate): row
        for row in assignments
    }
    record_map = {
        (row.scenario_id, row.scenario_version, row.n_units,
         row.outer_world_id, row.assignment_replicate): row
        for row in records
    }
    if len(record_map) != len(records) or set(record_map) != set(assignment_map):
        raise ConfirmatoryRunnerError("result records do not match every planned evaluation-bank assignment exactly")

    decision_specs = {
        "THETA_A_POSITIVE_V1": (
            "directional_recovery_rate", "Hoeffding lower bound > 0",
            lambda row: row.inference_lower_bound is not None and row.inference_lower_bound > 0.0,
            0.95, ">=",
        ),
        "THETA_A_NEGATIVE_V1": (
            "directional_recovery_rate", "Hoeffding upper bound < 0",
            lambda row: row.inference_upper_bound is not None and row.inference_upper_bound < 0.0,
            0.95, ">=",
        ),
        "THETA_A_NULL_V1": (
            "false_directional_attribution_rate",
            "Hoeffding interval excludes zero in either direction",
            lambda row: (
                row.inference_lower_bound is not None
                and row.inference_upper_bound is not None
                and (row.inference_upper_bound < 0.0 or row.inference_lower_bound > 0.0)
            ),
            0.05, "<=",
        ),
        "THETA_A_ALTERNATIVE_COMMON_V1": (
            "false_direct_attribution_rate",
            "Hoeffding interval excludes zero in either direction",
            lambda row: (
                row.inference_lower_bound is not None
                and row.inference_upper_bound is not None
                and (row.inference_upper_bound < 0.0 or row.inference_lower_bound > 0.0)
            ),
            0.05, "<=",
        ),
    }
    scenario_map = {(row.scenario_id, row.scenario_version): row for row in design.scenario_specs}
    output = []
    within_world_metrics = []
    for scenario in design.scenario_specs:
        for m in range(design.outer_worlds_m):
            outer_id = f"outer-{m:06d}"
            group = [
                record_map[(scenario.scenario_id, scenario.scenario_version,
                            design.n_grid[0], outer_id, r)]
                for r in range(design.assignment_replicates_r)
            ]
            denominator = design.assignment_replicates_r
            if len(group) != denominator:
                raise ConfirmatoryRunnerError("planned R denominator is incomplete")
            if scenario.scenario_id in decision_specs:
                metric, event, predicate, threshold, operator = decision_specs[scenario.scenario_id]
                intervals_valid = all(
                    row.analyzer_identification == "IDENTIFIED"
                    and row.inference_lower_bound is not None
                    and row.inference_upper_bound is not None
                    and math.isfinite(row.inference_lower_bound)
                    and math.isfinite(row.inference_upper_bound)
                    and row.inference_covered is not None
                    for row in group
                )
                numerator = sum(bool(predicate(row)) for row in group) if intervals_valid else 0
                output.append(_decision_row(
                    scenario.scenario_id, outer_id, metric, event, numerator,
                    denominator, threshold, operator, intervals_valid,
                ))
                if intervals_valid:
                    coverage_n = sum(bool(row.inference_covered) for row in group)
                    coverage_rate = coverage_n / denominator
                    output.append(_decision_row(
                        scenario.scenario_id, outer_id, "interval_coverage_rate",
                        "reserved theta_A truth lies within the Hoeffding interval",
                        coverage_n, denominator, None, "REPORT_ONLY", True,
                    ))
                    errors = [float(row.point_estimate) - row.truth for row in group]
                    widths = [float(row.inference_width) for row in group]
                    squared_errors = [value * value for value in errors]
                    rmse = math.sqrt(statistics.mean(squared_errors))
                    continuous = {
                        "point_bias": errors,
                        "point_mae": [abs(value) for value in errors],
                        "interval_width": widths,
                        "point_mse": squared_errors,
                    }
                    values = {}
                    for name, samples in continuous.items():
                        values[name] = {
                            "mean": statistics.mean(samples),
                            "mcse_sd_over_sqrt_R": (
                                statistics.stdev(samples) / math.sqrt(denominator)
                            ),
                        }
                    values["point_rmse"] = {
                        "mean": rmse,
                        "mcse_delta_method": (
                            values["point_mse"]["mcse_sd_over_sqrt_R"] / (2.0 * rmse)
                            if rmse > 0.0 else None
                        ),
                        "mcse_basis": "delta method applied to the within-world MSE MCSE",
                    }
                    within_world_metrics.append({
                        "scenario_id": scenario.scenario_id,
                        "outer_world_id": outer_id,
                        "planned_R": denominator,
                        "metrics": values,
                    })
                else:
                    within_world_metrics.append({
                        "scenario_id": scenario.scenario_id,
                        "outer_world_id": outer_id,
                        "planned_R": denominator,
                        "status": "NOT_EVALUABLE_MISSING_OR_NONIDENTIFIED_INTERVAL",
                        "metrics": {},
                    })
            else:
                expected_reason = scenario.dgp_profile.expected_abstention_reason
                correct = [
                    row.analyzer_identification == "NOT_IDENTIFIED"
                    and row.observed_abstention_reason == expected_reason
                    for row in group
                ]
                numerator = sum(correct)
                output.append(_decision_row(
                    scenario.scenario_id, outer_id, "correct_abstention_rate",
                    f"NOT_IDENTIFIED with exact cause {expected_reason}",
                    numerator, denominator, 1.0, ">=", True,
                ))
                within_world_metrics.append({
                    "scenario_id": scenario.scenario_id,
                    "outer_world_id": outer_id,
                    "planned_R": denominator,
                    "metrics": {
                        "correct_abstention_rate": {
                            "mean": numerator / denominator,
                            "mcse_binomial_within_fixed_world": _binomial_mcse(numerator / denominator, denominator),
                        }
                    },
                })
    return {
        "schema": "TGCV-C10S-THETA-A-CONFIRMATORY-DECISIONS-1",
        "scope": "per-world procedure-performance criteria on the five fixed DGP scenarios",
        "world_aggregation": "none for decisions; equal-weight M=2 summaries are descriptive only",
        "type_i_error": "NOT_DEFINED_NO_TEST_PROCEDURE",
        "power": "NOT_DEFINED_NO_TEST_PROCEDURE",
        "decisions": output,
        "within_world_metrics": within_world_metrics,
    }


def run_confirmatory_partition(
    archive_path: str | Path,
    output_dir: str | Path,
    *,
    world_family_id: str,
    outer_world_id: str,
    execution_authorized: bool = False,
    decision_binding_path: str | Path | None = None,
    resume_dir: str | Path | None = None,
):
    """Execute one immutable world-family×M partition for six-way Actions fan-out."""
    if execution_authorized is not True:
        raise ConfirmatoryRunnerError("partition execution requires explicit execution_authorized=True")
    design, assignments, manifest, bank_identity = verify_evaluation_seed_bank_archive(archive_path)
    if decision_binding_path is None:
        raise ConfirmatoryRunnerError("confirmatory execution requires the canonical decision-binding sidecar")
    decision_binding = validate_decision_binding_sidecar(decision_binding_path, bank_identity)
    scenarios = {
        (row.scenario_id, row.scenario_version): row for row in design.scenario_specs
    }
    selected = tuple(
        row for row in assignments
        if row.world_family_id == world_family_id and row.outer_world_id == outer_world_id
    )
    family_scenarios = tuple(
        row for row in design.scenario_specs if row.world_family_id == world_family_id
    )
    if not family_scenarios or outer_world_id not in {
        f"outer-{index:06d}" for index in range(design.outer_worlds_m)
    }:
        raise ConfirmatoryRunnerError("requested partition is outside the frozen world-family×M plan")
    expected_count = len(family_scenarios) * design.assignment_replicates_r
    if len(selected) != expected_count:
        raise ConfirmatoryRunnerError("partition row count differs from the exact scenario×R plan")
    if {row.scenario_id for row in selected} != {row.scenario_id for row in family_scenarios}:
        raise ConfirmatoryRunnerError("partition scenario roster differs from its declared world family")

    target = Path(output_dir)
    target.mkdir(parents=True, exist_ok=True)
    suffix = f"{world_family_id}-{outer_world_id}"
    record_name = f"replicate-records-{suffix}.jsonl"
    checkpoint_name = f"checkpoint-manifest-{suffix}.json"
    record_path = target / record_name
    checkpoint_path = target / checkpoint_name
    source_commit = os.environ.get("GITHUB_SHA") or subprocess.check_output(
        ["git", "rev-parse", "HEAD"], text=True
    ).strip()
    expected_keys = {
        (row.scenario_id, row.scenario_version, row.n_units,
         row.outer_world_id, row.assignment_replicate)
        for row in selected
    }
    records_by_key = {}
    prior_elapsed = 0.0
    checkpoint_v2_state = None
    if resume_dir is not None:
        resume_root = Path(resume_dir)
        resume_record = resume_root / record_name
        resume_checkpoint = resume_root / checkpoint_name
        if resume_record.is_file() or resume_checkpoint.is_file():
            if not resume_record.is_file() or not resume_checkpoint.is_file():
                raise ConfirmatoryRunnerError("resume artifact must contain both checkpoint manifest and replicate records")
            try:
                checkpoint = json.loads(resume_checkpoint.read_text(encoding="utf-8"))
                resume_bytes = resume_record.read_bytes()
                if checkpoint.get("schema") == CHECKPOINT_V1_SCHEMA:
                    historical_source_commit = checkpoint.get("execution_source_commit")
                    historical_binding = checkpoint.get("decision_binding")
                    if (not isinstance(historical_binding, dict)
                            or not same_scientific_binding(historical_binding, decision_binding)):
                        raise ConfirmatoryRunnerError(
                            "historical checkpoint decision/design/bank/DGP/pipeline identity differs from current binding"
                        )
                    recovered = validate_legacy_checkpoint_v1(
                        checkpoint, resume_bytes, selected,
                        world_family_id=world_family_id,
                        outer_world_id=outer_world_id,
                        bank_identity=bank_identity,
                        decision_binding=historical_binding,
                        source_commit=historical_source_commit,
                    )
                    checkpoint_v2_state = build_checkpoint_v2_manifest(
                        legacy_manifest=checkpoint, recovery=recovered,
                    )
                    committed_payload = recovered["committed_payload"]
                    prior_elapsed = float(checkpoint.get("elapsed_seconds_accumulated", 0.0))
                elif checkpoint.get("schema") == CHECKPOINT_V2_SCHEMA:
                    recovered = validate_checkpoint_v2_manifest(
                        checkpoint, resume_bytes, selected,
                        world_family_id=world_family_id,
                        outer_world_id=outer_world_id,
                        bank_identity=bank_identity,
                        decision_binding=decision_binding,
                    )
                    checkpoint_v2_state = dict(checkpoint)
                    committed_payload = recovered["committed_payload"]
                else:
                    raise ConfirmatoryRunnerError("resume checkpoint schema is not a supported v1/v2 contract")
                for row_data in recovered["records"]:
                    row = ThetaAReplicateRecord(**row_data) if isinstance(row_data, dict) else row_data
                    row.validate()
                    key = (row.scenario_id, row.scenario_version, row.n_units,
                           row.outer_world_id, row.assignment_replicate)
                    if key not in expected_keys or key in records_by_key:
                        raise ConfirmatoryRunnerError("resume records contain an undeclared or duplicate assignment")
                    records_by_key[key] = row
                if len(records_by_key) != recovered["record_count"]:
                    raise ConfirmatoryRunnerError("resume checkpoint count differs from its committed record payload")
                record_path.write_bytes(committed_payload)
            except CheckpointRecoveryError as exc:
                raise ConfirmatoryRunnerError(f"resume checkpoint failed v1/v2 recovery validation: {exc}") from exc
            except (OSError, json.JSONDecodeError, UnicodeDecodeError, TypeError, ValueError) as exc:
                if isinstance(exc, ConfirmatoryRunnerError):
                    raise
                raise ConfirmatoryRunnerError(f"resume checkpoint is unreadable or invalid: {exc}") from exc
    resumed_record_count = len(records_by_key)
    if not record_path.exists():
        record_path.write_text("", encoding="utf-8")

    resumed_record_count = len(records_by_key)
    if not record_path.exists():
        record_path.write_text("", encoding="utf-8")

    factory = ThetaACalibrationDGPFactory()
    started = time.perf_counter()

    def write_checkpoint(elapsed_current):
        nonlocal checkpoint_v2_state
        with record_path.open("rb") as checkpoint_stream:
            committed_payload = checkpoint_stream.read()
        if checkpoint_v2_state is not None:
            previous_count = checkpoint_v2_state["completed_record_count"]
            new_count = len(records_by_key) - previous_count
            if new_count < 0:
                raise ConfirmatoryRunnerError("v2 checkpoint count cannot move backwards")
            if new_count:
                recovery_module = Path(__file__).with_name("c10s_checkpoint_recovery.py")
                segment = {
                    "source_commit": source_commit,
                    "runner_commit": source_commit,
                    "runner_blob_sha1": _git_blob_sha1(__file__),
                    "adapter_sha256": _sha256_file(recovery_module),
                    "provenance_kind": "RECOVERY_IMPLEMENTATION",
                }
                try:
                    checkpoint_v2_state = extend_checkpoint_v2_manifest(
                        checkpoint_v2_state, committed_payload,
                        new_record_count=new_count, new_segment=segment,
                    )
                except CheckpointRecoveryError as exc:
                    raise ConfirmatoryRunnerError(f"cannot extend v2 checkpoint without changing its historical prefix: {exc}") from exc
            checkpoint_payload = dict(checkpoint_v2_state)
            checkpoint_payload["elapsed_seconds_accumulated"] = prior_elapsed + elapsed_current
        else:
            checkpoint_payload = {
                "schema": CHECKPOINT_V1_SCHEMA,
                "world_family_id": world_family_id,
                "outer_world_id": outer_world_id,
                "planned_record_count": expected_count,
                "completed_record_count": len(records_by_key),
                "elapsed_seconds_accumulated": prior_elapsed + elapsed_current,
                "decision_binding": decision_binding,
                "evaluation_seed_bank": bank_identity,
                "record_file": record_name,
                "record_file_bytes": len(committed_payload),
                "record_file_sha256": hashlib.sha256(committed_payload).hexdigest(),
                "execution_source_commit": source_commit,
            }
        temporary = checkpoint_path.with_suffix(".json.tmp")
        temporary.write_text(
            json.dumps(checkpoint_payload, sort_keys=True, indent=2, allow_nan=False) + "\n",
            encoding="utf-8",
        )
        os.replace(temporary, checkpoint_path)

    if checkpoint_v2_state is not None:
        # Publish the validated v2 wrapper before doing new work. An interruption
        # during the next batch can therefore never leave only an unwrapped v1 prefix.
        write_checkpoint(0.0)

    with record_path.open("a", encoding="utf-8", newline="\n") as stream:
        for assignment in selected:
            key = (assignment.scenario_id, assignment.scenario_version,
                   assignment.n_units, assignment.outer_world_id,
                   assignment.assignment_replicate)
            if key in records_by_key:
                continue
            scenario = scenarios[(assignment.scenario_id, assignment.scenario_version)]
            inference_options = theta_a_pipeline_inference_options(design, scenario)
            result = factory.execute_calibration_scenario(assignment, scenario, inference_options)
            row = capture_theta_a_replicate(
                result, assignment, scenario,
                requested_confidence_level=inference_options["theta_a_confidence_level"],
            )
            records_by_key[key] = row
            stream.write(_canonical_json(asdict(row)) + "\n")
            stream.flush()
            os.fsync(stream.fileno())
            if len(records_by_key) == 1 or len(records_by_key) % 25 == 0:
                write_checkpoint(time.perf_counter() - started)
    # Always commit the final prefix. This is essential when a resumed partition
    # completes fewer than 25 new assignments after its historical checkpoint.
    write_checkpoint(time.perf_counter() - started)
    elapsed = prior_elapsed + time.perf_counter() - started
    records = [records_by_key[key] for key in (
        (row.scenario_id, row.scenario_version, row.n_units,
         row.outer_world_id, row.assignment_replicate) for row in selected
    )]
    static_cache_stats = {
        name: dict(values)
        for name, values in factory._static_component_cache.get("__stats__", {}).items()
    }
    if len(factory._world_bundle_cache) != 1:
        raise ConfirmatoryRunnerError("partition did not reuse exactly one immutable base world across its R assignments")
    if len(records) != expected_count:
        write_checkpoint(time.perf_counter() - started)
        raise ConfirmatoryRunnerError("partition failed to capture its exact planned record count")
    partition_manifest = {
        "schema": "TGCV-C10S-THETA-A-CONFIRMATORY-PARTITION-2",
        "decision_binding": decision_binding,
        "world_family_id": world_family_id,
        "outer_world_id": outer_world_id,
        "scenario_ids": [row.scenario_id for row in family_scenarios],
        "planned_R_per_scenario": design.assignment_replicates_r,
        "planned_record_count": expected_count,
        "captured_record_count": len(records),
        "base_world_bundle_materializations": len(factory._world_bundle_cache),
        "static_component_cache": static_cache_stats,
        "evaluation_seed_bank": bank_identity,
        "record_file": record_name,
        "record_file_sha256": _sha256_file(record_path),
        "elapsed_seconds": elapsed,
        "resumed_record_count": resumed_record_count,
        "execution_source_commit": source_commit,
    }
    manifest_name = f"partition-manifest-{suffix}.json"
    (target / manifest_name).write_text(
        json.dumps(partition_manifest, sort_keys=True, indent=2, allow_nan=False) + "\n",
        encoding="utf-8",
    )
    return {
        "status": "PASS",
        "world_family_id": world_family_id,
        "outer_world_id": outer_world_id,
        "scenario_count": len(family_scenarios),
        "records": len(records),
        "resumed_record_count": resumed_record_count,
        "base_world_bundle_materializations": len(factory._world_bundle_cache),
        "static_component_cache": static_cache_stats,
        "elapsed_seconds": elapsed,
        "record_file": record_name,
        "manifest_file": manifest_name,
    }


def aggregate_confirmatory_partitions(
    archive_path: str | Path,
    partition_root: str | Path,
    output_dir: str | Path,
    decision_binding_path: str | Path | None = None,
):
    """Validate six partition outputs, then create the complete reproducible package."""
    design, assignments, bank_manifest, bank_identity = verify_evaluation_seed_bank_archive(archive_path)
    if decision_binding_path is None:
        raise ConfirmatoryRunnerError("partition aggregation requires the canonical decision-binding sidecar")
    decision_binding = validate_decision_binding_sidecar(decision_binding_path, bank_identity)
    root = Path(partition_root)
    manifests = sorted(root.glob("partition-manifest-*.json"))
    expected_partitions = {
        (scenario.world_family_id, f"outer-{m:06d}")
        for scenario in design.scenario_specs
        for m in range(design.outer_worlds_m)
    }
    if len(manifests) != len(expected_partitions):
        raise ConfirmatoryRunnerError("aggregator requires exactly six world-family×M partition manifests")
    assignment_groups = {}
    for row in assignments:
        assignment_groups.setdefault((row.world_family_id, row.outer_world_id), []).append(row)
    record_rows = []
    partition_times = []
    observed_partitions = set()
    partition_source_commits = set()
    for manifest_path in manifests:
        try:
            partition = json.loads(manifest_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise ConfirmatoryRunnerError(f"partition manifest is unreadable: {manifest_path.name}: {exc}") from exc
        key = (partition.get("world_family_id"), partition.get("outer_world_id"))
        if key in observed_partitions or key not in expected_partitions:
            raise ConfirmatoryRunnerError("duplicate or undeclared world-family×M partition")
        observed_partitions.add(key)
        if partition.get("schema") != "TGCV-C10S-THETA-A-CONFIRMATORY-PARTITION-2":
            raise ConfirmatoryRunnerError("unexpected confirmatory partition schema")
        if partition.get("evaluation_seed_bank") != bank_identity:
            raise ConfirmatoryRunnerError("partition is not bound to the exact frozen evaluation seed bank")
        if partition.get("decision_binding") != decision_binding:
            raise ConfirmatoryRunnerError("partition is not bound to the exact canonical decision sidecar")
        if partition.get("base_world_bundle_materializations") != 1:
            raise ConfirmatoryRunnerError("partition did not materialize exactly one base world")
        partition_source_commits.add(partition.get("execution_source_commit"))
        expected_scenario_ids = [
            row.scenario_id for row in design.scenario_specs
            if row.world_family_id == key[0]
        ]
        if (
            partition.get("scenario_ids") != expected_scenario_ids
            or partition.get("planned_R_per_scenario") != design.assignment_replicates_r
        ):
            raise ConfirmatoryRunnerError("partition scenario roster or planned R differs from the frozen design")
        expected_rows = assignment_groups.get(key, [])
        expected_count = len(expected_rows)
        record_name = partition.get("record_file")
        if not isinstance(record_name, str) or Path(record_name).name != record_name:
            raise ConfirmatoryRunnerError("partition record filename is invalid")
        record_path = root / record_name
        if not record_path.is_file() or _sha256_file(record_path) != partition.get("record_file_sha256"):
            raise ConfirmatoryRunnerError("partition record file is missing or its SHA-256 differs")
        try:
            rows = [
                ThetaAReplicateRecord(**json.loads(line))
                for line in record_path.read_text(encoding="utf-8").splitlines()
                if line.strip()
            ]
        except (OSError, json.JSONDecodeError, TypeError) as exc:
            raise ConfirmatoryRunnerError(f"partition record payload is invalid: {exc}") from exc
        if (
            len(rows) != expected_count
            or partition.get("planned_record_count") != expected_count
            or partition.get("captured_record_count") != expected_count
        ):
            raise ConfirmatoryRunnerError("partition records do not match the planned family×M assignments")
        expected_keys = {
            (row.scenario_id, row.scenario_version, row.n_units,
             row.outer_world_id, row.assignment_replicate)
            for row in expected_rows
        }
        actual_keys = {
            (row.scenario_id, row.scenario_version, row.n_units,
             row.outer_world_id, row.assignment_replicate)
            for row in rows
        }
        if actual_keys != expected_keys or len(actual_keys) != len(rows):
            raise ConfirmatoryRunnerError("partition records differ from the exact seed-bank assignment identities")
        for row in rows:
            row.validate()
        record_rows.extend(rows)
        partition_times.append(float(partition.get("elapsed_seconds", 0.0)))
    if observed_partitions != expected_partitions:
        raise ConfirmatoryRunnerError("one or more required world-family×M partitions are absent")
    current_source_commit = os.environ.get("GITHUB_SHA") or subprocess.check_output(
        ["git", "rev-parse", "HEAD"], text=True
    ).strip()
    if partition_source_commits != {current_source_commit}:
        raise ConfirmatoryRunnerError("partition outputs were not produced by one exact common source commit")
    if len(record_rows) != len(assignments):
        raise ConfirmatoryRunnerError("combined partition record count differs from the complete evaluation bank")

    summaries = summarize_theta_a_calibration(
        design, assignments, record_rows, bank="evaluation",
    )
    decisions = compute_confirmatory_decisions(design, assignments, record_rows)
    return write_result_package(
        output_dir, design, assignments, record_rows, summaries, decisions,
        bank_manifest, bank_identity, max(partition_times, default=0.0),
        base_world_bundle_materializations=len(expected_partitions),
        decision_binding=decision_binding,
    )


def write_result_package(
    output_dir, design, assignments, records, summaries, decisions,
    bank_manifest, bank_identity, elapsed_seconds, *,
    base_world_bundle_materializations,
    decision_binding,
):
    target = Path(output_dir)
    target.mkdir(parents=True, exist_ok=False)
    records_path = target / "replicate_records.jsonl"
    with records_path.open("w", encoding="utf-8", newline="\n") as stream:
        for row in records:
            stream.write(_canonical_json(asdict(row)) + "\n")
    summaries_path = target / "descriptive_summaries.json"
    summaries_path.write_text(
        json.dumps([asdict(row) for row in summaries], sort_keys=True, indent=2, allow_nan=False) + "\n",
        encoding="utf-8",
    )
    decisions_path = target / "confirmatory_decisions.json"
    decisions_path.write_text(
        json.dumps(decisions, sort_keys=True, indent=2, allow_nan=False) + "\n",
        encoding="utf-8",
    )
    deterministic_outputs = {
        records_path.name: _sha256_file(records_path),
        summaries_path.name: _sha256_file(summaries_path),
        decisions_path.name: _sha256_file(decisions_path),
    }
    manifest = {
        "schema": "TGCV-C10S-THETA-A-CONFIRMATORY-RESULT-PACKAGE-2",
        "decision_binding": decision_binding,
        "governing_decision": {
            "decision_id": decision_binding["decision_id"],
            "scope_label": decision_binding["scope_label"],
            "decision_record": decision_binding["decision_record"],
        },
        "interpretation_limits": decision_binding["interpretation_limits"],
        "synthetic_reference_case_stipulations": {
            "d2_upstream_values": "DETERMINISTIC_SYNTHETIC_BOUNDARY_CONDITION_ONLY",
            "c_dep_joint_vector": "ALL_TRUE_POINT_MASS_PROBABILITY_1_SYNTHETIC_ONLY",
            "primary_s3": "IDEAL_PERFECT_COMPLETE_MEASUREMENT_STIPULATION_NOT_VALIDATION",
            "m2": "FIXED_FINITE_SET_DESCRIPTIVE_ONLY",
            "general_material_system_claim": False,
            "general_value_claim": False,
            "transportability_claim": False,
            "causal_delta_t_acc_to_delta_v_claim": False,
        },
        "source_baseline_commit": EXPECTED_SOURCE_COMMIT,
        "execution_source_commit": os.environ.get("GITHUB_SHA") or subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
        "evaluation_seed_bank": bank_identity,
        "evaluation_seed_bank_provenance": {
            "source": bank_manifest.get("source"),
            "workflow": bank_manifest.get("workflow"),
            "artifact_payload": bank_manifest.get("artifact_payload"),
        },
        "design": {
            "namespace": design.namespace,
            "scenario_ids": [row.scenario_id for row in design.scenario_specs],
            "n_grid": list(design.n_grid),
            "outer_worlds_m": design.outer_worlds_m,
            "assignment_replicates_r": design.assignment_replicates_r,
            "confidence_level": design.confidence_level,
            "outer_world_sampling": asdict(design.outer_world_sampling),
        },
        "execution_counts": {
            "planned_assignments": len(assignments),
            "captured_replicate_records": len(records),
            "scenario_world_cells": 10,
            "shared_world_family_m_cells": 6,
            "base_world_bundle_materializations": base_world_bundle_materializations,
        },
        "decision_contract": {
            "positive": "lower_bound > 0 in at least 95% of planned R",
            "negative": "upper_bound < 0 in at least 95% of planned R",
            "null": "interval excludes zero in at most 5% of planned R",
            "alternative": "interval excludes zero in at most 5% of planned R",
            "nonidentified": "exact structural abstention in 100% of planned R",
            "type_i_error": "NOT_DEFINED_NO_TEST_PROCEDURE",
            "power": "NOT_DEFINED_NO_TEST_PROCEDURE",
        },
        "replay_comparison": {
            "method": "compare SHA-256 of deterministic output files; exclude run-specific metadata",
            "deterministic_outputs": deterministic_outputs,
        },
        "sampling_boundary": {
            "within_world_R_mcse": "reported conditionally within each fixed world",
            "between_world_M_mcse": "not computed; M=2 is FIXED_FINITE_SET",
            "world_average": "descriptive only",
            "bootstrap": "not used",
        },
    }
    manifest_path = target / "result_manifest.json"
    manifest_path.write_text(
        json.dumps(manifest, sort_keys=True, indent=2, allow_nan=False) + "\n",
        encoding="utf-8",
    )
    run_metadata = {
        "workflow_run_id": os.environ.get("GITHUB_RUN_ID"),
        "workflow_run_attempt": os.environ.get("GITHUB_RUN_ATTEMPT"),
        "workflow_sha": os.environ.get("GITHUB_SHA"),
        "actor": os.environ.get("GITHUB_ACTOR"),
        "max_partition_elapsed_seconds": elapsed_seconds,
        "elapsed_interpretation": "maximum individual partition duration; not workflow wall-clock duration",
    }
    (target / "run_metadata.json").write_text(
        json.dumps(run_metadata, sort_keys=True, indent=2, allow_nan=False) + "\n",
        encoding="utf-8",
    )
    package_path = target.with_suffix(".zip")
    with zipfile.ZipFile(package_path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for name in (
            "replicate_records.jsonl", "descriptive_summaries.json",
            "confirmatory_decisions.json", "result_manifest.json", "run_metadata.json",
        ):
            archive.write(target / name, arcname=name)
    return {
        "status": "PASS",
        "result_directory": str(target),
        "result_package": str(package_path),
        "replicate_records": len(records),
        "base_world_bundle_materializations": base_world_bundle_materializations,
        "max_partition_elapsed_seconds": elapsed_seconds,
        "deterministic_output_sha256": deterministic_outputs,
    }


def run_preflight(archive_path: str | Path, decision_binding_path: str | Path):
    design, assignments, manifest, identity = verify_evaluation_seed_bank_archive(archive_path)
    decision_binding = validate_decision_binding_sidecar(decision_binding_path, identity)
    return {
        "schema": "TGCV-C10S-THETA-A-READ-ONLY-PREFLIGHT-2",
        "decision_binding": decision_binding,
        "execution_source_commit": os.environ.get("GITHUB_SHA") or subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
        "status": "PASS",
        "execution_performed": False,
        "scientific_execution_authorized": False,
        "design": {
            "scenario_count": len(design.scenario_specs),
            "n": design.n_grid[0],
            "m": design.outer_worlds_m,
            "r": design.assignment_replicates_r,
            "planned_assignments": len(assignments),
            "outer_world_sampling": design.outer_world_sampling.mode,
        },
        "seed_bank": identity,
        "manifest_workflow_run_id": manifest["workflow"]["run_id"],
        "next_gate": "decision-bound read-only preflight completed; scientific execution requires separate explicit authorization",
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description="Manifest-bound C10-S confirmatory runner")
    parser.add_argument("--seed-bank-zip", required=True)
    parser.add_argument("--decision-binding-sidecar", required=True)
    parser.add_argument("--output-dir", required=True)
    parser.add_argument("--preflight-only", action="store_true")
    parser.add_argument("--partition-family")
    parser.add_argument("--outer-world-id")
    parser.add_argument("--resume-dir")
    parser.add_argument("--aggregate-partitions")
    parser.add_argument("--confirm-scientific-execution", action="store_true")
    args = parser.parse_args(argv)
    if args.preflight_only:
        if args.confirm_scientific_execution or args.partition_family or args.aggregate_partitions or args.resume_dir:
            parser.error("--preflight-only cannot be combined with execution, resume or aggregation options")
        result = run_preflight(args.seed_bank_zip, args.decision_binding_sidecar)
    elif args.aggregate_partitions:
        if args.confirm_scientific_execution or args.partition_family or args.outer_world_id or args.resume_dir:
            parser.error("partition aggregation cannot be combined with scientific execution or resume options")
        result = aggregate_confirmatory_partitions(
            args.seed_bank_zip, args.aggregate_partitions, args.output_dir,
            args.decision_binding_sidecar,
        )
    else:
        if not args.confirm_scientific_execution:
            parser.error("scientific execution requires --confirm-scientific-execution")
        if not args.partition_family or not args.outer_world_id:
            parser.error("scientific execution must target one explicit world-family×M partition")
        result = run_confirmatory_partition(
            args.seed_bank_zip, args.output_dir,
            world_family_id=args.partition_family,
            outer_world_id=args.outer_world_id,
            execution_authorized=True,
            decision_binding_path=args.decision_binding_sidecar,
            resume_dir=args.resume_dir,
        )
    print(json.dumps(result, sort_keys=True, indent=2, allow_nan=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
