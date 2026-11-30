# DEC-C10-S-THETAA-EXEC-IDENTITY-002 — Supplemental technical-validation identity reconciliation

**Decision ID:** DEC-C10-S-THETAA-EXEC-IDENTITY-002  
**Date:** 2026-11-30  
**Canonical branch:** `main`  
**Status:** ACCEPTED — SUPPLEMENTAL TECHNICAL IDENTITY RECONCILIATION; SCIENTIFIC DISPATCH REMAINS CONDITIONAL  
**Decision authority:** Explicit user approval in the TGCV coordination session on 2026-11-30.  
**Related decisions:** `DEC-C10-S-THETAA-REF-001`, `DEC-C10-S-THETAA-EXEC-001`, `DEC-C10-S-THETAA-EXEC-IDENTITY-001`.

## 1. Purpose

This record supplements the technical identity reconciliation in `DEC-C10-S-THETAA-EXEC-IDENTITY-001`. It records the corrected technical-validation workflow identity and its successful read-only validation run. It does not replace the earlier decision, alter the scientific design, or waive any precondition in §5 of `DEC-C10-S-THETAA-EXEC-001`.

## 2. Reconciled source identities

- Research branch: `research/c10-s-consolidation-draft`
- Validated source commit: `b727cdcbdc6100b4158e6253c18e1884046da90c`
- Technical-validation workflow: `.github/workflows/c10-s-theta-a-confirmatory-technical-validation.yml`
- Technical-validation workflow Git blob SHA-1: `aa6dea4df1db7d2c0cb9779f804afef54b51c0fc`
- Confirmatory execution workflow: `.github/workflows/c10-s-theta-a-confirmatory-execution.yml`
- Confirmatory execution workflow Git blob SHA-1: `bc7ce4aa795436a2bb2bee97baf6560972af6652`
- Confirmatory runner Git blob SHA-1: `82b7379cc24628552efdecca33d35368a1452d4c`
- Decision-binding sidecar Git blob SHA-1: `5e6d354306c813446d041390be74387f74861363`

The technical-validation workflow blob supersedes the earlier technical-validation workflow pin in §2 of `DEC-C10-S-THETAA-EXEC-IDENTITY-001` **only for the technical-validation workflow identity**. The earlier record remains applicable to the runner, sidecar and confirmatory execution workflow identities. No scientific executable or experiment identity is changed by this supplement.

## 3. Technical evidence recorded

Technical validation Run `46476795595` completed with conclusion `success`.

- Run URL: https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/46476795595
- Event: `workflow_dispatch`
- Branch: `research/c10-s-consolidation-draft`
- Source commit: `b727cdcbdc6100b4158e6253c18e1884046da90c`
- Artifact ID: `15406211592`
- Artifact name: `c10s-theta-a-technical-validation-b727cdcbdc6100b4158e6253c18e1884046da90c-46476795595`
- Artifact SHA-256: `8e0a1f222ab62a5593faaa797e77386b6974efb65095a4395bee91727869bf1c`

The successful technical-validation report records:
1. workflow syntax/actionlint and dependency-lock controls passed;
2. the scientific execution barrier remained closed;
3. frozen bank and decision-binding identities were checked;
4. six historical checkpoint prefixes were recovered and audited;
5. the real-checkpoint resume rehearsal preserved the six committed prefixes and identified their exact pending boundaries without executing pending assignments;
6. the non-confirmatory real aggregation rehearsal used the six historical prefixes plus explicitly synthetic, non-confirmatory suffix records and passed the 10,000-identity uniqueness/completeness checks;
7. the bounded non-confirmatory pipeline profile and persistence diagnostics passed.

The aggregation rehearsal's 6,650 synthetic suffix records are test fixtures, not scientific execution results. The validation run executed **zero confirmatory scientific assignments**. Its PASS establishes technical rehearsal and identity reconciliation only; it is not the primary experiment, a replay, a scientific result, or scientific closure.

## 4. Authorization boundary and remaining conditions

This record authorizes no new execution. It does not modify the scope, conditions or exclusions of `DEC-C10-S-THETAA-EXEC-001` or `DEC-C10-S-THETAA-EXEC-IDENTITY-001`.

In particular:
- the 3,350 historical committed assignments remain immutable and must not be rerun;
- the 6,650 pending identities remain the only potentially executable continuation;
- any dispatch remains subject to every mandatory precondition in §5 of `DEC-C10-S-THETAA-EXEC-001`, a final read-only pre-dispatch audit, and the explicit dispatch control required by that decision;
- no assignment may be launched by this decision or by the technical validation PASS;
- no changes are made to the frozen bank, seeds, scenarios, N, M, R, estimand, DGP, estimator, denominators, thresholds or acceptance criteria;
- no material-system, transportability, general Value, AB-06/07 or general `ΔT_acc → ΔV` claim is authorized or established.

The bootstrap's current routing instruction and all canonical governance requirements remain applicable. If any authorization or canonical-state contradiction remains, it must be resolved before scientific dispatch; this identity record does not resolve or override it.

## 5. Explicit non-effects

No change is made to TGCV Core, RMA, Evidence→Claim Matrix, RMA traceability, `STATUS.md`, C09 status, C10 claim status, the scientific reference-case decision, the frozen seed bank, historical checkpoints, or the scientific interpretation limits.
