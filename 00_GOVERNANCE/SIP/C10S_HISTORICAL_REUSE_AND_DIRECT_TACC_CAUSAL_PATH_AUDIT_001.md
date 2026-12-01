# C10-S — Historical Reuse and Direct ΔT_acc Causal-Path Audit 001

**Status:** DESIGN-ONLY HISTORICAL RECONSTRUCTION / SOURCE AUDIT — REUSE MAP; NO NEW DESIGN OR EXECUTION  
**Date:** 2026-12-01  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Canonical governance:** `main` README recovered and applied; main remains source of truth. Historical C10-S design branch `research/c10-s-consolidation-draft` and current prototype branch inspected separately.  
**Purpose:** Determine whether TGCV already contains the conceptual, methodological, synthetic and software components required to test a causal contribution of a direct structural intervention changing `ΔT_acc), and prevent unnecessary reconstruction.  
**Execution:** no code changed, no tests/CI/workflows run, no DGP or data generated, no assignments/calibration/scientific execution. No main, RMA, Matrix, traceability or STATUS write.

## 1. Executive conclusion

**Substantial prior work exists. Rebuilding the Value bridge, the general causal estimand architecture, the B1/V_CONT rule, or the generic Reach/trajectory/EventHistory components would duplicate work.**

The repository already contains:

1. A full C10-D1 causal accessibility-to-Value protocol with the general estimand `θ_A(q)`, intervention/version requirements, potential-outcome logic, direct-path/alternative-path controls, support, interference and mediation boundaries.
2. An accepted, bounded synthetic Value dimension for C10-S variant B: `VCONT-B1-MIN`, with B1 as beneficiary perspective, a focal consequence (continuity of effective admission capability), an ordinal valuation rule, and `V_cont_truth` as its measurement representation.
3. An accepted focal estimand `θ_A(q_X^*,r_common;V_cont)` (DEC-C10-103), distinct from the D2 package ITT.
4. An integrated synthetic benchmark with randomized `Z` and randomized `G), paired potential `V_cont` outcomes, `ΔT_acc` first-stage vectors, Reach/trajectory logic, common exogenous variables, B1-like interval evidence, S3 observation, Analyzer, Evaluator, and substantial software tests.
5. Existing structural-intervention precedents and causal-design rules from SWIM, C09/KGFS and D5.2-S.

**But the exact direct structural intervention requested now is not yet demonstrated by those assets.** The current integrated benchmark's `G` path directly constructs a focal `delta_vector` from assignment `g`; it does not yet intervene on independently represented upstream `S,C,L` conditions and then reconstruct accessibility with an independent frozen `P_τ(S,C,L)`. It also permits a direct `G → V_cont` term. Its own contract explicitly says `ITT_G` is not `θ_A` and keeps `theta_a_truth=None`.

Thus the correct conclusion is **reuse and adapt, not start over**. The remaining work is a narrow integration/identification gap, not a missing conceptual architecture.

## 2. Canonical and historical sources recovered

### 2.1 C10-D1 — general causal contribution protocol

