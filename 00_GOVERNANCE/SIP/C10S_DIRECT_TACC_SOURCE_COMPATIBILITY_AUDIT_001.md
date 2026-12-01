# C10-S — Direct T_acc Source Compatibility Audit 001

**Status:** READ-ONLY SOURCE AUDIT — PARTIAL COMPATIBILITY / DESIGN DECISION REQUIRED  
**Date:** 2026-12-01  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Audited branch head before this record:** `6de88e57e9ec04569fc6431ad9b0a26b5a7b57c6`  
**Canonical main state:** RMA v3.38; Evidence→Claim Matrix v1.47; RMA traceability v3.38; C09 bounded empirical causal support; C10 `ΔT_acc → ΔV` OPEN  
**Execution:** no tests, DGP generation, calibration, assignments or scientific execution performed.

## 1. Question and conclusion

This audit asks whether the existing synthetic C10-S implementation contains a coherent structural object that can be assigned directly as an accessibility intervention, without using the existing `g_A` policy vector as the treatment.

**Conclusion: a direct intervention is technically representable at the focal structural-atom level in the positive fixture, but the current implementation does not yet contain a direct-`T_acc` assignment/estimator contract.** The current `g_A` mapping already writes one explicitly identified `U/TRANSFORMATION` atom and the Reach engine reads that atom's accessibility state independently of trajectory and VCONT. A direct operator could assign that structural atom state without assigning a `g_A` vector. This is a credible D5.2-S-compatible design candidate, not an accepted or executed causal result.

The conclusion is conditional on confirming the semantic interpretation of this atom as the intended accessibility intervention and on creating a separate randomized assignment and potential-outcome contract. It does not justify reusing the `theta_A` estimand, assignment bundle, or oracle as if they were `theta_T`.

## 2. Historical methodological rule

The adopted `TGCV_C09_D5_2_STRUCTURAL_ACCESSIBILITY_INTERVENTION_EXTENSION_001.md` permits direct randomized structural accessibility interventions when assignment implements the structural transition, accessibility states are characterized independently of outcomes/take-up, and material non-accessibility components are represented, separately accounted for, bounded or left unresolved.

The canonical RMA v3.38 KGFS closure is a real-world precedent for this architecture, but it does not validate the synthetic B1 VCONT generator or establish `ΔT_acc → ΔV`.

## 3. Audited source artifacts and identities

| Artifact | Branch/path | Observed identity / relevant scope |
|---|---|---|
| Structural primitives and generator | `03_EXPERIMENTS/C10-S/harness/c10s_synthetic_components.py` | `StructuralAtom`, `TransformationalStateSnapshot`, `TransformationalDeltaEngine`, `GAStructuralTransitionRule`, `generate_factorial_structural_potentials` |
| Focal DGP factory | `03_EXPERIMENTS/C10-S/harness/theta_a_calibration_dgp.py` | `ThetaACalibrationDGPFactory.build_fixture`; positive/alternative/null/negative fixture modes |
| Reach/trajectory composition | `03_EXPERIMENTS/C10-S/harness/c10s_synthetic_components.py` | `evaluate_factorial_structural_reachability`, `evaluate_factorial_potential_trajectories` |
| Functional outcome path | `03_EXPERIMENTS/C10-S/harness/c10s_functional_history.py` | `FunctionalHistoryRule`; explicit G_A and TRAJECTORY sources |
| Current attribution bridge | `03_EXPERIMENTS/C10-S/harness/c10s_accessibility_value_bridge.py` | `adjudicate_accessibility_to_vcont`; policy-specific `theta_A`, not direct-`T_acc` estimator |
| Evidence adapter | `03_EXPERIMENTS/C10-S/harness/c10s_accessibility_evidence_bundle.py` | read-only adapter over cached g_A structural/Reach/trajectory potentials |
| Composition | `03_EXPERIMENTS/C10-S/harness/c10s_world_pipeline.py` | `materialize_c10s_complete_world_from_dgp`; direct-g_A policy/EventHistory path |

Relevant frozen source identities recorded in the branch:
- `c10s_synthetic_components.py`: SHA ``a8e7b6eed8cff15f4f70a7b50bb5d5768ae338d3``;
- `c10s_world_pipeline.py`: SHA `ee875ac60c0b5921fe5931ca15d1793f01dd9bda`;
- `theta_a_calibration_dgp.py`: SHA `d0bc590158d7592e510a280648da009fbbc4f644`;
- `c10s_accessibility_value_bridge.py`: SHA `4dd419b211bd86e8a5ac0d9ccdb844a543a2b328`;
- `c10s_accessibility_evidence_bundle.py`: SHA `03bc7870b7961030d8188e36222f858ce67af98c`.

## 4. What the current structural representation actually does

### 4.1 Structural object

