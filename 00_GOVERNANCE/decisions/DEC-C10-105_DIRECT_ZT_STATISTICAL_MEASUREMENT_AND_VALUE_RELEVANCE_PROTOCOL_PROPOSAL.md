# DEC-C10-105 — Direct Z_T statistical, measurement and Value-relevance protocol

**Status:** ACCEPTED WORKING DESIGN — DIRECT-Z_T PROTOCOL FROZEN ON RESEARCH BRANCH / SCIENTIFIC PARAMETERS AND EXECUTION OPEN  
**Date:** 2026-12-01  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Scope:** Direct structural Z_T experiment only; no amendment to the legacy theta_A design  
**Scientific status:** C09 bounded empirical causal support; C10 `ΔT_acc → ΔV` OPEN  
**Acceptance:** explicit user approval on 2026-12-02 of DEC-C10-105 as the operative direct-Z_T protocol and research-branch design freeze.  
**Authorization:** protocol/design freeze accepted; scientific calibration, scientific roster materialization, assignment draws, confirmatory execution and dispatch remain NOT AUTHORIZED.

## 1. Purpose

This decision consolidates and freezes the direct-Z_T randomization/inference, temporal measurement, Need_preZ value-relevance and DGP parameterization protocol represented by the research-branch implementation. It specializes earlier accepted decisions only for this direct-Z_T design; it does not silently amend their wider C10-S or legacy theta_A scope.

This decision is limited to the direct structural intervention on the claimability of the same pre-existing deployment opportunity for `TAU-FOCAL`. It does not generalize cluster randomization to all C10-S experiments.

## 2. Direct-Z_T randomization unit

### 2.1 Cluster specialization

DEC-C10-103 prefers individual UE assignment only when material isolation is established. The implemented direct-Z_T design uses a shared deployment opportunity/slot. Service units sharing that mutable or rival opportunity therefore form one deployment-opportunity interference cluster and receive one common assignment.

Accept and freeze:
- cluster as the randomization unit for this direct-Z_T design;
- arbitrary interference within a cluster;
- no interference between distinct clusters, subject to the pre-assignment evidence-backed U_G/resource/transmission/route audit;
- the q_X-weighted service-unit population remains the target; the estimand is not converted into an unweighted cluster average.

If the graph audit cannot establish cross-cluster isolation, the affected clusters must be merged or the analysis must abstain. A cluster-robust standard error does not repair assignment interference.

### 2.2 Assignment mechanism

Freeze independent Bernoulli(0.5) assignment at cluster level, with no stratification:
- (p_c=0.5) for every positive-mass cluster;
- stratum label `UNSTRATIFIED`;
- `R_assign` domain-separated from `R_common` and trajectory/deployment streams;
- assignment draws occur only after a separate scientific-execution authorization.

This is the accepted direct-Z_T specialization. It supersedes the earlier candidate-only status of symmetric 0.5 allocation for this design.

## 3. Primary estimand, estimator and uncertainty

The primary target remains the all-unit, ex-ante fixed q_X effect:

[
\theta_T(q_X)=\sum_i q_i[V_{CONT,i}(1)-V_{CONT,i}(0)].
]

For each cluster (c), let (q_c=\sum_{i\in c}q_i) and (M_c=\sum_{i\in c}q_iV_{CONT,i}(Z_c)). The observed-data HT estimator is:

[
\widehat\theta_T(q_X)=\sum_c\left[
\frac{Z_cM_c}{p_c}-\frac{(1-Z_c)M_c}{1-p_c}
\right].
]

Accept the two-sided 95% finite-sample Hoeffding interval as the primary uncertainty procedure. For cluster outcomes bounded in [0,1]:

[
B=\sum_c\left(\frac{q_c}{p_c(1-p_c)}\right)^2,
\quad
r_{0.95}=\sqrt{\tfrac12\log(40)B},
\quad
CI_{0.95}=[\hat\theta-r,\hat\theta+r]. The interval is not truncated to [-1,1]; the estimand itself remains bounded in [-1,1].
]

The restricted q_X component computes (B); the HT accumulator receives only the global range envelope and its provenance, not individual q_i/q_c values. This is a conservative concentration interval, not a variance estimate or a normal approximation. The primary result is positive/negative only when the interval excludes zero; otherwise it is inconclusive.

**Open before calibration:** cluster count, q_X mass concentration, precision target, power/coverage operating characteristics, and replicate count. If the interval remains [-1,1], the design has not achieved informative inference, even if the software returns a point estimate.

## 4. Temporal and measurement contract

Accept the normalized synthetic time protocol already enforced in the integrated plan:

| Item | Value |
|---|---:|
| t0 | 0 |
| T* | 3 |
| Δ | 1 synthetic time unit |
| K | 3 |
| opportunity | 1 |
| claim/deployment attempt | 1.5 |
| controller event | 2 |

The intervals are [0,1), [1,2), [2,3], applying DEC-C10-104. No functional transition is generated after t=2. These values are synthetic clock coordinates, not physical duration claims.

