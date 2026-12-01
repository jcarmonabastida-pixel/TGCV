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
5. **Current code is not a direct-Z_T implementation, but an existing direct-g_A accessibility-to-V_CONT bridge is present:** `c10s_accessibility_evidence_bundle.py` and `c10s_accessibility_value_bridge.py` reuse the exact structural, Reach and trajectory potentials cached by the existing complete-world pipeline, then adjudicate the reserved `theta_A` truth for accessibility-specific attribution. The bridge is separate from `vcont_integrated_harness.py`: that older integrated harness keeps `theta_a_truth=None`, whereas the bridge consumes the `theta_A` truth produced by `c10s_world_pipeline.py` / `theta_a_calibration_dgp.py`. The bridge does not implement direct-Z_T, does not evaluate canonical `P_tau`, and does not provide Analyzer-side point recovery. No end-to-end direct-Z_T pipeline is established. The isolation review still confirms no executable opportunity ownership/non-rivality check, token-evidence verifier, paired attempt-schedule invariant, direct-Z_T P_tau evaluator or fail-closed arm-diff validator.

**Disposition:** `SOURCE_COVERAGE_PARTIAL / RESOURCE_NEUTRAL_ENTITLEMENT_TYPED_BUT_UNVERIFIED / SEVEN_LEAF_P_TAU_SCHEMA_PROPOSED / ATTEMPT_PROCESS_INVARIANCE_SPECIFIED_NOT_IMPLEMENTED / DIRECT_ZT_FUNCTIONAL_ADAPTER_MISSING / EXISTING_GA_FUNCTIONAL_HISTORY_REUSABLE / ASSIGNMENT_AND_MEASUREMENT_CONTRACT_INCOMPLETE / NO_SCHEMA_FREEZE`.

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
- `03_EXPERIMENTS/C10-S/harness/c10s_accessibility_evidence_bundle.py`
- `03_EXPERIMENTS/C10-S/harness/c10s_accessibility_value_bridge.py`
- `03_EXPERIMENTS/C10-S/harness/theta_a_calibration_dgp.py`
- `03_EXPERIMENTS/C10-S/harness/test_c10s_accessibility_value_bridge.py`
- `.github/workflows/c10-s-focal-harness-tests.yml`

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


## 11. Read-only typed-field reconciliation — canonical ownership and unresolved collisions

**Scope:** crosswalk of the current paired-potential contract, two-arm manifest, direct-Z_T field dictionary, functional sidecar schema, and actual source declarations in `c10s_synthetic_components.py` and `c10s_functional_history.py`. This is a static source review; no schema, code, tests or runtime records were changed.

### 11.1 Canonical field ownership

Every field must have one authoritative owner. Repeated references in potential arms are references/copies of that owner, not independently mutable values.

| Field family | Canonical owner/class | Fields and treatment | Source/adapter disposition |
|---|---|---|---|
| Experiment and governance identity | GOVERNANCE-ONLY | `world_id/version`, `dgp_id/version`, `intervention_id/version`, rule/schema versions, provenance digests | New direct-Z_T namespace; never relabel D2/g_A identities |
| Unit and baseline | INVARIANT | `unit_id`, baseline history/snapshot, target/service/boundary, baseline configuration, package baseline state | New baseline record; same immutable reference in both potential arms |
| Target support | INVARIANT + EVALUATOR-ONLY WEIGHTS | `q_X_id/version/membership/support_digest`; exact `q_i) values owned by evaluator/analysis contract | Membership/support shared; weights must be sealed from assignment and frozen separately |
| Need_preZ | INVARIANT RESERVED TRUTH + OBSERVED-EVIDENCE SIDECAR | stipulation identity/time and reserved `need_truth_state/basis_ref`; separate observation opportunity/state/coverage | Not P_tau input, assignment covariate, filter, weight or primary-estimator adjustment; Layer B remains a separate decision |
| Candidate transformation | INVARIANT | `tau_id/version`, `U_tau_id/version/members`, package/capability/operation identity | Singleton `TAU-FOCAL` only; no general T_acc inference beyond this frozen universe |
| K1–K6 structural prerequisites | INVARIANT + OBSERVED-EVIDENCE REFERENCES | identity, source state, compatibility/dependencies, authorization, integrity/signature, configuration prerequisites | One pre-Z source field per prerequisite; P_tau leaf rows reference these fields and their evidence |
| Opportunity and resources | INVARIANT + OBSERVED-EVIDENCE | opportunity/owner/exclusivity/window, scheduler/agent, resource/allocation manifests, toolchain/operator, permissions, service capacity/policy | Pre-existing, resource-neutral and non-rival; assignment unit must equal opportunity/interference unit |
| Direct intervention | TREATMENT | realized `Z_T` assignment record; post-assignment entitlement K7 evidence | New independent assignment namespace and R_assign; no historical theta_A roster/seed reuse |
| P_tau and T_acc | DERIVED | candidate guard, seven tri-state leaves, aggregate P_tau, derived focal T_acc membership and ΔT_acc | Recompute from evidence-bearing structural state; never read assignment label or downstream outcomes |
| Reach and trajectory | DOWNSTREAM MECHANISM OUTPUTS | Reach result, trajectory status/steps/terminal state and common-R identity | New direct-Z_T wrapper/potential keys required; not evidence of mediation by themselves |
| Deployment and controller lifecycle | DOWNSTREAM EVENTS + OBSERVED-EVIDENCE | scheduled request, actual attempt, claim result, receipt, install, config validation, activation, runtime, fault/recovery/rollback | New sidecar event schema; never mutate P_tau/T_acc or B1 directly |
| Functional state and B1 history | DOWNSTREAM DGP TRUTH | `enabled`, persistent `admission_behavior`, PROFILE/config identity; complete state transitions | Existing FunctionalState/EventHistory materialization is reusable only after a new direct-Z_T mechanism supplies a fully specified path |
| B1 interval truth and V_CONT truth | EVALUATOR-ONLY | `A_B1(i,k)), bounds, `V_CONT_truth`, `theta_T_truth` | Must remain inaccessible to Analyzer until its output is sealed |
| S3 / observed channel | OBSERVED-EVIDENCE | passive event observations, event/observation/ingestion clocks, coverage and provenance | Ideal-perfect-complete regime is only a proposed synthetic assumption; Gate 131 imperfect-S3 limitations remain |
| Assignment estimator | ANALYSIS OUTPUT | realized assignment, observed-arm outcome, `theta_T_hat`, uncertainty | Must use frozen assignment design; no access to unassigned potential arm or evaluator truth |

### 11.2 Field collisions that must be resolved before schema freeze

