# C10-S — TAU-FOCAL Admission-Management Module: Functional Transformation Specification (Draft 001)

**Status:** USER-SELECTED DESIGN DIRECTION — SEMANTIC / FUNCTIONAL DRAFT; NOT FROZEN, NOT APPROVED FOR IMPLEMENTATION OR EXECUTION  
**Date:** 2026-12-01  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Related drafts:**  
- `C10S_DIRECT_TACC_TAU_INSTALL_STRUCTURAL_ACCESSIBILITY_SPEC_DRAFT_001.md`
- `C10S_DIRECT_TACC_TAU_INSTALL_PIPELINE_COMPATIBILITY_AUDIT_001.md`
- `C10S_DIRECT_TACC_TAU_INSTALL_EVENTHISTORY_VCONT_COMPATIBILITY_AUDIT_001.md`

## 1. User decision and semantic clarification

The user selected the functional interpretation that `PKG-FOCAL-v1` is not a generic software package. It is a **service admission-management module**.

Its purpose is to provide the target service with a state-aware admission-control capability: when the service is enabled, it can admit eligible requests; when the service is disabled, it can maintain a no-admission state. The module coordinates the admission-control behavior with the independently maintained service-enabled state.

This is a design choice for a bounded synthetic system. It is not a claim that the existing D2 DGP, any real software system, or any observed C10-S data already has this functional meaning.

This document is a semantic supplement to the earlier installation/accessibility draft. It does not silently rewrite or freeze that draft. Where this supplement narrows the package's functional identity, the two documents must be read together pending a consolidated, reviewed specification.

## 2. Transformation card

| Attribute | Proposed definition |
|---|---|
| Candidate ID | `TAU-FOCAL` |
| Package ID | `PKG-FOCAL-v1` |
| Package type | Service admission-management / admission-control module |
| Target | One designated synthetic service instance |
| Baseline state | The service exists; the module is not installed/active; the service-enabled state is maintained independently |
| Operation | Install, configure, validate and activate the module, then synchronize its admission-control policy with the service-enabled state |
| Resulting capability | The service can apply an admission decision consistent with its enabled/disabled state |
| Transformation boundary | The designated service's admission-control function only |
| Candidate universe | Singleton `U_tau={TAU-FOCAL}` |

The transformation is the acquisition of a capability, not a promise that every subsequent request will be admitted, that the service will perform better, or that B1 VCONT will increase.

The module must not define or modify the service-enabled state itself. That state is an independent input to the admission-control function.

## 3. Functional contract, independent of the B1 score

The module's externally specified functional contract is:

- If the service is enabled, the admission controller evaluates eligible requests under the frozen admission policy and can produce an `ADMIT` decision.
- If the service is disabled, the admission controller produces `NO_ADMISSION`.
- The module must not change the enabled/disabled state merely to make the admission behavior appear consistent.
- The module's policy/configuration identity, validation status and activation status are separately recorded.
- Invalid, unavailable or unverified configuration must fail safely; it must not be recorded as successful activation.

The service's enabled state and the module's admission behavior remain separate functional-state fields. The module provides the mechanism that can coordinate them; it does not collapse them into one field.

## 4. Relationship to the pre-specified B1 outcome

The existing B1 compliance rule remains unchanged:

`compliant_t = (admission_behavior_t == (ADMIT if enabled_t else NO_ADMISSION))`.

The existing interval grid and VCONT aggregation also remain unchanged:

`V_cont = mean(interval_compliance_t)`.

The module's functional contract is expected to be relevant to this independent B1 criterion, but the B1 adjudicator must remain a separate evaluator. It must not read the treatment assignment, package identity, accessibility predicate, Reach, or trajectory when scoring an interval. It receives only the frozen functional state history and the already governed profile/rules.

### 4.1 Construct-validity / criterion-alignment risk

There is a material risk of designing the package to satisfy the exact B1 criterion and then treating that result as independent confirmation. The design must therefore avoid defining the module as “software that maximizes VCONT” or using the B1 score to configure the module.

