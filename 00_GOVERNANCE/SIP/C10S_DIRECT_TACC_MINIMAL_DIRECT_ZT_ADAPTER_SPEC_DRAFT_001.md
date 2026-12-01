# C10-S — Minimal Direct-Z_T Adapter Specification (Draft 001)

**Status:** DESIGN ONLY — NOT FROZEN; NOT APPROVED FOR IMPLEMENTATION OR EXECUTION  
**Date:** 2026-12-01  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Scientific status:** C09 = PASS — bounded empirical causal support; C10 `ΔT_acc → ΔV` = OPEN  
**Scope:** minimum typed adapter from direct randomized structural intervention `Z_T` into existing TGCV structural, Reach, trajectory, EventHistory and B1/V_CONT machinery.  
**Execution:** no code, tests, fixtures, DGP/data, calibration, assignments, roster or workflow dispatch created or run.

## 1. Decision

Reuse the existing synthetic engines and the direct-g_A accessibility-to-V_CONT attribution bridge. Do not build a parallel downstream experiment engine.

However, do **not** represent `Z_T` as a four-coordinate `g_A` vector, and do not call the current g_A-specific pipeline wrappers with fabricated vector identities. The direct intervention requires its own typed assignment and potential-world identities. Shared lower-level structural/Reach/trajectory algorithms may be reused through a narrow adapter or extracted shared functions, while all g_A-specific contracts remain unchanged.

The minimal delta is therefore:

1. new direct-`Z_T` intervention/evidence/potential types;
2. canonical `P_τ(S,C,L)` evaluator and derived `T_acc) membership;
3. a typed structural-potential adapter that feeds the existing structural delta and Reach engines without a g_A alias;
4. a direct-`Z_T` trajectory/functional-history binding that reuses the existing downstream mechanisms;
5. a distinct `θ_T(q_X)` truth and observed-estimator boundary;
6. preservation and extension of the existing positive/negative/null/alternative-path attribution controls.

This document specifies interfaces and invariants only. It does not assert that the adapter is implemented.

## 2. Source surfaces inspected

The design is grounded in these existing files on this research branch:

- `c10s_synthetic_components.py`: `D2StructuralGenerationConfig`, `generate_d2_structural_potential_pairs`, `evaluate_d2_structural_deltas`, `D2ReachGenerationConfig`, `evaluate_factorial_structural_reachability`, `D2TrajectoryGenerationConfig`, `evaluate_d2_potential_trajectories`, structural and Reach engines, EventHistory and B1/V_CONT components.
- `c10s_accessibility_evidence_bundle.py`: cache-backed g_A structural/Reach/trajectory evidence bundle.
- `c10s_accessibility_value_bridge.py`: oracle-side accessibility-specific attribution adjudicator.
- `c10s_functional_history.py`: explicit trajectory-to-FunctionalState rules and EventHistory materialization.
- `theta_a_calibration_dgp.py`: positive, negative, null and alternative-path mechanism fixtures.
- `test_c10s_accessibility_value_bridge.py`: regression contracts for those outcomes and abstention cases.

These source surfaces are not a direct-`Z_T` implementation. Their g_A wrappers and existing test outcomes must not be relabelled as evidence for `Z_T`.

## 3. Typed interface boundary

### 3.1 New direct intervention identity

Introduce a direct-`Z_T` namespace, separate from D2-Z and g_A:

- `DirectZTDesignIdentity`
- `DirectZTUnitBaselineEvidence`
- `DirectZTArmEntitlementEvidence`
- `DirectZTPredicateEvidenceBundle`
- `DirectZTPotentialKey`
- `DirectZTPotentialRecord`
- `DirectZTAssignmentRecord`
- `DirectZTCommonRandomnessCertificate`

The authoritative detailed field and ownership contract remains the End-to-End Interface Specification. This adapter spec does not duplicate its field definitions.

A direct potential key must include the direct experiment identity, world/DGP identity, final randomization/interference unit, potential arm `z_T∈{0,1}), common-exogenous-coupling identity and structural/predicate rule versions. It must not include a g_A vector hash or use a D2 potential axis as a surrogate.

