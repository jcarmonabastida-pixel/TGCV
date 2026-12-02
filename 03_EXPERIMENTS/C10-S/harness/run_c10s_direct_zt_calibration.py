"""Bounded non-confirmatory direct-Z_T operating-characteristic calibration runner.

This runner is intentionally separate from every theta_A/confirmatory runner.
It materializes only calibration identities and writes only calibration outputs.
"""
from __future__ import annotations

import argparse
import csv
from dataclasses import replace
from datetime import datetime, timezone
import hashlib
import hmac
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import time

from c10s_direct_zt_calibration_builder import (
    build_native_direct_zt_experiment_plan, default_calibration_design_plan,
    build_direct_zt_controller_error_effect_curve,
)
from c10s_direct_zt_scenario_grid import (
    build_direct_zt_joint_boundary_scenarios,
    build_direct_zt_probability_sensitivity_grid,
)
from c10s_direct_zt_experiment import (
    run_direct_zt_potential_chain, materialize_direct_zt_assignments,
    estimate_direct_zt_observed_arm,
)
from c10s_direct_zt_pipeline import DirectZTRandomizationConfig
from c10s_direct_zt_need_pre_z import (
    build_direct_zt_statistical_preflight, validate_direct_zt_balanced_factorial_support,
)
from c10s_synthetic_components import digest
from c10s_direct_zt_calibration_checkpoint import ScenarioCheckpoint, RunBudgetLedger
from theta_a_interval_observation import (
    IntervalMonitorConfig, IntervalS3Emission, IntervalS3KernelRow,
    interval_truth_sequence, summarize_interval_truth_path,
)


def _derive(root: bytes, label: str) -> str:
    return hmac.new(root, ("TGCV-C10S-DIRECT-ZT-CALIBRATION-RUN:" + label).encode(), hashlib.sha256).hexdigest()


def _monitor(experiment):
    kernel = {}
    for history in experiment.event_histories.values():
        path = interval_truth_sequence(history, experiment.interval_grid)
        emissions = tuple(
            IntervalS3Emission(
                *summarize_interval_truth_path(interval),
                "OBSERVED", "OBSERVED", "OBSERVED", "OBSERVED",
            )
            for interval in path
        )
        kernel[path] = IntervalS3KernelRow(path, ((emissions, 1.0),))
    return IntervalMonitorConfig(
        monitor_id="DIRECT-ZT-CALIBRATION-IDEAL-S3",
        monitor_version="001", coverage_mode="CONTINUOUS_EVENT_COVERAGE",
        missing_probability=0.0, observation_lag=__import__("decimal").Decimal("0"),
        capture_lag=__import__("decimal").Decimal("0"),
        ingestion_lag=__import__("decimal").Decimal("0"),
        measurement_mode="IDEAL_PERFECT_COMPLETE",
        joint_kernel=tuple(kernel.values()),
    )


def _scenario_set(plan, n):
    grid = build_direct_zt_probability_sensitivity_grid(plan)
    boundaries = build_direct_zt_joint_boundary_scenarios(plan)
    effect_curve = build_direct_zt_controller_error_effect_curve(plan)
    if n == 16:
        rows = grid + boundaries + effect_curve
    else:
        selected = set(default_calibration_design_plan().sample_size_scenario_ids)
        rows = tuple(row for row in grid + boundaries if row.scenario_id in selected) + effect_curve
    if not rows:
        raise RuntimeError(f"no calibration scenarios selected for N={n}")
    return tuple(rows)


