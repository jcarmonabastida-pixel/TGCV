# C10-S Accessibility-to-Value Prototype — Implementation Report 001

**Status:** IMPLEMENTED — TECHNICAL SOFTWARE VALIDATION PASS  
**Date:** 2026-12-01  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Validated code commit:** `f1169d4ca0a509698da3486f172177713a3e6c9f`  
**Scientific execution:** NOT AUTHORIZED  
**Confirmatory execution:** NOT AUTHORIZED  
**Main write / claim promotion:** NOT AUTHORIZED

## 1. Scope and disposition

The research-branch prototype adds an audit-ready g_A accessibility evidence adapter and a fail-closed bridge to the existing evaluator-only B1 scalar VCONT potential-outcome contrast.

The prototype has passed its bounded software-level technical validation: the exact 19-module suite (361 tests) passed in both primary execution and clean replay. This is a software-contract result only. It is not a scientific execution, a new causal estimate, or evidence that general TGCV claim C10 is closed.

## 2. Implemented architecture

### 2.1 Accessibility Evidence Bundle

New module: `03_EXPERIMENTS/C10-S/harness/c10s_accessibility_evidence_bundle.py`.

The implementation deliberately preserves the frozen `c10s_world_pipeline.py` source identity. It creates a read-only companion adapter around the existing complete-world result and retrieves the exact structural, Reach and trajectory objects already materialized in the pipeline's static component cache.

The adapter:
- reconstructs the exact cache keys from world/DGP identity, g_A0/g_A1, feasibility, common-R certificates, structural mapping and Reach/trajectory configurations;
- retrieves the cached `g_a_structural_potentials`, `g_a_structural_reachability` and `g_a_potential_trajectories` objects without regenerating them;
- exposes mapping ID/version/SHA, structural mapping targets and direct g_A functional-history rule IDs;
- validates structural/Reach key equality, Reach-to-trajectory target coverage, world/DGP identity, mapping identity and bundle digest;
- fails closed when the exact cache identity or target-history support is unavailable.

The frozen pipeline file is byte-identical to the accepted C10-S sidecar identity:
- `c10s_world_pipeline.py` Git blob SHA: `ee875ac60c0b5921fe5931ca15d1793f01dd9bda`.

This preserves the exact theta_A source binding; the sidecar was not weakened or rewritten.

### 2.2 Accessibility-to-VCONT bridge

Module: `03_EXPERIMENTS/C10-S/harness/c10s_accessibility_value_bridge.py`.

The bridge reuses the existing evaluator-only `ThetaAVContTruthBundle`; it does not recalculate VCONT or substitute realized selection/completion. It:
- joins policy vector support to exact structural potentials under each history and common-R fingerprint;
- derives accessible-U transformation signatures from complete structural snapshots;
- checks policy-induced differences in accessible transformation distributions;
- checks policy-induced differences in downstream potential Reach/trajectory signatures;
- requires non-zero VCONT history contributions to share the same history-level accessibility/trajectory support;
- rejects direct `source == G_A` functional-history pathways as alternative explanations;
- checks world/DGP identity, common-R support, mapping specificity and deterministic result hashing;
- returns positive bounded synthetic policy attribution, zero/adverse bounded attribution, or fail-closed non-identification.

The bridge does not turn the g_A policy estimand into a general causal theorem about abstract `ΔT_acc → ΔV`. Its classification is restricted to the named synthetic DGP, fixed common regime and B1 scalar VCONT outcome.

### 2.3 Focused tests

- `test_c10s_accessibility_evidence_bundle.py`
- `test_c10s_accessibility_value_bridge.py`

The focused tests cover cache-backed bundle exposure, bundle tampering, missing Reach support, positive attribution, direct alternative-path abstention, common-R mismatch, same-history linkage, cross-world identity mismatch, missing-bundle abstention and deterministic bridge-hash replay.

## 3. Technical validation

