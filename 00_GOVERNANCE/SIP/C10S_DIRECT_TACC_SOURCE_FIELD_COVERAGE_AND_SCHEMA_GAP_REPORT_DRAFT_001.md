# C10-S — Direct Z_T Source-Field Coverage and Schema-Gap Report (Draft 001)

**Status:** UPDATED READ-ONLY RECONCILIATION — COVERAGE INCOMPLETE / DIRECT-Z_T ISOLATION NOT IMPLEMENTED / SCHEMA NOT FROZEN / IMPLEMENTATION NOT AUTHORIZED  
**Date:** 2026-12-01  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Scope:** Direct structural accessibility intervention `Z_T), `TAU-FOCAL`, `PKG-FOCAL-v1), `P_tau), Reach/Trajectory, functional EventHistory and `V_CONT).  
**Canonical scientific boundary:** RMA v3.38; Evidence→Claim Matrix v1.47; C09 bounded empirical causal support; C10 `ΔT_acc → ΔV` OPEN.  
**Execution boundary:** design/reconciliation only. No code, tests, DGP/data, calibration, assignments, roster, workflow dispatch or scientific execution changed/run. No main/canonical governance write.

## 1. Executive result

The proposed two-arm manifest has **substantial but incomplete source-field coverage**. It captures the central paired-potential identities, the seven structural predicate leaves plus candidate-membership guard, the intended slot contrast, common-R, Reach/trajectory bindings, EventHistory/B1/V_CONT identities and several important resource invariants. The subsequent read-only intervention-isolation review (same branch) confirms that the critical opportunity, entitlement-token, attempt-process and P_tau invariants remain contractual rather than executable: the current source has no direct-Z_T implementation or validator.

The user has accepted the two-layer reporting direction: (A) preserve the all-unit primary `theta_T(q_X)` effect on V_CONT, without Need_preZ filtering/adjustment; (B) keep purpose-aligned Value relevance separate, with `Need_preZ=1` as the candidate target and its own ex-ante population/weights/support contract. Layer B remains a governance/design gate; this acceptance does not amend DEC-C10-095…103 or authorize implementation/execution.

It is **not ready for schema freeze or validator implementation**. This audit finds five blocking issues:

1. **Transformation/slot semantic reconciliation:** the transformation card now consolidates the package as a service admission-management module whose acquired capability is state-aware admission control, and the slot as a resource-neutral entitlement to a pre-existing opportunity. The remaining gap is not conceptual wording but operational evidence: unique opportunity ownership, token validity, non-rival allocation and assignment-independent attempt generation must be represented and verified.
2. **P_tau completeness:** the current design now specifies seven structural leaves (identity, source state, compatibility/dependencies, authorization, integrity, configuration prerequisites, entitlement) plus a separate candidate-membership guard. The original structural draft's six-leaf shorthand after candidate membership must be reconciled in the schema; no prerequisite may be omitted or counted twice.
3. **Functional/EventHistory source coverage:** generic FunctionalState, EventHistory and temporal adjudication structures are reusable, and the field dictionary now binds the direct-Z_T process identities. A direct-Z_T event adapter and a shared, assignment-independent deployment-attempt schedule are still not implemented.
4. **Assignment/measurement/estimator coverage:** the two-arm structural record is not a complete assignment or observation schema. Randomization probabilities, strata/unit, estimator, truth firewall, observation regime, B1 grid/horizon and missingness/measurement handling require explicit linked contracts.
5. **Current code is not a direct-Z_T implementation:** source inspection confirms the structural potential axes are `Z/G_A`; FunctionalHistoryRule accepts `D2/G_A/G_M/TRAJECTORY`; the integrated harness explicitly leaves `theta_a_truth` absent in its accessibility-value bridge. No existing end-to-end direct-Z_T pipeline is established. The isolation review additionally confirms no executable opportunity ownership/non-rivality check, token-evidence verifier, paired attempt-schedule invariant, direct-Z_T P_tau evaluator or fail-closed arm-diff validator.

