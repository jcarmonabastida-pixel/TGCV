# C10-S — Canonical F/P_tau Source-Mapping Audit for Direct Z_T (Draft 001)

**Status:** READ-ONLY SOURCE AUDIT — CURRENT CODE DOES NOT IMPLEMENT THE REQUIRED DIRECT ACCESSIBILITY MAPPING / DESIGNABLE PATH IDENTIFIED / NO IMPLEMENTATION AUTHORIZED  
**Date:** 2026-12-01  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Scope:** `T_acc = {τ ∈ U_tau | P_tau(S,C,L)=1}`, `TAU-FOCAL`, `C_deploy_slot`, direct intervention `Z_T`, existing structural/Reach/trajectory code.  
**Canonical basis:** `TGCV_CONTRIBUTION_FORMALIZATION_GATE_v0.1.md`; RMA v3.38; adopted D5.2-S; direct-Z_T design contracts.  
**Execution boundary:** source inspection only. No code, tests, fixtures, DGP/data, calibration, assignments, roster, workflows or scientific execution changed/run.

## 1. Executive conclusion

**The current C10-S code does not implement the canonical outcome-independent mapping from `S,C,L,U_tau` through `P_tau` to `T_acc` for direct `Z_T`.** It has reusable structural and Reach abstractions, but the focal accessibility state is currently supplied as a Boolean state on a `U/TRANSFORMATION` atom and then checked against the existing D2 `focal_accessible_pre` / `A_f_post` truth. That is not an independent `P_tau(S,C,L)` evaluator.

This is a genuine implementation gap, not evidence that the intervention is impossible. A coherent design remains available:

1. keep `TAU-FOCAL` as a fixed, ex-ante candidate transformation in `U_tau` in both arms;
2. represent the deployment entitlement and all other preconditions as explicit typed structural/context conditions in `C` (and target/package state in the appropriate `S`/context representation);
3. evaluate a new outcome-blind, tri-state `P_tau` from those fields;
4. derive `T_acc` membership from the predicate;
5. only then adapt the derived accessibility result into the existing low-level Reach input.

The recommended slot remains a logical entitlement over a common pre-existing opportunity, subject to resource-equivalence and interference evidence. It is not to be written directly into the transformation's accessible-state field.

**Disposition:** `CANONICAL_F_PTAU_MAPPING_NOT_IMPLEMENTED / DIRECT_ZT_PREDICATE_ADAPTER_REQUIRED / STRUCTURAL_AND_REACH_LOW_LEVEL_REUSE_PLAUSIBLE / COHERENT_OPERATOR_DESIGNABLE_CONDITIONALLY`.

## 2. Canonical source rule

The formalization gate establishes:
- a transformation is defined independently of membership in `T_acc`;
- `P_tau` cannot be defined as execution or as “belongs to `T_acc`”;
- accessibility must be evaluable before execution;
- a frozen `(S,C,L,τ)` representation must yield a reproducible truth value;
- `T_acc,t = {τ ∈ U_tau | P_tau(S_t,C_t,L)=1}`;
- `τ ∈ T_acc` does not imply execution, and execution does not define accessibility.

Therefore a direct treatment that writes `accessible_state=1/0` or the `TAU-FOCAL` atom state from assignment is not sufficient. The assignment must change a structural/context input; the predicate must independently derive membership.

## 3. Source-level code findings

### 3.1 Existing transformation/Reach representation

In `03_EXPERIMENTS/C10-S/harness/c10s_synthetic_components.py`:

- `StructuralTransformation` contains `transformation_id`, semantic version, snapshot ID and `accessible_state` (tri-state). It is an already-adjudicated accessibility input to Reach, not a P_tau evaluator.
- `StructuralSnapshot` contains a finite tuple of `StructuralTransformation` rows, target boundary/context, catalog version, completeness declarations and potential identity. Its potential axis currently accepts only `Z` or `G_A`.
- `StructuralReachabilityEngine` consumes the structural snapshot and route predicates. It can be reused downstream only after the direct-Z_T predicate has produced the accessibility state.
- The source does not define a `P_tau` type, `P_tau(S,C,L)` evaluator, typed precondition evidence object, or an explicit link from `C_deploy_slot` to candidate membership.

### 3.2 Existing structural atoms and D2 generator

The same module defines:
- `StructuralAtom(component, canonical_id, semantic_type, semantic_version, state, attributes)`, with components `U/R/C/X` and tri-state state;
- `TransformationalStateSnapshot`, which retains U/R/C/X atoms and completeness but also restricts potential axis to `Z` or `G_A`;
- `TransformationalDeltaEngine`, which diffs the paired atom snapshots and requires matching world/unit/axis/boundary/context/catalog.

