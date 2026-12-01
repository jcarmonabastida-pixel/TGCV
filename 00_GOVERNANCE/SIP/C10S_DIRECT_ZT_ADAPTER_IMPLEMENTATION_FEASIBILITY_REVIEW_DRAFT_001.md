# C10-S — Direct-Z_T Adapter Implementation Feasibility Review (Draft 001)

**Status:** READ-ONLY SOURCE REVIEW / DESIGN RECOMMENDATION — NOT IMPLEMENTED, NOT FROZEN  
**Date:** 2026-12-01  
**Branch:** research/c10-s-accessibility-value-prototype  
**Scope:** exact code compatibility and minimum file-by-file implementation boundary for direct randomized Z_T.  
**Execution:** no code, tests, fixtures, DGP/data, calibration, assignments, roster or workflow dispatch created or run.

## 1. Finding

The adapter is feasible, but not by simply wrapping the current public D2/g_A functions. Their input and output contracts are explicitly tied to D2-Z or g_A potential identities.

The lowest-risk path is:
1. Introduce a direct-Z_T typed potential/identity layer.
2. Make the shared snapshot/delta contracts accept a distinct Z_T axis without changing D2/g_A wrapper contracts.
3. Reuse the existing structural delta and Reachability engines.
4. Extract the trajectory algorithm into an axis-neutral helper and preserve the D2 wrapper as a compatibility adapter.
5. Extend FunctionalHistory with a direct-Z_T trajectory source and an explicit composite rule path so invariant D2 events are retained in both arms.
6. Create a direct-Z_T oracle/Analyzer bridge with separate θ_T identity, retaining the existing g_A bridge unchanged.

**Critical additional finding:** the current FunctionalHistory generator selects one source family per materialized history. A direct-Z_T history must preserve common D2 functional rules and also consume the direct-Z_T trajectory. A naïve new Z_T source would otherwise omit the invariant D2 path from both arms. This must be resolved explicitly.

## 2. Exact compatibility findings

### 2.1 Structural snapshots and delta engine

In c10s_synthetic_components.py:
- TransformationalStateSnapshot.potential_axis is currently Literal["Z", "G_A"].
- TransformationalDelta.potential_axis has the same two-axis literal.
- StructuralSnapshot.potential_axis is currently Literal["Z", "G_A"].
- TransformationalDeltaEngine.evaluate() compares exact potential-axis identity and diffs baseline/post snapshots generically.
- evaluate_d2_structural_deltas() is explicitly D2-specific: it requires the complete world unit × Z roster, checks the D2 stage and A_f*, and rejects snapshots not on axis Z.
- generate_d2_structural_potential_pairs() reads unit.d2_potentials.potentials_by_z[z] and constructs the focal U atom from D2 A_f*. It is not reusable as a direct-Z_T generator.

**Recommendation:** add a third explicit axis Z_T to the shared snapshot/delta data contracts, with validation requiring potential_z∈{0,1} and no factorial label. Keep the D2 generator/evaluator unchanged and continue to require axis Z. Add a direct-Z_T typed pair/evaluator that invokes TransformationalDeltaEngine directly, binding the direct design/potential key and evidence bundle.

This is safer than pretending Z_T is D2-Z or weakening the D2 wrapper's axis check.

### 2.2 Reach

- StructuralReachabilityEngine.evaluate() consumes a StructuralSnapshot and frozen routes/configuration; its route predicate logic is not intrinsically D2- or g_A-specific.
- evaluate_factorial_structural_reachability() is g_A-specific. It requires FactorialStructuralPotential and keys (history_ref, vector_sha256, r_common_fingerprint). Do not call it with fabricated direct-Z_T vector hashes.
- D2ReachGenerationConfig contains route catalogue, target universe, completeness and search rules. Its name is D2-specific, but its route-evaluation fields can be reused as a frozen route configuration if a generic alias/type is introduced without changing current semantics.

