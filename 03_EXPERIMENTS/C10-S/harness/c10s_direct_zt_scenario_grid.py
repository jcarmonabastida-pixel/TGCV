"""Deterministic design-only sensitivity grid for direct-Z_T DGP parameters.

This module constructs candidate parameterized plans only. It never
materializes a world, draws assignments, generates outcomes or calibrates
scientific parameters.
"""
from __future__ import annotations

from dataclasses import dataclass, replace
from typing import Literal

from c10s_synthetic_components import ContractError, digest
from c10s_direct_zt_experiment import DirectZTExperimentPlan


@dataclass(frozen=True)
class DirectZTDGPScenarioSpec:
    scenario_id: str
    factor_id: str
    level: float | None
    role: Literal["CENTRAL_REFERENCE", "ONE_FACTOR_LOW", "ONE_FACTOR_HIGH", "JOINT_BOUNDARY", "EFFECT_CURVE"]
    plan: DirectZTExperimentPlan
    scenario_sha256: str

    def validate(self) -> None:
        if not self.scenario_id or not self.factor_id:
            raise ContractError("direct Z_T scenario identity and factor are mandatory")
        if self.role not in ("CENTRAL_REFERENCE", "ONE_FACTOR_LOW", "ONE_FACTOR_HIGH", "JOINT_BOUNDARY", "EFFECT_CURVE"):
            raise ContractError("unsupported direct Z_T sensitivity-grid scenario role")
        if self.role == "JOINT_BOUNDARY":
            if self.level is not None:
                raise ContractError("joint-boundary scenarios do not have a single factor level")
        elif self.role == "EFFECT_CURVE":
            if self.level is None or not -0.5 <= self.level <= 0.5:
                raise ContractError("direct Z_T effect-curve level must lie in [-0.5,0.5]")
        elif self.level not in (0.0, 0.5, 1.0):
            raise ContractError("direct Z_T sensitivity-grid levels are fixed at 0, 0.5 and 1")
        payload = (
            self.scenario_id, self.factor_id, self.level, self.role,
            self.plan.deployment_config, self.plan.trajectory_config,
            self.plan.design.design_id, self.plan.design.design_version,
        )
        if digest(payload) != self.scenario_sha256:
            raise ContractError("direct Z_T scenario parameter digest mismatch")


_DEPLOYMENT_FACTORS = (
    "attempt_realization_probability",
    "installation_probability",
    "configuration_probability",
    "activation_probability",
    "controller_operational_probability",
    "controller_error_probability",
)
_TRAJECTORY_FACTORS = (
    "selection_probability_by_target",
    "route_execution_probability",
    "step_execution_probability",
)


def _set_rows(rows: tuple[tuple[str, float], ...], level: float) -> tuple[tuple[str, float], ...]:
    return tuple((key, level) for key, _ in rows)


def _central_plan(plan: DirectZTExperimentPlan) -> DirectZTExperimentPlan:
    deployment = replace(
        plan.deployment_config,
        **{name: 0.5 for name in _DEPLOYMENT_FACTORS},
    )
    trajectory = replace(
        plan.trajectory_config,
        selection_probability_by_target=_set_rows(
            plan.trajectory_config.selection_probability_by_target, 0.5,
        ),
        route_execution_probability=_set_rows(
            plan.trajectory_config.route_execution_probability, 0.5,
        ),
        step_execution_probability=_set_rows(
            plan.trajectory_config.step_execution_probability, 0.5,
        ),
    )
    deployment.validate()
    trajectory.validate(plan.reach_config, plan.design.design_id)
    return replace(plan, deployment_config=deployment, trajectory_config=trajectory)