`00_GOVERNANCE/SIP/C10_D1_CAUSAL_ACCESSIBILITY_VALUE_PROTOCOL_DRAFT_001.md` (historical research branch; ~194 KB) already defines:
- the target question: the contribution to Value specifically attributable to modification of accessible transformation space;
- distinct objects for intervention/policy `Z/π`, structural response `A=ΔT_acc`, execution `τ`, Reach, trajectory, Outcome and independently evaluated Value;
- `θ_A(q)=E[V^{q,g_1}]-E[V^{q,g_0}]`, under a common feasible regime `q), with explicit policy versions and target population;
- the requirement that assignment to `Z` does not automatically randomize `A` or establish exclusion;
- intervention-version equivalence, alternative pathways, support/positivity, temporal confounding, interference, measurement and identification;
- the rule that a total intervention effect is not automatically an accessibility-specific effect;
- the need to keep Value independent of accessibility/outcome construction and to allow positive, null, negative and heterogeneous results.

Sections 17.5–17.8 are particularly relevant: distinguish manipulable intervention, structural accessibility response and execution; do not define abstract “increase T_acc” as a treatment without a realizable intervention; and do not claim a pure accessibility effect if policy versions differ through other Value-relevant pathways.

**Disposition:** reuse as the governing conceptual/estimand architecture. Do not write another generic C10-D1 protocol.

### 2.2 Value bridge already accepted for C10-S variant B

Historical branch sources:
- `C10_S_VCONT_B1_VALUE_BRIDGE_ADMISSIBILITY_AUDIT_GATE_126_DRAFT_001.md`
- `C10_S_B1_NEED_PREZ_VCONT_CONSEQUENCE_RECONCILIATION_GATE_127_DRAFT_001.md`
- `C10_S_VCONT_MINIMUM_SYNTHETIC_VALUATION_RULE_GATE_128_DRAFT_001.md`
- `C10_S_GATE_128_ACCEPTANCE_AND_GATE_129_ROUTING_ADDENDUM_DRAFT_001.md`
- `C10_S_OUTCOME_VALUE_OPERATIONALIZATION_RECONCILIATION_DRAFT_001.md`
- `C10_S_B2_B3_BENEFICIARY_OUTCOME_VALUE_RECONCILIATION_DRAFT_001.md`

The recovered decisions establish:
- DEC-C10-099: `V_cont` selected as the sole provisional minimum Value dimension for variant B.
- DEC-C10-100: `V_cont_truth(i)=(1/K)Σ_k A_B1(i,k)`, equal-duration intervals, UNKNOWN propagated to bounds.
- DEC-C10-101: post-assignment observation window begins at `t0`, including provision/installation.
- DEC-C10-102: strict continuity rule within each interval.
- DEC-C10-103: focal estimand `θ_A(q_X^*,r_common;V_cont)`; its selection does not establish identification.
- Gate 127: B1's accepted minimum functional purpose is maintaining an available service capable of admitting requests according to ENABLED and exposing PROFILE; the focal consequence represented by V_CONT is temporal availability/continuity of that admission capability.
- Gate 128 and its acceptance addendum: the user accepted `VCONT-B1-MIN` as an ex-ante synthetic ordinal rule: from B1's stipulated perspective, greater continuity is not valued worse than lesser continuity within this dimension; `V_cont_truth` represents that bounded dimension.

This closes the historical selection/rule question for the bounded synthetic Value dimension. It does **not** establish Value contextual generality, real-user preferences, benefit net of costs/risks, business success, full service quality, measurement validity or causal identification.

**Correction to the preliminary Value→V_CONT audit:** its statement that the reviewed sources did not establish the mapping was incomplete because it did not yet recover Gates 126–128 and the B2–B3 reconciliation. The right gap is not “invent/rediscover a Value mapping”. The right gap is to carry the already accepted, bounded `VCONT-B1-MIN` rule into the new direct-intervention DGP without broadening its claim.

### 2.3 Existing integrated V_CONT benchmark and its explicit boundary

`C10_S_INTEGRATED_VCONT_ANALYSIS_CONTRACT_DRAFT_001.md` and:
- `03_EXPERIMENTS/C10-S/harness/vcont_integrated_harness.py`
- `03_EXPERIMENTS/C10-S/harness/test_vcont_integrated_harness.py`
- `03_EXPERIMENTS/C10-S/harness/focal_harness.py`

already implement a large portion of the synthetic causal/measurement/evaluation machinery.

The integrated contract explicitly states:
- `Z): randomized package assignment;
- `G): randomized synthetic intervention on the full focal accessibility-change vector (`g_A`);
- `V_cont): synthetic outcome used by the benchmark;
- `ITT_G` is a population-wide total effect of assignment to G within Z=0;
- `ITT_G` is **not** `θ_A`;
- `theta_a_truth=None` pending approved joint `g_A) policies, target distribution and independent identification/measurement specification;
- the harness tests Analyzer recovery of assignment contrasts; it does not establish real-world causal contribution of `ΔT_acc) to Value.