| Collision / ambiguity | Finding | Required canonicalization |
|---|---|---|
| `z_t` vs `potential_arm` vs realized assignment | The manifest uses `potential_arm=0/1` for counterfactual arm identity, while the dictionary also places `z_t` in potential identity and the assignment record | Reserve `potential_arm` for counterfactual version labels; reserve `z_t` for the realized randomized assignment record only. Do not serialize a realized treatment assignment into both potential-arm records |
| `c_deploy_slot` vs `entitlement_token_state` | Both encode the same K7 entitlement state; independently mutable copies can disagree | Store one evidence-backed token state/scope record; derive `C_deploy_slot/K7` as a typed projection. A missing/invalid token must preserve UNKNOWN/FALSE according to evidence rules, not a second hand-set flag |
| `slot_id` vs `opportunity_id` | Manifest names both, but does not yet establish whether they are the same object | Use one canonical opportunity ID if they denote the same pre-existing slot. Retain both only if a typed, evidence-backed one-to-one mapping distinguishes the logical opportunity from a physical slot |
| `request_process_id` vs `deployment_request_process_id` | One refers to service-level eligible requests; the other to the common deployment claim/attempt schedule | Keep distinct typed processes: service request arrivals/eligibility and deployment claim schedule. The latter must be stored once in the shared baseline and referenced by both arms |
| `deployment_request_id` / `scheduled_attempt_time` vs `deployment_attempt_id` / actual event time | Scheduled opportunity is common and exogenous; actual attempt/claim may be absent, rejected or arm-specific | Put schedule identity/time in the invariant common-process record. Put actual attempt ID/time and claim result in downstream arm-specific events. Do not require an actual attempt in both arms |
| `t_randomization`, `t_Z`, `t_intervention_applied`, `t_P`, scheduled time and actual attempt time | Multiple drafts use partially overlapping clock names | Freeze distinct event-time fields and enforce: randomization ≤ intervention application ≤ P_tau evaluation < common scheduled opportunity. Actual attempt, if any, is a later downstream event; event/observation/ingestion clocks remain distinct |
| P_tau leaf values repeated in baseline and predicate record | Same prerequisite can be represented as a baseline truth, copied arm field and aggregate predicate input | Baseline is the sole source of K1–K6 truth/evidence. Arm records reference immutable baseline fields. Predicate record stores evaluated leaf results with source refs and the derived aggregate only |
| `P_tau` candidate membership vs seven structural leaves | Candidate guard is not a mutable S/C/L condition; seven structural leaves include K7 entitlement | Preserve separate `U_tau` membership guard plus exactly seven evidenced structural leaves. Do not count the guard as K8 or collapse it into K1 |
| `FunctionalState.admission_behavior` vs request-level decision | B1 scores persistent mode; request decisions are individual sidecar events | Keep separate fields/events; only an explicit versioned controller projection may transition persistent mode |
| DGP truth vs S3 observed evidence | Perfect-observation proposal can be mistaken for direct truth access | Keep evaluator-only functional truth and passive observed event stream in separate schemas/access domains; Gate 131 remains open for imperfect S3 |

### 11.3 Actual source compatibility — verified boundaries

The following are source facts, not merely proposed schema statements:

- `StructuralSnapshot.potential_axis` and `TransformationalStateSnapshot.potential_axis` are typed only as `Z | G_A`; validation rejects any other axis. The direct intervention cannot be represented as a native `Z_T` potential in these classes.
- `TransformationalDeltaEngine` requires baseline and post snapshots to match on world, DGP, unit, potential axis/label, boundary, context and catalog. It cannot safely compare a new direct-Z_T pair by relabelling it to D2-Z or G_A.
- `StructuralReachabilityEngine.evaluate` accepts and validates `StructuralSnapshot`. Consequently, the current claim that its low-level algorithm is reusable through an adapter is **conditional**, not yet source-compatible: an adapter cannot simply instantiate the current class with `potential_axis="Z_T"`, nor silently relabel direct-Z_T as `Z`. A separately versioned projection/interface or a minimal governed source extension is required before reuse can be claimed.
- `FunctionalHistoryRule.Source` is exactly `D2 | G_A | G_M | TRAJECTORY`; trajectory axis is `D2 | G_A`. There is no direct-Z_T or module-event source. Do not route the new mechanism through this rule by relabelling.
- Generic `EventHistory` and `EventHistoryGenerationSpec` carry a string `potential_id` and explicit state transitions; `generate_event_history` materializes the supplied path and does not infer the causal mechanism. This is a valid reuse boundary if a new direct-Z_T mechanism supplies complete paths and provenance.
- `adjudicate_intervals` consumes a complete EventHistory and IntervalGrid, not treatment or accessibility. The current materialized FunctionalState path is Boolean; the full UNKNOWN/bounds truth contract is not established by this code path and must not be claimed as implemented.

### 11.4 Minimum typed schema still missing

The reconciliation does not pass schema closure. The minimum missing contracts are:

1. **Direct-Z_T identity wrapper:** unique potential key `(world,dgp,unit,intervention,potential_arm,R_common)`, with `potential_arm` distinct from realized `z_t`; baseline/post structural snapshots must retain this identity without misusing the existing D2/g_A axis.
2. **K7 canonical evidence object:** token issuer, immutable token ID, exact package/target/opportunity/window scope, issue/expiry/validity, non-transferability and provenance; derive the K7/C_deploy_slot predicate from that evidence.
3. **Common deployment schedule:** one shared schedule record with request ID, scheduled opportunity time, rule version and R_common; distinguish it from arm-specific actual attempt/claim events.
4. **P_tau evaluator contract:** source refs for K1–K6, derived K7 evidence, separate U_tau membership guard, tri-state Kleene conjunction and deterministic digest; no assignment label or downstream inputs.
5. **Structural/Reach/Trajectory adapters:** a first-class direct-Z_T wrapper and explicit, non-relabelled interface into the structural/Reach/trajectory algorithms; current snapshot axis validation is a hard blocker.
6. **Functional sidecar/event schema:** separate service requests, deployment attempts, module lifecycle, policy freshness, runtime health, controller decisions, persistent mode transitions, fault/fallback/recovery and event-time provenance.
7. **Truth/evidence/Analyzer firewall:** separate DGP functional truth, A_B1/V_CONT truth, passive observed event records and Analyzer-visible adjudication; define ideal-perfect-complete as an explicit synthetic observation regime if selected.
8. **Tri-state temporal evaluator:** preserve UNKNOWN and V_CONT bounds through direct-Z_T EventHistory construction and adjudication; current Boolean materializer path is insufficient.
9. **Assignment/analysis schema:** distinct R_assign and R_common, realized assignment record, q_X support/weights, estimator and design-matched variance procedure; p_i=0.5 remains proposed, not frozen.

### 11.5 Reconciliation disposition

- **Field ownership:** PARTIAL — canonical classes assigned, but duplicate representations and clock/process collisions remain.
- **Source compatibility:** PARTIAL/BLOCKED — generic EventHistory materialization is reusable; direct-Z_T structural/Reach axis is not currently supported.
- **Potential-pair manifest:** NOT RECONCILED — common schedule is described in the parent contract but still asymmetric in the manifest schema; it must be moved to shared baseline and referenced from both arms.
- **Functional state/event bridge:** SEMANTICALLY SPECIFIED, NOT TYPED/IMPLEMENTED.
- **Truth and measurement firewall:** CONCEPTUALLY SPECIFIED; no implemented access-control/ideal-observation pipeline.
- **Overall field coverage:** NOT PASS; do not begin adapter or validator implementation.

**Next operation:** produce one canonical schema delta table resolving the collisions above and then re-run this same read-only coverage check. The next step is not a new experiment, DGP, test family or validator implementation.

**Disposition:** `FIELD_OWNERSHIP_PARTIALLY_MAPPED / DUPLICATE_AND_CLOCK_COLLISIONS_OPEN / DIRECT_ZT_STRUCTURAL_AXIS_BLOCKED / EVENTHISTORY_GENERIC_REUSE_CONDITIONAL / SOURCE_COVERAGE_NOT_PASS / DESIGN_ONLY`.

No code, tests, fixtures, DGP/data, calibration, assignments, seed/roster, workflow dispatch or scientific execution is authorized or performed by this addendum.


## 12. Canonical schema delta recorded in the field dictionary

The field-level collision review has now been converted into one proposed canonical schema delta in §2.8 of `C10S_DIRECT_TACC_FIELD_DICTIONARY_AND_DIRECT_ZT_INTERFACE_MAP_DRAFT_001.md`. This is the single naming/ownership reference for subsequent schema work; the coverage report does not duplicate its full table.

### 12.1 Resolutions proposed

