# C10-S Accessibility-to-Value Prototype — Implementation Report 006

**Status:** IMPLEMENTED — TECHNICAL SOFTWARE VALIDATION PASS — COMMON-R / OBJECT-KEY INTEGRITY  
**Date:** 2026-12-01  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Validated code commit:** `42bdcecae11bedc40973fc175c6a3bd763bc7e91`  
**Technical validation:** [GitHub Actions run 46555495315 — SUCCESS](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/46555495315)  
**Scientific execution:** NOT AUTHORIZED  
**Confirmatory execution:** NOT AUTHORIZED  
**Main write / claim promotion:** NOT AUTHORIZED

This report supersedes Implementation Report 005 for the current branch state. Report 005 remains the historical record for code commit `e2e3af5…`.

## 1. Scope and disposition

The Evidence Bundle now validates that each structural, Reach and trajectory object is stored under its own exact history/vector/common-R/target key. The bridge explicitly checks that the structural/Reach/trajectory common-R fingerprint for each history equals the common-R fingerprint carried by that same history's VCONT contribution.

A mismatch forces fail-closed non-identification. The bridge also validates the companion bundle before adjudication, so relabelling an object under a different key is rejected.

The 19-module integrated suite passed **370 tests** in primary execution and clean replay. This is a software-contract result only, not a scientific execution, new causal estimate, or C10 closure.

## 2. New common-R and object-key controls

| Control | Result |
|---|---|
| Structural object key equals object's history/vector/common-R identity | PASS |
| Reach object key equals object's history/vector/common-R identity | PASS |
| Trajectory key equals object's history/vector/common-R/target identity | PASS |
| Structural/Reach/trajectory keys remain mutually aligned | PASS |
| Per-history structural common-R equals that history's VCONT contribution common-R | PASS for exact bundle; fail-closed mismatch test |
| Relabelled structural/Reach/trajectory bundle under another common-R | `NOT_IDENTIFIED_OR_MAPPING_NOT_SPECIFIC` |
| Bundle content digest after key/object identity validation | PASS |
| Prior policy, q_X, weighting, EventHistory, mapping-coordinate and same-history controls | Retained |

The common-R control closes the distinction between validating structural evidence and outcome truth separately versus proving they use the same per-history common regime.

## 3. Combined coverage retained

- Positive, adverse and development-only mechanism-present null fixtures.
- Alternative direct g_A functional path.
- Unmapped vector-coordinate change.
- Same-history accessibility / trajectory / VCONT linkage.
- Policy fingerprint, q_X support, per-history mass, weighted aggregate and EventHistory manifest integrity.
- Typed target-only support materializer and missing policy support.
- Common-R mismatch between structural/trajectory evidence and VCONT truth.
- Cross-world identity, missing/tampered bundle and deterministic digest replay.

The mechanism-present null remains a development-only software fixture, not a separately accepted DGP or independently sampled world. No scientific inference is drawn from these fixtures.

## 4. Frozen identities

- `theta_a_calibration_dgp.py`: `d0bc590158d7592e510a280648da009fbbc4f644`
- `c10s_world_pipeline.py`: `ee875ac60c0b5921fe5931ca15d1793f01dd9bda`

Both frozen source identities remain exact.

## 5. Technical validation

The established EP-02 integrated synthetic-contract workflow ran on the research-branch push event. No `workflow_dispatch` was used.

<badge color="success">TECHNICAL PASS</badge>

| Validation item | Result |
|---|---|
| Exact branch guard and source checkout | PASS |
| Pinned CPython 3.12.10 / hash-locked dependencies | PASS |
| Primary and replay source materialization | PASS |
| Source-tree equivalence assertion | PASS |
| Python compilation | PASS |
| Primary integrated suite | PASS — 370 tests, 17.677 s |
| Clean replay integrated suite | PASS — 370 tests, 17.535 s |
| Test outcomes | All passed in both runs |
| Frozen DGP identity | PRESERVED |
| Frozen world-pipeline identity | PRESERVED |
| Scientific/confirmatory execution | NOT RUN |

### Reproducibility artifacts

- Workflow run: `46555495315`
- Payload artifact ID: `15442819096`
- Payload ZIP SHA-256: `460942880212630bb6e197d4d535b41e027e5acdce72561fc0b5850bdac7e0f0`
- Manifest artifact ID: `15443411496`
- Manifest ZIP SHA-256: `06c863232d778d3c5e4147e2dde97c47705013328e1dcba5735077c33079ba46`
- Manifest: 50 materialized inputs; 19 test modules; primary/replay source-tree equivalence asserted.

The preceding run `46555322479` passed the primary suite but failed one test assertion because the adapter's earlier fail-closed identity validation raised its own correct error message before the bridge-level check. The test expectation was aligned with the adapter contract; the subsequent primary and replay both passed. No source identity or scientific contract was changed to obtain the PASS.

## 6. Execution and governance exclusions

The push-triggered confirmatory workflow run `46555495333` executed only its registration job; identity verification, scientific execution and result-sealing jobs were skipped. The push-triggered confirmatory technical-validation workflow run `46555495302` executed only its registration job; read-only preflight was skipped.

No `workflow_dispatch`, scientific or confirmatory assignments, or use of the frozen 10,000-identity confirmatory bank occurred.

Unchanged:
- GitHub `main`;
- RMA v3.38, Evidence→Claim Matrix v1.47 and RMA traceability v3.38;
- C09 status and scope;
- C10 `ΔT_acc → ΔV` status: OPEN;
- TGCV Core, claim statuses and claim levels;
- frozen theta_A seed bank, historical records and prior run artifacts.

## 7. Next methodological gate

The software now checks:
- exact object keys and per-history common-R linkage;
- policy and q_X identity/weighting;
- EventHistory manifest support;
- same-history outcome linkage;
- mapping-specific vector-coordinate invariance;
- absence of the declared direct g_A functional path.

The next operation is a read-only review of the final bridge classifications and permitted scientific wording. The only permitted positive interpretation remains a specified g_A policy-induced accessibility change under the fixed common regime and B1 scalar VCONT within the named synthetic DGP. It is not a general intervention effect on abstract `T_acc` or general TGCV Value.

No scientific execution is authorized by this report.

`scientific_execution=false`  
`execution_authorized=false`  
`confirmatory_execution_authorized=false`  
`main_write_authorized=false`  
`claim_promotion_authorized=false`
