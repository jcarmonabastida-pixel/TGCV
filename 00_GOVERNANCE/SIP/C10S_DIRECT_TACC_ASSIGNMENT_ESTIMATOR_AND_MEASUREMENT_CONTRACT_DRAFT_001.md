# C10-S — Direct Z_T Assignment, Estimator and Measurement Contract (Accepted Research-Branch Design)

**Status:** ACCEPTED DIRECT-Z_T RESEARCH-BRANCH DESIGN — PROTOCOL FROZEN / SCIENTIFIC PARAMETERIZATION AND CALIBRATION OPEN  
**Date:** 2026-12-01  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Basis:** adopted D5.2-S; DEC-C10-095…103; Gate 128, Gate 131 and Gate 154; direct-Z_T assignment/potential-outcome contract; consolidated TAU-FOCAL transformation card; canonical F/P_tau source-mapping audit.  
**Scientific status:** C09 bounded empirical causal support; C10 `ΔT_acc → ΔV` OPEN.  
**Authorization:** bounded research-branch technical implementation and contract testing authorized by the user's 2026-12-01 instruction. Scientific DGP generation, calibration, scientific assignment bank, roster materialization, confirmatory dispatch, main writes and claim promotion remain unauthorized.

## 1. Purpose

Specify the design-based causal identification contract for the new direct structural accessibility intervention. The primary objective is to estimate whether the assigned structural permission that changes the independently derived accessibility of `TAU-FOCAL` causes a change in the accepted bounded Value dimension operationalized by `V_CONT`.

The primary route follows D5.2-S: the randomized intervention itself implements the structural accessibility change. The primary estimand is the total effect of that assigned structural intervention. A separate mediation estimator is not required for this total effect. Reach/trajectory are mechanism diagnostics; a mediated-pathway claim is outside this contract.

## 2. Target population and randomization unit

### 2.1 Accepted unit: deployment-opportunity interference cluster

The direct-Z_T randomization unit is the **deployment-opportunity interference cluster**. All service units sharing a mutable or rival deployment opportunity/slot, queue, operator allocation, capacity or relevant transmission path receive one common cluster assignment. Arbitrary interference is permitted within a cluster; no interference between clusters is an evidence-backed pre-assignment U_G/resource/transmission/route gate.

The cluster is the assignment and inferential unit. The target and estimand remain the q_X-weighted service-unit population; the analysis is not converted into an unweighted cluster average. Cluster membership and q_X cluster masses must be fixed before assignment. If the isolation audit cannot establish cross-cluster separation, merge the affected clusters or abstain; cluster-robust standard errors do not repair assignment interference.

The entitlement token does not create or reserve additional physical capacity. It only changes claimability of the same pre-existing deployment opportunity. The same opportunity cannot be assigned independently to multiple service units that share it.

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

Accepted primary assignment: independent Bernoulli(0.5) at deployment-opportunity cluster level, unstratified. Every positive-mass cluster has `p_c=0.5`; the stratum label is `UNSTRATIFIED`. Assignment is independently domain-separated from `R_common` and all DGP response streams. The exact random seed/commitment and assignment realization identities remain open until separately authorized scientific execution. No alternative probabilities or post-hoc strata are permitted within this frozen protocol.

### 3.2 Separate random streams

Maintain distinct, versioned namespaces:
- `R_assign`: randomization draws for Z_T;
- `R_common`: paired exogenous service/request/deployment-attempt/controller disturbance streams shared exactly across the two potential worlds for each unit;
- `R_downstream`: any additional post-accessibility stochastic mechanisms, paired under an explicit common-randomness rule where appropriate.

`R_assign` must be independent of potential outcomes and `R_common`. Never derive treatment assignment from the DGP response streams. The exact stream identities, salts, seed commitment and hash contracts must be new for this direct-Z_T experiment and must not reuse the historical theta_A bank.

## 4. Potential outcomes and first stage

For each unit (i), define both potential intervention states using the same baseline history and `R_common`. The ex-ante deployment-claim-request schedule is generated independently of Z_T and is identical across the paired potential worlds; the same claim request may be emitted in both arms, but claimability differs through K7 entitlement. An actual deployment attempt is a downstream event after an accepted claim and is not required to match across arms:

- `I_T(0)`: no entitlement token; `C_deploy_slot(0)=FALSE`;
- `I_T(1)`: entitlement token issued; `C_deploy_slot(1)=TRUE`.

