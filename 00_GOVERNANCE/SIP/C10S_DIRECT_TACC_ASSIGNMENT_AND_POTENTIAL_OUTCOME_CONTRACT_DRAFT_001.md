# C10-S — Direct Structural Accessibility Assignment & Potential-Outcome Contract Draft 001

**Status:** DESIGN CONTRACT DRAFT — NOT APPROVED / NOT FROZEN / NOT IMPLEMENTED / NOT EXECUTED  
**Date:** 2026-12-01  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Canonical scientific boundary:** C09 = PASS — bounded empirical causal support; C10 `ΔT_acc → ΔV` = OPEN  
**Methodological basis:** adopted C09 D5.2-S; RMA v3.38; C10C-002 causal execution specification (design-only boundary)  
**Execution authorization:** NONE

## 1. Purpose and design decision

This contract specifies the minimum new assignment and potential-outcome architecture needed to test a direct **structural accessibility intervention** in the existing bounded synthetic C10-S environment.

It is deliberately distinct from the existing policy contrast:

`g_A → Delta T_{acc}^{*} → Delta Reach → Trajectory → EventHistory → V_{cont}(B1)`.

The proposed treatment is a newly assigned structural intervention `Z_T`, whose assigned version itself implements a pre-specified structural transition. The `g_A` vector is not the treatment, does not trigger the structural change, and must not provide a competing direct route to EventHistory/VCONT in the primary contrast.

The contract follows D5.2-S: when the randomized intervention itself implements the structural accessibility change, the total causal effect of that intervention can be identified without requiring an additional mediation estimator. Any claim about a specific `T_acc → Reach → Trajectory` mediated contribution remains a separate question.

## 2. Ontology and treatment definition

### 2.1 Do not intervene by overwriting a derived label

The canonical inherited architecture defines:

`T_acc = F(S,C,L)`

and requires the accessible transformation set to be derived from an ex-ante candidate universe and admissibility construction. The experiment must therefore assign a coherent structural implementation and then reconstruct `T_acc` from the frozen rule. It must not directly overwrite a `T_acc` signature, infer accessibility from Reach/trajectory/VCONT, or use downstream take-up/execution as an accessibility predicate.

The current C10-S code contains an explicit `U/TRANSFORMATION` atom with ID `TAU-FOCAL`, whose state is consumed by the structural Reachability engine. This is a technically representable focal atom, but its exact mapping to the canonical `F(S,C,L)` and admissibility semantics is not yet demonstrated by the C10-S source audit.

**Semantic precondition:** before implementation, a source-level mapping must show that the two assigned structural configurations produce `T_acc,0` and `T_acc,1` under the canonical construction. Until then, the valid treatment label is only “focal U/transformation-atom state intervention”; it must not be called a general direct intervention on `T_acc`.

### 2.2 Intervention versions

Define a versioned intervention pair:

- `I_T(0)`: the pre-specified baseline structural configuration for the focal transformation;
- `I_T(1)`: the pre-specified alternative structural configuration that makes the focal transformation structurally accessible under the frozen ex-ante admissibility rule.

The operator acts on the minimal structural coordinates required to realize the intervention. All other non-target structural coordinates are held invariant. Each intervention version must be fully specified before any outcome is generated or inspected.

The assignment variable is:

`Z_T ∈ {0,1}`

with `Z_T=z` applying intervention version `I_T(z)`. Assignment to `Z_T` is independent of `g_A`; `g_A` is held fixed at a declared common reference configuration or omitted from the treatment-generating path. No coordinate of `g_A` may trigger `I_T`.

### 2.3 Intervention consistency and versions

For every eligible history, `I_T(0)` and `I_T(1)` must be well-defined and reproducible. If materially different structural implementations produce the same nominal treatment label but different downstream effects, the treatment has multiple versions and the estimand is not well-defined until those versions are distinguished or bounded.

The contract must record:
- intervention ID and version;
- exact changed structural fields;
- exact invariant fields;
- canonical transformation identity and semantic version;
- frozen candidate-universe/admissibility rule;
- structural completeness/unknown-state handling;
- deterministic reconstruction rule and content digest.

## 3. Assignment mechanism

### 3.1 Target population and randomization

Let `i` index eligible synthetic baseline histories in the declared target support. Let `q_i` be the frozen target mass, with `q_i >= 0` and `Σ_i q_i=1`.