- `potential_arm` identifies counterfactual worlds; `z_t` identifies only the realized randomized assignment. `assignment_id` belongs only to the assignment record.
- Direct potential identity is keyed by `potential_arm`, not by a realized `z_t`; `R_common` remains distinct from `R_assign`.
- One evidence-backed entitlement object is the source for derived K7/`C_deploy_slot`; absence must be confirmed, not inferred from a missing record.
- `deployment_opportunity_id` is the canonical logical opportunity. A physical `slot_id` is retained only if it denotes a distinct evidenced resource.
- Service request arrivals and the deployment claim schedule are separate processes. The schedule is shared once in the baseline; actual attempts/claims are downstream arm-specific events.
- Clock names and ordering are separated; K1–K6 have one immutable baseline owner; K7 is the only assigned structural leaf.
- DGP truth, evaluator truth, passive observed events and Analyzer evidence remain separate access domains.

### 12.2 Important consequence for the existing manifest

The manifest's current arm representation still places a deployment-attempt time in only one arm. Under the proposed canonical delta, that field must be split: the scheduled opportunity belongs in the shared baseline record and the actual attempt event belongs in downstream arm-specific EventHistory. The manifest itself has not yet been rewritten or validated against this delta.

### 12.3 Status after the delta

| Item | Status |
|---|---|
| Field naming/ownership collisions | PROPOSED CANONICAL RESOLUTION RECORDED |
| Potential arm vs realized assignment | SEMANTICALLY RESOLVED IN PROPOSED DELTA |
| Entitlement/K7 duplication | DERIVATION RULE PROPOSED; TOKEN EVIDENCE NOT IMPLEMENTED |
| Opportunity/physical slot distinction | CANONICAL RULE PROPOSED; NON-RIVALITY NOT VERIFIED |
| Common schedule vs actual attempt | SEMANTICALLY RESOLVED; MANIFEST UPDATE PENDING |
| Direct-Z_T source-axis incompatibility | STILL BLOCKED; new identity wrapper/interface required |
| P_tau evaluator, adapters, truth firewall, tri-state materializer | NOT IMPLEMENTED |
| Overall coverage | NOT PASS; schema not frozen |

**Next operation:** reconcile the two-arm manifest to the field dictionary's §2.8 delta and check all fields for complete classification. This is still a design/schema audit, not permission to implement the adapters or validator.

**Disposition:** `CANONICAL_FIELD_DELTA_PROPOSED / MANIFEST_RECONCILIATION_PENDING / DIRECT_ZT_IMPLEMENTATION_BLOCKED / SOURCE_COVERAGE_NOT_PASS / DESIGN_ONLY`.

No code, tests, fixtures, DGP/data, calibration, assignments, seed/roster, workflow dispatch or scientific execution is authorized or performed by this addendum.


## 13. Post-reconciliation coverage check

A second static review was performed after the field dictionary §2.8 delta and manifest §10 addendum were recorded. The expected canonical field names and rules were verified in both updated artifacts.

### 13.1 Reconciliation results

| Collision / requirement | Result |
|---|---|
| Counterfactual `potential_arm` vs realized `z_t` | RESOLVED IN PROPOSED SCHEMA; assignment record remains separate |
| `assignment_id` ownership | RESOLVED; realized assignment only |
| Direct potential identity key | RESOLVED IN PROPOSED SCHEMA; direct typed wrapper still absent from code |
| `C_deploy_slot` / token state / K7 | RESOLVED AS DERIVED EVIDENCE PATH; verifier absent |
| Logical opportunity vs physical slot | RESOLVED SEMANTICALLY; non-rival allocation still unverified |
| Opportunity owner vs randomization unit | RULE DEFINED; ownership evidence not yet verified |
| Service request process vs deployment claim schedule | RESOLVED AS TWO DISTINCT INVARIANT PROCESSES |
| Shared scheduled opportunity vs actual attempt | RESOLVED; schedule in shared baseline, actual event optional/downstream |
| Clock names and ordering | RESOLVED SEMANTICALLY; executable chronology validator absent |
| Seven K1–K7 leaves + candidate guard | NAMES/OWNERSHIP RESOLVED; P_tau evaluator absent |
| K1–K6 duplicated arm fields | RESOLVED; baseline is sole owner, arms reference evidence |
| R_common vs R_assign | RESOLVED AS DISTINCT STREAMS |
| q_X support vs q_i weights | RESOLVED; weights evaluator-side |
| Need_preZ | RESERVED; no primary estimator filtering/adjustment |
| Truth vs observation vs Analyzer evidence | ACCESS DOMAINS SPECIFIED; firewall not implemented |
| p_i=0.5 | CONFLICT RESOLVED; candidate only, not frozen |

### 13.2 Remaining source-level blockers

1. **Direct identity/interface blocker:** existing structural potential classes still accept only `Z/G_A`. The new `DirectZTPotentialKey` and namespaced adapter do not exist. No relabelling is allowed.
2. **P_tau blocker:** no independent seven-leaf tri-state evaluator or evidence verifier exists.
3. **Structural derivation blocker:** no code derives `T_acc` from the direct structural evidence record and canonical `P_tau`.
4. **Reach/trajectory blocker:** low-level reuse remains conditional; no direct-Z_T wrapper preserves identity end to end.
5. **Functional/EventHistory blocker:** no direct-Z_T event adapter consumes module lifecycle/controller events and emits complete paired functional histories.
6. **Measurement blocker:** no implemented Analyzer/evaluator truth firewall or ideal-perfect-complete passive observation pipeline; Gate 131 remains open for imperfect S3.
7. **Tri-state temporal blocker:** the current materialized path does not implement the complete UNKNOWN/bounds truth contract.
8. **Empirical isolation blocker:** opportunity pre-existence, non-rivality, token validity, resource equality and no-interference have not been verified by evidence or an executable validator.

### 13.3 Overall result

The naming/ownership collisions and manifest schema asymmetry are now reconciled at the design-contract level. This is a genuine design clarification, not implementation or scientific evidence.

**Coverage remains NOT PASS.** The direct-Z_T implementation boundary remains blocked until a first-class identity wrapper, independent P_tau derivation and source-compatible downstream adapters are separately designed and authorized. No adapter or validator implementation should begin merely because the logical field table is now coherent.

**Disposition:** `FIELD_COLLISIONS_RECONCILED_DESIGN_LEVEL / MANIFEST_ALIGNED_TO_FIELD_DICTIONARY / DIRECT_ZT_SOURCE_INTERFACE_BLOCKED / NONRIVALITY_UNVERIFIED / SOURCE_COVERAGE_NOT_PASS / DESIGN_ONLY`.

No code, tests, fixtures, DGP/data, calibration, assignments, seed/roster, workflow dispatch or scientific execution is authorized or performed by this reconciliation.


## 14. Direct-Z_T structural/Reach interface disposition

The source-mapping audit §10 now records the minimal non-relabelled interface design. It is the controlling design proposal for the next implementation-boundary review.

### 14.1 Confirmed source findings

- `StructuralReachabilityEngine.evaluate` uses the validated snapshot surface (`validate`, snapshot identity, transformation rows, horizon and catalog completeness); its route kernel does not inspect the legacy `potential_axis`.
- The current `StructuralSnapshot` and `TransformationalStateSnapshot` validators still admit only `Z/G_A`. They remain unchanged and must not be bypassed by relabelling.
- The existing `TransformationalDeltaEngine` computes broad U/R/C/X structural differences, not direct `T_acc) membership change. It must not be used as the direct accessibility first-stage adjudicator.
- D2 and factorial trajectory outputs have legacy-specific potential keys and random-generation paths; they are not direct-Z_T generators. Reuse is conditional on a direct-key wrapper and explicit paired `R_common) variates.
- Generic EventHistory materialization accepts an explicit potential ID and supplied functional transitions; the direct mechanism/rule remains absent.
- Current interval adjudication is binary under complete histories and does not provide the full UNKNOWN/bounds contract.

