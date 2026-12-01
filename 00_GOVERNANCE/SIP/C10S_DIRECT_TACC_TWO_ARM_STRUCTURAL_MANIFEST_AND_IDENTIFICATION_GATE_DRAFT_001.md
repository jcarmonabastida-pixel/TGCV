# C10-S — Direct Z_T Two-Arm Structural Manifest and Identification Gate (Draft 001)

**Status:** DESIGN-ONLY ARM-MANIFEST CONTRACT — NOT IMPLEMENTED / NOT EXECUTED / NOT FROZEN  
**Date:** 2026-12-01  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Basis:** direct structural accessibility assignment contract; TAU-FOCAL structural accessibility specification; PKG-FOCAL functional specification; Pτ semantic closure review; field dictionary/interface map; deployment-slot material-path audit; Transformation Card consolidation review; canonical F/Pτ source-mapping audit; Direct Z_T Assignment, Estimator and Measurement Contract.  
**Governance boundary:** C09 PASS remains bounded; C10 `ΔT_acc → ΔV` OPEN. No scientific execution authorization is inferred.

## 1. Decision for the causal mission

Select the **resource-neutral, single-coordinate accessibility intervention** as the primary design target.

The intervention is a versioned, exclusive entitlement to claim one already-existing deployment opportunity for `PKG-FOCAL-v1` at one frozen target boundary and one fixed window. The opportunity, environment, toolchain, resources, operator capacity, authorization, package artifact, dependencies, service demand and service policy exist identically in both arms. The entitlement changes only whether the focal transformation is structurally admissible.

This choice is preferred over a multi-component deployment package because it offers the strongest design route to causal attribution. If the required invariance cannot be implemented and verified, fail closed and report a package effect or redesign; do not weaken the exclusion rule.

## 2. Estimand naming reconciliation

The existing direct-intervention assignment contract names the primary total causal effect `theta_T(q_X)`:

`theta_T(q_X) = E_qX[V_CONT^{I_T(1)}(h,R_common) - V_CONT^{I_T(0)}(h,R_common)]`.

Use this name for the randomized total effect of the resource-neutral direct structural intervention. Do not call it the legacy `theta_A` from DEC-C10-103: that is a different policy contrast with a different treatment definition and historical identity.

Use `theta_T_pkg` only if the intervention includes material co-interventions beyond the declared accessibility-defining entitlement. Such a result is not isolated accessibility attribution.

