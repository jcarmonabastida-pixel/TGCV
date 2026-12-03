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


STATISTICAL_OUTPUT_CONTRACT = {
    "scope": "DESCRIPTIVE_ESTIMATOR_RECOVERY_AND_CONSERVATIVE_INTERVAL_DIAGNOSTICS",
    "nominal_confidence_level": 0.95,
    "interval_coverage_reference": 0.95,
    "hoeffding_interval_interpretation": (
        "Conservative finite-sample descriptive diagnostic only. At the reduced "
        "population ceiling, interval inclusion of zero is not evidence that the "
        "synthetic causal contribution is absent; interval exclusion is not a "
        "calibration acceptance criterion."
    ),
    "primary_recovery_metrics": (
        "mean_estimate_bias, mean_absolute_error, root_mean_squared_error, "
        "point_estimate_sign_recovery_rate and point_estimate_wrong_direction_rate"
    ),
    "abstentions_count_as_non_recoveries": True,
    "candidate_decision_thresholds": {
        "status": "NOT_ACCEPTED",
        "minimum_relevant_effect": None,
        "values": [],
    },
}


def summarize_operating_characteristics(rows, truth):
    """Summarize estimator recovery; Hoeffding interval metrics are diagnostic only."""
    denominator = len(rows)
    if denominator < 1:
        raise ValueError("operating-characteristic summary requires at least one assignment replicate")
    estimates = [
        row.get("estimate_theta_t_qx") for row in rows
        if row.get("estimate_theta_t_qx") is not None
    ]
    positive = sum(
        row.get("ci_lower") is not None and row["ci_lower"] > 0.0 for row in rows
    )
    negative = sum(
        row.get("ci_upper") is not None and row["ci_upper"] < 0.0 for row in rows
    )
    abstentions = sum(
        row.get("disposition") == "MEASUREMENT_INDETERMINATE" for row in rows
    )
    mean_estimate = sum(estimates) / len(estimates) if estimates else None
    absolute_errors = [abs(value - truth) for value in estimates]
    squared_errors = [(value - truth) ** 2 for value in estimates]
    mean_absolute_error = sum(absolute_errors) / len(absolute_errors) if estimates else None
    rmse = (sum(squared_errors) / len(squared_errors)) ** 0.5 if estimates else None
    if abs(truth) <= 1e-12:
        point_sign_recovery = point_wrong_direction = None
        null_interval_exclusion = (positive + negative) / denominator
        directional_interval_recovery = wrong_direction_interval_exclusion = None
    elif truth > 0.0:
        point_sign_recovery = sum(value > 0.0 for value in estimates) / denominator
        point_wrong_direction = sum(value < 0.0 for value in estimates) / denominator
        null_interval_exclusion = None
        directional_interval_recovery = positive / denominator
        wrong_direction_interval_exclusion = negative / denominator
    else:
        point_sign_recovery = sum(value < 0.0 for value in estimates) / denominator
        point_wrong_direction = sum(value > 0.0 for value in estimates) / denominator
        null_interval_exclusion = None
        directional_interval_recovery = negative / denominator
        wrong_direction_interval_exclusion = positive / denominator
    return {
        "mean_estimate": mean_estimate,
        "mean_absolute_error": mean_absolute_error,
        "root_mean_squared_error": rmse,
        "point_estimate_sign_recovery_rate": point_sign_recovery,
        "point_estimate_wrong_direction_rate": point_wrong_direction,
        "empirical_interval_coverage_diagnostic": sum(bool(row.get("covered")) for row in rows) / denominator,
        "hoeffding_interval_excludes_zero_diagnostic_rate": (positive + negative) / denominator,
        "hoeffding_interval_directional_recovery_diagnostic_rate": directional_interval_recovery,
        "hoeffding_interval_wrong_direction_exclusion_diagnostic_rate": wrong_direction_interval_exclusion,
        "hoeffding_interval_null_exclusion_diagnostic_rate": null_interval_exclusion,
        "measurement_abstention_rate": abstentions / denominator,
    }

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



