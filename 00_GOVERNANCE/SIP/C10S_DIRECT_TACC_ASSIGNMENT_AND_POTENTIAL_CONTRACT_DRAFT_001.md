# C10-S — Direct Structural Accessibility Assignment and Potential-Outcome Contract Draft 001

**Status:** DESIGN CONTRACT DRAFT — NOT APPROVED / NOT FROZEN / NOT IMPLEMENTED / NOT EXECUTED  
**Date:** 2026-12-01  
**Research branch:** `research/c10-s-accessibility-value-prototype`  
**Canonical scientific boundary:** C09 = PASS — bounded empirical causal support; C10 `ΔT_acc → ΔV` = OPEN  
**Governing method:** adopted C09 D5.2-S Structural Accessibility Intervention Extension 001  
**Source audit:** `C10S_DIRECT_TACC_SOURCE_COMPATIBILITY_AUDIT_001.md`  
**Scientific execution:** NOT AUTHORIZED  
**DGP generation / calibration:** NOT AUTHORIZED  
**Code modification:** NOT AUTHORIZED BY THIS DRAFT  
**Main write / claim promotion:** NOT AUTHORIZED

## 1. Purpose

Define the minimum treatment-assignment, structural-potential and outcome-truth contracts needed to estimate a direct randomized structural accessibility intervention in the bounded C10-S synthetic setting.

The target is the accessibility state of the named `U/TRANSFORMATION` atom `TAU-FOCAL`, initially inaccessible and made accessible by an assigned structural intervention. This is an atom-level synthetic operationalisation, not a claim that the full TGCV accessibility object across all transformations has been operationalised.

This draft follows D5.2-S: when the assigned intervention itself implements the structural accessibility transition, the primary causal estimand is the total effect of that randomized intervention. A further mediation estimator is not required merely to establish this total effect. A specific Reach/trajectory pathway claim remains a separate mechanistic question.

## 2. Binding source constraints

The design must preserve these existing contracts:

1. `StructuralAtom` has component, canonical ID, semantic type/version, tri-state state and explicit attributes.
2. `TransformationalStateSnapshot` identifies world, DGP, unit, timepoint, boundary, context, catalog, atoms and U/R/C/X completeness.
3. `TransformationalDelta` records per-component changes and identity/provenance.
4. The current snapshot/delta potential axes are `Z` and `G_A`. The new direct intervention must not be encoded as either axis by relabelling.
5. The positive fixture's existing `g_A` mapping is a trigger that modifies `U/TAU-FOCAL`; it is not the direct treatment assignment.
6. The current `theta_A` estimator, bridge, assignment bundles and historical 10,000-identity bank remain specific to the policy contrast and are not reusable as direct-`T_acc` truth or roster.

## 3. Treatment ontology and intervention versions

### 3.1 Target structural object

The treatment target is the single structural atom:

- component: `U`;
- canonical ID: `TAU-FOCAL`;
- semantic type: `TRANSFORMATION`;
- semantic version: new explicit version for the direct-intervention DGP;
- baseline state: `0` (inaccessible);
- intervention state: `1` (accessible).

The intervention changes only the atom's declared accessibility state. Its canonical identity, semantic type/version, attributes, boundary, context, catalog and all non-target atoms remain fixed.

This is admissible only if the atom's state is indeed the frozen operational representation of structural accessibility for this named transformation. It must not be interpreted as realized execution, adoption, selection, Reach, trajectory, outcome or Value.

### 3.2 Intervention pair

Define two immutable intervention versions:

- `I_T0`: retain `U/TAU-FOCAL.state=0`;
- `I_T1`: assign `U/TAU-FOCAL.state=1`.

Both versions must be materialized as coherent structural snapshots. Neither version may directly write Reach, trajectory, EventHistory, VCONT or any downstream response.

The intervention is a structural assignment, not a policy vector. No `g_A` coordinate is consulted to decide whether `I_T1` applies.

### 3.3 Intervention consistency