A valid positive `theta_T, combined with a verified first stage and the invariance gate below, supports a bounded causal contribution of this specified structural accessibility intervention to the Value dimension operationalized by V_CONT. It does not prove a natural indirect effect, a mediation proportion, a universal effect of arbitrary `T_acc` changes, all TGCV Value, or C10 closure.

## 3. Canonical two-arm manifest

### 3.1 Shared invariant record

Each paired potential record must contain the same canonical values for:

| Field | Invariant requirement |
|---|---|
| `world_id/version`, `dgp_id/version` | Same new direct-Z_T world/DGP identity |
| `unit_id`, `baseline_history_ref`, `B1_UE_service_binding_ref` | Same eligible baseline history, B1/UE/service binding and interference unit |
| `Need_preZ` stipulation identity/version/time | Same explicit reserved baseline-purpose stipulation at t−1; truth is not a P_tau input or assignment covariate |
| `q_X_id/version/membership` | Same target support and weight |
| `tau_id/version`, `U_tau_id/members` | `TAU-FOCAL`, same singleton frozen universe |
| `package_id/version/artifact_digest` | Same `PKG-FOCAL-v1` bytes and version |
| `target_system_id`, `target_service_id`, `boundary_id`, `baseline_config_id/version` | Same target/service and deployment boundary |
| `source_state_id`, `target_capability_id`, `operation_spec_id/version` | Same source/target semantics and operation definition |
| `package_baseline_state` | ABSENT in both arms |
| `compatibility`, dependency/interface manifest and evidence refs | TRUE and identical in primary positive-support world |
| `configuration_prerequisites` and evidence refs | TRUE and identical in primary positive-support world |
| `C_auth` and evidence reference | TRUE and identical |
| `C_signature` and evidence reference | TRUE and identical |
| `slot_id`, `slot_owner_id`, `slot_exclusive` | Same opportunity identity, owner and exclusivity |
| `slot_window_start/end` | Same fixed window |
| `deployment_agent/toolchain/scheduler` | Same versions and configuration |
| `compute/storage/network/resource_limits` | Same pre-existing resources and limits |
| `operator/staff/skill/support` | Same availability and support process |
| `credentials/privileges/authorization_scope` | Same principal and permission scope |
| `dependencies/configuration_interfaces` | Same artifacts, versions, APIs and prerequisites |
| `service_capacity/request_process/admission_policy` | Same demand, capacity and policy |
| `service_enabled_process` | Same exogenous ENABLED/DISABLED process |
| `R_common` fingerprint | Exactly paired common exogenous stream |
| `P_tau` rule/version and evidence semantics | Same deterministic outcome-independent predicate |
| `B1` rule, interval grid, V_CONT horizon | Same scoring and measurement contract; A_B1 covers admission behaviour under ENABLED only (Gate 154) |

Any field not listed but required by the implementation must be added to the shared manifest before approval. An omitted material component is not presumed invariant.

### 3.2 Sole pre-deployment difference

| Field | Arm 0 | Arm 1 |
|---|---|---|
| `Z_T` | 0 | 1 |
| `C_deploy_slot` / K7 entitlement state | FALSE / ABSENT | TRUE / PRESENT |
| `slot_entitlement_token` | absent / not issued | issued to the same focal package/target/window |
| All other pre-deployment fields | identical | identical |

The token is evidenced by an immutable reference and exact scope tuple; it is not an installation authorization, package signature, resource grant, new capacity, queue priority, staffing allocation or extended time window. It only makes the already-defined common deployment opportunity claimable by the focal package. The opportunity must pre-exist Z_T and be unique to the independent randomization unit; otherwise the randomization unit must be the shared-resource cluster.

`Z_T` is the randomized assignment and is not itself a Pτ input. The invariant baseline fields are frozen pre-Z; assignment applies `C_deploy_slot(z)`; Pτ is evaluated post-Z but before any deployment attempt, reading the structural condition record and entitlement evidence, not Z_T itself. Assignment must not directly write `P_tau`, `T_acc`, Reach, trajectory, EventHistory, B1 or V_CONT.

### 3.3 Pτ expected result in the primary positive-support world

Given the shared TRUE conditions for candidate membership, target/package identity, eligible source state, compatibility/dependencies, authorization, signature/integrity and configuration prerequisites:

| Predicate condition | Arm 0 | Arm 1 |
|---|---:|---:|
| Candidate membership in frozen Uτ | TRUE | TRUE |
| Target/package identity match | TRUE | TRUE |
| Eligible source state | TRUE | TRUE |
| Compatibility and dependencies/interfaces | TRUE | TRUE |
| Authorization | TRUE | TRUE |
| Signature/integrity | TRUE | TRUE |
| Configuration prerequisites | TRUE | TRUE |
| Dedicated deployment entitlement | FALSE | TRUE |
| Aggregate Pτ | FALSE | TRUE |
| Derived T_acc membership for TAU-FOCAL | FALSE | TRUE |

This table is an expected design contract, not an observed test result. In non-primary or incomplete-support histories, preserve FALSE/UNKNOWN condition-level evidence; do not force the expected result.

## 4. Schema-only paired-potential record contract

The following is a typed logical record contract, not executable JSON Schema or implementation code. It defines the minimum record nesting and prevents confusion between potential-arm identity and realized randomized assignment.

```text
DirectZTExperiment
├── design_identity
│   ├── world_id/version, dgp_id/version
│   ├── intervention_id/version
│   ├── tau_id/semantic_version, U_tau_id/version/members
│   ├── predicate_id/version
│   ├── B1_rules_version, interval_grid_id/version, observation_regime_id/version
│   └── q_X_id/version/support_digest
├── unit_baseline[unit_id]
│   ├── baseline_history_ref
│   ├── target/service/boundary identity
│   ├── source_state, package identity/digest
│   ├── Need_preZ/S7 sidecar references only (reserved truth and observed evidence remain outside structural P_tau inputs)
│   ├── K1..K6 invariant condition leaves + evidence refs; K7 is assigned entitlement
│   ├── opportunity ID/owner/pre-Z existence/window/scheduler/agent/token-scope evidence
│   ├── resource/allocation manifest digests; non-rivality/interference cluster
│   ├── slot opportunity/owner/window/resource/toolchain manifest
│   ├── service_enabled_process, request_process, admission_policy
│   ├── q_X support-membership reference (no unit weight); R_common identity/version/fingerprint reference
│   └── baseline_time, baseline_digest
├── potential_pair[unit_id]
│   ├── arm_0
│   │   ├── potential_arm=0 (counterfactual version label)
│   │   ├── C_deploy_slot=FALSE; entitlement_token=ABSENT
│   │   ├── t_randomized, t_intervention_applied, t_predicate_evaluated; K1..K6 reference invariant baseline; K7 derived from arm-specific entitlement evidence
│   │   ├── P_tau leaf evidence/result/digest
│   │   ├── derived T_acc membership/digest
│   │   ├── Reach/Trajectory/EventHistory/B1/V_CONT potential references
│   │   └── evaluator_only V_CONT_truth
│   └── arm_1
│       ├── potential_arm=1 (counterfactual version label)
│       ├── C_deploy_slot=TRUE; entitlement_token=PRESENT; K7 evidence=valid scoped token
│       ├── t_randomized, t_intervention_applied, t_predicate_evaluated; K1..K6 reference invariant baseline; K7 derived from arm-specific entitlement evidence; actual deployment attempt is downstream and optional
│       ├── P_tau leaf evidence/result/digest
│       ├── derived T_acc membership/digest
│       ├── Reach/Trajectory/EventHistory/B1/V_CONT potential references
│       └── evaluator_only V_CONT_truth
├── assignment_record[unit_id, replicate_id]
│   ├── realized Z_T ∈ {0,1}
│   ├── p_i (known, 0<p_i<1; final value pending), R_assign identity/digest
│   └── observed_outcome_ref = potential_pair[unit_id].arm_Z_T
└── evaluator_bundle
    ├── theta_T_truth, q_X weights, paired-potential references
    └── access_control = EVALUATOR_ONLY