HISTORICAL_RECORDS_BY_N = {16: 2, 64: 2, 256: 2, 744: 2, 11808: 1}
NEW_PILOT_RECORDS_BY_N = {16: 2, 64: 2, 256: 2, 744: 2, 11808: 2}


def benchmark_replicate_limit(next_replicate: int, total_replicates: int) -> int:
    """Permit exactly one new pilot identity after the recovered contiguous prefix."""
    if next_replicate not in (0, 1):
        raise ValueError("benchmark recovery accepts only an empty or one-row historical checkpoint")
    if total_replicates < 1:
        raise ValueError("total replicate count must be positive")
    return min(total_replicates, next_replicate + 1)


def project_runtime_budget(measurements, scenario_counts, *, assignment_replicates=100,
                           elapsed_before_projection=0.0, safety_factor=1.5,
                           overhead_seconds=600, execution_budget_seconds=165*60):
    """Project cumulative historic + benchmark + primary continuation + clean replay."""
    if len(measurements) != 10 or len(scenario_counts) != 5:
        raise ValueError("runtime pilot requires two newly measured scenarios at each of five populations")
    if sum(HISTORICAL_RECORDS_BY_N.values()) != 9 or sum(NEW_PILOT_RECORDS_BY_N.values()) != 10:
        raise ValueError("frozen recovery/pilot accounting constants are inconsistent")
    if elapsed_before_projection < 0 or elapsed_before_projection > execution_budget_seconds:
        raise ValueError("cumulative elapsed time is outside the authorized execution budget")
    primary_remaining_total = clean_replay_total = 0
    primary_work = replay_work = 0.0
    by_n = {}
    for n, scenario_count in scenario_counts.items():
        rows = [row for row in measurements if row["n_units"] == n]
        if len(rows) != 2 or any(row["replicate_count"] != 1 for row in rows):
            raise ValueError(f"runtime pilot requires exactly two newly measured scenarios at N={n}")
        historical = HISTORICAL_RECORDS_BY_N[n]
        new_pilot = NEW_PILOT_RECORDS_BY_N[n]
        total_records = scenario_count * assignment_replicates
        primary_remaining = total_records - historical - new_pilot
        replay_records = total_records
        if primary_remaining < 0:
            raise ValueError("recovered and pilot records exceed the frozen population allocation")
        builder = max(row["builder_seconds"] for row in rows)
        catalog = max(row["scenario_catalog_seconds"] for row in rows)
        setup = max(row["scenario_setup_seconds"] for row in rows)
        replicate = max(row["replicate_seconds"] for row in rows)
        setup_per_run = builder + catalog + scenario_count * setup
        primary_seconds = setup_per_run + primary_remaining * replicate
        replay_seconds = setup_per_run + replay_records * replicate
        primary_work += primary_seconds
        replay_work += replay_seconds
        primary_remaining_total += primary_remaining
        clean_replay_total += replay_records
        by_n[str(n)] = {
            "scenario_count": scenario_count, "historical_records": historical,
            "new_pilot_records": new_pilot, "primary_remaining_records": primary_remaining,
            "clean_replay_records": replay_records, "builder_seconds": builder,
            "scenario_catalog_seconds": catalog, "scenario_setup_seconds_upper": setup,
            "replicate_seconds_upper": replicate,
            "estimated_primary_continuation_seconds": primary_seconds,
            "estimated_clean_replay_seconds": replay_seconds,
        }
    if primary_remaining_total != 7381 or clean_replay_total != 7400:
        raise ValueError("post-pilot identity accounting must be 7,381 primary + 7,400 clean replay")
    projected_additional = overhead_seconds + safety_factor * (primary_work + replay_work)
    projected = elapsed_before_projection + projected_additional
    return {
        "schema": "TGCV-C10S-DIRECT-ZT-RUNTIME-BENCHMARK-001",
        "scope": "CALIBRATION_ONLY_NON_CONFIRMATORY",
        "pilot_records": 10, "new_pilot_records": 10, "historical_recovered_records": 9,
        "records_counted_after_pilot": 19, "pilot_records_included_in_authorized_total": True,
        "authorized_assignment_records": 7400, "remaining_after_pilot": 7381,
        "primary_remaining_records": primary_remaining_total,
        "clean_replay_records": clean_replay_total,
        "assignment_replicates_per_configuration": assignment_replicates,
        "primary_and_clean_replay_included": True,
        "historical_elapsed_seconds": elapsed_before_projection,
        "projected_additional_seconds": projected_additional,
        "safety_factor": safety_factor, "workflow_overhead_reserve_seconds": overhead_seconds,
        "execution_budget_seconds": execution_budget_seconds,
        "projected_total_seconds": projected,
        "projected_total_minutes": projected / 60.0,
        "disposition": "PASS" if projected <= execution_budget_seconds else "BLOCKED_OVER_BUDGET",
        "population_projections": by_n, "measurements": measurements,
    }

