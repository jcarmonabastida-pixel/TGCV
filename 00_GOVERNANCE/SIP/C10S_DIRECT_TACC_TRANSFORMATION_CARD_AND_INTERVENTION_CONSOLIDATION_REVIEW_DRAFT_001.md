# C10-S — TAU-FOCAL Transformation Card and Direct Structural Intervention Consolidation Review (Draft 001)

**Status:** CONSOLIDATION REVIEW — RECOMMENDED SEMANTICS / NOT FROZEN / NOT APPROVED FOR IMPLEMENTATION OR EXECUTION  
**Date:** 2026-12-01  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Canonical basis:** RMA v3.38; Evidence→Claim Matrix v1.47; adopted C09 D5.2-S extension; DEC-C10-095…103; Gate 128, 131 and 154; direct-Z_T assignment contract and prior TAU-FOCAL structural/functional drafts.  
**Scientific status:** C09 = PASS — bounded empirical causal support; C10 `ΔT_acc → ΔV` = OPEN.  
**Authorization:** design/reconciliation only; no implementation, DGP generation, calibration, assignment/roster generation, workflow dispatch or scientific execution.

## 1. Decision objective

Select the design that gives the strongest defensible test of whether a specified structural accessibility intervention causes a change in the accepted, bounded Value dimension operationalized by `V_CONT).

The governing methodological precedent is adopted C09 D5.2-S. It explicitly allows a randomized intervention to implement the structural accessibility transition itself. The primary causal question is then the total effect of that assigned structural intervention. A separate mediation estimator for `T_acc → Reach → Trajectory` is **not required** merely to identify that total effect. Any claim about a specific mediated pathway is a separate, stronger claim.

The recommended route is therefore:
- assign one coherent, versioned structural permission/capability that changes the pre-outcome admissibility of `TAU-FOCAL`;
- reconstruct `T_acc` from the frozen structural state and outcome-independent `P_tau`, never from installation or success;
- hold every other material intervention component invariant;
- estimate the total effect on `V_CONT` under an explicitly declared observation regime;
- interpret the result only as a bounded causal contribution to the accepted continuity dimension of Value.

## 2. Consolidated transformation card — recommended semantics

| Attribute | Consolidated definition |
|---|---|
| Transformation ID | `TAU-FOCAL` |
| Candidate universe | `U_tau = {TAU-FOCAL}`, frozen before assignment |
| Package | `PKG-FOCAL-v1`, one immutable signed service admission-management module |
| Target | One designated synthetic service instance and deployment boundary |
| Baseline state | Service exists; focal module is absent/inactive; service ENABLED/DISABLED state is maintained independently |
| Operation | Deploy, install, configure, validate and activate the focal module; synchronize its admission policy/configuration with the independent service state |
| Resulting capability | The service has an admission controller capable of evaluating eligible requests under the frozen policy and producing ADMIT when enabled or NO_ADMISSION when disabled |
| Transformation boundary | The designated service's admission-control function only |
| Accessibility meaning | The complete transformation is structurally admissible ex ante under `P_tau`; it is not yet installed, activated or successfully operating |
| Realization | A later, contingent event sequence; it may not be attempted, may fail, partially complete, roll back or operate incorrectly |

### 2.1 Crucial ontology separation

These are distinct states and must remain distinct in data and causal logic:

1. **Candidate transformation:** the ex-ante defined operation `TAU-FOCAL`.
2. **Accessible transformation:** `TAU-FOCAL ∈ T_acc` because all required structural conditions satisfy `P_tau`.
3. **Attempted transformation:** an authorized actor issues a deployment request.
4. **Installed/configured transformation:** package installation/configuration events succeed.
5. **Activated transformation:** the module is activated and policy/configuration validation completes.
6. **Functionally realized capability:** the controller actually processes service state and eligible requests.
7. **Value outcome:** the resulting functional history is adjudicated under B1 into `V_CONT).

Therefore `T_acc` is not installation, activation, controller success, Reach, trajectory, B1 or V_CONT. The capability is the semantic target of the transformation; accessibility is the pre-outcome availability of the operation that could realize it.

## 3. Reconciliation of the slot semantics

### 3.1 Recommended treatment definition

