# C10-S — Direct-Z_T Randomization Unit and Composite EventHistory Semantic Closure (Draft 001)

**Status:** IMPLEMENTATION DESIGN BASELINE — IMPLEMENTED IN PART; NOT PROTOCOL-FROZEN / NOT AUTHORIZED FOR SCIENTIFIC EXECUTION  
**Date:** 2026-12-01  
**Branch:** research/c10-s-accessibility-value-prototype  
**Scientific status:** C09 PASS — bounded empirical causal support; C10 ΔT_acc → ΔV OPEN  
**Execution boundary:** implementation and technical contract tests are authorized and have run; no scientific DGP/data generation, calibration, assignments, roster creation or scientific workflow dispatch has been performed.

## 1. Purpose

Close the two design questions identified by the direct-Z_T adapter feasibility review:
1. the correct randomization/interference unit for the shared deployment opportunity; and
2. the composition of common D2 functional rules with direct-Z_T trajectory rules in EventHistory.

This is a semantic design closure proposal, not implementation authorization, protocol freeze or scientific execution authorization.

## 2. Randomization unit: deployment-opportunity interference cluster

### 2.1 Decision

Define the direct-Z_T randomization unit as the **deployment-opportunity interference cluster**.

An interference cluster is the complete set of service units that share any mutable or rival component capable of changing access, deployment, trajectory or V_CONT outcomes, including:
- the same deployment opportunity or slot;
- mutable scheduler capacity or queue state;
- operator/staff allocation or support capacity;
- compute, storage, network or other constrained resources;
- credentials, deployment agent or other shared mutable state where one unit's use can affect another.

All service units in one cluster receive the same cluster assignment Z_T,c. The cluster is the unit of independent randomization and the boundary within which arbitrary interference is permitted. The design assumes **no interference between distinct clusters**; that is a required evidence-backed isolation condition, not an inferred fact.

### 2.2 Individual-unit special case

A cluster may contain exactly one service unit only when the pre-Z manifest proves:
- a unique, pre-existing opportunity owned by that unit;
- no shared mutable scheduler capacity or queue effect;
- no shared rival operator/staff allocation;
- no shared constrained resource or deployment support;
- no transferable entitlement or spillover;
- no other cross-unit path by which one unit's assignment or opportunity use can affect another unit.

If any item is not established, combine all affected units into the same interference cluster. Do not retain individual randomization and merely add a post-hoc cluster-robust standard error: that would not repair treatment interference.

The deployment slot remains the single K7 entitlement coordinate. Cluster assignment changes only claimability of each cluster's pre-existing opportunity; it does not allocate new resources or increase capacity.

### 2.3 Estimand and estimator consequence

Retain the target population as the pre-specified q_X-weighted service-unit population. Let C index the fixed interference clusters, q_i be the frozen service-unit target mass, and q_c = Σ_{i∈c} q_i. Define the cluster potential outcome as the within-cluster q_X-weighted mean:

Y_c(z) = Σ_{i∈c} (q_i/q_c) V_CONT,i(z_c).

The primary target remains the q_X-weighted total effect:

θ_T(q_X) = Σ_c q_c [Y_c(1) - Y_c(0)].

For independently randomized clusters with known probabilities p_c, the assignment-based Horvitz–Thompson candidate becomes:

θ̂_T = Σ_c q_c [ Z_T,c Y_c(obs)/p_c - (1-Z_T,c)Y_c(obs)/(1-p_c) ].

This expression is a design candidate, not a frozen estimator. Stratification, unequal probabilities, finite-sample variance, cluster count, and any small-sample correction must be specified against the actual randomization design before calibration. Every positive-mass cluster must have 0 < p_c < 1.

Do not treat individual service units within one cluster as independent randomized observations. Preserve cluster membership, q_X masses and the aggregation rule in every assignment, potential-outcome, observation and audit record.

## 3. Composite direct-Z_T FunctionalHistory

### 3.1 Source-level boundary

The implemented `c10s_functional_history.py` contract distinguishes:
- `D2`: common D2-stage background rules;
- `DEPLOYMENT`: downstream package-controller output events;
- legacy `G_A`, `G_M` and `TRAJECTORY` sources, which are not admitted into the primary direct-Z_T EventHistory path.