def run_calibration(*, out_dir: Path, root_seed_hex: str, issuer_key_hex: str,
                    preflight_audit_path: Path, confirm_calibration: bool,
                    assignment_replicates: int | None = None,
                    checkpoint_dir: Path | None = None, block_size: int = 5,
                    budget_ledger_path: Path | None = None,
                    benchmark_only: bool = False, benchmark_report_path: Path | None = None,
                    budget_seconds: int = 360 * 60):
    if confirm_calibration is not True:
        raise PermissionError("calibration runner requires explicit confirm_calibration=true")
    if benchmark_only:
        raise PermissionError("benchmark-only execution is not part of the DEC-C10-112 reduced calibration scope")
    from c10s_direct_zt_calibration_preflight import verify_calibration_dispatch_eligibility
    supplied_audit = json.loads(preflight_audit_path.read_text(encoding="utf-8"))
    verified_audit = verify_calibration_dispatch_eligibility(supplied_audit)
    started = time.monotonic()
    out_dir.mkdir(parents=True, exist_ok=True)
    plan = default_calibration_design_plan()
    reps = assignment_replicates or plan.assignment_replicates_per_cell
    if reps < 1:
        raise ValueError("assignment replicate count must be positive")
    if block_size < 1:
        raise ValueError("checkpoint block size must be positive")
    checkpoint_root = checkpoint_dir or (out_dir / "checkpoints")
    plan_sha256 = digest(plan)
    root_commitment = hashlib.sha256(bytes.fromhex(root_seed_hex)).hexdigest()
    source_closure_sha256 = verified_audit["source_closure_sha256"]
    audit_sha256 = verified_audit["audit_sha256"]
    root = bytes.fromhex(root_seed_hex)
    issuer_key = bytes.fromhex(issuer_key_hex)
    if len(root) != 32 or len(issuer_key) < 32:
        raise ValueError("root seed must be 32 bytes and synthetic issuer key at least 32 bytes")
    ledger_path = budget_ledger_path or (checkpoint_root.parent / "budget-ledger.json")
    ledger = RunBudgetLedger(ledger_path, source_closure_sha256=source_closure_sha256,
        audit_sha256=audit_sha256, seed_commitment=root_commitment,
        maximum_wall_seconds=budget_seconds)
    ledger_base_elapsed = ledger.elapsed_seconds

    rows_out = []
    scenario_summaries = []
    benchmark_measurements = []
    scenario_counts = {16: 34, 64: 10, 256: 10, 744: 10}
    for n in plan.population_sizes:
        dgp_id = f"DGP-N{n:06d}-001"
        builder_started = time.monotonic()
        native = build_native_direct_zt_experiment_plan(
            n_units=n, root_seed_hex=_derive(root, f"world:{n}"),
            issuer_hmac_key=issuer_key, dgp_replicate_id=dgp_id,
        )
        builder_elapsed = time.monotonic() - builder_started
        # Build the history-mass index once. The previous nested scan was
        # O(N^2) at the largest population (11,808 units).
        qx_mass_by_history = {
            row.history_ref: row.mass for row in native.world.q_x
        }
        qx = {
            unit.unit_id: qx_mass_by_history[unit.d2_baseline.baseline_history_ref]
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
        catalog_started = time.monotonic()
        scenarios = _scenario_set(native, n)
        catalog_elapsed = time.monotonic() - catalog_started
        if benchmark_only:
            pilot_ids = {"DIRECT-ZT-CENTRAL-REFERENCE", "DIRECT-ZT-BOUNDARY-ADVERSE-CONTROLLER"}
            scenarios = tuple(row for row in scenarios if row.scenario_id in pilot_ids)
            if {row.scenario_id for row in scenarios} != pilot_ids:
                raise RuntimeError(f"runtime pilot scenario coverage incomplete at N={n}")
        # Scenario plans at one N share invariant source/roster/structural/Reach layers.
        prepared_chain_cache = {}
        statistical_preflight_cache = {}
        for scenario in scenarios:
            scenario_plan = scenario.plan
            checkpoint = ScenarioCheckpoint(
                checkpoint_root, n=n, scenario_id=scenario.scenario_id,
                scenario_sha256=scenario.scenario_sha256, plan_sha256=plan_sha256,
                seed_commitment=root_commitment, source_closure_sha256=source_closure_sha256,
                audit_sha256=audit_sha256, replicates=reps,
            )
            if benchmark_only and checkpoint.completed:
                raise RuntimeError("runtime pilot checkpoint is already complete; refusing to count historical rows as new measurements")
            if benchmark_only and checkpoint.next_replicate not in (0, 1):
                raise RuntimeError("runtime pilot accepts only the nine one-row migrated checkpoints and the one empty pilot cell")
            benchmark_start_replicate = checkpoint.next_replicate
            if checkpoint.completed:
                scenario_rows = list(checkpoint.rows)
                rows_out.extend(scenario_rows)
                estimates = [r["estimate_theta_t_qx"] for r in scenario_rows if r["estimate_theta_t_qx"] is not None]
                truth = scenario_rows[0]["truth_theta_t_qx"]
                operating = summarize_operating_characteristics(scenario_rows, truth)
                scenario_summaries.append({
                    "scope":"CALIBRATION_ONLY_NON_CONFIRMATORY","n_units":n,
                    "scenario_id":scenario.scenario_id,"scenario_sha256":scenario.scenario_sha256,
                    "truth_theta_t_qx":truth,"assignment_replicates":reps,
                    "cluster_count":scenario_rows[0]["cluster_count"],
                    "effective_cluster_count":scenario_rows[0]["effective_cluster_count"],
                    "hoeffding_radius_95":scenario_rows[0]["hoeffding_radius_95"],
                    "mean_estimate_bias":(sum(estimates)/len(estimates)-truth) if estimates else None,
                    **operating,
                })
                print(json.dumps({"event":"scenario_checkpoint_reused","n":n,
                    "scenario":scenario.scenario_id,"replicates":len(scenario_rows)},sort_keys=True),flush=True)
                continue
            print(json.dumps({"event":"scenario_start","n":n,"scenario":scenario.scenario_id,
                "completed_replicates":checkpoint.next_replicate,"replicates_total":reps},sort_keys=True),flush=True)
            scenario_started = time.monotonic()
            shared_cache_hit = bool(prepared_chain_cache)
            experiment = run_direct_zt_potential_chain(
                scenario_plan,
                prepared_cache=prepared_chain_cache,
                progress_callback=lambda stage: print(json.dumps({
                    "event": "potential_chain_stage", "n": n,
                    "scenario": scenario.scenario_id, "stage": stage,
                    "elapsed_s": round(time.monotonic() - scenario_started, 3),
                }, sort_keys=True), flush=True),
            )
            potential_elapsed = time.monotonic() - scenario_started
            print(json.dumps({"event":"potential_chain_ready","n":n,"scenario":scenario.scenario_id,
                "elapsed_s":round(potential_elapsed,3),
                "shared_preparation_reused":shared_cache_hit},sort_keys=True),flush=True)
            monitor_started = time.monotonic()
            monitor = _monitor(experiment)
            monitor_elapsed = time.monotonic() - monitor_started
            cluster_by_unit = {
                unit_id: cluster.interference_cluster_id
                for cluster in experiment.roster_build.roster.clusters
                for unit_id in cluster.member_service_unit_ids
            }
            stats_started = time.monotonic()
            roster_sha = experiment.roster_build.roster.cluster_roster_sha256
            preflight = statistical_preflight_cache.get(roster_sha)
            if preflight is None:
                preflight = build_direct_zt_statistical_preflight(
                    q_x_mass_by_unit=qx,
                    interference_cluster_id_by_unit=cluster_by_unit,
                    target_radii=plan.target_radii,
                )
                statistical_preflight_cache[roster_sha] = preflight
            stats_elapsed = time.monotonic() - stats_started
            truth = experiment.value_truth.theta_t_truth
            scenario_rows = list(checkpoint.rows)
            replicate_estimates = [row["estimate_theta_t_qx"] for row in scenario_rows]
            covered = sum(bool(row["covered"]) for row in scenario_rows)
            positive = sum(row["ci_lower"] is not None and row["ci_lower"] > 0.0 for row in scenario_rows)
            negative = sum(row["ci_upper"] is not None and row["ci_upper"] < 0.0 for row in scenario_rows)
            indeterminate = sum(row["disposition"] == "MEASUREMENT_INDETERMINATE" for row in scenario_rows)
            block_started = time.monotonic()
            block_elapsed_base = checkpoint.elapsed_seconds
            pilot_assignment_elapsed = pilot_observation_elapsed = pilot_checkpoint_elapsed = 0.0
            replicate_limit = benchmark_replicate_limit(checkpoint.next_replicate, reps) if benchmark_only else reps
            for replicate in range(checkpoint.next_replicate, replicate_limit):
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
                assignment_started = time.monotonic()
                assignments = materialize_direct_zt_assignments(
                    experiment=experiment, randomization_config=randomization,
                    seed_material=assign_seed,
                    issuer_hmac_keys={scenario_plan.issuer_id: scenario_plan.issuer_hmac_key},
                    verification_time=scenario_plan.evidence_as_of,
                )
                assignment_elapsed = time.monotonic() - assignment_started
                observation_seed = _derive(root, f"S3:{n}:{scenario.scenario_id}:{replicate}")
                observation_started = time.monotonic()
                observed = estimate_direct_zt_observed_arm(
                    experiment=experiment, assignments=assignments,
                    monitor_config=monitor, observation_seed_material=observation_seed,
                    weighting_provenance_ref=f"CALIBRATION-ONLY:{rep_id}:QX",
                    observation_bundle_ref=f"CALIBRATION-ONLY:{rep_id}:S3",
                )
                observation_elapsed = time.monotonic() - observation_started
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
                block_elapsed = time.monotonic() - block_started
                accumulated = block_elapsed_base + block_elapsed
                # Persist every replicate so interruption cannot lose a completed identity.
                checkpoint_started = time.monotonic()
                checkpoint.save(scenario_rows, completed=completed_count == reps,
                    last_block=(completed_count + block_size - 1) // block_size,
                    elapsed_seconds=accumulated)
                cumulative_elapsed = ledger_base_elapsed + (time.monotonic() - started)
                ledger.save(cumulative_elapsed)
                checkpoint_elapsed = time.monotonic() - checkpoint_started
                pilot_assignment_elapsed += assignment_elapsed
                pilot_observation_elapsed += observation_elapsed
                pilot_checkpoint_elapsed += checkpoint_elapsed
                if completed_count % block_size == 0 or completed_count == reps:
                    print(json.dumps({"event":"checkpoint","n":n,"scenario":scenario.scenario_id,
                        "replicates_completed":completed_count,"replicates_total":reps,
                        "block_elapsed_s":round(block_elapsed,3),
                        "scenario_elapsed_s":round(accumulated,3),
                        "run_elapsed_s":round(cumulative_elapsed,3),"budget_remaining_s":round(ledger.identity["maximum_wall_seconds"]-cumulative_elapsed,3)},sort_keys=True),flush=True)
                if completed_count % block_size == 0 or completed_count == replicate_limit:
                    block_elapsed_base = accumulated
                    block_started = time.monotonic()
                if cumulative_elapsed >= ledger.identity["maximum_wall_seconds"]:
                    raise TimeoutError("DEC-C10-106 cumulative primary+replay wall-clock budget reached at a durable checkpoint")
            rows_out.extend(scenario_rows)
            if benchmark_only:
                newly_measured = len(scenario_rows) - benchmark_start_replicate
                if newly_measured != 1:
                    raise RuntimeError("runtime pilot must add exactly one new durable assignment record per representative scenario")
                benchmark_measurements.append({
                    "n_units": n, "scenario_id": scenario.scenario_id, "replicate_count": newly_measured,
                    "builder_seconds": builder_elapsed, "scenario_catalog_seconds": catalog_elapsed,
                    "scenario_setup_seconds": potential_elapsed + monitor_elapsed + stats_elapsed,
                    "potential_chain_seconds": potential_elapsed, "monitor_seconds": monitor_elapsed,
                    "statistical_preflight_seconds": stats_elapsed,
                    "assignment_seconds": pilot_assignment_elapsed,
                    "observation_and_estimation_seconds": pilot_observation_elapsed,
                    "checkpoint_and_ledger_seconds": pilot_checkpoint_elapsed,
                    "replicate_seconds": pilot_assignment_elapsed + pilot_observation_elapsed + pilot_checkpoint_elapsed,
                })
                continue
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
                **summarize_operating_characteristics(scenario_rows, truth),
            }
            scenario_summaries.append(summary)
            print(json.dumps({"scenario": scenario.scenario_id, "n": n, "truth": truth,
                              "replicates": reps, "elapsed_s": potential_elapsed}, sort_keys=True),
                  flush=True)
            if time.monotonic() - started > plan.maximum_wall_minutes * 60:
                raise TimeoutError("DEC-C10-106 calibration wall-clock budget exceeded; outputs retained as partial calibration only")


    if benchmark_only:
        if benchmark_report_path is None:
            raise ValueError("benchmark-only mode requires --benchmark-report")
        measured_benchmark_wall = time.monotonic() - started
        ledger.save(ledger_base_elapsed + measured_benchmark_wall)
        report = project_runtime_budget(
            benchmark_measurements, scenario_counts,
            assignment_replicates=reps, elapsed_before_projection=ledger.elapsed_seconds,
            execution_budget_seconds=budget_seconds,
        )
        report.update({
            "pre_dispatch_audit_sha256": audit_sha256,
            "source_closure_sha256": source_closure_sha256,
            "plan_sha256": plan_sha256,
            "runner_source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "root_seed_commitment_sha256": root_commitment,
            "measured_benchmark_wall_seconds": measured_benchmark_wall,
            "workflow_commit": os.environ.get("GITHUB_SHA"),
        })
        benchmark_report_path.parent.mkdir(parents=True, exist_ok=True)
        benchmark_report_path.write_text(json.dumps(report, sort_keys=True, indent=2, allow_nan=False) + "\n", encoding="utf-8")
        print(json.dumps(report, sort_keys=True, indent=2, allow_nan=False), flush=True)
        if report["disposition"] != "PASS":
            raise TimeoutError("runtime projection exceeds the bounded execution budget; stopped after the 10 new pilot records (19 total identities counted) included in the authorized 7,400")
        return report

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
        "statistical_operating_criteria": STATISTICAL_OUTPUT_CONTRACT,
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
    parser.add_argument("--block-size", type=int, default=5)
    parser.add_argument("--budget-ledger", default=None)
    parser.add_argument("--benchmark-only", action="store_true", default=False)
    parser.add_argument("--benchmark-report", default=None)
    parser.add_argument("--budget-minutes", type=int, default=360)
    args = parser.parse_args()
    manifest = run_calibration(
        out_dir=Path(args.out), root_seed_hex=args.root_seed_hex,
        issuer_key_hex=args.issuer_key_hex,
        preflight_audit_path=Path(args.preflight_audit),
        confirm_calibration=args.confirm_calibration,
        assignment_replicates=args.assignment_replicates,
        checkpoint_dir=Path(args.checkpoint_dir) if args.checkpoint_dir else None,
        block_size=args.block_size,
        budget_ledger_path=Path(args.budget_ledger) if args.budget_ledger else None,
        benchmark_only=args.benchmark_only,
        benchmark_report_path=Path(args.benchmark_report) if args.benchmark_report else None,
        budget_seconds=args.budget_minutes * 60,
    )
    print(json.dumps(manifest, sort_keys=True, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
