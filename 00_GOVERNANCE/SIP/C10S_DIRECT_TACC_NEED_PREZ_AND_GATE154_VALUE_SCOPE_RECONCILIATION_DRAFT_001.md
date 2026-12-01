# C10-S — Direct Z_T Need_preZ and Gate 154 Value-Scope Reconciliation (Draft 001)

**Status:** USER-ACCEPTED TWO-LAYER DESIGN DIRECTION / NEED_PREZ CENSUS TECHNICALLY IMPLEMENTED / LAYER-B ESTIMAND FORMAL ACCEPTANCE PENDING / NO SCIENTIFIC EXECUTION  
**Date:** 2026-12-01  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Sources:** DEC-C10-095…103; Gate 128 acceptance; Gate 131; Gate 154; direct-Z_T transformation/assignment/measurement drafts.  
**Scientific boundary:** C09 bounded empirical causal support; C10 `ΔT_acc → ΔV` OPEN.

## 1. Why this reconciliation is necessary

The direct-Z_T design now specifies a causal contrast on `V_CONT`, but its Value interpretation depends on historical C10-S contracts that must not be compressed into “B1 compliance = Value”.

Two distinctions must be preserved:

1. **Need_preZ:** whether the focal B1 operational objective belongs to the baseline objectives of the particular B1/UE before Z. Its truth is explicitly stipulated per B1/UE and reserved under DEC-C10-095. It is not a causal eligibility rule, treatment, covariate, mediator or substitute for the causal population.
2. **Gate 154 scope:** the current synthetic `A_B1`/ `V_CONT` temporal adjudication covers admission/non-admission behaviour required by ENABLED. PROFILE exposure remains a contractual obligation but is outside the temporal dimension adjudicated by V_CONT because no independent PROFILE-exposure truth trajectory exists.

Consequently, a positive `theta_T` can be attributed to the accepted V_CONT dimension only within that narrower scope. It cannot be described as continuity of the complete B1 contract or as total Value.

## 2. Historical decisions recovered and binding

| Source | Accepted rule relevant to direct Z_T | What it does not authorize |
|---|---|---|
| DEC-C10-095 | One explicit, versioned, reserved baseline objective stipulation per B1/UE/package version at t−1; deterministic mapping to Need_preZ=1/0/? | No stochastic Need generator, no inference from technical state/requests/accessibility/outcomes; Need is not ITT eligibility, covariate or mediator |
| DEC-C10-096 | Need validation cohort is the census of all applicable B1/UE in the approved DGP/package roster; E1/E2 adjudicate Need independently | This census is not the causal population or an ITT denominator |
| DEC-C10-097 | Truth, observable evidence, source process, capture/loss, authority, coverage and adjudication are distinct; absence is never affirmative exclusion | No presumed MCAR/MAR, independence, rates or error parameters |
| DEC-C10-098 | One logical S7 source opportunity per UE in the Need validation census, enumerated ex ante | No guarantee of emission/capture/admissibility; no inference of observed=0 from silence |
| DEC-C10-099 | V_CONT selected as the one provisional Value dimension; it represents continuity of the effective service-admission capability under the B1 objective | Not total/contextual Value, not the ENABLED flag, not an accessibility/Reach/trajectory proxy |
| DEC-C10-100 | V_CONT truth is equal-interval mean of A_B1 in {1,0,?}, with bounds for unknown intervals | Does not establish measurement validity or identification |
| DEC-C10-101 | Window begins at t0 immediately after Z and includes provision/installation | Does not fix T*, K, resolution or duration |
| DEC-C10-102 | Strict continuity within each interval; any confirmed functional failure affects that interval | Does not fix clock/grid parameters or validate S3 |
| DEC-C10-103 | Existing theta_A causal architecture and its population/assignment hierarchy; Need validation census is distinct from causal population | Does not authorize a new direct-Z_T experiment or its execution |
| Gate 128 | VCONT-B1-MIN accepted as bounded ordinal rule: greater continuity is not valued worse within this selected dimension | Does not resolve per-unit Need_preZ, measurement, support, interference or general Value |
| Gate 131 | S3 measurement model under error/lag/missingness not identified; point identification under imperfect S3 not established | Does not permit treating absence of signal as continuity |
| Gate 154 | A_B1 adjudicates admission/non-admission required by ENABLED; PROFILE exposure is outside V_CONT temporal adjudication in current synthetic DGP | Does not support a claim about continuous PROFILE exposure or full B1 contractual compliance |

## 3. Need_preZ contract for the new direct-Z_T DGP

