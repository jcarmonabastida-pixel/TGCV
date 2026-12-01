# C10-S — Direct T_acc TAU-FOCAL Installation: Pipeline Compatibility Audit 001

**Status:** READ-ONLY SOURCE / HISTORICAL COMPATIBILITY AUDIT — REUSE PARTIAL; DIRECT DGP IMPLEMENTATION NOT YET AUTHORIZED  
**Date:** 2026-12-01  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Canonical main state:** RMA v3.38; Evidence→Claim Matrix v1.47; RMA traceability v3.38; C09 PASS (bounded empirical causal support); C10 `Delta T_acc -> Delta V` OPEN  
**Reviewed design:** `C10S_DIRECT_TACC_TAU_INSTALL_STRUCTURAL_ACCESSIBILITY_SPEC_DRAFT_001.md`  
**Reviewed source identities:** `theta_a_calibration_dgp.py` = `d0bc590158d7592e510a280648da009fbbc4f644`; `c10s_world_pipeline.py` = `ee875ac60c0b5921fe5931ca15d1793f01dd9bda`; `c10s_synthetic_components.py` as retrieved on this branch for this audit.  
**Execution:** no code changes, tests, DGP generation, calibration, assignments, data generation or scientific execution performed.

## 1. Audit question and disposition

Can the proposed `TAU-FOCAL` software-package installation transformation and dedicated deployment-slot intervention be connected to the existing C10-S Reach, trajectory, EventHistory and B1 VCONT components while leaving the frozen D2/`g_A` estimands and identities unchanged?

**Disposition: PARTIAL REUSE IS TECHNICALLY PLAUSIBLE, BUT THE EXISTING END-TO-END C10-S PIPELINE IS NOT A DROP-IN HOST FOR THE NEW `Z_T` EXPERIMENT. A SEPARATE DGP / INTERVENTION AXIS / EVENT-HISTORY ADAPTER AND GOVERNED EXECUTION AUTHORIZATION ARE REQUIRED.**

The proposed transformation is a candidate operation, not a record that installation has already occurred. `P_tau` must classify whether the operation is structurally admissible before any attempt, receipt, installation, activation, successful execution or downstream outcome.

## 2. Historical reconstruction: constraints that cannot be bypassed

### 2.1 C10-S reference exception is narrow

The accepted `DEC-C10-S-THETAA-REF-001` on `main` permits the deterministic D2/C_dep point-mass fixture only for the exact bounded theta_A confirmation and its frozen identities/protocol. It expressly does not authorize other fixtures, DGPs, simulations or experiments. Its all-true D2/C_dep values are a declared synthetic boundary condition for that one reference case, not calibrated resource/install probabilities or a general installation model.

Therefore, the new direct-`T_acc` DGP cannot inherit the theta_A reference exception merely because it reuses code or a software-package narrative. It needs its own accepted design/Decision Record and protocol authorization before any simulation or scientific execution.

### 2.2 AB-04 / AB-06 / AB-07 remain relevant and open

The canonical AB residual-input ledger distinguishes:
- structural conditions and resources (`RES`) from authorization, dependencies, blockers and other condition families;
- D2 assignment, programming, receipt, compliance, attempt, actor, artifact/version, installation, retries, partial failure, rollback, background provision and crossover as separate events;
- `C_dep*` as the conjunction of installation, integrity, compatibility and operability, not as `A_f`, accessibility, execution or success;
- the conditional joint 16-cell distribution of the four `C_dep*` components (or validated equivalent), with sensitivity and provenance requirements.

The new design must not relabel `D2Baseline.c_resource`, `D2PotentialStage.c_install`, `c_integrity`, `c_compat`, `c_oper`, `C_dep*`, `A_f_post`, D2 receipt/attempt/install events, or the accepted theta_A point mass as the new dedicated deployment-slot condition. That would silently import an unresolved AB material model and/or conflate ex-ante accessibility with downstream technical installation.

The new `C_deploy_slot` must be a separately named, semantically defined, pre-intervention structural field. Its unit, scope, time window, evidence/truth rule, resource boundary and relation to the intervention must be specified. It must not be a generic synonym for `c_resource`.

## 3. Source-level findings

### 3.1 Baseline world

The current theta_A factory configures:
- `focal_accessible_pre_probability = 0.0`;
- `c_auth_base_probability = 1.0`;
- `c_resource_probability = 1.0`;
- `c_capacity_probability = 1.0`;
- `c_info_probability = 1.0`;
- `c_domain_probability = 1.0`;
- `c_other_probability = 1.0`;
- one fixed `H0` history and a one-dimensional `X` / `C_c` representation in the reviewed fixture.

This world does not supply treatment-relevant variation in the existing D2 resource field. Its fixed baseline history shape may inform a later new-world design, but the existing DGP identity, units, q_X object, seed commitment and roster must not be silently relabelled as the new direct-`T_acc` world.

### 3.2 Existing structural generator is D2-bound

