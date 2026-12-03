"""Read-only recomputation of the nine historical Direct-ZT checkpoint identities.

This script rebuilds baseline worlds, source graphs, partitions, authenticated
rosters, scenario specifications and parameterization manifests. It never calls
the potential-outcome chain, assignment materializer, or observation estimator.
"""
from __future__ import annotations
import argparse, hashlib, hmac, json, os
from pathlib import Path

from c10s_direct_zt_calibration_builder import build_native_direct_zt_experiment_plan, default_calibration_design_plan
from c10s_direct_zt_scenario_grid import build_direct_zt_joint_boundary_scenarios, build_direct_zt_probability_sensitivity_grid
from c10s_direct_zt_dgp_sources import materialize_direct_zt_sources, build_direct_zt_cluster_roster
from c10s_direct_zt_need_pre_z import build_direct_zt_need_pre_z_census, build_direct_zt_statistical_preflight
from c10s_direct_zt_experiment import build_direct_zt_dgp_parameterization_manifest
from c10s_synthetic_components import digest
from c10s_direct_zt_calibration_checkpoint import canonical_sha

EXPECTED_RUN = 46934444309
EXPECTED_OLD_COMMIT = "1f3bed8fdd38134d3c1b4f9aa45c288f8ac54e7c"
EXPECTED_SOURCE_CLOSURE = "59d9c5747e4e7bf82813106f1b0c26bd09878f540c9c34e632cd4eb08b2d8d27"
EXPECTED_AUDIT_SHA = "2e949e4789c5c80a03a88eadd030e6469ab841981ea6ecb681139a7d58a887f0"
EXPECTED_PLAN_SHA = "6abbe996220e364e2ffe44a2ed8aba8bf0b0d90c648f50864b7014cadaafc204"
EXPECTED = {
  16: {"DIRECT-ZT-CENTRAL-REFERENCE", "DIRECT-ZT-BOUNDARY-ADVERSE-CONTROLLER"},
  64: {"DIRECT-ZT-CENTRAL-REFERENCE", "DIRECT-ZT-BOUNDARY-ADVERSE-CONTROLLER"},
  256: {"DIRECT-ZT-CENTRAL-REFERENCE", "DIRECT-ZT-BOUNDARY-ADVERSE-CONTROLLER"},
  744: {"DIRECT-ZT-CENTRAL-REFERENCE", "DIRECT-ZT-BOUNDARY-ADVERSE-CONTROLLER"},
  11808: {"DIRECT-ZT-CENTRAL-REFERENCE"},
}

def derive(root, label):
    return hmac.new(root, ("TGCV-C10S-DIRECT-ZT-CALIBRATION-RUN:" + label).encode(), hashlib.sha256).hexdigest()