### 3.2 Predicate and accessibility result

The adapter consumes:
- the frozen candidate universe `U_τ={TAU-FOCAL}`;
- the frozen analytical level `L);
- baseline and arm-specific pre-attempt evidence;
- canonical deterministic binary `P_τ(S,C,L)∈{0,1});
- evidence-completeness status and provenance.

It derives:
`T_acc(z)={τ∈U_τ | P_τ(S(z),C(z),L)=1}`.

The adapter must not accept `T_acc` as a treatment input or copy `Z_T) directly into an accessibility flag. An unresolved evidence bundle is not a third truth value for `P_τ`; it blocks positive-support eligibility and causes fail-closed abstention. For a valid paired focal intervention, K1–K6 remain identical and established in both arms, while only the dedicated K7 claim entitlement changes as specified by the frozen design.

### 3.3 Typed structural potential

Create a new direct-`Z_T` structural potential record that binds:
- baseline and post structural snapshots;
- direct potential key and arm;
- exact candidate identity and derived `T_acc(z));
- `P_τ) evidence bundle digest;
- complete U/R/C/X component declarations;
- invariant non-focal structural atoms;
- evidence provenance and content digest.

The focal U/TRANSFORMATION atom for `TAU-FOCAL` is derived from the canonical predicate result. Other structural atoms are copied from the shared baseline or derived only from explicitly declared invariant rules. No downstream event (claim acceptance, attempt, receipt, install, activation, Reach, trajectory or V_CONT) may alter this atom retroactively.

### 3.4 Structural delta adapter

The existing `D2StructuralGenerationConfig` and `generate_d2_structural_potential_pairs` are D2-Z-specific: their source is `unit.d2_potentials.potentials_by_z[z]`, their snapshots carry a Z axis, and their focal U state is checked against D2 `A_f_post`. They must not be used by passing direct `Z_T) as D2-Z.

The existing `evaluate_d2_structural_deltas` does useful generic work through `TransformationalDeltaEngine`, but its wrapper enforces D2 world/unit/Z identity and checks the focal atom against D2 truth. The adapter should therefore:
- preserve the engine's delta semantics and identity/evidence validation;
- expose a direct-`Z_T` typed wrapper that validates the direct potential key and the paired baseline/post snapshots;
- avoid D2-specific assertions and avoid fabricating D2 potential records.

Implementation choice between a new thin wrapper and a carefully extracted shared snapshot/delta helper is deferred to the implementation review. Either choice must leave the existing D2 wrapper and outputs unchanged.

## 4. Reach adapter — reuse algorithm, not g_A identity

The existing `evaluate_factorial_structural_reachability` consumes `FactorialStructuralPotential` objects keyed by `(history_ref, vector_sha256, r_common_fingerprint)`. Those keys and validators are specific to g_A vector support and common-R certificates.

