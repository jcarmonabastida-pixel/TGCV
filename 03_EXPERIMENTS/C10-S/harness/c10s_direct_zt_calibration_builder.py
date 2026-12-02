"""Native, calibration-only direct-Z_T population and plan builder.

No theta_A fixture/factory is imported. The baseline world is generated from
explicit direct-Z_T calibration inputs; D2 fields are retained only as the
common, invariant background required by the frozen EventHistory contract.
"""
from __future__ import annotations

from dataclasses import dataclass, replace
from datetime import datetime, timezone
from decimal import Decimal
import hashlib
import hmac
from typing import Mapping

from c10s_synthetic_components import (
    ContractError, D2MechanismConfig, D2PotentialStage, D2ReachGenerationConfig,
    D2ReachRouteTemplate, D2ReachStepTemplate, EvidenceStateSnapshot,
    FunctionalState, IntervalGrid, StructuralAtom, StructuralRoute,
    StructuralRouteStep, StructuralSnapshot, StructuralTransformation,
    SyntheticWorldBuilder, SyntheticWorldConfig, TransformationalStateSnapshot,
    digest,
)
from c10s_direct_zt_pipeline import (
    PTAU_BASELINE_CONDITION_IDS, DirectZTDesignContract,
    DirectZTDeploymentGenerationConfig, DirectZTTrajectoryGenerationConfig,
)
from c10s_direct_zt_dgp_sources import (
    DirectZTConditionSource, DirectZTUnitBaselineSource, DirectZTResourceSource,
    DirectZTOpportunitySource, DirectZTSourceCoverage,
    DirectZTSourceConfiguration, direct_zt_generator_dependency_fingerprint,
)
from c10s_direct_zt_need_pre_z import DirectZTNeedPreZStipulation
from c10s_direct_zt_experiment import DirectZTExperimentPlan
from c10s_direct_zt_scenario_grid import DirectZTDGPScenarioSpec, build_direct_zt_probability_sensitivity_grid
from c10s_functional_history import FunctionalHistoryDGPConfig, FunctionalHistoryRule


DESIGN_ID = "C10S-DIRECT-ZT-CALIBRATION"
DESIGN_VERSION = "001"
WORLD_ID = "C10S-DIRECT-ZT-CALIBRATION-WORLD"
WORLD_VERSION = "001"
WORLD_DGP_ID = "C10S-DIRECT-ZT-CALIBRATION-DGP"
WORLD_DGP_VERSION = "001"
SOURCE_DGP_ID = "C10S-DIRECT-ZT-SOURCE-DGP"
SOURCE_DGP_VERSION = "001"
TRANSFORMATION_ID = "TAU-FOCAL"
TARGET_STATE = "TARGET-FOCAL"
PACKAGE_ID = "PKG-FOCAL-CALIBRATION"
PACKAGE_VERSION = "001"
BASELINE_SNAPSHOT_ID = "DIRECT-ZT-CALIBRATION-BASELINE-001"
BASELINE_AT = "2026-05-01T00:00:00Z"
DECLARED_AT = "2026-04-01T00:00:00Z"
RANDOMIZATION_AT = "2026-06-01T00:00:00Z"
INTERFERENCE_START = "2026-06-02T00:00:00Z"
INTERFERENCE_END = "2026-06-03T00:00:00Z"
EVIDENCE_ISSUED_AT = "2026-05-01T00:00:00Z"
EVIDENCE_VALID_UNTIL = "2027-05-01T00:00:00Z"
EVIDENCE_AS_OF = datetime(2026, 6, 1, tzinfo=timezone.utc)
GRID = IntervalGrid(
    boundaries=(Decimal("0"), Decimal("1"), Decimal("2"), Decimal("3")),
    grid_id="DIRECT-ZT-CALIBRATION-GRID", grid_version="001",
)


def _derive(root_seed: bytes, label: str) -> str:
    return hmac.new(root_seed, ("TGCV-C10S-DIRECT-ZT-CALIBRATION:" + label).encode(), hashlib.sha256).hexdigest()


def _sha(value: object) -> str:
    return digest(value)


