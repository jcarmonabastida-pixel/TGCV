# DEC-C10-S-THETAA-DISPATCH-RECON-001 — Reconciliation of bounded execution authorization and pre-dispatch readiness

**Decision ID:** DEC-C10-S-THETAA-DISPATCH-RECON-001  
**Date:** 2026-11-30  
**Canonical branch:** `main`  
**Status:** ACCEPTED — SPECIFIC AUTHORIZATION RECONCILED; BOUNDED DISPATCH READY SUBJECT TO EXPLICIT USER CONTROL  
**Decision authority:** User instruction on 2026-11-30: “Haz la reconciliación y asegura que podamos avanzar.”  
**Related decisions:** `DEC-C10-S-THETAA-EXEC-001`, `DEC-C10-S-THETAA-EXEC-IDENTITY-001`, `DEC-C10-S-THETAA-EXEC-IDENTITY-002`, `DEC-C10-S-THETAA-REF-001`.

## 1. Purpose and precedence reconciliation

This record resolves an operational ambiguity between the generic routing sentence in `CHATGPT_BOOTSTRAP.md` (“design/recovery only; no execution authorization”) and the later, experiment-specific authorization in `DEC-C10-S-THETAA-EXEC-001`.

The bootstrap sentence is a general routing instruction and does not revoke or supersede a later, explicit, bounded Decision Record. Under `00_GOVERNANCE/README.md` §9, the detailed authoritative decision governs the specific operation. Accordingly:

- `DEC-C10-S-THETAA-EXEC-001` remains the controlling, specific authorization for continuation of the frozen C10-S theta_A experiment.
- Its authorization is limited to the 6,650 identities not contained in the six immutable historical checkpoint prefixes.
- All conditions, controls and exclusions in that decision remain binding.
- `DEC-C10-S-THETAA-EXEC-IDENTITY-001` and `DEC-C10-S-THETAA-EXEC-IDENTITY-002` reconcile technical identities only. Their statements that they do not themselves authorize execution mean they add no new authorization; they do not cancel the authorization already granted by `EXEC-001`.
- The generic bootstrap routing is updated to state this one explicit exception. No general C10 execution authorization is created.

## 2. Canonical technical identities

The accepted and validated research source is:

- Branch: `research/c10-s-consolidation-draft`
- Exact source commit: `b727cdcbdc6100b4158e6253c18e1884046da90c`
- Confirmatory execution workflow: `.github/workflows/c10-s-theta-a-confirmatory-execution.yml`
- Execution workflow blob: `bc7ce4aa795436a2bb2bee97baf6560972af6652`
- Technical-validation workflow: `.github/workflows/c10-s-theta-a-confirmatory-technical-validation.yml`
- Technical-validation workflow blob: `aa6dea4df1db7d2c0cb9779f804afef54b51c0fc`
- Confirmatory runner blob: `82b7379cc24628552efdecca33d35368a1452d4c`
- Decision-binding sidecar blob: `5e6d354306c813446d041390be74387f74861363`

These are the identities recorded by the accepted identity supplements. The frozen bank and six historical artifact IDs/digests remain exactly those pinned in `EXEC-001`.

## 3. Pre-dispatch technical evidence

Technical validation Run `46476795595` completed `success` on the exact research source commit above.

- Run: https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/46476795595
- Artifact ID: `15406211592`
- Artifact SHA-256: `8e0a1f222ab62a5593faaa797e77386b6974efb65095a4395bee91727869bf1c`

The 24-step technical-validation job passed, including actionlint, syntax, locked dependencies, the scientific-execution barrier, seed-bank and sidecar checks, exact retrieval/hash checks for all six pinned historical checkpoint archives, read-only checkpoint audit, six-partition real-checkpoint resume rehearsal, aggregation rehearsal, and non-confirmatory profiling.

The six historical prefixes were preserved with 3,350 committed records and 6,650 exact pending bank identities. The resume rehearsal used the actual six checkpoint artifacts, verified their committed-prefix bytes/hashes, and verified the runner's resume boundary without executing a pending assignment.

### Aggregation rehearsal scope

The real aggregation rehearsal used:
- the exact 3,350 historical committed records from the six verified checkpoint prefixes; and
- 6,650 schema-valid synthetic placeholder records, one for each exact pending bank identity, explicitly marked as a non-scientific test suffix.

