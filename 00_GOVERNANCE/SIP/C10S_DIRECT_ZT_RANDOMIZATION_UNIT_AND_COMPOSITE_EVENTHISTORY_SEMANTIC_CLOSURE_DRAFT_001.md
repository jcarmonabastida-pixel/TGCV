# C10-S — Direct-Z_T Randomization Unit and Composite EventHistory Semantic Closure (Draft 001)

**Status:** DESIGN RECONCILIATION — PROPOSED, NOT FROZEN / NOT APPROVED FOR IMPLEMENTATION  
**Date:** 2026-12-01  
**Branch:** research/c10-s-accessibility-value-prototype  
**Scientific status:** C09 PASS — bounded empirical causal support; C10 ΔT_acc → ΔV OPEN  
**Execution:** no code/tests/data/DGP/calibration/assignments/roster/workflow dispatch generated or run.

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

### 3.1 Source-level constraint

The current c10s_functional_history.py implementation has:
- Source = Literal["D2", "G_A", "G_M", "TRAJECTORY"];
- trajectory axes D2 and G_A;
- _apply_rules() selects one source family for each materialized history;
- the D2 generator evaluates D2-stage rules and D2-axis trajectory rules;
- the g_A generator evaluates G_A/G_M rules and G_A-axis trajectory rules.

Therefore adding only a new Z_T source to the existing single-source selection would omit common D2-stage rules. Reusing the g_A source would mislabel the intervention identity. Reusing the D2 source with a fake D2-Z treatment would contaminate the direct assignment identity.

### 3.2 Decision: explicit composite mechanism

Add a distinct direct-Z_T EventHistory generation path whose rule selection is explicitly composite:

1. **Common D2-stage rules:** apply the declared D2 rules using one exact D2 potential-stage record selected and frozen as part of the shared baseline/background DGP. The same D2 stage identity and field values are used in both direct-Z_T potential arms for a paired cluster/history. This preserves existing D2 background mechanisms, including any declared package-to-admission interruption rule, as common competing mechanisms.
2. **Direct-Z_T trajectory rules:** apply only TRAJECTORY rules explicitly declared with trajectory_axis="Z_T", using the exact direct-Z_T trajectory potential for that cluster, service unit and target.
3. **Excluded source families:** do not apply G_A or G_M rules in the primary direct-Z_T mechanism unless a separate governed design explicitly introduces them as common background factors. No G_A identity or historical theta_A assignment/potential key may enter the direct treatment path.
4. **No assignment shortcut:** no rule may set ENABLED or admission directly from Z_T, K7, P_tau, T_acc or Reach. Direct Z_T may affect functional state only through a declared trajectory-triggered event, followed by the existing module/controller operational process.
5. **Same initial state and exogenous processes:** initial FunctionalState, ENABLED process, service request process, admission policy, D2 background stage and common exogenous draws are paired across the two potential arms.
6. **Downstream realization remains stochastic:** the direct trajectory may result in no selection, partial execution, failure, timeout, rollback or success. Accessibility does not imply an attempt, installation, activation or compliant B1 state.

This requires a dedicated composite rule-selection path, not a change to the meaning of the existing D2 or g_A source families.

### 3.3 Event ordering and conflicts

All selected rules continue to use the canonical event ordering (event_time, suborder, rule_id). For any pair of rules that can write the same FunctionalState field at the same event time:
- an explicit suborder is mandatory;
- the ordering must be identical across paired potential arms;
- any arm-specific event ordering must arise from a declared trajectory event, not from treatment label;
- conflicting writes without an explicit order fail closed.

The current deterministic rule_id tie-breaker is not sufficient scientific justification for competing same-time writes. The implementation must validate the conflict contract before materializing EventHistory.

### 3.4 D2 background mechanism treatment

A D2 rule such as D2-PACKAGE-DIRECTLY-INTERRUPTS-ADMISSION, if retained in the frozen DGP, is a common background/competing mechanism:
- its source D2 potential stage is identical in both direct-Z_T arms;
- its event and outcome are retained in both arms;
- it is not caused by Z_T and cannot be relabelled as a direct-Z_T effect;
- its interaction with a later or earlier Z_T-trajectory rule is explicit in the frozen event ordering.

If the rule's triggering D2 stage differs between the direct potential arms, then the supposed common D2 background is not invariant and the arm-difference gate must reject the isolated direct-accessibility design unless that difference is explicitly part of a separately named intervention package. Do not silently drop the D2 rule simply to obtain a larger or cleaner positive effect.

## 4. Direct-Z_T potential and EventHistory identity

Every composite EventHistory must bind:
- direct experiment/design/intervention version;
- interference-cluster ID and member service-unit IDs;
- direct potential arm z_T,c;
- baseline history and initial FunctionalState identity;
- common D2 background-stage identity/digest;
- exact direct-Z_T trajectory identity per service unit/target;
- common-randomness certificate and stream version;
- selected rule-set version and deterministic event ordering;
- EventHistory and B1/V_CONT rule versions.

The paired-arm validator must verify that the D2 background stage, initial state, ENABLED/request processes, rule definitions, event support and all other common inputs are identical. Only direct-Z_T structural entitlement and downstream consequences permitted by the frozen mechanism may differ.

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

**Next gate:** perform a read-only contract reconciliation against the field dictionary, two-arm manifest and assignment/estimator contract; identify exact fields that need to be added or corrected, and produce one consolidated implementation plan. Do not implement or execute without separate explicit authorization.

## 8. Governance boundary

Research-branch design artifact only. No main/RMA/Matrix/traceability/STATUS/Decision Record write. No code, tests, fixtures, DGP/data, calibration, assignments, roster or workflow dispatch created or run. General C10 execution authorization remains NONE; the historical theta_A exception does not apply to direct-Z_T.
