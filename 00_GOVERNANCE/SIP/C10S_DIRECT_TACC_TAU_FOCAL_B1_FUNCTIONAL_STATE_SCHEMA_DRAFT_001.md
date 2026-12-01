# C10-S — TAU-FOCAL: B1 Functional-State and Event Schema Proposal (Draft 001)

**Status:** DESIGN / SOURCE-COMPATIBILITY PROPOSAL — NOT FROZEN; NOT APPROVED FOR IMPLEMENTATION, DGP GENERATION, CALIBRATION OR EXECUTION  
**Date:** 2026-12-01  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Canonical scientific boundary:** C09 PASS — bounded empirical causal support; C10 `Delta T_acc -> Delta V` OPEN  
**Main governance checked:** `00_GOVERNANCE/README.md`, `CHATGPT_BOOTSTRAP.md`, `CANONICAL_STATE.json`, `STATUS.md`, RMA v3.38, Evidence→Claim Matrix v1.47, traceability v3.38, operating principles v0.1.  
**Historical source reused:** Gate 131 S3 measurement/identification audit; AB residual-input ledger; D5.2-S extension; current C10-S direct-`T_acc` branch audits and functional-history source.  
**Execution:** no code changed, no tests/CI/workflows run, no DGP or data generated, no assignments/calibration/scientific execution performed.

## 1. Purpose and design question

Specify the minimum B1 functional-state and event contracts required to connect the user-selected `PKG-FOCAL-v1` service admission-management module to the existing B1 VCONT truth evaluator, while keeping:
- the structural accessibility predicate `P_tau(S,C,L)` pre-attempt and outcome-independent;
- installation, configuration, activation and runtime operation as distinct downstream events;
- the service-enabled state independent of the module and of assignment;
- D2 and `g_A` treatment axes untouched;
- the B1 scoring rule unchanged.

