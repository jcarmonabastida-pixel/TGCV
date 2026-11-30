# DEC-C10-S-THETAA-REF-001 — Bounded synthetic reference DGP for the first theta_A confirmation

**Decision ID:** DEC-C10-S-THETAA-REF-001  
**Date:** 2026-11-30  
**Canonical branch:** `main`  
**Status:** ACCEPTED — BOUNDED REFERENCE-CASE EXCEPTION ONLY  
**Decision authority:** Explicit user acceptance on 2026-11-30 of Option A in `PROPOSED-DEC-C10-S-THETAA-REF-001`.  
**Related canonical artifact:** `00_GOVERNANCE/SIP/C10_S_AB_RESIDUAL_INPUT_CLOSURE_LEDGER_DRAFT_001.md`, especially §§9–10 and its AB-06/07 residual-input requirements.  
**Related research artifacts:** `C10_S_THETA_A_AB_RECONCILIATION_DRAFT_001.md`; `DEC_C10_S_THETA_A_BOUNDED_REFERENCE_DGP_PROPOSAL_001.md`.

## 1. Decision

**Option A is accepted.** The current deterministic D2/C_dep point-mass fixture may be used solely as a named, bounded synthetic reference DGP for the first five-scenario theta_A confirmation, subject to all conditions in this Decision Record.

The authorized reference-case label is:

`BOUNDED_SYNTHETIC_REFERENCE_CASE`

This is a scoped exception to the AB ledger's general prohibition on executable fixtures/simulation under the currently unresolved material AB-06/07 inputs. It does not replace, close, or downgrade the broader AB-06/07 requirements. The exception applies only to the exact theta_A DGP and protocol identity reconciled in the research branch; it is not a general permission for other fixtures, DGPs, simulations or experiments.

## 2. Bounded scope

The first confirmation is limited to:

- the five already declared theta_A scenarios: positive, null, negative, alternative-common direct-policy truth zero, and structural target-support nonidentification;
- the two named fixed synthetic worlds per scenario, treated as a finite fixed set and not a sample from a population of worlds;
- the already accepted N=738 per scenario/world, M=2 fixed worlds, R=1,000 assignment replicates per world, and the existing evaluation seed bank;
- the existing direct-`g_A` estimand `THETA_A_QX_GA_RCOMMON_VCONT` and B1 scalar VCONT outcome;
- the existing primary `IDEAL_PERFECT_COMPLETE` S3 observation condition;
- the existing acceptance criteria, including correct structural abstention in the nonidentified scenario.

No scenario, DGP parameter, estimator, denominator, seed, threshold, or acceptance criterion may be changed after observing confirmatory results. Any such change requires a new review and explicit authorization before execution.

## 3. D2/C_dep reference-case stipulations

For this reference DGP only, the deterministic upstream D2 stage values and the all-true joint technical-component vector with probability 1.0 are accepted as explicit synthetic boundary conditions.

They are not:
- empirical frequencies or calibrated probabilities;
- evidence of successful receipt, attempt, installation or technical operation in a material system;
- a validated general probability model for the four C_dep components;
- evidence that the broader AB-06/07 material inputs or sensitivity requirements are closed.

The four component states remain represented jointly; the point mass is one declared synthetic case, not an independence assumption.

## 4. AB-06/07 remain OPEN for broader claims

The canonical AB-06/07 requirements remain in force for any broader material-system or C10/AB claim, including:
- the complete upstream event protocol and evidence for actor, artifact/version, receipt, compliance, attempt, installation, retries, partial failures, rollback, background provision and crossover;
- the conditional 16-cell joint C_dep distribution (or validated equivalent) by relevant arm/history/stratum;
- numerical inputs, structural-zero justification, provenance, calibration rationale and sensitivity families;
- evidence for invariance, collateral paths, interference and material transport.

This Decision Record does not mark AB-06 or AB-07 PASS, IMPLEMENTED, EXECUTED, AUDITED or materially CLOSED. Their general design and input/evidence states remain as recorded in the ledger.

## 5. Exclusions and interpretation limits

For this first theta_A confirmation:
- material AB-01/02 configuration roster, schemas, mapping and IAM instantiation are outside scope;
- executable/material realization of the four AB-03 route cards is outside scope;
- broad material AB-04/05/08/09 closure is not claimed;
- the direct-policy alternative-common scenario is not AB route A1/A2;
- primary ideal/complete S3 is a measurement stipulation, not measurement validation; imperfect/missing/censored observation remains separate adversarial work;
- M=2 summaries are descriptive only; no inference to a population of worlds is allowed;
- no general vector Value claim, transportability claim, or causal claim `ΔT_acc → ΔV` follows from this experiment.

The only permitted scientific interpretation is conditional on the exact named synthetic DGPs and concerns the performance/behavior of the direct theta_A procedure on B1 scalar VCONT under the stated assumptions.

## 6. Required identity and propagation before execution

Before any confirmatory assignment execution, the governing C10-S mission/protocol, runner manifest, result schema and seed-bank manifest must be reconciled to this decision and carry:
- decision ID `DEC-C10-S-THETAA-REF-001`;
- scope label `BOUNDED_SYNTHETIC_REFERENCE_CASE`;
- exact DGP/runner commit identity;
- seed-bank artifact identity and hashes;
- the explicit non-closure and interpretation limitations in §§3–5.

The propagation must not alter the estimator, DGP, roster, seed bank, N/M/R, observation design, or criteria. If any mismatch is found, stop and resolve it before execution. A read-only preflight must then be run against the exact approved identities.

## 7. Authorization boundary

This decision authorizes the bounded reference-case *design exception only*. It does **not** authorize:
- implementation or code changes;
- seed-bank regeneration;
- calibration or new world generation;
- assignment execution or scientific execution;
- execution workflow dispatch;
- promotion of results to a broader C10/AB claim.

A separate explicit execution authorization is required after §6 is satisfied and audited.

`scientific_execution=false`  
`execution_authorized=false`  
`implementation_authorized=false`  
`seed_bank_regeneration_authorized=false`

## 8. Decision effect

This Decision Record supersedes the pending choice between Option A and Option B in the research-branch proposal only to the extent stated here. It adds a narrow reference-case exception to the canonical AB-06/07 governance boundary while preserving all broader AB requirements as OPEN. It does not alter RMA, Evidence→Claim Matrix, RMA traceability, C09 status, or the open C10 causal claim.
