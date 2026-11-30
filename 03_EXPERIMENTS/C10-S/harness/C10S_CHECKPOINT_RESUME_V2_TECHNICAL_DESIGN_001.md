# C10-S checkpoint recovery and performance work — technical design 001

**Status:** DESIGN / TECHNICAL WORK ONLY — NOT SCIENTIFIC EXECUTION AUTHORIZATION  
**Branch:** `research/c10-s-consolidation-draft`  
**Baseline execution:** Run `46406849827`, source commit `d16f4255a57393f75319b1e51b39a853cfaf24a3`  
**Frozen decision:** `DEC-C10-S-THETAA-REF-001`  
**Frozen evaluation bank:** artifact `15341979150`; no regeneration or modification.

## 1. Scope and prohibitions

This work is limited to engineering the recovery protocol, profiling/optimizing deterministic computation, and technical tests. It does not execute confirmatory assignments, change the seed bank, alter N/M/R, change estimands, DGP scenarios, decision thresholds, denominators, or scientific interpretation. It does not authorize a new scientific run. All changes remain on the research branch; `main` is not modified.

## 2. Recovered checkpoint prefixes

The six Run `46406849827` artifacts were downloaded and inspected. For each artifact, the manifest's `completed_record_count` and `record_file_bytes` define the committed prefix. The JSONL archive may contain additional uncommitted tail lines; these are excluded.

| World family | Outer world | Artifact ID | Committed records |
|---|---|---:|---:|
| THETA_A_NEGATIVE_BASE_V1 | outer-000000 | 15384083591 | 425 |
| THETA_A_NEGATIVE_BASE_V1 | outer-000001 | 15385265384 | 625 |
| THETA_A_NULL_BASE_V1 | outer-000000 | 15384559263 | 450 |
| THETA_A_NULL_BASE_V1 | outer-000001 | 15384863438 | 575 |
| THETA_A_INTERACTION_BASE_V1 | outer-000000 | 15386000577 | 650 |
| THETA_A_INTERACTION_BASE_V1 | outer-000001 | 15384959020 | 625 |
| **Total** | | | **3,350** |

For all six artifacts, SHA-256 of the exact first `record_file_bytes` bytes equals the manifest's `record_file_sha256`; the prefix contains exactly `completed_record_count` complete JSONL records. The additional bytes/lines after the committed prefix are not evidence and must be discarded on recovery. The manifest binds the frozen decision, the 10,000-row bank hashes, the sidecar hash and source commit `d16f4255...`.

## 3. Defect to resolve

The existing resume path requires the prior checkpoint's `execution_source_commit` to equal the current `GITHUB_SHA`. A performance implementation necessarily has a new commit, so the existing code rejects the valid historical checkpoint. The old schema also represents a partition with one source commit, which is insufficient to describe a partition containing both historical records and records produced by a later compatible recovery implementation.

The recovery protocol must preserve both truths:
- historical prefix records were produced under source commit `d16f4255...`;
- newly generated records, if a later scientific execution is separately authorized, must identify the exact new implementation commit and code hashes.

It must never relabel old records as newly generated or claim that the old and new implementations are byte-identical.

## 4. Required checkpoint-v2 provenance model

Implement a versioned recovery manifest (without rewriting any historical artifact) with:
- immutable frozen decision-binding object and evaluation-bank identity;
- partition key and exact expected assignment-key set;
- committed record count, byte length and SHA-256 of the committed prefix;
- ordered, non-overlapping execution segments, each declaring inclusive/exclusive record-index bounds, source commit, runner implementation identity, DGP/pipeline baseline identities, and adapter/optimization identity;
- explicit legacy segment for the recovered prefix, retaining source commit `d16f4255...`;
- explicit new segment for any future records, recording its own source commit and hashes;
- strict identity verification against the seed bank for every record, with no duplicates, omissions or cross-partition records.

The manifest must distinguish the frozen scientific baseline identity from the implementation used to execute a segment. A new implementation must validate the original sidecar's historical source identities from Git history (or an independently pinned immutable source artifact), not by pretending its own modified file has the old blob hash. No sidecar or historical checkpoint is rewritten.

## 5. Safe recovery rules

1. Read only the exact committed prefix specified by the old manifest; ignore all uncommitted tail bytes.
2. Verify prefix byte count, SHA-256, JSONL count, schema and each record.
3. Verify every record's exact assignment key, world/run identity, DGP profile fingerprint and randomization-salt hash against the frozen seed bank.
4. Verify no duplicate assignment keys.
5. Preserve the old execution segment as historical provenance.
6. Resume only missing keys; never re-run committed keys.
7. Write a new checkpoint-v2 manifest atomically. A future segment may be added only with its own implementation provenance.
8. Aggregation accepts a mixed-provenance partition only if all segments are explicit, contiguous, non-overlapping, complete for their declared ranges and bound to the exact same frozen decision and seed bank.
9. Any unknown schema, identity mismatch, missing segment, overlap, gap, hash mismatch or unrecognized implementation fails closed.

## 6. Performance work and instrumentation

First measure, then optimize. Instrument separate elapsed-time counters for:
- DGP/fixture acquisition and cache hits;
- deterministic world/potential construction;
- D2 and theta_A truth evaluation;
- per-assignment randomization and realized-history selection;
- S3 observation and sealing;
- Analyzer and Evaluator;
- serialization/write, flush/fsync and checkpoint creation;
- validation and total assignment duration.

The initial code-level candidate is per-record `flush()+fsync()` in the assignment loop. Change only after tests demonstrate that checkpoint durability is preserved: synchronize the stream immediately before each atomic checkpoint, retain the first-record checkpoint and the existing 25-record checkpoint cadence, and document the maximum uncommitted tail (at most 24 records after the initial checkpoint). No weakening of the committed-prefix hash/atomic-manifest rule is allowed.

Other candidates (repeated deterministic truth evaluation, full immutable-world validation, and resume-key lookup) require measured timing before optimization. Cache only outputs whose complete dependency fingerprint is fixed within the world; any run-specific provenance must be rebound explicitly and validated.

## 7. Technical test acceptance criteria

Tests must not invoke the confirmatory assignment runner. Use synthetic fixtures/unit tests only. Required cases:
- exact recovery of each of the six legacy prefixes;
- rejection of a single-byte prefix mutation;
- rejection of a count/byte-length/hash mismatch;
- ignoring uncommitted tail rows;
- rejection of duplicate, undeclared and cross-partition keys;
- successful mixed legacy/new provenance segment validation;
- rejection of segment gaps, overlaps, altered source commit and missing implementation hash;
- checkpoint atomicity and recovery after simulated interruption before/after checkpoint;
- deterministic cache equivalence against uncached output for the same fixture;
- instrumentation reports nonnegative stage durations and reconciles stage totals within documented overhead;
- no change to the frozen bank, decision sidecar, scenario roster, N/M/R, estimand or decision criteria.

## 8. Authorization boundary

The current canonical bootstrap on `main` routes C10 work to design/recovery only and records no authorization for scientific execution. The user's explicit approval in this session covers technical code changes and instrumented technical tests only. It does not authorize any confirmatory assignments or scientific workflow dispatch. Any later scientific run requires the applicable canonical authorization to be reconciled first.
