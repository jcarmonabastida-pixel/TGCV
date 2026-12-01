# C10-S — Direct-Z_T Adapter Implementation Feasibility Review (Draft 001)

**Status:** READ-ONLY SOURCE REVIEW / DESIGN RECOMMENDATION — NOT IMPLEMENTED, NOT FROZEN  
**Date:** 2026-12-01  
**Branch:** research/c10-s-accessibility-value-prototype  
**Scope:** exact code compatibility and minimum file-by-file implementation boundary for direct randomized Z_T.  
**At review time:** no code, tests, fixtures, DGP/data, calibration, assignments, roster or workflow dispatch had been created or run. Subsequent implementation progress is recorded in §7.5.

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