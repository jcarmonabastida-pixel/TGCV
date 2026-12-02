# C10-S — Direct-Z_T Adapter Implementation Feasibility Review (Draft 001)

**Status:** POST-IMPLEMENTATION READINESS RECONCILIATION — TECHNICAL CONTRACT SUITE PASS; DEC-C10-105 ACCEPTED / SCIENTIFIC PREFLIGHT OPEN  
**Date:** 2026-12-01  
**Branch:** research/c10-s-accessibility-value-prototype  
**Scope:** exact code compatibility and minimum file-by-file implementation boundary for direct randomized Z_T.  
**Historical baseline:** the initial source review preceded implementation. The subsequent implementation and technical-validation state is recorded in §§7.5 and 10; the integrated readiness disposition is now recorded in §11.

## 1. Finding

The adapter is feasible, but not by simply wrapping the current public D2/g_A functions. Their input and output contracts are explicitly tied to D2-Z or g_A potential identities.

The lowest-risk path is:
1. Introduce a direct-Z_T typed potential/identity layer.
2. Make the shared snapshot/delta contracts accept a distinct Z_T axis without changing D2/g_A wrapper contracts.
3. Reuse the existing structural delta and Reachability engines.
4. Extract the trajectory algorithm into an axis-neutral helper and preserve the D2 wrapper as a compatibility adapter.
5. Extend FunctionalHistory with a direct-Z_T deployment/controller source and an explicit composite rule path so invariant D2 events are retained in both arms; keep trajectory potentials upstream of FunctionalState writes.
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


## 7. Post-closure consolidated implementation plan

The randomization-unit and EventHistory semantic closure is recorded in `C10S_DIRECT_ZT_RANDOMIZATION_UNIT_AND_COMPOSITE_EVENTHISTORY_SEMANTIC_CLOSURE_DRAFT_001.md`. Its proposed contract has been reconciled by addenda to:
- `C10S_DIRECT_TACC_FIELD_DICTIONARY_AND_DIRECT_ZT_INTERFACE_MAP_DRAFT_001.md`;
- `C10S_DIRECT_TACC_TWO_ARM_STRUCTURAL_MANIFEST_AND_IDENTIFICATION_GATE_DRAFT_001.md`;
- `C10S_DIRECT_TACC_ASSIGNMENT_AND_POTENTIAL_OUTCOME_CONTRACT_DRAFT_001.md`.

These addenda distinguish the service-unit outcome/target-mass level from the deployment-opportunity cluster assignment level. They are design reconciliation, not frozen schema.

### 7.1 Remaining pre-implementation design conditions

The code path is now bounded, but these conditions remain unresolved and must be specified before implementation can be considered scientifically complete:

1. evidence-backed construction of cluster membership and proof of no cross-cluster interference;
2. final cluster randomization scheme, p_c, stratification, cluster count, q_X aggregation and variance estimator;
3. exact common D2 background-stage identity and the declared D2 rule subset retained in the direct-Z_T DGP;
4. direct-Z_T trajectory record schema, common-randomness coupling and independent stream namespace;
5. exact composite rule set, event times/suborders and same-time conflicting-write validation;
6. K1–K7 source constructors, evidence cutoffs, token-scope verifier and canonical P_tau result contract;
7. observation/missingness model and Analyzer-side theta_T point-recovery/abstention criteria;
8. the independent Need_preZ Layer B value-relevance specification.

No code should be written to guess these fields or silently resolve these design choices.

### 7.2 Ordered implementation sequence, if separately authorized

**Step A — Shared types and axis-neutral kernels**  
File: `03_EXPERIMENTS/C10-S/harness/c10s_synthetic_components.py`
- add a distinct `Z_T` potential axis to the shared structural snapshot/delta types and validators;
- preserve D2 axis-Z and g_A axis-vector public contracts and outputs;
- extract the trajectory selection/execution algorithm into a pure helper with typed potential identity;
- retain the current D2 trajectory generator as a compatibility wrapper;
- add direct-Z_T-specific structural, Reach and trajectory records without D2/g_A key aliases.

**Step B — Direct structural/accessibility pipeline**  
New file: `03_EXPERIMENTS/C10-S/harness/c10s_direct_zt_pipeline.py`
- typed cluster assignment, potential-arm and common-R identities;
- evidence-backed K1–K7 verifier and canonical deterministic binary P_tau evaluator;
- derived U_tau/P_tau → T_acc membership;
- direct structural-potential construction and delta evaluation;
- direct Reach wrapper over the shared StructuralReachabilityEngine;
- direct trajectory wrapper over the extracted common helper;
- fail-closed cluster, arm-diff, evidence, support and identity validation.

**Step C — Composite EventHistory**  
File: `03_EXPERIMENTS/C10-S/harness/c10s_functional_history.py`
- extend trajectory-axis validation with `Z_T`;
- add a separate direct-Z_T EventHistory generator;
- select common D2-stage rules plus downstream DEPLOYMENT controller-output rules in one explicit composite path;
- bind the exact trajectory potential into a downstream deployment-realization record, not a state-writing trajectory rule;
- bind the common claim schedule/actual attempt, cluster-shared install/configuration/activation/controller state and per-unit ENABLED input evidence;
- verify the controller's ENABLED input against the common D2 process at the scheduled read time;
- require explicit suborder for same-time ENABLED/controller writes;
- exclude G_A/G_M/TRAJECTORY rules from the primary direct EventHistory path;
- leave existing D2 and g_A generators unchanged.

**Step D — Direct attribution and estimator boundaries**  
New files:
- `03_EXPERIMENTS/C10-S/harness/c10s_direct_zt_accessibility_value_bridge.py`;
- `03_EXPERIMENTS/C10-S/harness/c10s_direct_zt_estimator.py`;
- `03_EXPERIMENTS/C10-S/harness/c10s_direct_zt_qx_weighting.py`.

The oracle bridge consumes paired direct-Z_T structural/P_tau/T_acc, Reach, trajectory, deployment/controller realization, EventHistory and V_CONT truth and returns bounded positive/adverse/null/NOT_IDENTIFIED classifications. The restricted q_X weighting component adjudicates observed EventHistory and emits only a q_X-weighted observed mass per cluster. The HT accumulator consumes only realized cluster assignment, p_c and that cluster mass; it must not receive individual q_X weights, evaluator truth, unassigned potential outcomes, hidden DGP mechanisms or common random draws. Variance remains pending the frozen cluster randomization design.

**Step E — Direct DGP fixtures and tests**  
New files:
- `03_EXPERIMENTS/C10-S/harness/direct_zt_calibration_dgp.py`;
- `03_EXPERIMENTS/C10-S/harness/test_c10s_direct_zt_*.py`.

Build direct-Z_T positive, negative, null and alternative-path fixtures under new identities, reusing only compatible baseline world components. Test structural first stage, cluster isolation, arm invariance, composite EventHistory, downstream failure possibilities, B1 treatment blindness, q_X/cluster estimator correctness, Analyzer information firewall and abstention. Do not reuse the historical theta_A assignment bank or seeds.

**Step F — Workflow integration after code review**  
File: `.github/workflows/c10-s-focal-harness-tests.yml`.
Add the direct-Z_T test modules only after implementation review and explicit authorization for technical validation. GitHub Actions remains the preferred execution environment under the main governance README. Workflow inclusion is not dispatch authorization; only an explicitly authorized technical contract-validation run may execute this suite. No scientific execution or confirmatory dispatch is authorized.

### 7.3 Preservation gate

Before any implementation can be accepted, regression evidence must show:
- unchanged D2 and g_A public contracts, outputs and historical identities;
- no direct-Z_T potential key or assignment converted into D2-Z or g_A;
- exact paired common D2 stage and exogenous processes;
- direct-Z_T trajectory effects only through the declared composite EventHistory mechanism;
- no assignment/P_tau/T_acc/Reach shortcut into B1;
- V_CONT continues to operationalize only the admission-continuity dimension of TGCV Value;
- `theta_T(q_X)` remains distinct from `theta_A` and from any package-effect estimand.

### 7.4 Authorization boundary

Implementation was explicitly authorized and has started on the research branch. Source code and technical contract tests have been added and validated; this does not authorize scientific DGP/data generation, calibration, assignment, roster creation or confirmatory workflow dispatch. Scientific execution still requires protocol freeze and a separate explicit authorization.


## 7.5 Implementation progress — 2026-12-01

The user explicitly authorized implementation on `research/c10-s-accessibility-value-prototype`. The following bounded components are now implemented:

1. **Typed direct-Z_T trajectory identity:** trajectory potentials carry the exact R_common fingerprint, cluster-membership digest, cluster-roster SHA-256 and deterministic direct potential ID; the existing D2/g_A wrappers remain separate.
2. **Downstream deployment realization contract:** typed records distinguish the common scheduled request/actual attempt from arm-specific K7 claim acceptance, installation, configuration, activation and controller operation. The paired validator rejects an assignment-dependent attempt process.
3. **Controller/ENABLED contract:** each deployment potential retains the pre-specified controller read time and the independent ENABLED input with evidence reference and SHA-256. Paired arms must share this input. EventHistory derives the state from common D2 rules and rejects mismatches. Only an actual controller output may update admission; trajectory status cannot.
4. **Composite EventHistory:** common D2 rules plus downstream DEPLOYMENT controller-output rules; legacy D2/g_A generation remains separate. Cluster members share one claim/install/configuration/activation/controller-operational outcome while retaining per-unit controller output events.
5. **K1–K7 evidence retention:** direct accessibility results now preserve each condition leaf and its evidence digest. The pair validator requires byte-identical K1–K6 evidence and the isolated K7 transition 0→1 for the exact pre-existing opportunity and owner recorded in the cluster roster.
6. **Evaluator-only Value truth:** `c10s_direct_zt_value_bridge.py` computes `theta_T(q_X)` from paired B1/EventHistory outcomes over the complete q_X support, validates the exact cluster roster and membership-bearing EventHistory identities, aggregates at the interference-cluster level and explicitly identifies V_CONT as the admission-continuity dimension of TGCV Value.
7. **Oracle attribution adjudicator:** checks the structural first stage, absence of direct assignment/trajectory shortcuts, common D2 background, attempt invariance and controller/EventHistory linkage. Reach and trajectory changes remain diagnostics, not a mediation estimate.
8. **Observed-data boundary:** `c10s_direct_zt_qx_weighting.py` selects only the assigned potential arm, projects it through the passive interval S3 kernel and computes one restricted q_X-weighted observed V_CONT mass per cluster. The point-estimation path accepts only `IDEAL_PERFECT_COMPLETE`; `IMPERFECT_UNCALIBRATED` forces abstention. The HT input carries monitor/kernel/grid provenance. `c10s_direct_zt_estimator.py` receives only that mass and the observed cluster assignment; variance remains explicitly unspecified pending the frozen randomization design.