**Disposition:** `SOURCE_COVERAGE_PARTIAL / RESOURCE_NEUTRAL_ENTITLEMENT_TYPED_BUT_UNVERIFIED / SEVEN_LEAF_P_TAU_SCHEMA_PROPOSED / ATTEMPT_PROCESS_INVARIANCE_SPECIFIED_NOT_IMPLEMENTED / FUNCTIONAL_ADAPTER_MISSING / ASSIGNMENT_AND_MEASUREMENT_CONTRACT_INCOMPLETE / NO_SCHEMA_FREEZE`.

## 2. Source set actually reconciled

### Canonical governance and scientific boundary (main)

- `00_GOVERNANCE/README.md`
- `00_GOVERNANCE/CHATGPT_BOOTSTRAP.md`
- `00_GOVERNANCE/CANONICAL_STATE.json`
- `STATUS.md`
- `00_GOVERNANCE/rma/TGCV_RMA_v3.38.md`
- `00_GOVERNANCE/EVIDENCE_TO_CLAIM_MATRIX_v1.47.md`
- `00_GOVERNANCE/decisions/DEC-C10-S-THETAA-EXEC-001.md`
- `00_GOVERNANCE/SIP/TGCV_C09_D5_2_STRUCTURAL_ACCESSIBILITY_INTERVENTION_EXTENSION_001.md`
- `00_GOVERNANCE/SIP/C10_S_VCONT_S3_MEASUREMENT_IDENTIFICATION_SUFFICIENCY_AUDIT_GATE_131_DRAFT_001.md`

### Direct-Z_T research-branch design sources

- `C10S_DIRECT_TACC_ASSIGNMENT_AND_POTENTIAL_OUTCOME_CONTRACT_DRAFT_001.md`
- `C10S_DIRECT_TACC_TAU_INSTALL_STRUCTURAL_ACCESSIBILITY_SPEC_DRAFT_001.md`
- `C10S_DIRECT_TACC_TAU_FOCAL_ADMISSION_MODULE_FUNCTIONAL_SPEC_DRAFT_001.md`
- `C10S_DIRECT_TACC_INTERVENTION_RECONCILIATION_001.md`
- `C10S_DIRECT_TACC_FIELD_DICTIONARY_AND_DIRECT_ZT_INTERFACE_MAP_DRAFT_001.md`
- `C10S_DIRECT_TACC_DEPLOYMENT_SLOT_MATERIAL_PATH_AND_INTERVENTION_ISOLATION_AUDIT_DRAFT_001.md`
- `C10S_DIRECT_TACC_TWO_ARM_STRUCTURAL_MANIFEST_AND_IDENTIFICATION_GATE_DRAFT_001.md`

### Existing implementation surfaces inspected on the research branch

- `03_EXPERIMENTS/C10-S/harness/c10s_synthetic_components.py`
- `03_EXPERIMENTS/C10-S/harness/c10s_functional_history.py`
- `03_EXPERIMENTS/C10-S/harness/vcont_integrated_harness.py`
- `03_EXPERIMENTS/C10-S/harness/c10s_accessibility_value_bridge.py`

This is a read-only source reconciliation. The local read-only bootstrap validators were not executed because no local repository checkout/runtime was used in this operation; canonical pointer/version declarations were inspected directly.

## 3. Field-by-field coverage matrix

Legend:
- **COVERED** — explicit field/interface exists in the two-arm manifest or field dictionary.
- **PARTIAL** — a related field exists, but source semantics, evidence, temporal rule or exact binding remains incomplete.
- **MISSING** — required by a source contract but not represented as a typed field/linked contract.
- **DOWNSTREAM** — belongs after P_tau/T_acc and must not enter the pre-attempt predicate evaluation.
- **CODE GAP** — source implementation exists only for another treatment axis or generic materialization.