Freeze all non-treatment baseline fields before assignment. Apply the assigned entitlement, then evaluate `P_tau(S_0,C_0(z),L)) after assignment and strictly before any deployment attempt.

The primary positive-support first stage must satisfy:
- `P_tau,i(0)=FALSE`;
- `P_tau,i(1)=TRUE`;
- `TAU-FOCAL∉T_acc,i(0)`;
- `TAU-FOCAL∈T_acc,i(1)`.

These are derived predicate results, not direct writes from Z_T. Any failure to produce the first stage blocks an accessibility causal claim for that unit/scenario.

Do not condition the primary outcome estimator on successful attempt, installation, activation, controller operation, Reach or trajectory. Those are downstream consequences. Z_T must not directly trigger a claim request or change its timing/propensity; the common exogenous claim-request schedule and subsequent entitlement adjudication/failure/success mechanisms determine whether an actual deployment attempt occurs.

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

If `p_i=0.5` is selected in the final frozen independent assignment design, this estimator remains design-unbiased for the finite-population target. In all cases it uses the exact approved `p_i` values and must not condition on post-treatment variables.

### 5.3 Uncertainty and operating characteristics

Before calibration, freeze an uncertainty procedure compatible with the exact assignment design. The synthetic benchmark should evaluate repeated-assignment operating characteristics against evaluator truth, including:
- bias;
- RMSE;
- interval coverage;
- false-positive behaviour in exact-null scenarios;
- sign recovery in positive and negative scenarios;
- correct abstention under no-first-stage, co-intervention and support-failure scenarios.

Use the two-sided finite-sample Hoeffding interval at 95%. For each cluster let `q_c=Σ_{i∈c}q_i` and `M_c=Σ_{i∈c}q_iV_CONT,i(Z_c)`. Define `B=Σ_c(q_c/[p_c(1-p_c)])²`, `r_0.95=sqrt(0.5·log(40)·B)`, and report `[theta_T_hat-r_0.95, theta_T_hat+r_0.95]` without truncation to [-1,1]. The estimand remains bounded in [-1,1]. This is a conservative concentration interval, not a variance estimate or normal approximation. The restricted q_X boundary computes B; the HT accumulator receives only the scalar envelope/provenance, not individual q_i/q_c values. Precision target, q_X mass concentration, cluster count and replicate count remain open.

## 6. Measurement and observation regime

### 6.1 Primary design choice

Use `IDEAL_PERFECT_COMPLETE` as the primary synthetic observation regime, because Gate 131 has not identified/validated an S3 signal-to-truth model under error, lag, coverage or missingness.

This is an explicit ideal measurement assumption for a bounded synthetic causal benchmark, not an empirical claim that S3 or real-world telemetry is perfect.

Under this regime:
- the Analyzer receives complete, error-free passive observations sufficient to reconstruct the B1 interval state;
- the synthetic time grid is frozen at `t0=0`, `T*=3`, `Δ=1`, `K=3`, with intervals `[0,1)`, `[1,2)`, `[2,3]` and the opportunity/claim/controller event coordinates specified in DEC-C10-105;
- the Analyzer does not receive Generator truth, paired potential outcomes, seeds, response functions or `theta_T_truth`;
- the Evaluator retains `A_B1(i,k)` and `V_CONT_truth` separately and compares them with sealed Analyzer outputs only after analysis is complete;
- B1 rules, interval grid, t0 and horizon are identical across arms and frozen before assignment.

### 6.2 Imperfect S3 is a separate question

No error rates, lag distributions, missingness mechanisms or calibration parameters are invented here. If S3 is imperfect, uncalibrated, missing, delayed, invalid, censored, lagged or unresolved, the primary observed-run path must return `MEASUREMENT_INDETERMINATE` and no point estimate; no absence-to-zero imputation is permitted. A calibrated imperfect-S3 estimator or informative bounds require a separate measurement model, calibration evidence and authorization. This preserves Gate 131's limitation.

## 7. Value outcome and functional independence

Preserve the accepted bounded chain:
- Value: TGCV evaluative construct;
- V_CONT: selected single synthetic Value dimension — continuity of the service's effective admission capability;
- VCONT-B1-MIN: accepted ex-ante ordinal rule for this dimension;
- B1/A_B1: under Gate 154, temporal adjudication covers admission/non-admission behaviour required by ENABLED only. PROFILE remains a declared contractual field; PROFILE exposure is outside the current V_CONT temporal score because no independent truth trajectory exists.

The admission-management module's functional contract must be specified independently of B1 scoring. The B1 evaluator must not read `Z_T`, package identity, P_tau, Reach or trajectory. FunctionalState transitions must arise from actual controller decisions and independent service/request inputs. No direct assignment/install/activation-to-compliance mapping is permitted.

The outcome remains bounded to admission-behaviour continuity. It does not represent complete B1 contractual compliance (including PROFILE exposure), total/contextual Value, net benefit, business success, demand satisfaction, user welfare or productivity. DEC-C10-095 Need_preZ truth must be preserved per B1/UE, but Gate 128 did not settle its per-unit value role. DEC-C10-105 accepts the separate Need_preZ/Gate-154 value-relevance protocol: Layer A remains the all-unit primary q_X effect; Layer B is a secondary evaluator-only effect over Need_preZ=1, computed only after the Analyzer output and observation bundle are sealed and hash-verified. The Analyzer receives neither Need truth nor Need-derived weights. The Layer-B estimator and post-seal implementation still require technical implementation and validation. Any result remains limited to the Gate-154 admission-continuity Value dimension, not total/contextual Value.

## 8. Identification assumptions and fail-closed gates

The primary `theta_T` causal-effect interpretation requires:

1. **Randomization:** assignment probabilities are known, positive and independent of potential outcomes.
2. **Consistency:** each arm is one well-defined, versioned intervention; no hidden treatment versions.
3. **First stage:** P_tau independently yields the intended accessibility contrast.
4. **Structural isolation:** only the entitlement condition differs before deployment; all other material components are invariant or explicitly accounted for under D5.2-S.
5. **No interference:** isolated service units have no shared/mutable opportunity ID, slot, queue, operator allocation, dependency, agent, channel, resource or state; no cross-unit side effects or carryover are present; the accepted cluster assignment applies, with arbitrary within-cluster interference and no cross-cluster interference subject to the pre-assignment evidence audit.
6. **Claim-request-process invariance:** the same exogenous deployment-claim-request schedule is used under both potential arms for each unit; entitlement changes claimability, not request generation. Actual deployment attempts are downstream of accepted claims and may differ between arms.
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
| Cross-cluster interference or positivity failure | Not identified under the accepted cluster design; merge before assignment or abstain |
| Measurement assumption fails | Measurement-indeterminate; no point causal attribution |
| Positive outcome with truth/assignment leakage | Invalid experiment; no causal claim |

Do not label `theta_T as legacy `theta_A`. Do not claim a Reach/trajectory mediation effect from this total-effect estimator. Do not claim general TGCV Value or C10 closure.

