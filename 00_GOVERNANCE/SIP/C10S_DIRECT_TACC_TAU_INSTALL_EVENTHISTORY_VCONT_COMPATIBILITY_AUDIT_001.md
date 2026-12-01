# C10-S — Direct T_acc: EventHistory / B1 VCONT Dependency Compatibility Audit 001

**Status:** READ-ONLY FIELD-LEVEL AUDIT — GENERIC B1 ADJUDICATION REUSABLE; DIRECT-Z_T CAUSAL HISTORY GENERATOR NOT IMPLEMENTED  
**Date:** 2026-12-01  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Reviewed source:** `c10s_synthetic_components.py`, `c10s_functional_history.py`, `c10s_world_pipeline.py` on `research/c10-s-accessibility-value-prototype`  
**Scientific status:** C09 PASS (bounded empirical causal support); C10 `Delta T_acc -> Delta V` OPEN  
**Execution:** no code changes, tests, DGP generation, calibration, assignments or scientific execution performed.

## 1. Audit question

Which existing EventHistory and B1 VCONT components can be reused for a direct `Z_T` contrast, without importing D2-Z or `g_A` as the treatment or assuming that a change in Reach/trajectory automatically changes VCONT?

**Disposition:** the generic EventHistory representation, generic EventHistory materializer and B1 interval adjudicator are reusable. The current D2-`Z` and theta_A-`g_A` truth evaluators and the current functional-history rule generator are not direct-`Z_T` evaluators. A new causal functional-history generator/adapter and a new `Z_T`-keyed truth evaluator/orchestrator are required.

## 2. B1 outcome is narrower than general Value

The existing B1 functional state is:

- `enabled: bool`;
- `admission_behavior: ADMIT | NO_ADMISSION`;
- `profile` plus configuration identity/version.

The B1 compliance predicate is:

`compliant = (admission_behavior == (ADMIT if enabled else NO_ADMISSION))`.

The interval adjudicator evaluates this compliance over a frozen, equally spaced Decimal time grid. The B1 scalar is the proportion of intervals adjudicated compliant:

`V_cont = mean(interval_compliance)`.

The interval evaluator is generic and reads the ordered functional state path. It does not read T_acc, Reach, trajectory, D2 or g_A itself. Therefore a new experiment must supply the functional state path through an explicit causal mechanism. A change in accessibility or Reach alone does not mechanically alter VCONT.

This outcome is B1 scalar VCONT only. It is not general TGCV Value or `V_H`.

## 3. Generic EventHistory surfaces that are reusable

### 3.1 Functional state and transitions

`FunctionalState` and `FunctionalTransition` provide a typed state path with exact Decimal event times, causal-family labels and provenance references.

`EventHistory` provides:
- world/DGP/run/unit/potential identity;
- support window and exact event-time coordinates;
- initial functional state;
- ordered transitions;
- an independent Generator-side transition-ID manifest;
- explicit scope, generation and representation completeness;
- PROFILE identity/version consistency.

The validation contract rejects duplicate IDs, out-of-order transitions, transitions outside the support, missing causal provenance, neutral transitions and incomplete histories.

### 3.2 Generic materializer

`EventHistoryGenerationSpec` and `generate_event_history` are generic over one explicitly supplied potential history. They do not infer functional changes from D2 accessibility, process events or S3. They can materialize a direct-`Z_T` potential history once a new DGP has supplied the full state path and causal provenance.

Reuse is conditional on a new potential identity scheme covering every target history × `Z_T` arm × common-randomness identity, with separate immutable identities for each potential history.

### 3.3 Generic B1 adjudication

`IntervalGrid` and `adjudicate_intervals` can be reused without changing their B1 scoring semantics, provided the new histories preserve the same support/grid contract and accepted B1 rules version.

This is a scorer reuse result, not evidence that the new treatment causes the required functional state changes.

## 4. Existing causal-history generators/evaluators are treatment-axis specific

### 4.1 Functional-history rule generator

`FunctionalHistoryRule` currently admits D2-stage, g_A vector, g_M factor and trajectory-triggered rules. Trajectory rules explicitly declare a D2 or g_A trajectory axis. The current rule generator does not define a direct `Z_T` source or a direct-`Z_T` trajectory axis.

It must not be extended by treating `Z_T` as D2-Z or a g_A coordinate. A new direct-`Z_T` rule contract is required, or the new DGP must materialize explicit EventHistoryGenerationSpecs in a separately audited generator.

### 4.2 D2 VCONT evaluator

`evaluate_d2_vcont_potential_truth` requires exactly one EventHistory per unit × D2-Z potential, validates those identities against the D2 world and reports a finite-population ITT over D2-Z. It is not a direct-`Z_T` evaluator.

### 4.3 theta_A VCONT evaluator

`compute_theta_a_vcont_truth_from_event_histories` requires EventHistory coverage over q_X × joint-policy-vector × common-r support and computes the evaluator-only theta_A contrast. It is not a direct-`Z_T` evaluator.