def run_calibration(*, out_dir: Path, root_seed_hex: str, issuer_key_hex: str,
                    preflight_audit_path: Path, confirm_calibration: bool,
                    assignment_replicates: int | None = None,
                    checkpoint_dir: Path | None = None, block_size: int = 5,
                    block_budget_seconds: int = 600, budget_ledger_path: Path | None = None):
    if confirm_calibration is not True:
        raise PermissionError("calibration runner requires explicit confirm_calibration=true")
    from c10s_direct_zt_calibration_preflight import build_pre_dispatch_audit
    supplied_audit = json.loads(preflight_audit_path.read_text(encoding="utf-8"))
    recomputed_audit = build_pre_dispatch_audit(
        root_seed_hex=root_seed_hex, issuer_key_hex=issuer_key_hex,
    )
    if supplied_audit.get("disposition") != "PASS":
        raise PermissionError("DEC-C10-106 pre-dispatch audit is not PASS")
    if supplied_audit.get("audit_sha256") != recomputed_audit.get("audit_sha256"):
        raise PermissionError("pre-dispatch audit digest does not bind the exact current plan/code/seed identities")
    started = time.monotonic()
    out_dir.mkdir(parents=True, exist_ok=True)
    plan = default_calibration_design_plan()
    reps = assignment_replicates or plan.assignment_replicates_per_cell
    if reps < 1:
        raise ValueError("assignment replicate count must be positive")
    if block_size < 1 or block_budget_seconds < 1:
        raise ValueError("checkpoint block size and time budget must be positive")
    checkpoint_root = checkpoint_dir or (out_dir / "checkpoints")
    plan_sha256 = hashlib.sha256(json.dumps(plan.__dict__, sort_keys=True).encode()).hexdigest()
    root_commitment = hashlib.sha256(bytes.fromhex(root_seed_hex)).hexdigest()
    source_closure_sha256 = recomputed_audit["source_closure_sha256"]
    audit_sha256 = recomputed_audit["audit_sha256"]
    root = bytes.fromhex(root_seed_hex)
    issuer_key = bytes.fromhex(issuer_key_hex)
    if len(root) != 32 or len(issuer_key) < 32:
        raise ValueError("root seed must be 32 bytes and synthetic issuer key at least 32 bytes")
    ledger_path = budget_ledger_path or (checkpoint_root.parent / "budget-ledger.json")
    ledger = RunBudgetLedger(ledger_path, source_closure_sha256=source_closure_sha256,
        audit_sha256=audit_sha256, seed_commitment=root_commitment,
        maximum_wall_seconds=plan.maximum_wall_minutes * 60)
    ledger_base_elapsed = ledger.elapsed_seconds

    rows_out = []
    scenario_summaries = []
    for n in plan.population_sizes:
        dgp_id = f"DGP-N{n:06d}-001"
        native = build_native_direct_zt_experiment_plan(
            n_units=n, root_seed_hex=_derive(root, f"world:{n}"),
            issuer_hmac_key=issuer_key, dgp_replicate_id=dgp_id,
        )
        qx = {
            unit.unit_id: next(row.mass for row in native.world.q_x
                               if row.history_ref == unit.d2_baseline.baseline_history_ref)
            for unit in native.world.units
        }
        cells = {
            unit.unit_id: (
                native.enabled_state_by_unit[unit.unit_id],
                native.initial_functional_state_by_unit[unit.unit_id].admission_behavior,
            )
            for unit in native.world.units
        }
        validate_direct_zt_balanced_factorial_support(
            q_x_mass_by_unit=qx, enabled_and_initial_admission_by_unit=cells,
        )
        base_run_started = time.monotonic()
        scenarios = _scenario_set(native, n)
        for scenario in scenarios:
            scenario_plan = scenario.plan
            checkpoint = ScenarioCheckpoint(
                checkpoint_root, n=n, scenario_id=scenario.scenario_id,
                scenario_sha256=scenario.scenario_sha256, plan_sha256=plan_sha256,
                seed_commitment=root_commitment, source_closure_sha256=source_closure_sha256,
                audit_sha256=audit_sha256, replicates=reps,
            )
            if checkpoint.completed:
                scenario_rows = list(checkpoint.rows)
                rows_out.extend(scenario_rows)
                estimates = [r["estimate_theta_t_qx"] for r in scenario_rows if r["estimate_theta_t_qx"] is not None]
                truth = scenario_rows[0]["truth_theta_t_qx"]
                covered = sum(bool(r["covered"]) for r in scenario_rows)
                positive = sum(r["ci_lower"] is not None and r["ci_lower"] > 0.0 for r in scenario_rows)
                negative = sum(r["ci_upper"] is not None and r["ci_upper"] < 0.0 for r in scenario_rows)
                indeterminate = sum(r["disposition"] == "MEASUREMENT_INDETERMINATE" for r in scenario_rows)
                scenario_summaries.append({
                    "scope":"CALIBRATION_ONLY_NON_CONFIRMATORY","n_units":n,
                    "scenario_id":scenario.scenario_id,"scenario_sha256":scenario.scenario_sha256,
                    "truth_theta_t_qx":truth,"assignment_replicates":reps,
                    "cluster_count":scenario_rows[0]["cluster_count"],
                    "effective_cluster_count":scenario_rows[0]["effective_cluster_count"],
                    "hoeffding_radius_95":scenario_rows[0]["hoeffding_radius_95"],
                    "mean_estimate_bias":(sum(estimates)/len(estimates)-truth) if estimates else None,
                    "empirical_interval_coverage":covered/reps,
                    "positive_interval_rate":positive/reps,"negative_interval_rate":negative/reps,
                    "measurement_abstention_rate":indeterminate/reps,
                    "type_i_error_rate":((positive+negative)/reps if abs(truth)<=1e-12 else None),
                    "sign_recovery_rate":(positive/reps if truth>0 else negative/reps if truth<0 else None),
                })
                print(json.dumps({"event":"scenario_checkpoint_reused","n":n,
                    "scenario":scenario.scenario_id,"replicates":len(scenario_rows)},sort_keys=True),flush=True)
                continue
            print(json.dumps({"event":"scenario_start","n":n,"scenario":scenario.scenario_id,
                "completed_replicates":checkpoint.next_replicate,"replicates_total":reps},sort_keys=True),flush=True)
            scenario_started = time.monotonic()
            experiment = run_direct_zt_potential_chain(scenario_plan)
            potential_elapsed = time.monotonic() - scenario_started
            print(json.dumps({"event":"potential_chain_ready","n":n,"scenario":scenario.scenario_id,
                "elapsed_s":round(potential_elapsed,3)},sort_keys=True),flush=True)
            monitor = _monitor(experiment)
            cluster_by_unit = {
                unit_id: cluster.interference_cluster_id
                for cluster in experiment.roster_build.roster.clusters
                for unit_id in cluster.member_service_unit_ids
            }
            preflight = build_direct_zt_statistical_preflight(
                q_x_mass_by_unit=qx,
                interference_cluster_id_by_unit=cluster_by_unit,
                target_radii=plan.target_radii,
            )
            truth = experiment.value_truth.theta_t_truth
            scenario_rows = list(checkpoint.rows)
            replicate_estimates = [row["estimate_theta_t_qx"] for row in scenario_rows]
            covered = sum(bool(row["covered"]) for row in scenario_rows)
            positive = sum(row["ci_lower"] is not None and row["ci_lower"] > 0.0 for row in scenario_rows)
            negative = sum(row["ci_upper"] is not None and row["ci_upper"] < 0.0 for row in scenario_rows)
            indeterminate = sum(row["disposition"] == "MEASUREMENT_INDETERMINATE" for row in scenario_rows)
            block_started = time.monotonic()
            for replicate in range(checkpoint.next_replicate, reps):
                rep_id = f"CAL-{n:06d}-{scenario.scenario_id}-{replicate:05d}"
                assign_seed = _derive(root, f"R_ASSIGN:{n}:{scenario.scenario_id}:{replicate}")
                assign_commitment = hashlib.sha256(bytes.fromhex(assign_seed)).hexdigest()
                clusters = experiment.roster_build.roster.clusters
                randomization = DirectZTRandomizationConfig(
                    design_id=scenario_plan.design.design_id,
                    design_version=scenario_plan.design.design_version,
                    replicate_id=rep_id,
                    randomization_namespace=(
                        f"C10S-DIRECT-ZT:{scenario_plan.design.design_id}:R_ASSIGN"
                    ),
                    seed_commitment_sha256=assign_commitment,
                    cluster_roster_sha256=experiment.roster_build.roster.cluster_roster_sha256,
                    probability_by_cluster=tuple(
                        (row.interference_cluster_id, 0.5)
                        for row in sorted(clusters, key=lambda x: x.interference_cluster_id)
                    ),
                    stratum_by_cluster=tuple(
                        (row.interference_cluster_id, "UNSTRATIFIED")
                        for row in sorted(clusters, key=lambda x: x.interference_cluster_id)
                    ),
                )
                assignments = materialize_direct_zt_assignments(
                    experiment=experiment, randomization_config=randomization,
                    seed_material=assign_seed,
                    issuer_hmac_keys={scenario_plan.issuer_id: scenario_plan.issuer_hmac_key},
                    verification_time=scenario_plan.evidence_as_of,
                )
                observation_seed = _derive(root, f"S3:{n}:{scenario.scenario_id}:{replicate}")
                observed = estimate_direct_zt_observed_arm(
                    experiment=experiment, assignments=assignments,
                    monitor_config=monitor, observation_seed_material=observation_seed,
                    weighting_provenance_ref=f"CALIBRATION-ONLY:{rep_id}:QX",
                    observation_bundle_ref=f"CALIBRATION-ONLY:{rep_id}:S3",
                )
                if observed.estimate is None:
                    indeterminate += 1
                    estimate = None
                    lower = upper = None
                    is_covered = False
                    disposition = "MEASUREMENT_INDETERMINATE"
                else:
                    estimate = observed.estimate.theta_t_hat
                    lower, upper = observed.estimate.ci_lower, observed.estimate.ci_upper
                    is_covered = lower <= truth <= upper
                    covered += int(is_covered)
                    disposition = observed.estimate.inference_disposition
                    positive += int(lower > 0.0)
                    negative += int(upper < 0.0)
                replicate_estimates.append(estimate)
                scenario_rows.append({
                    "scope": "CALIBRATION_ONLY_NON_CONFIRMATORY",
                    "n_units": n, "scenario_id": scenario.scenario_id,
                    "scenario_sha256": scenario.scenario_sha256,
                    "dgp_replicate_id": dgp_id, "assignment_replicate_id": rep_id,
                    "cluster_count": preflight.cluster_count,
                    "effective_cluster_count": preflight.effective_cluster_count,
                    "hoeffding_radius_95": preflight.hoeffding_radius_95,
                    "truth_theta_t_qx": truth, "estimate_theta_t_qx": estimate,
                    "ci_lower": lower, "ci_upper": upper,
                    "covered": is_covered, "disposition": disposition,
                    "measurement_status": observed.measurement_status,
                    "seed_commitment_sha256": assign_commitment,
                    "roster_sha256": experiment.roster_build.roster.cluster_roster_sha256,
                    "parameterization_sha256": experiment.parameterization_manifest.parameterization_sha256,
                })
                completed_count = replicate + 1
                if completed_count % block_size == 0 or completed_count == reps:
                    block_elapsed = time.monotonic() - block_started
                    accumulated = checkpoint.elapsed_seconds + block_elapsed
                    checkpoint.save(scenario_rows, completed=completed_count == reps,
                        last_block=(completed_count + block_size - 1) // block_size,
                        elapsed_seconds=accumulated)
                    cumulative_elapsed = ledger_base_elapsed + (time.monotonic() - started)
                    ledger.save(cumulative_elapsed)
                    print(json.dumps({"event":"checkpoint","n":n,"scenario":scenario.scenario_id,
                        "replicates_completed":completed_count,"replicates_total":reps,
                        "block_elapsed_s":round(block_elapsed,3),
                        "scenario_elapsed_s":round(accumulated,3),
                        "run_elapsed_s":round(cumulative_elapsed,3),"budget_remaining_s":round(ledger.identity["maximum_wall_seconds"]-cumulative_elapsed,3)},sort_keys=True),flush=True)
                    if block_elapsed > block_budget_seconds:
                        raise TimeoutError("checkpoint block time budget exceeded; resume from last durable checkpoint")
                    block_started = time.monotonic()
                    if cumulative_elapsed >= ledger.identity["maximum_wall_seconds"]:
                        raise TimeoutError("DEC-C10-106 cumulative primary+replay wall-clock budget reached at a durable checkpoint")
            rows_out.extend(scenario_rows)
            valid_estimates = [x for x in replicate_estimates if x is not None]
            bias = (sum(valid_estimates) / len(valid_estimates) - truth) if valid_estimates else None
            summary = {
                "scope": "CALIBRATION_ONLY_NON_CONFIRMATORY",
                "n_units": n, "scenario_id": scenario.scenario_id,
                "scenario_sha256": scenario.scenario_sha256,
                "truth_theta_t_qx": truth, "assignment_replicates": reps,
                "cluster_count": preflight.cluster_count,
                "effective_cluster_count": preflight.effective_cluster_count,
                "hoeffding_radius_95": preflight.hoeffding_radius_95,
                "mean_estimate_bias": bias,
                "empirical_interval_coverage": covered / reps,
                "positive_interval_rate": positive / reps,
                "negative_interval_rate": negative / reps,
                "measurement_abstention_rate": indeterminate / reps,
                "type_i_error_rate": (
                    (positive + negative) / reps if abs(truth) <= 1e-12 else None
                ),
                "sign_recovery_rate": (
                    positive / reps if truth > 0 else
                    negative / reps if truth < 0 else None
                ),
            }
            scenario_summaries.append(summary)
            print(json.dumps({"scenario": scenario.scenario_id, "n": n, "truth": truth,
                              "replicates": reps, "elapsed_s": potential_elapsed}, sort_keys=True),
                  flush=True)
            if time.monotonic() - started > plan.maximum_wall_minutes * 60:
                raise TimeoutError("DEC-C10-106 calibration wall-clock budget exceeded; outputs retained as partial calibration only")

    fieldnames = list(rows_out[0])
    with (out_dir / "direct_zt_calibration_replicates.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows_out)
    with (out_dir / "direct_zt_calibration_scenarios.json").open("w", encoding="utf-8") as handle:
        json.dump(scenario_summaries, handle, sort_keys=True, indent=2, allow_nan=False)
        handle.write("\n")
    manifest = {
        "schema": "TGCV-C10S-DIRECT-ZT-CALIBRATION-RESULT-001",
        "scope": "CALIBRATION_ONLY_NON_CONFIRMATORY",
        "plan": plan.__dict__,
        "assignment_replicates_per_scenario": reps,
        "population_sizes": list(plan.population_sizes),
        "scenario_count": len(scenario_summaries),
        "replicate_record_count": len(rows_out),
        "pre_dispatch_audit_sha256": supplied_audit["audit_sha256"],
        "root_seed_commitment_sha256": hashlib.sha256(root).hexdigest(),
        "issuer_key_commitment_sha256": hashlib.sha256(issuer_key).hexdigest(),
        "runner_source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "python": sys.version, "platform": platform.platform(),
        "result_files": {},
    }
    for name in ("direct_zt_calibration_replicates.csv", "direct_zt_calibration_scenarios.json"):
        manifest["result_files"][name] = hashlib.sha256((out_dir / name).read_bytes()).hexdigest()
    (out_dir / "direct_zt_calibration_manifest.json").write_text(
        json.dumps(manifest, sort_keys=True, indent=2, allow_nan=False) + "\n", encoding="utf-8",
    )
    return manifest


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True)
    parser.add_argument("--root-seed-hex", required=True)
    parser.add_argument("--issuer-key-hex", required=True)
    parser.add_argument("--preflight-audit", required=True)
    parser.add_argument("--confirm-calibration", action="store_true", default=False)
    parser.add_argument("--assignment-replicates", type=int, default=None)
    parser.add_argument("--checkpoint-dir", default=None)
    parser.add_argument("--block-size", type=int, default=1)
    parser.add_argument("--block-budget-seconds", type=int, default=600)
    parser.add_argument("--budget-ledger", default=None)
    args = parser.parse_args()
    manifest = run_calibration(
        out_dir=Path(args.out), root_seed_hex=args.root_seed_hex,
        issuer_key_hex=args.issuer_key_hex,
        preflight_audit_path=Path(args.preflight_audit),
        confirm_calibration=args.confirm_calibration,
        assignment_replicates=args.assignment_replicates,
        checkpoint_dir=Path(args.checkpoint_dir) if args.checkpoint_dir else None,
        block_size=args.block_size, block_budget_seconds=args.block_budget_seconds,
        budget_ledger_path=Path(args.budget_ledger) if args.budget_ledger else None,
    )
    print(json.dumps(manifest, sort_keys=True, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
