# C10-S — Direct-Z_T End-to-End Interface Specification (Draft 001)

**Status:** SCHEMA-ONLY DESIGN CONSOLIDATION — NOT FROZEN; NOT APPROVED FOR IMPLEMENTATION OR EXECUTION  
**Date:** 2026-12-01  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Canonical scientific boundary:** C09 = PASS — bounded empirical causal support; C10 `ΔT_acc → ΔV` = OPEN  
**Governance basis:** `00_GOVERNANCE/README.md`, `CHATGPT_BOOTSTRAP.md`, `CANONICAL_STATE.json`, `STATUS.md` on `main`; RMA v3.38; Evidence→Claim Matrix v1.47; traceability v3.38; adopted D5.2-S.  
**Historical inputs consolidated:** direct-`Z_T` field dictionary §§2.8–2.11; two-arm structural manifest; assignment/potential-outcome contract; source-field coverage report §§19–20; deployment-slot material-path audit; `TAU-FOCAL` structural and functional drafts; Gate 131 / Gate 154 boundaries.  
**Execution:** no code, tests, fixtures, DGP/data, calibration, assignments, roster, workflow dispatch or scientific execution created or run.

## 1. Purpose and disposition

Consolidate the already proposed direct structural-accessibility experiment into one end-to-end logical interface contract, without reopening the selected `TAU-FOCAL` transformation, `PKG-FOCAL-v1` service admission-management function, K1–K7 condition semantics, or the accepted B1 scoring rule.