A `DirectZTTrajectoryPotential` is an upstream potential record. It is bound into a downstream deployment-realization record; it is **not** a FunctionalHistory rule that may write ENABLED or admission. The direct EventHistory generator accepts only common `D2` and `DEPLOYMENT` rules.

A `DEPLOYMENT` rule is narrowly typed: it can map an actual `controller_output ∈ {ADMIT, NO_ADMISSION}` to `admission_behavior`; it cannot set ENABLED and cannot also carry D2, G_A, G_M or trajectory predicates. Legacy D2 and g_A generators reject DEPLOYMENT rules and retain their prior contracts.

### 3.2 Implemented composite causal/event sequence

1. **Common D2-stage rules:** use one exact D2 potential-stage record per service unit, frozen as part of the shared background DGP and applied identically to both direct-Z_T potential arms.
2. **Direct-Z_T trajectory:** retain the exact cluster/unit/arm/target trajectory potential, including its R_common identity. It feeds deployment realization; it does not directly write FunctionalState.
3. **Common claim schedule and attempt process:** both potential arms carry the same claim schedule, request ID, scheduled opportunity time and actual attempt initiation/time. The assignment must not change whether or when the attempt is initiated. If no attempt occurs, neither arm proceeds to claim or installation.
4. **Arm-specific claim decision:** when the common attempt occurs, the control arm is rejected for lack of K7 entitlement and the treatment arm can claim the same pre-existing opportunity. The token grants claimability only; it does not grant authorization, resources, priority or capacity.
5. **Downstream realization:** installation, configuration, activation and controller operation are separate outcomes and may fail or remain unattempted. A completed trajectory does not guarantee installation; installation does not guarantee configuration; configuration does not guarantee activation; activation does not guarantee controller operation.
6. **Independent ENABLED input:** each potential deployment record binds a common, evidence-backed ENABLED state at the pre-specified controller read time, including source reference and SHA-256 digest. The same input is retained across the paired arms for that service unit. The EventHistory materializer independently derives the ENABLED state from the initial FunctionalState and common D2 rules and rejects a mismatch.
7. **Controller output:** only an operational controller emits an actual `ADMIT` or `NO_ADMISSION` event at the pre-specified read time. A DEPLOYMENT rule maps that actual output to admission behavior. The output is not forced to agree with ENABLED; B1 adjudicates the resulting behavior and can therefore return favorable, null or adverse outcomes.
8. **No shortcut:** no direct `Z_T`, K7, `Pτ`, `T_acc`, Reach or trajectory field may write ENABLED or admission. The only direct-Z_T downstream write to admission is an evidenced controller-output event after claim, installation, configuration and activation.

For a shared deployment-opportunity cluster, all member records must agree on the cluster-level claim schedule, actual attempt, claim result, installation, configuration, activation, controller operational state and controller scheduled time. Per-service-unit controller output events may differ because each service unit has its own ENABLED input. All cluster members share one R_common stream identity.

### 3.3 Event ordering and conflicts

All selected rules use the canonical event ordering `(event_time, suborder, rule_id)`.

- Any same-time writes to the same FunctionalState field require explicit unique suborders.
- A common D2 rule that changes ENABLED at the controller read time must have an explicit suborder.
- If such a D2 ENABLED update and a controller-output event share a time, the controller rule must be explicitly ordered after the D2 update.
- The recorded ENABLED input must equal the state after all common D2 ENABLED updates at or before the scheduled controller read time.
- The controller-output rule time must equal the pre-specified scheduled controller read time.
- A controller-output transition retains the controller event ID in its provenance reference.
- Conflicting writes or ambiguous controller-input ordering fail closed.

### 3.4 D2 background mechanism treatment

A D2 rule such as `D2-PACKAGE-DIRECTLY-INTERRUPTS-ADMISSION`, if retained in the frozen DGP, remains a common background/competing mechanism:
- its source D2 potential stage and rule definition are identical in both direct-Z_T arms;
- the same D2 trigger inputs are used in both arms;
- a D2 rule may be a no-op in one arm because an earlier controller event has already set the same state; this is a downstream interaction, not a D2 cointervention;
- no D2 rule may depend on the direct assignment label or arm-specific K7 evidence.