9. **Evidence-backed cluster roster:** `DirectZTClusterRosterManifest` partitions the exact q_X service-unit universe, binds each pre-existing opportunity to one cluster, requires resource/membership/opportunity evidence, a cross-cluster isolation verification record and singleton non-rivality evidence. The randomization API rejects a bare unit-to-cluster map and requires the roster digest.
10. **Cluster assignment primitive:** `DirectZTRandomizationConfig` and `generate_direct_zt_cluster_assignments` implement deterministic independent-Bernoulli cluster assignment with explicit (p_c), stratum labels, a precommitted seed, a domain-separated `R_assign` namespace and assignment fingerprints. The assignment record retains the seed commitment, cluster-roster digest and cluster-membership digest.
11. **Roster-bound causal identity:** `build_direct_zt_potential_key` binds each potential to the exact cluster membership and q_X roster. K7 entitlement must identify the same pre-existing opportunity and owner as the roster. Structural, Reach, trajectory, deployment, EventHistory and evaluator-only Value truth identities carry the membership/roster binding end to end.

12. **Integrated causal-chain contract:** `test_c10s_direct_zt_end_to_end.py` now composes the existing components from paired K1-K7 / P_tau evaluation through ΔT_acc, the structural Reach snapshot, trajectory, cluster-shared deployment/controller, composite EventHistory, B1/V_CONT truth and the attribution bridge. It exercises positive, no-attempt/null, adverse-controller and alternative-direct-path cases. The positive case also traverses assigned-arm S3 projection, q_X weighting and the observed HT input boundary. This is a deterministic software-contract fixture, not a confirmatory experiment.
13. **Reach snapshot identity repair:** `DirectZTReachPotential` retains the exact `StructuralSnapshot` used by the Reach engine. The attribution bridge validates that snapshot against the potential key and checks that its accessible transformation membership exactly matches the corresponding P_tau-derived T_acc. This removes the prior invalid attempt to validate Reach against the distinct `TransformationalStateSnapshot`.
14. **Mandatory evidence verification at the assignment entry point:** `generate_direct_zt_cluster_assignments` now calls `verify_direct_zt_roster_isolation` before validating the randomization config or materializing any assignment. A roster's declared `ESTABLISHED` flag is no longer sufficient. The verifier loads the referenced raw evidence bytes, recomputes SHA-256, checks the versioned schema, trusted issuer/type, an injected external-authentication callback, issue/expiry times, exact cluster membership, exact pre-existing opportunity and exclusive owner, singleton non-rivality/no-spillover evidence, q_X support digest, resource-allocation manifest digest, exact cluster set, and non-overlap of declared mutable/rival resources. Any missing, altered, unauthenticated, stale, mis-scoped or conflicting evidence raises `ContractError` before the first assignment. Synthetic-only fixture helpers are isolated in `c10s_direct_zt_isolation_test_support.py`; they do not supply a production trust anchor.

15. **Cryptographic issuer authentication:** the previous injectable boolean authentication callback has been removed. Every isolation evidence document must now contain a canonical-JSON HMAC-SHA256 signature over the complete evidence payload (excluding the signature field). The verifier requires an issuer-specific secret key supplied separately through the trusted keyring, checks canonical serialization, signature format, minimum key length and constant-time HMAC comparison, in addition to the independent raw-document SHA-256 digest. The test suite verifies valid signatures, wrong-key rejection, missing-signature rejection and non-canonical-document rejection. The fixed key in the test helper is explicitly test-only; no production secret is embedded in the code or repository. HMAC is a symmetric trust model: it is appropriate only where issuer and verifier share a controlled secret. If evidence is to be issued by independently administered external parties, an asymmetric signature scheme and public-key trust registry will be required.

The integrated GitHub Actions contract suite passed **417 tests** in both primary and replay materializations (run [46707143114](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/46707143114), source commit `a6ca7a944e19e8a5ad3dc644e59e2509c10c9e57`). Both primary and replay logs independently report 417 tests and `OK`. Both materializations executed the same 24-module allowlist, and the execution manifest records the exact same module list and hashes the direct-Z_T assignment entry point and its tests. This is technical contract validation only. The theta_A confirmatory workflow triggered by the branch push registered but skipped the historical-record verification and experiment jobs; the read-only technical-validation workflow also skipped its preflight. No theta_A or direct-Z_T scientific execution was performed.

### Remaining before scientific protocol freeze

- Configure the production issuer keyring through a trusted secret/configuration channel, with explicit issuer/key identity, rotation and revocation policy. The present HMAC implementation proves possession of a shared issuer secret; the test key is fixture-only. No production key has been provisioned and no production evidence has been signed.
- Populate and independently verify the actual deployment-opportunity cluster roster and its evidence sources. The substantive truth of claims still depends on the issuer's authority and evidence-generation process; cryptographic authenticity alone does not prove that a claim is factually true. The end-to-end roster remains synthetic fixture data, not the experiment roster.
- Freeze the actual cluster randomization design, (p_c), strata, cluster count, replicate count and seed-commitment procedure. The implemented independent-Bernoulli generator is a primitive, not a frozen experiment design.
- Validate the S3 measurement model beyond the ideal/complete fixture. Imperfect uncalibrated measurement correctly abstains; it does not yet support point estimation.
- Freeze Analyzer point-recovery/NOT_IDENTIFIED criteria and a variance estimator matched to the final cluster randomization.
- Complete the separate Need_preZ Layer B value-relevance specification, without filtering or adjusting the primary q_X estimator.

No experiment-level roster or confirmatory scientific assignment has been generated. Unit tests use synthetic fixtures to validate the assignment and observation interfaces; no confirmatory DGP/data generation, calibration or scientific workflow dispatch has been performed. C10 remains OPEN.


## 8. Post-implementation audit — actual sufficiency of cluster-isolation evidence

**Audit scope:** read-only comparison of the implemented verifier and its synthetic test support against the direct-Z_T randomization-unit contract, the deployment-slot material-path audit, and the synthetic/material dual-lane coverage audit. No roster, assignment, DGP world, calibration data or scientific outcome was generated.

### 8.1 What the current verifier does establish

The implementation verifies, for the supplied evidence bundle:

- raw-document SHA-256 integrity and canonical JSON;
- HMAC-SHA256 possession of an issuer-specific shared key, issuer/type allowlisting, and evidence validity interval;
- exact equality between the supplied cluster membership and the signed membership record;
- identity of the deployment opportunity and the asserted exclusive cluster owner;
- presence of singleton non-rivality/no-spillover claims where a cluster has one service unit;
- exact q_X service-unit support digest, declared resource-allocation digest and cluster-set binding;
- absence of overlap between the resource IDs declared in the membership/opportunity evidence for different clusters.

These are useful content-integrity, provenance and declared-resource-consistency checks. They are necessary controls, but they do not yet demonstrate that the underlying synthetic DGP is isolated between clusters.

### 8.2 Material limitation: the manifest is hashed, not materialized or recomputed

DirectZTInterferenceCluster and DirectZTClusterRosterManifest carry resource-manifest SHA-256 values, but the verifier receives no resource-allocation-manifest object or raw bytes. It compares digest strings across records; it does not recompute the digest from an actual manifest.

The resource_ids lists in the signed membership/opportunity documents are therefore the only resource inventory inspected. The verifier does not establish that those lists are exhaustive or derived from the DGP's actual resource-allocation state. The synthetic fixture helper creates these lists and signs them; it does not consume a resource manifest generated by the DGP.

Consequently, a shared resource omitted from the signed lists could remain undetected even when all signatures and hashes validate.

### 8.3 Material limitation: no DGP exposure/transmission graph is checked

The cross-cluster evidence is required to assert NO_CROSS_CLUSTER_INTERFERENCE and RESOURCE_ALLOCATION_INVARIANT, and is bound to the q_X digest, resource-manifest digest, service-unit set and cluster set. However, the verifier does not inspect:

- DGP nodes and edges or a complete dependency/exposure graph;
- transmission paths through shared mutable state, agents, queues, operators, channels or side effects;
- capacity, demand, contention, priority, scheduling or allocation rules;
- cross-unit potential-outcome invariance under other clusters' assignments;
- carryover, temporal windows, resets or cross-cluster state persistence.

Thus, the cross-cluster assertion is authenticated as an issuer statement, not independently recomputed from the DGP/harness representation. HMAC establishes possession of a shared secret; it does not establish the factual completeness of the signed inventory or graph.

### 8.4 Additional evidence-boundary limitations

- The opportunity record asserts PREEXISTING_OPPORTUNITY, but has no explicit creation/existence timestamp bound to the pre-randomization baseline. Issue/expiry validity is not proof that the opportunity existed before Z_T.
- Singleton evidence is bound to the cluster and service-unit membership and contains signed NON_RIVAL / NO_SPILLOVER claims, but it is not bound to a complete resource manifest or exposure graph.
- The verifier's ESTABLISHED return value must be interpreted narrowly as **authenticated and internally consistent supplied declarations**, not as demonstrated no-interference in the DGP or in a material system.
- The test helper's HMAC key is fixture-only. The current 417/417 primary/replay technical suite validates verifier mechanics and adversarial cases within these supplied declarations; it does not validate manifest completeness, graph closure or DGP-to-harness fidelity.

### 8.5 Disposition and minimum next implementation boundary

**Disposition: DECLARATION_INTEGRITY_PASS / DGP_ISOLATION_NOT_YET_DEMONSTRATED.** Do not treat the current verifier's ESTABLISHED result as sufficient evidence to authorize a scientific roster or to claim that between-cluster interference has been excluded.

The next bounded technical step is to make the verifier consume the actual versioned synthetic DGP resource/allocation manifest and exposure/transmission representation, rather than only their digest labels and signed claims. At minimum, the future contract must:

1. bind the exact world/DGP identity and version, q_X service-unit support, and complete resource/allocation manifest bytes;
2. recompute the manifest digest from canonical content and validate its declared coverage/completeness;
3. derive resource membership/ownership and detect shared mutable or rival resources across proposed clusters;
4. inspect the complete DGP dependency/exposure/transmission representation and detect cross-cluster paths or state channels;
5. bind the deployment opportunity to the pre-Z world state and verify its existence time precedes randomization;
6. derive or independently validate the cluster partition from those DGP artifacts, rather than accepting an issuer's no-interference claim as the sole basis;
7. add adversarial technical fixtures for omitted resources, omitted/cross-cluster edges, incomplete inventories, post-Z opportunity creation, and mismatched world/version bindings; and
8. keep all such fixtures synthetic and non-confirmatory, with the assignment entry point failing closed whenever manifest or graph coverage is incomplete.

