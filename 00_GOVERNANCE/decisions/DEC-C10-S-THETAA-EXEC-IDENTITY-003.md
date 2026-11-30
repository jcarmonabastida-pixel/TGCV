# DEC-C10-S-THETAA-EXEC-IDENTITY-003 — Supplemental confirmatory execution workflow identity

**Decision ID:** DEC-C10-S-THETAA-EXEC-IDENTITY-003  
**Date:** 2026-11-30  
**Canonical branch:** `main`  
**Status:** ACCEPTED — SUPPLEMENTAL EXECUTION-WORKFLOW IDENTITY RECONCILIATION; TECHNICAL PREFLIGHT STILL REQUIRED  
**Decision authority:** Explicit user instruction to continue the C10-S governed workflow after the preceding technical correction and integrated-suite PASS on 2026-11-30.  
**Related decisions:** `DEC-C10-S-THETAA-REF-001`, `DEC-C10-S-THETAA-EXEC-001`, `DEC-C10-S-THETAA-EXEC-IDENTITY-001`, `DEC-C10-S-THETAA-EXEC-IDENTITY-002`, `DEC-C10-S-THETAA-DISPATCH-RECON-001`.

## 1. Purpose

This record supplements the prior identity records to register the exact confirmatory execution workflow after the fail-closed checksum formatting correction. It does not modify the scientific runner, frozen seed bank, historical checkpoints, experiment design or authorization scope.

## 2. Reconciled identities

- Research branch: `research/c10-s-consolidation-draft`
- Exact source commit: `ce1b4b4dd3bee14ab2ac8789346a0f4c30105a97`
- Confirmatory execution workflow: `.github/workflows/c10-s-theta-a-confirmatory-execution.yml`
- Confirmatory execution workflow Git blob SHA-1: `a360f97b75fbb1888a716c2f508bc87b48258d57`
- Technical-validation workflow: `.github/workflows/c10-s-theta-a-confirmatory-technical-validation.yml`
- Technical-validation workflow Git blob SHA-1: `aa6dea4df1db7d2c0cb9779f804afef54b51c0fc`
- Confirmatory runner Git blob SHA-1: `82b7379cc24628552efdecca33d35368a1452d4c`
- Decision-binding sidecar Git blob SHA-1: `5e6d354306c813446d041390be74387f74861363`

The execution-workflow blob above supersedes the earlier execution-workflow pins in `DEC-C10-S-THETAA-EXEC-IDENTITY-001`, `DEC-C10-S-THETAA-EXEC-IDENTITY-002` and `DEC-C10-S-THETAA-DISPATCH-RECON-001), solely for the execution-workflow identity. The technical-validation workflow, runner and sidecar identities remain unchanged.

## 3. Technical evidence for the checksum correction

Integrated contract suite Run `46481389352` completed with conclusion `success`.

- Run URL: https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/46481389352
- Event: `push`
- Branch: `research/c10-s-consolidation-draft`
- Source commit: `ce1b4b4dd3bee14ab2ac8789346a0f4c30105a97`
- Job: `Explicitly authorized integrated synthetic contract suite`
- Exact seventeen-module suite: PASS
- Replay from equivalent source materialization: PASS
- Locked dependencies, compile, source-boundary equivalence and artifact publication: PASS
- Payload artifact ID: `15407915787`; SHA-256 `576d8ccd159e6c7af0e29ef687dff9d54989d6eded76a13f8ca3725d5e5df643`
- Manifest artifact ID: `15407910884`; SHA-256 `b7f78cfed015b7808a6512e8a7e0b8e2645e1aa39ea0b8005eef88971e31a7b3`

This run validates the integrated code/test suite on the exact commit. It is not the manual technical-validation workflow run, does not independently prove successful retrieval and checksum validation of all six historical archives on this new commit, and does not satisfy the final pre-dispatch audit by itself.

## 4. Remaining mandatory gate

Before any confirmatory dispatch, manually run `.github/workflows/c10-s-theta-a-confirmatory-technical-validation.yml` using branch `research/c10-s-consolidation-draft` at commit `ce1b4b4dd3bee14ab2ac8789346a0f4c30105a97`.

The technical-validation run must complete PASS and demonstrate, at minimum:
- the exact execution workflow, runner and sidecar identities above;
- frozen bank identity;
- retrieval and SHA-256 verification of all six exact historical checkpoint artifacts;
- six-prefix resume audit and exact 3,350 committed / 6,650 pending identity reconciliation;
- read-only resume rehearsal without executing a pending assignment;
- non-confirmatory aggregation rehearsal and result-package provenance checks;
- the scientific execution barrier remained closed throughout technical validation.

No confirmatory assignment may execute during this technical-validation run. If any gate fails, stop and diagnose before dispatch.

## 5. Authorization and scope remain unchanged

This decision does not itself authorize or trigger dispatch. The sole execution authorization remains `DEC-C10-S-THETAA-EXEC-001`, as clarified by `DEC-C10-S-THETAA-DISPATCH-RECON-001`. Its complete §5 preconditions, explicit GitHub Actions `confirm_scientific_execution=true` control, pinned `resume_from_run_id=46406849827`, six pinned artifact IDs and SHA-256 digests, six-partition concurrency cap, 270-minute partition timeout, and all audit/replay/closure requirements remain binding.

The 3,350 historical committed records remain immutable. Only the exact 6,650 pending identities may be continued after all mandatory gates PASS. This record authorizes no full-bank restart, no design changes, no material-system work, no AB-06/07 closure, no transportability or general Value claim, and no general causal `ΔT_acc → ΔV` conclusion.

**Confirmatory assignments executed by Run `46481389352`: 0.**