## 10. Items intentionally left open

- exact target population size and q_X weights;
- sample size and number of independent assignment replicates;
- assignment seed commitment and stream derivation;
- exact controller fault probabilities and functional transition parameters;
- full source-field coverage and canonical P_tau adapter;
- final resource-equivalence evidence and confirmation of non-rival slot ownership.

These require source reconciliation and/or authorized calibration. They must not be chosen to manufacture a positive effect.

## 11. Next operation

Complete the remaining technical implementation of the accepted Layer-B estimator/post-seal evaluator firewall, then perform a read-only scientific preflight for q_X, cluster masses, effective-cluster count, precision/power, the accepted ENABLED × initial-admission support design, DGP scenario values and runtime budget. Scientific calibration, roster materialization, assignment draws and dispatch require a separate explicit authorization.

## 12. Governance boundary

Accepted direct-Z_T research-branch design only. DEC-C10-105 specializes DEC-C10-103 for this direct-Z_T cluster assignment/estimand/inference and specializes DEC-C10-104 for the selected synthetic clock values. It does not modify D2, `g_A`, B1, the integrated benchmark, the historical `theta_A` bank, main, RMA, Matrix, traceability, STATUS or TGCV Core.

`scientific_execution=false`  
`DGP_generation_authorized=false`  
`calibration_authorized=false`  
`workflow_dispatch_authorized=false`  
`main_write_authorized=false`  
`claim_promotion_authorized=false`

**Disposition:** `DIRECT_ZT_PROTOCOL_ACCEPTED_AND_FROZEN / THETA_T_PRIMARY / CLUSTER_BERNOULLI_0_5 / HOEFFDING_95 / IDEAL_COMPLETE_PRIMARY_MEASUREMENT / LAYER_B_ACCEPTED_IMPLEMENTATION_PENDING / NO_SCIENTIFIC_CALIBRATION_OR_EXECUTION`.


## 13. Formal P_tau truth, evidence-status and paired-world contract

**Purpose:** close the formal-semantic gap between TGCV's canonical binary accessibility predicate and the evidence-aware implementation required for the synthetic experiment. This is a design clarification to the existing contract, not a schema freeze or implementation authorization.

### 13.1 Canonical predicate truth is binary; UNKNOWN belongs to evidence status

The canonical Contribution Formalization Gate defines:

`P_tau(S_t,C_t,L) ∈ {0,1}`

and requires a frozen `(S,C,L,tau)` representation to yield a reproducible truth value. Therefore, the direct-Z_T implementation must not redefine the mathematical predicate itself as a three-valued truth function.