### 14.2 Proposed interface and derivation

- Introduce `DirectZTPotentialKey`, `DirectZTUnitBaseline`, `DirectZTArmStructuralState`, `DirectZTPredicateResult` and `DirectZTAccessibilityPotential` as separate versioned contracts.
- Derive `T_acc) membership solely from independent tri-state `P_tau) over the frozen candidate and evidence-bearing structural fields.
- Derive `ΔT_acc) by comparing the two predicate-backed membership results. Do not equate a change in the C entitlement atom with a change in `T_acc).
- Provide a `DirectZTReachInput` Protocol implementing the small input surface used by the existing Reach kernel. Preserve the direct key in a wrapper around `ReachabilityResult`; leave legacy snapshot validators unchanged.
- Create a direct trajectory potential wrapper and adapter that receives explicit common random variates keyed independently of `potential_arm); do not relabel D2/g_A trajectories.
- Feed only downstream provenance-bearing deployment/controller events into the generic EventHistory materializer. A successful Reach/trajectory is not itself proof of installation or activation.

### 14.3 Causal interpretation safeguard

D5.2-S permits the randomized structural intervention to identify its total effect without an additional mediation estimator, but does not automatically make every treatment effect an accessibility effect. The interpretation of `theta_T(q_X)` as a structural accessibility contribution to the bounded `V_CONT) Value dimension remains conditional on independently reconstructed `ΔT_acc` and a successful audit of every material intervention component/residual direct path. Otherwise report only the entitlement-package ITT or leave isolated attribution unidentified.

### 14.4 Coverage status

| Component | Status |
|---|---|
| Direct identity/potential pair | DESIGN PROPOSED; not typed in code |
| Independent P_tau and evidence verifier | NOT IMPLEMENTED |
| T_acc/ΔT_acc derivation | RULE SPECIFIED; not implemented |
| Reach kernel | LOW-LEVEL REUSE FEASIBLE VIA NEW PROTOCOL; not implemented |
| Trajectory kernel | REUSE CONDITIONAL ON COMMON-R ADAPTER; not implemented |
| EventHistory | GENERIC MATERIALIZER REUSABLE; direct mechanism absent |
| V_CONT UNKNOWN/bounds | NOT IMPLEMENTED |
| D5.2-S attribution | CONDITIONAL; residual-path audit open |

**Next operation:** complete the direct paired-potential/predicate schema and material-path closure against the opportunity/token evidence. Do not start implementation or run technical/scientific workflows without the corresponding separate authorization.

**Disposition:** `DIRECT_ZT_REACH_INTERFACE_DESIGN_RECORDED / SOURCE_COVERAGE_NOT_PASS / D5_2_S_ATTRIBUTION_CONDITIONAL / DESIGN_ONLY`.

No code, tests, fixtures, DGP/data, calibration, assignments, seed/roster, workflow dispatch or scientific execution is authorized or performed by this addendum.


## 15. Formal predicate semantics and paired-world contract reconciliation

A cross-check against the canonical `02_LITERATURE/TGCV_CONTRIBUTION_FORMALIZATION_GATE_v0.1.md` found one material semantic issue in the direct-Z_T draft family: the phrase “tri-state P_tau” could be read as changing TGCV's formal binary predicate into a three-valued truth function. That is not permitted by the canonical formalization.

The assignment/estimator contract §13 and field dictionary §2.9 now distinguish:
- binary predicate truth `P_tau_value ∈ {0,1});
- evidence status `ESTABLISHED_TRUE / ESTABLISHED_FALSE / UNRESOLVED`;
- no predicate value emitted when evidence is unresolved and no established FALSE leaf already determines the conjunction.

The manifest §11 aligns its previous “tri-state conjunction” shorthand to this rule. Candidate membership in frozen `U_tau` is a domain guard, not an eighth predicate leaf. K1–K7 are evidence-bearing projections of canonical `S_t,C_t,L,tau`; the evaluator must not receive the assignment label or downstream outcomes.

### 15.1 Paired positive-support rule

The primary `q_X) must be frozen before assignment from units whose K1–K6 conditions are established TRUE and for which both entitlement versions are well-defined. This is a pre-treatment support definition, not post-treatment selection and not a Need_preZ filter. For every unit in that q_X:
- arm 0: K7 is established FALSE from confirmed absence of a valid scoped entitlement; `P_tau(0)=0);
- arm 1: K7 is established TRUE from a valid scoped entitlement; `P_tau(1)=1).

If entitlement evidence is unresolved, structural preflight fails; do not coerce it to either Boolean. The target q_X is not altered after outcomes are observed.

### 15.2 Claim-request/attempt distinction

The common ex-ante calendar is a shared **claim-request schedule**, not a requirement that a resource-consuming deployment attempt occur in both arms. The same exogenous claim request is emitted at the same scheduled time in both potential worlds. The entitlement adjudicator denies it in arm 0 and may accept it in arm 1. Actual deployment attempt/install events follow only an accepted claim and are downstream arm-specific events.

This preserves assignment-independent request generation without artificially forcing deployment realization in the control arm.

### 15.3 Assignment probability correction

The assignment/estimator contract §3.1 now agrees with the manifest: `p_i=0.5` is a candidate only, not a frozen parameter. Final randomization unit, strata, probabilities, replicate structure and variance procedure remain open.

### 15.4 Coverage status after reconciliation

| Item | Status |
|---|---|
| Canonical binary P_tau truth | SEMANTICALLY ALIGNED; evaluator absent |
| Evidence-level unresolved status | SEPARATED FROM P_tau TRUTH; source evidence still incomplete |
| Candidate membership guard | SEPARATED FROM K1–K7 |
| S/C/L ownership map | PROPOSED; exact source-level evidence binding incomplete |
| Assignment-blind predicate input | SPECIFIED; not implemented or tested |
| Primary q_X positive support | PRE-TREATMENT RULE SPECIFIED; actual support/evidence unverified |
| Identical claim-request calendar | SEMANTICALLY DEFINED; constructor/verifier absent |
| Actual deployment attempt | CORRECTLY DOWNSTREAM; event adapter absent |
| Assignment probability | p_i=0.5 CANDIDATE ONLY; final design open |

**Next operation:** perform a source-evidence binding audit for each K1–K7 leaf and the shared claim-request schedule. For each required evidence item, identify an existing canonical source field/artifact or mark it genuinely absent; do not invent evidence, create a new DGP, or implement a verifier yet.

**Disposition:** `P_TAU_BINARY_SEMANTICS_RECONCILED / CLAIM_REQUEST_CALENDAR_CLARIFIED / SOURCE_EVIDENCE_BINDING_AUDIT_NEXT / SOURCE_COVERAGE_NOT_PASS / DESIGN_ONLY`.

No code, tests, fixtures, DGP/data, calibration, assignments, seed/roster, workflow dispatch or scientific execution is authorized or performed by this reconciliation.


## 16. K1–K7 source-evidence binding audit

