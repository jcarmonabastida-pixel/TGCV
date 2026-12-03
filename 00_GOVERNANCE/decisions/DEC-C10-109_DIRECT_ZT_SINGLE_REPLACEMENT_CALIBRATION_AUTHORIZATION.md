# DEC-C10-109 — Single clean replacement authorization for Direct-Z_T calibration

**Decision ID:** DEC-C10-109  
**Date:** 2026-12-03  
**Canonical branch:** `main`  
**Status:** ACCEPTED — SINGLE REPLACEMENT EXECUTION AUTHORIZATION  
**Authority:** Explicit user approval in the TGCV coordination session on 2026-12-03 to authorize one further clean execution of the bounded 7,400-record Direct-Z_T calibration after the previous authorized attempt failed before completion.

## 1. Purpose and scope

This decision resolves the exhausted execution authorization under DEC-C10-108. The authorized attempt `47043347038` did not complete its primary calibration and did not begin its exact replay. Its partial output is not a calibration result. The subsequent read-only technical validation `47088940380` passed, including the nine pre-dispatch controls and the optimized-source equivalence tests.

This decision authorizes **one single clean replacement execution**, comprising the already-approved primary calibration and its exact clean-source replay. It is not a new experiment, a new batch design, or permission for repeated attempts.

## 2. Exact authorization

One further execution is authorized, subject to all conditions in this decision:

- Exactly 7,400 new assignment-replicate records: 74 frozen configurations × 100 replicates.
- The frozen population sizes remain 16, 64, 256, 744 and 11,808.
- The existing DEC-C10-105/106 scientific estimand, DGP envelope, assignment mechanism, measurement contract, estimator, seed design, and interpretation firewall remain unchanged.
- The execution consists of one primary calibration followed by its exact clean-source replay.
- Outputs remain **CALIBRATION_ONLY / NON_CONFIRMATORY**.

This authorization is limited to the single replacement execution described above. No further calibration batch, retry, continuation after an incomplete run, confirmatory execution, material-system work, claim promotion, or scientific status change is authorized.

## 3. Treatment of previous artifacts

1. Run `47043347038` is recorded as **PARTIAL / INDETERMINATE**. It did not complete the authorized calibration and did not execute replay.
2. Its partial records and checkpoints, including the reported 6,405 persisted records, remain immutable historical technical/audit material only.
3. None of those records, checkpoints, ledgers, elapsed-time state, or assignment identities may be imported, resumed, counted, rebound, or otherwise reused in the replacement execution.
4. The nine older partial records governed by DEC-C10-108 remain separately preserved and excluded.
5. The replacement execution must start from a clean source state and generate all 7,400 records afresh.

## 4. Execution profile retained

DEC-C10-108 remains in force for all execution-profile provisions:

- Dedicated workflow on `research/c10-s-accessibility-value-prototype`; never `main`.
- Explicit `confirm_calibration=true`.
- Exact source commit, workflow identity and plan digest pinned and recorded.
- One serial job; maximum 360-minute workflow/job wall time.
- Cumulative primary-plus-replay runtime ledger limit of 360 minutes.
- Memory ceiling of 7 GB.
- Durable per-replicate checkpoints.
- No benchmark prerequisite, benchmark pilot, migration, historical checkpoint import, or extra assignment generation.
- Any incomplete, interrupted, or over-budget execution is PARTIAL / INDETERMINATE and must not be resumed or retried under this decision.

## 5. Mandatory pre-dispatch controls

All nine amended DEC-C10-106 §6 pre-dispatch gates remain mandatory. They must be audited and recorded PASS against the exact replacement candidate commit, complete source closure, frozen configuration, deterministic identities and seed commitments, workflow definition/blob, and plan digest before any assignment draw.

The read-only validation run `47088940380` is accepted as technical verification evidence for the candidate it tested; it does not replace the final exact-identity pre-dispatch audit. If any gate is not PASS, or if any pinned identity differs, do not dispatch.

The dispatch must use the dedicated workflow and the explicit `confirm_calibration=true` input. No assignment or outcome generation may occur in a push-triggered or read-only validation workflow.

## 6. Verified replacement dispatch identities

The latest read-only audit and the live research-branch head were checked before dispatch:

- Research branch head / source commit: `042b32957c875b1f38d6f39015ccd5f1981cbea4`.
- Clean calibration plan SHA-256: `bf3da6b1b528adfc2d1ee0dd4ad7700347726c5f1a3e7af3dcbff650faad88fd`.
- Workflow file SHA-256: `bfea16eac9adc160181738a9fc6312637717e4978c7378862343bc44c8dcd81d`.
- Read-only pre-dispatch audit: run `47088940380`, artifact `15709628447`, artifact SHA-256 `10aff78269e26994bf64b10cf349d9ff4cebaa1abb7492f8b8f7ca9497ab4717`.

The audit records all nine gates as PASS, 7,400 unique assignment identities, 7,400 unique seed commitments, zero historical records imported, and no assignment draws or potential outcomes generated. The research branch head was independently confirmed to equal the audited source commit.

For the sole authorized dispatch, pass these exact workflow inputs:
- `confirm_calibration=true`
- `expected_source_commit=042b32957c875b1f38d6f39015ccd5f1981cbea4`
- `expected_plan_sha256=bf3da6b1b528adfc2d1ee0dd4ad7700347726c5f1a3e7af3dcbff650faad88fd`

The workflow must reject any mismatch. If the branch head, workflow SHA-256, plan digest, or any audited source identity changes, stop and repeat the full read-only audit before dispatch. The push-triggered audit above is not itself the calibration dispatch.

## 7. Supersession and interpretation

This decision supersedes DEC-C10-108 §2.6 and its finality language in §7 **only to the extent necessary to authorize the one replacement execution specified here**, because run `47043347038` was incomplete. It does not otherwise modify DEC-C10-108 or any scientific design.

All prior prohibitions remain in force except for this single explicit replacement authorization. The replacement is the final permitted attempt under this decision. An incomplete result remains PARTIAL / INDETERMINATE; no automatic or implied further authorization follows.

**Operative disposition:** `ONE_CLEAN_7400_RECORD_REPLACEMENT_EXECUTION_AUTHORIZED_CONDITIONALLY / PRIMARY_PLUS_EXACT_REPLAY / NO_BENCHMARK / NO_HISTORICAL_IMPORT / ALL_NINE_GATES_REQUIRED / NO_FURTHER_RETRY`.