The primary scientific question remains whether a randomized intervention that changes the structural availability of `TAU-FOCAL`, independently reconstructed through canonical `U_τ/P_τ/T_acc`, causes a change in the bounded Value dimension operationalized by `V_CONT).

**Disposition:** the documentary interface can now be consolidated, but the schema is not frozen, source coverage is not PASS, no direct-`Z_T` implementation exists, and no implementation or scientific execution is authorized.

This document is a single consolidation of prior design work, not a new experiment, a new semantic definition, or a claim that the proposed records already exist in executable source.

## 2. Frozen conceptual chain and identities

The intended causal ordering is:

`Z_T → K7/C_deploy_slot → P_τ(S,C,L) → T_acc → Reach → Trajectory → scheduled claim request → optional actual attempt → receipt/verification → installation → configuration validation → activation → controller runtime → FunctionalState/EventHistory → B1 → V_CONT`.

The following identities remain distinct:

- `U_τ={TAU-FOCAL}`: ex-ante candidate universe.
- `TAU-FOCAL`: capability-acquisition transformation for the designated synthetic service.
- `PKG-FOCAL-v1`: service admission-management module.
- `Z_T`: new randomized structural-intervention assignment; not D2-Z and not a `g_A` coordinate.
- `C_deploy_slot`: derived from verified K7 claim entitlement; not a free Boolean, general resource, or installation privilege.
- `P_τ`: deterministic, binary, pre-attempt admissibility predicate applied to the same frozen candidate and `S,C,L` rules in both potential arms.
- `T_acc(z)`: derived candidate membership; never directly assigned.
- `θ_T(q_X)`: new direct-intervention total-effect estimand; not historical `θ_A`.
- `V_CONT`: accepted bounded operationalization of the admission-continuity dimension of TGCV Value; not all Value or `V_H`.

The intervention changes only the dedicated claim entitlement K7 before predicate evaluation. K1–K6, opportunity, owner, scheduler, agent, request schedule, package identity/integrity, authorization, resources, permissions, interfaces and non-target service processes must remain invariant. If that cannot be evidenced, isolated accessibility attribution is blocked; only a bounded intervention-package effect may remain interpretable.

## 3. Record graph and ownership

The logical experiment consists of the following record families. These are proposed interfaces, not existing Python classes.

### 3.1 Design-level records

**A. `DirectZTDesignIdentity` — immutable design header**

Owns:
- world/DGP/intervention IDs and versions;
- `τ`, `U_τ`, transformation-card and package-card IDs/digests;
- `P_τ` rule ID/version/digest and canonical construction reference;
- analytical-level `L` ID/version/digest;
- Reach and trajectory rule versions;
- functional-mechanism and EventHistory schema versions;
- B1 rule, IntervalGrid, observation-regime and V_CONT definition identities;
- estimand ID and target-support definition ID.

No unit-level outcome, assignment realization or evaluator truth belongs in this header.

**B. `AnalyticalLevelDefinition` — frozen domain boundary**

Owns system/service boundary, unit of analysis, transformation granularity, admissibility constraints, dependencies/interfaces, applicable resource constraints, inclusions/exclusions, assumptions and effective time. `scope_ref` in evidence envelopes may narrow an assertion within L but must never replace or mutate L.

### 3.2 Unit and potential records

**C. `DirectZTUnitBaselineEvidence` — shared pre-Z baseline**

One immutable record per final randomization/interference unit. Owns:
- baseline history and target/service identity;
- K1–K6 evidence references and digests;
- common pre-existing opportunity, owner, scheduler and fixed window;
- non-rivality and interference-cluster proof;
- resource/operator/tool/permission/queue/priority/capacity invariance manifests;
- common exogenous deployment-claim-request schedule;
- service-enabled process, service request process, admission policy and baseline-controller mechanism references;
- common-randomness design reference;
- baseline snapshot and cutoff clocks;
- support eligibility flag (not the q_X weight).

K1–K6 evidence and all common baseline manifests must be identical across the two potential arms.

**D. `DirectZTArmEntitlementEvidence` — arm-specific K7 evidence**

One per baseline unit × potential arm. Owns:
- potential-arm key;
- authoritative scheduler/token-registry snapshot;
- K7 issuer, token identity, signature, subject, package, target, opportunity, window, validity and non-transferability evidence;
- claim-only scope and evidence cutoff;
- derived `C_deploy_slot` value.

K7 must not grant IAM role, install privilege, credentials, compute, staffing, queue priority, service capacity or access to unrelated interfaces. K4 remains independently checked by the installer and byte-identical across arms.

**E. `DirectZTPredicateEvidenceBundle` — independently derived structural result**

One per baseline unit × potential arm. References the shared baseline and arm-specific K7 evidence, then stores:
- candidate-membership guard result;
- K1–K7 leaf results and source references;
- deterministic binary `P_τ` result;
- rule version, evaluation time, completeness attestation and digest.

Canonical `P_τ∈{0,1}`. Evidence evaluation may be UNRESOLVED when a source is incomplete, but unresolved evidence is not a third truth value of the canonical predicate. Such a unit fails pre-assignment positive-support preflight; it must not be coerced to TRUE or FALSE. For an eligible primary pair, all required evidence is complete, K1–K6 are TRUE in both arms, K7 is FALSE in arm 0 and TRUE in arm 1, and candidate membership is valid. The same predicate is applied in both arms. The evaluator does not read the assignment label, Reach, trajectory, realization or outcomes.

**F. `DirectZTCommonRandomnessCertificate` — paired exogenous coupling**

Owns:
- common-randomness regime ID/version;
- per-process coupling rules and stream identities;
- baseline/service-enabled, service-request, baseline-controller and other exogenous draw commitments;
- pair key and fingerprint;
- explicit exclusions of assignment randomness and historical `theta_A` seed banks.

The existing `RCommonPairCertificate` is `g_A)-specific and cannot be reused as this typed object. Its pairing principle may be reused, but the new certificate must be independently keyed and validated.

**G. `DirectZTPotentialKey` and `DirectZTPotentialRecord` — downstream potential world**

Keyed by world/DGP × unit/history × intervention version × `Z_T` potential arm × common-R fingerprint. References the predicate bundle and stores derived `T_acc(z)`, structural snapshot, Reach, trajectory and downstream event/history references. No D2-Z or `g_A` treatment identity may appear as a substitute for `Z_T`.

**H. `DirectZTAssignmentRecord` — realized randomization**

Separate from the potential evidence records. Owns final randomization unit, stratum if any, known assignment probability `p_i), realized `Z_T), assignment stream `R_assign), assignment time and observed-potential reference. Requires `0<p_i<1) for every positive-mass target unit. The value 0.5 remains a candidate only, not a frozen choice.

### 3.3 Outcome, truth and observation records