This step may reuse the existing evidence verifier, roster types and assignment boundary, but must not silently reinterpret the current v1 evidence schema as proof of properties it does not inspect. Any schema/version extension must be explicit and must preserve the fixture-only/production-key separation.

The existing SyntheticWorldConfig / SyntheticWorldBuilder does not currently provide this direct-Z_T resource/exposure manifest: its c_resource and c_capacity fields are per-unit baseline attributes, not a cross-unit resource-allocation graph. The direct-Z_T cluster roster therefore remains a supplied technical fixture contract, not a DGP-derived cluster roster.

No real roster or scientific assignment is authorized or created by this audit. No scientific execution, calibration or confirmatory analysis is performed. C10 remains OPEN.

## 9. Historical reuse correction — cluster deployment generator exists; DGP graph source does not

A targeted source inspection was performed after §8 to avoid rebuilding an already implemented component.

### 9.1 Existing cluster-level deployment potential generator

03_EXPERIMENTS/C10-S/harness/c10s_direct_zt_pipeline.py already contains generate_direct_zt_deployment_cluster_potentials. It generates paired deployment potentials for every service unit and both direct-Z_T arms under one cluster-shared deployment opportunity. The common request/attempt draw is independent of Z_T; K7 changes only claim acceptance; installation, configuration, activation and controller operational outcomes are cluster-shared; controller error draws are service-unit-specific. It binds the exact cluster membership, roster digest, trajectory potentials, common-R identity and independent ENABLED evidence.

This generator is IMPLEMENTED as a technical primitive and covered by the existing direct-Z_T pipeline tests. It does not derive or validate cluster membership and must not be recreated.

### 9.2 Existing canonical graph and inventory contracts

The DGP-native graph representation is not an uncharted requirement. Reuse the existing contracts rather than introducing a parallel ontology:

- C10_S_UG_INVENTORY_REGISTER_TEMPLATE_DRAFT_001.md: typed NODE, EDGE, ROUTE, PREDICATE and SNAPSHOT records, identity/versioning, ownership, consumers, resource/permission links and coverage.
- C10_S_GRAPH_COVERAGE_AND_TRIVALENT_EVIDENCE_MATRIX_DRAFT_001.md: U_G candidate universe, resource predicate RES-τ2, shared/unknown routes, explicit coverage and evidence states; it warns that U_G is not exhaustive and that unknown routes remain possible.
- C10_S_SYSTEM_BOUNDARY_AND_GRAPH_GRANULARITY_CONTRACT_DRAFT_001.md: resource sharing, dependency closure, service boundaries, version scope and the rule that an unknown critical dependency prevents an independence claim.
- C10_S_PATH_PREDICATE_TEMPORAL_EVIDENCE_MATRIX_DRAFT_001.md §§8–9: resource reservation, demand, capacity, windows, sharing and evidence coverage; no resource sufficiency or non-interference is inferred from a Boolean availability flag.
- Gate 123 and Gate 124: the relevant evidence is synthetic DGP truth plus DGP-to-harness materialization fidelity; material B1/D2 fieldwork requirements remain a separate lane.

These are existing documentary contracts, not evidence that a complete DGP graph or materialized manifest already exists.

### 9.3 Exact code-level source gap

SyntheticWorldConfig and SyntheticWorldBuilder in c10s_synthetic_components.py currently materialize per-unit baseline Booleans such as c_resource and c_capacity. They do not materialize resource identities, ownership/allocation across service units, rivality/contending demand, deployment-opportunity ownership, or a cross-unit exposure/transmission graph. StructuralSnapshot.resources_exhaustive concerns completeness of the per-unit structural transformation catalog; it is not a substitute for a world-level cross-unit allocation/exposure graph.

The current isolation evidence verifier authenticates signed resource_ids lists and compares their declared digests, but it does not consume NODE/EDGE/ROUTE records or a graph emitted by SyntheticWorldBuilder. Its synthetic test-support helper creates those resource lists independently. Therefore the roster's partition is still supplied by the fixture rather than derived from DGP structure.

### 9.4 Minimum compatible implementation boundary

The next implementation must be an adapter/materializer over the existing U_G graph semantics, not a second graph schema and not a new experimental roster:

1. Define the DGP-side output boundary for the exact world/DGP/roster versions, q_X support, pre-Z snapshot and interference time window.
2. Materialize all in-scope resource NODE records and allocation/consumption EDGE records, including owner/member service-unit identities, resource class, mutability, rivality/contending demand, capacity/reservation semantics and temporal validity.
3. Materialize all relevant cross-unit dependency, agent, queue, operator, channel and state-transmission edges; preserve direction and temporal scope.
4. Carry explicit node, edge, resource and temporal coverage. Any PARTIAL/NONE coverage, unresolved edge, unknown rivality or unenumerated route must yield UNRESOLVED, never an isolated singleton by omission.
5. Derive connected interference components from shared mutable/rival resources and explicit cross-unit transmission paths. A shared immutable non-rival object need not merge clusters, but only where that status is specified and covered.
6. Bind the resulting partition and per-cluster resource sub-manifests to the existing DirectZTClusterRosterManifest; recompute digests from canonical manifest content, and require exact equality between derived membership and supplied membership evidence.
7. Bind deployment-opportunity identity and creation time to the pre-Z snapshot; verify it existed before randomization and that its ownership is exclusive to the derived cluster.
8. Keep Generator truth/graph separate from Sealer observed evidence and Analyzer inputs. The Analyzer must not receive hidden DGP graph truth or resource-allocation parameters.
9. Add technical adversarial fixtures for omitted nodes/edges/resources, shared mutable resources, rival resources, unknown coverage, cross-cluster paths, post-baseline opportunity creation and world/version/q_X mismatches. These are contract fixtures only, not a generated scientific world.

No new capacity, demand, resource-count, topology or scenario parameter is selected here. The existing DGP parameter/scenario ledger and Gate 124 scope remain authoritative; a concrete scenario must be supplied by a separately governed DGP specification before any world is generated.

### 9.5 Current disposition

- Cluster deployment potential generator: IMPLEMENTED / TECHNICALLY TESTED.
- DGP resource/allocation and exposure graph output: NOT IMPLEMENTED / NOT MATERIALIZED.
- DGP-derived cluster partition: NOT IMPLEMENTED / NOT VERIFIED.
- Signed declaration verifier: IMPLEMENTED / TECHNICALLY TESTED, but insufficient by itself to establish DGP isolation.
- Scientific roster, assignments, calibration and confirmatory data: NOT CREATED / NOT AUTHORIZED.

**Next bounded operation:** implement the DGP-to-U_G materialization/partition adapter and bind it into the existing isolation verifier, reusing the existing U_G and graph contracts. Do not rebuild the cluster deployment generator, invent DGP parameters, or create a scientific roster. C10 remains OPEN.
## 10. DGP graph partition adapter — bounded technical implementation

**Implementation status:** `DGP_GRAPH_PARTITION_ADAPTER_IMPLEMENTED / TECHNICAL_CONTRACT_TESTS_PASS / GENERATOR_MATERIALIZATION_FIDELITY_OPEN`.

### 10.1 Typed graph projection and partition derivation

The isolation module now defines a versioned `TGCV-C10S-DGP-INTERFERENCE-GRAPH-v2` projection with typed `DGPInterferenceNode`, `DGPInterferenceEdge` and `DGPInterferenceGraphManifest` records. The projection binds world/DGP identity, exact service-unit support and q_X digest, a pre-Z baseline snapshot, declaration/randomization times, the interference window, and separate node/edge/resource/transmission/temporal/route coverage states, plus explicit ordered U_G route records.

Resource-allocation edges are typed separately from potential-transmission edges and carry explicit active windows. The adapter recomputes canonical SHA-256 digests from graph content; it does not accept a digest string as a substitute for the resource manifest. It derives interference components by:

- merging service units that share a resource declared mutable or rival within the interference window;
- allowing a shared resource to remain across clusters only when both mutability/interference relevance and rivality are explicitly FALSE;
- following TRUE potential-transmission edges transitively across graph nodes;
- returning `UNRESOLVED` when coverage is not COMPLETE, a relevant shared resource has unknown mutability/rivality, or a transmission edge is UNKNOWN;
- requiring each derived cluster to bind exactly one deployment opportunity that demonstrably existed by the pre-Z baseline; a merge that violates the one-opportunity cluster contract fails closed.

### 10.2 Binding to the existing roster and assignment preflight

`DirectZTClusterRosterManifest` now binds the exact DGP identity/version, recomputed DGP graph digest and resource-allocation manifest digest. The HMAC evidence schema was explicitly advanced from `TGCV-C10S-ISOLATION-EVIDENCE-v1` to `...-v2`; the cross-cluster evidence binds the graph digest. The assignment entry point passes the graph manifest to the verifier, which requires exact agreement among:

- world identity, q_X service-unit support and q_X digest;
- graph-derived cluster membership and the roster membership;
- each pre-existing opportunity identity and its cluster;
- per-cluster resource IDs and content-derived resource-manifest digest;
- the global resource-allocation digest and DGP graph digest;
- authenticated membership, opportunity, singleton and cross-cluster evidence.

The previous broad `ESTABLISHED` verifier interpretation has been narrowed. A successful report is `DGP_GRAPH_PARTITION_AND_SIGNED_DECLARATIONS_MATCHED`, with explicit scope `DGP_DECLARED_GRAPH_PLUS_AUTHENTICATED_DECLARATIONS_ONLY; GENERATOR_HARNESS_FIDELITY_NOT_ESTABLISHED`.

### 10.3 Adversarial technical validation

Added fixtures test incomplete graph/route coverage, UNKNOWN transmission edges and U_G routes, a shared mutable resource that forces cluster merging, a shared immutable/non-rival resource that does not merge clusters, unknown resource status, a post-baseline opportunity, exact DGP identity/version and graph-digest binding, signed inventory mismatch, and an assignment preflight that fails before its first draw when graph coverage is unresolved. Existing adversarial authentication tests cover missing/expired/tampered/non-canonical evidence and wrong HMAC keys. The fixture graph is deliberately synthetic and test-only.

GitHub Actions run `46715896473` passed the existing 24-module suite and its clean replay: **426/426 primary and 426/426 replay**. The exact run is [here](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/46715896473). The suite executed technical contract fixtures only. It did not create an experiment-level roster or scientific assignments, calibrate or generate an experiment DGP scenario, or perform confirmatory analysis. Existing deterministic software fixtures may instantiate synthetic worlds and assignment records solely to exercise code paths.

### 10.4 Remaining limitation — graph declaration is not yet Generator materialization

This is a material advance over signed resource lists, but it does not yet close DGP-to-harness fidelity:

1. The graph manifest is supplied as a typed DGP declaration. `SyntheticWorldBuilder` still does not emit this graph from its generated world or bind it to its exact `SyntheticWorldBundle.roster_sha256`.
2. `COMPLETE` coverage is a declared scope property. The adapter validates consistency and fail-closed semantics within that declared graph; it cannot independently prove that the graph omitted no structural-function dependency, resource, agent, queue, operator, channel, mutable state or cross-unit transmission path.
3. The graph is a narrow, versioned interference projection aligned with U_G node/edge semantics; it is not a new complete physical U_G schema and does not freeze the DGP's open resource, capacity, demand, topology or scenario parameters.
4. HMAC issuer keys remain test-only. No production trust anchor, issuer authority registry, key rotation/revocation policy or independently administered evidence source has been provisioned.
5. No actual experiment roster, assignment, DGP world, calibration data or confirmatory outcome has been generated.

Accordingly, the adapter establishes that a supplied, versioned graph and authenticated roster declarations produce the same conservative cluster partition. It does **not** yet establish that the executable Generator's structural equations and potential outcomes are fully represented by that graph. It must not be interpreted as empirical or material proof of no interference.

### 10.5 Next bounded technical operation

Bind the graph projection to the exact generated `SyntheticWorldBundle` identity and inspect the Generator's structural/potential function inputs against the graph. The materialization check must fail if any resource, shared state, function dependency or cross-unit transmission path used by the Generator is absent from the graph. Keep graph truth in the Generator/Evaluator domain and do not expose hidden graph truth or parameters to the Analyzer. This work may use technical fixtures and source-level conformance checks only; it must not generate the experiment-level roster, assignments, calibration worlds or confirmatory data.

C10 remains OPEN. No scientific claim is upgraded.

## 11. Integrated readiness assessment — direct Z_T experiment (2026-12-01)

**Purpose:** reconcile the implemented direct-Z_T software with the scientific requirements still needed before calibration and confirmatory execution. This section is the current operational synthesis of this review. Earlier source-review findings in §§1–6 and earlier "not implemented" statements in the pre-implementation audits describe their historical inspection point; they must not be read as the current code inventory. They remain relevant where they identify semantic or evidence gaps that implementation tests have not closed.

### 11.1 Current verified technical baseline

Current research-branch head verified by the latest push-triggered workflow: `ea6e91ac9bbb017a5c08903816d8ad3d32c8a55e`.

The latest integrated GitHub Actions run [46719187634](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/46719187634) checked out the current documentation-reconciled branch head `ea6e91ac9bbb017a5c08903816d8ad3d32c8a55e` and ran the same 24-module allowlist in primary and clean-replay materializations:

- primary: **426 tests passed** (21.625 seconds);
- clean replay: **426 tests passed** (21.451 seconds);
- primary/replay source materializations: exact tree equivalence asserted;
- execution payload and manifest uploaded successfully;
- scientific DGP generation, calibration, experiment-level roster, scientific assignment and confirmatory execution: **not performed**.

The push-triggered `theta_A` confirmatory workflow [46716175895](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/46716175895) ran only its registration job; all experiment, identity-verification and result-sealing jobs were skipped. The read-only technical-validation workflow [46716175943](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/46716175943) also registered only; its preflight was skipped. These are not direct-Z_T scientific runs and do not authorize one.

### 11.2 Component readiness matrix

| Component | Current state | What is established | Remaining scientific requirement |
|---|---|---|---|
| Direct treatment identity and assignment primitive | IMPLEMENTED / TECHNICALLY TESTED | Separate Z_T potential identity; deterministic cluster assignment primitive; R_assign domain separation; roster binding | Freeze the actual randomization unit, strata, p_c, number of clusters, replicate structure and seed procedure |
| K1–K7 / P_tau / T_acc | IMPLEMENTED AS A TECHNICAL ADAPTER / SEMANTIC SOURCE CLOSURE OPEN | Outcome- and assignment-label-blind conjunction of K1–K6 evidence states with separately derived K7; unresolved evidence is not coerced to FALSE; T_acc is derived and then projected into the U atom snapshot | Bind every leaf to the canonical S/C/L/analytical-level fields and to DGP-generated, independently auditable evidence; verify K4 authorization and K7 claim entitlement are separate authorities/consumers; do not treat a digest or fixture Boolean as factual evidence by itself |
| Structural delta and Reach | IMPLEMENTED / TECHNICALLY TESTED | Z_T axis, exact potential identity, retained Reach source snapshot, T_acc-to-Reach membership checks | Demonstrate the source mapping and complete DGP-to-harness fidelity; no need to rebuild the delta or Reach engines |
| Trajectory | IMPLEMENTED / TECHNICALLY TESTED | Direct-Z_T trajectory identity, common-R and cluster/roster binding; existing trajectory algorithm reused | Freeze the common-R coupling and trajectory configuration as part of the DGP protocol |
| Deployment opportunity and controller | IMPLEMENTED AS A TECHNICAL GENERATOR / FIXTURE-VALIDATED | Common request/attempt schedule; arm-specific claimability; downstream install/configuration/activation/controller states; failure and adverse outcomes remain possible | Materialize the actual opportunity, resource and authority state from the direct DGP; verify no hidden capacity, privilege, authorization, priority or support co-intervention |
| Composite EventHistory and B1 | IMPLEMENTED / TECHNICALLY TESTED | Common D2 rules plus direct deployment/controller events; trajectory cannot directly write admission; legacy D2/g_A paths remain separate | Freeze exact temporal grid, horizon, K and observation regime; ensure the actual generated state history, not only fixture histories, satisfies the contract |
| Evaluator truth `theta_T(q_X)` | IMPLEMENTED / TECHNICALLY TESTED | Paired EventHistory truth, q_X weighting over the complete target support; no Need_preZ filtering | Bind to the actual generated target population and freeze the estimand/version and truth firewall |
| Observed-data q_X / S3 path | PARTIALLY IMPLEMENTED | Assigned-arm-only projection; restricted q_X cluster mass; ideal-perfect-complete point path; uncalibrated imperfect S3 abstains | Freeze the ideal/complete observation assumption for the bounded synthetic benchmark, or separately calibrate a measurement model; Gate 131 does not currently support point identification under imperfect S3 |
| Horvitz–Thompson estimator | POINT ESTIMATOR IMPLEMENTED / VARIANCE OPEN | Cluster-level HT accumulation consumes assignment and preweighted observed outcome mass, not oracle truth | Specify and validate a design-matched variance/interval estimator and Analyzer recovery/abstention criteria |
| Interference graph and cluster partition | GRAPH ADAPTER IMPLEMENTED / DGP FIDELITY OPEN | Versioned graph v2 validates declared nodes, edges, routes, coverage and derives a conservative partition; incomplete/unknown paths fail closed | The graph is still supplied as a declaration/fixture; it is not emitted from, or proven complete against, the executable SyntheticWorldBundle/Generator dependencies |
| End-to-end causal chain | IMPLEMENTED AS A SOFTWARE-CONTRACT TEST | Positive, null/no-attempt, adverse-controller and alternative-path cases traverse the direct chain; positive fixture reaches observed HT boundary | Build the experiment-level DGP/world orchestrator and calibrate operating characteristics; the test fixture is not the experiment |
| Value interpretation | BOUNDED / TWO-LAYER GATE OPEN | V_CONT is explicitly the admission-continuity dimension; Gate 154 excludes PROFILE exposure from the temporal score | Complete the formal Layer B Need_preZ purpose-aligned estimand decision before making a population-wide Value-attribution statement |

### 11.3 Critical distinction: code-level P_tau exists; DGP-grounded P_tau is not yet demonstrated

The current `c10s_direct_zt_pipeline.py` now implements `evaluate_direct_zt_accessibility`. It combines the six invariant K1–K6 evidence states with the separately verified K7 entitlement state, preserves unresolved evidence, and derives `T_acc` membership. The direct structural potential then projects that membership into the U component and computes `Delta T_acc`. This is a real implementation advance beyond the earlier read-only source audit.

However, the function receives typed condition/evidence records. Its current technical validation does not, by itself, prove that every record is generated from the exact canonical S/C/L state and the executable DGP, or that each evidence source is authoritative and complete. In particular:

- K1–K6 records carry state, source reference, version and digest; source-to-field materialization and truth/evidence separation still need to be established by the DGP builder.
- K7 validation checks the typed entitlement assertions and forbidden grants; the synthetic experiment still needs a frozen, internally generated issuer/registry process and explicit non-overlap with K4 installation authorization.
- The canonical mapping is not accepted merely because the same K1–K7 conjunction is represented in code. The exact bounded `U_tau`, analytical level, candidate guard and S/C/L field ownership must be frozen and shown to generate those leaves independently of outcomes.

Therefore the correct status is **technical predicate adapter implemented; source-grounded predicate and DGP materialization fidelity open**. Do not revert to the obsolete statement that no P_tau code exists, and do not upgrade this technical implementation to a scientific identification PASS.

### 11.4 Principal remaining blockers, in dependency order

**B1 — DGP-to-graph and world fidelity (critical).** The current `SyntheticWorldBundle` binds unit baselines, D2 potentials, q_X and roster digest, but it does not itself materialize the deployment-opportunity/resource-allocation/exposure graph used by the direct-Z_T isolation adapter. The graph adapter proves consistency of the supplied graph; it does not prove that the Generator omitted no shared resource, dependency, mutable state, agent, queue, operator, channel or transmission route. Bind a DGP-derived graph/resource manifest to the exact world and roster identities, derive the cluster partition from that manifest, and fail closed on incomplete function/dependency coverage. Keep this narrowly scoped to the synthetic DGP; do not generalize it into a real-world platform or a generic TGCV graph product.

**B2 — Source-grounded K1–K7 and intervention isolation (critical).** Materialize the pre-Z invariant conditions, the pre-existing opportunity and the claim-only K7 contrast from the same frozen DGP. Verify K4 install authorization is invariant and independently consumed by the installer, while K7 is consumed only by the scheduler for claimability. Prove that K7 adds no compute, storage, network, staff, authorization, privilege, priority, capacity or operational support. The positive-support pair must vary K7 alone; if another material component changes, classify the result as a package effect or NOT_IDENTIFIED, not isolated accessibility attribution.

**B3 — One experiment-level DGP orchestrator (critical).** The current end-to-end test constructs deterministic software fixtures. A separate, versioned direct-Z_T DGP builder/runner is still required to materialize, from frozen parameters and new identities: the finite target population and q_X; baseline S/C/L and K1–K6 evidence; opportunity and K7 potential evidence; DGP-derived graph/cluster roster; paired potential arms; common-R; Reach and trajectories; deployment/controller realizations; EventHistory/B1/V_CONT; evaluator truth; and the assigned-arm observation path. It must not reuse the historical theta_A roster, seed bank or truth identities. This is the point at which the executable Generator becomes the experiment rather than a hand-assembled test fixture.

