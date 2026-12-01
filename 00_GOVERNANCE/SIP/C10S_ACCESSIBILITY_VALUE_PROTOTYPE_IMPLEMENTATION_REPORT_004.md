# C10-S Accessibility-to-Value Prototype — Implementation Report 004

**Status:** IMPLEMENTED — TECHNICAL SOFTWARE VALIDATION PASS — POLICY / q_X / OUTCOME BINDING EXTENSION  
**Date:** 2026-12-01  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Validated code commit:** `014008b74912b4856719f627ca1d551ada462aff`  
**Technical validation:** [GitHub Actions run 46554266188 — SUCCESS](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/46554266188)  
**Scientific execution:** NOT AUTHORIZED  
**Confirmatory execution:** NOT AUTHORIZED  
**Main write / claim promotion:** NOT AUTHORIZED

This report supersedes Implementation Report 003 for the current branch state. Report 003 remains the historical record for code commit `16ead53…`.

## 1. Scope and disposition

The bridge now verifies that its VCONT contrast is the exact result bound to:
- the supplied `g_A0` and `g_A1` policy objects;
- the source `q_X` support and its per-history masses;
- the policy-specific EventHistory manifest keys;
- the per-history VCONT contribution rows and their weighted aggregate.

The bridge result exposes the bound fingerprints, per-history q_X masses, recomputed weighted contribution sum, and explicit integrity flags. Any mismatch forces `NOT_IDENTIFIED_OR_MAPPING_NOT_SPECIFIC`; a malformed duplicate contribution set is rejected.

The 19-module integrated suite passed **369 tests** in primary execution and clean replay. This is a software-contract result only, not a scientific execution, new causal estimate, or C10 closure.

## 2. New binding and weighting controls

| Control | Test disposition |
|---|---|
| Truth g_A0/g_A1 fingerprints equal supplied policies | PASS for exact policies |
| Changed policy vector not bound to VCONT truth | Fail-closed non-identification |
| Truth q_X fingerprint and history support equal source world q_X | PASS for equal support; abstains for target-only support |
| Per-history contribution masses equal source q_X masses | PASS for exact mass; mismatch rejected for attribution |
| Per-history means reproduce their own contrast | Checked |
| q_X masses sum to one | Checked |
| q_X-weighted sum of per-history contrasts reproduces `theta_A` | PASS for valid source support |
| EventHistory manifest keys equal exact policy vector × history × common-R support | PASS for exact support; mismatch fails closed |
| Existing same-history accessibility / trajectory / VCONT linkage | Retained |
| Alternative direct g_A path, common-R mismatch, cross-world mismatch, missing support | Fail-closed controls retained |

The bridge does not re-estimate VCONT. It audits the exact evaluator-only truth object and verifies that the per-history contributions and policy/source identities are the ones used by that object.

## 3. Existing scenario coverage retained

- Positive accessibility-mediated policy contrast.
- Negative/adverse policy contrast.
- Development-only zero-VCONT fixture with accessibility and trajectory changes present.
- Alternative direct g_A functional path.
- Same-history outcome-linkage rejection.
- Missing policy history and target-only q_X support.
- Typed target-only support materializer using one reserved unsupported history (mass 0.2).
- Common-R mismatch, world/DGP mismatch, missing/tampered bundle and deterministic digest replay.

The mechanism-present null remains a software test fixture, not a separately accepted DGP or independently sampled world. No scientific inference is drawn from any of these fixtures.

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
| Primary integrated suite | PASS — 369 tests, 15.106 s |
| Clean replay integrated suite | PASS — 369 tests, 15.269 s |
| Test outcomes | All passed in both runs |
| Frozen DGP identity | PRESERVED |
| Frozen world-pipeline identity | PRESERVED |
| Scientific/confirmatory execution | NOT RUN |

### Reproducibility artifacts

- Workflow run: `46554266188`
- Payload artifact ID: `15442162065`
- Payload ZIP SHA-256: `f3a9ebe99501230ed56ae9edfa4d2b66795cb0d71de0c74b930dfc517e80a7f9`
- Manifest artifact ID: `15441499849`
- Manifest ZIP SHA-256: `e83e65a774a83aafee3d212857825752c377e479ed1ddc1dc0db6ebdb95e926c`
- Manifest: 50 materialized inputs; 19 test modules; primary/replay source-tree equivalence asserted.

## 6. Execution and governance exclusions

The push-triggered confirmatory workflow run `46554266156` executed only its registration job; identity verification, scientific execution and result-sealing jobs were skipped. The push-triggered confirmatory technical-validation workflow run `46554266254` executed only its registration job; read-only preflight was skipped.

No `workflow_dispatch`, scientific or confirmatory assignments, or use of the frozen 10,000-identity confirmatory bank occurred.

Unchanged:
- GitHub `main`;
- RMA v3.38, Evidence→Claim Matrix v1.47 and RMA traceability v3.38;
- C09 status and scope;
- C10 `ΔT_acc → ΔV` status: OPEN;
- TGCV Core, claim statuses and claim levels;
- frozen theta_A seed bank, historical records and prior run artifacts.

## 7. Next methodological gate

The software bridge now verifies policy identity, q_X support, per-history weighting and EventHistory manifest support. The next operation is a read-only semantic audit of the bridge output against the design's estimand interpretation:
1. confirm that the policy contrast is still correctly described as a specified `g_A` policy contrast under the fixed common regime, not an intervention on abstract `T_acc` in general;
2. check that the accessibility mapping's declared U/TRANSFORMATION changes and the Reach/trajectory signatures are the only route supporting the bounded attribution classification;
3. document any residual distinction between the total policy effect and the mechanism-specific accessibility interpretation.

No scientific execution is authorized by this report.

`scientific_execution=false`  
`execution_authorized=false`  
`confirmatory_execution_authorized=false`  
`main_write_authorized=false`  
`claim_promotion_authorized=false`