The primary point-analysis regime is `IDEAL_PERFECT_COMPLETE` S3, with zero observation/capture/ingestion lag, complete continuous event coverage and observed ENABLED/admission channels in every interval. This is an explicit measurement assumption, not empirical validation of S3.

Imperfect, uncalibrated, missing, delayed, invalid, censored, lagged or unresolved S3 returns `MEASUREMENT_INDETERMINATE` and no point estimate. No absence-to-zero imputation is permitted. A calibrated imperfect-S3 estimator or informative bounds require a separate measurement decision and calibration.

Gate 154 remains binding: V_CONT covers effective admission behaviour required by ENABLED; PROFILE exposure is outside the current temporal score. V_CONT is not the full B1 contract or total TGCV Value.

## 5. Need_preZ and the accepted two-layer reporting protocol

The DEC-C10-095/096 truth mechanism is implemented as an evaluator-only census:
- one explicit, versioned stipulation per package-bound B1/UE;
- fixed strictly before Z_T;
- explicit inclusion → 1; closed-scope explicit exclusion → 0; explicit semantic indeterminacy → ?;
- no stochastic Need generator;
- integrity/identity/materialization failures block the unit/package;
- the complete target-context census is required; DEC-C10-096 truth=1/0 support is checked only when the census is explicitly designated as the validation cohort, not by treating that cohort as the causal target;
- Need does not alter q_X, assignment, primary estimator, P_tau or DGP outcome generation.

DEC-C10-105 accepts and freezes the separate secondary value-relevance estimand:

[
Q_+=\sum_iq_i\mathbb{1}(Need_{preZ,i}=1),
\quad
q_i^+=\frac{q_i\mathbb{1}(Need_{preZ,i}=1)}{Q_+},
\quad
\theta_T(q_X^+)=\sum_iq_i^+[V_{CONT,i}(1)-V_{CONT,i}(0)].
]

Rules:
1. Layer A remains the primary all-unit `theta_T(q_X)`. It is never filtered, weighted or adjusted by Need.
2. Layer B is a separate, secondary evaluator-side analysis over the pre-Z objective-membership subset. It does not replace Layer A and does not change assignment.
3. The Analyzer receives neither Need truth nor its basis nor Need-derived weights. The evaluator may compute Layer B only after the observed Analyzer output and observation bundle are sealed and content-hash verified.
4. Need=0 is not negative Value or harm; it means the focal baseline objective is outside that unit's declared purpose. Need=? remains indeterminate and is not imputed.
5. The Layer-B result is only the causal effect on the Gate-154 admission-continuity dimension for the Need=1 target; it is not total/contextual Value, PROFILE continuity, welfare or net benefit.
6. If (Q_+=0), Layer B is undefined/abstains; no post-hoc roster repair is allowed.

This is the accepted secondary estimand and specialization of DEC-C10-095/096/103 for the direct-Z_T design. Its executable estimator and post-seal evaluator procedure are not yet implemented or validated.

## 6. Scientific DGP parameterization

The DGP parameterization is explicit and content-addressed. The manifest binds world/DGP/design, q_X, cluster roster, Need census, source/evidence cutoffs, target and structural baselines, evidence snapshots, Reach completeness/truncation, route catalog, trajectory settings, deployment settings, ENABLED/initial state, common D2, R_common, EventHistory rules, interval grid and seed commitments.

The six deployment probabilities are separate parameters:
- common exogenous attempt realization;
- cluster-shared installation;
- cluster-shared configuration;
- cluster-shared activation;
- cluster-shared controller operation;
- per-unit controller error.

Trajectory parameters separately specify target selection, route-selection weights, route execution and step execution. Every probability is explicit in [0,1]. Need_preZ is stipulation-based and never probabilistically generated. ENABLED and initial FunctionalState are independent, explicit pre-treatment inputs.

The scenario envelope must include positive, null/no-attempt, null/no-Reach-or-trajectory, adverse controller, alternative/direct-path challenge, first-stage/support failure, co-intervention/interference failure and measurement-indeterminate cases. These are scenario roles, not an instruction to select parameters that guarantee a positive effect. The current software fixtures are not calibration evidence.

**Open before calibration:** exact scientific parameter values and sensitivity grid, q_X target weights, cluster count, precision/power criteria, number of assignment replicates and resource/runtime profile. No empirical rates or prevalence are inferred from software fixtures.

### 6.1 Accepted synthetic support design and parameter grid

To avoid ceiling/floor effects in B1, the accepted scientific target-support design for preflight/calibration planning is a balanced 2×2 pre-treatment factorial over:
- ENABLED ∈ {0,1};
- initial admission behaviour ∈ {NO_ADMISSION, ADMIT}.