**Method:** read-only inspection of the current research-branch source files `c10s_synthetic_components.py`, `c10s_functional_history.py), the direct-Z_T field dictionary and the consolidated transformation card. This is a source-field existence/semantics audit, not a runtime test. A generic field or digest is not treated as domain evidence unless its meaning and authority are explicitly bound.

### 16.1 Current code coverage by predicate leaf

| Predicate leaf | Existing source material | Binding result | Missing direct-Z_T evidence/interface |
|---|---|---|---|
| K1 target/package identity and boundary | `StructuralSnapshot` has `boundary_id/context_id`; `StructuralTransformation` has transformation ID/version and snapshot ID | PARTIAL GENERIC IDENTITY ONLY | No typed target-system/service binding, package ID/version/artifact digest, operation-to-target binding or authoritative identity evidence |
| K2 eligible source state | `StructuralAtom` supports U/R/C/X atoms with canonical ID/type/version/state/attributes; `TransformationalStateSnapshot` declares component completeness | GENERIC STRUCTURAL CONTAINER ONLY | No typed service-exists/package-absent/focal-capability-absent predicate source or evidence contract |
| K3 compatibility/dependencies | `StructuralRouteStep` has applicability and named predicate states; route/structural completeness is represented | DOWNSTREAM ROUTE PREDICATES, NOT PRE-DEPLOYMENT COMPATIBILITY EVIDENCE | No typed target/package compatibility matrix, dependency/interface manifest, version rule or preflight evidence binding |
| K4 authorization | No direct-Z_T authorization/token/principal/scope fields found in the inspected C10-S harness files | ABSENT | Pre-existing principal, authorization scope, permission rule and timestamped authoritative evidence |
| K5 integrity | Generic hashing/digest utilities exist for record identity/content | NOT EQUIVALENT TO PACKAGE INTEGRITY | No package signature, trusted issuer/key, artifact digest verification rule or evidence source |
| K6 configuration prerequisites | FunctionalState carries PROFILE configuration ID/version; package/runtime identity fields exist in generic histories | WRONG SEMANTIC LAYER FOR K6 | PROFILE identity is a functional/B1 configuration field, not evidence that pre-deployment schema/API/configuration prerequisites are satisfied |
| K7 deployment entitlement | No `deployment_opportunity`, `entitlement_evidence`, `claim_request`, `slot_owner`, `k7_entitlement` or `C_deploy_slot` implementation found in inspected C10-S harness files | ABSENT | Pre-existing opportunity identity/owner/window, token issuer/scope/validity/exclusivity/non-transferability and confirmed-absence evidence |

### 16.2 Shared claim-request schedule and paired-world identity

- No executable shared `deployment_claim_schedule` or `claim_request_event` constructor was found in the inspected harness files.
- The generic `R_common` fingerprint/pairing machinery exists in the source, but it does not by itself establish the common deployment-claim schedule or entitlement adjudication.
- `StructuralSnapshot` and `TransformationalStateSnapshot` require `potential_axis ∈ {"Z","G_A"}); no `DirectZTPotentialKey` exists.
- `StructuralTransformation.accessible_state` uses the existing `ReachState` type, which admits UNKNOWN for structural/Reach processing. The direct adapter must restrict the focal `T_acc) input to determinate binary 0/1; unresolved P_tau evidence must block snapshot construction, while downstream Reach predicates may still be unknown.
- Generic `EventHistoryGenerationSpec`/`generate_event_history` accepts explicit functional changes and provenance under a potential ID. The direct-Z_T mechanism is not supplied.
- `FunctionalHistoryRule` remains explicitly limited to D2, G_A, G_M and TRAJECTORY source families; it is not a direct-Z_T rule.

### 16.3 Evidence-source disposition

The audit finds that **none of K1–K7 currently has a complete, domain-specific, authoritative evidence binding in executable source**. K1 and K2 have partial generic structural identity/state containers; K3 has generic downstream applicability/predicate containers; K5 has generic record-digest machinery; K6 has a similarly named but semantically different PROFILE configuration identity. These are reuse opportunities, not completed predicate inputs.

Consequently, do not implement a P_tau evaluator by merely renaming generic atom attributes or route predicates. The next design task is to specify for each K leaf:
1. the authoritative synthetic source object and its immutable identity/version;
2. the exact field(s), evidence type and truth rule;
3. evidence authority, scope, completeness and as-of cutoff;
4. the pre-Z versus post-Z ownership boundary;
5. the FALSE versus UNRESOLVED adjudication rule;
6. how paired arms share the invariant source evidence or differ only in K7 entitlement evidence.

If no existing source object can support a required leaf, record it as a genuine new typed input requirement. Do not invent a current source or imply that a generic digest proves package signature, authorization, compatibility or entitlement.

### 16.4 Current implementation readiness

| Component | Result |
|---|---|
| K1–K2 | PARTIAL GENERIC DATA STRUCTURES; DOMAIN EVIDENCE ABSENT |
| K3 | GENERIC ROUTE/APPLICABILITY STATE ONLY; PRE-DEPLOYMENT EVIDENCE ABSENT |
| K4–K7 | NO DIRECT-Z_T SOURCE IMPLEMENTATION |
| Shared claim-request schedule | NOT IMPLEMENTED |
| Direct-Z_T potential identity | NOT IMPLEMENTED |
| Binary P_tau evaluator and evidence status | NOT IMPLEMENTED |
| Binary T_acc adapter | NOT IMPLEMENTED |
| Direct-Z_T EventHistory rule | NOT IMPLEMENTED |

**Disposition:** `K1_K7_SOURCE_BINDING_INCOMPLETE / GENERIC_STRUCTURES_NOT_DOMAIN_EVIDENCE / DIRECT_ZT_PREDICATE_NOT_IMPLEMENTED / SOURCE_COVERAGE_NOT_PASS / DESIGN_ONLY`.

No code, tests, fixtures, DGP/data, calibration, assignments, seed/roster, workflow dispatch or scientific execution is authorized or performed by this audit.


## 17. K4/K7 non-overlap and evidence-authority audit

The material-path audit §10 now formalizes the required semantic separation:
- K4 is pre-existing install/configure/activate authorization for a fixed principal and target scope.
- K7 is scheduler-only eligibility to claim one pre-existing deployment opportunity.
- The K7 token cannot be an installation credential, role grant, identity assertion, privilege, or policy override.
- The installer must independently re-check the same K4 authorization in either arm; the scheduler consults K7 only for claim eligibility.

This distinction is necessary because both conditions can otherwise collapse into a single generic “permission” field. If K7 changes the effective installation authority, the intervention contains a second material path and isolated-accessibility attribution is not established.

### 17.1 Evidence and implementation status

| Requirement | Design state | Existing executable source |
|---|---|---|
| K4 principal/agent, role, target scope and policy | Semantically specified | No direct-Z_T typed source/evidence |
| K4 TRUE pre-Z and invariant across arms | Required | No paired authorization evidence digest/validator |
| K7 issuer and separate authority namespace | Required | No token issuer implementation |
| K7 exact claim-only scope | Required | No scheduler claim-entitlement adapter |
| Token ABSENT/PRESENT authoritative evidence | Required | No token registry/evidence verifier |
| Installer re-check of K4 after claim | Required | No direct-Z_T installer/event adapter |
| Scheduler-only K7 consumption | Required | No direct-Z_T scheduler adapter |
| No token-induced privileges/resources/priority | Required | No enforcement or negative test |

### 17.2 Identification disposition

The K4/K7 distinction is now a coherent **semantic proposal**, not an implemented fact. The current source cannot yet demonstrate that the two authorities are separate, that K4 is invariant, or that the token has no downstream privilege effects.

Accordingly, K4/K7 source binding remains OPEN. The positive-support q_X pair cannot be declared established until:
1. K4 is evidenced TRUE pre-Z with the same authority, principal, policy, scope and digest in both potential arms;
2. K7 is independently evidenced through a scheduler entitlement authority and token registry;
3. the arm-0 absence and arm-1 presence are authoritative determinations, not search/no-search assumptions;
4. the installer and scheduler consume only their respective authorization/entitlement records;
5. the full pre-deployment pairwise manifest verifies that K7 is the sole difference.

If the implementation cannot meet these conditions, stop isolated theta_T and classify only the relevant package contrast or redesign the intervention.

**Next operation:** bind the proposed K4 and K7 evidence records to concrete source objects and authority boundaries in the schema map, together with K1–K3 and K5–K6. Do not write the evaluator or validator until every field has a named source, evidence authority, time cutoff and binary truth rule.

**Disposition:** K4_K7_SEMANTIC_NON_OVERLAP_SPECIFIED / SOURCE_AUTHORITY_BINDING_ABSENT / ISOLATED_T_THETA_NOT_IDENTIFIED / SOURCE_COVERAGE_NOT_PASS / DESIGN_ONLY.

No code, schema freeze, tests, fixtures, DGP/data, calibration, assignments, roster, workflow dispatch or scientific execution is authorized or performed by this section.


## 18. Minimal typed K1–K7 evidence contract

Field dictionary §2.10 now proposes one shared evidence envelope and a minimal set of typed domain records. This is a proposed synthetic-world source contract, not a claim that those sources exist in the current harness.

### 18.1 Minimum record family

| Evidence domain | Proposed source object | Existing C10-S implementation |
|---|---|---|
| K1 identity/boundary | `TargetPackageIdentityEvidence` | ABSENT |
| K2 eligible source state | `EligibleSourceStateEvidence` | ABSENT |
| K3 compatibility/dependencies | `CompatibilityDependencyEvidence` | ABSENT |
| K4 install authorization | `InstallationAuthorizationEvidence` | ABSENT |
| K5 artifact integrity | `ArtifactIntegrityEvidence` | ABSENT |
| K6 configuration prerequisites | `ConfigurationPrerequisiteEvidence` | ABSENT |
| K7 scheduler entitlement | `DeploymentEntitlementEvidence` + `OpportunityRegistrySnapshot` | ABSENT |
| Shared immutable evidence metadata | Common evidence envelope with authority, scope, validity, completeness, source refs and digest | ABSENT |
| Paired baseline bundle | `DirectZTUnitBaselineEvidence` | ABSENT |
| Arm-specific entitlement bundle | `DirectZTArmEntitlementEvidence` | ABSENT |
| Derived predicate bundle | `DirectZTPredicateEvidenceBundle` | ABSENT |

The proposal deliberately uses one shared record family and typed evidence payloads rather than seven independent subsystems. It also distinguishes synthetic structural/evidence inputs from later Analyzer-facing S3 observations.

### 18.2 Source-ownership rules

- K1–K6 are immutable pre-assignment evidence owned by the shared unit baseline.
- K7 is the only arm-specific pre-attempt evidence, owned by a separate scheduler entitlement authority.
- K4 is not supplied by K7; the installer re-checks K4 independently.
- K3 and K6 retain separate technical-compatibility and target-configuration semantics.
- K1 identifies the intended artifact; K5 verifies its digest/signature/trust chain.
- K2 uses a complete pre-Z source-state inventory; a failed deployment cannot establish baseline absence.
- K1–K6 source references/digests must be identical across the two potential records.

### 18.3 Binary truth and unresolved evidence

Each evidence object must have an authoritative issuer, exact scope, validity/as-of times, complete source coverage and deterministic rule version. A verified positive/negative assertion establishes a binary leaf truth. Incomplete evidence, missing records or incomplete inventories produce UNRESOLVED evidence status; they do not automatically produce FALSE.

The primary positive-support q_X is frozen pre-assignment from units with K1–K6 established TRUE, a valid candidate guard, and a pre-existing non-rival opportunity whose allocation/interference unit is explicit. Both K7 potential records must then be independently constructible: arm 0 confirmed no valid entitlement; arm 1 valid claim-only entitlement. No post-outcome q_X changes are permitted.

### 18.4 Coverage status

| Requirement | Design state | Implementation/evidence state |
|---|---|---|
| Shared evidence envelope | SPECIFIED | NOT IMPLEMENTED |
| K1–K6 typed evidence payloads | SEMANTICALLY SPECIFIED | DOMAIN SOURCE OBJECTS ABSENT |
| K7 token + authoritative absence proof | SEMANTICALLY SPECIFIED | ISSUER/REGISTRY/VERIFIER ABSENT |
| Authority separation K4/K7 | SPECIFIED | NOT IMPLEMENTED OR VERIFIED |
| K3/K6 semantic non-overlap | SPECIFIED | NOT IMPLEMENTED OR TESTED |
| K1/K5 identity/integrity separation | SPECIFIED | NOT IMPLEMENTED OR TESTED |
| K1–K6 arm-invariant digests | REQUIRED | NO PAIRED SOURCE BUNDLE/VALIDATOR |
| q_X pre-assignment positive support | RULE SPECIFIED | ACTUAL SUPPORT NOT ESTABLISHED |
| Binary P_tau evaluator | RULE SPECIFIED | NOT IMPLEMENTED |
| Synthetic evidence vs S3 observation | ACCESS-BOUNDARY SPECIFIED | FIREWALL NOT IMPLEMENTED |

**Overall result remains SOURCE_COVERAGE_NOT_PASS.** The next operation is a read-only contract-consistency review of the proposed evidence envelope against the canonical S/C/L input semantics and the two-arm manifest. Resolve any duplicated or contradictory fields before requesting separate authorization for schema implementation. No evaluator/validator or DGP should be built from this proposal yet.

**Disposition:** `K1_K7_MINIMAL_TYPED_EVIDENCE_CONTRACT_RECORDED / DOMAIN_SOURCES_NOT_IMPLEMENTED / QX_SUPPORT_UNVERIFIED / SOURCE_COVERAGE_NOT_PASS / DESIGN_ONLY`.

No code, schema freeze, tests, fixtures, DGP/data, calibration, assignments, seed/roster, workflow dispatch or scientific execution is authorized or performed by this addendum.


## 19. S/C/L and paired-manifest consistency audit

A read-only cross-check was performed against the canonical Contribution Formalization Gate on `main), field dictionary §2.10, the two-arm structural manifest and the assignment/estimator contract.