The current `generate_d2_structural_potential_pairs`:
- reads the existing D2 potential stage;
- creates the focal `U/TRANSFORMATION` atom using `focal_accessible_pre` at baseline and `A_f_post` post;
- therefore supplies accessibility truth directly from D2 state, rather than deriving it from the new deployment-slot/compatibility/authorization/integrity/configuration conditions;
- validates that the atom matches the D2 truth.

This is valid for its existing D2 contract but cannot be repurposed as direct `Z_T` treatment or represented as a new independent P_tau mapping.

### 3.3 Functional history

In `c10s_functional_history.py`:
- the functional-history source vocabulary is `D2 | G_A | G_M | TRAJECTORY`;
- there is no `Z_T` source or direct structural-accessibility potential identity;
- empty rule subsets are explicitly meaningful null mechanisms, and no accessibility-to-admission mapping is silently built in.

The generic `FunctionalState`, `EventHistory`, `EventHistoryGenerationSpec`, event materializer and B1 interval adjudicator are reusable at their declared boundary. A direct-Z_T event adapter/rule must be added separately and must produce state changes from actual controller events, not from assignment or P_tau alone.

### 3.4 Integrated harness and legacy bridge

The integrated harness retains `theta_a_truth` as absent in its current focal accessibility-value bridge. The existing bridge and estimator answer the previous `g_A/theta_A` question, not the new direct-Z_T `theta_T` estimand.

No existing end-to-end direct-Z_T structural-potential → Reach → trajectory → EventHistory → B1/V_CONT → `theta_T` implementation was found in the inspected source files.

## 4. Correct field-to-ontology mapping

The minimum coherent representation should distinguish:

| TGCV object | Proposed direct-Z_T representation | Must not be confused with |
|---|---|---|
| `U_tau` | Immutable candidate catalog containing `TAU-FOCAL` in both arms | Whether the transformation is accessible |
| `S) | Target service identity, baseline state, package absent/inactive, boundary and compatibility-relevant system state | Deployment success |
| `C) | Typed preconditions: compatibility/dependencies, authorization, integrity, configuration prerequisites, deployment entitlement | General resources or post-Z realization |
| `L) | Frozen service/deployment boundary, rules, constraints, resource limits and decision horizon | Enterprise-wide or unrestricted software domain |
| `P_tau` | New deterministic tri-state evaluator over pre-Z invariant fields plus post-Z/pre-attempt entitlement condition | Assignment label itself, installation or B1 |
| `T_acc` | Derived set membership for `TAU-FOCAL` | A U atom's directly assigned Boolean state |
| `Reach` | Existing low-level engine input populated from derived accessibility | Predicate inputs |
| `Trajectory` | Potential downstream path from Reach under frozen dynamics | Actual installation alone |
| `EventHistory` | Direct-Z_T potential history generated by controller/deployment events | Direct assignment-to-state shortcut |
| `V_CONT` | Existing B1 adjudication of event-derived FunctionalState history | Treatment label or package identity |

### 4.1 Recommended structural encoding

- Candidate membership `TAU-FOCAL ∈ U_tau` is fixed and TRUE in both arms.
- The deployment entitlement is a condition atom in `C`, with arm-specific state FALSE/TRUE.
- All other preconditions are typed, evidenced and identical across arms in the primary positive-support pair.
- The predicate computes `P_tau(0)=FALSE` and `P_tau(1)=TRUE` only when all other required conditions are independently TRUE.
- The derived accessibility set is then passed to the existing Reach adapter.
- The U/R/C/X structural snapshot may retain the entitlement as a C atom and the candidate as a U atom, but the exact mapping of `StructuralDeltaEngine` outputs to `ΔT_acc` must be made explicit. A raw structural delta over U/R/C/X must not be automatically renamed `ΔT_acc` if it includes non-membership changes.

This is a proposed ontology mapping. It is not present in the current code.

## 5. Direct-Z_T identity requirements

Do not overload the current `potential_axis="Z"` as direct `Z_T`. The current Z axis is bound to the existing D2 potential generator and exact world/unit/Z contract. Likewise do not reuse `G_A` or its vector/common-R potential labels.

A direct adapter requires:
- new `intervention_id/version` and `Z_T` arm identity;
- new direct-world/DGP identity, independent of the frozen theta_A reference bank;
- paired baseline/arm structural records with the same unit, target mass, `R_common` fingerprint and source evidence;
- explicit direct-Z_T potential keys;
- a P_tau evaluator output record with predicate version, input field references, evaluation time, tri-state result and digest;
- an adapter from the derived T_acc set to Reach, preserving the direct-Z_T identity;
- a separate functional-history source/adapter keyed to the same direct-Z_T potential;
- evaluator-only `theta_T_truth` and assignment-side `theta_T_hat` separation.

The generic low-level algorithms may be reused; identity-bearing wrappers and treatment-specific generators must be new.

## 6. Causal interpretation and D5.2-S

The proposed design can satisfy the D5.2-S architecture if the entitlement is a legitimate structural permission coordinate that itself implements the transition in the accessible transformation set, and every other material intervention component is invariant, represented or explicitly bounded.

Then the primary total-effect estimand is the direct intervention contract's `theta_T(q_X)` on the accepted bounded `V_CONT) Value dimension. A separate mediation estimator is not required for this total effect. Reach/trajectory remain mechanism diagnostics.