**B4 — Statistical design and estimator completion (critical before calibration).** Freeze the cluster-level assignment design, probabilities, any strata, cluster count/target support, independent replicate identities and seed commitment. Complete the variance/interval estimator for the actual design, then freeze Analyzer point-recovery, coverage, type-I error, power/sign-recovery and NOT_IDENTIFIED rules. The implemented HT point estimate is not enough for scientific inference without its uncertainty procedure.

**B5 — Measurement contract (bounded primary route available).** The current observed-data point path deliberately supports only `IDEAL_PERFECT_COMPLETE`. The efficient route is to use this as an explicit synthetic measurement assumption for the first bounded benchmark, if accepted in the protocol, rather than delaying the causal design to invent an unvalidated imperfect-S3 model. Report this limitation plainly. If imperfect S3 is required for the scientific claim, Gate 131 becomes a separate blocker and needs its own calibration/authorization.

**B6 — Value-relevance Layer B (critical for the stronger Value wording, not for estimating the all-unit V_CONT effect).** Preserve primary `theta_T(q_X)` over the full ex-ante causal population with no Need_preZ filtering or adjustment. The separately proposed `Need_preZ=1` purpose-aligned estimand requires a formal research-branch Decision Record/amendment compatible with DEC-C10-095…103, its own ex-ante `q_X^+`, support and reporting rules. Until then, a positive primary result can be described as a causal effect on the measured V_CONT admission-continuity dimension; the stronger claim that this is a contribution to the valued baseline purpose remains conditional. Need_preZ=0 is not negative Value; Need_preZ=? is indeterminate.

### 11.5 Minimum path to calibration and scientific execution

Do not rebuild the implemented pipeline. Proceed through these bounded work packages:

1. **Close B1+B2 in one source-grounded DGP contract:** bind the graph projection to the exact generated world; materialize resource/opportunity and dependency evidence; map K1–K7 to S/C/L; prove K4/K7 separation and the single-field K7 intervention. Reuse the current graph v2, roster verifier, P_tau adapter and assignment preflight.
2. **Build the direct-Z_T DGP orchestrator:** compose existing functions into one deterministic, versioned builder for calibration worlds and paired potential outcomes. Keep Generator/Evaluator truth separate from Analyzer-visible assigned-arm observations. Include positive, exact-null, adverse, no-first-stage/support-failure and direct/co-intervention scenarios. Do not reuse theta_A calibration DGP as if it were the direct experiment.
3. **Freeze the statistical and measurement protocol:** select the cluster randomization probabilities/strata/replicates, variance procedure, ideal-complete observation assumption (or a separately calibrated S3 model), target q_X and runtime limits. Keep the primary all-unit estimand separate from the formal Layer B Value-relevance decision.
4. **Calibration only after explicit authorization:** evaluate operating characteristics against evaluator truth across the pre-specified scenario family; tune N/replicates/runtime against predeclared precision, false-positive, coverage and power criteria, not to manufacture a positive effect. Calibration outputs and selected configuration must be frozen and replayable.
5. **Design freeze and separate scientific-execution authorization:** seal code/configuration/inputs/hashes, exact roster-generation rule, assignment design, analysis plan, thresholds, missingness and abstention rules. Then request explicit authorization for the confirmatory synthetic run. Do not use the historical theta_A execution exception.

### 11.6 Reuse and scope controls

Already implemented and not to be rebuilt: direct-Z_T typed potential identities; cluster randomization primitive; P_tau/K1–K7 technical adapter; structural delta and Reach adapter; trajectory adapter; deployment/controller potential generator; composite EventHistory; evaluator-only V_CONT truth bridge; assigned-arm S3/q_X weighting; HT point estimator; graph-v2 partition adapter; end-to-end software-contract tests.

Do not reopen: the accepted V_CONT construct, Gate 128 ordinal direction, Gate 154 admission-only temporal scope, the distinction between `theta_A` and direct `theta_T`, or the existing D2/g_A pipelines. Do not add a mediation estimator merely to claim the randomized total effect under D5.2-S; Reach and trajectory remain mechanism diagnostics. Do not create a real-world migration case or general-purpose interference platform for this experiment.

### 11.7 Current readiness disposition

`DIRECT_ZT_SOFTWARE_CONTRACTS=PASS (426/426 PRIMARY + 426/426 REPLAY)`

`DIRECT_ZT_DGP_SOURCE_FIDELITY=OPEN`

`DIRECT_ZT_ISOLATION_AND_K1_K7_EVIDENCE=OPEN`

`DIRECT_ZT_EXPERIMENT_DGP_ORCHESTRATOR=NOT MATERIALIZED`

`DIRECT_ZT_RANDOMIZATION_VARIANCE_PROTOCOL=OPEN`

`DIRECT_ZT_MEASUREMENT=IDEAL_COMPLETE_PATH_IMPLEMENTED; PROTOCOL_ACCEPTANCE_PENDING`

`DIRECT_ZT_VALUE_RELEVANCE_LAYER_B=FORMAL_DECISION_PENDING`

`DIRECT_ZT_CALIBRATION=NOT STARTED / NOT AUTHORIZED`

`DIRECT_ZT_SCIENTIFIC_EXECUTION=NOT AUTHORIZED`

**Overall:** `TECHNICAL_PIPELINE_READY_FOR_DGP_FIDELITY_CLOSURE / NOT_YET_READY_FOR_CALIBRATION / NOT_AUTHORIZED_FOR_SCIENTIFIC_EXECUTION`.

This assessment supersedes earlier pre-implementation status wording only for the current branch code inventory. It does not amend DEC-C10-095…103, freeze the protocol, modify main/RMA/Matrix/traceability/STATUS, authorize calibration or scientific execution, or change C10's OPEN status.

---

## 11. DGP source-materialization and U_G closure review — 2026-12-01

**Status:** SOURCE-LEVEL BLOCKER CONFIRMED — NO SYNTHETIC WORLD, ROSTER, ASSIGNMENT OR CALIBRATION GENERATED.

This review follows the previous action to bind the direct-Z_T isolation graph and K1-K7 evidence to the executable DGP rather than to test fixtures.

### 11.1 Executable baseline-world findings

The current `SyntheticWorldBuilder.generate` materializes `SyntheticWorldBundle` with:
- unit identity, X, H0 and C_c;
- `D2Baseline` fields `focal_accessible_pre`, `c_auth_base`, `c_resource`, `c_capacity`, `c_info`, `c_domain`, and `c_other`;
- D2 potential stages and q_X* masses.

It does not materialize the direct-Z_T target/package identity, eligible package source state, frozen compatibility/dependency manifest, installation authority, package integrity/trust evidence, configuration/API prerequisites, deployment opportunity, scheduler/toolchain or resource-allocation manifest.

The existing D2 fields cannot safely be relabelled as K1-K6:
- `focal_accessible_pre` is an earlier accessibility field, not evidence that the focal package is absent/inactive at the direct-Z_T baseline;
- `c_auth_base` is not a demonstrated installation/activation authorization record with issuer, scope and consumer;
- `c_resource`, `c_capacity` and `c_info` are not package compatibility, integrity or configuration prerequisites;
- D2 `c_dep_star`, `a_f_post`, receipt and installation are post-D2 variables and are explicitly prohibited as P_tau inputs.

Consequently, a source adapter that maps those existing values into K1-K6 would fabricate semantic equivalence and violate the P_tau information firewall. No such mapping has been made.

### 11.2 U_G and cluster-roster findings

The direct-Z_T graph schema and partition algorithm are implemented, including explicit route coverage and fail-closed unresolved states. However:
- `graph_fixture_for_roster` in `c10s_direct_zt_isolation_test_support.py` creates a graph from an already supplied cluster roster; it is test support, not an executable-DGP graph generator;
- `derive_dgp_interference_partition` derives a partition from a declared graph, but its own contract explicitly says it does not prove that the executable Generator materializes every declared dependency;
- the production pipeline defines and validates `DirectZTClusterRosterManifest`, but no production roster builder was found;
- the deployment-potential generator consumes a pre-existing cluster roster and a cluster-shared deployment opportunity. Its attempt/install/configuration/activation/controller draws are cluster-shared, while controller-error draws are unit-specific. This supports the need to preserve the cluster as the assignment unit when the opportunity or shared mutable deployment process is common; it does not by itself prove that the supplied graph exhausts all dependencies.

There is therefore a source-ordering gap: the graph and roster are currently supplied to downstream components, not generated from one authoritative DGP materialization. A test fixture cannot close that gap.

### 11.3 Minimum implementation boundary

The next implementation must add one direct-Z_T DGP source layer, separate from D2:
1. a frozen direct baseline record per q_X unit, containing the exact K1-K6 source fields, evidence identities and versions, plus the common opportunity/resource/scheduler/toolchain inventory;
2. a deterministic U_G projection generated from those records and the declared direct-Z_T deployment process, not from a pre-existing roster;
3. a partition derived from that U_G projection;
4. a roster builder that binds the exact `SyntheticWorldBundle.roster_sha256`, q_X support digest, graph digest and derived partition;
5. K7 potential entitlement evidence generated against the same pre-existing opportunity, with arm 0/1 differing only in entitlement state;
6. a source-coverage assertion that every resource, mutable state, transmission and route read or written by the direct-Z_T Generator is represented in U_G, with UNKNOWN coverage failing closed.

The K1-K6 semantic field values and their DGP distributions must be explicit configuration inputs. They must not be inferred from D2 fields, invented as constants, or selected during calibration. The common opportunity must be pre-existing in both potential arms; Z_T only grants the narrow claim entitlement.

### 11.4 Closure decision

**Closed:** the prior claim that the current test graph is already DGP-derived is rejected; the graph is now correctly classified as a test-only graph projection. The exact non-reusable D2 fields and missing direct-Z_T source records are identified.

**Still open:** direct baseline source schema/generator, executable U_G projection, production roster builder, K1-K7 source provenance, and end-to-end source-coverage proof.

**Not authorized/performed:** no synthetic scientific world, DGP realization, q_X roster, randomization assignment, calibration data or confirmatory execution was generated. No D2/g_A, legacy theta_A or canonical main-branch artifact was modified.

---

## 12. Integrated direct-Z_T DGP source layer — 2026-12-01

**Status:** IMPLEMENTED AS A TECHNICAL SOURCE-AND-ROSTER BUILDER; PRIMARY + CLEAN REPLAY CONTRACT SUITE PASS. SCIENTIFIC DGP PARAMETERS AND EXECUTION REMAIN OPEN/UNAUTHORIZED.