Do not construct fake vector hashes or map `Z_T) into one coordinate merely to call this function.

Instead, expose a direct-`Z_T` wrapper over the shared `StructuralReachabilityEngine` and shared snapshot/route construction logic. The wrapper must:
- consume the typed direct structural potential;
- build baseline/post Reach snapshots from the exact structural atoms and component completeness;
- use the frozen Reach config and transformation universe;
- preserve exhaustive/unknown semantics and exact target support;
- bind every output to direct design/unit/arm/common-R identity;
- reject incomplete structural support or mismatched identities.

A refactor to a shared pure helper is acceptable only if the existing g_A and D2 regression contracts remain unchanged. No g_A cache key or g_A-specific validator may become the direct-`Z_T` identity.

## 5. Trajectory adapter — preserve the existing reach/execution separation

The existing trajectory generator consumes `SyntheticWorldReachabilityContrast` with D2 unit × Z identity and derives route selection/execution from the frozen trajectory configuration.

A direct-`Z_T` adapter must preserve the same causal separation:
- Reach is a precondition/possibility state, not an executed action;
- route selection, execution and partial/failure outcomes remain stochastic or rule-driven downstream processes;
- the same exogenous process draws are coupled across the paired potential arms under the direct-`Z_T` common-randomness contract;
- direct assignment or accessibility must not guarantee route selection, successful execution, installation or activation.

The minimum implementation may extract the trajectory algorithm into a shared function that accepts typed Reach contrasts and typed potential keys. It must not change the D2 generator's public contract or seed semantics.

## 6. FunctionalHistory, EventHistory and B1/V_CONT

Reuse `c10s_functional_history.py` and the existing EventHistory/B1/V_CONT materializers. Add a direct-`Z_T` input adapter only where treatment/potential identity currently requires D2 or g_A.

Preserve these rules:
- the independent ENABLED/DISABLED service state and service-request process are common exogenous processes, not consequences of `Z_T);
- only explicit trajectory-triggered rules can alter the functional state;
- installation/configuration/activation are separate downstream events and are not forced by accessibility;
- runtime faults, stale state, timeout, fallback and recovery can yield non-compliant or unresolved states under pre-specified rules;
- the persistent B1 FunctionalState is updated only by a supported controller/operational event, never by `Z_T), `P_τ), `T_acc), Reach or trajectory alone;
- EventHistory and B1 adjudication remain blind to treatment identity and use the existing interval grid and frozen rule;
- `V_CONT` remains the bounded operationalization of the admission-continuity dimension of TGCV Value, not all Value.

Gate 154's scope limitation and the known B1 criterion-alignment risk must accompany all interpretation. The bridge must not manufacture B1 compliance from the package's intended contract.

## 7. Direct-Z_T attribution bridge

The existing `adjudicate_accessibility_to_vcont` is valuable but g_A/`theta_A)-bound. It reads:
- `g_a0` and `g_a1` policy histories;
- g_A structural mapping identities/vector indices;
- `theta_A) evaluator truth and its q_X contributions;
- g_A common-R linkage.

Do not call it with renamed direct-`Z_T` inputs or mutate its result identity. Preserve it as the historical g_A adjudicator.

Create a direct-`Z_T` sibling/adaptation that reuses its underlying attribution predicates, with direct typed inputs:
- direct paired structural potentials and `P_τ/T_acc) evidence;
- direct paired Reach and trajectory potentials;
- direct paired EventHistory/B1/V_CONT evaluator truth;
- direct q_X support and weights;
- direct common-randomness certificate;
- direct assignment/potential key identities.

The direct adjudicator should preserve the existing classification logic:
- accessibility changes and downstream mechanism path with positive `θ_T): bounded positive attribution within the synthetic DGP;
- accessibility/trajectory change with zero or adverse `θ_T): null/adverse, not positive;
- direct alternative path, support mismatch, missing evidence, common-R mismatch, non-target coordinate/material path change or truth binding failure: NOT IDENTIFIED / abstain.

The exact result labels and tolerance must be specified in a dedicated result contract before implementation. Do not reuse the field `theta_a_policy_contrast` for `θ_T).

## 8. Separate oracle truth from Analyzer estimation

The existing direct-g_A bridge is an evaluator-side adjudicator over reserved `theta_A) truth. It does not establish that an Analyzer can recover a causal estimate from observed evidence.

The direct-`Z_T` design must keep three outputs separate:
1. evaluator-only `θ_T_truth(q_X)), computed from paired potential outcomes;
2. Analyzer-side `θ_T_hat(q_X)), computed from the randomized observed arm and passive observation evidence;
3. operating-characteristic summaries across independently generated assignment replicates.

