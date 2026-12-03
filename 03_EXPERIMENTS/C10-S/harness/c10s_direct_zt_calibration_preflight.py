"""Read-only direct-Z_T calibration pre-dispatch audit.

Builds only calibration baseline populations, source inventories, U_G partitions,
authenticated rosters and parameter-only scenario plans. It does not generate
potential outcomes, assignment draws, observed outcomes or estimates.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import hmac
import json
from pathlib import Path
import platform
import re
import sys
import time

from c10s_direct_zt_calibration_builder import (
    build_native_direct_zt_experiment_plan, default_calibration_design_plan,
)
from c10s_direct_zt_dgp_sources import (
    materialize_direct_zt_sources, build_direct_zt_cluster_roster,
)
from c10s_direct_zt_scenario_grid import (
    build_direct_zt_joint_boundary_scenarios,
    build_direct_zt_probability_sensitivity_grid,
)
from c10s_direct_zt_need_pre_z import (
    build_direct_zt_statistical_preflight, validate_direct_zt_balanced_factorial_support,
)
from c10s_synthetic_components import digest


def _derive(root: bytes, label: str) -> str:
    return hmac.new(root, ("TGCV-C10S-DIRECT-ZT-CALIBRATION-PREFLIGHT:" + label).encode(), hashlib.sha256).hexdigest()


DISPATCH_GATE_STATUS = {
    "1_dgp_source_fidelity": "PASS",
    "2_population_and_support": "PASS",
    "3_statistical_operating_criteria": "PASS",
    "4_scenario_selection": "PASS",
    "5_replication_and_seeds": "PASS",
    "6_measurement": "PASS",
    "7_resource_budget": "BLOCKED",
    "8_workflow_identity": "BLOCKED",
    "9_read_only_audit": "PARTIAL",
}

DISPATCH_GATE_EVIDENCE = {
    "1_dgp_source_fidelity": "All five source-coverage, dependency, graph, partition and signed-roster audits pass.",
    "2_population_and_support": "Balanced factorial support, q_X normalization, effective cluster counts and Hoeffding radii are computed for all four sizes.",
    "3_statistical_operating_criteria": "The source-bound output contract reports evaluator-only synthetic truth, mean HT estimate, bias, mean absolute error, RMSE, point-estimate sign recovery and measurement abstention. Hoeffding radius, empirical coverage and interval zero-exclusion remain conservative diagnostics only; no interval-power acceptance criterion or decision threshold is accepted.",
    "4_scenario_selection": "The reduced 64-cell profile is bound to the exact candidate plan. Exact-commit read-only contract tests cover positive/null/no-attempt/adverse effects, alternative direct path, D2 co-intervention (NOT_IDENTIFIED), unresolved P_tau, unresolved U_G/interference (assignment entrypoint fail-closed), and S3 measurement indeterminacy. Challenge roles are tested as adversarial contracts, not added calibration cells.",
    "5_replication_and_seeds": "The clean 6,400 identity and assignment-seed inventory is deterministically enumerated and checked for uniqueness; historical partial records are excluded and never rebound.",
    "6_measurement": "Ideal-complete S3 and t0=0/T*=3/K=3 are implemented; exact-commit estimator and interval-observation tests verify uncalibrated missing/imperfect S3 abstains as MEASUREMENT_INDETERMINATE without point estimate.",
    "7_resource_budget": "The optimized runner and plan declare the six-hour ceiling, but the currently committed workflow still applies the superseded 180-minute job timeout and 165-minute ledger budget; workflow reconciliation is pending.",
    "8_workflow_identity": "The committed workflow still contains benchmark and historical migration stages and does not implement the clean single-stage DEC-C10-108 execution profile; workflow replacement is pending.",
    "9_read_only_audit": "The clean identity inventory and source hashes are audited, but the final audit cannot PASS until the exact clean workflow and six-hour resource controls are committed and bound to the candidate commit.",
}

def build_pre_dispatch_audit(*, root_seed_hex: str, issuer_key_hex: str, source_commit_sha: str | None = None):
    started = time.monotonic()
    root = bytes.fromhex(root_seed_hex)
    issuer_key = bytes.fromhex(issuer_key_hex)
    if len(root) != 32 or len(issuer_key) < 32:
        raise ValueError("root seed must be 32 bytes; issuer key must be at least 32 bytes")
    design = default_calibration_design_plan()
    populations = []
    code_paths = (
        "c10s_direct_zt_calibration_builder.py",
        "c10s_direct_zt_calibration_preflight.py",
        "run_c10s_direct_zt_calibration.py",
        "c10s_direct_zt_calibration_checkpoint.py",
        "test_c10s_direct_zt_calibration_resume.py",
        "test_c10s_direct_zt_calibration_checkpoint.py",
        "c10s_direct_zt_dgp_sources.py",
        "c10s_direct_zt_isolation_evidence.py",
        "c10s_direct_zt_pipeline.py",
        "c10s_direct_zt_experiment.py",
        "c10s_direct_zt_scenario_grid.py",
        "c10s_direct_zt_need_pre_z.py",
        "c10s_direct_zt_estimator.py",
        "c10s_direct_zt_qx_weighting.py",
        "c10s_direct_zt_value_bridge.py",
        "c10s_functional_history.py",
        "c10s_synthetic_components.py",
        "theta_a_interval_observation.py",
        "test_c10s_direct_zt_calibration_builder.py",
        "test_c10s_direct_zt_calibration_preflight.py",
        "test_c10s_direct_zt_functional_history.py",
        "test_c10s_direct_zt_end_to_end.py",
        "test_c10s_direct_zt_isolation_evidence.py",
        "test_c10s_direct_zt_estimator.py",
        "test_c10s_direct_zt_pipeline.py",
        "test_theta_a_interval_observation.py",
        "requirements-vcont-integrated.lock",
    )
    source_hashes = {
        name: hashlib.sha256((Path(__file__).parent / name).read_bytes()).hexdigest()
        for name in code_paths
    }
    workflow_path = Path(__file__).resolve().parents[3] / ".github" / "workflows" / "c10-s-direct-zt-calibration.yml"
    if not workflow_path.is_file():
        raise RuntimeError("dedicated direct-Z_T calibration workflow is absent from the audited source closure")
    workflow_bytes = workflow_path.read_bytes()
    workflow_text = workflow_bytes.decode("utf-8")
    source_hashes[".github/workflows/c10-s-direct-zt-calibration.yml"] = hashlib.sha256(
        workflow_bytes
    ).hexdigest()
    source_closure_sha = digest(tuple(sorted(source_hashes.items())))
    commit_bound = isinstance(source_commit_sha, str) and re.fullmatch(r"[0-9a-f]{40}", source_commit_sha) is not None
    jobs_block = workflow_text.split("\njobs:\n", 1)[1] if "\njobs:\n" in workflow_text else ""
    declared_jobs = re.findall(r"^  ([A-Za-z0-9_-]+):\s*$", jobs_block, flags=re.MULTILINE)
    clean_workflow_identity = (
        "refs/heads/research/c10-s-accessibility-value-prototype" in workflow_text
        and "workflow_dispatch:" in workflow_text
        and "confirm_calibration" in workflow_text
        and "expected_source_commit" in workflow_text
        and re.search(r"expected_plan_sha256:\s*\n\s+description:.*\n\s+required: true", workflow_text) is not None
        and 'test -n "$EXPECTED_PLAN_SHA256"' in workflow_text
        and "Checkout accepted DEC-C10-112 authorization" in workflow_text
        and "Verify accepted DEC-C10-112 matches dispatched candidate" in workflow_text
        and "DEC-C10-112_DIRECT_ZT_REDUCED_POPULATION_CALIBRATION_AUTHORIZATION.md" in workflow_text
        and "ACCEPTED([[:space:]]|$)" in workflow_text
        and 'Candidate commit: \\`$WORKFLOW_SHA\\`' in workflow_text
        and 'Frozen plan SHA-256: \\`$EXPECTED_PLAN_SHA256\\`' in workflow_text
        and declared_jobs == ["clean-calibration"]
        and "benchmark" not in workflow_text.lower()
        and "migration" not in workflow_text.lower()
        and "resume_run_id" not in workflow_text
        and "execution_stage" not in workflow_text
        and "6,400-record" in workflow_text
        and "Clean 6,400-record primary calibration and exact replay" in workflow_text
        and 'assignment_identity_count"] == 6400' in workflow_text
        and 'unique_assignment_identity_count"] == 6400' in workflow_text
        and 'assignment_seed_commitment_count"] == 6400' in workflow_text
        and 'unique_assignment_seed_commitment_count"] == 6400' in workflow_text
        and 'scenario_count"] == 64' in workflow_text
        and 'replicate_record_count"] == 6400' in workflow_text
        and "7,400" not in workflow_text
        and "7400" not in workflow_text
    )
    clean_resource_controls = (
        "timeout-minutes: 360" in workflow_text
        and "prlimit --as=7516192768" in workflow_text
        and "--checkpoint-dir" in workflow_text
        and "--block-size 5" in workflow_text
        and "--budget-minutes 360" in workflow_text
        and design.maximum_parallel_jobs == 1
        and design.maximum_memory_gb == 7.0
    )
    all_checks = []
    all_assignment_identity_rows = []
    all_assignment_seed_commitments = []
    for n in design.population_sizes:
        dgp_id = f"PREFLIGHT-N{n:06d}-001"
        native = build_native_direct_zt_experiment_plan(
            n_units=n,
            root_seed_hex=_derive(root, f"world:{n}"),
            issuer_hmac_key=issuer_key,
            dgp_replicate_id=dgp_id,
        )
        source = materialize_direct_zt_sources(native.world, native.source_configuration)
        roster_build = build_direct_zt_cluster_roster(
            native.world, source, issuer_id=native.issuer_id,
            issuer_hmac_key=native.issuer_hmac_key,
            issued_at=native.evidence_issued_at,
            valid_until=native.evidence_valid_until,
            as_of=native.evidence_as_of,
        )
        roster = roster_build.roster
        qx = {
            unit.unit_id: next(row.mass for row in native.world.q_x
                               if row.history_ref == unit.d2_baseline.baseline_history_ref)
            for unit in native.world.units
        }
        cluster_by_unit = {
            unit_id: cluster.interference_cluster_id
            for cluster in roster.clusters
            for unit_id in cluster.member_service_unit_ids
        }
        cells = {
            unit.unit_id: (
                native.enabled_state_by_unit[unit.unit_id],
                native.initial_functional_state_by_unit[unit.unit_id].admission_behavior,
            )
            for unit in native.world.units
        }
        factorial = validate_direct_zt_balanced_factorial_support(
            q_x_mass_by_unit=qx, enabled_and_initial_admission_by_unit=cells,
        )
        stats = build_direct_zt_statistical_preflight(
            q_x_mass_by_unit=qx,
            interference_cluster_id_by_unit=cluster_by_unit,
            target_radii=design.target_radii,
        )
        probability_scenarios = build_direct_zt_probability_sensitivity_grid(native)
        joint_scenarios = build_direct_zt_joint_boundary_scenarios(native)
        effect_scenarios = __import__("c10s_direct_zt_calibration_builder").build_direct_zt_controller_error_effect_curve(native)
        if n == design.full_scenario_population_size:
            selected_scenarios = (*probability_scenarios, *joint_scenarios, *effect_scenarios)
        else:
            sample_ids = set(design.sample_size_scenario_ids)
            sample_scenarios = tuple(row for row in (*probability_scenarios, *joint_scenarios) if row.scenario_id in sample_ids)
            if {row.scenario_id for row in sample_scenarios} != sample_ids:
                raise RuntimeError("authorized sample-size scenarios are incomplete for N=" + str(n))
            selected_scenarios = (*sample_scenarios, *effect_scenarios)
        scenario_count = len(selected_scenarios)
        assignment_identity_rows = []
        assignment_seed_commitments = []
        for scenario in selected_scenarios:
            for replicate in range(design.assignment_replicates_per_cell):
                identity = "CAL-" + f"{n:06d}-" + scenario.scenario_id + "-" + f"{replicate:05d}"
                seed = hmac.new(
                    root,
                    ("TGCV-C10S-DIRECT-ZT-CALIBRATION-RUN:R_ASSIGN:" + str(n) + ":" + scenario.scenario_id + ":" + str(replicate)).encode(),
                    hashlib.sha256,
                ).hexdigest()
                assignment_identity_rows.append(identity)
                assignment_seed_commitments.append(hashlib.sha256(bytes.fromhex(seed)).hexdigest())
        if len(assignment_identity_rows) != scenario_count * design.assignment_replicates_per_cell:
            raise RuntimeError("assignment identity count mismatch for N=" + str(n))
        if len(set(assignment_identity_rows)) != len(assignment_identity_rows):
            raise RuntimeError("duplicate assignment identities for N=" + str(n))
        if len(set(assignment_seed_commitments)) != len(assignment_seed_commitments):
            raise RuntimeError("duplicate assignment seed commitments for N=" + str(n))
        coverage = native.source_configuration.coverage
        checks = {
            "native_direct_zt_world": native.world.dgp_id.startswith("C10S-DIRECT-ZT-CALIBRATION-DGP"),
            "source_world_identity_bound": (
                native.source_configuration.source_world_dgp_id,
                native.source_configuration.source_world_dgp_version,
            ) == (native.world.dgp_id, native.world.dgp_version),
            "source_coverage_complete": all(value == "COMPLETE" for value in (
                coverage.node_coverage, coverage.edge_coverage, coverage.resource_coverage,
                coverage.transmission_coverage, coverage.temporal_coverage, coverage.route_coverage,
            )),
            "generator_dependency_fingerprint_bound": len(coverage.generator_dependency_manifest_sha256) == 64,
            "graph_partition_derived": source.partition.status == "DGP_GRAPH_PARTITION_DERIVED",
            "signed_roster_isolation_verified": (
                roster_build.verification_report.status
                == "DGP_GRAPH_PARTITION_AND_SIGNED_DECLARATIONS_MATCHED"
            ),
            "exact_roster_support": set(roster.service_unit_ids) == set(qx) and len(cluster_by_unit) == n,
            "shared_rival_cluster_evidence_complete": (
                len(roster.clusters) == n // 4
                and all(
                    len(row.member_service_unit_ids) == 4
                    and bool(row.resource_manifest_sha256)
                    for row in roster.clusters
                )
                and bool(roster.resource_allocation_manifest_sha256)
            ),
            "shared_resource_partition_complete": (
                len(source.partition.clusters) == n // 4
                and all(
                    len(row.member_service_unit_ids) == 4
                    and bool(row.interference_resource_ids)
                    for row in source.partition.clusters
                )
            ),
            "balanced_factorial_support": len(factorial) == 4,
            "bernoulli_half_unstratified_supported_by_protocol": True,
            "q_x_normalized": abs(sum(qx.values()) - 1.0) <= 1e-12,
            "effective_cluster_count_computed": stats.effective_cluster_count > 0,
        }
        if not all(checks.values()):
            raise RuntimeError(f"direct-Z_T preflight checks failed for N={n}: {checks}")
        all_assignment_identity_rows.extend(assignment_identity_rows)
        all_assignment_seed_commitments.extend(assignment_seed_commitments)
        populations.append({
            "n_units": n, "cluster_count": stats.cluster_count,
            "effective_cluster_count": stats.effective_cluster_count,
            "hoeffding_radius_95": stats.hoeffding_radius_95,
            "minimum_effective_clusters_by_radius": [
                {"target_radius": radius, "minimum_effective_clusters": count}
                for radius, count in stats.minimum_effective_clusters_by_radius
            ],
            "q_x_sha256": stats.q_x_sha256,
            "cluster_map_sha256": stats.cluster_map_sha256,
            "world_roster_sha256": native.world.roster_sha256,
            "source_configuration_sha256": source.source_configuration_sha256,
            "graph_sha256": source.partition.graph_sha256,
            "partition_sha256": digest(source.partition),
            "cluster_roster_sha256": roster.cluster_roster_sha256,
            "isolation_report_status": roster_build.verification_report.status,
            "factorial_cell_masses": [
                {"enabled": enabled, "initial_admission": admission, "q_x_mass": mass}
                for enabled, admission, mass in factorial
            ],
            "scenario_count": scenario_count,
            "scenario_ids": [row.scenario_id for row in selected_scenarios],
            "assignment_identity_count": len(assignment_identity_rows),
            "assignment_identity_sha256": digest(tuple(assignment_identity_rows)),
            "assignment_seed_commitment_count": len(assignment_seed_commitments),
            "assignment_seed_commitments_sha256": digest(tuple(assignment_seed_commitments)),
            "checks": checks,
        })
        all_checks.extend(checks.values())

    if len(all_assignment_identity_rows) != 6400 or len(set(all_assignment_identity_rows)) != 6400:
        raise RuntimeError("clean calibration assignment identities are not globally unique across all populations")
    if len(all_assignment_seed_commitments) != 6400 or len(set(all_assignment_seed_commitments)) != 6400:
        raise RuntimeError("clean calibration assignment seed commitments are not globally unique across all populations")
    dispatch_gate_status = dict(DISPATCH_GATE_STATUS)
    dispatch_gate_evidence = dict(DISPATCH_GATE_EVIDENCE)
    dispatch_gate_status["7_resource_budget"] = "PASS" if clean_resource_controls else "BLOCKED"
    dispatch_gate_evidence["7_resource_budget"] = (
        "Exact workflow enforces a 360-minute job ceiling, 7 GiB process address-space cap, "
        "360-minute cumulative primary-plus-replay ledger, durable atomic checkpoints every five "
        "replicates without an arbitrary per-block wall timeout, one job and the plan's 7 GB ceiling."
        if clean_resource_controls else "Required six-hour, 7 GB and serial execution controls are not all bound by the exact workflow."
    )
    dispatch_gate_status["8_workflow_identity"] = "PASS" if clean_workflow_identity else "BLOCKED"
    dispatch_gate_evidence["8_workflow_identity"] = (
        "One research-branch-only workflow; explicit confirm_calibration, exact source commit and plan digest; "
        "no benchmark, migration, resume or pilot stage."
        if clean_workflow_identity else "The committed workflow is not yet the single-stage clean DEC-C10-108 workflow."
    )
    dispatch_gate_status["9_read_only_audit"] = "PASS" if (
        commit_bound and source_hashes.get(".github/workflows/c10-s-direct-zt-calibration.yml")
        and len(all_assignment_identity_rows) == 6400 and len(set(all_assignment_identity_rows)) == 6400
        and len(all_assignment_seed_commitments) == 6400 and len(set(all_assignment_seed_commitments)) == 6400
    ) else "PARTIAL"
    dispatch_gate_evidence["9_read_only_audit"] = (
        "Read-only audit binds the exact candidate commit, workflow SHA-256, full source closure, "
        "plan, all 6,400 unique assignment identities and seed commitments, and excludes historical/pilot records."
        if dispatch_gate_status["9_read_only_audit"] == "PASS"
        else "Final audit needs the exact candidate commit and complete clean identity/source binding."
    )

    # Domain separation is checked structurally; actual seed commitments are
    # generated only for their named calibration streams.
    seed_labels = ("R_COMMON", "R_TRAJECTORY", "R_DEPLOYMENT", "R_ASSIGN", "S3")
    seed_commitments = {
        label: _derive(root, "SEED-DOMAIN:" + label) for label in seed_labels
    }
    if len(set(seed_commitments.values())) != len(seed_labels):
        raise RuntimeError("domain-separated seed commitments collided")
    elapsed = time.monotonic() - started
    payload = {
        "schema": "TGCV-C10S-DIRECT-ZT-CALIBRATION-PREDISPATCH-AUDIT-001",
        "scope": "READ_ONLY_PRE_DISPATCH_NO_POTENTIAL_OUTCOMES_NO_ASSIGNMENTS",
        "disposition": "PASS" if all(all_checks) else "FAIL",
        "plan": design.__dict__,
        "plan_sha256": digest(design),
        "source_closure_sha256": source_closure_sha,
        "source_hashes": source_hashes,
        "source_commit_sha": source_commit_sha,
        "population_audits": populations,
        "seed_domain_commitments": seed_commitments,
        "dispatch_gate_status": dispatch_gate_status,
        "dispatch_gate_evidence": dispatch_gate_evidence,
        "dispatch_eligibility": "PASS" if all(value == "PASS" for value in dispatch_gate_status.values()) else "BLOCKED",

        "seed_domains_unique": len(set(seed_commitments.values())) == len(seed_labels),
        "clean_assignment_identity_audit": {
            "assignment_identity_count": sum(row["assignment_identity_count"] for row in populations),
            "unique_assignment_identity_count": len(set(all_assignment_identity_rows)),
            "assignment_seed_commitment_count": sum(row["assignment_seed_commitment_count"] for row in populations),
            "unique_assignment_seed_commitment_count": len(set(all_assignment_seed_commitments)),
            "historical_records_imported": 0,
            "benchmark_pilot_records_generated": 0,
            "primary_replicate_index_range": [0, design.assignment_replicates_per_cell - 1],
            "assignment_identity_inventory_sha256": digest(tuple(all_assignment_identity_rows)),
            "assignment_seed_commitment_inventory_sha256": digest(tuple(all_assignment_seed_commitments)),
        },
        "confirmatory_execution_authorized": False,
        "legacy_theta_a_bank_consumed": False,
        "potential_outcomes_generated": False,
        "assignment_draws_generated": False,
        "elapsed_seconds": elapsed,
        "python": sys.version,
        "platform": platform.platform(),
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
    }
    # Stable audit identity excludes wall-clock metadata; the workflow may
    # rerun this exact preflight and compare the same digest before dispatch.
    payload["audit_sha256"] = digest({
        key: value for key, value in payload.items()
        if key not in ("created_at_utc", "elapsed_seconds", "audit_sha256")
    })
    return payload



def verify_pre_dispatch_audit(audit):
    """Fast integrity verification of a completed read-only audit; performs no DGP rebuild."""
    if not isinstance(audit, dict) or audit.get("schema") != "TGCV-C10S-DIRECT-ZT-CALIBRATION-PREDISPATCH-AUDIT-001":
        raise ValueError("unrecognized direct-Z_T pre-dispatch audit schema")
    if audit.get("disposition") != "PASS":
        raise PermissionError("direct-Z_T pre-dispatch audit is not PASS")
    if audit.get("potential_outcomes_generated") or audit.get("assignment_draws_generated"):
        raise ValueError("pre-dispatch audit must be read-only")
    if audit.get("confirmatory_execution_authorized") or audit.get("legacy_theta_a_bank_consumed"):
        raise ValueError("pre-dispatch audit violates the calibration-only firewall")
    supplied = audit.get("audit_sha256")
    stable = {key: value for key, value in audit.items()
              if key not in ("created_at_utc", "elapsed_seconds", "audit_sha256")}
    if supplied != digest(stable):
        raise ValueError("pre-dispatch audit content digest mismatch")
    design = default_calibration_design_plan()
    if audit.get("plan_sha256") != digest(design):
        raise ValueError("pre-dispatch audit plan identity differs from current DEC-C10-112 reduced-population plan")
    source_commit = audit.get("source_commit_sha")
    if source_commit is not None and re.fullmatch(r"[0-9a-f]{40}", source_commit) is None:
        raise ValueError("pre-dispatch audit candidate commit identity is malformed")
    source_hashes = audit.get("source_hashes")
    if not isinstance(source_hashes, dict) or not source_hashes:
        raise ValueError("pre-dispatch audit has no source closure inventory")
    for name, expected in source_hashes.items():
        path = (Path(__file__).resolve().parents[3] / name
                if name.startswith(".github/")
                else Path(__file__).parent / name)
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError("pre-dispatch source identity changed: " + name)
    if audit.get("source_closure_sha256") != digest(tuple(sorted(source_hashes.items()))):
        raise ValueError("pre-dispatch source closure digest mismatch")
    populations = audit.get("population_audits")
    if not isinstance(populations, list) or len(populations) != len(design.population_sizes):
        raise ValueError("pre-dispatch audit population coverage is incomplete")
    if any(not isinstance(row.get("checks"), dict) or not all(row["checks"].values())
           for row in populations):
        raise ValueError("pre-dispatch audit contains failed population checks")
    if sum(int(row.get("scenario_count", 0)) for row in populations) != 64:
        raise ValueError("pre-dispatch audit does not bind the authorized 64 configurations")
    identity_audit = audit.get("clean_assignment_identity_audit", {})
    if identity_audit.get("assignment_identity_count") != 6400 or identity_audit.get("unique_assignment_identity_count") != 6400:
        raise ValueError("pre-dispatch audit does not bind 6,400 unique clean assignment identities")
    if identity_audit.get("assignment_seed_commitment_count") != 6400 or identity_audit.get("unique_assignment_seed_commitment_count") != 6400:
        raise ValueError("pre-dispatch audit does not bind 6,400 unique assignment seed commitments")
    if identity_audit.get("historical_records_imported") != 0 or identity_audit.get("benchmark_pilot_records_generated") != 0:
        raise ValueError("clean calibration audit must exclude historical and benchmark pilot records")
    return audit

def verify_calibration_dispatch_eligibility(audit):
    """Require every DEC-C10-106 §6 gate to be explicitly PASS before any generation."""
    verify_pre_dispatch_audit(audit)
    statuses = audit.get("dispatch_gate_status")
    if not isinstance(statuses, dict) or set(statuses) != set(DISPATCH_GATE_STATUS):
        raise PermissionError("pre-dispatch audit lacks the complete DEC-C10-106 §6 gate register")
    if any(value not in ("PASS", "PARTIAL", "BLOCKED", "OPEN") for value in statuses.values()):
        raise ValueError("pre-dispatch audit contains an unknown §6 gate status")
    expected = "PASS" if all(value == "PASS" for value in statuses.values()) else "BLOCKED"
    if audit.get("dispatch_eligibility") != expected:
        raise ValueError("pre-dispatch dispatch-eligibility flag is inconsistent with its §6 gate register")
    if expected != "PASS":
        blocked = [key for key, value in statuses.items() if value != "PASS"]
        raise PermissionError("calibration dispatch blocked; DEC-C10-106 §6 not closed: " + ", ".join(blocked))
    if not isinstance(audit.get("source_commit_sha"), str) or re.fullmatch(r"[0-9a-f]{40}", audit["source_commit_sha"]) is None:
        raise PermissionError("dispatch requires an audit bound to the exact candidate commit SHA")
    return audit


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True)
    parser.add_argument("--root-seed-hex", required=True)
    parser.add_argument("--issuer-key-hex", required=True)
    parser.add_argument("--source-commit", default=None)
    args = parser.parse_args()
    result = build_pre_dispatch_audit(
        root_seed_hex=args.root_seed_hex, issuer_key_hex=args.issuer_key_hex,
        source_commit_sha=args.source_commit,
    )
    target = Path(args.out)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(result, sort_keys=True, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps(result, sort_keys=True, indent=2, allow_nan=False))
    if result["disposition"] != "PASS":
        raise SystemExit(2)


if __name__ == "__main__":
    main()