### 12.1 Single-piece implementation

Added `03_EXPERIMENTS/C10-S/harness/c10s_direct_zt_dgp_sources.py` and its test module `test_c10s_direct_zt_dgp_sources.py`. The source layer now composes the previously separate interfaces in one deterministic path:

`baseline population identity + q_X`
→ `explicit per-unit K1-K6 source records`
→ `pre-existing deployment opportunities + resource/transmission/route inventory`
→ `Generator dependency fingerprint + U_G graph`
→ `derived interference partition`
→ `authenticated cluster roster`
→ `paired K7 potential entitlement evidence`
→ `existing P_tau pair evaluator`.

The layer returns a fingerprinted materialization containing the exact source configuration, baseline source records, cluster-level K1-K6 composite evidence, graph, derived partition, q_X support digest and world identity. Validation recomputes the retained-content fingerprint and checks that world, direct DGP, design, universe, q_X and source records agree.

### 12.2 D2 separation and population binding

The direct experiment now has its own `dgp_id/version`, distinct from the DGP identity of the source world. The source-world identity and roster hash remain recorded as provenance.

The source validator no longer calls `SyntheticWorldBundle.validate()` and does not inspect D2 accessibility, authorization, resource, capacity, dependency or potential-outcome fields. It validates only the baseline X/H0/C_c anchors, service-unit/history identity and q_X support/masses. The D2 baseline object is read solely for its stable `baseline_history_ref` identity anchor; it is not used as a K1-K6 semantic source.

This allows reuse of the exact baseline population identity without treating D2 variables or potential stages as direct-Z_T conditions. A direct-Z_T-native population generator can replace the source-world projection later without changing the downstream source/roster contract.

### 12.3 K1-K6, opportunity and K7 closure

- K1-K6 must be supplied explicitly per service unit with state, source reference, source digest, evidence version and evaluation time. No D2 field is aliased to a K1-K6 leaf.
- Units sharing one opportunity must have the same target/package identity and the same cluster-level K1-K6 truth states. Disagreement fails closed rather than being averaged or collapsed.
- Each opportunity must pre-exist the frozen baseline and partition the exact q_X service-unit support.
- K7 is generated as paired potential evidence against that same opportunity: arm 0 has confirmed entitlement absence; arm 1 has a valid, scoped, non-transferable claim entitlement. The token grants no compute, storage, network, capacity or installation authority.
- K4 remains part of invariant K1-K6 evidence and is not inferred from K7's `issuer_authorized` property.
- K7 registry and arm evidence are HMAC-authenticated. The signing key is an explicit trusted-channel input and is not returned in the evidence bundle.

### 12.4 U_G source coverage and assignment-unit derivation

The graph is now generated from the direct-Z_T source configuration, not from a pre-existing roster fixture. It contains:
- the pre-existing deployment opportunity for each candidate cluster;
- the deployment Generator's cluster-shared request/attempt, trajectory-completeness, install, configure, activate and controller-operation states;
- per-unit controller-error state, explicitly non-shared;
- common-random-number streams as shared immutable inputs, not interference;
- declared additional resources, transmissions and routes.

The dependency inventory is bound to the exact executable `generate_direct_zt_deployment_cluster_potentials` source fingerprint and required source markers. Partial/unknown graph coverage or unknown transmission states fail closed. The partition is derived from that graph, and the production roster builder consumes only the derived partition. It does not accept a pre-supplied test roster.

**Important remaining limit:** the isolation verifier still reports its conservative scope as declared-graph plus authenticated declarations; it does not yet establish exhaustive fidelity of every dependency across the entire downstream trajectory/EventHistory/V_CONT pipeline. The Generator source fingerprint closes the current deployment-generator contract, not a general static proof of all future code paths. Additional dependencies must be added to the explicit inventory before calibration.

### 12.5 Technical validation

The new test module contains ten focused tests, including:
- binding to a real validated `SyntheticWorldBundle` without mapping D2 variables;
- explicit K1-K6 source completeness and cluster consistency;
- pre-existing opportunity timing;
- U_G partition generation and unknown/incomplete coverage abstention;
- authenticated roster generation from the derived partition;
- paired K7 evidence through the existing P_tau evaluator (P_tau changes only when K7 changes);
- source-materialization tamper detection.

The integrated GitHub Actions run [46732539482](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/46732539482), on commit `f6c225b52bdb99b120deb956fc01bf2fbe3c1607`, completed successfully:
- exact 26-module allowlist compiled;
- primary: **426 tests passed**;
- clean replay: **same 25-module suite passed**;
- primary/replay source materializations were compared for equivalence;
- execution payload and materialization manifest uploaded.

The run used software fixtures only. It did not generate calibration worlds/data, an experiment roster for scientific use, randomization assignments or confirmatory outcomes.

### 12.6 Updated readiness disposition

`DIRECT_ZT_BASELINE_SOURCE_AND_QX_BINDING=TECHNICAL_PASS`

`DIRECT_ZT_K1_K6_PROVENANCE_AND_CLUSTER_AGGREGATION=TECHNICAL_PASS`

`DIRECT_ZT_U_G_GRAPH_AND_PARTITION_BUILDER=TECHNICAL_PASS_WITH_DECLARED-SCOPE-LIMIT`

`DIRECT_ZT_AUTHENTICATED_ROSTER_AND_PAIRED_K7=TECHNICAL_PASS`

`DIRECT_ZT_P_TAU_SOURCE_INTEGRATION=TECHNICAL_PASS`

`DIRECT_ZT_FULL_DGP_TO_V_CONT_ORCHESTRATOR=NOT_YET_MATERIALIZED`

`DIRECT_ZT_EXHAUSTIVE_GENERATOR/TRAJECTORY/EVENTHISTORY_DEPENDENCY_COVERAGE=OPEN`

`DIRECT_ZT_RANDOMIZATION_VARIANCE_AND_MEASUREMENT_PROTOCOL=OPEN`

`DIRECT_ZT_VALUE_RELEVANCE_LAYER_B=FORMAL_DECISION_PENDING`

`DIRECT_ZT_CALIBRATION=NOT STARTED / NOT AUTHORIZED`

`DIRECT_ZT_SCIENTIFIC_EXECUTION=NOT AUTHORIZED`

**Next integrated work:** compose this source/roster/P_tau builder with the already implemented Reach, trajectory, deployment-potential, EventHistory, B1/V_CONT and `theta_T(q_X)` components in one deterministic DGP orchestrator. Before that orchestrator can be calibrated, close the remaining downstream dependency inventory and freeze the cluster-randomization variance and measurement protocol. No scientific parameters or effect distributions are inferred from the current technical tests.

This section supersedes the earlier source-layer status in §11.7 for the current research-branch code. It does not modify main, RMA, Matrix, traceability, STATUS, C10 scientific status, or execution authorization.

---

## 13. Full direct-Z_T experiment orchestration — 2026-12-01

**Status:** IMPLEMENTED; EXACT PRIMARY + CLEAN REPLAY TECHNICAL CONTRACT SUITE PASS. The orchestrator is ready for governed scientific-plan finalization, not for automatic calibration or scientific dispatch.

### 13.1 Single-entry potential-outcome chain

Added `03_EXPERIMENTS/C10-S/harness/c10s_direct_zt_experiment.py`.

The explicit `DirectZTExperimentPlan` binds the source-world population, direct-Z_T design/source configuration, trusted evidence issuer, per-unit target and R_common identities, per-unit/per-arm structural and transformational baselines, separate baseline/post evidence snapshots, explicit Reach enumeration-completeness and search-truncation declarations, exact route catalog, trajectory and deployment DGP configurations, independent ENABLED evidence, common D2 background, functional-history configuration, attribution audit rules and interval grid. It supplies no scientific defaults.

`run_direct_zt_potential_chain(plan)` composes the existing components in one deterministic path:

`baseline X/H0/C_c + q_X`
→ `K1-K6 provenance + U_G + derived interference partition`
→ `authenticated source-derived roster + paired K7`
→ `P_tau(Z_T=0/1)`
→ `ΔT_acc structural potentials`
→ `Reach`
→ `trajectory potentials`
→ `cluster-shared deployment/controller potentials`
→ `paired EventHistory`
→ `B1 interval adjudication / V_CONT`
→ `evaluator-only θ_T(q_X) truth`
→ `causal-attribution bridge`.

The runner validates exact support for every unit/arm input map, explicit Boolean ENABLED and Reach coverage declarations, the identity of the initial FunctionalState against the independent ENABLED source, and exact agreement between executable Reach routes and the frozen route-template catalog. It keeps baseline and post-intervention evidence separate. Unknown or truncated Reach coverage is not silently converted into complete enumeration.

The runner does **not** create assignment draws. The source/roster/P_tau and potential-outcome chain is distinct from observed-arm randomization and estimation.

### 13.2 Explicit assignment and observed-estimation boundary

The same module exposes two downstream operations:

- `materialize_direct_zt_assignments(...)` is the explicit assignment-generation boundary. It uses the authenticated source-derived roster, signed isolation evidence, trusted issuers and DGP graph. It must only be invoked after the applicable scientific-execution authorization and pre-dispatch gates. The potential-chain runner never calls it.
- `estimate_direct_zt_observed_arm(...)` consumes externally materialized assignments, projects only the assigned-arm interval S3 observations, applies the restricted q_X weighting component, and sends only observed q_X-weighted cluster outcome masses to the HT accumulator. The HT accumulator does not receive evaluator truth or unassigned potential outcomes.

The current point estimator remains explicitly limited to `IDEAL_PERFECT_COMPLETE` measurement. `IMPERFECT_UNCALIBRATED` measurement abstains; the estimator's variance status remains `NOT_SPECIFIED_PENDING_FROZEN_CLUSTER_DESIGN`.

### 13.3 Attribution audit is separate from EventHistory generation

The plan distinguishes executable `functional_history_config.rules` from `attribution_rules`. Every executable rule must appear in the attribution audit set, but the audit set may additionally declare plausible alternative direct paths. Such a path is not silently injected into EventHistory generation; its presence causes the attribution bridge to return `NOT_IDENTIFIED`. This preserves the distinction between the mechanism actually generated and an alternative path that would defeat accessibility-specific attribution if present.

The integrated technical fixture exercises:
- positive contribution to the bounded admission-continuity Value dimension;
- zero effect when no common attempt occurs;
- adverse contribution when controller behavior is erroneous;
- positive observed truth but `NOT_IDENTIFIED` when an alternative direct path is declared;
- the explicit assignment → assigned-arm S3 → restricted q_X → HT boundary.

These are software-contract fixtures, not scientific calibration scenarios or evidence that the effect exists in a calibrated DGP.

### 13.4 Full-pipeline dependency fingerprint and replay correction

