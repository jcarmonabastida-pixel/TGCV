# C10-S Accessibility-to-Value Prototype — Implementation Report 003

**Status:** IMPLEMENTED — TECHNICAL SOFTWARE VALIDATION PASS — TYPED SUPPORT-BOUNDARY EXTENSION  
**Date:** 2026-12-01  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Validated code commit:** `16ead538c1d6f359c6f192f8d9c06abedcb6ce81`  
**Technical validation:** [GitHub Actions run 46553585530 — SUCCESS](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/46553585530)  
**Scientific execution:** NOT AUTHORIZED  
**Confirmatory execution:** NOT AUTHORIZED  
**Main write / claim promotion:** NOT AUTHORIZED

This report supersedes Implementation Report 002 for the current branch state. Report 002 remains the historical record for code commit `117407e…`.

## 1. Scope and disposition

The prototype now has a tested typed target-only support case using the existing `ThetaACalibrationDGPProfile` and `configure_target_only_support_fixture` machinery. The adapter correctly refuses to attach a g_A evidence bundle when the target truth includes a history outside the source-world q_X support. The bridge then returns `NOT_IDENTIFIED_OR_MAPPING_NOT_SPECIFIC`.

The exact 19-module integrated suite passed **366 tests** in both primary execution and clean replay. This remains a software-contract result, not a scientific execution, a new causal estimate, or evidence that general TGCV claim C10 is closed.

## 2. Scenario and support-boundary coverage

| Case | Fixture/test | Software disposition |
|---|---|---|
| Positive accessibility-mediated contrast | Existing positive DGP fixture | Identifies only within the stipulated fixture when mapping, trajectory and same-history VCONT support align |
| Adverse contrast | Existing negative DGP fixture | Classified `ZERO_OR_ADVERSE_WITHIN_SYNTHETIC_DGP`; accessibility and trajectory distributions change, VCONT contrast is negative |
| Zero VCONT contrast with mechanism present | Test-only compensating trajectory rule added to positive fixture | Accessibility and trajectory distributions change while per-history VCONT contrasts are zero |
| Alternative direct g_A functional path | Existing alternative fixture | `NOT_IDENTIFIED_OR_MAPPING_NOT_SPECIFIC` |
| VCONT effect outside same-history mechanism support | History-level linkage test | Rejected |
| Missing target policy history | Bridge support test | `NOT_IDENTIFIED_OR_MAPPING_NOT_SPECIFIC` |
| Target truth outside source q_X support — typed profile | Existing typed target-only profile/materializer, one reserved unsupported history with mass 0.2 | Adapter returns empty bundle; bridge abstains |
| Target truth outside source q_X support — direct boundary mutation | Adapter-boundary test | Empty bundle and fail-closed non-identification |
| Common-R mismatch | Bridge test | Fail-closed non-identification |
| Cross-world/DGP identity mismatch | Bridge test | Contract rejection |
| Missing/tampered/incomplete bundle | Bundle and bridge tests | Fail-closed rejection/abstention |
| Deterministic bridge digest | Repeated identical positive fixture | Identical result hash |

**Scope limitation:** the mechanism-present null case is a development-only software fixture, not a separately accepted DGP or independently sampled world. The typed target-only case uses the existing development materializer and a small fixture; it is not a confirmatory run and does not change the frozen bank or the prior theta_A result.

## 3. Frozen identities

- `theta_a_calibration_dgp.py`: `d0bc590158d7592e510a280648da009fbbc4f644`
- `c10s_world_pipeline.py`: `ee875ac60c0b5921fe5931ca15d1793f01dd9bda`

Both frozen identities remain exact. The prior failed intermediate attempt to alter the DGP was caught by sidecar-identity tests; the DGP was restored byte-for-byte, and subsequent fixtures were isolated in tests.

## 4. Technical validation

The established EP-02 integrated synthetic-contract workflow ran on the research-branch push event. No `workflow_dispatch` was used.

<badge color="success">TECHNICAL PASS</badge>

| Validation item | Result |
|---|---|
| Exact branch guard and source checkout | PASS |
| Pinned CPython 3.12.10 / hash-locked dependencies | PASS |
| Primary and replay source materialization | PASS |
| Source-tree equivalence assertion | PASS |
| Python compilation of allowlisted sources/tests | PASS |
| Primary integrated suite | PASS — 366 tests, 17.225 s |
| Clean replay integrated suite | PASS — 366 tests, 18.049 s |
| Test outcomes | All passed in both runs |
| Frozen DGP identity | PRESERVED |
| Frozen world-pipeline identity | PRESERVED |
| Scientific/confirmatory execution | NOT RUN |

### Reproducibility artifacts

- Workflow run: `46553585530`
- Payload artifact ID: `15441424183`
- Payload ZIP SHA-256: `a122b378e3d0eb023dfb9ce11e3b332e7bd56dabd8b87c6e17de6ce8a42c6e28`
- Manifest artifact ID: `15442606294`
- Manifest ZIP SHA-256: `5f8c540e6f040f8a497795eff98a9539c88a6e20c384ce071f235fdf1d492006`
- Manifest: 50 materialized inputs; 19 test modules; primary/replay source-tree equivalence asserted.

## 5. Execution and governance exclusions

The push-triggered confirmatory workflow run `46553585599` executed only its registration job; identity verification, scientific execution and result-sealing jobs were skipped. The push-triggered confirmatory technical-validation workflow run `46553585548` executed only its registration job; read-only preflight was skipped.

No `workflow_dispatch`, scientific or confirmatory assignments, or use of the frozen 10,000-identity confirmatory bank occurred.

Unchanged:
- GitHub `main`;
- RMA v3.38, Evidence→Claim Matrix v1.47 and RMA traceability v3.38;
- C09 status and scope;
- C10 `ΔT_acc → ΔV` status: OPEN;
- TGCV Core, claim statuses and claim levels;
- frozen theta_A seed bank, historical records and prior run artifacts.

## 6. Next methodological gate

The software scenario-coverage extension is complete. The next operation should be a design-level audit, not a new sample or execution:
1. audit the estimand and weighting semantics against the exact policy-specific potential VCONT contribution manifest;
2. verify that the bridge's reported per-history contrasts are exactly the contributions to the q_X-weighted aggregate and that no contribution is dropped or duplicated;
3. specify the smallest separate scientific design/authorization needed for the changed estimand, if the design audit passes.

No such execution is authorized by this report.

`scientific_execution=false`  
`execution_authorized=false`  
`confirmatory_execution_authorized=false`  
`main_write_authorized=false`  
`claim_promotion_authorized=false`