**Disposition:** the existing B1 state representation, generic EventHistory materializer and interval adjudicator are reusable as bounded software contracts. The existing causal rule generator is not a direct-`Z_T` mechanism. A new, explicitly versioned direct-`Z_T)/module-event functional mechanism is required. The semantic mapping remains a design hypothesis, not a validated application or accepted scientific result.

## 2. Canonical B1 contract recovered from source

### 2.1 FunctionalState fields

The existing `FunctionalState` contains:
- `enabled: bool`;
- `admission_behavior: ADMIT | NO_ADMISSION`;
- `profile: STANDARD | READ_ONLY | DISABLED`;
- `profile_config_id` and `profile_config_version`.

The state validator enforces the declared types and PROFILE identity/version.

Two distinct predicates exist in the source:

1. **Declarative validity:** `not enabled OR profile in {STANDARD, READ_ONLY}`. This represents the implication associated with the existing ENABLED/PROFILE configuration rule.
2. **B1 compliance:** `admission_behavior == (ADMIT if enabled else NO_ADMISSION)`.

The B1 interval scorer uses the second predicate. It does not include PROFILE declarative validity in the B1 compliance property. The two must not be conflated.

The service-enabled field is a state input. The module must not set it merely to improve B1 compliance. PROFILE remains separately governed configuration and must not be silently repurposed as the module's installation/activation flag.

### 2.2 Temporal truth and scoring

The accepted temporal contract summarized in Gate 131 is:
- `A_B1(i,k)` is the functional truth per unit and interval, with `1/0/?` semantics at the truth-contract level;
- `V_cont_truth = (1/K) * sum_k A_B1(i,k)` over equal-duration intervals;
- the observation window begins at `t0` and includes provision/installation;
- continuity is strict within each interval; a confirmed failure affects that interval;
- UNKNOWN yields bounds rather than being silently converted to 0 or 1.

The source-level `IntervalGrid` requires exact Decimal boundaries, strict ordering and equal widths. `adjudicate_intervals` applies the accepted half-open/internal and final-closed boundary convention to the complete EventHistory. Its current `FunctionalState` path is Boolean/fully materialized; the broader UNKNOWN/bounds truth contract must not be claimed as fully implemented by this simple path.

Gate 131 also states that S3 remains a passive, imperfect channel whose measurement model, error, lag, coverage and missingness are not validated. This new design does not close those measurement limitations. Reuse of Generator-side truth or the B1 scorer is not evidence that S3 can observe the truth.

## 3. Critical construct-alignment boundary

The selected module's declared purpose is to coordinate admission behavior with the service-enabled state. B1 evaluates precisely the consistency of those two fields.

That makes B1 a deliberately narrow, criterion-aligned outcome for this synthetic service contract. It does **not** provide an independent broad measure of service quality, demand satisfaction, throughput, user welfare, productivity, economic value or general TGCV Value.

A positive B1 result would show only that, in the declared synthetic mechanism and under the frozen B1 rule, the functional state path becomes more continuously consistent. It must not be described as independent validation of a broader value benefit.

To avoid a tautological positive result:
- the DGP must not set `admission_behavior` to the B1-expected value simply because `Z_T=1`, `P_tau=1`, or the module is marked active;
- module activation must not itself write a compliant B1 state;
- actual controller-operation events, service-enabled input, policy evaluation, and runtime failures must mediate any state transition;
- failure, delay, policy/configuration error, partial installation, rollback, null response and adverse response must remain possible under a separately specified ex-ante mechanism;
- the B1 adjudicator remains unchanged and receives only the completed functional state history.

The functional module may be designed to implement a service rule that is definitionally aligned with B1, but that criterion alignment must be reported openly. It is not a blinded independent outcome.

## 4. Proposed separation of state, configuration and events

### 4.1 Independent service state

The service's `enabled` process is external to `PKG-FOCAL-v1). Its baseline state and any transitions are generated by a separately identified service-control process. It is held under the same exogenous process across the two potential `Z_T) arms for each paired baseline history.

The module reads this state; it does not create, enable, disable or rewrite it.

### 4.2 Module and controller state (sidecar, not B1 fields)

A separately versioned module/runtime event record should carry, at minimum:

| Field | Meaning |
|---|---|
| `world_id / world_version / dgp_id / dgp_version` | New direct-`Z_T` world identity |
| `unit_id / baseline_history_ref` | Target service and paired baseline |
| `potential_id / z_t / intervention_version` | Exact direct intervention arm |
| `deployment_slot_id / slot_state / provenance` | Dedicated deployment resource and structural evidence |
| `package_id / package_version / artifact_digest` | `PKG-FOCAL-v1` identity |
| `p_tau_rule_id / p_tau_version / p_tau_result` | Ex-ante structural admissibility result |
| `attempt_id / actor_id / event_time` | Deployment attempt and responsible actor |
| `receipt_state / integrity_state / compatibility_state` | Distinct receipt and validation events |
| `installation_state / configuration_state / activation_state` | Distinct downstream realization states |
| `policy_id / policy_version / validation_result` | Admission policy and configuration validation |
| `controller_runtime_state / decision_event_ref` | Actual runtime controller operation |
| `fault / retry / rollback / background_provision / crossover` | Deviations and alternative realization paths |
| `trajectory_ref / reach_ref / common_randomness_ref` | Exact upstream potential identities |
| `event_time / observation_time / ingestion_time` | Distinct event and observation clocks |
| `causal_family / provenance_ref` | Event provenance and causal role |

These are proposed fields, not existing code fields. The exact schema, truth/evidence distinction, tri-state semantics, actor and temporal definitions remain open.

### 4.3 B1 FunctionalState projection

The EventHistory continues to carry the existing B1 functional fields only:
- `enabled`;
- `admission_behavior`;
- `profile`;
- `profile_config_id/version`.

The sidecar module/event record explains why a functional state changed. It does not add treatment or module identity to the B1 scoring predicate.

The initial post-`Z_T` functional state for both potential arms must be tied to the same baseline service history and exogenous service-state process. Any arm-specific initial state requires an explicit, causally justified event at the correct time; it cannot be silently initialized to a favorable state.

## 5. Proposed functional transition mechanism

The new mechanism must be an event-driven DGP contract, not a rule that writes the outcome from assignment.

Candidate ordered event families:

1. `STRUCTURAL_SLOT_ASSIGNED`: the intervention changes the dedicated deployment-slot condition.
2. `ACCESSIBILITY_ADJUDICATED`: `P_tau(S,C,L)` derives whether `TAU-FOCAL` is structurally admissible before any attempt.
3. `DEPLOYMENT_ATTEMPTED`: an actor initiates deployment when permitted by the event protocol.
4. `ARTIFACT_RECEIVED_AND_VERIFIED`: package identity/integrity and receipt are independently recorded.
5. `INSTALLATION_COMPLETED`: installation event succeeds; distinct from accessibility and receipt.
6. `CONFIGURATION_VALIDATED`: the declared admission policy/configuration passes its own checks.
7. `MODULE_ACTIVATED`: the controller becomes available for runtime decisions.
8. `CONTROLLER_EVALUATION`: the active controller reads the independently generated service-enabled state and the frozen admission-policy inputs.
9. `ADMISSION_DECISION_EMITTED`: an actual runtime decision is emitted, with the observed decision mapped to `ADMIT` or `NO_ADMISSION`.
10. `RUNTIME_FAULT / RECOVERY / ROLLBACK`: faults can interrupt or change the functional state and must be represented explicitly.

Only events that change the B1 functional state become `FunctionalTransition` rows. The sidecar log preserves the full deployment/controller event history, including events that do not change the B1 state.

### 5.1 State transition rules

- `enabled` changes only through the independent service-control process.
- `admission_behavior` changes only when supported by a recorded controller/operational event under the declared policy and service state.
- The module can influence the admission decision only after successful installation, configuration validation and activation.
- Accessibility, assignment, installation or activation alone cannot directly set `admission_behavior`.
- A runtime fault, stale configuration, invalid policy, timeout, rollback or controller failure may leave the prior state unchanged or create a non-compliant state, as specified by the ex-ante mechanism.
- PROFILE changes require their own configuration identity/version under the existing source contract; this proposal does not make PROFILE a treatment variable.

No numeric probabilities, event latencies, baseline error rates, runtime reliability, policy parameters, K, T*, grid resolution, sample sizes or scenario truths are set here.

## 6. Direct-Z_T treatment-axis contract

The current `FunctionalHistoryRule` source allowlist is `D2 | G_A | G_M | TRAJECTORY`; trajectory rules are explicitly D2- or G_A-axis. It has no direct-`Z_T` source or module-event source.

Therefore:
- do not encode `Z_T) as D2-Z or as a `g_A) coordinate;
- do not add a direct-`Z_T) label to the existing D2/g_A rule path without a separately versioned contract and isolation audit;
- define a new functional-history mechanism/adapter keyed by baseline history × direct-`Z_T` potential × common-randomness identity;
- generate the two potential functional paths from the same exogenous service state, request/policy inputs and common randomness where the design requires pairing;
- preserve distinct potential IDs, event manifests, profile identities and B1 history hashes;
- ensure the functional generator cannot read the B1 adjudicated score or evaluator truth.

