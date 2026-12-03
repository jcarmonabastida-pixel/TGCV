# DEC-C10-108 — Clean replacement execution profile for Direct-Z_T calibration

**Decision ID:** DEC-C10-108  
**Date:** 2026-12-03  
**Canonical branch:** `main`  
**Status:** ACCEPTED — NARROW EXECUTION-PROFILE AMENDMENT  
**Authority:** Explicit user instruction in the TGCV coordination session on 2026-12-03 to stop the benchmark workstream, discard the nine recovered partial records from the calibration batch, and execute one clean 7,400-record calibration; the user also explicitly authorized extending or removing the former three-hour limit if needed.

## 1. Purpose

Remove the operational detour created by the historical nine-record recovery and the assignment-generating pilot. The objective is one clean Direct-Z_T calibration batch of exactly 7,400 new assignment-replicate records, followed by its exact clean-source replay.

This is an execution-profile amendment only. It does not change the scientific estimand, DGP scenario envelope, assignment mechanism, measurement contract, statistical estimator, or interpretation firewall accepted under DEC-C10-105 and DEC-C10-106.

## 2. Replacement batch and treatment of historical records

1. The calibration batch shall contain exactly 74 configurations × 100 assignment replicates = 7,400 records.
2. All 7,400 primary records shall be generated afresh from replicate index 00000 through 00099 for every authorized configuration.
3. The nine records recovered from interrupted run `46934444309` are retained as immutable historical audit material only. They are **abandoned as partial pilot records**, are not imported into checkpoints or ledgers, are not counted toward the new 7,400, and are not treated as calibration results.
4. The uncompleted tenth pilot cell is likewise not resumed.
5. No migration artifact, historical elapsed-time ledger, pilot assignment, or prior partial checkpoint may enter the clean run.
6. The prior partial attempt is superseded for the purpose of completing the authorized calibration. This decision authorizes one clean replacement batch, not an additional batch after it. No further calibration batch or rerun is authorized.

## 3. Benchmark requirement removed

The separate representative-cell benchmark and its assignment-generating pilot stage are removed as dispatch prerequisites. The optimization implementation and its source-equivalence/test evidence are the technical basis for proceeding.

Gate 7 shall instead verify, without generating assignment or outcome records, that:
- the optimized source closure is pinned and tested;
- primary and replay use identical source closures;
- per-replicate durable checkpoints and an integrity-bound cumulative runtime ledger are active;
- the execution is serial (one job) and enforces the memory ceiling;
- the workflow has a six-hour execution ceiling and reports an incomplete run as PARTIAL/INDETERMINATE.

No benchmark-only execution, pilot assignment, runtime projection, or extra assignment record is required.

## 4. Runtime and resource profile

The former 180-minute maximum is replaced by:
- maximum workflow/job wall time: **360 minutes**;
- cumulative primary-plus-replay ledger limit: **360 minutes**;
- parallel jobs: **1**;
- memory ceiling: **7 GB**;
- durable per-replicate checkpointing remains mandatory.

The former 165-minute internal budget and 600-second block timeout are removed as arbitrary constraints. A checkpoint block may not be treated as a reason to discard completed work; a genuine interruption must leave a resumable durable checkpoint. If the six-hour job ceiling or 7 GB resource ceiling is exceeded, the result is PARTIAL/INDETERMINATE and must not be represented as a completed calibration.

## 5. Updated pre-dispatch gates

The nine-gate register remains mandatory. Its Direct-Z_T-specific closure criteria are amended as follows:

- Gate 5 (replication and seeds): PASS only when all 7,400 deterministic assignment identities and assignment seed commitments are enumerated/reconciled as unique, with domain separation from all historical and confirmatory identities. Historical partial records are excluded, not rebound.
- Gate 7 (resource budget): PASS under §3–4; no runtime benchmark is required.
- Gate 8 (workflow identity): PASS only for the clean single-stage dispatch workflow, exact branch/commit/plan pinning, explicit `confirm_calibration=true`, and no migration or benchmark stage.
- Gate 9 (read-only audit): PASS only when the final audit binds the clean plan, complete source closure, all identity/seed commitments, workflow blob, resource controls and exact candidate commit.

Gates 1–4 and 6 retain their existing DEC-C10-106 criteria. All nine gates must be recorded PASS by the read-only pre-dispatch audit on the exact candidate commit before any assignment draw.

## 6. Dispatch and interpretation

The sole permitted execution remains on `research/c10-s-accessibility-value-prototype`, through the dedicated calibration workflow, with explicit `confirm_calibration=true`, exact commit and plan digest pinning, primary execution and exact clean-source replay.

Outputs remain `CALIBRATION_ONLY / NON_CONFIRMATORY`. This decision does not authorize confirmatory execution, material-system work, additional batches, claim promotion, changes to scientific status, or any general causal/value claim.

## 7. Supersession

This decision supersedes the conflicting operational provisions of DEC-C10-106 §6.7 and §9, and DEC-C10-107 §4–5, solely with respect to the benchmark prerequisite, treatment of the nine recovered partial records, and execution-time limit. All other scientific and governance constraints remain in force.

**Operative disposition:** `CLEAN_7400_RECORD_REPLACEMENT_BATCH_AUTHORIZED_CONDITIONALLY / NO_BENCHMARK_PREREQUISITE / SIX_HOUR_LIMIT / ALL_NINE_READ_ONLY_GATES_REQUIRED`.
