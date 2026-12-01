# C10-S — Direct Z_T Assignment, Estimator and Measurement Contract (Draft 001)

**Status:** DESIGN CONTRACT — CAUSAL IDENTIFICATION ROUTE PROPOSED / NOT FROZEN / NOT APPROVED FOR IMPLEMENTATION OR EXECUTION  
**Date:** 2026-12-01  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Basis:** adopted D5.2-S; DEC-C10-095…103; Gate 128, Gate 131 and Gate 154; direct-Z_T assignment/potential-outcome contract; consolidated TAU-FOCAL transformation card; canonical F/P_tau source-mapping audit.  
**Scientific status:** C09 bounded empirical causal support; C10 `ΔT_acc → ΔV` OPEN.  
**Authorization:** design only. No DGP generation, calibration, assignments, roster, code, tests, workflow dispatch or scientific execution.

## 1. Purpose

Specify the design-based causal identification contract for the new direct structural accessibility intervention. The primary objective is to estimate whether the assigned structural permission that changes the independently derived accessibility of `TAU-FOCAL` causes a change in the accepted bounded Value dimension operationalized by `V_CONT`.

The primary route follows D5.2-S: the randomized intervention itself implements the structural accessibility change. The primary estimand is the total effect of that assigned structural intervention. A separate mediation estimator is not required for this total effect. Reach/trajectory are mechanism diagnostics; a mediated-pathway claim is outside this contract.

## 2. Target population and randomization unit

### 2.1 Recommended unit: isolated synthetic service instance

For the primary causal design, define one assignment unit as one synthetic service instance with:
- its own fixed target/deployment boundary;
- its own pre-existing, non-rival deployment opportunity and fixed window;
- identical pre-existing deployment agent/toolchain, resource limits and authorization scope;
- an independently generated service-enabled/request process;
- no shared deployment queue, slot, operator allocation or capacity with another randomized unit.

This isolates the intervention and makes the service instance the randomization unit. The entitlement token does not create or reserve additional physical capacity; it only makes the unit's own pre-existing opportunity claimable by the focal package.

If the final implementation uses a shared slot, queue, operator or resource pool, this unit definition is invalid. The randomization unit must then be the entire shared-resource cluster, or a separately specified interference design must be adopted. Do not retain individual randomization under hidden shared capacity.

### 2.2 Eligibility and target support

Before assignment, freeze the finite target set `X={i=1,…,N}` and the target weights. Preserve the DEC-C10-095 per-B1/UE baseline objective stipulation at t−1 as a separate reserved construct-truth record, with its observable evidence generated separately under DEC-C10-097/098. It is not a P_tau input, treatment, assignment covariate, causal eligibility criterion or post-treatment adjustment variable. DEC-C10-096's Need validation census is not automatically the causal target population. The exact mapping from Need_preZ to the Value-relevance interpretation of V_CONT remains a blocking construct gate; do not filter, weight or condition the primary estimator by Need in this draft.


- `q_i ≥ 0`;
- `Σ_i q_i = 1`;
- `q_X` is versioned and content-hashed;
- every unit with `q_i>0` must support both intervention versions under the declared structural/functional contract, unless it is explicitly assigned to a separate support-failure scenario.

The primary positive-support population requires K1–K6 of `P_tau` to be established TRUE before assignment. K7 is the only assigned condition. Unsupported/UNKNOWN cases remain explicit and are not silently excluded after observing outcomes.

No numerical population size, sample size, number of assignment replicates or stopping rule is frozen here.

## 3. Random assignment

### 3.1 Primary assignment mechanism

Recommended primary design: independent Bernoulli assignment at the isolated service-instance level with:

`P(Z_T,i=1 | H_i)=p_i=0.5`

for every eligible unit with positive target mass.

The 1/2 allocation:
- gives equal assignment probability and straightforward positivity;
- avoids treatment allocation depending on outcomes or post-treatment variables;
- is efficient under symmetric binary treatment costs/variance assumptions;
- preserves a simple Horvitz–Thompson estimator.

If pre-treatment stratification is later shown necessary, freeze strata and probabilities before assignment and derive the estimator/variance from that exact design. Do not select strata after examining outcomes.

### 3.2 Separate random streams

Maintain distinct, versioned namespaces:
- `R_assign`: randomization draws for Z_T;
- `R_common`: paired exogenous service/request/deployment-attempt/controller disturbance streams shared exactly across the two potential worlds for each unit;
- `R_downstream`: any additional post-accessibility stochastic mechanisms, paired under an explicit common-randomness rule where appropriate.

`R_assign` must be independent of potential outcomes and `R_common`. Never derive treatment assignment from the DGP response streams. The exact stream identities, salts, seed commitment and hash contracts must be new for this direct-Z_T experiment and must not reuse the historical theta_A bank.

## 4. Potential outcomes and first stage

For each unit (i), define both potential intervention states using the same baseline history and `R_common`. The deployment-request/attempt schedule is generated independently of Z_T and is identical across the paired potential worlds; the same request may be issued in both arms, but claimability differs through K7 entitlement:

- `I_T(0)`: no entitlement token; `C_deploy_slot(0)=FALSE`;
- `I_T(1)`: entitlement token issued; `C_deploy_slot(1)=TRUE`.

Freeze all non-treatment baseline fields before assignment. Apply the assigned entitlement, then evaluate `P_tau(S_0,C_0(z),L)) after assignment and strictly before any deployment attempt.

The primary positive-support first stage must satisfy:
- `P_tau,i(0)=FALSE`;
- `P_tau,i(1)=TRUE`;
- `TAU-FOCAL∉T_acc,i(0)`;
- `TAU-FOCAL∈T_acc,i(1)`.

These are derived predicate results, not direct writes from Z_T. Any failure to produce the first stage blocks an accessibility causal claim for that unit/scenario.

Do not condition the primary outcome estimator on successful attempt, installation, activation, controller operation, Reach or trajectory. Those are downstream consequences. Z_T must not directly trigger an attempt or change attempt propensity; the common exogenous attempt schedule and subsequent failure/success mechanisms determine realization.

## 5. Primary estimand and estimator

### 5.1 Finite-population truth

The primary estimand is the q_X-standardized total effect of the assigned structural accessibility intervention:

`theta_T(q_X)=Σ_i q_i [V_CONT,i(1)-V_CONT,i(0)]`.

The evaluator computes the exact finite-population truth from both potential outcomes and retains it in an evaluator-only truth bundle:
- `theta_T_truth`;
- exact `q_X) and support digest;
- both potential outcome references;
- `R_common` identity;
- intervention/DGP/world identity.

This truth must not be accessible to assignment or analysis code.

### 5.2 Assignment-based point estimator

For one realized Bernoulli assignment replicate, observe only the outcome under the assigned arm:
`Y_i=V_CONT,i(Z_T,i)`.

Use the q_X-weighted Horvitz–Thompson estimator:

`theta_T_hat = Σ_i q_i [ Z_T,i Y_i / p_i - (1-Z_T,i) Y_i / (1-p_i) ]`.

