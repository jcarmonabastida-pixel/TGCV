"""Candidate world adapter; no CLI and no authorized dispatch path."""
from hashlib import sha256
from c10s_direct_zt_confirmatory_inventory import derive_seed, world_inventory
from c10s_direct_zt_confirmatory_design import N_UNITS
from c10s_direct_zt_confirmatory_profiles import apply_candidate_profile
from c10s_direct_zt_confirmatory_aggregation import ObservedRecord
from c10s_direct_zt_calibration_builder import build_native_direct_zt_experiment_plan
from c10s_direct_zt_experiment import (run_direct_zt_potential_chain,
    materialize_direct_zt_assignments, estimate_direct_zt_observed_arm)
from c10s_direct_zt_pipeline import DirectZTRandomizationConfig
from c10s_direct_zt_need_pre_z import (build_direct_zt_statistical_preflight,
    validate_direct_zt_balanced_factorial_support)
from run_c10s_direct_zt_calibration import _monitor

def _candidate_world_rows(identity, root, issuer_key):
    """Implementation for future reviewed runner; not a dispatch interface."""
    if identity not in world_inventory():
        raise ValueError("unknown world identity")
    yield from _world_rows(identity, root, issuer_key, N_UNITS, None)

def _world_rows(identity, root, issuer_key, n_units, evaluator_sink):
    native=build_native_direct_zt_experiment_plan(n_units=n_units,
        root_seed_hex=derive_seed(root,"WORLD",identity.dgp_id),
        issuer_hmac_key=issuer_key,dgp_replicate_id=identity.dgp_id)
    plan=apply_candidate_profile(native,identity.cell_id)
    mass={r.history_ref:r.mass for r in plan.world.q_x}
    qx={u.unit_id:mass[u.d2_baseline.baseline_history_ref] for u in plan.world.units}
    validate_direct_zt_balanced_factorial_support(q_x_mass_by_unit=qx,
        enabled_and_initial_admission_by_unit={u:(plan.enabled_state_by_unit[u],
            plan.initial_functional_state_by_unit[u].admission_behavior) for u in qx})
    experiment=run_direct_zt_potential_chain(plan)
    roster=experiment.roster_build.roster
    clusters=tuple(sorted(roster.clusters,key=lambda c:c.interference_cluster_id))
    by_unit={u:c.interference_cluster_id for c in clusters for u in c.member_service_unit_ids}
    stats=build_direct_zt_statistical_preflight(q_x_mass_by_unit=qx,
        interference_cluster_id_by_unit=by_unit,target_radii=(0.05,))
    if experiment.attribution.classification=="NOT_IDENTIFIED":
        raise RuntimeError("scientific cell identification failed")
    if evaluator_sink is not None:
        evaluator_sink({"dgp_id":identity.dgp_id,"cell_id":identity.cell_id,
            "theta_truth":experiment.value_truth.theta_t_truth,
            "attribution":experiment.attribution.classification,
            "parameterization_sha256":experiment.parameterization_manifest.parameterization_sha256})
    monitor=_monitor(experiment)
    for a,rep_id in enumerate(identity.assignment_ids):
        seed=derive_seed(root,"R_ASSIGN",rep_id)
        commitment=sha256(bytes.fromhex(seed)).hexdigest()
        config=DirectZTRandomizationConfig(design_id=plan.design.design_id,
            design_version=plan.design.design_version,replicate_id=rep_id,
            randomization_namespace=f"C10S-DIRECT-ZT:{plan.design.design_id}:R_ASSIGN",
            seed_commitment_sha256=commitment,cluster_roster_sha256=roster.cluster_roster_sha256,
            probability_by_cluster=tuple((c.interference_cluster_id,0.5) for c in clusters),
            stratum_by_cluster=tuple((c.interference_cluster_id,"UNSTRATIFIED") for c in clusters))
        assignments=materialize_direct_zt_assignments(experiment=experiment,
            randomization_config=config,seed_material=seed,
            issuer_hmac_keys={plan.issuer_id:plan.issuer_hmac_key},
            verification_time=plan.evidence_as_of)
        observed=estimate_direct_zt_observed_arm(experiment=experiment,assignments=assignments,
            monitor_config=monitor,observation_seed_material=derive_seed(root,"S3",rep_id),
            weighting_provenance_ref=f"{rep_id}:QX",observation_bundle_ref=f"{rep_id}:S3")
        row=ObservedRecord(identity.cell_id,identity.world,a,
            None if observed.estimate is None else observed.estimate.theta_t_hat,
            True,observed.measurement_status=="POINT_IDENTIFIED_UNDER_IDEAL_COMPLETE_S3",
            stats.hoeffding_radius_95)
        yield row, {"assignment_id":rep_id,"seed_commitment":commitment,
            "roster_sha256":roster.cluster_roster_sha256,
            "parameterization_sha256":experiment.parameterization_manifest.parameterization_sha256}

def execute_world(*args,**kwargs):
    raise PermissionError("Candidate adapter not authorized for execution")