| Source requirement | Current proposal mapping | Coverage | Required closure |
|---|---|---:|---|
| Frozen `tau_id`, semantic version, singleton `U_tau` | `tau_id/version`, `U_tau_id/members` | COVERED | Freeze immutable IDs and semantics after reconciliation |
| Package ID/version/artifact digest | `package_id/version/artifact_digest` | COVERED | Artifact digest does not yet exist; do not invent one |
| Target/service identity and boundary | `target_system_id`, `target_service_id`, `boundary_id` | PARTIAL | Normalize one canonical target/boundary identity; prevent duplicate aliases diverging |
| Source state: service exists; package absent/inactive | `package_baseline_state`, `eligible_source_state` | PARTIAL | Define installed vs active vs configured states explicitly; current predicate says absent/inactive |
| Target capability / transformation result | `target_capability_id` | PARTIAL | Define capability as state-aware admission-control ability, not installation itself |
| Operation semantics/version | `operation_spec_id/version` | PARTIAL | Consolidate install/configure/validate/activate and admission-control capability semantics |
| Package-target compatibility | `compatibility`, `compatibility_rule_id/version` | PARTIAL | Specify whether dependencies/interfaces are contained in compatibility or separate P_tau conditions |
| Installation authorization | `authorization`, `installation_authorization` | COVERED | Freeze principal, scope and pre-Z evidence; Z_T must not grant it |
| Signature/integrity | `signature_integrity`, `package_signature_integrity` | COVERED | Freeze artifact identity and trust rule |
| Dedicated deployment slot | `C_deploy_slot`, unique opportunity/owner/window, scheduler/agent, token scope/validity, resource/allocation digests | DESIGN-SPECIFIED / EVIDENCE OPEN | New audit defines typed evidence; still prove opportunity pre-exists, token changes only claimability, resources are invariant and no independently randomized units share mutable capacity |
| Configuration prerequisites | Typed `configuration_prerequisites` manifest and evidence refs in field dictionary | PARTIAL | Enumerate exact prerequisite IDs/versions and map each to K6; retain tri-state evidence |
| Dependencies and interfaces | `dependency_interface_state` plus exact dependency/interface manifest | PARTIAL | Freeze exact dependency IDs/versions, endpoint/API/schema compatibility and evidence refs under K3 |
| Candidate membership guard | `candidate_member`, frozen universe ref | COVERED | Keep separate from seven structural leaves; fixed TRUE in the singleton candidate universe |
| Seven P_tau structural leaves | K1 identity, K2 source, K3 compatibility/dependencies, K4 authorization, K5 integrity, K6 configuration, K7 entitlement; separate candidate guard | DESIGN-SPECIFIED / SCHEMA RECONCILIATION OPEN | Preserve tri-state and evidence for each leaf; reconcile legacy six-leaf shorthand without omitting/duplicating prerequisites |
| P_tau provenance and recomputation | predicate ID/version, input/result digests, evaluated_at | PARTIAL | Evaluate post-Z/pre-attempt: `t_Z ≤ t_P < t_deployment_attempt`; non-treatment inputs frozen pre-Z; read assigned C_deploy_slot, never Z_T as shortcut |
| Structural completeness U/R/C/X | `component_completeness` | PARTIAL | Bind exact existing completeness semantics and field-level evidence |
| Structural potential identity | `structural_potential_id`, direct-Z_T wrapper | PARTIAL / CODE GAP | New identity wrapper required; do not relabel `Z` or `G_A` |
| `T_acc` and `ΔT_acc` | Derived exclusively from P_tau; typed delta/digest | PARTIAL / CODE GAP | Current source code does not derive membership through P_tau; new direct-Z_T predicate adapter required |
| Reach identity, targets, route evaluations, completeness | `reach_id`, source structural ID, target states, completeness, digest | COVERED / CODE GAP | Existing low-level engine can be reused; new direct-Z_T wrapper required |
| Trajectory identity/status/selection/execution/steps | trajectory fields in field dictionary | COVERED / CODE GAP | Existing trajectory validators are bound to D2/G_A keys; new direct-Z_T adapter required |
| Common-R identity | `r_common_fingerprint` | COVERED | Exact paired stream and all non-common stream separation must be frozen |
| Baseline controller behavior | Identified as a separate pre-module process in functional specification | PARTIAL | Specify versioned baseline controller process and transition/fault mechanism independently of Z_T and B1 |
| Service ENABLED/DISABLED process | `service_enabled_process_id/version`, invariant process | PARTIAL | Define state timeline, exogenous inputs, clock and common-R binding |
| Eligible request stream | `request_process_id/version` | PARTIAL | Freeze request identity, eligibility rule, arrivals and shared demand across arms |
| Admission policy | `admission_policy_id/version` | PARTIAL | Freeze policy semantics, version and treatment-blind provenance |
| Module configuration/policy synchronization | broad config/activation states | PARTIAL | Add explicit config ID/version, validation and synchronization events |
| Deployment attempt/actor/request | `deployment_request_process_id/version`, request ID, scheduled attempt time, attempt/event identity | DESIGN-SPECIFIED / IMPLEMENTATION OPEN | Same exogenous attempt schedule under both potential arms; Z_T changes claimability, not attempt propensity; complete event provenance and failure taxonomy |
| Receipt/integrity/install/configure/activate | distinct state fields | COVERED | Define allowed event vocabularies, ordering, retries, partial states and rollback |
| Runtime faults/adverse decisions | fault/retry/rollback and runtime state | PARTIAL | Add explicit error/fault taxonomy, cause and actual emitted decision provenance |
| FunctionalState | Existing typed state includes enabled, admission_behavior, PROFILE and config identity/version | COVERED / ADAPTER OPEN | Preserve B1 admission predicate; PROFILE declarative validity remains a separate check |
| EventHistory / transition manifest | history ID/version, potential ID, ordered transition manifest | PARTIAL | Bind exact existing EventHistory schema and transition continuity constraints |
| Event clocks | event/observation/ingestion times | COVERED | Freeze clock authority, precision, ordering, lag and boundary rules |
| B1 interval grid | `b1_rules_version`, `interval_grid_id/version` | PARTIAL | Add t0, horizon, K, equal-width boundaries and final-interval convention |
| B1 interval truth 1/0/? | `v_cont_truth` bounded scalar contract | PARTIAL | Bind `A_B1(i,k)`, unknown/bounds semantics and evidence source per interval |
| V_CONT | `v_cont_truth`, same horizon and q_X | PARTIAL | Separate evaluator truth, observed evidence and analyzer output |
| Value interpretation | Value→V_CONT→B1; Gate 128 acceptance plus Gate 154 scope | CONDITIONAL | V_CONT temporal truth covers admission behaviour under ENABLED only; PROFILE exposure is outside current V_CONT adjudication; no complete B1 contract or total Value claim |
| Need_preZ baseline purpose | DEC-C10-095 explicit reserved stipulation per B1/UE at t−1; separate observable S7 opportunity/evidence under DEC-C10-097/098 | PARTIAL / VALUE GATE OPEN | Preserve new direct-DGP stipulations and truth/evidence firewall; do not use Need as treatment, P_tau input, causal eligibility, covariate or estimator filter; exact role in V_CONT Value interpretation remains unresolved |
| Need validation census vs causal target | DEC-C10-096 validation census; DEC-C10-103 causal population hierarchy | COVERED AS DISTINCTION / NEW CROSSWALK OPEN | Need validation census is not automatically the direct-Z_T causal target population; define q_X independently and do not reuse historical roster |
| S3 observation channel | `IDEAL_PERFECT_COMPLETE` proposed for primary direct-Z_T design | PROPOSED / NOT IMPLEMENTED | Explicit ideal synthetic assumption; imperfect S3 remains unvalidated and outside primary scope |
| Randomization unit / interference cluster | Isolated synthetic service instance proposed as unit; cluster fallback if shared slot/resources | PROPOSED / NOT IMPLEMENTED | Verify non-rival per-unit opportunity; otherwise randomize shared-resource cluster |
| Assignment probabilities / strata | Independent Bernoulli `p_i=0.5` proposed; no strata in primary design | PROPOSED / NOT IMPLEMENTED | Freeze new R_assign identity and validate design before calibration |
| Target distribution `q_X` | `q_X_id/version/membership`, exact finite-population weights proposed | PARTIAL | Freeze exact weights, support, positivity and target mass integrity; no historical theta_A roster reuse |
| Estimator and variance | q_X-weighted Horvitz–Thompson point estimator proposed; conservative design-based variance/interval procedure remains open | PARTIAL | Specify and validate variance/interval method before calibration; keep oracle variance evaluator-only |
| Truth/analysis firewall | `theta_T_truth` evaluator-only; Analyzer receives only assigned-arm observations under ideal-complete regime | PARTIAL | Finalize exact field-level access controls and sealed outputs; prevent potential-outcome leakage |
| Scenario truth families | positive/null/negative/co-intervention/no-first-stage/support/invalid/direct-path candidates | PARTIAL | Map scenario classes to direct-Z_T DGP only after design freeze; no roster or calibration now |
| Seed/stream identities | common-R fingerprint only | PARTIAL | New direct-Z_T namespace; no reuse of theta_A identity bank |
| Workflow/authorization | design-only boundary stated | COVERED | DEC-C10-S-THETAA-EXEC-001 does not authorize this direct-Z_T DGP or execution |

