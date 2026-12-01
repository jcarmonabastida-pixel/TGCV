# C10-S Accessibility-to-Value Prototype — Technical Validation Closure 002

**Status:** TECHNICAL SOFTWARE VALIDATION PASS — SCENARIO-COVERAGE EXTENSION — NON-SCIENTIFIC  
**Date:** 2026-12-01  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Validated code commit:** `117407ed363d7cbd95b6443983a3238a06186717`  
**Workflow run:** [46553125172 — SUCCESS](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/46553125172)

This closure supersedes Technical Validation Closure 001 as the current technical-validation record. Closure 001 remains a historical record of the earlier `f1169d4…` code state.

## 1. Closure statement

The expanded research-branch software suite passed:
- primary: 365 tests, PASS, 15.034 seconds;
- clean replay: 365 tests, PASS, 15.390 seconds;
- source-tree equivalence: PASS;
- Python compilation: PASS.

The 19-module suite includes the prototype's positive, adverse, mechanism-present null, alternative-path and support-boundary controls.

This closes only the software-validation gate for code commit `117407ed363d7cbd95b6443983a3238a06186717`. It does not close C10, establish a general causal claim, or constitute scientific execution.

## 2. Key scenario controls

- Positive fixture: bounded accessibility policy effect classified only when mapping, trajectory and same-history VCONT support align.
- Adverse fixture: negative policy contrast is classified as zero/adverse, not positive.
- Mechanism-present null fixture: accessibility and trajectory distributions change, but per-history VCONT contrasts are zero; the fixture is test-only and does not create a new accepted DGP.
- Alternative direct path: forces non-identification.
- Missing policy support, target truth outside source q_X support, common-R mismatch, world/DGP mismatch and missing/tampered bundle: fail closed.
- Deterministic bridge-result hash replay: PASS.

## 3. Frozen identities

- `theta_a_calibration_dgp.py`: blob `d0bc590158d7592e510a280648da009fbbc4f644`
- `c10s_world_pipeline.py`: blob `ee875ac60c0b5921fe5931ca15d1793f01dd9bda`

An intermediate attempt to alter the frozen DGP caused two exact sidecar-identity tests to fail. The source was restored byte-for-byte; the mechanism-present null case was isolated as a development-only test fixture. The successful run validates the restored DGP identity.

## 4. Artifact provenance

- Payload artifact: `15442235808`
- Payload SHA-256: `9f117517f5266a56b94f107d4e1e143f3574145802a087d46c9cf405e0988bb6`
- Manifest artifact: `15442820396`
- Manifest SHA-256: `5a952c2cd8518a1e0306cefbfb5ada57a03a0e89933009065a4bbfe807824078`
- 50 materialized inputs; 19 test modules; primary/replay source-tree equivalence asserted.

## 5. Execution and governance exclusions

- No `workflow_dispatch`.
- No scientific or confirmatory assignments.
- No use of the frozen 10,000-identity confirmatory bank.
- Push-triggered confirmatory workflow: registration only; execution and identity-check jobs skipped.
- Push-triggered confirmatory technical-validation workflow: registration only; preflight skipped.
- No main-branch write, merge, RMA/Matrix/traceability/STATUS update, claim-status change or claim promotion.

C10 `ΔT_acc → ΔV` remains OPEN. The current result is software-contract validation over bounded synthetic fixtures only.

`scientific_execution=false`  
`execution_authorized=false`  
`confirmatory_execution_authorized=false`  
`main_write_authorized=false`  
`claim_promotion_authorized=false`