```

Rules:
1. `potential_arm` identifies one counterfactual intervention version; it is not the realized randomization draw. The separate `assignment_record` records which arm was randomized and which outcome is observed.
2. Both potential arms are constructed for each target unit under the same baseline history and direct-Z_T common-randomness coupling certificate; only the assigned entitlement condition differs at the structural intervention layer. `R_common` is not `R_assign` and does not reuse legacy theta_A seed identities.
3. K1–K6 reference the exact same pre-Z baseline evidence records; K7 is the post-intervention, pre-opportunity entitlement condition. Need_preZ/S7, q_X weights and assignment probabilities are not P_tau inputs.
4. Use distinct timestamps: `t_baseline_snapshot < t_randomized ≤ t_intervention_applied ≤ t_predicate_evaluated < t_scheduled_opportunity`. An actual deployment attempt, if any, occurs at or after the scheduled opportunity. P_tau reads K1–K7 structural states/evidence plus the separate candidate-membership guard, not the realized `Z_T` label.
5. The derived `T_acc` membership is computed only from `U_tau` and `P_tau`. It is not written by assignment.
6. Reach, trajectory, EventHistory, B1 and V_CONT are generated after the structural accessibility record; they may differ between potential arms but cannot feed back into P_tau.
7. The deployment-claim-request schedule identity and digest are identical across paired potential arms and generated independently of Z_T; only claimability changes. Actual deployment attempts are optional downstream events after accepted claims and are not required to match across arms. The assignment/Analyzer interface sees only the realized assignment and its observed-arm evidence. It cannot access the unassigned potential arm or evaluator bundle.
8. The Evaluator may access both potential outcomes only after the Analyzer output is sealed; it computes `theta_T_truth` independently of `theta_T_hat`. Need_preZ truth remains a separate reserved baseline-purpose construct and is not used to filter, weight or adjust the primary theta_T estimator.

This record contract must be reconciled with the field dictionary and functional-history adapter before schema freeze. No records are instantiated in this design step.

## 5. Canonical diff and fail-closed rules

The future schema validator must compare canonicalized paired records after excluding only:
- the direct assignment coordinate `Z_T`;
- `C_deploy_slot` and the derived entitlement-token state;
- derived Pτ/T_acc fields;
- downstream potential identifiers that necessarily include arm identity.

It must assert that every other pre-deployment field and evidence reference is identical. The validator must emit:
1. the full sorted diff (not only a pass/fail);
2. a typed classification for every difference;
3. a failure for any unclassified difference;
4. hashes of both canonical records and the diff;
5. the source manifest version and validator version.

A field difference in resources, credentials, permissions, support, opportunity duration, queue priority, service demand, service capacity, package artifact, policy or measurement rules is a **blocking co-intervention**, not an allowed exception.

Do not remove the assigned entitlement coordinate from the audit trail merely because it is the intended treatment. Do not allow the validator to compare only a hand-selected subset while ignoring undeclared fields.

## 6. First-stage and outcome gates

The two-arm manifest is necessary but not sufficient. Before any scientific execution, the design must separately pass:

**G1 — Structural first stage**
- predicate evaluation time satisfies `t_randomized ≤ t_intervention_applied ≤ t_P < t_scheduled_opportunity`; all K1–K6 inputs/evidence are frozen pre-Z and K7 is evaluated post-intervention/pre-opportunity.
- `P_tau(0)=FALSE` and `P_tau(1)=TRUE` in the primary positive-support world;
- derived `T_acc(0) ≠ T_acc(1)`;
- the mapping is deterministic, independently recomputed, versioned and evidence-backed;
- no installation/receipt/activation/runtime/outcome data are read.

**G2 — Downstream non-determinism**
- `Z_T=1` does not force attempt, receipt, install, configuration, activation, controller success or B1;
- failures, delays, no attempt, partial installation, stale configuration, policy errors, rollback and adverse outcomes remain possible;
- service ENABLED/DISABLED is independently generated and read by the controller, never set by it.

**G3 — Value measurement integrity**
- Value → V_CONT → B1 mapping remains bounded to admission-behaviour continuity under Gate 154; PROFILE exposure is outside the current V_CONT temporal adjudication; Need_preZ truth is separately stipulated per B1/UE and its value-relevance role remains a gate;
- B1 adjudicates admission behaviour against ENABLED/DISABLED only; PROFILE declarative validity/exposure remains a separate governed check;
- the intervention cannot change the B1 rule, interval grid, observation window or adjudication;
- the B1 result is generated from actual event history and not from assignment or package labels;
- V_CONT may be positive, null or negative.
- The primary causal population and estimator are not filtered, weighted or conditioned by Need_preZ; the Need validation census is not the causal population.

**G4 — Assignment and estimand**
- use the isolated synthetic service instance as assignment unit, with a non-rival pre-existing opportunity per unit; if any slot/queue/operator/resource is shared, use the shared-resource cluster or redesign;
- use a pre-frozen assignment design with known `0<p_i<1` at the final approved randomization unit; `p_i=0.5` is a candidate only, not a frozen value;
- `R_assign` is independent of potential outcomes and `R_common`; paired potential worlds share the exact common-R fingerprint;
- primary point estimator is q_X-weighted Horvitz–Thompson; exact `theta_T_truth` remains evaluator-only;
- no post-treatment adjustment for Reach, trajectory, installation, activation or controller operation.

**G5 — Measurement regime**
- primary observation is explicitly `IDEAL_PERFECT_COMPLETE`, because Gate 131 has not validated imperfect S3 measurement;
- Analyzer receives complete passive observations sufficient to reconstruct B1 but not Generator truth, paired potentials, response functions or `theta_T_truth`;
- imperfect S3/error/missingness claims remain out of scope until a separate measurement model is approved.

**G6 — Causal identification**
- valid randomized assignment with known nonzero probabilities and frozen target weights;
- consistency and a single well-defined intervention version;
- common baseline history and exact common-R pairing for potential truth;
- adequate support/positivity;
- correct assignment/interference unit, no unmodelled spillover or crossover;
- evaluator-only truth and separation from assignment/analysis;
- all material-path differences classified and no unresolved non-accessibility direct path.

If any of G1–G6 fails, do not report an isolated accessibility causal claim. Even if G1–G6 pass, report an effect on V_CONT only until the separate Need_preZ/Gate 154 value-relevance gate is accepted.

## 7. Outcome interpretation matrix

| Result | Permitted interpretation |
|---|---|
| First stage and structural/measurement gates pass; `theta_T>0` with pre-specified uncertainty criterion | Bounded positive causal effect on V_CONT; Value attribution is permitted only if the separate Need_preZ/Gate 154 value-relevance gate also passes |
| First stage passes; gates pass; `theta_T≈0` under adequate precision | No detectable contribution to this V_CONT dimension under this DGP/intervention; informative bounded null |
| First stage passes; gates pass; `theta_T<0` | Bounded adverse causal contribution under this DGP/intervention |
| No first stage | No accessibility-effect conclusion, regardless of outcome difference |
| Material co-intervention/direct path | Package effect only (`theta_T_pkg`) or redesign; no isolated accessibility attribution |
| Positivity/support/interference/evaluator failure | Not identified / fail closed |
| V_CONT contrast positive but mapping to Value dimension unsupported | Outcome effect only; no Value attribution |

## 8. Immediate next engineering task

The source-field coverage report and resource-neutral entitlement audit now specify the required fields, but the complete schema is not yet frozen and no executable direct-Z_T validator exists. The next technical step is a **schema-only paired-arm diff/P_tau validator** on this research branch, with a separate unit-test allowlist. It must:

1. validate opportunity existence/ownership, unique non-rival allocation, token scope/validity and invariant resource/allocation digests;
2. compare the complete arm records and fail on every undeclared difference;
3. recompute binary K1–K7 predicate truth and candidate membership, keeping UNRESOLVED as evidence/evaluation status rather than a third P_tau truth value, without accepting Z_T as a P_tau input;
4. enforce `t_randomized ≤ t_intervention_applied ≤ t_P < t_scheduled_opportunity`;
5. verify `P_tau(0)=FALSE`, `P_tau(1)=TRUE` and derived `T_acc(0)≠T_acc(1)` in the primary positive-support pair;
6. verify the identical assignment-independent deployment-claim-request schedule and common-R identity; actual deployment attempts remain downstream and may differ by arm;
7. test fail-closed cases: unknown evidence, missing/invalid token, extra resource/permission, shared opportunity, attempt-schedule difference, post-attempt predicate evaluation, and assignment-to-P_tau leakage.

The validator may operate only on hand-authored schema fixtures; it must not generate the scientific roster, DGP outcomes, calibration data, assignment records or scientific runs. Technical implementation/validation must remain separate from scientific execution authorization.

## 9. Authorization boundary

This is a research-branch design artifact only. It authorizes no code changes, test runs, DGP/data generation, calibration, assignments, seed/roster creation, workflow dispatch or scientific execution. It does not modify D2, `g_A`, B1, the integrated benchmark, historical `theta_A` identities, main or canonical governance artefacts.

**Disposition:** `ISOLATED_ACCESSIBILITY_DESIGN_SELECTED / PAIRED_POTENTIAL_SCHEMA_SPECIFIED / P_TAU_POST_Z_PRE_ATTEMPT / CANONICAL_DIFF_NOT_EXECUTED / DESIGN_ONLY`.


## 10. Canonical field-delta reconciliation addendum

**Parent schema authority:** field dictionary §2.8, “Canonical schema delta — field ownership and collision resolution”. This addendum reconciles the logical manifest with that proposed naming/ownership table. It does not freeze the schema or authorize implementation.

### 10.1 Shared invariant record — common opportunity schedule

Add one immutable `deployment_claim_schedule` object to `unit_baseline[unit_id]`, containing:

- `deployment_claim_schedule_id/version`;
- `scheduled_deployment_request_id`;
- `scheduled_opportunity_time`;
- `schedule_rule_id/version`;
- `r_common_id/version/fingerprint`.

Both potential arms reference the same schedule object and digest. The service `service_request_process_id/version` remains a separate invariant process for eligible service demand; it is not the deployment claim schedule.

The schedule defines an ex-ante opportunity to make a claim. It is not proof that an actual claim/attempt event occurs. A downstream `deployment_attempt_event` is optional and arm-specific; it records actual attempt ID/time, claim result and provenance if the event occurs. Do not require an actual attempt in both arms and do not put an arm-specific actual attempt timestamp in only one arm's potential schema.

### 10.2 Potential-arm identity versus realized assignment

The canonical record distinction is:

- `potential_arm ∈ {0,1}`: counterfactual intervention-version label in each potential record;
- `z_t ∈ {0,1}`: realized randomized assignment, only in `assignment_record`;
- `assignment_id`: identity of that realized assignment record, not a potential outcome field.

The direct potential key is:

`(world_id, world_version, dgp_id, dgp_version, unit_id, baseline_history_ref, intervention_id, intervention_version, potential_arm, r_common_fingerprint)`.

The potential key must not use a realized `z_t` or `assignment_id`. The assignment record links the realized `z_t` to the corresponding observed potential-arm outcome only after both potential records have been constructed. `R_assign` remains separate from `R_common`.

### 10.3 Canonical opportunity and entitlement evidence

Use `deployment_opportunity_id` as the logical, pre-existing opportunity identifier. Retain `physical_slot_id` only if a distinct physical resource exists and its relationship to the logical opportunity is evidenced. The opportunity owner field is `opportunity_owner_unit_id`; it must match the randomization/interference unit or the randomization unit must be elevated to the shared-resource cluster.

The token is represented by one immutable `entitlement_evidence_ref` and verifier output:

- arm 0: `ABSENT_CONFIRMED` (not merely no token record);
- arm 1: `PRESENT_VALID`, scoped to the same package, target, opportunity and window;
- `PRESENT_INVALID` or `UNKNOWN` remain explicit failure/indeterminate states.

The verifier derives `k7_entitlement_state` and the semantic `C_deploy_slot` projection. These must not be independently hand-set copies. Token evidence does not grant installation authorization or resources.

### 10.4 Canonical P_tau leaves and clocks

Use the seven individually evidenced leaves with binary truth and separate epistemic evidence status (see field dictionary §2.9):

- `k1_target_identity`;
- `k2_eligible_source_state`;
- `k3_compatibility_dependencies`;
- `k4_authorization`;
- `k5_integrity`;
- `k6_configuration_prerequisites`;
- `k7_entitlement`.

Keep the frozen `candidate_membership_guard` separate from those seven leaves. K1–K6 are owned once by the immutable pre-Z baseline; each potential arm's predicate record references the same field/evidence IDs. K7 is derived from that arm's entitlement evidence. Each leaf has `leaf_truth ∈ {0,1}` only when established and `leaf_evidence_status ∈ {ESTABLISHED_TRUE, ESTABLISHED_FALSE, UNRESOLVED}`. The mathematical `P_tau` remains binary: any established FALSE leaf yields `P_tau=0`; all seven established TRUE yields `P_tau=1`; otherwise the evaluation status is UNRESOLVED and no predicate value is emitted. UNKNOWN is not a third truth value and is never coerced to FALSE.

Use distinct clocks:

`t_baseline_snapshot < t_randomized ≤ t_intervention_applied ≤ t_predicate_evaluated < t_scheduled_opportunity`.

If an actual attempt occurs, its event time must be at or after the scheduled opportunity. Keep event time, observation time and ingestion time distinct. The predicate is post-assignment/pre-attempt; it reads the structural evidence record, never the assignment label or downstream realization.

### 10.5 Assignment design parameter status

The current G4 text describes Bernoulli `p_i=0.5` as fixed. This is not consistent with the parent paired-potential contract and the field dictionary, which leave the randomization unit, strata, final probabilities, replicate count and variance procedure open. Therefore `p_i=0.5` is retained only as a **proposed candidate**, not a frozen or approved assignment parameter. The G4 assignment contract must be read accordingly until the design is formally frozen.

The same applies to the isolated synthetic service instance as assignment unit: it is a candidate conditional on evidence that the deployment opportunity and every relevant resource are non-rival. If any opportunity, queue, operator or resource is shared, the assignment unit must be the corresponding cluster or the design must be redesigned.

### 10.6 Reconciled schema status

| Item | Reconciled status |
|---|---|
| Shared schedule vs actual attempt | SEMANTICALLY RECONCILED; schema field placement specified |
| `potential_arm` vs realized `z_t` | RECONCILED; realized assignment isolated |
| `potential_id` key | RECONCILED IN PROPOSED CONTRACT; direct typed wrapper not implemented |
| Opportunity vs physical slot | RECONCILED SEMANTICALLY; non-rivality evidence open |
| Token state vs K7/`C_deploy_slot` | DERIVATION RULE SPECIFIED; token verifier not implemented |
| Seven P_tau leaves and candidate guard | NAMES/OWNERSHIP RECONCILED; independent evaluator not implemented |
| Clock ordering | RECONCILED SEMANTICALLY; runtime validator not implemented |
| `p_i=0.5` | PROPOSED ONLY; NOT FROZEN |
| Full paired-record diff | REQUIRED; no validator exists |
| Direct-Z_T structural/Reach/trajectory/EventHistory interfaces | NOT IMPLEMENTED |

**Disposition:** `MANIFEST_RECONCILED_TO_FIELD_DICTIONARY_PROPOSED_DELTA / SCHEMA_NOT_FROZEN / VALIDATOR_NOT_IMPLEMENTED / DESIGN_ONLY`.

No code, tests, fixtures, DGP/data, calibration, assignments, seed/roster, workflow dispatch or scientific execution is authorized or performed by this addendum.


## 11. Binary predicate and claim-process semantic reconciliation

The canonical Contribution Formalization Gate on `main` defines `P_tau(S_t,C_t,L) ∈ {0,1}`. The earlier wording “tri-state P_tau leaves / tri-state conjunction” in this manifest was an imprecise shorthand and is superseded by this clarification.

### 11.1 Predicate truth versus evidence status

- `P_tau_value` is binary and exists only when the evidence is sufficient to determine the predicate.
- Each K1–K7 leaf carries binary truth only when established, plus separate evidence status `ESTABLISHED_TRUE / ESTABLISHED_FALSE / UNRESOLVED`.
- Any established FALSE required leaf determines `P_tau_value=0).
- All seven required leaves established TRUE, with valid candidate membership, determines `P_tau_value=1).
- Otherwise the aggregate status is UNRESOLVED and no `P_tau_value` is emitted.
- Candidate membership in frozen `U_tau` is a domain guard, not an eighth K leaf. Candidate-domain failure blocks the experiment's predicate application; it is not `P_tau=0).