Assign `Z_{T,i}` by a new, explicit randomization mechanism with known probability `p_i = P(Z_{T,i}=1 | H_i)`, satisfying:

`0 < p_i < 1`

for every history with positive target mass. Randomization may be stratified by pre-treatment history features only if the strata and probabilities are frozen before assignment. The assignment generator must be independent of potential Reach, trajectory, EventHistory, VCONT, and all post-intervention variables.

The exact randomization unit, stratification, assignment probabilities, seed/stream separation, and interference assumptions remain to be specified in the calibration/design-freeze stage. No sample size, replicate count, seed roster or stopping rule is approved by this draft.

### 3.2 Independence from the previous policy experiment

The new assignment contract must have:
- a new assignment schema and treatment ID;
- a new estimand ID;
- new DGP/world/intervention identities;
- a new seed commitment and roster after calibration;
- no use of the previous `theta_A` assignment bundle or 10,000-identity bank.

The existing `g_A` policy assignment, `theta_A` oracle, bridge, and Evidence Bundle remain unchanged and continue to answer their original policy-specific question.

## 4. Potential structural states and downstream potential outcomes

For each eligible history `i`, define the paired potential structural configurations:

`S_i(0), C_i(0), L_i(0)` under `I_T(0)`;  
`S_i(1), C_i(1), L_i(1)` under `I_T(1)`.

Reconstruct:

`T_{acc,i}(z) = F(S_i(z),C_i(z),L_i(z))`

using the frozen candidate universe and ex-ante admissibility predicate. Record the exact `ΔT_{acc,i}=T_{acc,i}(1)-T_{acc,i}(0)` as a structural contrast, not as an outcome-derived label.

Then derive, in order, for each same history and intervention version:

1. structural accessibility evidence;
2. `Reach_i(z)` from the frozen Reach engine;
3. potential trajectory `Trajectory_i(z)`;
4. potential EventHistory `EH_i(z)`;
5. potential B1 scalar outcome `V_{cont,i}(z)`.

The downstream generators may be reused only after their input contracts are shown to consume the new direct-intervention structural/trajectory potentials rather than requiring a `g_A`-policy treatment key. If the current functional-history rule uses a G_A-specific source or key, a separately versioned direct-intervention adapter/rule is required; the existing `g_A` semantics must not be silently relabelled.

Every paired object must retain exact alignment on:
- history/unit identity;
- intervention ID/version and `Z_T` potential arm;
- DGP/world identity;
- `q_X` target mass;
- `R_common` fingerprint;
- horizon and B1 outcome rule;
- observation regime;
- transformation-universe and admissibility identity.

The same history and common-R regime must be used for both potential arms. Missing, unknown or unsupported structural states must remain explicit and must not be converted to zero or absence.

## 5. Primary estimand and estimator contract

### 5.1 Finite target estimand

The primary target is the q_X-standardized total effect of the assigned structural accessibility intervention on B1 scalar VCONT:

`theta_T(q_X) = Σ_i q_i [V_{cont,i}(1)-V_{cont,i}(0)]`

where each `V_cont,i(z)` is the evaluator-side potential B1 scalar under intervention version `I_T(z)` and the same declared common-R regime.

This is the total effect of the intervention package as specified. It may be interpreted as an isolated structural accessibility effect only if the changed-field audit shows that every material intervention component is constitutive of the accessibility transition or is separately accounted for/bounded under D5.2-S.

It is not the old `theta_A` policy contrast, not general TGCV Value/`V_H`, and not a C10 claim closure.

### 5.2 Assignment-based estimator

For a realized randomized assignment and observed synthetic outcome `Y_i=V_{cont,i}(Z_{T,i})`, the design-based primary estimator should be specified from the frozen assignment probabilities. A q_X-weighted Horvitz–Thompson form is the default candidate:

`theta_hat_T = Σ_i q_i [ Z_{T,i}Y_i/p_i - (1-Z_{T,i})Y_i/(1-p_i) ]`.

If the eventual randomization is blocked/clustered or has a different assignment design, the estimator and variance procedure must match that exact design and be frozen before calibration. The estimator must not condition on Reach, trajectory, take-up, execution, admission, completion, or other post-treatment variables.