## 4. Source-code compatibility findings

### 4.1 Structural and Reach/Trajectory layer

Source inspection confirms:

- `StructuralSnapshot.potential_axis` and `TransformationalStateSnapshot.potential_axis` currently accept only `Z` and `G_A`.
- `StructuralAtom` supports U/R/C/X state and tri-state semantics, and excludes Outcome, Value, selection and execution as structural attributes.
- `TransformationalDeltaEngine` derives structural deltas/completeness from snapshots.
- `StructuralReachabilityEngine` consumes a validated structural snapshot, explicit routes and completeness declarations; it is a plausible low-level reuse component.
- Factorial structural/Reach/trajectory wrappers are keyed to history × vector × common-R, not a direct-Z_T potential key.

**Disposition:** reuse the atom, delta and low-level Reach algorithms only behind explicit direct-Z_T adapters. Do not overload `potential_axis="Z"` or `"G_A"` to mean `Z_T`.

### 4.2 Functional mechanism and EventHistory

Source inspection confirms:

- `FunctionalState` contains `enabled`, `admission_behavior`, `profile`, `profile_config_id` and `profile_config_version`.
- `EventHistory`, `EventHistoryGenerationSpec`, `FunctionalStateChange`, `generate_event_history`, `IntervalGrid` and `adjudicate_intervals` provide reusable generic state/history/scoring structures.
- `FunctionalHistoryRule.Source` is limited to `D2 | G_A | G_M | TRAJECTORY`; trajectory axis is `D2 | G_A`.
- The current functional-history generator therefore does not accept a direct-Z_T causal mechanism. A new rule/adapter is required; the generic EventHistory materializer and B1 adjudicator should remain unchanged.