With `p_i=0.5), this remains design-unbiased for the finite-population target under the independent assignment design. The estimator must not condition on post-treatment variables.

### 5.3 Uncertainty and operating characteristics

Before calibration, freeze an uncertainty procedure compatible with the exact assignment design. The synthetic benchmark should evaluate repeated-assignment operating characteristics against evaluator truth, including:
- bias;
- RMSE;
- interval coverage;
- false-positive behaviour in exact-null scenarios;
- sign recovery in positive and negative scenarios;
- correct abstention under no-first-stage, co-intervention and support-failure scenarios.

For independent Bernoulli assignment, an appropriate conservative design-based variance/interval procedure must be specified and validated. The exact finite-population oracle variance may be reported by the evaluator as a benchmark diagnostic, but it must not be passed to the Analyzer. No uncertainty threshold, sample size or replicate count is selected in this draft.

## 6. Measurement and observation regime

### 6.1 Primary design choice

Use `IDEAL_PERFECT_COMPLETE` as the primary synthetic observation regime, because Gate 131 has not identified/validated an S3 signal-to-truth model under error, lag, coverage or missingness.

This is an explicit ideal measurement assumption for a bounded synthetic causal benchmark, not an empirical claim that S3 or real-world telemetry is perfect.

Under this regime:
- the Analyzer receives complete, error-free passive observations sufficient to reconstruct the B1 interval state;
- the Analyzer does not receive Generator truth, paired potential outcomes, seeds, response functions or `theta_T_truth`;
- the Evaluator retains `A_B1(i,k)` and `V_CONT_truth` separately and compares them with sealed Analyzer outputs only after analysis is complete;
- B1 rules, interval grid, t0 and horizon are identical across arms and frozen before assignment.

### 6.2 Imperfect S3 is a separate question

No error rates, lag distributions, missingness mechanisms or calibration parameters are invented here. A later imperfect-S3 study would require an explicit measurement model, calibration evidence and its own authorization. If imperfect S3 is required for the primary scientific claim, this design must remain blocked until Gate 131's measurement limitation is resolved.

## 7. Value outcome and functional independence

Preserve the accepted bounded chain:
- Value: TGCV evaluative construct;
- V_CONT: selected single synthetic Value dimension — continuity of the service's effective admission capability;
- VCONT-B1-MIN: accepted ex-ante ordinal rule for this dimension;
- B1/A_B1: under Gate 154, temporal adjudication covers admission/non-admission behaviour required by ENABLED only. PROFILE remains a declared contractual field; PROFILE exposure is outside the current V_CONT temporal score because no independent truth trajectory exists.

The admission-management module's functional contract must be specified independently of B1 scoring. The B1 evaluator must not read `Z_T`, package identity, P_tau, Reach or trajectory. FunctionalState transitions must arise from actual controller decisions and independent service/request inputs. No direct assignment/install/activation-to-compliance mapping is permitted.

The outcome remains bounded to admission-behaviour continuity. It does not represent complete B1 contractual compliance (including PROFILE exposure), total/contextual Value, net benefit, business success, demand satisfaction, user welfare or productivity. DEC-C10-095 Need_preZ truth must be preserved per B1/UE, but Gate 128 did not settle its per-unit value role. Until the separate Need_preZ/Gate154 reconciliation is accepted, the primary causal result may be reported as an effect on V_CONT; Value attribution remains conditional.

## 8. Identification assumptions and fail-closed gates

The primary `theta_T` causal-effect interpretation requires:

1. **Randomization:** assignment probabilities are known, positive and independent of potential outcomes.
2. **Consistency:** each arm is one well-defined, versioned intervention; no hidden treatment versions.
3. **First stage:** P_tau independently yields the intended accessibility contrast.
4. **Structural isolation:** only the entitlement condition differs before deployment; all other material components are invariant or explicitly accounted for under D5.2-S.
5. **No interference:** isolated service units have no shared/mutable opportunity ID, slot, queue, operator allocation, dependency, agent, channel, resource or state; no cross-unit side effects or carryover are present; otherwise cluster assignment or a separately specified exposure-map design is required.
6. **Attempt-process invariance:** the same deployment request/attempt schedule is used under both potential arms for each unit; entitlement changes claimability, not whether an attempt is generated.
7. **Positivity/support:** both intervention versions are defined for all target mass used in the estimand.
8. **Common-R pairing:** paired potential worlds share the exact exogenous service/request regime; assignment stream is separate.
9. **Outcome integrity:** B1/V_CONT is derived from actual event histories and remains blind to treatment identity.
10. **Measurement:** primary ideal-complete observation assumption is explicit and implemented without leaking truth.
11. **Truth firewall:** potential truth and evaluator-only quantities never enter assignment or Analyzer.
12. **Estimator:** point estimator and uncertainty procedure match the exact assignment design and are frozen before calibration.
13. **Value-relevance gate:** Need_preZ baseline-purpose semantics and Gate 154's narrowed A_B1/V_CONT scope are reconciled without using Need to filter/condition the primary causal population or estimator. Until this passes, do not call the effect a demonstrated causal contribution to Value; report the V_CONT effect only.

If any gate fails, classify the result as NOT IDENTIFIED, CONDITIONAL/PACKAGE EFFECT, or MEASUREMENT-INDETERMINATE as appropriate. Do not repair a failed design by post-treatment adjustment or relabelling.

## 9. Interpretation matrix

| Result | Permitted conclusion |
|---|---|
| First stage and structural/measurement gates pass; `theta_T>0` under pre-specified inferential criterion | Bounded causal effect of the specified structural accessibility intervention on V_CONT; interpret as Value attribution only if the separate Need_preZ/Gate 154 value-relevance gate is also accepted |
| First stage and gates pass; precise `theta_T≈0` | No detectable contribution to this Value dimension under the tested synthetic conditions |
| First stage and gates pass; `theta_T<0` | Bounded adverse causal contribution under the tested conditions |
| No first stage | No accessibility-effect conclusion |
| Material non-accessibility component changes | Package effect only or redesign; isolated attribution blocked |
| Shared-resource interference or positivity failure | Not identified under the individual-unit design |
| Measurement assumption fails | Measurement-indeterminate; no point causal attribution |
| Positive outcome with truth/assignment leakage | Invalid experiment; no causal claim |

Do not label `theta_T as legacy `theta_A`. Do not claim a Reach/trajectory mediation effect from this total-effect estimator. Do not claim general TGCV Value or C10 closure.

## 10. Items intentionally left open

- exact target population size and q_X weights;
- sample size and number of independent assignment replicates;
- assignment seed commitment and stream derivation;
- final variance/interval procedure and pre-specified inferential threshold;
- exact controller fault probabilities and functional transition parameters;
- precise time grid/horizon inherited from the applicable accepted temporal contracts;
- full source-field coverage and canonical P_tau adapter;
- final resource-equivalence evidence and confirmation of non-rival slot ownership.

These require source reconciliation and/or authorized calibration. They must not be chosen to manufacture a positive effect.

## 11. Next operation

Reconcile this contract against the direct-Z_T field dictionary and source coverage report. Then produce a complete schema-only paired-potential specification and a gate checklist. No code or executable validator should be implemented until the user separately authorizes that implementation step; no DGP data, calibration, assignments, roster or scientific execution is authorized here.

## 12. Governance boundary

Research-branch design only. This contract does not modify D2, `g_A`, B1, the integrated benchmark, the historical `theta_A) bank, main, RMA, Matrix, traceability, STATUS, DEC-C10 records or TGCV Core.

`scientific_execution=false`  
`DGP_generation_authorized=false`  
`calibration_authorized=false`  
`workflow_dispatch_authorized=false`  
`main_write_authorized=false`  
`claim_promotion_authorized=false`

**Disposition:** `DIRECT_ZT_CAUSAL_ASSIGNMENT_CONTRACT_PROPOSED / THETA_T_PRIMARY / IDEAL_COMPLETE_OBSERVATION_ASSUMPTION / NO_IMPLEMENTATION_OR_EXECUTION`.