### 5.3 Separate truth from estimate

Because this is a synthetic DGP, the evaluator may calculate exact finite-population truth from both potential arms. Keep distinct:
- `theta_T_truth`: exact q_X-weighted potential-outcome contrast;
- `theta_T_hat`: estimate from the randomized observed assignment;
- uncertainty/operating-characteristic summaries across independently generated assignment replicates.

The oracle/truth bundle must be evaluator-only and inaccessible to the assignment estimator. It must not leak potential outcomes, treatment response functions, or post-treatment truth into assignment or analysis code.

## 6. Causal interpretation and pathway boundary

D5.2-S permits the primary total-effect question:

`Z_T → structural accessibility transition → downstream consequences → V_cont(B1)`.

No mediation estimator is required merely to identify this total assigned-intervention effect.

The following stronger statement is separate:

`T_acc → Reach → Trajectory → V_cont`.

Reach and trajectory potential contrasts should be pre-specified as mechanism diagnostics. They do not by themselves establish a mediated effect, indirect effect, or decomposition. Such attribution would require a separately defined mediation estimand, structural assumptions and an identification strategy capable of addressing treatment-induced mediator confounding and alternative/direct pathways.

The primary total-effect estimate must not adjust away post-treatment Reach or trajectory.

## 7. Changed-field and D5.2-S isolation audit

Before an isolated accessibility interpretation is permitted, publish a field-level manifest classifying every intervention-induced difference as:

1. constitutive of the accessible transformation-space change;
2. invariant non-target feature;
3. necessary implementation consequence, explicitly represented/bounded;
4. material co-intervention or unresolved direct pathway.

A material component outside `T_acc` blocks isolated accessibility attribution unless separately randomized/measured and accounted for, bounded under explicit assumptions, or explicitly retained as an unresolved package effect. The randomized total effect may still be reported as an intervention-package effect, but not relabelled as a pure accessibility effect.

Required negative controls:
- intervention assignment changes but reconstructed `T_acc` does not (no first stage);
- a structural edit that violates the frozen construction (invalid intervention);
- a material co-intervention outside accessibility;
- no target support for one intervention version;
- a direct/alternative path from assignment to VCONT not represented in the accessibility structural transition.

## 8. Scenario family — candidates, not frozen DGPs

| ID | Candidate truth | Required result |
|---|---|---|
| T-POS | Valid structural accessibility change; positive total VCONT effect | Recover positive sign and calibrated magnitude |
| T-NULL | Valid structural accessibility change; exact zero total VCONT effect, specified ex ante | Control false-positive rate |
| T-NEG | Valid structural accessibility change; negative total VCONT effect through explicit downstream rule | Recover adverse sign |
| T-CO | Accessibility plus material non-accessibility component | Identify package effect; abstain from isolated accessibility attribution unless separately identified |
| T-M0 | Assignment changes but reconstructed accessibility has no first stage | No accessibility-effect claim |
| T-SUP | Positivity/support failure for one arm | Fail closed; no unsupported extrapolation |
| T-INV | Structural edit inconsistent with frozen `F(S,C,L)` / admissibility | Reject intervention as incoherent |
| T-DIR | Material direct/alternative assignment-to-VCONT path | Do not attribute total effect solely to accessibility |

These are scenario classes only. They are not yet DGPs and must not be implemented/generated before design approval and calibration planning.

## 9. Reuse map and implementation boundary

Potentially reusable after source-contract review:
- structural snapshot and delta validation;
- focal U/transformation atom representation;
- Reach and trajectory engines;
- q_X support and weighting infrastructure;
- common-R identity/certificates;
- B1 VCONT adjudication;
- EventHistory and provenance/digest/replay machinery.

Must be new or explicitly adapted:
- direct structural assignment schema and randomizer;
- direct intervention operator and versioned structural potential builder;
- direct-intervention object keys and potential bundle;
- evaluator-only `theta_T_truth` bundle;
- design-based `theta_T_hat` estimator and variance procedure;
- direct intervention functional-history adapter where existing G_A-specific input contracts require it;
- new scenario/DGP/world/seed identities and audit/replay namespace.

Must remain unchanged:
- existing `theta_A` policy experiment, bridge, Evidence Bundle and prior results;
- previous 10,000-identity roster and historical records;
- frozen DGP/world identities for the previous experiment;
- canonical `main`, RMA, Matrix, traceability and STATUS.

