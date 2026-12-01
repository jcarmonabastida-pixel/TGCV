# C10-S — Value → V_CONT → B1: construct and causal-attribution traceability audit

**Status:** DESIGN-ONLY TRACEABILITY AUDIT — PRELIMINARY FINDINGS; NOT FROZEN OR ACCEPTED  
**Date:** 2026-12-01  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Canonical main checked:** Governance README/bootstrap; RMA v3.38; STATUS 2026-11-06; Evidence→Claim Matrix v1.47; Value-Link / Outcome Sufficiency Gate v0.1; VSL Synthetic Minimum v0.1; Gate 131.  
**Related branch drafts:** TAU-FOCAL Admission-Management Functional Specification Draft 001; TAU-FOCAL B1 Functional-State and Event Schema Proposal Draft 001; Direct Structural Accessibility G2 Binding & Functional-History Audit 001.  
**Execution:** no code, tests, fixtures, DGP, data, assignments, calibration, CI/workflows or scientific execution. No main/governance write.

## 1. Purpose

Resolve a necessary conceptual question before implementation:

> What exactly does the C10-S outcome V_CONT operationalize as Value, how does B1 measure it, and what causal claim could a direct structural accessibility intervention support?

The scientific target is causal attribution to a defined Value dimension, operationalized by V_CONT in this experiment. B1 is the measurement/adjudication rule used to derive V_CONT from functional history. The experiment must not drift into a claim merely that an admission-management module behaves consistently with an enabled/disabled state.

This audit distinguishes three levels:

1. **Value (construct):** the downstream evaluative construct in TGCV.
2. **V_CONT (experiment-specific operationalization):** the selected Value dimension/outcome used in this C10-S design.
3. **B1 (measurement rule):** the interval-level predicate and temporal aggregation used to measure V_CONT.

The levels are related but are not interchangeable.

## 2. Canonical Value architecture recovered from main

RMA v3.38 retains the downstream chain:

`ΔT_acc → ΔReach → ΔTrajectory → Outcome → Value`.

The Value-Link / Outcome Sufficiency Gate v0.1 defines the layers separately:

- `Outcome = O(Trajectory, S, C, external conditions)`;
- `Value = V(Outcome, objectives, preferences, constraints, evaluation context)`.

It explicitly states that Value is a further evaluative mapping, not an intrinsic property of accessibility or trajectory. A changed accessible transformation may yield no outcome change; an outcome may be negative, neutral or positive in value; and the same outcome may receive different value assessments under different objectives/preferences.

Consequently, a C10-S causal result must not silently equate an upstream intervention effect, a functional-state change, an outcome change and Value.

## 3. Historical VSL work: important but not interchangeable with V_CONT

The canonical `TGCV_VSL_SYNTHETIC_MIN_v0.1_SPECIFICATION.md` defines a separate, artificial VSL for a prior synthetic demonstrator:

- its artificial objective equates synthetic Value with downstream operational performance;
- `O = performance_final`;
- `V^*(S)=O(S)), hence `ΔV^*=ΔO`;
- it is explicitly synthetic/domain-bounded and does not establish a universal TGCV definition of Value or real-world Value.

Its frozen outcome addendum defines `O(q,r)=q+0.5r` and keeps the outcome path independent of accessibility. Its circularity review authorizes the specification freeze, not general Value validity.

**Finding:** this VSL is evidence that TGCV has previously operationalized a bounded synthetic Value mapping, but it is not the V_CONT/B1 operationalization. It cannot be cited as the missing construct-validity argument for V_CONT, and V_CONT cannot be substituted into that VSL without an explicit new mapping/version decision.

## 4. What is currently established for V_CONT and B1

Gate 131 records the following historical decisions/contracts:

- DEC-C10-099 selected V_CONT as the single provisional minimum dimension for B.
- DEC-C10-100 defines `V_cont_truth=(1/K)Σ_k A_B1(i,k)` over equal-duration intervals, with UNKNOWN producing bounds.
- DEC-C10-101 starts the post-Z observation window at `t0`, including provision/installation.
- DEC-C10-102 requires strict continuity within each interval; a confirmed failure affects that interval.
- Gate 128 accepted `VCONT-B1-MIN` as a bounded ordinal rule.
- The B1 source schema defines the functional state fields and a compliance predicate comparing `admission_behavior` with the independently maintained `enabled` state.

This establishes a selected operational outcome and a measurement/aggregation contract at the stated bounded level. Gate 131 also records that S3's measurement model, error, lag, coverage and missingness are not identified/validated; point identification under imperfect S3 is not established.

The branch B1 schema audit further finds that B1 compliance is narrower than the PROFILE declarative-validity rule. It is an interval-level functional consistency predicate, not a broad service-quality score.

## 5. Critical gap: the Value-to-V_CONT mapping is not yet demonstrated by the sources reviewed

The recovered canonical Value architecture requires an explicit evaluation criterion between outcome and Value. The recovered V_CONT contract defines a temporal functional-continuity score from B1, but the reviewed main-branch sources do not yet establish, at sufficient detail:

1. which named dimension of TGCV Value V_CONT is intended to operationalize;
2. why sustained consistency between service-enabled state and admission behavior is a valued outcome, rather than only a functional property or intermediate outcome;
3. what objectives, preferences, constraints and evaluation context give that property Value significance;
4. whether the selected dimension is intrinsic/constitutive of Value, an enabling condition for other valued outcomes, or a proxy for a downstream outcome;
5. what important Value dimensions V_CONT omits;
6. what independent evidence or argument supports the construct-to-operationalization mapping.

This is a **traceability gap**, not proof that the mapping is invalid. The relevant DEC-C10-099…102 and Gate 128 source records were referenced by Gate 131 but were not independently located at their expected main paths in this retrieval. Their canonical locations and complete text must be recovered before declaring the audit exhaustive.

Do not fill this gap by asserting that B1 itself proves Value, or by redefining Value to mean B1 compliance after seeing the chosen module.

## 6. Consequence for the TAU-FOCAL module design

The user-selected `PKG-FOCAL-v1` is a service admission-management module. Its function is to coordinate admission decisions with an independently maintained service-enabled state.

The existing B1 predicate directly evaluates that coordination. Therefore, a positive B1 result is criterion-aligned with the module's functional contract. This is not automatically circular—the functional contract and B1 can be independently specified—but it creates a serious risk of measuring successful implementation of the module's own declared rule rather than a broader Value consequence.

Required interpretation boundary:

- B1 may remain the measurement rule for V_CONT if the construct mapping is independently justified.
- A positive B1/V_CONT effect would establish a change in the specified continuity dimension under the experiment's operationalization.
- It would not, without the mapping argument, establish broader service quality, demand satisfaction, user welfare, productivity, economic value or total TGCV Value.
- The module must never directly write the B1-compliant state merely because treatment/accessibility/install/activation occurred.
- B1 adjudication must remain separate from the event mechanism; failures and adverse/null paths must remain possible.
- If the Value mapping cannot be justified for this module/domain, redesign the mechanism or outcome before implementation rather than force a positive B1 result.

## 7. Causal estimand and attribution boundary

The intended causal question is not simply whether installing a module improves B1. It is whether a structural intervention that changes conditions from which accessibility is independently derived causes a change in the V_CONT dimension of Value.

A candidate total-effect estimand, once the structural intervention and target population are specified, is:

`θ_T^{V_CONT}=E_{q_X}[V_CONT^{do(I_T=1)}-V_CONT^{do(I_T=0)}]`.

Here `I_T` denotes the assigned structural intervention version, not a direct assignment of an accessibility label. The current G2 audit blocks treating the focal atom's 0/1 accessibility state as the intervention itself: accessibility must be reconstructed from an ex-ante `U_τ/P_τ(S,C,L)` specification.

For attribution specifically to accessibility, the design must additionally establish:

1. the intervention changes the pre-specified upstream structural condition(s);
2. the same outcome-blind `P_τ` independently derives `T_acc(0)` and `T_acc(1)`;
3. the accessibility first stage is demonstrated without defining it from installation success, Reach, trajectory or V_CONT;
4. Reach and trajectory are reconstructed as temporally downstream objects;
5. the V_CONT/B1 outcome is derived from functional history independently of treatment labels and mechanism diagnostics;
6. paired potential histories share the declared baseline, exogenous service process and common-R structure;
7. all material intervention components outside accessibility are held invariant, separately represented, bounded or explicitly treated as residual pathways;
8. support, interference, missingness, observation and evaluator/Analyzer information firewalls are adequate;
9. any direct paths from the intervention to V_CONT that bypass the claimed accessibility→Reach→Trajectory route are audited.

If the intervention changes permissions, staffing, compute, service capacity, policy quality or other resources alongside accessibility, the identified contrast is the effect of that intervention package. It is not automatically a pure effect of abstract `ΔT_acc` or a mediation effect. Reach/trajectory diagnostics alone do not identify a mediated effect.

## 8. Required outcome interpretation

The final report must separate these possible dispositions:

- **Bounded Value-dimension attribution supported:** the specified structural intervention changes independently reconstructed accessibility and produces an identified effect on the justified V_CONT dimension, with alternative paths sufficiently controlled for the stated attribution.
- **Effect observed, attribution limited / not identified:** V_CONT changes, but structural first stage, measurement, support, direct-path exclusion or alternative explanations are insufficient to attribute the change to accessibility.
- **No effect / hypothesis not supported under tested conditions:** the design identifies the relevant contrast and the V_CONT effect is null or adverse within the declared precision and scope.
- **Measurement/construct mapping inadequate:** V_CONT can be computed but its relationship to the intended Value dimension is not justified; no Value attribution is reported.

A synthetic positive is evidence only within the frozen synthetic DGP, intervention, measurement and Value mapping. It does not close C10 generally or establish real-world empirical causality.

## 9. Minimum work required before implementation

1. Recover the exact canonical source and complete text for DEC-C10-099…102, Gate 128 and any contract defining the intended V_CONT/Value dimension.
2. Trace the V_CONT dimension to the Value construct in TGCV's formal/value-methodology sources; identify the explicit objective/evaluation criterion and the scope/omissions.
3. Decide whether V_CONT is a constitutive Value dimension, an enabling condition, or a proxy/indicator of a downstream valued outcome. Do not blur these roles.
4. Review whether the TAU-FOCAL admission-management mechanism can validly instantiate that dimension without criterion circularity or tautological outcome construction.
5. If the mapping is defensible, amend the design documents with an explicit Value→V_CONT→B1 chain and bounded claim wording. If not, stop and redesign the Value operationalization/mechanism.
6. Only after conceptual acceptance, complete the direct structural `U_τ/P_τ`, intervention and causal-identification design reviews. This audit does not authorize implementation or execution.

## 10. Governance and authorization boundary

This document is a research-branch design audit draft. It does not supersede or modify the frozen VSL Synthetic Minimum, Gate 131, DEC-C10 decisions, B1 source contract, RMA, Evidence→Claim Matrix, traceability, STATUS, TGCV Core or `main`.

No code, tests, DGP, data, assignments, calibration, sample-size decisions, CI/workflow dispatch or scientific execution is authorized or performed.

`scientific_execution=false`  
`DGP_generation_authorized=false`  
`calibration_authorized=false`  
`workflow_dispatch_authorized=false`  
`main_write_authorized=false`  
`claim_promotion_authorized=false`

**Disposition:** `PRELIMINARY_TRACEABILITY_GAP_IDENTIFIED / VALUE_TO_V_CONT_MAPPING_REQUIRES_CANONICAL_SOURCE_RECOVERY / NO_IMPLEMENTATION`.
