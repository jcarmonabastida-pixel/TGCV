# DEC-C10-S-THETAA-RECOVERY-IDENTITY-001 — Selective NULL world 1 recovery workflow identity

**Decision ID:** DEC-C10-S-THETAA-RECOVERY-IDENTITY-001  
**Date:** 2026-11-30  
**Canonical branch:** `main`  
**Status:** ACCEPTED — SUPPLEMENTAL TECHNICAL IDENTITY AND VALIDATION EVIDENCE  
**Related decisions:** `DEC-C10-S-THETAA-REF-001`, `DEC-C10-S-THETAA-EXEC-001`, `DEC-C10-S-THETAA-EXEC-IDENTITY-004`, `DEC-C10-S-THETAA-DISPATCH-RECON-001`.

## 1. Purpose and precedence

This record registers the exact identity and successful technical validation of the isolated recovery workflow for the single failed partition `THETA_A_NULL_BASE_V1 / outer-000001`.

It does not amend, expand, or replace the scientific design or authorization in `DEC-C10-S-THETAA-EXEC-001`. It does not itself dispatch or authorize a new scientific execution. The recovery workflow's explicit boolean input `confirm_partition_recovery=true` remains the operator control for the single bounded recovery operation.

## 2. Exact validated identities

- Research branch: `research/c10-s-consolidation-draft`
- Exact source commit: `d52f8013e221d3999cd42db33e40e341554f9114`
- Recovery workflow: `.github/workflows/c10-s-theta-a-recover-null-world1.yml`
- Recovery workflow Git blob SHA-1: `b0c08765fa48b05d7aa464e0bdc79f20cc59d08d`
- Technical-validation workflow: `.github/workflows/c10-s-theta-a-confirmatory-technical-validation.yml`
- Technical-validation Run: `46512672918`
- Technical-validation artifact ID: `15424205516`
- Technical-validation artifact archive SHA-256: `0459fd05dab069cd3c0b894f5e0737d37775a6fa863219f3bf615cfb85f08841`

## 3. Technical validation result

Run `46512672918` completed with conclusion `success`.

- Run URL: https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/46512672918
- Event: `workflow_dispatch`
- Branch: `research/c10-s-consolidation-draft`
- Source commit: `d52f8013e221d3999cd42db33e40e341554f9114`
- Main validation job: `Verify setup, recover checkpoints and profile one synthetic fixture` — SUCCESS.
- All 24 technical stages: PASS.
- Actionlint included the exact recovery workflow: PASS.
- Frozen bank and all six historical checkpoint archives retrieved and hash-checked: PASS.
- Six historical committed prefixes audited read-only: PASS.
- Real-checkpoint resume rehearsal and actual aggregation-path rehearsal: PASS, non-confirmatory.
- Non-confirmatory N=738 profile and runner/persistence diagnostics: PASS.
- Confirmatory assignments executed by this validation run: **0**.

The validation did not execute the 425 pending assignments and did not produce scientific outcomes. The aggregation rehearsal remains a technical contract test and is not a substitute for aggregation of actual recovered results.

## 4. Bounded recovery scope

The registered recovery workflow is limited to:

- Partition: `THETA_A_NULL_BASE_V1 / outer-000001`.
- Historical checkpoint artifact: `15384863438`, from Run `46406849827`, with the archive SHA-256 pinned in `DEC-C10-S-THETAA-EXEC-001`.
- Historical committed prefix: 575 records.
- Pending assignments: exactly 425.
- Five already completed partition outputs from Run `46484902243`, retrieved by their exact artifact IDs and SHA-256 digests embedded in the workflow.
- Actual aggregation of those five immutable outputs plus the newly recovered sixth partition, against the frozen seed bank.

The workflow checks out the already validated execution source commit `75e7864898908110622712610e42427129a48d80` for the runner and aggregation. The original five artifacts are downloaded by exact ID and digest and are not overwritten or re-executed. The recovered sixth output is published as a new artifact in the recovery run.

## 5. Dispatch conditions

The recovery dispatch must:

1. use `.github/workflows/c10-s-theta-a-recover-null-world1.yml`;
2. select branch `research/c10-s-consolidation-draft`;
3. set `confirm_partition_recovery=true`;
4. pass the recovery preflight that verifies the frozen bank, original NULL world 1 checkpoint and five completed outputs;
5. execute only the 425 pending assignments in NULL world 1, preserving the 575-record prefix;
6. aggregate the five preserved outputs and the newly recovered sixth output using the actual aggregator.

If any preflight, hash, identity, or exact resume-accounting check fails, the workflow must stop. No other partition may be rerun. No historical artifact may be modified.

## 6. Scientific scope and exclusions

No changes are made to the frozen bank, seeds, scenarios, N=738, M=2, R=1,000, estimand, DGP, estimator, outcome, observation design, denominators, thresholds, acceptance criteria, or interpretation limits.

This record does not claim that recovery has run, that all six actual partitions have been aggregated, or that primary audit, replay, final execution-result audit, or scientific closure have passed. C10's general `ΔT_acc → ΔV` claim remains OPEN.