**Recommendation:** add a direct-Z_T Reach wrapper that constructs baseline/post StructuralSnapshot objects on axis Z_T and calls StructuralReachabilityEngine.evaluate() directly. Create direct-Z_T Reach records keyed by direct design/unit/arm/common-R identity. Do not reuse FactorialReachPotential or the g_A evaluator.

### 2.3 Trajectory

- D2PotentialTrajectory and D2PotentialReachContrast explicitly contain z and validate D2 potential identity.
- SyntheticWorldReachabilityContrast.validate() requires every world unit × D2-Z potential.
- evaluate_d2_potential_trajectories() correctly separates Reach, route selection, execution and trajectory outcome, and uses deterministic common draws via _dgp_uniform(). But its input/output and roster are D2-Z-specific.

**Recommendation:** extract route-selection/execution calculation into one axis-neutral pure helper accepting a typed potential key, Reach result, route catalogue and frozen trajectory configuration. Keep evaluate_d2_potential_trajectories() as a compatibility wrapper producing existing D2 records. Add a direct-Z_T wrapper producing new direct records. Use a distinct randomization namespace/salt for the direct experiment, while coupling the same exogenous unit/route/selection/execution draws across each unit's paired potential arms. Never reuse historical theta_A seeds or identity banks.

Do not duplicate the route-selection/execution algorithm in a second implementation.

### 2.4 FunctionalHistory and EventHistory — critical additional gap

In c10s_functional_history.py:
- Source is currently Literal["D2", "G_A", "G_M", "TRAJECTORY"].
- FunctionalHistoryRule.trajectory_axis is currently Literal["D2", "G_A"].
- _apply_rules() chooses one source family for each materialized history. A D2 history selects D2 and D2-axis trajectory rules; a g_A history selects g_A/G_M and g_A-axis trajectory rules.
- generate_d2_event_history_potentials() requires D2 unit × Z histories and D2 trajectories.
- generate_g_a_event_history_potentials() requires g_A policy vectors, common-R certificates and g_A trajectory identities.

A naïve generate_direct_zt_event_history_potentials() using only source Z_T would fail to apply the existing D2 functional rule D2-PACKAGE-DIRECTLY-INTERRUPTS-ADMISSION to the direct-Z_T worlds. That path is a common DGP mechanism and must remain common/invariant across both direct treatment arms if included in the frozen DGP.

**Recommendation:** add Z_T as a trajectory axis and a dedicated direct-Z_T EventHistory generator, but do not overload the current single-source selection. Introduce an explicit composite mechanism input/rule selector for direct histories:
- Include declared invariant D2-stage rules in both direct arms using the same D2 potential stage/common DGP state.
- Include direct-Z_T-axis trajectory rules keyed to the exact direct trajectory potential.
- Exclude g_A/G_M rules unless independently part of the frozen direct DGP.
- Disallow a direct Z_T → ENABLED/admission rule in the primary pathway; retain such a direct route only as an explicit alternative-path negative control.

The resulting EventHistory must bind direct design/unit/arm identity and retain treatment-blind B1 adjudication. This extension must not change existing D2/g_A generator outputs.

This composite rule contract is a design prerequisite, not a cosmetic adapter detail.

### 2.5 Existing accessibility-to-V_CONT bridge

- c10s_accessibility_value_bridge.py is bound to g_A policy fingerprints, mapping vector indices, g_A common-R identity and reserved theta_A truth.
- c10s_accessibility_evidence_bundle.py is cache-backed and g_A-keyed.
- The bridge has useful positive, negative, null and alternative-direct-path adjudication logic, but it is not a direct-Z_T estimator or adjudicator.

**Recommendation:** preserve both files unchanged. Extract only genuinely axis-neutral predicates into a shared helper if this can be done without changing the existing result contract; otherwise implement a direct-Z_T sibling that consumes typed direct records and mirrors the same fail-closed classification rules. Never relabel theta_A fields as theta_T.

### 2.6 Analyzer / estimator

