"""Candidate profile adapters. No scientific execution or assignment draws."""
from dataclasses import replace
from c10s_direct_zt_confirmatory_design import CELLS
from c10s_direct_zt_scenario_grid import build_direct_zt_joint_boundary_scenarios
from c10s_synthetic_components import ContractError

REFERENCE = {
    "P1-F": "DIRECT-ZT-BOUNDARY-ALL-SUCCESS-NO-ERROR",
    "P1-L": "DIRECT-ZT-BOUNDARY-NO-ATTEMPT",
    "P1-A": "DIRECT-ZT-BOUNDARY-ADVERSE-CONTROLLER",
}

def apply_candidate_profile(base_plan, cell_id):
    """Apply supported profiles to an existing plan; reject unfinished profiles."""
    if cell_id not in {cell.cell_id for cell in CELLS}:
        raise ContractError("unknown confirmatory cell")
    if cell_id not in REFERENCE and cell_id not in ("P4-F", "P4-L"):
        raise ContractError("confirmatory structural/contextual profile not implemented")
    scenarios = {s.scenario_id: s.plan for s in build_direct_zt_joint_boundary_scenarios(base_plan)}
    if cell_id in REFERENCE:
        return scenarios[REFERENCE[cell_id]]
    candidate = scenarios[REFERENCE["P1-F"]]
    # Nondegenerate operating probabilities, fixed before outcomes.
    deployment = replace(candidate.deployment_config,
        attempt_realization_probability=0.8,
        installation_probability=0.8 if cell_id == "P4-F" else 0.2,
        configuration_probability=0.8,
        activation_probability=0.8 if cell_id == "P4-F" else 0.2,
        controller_operational_probability=0.8,
        controller_error_probability=0.1)
    deployment.validate()
    return replace(candidate, deployment_config=deployment)