### 19.1 Canonical formal alignment

The canonical formalization requires:
- a transformation `tau) specified independently of membership in `T_acc);
- binary, deterministic `P_tau(S_t,C_t,L)` for a frozen, sufficiently specified input tuple;
- `U_tau` defined independently, with `T_acc` derived only from candidate membership and `P_tau=1);
- pre-execution evaluability and explicit domain assumptions in `L);
- execution/outcome kept separate from accessibility.

Field dictionary §2.10 is aligned at the design level. It now includes an explicit `AnalyticalLevelDefinition` for L, so the shared evidence envelope's assertion `scope_ref` cannot silently substitute for or mutate the analytical level. K1–K7 remain evidence projections of `(S_t,C_t,L,tau)`, not new Core primitives.

### 19.2 Manifest contradictions found and corrected

The read-through exposed stale wording in earlier manifest sections that was contradicted by later addenda and the parent assignment contract:

1. The schema example and G4 still described `p_i=0.5` as fixed, although the assignment contract leaves the final unit, strata, probabilities, replicate structure and variance procedure open. They now state known `0<p_i<1` at the final approved unit and identify `p_i=0.5` as a candidate only.
2. The manifest still used “identical deployment request/attempt schedule”. It now specifies the identical exogenous **deployment-claim-request schedule**; actual deployment attempts are optional downstream events after accepted claims and may differ by arm.
3. The older “tri-state semantics” wording in the schema-validation task is now explicit binary K-leaf/P_tau truth with UNRESOLVED as separate evidence/evaluation status.
4. Predicate chronology now uses `t_randomized ≤ t_intervention_applied ≤ t_P < t_scheduled_opportunity`; an actual deployment attempt, if any, follows the scheduled opportunity.

The assignment/estimator contract and field dictionary have also been aligned to the claim-request/actual-attempt distinction.

