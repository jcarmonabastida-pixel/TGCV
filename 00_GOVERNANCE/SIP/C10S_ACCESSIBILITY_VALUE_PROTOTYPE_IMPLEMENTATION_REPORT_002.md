# C10-S Accessibility-to-Value Prototype — Implementation Report 002

**Status:** IMPLEMENTED — TECHNICAL SOFTWARE VALIDATION PASS — SCENARIO-COVERAGE EXTENSION  
**Date:** 2026-12-01  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Validated code commit:** `117407ed363d7cbd95b6443983a3238a06186717`  
**Technical validation:** [GitHub Actions run 46553125172 — SUCCESS](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/46553125172)  
**Scientific execution:** NOT AUTHORIZED  
**Confirmatory execution:** NOT AUTHORIZED  
**Main write / claim promotion:** NOT AUTHORIZED

This report supersedes the earlier technical-validation pointer in Implementation Report 001 for the current branch state. The earlier run remains a valid historical validation of its own code commit; this report records the later source state and expanded coverage.

## 1. Scope and disposition

The research-branch prototype now includes:
- a cache-backed, read-only g_A accessibility evidence adapter;
- a fail-closed bridge to the existing evaluator-only B1 scalar VCONT potential-outcome contrast;
- history-level linkage checks for accessibility, trajectory and VCONT;
- scenario tests for positive, adverse, mechanism-present null, alternative direct path and support failures.

The exact 19-module integrated suite passed **365 tests** in both primary execution and clean replay. This is a bounded software-contract result, not a scientific execution, a new causal estimate, or evidence that general TGCV claim C10 is closed.

## 2. Frozen source identities preserved

The following source identities are preserved:
- `c10s_world_pipeline.py`: `ee875ac60c0b5921fe5931ca15d1793f01dd9bda`
- `theta_a_calibration_dgp.py`: `d0bc590158d7592e510a280648da009fbbc4f644`

The initial attempt to add the mechanism-present null fixture by editing the frozen DGP was rejected by the integrated sidecar-identity tests (run `46552912601`, two errors). The DGP source was restored exactly to its authorized blob. The additional null case was then moved into a development-only test fixture derived from the existing positive fixture; the frozen DGP and sidecar identities remain unchanged.

## 3. Scenario and boundary coverage

| Case | Fixture/test | Software disposition |
|---|---|---|
| Positive accessibility-mediated contrast | Existing positive DGP fixture | Identifies only within the stipulated synthetic fixture when same-history linkage and mapping specificity hold |
| Adverse contrast | Existing negative DGP fixture | Classified `ZERO_OR_ADVERSE_WITHIN_SYNTHETIC_DGP`; accessibility and trajectory distributions change, VCONT contrast is negative |
| Zero VCONT contrast with mechanism present | Test-only compensating trajectory rule added to positive fixture | Classified `ZERO_OR_ADVERSE_WITHIN_SYNTHETIC_DGP`; accessibility and trajectory distributions change while every per-history VCONT contrast is zero |
| Alternative direct g_A functional path | Existing alternative fixture | `NOT_IDENTIFIED_OR_MAPPING_NOT_SPECIFIC` |
| VCONT effect outside same-history mechanism support | History-level linkage unit test | Rejected |
| Missing target policy history | Bridge support test | `NOT_IDENTIFIED_OR_MAPPING_NOT_SPECIFIC` |
| Target truth history outside source q_X support | Adapter-boundary test | Empty bundle and fail-closed non-identification |
| Common-R mismatch | Bridge test | Fail-closed non-identification |
| Cross-world/DGP identity mismatch | Bridge test | Contract rejection |
| Missing/tampered/incomplete bundle | Bundle and bridge tests | Fail-closed rejection/abstention |
| Deterministic bridge digest | Repeated identical positive fixture | Identical result hash |

**Important limitation:** the mechanism-present null case is a software-contract fixture, not a newly accepted DGP or an independently sampled synthetic world. The target/source-support test exercises the adapter boundary by retaining target truth contributions while removing a target history from source q_X; it is not a full confirmatory target-only population materialization. No scientific inference is drawn from these tests.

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
| Primary integrated suite | PASS — 365 tests, 15.034 s |
| Clean replay integrated suite | PASS — 365 tests, 15.390 s |
| Test outcomes | All passed in both runs |
| Frozen DGP identity | PRESERVED |
| Frozen world-pipeline identity | PRESERVED |
| Scientific/confirmatory execution | NOT RUN |

### Reproducibility artifacts

- Workflow run: `46553125172`
- Payload artifact ID: `15442235808`
- Payload ZIP SHA-256: `9f117517f5266a56b94f107d4e1e143f3574145802a087d46c9cf405e0988bb6`
- Manifest artifact ID: `15442820396`
- Manifest ZIP SHA-256: `5a952c2cd8518a1e0306cefbfb5ada57a03a0e89933009065a4bbfe807824078`
- The manifest records 50 materialized inputs and 19 test modules, with primary/replay source-tree equivalence asserted.

The failed intermediate software attempt `46552912601` is retained in history, not treated as a PASS. It caught the accidental frozen-DGP identity change. After exact restoration and test-fixture isolation, run `46553125172` passed the full suite in both primary and replay.

## 5. Workflow and execution boundary

The push-triggered confirmatory workflow run `46553125138` executed only its registration job; confirmatory identity verification and execution jobs were skipped. The push-triggered confirmatory technical-validation workflow run `46553125062` executed only its registration job; its read-only preflight was skipped.

No scientific or confirmatory assignments were executed. No 10,000-identity confirmatory bank was used. No `workflow_dispatch` occurred.

## 6. Governance and scientific boundaries

Unchanged:
- GitHub `main`;
- RMA v3.38, Evidence→Claim Matrix v1.47 and RMA traceability v3.38;
- C09 status and scope;
- C10 `ΔT_acc → ΔV` status: OPEN;
- TGCV Core, claim statuses and claim levels;
- frozen theta_A seed bank, historical records and prior run artifacts.

The result is restricted to the named software fixtures, structural mapping, common regime and B1 scalar VCONT. It does not establish a general causal theorem, transportability, industrial validity, general Value, or a population-of-worlds claim.

## 7. Remaining methodological work

The current software-coverage extension is complete. Before any new scientific run, the next design-review work should:
1. specify a separately governed target-only support scenario using the existing typed target-support materializer, if it is needed for the changed estimand;
2. decide whether the development-only mechanism-present null fixture should be formalized as a named DGP scenario or remain solely a software contract test;
3. audit the estimand and weighting semantics against the exact policy-specific potential VCONT contribution manifest;
4. prepare a new scientific-execution decision with its own roster, sample/replication plan, acceptance criteria, resource budget, audit and replay requirements.

No such execution is authorized by this report.

`scientific_execution=false`  
`execution_authorized=false`  
`confirmatory_execution_authorized=false`  
`main_write_authorized=false`  
`claim_promotion_authorized=false`