**I. Evaluator-only `DirectZTQXTruthBundle`**

Owns the frozen q_X weights, paired evaluator-only potential outcomes, exact `θ_T_truth(q_X)`, support checks and truth digests. q_X weights and potential-outcome truth must not be visible to assignment generation, Generator-side functional mechanisms, Analyzer or estimator.

**J. `DirectZTObservedEvidenceBundle` and Analyzer boundary**

Owns passive observations, event/observation/ingestion times, coverage, provenance and measurement-regime identity. Gate 131 remains open for imperfect S3. An ideal-perfect-complete synthetic regime may be proposed only as an explicit synthetic assumption and must still materialize a passive observation record; it is not permission to expose Generator truth to Analyzer.

**K. `NeedPreZBaselineSidecar`**

Owns the separately reserved pre-Z Need truth and S7 observation evidence. It is not a K1–K7 input, P_τ input, assignment covariate, primary estimator filter or primary q_X weight. Any Layer B analysis among `Need_preZ=1` requires its own formal compatibility decision with DEC-C10-095…103 before implementation.

## 4. Canonical nesting and immutable references

The logical reference graph is:

`DirectZTDesignIdentity`
→ `DirectZTUnitBaselineEvidence`
→ paired `DirectZTArmEntitlementEvidence[z]`
→ paired `DirectZTPredicateEvidenceBundle[z]`
→ paired `DirectZTPotentialRecord[z]`
→ paired downstream EventHistory
→ evaluator-only `DirectZTQXTruthBundle`.

The `DirectZTCommonRandomnessCertificate` is referenced by the shared baseline and both potential records. `DirectZTAssignmentRecord` points to the design, unit and observed potential arm but is not embedded as an input to P_τ. `DirectZTObservedEvidenceBundle` is a separate Analyzer-visible projection. `NeedPreZBaselineSidecar` remains separate from the structural and treatment records.

All references must be immutable IDs plus content digests. No record may silently inherit an identity from D2 or `g_A`. Potential-arm objects are separate immutable records; they must not be constructed by mutating one shared object in place.

## 5. Evidence authorities, temporal cutoffs and predicate firewall

### 5.1 K1–K7 authority separation

- K1 candidate/package/target identity: frozen transformation card and target/service registry.
- K2 source state: complete pre-Z service/package/capability inventory.
- K3 compatibility/dependencies/interfaces: versioned compatibility assessment and dependency/interface manifests.
- K4 install/configure/activate authorization: independent IAM/target authority, fixed principal and scope, valid before assignment.
- K5 artifact integrity: exact package digest, signature, signer and trust-root verification.
- K6 configuration prerequisites: frozen pre-deployment target configuration and package-declared schema/API/config requirements.
- K7 deployment claim entitlement: separate scheduler entitlement authority and authoritative token registry. K7 is claim-only; installer independently rechecks K4.

K1–K6 evidence IDs/digests must be byte-identical across arms. K7 is the only pre-deployment evidence family allowed to differ by arm.

### 5.2 Clock order

Use distinct clocks; do not collapse them into one `t_Z`:

`t_baseline_snapshot < t_randomized ≤ t_intervention_applied ≤ t_P < t_scheduled_opportunity ≤ t_actual_deployment_attempt`

The final event exists only if an actual attempt occurs. The scheduled claim request/opportunity is common and exogenous; an actual deployment attempt is downstream and may occur in one arm and not the other. The same claim-request schedule must be used in both potential worlds. In arm 0, the request is rejected only because K7 is absent; in arm 1, it is claim-eligible only because K7 is present. The attempt itself is not forced by assignment.

### 5.3 Predicate exclusions