Use two distinct layers:

- **Predicate truth:** `P_tau_value ∈ {0,1}`, defined only when the required input/evidence is complete enough to determine it.
- **Evidence/evaluation status:** `evidence_status ∈ {ESTABLISHED_TRUE, ESTABLISHED_FALSE, UNRESOLVED}`. UNRESOLVED is epistemic/materialization status, not a third truth value of P_tau.

For each K leaf, store:
- the leaf's canonical identity and rule version;
- its source field/value and evidence references;
- `leaf_evidence_status`;
- `leaf_truth ∈ {0,1}` only when established;
- evidence completeness, authority, scope and as-of time.

Aggregate rule:
1. If at least one required leaf is established FALSE, the conjunction is determinately `P_tau_value=0`, even if another leaf is unresolved.
2. If every required leaf is established TRUE and the candidate guard is valid, `P_tau_value=1`.
3. Otherwise the predicate evaluation is `UNRESOLVED`; do not materialize `P_tau_value=0`, do not call it a third truth value, and do not infer accessibility absence from missing evidence.

A frozen input tuple with complete authoritative evidence must always yield the same binary result. If it does not, the evaluator/rule is nondeterministic or the input representation is incomplete and the gate fails.

### 13.2 Candidate membership is outside the predicate conjunction

`U_tau={TAU-FOCAL}` is frozen independently and treatment-blind. Candidate membership is a domain guard for applying the predicate, not an eighth K leaf and not an additional system condition.

- If `TAU-FOCAL` is not in the frozen `U_tau`, the candidate is outside the declared domain; this is a design-integrity failure for this experiment, not `P_tau=0`.
- If it is in `U_tau`, evaluate `P_tau(S_t,C_t,L)` using the canonical candidate definition and the condition evidence below.

This preserves the formal definition `T_acc,t={tau ∈ U_tau | P_tau(S_t,C_t,L)=1}`.

### 13.3 Explicit S/C/L ownership map for K1–K7

The seven condition leaves are domain-specific evidence projections of the canonical `S,C,L,tau` inputs; they are not seven new Core primitives.

| Leaf | Primary canonical input | Required content and evidence boundary |
|---|---|---|
| K1 target/package identity and boundary | `tau` identity + `S_t` | Frozen transformation definition, target/service/boundary identity, package identity/version/digest and exact operation-to-target binding |
| K2 eligible source state | `S_t` | Service exists at baseline; package/focal capability absent or inactive; source-state snapshot and provenance |
| K3 compatibility/dependencies | `S_t,C_t,L` | Compatibility of the defined operation with the target state; dependency/interface availability and version constraints; rule and evidence source |
| K4 authorization | `C_t,L` | Pre-existing principal, scope and authorization state; applicable permission rule. Z_T/token must not grant authorization |
| K5 integrity | `C_t,L` | Artifact signature/digest/trust evidence and frozen integrity rule; entitlement token is not package-integrity evidence |
| K6 configuration prerequisites | `S_t,C_t,L` | Pre-deployment configuration/schema/API state and declared compatibility constraints; preserve separation from K3 unless the source contract proves a non-duplicative nested rule |
| K7 deployment entitlement | `C_t,L` | Evidence-backed entitlement over the same pre-existing opportunity, package, target and fixed window; rule defines scope, exclusivity, validity and non-transferability |

The analytical level `L` must explicitly declare which admissibility, compatibility, integrity, authorization, dependency, configuration and resource constraints apply. Conditions cannot be hidden in implementation code or silently added/removed from the predicate. The candidate operation `tau` remains independently defined and does not change between arms.

### 13.4 Direct assignment is not a predicate input

The evaluator interface receives a versioned immutable projection of `S_t,C_t,L,tau` plus evidence references and an as-of cutoff. It must not receive or inspect:
- realized `z_t` or `assignment_id`;
- `potential_arm` as a predicate operand (it may remain provenance metadata outside the evaluator input);
- Reach, trajectory, request/attempt, installation, activation, controller state, EventHistory, B1, V_CONT, outcome or Value;
- future evidence unavailable at the predicate evaluation time.