The established EP-02 integrated synthetic-contract workflow was reused and extended on this research branch. The prototype validation was triggered by a branch push event; no `workflow_dispatch` was used. The existing dispatch route remains restricted to `research/c10-s-consolidation-draft`.

<badge>TECHNICAL PASS</badge>

| Validation item | Result |
|---|---|
| Workflow job creation and exact branch guard | PASS |
| Pinned CPython 3.12.10 and hash-locked dependencies | PASS |
| Primary/replay source materialization | PASS |
| Exact source-tree equivalence assertion | PASS |
| Python compilation of allowlisted sources/tests | PASS |
| Primary 19-module suite | PASS — 361 tests, 14.260 s |
| Clean replay 19-module suite | PASS — 361 tests, 14.367 s |
| Replay test outcomes | PASS — all tests passed in both runs |
| Frozen theta_A world-pipeline sidecar identity | PRESERVED |
| Scientific/confirmatory execution | NOT RUN |

**GitHub Actions run:** [46551383997 — success](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/46551383997)

The primary and replay stderr logs differ only in the elapsed-time line (`14.260s` versus `14.367s`); the 361 test outcomes and final `OK` result are identical. The deterministic bridge-result hash is also checked directly by a dedicated test. The replay is therefore a successful test replay, not a claim that runtime-bearing log files are byte-identical.

### Artifact provenance

- Payload artifact ID: `15440478642`
- Payload ZIP SHA-256: `3ccde49837608ef3815660f1f7fbc342ac0b934b5197055491b1578b7381d074`
- Manifest artifact ID: `15441970366`
- Manifest ZIP SHA-256: `d1a7a3c827782885df339b5f659f554b5161aafcc9a6409691dbe5991ed34e64`
- Manifest records 50 materialized inputs and 19 test modules.
- Primary/replay source-tree equality is asserted in the manifest.

## 4. Validation history and corrective actions

Two earlier technical-suite attempts failed and were not treated as PASS:
- Run `46549812887`: exposed an undefined pipeline variable and an incorrectly specified negative same-history fixture.
- Run `46550127285`: exposed that editing `c10s_world_pipeline.py` invalidated the frozen theta_A sidecar identity, plus a source/target-support boundary issue.

The implementation was then refactored: the frozen pipeline was restored byte-for-byte to blob `ee875ac60c0b5921fe5931ca15d1793f01dd9bda`, and the evidence exposure moved to the cache-backed companion adapter. The next integrated run, `46551383997`, passed all 361 tests in both primary and replay.

These failures were software-validation findings only. No scientific or confirmatory assignments were executed.

## 5. Governance and scientific boundaries

The following remain unchanged:
- `main` and its current governance chain;
- RMA v3.38, Evidence→Claim Matrix v1.47 and RMA traceability v3.38;
- C09 status and scope;
- C10 `ΔT_acc → ΔV` status: OPEN;
- TGCV Core, claim statuses and claim levels;
- frozen theta_A seed bank, historical records and prior run artifacts.

No 10,000-identity confirmatory bank was used. No new scientific execution or confirmatory dispatch occurred. The theta_A workflow push events on the prototype branch executed their registration jobs only; scientific/preflight jobs were skipped.

## 6. Next methodological work

The software prototype has cleared its technical validation gate. The next work is not to increase the roster or launch a scientific run. It is to complete the scientific-methodological audit of the bridge's scenario coverage and interpretation boundaries, particularly:
1. a full negative/adverse structural-accessibility fixture;
2. a full zero-effect fixture where the accessibility/trajectory mechanism is present;
3. target-support non-identification and missing-source-support cases at the adapter/bridge boundary;
4. confirmation that the alternative direct-path control remains fail-closed across all policy histories.

Any later scientific fixture run or confirmatory experiment requires a separate explicit scientific-execution decision. The frozen theta_A bank remains unauthorized for the changed estimand.

`scientific_execution=false`  
`execution_authorized=false`  
`confirmatory_execution_authorized=false`  
`main_write_authorized=false`  
`claim_promotion_authorized=false`
