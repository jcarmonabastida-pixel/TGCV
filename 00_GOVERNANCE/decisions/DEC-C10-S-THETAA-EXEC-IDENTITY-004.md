# DEC-C10-S-THETAA-EXEC-IDENTITY-004 — Corrected checkpoint pin and final pre-dispatch technical identity

**Decision ID:** DEC-C10-S-THETAA-EXEC-IDENTITY-004  
**Date:** 2026-11-30  
**Canonical branch:** `main`  
**Status:** ACCEPTED — SUPPLEMENTAL TECHNICAL IDENTITY AND PRE-DISPATCH EVIDENCE  
**Decision authority:** User instruction to correct the malformed checkpoint SHA-256 pin and continue the already authorized C10-S bounded continuation.  
**Related decisions:** `DEC-C10-S-THETAA-REF-001`, `DEC-C10-S-THETAA-EXEC-001`, `DEC-C10-S-THETAA-EXEC-IDENTITY-001`, `DEC-C10-S-THETAA-EXEC-IDENTITY-002`, `DEC-C10-S-THETAA-EXEC-IDENTITY-003`, `DEC-C10-S-THETAA-DISPATCH-RECON-001`.

## 1. Purpose and precedence

This record registers the corrected confirmatory execution workflow identity and the final read-only technical validation after correcting the malformed SHA-256 literal for historical checkpoint artifact `15384863438`.

It supersedes earlier supplemental records **only** for the exact research source commit and confirmatory execution workflow blob identity listed below. It does not alter, expand or replace the scientific authorization or scope in `DEC-C10-S-THETAA-EXEC-001`, nor any condition in its §5/§6 or `DEC-C10-S-THETAA-DISPATCH-RECON-001`.

## 2. Exact validated identities

- Research branch: `research/c10-s-consolidation-draft`
- Exact source commit: `75e7864898908110622712610e42427129a48d80`
- Confirmatory execution workflow: `.github/workflows/c10-s-theta-a-confirmatory-execution.yml`
- Confirmatory execution workflow Git blob SHA-1: `6938c1167468f139ee8a0b6575dbe17e28d0482a`
- Technical-validation workflow: `.github/workflows/c10-s-theta-a-confirmatory-technical-validation.yml`
- Technical-validation workflow Git blob SHA-1: `aa6dea4df1db7d2c0cb9779f804afef54b51c0fc`
- Confirmatory runner Git blob SHA-1: `82b7379cc24628552efdecca33d35368a1452d4c`
- Decision-binding sidecar Git blob SHA-1: `5e6d354306c813446d041390be74387f74861363`

The corrected execution workflow pins checkpoint artifact `15384863438` to the canonical 64-character archive SHA-256:

`e139dc5588179c955aad7289400ce1b038649f6695014136e14eb3da79fc2873`

This exact value matches §3 of `DEC-C10-S-THETAA-EXEC-001` and the downloaded archive digest independently observed in the technical-validation artifact.

## 3. Final read-only technical validation

Technical-validation Run `46484174460` completed with conclusion `success`.

- Run URL: https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/46484174460
- Event: `workflow_dispatch`
- Branch: `research/c10-s-consolidation-draft`
- Exact source commit: `75e7864898908110622712610e42427129a48d80`
- Technical-validation artifact ID: `15409965030`
- Artifact archive SHA-256: `bc6c527bebe564e5f4086e0501ee088e781e7e93e878fee979f7a74c1543d025`
- All 24 technical stages: PASS.
- Actionlint, syntax, locked dependencies and scientific-execution barrier: PASS.
- Frozen seed bank identity: PASS.
- All six historical checkpoint archives retrieved by exact artifact ID and SHA-256 verified: PASS.
- Six historical committed prefixes audited read-only: PASS.
- Historical committed records: 3,350; unique identities: 3,350.
- Exact pending identities: 6,650.
- Six real checkpoint resume rehearsals: PASS; each committed prefix was preserved and the first pending identity was verified.
- Actual aggregation path rehearsal: PASS; 10,000 unique identities, zero duplicates and zero omissions.
- Bounded N=738 non-confirmatory profile and runner/persistence diagnostics: PASS.
- Confirmatory assignments executed by this technical-validation run: **0**.

The aggregation rehearsal used the exact 3,350 historical committed records and 6,650 schema-valid synthetic placeholders solely to test the real aggregation/package path. The placeholders are not scientific outcomes and must not enter the actual confirmatory result package. The final execution aggregation must use the six actual resumed partition outputs.

## 4. §5 precondition evidence

Run `46484174460` supplies the current read-only evidence for the implementation and identity conditions in `DEC-C10-S-THETAA-EXEC-001` §5:

1. Exact six historical artifacts retrieved by pinned ID and archive digest — PASS.
2. Each archive materialized into its correct partition resume directory with committed bytes preserved — PASS.
3. All six resume directories passed to the actual runner rehearsal — PASS.
4. Exact committed-prefix skip and first pending identity verified without executing assignments — PASS.
5. Frozen bank, decision binding, scientific design, partition, source provenance and checkpoint chain checks — PASS.
6. Exactly 6,650 pending identities, with no repeat or omission — PASS.
7. Actual aggregation path reconciled the six historical prefixes and exact pending identity set into 10,000 unique identities — PASS, with synthetic-placeholder limitation stated in §3.
8. Six historical artifacts remained immutable; archive and committed-prefix hashes verified — PASS.
9. Exact source commit and workflow blob identities are registered in §2 — PASS.

**Read-only technical pre-dispatch evidence: PASS**, bounded to the synthetic reference case and the explicit rehearsal limitations above. This record does not claim that pending scientific assignments have executed.

## 5. Dispatch conditions remain binding

The specific execution authorization remains solely `DEC-C10-S-THETAA-EXEC-001`, as operationally reconciled by `DEC-C10-S-THETAA-DISPATCH-RECON-001`.

A permitted dispatch must still:
- use the exact branch and source commit in §2;
- set the explicit GitHub Actions input `confirm_scientific_execution=true`;
- set `resume_from_run_id=46406849827`;
- independently pass the execution workflow's `resume-preflight`, including exact six artifact IDs and SHA-256 pins, before any partition starts;
- execute only the 6,650 pending identities, with maximum six concurrent partitions and the authorized 270-minute per-partition timeout;
- preserve the 3,350 historical records immutably;
- run the actual aggregation over historical prefixes plus the six real resumed suffixes;
- follow primary audit, replay, final execution-result audit and scientific closure.

If any execution-time precondition fails, stop before assignment execution. This supplemental identity record does not trigger a workflow dispatch and does not waive any fail-closed barrier.

## 6. Scope exclusions

No change is made to the frozen bank, seeds, scenarios, N=738, M=2, R=1,000, estimand, DGP, estimator, outcome, observation design, denominators, thresholds, acceptance criteria, historical checkpoint records or scientific interpretation limits.

No full-bank restart, material-system experiment, AB-06/07 closure, empirical calibration, transportability, general Value claim or general causal `ΔT_acc → ΔV` claim is authorized.

**Confirmatory assignments executed by Run `46484174460`: 0.**