def _world_config(n_units: int, root_seed: bytes, dgp_replicate_id: str) -> tuple[SyntheticWorldConfig, D2MechanismConfig]:
    if type(n_units) is not int or n_units < 8 or n_units % 8:
        raise ContractError("native direct-Z_T population size must be a positive multiple of eight to balance Need_preZ within every factorial cell")
    seed_hex = _derive(root_seed, f"world:{dgp_replicate_id}")
    seed = int(seed_hex[:16], 16)
    q_mass = 1.0 / n_units
    world = SyntheticWorldConfig(
        world_id=f"{WORLD_ID}:{dgp_replicate_id}", world_version=WORLD_VERSION,
        dgp_id=WORLD_DGP_ID, dgp_version=WORLD_DGP_VERSION,
        roster_id=f"DIRECT-ZT-CAL-ROSTER:{dgp_replicate_id}", roster_version="001",
        unit_id_prefix=f"DZT-{dgp_replicate_id}", n_units=n_units, seed=seed,
        x_dimension=1, h0_distribution=(("H0-FOCAL", 1.0),),
        c_c_dimension=1, c_c_component_probability=0.5,
        focal_accessible_pre_probability=0.0,
        c_auth_base_probability=1.0, c_resource_probability=1.0,
        c_capacity_probability=1.0, c_info_probability=1.0,
        c_domain_probability=1.0, c_other_probability=1.0,
        q_x_mass_by_unit=tuple(q_mass for _ in range(n_units)),
    )
    d2 = D2MechanismConfig(
        dgp_id=WORLD_DGP_ID, dgp_version=WORLD_DGP_VERSION,
        policy_id_by_z=("COMMON-D2-BACKGROUND", "COMMON-D2-BACKGROUND"),
        policy_version_by_z=("001", "001"),
        policy_artifact_ref_by_z=("DIRECT-ZT-CALIBRATION-D2-BASELINE", "DIRECT-ZT-CALIBRATION-D2-BASELINE"),
        actor_id_by_z=("COMMON-D2-ACTOR", "COMMON-D2-ACTOR"),
        programmed_probability_by_z=(1.0, 1.0),
        attempt_if_programmed_by_z=(1.0, 1.0),
        background_attempt_by_z=(0.0, 0.0),
        receipt_given_attempt_by_z=(1.0, 1.0),
        install_given_receipt_by_z=(1.0, 1.0),
        joint_component_distribution=(((True, True, True, True), 1.0),),
        mechanism_version="001",
    )
    return world, d2


def _factorial_cell(index: int) -> tuple[bool, str]:
    cell = index % 4
    enabled = cell >= 2
    initial_admission = "ADMIT" if cell % 2 else "NO_ADMISSION"
    return enabled, initial_admission


def _baseline_structural(world, unit_id: str, z_t: int) -> tuple[TransformationalStateSnapshot, StructuralSnapshot]:
    transform_id = f"TRANSFORM-BASE-{unit_id}-ZT{z_t}"
    transformational = TransformationalStateSnapshot(
        snapshot_id=transform_id, snapshot_version="001",
        world_id=world.world_id, world_version=world.world_version,
        dgp_id=world.dgp_id, dgp_version=world.dgp_version,
        unit_id=unit_id, potential_z=z_t, timepoint="BASELINE",
        boundary_id="BOUNDARY-B1", context_id="CONTEXT-FOCAL",
        catalog_version="DIRECT-ZT-CATALOG-001",
        atoms=(
            StructuralAtom("U", TRANSFORMATION_ID, "TRANSFORMATION", "001", 0, (("role", "FOCAL"),)),
            StructuralAtom("R", "REL-FOCAL", "RELATION", "001", 1, (("route", "FOCAL"),)),
            StructuralAtom("C", "COND-K1-K6", "CONDITION", "001", 1, (("baseline", "explicit"),)),
            StructuralAtom("X", "CTX-FOCAL", "CONTEXT", "001", 1, (("boundary", "B1"),)),
        ),
        component_complete=(("U", True), ("R", True), ("C", True), ("X", True)),
        potential_axis="Z_T",
    )
    structural_id = f"STRUCT-BASE-{unit_id}-ZT{z_t}"
    structural = StructuralSnapshot(
        snapshot_id=structural_id, snapshot_version="001",
        world_id=world.world_id, world_version=world.world_version,
        dgp_id=world.dgp_id, dgp_version=world.dgp_version,
        unit_id=unit_id, potential_z=z_t, boundary_id="BOUNDARY-B1",
        context_id="CONTEXT-FOCAL", horizon=5.0,
        transformations=(StructuralTransformation(TRANSFORMATION_ID, "001", structural_id, 0),),
        universe_exhaustive=True, relations_exhaustive=True,
        conditions_exhaustive=True, resources_exhaustive=True,
        catalog_version="DIRECT-ZT-CATALOG-001", potential_axis="Z_T",
    )
    return transformational, structural