The direct-Z_T dependency fingerprint is now versioned as `TGCV-C10S-DIRECT-ZT-FULL-PIPELINE-DEPENDENCIES-v2`. It binds stage-level source fingerprints for source materialization/roster, P_tau, structural accessibility projection, Reach, trajectory, deployment, deployment-pair validation, EventHistory, B1 adjudication, V_CONT truth and attribution, S3 projection, q_X observed weighting, HT estimation, and both orchestration entrypoints.

This is a stage-level executable-source manifest. It is **not** a proof of every transitive Python dependency or a general static proof of all possible future code paths. The interference graph remains specific to the declared synthetic DGP and its authenticated resource/transmission/route inventory; no real-world generalization is claimed.

During the replay audit, a pre-existing workflow discrepancy was found: the primary allowlist included `test_c10s_direct_zt_dgp_sources`, but the clean replay command omitted it. The replay command has been corrected. The final run below executes the exact same 26 test modules in both environments.

### 13.5 Final technical validation

GitHub Actions run [46737219363](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/46737219363), commit `1427aab21a55cee6ae55c15025fb8116ff067a38`, completed successfully:

- exact source closure and compilation: PASS;
- primary: **438 tests passed**;
- clean replay: **438 tests passed**;
- primary and replay source materializations: byte-identical;
- exact 25-module allowlist: same in primary and replay;
- execution payload and materialization manifest: uploaded.

Artifact identities:
- payload artifact `15535673221`, digest `sha256:71fb0c3060b7f8e0a6a081ab4e99555c27b0bafc90a2f846d8a0890379006339`;
- manifest artifact `15536417487`, digest `sha256:c8fe677b6eb853171bbfdf3bcbe4864c5b726364c421ac187149f6f0ddcbbb14`.

The suite used synthetic software fixtures. It generated a fixture roster and a fixture assignment to exercise the observed-data boundary; it did **not** generate a scientific roster, scientific assignment bank, calibrated DGP data, confirmatory outcomes or scientific execution.

### 13.6 Updated readiness disposition

`DIRECT_ZT_SOURCE_POPULATION_AND_QX_BINDING=TECHNICAL_PASS`

`DIRECT_ZT_K1_K6_K7_AND_P_TAU_INTEGRATION=TECHNICAL_PASS`

`DIRECT_ZT_U_G_PARTITION_AND_AUTHENTICATED_ROSTER=TECHNICAL_PASS_WITH_DECLARED-SCOPE-LIMIT`

`DIRECT_ZT_DELTA_T_ACC_REACH_TRAJECTORY_DEPLOYMENT_EVENTHISTORY_B1_VCONT=TECHNICAL_PASS_ON_SYNTHETIC_FIXTURES`

`DIRECT_ZT_THETA_T_QX_TRUTH_AND_ATTRIBUTION_BRIDGE=TECHNICAL_PASS_ON_SYNTHETIC_FIXTURES`

`DIRECT_ZT_ASSIGNMENT_TO_S3_QX_HT_BOUNDARY=TECHNICAL_PASS_ON_IDEAL_COMPLETE_FIXTURE`

`DIRECT_ZT_PRIMARY_REPLAY_ALLOWLIST_PARITY=TECHNICAL_PASS`

`DIRECT_ZT_EXHAUSTIVE_TRANSITIVE_INTERFERENCE_DEPENDENCY_PROOF=OPEN`

`DIRECT_ZT_CLUSTER_RANDOMIZATION_STRATA_AND_VARIANCE_PROTOCOL=OPEN`

`DIRECT_ZT_IMPERFECT_S3_MEASUREMENT_CALIBRATION=OPEN`

`DIRECT_ZT_VALUE_RELEVANCE_LAYER_B=FORMAL_DECISION_PENDING`

`DIRECT_ZT_SCIENTIFIC_DGP_PARAMETERIZATION_AND_CALIBRATION=NOT STARTED`

`DIRECT_ZT_SCIENTIFIC_EXECUTION=NOT AUTHORIZED`

**Next governed step:** freeze the scientific DGP/scenario parameterization, cluster randomization/stratification and variance protocol, and the measurement plan (including whether the primary analysis remains restricted to the ideal/complete observation case). Then produce the read-only preflight and seek the specific authorization required for calibration. No scientific parameters, effect distributions, assignment bank or calibration data are inferred from this technical integration.

This section supersedes §12.6's `DIRECT_ZT_FULL_DGP_TO_V_CONT_ORCHESTRATOR=NOT_YET_MATERIALIZED` and the earlier deployment-generator-only dependency fingerprint description. It does not modify `main`, RMA, Matrix, traceability, STATUS, canonical scientific claim status or execution authorization.

---

## 14. Statistical, measurement, Need_preZ and DGP parameterization closure — 2026-12-01

**Status:** IMPLEMENTED ON RESEARCH BRANCH / TECHNICALLY VALIDATED / DEC-C10-105 ACCEPTED AND PROTOCOL FROZEN / SCIENTIFIC CALIBRATION PENDING.

### 14.1 Statistical protocol implementation

The direct-Z_T observed estimator now enforces independent Bernoulli(0.5) assignment at the deployment-opportunity cluster, with `UNSTRATIFIED` labels. The pre-draw assignment boundary rejects any other probability or stratum. The q_X observed-weighting boundary independently checks the assignment contract.

The HT accumulator now reports a two-sided 95% finite-sample Hoeffding interval using the restricted q_X component's global sum of squared HT range widths. It does not receive q_i/q_c and does not use evaluator truth. The result is explicitly named an inference interval, not a variance estimate. Its reported interval is untruncated; the estimand itself remains bounded in [-1,1].

This closes the executable point-estimator/uncertainty algorithm for the selected design. It does **not** close cluster count, q_X mass concentration, power, precision target or Monte Carlo operating characteristics. With a small number of clusters the interval may remain non-informative; that limitation is visible and not replaced by an unvalidated normal approximation. The Hoeffding interval is reported untruncated (the estimand remains in [-1,1]). Under equal q_X cluster masses, a half-width of 0.10 requires at least 2,952 effective clusters; a half-width of 0.20 requires 738. These are mathematical diagnostics, not selected sample sizes.

### 14.2 Measurement implementation

The primary direct-Z_T plan enforces:
- t0=0, T*=3, K=3, Δ=1 normalized synthetic time units;
- opportunity at 1, claim/deployment attempt at 1.5 and controller event at 2;
- DEC-C10-104 interval boundaries [0,1), [1,2), [2,3];
- Gate-154 admission-continuity scope, with PROFILE exposure outside V_CONT.

The observed-run boundary captures the exact S3 monitor/kernel, grid and observation-seed commitment. The primary point path requires IDEAL_PERFECT_COMPLETE, zero-lag S3. Imperfect/uncalibrated, missing, delayed, invalid, censored, lagged or unresolved measurement returns `MEASUREMENT_INDETERMINATE` without a point estimate or imputation.

This closes the primary measurement gate's software behaviour, not empirical measurement validity. An imperfect S3 point estimator or informative-bounds procedure remains open and requires a separately calibrated model.

### 14.3 Need_preZ census

Added:
- `03_EXPERIMENTS/C10-S/harness/c10s_direct_zt_need_pre_z.py`;
- `03_EXPERIMENTS/C10-S/harness/test_c10s_direct_zt_need_pre_z.py`.

The direct-Z_T plan now requires a complete evaluator-only census of explicit pre-Z B1/UE stipulations. It checks package identity, one-to-one B1/UE binding, pre-assignment timestamp, closed-scope exclusion, source digest and exact target-context coverage. Truth=? is preserved and is not imputed. The DEC-C10-096 binary truth=1/0 support check is a separate method applied only when a census is explicitly designated as the validation cohort; it is not imposed on the causal q_X target.

The primary q_X effect remains all-unit and does not consume Need truth. The separate Layer-B q_X+ value-relevance estimand has been formalized as a proposal in DEC-C10-105, but is not yet implemented pending explicit acceptance of the formal governance amendment.

### 14.4 DGP parameterization manifest

Added an evaluator-only `DirectZTDGPParameterizationManifest`, content-addressing the world/DGP/design, q_X, source-derived cluster roster, Need census, source/evidence cutoffs, target and structural baselines, evidence snapshots, Reach completeness/truncation, route catalog, trajectory and deployment configurations, explicit deployment probabilities, ENABLED/initial state, common D2, R_common, EventHistory rules, temporal grid and seed commitments.

The manifest captures parameter values and component identities; it does not select scientific parameter values from fixtures. Added `c10s_direct_zt_scenario_grid.py`, which constructs 19 central/one-factor parameter plans and 8 joint-boundary/interaction plans without generating DGP outcomes or assignments. Positive, null, adverse, alternative-path, support-failure, interference and measurement-failure roles remain in the scenario envelope. Actual scientific parameter sets, q_X target weights, cluster count, precision/power criteria, sensitivity grid and replicate count remain pending scientific calibration design.

### 14.5 Final technical validation

GitHub Actions run [46743326989](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/46743326989), commit `29feea95e8d902454adc7c38f397b14128402202`, completed successfully:

- exact source closure and compilation: PASS;
- primary: **444 tests passed**;
- clean replay: **444 tests passed**;
- exact 26-module primary/replay allowlists: identical;
- primary and replay source materializations: byte-identical;
- payload and materialization manifest uploaded.

Artifact identities:
- payload artifact `15538857998`, digest `sha256:317dc8cc76c12110f024bbf6602cc8094dc2be998d4fd71f9fa27ec2cc3ca4e7`;
- manifest artifact `15539450713`, digest `sha256:c821e3ac276df7f564e111c1c18de5b907596e0d59a12148898aa4d26fb9f01e`.

The suite used only synthetic software fixtures. It did not create a scientific roster, scientific assignment bank, calibrated DGP data, confirmatory outcomes or scientific execution.

### 14.6 Corrected readiness disposition

`DIRECT_ZT_RANDOMIZATION_AND_HT_POINT_ESTIMATOR=TECHNICAL_PASS_ON_BERNOULLI_0_5_CLUSTER_FIXTURES`

`DIRECT_ZT_HOEFFDING_95_PERCENT_FINITE_SAMPLE_INTERVAL=TECHNICAL_PASS`

`DIRECT_ZT_PRIMARY_TEMPORAL_GRID_AND_EVENT_SCHEDULE=TECHNICAL_PASS_ON_NORMALIZED_SYNTHETIC_CLOCK`

`DIRECT_ZT_S3_IDEAL_COMPLETE_POINT_PATH=TECHNICAL_PASS`

`DIRECT_ZT_IMPERFECT_OR_INCOMPLETE_S3_ABSTENTION=TECHNICAL_PASS`