**Disposition:** reuse generic event materialization and interval adjudication only after a new direct-Z_T event mechanism produces a complete, validated state path. Do not use assignment or installation success as a direct B1 state update.

### 4.3 Integrated harness and existing theta_A bridge

Source inspection confirms:

- The integrated harness is a V_CONT harness and its current focal accessibility effect is part of the existing D2/g_A synthetic design.
- The result schema explicitly retains `theta_a_truth` as absent in that accessibility-value path.
- The existing accessibility-value bridge evaluates the existing `theta_A` policy contrast and exact g_A trajectory potentials; it is not a direct-Z_T estimator or oracle.

**Disposition:** existing V_CONT/B1 components are reusable only at the declared generic boundary. The integrated D2/g_A causal generator and theta_A bridge are not evidence that the new direct-Z_T effect is already implemented.

## 5. Blocking semantic reconciliation

The source documents cannot yet be treated as one frozen definition:

| Topic | Earlier structural draft | Functional supplement | Latest two-arm manifest | Required decision |
|---|---|---|---|---|
| Transformation | Install and activate signed package | Acquire state-aware service admission-control capability | Same package; capability described as downstream result | Freeze one transformation card with capability as the semantic result and installation/configuration/activation as realization steps |
| Slot | Dedicated deployment slot / capacity reservation | Dedicated slot must not be disguised extra resources | Resource-neutral entitlement to claim a pre-existing opportunity | Explicitly define entitlement as the only assigned condition; prove no physical capacity/resource is added |
| Configuration/dependencies | Additional preconditions may be required | Config prerequisites and dependency/interface conditions must be reviewed | Broad invariant dependencies/config interfaces; not all are in P_tau | Map each prerequisite into a specific P_tau input or explicitly exclude it with justification |
| Service state | Not central in initial install draft | Independent ENABLED/DISABLED input | Common exogenous service process | Add explicit state-process and policy interfaces to the frozen functional mechanism |
| B1 relationship | Existing B1 scalar V_CONT | Criterion-alignment risk explicitly recognized | Bounded Value dimension mapping retained | Preserve independent module contract and B1 evaluator; keep null/adverse paths possible |