Define `C_deploy_slot` as a **resource-neutral, exclusive logical entitlement** for the focal package to claim one already-existing deployment opportunity at the same target boundary and during the same fixed window.

- `Z_T=0`: the focal package does not hold the entitlement and cannot claim that common opportunity.
- `Z_T=1`: the focal package holds the entitlement and may claim the same common opportunity.
- The common opportunity, deployment agent, scheduler, resources, operator capacity, authorization, package artifact, dependencies, network, service capacity, request stream and duration already exist identically in both arms.
- The entitlement does not provision capacity, increase queue priority for unrelated work, extend the window, grant installation authorization, provide support, or modify service policy.
- Deployment remains optional and downstream; the token does not issue a request or guarantee success.

This is a structural permission/capability assignment of the kind contemplated by D5.2-S, **provided** the source mapping demonstrates that it is the only assigned structural difference and that it changes the admissibility of the defined transformation.

### 3.2 Explicit historical discrepancy — not silently overwritten

The earlier structural draft uses “dedicated deployment slot” and at points “capacity”; the later audit proposes a logical entitlement to a pre-existing opportunity. The functional supplement confirms that the slot must not be disguised extra compute, staffing, budget, authorization, information, demand, service capacity or operational support.

This review recommends the logical-entitlement interpretation because it gives the cleanest accessibility-only intervention. It does not silently amend or erase the earlier drafts. Before schema freeze, the source-level contract must establish that “slot” means an entitlement over a common pre-existing opportunity, not newly supplied capacity. If this cannot be made consistent with the intended operation, the intervention must be redesigned or classified as a package intervention.

## 4. Consolidated P_tau contract

`P_tau(S_0,C_0(z),L)` is evaluated after assignment has applied the entitlement condition and before any deployment attempt or realization. The non-treatment baseline fields are frozen pre-Z; `C_deploy_slot(z)` is post-Z. The predicate reads that structural condition and its evidence, not the assignment label `Z_T` itself, nor any post-attempt realization/outcome.

### 4.1 Candidate membership guard

`TAU-FOCAL ∈ U_tau` is checked independently. The candidate universe is immutable and treatment-blind.

### 4.2 Required structural conditions

The predicate is TRUE iff every required condition below is TRUE; FALSE if at least one fully observed required condition is FALSE; UNKNOWN if no observed false condition settles the conjunction but one or more required conditions cannot be established.

| Condition | Required evidence | Arm behaviour |
|---|---|---|
| K1 — target/package identity and boundary | Frozen target, service, package, version, artifact identity and deployment-boundary match | Invariant |
| K2 — eligible source state | Service exists; package absent/inactive; no pre-existing focal capability | Invariant |
| K3 — compatibility and dependencies | Target/package compatibility; all required dependencies and interfaces available at frozen versions | Invariant |
| K4 — authorization | Pre-existing principal, scope and permission to install/activate package | Invariant; not granted by Z_T |
| K5 — integrity | Package signature, digest and trust validation | Invariant |
| K6 — configuration prerequisites | All pre-deployment configuration/schema/API prerequisites required for a valid installation are satisfied | Invariant |
| K7 — deployment entitlement | Exclusive entitlement to claim the common deployment opportunity during the fixed window | Sole assigned difference |

The K3/K6 split is provisional: if the authoritative compatibility contract already subsumes configuration prerequisites, they may be represented as typed subconditions of K3 rather than duplicated. No prerequisite may be omitted. The final field map must state the exact rule, evidence source, timestamp boundary and tri-state semantics for every leaf condition.

### 4.3 Primary positive-support world

When K1–K6 are evidenced TRUE in both arms:
- Arm 0: K7=FALSE, hence `P_tau(0)=FALSE` and `TAU-FOCAL∉T_acc(0)`.
- Arm 1: K7=TRUE, hence `P_tau(1)=TRUE` and `TAU-FOCAL∈T_acc(1)`.

This is an expected structural first-stage contract, not an observed result. If any K1–K6 condition is FALSE or UNKNOWN, the pair must retain its actual state; it must not be forced into the positive-support class.

### 4.4 Information and timing firewall

