# C10-S Direct-ZT checkpoint migration contract — draft 001

**Status:** ACCEPTED TECHNICAL CONTRACT / IMPLEMENTATION IN PROGRESS / NO MIGRATION DISPATCH AUTHORIZED  
**Date:** 2026-12-03  
**Target branch:** `research/c10-s-accessibility-value-prototype`  
**Historical source run:** `46934444309`  
**Historical source commit:** `1f3bed8fdd38134d3c1b4f9aa45c288f8ac54e7c`  
**Optimized identity-audit run:** `47015804968`  
**Recovered records:** 9 of 7,400; remaining unique identity allowance: 7,391

## 1. Purpose and boundary

This draft defines a provenance-preserving, non-executing migration of the nine durable Direct-ZT checkpoint rows recovered from run `46934444309`. It addresses the old checkpoint source-closure binding, which prevents the current exact-commit resume workflow from accepting the historical bundle.

This is a technical contract proposal only. It does not amend DEC-C10-106 or DEC-C10-107, close DEC-C10-106 §6, establish runtime feasibility, authorize assignment generation, or authorize calibration dispatch. It does not authorize any write to `main`.

The migration must be a distinct workflow stage, not the existing `benchmark` or `complete` stage. Those stages are not suitable: benchmark mode generates assignment and observation rows, while complete mode requires a same-commit benchmark artifact and a runtime report that the historical run does not contain.

## 2. Immutable historical inputs

The migration consumes the original artifacts from run `46934444309` without modifying or replacing them:

- checkpoint/budget ZIP SHA-256: `26d406ec3253816ddcb5fc3c87cd64e55a0f2329a70b52ebd968323fc90f4e69`;
- payload ZIP SHA-256: `79a6e001b80facd1afe8199e6d944baed2fde6f3635a64bf76d2541ceca66f52`;
- historical source commit: `1f3bed8fdd38134d3c1b4f9aa45c288f8ac54e7c`;
- historical source-closure SHA-256: `59d9c5747e4e7bf82813106f1b0c26bd09878f540c9c34e632cd4eb08b2d8d27`;
- historical audit SHA-256: `2e949e4789c5c80a03a88eadd030e6469ab841981ea6ecb681139a7d58a887f0`;
- frozen plan SHA-256: `6abbe996220e364e2ffe44a2ed8aba8bf0b0d90c648f50864b7014cadaafc204`;
- original run root-seed commitment: `40cdcb996159075eb0d124ab1ebdb4aba5f8ae39b4c4d5afdce124c123475c85`.

The migration must verify the ZIP hashes, each original checkpoint self-digest, the nine expected assignment IDs, and the original checkpoint identity fields before deriving anything. It must not infer the original records from logs or reconstruct rows if an original checkpoint is absent or invalid.

## 3. Target identity

The target source identity must be generated at migration time from the exact checked-out research commit and its read-only preflight artifact. No target source-closure or audit digest may be hard-coded from an earlier run.

The target preflight must:
- be produced by the exact migration workflow commit;
- return `disposition=PASS`;
- retain the frozen plan digest above;
- report no assignment draws, potential outcomes, observations or confirmatory authorization;
- provide the target `source_closure_sha256` and `audit_sha256`;
- bind the same root-seed commitment as the historical checkpoints.

The workflow must reject a preflight artifact whose commit, plan, seed commitment, source closure or audit identity does not match the migration run.

## 4. Migration transformation

For each of the nine source checkpoints, create one derivative checkpoint in a separate output directory. Do not edit the source artifact or source checkpoint.

The derivative must preserve, byte-for-byte at the parsed JSON-value level:
- every row and every row field;
- assignment-replicate IDs and replicate index `00000`;
- scenario ID and scenario digest;
- plan digest;
- root-seed commitment;
- completion state, last block and elapsed-time value.

Only the checkpoint identity's `source_closure_sha256` and `audit_sha256` may change, and only to the exact target preflight values. Recompute the derivative checkpoint's own `checkpoint_sha256` using the canonical sorted-key JSON digest after changing those two identity fields.

No assignment, random draw, potential outcome, observation, estimate, confidence interval or scientific result may be recomputed or regenerated during migration. The nine rows are imported historical results, not fresh measurements.

## 5. Required immutable migration manifest

Produce one manifest covering all nine source-to-derivative mappings. The manifest must include:

- schema/version and explicit `NON_EXECUTING_CHECKPOINT_MIGRATION` scope;
- migration workflow run ID, attempt, branch, exact commit and workflow path;
- original run ID, original source commit, original artifact IDs and ZIP SHA-256 values;
- original and target source-closure and audit digests;
- frozen plan digest and root-seed commitment;
- for each checkpoint: relative source path, original checkpoint file SHA-256, original embedded checkpoint digest, derivative path, derivative file SHA-256, derivative embedded checkpoint digest, canonical row-payload SHA-256, assignment ID, population, scenario ID, scenario digest, and unchanged parameterization/roster/statistical-support provenance fields;
- explicit counts: 9 source checkpoints, 9 derivative checkpoints, 9 unique assignment IDs, 9 records already counted within the 7,400 ceiling, 7,391 remaining;
- explicit false flags for assignment draws, potential outcomes, observations, calibration execution and confirmatory execution;
- a manifest self-digest.

The manifest must preserve the historical values as historical values. It must never relabel the old run or old source closure as if they were produced by the optimized commit.

## 6. Independent verification requirements

A separate verifier, not merely the migration writer's in-memory objects, must reopen the original and derivative files and validate:

1. original ZIP and checkpoint hashes against the retained recovery record;
2. original checkpoint self-digests and historical identity;
3. exactly nine expected source checkpoint files and no unrecognized extras;
4. exact one-to-one mapping between source and derivative files;
5. exact equality of all row payloads and all identity fields other than the two permitted target bindings;
6. exact equality of assignment IDs, row digests, scenario/parameterization/roster/statistical-support fields;
7. derivative checkpoint self-digests;
8. target commit, preflight, plan and seed bindings;
9. manifest self-digest and all manifest-to-file links;
10. no assignment/outcome/observation generation and no invocation of the calibration runner.

Any missing file, extra checkpoint, duplicate identity, changed row, unexpected identity-field change, digest mismatch, or unrecognized schema must fail closed. A PASS means only that the historical checkpoints have been migrated with preserved provenance; it does not mean the calibration is ready to resume.

## 7. Workflow interface and hard guards

Proposed manual-dispatch inputs:

- `migration_stage=migrate_historical_checkpoints`;
- `confirm_migration=true`;
- `expected_source_commit=<exact workflow commit>`;
- `historical_run_id=46934444309`.

The workflow must be restricted to `research/c10-s-accessibility-value-prototype`, reject `main`, pin the exact commit, verify the historical run and artifact identities, and have read-only repository permissions. It must not accept `confirm_calibration` as a substitute for `confirm_migration`.

The migration job must not call:
- `run_c10s_direct_zt_calibration.py`;
- `run_direct_zt_potential_chain`;
- assignment materialization or observed-arm estimation;
- any theta_A or confirmatory runner.

It may run the read-only preflight, checkpoint parser, migration transformer, independent verifier, and unit tests. Outputs must be uploaded as a separate migration artifact, never under the original artifact name.

The existing calibration workflow's `benchmark` and `complete` stages must remain blocked from consuming the historical run until a later, separately reviewed continuation contract accepts the migration manifest and establishes the required runtime evidence.

## 8. Count and replay semantics

The nine recovered identities remain counted once within the single authorized 7,400-record ceiling. The migration creates zero new assignment identities. The remaining unique identity allowance remains 7,391.

A later primary/replay design must not count replay copies as additional authorized identities. It must define how historical rows are treated in primary and clean replay, including deterministic reconstruction and exact comparison, without silently regenerating or double-counting the nine records. This draft does not choose that continuation design.

The missing tenth pilot cell remains absent. It must not be generated merely to satisfy the old ten-record benchmark assumption. The old `pilot_records=10` / `remaining_after_pilot=7390` contract must be replaced in a separately reviewed workflow amendment.

## 9. Explicit non-goals and remaining blockers

This migration does not:
- establish representative builder/runner runtime or a 180-minute / 7 GB projection;
- close the statistical operating-characteristics or other DEC-C10-106 §6 gates;
- establish that a calibration dispatch is authorized;
- authorize the remaining 7,391 assignment records;
- authorize confirmatory execution or any scientific-status change.

After this draft is reviewed and accepted, the next engineering step may implement the isolated migration workflow and its independent verifier on this research branch. A migration dispatch would still require a separate explicit user confirmation using `confirm_migration=true`. Calibration dispatch would remain separately gated and unauthorized.

## 10. Review checklist

- [x] Historical source artifacts and hashes confirmed against the retained ZIPs.
- [x] Nine-row preservation and one-to-one mapping contract accepted.
- [x] Target preflight identity binding accepted.
- [x] Manifest schema and independent verifier requirements accepted.
- [x] Explicit no-generation workflow guards accepted.
- [x] Nine/7,391 accounting and rejection of the old ten/7,390 benchmark assumption accepted.
- [ ] Separate runtime-benchmark and DEC-C10-106 §6 closure plan defined.

**Current disposition:** `CONTRACT_ACCEPTED / IMPLEMENTATION_IN_PROGRESS / NO_MIGRATION_IMPLEMENTED / NO_DISPATCH_AUTHORIZED`.