The current bridge is an oracle-side evaluator truth adjudicator. It does not establish Analyzer point recovery from randomized observed outcomes.

A separate direct-Z_T estimator contract is required. It must bind actual assignment probability, final randomization/interference unit, q_X support/weights, observation/missingness rules and variance estimator. Analyzer inputs must exclude evaluator truth, unobserved potential outcomes, hidden DGP mechanisms and hidden random draws.

## 3. File-by-file minimum change plan

| File | Proposed change | Preserve |
|---|---|---|
| c10s_synthetic_components.py | Add Z_T axis to shared snapshot/delta contracts; extract trajectory algorithm helper; add direct typed Reach/trajectory records or shared protocols | Existing D2/g_A public wrappers, seeds, identities and result hashes |
| New c10s_direct_zt_pipeline.py | K1–K7 evidence verification, canonical Pτ, derived T_acc, direct potential keys/records, structural delta and Reach adapters, direct trajectory wrapper | No g_A aliases, no D2-Z substitution |
| c10s_functional_history.py | Add direct trajectory axis and composite D2-common + Z_T-trajectory EventHistory generator | Existing D2/g_A generation semantics and outputs |
| New c10s_direct_zt_accessibility_value_bridge.py | Direct oracle-side attribution adjudication using θ_T, paired direct records and q_X support | Existing g_A bridge contract |
| New c10s_direct_zt_estimator.py | Observed-data estimator, variance and Analyzer boundary | No access to truth/potential worlds |
| New direct_zt_calibration_dgp.py | Reuse base world/DGP fixtures where valid; build positive/negative/null/alternative direct-Z_T scenarios | Do not mutate historical theta_A fixtures/banks |
| New test_c10s_direct_zt_*.py | Unit, integration, invariance, positive/negative/null/alternative and Analyzer isolation tests | Existing suites remain green without changed expectations |
| .github/workflows/c10-s-focal-harness-tests.yml | Add new test modules after code review and workflow authorization | No workflow dispatch during design; no scientific data execution |

This is a proposed plan, not an implementation or authorization.

## 4. Design decisions that must be resolved before coding

1. **Potential identity:** freeze the final randomization/interference unit and whether a shared deployment slot requires cluster assignment. The direct key must represent the true assignment unit, not simply current world.units identity.
2. **Common DGP mechanisms:** decide whether the existing D2 package-to-admission rule remains in the direct DGP. If retained, it must be identical and coupled across Z_T arms; its interactions with the Z_T trajectory rule must be specified.
3. **Common random numbers:** define which draws are coupled across direct potential arms and which are allowed to depend on changed Reach. Preserve assignment randomness separately from potential-outcome coupling.
4. **K1–K7 evidence:** identify canonical constructors and evidence source fields; only K7 may vary in the isolated slot-entitlement intervention, and no resource/permission/priority/capacity changes may be smuggled into it.
5. **Estimator:** freeze assignment probability, q_X support, positivity, interference, observation and variance contract before any calibration/confirmatory run.
6. **Value interpretation:** keep V_CONT as the operationalization of the admission-continuity dimension of TGCV Value, subject to Gate 154's scope limits and the B1 criterion-alignment risk.

## 5. Recommended next operation

Before implementation, perform one focused semantic closure of the **composite direct-Z_T FunctionalHistory contract** and the **randomization/interference unit**. These two decisions determine whether downstream EventHistory is a valid paired potential outcome and whether the direct intervention is truly isolated. After that, the file-by-file implementation can proceed as one bounded branch change.

## 6. Governance and execution boundary

- Research branch only; no main/RMA/Matrix/traceability/STATUS/Decision Record write.
- No implementation, tests, fixture generation, DGP generation, calibration, assignment, roster creation or workflow dispatch.
- The bootstrap canonical state currently says general C10 execution authorization is none; its specific theta_A exception does not authorize direct-Z_T work.
- C09 remains PASS — bounded empirical causal support. C10 ΔT_acc → ΔV remains OPEN.
