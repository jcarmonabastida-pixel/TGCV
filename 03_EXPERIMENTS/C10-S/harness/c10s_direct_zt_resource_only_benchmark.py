"""Resource-only Direct-ZT benchmark.

Builds the authorized synthetic population and the full paired potential-chain
objects in memory for ten representative scenario/population cells. It does
NOT draw assignments, generate observed-arm data, create calibration records,
write checkpoints, or invoke the calibration runner.
"""
from __future__ import annotations

import argparse
import hashlib
import hmac
import json
import os
from pathlib import Path
import platform
import resource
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
from c10s_direct_zt_experiment import run_direct_zt_potential_chain
from c10s_direct_zt_need_pre_z import (
    build_direct_zt_statistical_preflight,
    validate_direct_zt_balanced_factorial_support,
)
from c10s_synthetic_components import digest
from theta_a_interval_observation import (
    IntervalMonitorConfig, IntervalS3Emission, IntervalS3KernelRow,
    interval_truth_sequence, summarize_interval_truth_path,
)

POPULATION_SCENARIOS = {16: 34, 64: 10, 256: 10, 744: 10, 11808: 10}
REPRESENTATIVE_SCENARIO_IDS = (
    "DIRECT-ZT-CENTRAL-REFERENCE",
    "DIRECT-ZT-BOUNDARY-ADVERSE-CONTROLLER",
)


def _derive(root: bytes, label: str) -> str:
    return hmac.new(
        root, ("TGCV-C10S-DIRECT-ZT-CALIBRATION-RUN:" + label).encode(),
        hashlib.sha256,
    ).hexdigest()


def _rss_bytes() -> int:
    # Linux ru_maxrss is KiB; GitHub Actions runner is Ubuntu.
    return int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024)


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
        monitor_id="DIRECT-ZT-RESOURCE-ONLY-S3-DIAGNOSTIC",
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
    by_id = {row.scenario_id: row for row in rows}
    if set(REPRESENTATIVE_SCENARIO_IDS) - set(by_id):
        raise RuntimeError(f"resource benchmark scenario coverage incomplete at N={n}")
    return tuple(by_id[name] for name in REPRESENTATIVE_SCENARIO_IDS)