### 11.2 S/C/L ownership

Use the field dictionary §2.9 map:
- K1: `tau) identity plus target/package/boundary state in `S_t);
- K2: eligible source state in `S_t);
- K3: compatibility/dependencies from `S_t,C_t,L);
- K4: authorization from `C_t,L);
- K5: integrity from `C_t,L);
- K6: configuration prerequisites from `S_t,C_t,L);
- K7: entitlement from `C_t,L).

The evaluator consumes the immutable structural/contextual projection and evidence references. It must not receive `z_t), assignment ID, potential-arm label as an operand, or any downstream event/outcome. K7 is a treatment-induced contextual condition, but its value is independently evidenced and evaluated; the assignment label itself is not a predicate input.

### 11.3 Scheduled request versus actual deployment attempt

The common baseline contains one immutable `deployment_claim_schedule`. Its exogenous scheduled claim-request trigger is identical in both potential worlds and is generated independently of `Z_T). At the scheduled time:
- the same claim request is emitted in both arms;
- the entitlement adjudicator denies the claim in arm 0 because K7 is false;
- the adjudicator may accept it in arm 1 because K7 is true;
- an actual deployment attempt can follow only an accepted claim and is therefore a downstream arm-specific event.

This is the precise interpretation of the identical attempt/request calendar. It does not force an actual deployment attempt or resource-consuming deployment action to occur in both arms. If the event vocabulary uses “attempt” for the claim request, name it explicitly `claim_request_event`; reserve `deployment_attempt_event` for the post-acceptance downstream event.