### 19.3 Remaining semantic boundaries

- `L` is now explicitly versioned, but its final domain-specific content and digest are not frozen.
- K1–K7 evidence objects are proposed synthetic inputs, not existing code or observed facts.
- Opportunity existence, non-rivality, owner/unit alignment and resource equality remain unverified.
- K4/K7 issuer separation and independent installer/scheduler consumption remain unimplemented.
- K3/K6 and K1/K5 non-overlap rules are specified but not tested against an executable source model.
- The full q_X support, assignment design, variance procedure and value-relevance Layer B decision remain open.
- No direct-Z_T predicate evaluator, structural/Reach adapter, trajectory adapter, EventHistory mechanism or truth firewall exists in executable source.

### 19.4 Coverage disposition

| Item | Result |
|---|---|
| Canonical `tau/U_tau/P_tau/T_acc` semantics | ALIGNED AT DESIGN LEVEL |
| S/C/L leaf ownership | MAPPED; L record proposed, not frozen |
| Evidence-envelope and typed payload contract | PROPOSED; no source classes |
| Paired-manifest assignment probability | CONTRADICTION CORRECTED; p_i=0.5 CANDIDATE ONLY |
| Shared schedule semantics | CLAIM-REQUEST VS ACTUAL ATTEMPT ALIGNED |
| Binary predicate / unresolved evidence | ALIGNED |
| Paired-record invariance | NOT EXECUTABLE OR VERIFIED |
| Primary q_X positive support | NOT ESTABLISHED |
| Direct-Z_T implementation | NOT AUTHORIZED / NOT IMPLEMENTED |

**Overall result remains SOURCE_COVERAGE_NOT_PASS.** The documents are more internally coherent, but this is not schema freeze, implementation readiness or scientific evidence.

**Next operation:** conduct one final read-only field-closure review of the proposed `DirectZTUnitBaselineEvidence`, `DirectZTArmEntitlementEvidence), `DirectZTPredicateEvidenceBundle) and `AnalyticalLevelDefinition` against every pre-deployment field in the manifest. Identify mandatory fields that still lack an owner, evidence source, cutoff or deterministic rule. Only after that closure should a separate implementation proposal be prepared.

**Disposition:** `S_C_L_AND_MANIFEST_SEMANTICS_RECONCILED / STALE_ASSIGNMENT_AND_SCHEDULE_WORDING_CORRECTED / SOURCE_COVERAGE_NOT_PASS / DESIGN_ONLY`.

No code, schema freeze, tests, fixtures, DGP/data, calibration, assignments, seed/roster, workflow dispatch or scientific execution is authorized or performed by this audit.


## 20. Final pre-deployment field-closure review

**Date:** 2026-12-01  
**Scope:** manifest §§4–6/10–12 reconciled against field dictionary §§2.8–2.11 and the existing C10-S source contracts.  
**Classification:** READ-ONLY HISTORICAL/SOURCE RECONSTRUCTION + DOCUMENTARY RECONCILIATION. No schema freeze or implementation.

### 20.1 Field ownership closure

The review assigns every pre-deployment field family to one owner and distinguishes evidence inputs from derived values and downstream records:

| Field family | Canonical owner | Closure result |
|---|---|---|
| World/DGP/intervention/tau/U_tau/predicate/B1/grid/observation identities | DirectZTDesignIdentity | OWNER IDENTIFIED; final versions/digests not frozen |
| K1–K6 source conditions/evidence | DirectZTUnitBaselineEvidence | SEMANTIC OWNER IDENTIFIED; authoritative synthetic sources and completeness proofs absent |
| L boundary, unit, granularity and applicable constraints | AnalyticalLevelDefinition | OWNER/RULE IDENTIFIED; final content/digest not frozen |
| Opportunity existence, owner, window, scheduler and non-rivality | DirectZTUnitBaselineEvidence opportunity/resource section | OWNER IDENTIFIED; no source registry, ownership proof or non-rivality validation |
| Resource/tool/operator/queue/priority/capacity invariance | DirectZTUnitBaselineEvidence resource/interference section | OWNER IDENTIFIED; manifests and cluster mapping not implemented |
| Common claim-request schedule | DirectZTUnitBaselineEvidence claim-schedule section | OWNER/semantics identified; constructor and equality verifier absent |
| K7 token, issuer, scope and authoritative presence/absence | DirectZTArmEntitlementEvidence | OWNER/semantics identified; issuer, registry and verifier absent |
| C_deploy_slot | Derived from arm-specific K7 verification | NO INDEPENDENT MUTABLE FIELD PERMITTED; derivation not implemented |
| Candidate guard, K1–K7 leaf status, P_tau value/status/digest | DirectZTPredicateEvidenceBundle | OWNER/rule identified; evaluator absent |
| Binary T_acc membership and structural snapshot link | DirectZTPotentialRecord referencing predicate bundle | OWNER identified; potential record/adapter absent |
| R_common coupling | DirectZTCommonRandomnessCertificate | NEW DIRECT-Z_T WRAPPER REQUIRED; existing RCommonPairCertificate is g_A-specific |
| Potential-arm key and downstream potential identities | DirectZTPotentialKey / DirectZTPotentialRecord | NEW WRAPPER REQUIRED; existing potential axes are Z/G_A only |
| Assignment, p_i and R_assign | DirectZTAssignmentRecord | OWNER identified; final unit/strata/probabilities/replicate structure not frozen |
| q_X support membership | Frozen design/support index referenced by baseline | OWNER identified; actual support not established |
| q_X weights / per-unit q_i mass | Evaluator-only q_X bundle | MOVED OUT OF UNIT BASELINE; exact weights not frozen |
| Need_preZ truth and S7 observation evidence | Separate NeedPreZBaselineSidecar | SIDE-CAR OWNER; not K1–K7, P_tau or primary-estimator input |
| Service ENABLED process, service request process, admission policy | Immutable functional-mechanism definition referenced by baseline | EX-ANTE OWNER IDENTIFIED; direct-Z_T mechanism/adapter absent |
| Actual deployment attempt, receipt, install/configuration/activation/controller events | Downstream potential EventHistory | DOWNSTREAM ONLY; no pre-deployment ownership |
| Reach/trajectory | Direct-Z_T downstream adapters and potential record | ADAPTERS ABSENT |
| B1/V_CONT and theta_T truth | Evaluator-only outcome bundle | Existing B1/IntervalGrid/adjudicator reusable; direct-Z_T truth binding absent |
| S3/Analyzer observations | Separate observed-evidence and Analyzer boundary | Gate 131 remains open; ideal-perfect-complete regime not implemented |

### 20.2 Specific collisions corrected

The field dictionary §2.11 and manifest §12 now resolve these naming/ownership collisions:

1. **q_X membership vs q_i weight:** baseline holds support membership only; exact weights remain evaluator-only. Do not expose per-unit q_X mass to assignment or Generator.
2. **Need_preZ:** manifest carries sidecar references only. Reserved Need truth and S7 observed evidence are separate from structural baseline and P_tau.
3. **R_common vs R_assign:** common exogenous potential coupling has its own direct-Z_T certificate; assignment randomness has its own record. The g_A-specific RCommonPairCertificate and historical theta_A bank are not direct-Z_T implementations.
4. **Clock semantics:** baseline snapshot, randomization, intervention application, predicate evaluation, scheduled opportunity and optional actual attempt have distinct times. Ambiguous t_Z and a pre-populated arm-specific attempt timestamp are removed from the proposed logical contract.
5. **Claim schedule vs service demand vs actual attempt:** one common ex-ante claim schedule is in the baseline; service requests are a separate invariant process; actual attempts are optional arm-specific downstream events.
6. **Four records vs full experiment:** the four evidence records are not sufficient alone. Design identity, common-randomness certificate, direct potential key/outcome record, assignment record, evaluator-only q_X/truth bundle and Need/S7 sidecar are additional interfaces.