def build_direct_zt_joint_boundary_scenarios(
    base_plan: DirectZTExperimentPlan,
) -> tuple[DirectZTDGPScenarioSpec, ...]:
    """Return explicit boundary and selected-interaction plans; never run them."""
    central = _central_plan(base_plan)

    def deployment_all(
        *, attempt: float, installation: float, configuration: float,
        activation: float, controller: float, error: float,
    ):
        return replace(
            central.deployment_config,
            attempt_realization_probability=attempt,
            installation_probability=installation,
            configuration_probability=configuration,
            activation_probability=activation,
            controller_operational_probability=controller,
            controller_error_probability=error,
        )

    def trajectory_all(
        *, selection: float, route_execution: float, step_execution: float,
    ):
        return replace(
            central.trajectory_config,
            selection_probability_by_target=_set_rows(
                central.trajectory_config.selection_probability_by_target, selection,
            ),
            route_execution_probability=_set_rows(
                central.trajectory_config.route_execution_probability, route_execution,
            ),
            step_execution_probability=_set_rows(
                central.trajectory_config.step_execution_probability, step_execution,
            ),
        )

    all_success = deployment_all(
        attempt=1.0, installation=1.0, configuration=1.0,
        activation=1.0, controller=1.0, error=0.0,
    )
    all_trajectory = trajectory_all(selection=1.0, route_execution=1.0, step_execution=1.0)
    base_success_plan = replace(
        central, deployment_config=all_success, trajectory_config=all_trajectory,
    )
    specs: list[DirectZTDGPScenarioSpec] = []

    def add(scenario_id: str, plan: DirectZTExperimentPlan) -> None:
        plan.deployment_config.validate()
        plan.trajectory_config.validate(plan.reach_config, plan.design.design_id)
        payload = (
            scenario_id, "JOINT_BOUNDARY", None, "JOINT_BOUNDARY",
            plan.deployment_config, plan.trajectory_config,
            plan.design.design_id, plan.design.design_version,
        )
        spec = DirectZTDGPScenarioSpec(
            scenario_id, "JOINT_BOUNDARY", None, "JOINT_BOUNDARY",
            plan, digest(payload),
        )
        spec.validate()
        specs.append(spec)

    add("DIRECT-ZT-BOUNDARY-ALL-SUCCESS-NO-ERROR", base_success_plan)
    add(
        "DIRECT-ZT-BOUNDARY-NO-ATTEMPT",
        replace(
            base_success_plan,
            deployment_config=replace(all_success, attempt_realization_probability=0.0),
        ),
    )
    add(
        "DIRECT-ZT-BOUNDARY-NO-REACH",
        replace(
            base_success_plan,
            trajectory_config=trajectory_all(
                selection=0.0, route_execution=1.0, step_execution=1.0,
            ),
        ),
    )
    add(
        "DIRECT-ZT-BOUNDARY-NO-TRAJECTORY",
        replace(
            base_success_plan,
            trajectory_config=trajectory_all(
                selection=1.0, route_execution=0.0, step_execution=0.0,
            ),
        ),
    )
    add(
        "DIRECT-ZT-BOUNDARY-ADVERSE-CONTROLLER",
        replace(
            base_success_plan,
            deployment_config=replace(all_success, controller_error_probability=1.0),
        ),
    )
    add(
        "DIRECT-ZT-INTERACTION-ATTEMPT-INSTALLATION",
        replace(
            central,
            deployment_config=replace(
                central.deployment_config,
                attempt_realization_probability=0.5,
                installation_probability=0.0,
            ),
        ),
    )
    add(
        "DIRECT-ZT-INTERACTION-ACTIVATION-CONTROLLER",
        replace(
            central,
            deployment_config=replace(
                central.deployment_config,
                activation_probability=0.0,
                controller_operational_probability=0.0,
            ),
        ),
    )
    add(
        "DIRECT-ZT-INTERACTION-CONTROLLER-ERROR-BASELINE",
        replace(
            base_success_plan,
            deployment_config=replace(all_success, controller_error_probability=1.0),
        ),
    )
    if len({row.scenario_id for row in specs}) != len(specs):
        raise ContractError("direct Z_T joint-boundary scenario IDs must be unique")
    return tuple(specs)


def build_direct_zt_probability_sensitivity_grid(
    base_plan: DirectZTExperimentPlan,
) -> tuple[DirectZTDGPScenarioSpec, ...]:
    """Return one central plan plus low/high OAT variants for nine probability factors.

    Route-selection weights are held fixed because they are relative weights,
    not Bernoulli probabilities. All non-varied probability parameters remain
    at 0.5 in every OAT variant. The returned plans are design artifacts only.
    """
    central = _central_plan(base_plan)
    scenarios: list[DirectZTDGPScenarioSpec] = []

    def add(
        scenario_id: str, factor_id: str, level: float,
        role: Literal["CENTRAL_REFERENCE", "ONE_FACTOR_LOW", "ONE_FACTOR_HIGH"],
        plan: DirectZTExperimentPlan,
    ) -> None:
        plan.deployment_config.validate()
        plan.trajectory_config.validate(plan.reach_config, plan.design.design_id)
        payload = (
            scenario_id, factor_id, level, role,
            plan.deployment_config, plan.trajectory_config,
            plan.design.design_id, plan.design.design_version,
        )
        spec = DirectZTDGPScenarioSpec(
            scenario_id, factor_id, level, role, plan, digest(payload),
        )
        spec.validate()
        scenarios.append(spec)

    add(
        "DIRECT-ZT-CENTRAL-REFERENCE", "ALL_PROBABILITY_FACTORS",
        0.5, "CENTRAL_REFERENCE", central,
    )

    for factor in _DEPLOYMENT_FACTORS:
        for level, role in (
            (0.0, "ONE_FACTOR_LOW"), (1.0, "ONE_FACTOR_HIGH"),
        ):
            deployment = replace(central.deployment_config, **{factor: level})
            candidate = replace(central, deployment_config=deployment)
            add(f"DIRECT-ZT-{factor.upper()}-{int(level)}", factor, level, role, candidate)

    for factor in _TRAJECTORY_FACTORS:
        for level, role in (
            (0.0, "ONE_FACTOR_LOW"), (1.0, "ONE_FACTOR_HIGH"),
        ):
            trajectory = replace(
                central.trajectory_config,
                **{factor: _set_rows(getattr(central.trajectory_config, factor), level)},
            )
            candidate = replace(central, trajectory_config=trajectory)
            add(f"DIRECT-ZT-{factor.upper()}-{int(level)}", factor, level, role, candidate)

    if len(scenarios) != 1 + 2 * (
        len(_DEPLOYMENT_FACTORS) + len(_TRAJECTORY_FACTORS)
    ):
        raise ContractError("direct Z_T sensitivity grid does not cover the exact declared factor set")
    if len({row.scenario_id for row in scenarios}) != len(scenarios):
        raise ContractError("direct Z_T sensitivity grid scenario IDs must be unique")
    return tuple(scenarios)