The four cells are baseline-compliant/non-compliant combinations. Equal q_X mass across the four cells is the accepted **synthetic design balance**, not an estimate of any real population prevalence. Each direct-Z_T interference cluster should contain the same declared composition where the resource topology permits; otherwise the q_X cluster-mass distribution must be frozen and its effective-cluster count reported. This factorial support lets the DGP produce improvement, no change and deterioration without changing ENABLED or initial state after assignment. This freezes the support-design rule only; it does not materialize a roster or select cluster sizes.

For every Bernoulli probability parameter in deployment and trajectory generation, use the frozen symmetric sensitivity levels `{0, 0.5, 1}`. The accepted calibration-design structure is:
1. a central reference configuration at 0.5 for all stochastic probabilities;
2. one-factor-at-a-time endpoint sweeps to 0 and 1 for each parameter;
3. joint boundary scenarios: all downstream stages succeed/no controller error; no attempt; no Reach/trajectory; controller error=1;
4. selected interaction checks for attempt×installation, activation×controller operation and controller error×baseline compliance;
5. separate identification/measurement challenges: alternate direct path, co-intervention, unresolved P_tau/U_G, and imperfect S3.

This is a finite synthetic sensitivity design, not empirical calibration. No probability distribution over the grid is assumed. The common-random-number namespace is held constant across paired Z_T potential arms; assignment randomness is independently domain-separated. Need_preZ stipulations remain separate from this parameter grid and cannot drive outcome generation or the primary q_X weights.

The research-branch builder `c10s_direct_zt_scenario_grid.py` now materializes these as **19 design-only plans** (central reference plus low/high one-factor variants for nine Bernoulli factors) and **8 joint-boundary/interaction plans**. It only constructs immutable parameter plans and hashes; it does not generate potential outcomes, draw assignments or run calibration.

The actual number of clusters and assignment replicates must be selected by the precision/coverage target and the runtime preflight. Under the primary Hoeffding interval, a half-width target of 0.10 requires at least 2,952 effective clusters under equal q_X cluster mass; a 0.20 target requires at least 738. These are design diagnostics, not accepted sample sizes.

## 7. Implementation and validation status

Research-branch implementation now contains:
- finite-sample Hoeffding inference at the q_X/HT boundary;
- pre-draw enforcement of Bernoulli(0.5), unstratified assignment;
- frozen synthetic time grid and event schedule;
- explicit measurement-indeterminate abstention and observation manifest;
- reserved Need_preZ truth census and support checks;
- content-addressed DGP parameterization manifest.

The exact primary/replay technical test result is [GitHub Actions run 46743326989](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/46743326989): 444/444 tests passed in the primary execution and 444/444 in clean replay across the exact 26-module allowlist. Source materializations were byte-identical. These tests are software-contract validation only.

## 8. Acceptance and execution boundary

**Acceptance record (2026-12-02):** The user explicitly accepted DEC-C10-105 as the base protocol for the direct-Z_T scientific design, including deployment-opportunity cluster randomization, independent unstratified Bernoulli(0.5), q_X-weighted cluster Horvitz–Thompson estimation, the two-sided finite-sample Hoeffding interval, the synthetic temporal grid, ideal-complete S3 primary regime with fail-closed abstention for unresolved measurement, the separate evaluator-only Need_preZ Layer-B estimand/firewall, and the 27-profile design-only DGP sensitivity/boundary scenario envelope.

This acceptance freezes the **protocol architecture**, not the scientific population or numerical calibration. The recommended balanced ENABLED × initial-admission support is accepted as the design target for preflight/calibration planning, but no actual roster, q_X weights, cluster composition, cluster count, scientific probability values, replicate count, precision/power target or stopping rule is created or frozen. The Layer-B estimand and post-seal evaluator procedure are accepted as the secondary value-relevance protocol; its executable estimator remains to be implemented and validated.

This decision specializes DEC-C10-103 for direct-Z_T only: cluster is the assignment unit where shared mutable/rival deployment opportunity creates interference; the estimand remains the q_X-weighted service-unit effect, not an unweighted cluster average. It also specializes DEC-C10-104 for this direct-Z_T synthetic clock, without changing its interval-boundary convention or UNKNOWN semantics. All unrelated C10-S and legacy theta_A designs remain unchanged.

Acceptance does **not** authorize scientific calibration or execution. A later, separate authorization must specify the scientific roster/replicate plan, selected DGP calibration scenarios, precision/power acceptance criteria, resource budget and exact workflow dispatch.

Despite acceptance of the protocol, until a separate scientific-execution authorization:
- `scientific_execution=false`;
- `execution_authorized=false`;
- no scientific roster or assignment bank;
- no calibration data or confirmatory outcomes;
- no main/RMA/Matrix/traceability/STATUS changes;
- no claim promotion.


**Operative disposition:** `ACCEPTED_DIRECT_ZT_PROTOCOL / RESEARCH_BRANCH_DESIGN_FROZEN / SCIENTIFIC_PARAMETERIZATION_OPEN / CALIBRATION_NOT_AUTHORIZED / EXECUTION_NOT_AUTHORIZED`.