For each unit/history, the assigned intervention version must deterministically specify one structural state. There must be no hidden multiple versions of `I_T1` with different non-accessibility components.

If the intervention requires additional resources, permissions, infrastructure, rules or context changes beyond the focal atom, those components must be explicitly represented and classified under D5.2-S. They cannot be silently bundled into the isolated accessibility treatment.

## 4. Randomized assignment contract

Introduce a distinct assignment object, provisionally named `DirectTAccAssignmentBundle`.

Required fields:

| Field | Requirement |
|---|---|
| `assignment_id/version` | Unique immutable identity/version |
| `estimand_id` | New direct-intervention estimand identity, distinct from theta_A |
| `dgp_id/version` | New direct-intervention DGP identity/version |
| `world_id/version` | Explicit world identity/version |
| `roster_id/version` | New frozen eligible-unit/history roster |
| `unit_id` | Unique assignment unit, linked to q_X history |
| `assigned_I_T` | Exactly 0 or 1 |
| `assignment_probability` | Known, strictly between 0 and 1 for both arms in the target support |
| `randomization_stratum` | Explicit stratum, if stratified |
| `assignment_seed_ref` | Provenance reference to a new independent assignment stream |
| `assignment_sha256` | Canonical fingerprint over assignment identity and contents |

The assignment mechanism must be randomized independently of baseline potential outcomes, `g_A`, downstream variables and realized outcomes. If the experiment uses a complete paired-potential synthetic oracle for every unit, random assignment remains necessary to define and validate the estimator's assignment design; the oracle truth is not the observed randomized estimate.

No `g_A` vector coordinate may determine `assigned_I_T`. `g_A` may be held at a fixed declared neutral/reference value or omitted from the direct-intervention pipeline, but it must not be the treatment or a hidden compliance switch.

### 4.1 ITT treatment identity

Under the minimal synthetic intervention, assignment is the intervention itself: `Z_T = assigned_I_T`. The intervention operator deterministically materializes the assigned structural state.

If any future design distinguishes assignment from implementation/compliance, it must create a separate implementation variable and a separately justified estimand. Do not silently reinterpret the current assignment as a treatment-on-treated effect.

## 5. Structural potential-state contract

Extend the potential-state schema in a new version to support an explicit axis `I_T`. Do not change the meaning of existing `Z` or `G_A` records.

For every eligible unit/history `h_i`, materialize:

- baseline structural snapshot `S_i,BASELINE`;
- post-intervention potential snapshot `S_i^{I_T=0}`;
- post-intervention potential snapshot `S_i^{I_T=1}`;
- structural delta `ΔS_i^{I_T=0}`;
- structural delta `ΔS_i^{I_T=1}`.

Both potential arms must use the same:
- unit/history identity;
- world and DGP identity;
- boundary, context and catalog versions;
- U/R/C/X completeness declarations;
- all non-target atom identities, states and attributes.

Expected focal delta:
- `I_T=0`: no change from baseline `U/TAU-FOCAL.state=0`;
- `I_T=1`: exactly one declared focal modification `U/TAU-FOCAL.state: 0 → 1`.

The direct-treatment validator must reject:
- missing or duplicate focal atoms;
- unknown/incomplete focal state;
- any unregistered atom addition/removal/modification;
- changes to non-target atoms or their attributes;
- mismatch in unit/world/DGP/boundary/context/catalog identity;
- incomplete U/R/C/X declarations;
- a post-state whose focal accessibility cannot be independently reconstructed;
- any snapshot that encodes outcome, selection, execution or Value as a structural attribute.

The structural contrast must be reconstructed from the snapshots themselves, not copied from the assigned arm label.

## 6. Potential Reach, trajectory and outcome contract

For each history and each intervention arm, compute downstream potential objects through the existing structural Reach and trajectory generators, subject to input-contract validation:

`Reach_i(0), Reach_i(1)`

`Trajectory_i(0), Trajectory_i(1)`

`EventHistory_i(0), EventHistory_i(1)`

`VCONT_i(0), VCONT_i(1)`

Requirements:

1. The intervention arm's structural snapshot is the only treatment-dependent structural input.
2. Reach is derived from the structural snapshot plus the fixed Reach configuration.
3. Trajectory is derived from the corresponding Reach potential plus the fixed trajectory configuration.
4. EventHistory is generated under the pre-specified functional-history rules; no rule may use `g_A` as a proxy for the direct treatment.
5. VCONT-B1 is adjudicated using the same frozen outcome definition, horizon, interval grid and observation regime in both arms.
6. Common-R and all paired exogenous random streams are identical across the two potential arms for the same unit/history.
7. No post-treatment mediator or outcome is used to define treatment assignment or reconstruct `T_acc`.

The current pipeline is g_A-centred. It cannot be assumed compatible merely because it already generates structural, Reach, trajectory and VCONT objects. A direct-`I_T` adapter or a separate composition path is required if the existing input contract cannot consume the new potential axis without semantic overloading.

## 7. Estimand and truth contract

Primary target:

`theta_T(q_X) = E_{q_X}[VCONT_i(1) - VCONT_i(0)]`

where `VCONT_i(t)` is the evaluator-side B1 scalar potential outcome under direct intervention version `I_Tt`, and `q_X` is the frozen target-history distribution.

Required truth bundle, provisionally `DirectTAccPotentialTruthBundle`:

- estimand identity/version;
- DGP/world identity/version;
- roster and q_X identity;
- per-history potential structural snapshot IDs/hashes;
- per-history structural delta IDs/hashes;
- per-history Reach and trajectory potential IDs/hashes;
- per-history EventHistory and VCONT potential values;
- common-R identity;
- outcome rule/horizon/observation versions;
- exact q_X-weighted finite-population truth;
- canonical digest.

The truth bundle must be evaluator-only and separated from the estimator input. The estimator must not read oracle potential outcomes or the truth bundle. It receives only the randomized assignment, observed arm outcome, known assignment probabilities, q_X weights and permitted baseline fields.

The exact finite-population oracle contrast is the calibration reference, not a substitute for randomized estimation.

## 8. Estimator contract

The estimator must be newly specified for the direct randomized assignment. It must:
- estimate the ITT contrast by the declared randomization design;
- use known assignment probabilities and the frozen q_X target weights;
- account for stratification/clustering if the assignment design uses them;
- expose support failures and undefined weights rather than silently extrapolating;
- return estimate, uncertainty interval, effective support, arm counts and diagnostics;
- be tested against evaluator-only exact truth under the frozen calibration design.

Do not reuse or rename the `theta_A` policy estimator as `theta_T`. A simple difference in means is admissible only if the eventual assignment design and target weighting make it unbiased for the specified q_X estimand; otherwise use the appropriate design-weighted estimator. The precise estimator is an open design item pending the assignment unit, randomization scheme and q_X roster specification.

## 9. D5.2-S pathway and co-intervention adjudication

The primary estimand is the total effect of the assigned structural accessibility intervention. A further mediation estimator is not required merely to identify that total effect under D5.2-S.

However, the interpretation must be bounded by a complete intervention-component audit:

- components constitutive of the focal accessibility change;
- invariant non-target components;
- necessary implementation consequences;
- residual direct/alternative pathways;
- unresolved co-interventions.

If the assigned intervention changes a material non-accessibility component, the primary result may identify the total package ITT, but it cannot be called an isolated `T_acc` effect unless that component is separately randomized/measured, incorporated into the structural definition with justification, or bounded under explicit assumptions.

Reach and trajectory are required mechanism diagnostics in this synthetic architecture. Their co-variation with VCONT does not by itself identify a mediated effect. Any later pathway attribution must have its own estimand, assumptions and identification design.

## 10. Identity, provenance and non-reuse rules

The direct-intervention line requires new identities for:
- estimand;
- intervention pair and operator version;
- potential axis/schema version;
- DGP and world;
- assignment bundle;
- roster and seed stream;
- truth bundle;
- estimator and calibration protocol;
- execution artifacts, if separately authorized later.