P_τ may read only the frozen candidate card, L and pre-attempt S/C evidence represented by K1–K7. It must not read:
- assignment label as a shortcut;
- D2 `c_resource`, `C_dep*`, `A_f_post`, D2-Z or `g_A);
- actual claim acceptance, deployment attempt, receipt, install, configuration completion, activation or controller runtime;
- Reach, trajectory, EventHistory, B1, V_CONT, S3 or any downstream outcome;
- Need_preZ, q_X weights, evaluator truth, future information or observed post-treatment state.

A failed deployment does not retroactively remove accessibility. A successful deployment does not prove accessibility except through the independently evaluated predicate.

## 6. Material-path and interference contract

The intended K7 intervention is a resource-neutral, exclusive entitlement to claim one already-existing deployment opportunity for the same package, target and window.

The following must be evidenced before an isolated-accessibility interpretation is allowed:
- opportunity exists before assignment;
- opportunity owner maps one-to-one to the final randomization/interference unit;
- opportunity is non-rival across units, or assignment is at the shared-resource cluster level;
- scheduler, operator, tools, queue, priority, capacity, compute, storage, network, staff, budget, information, authorization and service demand are invariant;
- K7 issuer is separate from IAM/K4 and cannot mint privileges;
- the installer re-checks K4 independently after claim acceptance;
- token presence/absence is established by complete authoritative registry evidence, not inferred from search failure;
- claim-request schedules are identical under common R;
- any arm-specific actual attempt and realization event is downstream of K7 claim adjudication.

If any material non-accessibility component changes, classify the result as `θ_T_pkg` (intervention-package effect) or abstain from isolated accessibility attribution. Do not repair contamination by statistical adjustment after observing outcomes.

## 7. Downstream functional and EventHistory interface

After independently derived `T_acc(z)), the direct potential record binds Reach and trajectory using the same baseline history and common exogenous coupling. A new direct-`Z_T` adapter is required; existing D2/`g_A` wrappers remain unchanged.

The downstream event log must preserve distinct events for claim adjudication, actual attempt, receipt/integrity, installation, configuration validation, activation, controller evaluation, decision emission, fault, recovery and rollback. Generic EventHistory may materialize a fully specified functional path; it does not generate the causal mechanism.

