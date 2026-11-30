# DEC-C10-S-THETAA-EXEC-IDENTITY-001 — Supplemental runner and workflow identity reconciliation

**Decision ID:** DEC-C10-S-THETAA-EXEC-IDENTITY-001  
**Date:** 2026-11-30  
**Canonical branch:** `main`  
**Status:** ACCEPTED — SUPPLEMENTAL TECHNICAL IDENTITY RECONCILIATION; SCIENTIFIC DISPATCH STILL CONDITIONAL  
**Related decisions:** `DEC-C10-S-THETAA-REF-001`; `DEC-C10-S-THETAA-EXEC-001`  
**Decision authority:** Explicit user approval in the TGCV coordination session on 2026-11-30 to register a complementary identity decision and complete bounded technical validation.

## 1. Purpose and relationship to the existing authorization

This record supplements, and does not replace or silently edit, `DEC-C10-S-THETAA-EXEC-001`.

The earlier decision pins the historical runner implementation at commit `1e904787bf0d2766e13d42ab2fae69bfc0aa8c41` / blob `78e4f1d64983af48f45a9af929a9919317e5a187`. Subsequent authorized recovery work changed the runner's checkpoint-v1 provenance handling so that historical implementation provenance is retained while stable scientific identity (decision, design, bank, DGP and pipeline) is compared independently.

The current sidecar and technical preflight identify the resulting runner as below. This supplemental record makes that exact identity explicit. It does not broaden the experiment, alter its scientific design, or waive any operational precondition in §5 of `DEC-C10-S-THETAA-EXEC-001`.

Where the earlier decision's runner pin conflicts with this supplemental record, this record supersedes that pin **only for the technical runner identity**. All other terms and controls of `DEC-C10-S-THETAA-EXEC-001` remain in force.

## 2. Reconciled executable and workflow identities

### Confirmatory runner

- Path: `03_EXPERIMENTS/C10-S/harness/theta_a_confirmatory_runner.py`
- Runner implementation commit: `e0812b040b2803ba495c20094e3e06db321b49d3`
- Git blob SHA-1: `82b7379cc24628552efdecca33d35368a1452d4c`
- The runner blob is the exact runner identity recorded in the validated decision-binding sidecar and independently checked by technical preflight Run `46472295916`.

### Decision-binding sidecar

- Path: `03_EXPERIMENTS/C10-S/harness/c10s_theta_a_decision_binding_v1.json`
- Git blob SHA-1: `5e6d354306c813446d041390be74387f74861363`
- SHA-256 recorded by the read-only preflight: `3aab45891edba59fefb859dd5a1b4385331de1ec5fabd90554ee16a28ae632cb`
- The sidecar continues to bind the frozen seed bank, bounded reference-case decision, protocol, DGP and world pipeline. This decision does not change those bindings.

### Validated research source tree

- Branch: `research/c10-s-consolidation-draft`
- Exact technical validation source commit: `768ba66734cbf7de6e349ad0355aa006e2112aab`
- Technical validation workflow: `.github/workflows/c10-s-theta-a-confirmatory-technical-validation.yml`
- Technical validation workflow Git blob SHA-1: `4b19f52bdaf5027ceafea5c90ffaf39be02f1a48`
- Confirmatory execution workflow: `.github/workflows/c10-s-theta-a-confirmatory-execution.yml`
- Confirmatory execution workflow Git blob SHA-1: `bc7ce4aa795436a2bb2bee97baf6560972af6652`

These workflow blob identities are recorded for traceability. They do not, by themselves, authorize a scientific dispatch.

## 3. Technical evidence accepted by this supplement

Technical validation Run `46472295916` completed with conclusion `success` on the exact research source commit above.

- Run URL: https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/46472295916
- Technical validation artifact ID: `15403303018`
- Artifact SHA-256: `4b797b761fc1c8e198ff17b5abcb33a525be1d2d01986698b1a69c383066ff0f`

The five reports in that artifact establish:

1. Read-only preflight: PASS; frozen bank identity and decision binding verified.
2. Historical checkpoint audit: PASS; six artifacts verified by pinned ID and SHA-256, 3,350 committed records, 3,350 unique assignment identities, 6,650 pending identities, and zero scientific assignments executed.
3. Real-checkpoint resume rehearsal: PASS across all six actual checkpoint artifacts. For each partition, the runner identified the exact first pending identity, preserved the exact committed prefix by SHA-256, and wrote an isolated v2 checkpoint wrapper. The rehearsal intercepted the runner before any pending assignment execution.
4. Non-confirmatory N=738 pipeline profile: PASS; Analyzer identified and Evaluator recovered the known fixture truth within bounds.
5. Non-confirmatory runner and persistence diagnostic: PASS; no frozen seed bank, decision sidecar or confirmatory runner was used to execute assignments; historical artifacts and bank were not modified.

The real-checkpoint rehearsal reports exactly 3,350 committed and 6,650 pending identities. It demonstrates the runner's resume boundary and prefix preservation, not execution of the pending suffixes.

## 4. Runtime constraint and bounded estimate

The non-confirmatory runner diagnostic estimates the longest remaining partition at `13,251.968` seconds (approximately 220.9 minutes), excluding workflow setup, queueing, final aggregation and upload. The execution workflow currently sets a 270-minute partition timeout.

This is a linear diagnostic projection from a small non-confirmatory sample, not a guarantee of full-run wall-clock time. The 270-minute timeout is recorded as bounded operational headroom; monitoring and the existing fail-closed controls remain required. No partition count, concurrency, seed, assignment, scenario, estimator, denominator or scientific criterion is changed by this decision.

## 5. Preconditions that remain OPEN

This supplement does **not** declare every precondition in §5 of `DEC-C10-S-THETAA-EXEC-001` satisfied.

In particular, the following combined aggregation proof remains OPEN:

- Construct a non-confirmatory integration fixture containing the exact six historical committed prefixes and their corresponding pending suffixes.
- Exercise the actual six-partition aggregation path without running confirmatory assignments.
- Verify exactly 10,000 bank assignment identities, all unique, with no omission, duplication or overlap.
- Verify the result-package manifest and provenance reconciliation across the historical and synthetic test suffixes.
- Keep this fixture clearly separated from scientific execution outputs and do not write to or alter the six historical artifacts or frozen bank.

Until that proof passes and is recorded in a read-only pre-dispatch audit, the scientific continuation remains BLOCKED from dispatch.

## 6. Authorization boundary

This record authorizes only the following:

- Treat the runner and workflow identities in §2 as the reconciled technical identities for further validation under `DEC-C10-S-THETAA-EXEC-001`.
- Continue the already approved technical implementation and non-confirmatory validation needed to close the remaining aggregation precondition.
- Preserve all historical artifacts, frozen seed bank, scientific design and criteria unchanged.

This record does **not** itself authorize or trigger scientific execution. The existing authorization for the 6,650 uncommitted assignments remains conditional on every mandatory precondition in `DEC-C10-S-THETAA-EXEC-001`, including the remaining aggregation proof and a final read-only pre-dispatch audit.

## 7. Explicit non-effects

No change is made to:

- the 10,000-row frozen seed bank or any seed/assignment identity;
- the 3,350 historical committed records or their six source artifacts;
- N=738, M=2, R=1,000, five scenarios, estimand, outcome, observation design, DGP, estimator, denominators, thresholds or acceptance criteria;
- the scientific scope `BOUNDED_SYNTHETIC_REFERENCE_CASE`;
- AB-06/07 status, C10 general value linkage, TGCV Core, RMA, Evidence→Claim Matrix, RMA traceability or `STATUS.md`;
- the exclusions on general material-system, transportability, empirical-calibration or general `ΔT_acc → ΔV` claims.

**Scientific assignments executed by the validation recorded here: 0.**