`D2Baseline` contains `focal_accessible_pre` and the D2 condition Booleans. `D2PotentialStage` contains D2 programming/attempt/receipt/install and the four `C_dep` components plus `A_f_post`.

`D2StructuralGenerationConfig` explicitly documents that it bridges D2 focal admission to the focal U atom. `generate_d2_structural_potential_pairs` writes the focal atom state from `focal_accessible_pre` at baseline and `stage.a_f_post` post-D2. This generator must not be reused to derive the new `P_tau` or to materialize the `Z_T) contrast.

The existing factorial structural generator is also explicitly a `g_A)-vector mapping: it matches full vector predicates to structural rules and creates vector/common-R keyed potentials. It is not a direct `Z_T) structural assignment adapter.

### 3.3 Reach

The low-level `StructuralReachabilityEngine` is reusable in principle: it evaluates structural snapshots and routes after the accessibility state has already been reconstructed.

The current higher-level `evaluate_factorial_structural_reachability` consumes `FactorialStructuralPotential` objects keyed by history × g_A vector × common-R and constructs snapshots with that potential identity. It is not a direct `Z_T) input contract. A new adapter/data type must construct baseline/post snapshots from the independently evaluated `P_tau) and preserve history × Z_T × common-R identity, completeness and unknown-state semantics.

### 3.4 Trajectory

The existing trajectory engine uses Reach potentials and common-random-number logic for route selection/execution. Its factorial adapter is keyed to the existing history/vector/common-R structure. The underlying route/trajectory logic is a reuse candidate, but a new `Z_T) adapter must:
- preserve the same baseline history and common exogenous random stream across both potential arms;
- bind every trajectory to the exact direct-intervention structural/Reach object;
- ensure the new assignment is not substituted for D2-Z or a g_A coordinate;
- retain unknown/unsupported states without treating them as unreachable.

### 3.5 EventHistory and VCONT composition

`EventHistory` is a versioned, ordered functional-transition history with an exact Generator-side transition manifest. The audited complete pipeline composes D2 potential EventHistories by unit × D2-Z with direct-g_A policy EventHistories by history × policy-vector × common-R.

`materialize_c10s_complete_world_from_dgp` is explicitly a D2 and direct-`g_A` pipeline. It calls the existing D2 world builder and checks the D2 mechanism identity. It does not expose a `Z_T) treatment axis or a direct-`Z_T) EventHistory contract.

Consequently:
- existing D2 and g_A EventHistories cannot be relabelled as `Z_T);
- a new EventHistory generator/adapter must record the `Z_T) assignment, the pre-attempt structural conditions, the independently derived `P_tau)/`T_acc), and subsequent downstream transitions with exact identities and ordering;
- the B1 VCONT scoring/evaluation components may be reuse candidates only after a source-level compatibility review confirms they can consume the new potential histories without using D2-Z as the treatment contrast or leaking downstream installation into `P_tau`.

A separate orchestrator is required. Calling the current full pipeline unchanged would preserve the wrong intervention axis and treatment identity.

## 4. Feasibility matrix

| Component | Reuse disposition | Required action |
|---|---|---|
| Existing `SyntheticWorldConfig` / q_X history shape | CONDITIONAL DESIGN REFERENCE ONLY | Create new world/DGP/roster/history identities; specify new pre-Z `C_deploy_slot`; re-evaluate q_X support and interference |
| `D2Baseline.c_resource` and D2 technical predicates | NOT REUSABLE AS `C_deploy_slot` | Keep original semantics; add independent field in new DGP |
| D2 structural potential generator | NOT REUSABLE FOR `Z_T) | New direct structural-potential builder deriving `P_tau) before Reach |
| g_A factorial structural generator | NOT REUSABLE FOR `Z_T) | New history × Z_T × common-R structural potential contract |
| Low-level `StructuralReachabilityEngine` | REUSABLE IN PRINCIPLE | New adapter builds snapshots from derived `T_acc(z)` |
| Higher-level factorial Reach adapter | CONDITIONAL | New direct-Z_T adapter/key schema; no g_A relabelling |
| Underlying trajectory/route logic | REUSABLE IN PRINCIPLE | New Z_T adapter and same-history/common-R identity checks |
| Existing factorial trajectory adapter | CONDITIONAL | Replace vector key with direct-Z_T potential identity |
| D2 / g_A EventHistory | NOT REUSABLE AS Z_T HISTORY | New generator, event IDs, assignment identity and ordered transitions |
| B1 VCONT scoring/evaluator | CONDITIONAL REUSE CANDIDATE | Audit functional inputs and create a Z_T paired-potential adapter |
| Existing Evidence Bundle / hash / replay controls | REUSABLE AFTER SCHEMA EXTENSION | Add Z_T identity, P_tau evidence and exact key binding |
| Existing end-to-end D2/g_A orchestrator | NOT A DROP-IN | Build a new, separately versioned direct-Z_T orchestrator |

## 5. Conditions for preserving the same baseline histories

The same baseline *history content* could be used as a design template for both potential arms only if all of the following are satisfied in a newly identified DGP:

1. Each history has a pre-intervention `C_deploy_slot` field distinct from every D2 resource/install field.
2. Both potential arms retain identical target identity, package identity/version, baseline target state, compatibility, authorization, signature/integrity, analytical level and all non-target context/conditions.
3. Only `C_deploy_slot` differs between `I_T(0)` and `I_T(1)`.
4. The same baseline history reference and common exogenous stream are paired across both `Z_T) potentials.
5. Existing D2-Z is held at one explicitly common, invariant configuration (or removed from the direct-Z_T outcome path); it must not vary with `Z_T).
6. D2/g_A functional rules cannot read `Z_T), and the new direct-Z_T EventHistory is not generated by the D2/g_A rule path.
7. The VCONT scorer's opportunity, timing and scoring semantics are invariant; any influence of the focal package is through the declared downstream trajectory mechanism, not a direct assignment-to-score shortcut.
8. The unit/cluster structure reflects any shared deployment slot. If a slot is shared across multiple units, assignment/interference must be cluster-level or otherwise explicitly modelled.