The generic `EventHistoryGenerationSpec` / `generate_event_history` may materialize each fully specified potential state path. It does not generate the causal relationship itself.

## 7. EventHistory and B1 scoring interface

For each baseline history (h), the new orchestrator supplies two separately identified complete EventHistories:
- (H_h(0)): direct structural intervention control potential;
- (H_h(1)): direct structural intervention treatment potential.

Both use the same frozen support, interval grid, B1 rules version, PROFILE configuration identity (unless an explicitly governed profile transition is part of the treatment, which is not proposed here), service-enabled exogenous process and common-randomness contract.

The unchanged B1 adjudicator computes the interval compliance sequence and (V_{cont}(h,z)) from each EventHistory. A new evaluator may then compute the pre-specified paired contrast over the target (q_X) population, subject to support, interference and weighting rules defined in a later protocol.

The evaluator must not infer the mechanism from the VCONT contrast. Mechanism evidence comes from the independently identified Reach, trajectory, deployment and runtime event records.

## 8. Required controls and falsification opportunities

A later protocol must include, at minimum, distinct opportunities to observe:
- accessibility first stage without successful deployment;
- successful installation but failed configuration/activation;
- activation with runtime faults or stale policy;
- accessibility/trajectory change without B1 response;
- B1 null response despite a structural first stage;
- adverse B1 response under a specified fault/rollback mechanism;
- no accessibility first stage;
- unsupported structural states or target-support failure;
- residual direct paths through general compute, staffing, permissions, service capacity, demand, information or other resources.