The harness represents structural truth through `TransformationalStateSnapshot` objects containing `StructuralAtom` entries in components `U/R/C/X`. A `StructuralAtom` carries:
- component;
- canonical ID;
- semantic type and version;
- tri-state structural state `1/0/?`;
- explicit attributes.

The `StructuralReachabilityEngine` constructs transformation accessibility predicates from the `U` atoms and evaluates them separately from applicability, relation and temporal-feasibility predicates. It does not infer accessibility from execution, trajectory, outcome or Value.

This means the existing executable representation is an explicit U/transformation-atom accessibility state. It is **not**, in these audited modules, a general implementation of an explicit function `T_acc = F(S,C,L;U,P_τ)`. The current reconciliation draft's formula should therefore not be treated as an already implemented C10-S contract. If a separate canonical TGCV definition of `F` and `P_τ` is intended to govern this fixture, its exact mapping to these fields remains to be documented.

### 4.2 Existing g_A mapping in the positive fixture

The positive fixture declares:
- focal transformation ID: `TAU-FOCAL`;
- semantic type: `TRANSFORMATION`;
- structural component: `U`;
- baseline state derived from `focal_accessible_pre`, with configured pre-accessibility probability `0.0` (therefore the declared baseline fixture is inaccessible);
- mapping action: `MODIFY`;
- mapped atom state: `1`;
- mapping predicate: complete g_A vector coordinate `0 == 1.0`;
- mapping identity: `TEST-GA-STRUCTURAL-MAP`, version `1`.

The positive fixture's policy vectors are:
- `g_A0 = (0,0,0,0)`;
- `g_A1 = (1,0,0,0)`.

Thus the policy vector is currently the *trigger* for the structural mapping. The vector coordinates have no implicit U/R/C/X meaning; the explicit rule supplies the mapping. The structural post-state changes the `U/TAU-FOCAL` transformation atom, not the Reach or VCONT fields.

The alternative fixture also changes vector coordinate 1 and declares a separate direct functional rule. It is not a clean isolated-accessibility fixture and must not be used as the positive direct-intervention reference without preserving its alternative-path classification.

### 4.3 Downstream chain in the positive fixture

The declared Reach configuration uses:
- transformation universe `("TAU-FOCAL",)`;
- route `ROUTE-FOCAL`, target `TARGET`;
- step `S0 → S1` using `TAU-FOCAL`;
- applicability state `1`;
- no intervening relation atoms;
- temporal feasibility `1`;
- duration `1.0`, horizon `2.0`;
- exhaustive universe/relations/conditions/resources and complete enumeration.

The trajectory configuration and randomization salt are separately versioned and held common across the g_A vector potentials. In the positive functional-history fixture, a trajectory-axis rule changes admission only when the G_A trajectory is `NOT_REACHABLE`; it does not use a direct G_A vector predicate. A separate D2 functional rule is held in the broader functional generator and must be excluded from the g_A-only causal contrast unless explicitly part of the target regime.

This is a stipulated synthetic mechanism. It is not a general empirical mediation identification result.

## 5. Minimal changed-field / invariant-field manifest

| Layer | Direct intervention candidate | Invariant / control | Audit status |
|---|---|---|---|
| Treatment assignment | New binary `I_T∈{0,1}` assigned to the structural intervention, independently of g_A vector coordinates | q_X unit/history identity and randomization strata/probabilities | **Not implemented** |
| Structural atom | `U/TAU-FOCAL/TRANSFORMATION.state: 0 → 1` in intervention arm | canonical ID, semantic version, attributes, boundary/context/catalog identities | **Representable; semantic sign-off required** |
| Other structural atoms | None in the minimal positive fixture | all non-target U atoms; all R/C/X atoms | Empty R/C/X fixture catalogs are marked complete; realism/generalization limited |
| Structural completeness | No change | U/R/C/X completeness declarations remain fixed and true in the fixture | **Representable** |
| Reach predicates | No direct edit | route definition, applicability, relations, temporal feasibility, horizon, enumeration rules | **Representable downstream** |
| Trajectory | No direct edit | route selection/execution rules and common random streams | **Representable downstream** |
| VCONT | No direct edit | EventHistory adjudication, interval grid, B1 continuity rule, observation regime | **Can reuse only after input-contract review** |
| Common regime | No direct edit | exact `R_common` fingerprint and paired exogenous randomness | **Existing machinery available** |
| Policy vector | Not the treatment and not required to define `I_T` | no vector coordinate should be silently assigned semantic meaning by `I_T` | **Must be separated** |

A direct operator at the current fixture level can therefore be expressed as a versioned assignment to the accessibility state of the named U transformation atom, with all other listed structural coordinates held fixed. This is an atom-level synthetic intervention, not a general intervention over every possible transformation space.

## 6. What cannot be reused as-is