These conditions have not yet been demonstrated. The current fixed `H0) fixture has a possible simple baseline shape, but its source identity and D2 semantics cannot be reused as though it already contained the new structural field.

## 6. Important semantic correction to the design draft

The phrase “installation and activation” identifies the **candidate transformation operation**. It must not mean that successful installation is already true in the accessibility snapshot.

The correct temporal distinction is:

- **Pre-attempt accessibility:** whether the frozen operation `TAU-FOCAL` is structurally admissible from `S,C,L), using `P_tau`.
- **Subsequent realization:** whether an actor attempts, receives, installs, activates or executes the package. These are downstream events and are not inputs to `P_tau`.

The proposed predicate may include the dedicated slot plus the other preconditions only where their existence is independently established before assignment. If package delivery/receipt or installation is required before the operation is even a candidate, the transformation definition and temporal boundary must be revised; do not hide those events inside a binary accessibility flag.

The resource intervention is a synthetic D5.2-S candidate only if the assignment itself changes the structural availability of the dedicated deployment slot and all material components are either part of the structural accessibility change or explicitly bounded. The D5.2-S extension requires independent reconstruction of both `T_acc) states and an audit of residual direct paths.

## 7. Required new surfaces before implementation

A later implementation proposal must specify, at minimum:

1. A new DGP/world/roster identity and a pre-Z history schema with the dedicated deployment-slot condition.
2. A transformation card for `TAU-FOCAL`: package artifact/version, source/target state, installation/activation operation, target boundary, dependencies, preconditions, errors, reversibility/rollback, actor and event-window semantics.
3. A deterministic tri-state `P_tau(S,C,L)) with provenance and an information firewall; no D2 post-stage, receipt, attempt, install, `C_dep*`, `A_f_post`, Reach, trajectory, EventHistory outcome or VCONT input.
4. A direct `Z_T) potential builder and history × Z_T × common-R object-key contract.
5. A new Reach adapter, trajectory adapter and EventHistory generator.
6. A B1 VCONT compatibility proof and a separate direct-Z_T orchestration/bridge contract.
7. A material-component, residual-path and interference audit, including whether the dedicated slot changes any other system capability.
8. A separate DGP/protocol review and explicit authorization before any simulation, calibration, assignment generation or scientific execution.

## 8. Gate disposition and next operation

| Gate | Disposition |
|---|---|
| Transformation choice | USER-SELECTED DESIGN DIRECTION; detailed transformation card still open |
| `P_tau) semantic completeness | OPEN |
| Distinct deployment-slot field | OPEN |
| D2/g_A isolation | NOT DEMONSTRATED |
| Direct-Z_T structural builder | NOT IMPLEMENTED |
| Reach/trajectory adapters | CONDITIONAL REUSE |
| Z_T EventHistory | NOT IMPLEMENTED |
| B1 VCONT compatibility | OPEN |
| New DGP/protocol authorization | NOT GRANTED |
| Scientific execution | NOT AUTHORIZED |

**Next operation:** perform a field-level B1 VCONT/EventHistory dependency audit, identifying exactly which functional-state fields and transitions can be reused without importing D2-Z or g_A as the treatment. Then consolidate the new DGP's pre-Z schema and the direct-Z_T object contracts. Do not write code or generate data until the new DGP and protocol have an explicit governance authorization.

## 9. Governance boundary

- This is a research-branch read-only audit record.
- No RMA, Evidence→Claim Matrix, traceability, STATUS, Decision Record or `main` artifact was changed.
- No code, tests, DGP, data, assignments, roster, calibration or scientific execution was created or run.
- Existing theta_A frozen source identities, assignment bank and historical records remain unchanged.
- C09 remains PASS at its bounded level; C10 remains OPEN.