The direct EventHistory generator and attribution bridge verify the common D2 stage, initial state and ENABLED input. Existing D2/g_A materializers are not modified to emulate the new intervention.

## 4. Direct-Z_T potential and EventHistory identity

Every composite EventHistory must bind:
- direct experiment/design/intervention version;
- interference-cluster ID and member service-unit IDs;
- direct potential arm z_T,c;
- baseline history and initial FunctionalState identity;
- common D2 background-stage identity/digest;
- exact direct-Z_T trajectory identity per service unit/target, bound to deployment realization;
- common-randomness certificate and stream version;
- selected rule-set version and deterministic event ordering;
- common claim schedule/attempt identity and cluster-shared deployment outcomes;
- controller scheduled read time, independent ENABLED input, evidence reference and SHA-256 digest;
- actual controller event identity/time/output where the controller operates;
- EventHistory and B1/V_CONT rule versions.

The paired-arm validator must verify that the D2 background stage, initial state, ENABLED input and its evidence, request schedule, actual attempt process, rule definitions and event support are common. Only K7 entitlement and downstream claim/install/configuration/activation/controller consequences permitted by the frozen mechanism may differ.

## 5. Required tests before design freeze (not implemented)

1. A cluster with one unique non-rival opportunity may be represented as a singleton cluster.
2. Shared slot, scheduler, staff or resource automatically merges affected service units into one interference cluster.
3. Cross-cluster mutable resource sharing blocks the no-between-cluster-interference assumption.
4. Every member of a cluster receives the same randomized Z_T.
5. q_X cluster mass equals the sum of member service-unit masses; cluster outcome equals the normalized q_X-weighted member mean.
6. The estimator uses cluster assignment probabilities and never treats within-cluster members as independently randomized.
7. Composite EventHistory applies common D2 rules and direct-Z_T trajectory rules together.
8. The same D2 background stage is bound across both paired Z_T arms.
9. G_A/G_M rules and historical theta_A keys are excluded from the primary direct-Z_T path.
10. A trajectory rule with a missing/wrong direct potential identity fails closed.
11. ENABLED/request processes remain common and independent of assignment.
12. Direct Z_T/P_tau/T_acc/Reach cannot directly write B1 FunctionalState.
13. Same-time conflicting state writes without explicit suborder fail closed.
14. Positive, negative, null and alternative-direct-path scenarios remain possible and retain the prior bridge's classification semantics.
15. D2 and g_A legacy EventHistory generation outputs remain unchanged.

These are proposed tests, not PASS results.

## 6. Open conditions before implementation

- Construct and evidence the actual deployment-opportunity interference clusters from the complete resource/allocation manifest.
- Confirm that no cross-cluster interference remains.
- Freeze cluster randomization design, assignment probabilities, q_X aggregation and variance procedure.
- Select the exact common D2 background-stage identity and decide which D2 rules remain in the primary direct-Z_T DGP.
- Freeze composite rule membership, event times/suborders and conflict semantics.
- Specify the direct-Z_T trajectory record schema and common-randomness stream.
- Reconcile observation/missingness and Analyzer point-recovery requirements.
- Preserve the independent Need_preZ Layer B question without adjusting the primary θ_T estimator.

## 7. Disposition and next gate

**Semantic recommendation:** RANDOMIZE_AT_DEPLOYMENT_OPPORTUNITY_INTERFERENCE_CLUSTER / COMPOSITE_D2_BACKGROUND_PLUS_ZT_TRAJECTORY_EVENTHISTORY / NO_GA_GM_PRIMARY_PATH / NO_TREATMENT_SHORTCUT_TO_B1.

This resolves the conceptual choice without pretending that cluster membership, non-rivality, D2 background invariance or the estimator have already been empirically verified or frozen.

**Next gate:** complete the cluster-level deployment-potential generator and observed-data point-recovery/abstention contract, then freeze cluster randomization, missingness and variance rules. Scientific execution remains a separate authorization.

## 8. Governance boundary

Research-branch design artifact only. No main/RMA/Matrix/traceability/STATUS/Decision Record write. Implementation and technical tests are authorized; no scientific DGP/data generation, calibration, assignment, roster creation or scientific workflow dispatch is authorized. General C10 execution authorization remains NONE; the historical theta_A exception does not apply to direct-Z_T.