Instead:
- freeze the module's service-level functional contract independently;
- freeze the B1 compliance rule independently and unchanged;
- keep the evaluator blind to treatment and package identity;
- retain scenarios in which accessibility changes but installation, activation, policy synchronization or subsequent functional behavior fails to improve B1;
- report that this is a deliberately bounded mechanism/outcome pairing, not independent evidence that the same effect generalizes to other value constructs.

If the B1 criterion cannot be defended as an independent assessment of the service's functional contract, VCONT is not a suitable outcome for this new experiment and the design must stop for outcome redesign rather than forcing the mapping.

## 5. Causal sequence and event separation

The proposed temporal sequence is:

`Z_T`
`-> C_deploy_slot`
`-> P_tau(S,C,L) / T_acc`
`-> deployment request / actor / artifact-version`
`-> receipt and integrity validation`
`-> installation`
`-> configuration and policy validation`
`-> activation`
`-> admission-control operation`
`-> FunctionalState transitions`
`-> EventHistory`
`-> B1 interval adjudication`
`-> V_cont`.

Important distinctions:

- `P_tau` is evaluated before any deployment attempt or realization. It does not read receipt, installation, activation, policy synchronization or downstream functional behavior.
- Assignment `Z_T) is not receipt, attempt, installation, activation or successful operation.
- Accessibility is not installation; installation is not activation; activation is not successful policy operation.
- A successful package activation does not automatically force `ENABLED` or `admission_behavior` to a B1-compliant value.
- Functional-state transitions must be generated from the declared admission-controller events and service-state inputs, not by a direct `Z_T -> V_cont` shortcut.

This event separation is mandatory. The new synthetic DGP must provide its own explicit event protocol and causal provenance. The accepted theta_A reference exception does not apply to this DGP.

## 6. Proposed functional transition mechanism

The new DGP should specify a state-transition rule of the following form, with all parameters and timing frozen ex ante:

1. The service-enabled state follows its independently specified baseline and external operating process.
2. Before module operation is available, the admission behavior follows a separately specified baseline controller process, which may be compliant or non-compliant in a given interval.
3. The deployment/installation trajectory may lead to a validated active module, but only after the required ordered events and checks.
4. Once active, the module reads the service-enabled state and the frozen admission policy, evaluates eligible requests, and emits admission-control state transitions.
5. The EventHistory records those transitions with module/configuration identity, event time, source event, causal-family label and provenance.
6. The B1 adjudicator independently evaluates the resulting functional state path on the frozen interval grid.

No numeric transition probabilities, latency parameters, installation success rates, policy-error rates, sample sizes, seed counts or scenario truths are set in this document. Those belong in a later ex-ante DGP/protocol specification and cannot be calibrated by looking for a positive VCONT effect.

## 7. Required scenario behavior

The eventual scenario design must preserve the possibility of distinct results:

- **Positive mechanism:** structural accessibility changes; the deployment/installation/activation path succeeds; the admission controller operates correctly; B1 compliance improves.
- **Accessibility without functional realization:** `T_acc` changes, but deployment attempt/receipt/installation/activation does not complete; no automatic B1 improvement.
- **Activation without reliable operation:** the module is active, but configuration, policy synchronization or runtime behavior fails; B1 may remain unchanged or deteriorate.
- **Structural first-stage null:** assignment does not change the derived accessible transformation set.
- **Functional outcome null:** accessibility and perhaps trajectory change, but B1 functional state does not respond.
- **Adverse functional response:** a specified failure mode or incorrect configuration creates a defensible reduction in B1 compliance.
- **Residual/direct-path diagnostic:** assignment or deployment changes service resources, enabled-state policy, request volume, staffing, compute or another material factor outside the declared transformation; the isolated-accessibility bridge must abstain or bound the path.
- **Target-support failure:** one or both potential structural configurations are unsupported for part of the target population.

These are required design families to consider, not a frozen roster or accepted truths.

## 8. Structural predicate remains separate

The previous draft's proposed `P_tau(S,C,L)` remains an ex-ante structural predicate for whether the installation/configuration/activation operation is admissible from the pre-intervention state. The predicate must not incorporate the module's later successful installation or functional behavior.

The dedicated deployment slot is only one candidate condition. The full pre-intervention condition set must be reviewed for:
- target-system/package compatibility;
- package identity and integrity metadata;
- installation authorization;
- availability of the dedicated deployment slot;
- configuration prerequisites that are observable before assignment;
- any required dependency or interface conditions.

The condition dictionary, evidence sources, tri-state semantics and treatment of unknown values remain open. No D2 `c_resource`, `C_dep*`, `A_f_post`, or D2 event field may be silently repurposed as the new slot or predicate input.

## 9. D5.2-S and material-component boundary

The assigned intervention is the reservation/availability of the dedicated deployment slot. Under D5.2-S, all material components of that assignment must be represented in the structural change or explicitly bounded.

The deployment slot must not be a disguised increase in general compute, staffing, budget, authorization, information, demand, service capacity or operational support. If the module's operation requires any such additional resource, it must be:
- part of the declared transformation/structural package with its own semantic justification;
- separately represented and accounted for;
- held invariant across arms; or
- treated as an unresolved residual pathway that blocks isolated-accessibility attribution.

The total ITT effect of the assigned intervention must not be described as a pure mediated effect or a universal effect of abstract `T_acc`.

## 10. Required reviews before implementation

1. **Transformation semantics:** approve the service boundary, admission policy, module function, package/version identity and source/target states.
2. **Outcome independence:** show the service-level contract and B1 compliance rule were defined independently; assess criterion-alignment risk.
3. **Pre-Z structural schema:** freeze `S,C,L), deployment-slot unit, provenance, temporal boundary and unknown-state rules.
4. **Predicate firewall:** verify `P_tau) does not read D2 post-stage fields, receipt/attempt/install/activation, Reach, trajectory, EventHistory outcomes or VCONT.
5. **Material-component audit:** enumerate every resource, permission, dependency and support component required by the deployment-slot intervention.
6. **Event protocol:** define actor, artifact/version, request, receipt, validation, installation, retries, partial failure, rollback, background provision and crossover.
7. **Functional transition specification:** define service-state inputs, admission-controller operation, policy/versioning, event times, failures and alternative causes.
8. **EventHistory / VCONT contract:** bind direct-`Z_T) potential identities and verify the generic B1 adjudicator remains unchanged and treatment-blind.
9. **DGP / protocol review:** define potential-world construction, q_X support, interference unit, scenarios, estimator, operating characteristics, roster, seeds, runtime ceiling and abstention rules ex ante.
10. **Governance authorization:** obtain the separate explicit approval required before implementation that generates DGP data, calibration or scientific execution.