The B1 outcome must not be made positive by parameter selection after seeing results. Any positive, null or adverse truth must be derived from an ex-ante functional mechanism whose parameters and rationale are fixed before calibration/confirmatory execution.

## 9. Reuse and non-reuse decision

| Component | Disposition |
|---|---|
| Existing `FunctionalState` fields and validation | REUSE WITHOUT SEMANTIC CHANGE |
| Existing B1 `compliant` predicate | REUSE WITHOUT SEMANTIC CHANGE |
| PROFILE declarative-validity predicate | KEEP DISTINCT; NOT PART OF B1 COMPLIANCE |
| Generic `EventHistory` schema | REUSE WITH NEW DIRECT-`Z_T` POTENTIAL IDENTITIES |
| `EventHistoryGenerationSpec` / `generate_event_history` | REUSE AS MATERIALIZER OF EXPLICIT PATHS |
| `IntervalGrid` / B1 interval adjudicator | REUSE WITHOUT SEMANTIC CHANGE, subject to exact support/rules |
| Current `FunctionalHistoryRule` D2/g_A/G_M/TRAJECTORY generator | NOT A DIRECT-`Z_T` MECHANISM |
| D2 / g_A VCONT truth evaluators | NOT DIRECT-`Z_T` EVALUATORS |
| New module event schema and runtime mechanism | NOT IMPLEMENTED |
| New direct-`Z_T` functional history adapter and evaluator | NOT IMPLEMENTED |

## 10. Open decisions before implementation

1. **Service contract:** define what constitutes an eligible admission request, policy input and actual controller decision; the current B1 state schema does not contain request-level detail.
2. **Baseline controller:** specify the non-module admission-control process without choosing it to create a desired treatment contrast.
3. **Runtime evidence:** define how controller decisions, faults and interruptions map to the persistent `admission_behavior` state.
4. **Enabled-state process:** define its source and common-history invariance; the module must not control it.
5. **Outcome alignment:** accept that B1 is a narrow criterion-aligned outcome, or stop and select a separately governed outcome rather than claiming broad Value.
6. **D5.2-S material components:** identify every resource, permission, dependency and service-side effect of the dedicated deployment slot.
7. **AB-06/07:** define the new deployment event protocol and any joint technical dependencies; the existing D2 point-mass exception does not transfer.
8. **Temporal contract:** define event-time versus observation-time, support, T*, grid and resolution through the appropriate governed process; do not choose values in this proposal.
9. **S3 measurement:** preserve Gate 131's open status; no measurement model, calibration or imperfect-S3 identification is created here.
10. **Governance:** produce a separate DGP/protocol review and obtain explicit authorization before implementation that generates DGP data, calibration or scientific execution.

## 11. Gate disposition and next operation

| Gate | Status |
|---|---|
| Package functional direction | USER-SELECTED |
| B1 source contract reconstruction | COMPLETED AT SOURCE LEVEL |
| B1 criterion alignment | IDENTIFIED / REQUIRES EXPLICIT ACCEPTANCE |
| B1 functional transition mechanism | OPEN |
| Service admission request/policy semantics | OPEN |
| Direct-`Z_T` functional-history adapter | NOT IMPLEMENTED |
| EventHistory / B1 scorer reuse | CONDITIONALLY COMPATIBLE |
| New DGP / protocol | NOT FROZEN |
| Implementation authorization | NOT GRANTED |
| Scientific execution authorization | NOT GRANTED |

**Next operation:** perform a material-path / intervention-isolation review of the dedicated deployment slot and the module's required permissions, compute, configuration, service interfaces and controller dependencies. This determines whether the assigned change is genuinely a bounded structural accessibility intervention under D5.2-S or a broader resource/service package whose material components must be represented or bounded. No code or data work before that review.

## 12. Governance boundary

- This is a research-branch design proposal only.
- It does not modify or supersede any accepted B1, D2, `g_A`, EventHistory, VCONT, S3, AB-06/07 or D5.2-S contract.
- No RMA, Evidence→Claim Matrix, traceability, STATUS, Decision Record or `main` artifact was changed.
- No code, tests, DGP, data, assignments, roster, calibration, CI/workflow or scientific execution was created or run.
- Existing theta_A frozen identities and historical records remain immutable.
- C09 remains PASS at its bounded level; C10 remains OPEN.