If the new direct-Z_T DGP retains the C10-S B1/UE Value interpretation, it must preserve the DEC-C10-095 semantic mechanism under **new direct-experiment identities**:

- one explicit, versioned, reserved baseline objective stipulation for each applicable B1/UE/package version;
- time t−1, before the direct assignment at t0;
- deterministic mapping: explicit inclusion → 1; explicit focal exclusion within a closed B1–service scope → 0; explicit semantic indeterminacy → ?;
- missing/omitted/corrupt/misbinding stipulation is an integrity/materialization block, not truth=? or truth=0;
- no stochastic Need generation;
- no derivation from covariates, configuration, compatibility, ENABLED/PROFILE, C_deploy_slot, Z_T, T_acc, Reach, trajectory, installation, requests, admission, outcomes or Value;
- reserved truth and reconstructive metadata remain unavailable to Analyzer/E1/E2; observable S7 evidence is generated separately;
- absence, non-emission, loss, failed search or incomplete coverage never means observed=0.

This semantic contract can be reused. The old roster, UE identities, source artifacts, truth records, assignment identities and theta_A seed bank cannot be reused as direct-Z_T experiment records.

## 4. Causal population and estimator boundary

Need_preZ must not be used to:
- select the direct-Z_T causal population after truth inspection;
- exclude Need=0 or Need=? units from the target roster;
- define assignment probabilities or treatment;
- replace q_X membership or the assignment/interference unit;
- serve as a post-treatment adjustment variable or mediator.

The new causal target `q_X` must be fixed from its own ex-ante population/eligibility contract, independently of Need truth/evidence and outcomes. If the applicable B1 roster is also the causal target, that relationship requires an explicit identity/binding crosswalk; the DEC-C10-096 validation census does not supply it automatically.