### 11.4 Assignment probability status

The parent assignment/estimator contract now explicitly treats `p_i=0.5` as a candidate, not a frozen value. This manifest's §10.5 remains consistent: the final randomization unit, strata, probabilities, replicate count and variance method remain open. No assignments or seed material are generated.

**Disposition:** `P_TAU_BINARY_TRUTH / EVIDENCE_STATUS_SEPARATE / S_C_L_MAPPING_ALIGNED / COMMON_CLAIM_REQUEST_CALENDAR / DEPLOYMENT_ATTEMPT_DOWNSTREAM / DESIGN_ONLY`.

No schema freeze, implementation, test, fixture, DGP/data generation, calibration, assignment, roster, workflow dispatch or scientific execution is authorized or performed by this addendum.


## 12. Field-closure disposition and corrected record ownership

The field-level closure is recorded in the field dictionary §2.11. Apply these ownership corrections to this logical manifest:

- The unit baseline carries q_X **support membership**, not a mutable per-unit q_X weight. Exact q_X weights belong only in the evaluator-only bundle. Assignment probabilities p_i belong only in the realized assignment record.
- Need_preZ truth and S7 observation evidence are separate sidecars referenced by the experiment; they are not structural K1–K7 fields and are not inputs to P_tau.
- R_common is represented by a direct-Z_T common-randomness certificate and fingerprint; R_assign is independent assignment randomness. Neither may be inferred from or reuse the legacy theta_A seed bank.
- t_randomized, t_intervention_applied, t_predicate_evaluated and optional downstream t_actual_deployment_attempt are distinct clocks. Do not use a single t_Z or place an actual attempt in the pre-deployment record.
- The common ex-ante claim schedule is a baseline object. Service demand requests are a separate process. Actual deployment attempts are optional arm-specific downstream events after an accepted claim.
- The four evidence records do not alone define the full experiment: design identity, common-randomness certificate, direct potential key/outcome record, assignment record, evaluator-only q_X/truth bundle and Need_preZ/S7 sidecar remain separate interfaces.

