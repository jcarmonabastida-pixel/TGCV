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


## 10. Direct-Z_T structural and Reach interface — minimal non-relabelled design

**Status:** design proposal derived from the source audit; not frozen, not implemented, not authorized for implementation. This section resolves the next interface question without modifying the existing D2/g_A contracts.

### 10.1 Key source fact: Reach is more reusable than its declared input type suggests

The current `StructuralReachabilityEngine.evaluate` implementation uses only the following snapshot surface:

- `validate()`;
- `snapshot_id` and `snapshot_version`;
- `transformations` (each with `transformation_id`, `snapshot_id`, `accessible_state`);
- `horizon`;
- `catalog_is_exhaustive`.

It does **not** inspect `potential_axis`, `potential_z` or `potential_label` inside the route-evaluation algorithm. The current annotation nevertheless requires `StructuralSnapshot`, whose validator admits only `Z` and `G_A`.

This means the route-evaluation kernel is separable from the legacy potential-axis identity. The minimal safe extension is a new, first-class `DirectZTReachInput` contract (or Protocol) implementing the exact validated Reach input surface, with its own `DirectZTPotentialKey`. The engine's typed input can then be generalized to that protocol without weakening or changing `StructuralSnapshot.validate()`. The direct input must not subclass, instantiate or relabel itself as a legacy Z/G_A potential.

A direct Reach result must be wrapped as `DirectZTReachPotential(key, snapshot_ref, reach_result, r_common_ref, route_config_ref)`, because `ReachabilityResult` itself carries snapshot identity but not the complete direct-Z_T potential key. Pair validation must bind every result to exactly one direct potential arm.

### 10.2 Canonical direct identity and structural records

Use separate immutable types:

1. **`DirectZTPotentialKey`**: `world_id/version`, `dgp_id/version`, `intervention_id/version`, `unit_id`, `baseline_history_ref`, `potential_arm ∈ {0,1}`, and `r_common_id/version/fingerprint`. It must not contain realized `z_t`, `assignment_id` or `R_assign`.
2. **`DirectZTUnitBaseline`**: the single owner of the frozen `U_tau) candidate catalog, target/service/boundary identity, K1–K6 truth and evidence, `L) constraints, common opportunity/owner/resource manifest, service-request process, common deployment-claim schedule, and shared `R_common) reference.
3. **`DirectZTArmStructuralState`**: the direct potential key, the one arm-specific entitlement evidence reference for K7, and references (not copies) to all invariant baseline fields.
4. **`DirectZTPredicateResult`**: predicate/rule version, direct potential key, evaluation time, candidate-membership guard, seven tri-state leaves K1–K7, source/evidence references, aggregate `P_tau ∈ {TRUE,FALSE,UNKNOWN}), and deterministic digest.
5. **`DirectZTAccessibilityPotential`**: direct key, predicate result, `T_acc) membership map/set with explicit UNKNOWN membership, and its digest.

The candidate `TAU-FOCAL` remains fixed in `U_tau) in both arms. K1–K6 remain owned by the shared baseline. K7 is derived from the arm's token evidence, never assigned as an independent Boolean. The evaluator runs after the intervention is applied and before any deployment attempt; it reads the structural evidence, not the assignment label.

### 10.3 Accessibility derivation and ΔT_acc — do not reuse generic structural delta as the answer

For the singleton candidate universe:

- `P_tau=TRUE`: membership of `TAU-FOCAL` in `T_acc) is TRUE;
- `P_tau=FALSE`: membership is FALSE;
- `P_tau=UNKNOWN`: membership remains UNKNOWN, not empty/false.

The direct contrast is derived only from the two predicate-backed membership results:

- arm 0 FALSE and arm 1 TRUE: confirmed focal accessibility gain;
- equal determinate membership: no `ΔT_acc) for this candidate;
- either membership UNKNOWN: `ΔT_acc) is UNKNOWN.

Do **not** use `TransformationalDeltaEngine` as the direct `ΔT_acc) adjudicator. That engine diffs all U/R/C/X atoms, currently enforces legacy Z/G_A potential identity, and returns a broad structural-state delta. A change in the C-component entitlement atom is not itself `ΔT_acc`; only the independently evaluated change in `T_acc) membership is. The generic structural delta may remain a separate diagnostic after its identity contract is safely adapted, but it is not the accessibility estimand/first stage.

A pair in which K1–K6 are not all TRUE is not forced into the desired contrast: K7 may differ while `P_tau) remains FALSE or UNKNOWN. Preserve that result and report the first-stage/support status over the complete ex-ante `q_X); do not filter units post hoc to manufacture an accessibility transition.

### 10.4 Minimal Reach adapter

The adapter performs only this projection:

`DirectZTAccessibilityPotential → DirectZTReachInput`

For each declared candidate transformation it creates a `StructuralTransformation` row whose `accessible_state` is the derived predicate-backed membership (1/0/?), never the raw K7 value, assignment label, installation state or outcome. It then supplies the existing frozen route templates, relation/applicability predicates, horizon and completeness declarations to `StructuralReachabilityEngine`.

The direct input's `validate()` must enforce:

- the exact direct potential key and candidate catalog;
- one unique transformation row per candidate and matching snapshot ID;
- tri-state membership with UNKNOWN preserved;
- the same baseline, boundary, context, route/catalog version, horizon and common exogenous references across the paired arms;
- no outcome, selection, execution or Value field in structural inputs;
- explicit completeness flags; absence is FALSE only when the relevant universe/evidence is declared complete.

The resulting `ReachabilityResult` is wrapped with the direct key and the exact predicate/accessibility digest. This preserves the direct identity end to end while leaving the existing `StructuralSnapshot` and D2/g_A validators unchanged.

### 10.5 Trajectory reuse boundary — logic reusable, generators not drop-in

The current D2 and factorial trajectory generators reuse route-selection/execution logic, but their public potential types and identity keys are respectively `(unit,Z,target)` and `(history,vector,R_common,target)`. Their random draws are derived from the legacy world seed/configuration path; they are not a first-class direct-Z_T potential generator with an explicit paired `R_common) input.

Create `DirectZTTrajectoryPotential` keyed by `DirectZTPotentialKey + target_state + exact Reach ref + R_common ref`. A new adapter may reuse the route/step state-machine logic only after extracting it into a kernel that receives explicit common random variates keyed independently of `potential_arm` (unit, target, route, step, event). Both potential arms must receive the same exogenous draw for the same paired event; treatment-specific outcomes may still differ because the reachable/confirmed route sets differ. Keep `R_assign` completely separate. Do not relabel or instantiate `FactorialPotentialTrajectory` or `D2PotentialTrajectory` as direct-Z_T.

A completed Reach or trajectory result is not proof of installation, activation or controller operation. The deployment lifecycle must be emitted as downstream, provenance-bearing events; no direct assignment from `P_tau), Reach or trajectory to `FunctionalState` is permitted.

### 10.6 EventHistory and V_CONT boundary

The generic `EventHistoryGenerationSpec`/`generate_event_history` is a valid downstream materializer if a new direct-Z_T mechanism supplies a complete explicit sequence of controller/service state changes and causal provenance under the direct potential ID. The current `FunctionalHistoryRule` remains D2/g_A/G_M/TRAJECTORY-specific and must not be relabelled.

The current `adjudicate_intervals` implementation requires a complete history and emits binary interval truth with point bounds; it does not implement the full direct-Z_T UNKNOWN/bounds contract. Reuse it only for an explicitly complete ideal-observation regime after that regime is separately frozen. Otherwise a tri-state/bounds-preserving direct evaluator is still required. Gate 131's imperfect-S3 limitation is unchanged.

### 10.7 Causal interpretation — D5.2-S is conditional, not automatic

The adopted D5.2-S rule permits the randomized assignment itself to implement the structural accessibility transition and does not require an additional mediation estimator for the total effect. It also explicitly prohibits relabelling a treatment-package effect as an accessibility effect without auditing all material intervention components.

Accordingly:

- `theta_T(q_X)` is first the ITT of the randomized `Z_T) entitlement intervention on the bounded `V_CONT) outcome dimension.
- It can be interpreted as the total effect of a **structural accessibility intervention** only if the independent predicate reconstruction demonstrates the assigned change in `T_acc), and all material components are either represented within that accessibility change, separately accounted for, explicitly bounded, or shown not to create residual direct paths.
- If the entitlement changes resources, capacity, priority, authorization, support, timing, service quality or another material path outside the represented accessibility transition, the result is an intervention-package effect (or remains unidentified for isolated accessibility attribution); a positive `theta_T) does not repair that defect.
- Reach and trajectory are mechanism diagnostics; their contrasts alone do not prove mediation.
- The accepted Value mapping remains bounded to continuity of service-admission capability measured by `V_CONT), not all TGCV Value.