## 10. Gates and open decisions

| Gate | Requirement | Current state |
|---|---|---|
| G2-T1 Ontology binding | Prove focal U atom maps to canonical `T_acc=F(S,C,L)` / admissibility | OPEN |
| G2-T2 Intervention coherence | Freeze exact `I_T(0/1)`, changed fields and invariant manifest | OPEN |
| G2-T3 Assignment | Specify randomization unit, strata, probabilities, interference and estimator | OPEN |
| G2-T4 Potential outcomes | Demonstrate paired structural/Reach/trajectory/EventHistory/VCONT contracts under direct intervention | OPEN |
| G2-T5 Oracle separation | Define evaluator-only truth and estimator information firewall | OPEN |
| G2-T6 D5.2-S isolation | Resolve/bound material co-intervention and direct paths | OPEN |
| G3 Calibration | Pre-specify metrics, N/R, runtime ceiling, thresholds and new roster | NOT STARTED |
| G4 Design freeze | Approve exact DGPs, assignment and estimator | NOT STARTED |
| G5 Scientific execution | Separate explicit authorization required | NOT AUTHORIZED |

The next review must first decide whether the experimental construct is deliberately limited to the named focal transformation or is intended to represent a broader multi-transformation `T_acc`. A focal-atom result cannot be generalized to the complete transformation space.

## 11. Authorization and evidence-state boundary

This document is a design contract draft only. It does not authorize code modification, DGP generation, calibration, seed/roster creation, assignment execution, workflow dispatch, confirmatory execution, or claim promotion.

It does not change canonical TGCV ontology, RMA v3.38, Evidence→Claim Matrix v1.47, traceability v3.38, STATUS, C09 or C10 status.

`scientific_execution=false`  
`execution_authorized=false`  
`DGP_generation_authorized=false`  
`calibration_authorized=false`  
`workflow_dispatch_authorized=false`  
`main_write_authorized=false`  
`claim_promotion_authorized=false`

**Recommended next operation:** perform a read-only semantic-binding review of G2-T1 and the functional-history input contract. Resolve whether `TAU-FOCAL` is a valid derived representation of canonical `T_acc` and whether the existing downstream history generator can consume a direct-intervention trajectory without G_A semantics. Only then should implementation requirements be frozen.


## 12. Paired-potential schema reconciliation addendum

**Purpose:** reconcile the paired-potential contract with the later two-arm manifest without creating a second contract or freezing still-open design choices.

### 12.1 One shared request/attempt schedule, not asymmetric arm fields

The two-arm manifest currently places `t_deployment_attempt` only in the `arm_1` schema, although the assignment and structural specifications require the same exogenous request/attempt schedule in both potential worlds. This is a schema asymmetry, not a permitted treatment difference.

The canonical paired record must therefore hold the following in the shared `unit_baseline` / common-process record, referenced identically by both arms:

- `deployment_request_schedule_id/version`;
- `scheduled_request_time` and, where distinct, `scheduled_attempt_opportunity_time`;
- `R_common` identity/fingerprint governing request and attempt generation;
- the pre-specified attempt-generation rule and its version.

Both `arm_0` and `arm_1` must reference the same schedule identity, time coordinates, rule version and common-randomness fingerprint. The predicate evaluation time `t_P` must precede the common scheduled deployment-attempt opportunity.

The schedule/opportunity is not the same object as downstream realization. The actual claim result (accepted/rejected), receipt, installation, configuration, activation and controller operation remain arm-specific downstream events. The entitlement may change whether the common request is claimable; it must not change the request/attempt propensity, timing, resource allocation or exogenous draw. Any model in which `Z_T` changes whether or when the request/attempt is generated fails the isolation gate.

If the implementation distinguishes a scheduled attempt opportunity from an actual attempt event, it must name and type both separately. It must not place an arm-specific actual event timestamp into only one potential-arm schema while describing the schedule as common.

### 12.2 Assignment probability remains a design recommendation, not a frozen parameter

The later estimator contract recommends independent Bernoulli assignment with `p_i=0.5`, but the original assignment/potential contract leaves the final randomization unit, strata, seed commitment, replicate count and variance procedure open. The paired-potential schema may carry the proposed probability field, but its status must remain `PROPOSED_NOT_FROZEN` until the assignment design is approved and frozen. The manifest must not turn a recommended value into an accepted execution parameter by repetition.