The functional supplement itself says it does not silently rewrite the earlier structural draft and that both must be read together pending consolidation. This is a genuine unresolved semantic boundary, not a formatting issue. The next design artifact must consolidate it explicitly; no historical draft should be silently overwritten.

## 6. Estimand and causal interpretation

Use the direct-intervention contract's `theta_T(q_X)` for the total effect of the newly assigned structural intervention, subject to a verified first stage and D5.2-S material-component audit.

- It is not the legacy `theta_A` policy contrast in DEC-C10-103.
- If the intervention changes resources, privileges, support, timing, service capacity or another Value-relevant factor outside the accessibility-defining structural transition, report `theta_T_pkg` (or the approved package-effect name), not isolated accessibility attribution.
- Reach/trajectory differences are mechanism diagnostics. They are not a mediation decomposition.
- The outcome is the bounded `V_CONT` dimension accepted for continuity of service-admission capability, not all TGCV Value.
- Gate 131 records that the temporal truth semantics of V_CONT are partially accepted but S3's signal-to-truth measurement model is not identified/validated; point identification under imperfect S3 is not established. The new design must explicitly choose a governed ideal-perfect-complete synthetic observation regime or design a separately authorized measurement model.

A positive synthetic `theta_T` is evidence only within the specified DGP, intervention, support, measurement regime and assumptions. It does not by itself establish the general C10 claim.

## 7.1 Delta reconciliation after the isolation review and user acceptance

The subsequent audit `C10S_DIRECT_TACC_DEPLOYMENT_SLOT_MATERIAL_PATH_AND_INTERVENTION_ISOLATION_AUDIT_DRAFT_001.md` is now the controlling latest source-level status for the slot/isolation portion of this report. It does not close the gaps; it makes their implementation status explicit:

- Opportunity pre-existence, immutable identity, ownership, uniqueness and non-rivality: specified in design; no source fields/evidence validator yet.
- Entitlement token scope, issuer, validity, non-transferability and evidence: specified in design; no typed executable token/evidence verifier.
- Paired deployment-request/attempt schedule and common-R identity: specified in design; no direct-Z_T paired-attempt builder or equality validator.
- K1–K7 and U_tau membership: proposed seven-leaf structure plus separate candidate guard; no canonical direct-Z_T evaluator in source.
- Paired-arm full-record comparison: contract defined; no materializer or diff validator.
- FunctionalState/EventHistory/B1/V_CONT: generic downstream structures reusable, but no direct-Z_T event adapter; current source rule remains bound to D2/G_A/G_M/TRAJECTORY.
- q_X, assignment/variance, truth firewall and scenario families: still partial/proposed; do not infer closure from the HT point-estimator formula alone.

The two-layer Value interpretation is now user-accepted as a working design direction, but not a formal amendment to the historical Decision Records. Layer A remains the primary all-unit causal estimand. Layer B must be separately specified with ex-ante target membership, q_X^+ weights, support/positivity and reporting rules before it can be implemented or executed. Neither layer is authorized for scientific execution.

No field-coverage PASS can be declared while any material field remains unmapped, ambiguously classified, or without its source/evidence and temporal contract. In particular, do not proceed directly to validator coding: first complete the exact typed source/evidence mapping and resolve the remaining design choices listed below.

## 7. Required closure sequence (minimum, no duplicate work)

1. **Semantic consolidation:** transformation card and intervention contract drafted; still requires source-level approval/freeze.
2. **Close P_tau condition coverage:** K1–K7 now mapped provisionally; exact source prerequisites and evidence references remain open. Freeze non-treatment inputs pre-Z; evaluate P_tau post-Z/pre-attempt using C_deploy_slot, not Z_T directly.
3. **Complete functional/event schema:** bind the existing FunctionalState and EventHistory fields, service-enabled process, request process, admission policy, controller configuration, failure taxonomy and event clocks.
4. **Assignment/measurement:** p_i=0.5, isolated-unit assignment, HT point estimator and ideal-perfect-complete observation are proposed; q_X weights, variance procedure, B1 temporal binding and access-control implementation remain open.
5. **Need_preZ / Gate 154 reconciliation:** preserve DEC-C10-095…098 baseline-purpose truth and observation contracts; resolve its value-relevance role without causal filtering, and apply Gate 154's admission-only temporal scope.
6. **Re-run this coverage reconciliation read-only:** every source field must map to exactly one of invariant, treatment, derived, downstream, evaluator-only, observed-evidence or governance-only; no unmapped or multiply classified material field.
7. Only after a PASS should the exact schema/validator contract be presented for separate implementation authorization.