The primary `theta_T(q_X)) estimator must not condition on observed Need adjudication or truth. Any use of Need for a separate heterogeneity/value-relevance analysis would require a distinct estimand and explicit approval; it is not part of this primary contract.

## 5. Gate 154 consequence for V_CONT

The current outcome contract must be stated narrowly:

- `A_B1(i,k)) evaluates the required admission behaviour: ADMIT when ENABLED=true and NO_ADMISSION when ENABLED=false, under the accepted functional contract and strict interval continuity.
- PROFILE remains a declared configuration field and its declarative validity rule remains separate.
- PROFILE exposure is not part of the current V_CONT temporal adjudication.
- `V_CONT) is therefore the bounded continuity dimension for effective admission behaviour, not the complete B1 contract and not PROFILE-exposure continuity.

This does not invalidate the accepted VCONT-B1-MIN ordinal rule. It bounds its interpretation to the dimension actually adjudicated by Gate 154. A result must not claim improved PROFILE exposure, complete service quality, demand satisfaction, user welfare, net benefit or total TGCV Value.

## 6. Unresolved Value-relevance question

Gate 128 accepted the ordinal valuation rule but explicitly did not resolve Need_preZ per UE. DEC-C10-095 then fixed how Need truth is stipulated, but did not make Need a causal eligibility criterion or covariate. Gate 154 further narrowed the measured temporal outcome to admission behaviour only.

The exact mapping between the per-unit baseline-purpose truth and the interpretation of the V_CONT outcome in the new direct-Z_T causal population must therefore be made explicit before claiming Value attribution across that population. This review does **not** invent a rule such as:
- exclude Need=0 units;
- set V_CONT to zero for Need=0;
- weight V_CONT by Need;
- condition the estimator on Need=1;
- treat all units as Need=1.

Each would be a substantive new rule and may conflict with accepted decisions.

**Required disposition:** until this mapping is resolved under the applicable C10-S contracts, report the estimand as a causal effect on the measured V_CONT dimension; the stronger interpretation as a causal contribution to the valued baseline purpose remains CONDITIONAL. This is not a reason to abandon the direct structural intervention; it is a Value-construct gate that must be closed before making the Value-attribution claim.

## 7. Causal/value interpretation analysis and recommended route (proposal; not an accepted decision)

### 7.1 Two questions that must not be collapsed

The direct-Z_T design has two logically distinct targets:

1. **Causal identification target:** the all-unit, ex-ante fixed q_X effect
   `theta_T(q_X)=Σ_i q_i[V_CONT,i(1)-V_CONT,i(0)]`.
   Randomization, consistency, first stage, isolation, support, measurement and the estimator contract identify (or fail to identify) this effect. Need_preZ must not select, filter, weight or adjust this primary estimator.
2. **Value-relevance interpretation:** whether the measured continuity change concerns an objective that belongs to the baseline purpose of the corresponding B1/UE. This is a construct/normative interpretation gate, not a condition for randomization or identification of the all-unit V_CONT effect.

Therefore, a positive `theta_T(q_X)` can establish a bounded causal effect on the measured V_CONT dimension while the stronger claim "causal contribution to the valued baseline purpose" remains conditional. Calling V_CONT a selected Value dimension does not erase the per-unit objective reference explicitly preserved by DEC-C10-095 and DEC-C10-099.

### 7.2 State-by-state interpretation required by the accepted contracts

| Reserved `Need_preZ` truth | What the causal result means | Value attribution permitted by current accepted rules? |
|---|---|---|
| `1` | The focal B1 objective belongs to that unit's baseline objectives; V_CONT measures the bounded continuity dimension relevant to that objective | Potentially YES, but only within Gate 154's admission-behaviour scope and subject to the remaining measurement/identification gates |
| `0` | The focal objective is affirmatively outside that B1's baseline objectives; the same V_CONT contrast can still be causally estimated | NO attribution to that excluded baseline objective. Do not infer negative value, harm or zero total Value |
| `?` | The generator's valid baseline stipulation does not determine whether the objective belongs | Value relevance is indeterminate; do not recode as 0/1 or infer from observed evidence |
| integrity/materialization failure | No valid truth state exists | Block the affected unit/package; do not treat as `?` or silently drop it |

This table follows the existing definition of Need as objective membership, not service state, deficit, demand, installation or outcome. The observable E1/E2 adjudications remain separate and never replace reserved truth in the scientific interpretation.

### 7.3 Why neither simple shortcut is valid

- **Do not impose Need=1 on every unit.** DEC-C10-095 requires explicit per-unit stipulation and prohibits default inference; DEC-C10-096 requires a complete validation census with binary truth support. A universal all-1 setting would be an unsupported prevalence/composition choice and would defeat the accepted validation design.
- **Do not filter the primary q_X estimator to Need=1.** DEC-C10-095/096/103 explicitly separate the Need validation census from causal population/eligibility. A Need-restricted contrast would be a different estimand and cannot silently replace `theta_T(q_X)`.
- **Do not call the all-unit mean a Value effect merely because V_CONT is named a Value dimension.** DEC-C10-099 anchors it to the baseline B1 objective; Gate 128 accepts only the bounded ordinal rule; Gate 154 narrows the measured temporal component to admission behaviour and excludes PROFILE exposure from the current V_CONT score.

### 7.4 User-accepted two-layer reporting contract

The user explicitly accepted this two-layer design direction on 2026-12-01. This acceptance authorizes its use as the working design criterion on the research branch; it does not amend DEC-C10-095…103, authorize a new estimand under those decisions, or authorize implementation or scientific execution. The most defensible route is:

**Layer A — primary causal result (unchanged):**
- retain the all-unit `theta_T(q_X)` estimator and q_X population;
- report the causal effect on V_CONT for the complete target population;
- never condition this estimator on Need truth, observed Need, E1/E2, installation, activation, Reach or trajectory.

**Layer B — separate, pre-specified value-relevance analysis (new estimand; formal governance amendment still required):**
- preserve the complete Need validation census and report counts/coverage for truth `1/0/?` separately;
- define a distinct purpose-aligned target/estimand for the baseline-purpose stratum `Need_preZ=1`, with its own ex-ante q_X^+ weights, support and identification statement; do not derive it by post-hoc dropping rows from the primary estimator;
- report `Need_preZ=0` as outside the focal baseline-purpose interpretation, not as negative value;
- report `Need_preZ=?` as value-relevance indeterminate, with no imputation;
- do not create an aggregate "Value effect across mixed Need states" unless a separate normative aggregation rule is explicitly accepted in advance.

The user has accepted the two-layer direction, including the need for a separate purpose-aligned analysis. However, the purpose-aligned estimand is not approved by DEC-C10-103, and this chat acceptance does not amend that accepted Decision Record. Before implementing or executing Layer B, a formal research-branch Decision Record/amendment must specify its target population, ex-ante q_X^+ weights, identification/support requirements, multiplicity/reporting rules, and demonstrate compatibility with DEC-C10-095…103. In particular, it must resolve how a pre-treatment Need-defined target can be used for a distinct estimand without treating Need as a causal eligibility rule, covariate or mediator under the existing contracts. If the project does not want a second estimand, the conservative alternative is to retain Layer A only and state that the Value interpretation is conditional on Need_preZ support, without making a population-wide Value-attribution claim.

### 7.5 Gate 154 scope carried into every report

Even when `Need_preZ=1`, the permitted construct description is only:

**causal contribution to the bounded continuity of effective admission behaviour required by ENABLED, within the accepted VCONT-B1-MIN ordinal rule.**

It is not continuity of PROFILE exposure, complete B1 contractual compliance, full service quality, demand satisfaction, user welfare, net benefit or total/contextual TGCV Value. A future PROFILE temporal dimension requires its own independent truth trajectory, measurement and value contract; it cannot be smuggled into the current endpoint.

### 7.6 Recommendation

Do not hold up the technical first-stage/diff validator on this interpretation question, but do not claim Value attribution from its PASS. Keep the validator and the Need/value-relevance gate as separate workstreams:
- the validator can establish whether the randomized structural intervention really isolates the accessibility change;
- the Need/value-relevance decision determines which bounded normative conclusion may be drawn from a causal V_CONT effect.

**User-accepted working disposition:** `TWO_LAYER_REPORTING_DIRECTION_ACCEPTED / PRIMARY_ALL_UNIT_THETA_T_UNCHANGED / PURPOSE_ALIGNED_LAYER_B_REQUIRES_FORMAL_DECISION_AND_QX_PLUS_CONTRACT / NEED_PREZ_NOT_PRIMARY_ELIGIBILITY_OR_ADJUSTMENT / GATE154_ADMISSION_ONLY_SCOPE / NO_UNBOUNDED_VALUE_CLAIM`.

No code, schema, roster, truth, evidence, data, calibration or execution is authorized by this proposal.

## 8. Authorization boundary

This is a research-branch historical reconciliation only. It does not modify DEC-C10-095…103, Gate 128, Gate 131, Gate 154, main, RMA, Matrix, STATUS or TGCV Core. It does not authorize implementation, DGP generation, calibration, assignments, roster creation or scientific execution.

`scientific_execution=false`  
`DGP_generation_authorized=false`  
`calibration_authorized=false`  
`workflow_dispatch_authorized=false`  
`main_write_authorized=false`  
`claim_promotion_authorized=false`

**Disposition:** `USER_ACCEPTED_TWO_LAYER_DESIGN_DIRECTION / LAYER_A_PRIMARY_ESTIMAND_PRESERVED / LAYER_B_FORMAL_GOVERNANCE_AMENDMENT_REQUIRED / GATE154_VCONT_SCOPE_BOUND / DIRECT_ZT_THETA_T_DESIGN_REMAINS_DESIGN_ONLY`.

---

## 8. Layer-B estimand formalization proposal — 2026-12-01

The research-branch implementation now materializes the reserved deterministic Need_preZ truth census under DEC-C10-095/096. It does not expose this census to the Analyzer or use it in the primary q_X estimator.

To complete the previously user-accepted two-layer reporting direction, the proposed secondary target is the normalized q_X mass over the pre-Z objective-membership subset:

[
Q_+=\sum_i q_i\mathbb{1}(Need_{preZ,i}=1),
\qquad
q_i^+=\frac{q_i\mathbb{1}(Need_{preZ,i}=1)}{Q_+},
\qquad
\theta_T(q_X^+)=\sum_iq_i^+[V_{CONT,i}(1)-V_{CONT,i}(0)].
]

This is a distinct, secondary estimand. It does not replace, filter or reweight Layer A `theta_T(q_X)`; it does not change assignment or DGP outcomes. The all-unit causal roster remains fixed independently of Need.

**Information boundary:** the Analyzer receives only the sealed observed S3 bundle and public assignment/design metadata. It receives no Need truth, stipulation, truth basis or Need-derived weights. The evaluator may compute Layer B only after the observed Analyzer output and observation bundle are sealed and their content hashes verified. The evaluator then applies the reserved Need=1 membership to the observed assigned-arm records using the same cluster assignment probabilities and a separately normalized q_X+ target.

Interpretation:
- Need=1: the focal B1 objective belongs to that unit's declared baseline purpose; a positive Layer-B result supports only the Gate-154 admission-continuity dimension for that subset.
- Need=0: the focal objective is outside that unit's declared baseline purpose; it is not negative Value, harm or zero total Value.
- Need=?: objective relevance is indeterminate; it is not imputed or moved into the Need=1 target.
- Integrity/materialization failure: block the affected unit/package; do not silently drop it.

If (Q_+=0), Layer B is undefined and must abstain. No post-hoc roster repair, rebalancing or truth relabeling is permitted.

This formalization requires an explicit amendment/specialization to DEC-C10-095/096/103 before scientific use. It is included in proposed DEC-C10-105. The Layer-B estimator is not yet implemented. Until formal acceptance, report Layer A as a causal effect on the measured V_CONT dimension and keep the stronger baseline-purpose Value interpretation conditional.
