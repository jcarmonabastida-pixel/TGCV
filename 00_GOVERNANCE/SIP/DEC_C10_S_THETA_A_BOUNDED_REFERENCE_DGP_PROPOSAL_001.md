# Proposed Decision Record — bounded theta_A synthetic reference DGP

**ID:** PROPOSED-DEC-C10-S-THETAA-REF-001  
**Version:** Draft 001  
**Date:** 2026-11-30  
**Branch:** `research/c10-s-consolidation-draft`  
**Status:** OPTION A ACCEPTED; CANONICAL DECISION ADOPTED — DEC-C10-S-THETAA-REF-001 / NO EXECUTION AUTHORIZATION.  
**Related:** `C10_S_THETA_A_AB_RECONCILIATION_DRAFT_001.md`; canonical AB residual ledger on `main`, especially §§9–10; theta_A runner/DGP and accepted five-scenario protocol.

## 1. Decision required

The user has accepted a narrow first theta_A synthetic confirmation: five declared scenarios, two fixed synthetic worlds, N=738 per scenario/world, R=1,000 assignment replicates per world, and the declared direct-theta_A/B1-VCONT estimand. Material AB-01/02 instantiation, executable four-route AB-03 and broader material-system evidence are outside this first estimand. Deterministic D2/C_dep and ideal/complete S3 are to be treated as explicit DGP stipulations, not empirical facts.

A canonical conflict remains. The AB ledger on `main` specifies a 16-cell conditional joint distribution for the four C_dep components (or validated equivalent), leaves numerical values/sensitivity open, and states that executable fixtures/simulation/experiments are not authorized by that ledger. The research DGP instead uses a single all-true joint point mass (probability 1.0), with deterministic upstream D2 probabilities.

This proposal asked whether that restricted point-mass DGP may be used as a deliberately bounded reference case for the direct theta_A estimand without closing or replacing AB-06/07. Option A was accepted and adopted canonically in DEC-C10-S-THETAA-REF-001 on main.

## 2. Options

### Option A — authorize a bounded reference-case exception (recommended)

Authorize the current all-true C_dep point-mass and deterministic D2 stage values solely as a named synthetic reference DGP for the five-scenario theta_A confirmation. Conditions:

- Label the DGP `BOUNDED_SYNTHETIC_REFERENCE_CASE`; never label it calibrated, empirical, representative or a closure of AB-06/07.
- Preserve the full AB-06/07 16-cell joint-distribution design, numerical inputs, provenance and sensitivity as OPEN for broader C10/AB claims.
- Keep the five-scenario scope, fixed two-world set, N/M/R, estimand, acceptance criteria and observation design unchanged; this decision must not be used to tune them after seeing results.
- Treat the primary ideal/complete S3 as a measurement stipulation. Imperfect/missing/censored observation remains separate adversarial work and is not silently pooled into the primary result.
- Limit interpretation to the declared direct theta_A estimand and B1 scalar VCONT within the named DGPs. No inference to general Value, material AB transformation routes, transportability, or causal ΔT_acc→ΔV.
- Require a separate explicit execution authorization after the canonical governance artifacts and runner manifest have been reconciled.

### Option B — do not authorize the point-mass reference case

Keep AB-06/07 unchanged and require a new DGP that instantiates a justified 16-cell joint distribution (or validated equivalent), including its upstream D2 event dependencies, before any confirmatory assignment execution. This may require changing the DGP, seed-bank identity, and preflight; none may be changed without a new review and authorization.

## 3. Recommendation

Recommend Option A because the user's accepted question is deliberately narrower than the full AB material-input programme: it asks whether the direct theta_A analysis behaves as specified in a fixed, transparent synthetic reference case. A point-mass DGP can answer that bounded software/statistical-procedure question if its deterministic assumptions are made explicit and no broader claim is inferred. Option A does not resolve the wider AB-06/07 material-input or sensitivity requirements.

This recommendation was accepted. The canonical AB ledger now contains the scoped exception in §11, while all broader AB-06/07 inputs and evidence remain OPEN.

## 4. Decision and authorization fields

- Selected option: **A — ACCEPTED**
- Canonical adoption: **ADOPTED** by DEC-C10-S-THETAA-REF-001 on main (2026-11-30)
- Design freeze: **NOT GRANTED**
- Implementation authorization: **NOT GRANTED**
- Scientific execution: `false`
- Execution authorization: `false`
- Seed-bank regeneration: **NOT AUTHORIZED**
- Calibration/world generation/assignment execution: **NOT AUTHORIZED**

## 5. Required propagation if Option A is accepted

Only after explicit adoption through the canonical governance route:

1. Add the bounded-reference-case scope label and decision reference to the governing C10-S mission/protocol.
2. Add the same scope/provenance label to the runner manifest and result schema without changing the estimator, DGP, roster, seed bank or criteria unless separately reviewed.
3. Reconcile the AB ledger by adding a scoped exception note, preserving its broader AB-06/07 OPEN requirements and historical text.
4. Perform a read-only integrity preflight against the exact approved commit and seed-bank artifact.
5. Request a separate explicit scientific-execution authorization. No authorization is inferred from this proposal.

If Option B is selected, return to DGP design review; do not run the current seed bank against a modified DGP.

---

**Current governing flags:** `scientific_execution=false`; `execution_authorized=false`.


## 6. Canonical disposition

Option A accepted by the user and adopted on main as `DEC-C10-S-THETAA-REF-001` (commit `2faf2de48cd8bf13f577dd89913214bf3952753e`). The AB residual ledger on main records the scoped exception in §11 (commit `cc21f20d3a4f1f08c588ea27088b02b9285e1fe0`). No execution authorization is granted.