The functional mechanism must preserve:
- independent service-enabled process `E_h(t)), common across paired potential arms;
- frozen admission policy and eligible service-request process, common across arms;
- baseline controller process and exogenous fault draws, paired under common R;
- module runtime/policy freshness separate from B1 FunctionalState;
- request-level decisions separate from persistent B1 `admission_behavior`;
- persistent mode transitions only when supported by a recorded controller/operational event and explicit state-projection rule.

Only a healthy, active, configured and validated controller evaluation may update the persistent mode to the policy target derived from the independent enabled state. Fault/stale/timeout/fallback behavior follows a separate ex-ante rule and may preserve a prior state, create a non-compliant state or remain UNKNOWN. Assignment, P_τ, T_acc, Reach, trajectory, installation or activation alone must never write a B1-compliant state.

The unchanged B1 adjudicator receives only the completed FunctionalState/EventHistory path. It continues to score the temporal continuity of the admission capability, the bounded Value dimension accepted for this experiment. It does not measure broad service quality, demand satisfaction, throughput, user welfare, productivity, economic value or all TGCV Value. Gate 154's admission-only temporal scope and the criterion-alignment risk must accompany interpretation.

## 8. Estimand, truth and estimator boundary

The primary Layer A target remains:

`θ_T(q_X)=Σ_i q_i[V_CONT_i(1)-V_CONT_i(0)]`.

This is the q_X-standardized total effect of the assigned structural intervention under the specified synthetic DGP. It can be interpreted as isolated structural-accessibility contribution only if the K7-only changed-field manifest, material-path invariance, derived first stage and all required identification gates pass. Otherwise it is only an intervention-package effect or is not identified.

The randomized estimator must use the final approved assignment probabilities and design-matched variance procedure, fixed before calibration/confirmatory execution. The candidate q_X-weighted Horvitz–Thompson estimator remains subject to that final design. Do not adjust the primary estimator for post-treatment Reach, trajectory, claim, installation, activation, controller behavior or B1 outcome.

Keep separate:
- `θ_T_truth`: evaluator-only exact paired-potential contrast;
- `θ_T_hat`: assignment-based estimate from the observed arm;
- operating-characteristic summaries across independently generated assignment replicates.

The Analyzer cannot access `θ_T_truth`, unobserved potential outcomes, q_X weights or Generator mechanisms.

## 9. Explicitly excluded inputs and rationale

| Excluded from P_τ / assignment / primary estimator | Reason |
|---|---|
| D2-Z and `g_A` | Different historical treatment axes and estimands |
| `C_dep*`, `A_f_post` | Downstream D2 installation/technical states; not ex-ante accessibility |
| Attempt, receipt, install, activation | Realization events after accessibility adjudication |
| Reach and trajectory | Downstream mechanisms, not predicate inputs or primary-estimator adjustments |
| EventHistory, B1, V_CONT | Outcomes; using them would be circular |
| Need_preZ | Separate reserved construct; not structural eligibility or primary estimator adjustment |
| q_X weights / truth bundle | Evaluator-only; prevent assignment/Analyzer leakage |
| S3 observations | Passive measurement evidence, not DGP truth or P_τ inputs |
| Historical theta_A roster/seeds | Different experiment identity; must remain immutable |
| PROFILE exposure | Gate 154 excludes it from temporal V_CONT score; it is not an accessibility or B1 mode field |

## 10. Required fail-closed checks before implementation can be proposed

A future implementation proposal must specify tests for:
1. exact design identity and version consistency;
2. K1–K6 byte-identical paired evidence;
3. K7 issuer/scope separation from K4;
4. authoritative opportunity existence, ownership and non-rivality;
5. exact resource/operator/tool/queue/priority invariance;
6. common claim-request schedule equality and optional arm-specific actual attempts;
7. binary deterministic P_τ recomputation with separate unresolved-evidence status;
8. no forbidden predicate inputs and no assignment leakage;
9. correct derived T_acc membership and structural snapshot binding;
10. new direct-`Z_T` potential keys and common-R certificate;
11. same baseline history and exogenous process pairing;
12. no D2/`g_A` identity substitution;
13. event ordering, runtime/fault/fallback truth and persistent-state projection;
14. EventHistory completeness, provenance and exact B1 support/grid contract;
15. B1 scorer unchanged and treatment-blind;
16. evaluator truth firewall and q_X weight isolation;
17. primary estimator/variance matches final assignment design;
18. Need_preZ sidecar separation and formal Layer B approval before any Layer B use;
19. explicit abstention on missing support, material co-intervention, unknown evidence or incomplete observation.

These are proposed acceptance checks, not tests already implemented or passed.

## 11. Reuse of the existing direct-g_A accessibility-to-V_CONT bridge

A source-level review after this interface consolidation found a substantial existing implementation path that must be reused. This changes the implementation boundary: the experiment does not need a second Reach/trajectory/EventHistory/B1/V_CONT attribution engine.

### 11.1 Existing components and their correct scope

| Existing source | Reusable function | Limitation for direct-Z_T |
|---|---|---|
| `c10s_accessibility_evidence_bundle.py` | Reuses exact cached g_A structural, Reach and trajectory potentials; fails closed when cache/support is absent | Cache keys and treatment identity are g_A, not Z_T |
| `c10s_accessibility_value_bridge.py` | Oracle-side adjudication of accessibility-specific attribution to reserved `theta_A)/V_CONT truth; verifies q_X, mapping, non-mapped coordinates, Reach/trajectory and absence of direct g_A functional paths | Does not evaluate canonical `P_τ), direct-Z_T assignment or Analyzer point recovery |
| `c10s_functional_history.py` | Explicit, versioned trajectory-to-FunctionalState rules and EventHistory materialization | Source axes are D2, G_A, G_M and TRAJECTORY; no Z_T source |
| `c10s_synthetic_components.py` | Structural snapshots/deltas, Reach, trajectories, EventHistory, interval B1/V_CONT adjudication | Current structural potential types/keys are Z/G_A, not direct-Z_T |
| `theta_a_calibration_dgp.py` | Positive, negative, null and alternative-path synthetic mechanism fixtures | These are g_A policy fixtures, not a direct-Z_T / P_τ experiment |
| `test_c10s_accessibility_value_bridge.py` | Contract tests for positive, negative, null, support failure, coordinate contamination, truth mismatch and alternative direct path | Source presence/workflow inclusion is not a test PASS or scientific execution |

The g_A fixture changes vector coordinate 0, mapped to the U/TRANSFORMATION atom `TAU-FOCAL`; the bridge checks that non-mapped policy coordinates remain fixed. The functional mechanism changes admission through the declared trajectory condition, not merely because the structural atom was added. The alternative fixture includes a direct g_A functional path and is expected to be classified as not identified.

### 11.2 What this already establishes — and what it does not

The existing bridge is a meaningful synthetic DGP-side causal-mechanism adjudicator for:

`g_A policy → structural U/TAU-FOCAL → Reach → trajectory → EventHistory → B1 → V_CONT`.

It contains positive, adverse/negative and null outcome contracts, as well as a direct-path abstention control. It is not a trivial installation-success test.

However:
- it changes a g_A policy vector and derives structural state through a mapping rule; it does not evaluate the canonical predicate `P_τ(S,C,L)` or the proposed K1–K7 evidence;
- its attribution classification reads evaluator-side reserved `theta_A) truth; it does not show that the Analyzer recovers the causal effect from observed evidence;
- the separate `vcont_integrated_harness.py` has `theta_a_truth=None`, but that fact must not be confused with the distinct `c10s_accessibility_value_bridge.py`, which consumes `theta_A) truth from the complete-world / calibration DGP pipeline;
- the exact nineteen-module workflow includes the bridge tests, but no test PASS is asserted here without a verified run result.

### 11.3 Minimum direct-Z_T adaptation — reuse, do not rebuild

The direct-Z_T implementation should retain the existing bridge's structural/Reach/trajectory/EventHistory/V_CONT algorithms and its positive/negative/null/alternative-path tests. The minimum new work is limited to:

1. a direct-Z_T randomized assignment and paired-potential identity, separate from historical `theta_A) and g_A identities;
2. K1–K7 source evidence and the canonical `P_τ) evaluator, with `T_acc) derived rather than assigned;
3. a narrow adapter that binds the two direct-Z_T structural potentials into the existing structural delta → Reach → trajectory functions;
4. a direct-Z_T functional-history adapter that reuses the existing trajectory-triggered FunctionalState rules and preserves ENABLED independence;
5. an outcome/estimand binding for `θ_T(q_X)`, keeping evaluator truth separate from Analyzer-observed evidence;
6. an Analyzer/measurement gate capable of informative identification, since a correct oracle-side bridge alone is not estimator recovery.