`R_assign` remains distinct from `R_common`: the former generates the realized randomized assignment; the latter pairs the potential request/attempt/controller processes. No historical `theta_A` seed, identity or roster is reusable.

### 12.3 Reconciliation disposition

- The paired-potential contract remains the parent design contract; the two-arm manifest is its field-level instantiation, not a competing estimand or a new treatment definition.
- Shared baseline, `q_X`, `R_common`, both potential arms, evaluator-only `theta_T_truth`, and observed-arm `theta_T_hat` remain as already specified.
- The common request/attempt schedule must be represented once and referenced by both arms; the manifest's current arm asymmetry is a schema defect to correct before schema freeze.
- `p_i=0.5` remains the recommended candidate until the assignment protocol is formally frozen.
- This addendum does not close G2-T1 (canonical `F(S,C,L)` to `P_tau) mapping, G2-T4 (direct-Z_T downstream compatibility), the Need_preZ/Value-relevance gate, or any other open gate.

**Disposition:** `PAIRED_POTENTIAL_CONTRACT_RECONCILED_WITH_MANIFEST / COMMON_REQUEST_ATTEMPT_SCHEDULE_REQUIRED / ASSIGNMENT_PROBABILITY_NOT_FROZEN / DESIGN_ONLY`.

No code, tests, fixtures, DGP/data, calibration, assignments, seed/roster, workflow dispatch or scientific execution is authorized or performed by this addendum.


## Addendum — Interference-cluster randomization and q_X aggregation (2026-12-01)

This addendum supersedes the service-unit-level randomization notation in §§3 and 5 for the direct-Z_T design. The target population remains the q_X-weighted service-unit population; the independent assignment unit is the deployment-opportunity interference cluster defined in the semantic closure record.

Let c index fixed clusters, i index service units within cluster c, q_i be the frozen service-unit target mass, q_c=Σ_{i∈c}q_i, and p_c=P(Z_T,c=1|H_c) be the known cluster assignment probability. Require 0<p_c<1 for every positive-mass cluster. All members of a cluster receive the same Z_T,c. The assignment generator is independent of all potential Reach, trajectory, EventHistory, V_CONT and post-intervention variables.

Define Y_c(z)=Σ_{i∈c}(q_i/q_c)V_CONT,i(z_c), the q_X-weighted cluster outcome. The primary finite target remains:

θ_T(q_X)=Σ_c q_c[Y_c(1)-Y_c(0)].

For independently randomized clusters, the Horvitz–Thompson candidate is:

θ̂_T=Σ_c q_c[Z_T,c Y_c(obs)/p_c-(1-Z_T,c)Y_c(obs)/(1-p_c)].

This is a candidate formula, not a frozen estimator. Stratification, assignment probabilities, cluster count, variance estimator and finite-sample treatment must be frozen against the actual design before calibration. Do not apply the former unit-level p_i estimator to members of a shared cluster, and do not treat within-cluster service units as independent assignments.

The assignment and potential-outcome records must separately bind service_unit_id, interference_cluster_id, exhaustive cluster membership, q_i, q_c, potential_arm, realized cluster assignment and p_c. Evaluator truth retains paired member potentials; Analyzer receives only the realized cluster assignment and observed member outcomes.

FunctionalHistory must use the composite direct-Z_T contract: identical common D2 background-stage input in both potential arms plus downstream DEPLOYMENT controller-output rules. Direct-Z_T trajectory potentials are upstream inputs to deployment realization and cannot write FunctionalState. The common claim schedule/actual attempt, cluster-shared installation/configuration/activation/controller state and per-unit ENABLED input evidence must be bound. G_A/G_M/TRAJECTORY rules are excluded from the primary direct EventHistory rule set. A DEPLOYMENT rule may set admission from an actual controller output but cannot set ENABLED; the materializer verifies the controller's recorded ENABLED input against the common D2 process. Exact rule set, D2 stage, event times/suborders and no-conflicting-write validation remain design-freeze conditions.

**Status:** this addendum reconciles the randomization unit and target weighting. It does not approve implementation, calibration or scientific execution.