## 11. Current disposition and next operation

| Element | Status |
|---|---|
| User-selected package function | SELECTED DESIGN DIRECTION |
| Exact service/admission-policy semantics | OPEN |
| B1 outcome independence / criterion alignment | OPEN |
| Full `P_tau(S,C,L)) condition set | OPEN |
| Dedicated-slot intervention isolation | OPEN |
| Event protocol and AB-06/07 material inputs | OPEN |
| Functional transition mechanism | CONCEPTUAL DRAFT |
| Direct-`Z_T) EventHistory / evaluator | NOT IMPLEMENTED |
| New DGP / protocol | NOT FROZEN |
| Implementation authorization | NOT GRANTED |
| Scientific execution authorization | NOT GRANTED |

**Next operation:** consolidate the transformation card and B1 functional contract against the actual source-level B1 profile/state/event definitions, then produce a field-level schema proposal for the new pre-Z state and post-accessibility event history. This remains design work only.

## 12. Governance boundary

- This document records the user's selected functional direction and its methodological risks.
- It is a research-branch draft only.
- No main/RMA/Matrix/traceability/STATUS/Decision Record was changed.
- No code, tests, DGP, data, assignments, roster, calibration or scientific execution was created or run.
- Existing theta_A identities and historical records remain immutable.
- C09 remains PASS at its bounded level; C10 remains OPEN.