Do not implement the validator, change code, generate DGP outcomes, calibrate, create assignments/rosters, or dispatch workflows as part of these closure steps.

## 8. Authorization and governance

The accepted `DEC-C10-S-THETAA-EXEC-001` is scoped to the already frozen theta_A reference experiment's remaining 6,650 identities and its exact resume conditions. It explicitly excludes any new/general `ΔT_acc → ΔV` experiment. It does not authorize the direct-Z_T DGP, schema validator, calibration or scientific execution.

Canonical bootstrap inspection confirmed current declared versions RMA v3.38, Matrix v1.47 and traceability v3.38. The README's preferred execution environment is GitHub Actions for authorized technical execution, with local execution only as a justified fallback. This operation was read-only against source artifacts; no validator or workflow was dispatched.

**Updated final status:** `PARTIAL_COVERAGE_AUDIT_COMPLETE / ISOLATION_AUDIT_OPEN / SOURCE_SCHEMA_NOT_CLOSED / TWO_LAYER_VALUE_DIRECTION_USER_ACCEPTED_LAYER_B_FORMAL_DECISION_PENDING / IMPLEMENTATION_NOT_AUTHORIZED / SCIENTIFIC_EXECUTION_NOT_AUTHORIZED`.


## 9. Functional-mechanism addendum — persistent B1 mode and request decisions

The B1 functional-state schema proposal now contains an event-driven mechanism addendum. This updates the semantic coverage status; it does not close implementation coverage.

### 9.1 Reconciliation result

- `admission_behavior` is the persistent admission-control mode scored by B1, not the outcome of an individual request.
- Request eligibility, controller evaluation and emitted request-level decisions must be recorded separately in the sidecar event log.
- A versioned state-projection rule is required before request/controller events can update the persistent B1 mode.
- The module may update that mode only after installation, configuration/policy validation, activation, current policy synchronization and healthy runtime evaluation.
- The independent service-enabled process remains an input; neither the module nor `Z_T` may change it.
- Baseline controller behavior, request arrivals, eligibility rules, policy and exogenous service-state history must be paired across the two potential worlds.
- Assignment, `P_tau`, `T_acc`, Reach, installation or activation may not directly write a B1-compliant state.

### 9.2 Updated coverage classification

| Field/process family | Updated status | Remaining gap |
|---|---|---|
| Persistent B1 `admission_behavior` semantics | SOURCE-DEFINED | Bind exact source enum and transition invariants in direct-`Z_T` schema |
| Request-level eligibility and decisions | SEMANTICALLY DISTINGUISHED | Typed request/decision event schema and policy evaluator not implemented |
| Independent `enabled` process | REQUIRED / CONCEPTUALLY SPECIFIED | Process generator, state timeline and evidence contract open |
| Baseline controller process | REQUIRED / CONCEPTUALLY SPECIFIED | Baseline transition, error and fault model open |
| Module realization/runtime health | CONCEPTUALLY SPECIFIED | Typed lifecycle, synchronization, health and fault event schema open |
| State-projection rule | CONCEPTUALLY SPECIFIED | Versioned executable mapping from controller events to persistent B1 mode not frozen |
| EventHistory materialization | GENERIC MATERIALIZER REUSABLE | New direct-`Z_T` potential identities and functional-history adapter not implemented |
| B1 interval adjudicator | REUSABLE WITHOUT SEMANTIC CHANGE | UNKNOWN/bounds truth contract still exceeds current Boolean materializer path |
| Value interpretation | BOUNDED AND RETAINED | V_CONT remains admission-continuity dimension only; Layer B Need_preZ design pending |

### 9.3 Design disposition