`DIRECT_ZT_NEED_PREZ_RESERVED_CENSUS=TECHNICAL_PASS`

`DIRECT_ZT_DGP_PARAMETERIZATION_MANIFEST=TECHNICAL_PASS`

`DIRECT_ZT_LAYER_B_QX_PLUS_ESTIMAND=ACCEPTED_BY_DEC_C10_105 / EXECUTABLE_ESTIMATOR_AND_POST_SEAL_FIREWALL_NOT_IMPLEMENTED`

`DIRECT_ZT_CLUSTER_COUNT_PRECISION_POWER_AND_REPLICATION=OPEN`

`DIRECT_ZT_SCIENTIFIC_PARAMETER_GRID_AND_CALIBRATION=NOT STARTED`

`DIRECT_ZT_SCIENTIFIC_EXECUTION=NOT AUTHORIZED`

### 14.7 Governance correction

A research-only Need_preZ source file was accidentally created on `main` when the initial create-file operation omitted its branch argument. It was deleted immediately from `main`; a fresh branch-scoped copy was then created and all subsequent work remained on `research/c10-s-accessibility-value-prototype`. The file is confirmed absent from the current `main` tree. The temporary create/delete commits remain visible in main's history; no RMA, Matrix, traceability, STATUS or canonical scientific claim content was changed. This incident is recorded rather than hidden.

**Next governed step:** review and explicitly accept/reject proposed DEC-C10-105. If accepted, complete the remaining preflight for q_X/cluster precision, sample size, scenario grid and resource budget. Then request a separate, explicit authorization for scientific calibration. No scientific parameters, assignment draws, calibration data or confirmatory outcomes have been generated.


## 15. Post-acceptance reconciliation — DEC-C10-105 (2026-12-02)

**Status:** ACCEPTED DIRECT-Z_T PROTOCOL / RESEARCH-BRANCH DESIGN FROZEN / SCIENTIFIC PREFLIGHT OPEN.

DEC-C10-105 records the user's explicit acceptance on 2026-12-02. This acceptance supersedes the pre-acceptance wording in §14.7 and any earlier statements in this review that Layer B or the protocol decision remained pending approval.

The accepted scope includes:
- deployment-opportunity cluster randomization, independent unstratified Bernoulli(0.5), q_X-weighted cluster HT and the two-sided finite-sample 95% Hoeffding interval;
- the normalized t0=0, T*=3, K=3 measurement grid and IDEAL_PERFECT_COMPLETE S3 primary point-analysis regime, with fail-closed abstention for unresolved measurement;
- the evaluator-only Need_preZ census and separate secondary q_X+ Layer-B estimand, with post-seal computation and no Need truth/weights exposed to the Analyzer;
- the balanced ENABLED × initial-admission synthetic support design and the 27 design-only DGP sensitivity/boundary plans.

The acceptance freezes the protocol architecture, not the scientific population or numerical calibration. The executable Layer-B estimator and post-seal evaluator procedure remain to be implemented and technically validated. The E1/E2 observable Need_preZ evidence package, q_X weights, cluster count/composition, precision and power criteria, replicate count, selected scientific parameter values and runtime budget remain open.

**Current next operation:** complete the read-only scientific preflight over the accepted protocol, reusing the existing DGP manifest and scenario plans. Quantify q_X/cluster-mass feasibility, Hoeffding precision implications, operating-characteristic requirements, replicate/sample-size alternatives and runtime/resource cost. In parallel within the technical workstream, implement and validate the accepted Layer-B evaluator-only post-seal estimator without changing Layer A or exposing Need_preZ to the Analyzer.

**Authorization boundary unchanged:** no scientific roster, assignment bank, calibration outcomes or confirmatory outcomes may be generated; calibration and scientific execution remain unauthorized pending separate explicit authorization. No main/RMA/Matrix/traceability/STATUS update or claim promotion follows from this acceptance.


## 16. Integrated Layer-B evaluator and statistical preflight — 2026-12-02

**Status:** IMPLEMENTED AND TECHNICALLY VALIDATED IN RESEARCH BRANCH. This section supersedes earlier pending-implementation wording.

Layer B is implemented in `c10s_direct_zt_need_pre_z.py`. A post-Analyzer seal binds the Analyzer result, complete assigned-arm S3 bundle, assignment roster, q_X population, unit-to-cluster map, Need_preZ census digest and measurement grid/monitor contract. The seal binds the census by digest only; it does not derive Need truth or q_X+ weights. The evaluator verifies all hashes before reading Need truth.

The secondary estimator forms q_X+ from explicit Need=1 units but **preserves the original randomized clusters and their Bernoulli(0.5) assignment**. It sums q_X+-weighted V_CONT only over Need=1 members inside each original cluster. Need=? is counted but never imputed; Q_+=0 returns an undefined disposition without an estimate. Imperfect, incomplete, delayed, censored or unresolved S3 causes explicit measurement abstention. The result remains evaluator-only and limited to Gate-154 admission continuity, not total/contextual Value, PROFILE continuity, welfare or net benefit.

The deterministic preflight computes C_eff = 1/Σ_c q_c², the accepted 95% Hoeffding radius and effective-cluster requirements for target half-widths. A separate validator verifies q_X mass 0.25 in each of the four accepted ENABLED × initial-admission cells. These functions do not generate rosters, assignments, potential outcomes or calibration results.

**Remaining inputs:** the actual scientific q_X mass map, cluster map, population/cluster count and factorial cell allocation have not been materialized. Consequently the realised C_eff and achievable precision are not yet calculable. A conventional power value and replicate count also remain open until a minimum relevant effect and operating-characteristic criterion are specified. No runtime estimate is reported without a measured benchmark. The E1/E2 observable Need_preZ evidence package remains a separate open measurement requirement.

**Readiness:** integrated technical implementation complete; numerical population feasibility and scientific calibration remain open. No scientific roster, assignment draw, calibration outcome or confirmatory outcome has been generated. Calibration and scientific execution remain unauthorized pending separate explicit authorization.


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


## 17. DEC-C10-106 bounded calibration authorization and read-only pre-dispatch assessment — 2026-12-02

**Authorization:** DEC-C10-106 was created on this research branch at commit `db92edc8918f96cb11e558ca7fb875d42da555a8`, following the user's explicit approval on 2026-12-02. It authorizes direct-Z_T synthetic calibration only, conditional on §6 pre-dispatch PASS. Confirmatory execution remains expressly unauthorized.

### 17.1 Authorization interpretation

The authorization covers calibration-only population/roster construction, assignment draws, potential outcomes, assigned-arm observations and calibration analyses, but only after the plan, source/code identities, seed separation, statistical criteria, runtime budget and dedicated workflow have passed a read-only audit. The authorization is not itself a dispatch and does not waive the frozen DEC-C10-105 protocol.

### 17.2 Read-only inspection findings

The current branch contains:
- the accepted 27 design-only sensitivity/boundary plan structure (19 central/one-factor plans and 8 joint boundary/interaction plans);
- the direct-Z_T potential-chain orchestrator and a separate explicit assignment/observed-estimation boundary;
- the DGP source/graph/partition/roster builder and content-addressed parameterization manifest;
- the accepted Bernoulli(0.5) cluster HT/Hoeffding and ideal-complete S3 contracts;
- the post-seal evaluator-only Layer-B implementation;
- technical contract/replay validation recorded in the preceding sections.

The following are **not** present as a completed calibration execution package:
1. A direct-Z_T-native population/world builder and a fully materialized, calibration-only `DirectZTExperimentPlan` input set. The current end-to-end integration fixture obtains a baseline `SyntheticWorldBundle` from the legacy theta_A fixture factory; that fixture is acceptable for software contract tests only and must not be repurposed as the scientific direct-Z_T calibration population.
2. A materialized q_X target roster and source-derived U_G cluster partition for calibration. Consequently actual cluster masses, (C_{eff}), factorial cell support and realized Hoeffding radius are not yet available.
3. Frozen calibration replicate counts, seed commitments and a calibration identity ledger. These must be new and domain-separated from every theta_A and confirmatory identity.
4. A dedicated direct-Z_T calibration runner/workflow that can generate calibration-only outcomes and replay them without importing or invoking the confirmatory theta_A runner.
5. A measured runtime/resource profile for the actual direct-Z_T builder, assignment, potential-chain and observed-estimator path.
6. A pre-dispatch audit artifact binding the exact calibration plan, source coverage, code, seed plan and workflow blob.

### 17.3 Statistical calibration policy

DEC-C10-106 does not invent a single minimum relevant effect. The calibration plan must report operating-characteristic curves over a declared range of true effects, including estimator bias, Hoeffding coverage, type-I error under nulls, sign recovery, power, inconclusive intervals and abstention. Precision is evaluated from the actual cluster q_X masses, not from unit count alone. The 27 scenarios must retain null, adverse, no-first-stage, alternative-path, interference and measurement-indeterminate cases; no parameter selection may be driven by a desired positive outcome.

The E1/E2 observable Need_preZ evidence package remains an independent limitation on the substantive interpretation of Layer B. It does not authorize filtering or modifying the primary all-unit q_X estimator.

### 17.4 Dispatch disposition

```text
DEC_C10_106_AUTHORIZATION=ACCEPTED
DIRECT_ZT_PROTOCOL=FROZEN_BY_DEC_C10_105
DIRECT_ZT_TECHNICAL_CONTRACTS=PASS
DIRECT_ZT_CALIBRATION_PLAN=NOT_YET_MATERIALIZED
DIRECT_ZT_CALIBRATION_WORLD_AND_QX_ROSTER=NOT_YET_MATERIALIZED
DIRECT_ZT_ACTUAL_CLUSTER_PRECISION=NOT_COMPUTABLE
DIRECT_ZT_REPLICATE_AND_SEED_PLAN=OPEN
DIRECT_ZT_RUNTIME_PROFILE=NOT_MEASURED
DIRECT_ZT_CALIBRATION_WORKFLOW=NOT_IMPLEMENTED
DIRECT_ZT_READ_ONLY_PRE_DISPATCH_AUDIT=BLOCKED
DIRECT_ZT_CALIBRATION_DISPATCH=NOT PERFORMED
DIRECT_ZT_CONFIRMATORY_EXECUTION=NOT AUTHORIZED
```

**Disposition:** `CALIBRATION_AUTHORIZED_CONDITIONALLY / PRE_DISPATCH_BLOCKED_PENDING_NATIVE_DGP_AND_EXECUTION_PACKAGE`.

The next implementation is not another redesign of the statistical protocol or another test-fixture suite. It is the calibration-only native population/plan materializer and its dedicated runner/workflow, followed by a read-only pre-dispatch audit. No assignment, scientific world or calibration outcome has been generated under DEC-C10-106 at this point.