P_tau must not read:
- deployment request, actor, receipt, retry, installation, configuration completion, activation or rollback;
- controller operation, service requests after treatment, admission decisions or FunctionalState transitions;
- Reach, trajectory, EventHistory, B1, V_CONT, Outcome or Value;
- future evidence unavailable at the post-assignment, pre-attempt evaluation time.

## 5. Two-arm intervention and invariance contract

The paired potential records share the same:
- baseline history/unit, target system/service and deployment boundary;
- `U_tau`, transformation semantics and package artifact/version/digest;
- K1–K6 values and evidence;
- common deployment opportunity/window, scheduler, agent/toolchain and resource limits;
- compute, storage, network, dependencies, interfaces and credentials;
- operator/staff availability, support, skill and effort budget;
- service ENABLED/DISABLED process, admission policy and eligible request process;
- target distribution `q_X`, common exogenous regime `R_common`, observation regime, B1 rule/grid/horizon and evaluator.

The only intended pre-deployment difference is K7 entitlement. The future canonical diff validator must compare all declared fields and fail on any unclassified field; it must not compare only a hand-selected subset.

**Interference rule:** if the opportunity is physically shared and entitlement assignment to one unit changes another unit's access or outcomes, the assignment unit must be the shared slot/queue cluster or interference must be explicitly modelled. No independent per-service assignment is allowed under hidden shared-slot interference.

## 6. Downstream functional mechanism — no forced B1

After P_tau/T_acc are independently derived, deployment and operation proceed through a separate event-generating mechanism:

`Z_T → C_deploy_slot → P_tau → T_acc → Reach → Trajectory → deployment attempt → receipt/integrity → install → configure/validate → activate → controller runtime → FunctionalState/EventHistory → B1 → V_CONT`.

The module's independent functional contract is:
- service ENABLED: evaluate eligible requests under the frozen admission policy and be capable of emitting ADMIT;
- service DISABLED: emit NO_ADMISSION;
- do not change the service-enabled state;
- keep module configuration/profile identity and validation separate from runtime admission behaviour;
- fail safely on invalid/unavailable configuration.

The mechanism must allow:
- no attempt despite accessibility;
- request rejection, timeout, receipt/integrity failure;
- install/configuration/validation failure;
- activation failure, stale policy or synchronization error;
- runtime faults, incorrect decisions, partial operation and rollback;
- null or adverse B1/V_CONT outcomes.

Assignment, entitlement, installation or activation must never directly set `admission_behavior`, `A_B1` or `V_CONT`. The functional state path must arise from actual controller events and the independent service/request processes.

## 7. Value → V_CONT → B1 contract recovered

The construct audit is reconciled with Gate 128. The accepted chain for this experiment is:

- **Value:** TGCV's downstream evaluative construct, not an intrinsic property of accessibility or trajectory.
- **V_CONT:** the one provisional, bounded synthetic Value dimension selected by DEC-C10-099 and operationalized as temporal continuity of the service's effective admission capability under the B1 purpose.
- **VCONT-B1-MIN:** accepted ex-ante ordinal rule: within this dimension, greater continuity is not valued worse than less continuity; equal levels represent equal valuation in the dimension.
- **B1/A_B1:** under accepted Gate 154 scope, the interval-level temporal adjudication covers admission/non-admission behaviour required by the independently maintained ENABLED/DISABLED state. PROFILE remains a declarative contractual field, but PROFILE exposure is outside the current V_CONT temporal adjudication because no independent PROFILE-exposure truth trajectory exists.
- **V_CONT truth:** existing temporal aggregation under DEC-C10-100…102, including 1/0/UNKNOWN semantics, equal-duration intervals, t0 window and bounds for unknown intervals.
- **Need_preZ:** DEC-C10-095 requires an explicit, versioned, reserved baseline objective stipulation per B1/UE at t−1. It is not an assignment, P_tau input, causal eligibility rule, covariate or mediator; its exact role in the value-relevance interpretation of the direct-Z_T q_X estimand remains open.