If the entitlement actually adds deployment capacity, staff, priority, authorization, budget, information or service resources, the assigned intervention is a broader package and isolated accessibility attribution is blocked. A positive `theta_T` alone cannot repair that design defect.

The legacy `theta_A) estimand and its frozen identities remain separate. No previous `theta_A) roster or seed bank may be reused.

## 7. Source-level disposition

| Requirement | Finding |
|---|---|
| Canonical T_acc/P_tau ontology | Defined in TGCV formalization gate |
| Domain-specific TAU-FOCAL candidate | Defined in branch drafts |
| Typed pre-Z invariant and post-Z/pre-attempt P_tau fields/evidence | Not implemented; partially specified in design drafts |
| Independent P_tau evaluator | Not found in inspected code |
| Direct-Z_T potential identity | Not implemented |
| Current D2 U atom | Directly populated from D2 accessibility truth; not reusable as direct-Z_T P_tau |
| Structural delta and Reach primitives | Reusable only behind new direct-Z_T mapping/identity adapters |
| Trajectory potential engines | Reusable only after direct-Z_T binding adapter and identity reconciliation |
| FunctionalState/EventHistory/B1 materializer | Generic structures reusable; direct-Z_T mechanism source missing |
| Direct theta_T truth/estimator | Not implemented |
| Full direct causal chain | Not implemented |

**Audit result:** `CURRENT_IMPLEMENTATION_NOT_IDENTIFIED`; **design feasibility:** `CONDITIONALLY_DESIGNABLE`. The audit does not conclude that the intervention is impossible. It concludes that the existing code does not yet perform the required independent structural derivation.

## 8. Predicate chronology clarification

The invariant baseline inputs are frozen before randomization. Because the intervention assigns the `C_deploy_slot` condition, that condition cannot be observed as a pre-assignment value. The predicate must therefore be evaluated after the entitlement is applied and before any deployment attempt:

`t_Z ≤ t_P < t_deployment_attempt`.

P_tau reads the assigned structural condition and its evidence, not the assignment label `Z_T` as a shortcut. All other predicate inputs remain frozen pre-Z. This corrects any earlier wording that described the entire P_tau record as pre-assignment; canonical TGCV requires pre-execution, outcome-independent evaluation, not pre-randomization evaluation.

## 9. Required next step

Complete the typed P_tau input/evidence schema and exact U/C/S/L mapping, including the slot's shared-opportunity ownership and interference unit. Then write a schema-only contract for the direct-Z_T structural pair and predicate output. The contract must preserve the invariant candidate catalog, vary only the entitlement condition in the primary positive-support pair, and show that the derived membership—not assignment—feeds Reach.

Only after that contract passes source coverage should implementation be separately authorized. Do not edit the existing D2 generator, `g_A` mapping, legacy theta_A bridge, B1 adjudicator or historical benchmark.

## 9. Authorization boundary

This is a read-only source audit and design recommendation. It authorizes no code modification, test, fixture, DGP/data generation, calibration, assignment/roster creation, workflow dispatch or scientific execution. It does not modify main, RMA, Matrix, traceability, STATUS, DEC, D5.2-S or TGCV Core.

`scientific_execution=false`  
`DGP_generation_authorized=false`  
`calibration_authorized=false`  
`workflow_dispatch_authorized=false`  
`main_write_authorized=false`  
`claim_promotion_authorized=false`

**Disposition:** `CURRENT_IMPLEMENTATION_NOT_IDENTIFIED / COHERENT_DIRECT_OPERATOR_CONDITIONALLY_DESIGNABLE / NEW_PTAU_AND_ZT_ADAPTER_REQUIRED / DESIGN_ONLY`.