The Analyzer must not receive unobserved potential outcomes, `θ_T_truth), generator mechanisms, q_X truth weights or hidden random draws. The estimator and variance procedure must match the final approved assignment design. The existing bridge cannot substitute for this gate.

A design-level identifiability review must establish positivity/support, randomization unit and interference boundary, consistency, treatment-version definition, no unblocked direct path, observation sufficiency and the exact estimand before calibration/confirmatory execution is proposed.

## 9. Required adapter tests (not yet implemented or executed)

The minimum test contract is:

1. direct `Z_T) assignment identity is distinct from D2-Z and g_A;
2. no conversion of `Z_T) to a four-coordinate vector or reuse of historical theta_A keys/seeds;
3. canonical `P_τ) recomputes deterministically from the frozen K1–K7 evidence and L;
4. unresolved predicate evidence blocks support rather than becoming 0/1;
5. only K7 changes across valid paired arms; K1–K6 and all material non-accessibility fields are invariant;
6. `T_acc) is derived from `U_τ/P_τ), not copied from assignment;
7. the same typed direct structural potentials produce exact structural deltas with no D2-Z substitution;
8. Reach output is exactly bound to direct unit/arm/common-R identities and frozen target support;
9. Reach does not imply selection/execution; trajectory can be NOT_SELECTED, PARTIAL, FAILED or UNKNOWN;
10. common exogenous draws are paired across arms without coupling away the randomized treatment;
11. ENABLED and service-demand processes are independent of `Z_T);
12. no treatment/accessibility/Reach/trajectory shortcut writes a B1-compliant state;
13. EventHistory and B1 scorer remain unchanged and treatment-blind;
14. positive, negative, null and alternative-path cases preserve the existing bridge's logic;
15. direct q_X truth and `θ_T_truth) bind exactly to direct potential records;
16. Analyzer cannot access truth/unobserved potentials and can recover or correctly abstain on `θ_T_hat);
17. primary estimator/variance match the final assignment and interference design;
18. all missing support, material co-intervention, identity mismatch and incomplete observation paths fail closed.

These are proposed tests, not PASS results.

## 10. Implementation boundary and blockers

### Reuse without redesign
- `TransformationalDeltaEngine` semantics;
- `StructuralReachabilityEngine` semantics and route/predicate evaluation;
- trajectory selection/execution algorithm and its failure states;
- FunctionalHistory rule evaluation;
- EventHistory materialization;
- interval B1/V_CONT adjudication;
- positive/negative/null/alternative mechanism logic from the existing accessibility-to-V_CONT bridge.

### New minimal direct-Z_T work
- typed intervention, assignment, potential-key and common-R records;
- canonical K1–K7 evidence verifier and `P_τ) evaluator;
- direct structural-potential wrapper;
- direct Reach and trajectory wrappers or shared pure helper extraction;
- direct FunctionalHistory/bridge binding;
- direct `θ_T) truth contract and Analyzer-side estimator/measurement gate.

### Still OPEN before implementation
- final authoritative source and evidence constructors for K1–K7 and deployment-slot ownership/non-rivality;
- final L and source cutoffs;
- common-randomness algorithm for direct potential arms;
- final randomization/interference unit, assignment probabilities, q_X support/weights and estimator variance;
- direct observation/Analyzer point-recovery design;
- Layer B Need_preZ compatibility decision;
- exact result classification/tolerance contract.

## 11. Next gate

Conduct a narrow implementation feasibility review of the proposed shared-helper boundary:
- identify the exact reusable lower-level functions and the smallest extraction points;
- verify whether the current typed snapshot and Reach/trajectory records can carry a direct potential key without D2/g_A substitution;
- decide whether the direct adapter can be added without modifying frozen D2/g_A behavior;
- return a bounded file-by-file implementation plan and list any semantic incompatibility that requires a governance decision.

Do not implement until the user explicitly authorizes implementation. Do not execute tests, generate data, calibrate, assign treatment, create rosters or dispatch workflows without separate explicit authorization. A later scientific run requires protocol freeze and explicit scientific-execution authorization.

## 12. Governance boundary

- Research-branch design artifact only; no main/RMA/Matrix/traceability/STATUS/Decision Record write.
- No code, tests, fixtures, DGP/data, calibration, assignments, roster or workflow dispatch created or run.
- Existing D2, g_A, theta_A identities and historical records remain unchanged.
- C09 remains PASS at bounded empirical causal-support level; C10 `ΔT_acc → ΔV` remains OPEN.