def build_report(root_seed_hex: str, issuer_key_hex: str) -> dict:
    if len(bytes.fromhex(root_seed_hex)) != 32 or len(bytes.fromhex(issuer_key_hex)) < 32:
        raise ValueError("invalid synthetic root seed or issuer key")
    root, issuer_key = bytes.fromhex(root_seed_hex), bytes.fromhex(issuer_key_hex)
    plan = default_calibration_design_plan()
    started = time.perf_counter()
    measurements = []
    population_summaries = []
    for n in plan.population_sizes:
        builder_started = time.perf_counter()
        native = build_native_direct_zt_experiment_plan(
            n_units=n, root_seed_hex=_derive(root, f"world:{n}"),
            issuer_hmac_key=issuer_key, dgp_replicate_id=f"DGP-N{n:06d}-001",
        )
        builder_seconds = time.perf_counter() - builder_started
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
        catalog_started = time.perf_counter()
        scenarios = _scenario_set(native, n)
        catalog_seconds = time.perf_counter() - catalog_started
        cluster_by_unit = None
        for scenario in scenarios:
            chain_started = time.perf_counter()
            experiment = run_direct_zt_potential_chain(scenario.plan)
            chain_seconds = time.perf_counter() - chain_started
            monitor_started = time.perf_counter()
            monitor = _monitor(experiment)
            monitor_seconds = time.perf_counter() - monitor_started
            if cluster_by_unit is None:
                cluster_by_unit = {
                    unit_id: cluster.interference_cluster_id
                    for cluster in experiment.roster_build.roster.clusters
                    for unit_id in cluster.member_service_unit_ids
                }
            stats_started = time.perf_counter()
            stat = build_direct_zt_statistical_preflight(
                q_x_mass_by_unit=qx,
                interference_cluster_id_by_unit=cluster_by_unit,
                target_radii=plan.target_radii,
            )
            stats_seconds = time.perf_counter() - stats_started
            # Keep paired potential outcomes and event histories live through
            # all measured setup operations, then discard without serialization.
            if not experiment.value_truth or not experiment.event_histories or not monitor.joint_kernel:
                raise RuntimeError("potential-chain in-memory completeness check failed")
            measurements.append({
                "n_units": n,
                "scenario_id": scenario.scenario_id,
                "scenario_sha256": scenario.scenario_sha256,
                "builder_seconds": round(builder_seconds, 6),
                "scenario_catalog_seconds": round(catalog_seconds, 6),
                "potential_chain_seconds": round(chain_seconds, 6),
                "monitor_seconds": round(monitor_seconds, 6),
                "statistical_preflight_seconds": round(stats_seconds, 6),
                "scenario_setup_seconds": round(chain_seconds + monitor_seconds + stats_seconds, 6),
                "cluster_count": stat.cluster_count,
                "effective_cluster_count": stat.effective_cluster_count,
                "hoeffding_radius_95": stat.hoeffding_radius_95,
                "assignment_draws_generated": False,
                "observed_arm_records_generated": False,
                "calibration_records_written": False,
            })
            del experiment, monitor
        population_summaries.append({
            "n_units": n, "scenario_count": POPULATION_SCENARIOS[n],
            "representative_cells_measured": 2,
            "builder_seconds": round(builder_seconds, 6),
            "scenario_catalog_seconds": round(catalog_seconds, 6),
            "max_scenario_setup_seconds": max(
                row["scenario_setup_seconds"] for row in measurements if row["n_units"] == n
            ),
        })
    elapsed = time.perf_counter() - started
    if len(measurements) != 10:
        raise RuntimeError("resource-only benchmark did not measure exactly ten representative cells")
    return {
        "schema": "TGCV-C10S-DIRECT-ZT-RESOURCE-ONLY-BENCHMARK-001",
        "scope": "NON_ASSIGNMENT_RESOURCE_MEASUREMENT_FULL_POTENTIAL_CHAIN_IN_MEMORY",
        "disposition": "MEASURED_SETUP_COMPONENTS_ONLY",
        "plan_sha256": digest(plan),
        "population_scenarios": POPULATION_SCENARIOS,
        "representative_scenario_ids": list(REPRESENTATIVE_SCENARIO_IDS),
        "measurements": measurements,
        "population_summaries": population_summaries,
        "runtime": {
            "elapsed_seconds": round(elapsed, 6),
            "peak_rss_bytes": _rss_bytes(),
            "peak_rss_mib": round(_rss_bytes() / (1024 * 1024), 3),
            "python": sys.version,
            "platform": platform.platform(),
        },
        "side_effect_firewall": {
            "assignment_draws_generated": False,
            "observed_arm_records_generated": False,
            "calibration_replicate_records_generated": False,
            "checkpoints_written": False,
            "budget_ledger_written": False,
            "confirmatory_runner_invoked": False,
            "potential_chain_objects_created_in_memory": True,
            "potential_chain_objects_serialized": False,
            "only_output_written": "single aggregate resource-measurement JSON report",
        },
        "resource_gate_consequence": {
            "dispatch_eligibility": "UNCHANGED_BLOCKED",
            "full_7400_record_wall_time_projection": "NOT_ESTABLISHED",
            "reason": (
                "This approved non-assignment benchmark measures population construction, "
                "scenario setup, paired potential-chain construction, monitoring and statistical "
                "preflight. It deliberately does not measure assignment materialization, observed-arm "
                "estimation or per-record checkpoint/ledger writes; these costs must not be silently "
                "treated as zero or inferred from this report."
            ),
        },
        "workflow_commit": os.environ.get("GITHUB_SHA"),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root-seed-hex", required=True)
    parser.add_argument("--issuer-key-hex", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    report = build_report(args.root_seed_hex, args.issuer_key_hex)
    path = Path(args.output)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(report, sort_keys=True, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps({
        "schema": report["schema"],
        "disposition": report["disposition"],
        "cells_measured": len(report["measurements"]),
        "elapsed_seconds": report["runtime"]["elapsed_seconds"],
        "peak_rss_mib": report["runtime"]["peak_rss_mib"],
        "dispatch_eligibility": report["resource_gate_consequence"]["dispatch_eligibility"],
        "output": str(path),
    }, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