Thus D5.2-S is the design route, not a pre-awarded PASS for this synthetic prototype. The material-path isolation audit and direct predicate/first-stage evidence remain mandatory before an accessibility-attribution interpretation can be accepted.

### 10.8 Minimal implementation sequence after separate authorization

1. Freeze the direct identity/baseline/arm/predicate schema and the positive-support/UNKNOWN rules.
2. Implement the independent token verifier and tri-state `P_tau) evaluator.
3. Implement direct accessibility membership and `ΔT_acc) derivation.
4. Add the Reach input Protocol and direct-key wrapper; retain legacy snapshot validators unchanged.
5. Add a direct trajectory adapter with explicit paired `R_common) variates.
6. Add the deployment/controller event adapter and direct EventHistory materializer.
7. Implement tri-state/bounds-preserving V_CONT truth and the Analyzer/evaluator firewall.
8. Only after design and source-coverage gates pass, seek explicit implementation/technical-validation authorization. Scientific execution and DGP generation remain separately unauthorized.

**Disposition:** `DIRECT_ZT_IDENTITY_WRAPPER_REQUIRED / REACH_KERNEL_REUSE_FEASIBLE_VIA_PROTOCOL / DIRECT_DELTA_TACC_MUST_DERIVE_FROM_PTAU_MEMBERSHIP / TRAJECTORY_KERNEL_REUSE_CONDITIONAL_ON_EXPLICIT_R_COMMON / EVENTHISTORY_GENERIC_REUSE_CONDITIONAL / D5_2_S_ATTRIBUTION_CONDITIONAL / DESIGN_ONLY`.

No code, tests, fixtures, DGP/data, calibration, assignments, seed/roster, workflow dispatch or scientific execution is authorized or performed by this section.


## 10.9 Binary T_acc membership and unresolved-evidence boundary

The canonical formalization defines `T_acc` by membership where binary `P_tau=1`. The unresolved evidence state introduced in the direct-Z_T implementation contract is not a third membership value.

Accordingly, the earlier §10.3 shorthand “membership remains UNKNOWN” and §10.4 requirement for a tri-state `accessible_state` are superseded:

- If `P_tau_value=1), the candidate's `T_acc` membership is TRUE/1.
- If `P_tau_value=0), the candidate's `T_acc` membership is FALSE/0.
- If the predicate evaluation is UNRESOLVED, no `T_acc) membership value is materialized for that candidate. The direct accessibility snapshot is blocked for that potential; report support/identification as unresolved or NOT_IDENTIFIED. Do not pass `?` as the focal transformation's `accessible_state`.

This does not remove legitimate UNKNOWN states from downstream Reach. Reach may still be unknown because applicability, relations, resources, route catalog completeness or search enumeration are unresolved. Those are Reach-level uncertainty states, not uncertainty in the binary TGCV predicate or in a materialized `T_acc) membership.

The direct Reach adapter must therefore:
1. require a determinate binary `P_tau_value) for every candidate included in the direct structural snapshot;
2. map only 0/1 to `StructuralTransformation.accessible_state` for `TAU-FOCAL`;
3. fail closed before invoking Reach if predicate evidence is unresolved;
4. preserve the direct potential key and predicate/evidence digest in the wrapper;
5. permit Reach's own downstream unknown route/applicability results where its existing algorithm supports them.

**Disposition:** `P_TAU_BINARY / T_ACC_MEMBERSHIP_BINARY / UNRESOLVED_EVIDENCE_BLOCKS_ACCESSIBILITY_SNAPSHOT / REACH_UNKNOWN_REMAINS_DOWNSTREAM / DESIGN_ONLY`.