Do not recreate the complete-world generator, structural engine, Reach engine, trajectory generator, EventHistory materializer, interval B1 adjudicator or accessibility-to-V_CONT bridge. Do not silently relabel `theta_A` as `theta_T`; preserve the new estimand identity.

## 12. Remaining blockers and next gate

The field dictionary's ownership closure is documentary only. The following remain OPEN:
- authoritative synthetic evidence constructors/registries and completeness attestations for K1–K7;
- pre-existing opportunity, owner/unit mapping, non-rivality and resource invariance proof;
- final L content/digest and exact source evidence cutoffs;
- direct-`Z_T` common-randomness coupling algorithm and certificate;
- final assignment/interference unit, q_X support/weights, estimator variance and operating-characteristic protocol;
- formal Layer B compatibility decision;
- direct-`Z_T` P_τ/T_acc, Reach, trajectory, functional-history and EventHistory adapters;
- ideal-perfect-complete observation implementation and Analyzer truth firewall.

**Next operation:** prepare a minimal adapter specification for direct-Z_T → canonical P_τ/T_acc → existing structural/Reach/trajectory/EventHistory/V_CONT bridge, with a separate Analyzer-estimation gate. Reuse the existing g_A bridge and its positive/negative/null/alternative controls; do not rebuild the downstream engine. Do not start implementation until explicit user authorization is obtained. Scientific execution additionally requires a separate protocol freeze and explicit scientific-execution authorization.

## 12. Governance boundary

- Research-branch design artifact only; no main/RMA/Matrix/traceability/STATUS/Decision Record write.
- No source code, schema freeze, validators, tests, fixtures, DGP/data, calibration, assignments, seed/roster, workflow dispatch or scientific execution created or run.
- Existing D2, `g_A`, theta_A identities and historical records remain unchanged.
- C09 remains PASS at bounded empirical causal-support level; C10 `ΔT_acc → ΔV` remains OPEN.