The treatment changes the structural/contextual state `C_t) through one evidence-backed K7 entitlement condition. The independent evaluator reconstructs the predicate from the resulting state. The fact that K7 is caused by randomized assignment does not make the assignment label itself an input to P_tau.

### 13.5 Paired potential construction and primary support

For every unit with positive mass in the frozen primary `q_X), construct both counterfactual records under:
- one immutable pre-assignment baseline `S_i,C_i,L_i,tau);
- one common candidate universe and predicate/rule version;
- the same `R_common` exogenous regime and paired disturbance references;
- the same opportunity, request schedule, service policy, observation and measurement contract.

The primary positive-support q_X is defined ex ante from units for which K1–K6 are established TRUE before assignment and both entitlement versions are well-defined. This is a pre-treatment support definition, not post-treatment outcome selection and not a Need_preZ filter. Freeze its membership, weights and evidence digest before assignment. Units failing this rule belong in a separately declared support-failure/diagnostic population; they are not silently removed after outcomes are observed.

For every primary q_X unit, the intended structural pair is:
- arm 0: K1–K6 TRUE; K7 established FALSE from confirmed absence of a valid entitlement; hence `P_tau_value(0)=0` and focal membership is FALSE;
- arm 1: the same K1–K6; K7 established TRUE from a valid, correctly scoped entitlement; hence `P_tau_value(1)=1` and focal membership is TRUE.

If the arm-0 absence or arm-1 validity cannot be evidenced, the pair fails the structural preflight; it is not repaired by assigning a default Boolean or treating unresolved evidence as FALSE. The q_X target remains frozen; report the failed support/identification gate rather than changing the target post hoc.

### 13.6 Scheduled claim request versus actual deployment attempt

The phrase “identical attempt schedule” is too ambiguous unless the event layers are separated. Use:

1. **Shared deployment-claim schedule:** one ex-ante schedule object in the common baseline, with identical request IDs, times, rules and `R_common` trigger references in both potential worlds.
2. **Claim-request event:** the scheduled exogenous request to claim the common opportunity. Its generation is assignment-independent and paired across arms.
3. **Entitlement adjudication:** the request is denied for lack of entitlement in arm 0 and may be accepted in arm 1, using the same deterministic rule and evidence contract.
4. **Actual deployment attempt:** a downstream event that can occur only after a claim is accepted. It is not required to be identical across arms; it is a consequence of claimability and remains downstream of P_tau/T_acc.

Thus the invariant is the scheduled claim-request process, not an artificially forced equality of actual deployment attempts. Z_T must not change the probability or timing of the exogenous claim request; it changes only the structural entitlement and consequent claimability. If the intended mechanism instead defines an actual deployment attempt in both arms, the arm-0 event must be typed as a rejected claim/attempt and must not be conflated with a deployment attempt that consumes resources or executes the package.

### 13.7 Paired truth, observable evidence and estimator firewall

Keep four separate records/domains:
- `potential_truth_pair`: evaluator-only binary P_tau/T_acc truths and both potential downstream truths;
- `structural_evidence_pair`: immutable evidence used by the independent P_tau evaluator;
- `observed_arm_event_stream`: only events/observations available under the realized assignment;
- `analyzer_bundle`: the realized-arm passive observations and public design metadata only.

The Analyzer must not receive unassigned potential records, evaluator truth, `R_common` generator state/seed, `R_assign` internals, response functions or `theta_T_truth`. The Evaluator may compare sealed Analyzer output with potential truth only after analysis is complete. Ideal-perfect-complete observation remains an explicit synthetic assumption and does not authorize direct truth injection into the Analyzer.

### 13.8 Assignment probability clarification

Historical clarification: this paragraph recorded the pre-acceptance candidate state. It is superseded for the direct-Z_T design only by accepted DEC-C10-105, which freezes the deployment-opportunity cluster as the assignment unit, independent unstratified Bernoulli(0.5), and the corresponding cluster HT/Hoeffding inference contract. It remains applicable only as historical context; no assignment probabilities are drawn, and no scientific seed or roster is generated by this clarification.

### 13.9 Formal gate checklist before implementation

| Gate | PASS requirement | Current disposition |
|---|---|---|
| F-PRED-01 canonical semantics | Binary P_tau truth; unresolved evidence distinct | SEMANTIC RULE SPECIFIED; evaluator absent |
| F-PRED-02 candidate domain | Frozen U_tau and independent candidate guard | DESIGN SPECIFIED; freeze pending |
| F-PRED-03 S/C/L map | Every K leaf has explicit input owner, rule, evidence and cutoff | MAP PROPOSED; source evidence mapping incomplete |
| F-PRED-04 assignment blindness | Evaluator cannot read Z_T/assignment label or downstream fields | INTERFACE REQUIREMENT; not implemented |
| F-PRED-05 deterministic evidence | Complete frozen input tuple yields reproducible binary truth | NOT TESTED |
| F-PRED-06 paired positive support | K1–K6 common TRUE; K7 only evidenced difference; both P_tau values determinate | CONTRACT SPECIFIED; evidence/non-rivality unverified |
| F-PRED-07 claim process | Shared schedule/request; arm-specific entitlement adjudication and downstream attempt | SEMANTICS SPECIFIED; event adapter absent |
| F-PRED-08 truth firewall | Potential truth sealed from Analyzer and assignment | REQUIREMENT SPECIFIED; not implemented |

**Disposition:** `P_TAU_BINARY_TRUTH_SEPARATED_FROM_EPISTEMIC_UNRESOLVED / S_C_L_LEAF_MAP_PROPOSED / PAIRED_POSITIVE_SUPPORT_CONTRACT_CLARIFIED / CLAIM_REQUEST_VS_DEPLOYMENT_ATTEMPT_SEPARATED / DESIGN_ONLY`.

No schema is frozen, no code or validator is implemented, and no tests, fixtures, DGP/data, calibration, assignments, roster, workflow dispatch or scientific execution are authorized or performed by this section.

---

## 14. Integrated implementation and protocol addendum — 2026-12-01

This addendum records the user's explicit instruction to implement and close the statistical protocol, measurement and scientific DGP parameterization together. It supersedes the earlier design-only implementation restriction for this bounded research-branch technical phase. It does not authorize scientific calibration, assignment draws for a scientific roster, confirmatory outcomes or scientific dispatch.

### 14.1 Randomization and primary inference

The direct-Z_T implementation uses the **deployment-opportunity interference cluster** as the randomization unit. All service units sharing a mutable/rival deployment opportunity are assigned together; cross-cluster isolation remains a pre-assignment evidence gate. The target remains the q_X-weighted service-unit population, not an unweighted cluster population.

The primary assignment is now fixed in the implementation boundary as **independent Bernoulli(0.5), unstratified cluster assignment**:
- every cluster has known (p_c=0.5);
- all stratum labels are `UNSTRATIFIED`;
- `materialize_direct_zt_assignments` rejects a different probability or stratum before drawing;
- the observed q_X weighting boundary independently rejects assignments that do not match this protocol.

The primary point estimator is the cluster Horvitz–Thompson estimator:

[
\widehat{\theta}_T(q_X)=
\sum_c\left[
\frac{Z_c M_c}{p_c}-
\frac{(1-Z_c)M_c}{1-p_c}
\right],
\qquad
M_c=\sum_{i\in c}q_iV_{CONT,i}(Z_c).
]

For uncertainty, the implementation uses a **two-sided finite-sample Hoeffding confidence interval**, not a plug-in variance estimate. Since each cluster outcome is a q_X-weighted mean in [0,1], the restricted weighting component computes, without exposing q_c to the accumulator,

[
B=\sum_c\left(\frac{q_c}{p_c(1-p_c)}\right)^2,
\qquad
r_{0.95}=\sqrt{\frac12\log(40)B}.
]

The reported interval is [\widehat\theta_T-r_{0.95},\widehat\theta_T+r_{0.95}]; it is not truncated to [-1,1], avoiding an empty confidence set after an extreme but possible HT draw. The estimand itself remains bounded in [-1,1]. It is valid under the independent cluster Bernoulli design and bounded V_CONT outcome. The estimator receives the global range-envelope scalar and its provenance, not individual q_i or q_c values.

This procedure is deliberately conservative. With few or highly unequal-mass clusters it may collapse to the logical range [-1,1] and provide no useful sign resolution. Cluster count, q_X mass concentration, precision target, power and operating characteristics therefore remain to be established by the separately authorized calibration stage. No normal approximation, unvalidated variance estimator or cluster-robust correction is substituted.

### 14.2 Temporal and S3 measurement protocol

The primary synthetic clock is now fixed and enforced by the integrated potential-chain runner:

| Item | Frozen technical value |
|---|---:|
| (t_0) | 0 |
| (T^*) | 3 |
| (Delta) | 1 synthetic time unit |
| (K) | 3 equal intervals |
| Scheduled opportunity | 1 |
| Scheduled claim/deployment attempt | 1.5 |
| Controller event | 2 |

The grid is ([0,1),[1,2),[2,3]), applying DEC-C10-104's half-open/internal and final-closed convention. The controller event at t=2 is assigned to the interval beginning at t=2. The DGP has no later functional transition; the final interval observes the post-controller state. These are normalized synthetic time units, not a claim about physical deployment durations.

The accepted Gate-154 scope remains binding: V_CONT measures strict temporal continuity of the effective admission behaviour required by ENABLED. PROFILE exposure is not part of this temporal score. V_CONT is not the complete B1 contract, general service quality or total TGCV Value.

The primary point-analysis measurement regime is **IDEAL_PERFECT_COMPLETE S3 with zero observation, capture and ingestion lag**, explicit continuous event coverage and complete ENABLED/admission signals in every interval. The observed-run result now carries the monitor/kernel, grid and observation-seed commitment identities.

If S3 is imperfect/uncalibrated, missing, delayed, invalid, censored, lagged or otherwise unresolved, the observed-run orchestrator returns `MEASUREMENT_INDETERMINATE`, with no point estimate and no imputation. This closes the abstention behaviour; it does not validate an imperfect S3 measurement model. A calibrated imperfect-measurement estimator or informative bounds remain outside the current primary protocol.

### 14.3 Need_preZ truth and Value-relevance boundary

Added `c10s_direct_zt_need_pre_z.py` and an evaluator-only census to the integrated plan. It enforces:
- exactly one explicit, versioned baseline stipulation per package-bound service unit / B1-UE binding;
- stipulation time strictly before direct Z_T randomization;
- explicit inclusion → 1; explicit exclusion in a closed B1-service scope → 0; explicit semantic indeterminacy → ?;
- omission, invalid identity, digest mismatch, package mismatch or post-Z stipulation is a materialization block, not truth=? or truth=0;
- no stochastic Need generator and no derivation from ENABLED, compatibility, P_tau, Z_T, Reach, trajectory, installation, requests or outcomes;
- complete pre-Z stipulation coverage for the direct-Z_T target context; DEC-C10-096 binary truth=1/0 support is applied only to the separately designated validation cohort, not imposed on the causal target roster;
- evaluator-only visibility; the primary q_X estimator remains all-unit and does not receive or condition on Need.

The census is now part of the content-addressed DGP parameterization manifest. The separate E1/E2 observable evidence/adjudication package is not yet materialized. DEC-C10-105 formally accepts the Layer-B value-relevance estimand and post-seal evaluator firewall as the secondary protocol, specializing DEC-C10-095…103 for this direct-Z_T design. The executable Layer-B estimator and post-seal procedure remain to be implemented and validated. Need=0 is not negative Value; Need=? is not imputed.

### 14.4 DGP parameterization and provenance

The integrated plan now emits an evaluator-only, content-addressed `DirectZTDGPParameterizationManifest`. It binds:
- exact world/DGP, design, q_X, source-derived cluster roster and Need_preZ census;
- source configuration, evidence issuer/cutoff, target map and K1–K6/K7 source closure;
- structural and transformational baselines, pre/post evidence snapshots, Reach completeness/truncation declarations and route catalog;
- trajectory configuration, deployment configuration and all six explicit deployment probabilities;
- ENABLED, initial functional state, common D2 background and R_common maps;
- EventHistory/adjudication rules, interval grid and separate seed commitments.

The six deployment parameters are explicit: attempt realization, installation, configuration, activation, controller operation and controller error probabilities. Each is validated in [0,1]. Trajectory target-selection, route-selection, route-execution and step-execution settings are versioned in the trajectory configuration digest. No outcome-derived defaults are permitted.

The technical scenario set must retain, at minimum:
1. positive structural-accessibility path;
2. null due to no common attempt;
3. null due to no Reach/trajectory realization;
4. adverse controller path;
5. alternative/direct path challenge → `NOT_IDENTIFIED`;
6. P_tau/first-stage or support failure;
7. co-intervention/cluster-isolation failure;
8. imperfect or incomplete S3 → `MEASUREMENT_INDETERMINATE`.

The existing positive/null/adverse/alternative-path cases are software-contract fixtures only. They are not calibrated scientific scenarios and their parameter values must not be copied into the scientific run as a preselected effect. The manifest makes each later scenario's exact values and component identities reproducible.

### 14.5 Remaining gates before scientific calibration

The technical contract and implementation are now materially more complete, but the following are still not frozen:
- executable Layer-B Need_preZ estimator and post-seal evaluator firewall, implementing the accepted DEC-C10-105 protocol;
- exact scientific q_X roster/weights, cluster count and cluster-mass concentration;
- precision target, power/coverage acceptance criteria and assignment-replicate count;
- scientific scenario parameter values and calibration sweep/operating-characteristic plan;
- E1/E2 observable Need_preZ package and its truth/evidence firewall;
- calibrated imperfect S3 model if any point/bounds analysis beyond the ideal-complete primary regime is sought.

The next gate is a read-only scientific preflight against these frozen contracts, followed by a separate, explicit authorization for calibration. No scientific roster, scientific assignment bank, calibrated DGP data, confirmatory outcomes or scientific execution has been generated by this addendum.


**Precision implication (design diagnostic):** under equal cluster q_X masses and p=0.5, the Hoeffding half-width is \(r=\sqrt{8\log(40)/C_{eff}}\), where \(C_{eff}=1/\sum_cq_c^2\). A target half-width of 0.10 would require at least 2,952 effective clusters; 0.20 would require at least 738. These are mathematical implications of the conservative bound, not selected sample sizes or an approved precision target.


## 15. Acceptance reconciliation — DEC-C10-105 (2026-12-02)

**Status:** ACCEPTED DIRECT-Z_T PROTOCOL — RESEARCH-BRANCH DESIGN FROZEN.

The explicit user approval recorded in DEC-C10-105 on 2026-12-02 accepts this contract's direct-Z_T cluster assignment, independent unstratified Bernoulli(0.5), q_X-weighted cluster HT estimator and two-sided finite-sample 95% Hoeffding interval; the normalized temporal grid and IDEAL_PERFECT_COMPLETE S3 primary regime with fail-closed abstention; and the separate evaluator-only Need_preZ Layer-B estimand with post-seal firewall.

This acceptance supersedes the earlier candidate/pending wording in this document concerning assignment, uncertainty, measurement, and Need_preZ/Layer B. It does not select q_X weights, a scientific roster, cluster count/composition, precision target, power/coverage thresholds, assignment replicate count, numerical DGP parameters or runtime budget. It does not validate imperfect S3 measurement or establish a Value effect.

Layer B is accepted as a secondary estimand:
`Q_+ = Σ_i q_i 1(Need_preZ,i=1)` and `q_i^+ = q_i 1(Need_preZ,i=1)/Q_+`.
It must be computed only by the evaluator after the Analyzer output and assigned-arm observation bundle are sealed and content-hash verified. Need truth and q_X+ weights must never enter Analyzer inputs. If Q_+=0, Layer B is undefined and abstains; Need=? is not imputed. Layer B concerns only the Gate-154 admission-continuity dimension, not total/contextual Value.

**Implementation status after acceptance:** the census and primary Layer-A estimator are implemented. The executable Layer-B post-seal evaluator, its content-hash seal contract and adversarial tests remain a bounded technical implementation task. The separate E1/E2 observable Need_preZ evidence package remains an evidence/measurement limitation and must not be silently treated as implemented by the truth census.

**Authorization:** scientific calibration, scientific roster materialization, assignment draws, confirmatory execution and workflow dispatch remain NOT AUTHORIZED. A separate explicit authorization is required.


## 16. Executable Layer-B post-seal implementation and preflight — 2026-12-02

**Status:** IMPLEMENTED AND TECHNICALLY VALIDATED IN RESEARCH BRANCH. This section supersedes the earlier §15 implementation-pending wording.

The Need_preZ module now implements a post-Analyzer seal over the Analyzer output, full assigned-arm S3 bundle, assignment roster, q_X weights, cluster map, Need census digest and frozen measurement contract. The evaluator verifies those bindings before deriving q_X+ from explicit Need=1 units. Need=? is never imputed; Q_+=0 is undefined.

The Layer-B HT calculation preserves the original randomized cluster and treatment assignment, restricting only the weighted outcome mass to the Need=1 members of each cluster. This is essential when a cluster contains both eligible and ineligible units. The output is evaluator-only and limited to Gate-154 admission continuity. Incomplete or imperfect S3 abstains.

The same module provides deterministic C_eff/Hoeffding precision diagnostics and validation of the accepted balanced 2×2 ENABLED × initial-admission q_X support. No roster, assignment, potential outcome or calibration data are generated.

Actual q_X and cluster inputs, population size, precision/power criteria, replicate count, measured runtime and the separate observable E1/E2 Need_preZ evidence package remain open. This implementation therefore closes the technical Layer-B task but does not by itself establish numerical calibration readiness.

**Authorization remains unchanged:** calibration, assignment draws, confirmatory execution and claim promotion require separate explicit authorization.


### CI validation record — 2026-12-02

GitHub Actions run [46783195445](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/46783195445) completed successfully on commit `c7610277740846facddaaccd84f9593e0af44446`.

- Exact integrated suite: **452 tests passed**.
- Clean replay: **452 tests passed**.
- Primary and replay source materializations were identical.
- The Layer-B cases passed for explicit Need=1 selection, preservation of original cluster randomization, Need=? non-imputation, Q_+=0 abstention, post-seal mutation rejection, effective-cluster/Hoeffding arithmetic and balanced factorial support.
- Workflow compile, pinned dependency installation and bytecode-clean checks passed.
- Payload artifact: `15557498510`; SHA-256 `c20f8bf56f312afe9ec2f018daa95d9b4baa8fc902ac424716425a1a050baed5`.
- Materialization manifest artifact: `15558356516`; ZIP SHA-256 `f8423e99dd7905ff79ef1de82bd1540edf55cd5926042500306a117d8b059512`.

This is technical contract/replay validation only. It is not a scientific calibration result and does not authorize scientific execution.