1. **g_A assignment:** `ThetaAPolicyAssignmentBundle` randomizes/selects policy vectors. It is not a randomized assignment to `I_T`. A direct experiment needs a new treatment-assignment contract (or a rigorously separated adapter) whose assigned arm is the structural intervention version.
2. **theta_A oracle/estimand:** `compute_theta_a_vcont_truth_from_event_histories` and `THETA_A_QX_GA_RCOMMON_VCONT` bind outcomes to g_A0/g_A1. They cannot be relabelled as `theta_T`.
3. **Accessibility bridge:** it checks g_A vector-to-atom mapping, non-mapped policy coordinates and absence of direct g_A rules. It is policy-attribution adjudication, not a direct structural-intervention estimator.
4. **Existing assignment roster:** no prior theta_A roster or 10,000-identity bank can be repurposed as the direct-intervention roster.
5. **Existing DGP/world identity:** the current world identity binds its configuration, seed commitment and D2 mechanism. A new intervention semantics must not be inserted under an unchanged frozen identity. Reuse the baseline world/history inputs only if a separate compatibility check proves their invariance; give the direct-intervention DGP/estimand/assignment artifacts new explicit identities.

Reusable components, subject to input-contract tests, include structural snapshot/delta validation, U-atom accessibility reconstruction, Reach and trajectory generators, common-R certificates, q_X weighting, B1 VCONT adjudication, evidence hashing and replay infrastructure.

## 7. D5.2-S assessment

| Requirement | Finding |
|---|---|
| Identified assignment to the structural intervention | Not yet present; current assignment is to g_A policy vectors |
| Structural transition implemented by assigned intervention | Atom-level transition is representable; direct assignment operator not yet present |
| T_acc independently reconstructed from structural state | The U/TRANSFORMATION atom state is reconstructed independently of Reach/VCONT; broader F/Pτ semantics are not explicit in these C10-S modules |
| Material non-accessibility components controlled/bounded | Minimal positive fixture changes only the named U atom; broader fixture families and any residual paths require audit |
| Downstream take-up/outcomes not used to define T_acc | Satisfied by the structural snapshot / Reach separation in the audited code |
| Direct effect on B1 VCONT | Not identified by current theta_A bridge; requires a new randomized direct-intervention estimand and oracle |

**G2-T outcome: CONDITIONAL — DIRECT ATOM-LEVEL INTERVENTION IS TECHNICALLY REPRESENTABLE; CAUSAL IDENTIFICATION CONTRACT NOT YET IMPLEMENTED.**

This is not a PASS for scientific identification, not an experiment approval, and not execution authorization.

## 8. Required minimum design decision before code

1. Confirm that the target construct for this prototype is the accessibility state of a named `U/TRANSFORMATION` atom (initially `TAU-FOCAL`), rather than a broader multi-component `T_acc` object requiring explicit `F/P_τ` semantics.
2. Define two intervention versions that differ only in that pre-declared accessibility state, with a coherent structural snapshot for each arm.
3. Add a new direct assignment contract that randomizes `I_T`, not `g_A`; preserve q_X, common-R and all common random streams.
4. Generate paired potential structural snapshots, Reach, trajectories and B1 EventHistory/VCONT under both intervention versions for the same histories.
5. Add a new evaluator-side truth bundle and estimand identity for `theta_T`; keep the current `theta_A` bridge unchanged.
6. Reconcile positive/null/adverse/co-intervention/no-first-stage/support scenarios with this direct treatment definition.
7. Only after design approval, separately specify calibration metrics, sample/replication plan, seed roster and thresholds. No theta_A identity/roster may be reused.

## 9. Decision and authorization boundary

This audit is read-only. It does not change code, frozen DGP identities, the theta_A protocol, RMA, Evidence→Claim Matrix, traceability, STATUS or `main`.

`scientific_execution=false`  
`execution_authorized=false`  
`DGP_generation_authorized=false`  
`calibration_authorized=false`  
`workflow_dispatch_authorized=false`  
`main_write_authorized=false`  
`claim_promotion_authorized=false`
**Recommended next operation:** make the explicit design decision in §8.1. If the intended construct is the named U/transformation accessibility state, amend the direct-intervention reconciliation to use the audited atom-level ontology and then draft the direct assignment/paired-potential contract. If the intended construct is broader `T_acc`, first supply and bind the exact frozen `F/P_τ` operationalisation to the C10-S structural snapshots.
**Recommended next operation:** make the explicit design decision in §8.1. If the intended construct is the named U/transformation accessibility state, amend the direct-intervention reconciliation to use the audited atom-level ontology and then draft the direct assignment/paired-potential contract. If the intended construct is broader `T_acc), first supply and bind the exact frozen `F/P_τ) operationalisation to the C10-S structural snapshots.