def scenario_set(base, n):
    grid = build_direct_zt_probability_sensitivity_grid(base)
    boundary = build_direct_zt_joint_boundary_scenarios(base)
    if n == 16:
        rows = grid + boundary
    else:
        selected = set(default_calibration_design_plan().sample_size_scenario_ids)
        rows = tuple(x for x in grid + boundary if x.scenario_id in selected)
    return {x.scenario_id: x for x in rows}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--artifact-dir", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--implementation", required=True)
    args = ap.parse_args()

    root = bytes.fromhex(os.environ["CALIBRATION_ROOT_SEED_HEX"])
    issuer_key = bytes.fromhex(os.environ["CALIBRATION_ISSUER_KEY_HEX"])
    if len(root) != 32 or len(issuer_key) < 32:
        raise SystemExit("invalid fixed synthetic calibration key material")

    pre = json.loads((args.artifact_dir / "direct-zt-preflight.json").read_text())
    if (pre["disposition"] != "PASS" or pre["assignment_draws_generated"]
        or pre["potential_outcomes_generated"] or pre["confirmatory_execution_authorized"]):
        raise SystemExit("historical preflight state is not the expected read-only PASS")
    if (pre["plan_sha256"], pre["audit_sha256"], pre["source_closure_sha256"]) != (
        EXPECTED_PLAN_SHA, EXPECTED_AUDIT_SHA, EXPECTED_SOURCE_CLOSURE
    ):
        raise SystemExit("historical preflight identity mismatch")
    plan = default_calibration_design_plan()
    if digest(plan) != EXPECTED_PLAN_SHA:
        raise SystemExit("frozen plan digest does not reproduce")

    checkpoint_paths = sorted(args.artifact_dir.glob("direct-zt-primary/checkpoints/N*/*.checkpoint.json"))
    if len(checkpoint_paths) != 9:
        raise SystemExit(f"expected 9 checkpoint files; found {len(checkpoint_paths)}")
    root_commit = hashlib.sha256(root).hexdigest()
    rows_by_n = {}
    seen = set()
    record_audits = []

    for cp_path in checkpoint_paths:
        cp = json.loads(cp_path.read_text())
        supplied = cp.pop("checkpoint_sha256", None)
        if supplied != canonical_sha(cp):
            raise SystemExit(f"checkpoint hash mismatch: {cp_path.name}")
        ident = cp["identity"]
        if (ident["root_seed_commitment_sha256"] != root_commit
            or ident["plan_sha256"] != EXPECTED_PLAN_SHA
            or ident["audit_sha256"] != EXPECTED_AUDIT_SHA
            or ident["source_closure_sha256"] != EXPECTED_SOURCE_CLOSURE
            or ident["assignment_replicates"] != 100):
            raise SystemExit(f"checkpoint governing identity mismatch: {cp_path.name}")
        if cp["completed"] is not False or len(cp["rows"]) != 1:
            raise SystemExit(f"checkpoint is not a one-row incomplete partial: {cp_path.name}")
        row = cp["rows"][0]
        n, sid = row["n_units"], row["scenario_id"]
        aid = f"CAL-{n:06d}-{sid}-00000"
        if row["assignment_replicate_id"] != aid or aid in seen:
            raise SystemExit(f"assignment identity mismatch or duplicate: {aid}")
        seen.add(aid)
        seed = derive(root, f"R_ASSIGN:{n}:{sid}:0")
        seed_commit = hashlib.sha256(bytes.fromhex(seed)).hexdigest()
        if seed_commit != row["seed_commitment_sha256"]:
            raise SystemExit(f"assignment seed commitment mismatch: {aid}")
        if ident["scenario_sha256"] != row["scenario_sha256"]:
            raise SystemExit(f"checkpoint/row scenario digest mismatch: {aid}")
        if n not in EXPECTED or sid not in EXPECTED[n]:
            raise SystemExit(f"configuration is outside frozen plan: {aid}")
        rows_by_n.setdefault(n, {})[sid] = (ident, row)
        record_audits.append({"assignment_replicate_id": aid, "seed_commitment_verified": True})

    if len(seen) != 9:
        raise SystemExit("nine unique assignment identities not established")

    population_audits = []
    for n in sorted(EXPECTED):
        if set(rows_by_n.get(n, {})) != EXPECTED[n]:
            raise SystemExit(f"wrong scenario coverage at N={n}")
        dgp_id = f"DGP-N{n:06d}-001"
        native = build_native_direct_zt_experiment_plan(
            n_units=n, root_seed_hex=derive(root, f"world:{n}"),
            issuer_hmac_key=issuer_key, dgp_replicate_id=dgp_id,
        )
        package_map = {
            x.service_unit_id: (x.package_id, x.package_version)
            for x in native.source_configuration.unit_sources
        }
        census = build_direct_zt_need_pre_z_census(
            census_id=f"{native.design.design_id}:NEED-PREZ-CENSUS",
            census_version=native.design.design_version,
            stipulations=native.need_pre_z_stipulations,
            package_by_service_unit=package_map,
            randomization_at=native.source_configuration.randomization_at,
        )
        material = materialize_direct_zt_sources(native.world, native.source_configuration)
        roster_build = build_direct_zt_cluster_roster(
            native.world, material, issuer_id=native.issuer_id,
            issuer_hmac_key=native.issuer_hmac_key,
            issued_at=native.evidence_issued_at, valid_until=native.evidence_valid_until,
            as_of=native.evidence_as_of,
        )
        specs = scenario_set(native, n)
        qx = {
            unit.unit_id: next(x.mass for x in native.world.q_x
                               if x.history_ref == unit.d2_baseline.baseline_history_ref)
            for unit in native.world.units
        }
        cluster_by_unit = {
            unit_id: cluster.interference_cluster_id
            for cluster in roster_build.roster.clusters
            for unit_id in cluster.member_service_unit_ids
        }
        stat = build_direct_zt_statistical_preflight(
            q_x_mass_by_unit=qx,
            interference_cluster_id_by_unit=cluster_by_unit,
            target_radii=plan.target_radii,
        )
        scenario_audits = []
        for sid in sorted(EXPECTED[n]):
            ident, row = rows_by_n[n][sid]
            spec = specs[sid]
            spec.validate()
            if spec.scenario_sha256 != row["scenario_sha256"]:
                raise SystemExit(f"scenario digest mismatch: N={n} {sid}")
            manifest = build_direct_zt_dgp_parameterization_manifest(
                plan=spec.plan, cluster_roster=roster_build.roster,
                need_pre_z_census=census,
            )
            if manifest.parameterization_sha256 != row["parameterization_sha256"]:
                raise SystemExit(f"parameterization digest mismatch: N={n} {sid}")
            if roster_build.roster.cluster_roster_sha256 != row["roster_sha256"]:
                raise SystemExit(f"roster digest mismatch: N={n} {sid}")
            if (stat.cluster_count != row["cluster_count"]
                or abs(stat.effective_cluster_count-row["effective_cluster_count"]) > 1e-12
                or abs(stat.hoeffding_radius_95-row["hoeffding_radius_95"]) > 1e-12):
                raise SystemExit(f"statistical support mismatch: N={n} {sid}")
            scenario_audits.append({
                "scenario_id": sid, "scenario_digest_verified": True,
                "parameterization_digest_verified": True, "roster_digest_verified": True,
                "cluster_count": stat.cluster_count,
                "effective_cluster_count": stat.effective_cluster_count,
                "hoeffding_radius_95": stat.hoeffding_radius_95,
            })
        population_audits.append({
            "n_units": n, "partition_status": material.partition.status,
            "scenarios": scenario_audits,
        })

    report = {
        "schema": "TGCV-C10S-HISTORICAL-CHECKPOINT-IDENTITY-AUDIT-001",
        "implementation": args.implementation,
        "historical_run_id": EXPECTED_RUN,
        "historical_commit": EXPECTED_OLD_COMMIT,
        "historical_source_closure_sha256": EXPECTED_SOURCE_CLOSURE,
        "plan_sha256": EXPECTED_PLAN_SHA,
        "audit_sha256": EXPECTED_AUDIT_SHA,
        "root_seed_commitment_sha256": root_commit,
        "checkpoint_count": 9,
        "unique_assignment_identities": 9,
        "assignment_seed_commitments_verified": True,
        "scenario_digests_recomputed": True,
        "parameterization_digests_recomputed": True,
        "roster_digests_recomputed": True,
        "statistical_support_bindings_recomputed": True,
        "assignment_draws_generated": False,
        "potential_outcomes_generated": False,
        "observations_generated": False,
        "records": record_audits,
        "populations": population_audits,
        "disposition": "PASS",
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"event":"identity_audit_complete","implementation":args.implementation,
        "disposition":"PASS","records":9,"assignment_draws_generated":False,
        "potential_outcomes_generated":False}, sort_keys=True))

if __name__ == "__main__":
    main()
