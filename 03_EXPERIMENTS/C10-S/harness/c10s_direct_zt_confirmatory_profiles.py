"""Candidate profile adapters. No scientific execution or assignment draws."""
from dataclasses import replace
from hashlib import sha256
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
    if cell_id not in REFERENCE and cell_id not in ("P4-F", "P4-L", "P2-F", "P2-L", "P3-F", "P3-L", "P3-A", "P5-F", "P5-L", "P5-A"):
        raise ContractError("confirmatory structural/contextual profile not implemented")
    scenarios = {s.scenario_id: s.plan for s in build_direct_zt_joint_boundary_scenarios(base_plan)}
    if cell_id in REFERENCE:
        return scenarios[REFERENCE[cell_id]]
    candidate = scenarios[REFERENCE["P1-F"]]
    if cell_id.startswith("P2-"):
        feasible = int(cell_id == "P2-F")
        routes = tuple(replace(r, temporal_feasibility_state=feasible) for r in candidate.routes)
        reach = replace(candidate.reach_config, route_templates=tuple(
            replace(r, temporal_feasibility_state=feasible)
            for r in candidate.reach_config.route_templates))
        reach.validate()
        for route in routes:
            route.validate()
        return replace(candidate, routes=routes, reach_config=reach)
    if cell_id.startswith("P3-"):
        # Same focal transformation, distinct route timing and execution reliability.
        route, = candidate.routes
        template, = candidate.reach_config.route_templates
        alt_id = "ROUTE-FOCAL-ALTERNATIVE"
        alt = replace(route, route_id=alt_id, steps=tuple(
            replace(s, duration=2.0) for s in route.steps))
        alt_template = replace(template, route_id=alt_id, steps=tuple(
            replace(s, duration=2.0) for s in template.steps))
        reach = replace(candidate.reach_config,
            route_templates=(template, alt_template))
        trajectory = replace(candidate.trajectory_config,
            route_selection_weight=((route.route_id, 1.0), (alt_id, 1.0)),
            route_execution_probability=((route.route_id, 0.8),
                (alt_id, 0.2 if cell_id == "P3-L" else 0.95)))
        deployment = replace(candidate.deployment_config,
            controller_error_probability=1.0 if cell_id == "P3-A" else 0.1)
        reach.validate()
        alt.validate()
        trajectory.validate(reach, candidate.design.design_id)
        deployment.validate()
        return replace(candidate, routes=(route, alt), reach_config=reach,
            trajectory_config=trajectory, deployment_config=deployment)
    if cell_id.startswith("P5-"):
        # Change the pre-assignment census, not factorial weights or arm inputs.
        # This is a candidate contextual contrast; its effect on V_CONT must be audited.
        rows = []
        for index, row in enumerate(candidate.need_pre_z_stipulations):
            state = "EXPLICIT_INCLUSION" if (index // 4) % 4 != 0 else "EXPLICIT_EXCLUSION"
            source = f"CONFIRMATORY:{cell_id}:{row.service_unit_id}:{row.source_sha256}:{state}"
            rows.append(replace(row, stipulation_state=state,
                source_ref=source, source_sha256=sha256(source.encode()).hexdigest()))
        deployment = replace(candidate.deployment_config,
            attempt_realization_probability=0.2 if cell_id == "P5-L" else 0.8,
            controller_error_probability=0.9 if cell_id == "P5-A" else 0.1)
        deployment.validate()
        return replace(candidate, need_pre_z_stipulations=tuple(rows),
            deployment_config=deployment)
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