These corrections are ownership clarifications only. They do not freeze the final randomization unit, q_X support/weights, assignment probabilities, L definition, common-randomness algorithm, or schema.


## Addendum — Cluster-level assignment and composite EventHistory (2026-12-01)

This addendum supersedes the earlier draft's assignment_record[unit_id, replicate_id] and p_i notation for the direct-Z_T design. It preserves service-unit-level potential outcomes and q_X masses while making the deployment-opportunity interference cluster the independent randomization unit.

### 1. Manifest nesting

Add an immutable interference_cluster record containing:
- interference_cluster_id and cluster_membership_digest;
- exhaustive member service_unit_ids and their baseline_history_refs;
- opportunity_id, opportunity_owner_cluster_id and pre-Z existence evidence;
- scheduler, operator/staff, resource, support and allocation manifest digests;
- explicit non-rivality and no-between-cluster-interference evidence;
- cluster-level assignment probability p_c and randomization-stratum reference.

Each member service unit retains its own q_X membership/mass and B1/UE binding. Each cluster has one realized assignment record per replicate. Every member receives the same cluster assignment. If any shared mutable/rival component crosses proposed cluster boundaries, merge those clusters before assignment; do not repair interference with standard errors after the fact.

### 2. Potential outcome nesting and estimand

For each cluster c, store both potential arms z=0,1. Within each arm, retain member-level structural/predicate/Reach/trajectory/EventHistory/B1/V_CONT potentials. Define q_c as the sum of member q_i and Y_c(z)=Σ_{i∈c}(q_i/q_c)V_CONT,i(z_c). Then theta_T(q_X)=Σ_c q_c[Y_c(1)-Y_c(0)]. The evaluator truth is computed from these cluster-paired member potentials and remains evaluator-only.