This accepted mapping is bounded to admission-behaviour continuity. It does not establish complete B1 contractual compliance (including PROFILE exposure), total/contextual Value, net benefit, business success, demand satisfaction, user welfare, productivity or a universal Value function. Gate 128 explicitly left per-unit Need_preZ unresolved; DEC-C10-095 supplies its truth-generation semantics but not its role in the new direct-Z_T Value interpretation. Until that mapping is resolved, report theta_T as an effect on V_CONT and keep the stronger Value-attribution wording conditional. The earlier preliminary traceability audit's “mapping not demonstrated” wording must be read as superseded by recovery of Gate 128's explicit acceptance record, while its scope and validity cautions remain.

Criterion-alignment risk remains because the module's functional contract and B1 criterion concern the same service function. Mitigation is not to weaken B1 but to preserve independent specifications, evaluator blindness, actual event-derived FunctionalState, and null/adverse/failure scenarios. If the event mechanism simply writes the B1-compliant state by design, the experiment is invalid.

## 8. Primary estimand and causal interpretation

Use the direct-intervention contract's primary total effect:

`theta_T(q_X)=Σ_i q_i[V_CONT_i(I_T(1),R_common)-V_CONT_i(I_T(0),R_common)]`.

This is the effect of the assigned, versioned structural accessibility intervention on the bounded V_CONT Value dimension.

- Do not relabel it as legacy DEC-C10-103 `theta_A`; the treatment definition and estimand identity differ.
- Use `theta_T_pkg` (or an explicitly approved package-effect name) if material non-accessibility co-interventions remain.
- Under D5.2-S, no separate mediation estimator is required to identify this total effect.
- Reach/trajectory contrasts are pre-specified mechanism diagnostics, not a mediation decomposition or indirect effect.
- A claim that the effect is specifically mediated through `T_acc → Reach → Trajectory` requires a separate causal mediation design and assumptions; it is not part of this primary estimand.

A bounded positive `theta_T` supports a causal effect on the measured V_CONT dimension only if the structural/measurement gates pass. Interpreting that effect as a causal contribution to the valued baseline purpose additionally requires closure of the Need_preZ/Gate 154 value-relevance gate. The structural/measurement gates are:
1. the assigned intervention is coherent and versions are well-defined;
2. `P_tau` independently reconstructs the first stage `T_acc(0)≠T_acc(1)` from pre-Z invariant inputs plus the assigned entitlement condition, at a time strictly before any deployment attempt;
3. the material-component/invariance and interference gates pass;
4. assignment, positivity, target weights `q_X`, common-R pairing and estimator are valid;
5. the V_CONT Value mapping and measurement regime are explicit and valid;
6. truth/evaluator fields are firewalled from assignment and analysis.
7. the per-unit Need_preZ baseline-purpose mapping is reconciled with V_CONT without conditioning/filtering the primary causal estimator; until then the Value-attribution interpretation remains conditional.

## 9. Observation regime and Gate 131 boundary

Gate 131 states that the S3 signal-to-truth measurement model is not identified/validated and point identification under imperfect S3 is not established. To maximize causal clarity in the first synthetic confirmatory design, the recommended primary observation regime is **IDEAL_PERFECT_COMPLETE**, explicitly declared as an ideal synthetic measurement assumption. This isolates causal design/estimator performance from an unvalidated observation-error model.

This choice does not validate S3 or imply that real-world observations are perfect. Error, lag, missingness and partial-identification robustness belong in a separately specified and authorized measurement study. If the scientific objective requires imperfect S3 in the primary experiment, stop and complete the measurement model before freezing the design.

## 10. Causal scenario families to preserve