def build_native_direct_zt_experiment_plan(
    *, n_units: int, root_seed_hex: str, issuer_hmac_key: bytes,
    dgp_replicate_id: str = "DGP-0001",
) -> DirectZTExperimentPlan:
    """Build a complete direct-Z_T plan from explicit calibration-native inputs.

    This function creates a baseline population and its source-derived roster
    inputs only. It does not draw Z_T assignments or invoke the potential chain.
    """
    if len(root_seed_hex) != 64:
        raise ContractError("calibration root seed must be exactly 32 bytes encoded as lowercase/uppercase hex")
    try:
        root_seed = bytes.fromhex(root_seed_hex)
    except ValueError as exc:
        raise ContractError("calibration root seed must be hexadecimal") from exc
    if len(root_seed) != 32:
        raise ContractError("calibration root seed must contain exactly 32 bytes")
    if not isinstance(issuer_hmac_key, bytes) or len(issuer_hmac_key) < 32:
        raise ContractError("synthetic evidence issuer key must contain at least 32 bytes")

    world_config, d2_config = _world_config(n_units, root_seed, dgp_replicate_id)
    world = SyntheticWorldBuilder().generate(world_config, d2_config)
    units = tuple(sorted(world.units, key=lambda row: row.unit_id))
    unit_ids = tuple(unit.unit_id for unit in units)
    design = DirectZTDesignContract(
        DESIGN_ID, DESIGN_VERSION, "U-TAU-FOCAL-001",
        (TRANSFORMATION_ID,), PTAU_BASELINE_CONDITION_IDS,
    )

    unit_sources = []
    opportunities = []
    need_stipulations = []
    enabled_by_unit = {}
    initial_states = {}
    common_r_by_unit = {}
    enabled_source_refs = {}
    enabled_source_hashes = {}
    target_by_unit = {}
    structural_base = {}
    transformational_base = {}
    evidence_base = {}
    evidence_post = {}
    reach_complete = {}
    reach_truncated = {}
    common_d2 = {}

    for index, unit in enumerate(units):
        uid = unit.unit_id
        conditions = tuple(
            DirectZTConditionSource(
                condition_id=condition_id, state=1,
                source_ref=f"SYNTHETIC-CALIBRATION-BASELINE:{uid}:{condition_id}",
                source_sha256=_sha((WORLD_DGP_ID, dgp_replicate_id, uid, condition_id, "K1_K6_TRUE")),
                evidence_version="SYNTHETIC-CALIBRATION-SOURCE-001",
                evaluated_at="2026-04-30T00:00:00Z",
            )
            for condition_id in PTAU_BASELINE_CONDITION_IDS
        )
        unit_sources.append(DirectZTUnitBaselineSource(
            service_unit_id=uid, target_system_id="SYNTHETIC-TARGET-FOCAL",
            package_id=PACKAGE_ID, package_version=PACKAGE_VERSION,
            baseline_snapshot_id=BASELINE_SNAPSHOT_ID,
            baseline_snapshot_at=BASELINE_AT, conditions=conditions,
        ))
        enabled, initial_admission = _factorial_cell(index)
        enabled_by_unit[uid] = enabled
        initial_states[uid] = FunctionalState(
            enabled, initial_admission, "STANDARD", "PROFILE-1", "001",
        )
        enabled_source_refs[uid] = f"SYNTHETIC-CALIBRATION-ENABLED:{uid}"
        enabled_source_hashes[uid] = _sha((WORLD_DGP_ID, uid, "ENABLED", enabled))
        common_r_by_unit[uid] = _derive(root_seed, f"{dgp_replicate_id}:R_COMMON:CLUSTER-{index // 4:06d}")
        target_by_unit[uid] = TARGET_STATE
        need_stipulations.append(DirectZTNeedPreZStipulation(
            service_unit_id=uid, b1_ue_id=f"B1-UE-{uid}",
            package_id=PACKAGE_ID, package_version=PACKAGE_VERSION,
            focal_objective_id="B1-FOCAL-ADMISSION",
            objective_scope_id="B1-SERVICE-SCOPE-001", scope_closed=True,
            stipulation_state=("EXPLICIT_INCLUSION" if (index // 4) % 2 == 0 else "EXPLICIT_EXCLUSION"),
            stipulation_id=f"NEED-PREZ-{uid}", stipulation_version="001",
            stipulated_at="2026-05-31T00:00:00Z",
            source_ref=f"SYNTHETIC-CALIBRATION-NEED-PREZ:{uid}",
            source_sha256=_sha((WORLD_DGP_ID, uid, "NEED_PREZ", index % 2)),
        ))
        for z_t in (0, 1):
            tbase, sbase = _baseline_structural(world, uid, z_t)
            transformational_base[(uid, z_t)] = tbase
            structural_base[(uid, z_t)] = sbase
            evidence_base[(uid, z_t)] = EvidenceStateSnapshot(
                f"EVIDENCE-BASE-{uid}-ZT{z_t}", ("K1-K6-SYNTHETIC-REGISTRY",),
                "COMPLETE", "VALID", _sha((uid, z_t, "EVIDENCE-BASE")),
                "001", "001",
            )
            evidence_post[(uid, z_t)] = EvidenceStateSnapshot(
                f"EVIDENCE-POST-{uid}-ZT{z_t}", ("K1-K7-SYNTHETIC-REGISTRY",),
                "COMPLETE", "VALID", _sha((uid, z_t, "EVIDENCE-POST")),
                "001", "001",
            )
            reach_complete[(uid, z_t)] = True
            reach_truncated[(uid, z_t)] = False
        # The D2 stage is an explicitly invariant background input, not a
        # proxy for Z_T, K1-K7, accessibility or the focal outcome.
        common_d2[uid] = unit.d2_potentials.potentials_by_z[0]

    # Four-unit deployment-opportunity clusters share one rival queue.
    # Each cluster contains exactly one member of each ENABLED × initial-admission
    # cell; Need_preZ inclusion alternates by cluster to balance within every cell.
    resource_sources = []
    for group_index in range(n_units // 4):
        members = tuple(unit_ids[group_index * 4:(group_index + 1) * 4])
        opportunity_id = f"OPPORTUNITY-CLUSTER-{group_index:06d}"
        resource_id = f"QUEUE-SHARED-{group_index:06d}"
        opportunities.append(DirectZTOpportunitySource(
            opportunity_id=opportunity_id, service_unit_ids=members,
            created_at="2026-04-30T12:00:00Z",
            evidence_ref=f"SYNTHETIC-CALIBRATION-OPPORTUNITY:{opportunity_id}",
            evidence_sha256=_sha((WORLD_DGP_ID, dgp_replicate_id, opportunity_id, members)),
        ))
        resource_sources.append(DirectZTResourceSource(
            resource_id=resource_id, resource_class="SHARED_DEPLOYMENT_SLOT",
            node_type="QUEUE", service_unit_ids=members,
            interference_relevant=True, rivality=True,
            evidence_ref=f"SYNTHETIC-CALIBRATION-RESOURCE:{resource_id}",
            evidence_sha256=_sha((WORLD_DGP_ID, dgp_replicate_id, resource_id, members, "RIVAL_QUEUE")),
        ))

    dependency_ref, dependency_sha = direct_zt_generator_dependency_fingerprint()
    source_configuration = DirectZTSourceConfiguration(
        design_id=DESIGN_ID, design_version=DESIGN_VERSION,
        universe_version="U-TAU-FOCAL-001",
        dgp_id=SOURCE_DGP_ID, dgp_version=SOURCE_DGP_VERSION,
        source_world_dgp_id=world.dgp_id, source_world_dgp_version=world.dgp_version,
        declared_at=DECLARED_AT, randomization_at=RANDOMIZATION_AT,
        interference_window_start=INTERFERENCE_START,
        interference_window_end=INTERFERENCE_END,
        unit_sources=tuple(unit_sources), opportunities=tuple(opportunities),
        resources=tuple(resource_sources), transmissions=(), routes=(),
        coverage=DirectZTSourceCoverage(
            "COMPLETE", "COMPLETE", "COMPLETE", "COMPLETE", "COMPLETE", "COMPLETE",
            dependency_ref, dependency_sha,
        ),
    )

    route = StructuralRoute(
        "ROUTE-FOCAL", TARGET_STATE,
        (StructuralRouteStep(TRANSFORMATION_ID, "S0", "S1", 1, duration=1.0),),
        (), 1, "FOCAL",
    )
    reach_config = D2ReachGenerationConfig(
        "REACH-DIRECT-ZT-CALIBRATION", "001", 5.0,
        (TRANSFORMATION_ID,), (TARGET_STATE,),
        (D2ReachRouteTemplate(
            "ROUTE-FOCAL", TARGET_STATE,
            (D2ReachStepTemplate(TRANSFORMATION_ID, "S0", "S1", 1),),
            (), 1, "FOCAL",
        ),),
        True, True, True, True, True, False,
    )
    trajectory_config = DirectZTTrajectoryGenerationConfig(
        config_id="TRAJECTORY-DIRECT-ZT-CALIBRATION", config_version="001",
        randomization_namespace=f"C10S-DIRECT-ZT:{DESIGN_ID}:R_COMMON",
        randomization_salt=f"CALIBRATION:{dgp_replicate_id}:TRAJECTORY",
        selection_probability_by_target=((TARGET_STATE, 0.5),),
        route_selection_weight=(("ROUTE-FOCAL", 1.0),),
        route_execution_probability=(("ROUTE-FOCAL", 0.5),),
        step_execution_probability=((TRANSFORMATION_ID, 0.5),),
    )
    deployment_config = DirectZTDeploymentGenerationConfig(
        design_id=DESIGN_ID, design_version=DESIGN_VERSION,
        claim_schedule_id="CLAIM-SCHEDULE-DIRECT-ZT-CAL", claim_schedule_version="001",
        scheduled_request_id=f"REQUEST-{dgp_replicate_id}",
        scheduled_opportunity_time=Decimal("1"),
        scheduled_attempt_time=Decimal("1.5"),
        controller_scheduled_time=Decimal("2"),
        attempt_realization_probability=0.5,
        installation_probability=0.5, configuration_probability=0.5,
        activation_probability=0.5, controller_operational_probability=0.5,
        controller_error_probability=0.5,
        randomization_namespace=f"C10S-DIRECT-ZT:{DESIGN_ID}:DEPLOYMENT-DGP",
        randomization_salt=f"CALIBRATION:{dgp_replicate_id}:DEPLOYMENT",
    )
    functional_rules = (
        FunctionalHistoryRule(
            rule_id="DIRECT-ZT-CONTROLLER-ADMIT", source="DEPLOYMENT",
            event_time=Decimal("2"), causal_family="DIRECT-ZT-CONTROLLER",
            provenance_ref="SYNTHETIC-CALIBRATION-DGP#CONTROLLER-ADMIT",
            set_admission="ADMIT", deployment_field="controller_output",
            deployment_value="ADMIT", suborder=0,
        ),
        FunctionalHistoryRule(
            rule_id="DIRECT-ZT-CONTROLLER-NO-ADMISSION", source="DEPLOYMENT",
            event_time=Decimal("2"), causal_family="DIRECT-ZT-CONTROLLER",
            provenance_ref="SYNTHETIC-CALIBRATION-DGP#CONTROLLER-NO-ADMISSION",
            set_admission="NO_ADMISSION", deployment_field="controller_output",
            deployment_value="NO_ADMISSION", suborder=1,
        ),
    )
    history_config = FunctionalHistoryDGPConfig(
        dgp_id=world.dgp_id, dgp_version=world.dgp_version,
        mechanism_id="DIRECT-ZT-CALIBRATION-FUNCTIONAL-DGP", mechanism_version="001",
        run_id=f"RUN-DIRECT-ZT-CALIBRATION-{dgp_replicate_id}",
        history_version="001", adjudication_rules_version="B1-GATE154-001",
        support_start=Decimal("0"), support_end=Decimal("3"),
        profile_config_id="PROFILE-1", profile_config_version="001",
        rules=functional_rules,
    )
    return DirectZTExperimentPlan(
        world=world, design=design, source_configuration=source_configuration,
        need_pre_z_stipulations=tuple(need_stipulations),
        issuer_id="TGCV-DIRECT-ZT-CALIBRATION-SYNTHETIC-ISSUER",
        issuer_hmac_key=issuer_hmac_key,
        evidence_issued_at=EVIDENCE_ISSUED_AT,
        evidence_valid_until=EVIDENCE_VALID_UNTIL,
        evidence_as_of=EVIDENCE_AS_OF,
        target_state_by_unit=target_by_unit,
        common_r_fingerprint_by_unit=common_r_by_unit,
        transformational_baseline_by_unit_arm=transformational_base,
        structural_baseline_by_unit_arm=structural_base,
        evidence_baseline_by_unit_arm=evidence_base,
        evidence_post_by_unit_arm=evidence_post,
        reach_enumeration_complete_by_unit_arm=reach_complete,
        reach_search_truncated_by_unit_arm=reach_truncated,
        routes=(route,), reach_config=reach_config,
        trajectory_config=trajectory_config,
        trajectory_seed_commitment_sha256=_derive(root_seed, f"{dgp_replicate_id}:R_TRAJECTORY"),
        deployment_config=deployment_config,
        deployment_seed_commitment_sha256=_derive(root_seed, f"{dgp_replicate_id}:R_DEPLOYMENT"),
        enabled_state_by_unit=enabled_by_unit,
        enabled_state_source_ref_by_unit=enabled_source_refs,
        enabled_state_sha256_by_unit=enabled_source_hashes,
        initial_functional_state_by_unit=initial_states,
        common_d2_stage_by_unit=common_d2,
        functional_history_config=history_config,
        attribution_rules=functional_rules,
        interval_grid=GRID,
    )


@dataclass(frozen=True)
class DirectZTCalibrationDesignPlan:
    schema: str
    plan_id: str
    plan_version: str
    scenario_policy: str
    population_sizes: tuple[int, ...]
    full_scenario_population_size: int
    sample_size_scenario_ids: tuple[str, ...]
    assignment_replicates_per_cell: int
    dgp_replicates_at_full_grid: int
    target_radii: tuple[float, ...]
    effect_grid_for_reporting: tuple[float, ...]
    maximum_wall_minutes: int
    maximum_parallel_jobs: int
    maximum_memory_gb: float

    def validate(self) -> None:
        if self.schema != "TGCV-C10S-DIRECT-ZT-CALIBRATION-PLAN-001":
            raise ContractError("unsupported direct-Z_T calibration plan schema")
        if tuple(sorted(set(self.population_sizes))) != self.population_sizes:
            raise ContractError("calibration population sizes must be unique and ascending")
        if any(n < 8 or n % 8 for n in self.population_sizes):
            raise ContractError("all calibration population sizes must be multiples of eight")
        if self.full_scenario_population_size not in self.population_sizes:
            raise ContractError("full-scenario population size must be present in population sizes")
        if self.assignment_replicates_per_cell < 1 or self.dgp_replicates_at_full_grid < 1:
            raise ContractError("calibration replicate counts must be positive")
        if self.maximum_wall_minutes < 1 or self.maximum_parallel_jobs != 1 or self.maximum_memory_gb <= 0:
            raise ContractError("calibration resource budget must be explicit and serial by default")
        if any(not 0 < radius < 1 for radius in self.target_radii):
            raise ContractError("calibration target radii must be in (0,1)")
        if not self.effect_grid_for_reporting:
            raise ContractError("calibration reporting effect grid cannot be empty")


def default_calibration_design_plan() -> DirectZTCalibrationDesignPlan:
    plan = DirectZTCalibrationDesignPlan(
        schema="TGCV-C10S-DIRECT-ZT-CALIBRATION-PLAN-001",
        plan_id="C10S-DIRECT-ZT-CALIBRATION-OPERATING-CHARACTERISTICS",
        plan_version="001",
        scenario_policy="ALL_27_AT_16; CENTRAL_NO_ATTEMPT_ADVERSE_AT_EACH_LARGER_SIZE; SEVEN_ISOLATED_CONTROLLER_ERROR_EFFECT_LEVELS_AT_EACH_SIZE",
        population_sizes=(16, 64, 256, 744, 11808),
        full_scenario_population_size=16,
        sample_size_scenario_ids=(
            "DIRECT-ZT-CENTRAL-REFERENCE",
            "DIRECT-ZT-BOUNDARY-NO-ATTEMPT",
            "DIRECT-ZT-BOUNDARY-ADVERSE-CONTROLLER",
        ),
        assignment_replicates_per_cell=100,
        dgp_replicates_at_full_grid=1,
        target_radii=(0.20, 0.10),
        effect_grid_for_reporting=(-1/6, -1/9, -1/18, 0.0, 1/18, 1/9, 1/6),
        maximum_wall_minutes=180,
        maximum_parallel_jobs=1,
        maximum_memory_gb=7.0,
    )
    plan.validate()
    return plan


def build_direct_zt_controller_error_effect_curve(
    base_plan: DirectZTExperimentPlan,
) -> tuple[DirectZTDGPScenarioSpec, ...]:
    """Build a predeclared monotone truth grid via controller error probability.

    For balanced ENABLED × initial-admission support, upstream deployment and
    trajectory success are fixed at one to isolate controller accuracy. Because
    the controller event affects only interval 3 of 3, theta_T(q_X)=(0.5-e)/3.
    The declared grid spans [-1/6,+1/6] without outcome-driven selection.
    """
    central = build_direct_zt_probability_sensitivity_grid(base_plan)[0].plan
    rows = []
    for effect in default_calibration_design_plan().effect_grid_for_reporting:
        error_probability = 0.5 - 3.0 * effect
        if not 0.0 <= error_probability <= 1.0:
            raise ContractError("effect-grid value maps outside controller error probability [0,1]")
        scenario_id = f"DIRECT-ZT-EFFECT-CURVE-{effect:+.3f}"
        candidate = replace(
            central,
            deployment_config=replace(
                central.deployment_config,
                attempt_realization_probability=1.0,
                installation_probability=1.0,
                configuration_probability=1.0,
                activation_probability=1.0,
                controller_operational_probability=1.0,
                controller_error_probability=error_probability,
            ),
            trajectory_config=replace(
                central.trajectory_config,
                selection_probability_by_target=tuple(
                    (key, 1.0) for key, _ in central.trajectory_config.selection_probability_by_target
                ),
                route_execution_probability=tuple(
                    (key, 1.0) for key, _ in central.trajectory_config.route_execution_probability
                ),
                step_execution_probability=tuple(
                    (key, 1.0) for key, _ in central.trajectory_config.step_execution_probability
                ),
            ),
        )
        candidate.deployment_config.validate()
        candidate.trajectory_config.validate(candidate.reach_config, candidate.design.design_id)
        payload = (
            scenario_id, "CONTROLLER_ERROR_TO_KNOWN_TRUTH_EFFECT", effect,
            "EFFECT_CURVE", candidate.deployment_config,
            candidate.trajectory_config, candidate.design.design_id,
            candidate.design.design_version,
        )
        rows.append(DirectZTDGPScenarioSpec(
            scenario_id=scenario_id,
            factor_id="CONTROLLER_ERROR_TO_KNOWN_TRUTH_EFFECT",
            level=effect,
            role="EFFECT_CURVE",
            plan=candidate,
            scenario_sha256=digest(payload),
        ))
    return tuple(rows)
