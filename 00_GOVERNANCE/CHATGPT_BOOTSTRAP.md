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

- Current scientific priority: C10 empirical/predictive extensions after bounded synthetic causal consolidation
- Current general next operation: PT3 book propagation after PT2 reconciliation governance validation; consult PT2_PT4_SCIENTIFIC_PROPAGATION.md.
- General C10 execution authorization: none is implied by this routing statement.
- **Specific C10-S Direct Z_T calibration status:** DEC-C10-109 and DEC-C10-111 consumed by cancelled runs; all historical partial records excluded. DEC-C10-112 consumed by successful run `47157538554` on exact candidate `f4628e2542cfdfbe6be6396cf74a6e35f7cd2e2d`: 6,400 primary records and exact clean replay, independent archive/hash and descriptive metric verification PASS. See DEC-C10-112 §10 for results and limitations. Permanent evidence release `c10s-direct-zt-dec112-evidence`; preservation audit run `47178763185` PASS; ordered global and population-specific identity/seed inventory reconciliation PASS. Calibration evidence closure complete (DEC-C10-112 §11). Historical next operation was confirmatory design review; superseded by accepted C10 consolidation and verified archive. No further dispatch under DEC-C10-112.
- **Specific governed exception — C10-S theta_A bounded synthetic continuation:** the accepted decision `00_GOVERNANCE/decisions/DEC-C10-S-THETAA-EXEC-001.md` explicitly authorizes only the 6,650 pending identities of the frozen 10,000-assignment bank, subject to all operational preconditions in its §5, final read-only pre-dispatch audit PASS, and the explicit `confirm_scientific_execution=true` workflow-dispatch input in its §6. The 3,350 historical committed records must remain immutable and must never be rerun. Supplemental identity and authorization-reconciliation records qualify, but do not broaden, that authorization. This exception does not authorize any other C10 execution, material-system work, or a general `ΔT_acc → ΔV` claim.
- For C10-S Direct Z_T, scientific and preservation gates are closed; no new dispatch. Separate theta_A exception is not broadened or invoked.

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

## C10 current disposition (2026-12-04)
Accepted consolidation 936ec1d supersedes earlier C10 OPEN routing for the synthetic tier only. C10 PASS — BOUNDED SYNTHETIC CAUSAL SUPPORT. No new execution authorized.

Permanent confirmatory archive verified PASS in run 47359640029; see `00_GOVERNANCE/SIP/TGCV_C10_S_DIRECT_ZT_PRESERVATION_RECORD_001.md` and release `c10s-direct-zt-confirmatory-evidence`.