### 4.4 Full pipeline

`materialize_c10s_complete_world_from_dgp` composes the existing D2 and direct-g_A paths. It does not expose a direct-`Z_T` intervention axis. Reusing it unchanged would preserve the wrong treatment identities and outcome-history routing.

## 5. Required direct-Z_T functional causal contract

Before implementation, the new DGP must define the following causal sequence independently of the B1 scorer:

1. `Z_T` changes the pre-attempt dedicated deployment-slot condition.
2. The ex-ante predicate derives `P_tau(S,C,L)) and `T_acc) without reading downstream installation or functional states.
3. Reach and the trajectory generator derive the potential route/trajectory under each `Z_T` configuration using common exogenous randomness.
4. A separately specified functional mechanism maps only declared downstream realization/trajectory events and other allowed pre-specified causes into `ENABLED` and/or `admission_behavior` transitions.
5. The EventHistory generator materializes the complete functional path for each potential arm.
6. The unchanged B1 adjudicator computes `V_cont(z)` from those paths.
7. A new evaluator binds exact same-history potential pairs and computes the q_X-weighted contrast.

The functional mechanism must not set B1 states merely because `Z_T=1`, because `P_tau=1`, or because the package is structurally accessible. Such a shortcut would create a direct assignment-to-outcome path and would not demonstrate the proposed accessibility → trajectory → VCONT chain.

## 6. Minimum fields and invariants for the new EventHistory contract

Each potential history should bind:
- new world/DGP/roster identity and baseline history reference;
- `Z_T` assignment and intervention version;
- dedicated-slot condition and its provenance;
- `P_tau) rule identity/version and derived `T_acc) signature;
- Reach object identity and result;
- trajectory object identity and result;
- common-randomness regime identity/fingerprint;
- functional-mechanism identity/version;
- B1 profile identity/version;
- exact grid/support and adjudication-rules version;
- ordered transition manifest, causal-family labels and provenance.

The treatment-axis field must be explicit in the potential ID and object keys. A D2-Z potential, g_A vector potential and direct-`Z_T` potential must never share an identity merely because each uses a binary label.

## 7. Scientific identification boundary

The primary contrast may be defined as:

`theta_T(q_X) = E_qX[V_cont^{Z_T=1}(h,R_common) - V_cont^{Z_T=0}(h,R_common)]`.

This is a total effect of the assigned structural intervention under the new synthetic DGP. The proposed Reach/trajectory chain is a mechanism architecture, not a mediation decomposition. If the functional mechanism also includes an independent direct path from `Z_T` or the slot to ENABLED/admission, the experiment must record that path and cannot attribute the full contrast solely to the accessibility/trajectory chain.

A null VCONT contrast is compatible with a structural accessibility first stage and a trajectory effect if the B1 functional outcome does not respond. That result must be allowed by the scenario design rather than prevented by construction.

## 8. Compatibility disposition

| Surface | Disposition |
|---|---|
| `FunctionalState`, `FunctionalTransition`, `EventHistory` schema | REUSABLE WITH NEW POTENTIAL IDENTITIES |
| `EventHistoryGenerationSpec` / `generate_event_history` | REUSABLE AS GENERIC MATERIALIZER |
| `IntervalGrid` / `adjudicate_intervals` | REUSABLE WITHOUT SEMANTIC CHANGE |
| `FunctionalHistoryRule` current D2/g_A/G_M/trajectory axes | NOT A DIRECT-Z_T GENERATOR |
| `evaluate_d2_vcont_potential_truth` | NOT REUSABLE AS Z_T ESTIMATOR |
| `compute_theta_a_vcont_truth_from_event_histories` | NOT REUSABLE AS Z_T ESTIMATOR |
| Existing full D2/g_A orchestrator | NOT A DROP-IN |
| New functional causal mechanism | OPEN / MUST BE SPECIFIED EX ANTE |
| New Z_T paired-potential evaluator and bridge | NOT IMPLEMENTED |

## 9. Next design decision required

The next scientific design task is to define what functional capability the installed package provides and why its successful downstream realization should alter B1 `ENABLED`/admission compliance over time.

This is not yet defined by choosing “software package installation” as the transformation alone. The package's functional purpose, target service, admissible execution event, trajectory-to-functional-state rule, timing and alternative causes must be explicit and independently testable. If no defensible mapping to the existing B1 functional outcome exists, retain VCONT only as an outcome-incompatible measure and choose a different already-governed outcome contract through a separate design review; do not force a VCONT effect into the DGP.

No sample size, scenario truth, parameter, roster, seed, threshold or runtime budget is set in this audit.

## 10. Governance boundary

- Research-branch design/audit record only.
- No main/RMA/Matrix/traceability/STATUS/Decision Record modification.
- No code, tests, DGP, data, assignments, calibration or scientific execution.
- Existing theta_A frozen identities and records remain immutable.
- C10 remains OPEN; no claim is promoted.
