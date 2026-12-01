"""Bounded non-confirmatory C10-S pipeline performance profile.

Runs exactly one synthetic fixture through the pipeline at N=738. It does not
load the frozen seed bank, decision sidecar, or any confirmatory assignment.
The output is diagnostic only and cannot be used as confirmatory evidence.
"""
from __future__ import annotations

import argparse
import cProfile
import json
import platform
import pstats
import sys
import time
from pathlib import Path

from theta_a_calibration_dgp import ThetaACalibrationDGPFactory


def profile_pipeline(n_units: int) -> dict:
    factory = ThetaACalibrationDGPFactory()
    build_started = time.perf_counter()
    fixture = factory.build_fixture("positive", n_units=n_units)
    build_seconds = time.perf_counter() - build_started

    profiler = cProfile.Profile()
    pipeline_started = time.perf_counter()
    result = profiler.runcall(
        factory.run_pipeline,
        fixture,
        theta_a_confidence_level=0.95,
        theta_a_unit_independence_certified=True,
    )
    pipeline_seconds = time.perf_counter() - pipeline_started

    if len(result.world.units) != n_units:
        raise RuntimeError("profile fixture materialized an unexpected unit count")
    if result.analyzer_result.identification != "IDENTIFIED":
        raise RuntimeError(
            "bounded positive fixture did not reach the expected identified Analyzer path: "
            f"{result.analyzer_result.identification}"
        )
    if not result.evaluator_result.truth_within_bounds:
        raise RuntimeError("bounded positive fixture failed the independent Evaluator truth check")

    stats = pstats.Stats(profiler)
    rows = []
    for (filename, line, function), (primitive_calls, total_calls, self_seconds, cumulative_seconds, _) in stats.stats.items():
        rows.append({
            "function": function,
            "filename": filename,
            "line": line,
            "primitive_calls": primitive_calls,
            "total_calls": total_calls,
            "self_seconds": round(self_seconds, 6),
            "cumulative_seconds": round(cumulative_seconds, 6),
        })
    rows.sort(key=lambda item: item["cumulative_seconds"], reverse=True)

    return {
        "schema": "TGCV-C10S-NONCONFIRMATORY-PERFORMANCE-PROFILE-1",
        "scope": "NONCONFIRMATORY_SINGLE_SYNTHETIC_FIXTURE_TECHNICAL_DIAGNOSTIC",
        "scientific_execution": False,
        "confirmatory_execution": False,
        "frozen_seed_bank_loaded": False,
        "decision_binding_sidecar_loaded": False,
        "confirmatory_seed_assignment_used": False,
        "confirmatory_R_replicates": None,
        "confirmatory_M_worlds": None,
        "n_units": n_units,
        "python": sys.version,
        "platform": platform.platform(),
        "fixture_build_seconds": round(build_seconds, 6),
        "single_pipeline_seconds": round(pipeline_seconds, 6),
        "result": {
            "materialized_units": len(result.world.units),
            "analyzer_identification": result.analyzer_result.identification,
            "evaluator_truth_within_bounds": result.evaluator_result.truth_within_bounds,
            "evaluator_disposition": result.evaluator_result.disposition,
            "theta_a_truth": result.theta_a_truth.theta_a_truth.theta_a_truth,
            "static_component_cache_entries": len(factory._static_component_cache),
        },
        "top_cumulative_functions": rows[:40],
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--n-units", type=int, default=738)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.n_units != 738:
        raise SystemExit("the bounded diagnostic is fixed at N=738; changing N is not permitted")
    report = profile_pipeline(args.n_units)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({
        "scope": report["scope"],
        "n_units": report["n_units"],
        "fixture_build_seconds": report["fixture_build_seconds"],
        "single_pipeline_seconds": report["single_pipeline_seconds"],
        "top_cumulative_functions": report["top_cumulative_functions"][:12],
        "output": str(args.output),
    }, indent=2))


if __name__ == "__main__":
    main()