### 20.3 Reuse boundary confirmed from executable source

The current source inspection confirms:
- `FunctionalState`, `EventHistory`, `EventHistoryGenerationSpec`, `generate_event_history`, `IntervalGrid` and `adjudicate_intervals` provide reusable generic downstream contracts.
- EventHistory explicitly requires a complete Generator-side transition manifest and causal provenance; it does not infer functional state changes from D2 accessibility or observed PROCESS_EVENT/S3.
- `FunctionalHistoryRule` remains restricted to D2, G_A, G_M and TRAJECTORY; no direct-Z_T source exists.
- `RCommonPairCertificate` is typed specifically around g_A0/g_A1 fingerprints; it is not the direct-Z_T common-randomness certificate.
- Structural potential axes remain Z/G_A; no direct-Z_T potential key or end-to-end structural-to-V_CONT pipeline exists.
- The B1 interval adjudicator is reusable without changing its rule, but the direct-Z_T EventHistory source and evaluator binding are absent.

This confirms high reuse of low-level algorithms, not an existing direct-Z_T implementation.

### 20.4 Remaining unowned or unverified requirements

No remaining pre-deployment field family is left without a proposed owner. However, proposed ownership is not source coverage PASS. The substantive blockers are:
- K1–K7 authoritative synthetic source objects, issuer rules and completeness attestations;
- actual pre-existing opportunity, exclusive owner and non-rival resource proof;
- exact resource/tool/operator/queue invariance manifests;
- final L content and digest;
- direct-Z_T common-randomness coupling algorithm and certificate;
- final assignment/interference unit, q_X support/weights and assignment design;
- a formal Layer B decision compatible with DEC-C10-095…103;
- direct-Z_T P_tau/T_acc, Reach, trajectory, functional mechanism and EventHistory adapters;
- ideal-perfect-complete observation implementation and Analyzer truth firewall.

### 20.5 Decision on next work

The four evidence-record contracts now have a documentary field-owner map. **Do not create a further field-coverage document or start the validator yet.** The next minimum deliverable should be a single schema-only interface specification consolidating:
1. the six additional wrappers listed in field dictionary §2.11.3;
2. exact record nesting and immutable references;
3. evidence authority and time-cutoff semantics;
4. R_common coupling and non-rival opportunity contracts;
5. the Generator / structural truth / observed evidence / Analyzer / Evaluator access boundaries;
6. an explicit list of fields intentionally excluded from the predicate and why.

That interface specification is a design artifact only. Implementation authorization must be requested separately; the theta_A execution exception in DEC-C10-S-THETAA-EXEC-001 does not authorize direct-Z_T implementation or execution.

**Overall disposition:** `PRE_DEPLOYMENT_FIELD_OWNERSHIP_DOCUMENTARILY_CLOSED / SOURCE_EVIDENCE_AND_RUNTIME_COVERAGE_INCOMPLETE / ADDITIONAL_WRAPPERS_REQUIRED / SCHEMA_NOT_FROZEN / IMPLEMENTATION_NOT_AUTHORIZED / SCIENTIFIC_EXECUTION_NOT_AUTHORIZED`.

No code, schema freeze, tests, fixtures, DGP/data, calibration, assignments, seed/roster, workflow dispatch or scientific execution is authorized or performed by this review.


### 20.6 Existing direct-g_A accessibility-to-V_CONT bridge — reuse finding

A targeted read-only inspection of the source and its regression specifications establishes a substantial pre-existing bridge that must be reused rather than recreated.

**Implemented source surface (not a direct-Z_T implementation):**
- `c10s_accessibility_evidence_bundle.py` attaches the exact cached g_A structural potentials, Reach potentials and trajectory potentials from the complete-world build. It deliberately does not regenerate them; missing cache/support causes an empty bundle and downstream abstention.
- `c10s_accessibility_value_bridge.py` adjudicates whether the reserved `theta_A` contrast is specifically accessibility-mediated. It verifies exact q_X support and masses, policy/truth binding, EventHistory manifest coverage, accessibility changes derived from structural U/TRANSFORMATION atoms, Reach/trajectory changes, common-R linkage, and fixed non-mapped policy coordinates. It withholds attribution if a direct g_A functional rule exists or if the mapping is not specific to U/TRANSFORMATION.
- `c10s_functional_history.py` already supports an explicit trajectory-to-functional-state rule. It does not infer admission from accessibility itself; only the declared trajectory condition can change the functional state.
- `theta_a_calibration_dgp.py` supplies explicit positive, negative, null and alternative-path DGP fixtures. In the focal mapping, g_A coordinate 0 changes the structural state of U transformation `TAU-FOCAL`; the other coordinates are checked for invariance. The positive and negative fixtures use different trajectory-to-admission consequences; the alternative fixture adds a direct g_A functional path which the bridge is designed to reject.
- `test_c10s_accessibility_value_bridge.py` contains regression cases for positive attribution, adverse/negative attribution, zero V_CONT effect despite accessibility and trajectory changes, unsupported q_X histories, non-mapped coordinate changes, truth/policy binding mismatch, q_X mass tampering and an alternative direct path. These test cases are included in the exact nineteen-module suite in `.github/workflows/c10-s-focal-harness-tests.yml`.

**Scientific interpretation boundary:**
1. This is meaningful prior work: it already implements an oracle-side, synthetic-DGP adjudication of the pathway `g_A policy → structural U/TAU-FOCAL state → Reach → trajectory → EventHistory → B1/V_CONT`. It includes non-positive outcomes and explicit abstention rather than mechanically forcing a positive result.
2. It is not yet a direct intervention on canonical `T_acc={τ∈U_τ | P_τ(S,C,L)=1}`: the current structural mapping modifies the focal U atom from a g_A vector rule. The canonical binary `P_τ` and proposed K1–K7 evidence/entitlement construction are not evaluated by this bridge.
3. It is not a direct-Z_T randomized estimator. The bridge reads the evaluator-side reserved `theta_A` truth and adjudicates mechanism attribution; it does not demonstrate that the Analyzer can recover the causal contrast from the observed evidence. The separate `vcont_integrated_harness.py` explicitly has `theta_a_truth=None`; that limitation must not be misattributed to `c10s_accessibility_value_bridge.py`.
4. The test module's presence in a workflow allowlist is not, by itself, evidence that the suite has executed or passed. No new run was dispatched or tests executed in this review.

**Reuse decision:** do not recreate structural U mapping, cached Reach/trajectory linkage, EventHistory functional rules, B1/V_CONT truth adjudication or the positive/negative/null/alternative mechanism controls. The minimum direct-Z_T delta is to replace the g_A-vector treatment input with the independently randomized, resource-neutral structural intervention; derive `P_τ` and `T_acc` from K1–K7 evidence; bind the resulting direct-Z_T potentials to the existing Reach/trajectory and functional-history interfaces; and retain the bridge's attribution and abstention checks, with a separate Analyzer-estimation/measurement gate. This is a bounded adapter/reconciliation task, not a second end-to-end system.

**Revised disposition:** `DIRECT_G_A_ACCESSIBILITY_TO_VCONT_ORACLE_BRIDGE_PRESENT / POSITIVE-NEGATIVE-NULL-ALTERNATIVE_CONTRACTS_SPECIFIED / DIRECT_Z_T_AND_P_TAU_ADAPTERS_ABSENT / ANALYZER_POINT_RECOVERY_NOT_ESTABLISHED / REUSE_REQUIRED / NO_NEW_EXECUTION`.