The realized assignment record is keyed by (interference_cluster_id, replicate_id), stores Z_T,c and p_c, and points only to the observed cluster arm and observed member outcomes. It must not expose the unassigned arm to the Analyzer.

### 3. Composite EventHistory binding

For every member service unit and each cluster potential arm, EventHistory binds the common D2 background-stage identity/digest, exact direct-Z_T trajectory identity and downstream deployment-realization record. The cluster shares one claim schedule/actual attempt and one installation/configuration/activation/controller-operational result; per-unit controller outputs may differ.

The same initial FunctionalState, D2 stage, ENABLED/request processes, controller scheduled read time and per-unit ENABLED input evidence are held fixed across paired arms. The selected FunctionalHistory rule set consists of common D2 rules plus DEPLOYMENT controller-output rules only. Direct-Z_T trajectory records feed deployment realization but do not write FunctionalState. G_A/G_M/TRAJECTORY rules are excluded from the primary direct EventHistory path. A DEPLOYMENT rule may set admission from an actual ADMIT/NO_ADMISSION controller output but may not set ENABLED. The materializer verifies that the controller input equals the independent ENABLED state derived from the common D2 process. Same-time conflicting state writes require explicit suborders, with controller output ordered after same-time ENABLED updates. No direct assignment/P_tau/T_acc/Reach/trajectory shortcut may write B1 FunctionalState.

### 4. Identification gate

The cluster manifest must prove no interference between clusters. Within-cluster interference is allowed and represented by the cluster potential outcome. If the proposed clusters cannot satisfy this boundary, the design must be regrouped before randomization or classified as not identified for the intended estimand. The singleton-service-unit case is a special case requiring positive non-rivality evidence.

This addendum is a design reconciliation only. It does not freeze cluster membership, assignment probabilities, sample size, variance estimator or scientific execution.