The following are explicitly excluded:
- theta_A 10,000-identity bank and all historical/pending identities;
- theta_A assignment bundle and policy estimator;
- theta_A oracle truth;
- silent mutation of frozen DGP/world identities;
- use of a `Z` or `G_A` axis to impersonate `I_T`.

Baseline histories, q_X, common-R certificates, structural/Reach/trajectory functions and B1 outcome adjudication may be reused only after explicit input-contract compatibility checks and without changing their frozen historical identities. Any new intervention semantics must be versioned separately.

## 11. Required tests before design freeze

No tests are authorized or executed by this draft. The future technical contract should include, at minimum:

1. **Assignment independence:** `I_T` is not a function of `g_A`, potential outcomes, Reach, trajectory, EventHistory or VCONT.
2. **Operator determinism:** each intervention version yields exactly one coherent structural state.
3. **Structural isolation:** only the focal accessibility atom changes in the isolated positive fixture.
4. **Reconstruction:** the accessibility contrast is recovered from structural snapshots, not the assignment label.
5. **Potential pairing:** same unit/history, world, DGP, boundary, context, catalog, q_X and common-R across both arms.
6. **Downstream derivation:** Reach/trajectory/EventHistory/VCONT are recomputed from each arm's structural potential, not copied from g_A potentials.
7. **No bypass:** no functional rule reads `g_A` as the direct treatment; no undeclared direct treatment-to-VCONT path exists in the positive isolated scenario.
8. **Oracle firewall:** estimator code cannot access the truth bundle.
9. **Support/positivity:** both intervention arms are defined for the target histories; failures abstain/fail closed.
10. **Identity/replay:** new identities and hashes are deterministic; old theta_A identities remain byte-for-byte unchanged.
11. **D5.2-S co-intervention audit:** every changed field is classified and residual pathways are bounded or cause abstention.
12. **Scenario truth:** positive, ex-ante null, adverse, co-intervention, no-first-stage and support-failure scenarios have independently specified truths.

## 12. Open design decisions before implementation

1. Confirm the focal `U/TAU-FOCAL` atom as the intended scope of this first direct intervention, rather than a broader multi-atom accessibility-space intervention.
2. Confirm the randomization unit and whether assignment is individual, cluster or stratified.
3. Define the q_X target roster and weights for the new DGP without reusing theta_A assignment identities.
4. Decide whether `g_A` is omitted from the direct pipeline or fixed at a declared reference value.
5. Confirm whether the existing functional-history rules can be reused without any `g_A` treatment predicate or require a new direct-`I_T` trajectory rule.
6. Specify the estimator after the assignment and target-weighting design are fixed.
7. Determine whether the two existing worlds can serve as immutable baseline-history sources or whether new versioned worlds are required.
8. Define the non-confirmatory calibration plan, operating-characteristic thresholds, runtime ceiling and only then the confirmatory roster.

## 13. Gate and authorization boundary

This document is a design draft only. It does not approve or freeze the design, modify code, generate DGPs, run tests/calibration, generate assignments, dispatch workflows, alter theta_A artifacts, modify `main`, update RMA/Matrix/traceability/STATUS, or promote any claim.

Proposed gate state:
- G2-T structural atom-level representability: CONDITIONAL, per source compatibility audit;
- direct assignment contract: DEFINED AS DRAFT;
- potential-axis/schema extension: OPEN;
- outcome/estimator compatibility: OPEN;
- calibration: NOT STARTED;
- confirmatory roster: NOT FROZEN;
- scientific execution: NOT AUTHORIZED.

`scientific_execution=false`  
`execution_authorized=false`  
`DGP_generation_authorized=false`  
`calibration_authorized=false`  
`workflow_dispatch_authorized=false`  
`main_write_authorized=false`  
`claim_promotion_authorized=false`

**Recommended next operation:** a read-only contract gap review against the current pipeline composition and outcome oracle, focused on whether the new `I_T` potential axis can be introduced with a minimal adapter while leaving the existing `Z` and `G_A` contracts unchanged.
