# C10-S — Direct Z_T Need_preZ and Gate 154 Value-Scope Reconciliation (Draft 001)

**Status:** HISTORICAL RECONCILIATION — SEMANTICS PRESERVED / VALUE ATTRIBUTION SCOPE CONDITIONAL / NO IMPLEMENTATION OR EXECUTION  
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

## 7. Required next decision/design review

A focused review must determine, from the existing accepted B1 objective and Need contracts, how `Need_preZ) truth is used in the normative interpretation of the V_CONT dimension without changing causal eligibility or conditioning the primary estimator. The review must:
1. distinguish the all-unit causal estimand from any value-relevance interpretation;
2. preserve Need truth/evidence separation and the complete applicable validation census;
3. state the permitted interpretation for Need=1, Need=0 and Need=? without inventing post-hoc filtering/weights;
4. reconcile Gate 128 and Gate 154 explicitly;
5. identify whether the existing VCONT-B1-MIN rule already supplies a valid aggregate interpretation or whether a separate accepted value-context rule is required.

No code, schema, roster, truth, evidence, data, calibration or execution is authorized by this review.

## 8. Authorization boundary

This is a research-branch historical reconciliation only. It does not modify DEC-C10-095…103, Gate 128, Gate 131, Gate 154, main, RMA, Matrix, STATUS or TGCV Core. It does not authorize implementation, DGP generation, calibration, assignments, roster creation or scientific execution.

`scientific_execution=false`  
`DGP_generation_authorized=false`  
`calibration_authorized=false`  
`workflow_dispatch_authorized=false`  
`main_write_authorized=false`  
`claim_promotion_authorized=false`

**Disposition:** `NEED_PREZ_SEMANTICS_REUSE_REQUIRED / GATE154_VCONT_SCOPE_BOUND / VALUE_RELEVANCE_MAPPING_OPEN / DIRECT_ZT_THETA_T_DESIGN_REMAINS_DESIGN_ONLY`.