It invoked the actual `aggregate_confirmatory_partitions` path and verified the result-package manifest/provenance binding, exactly 10,000 bank identities, 10,000 unique keys, zero omissions and zero duplicates. The test deliberately substitutes synthetic placeholders and isolates the inferential summary/decision functions; it is an aggregation-contract and package-integrity rehearsal, **not** scientific execution, not a test of the scientific estimates, and not a substitute for the actual post-execution aggregation of the six real resumed partition outputs.

This is the pre-dispatch integration fixture contemplated by §5.7 of `EXEC-001`: it proves that the six historical prefixes and the complete six-partition pending identity suffix can be reconciled by the production aggregation path without running confirmatory assignments. The actual six resumed suffix outputs will be generated only by the authorized continuation and then consumed by the execution workflow's `aggregate-results` job. No placeholder row is to be carried into that scientific run.

## 4. §5 precondition reconciliation

| `EXEC-001` §5 requirement | Evidence / state |
|---|---|
| 1. Retrieve six exact artifacts by pinned ID and verify archive digests | PASS — Run `46476795595`, checkpoint download/hash step |
| 2. Materialize each artifact to the correct partition resume directory, preserving bytes | PASS — real-checkpoint rehearsal and prefix-hash checks |
| 3. Pass each resume directory to the runner for all six partitions | PASS — six-partition resume rehearsal |
| 4. Verify exact committed-prefix skip and first pending identity without assignment execution | PASS — six real checkpoint rehearsals |
| 5. Verify bank, decision, scientific design, partition, provenance and checkpoint chain; fail closed | PASS — read-only preflight, audit and resume tests |
| 6. Verify exactly 6,650 new identities, zero repeats and zero omissions | PASS — read-only identity audit and six-partition reconciliation |
| 7. Exercise aggregation with all historical prefixes and exact pending suffix identity set; verify 10,000 unique identities | PASS for non-confirmatory aggregation-contract rehearsal, with the explicit synthetic-placeholder limitation in §3 |
| 8. Preserve all six historical artifacts immutably | PASS — archive/prefix hashes verified; no historical artifact modified |
| 9. Record exact research commit and workflow blob | PASS — recorded in §2 and identity supplements |

**Pre-dispatch technical readiness: PASS, bounded to the exact synthetic reference case and the limitations above.** This does not assert that any pending scientific assignment has run or that actual resumed outputs already exist.

## 5. Dispatch conditions and operator control

The existing authorization in `EXEC-001` is now operationally unambiguous. A dispatch is permitted only as follows:

1. Use workflow `.github/workflows/c10-s-theta-a-confirmatory-execution.yml` on branch `research/c10-s-consolidation-draft`, at the exact source commit in §2.
2. Select `confirm_scientific_execution=true`. The workflow input defaults to `false`; false or any other event must not execute assignments.
3. Keep `resume_from_run_id=46406849827`. The workflow independently pins all six artifact IDs and archive SHA-256 digests.
4. The workflow's `resume-preflight` must pass before any partition job can run. Any failure blocks execution.
5. Execute only the six configured partitions, maximum concurrency six, with the 270-minute per-partition timeout. Do not rerun the 3,350 committed records.
6. Allow the workflow's `aggregate-results` job to consume the six actual newly produced partition outputs plus their preserved historical prefixes and create the actual 10,000-record result package.
7. Follow the canonical primary audit, replay gate, final execution-result audit and scientific-closure process. No scientific interpretation is upgraded by dispatch or computational PASS alone.

This decision does not itself trigger the workflow. The explicit GitHub Actions boolean is the final operator control required by `EXEC-001` §6.

## 6. Frozen scope and explicit non-effects

No changes are made to the frozen bank, seeds, scenarios, N=738, M=2, R=1,000, estimand, DGP, estimator, outcome, observation design, denominators, thresholds, acceptance criteria, historical checkpoint records or their provenance.

No authority is granted for a full-bank restart, material-system experiment, AB-06/07 closure, empirical calibration, transportability, general Value claim, or general causal `ΔT_acc → ΔV` claim. C10's general value linkage remains OPEN.

**Confirmatory assignments executed by Runs `46476795595` and the preceding technical validations: 0.**