The direct-Z_T DGP should, after design freeze and separate authorization, include at minimum:
- positive `theta_T` with verified first stage and all isolation gates passing;
- exact null `theta_T=0) despite a verified first stage;
- negative `theta_T` through an explicit adverse functional mechanism;
- accessibility first-stage null;
- co-intervention/residual direct-path diagnostic where isolated attribution must abstain;
- support/positivity failure;
- invalid structural edit that does not derive coherently from the frozen `F(S,C,L;U_tau,P_tau)`.

These are design families, not frozen numeric truths, calibration targets or a roster. The generator must not be tuned to produce a positive result.

## 11. Reuse and implementation boundary

Reuse, after exact interface compatibility is demonstrated:
- structural atoms, structural delta and low-level Reach engine;
- existing trajectory validation/engines behind a new direct-Z_T potential adapter;
- generic FunctionalState/EventHistory materialization and B1 interval adjudication;
- q_X/common-R and truth/analysis firewall infrastructure.

New, narrowly scoped direct-Z_T adapters are required for:
- intervention identity and paired structural potential keys;
- post-Z/pre-attempt `P_tau` evaluation and typed evidence;
- derivation of `T_acc` from the canonical structural mapping;
- Reach/trajectory potential binding to direct-Z_T identity;
- deployment/event mechanism and FunctionalHistory source;
- evaluator-side `theta_T_truth` and assignment-side `theta_T_hat` separation.

Do not modify or relabel D2, `g_A`, the legacy `theta_A` bridge, B1 rules, or the integrated historical benchmark. Do not reuse the old `theta_A` roster/identity bank.

## 12. Outstanding closure gates

| Gate | Required evidence | Current status |
|---|---|---|
| Semantic reconciliation | This card accepted as one coherent interpretation of the prior structural and functional drafts | REVIEW DRAFT |
| Canonical F/P_tau mapping | Exact source-level mapping from S,C,L and all P_tau leaves to `T_acc` | OPEN |
| Need_preZ / Gate 154 value scope | Preserve per-unit baseline purpose truth and narrow V_CONT to admission continuity; resolve value relevance without conditioning causal estimator | CONDITIONAL / OPEN |
| Slot material equivalence | Evidence that entitlement consumes no additional resource and handles shared-slot interference | OPEN |
| Complete field coverage | Every source field typed as invariant/treatment/derived/downstream/evaluator/observed/governance | PARTIAL |
| Functional adapter contract | Exact FunctionalState, PROFILE, event vocabulary, clocks and failure rules | OPEN |
| Assignment/estimator contract | Randomization unit/probabilities, q_X weights, common-R, estimator/variance, truth firewall | OPEN |
| Measurement regime | Ideal perfect-complete assumption explicitly frozen for primary design, or validated alternative | PROPOSED |
| Outcome independence | B1 evaluator blind; mechanism can fail/adversely affect outcome | OPEN |
| D5.2-S isolation gate | All material components constitutive/invariant/separately accounted for | OPEN |
| Authorization | Separate explicit approval for implementation, calibration and execution | NOT GRANTED |

## 13. Next operation

Perform a **source-level canonical accessibility mapping audit** before any implementation. Recover the exact frozen `F(S,C,L;U_tau,P_tau)` semantics, inspect how the existing `TAU-FOCAL` atom and structural snapshots map into that construction, and prove that the proposed entitlement is a legitimate structural permission coordinate rather than an arbitrary flag. Compare both potential configurations without generating DGP outcomes or assignments.

The audit must return one of:
- `PASS — COHERENT DIRECT STRUCTURAL ACCESSIBILITY OPERATOR`;
- `CONDITIONAL — OPERATOR WITH EXPLICIT BOUNDED COMPONENTS`;
- `NOT IDENTIFIED — NO ISOLATED OPERATOR`;
- `BLOCKED — HISTORICAL DGP IDENTITY CONFLICT`.

Only a PASS or explicitly bounded conditional result should proceed to final schema reconciliation. No implementation authorization is implied.

## 14. Governance and execution boundary

This document is a research-branch consolidation review only. It does not supersede or silently rewrite earlier drafts, adopted D5.2-S, DEC-C10-099…103, Gate 128, Gate 131, RMA, Matrix, STATUS or TGCV Core.

No code, test, fixture, DGP, data, calibration, assignment, roster, workflow dispatch or scientific execution is authorized or performed. No main write or claim promotion.

`scientific_execution=false`  
`DGP_generation_authorized=false`  
`calibration_authorized=false`  
`workflow_dispatch_authorized=false`  
`main_write_authorized=false`  
`claim_promotion_authorized=false`

**Disposition:** `CAUSAL_FIRST_TRANSFORMATION_CARD_CONSOLIDATED / D5_2_S_TOTAL_EFFECT_ROUTE_SELECTED / CANONICAL_F_PTAU_MAPPING_OPEN / DESIGN_ONLY`.