The source-level Generator audit (file SHA `d3ff2020fb2d78bc596dd213e40391f1c38a2c8b`) confirms:
1. It generates paired potential regimes `(z,g)` with common exogenous variables per unit.
2. `g) is randomized independently of `z`.
3. Under each `(z,g)`, the four-coordinate `delta_vector` is constructed directly from `g==1), provision success and four exogenous success draws.
4. `focal_access` is derived as `all(delta_vector)`; `reach` is `focal_access OR alternative`; `trajectory` depends on Reach and an exogenous trajectory draw.
5. The generated `V_cont) potential includes a mediated candidate term `focal_access_effect * trajectory`, **and also an explicit direct term** `focal_direct_effect * g`, alongside package, collateral, interaction and heterogeneity terms.
6. The Analyzer estimates `ITT_G_Z0_VCONT`; the Evaluator scores it against `itt_g_z0_truth), not `theta_A).
7. The evidence projection carries `delta_t_acc_observed) as four binary coordinates, but this is not an independent `P_τ(S,C,L)) reconstruction.

**Critical interpretation:** the G benchmark is a highly reusable synthetic assignment/potential-outcome/Reach/trajectory/V_CONT/Analyzer scaffold. But G currently assigns the focal accessibility-change vector by construction rather than changing upstream structural conditions from which a frozen predicate independently derives accessibility. Also, the DGP allows a direct G→V_CONT pathway. A zero value of `focal_direct_effect) in a future, explicitly governed scenario could remove that particular modeled direct path, but it would not by itself repair the missing upstream structural `P_τ) intervention or establish all material-component exclusions.

### 2.4 D2 and theta_A separation already decided

`DEC-C10S-D2-ESTIMAND-SEPARATION-001.md` and the S4-R reconciliation already distinguish:
- D2 `ITT_Z^D2`: effect of assignment to material policy package;
- first stages on `C_dep*`, `A_f*`, `D_f*` and full `ΔT_acc*`;
- `θ_A(q)` / `θ_Af(q_X^*)`: accessibility-policy contrast under a common regime;
- C4: separately defined interventional mediation;
- mechanistic request/trajectory contrasts.

They explicitly prohibit relabelling ITT, first stages or package effects as `θ_A`, or subtracting incompatible estimands to manufacture a direct/residual effect.

**Disposition:** reuse. No need to redesign estimand hierarchy.

## 3. Direct structural intervention precedents already present

### 3.1 SWIM causal intervention design

`TGCV_C09_SWIM_INTERVENTION_COUNTERFACTUAL_DESIGN_001.md` specifies:
`Z → ΔT_acc → Y`,
with a frozen candidate universe and predicate, intervention on an enabling condition, invariant native policy/scoring/observation/horizon, and a direct-effect exclusion gate. It explicitly rejects an intervention that directly commands the target trajectory.

This is a useful design template, but the original SWIM fixture was still an open pre-execution condition; it is not itself a completed C10 Value experiment.

### 3.2 D5.2-S structural-intervention rule

The direct structural intervention form already accepted in C09 is:
`Z → structural transition → ΔT_acc → downstream trajectory/Y`.
A valid intervention changes upstream structural condition(s); the same outcome-blind `U_τ/P_τ(S,C,L)` independently reconstructs `T_acc(0)` and `T_acc(1)). Material components outside accessibility must be held invariant, accounted for or treated as residual pathways.

This is the right semantic form for the present question. It is not equivalent to writing 0/1 into an accessibility label.

### 3.3 Existing empirical causal evidence is upstream, not C10 Value evidence

- C09/KGFS supplies bounded empirical causal support for structural accessibility/infrastructure change affecting subsequent trajectories, under its D5-A/D5.2-S boundary. It does not measure the C10-S V_CONT Value dimension.
- SWIM supplies bounded reconstruction/linkage and a causal intervention design template, not the C10 Value effect.
- C10C-002 reconstructs a bounded structural `T_acc^*) and tests randomized assignment on a scalar accessibility-cardinality outcome. Its negative bounded result is not a test of `θ_A→V_CONT`; the later value-linkage specification explicitly keeps ITT assignment on the real-estate endpoint separate from a causal mediator effect of `ΔT_acc`. It must not be presented as evidence that the present synthetic Value question has already been answered.
- Rust potential Reach and other structural/trajectory assets are reusable downstream components only within their own frozen semantics; they do not supply a direct structural intervention plus Value outcome.

## 4. Current direct-T_acc prototype branch: what it adds and what remains

Current branch: `research/c10-s-accessibility-value-prototype`.

Previously audited work in this branch:
- 19 software modules and 370 technical tests were reported as passing primary and clean replay; those tests are technical contract validation, not scientific evidence.
- Existing Reach, trajectory, generic EventHistory materialization and B1 interval adjudication are candidates for reuse with adaptation.
- Existing direct-`Z_T` treatment/potential path, direct-`Z_T` EventHistory adapter and `theta_T) truth/evaluator are not implemented.
- The focal `TAU-FOCAL` atom currently stores the accessibility state consumed by Reach. The audited path copied the atom state into `accessible_state`; it did not independently calculate a frozen `P_τ(S,C,L)`.
- Consequently, assigning the atom 0/1 would be assignment to the derived accessibility label, not a demonstrated upstream structural intervention.

The selected `PKG-FOCAL-v1` admission-management module is a candidate mechanism for the bounded synthetic service, not a Value outcome definition and not a guarantee of B1/V_CONT improvement.

## 5. Reuse matrix — avoid rebuilding