The causal bridge is now conceptually specified, with an explicit ban on direct assignment/accessibility-to-B1 shortcuts and with null/adverse/unknown outcomes preserved. It is not yet a typed, source-complete, executable contract.

The next design closure task is to specify the **baseline controller and state-projection truth/evidence contract**, including when the persistent mode is considered current, stale, faulted or unknown, and how the event clock maps those states onto B1 intervals. This must be done without selecting parameters to create a positive effect.

**Updated status:** `FUNCTIONAL_MECHANISM_CONCEPTUALLY_SPECIFIED / TYPED_EVENT_AND_STATE_PROJECTION_SCHEMA_OPEN / SOURCE_COVERAGE_NOT_PASS / IMPLEMENTATION_NOT_AUTHORIZED / SCIENTIFIC_EXECUTION_NOT_AUTHORIZED`.

No code, tests, fixtures, DGP/data, calibration, assignments, roster, workflow dispatch or scientific execution is authorized or performed by this addendum.


## 10. Baseline-controller and temporal truth/evidence reconciliation

The B1 functional-state schema now contains a further design addendum separating DGP functional truth, B1 interval truth, passive S3 observations and evidence/adjudication status.

### 10.1 Coverage changes

| Field/process family | Updated status | Remaining gap |
|---|---|---|
| Baseline controller | SEMANTIC CONTRACT DEFINED | Typed baseline transition/fault process and DGP generator not implemented |
| Module runtime lifecycle | PROPOSED ENUMERATED SIDECAR STATES | Typed schema, event vocabulary and validators not implemented |
| Policy/config freshness | PROPOSED SEPARATE STATUS | TTL, clock authority, version checks and thresholds remain unfrozen |
| Persistent admission mode | TRANSITION SEMANTICS CONCEPTUALLY DEFINED | Typed state-projection function and full event materializer open |
| Runtime fault/fallback/recovery | SEMANTIC RULES DEFINED | Ex-ante fault taxonomy and DGP mechanisms/parameters open |
| DGP truth vs B1 interval truth | EXPLICITLY SEPARATED | Direct-`Z_T` truth generator/evaluator not implemented |
| S3 observations vs truth | EXPLICITLY SEPARATED | Analyzer-visible observation schema and access controls open |
| Event/observation/ingestion clocks | SEMANTICS DISTINGUISHED | Clock authority, precision, lag and observation support parameters open |
| UNKNOWN/bounds | SOURCE SEMANTICS PRESERVED | Full tri-state materializer/evaluator and tests not implemented |
| Ideal-perfect-complete observation | PROPOSED SYNTHETIC REGIME | Must be explicitly frozen in protocol; no implementation or validation |
| Imperfect S3 measurement | OPEN / GATE 131 UNCHANGED | No identified or validated signal-to-truth model |

### 10.2 Important measurement restriction

The proposed ideal-perfect-complete observation regime is a synthetic assumption for the primary direct-`Z_T` design, not a validation of existing S3. It cannot give the Analyzer access to Generator truth: it must be materialized as a passive, exact event-observation stream, while evaluator truth remains sealed until Analyzer output is finalized. If the ideal assumption is not explicitly adopted and implemented, Gate 131's measurement limitation remains and point identification under imperfect S3 is not established.

### 10.3 Next closure operation

The next operation is a **read-only field-level reconciliation** across the direct-`Z_T` potential contract, two-arm manifest, field dictionary, functional sidecar schema and existing EventHistory/B1 source. Confirm that every proposed field is uniquely classified as invariant, treatment, derived, downstream, evaluator-only, observed-evidence or governance-only; resolve duplicate/conflicting names and identify the minimal typed schema still missing. Do not write an adapter or validator until that reconciliation passes.

**Updated status:** `BASELINE_AND_TEMPORAL_TRUTH_EVIDENCE_SEMANTICS_DEFINED / TYPED_SCHEMA_AND_MATERIALIZER_OPEN / GATE131_S3_LIMITS_PRESERVED / SOURCE_COVERAGE_NOT_PASS / IMPLEMENTATION_NOT_AUTHORIZED / SCIENTIFIC_EXECUTION_NOT_AUTHORIZED`.

No code, tests, fixtures, DGP/data, calibration, assignments, roster, workflow dispatch or scientific execution is authorized or performed by this addendum.
