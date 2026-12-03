# TGCV — ChatGPT Bootstrap / Session Continuity

**Schema:** `TGCV-CHATGPT-BOOTSTRAP-1`
**Purpose:** provide a minimal, canonical entry point for resuming TGCV work in a new ChatGPT session.
**Source of truth:** GitHub repository `jcarmonabastida-pixel/TGCV`, branch `main`.

## Session-start protocol

When a new ChatGPT session starts with **`Carga TGCV`**:

1. Read this file from `main`.
2. Resolve and read `00_GOVERNANCE/CANONICAL_STATE.json`.
3. Resolve and read `STATUS.md`.
4. Resolve the current RMA, Evidence→Claim Matrix, RMA traceability and governance operating principles through the pointers in `CANONICAL_STATE.json`; also resolve `STATUS.md`, the scientific asset registry and the canonical validators.
5. Run or otherwise apply the read-only validators `00_GOVERNANCE/tools/validate_current_state.py` and `00_GOVERNANCE/tools/validate_chatgpt_bootstrap.py` when local execution is available.
6. Check that the declared versions, stable aliases, versioned artifacts and pointers are mutually consistent.
7. IGRT (Integrated Governance Readiness Tracker) is **not an established canonical TGCV artifact or required governance layer**. No IGRT pointer, status file or validation gate is expected. Its absence is not a bootstrap failure. If IGRT is proposed in the future, it must first be established through an explicit governance decision and added to the canonical schema and validators; do not infer or fabricate an IGRT state.
8. If the actual canonical pointers and versions are consistent, report the current state and continue from **Next operation** without reconstructing historical context.
9. If they are inconsistent, report `BOOTSTRAP_BLOCKED_CANONICAL_INCONSISTENCY`, identify the exact conflicting artifacts/versions, and do not silently choose one.

## Canonical repository

- Repository: `jcarmonabastida-pixel/TGCV`
- Branch: `main`
- Canonical rule: GitHub `main` is the authoritative continuity source.

## Authoritative state graph

`CANONICAL_STATE.json → STATUS.md → current RMA pointer/master → current Evidence→Claim Matrix pointer/artifact → RMA traceability → current-state validator → bootstrap validator`

This bootstrap is an index and session-entry protocol. It does **not** replace any authoritative governance artifact and must not be treated as an independent scientific source of truth.

## Current operational routing

The bootstrap must obtain the live values below from the authoritative artifacts at session start; they are recorded here only as routing labels and must not override those artifacts.

- Current scientific priority: `C10 — causal ΔT_acc → ΔV`
- Current general next operation: recover and consolidate the canonical C10 methodological state before any new empirical execution or dataset search.
- General C10 execution authorization: none is implied by this routing statement.
- **Specific governed exception — C10-S Direct Z_T single clean replacement calibration:** accepted decisions `00_GOVERNANCE/decisions/DEC-C10-106_DIRECT_ZT_BOUNDED_SYNTHETIC_CALIBRATION_AUTHORIZATION.md`, `DEC-C10-107_DIRECT_ZT_AUTHORIZATION_BOOTSTRAP_RECONCILIATION.md`, `DEC-C10-108_CLEAN_DIRECT_ZT_CALIBRATION_REAUTHORIZATION.md` and `DEC-C10-109_DIRECT_ZT_SINGLE_REPLACEMENT_CALIBRATION_AUTHORIZATION.md` jointly govern exactly one further clean replacement execution of the frozen calibration: 7,400 new assignment-replicate records (74 configurations × 100), at population sizes 16, 64, 256, 744 and 11,808, followed by its exact clean-source replay, on `research/c10-s-accessibility-value-prototype`. DEC-C10-109 explicitly replaces the consumed authorization after incomplete run `47043347038`; that run's partial records (reported 6,405), checkpoints and ledgers remain immutable historical audit material and must not be imported, resumed, counted or reused. The nine older partial records governed by DEC-C10-108 also remain excluded. No benchmark or migration is permitted. Retain one serial job, 360-minute workflow/job and cumulative primary-plus-replay limits, 7 GB memory ceiling, durable per-replicate checkpoints, exact source commit/workflow/plan-digest pinning, and explicit `confirm_calibration=true`. All nine amended DEC-C10-106 §6 gates must be re-audited PASS against the exact replacement candidate before any assignment draw; read-only validation run `47088940380` is supporting technical evidence, not a substitute for the final exact-identity audit. Any incomplete or over-budget run is PARTIAL/INDETERMINATE and cannot be retried. This is the final permitted attempt under DEC-C10-109; no further batch, confirmatory execution, material-system work, claim promotion or scientific status change is authorized.
- **Specific governed exception — C10-S theta_A bounded synthetic continuation:** the accepted decision `00_GOVERNANCE/decisions/DEC-C10-S-THETAA-EXEC-001.md` explicitly authorizes only the 6,650 pending identities of the frozen 10,000-assignment bank, subject to all operational preconditions in its §5, final read-only pre-dispatch audit PASS, and the explicit `confirm_scientific_execution=true` workflow-dispatch input in its §6. The 3,350 historical committed records must remain immutable and must never be rerun. Supplemental identity and authorization-reconciliation records qualify, but do not broaden, that authorization. This exception does not authorize any other C10 execution, material-system work, or a general `ΔT_acc → ΔV` claim.
- For C10-S, continue from the latest accepted pre-dispatch audit and exact research-branch identities; do not restart methodological recovery already completed. If any §5 precondition or identity check is not PASS, stop before dispatch.

## Continuity rules

- Do not reconstruct project state from ChatGPT memory when canonical GitHub state is available.
- Do not repeat closed tests, experiments or governance operations merely because the previous chat is unavailable.
- Do not infer that an operation is authorized from its description; use the authoritative governance state.
- Do not modify governance artifacts unless the current workflow explicitly authorizes the modification.
- Local execution is for validation or explicitly authorized operations; GitHub `main` remains canonical.
- On any canonical contradiction, stop at the contradiction and diagnose it before continuing.

## Bootstrap integrity

This file is intentionally small. It should remain stable and operational. Dynamic state should be generated or verified from the authoritative artifacts rather than manually duplicated here.

**Validators:** `00_GOVERNANCE/tools/validate_current_state.py` and `00_GOVERNANCE/tools/validate_chatgpt_bootstrap.py` (read-only; do not modify governance).  
**IGRT status:** `NOT_ESTABLISHED / NOT_REQUIRED_BY_CURRENT_CANONICAL_SCHEMA`.

**Bootstrap command:** `Carga TGCV`