| Required capability | Existing asset | Reuse decision | Remaining adaptation/gap |
|---|---|---|---|
| General causal question / `θ_A(q)` | C10-D1 protocol | REUSE | Instantiate for the exact bounded intervention and V_CONT scope |
| Bounded Value dimension | DEC-C10-099…103; Gates 126–128; B2–B3 | REUSE AS ACCEPTED | Carry VCONT-B1-MIN forward; do not redesign or generalize |
| Assignment/potential outcome scaffold | Integrated V_CONT Generator | REUSE WITH ADAPTATION | Replace direct g→delta-vector assignment with structural upstream intervention and independent Pτ |
| Randomized G and first-stage vector | Integrated harness | REUSE AS BENCHMARK/DIAGNOSTIC | Do not call ITT_G theta_A |
| Common exogenous pairing | Integrated harness | REUSE | Reconcile keys/world identities to direct structural intervention |
| Reach / trajectory engine | Existing C10-S components | REUSE WITH ADAPTATION | Feed independently reconstructed T_acc potentials |
| V_CONT interval truth / B1 adjudicator | Existing B1/EventHistory contracts | REUSE WITH ADAPTATION | Ensure actual effective-service truth and exact VCONT-B1-MIN link; preserve UNKNOWN/bounds |
| S3 capture / Sealer / Analyzer / Evaluator | Integrated V_CONT harness/package | REUSE WITH ADAPTATION | Direct-Z_T evidence/provenance; measurement validity remains open |
| Direct structural intervention | D5.2-S, SWIM design, current Uτ/Pτ audits | REUSE PRINCIPLE, NOT COMPLETE INSTANCE | Specify upstream structural coordinate(s), material components and Pτ |
| Direct `Z_T) potential path/EventHistory | Current prototype audit | NOT YET AVAILABLE | New adapter keyed by unit × direct intervention × common-R |
| `theta_T)/`theta_A) evaluator | C10-D1/DEC-C10-103 conceptual contracts | NOT MATERIALIZED FOR DIRECT Z_T | Separate truth oracle from Analyzer; preserve estimand identity |
| General empirical C10 Value evidence | None | NOT AVAILABLE | Synthetic result remains DGP-bounded; real-world evidence is separate |

## 6. What the next work should and should not do

### Do not redo

1. Do not invent a new generic Value construct or reselect the Value dimension.
2. Do not recreate the V_CONT→B1→Value bridge from scratch.
3. Do not rebuild randomization, paired potential-outcome arrays, common exogenous variables, Analyzer/Sealer/Evaluator or the generic V_CONT benchmark.
4. Do not clone D2 or `g_A` and relabel it `Z_T`.
5. Do not reuse the original theta_A 10,000-identity bank for the new intervention estimand.
6. Do not claim C10 is closed, or that a synthetic positive proves general/real-world Value causality.

### Focus the remaining work

1. **One integrated source-to-estimand crosswalk:** map C10-D1 `θ_A(q)`, DEC-C10-103, VCONT-B1-MIN, the existing G benchmark and the current direct-`Z_T) prototype. Avoid another broad methodology document.
2. **Structural intervention specification:** select defensible upstream structural coordinate(s) for `TAU-FOCAL`; define `U_τ/P_τ(S,C,L)) outcome-blind; show that treatment changes those conditions and accessibility follows from the same predicate.
3. **Adapt the existing potential generator:** preserve common-R, Reach, trajectory and V_CONT generation, but derive accessibility independently and explicitly model any residual/direct paths.
4. **Adapt EventHistory and measurement:** use the existing B1/V_CONT rule and observation architecture; keep truth, S3, Analyzer and Evaluator separate. S3 measurement limitations remain a separate gate.
5. **Identify the bounded estimand:** decide whether the intervention identifies the effect of a specific structural package, an accessibility-policy contrast `θ_A(q_X^*,r_common;V_cont)), or only an assignment ITT. Do not rename one as another.
6. Only after design reconciliation and explicit authorization may implementation or scientific execution be considered.

## 7. Required correction to the preliminary Value audit

The earlier `C10S_VALUE_VCONT_B1_CONSTRUCT_AND_CAUSAL_ATTRIBUTION_TRACEABILITY_AUDIT_DRAFT_001.md` should be treated as preliminary and incomplete in its historical source recovery.

The new evidence establishes that the bounded Value rule was already selected and accepted. The remaining question is **not** whether to invent a V_CONT valuation mapping, but whether the new direct structural intervention and adapted DGP validly instantiate that accepted mapping and identify its causal effect. A subsequent correction/addendum should preserve the earlier file as a historical draft rather than silently overwrite its recorded audit.

## 8. Authorization boundary

This is a historical reconstruction and read-only source audit. No code, tests, DGP, data, assignments, calibration, sample-size decisions, CI/workflow dispatch or scientific execution was performed or authorized.

`scientific_execution=false`  
`DGP_generation_authorized=false`  
`calibration_authorized=false`  
`workflow_dispatch_authorized=false`  
`main_write_authorized=false`  
`claim_promotion_authorized=false`

**Disposition:** `HIGH_REUSE_CONFIRMED / VALUE_BRIDGE_ALREADY_ACCEPTED_FOR_BOUNDED_SYNTHETIC_DIMENSION / GENERAL_CAUSAL_ARCHITECTURE_ALREADY_DEFINED / DIRECT_STRUCTURAL_PTAU_AND_THETA_A_PIPELINE_NOT_YET_MATERIALIZED / NO_REBUILD`.
