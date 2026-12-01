# C10-S Accessibility-to-Value Prototype — Implementation Report 005

**Status:** IMPLEMENTED — TECHNICAL SOFTWARE VALIDATION PASS — MAPPING-SPECIFIC POLICY CONTROL  
**Date:** 2026-12-01  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Validated code commit:** `e2e3af5b9487e2fba1ce3acf5370e1a3ef7164da`  
**Technical validation:** [GitHub Actions run 46554812603 — SUCCESS](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/46554812603)  
**Scientific execution:** NOT AUTHORIZED  
**Confirmatory execution:** NOT AUTHORIZED  
**Main write / claim promotion:** NOT AUTHORIZED

This report supersedes Implementation Report 004 for the current branch state. Report 004 remains the historical record for code commit `014008b…`.

## 1. Scope and disposition

The bridge now binds the accessibility interpretation to the exact vector coordinates declared by the versioned g_A structural mapping. The Evidence Bundle exposes the mapping's vector predicate indices and includes them in its content digest. The bridge compares the joint distribution of all non-mapped vector coordinates across g_A0 and g_A1; if those coordinates change, it withholds accessibility-specific attribution.

This closes a further semantic gap: the bridge no longer assumes that a g_A policy contrast is specific to accessibility merely because a U/TRANSFORMATION structural mapping exists. The non-mapped part of the joint policy must remain distributionally fixed.

The 19-module integrated suite passed **370 tests** in both primary execution and clean replay. This is a software-contract result only, not a scientific execution, a new causal estimate, or C10 closure.

## 2. New mapping-specific controls

| Control | Result |
|---|---|
| Mapping vector indices derived only from explicit `GAStructuralTransitionRule.vector_predicates` | PASS |
| Mapping indices included in Evidence Bundle digest and bridge result hash | PASS |
| Non-mapped joint vector-coordinate distribution held fixed across policy arms | PASS for positive/adverse/null fixtures |
| Policy shift on an unmapped vector coordinate | Fail-closed non-identification |
| Existing alternative direct g_A functional path | Fail-closed non-identification |
| Same-history accessibility / trajectory / VCONT linkage | Retained |
| q_X / policy fingerprints / per-history masses / weighted aggregate / EventHistory manifest checks | Retained |

The comparison is over the joint projection onto all non-mapped coordinates, per history and across the full policy distributions. It does not assign semantic meaning to vector coordinates; it uses only the indices explicitly declared by the structural mapping.

## 3. Combined coverage retained

- Positive accessibility-mediated policy contrast.
- Negative/adverse policy contrast.
- Development-only zero-VCONT fixture with accessibility and trajectory changes present.
- Alternative direct g_A functional path.
- Unmapped-coordinate policy change.
- Same-history outcome-linkage rejection.
- Policy fingerprint mismatch and q_X support/mass/aggregate mismatch.
- EventHistory manifest mismatch and support-boundary abstention.
- Typed target-only support materializer, common-R mismatch, cross-world mismatch, missing/tampered bundle and deterministic digest replay.

The mechanism-present null remains a development-only software fixture, not a separately accepted DGP or independently sampled world. No scientific inference is drawn from these fixtures.

## 4. Frozen identities

- `theta_a_calibration_dgp.py`: `d0bc590158d7592e510a280648da009fbbc4f644`
- `c10s_world_pipeline.py`: `ee875ac60c0b5921fe5931ca15d1793f01dd9bda`

Both frozen source identities remain exact. No DGP or frozen pipeline edits were made for this extension.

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
| Primary integrated suite | PASS — 370 tests, 15.152 s |
| Clean replay integrated suite | PASS — 370 tests, 15.222 s |
| Test outcomes | All passed in both runs |
| Frozen DGP identity | PRESERVED |
| Frozen world-pipeline identity | PRESERVED |
| Scientific/confirmatory execution | NOT RUN |

### Reproducibility artifacts

- Workflow run: `46554812603`
- Payload artifact ID: `15441864888`
- Payload ZIP SHA-256: `649337369f60b04e5467d1c8a18bc954d5a694d4c1aa79d87e502437771aa581`
- Manifest artifact ID: `15442203973`
- Manifest ZIP SHA-256: `a807c7c4fbe893971e70acc09ad2dd184a88f0288260dc553154eecf934e8f7a`
- Manifest: 50 materialized inputs; 19 test modules; primary/replay source-tree equivalence asserted.

## 6. Execution and governance exclusions

The push-triggered confirmatory workflow run `46554812732` executed only its registration job; identity verification, scientific execution and result-sealing jobs were skipped. The push-triggered confirmatory technical-validation workflow run `46554812616` executed only its registration job; read-only preflight was skipped.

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
- policy identity;
- q_X support and weighting;
- exact EventHistory manifest support;
- same-history mechanism/outcome linkage;
- structural mapping specificity and invariance of non-mapped vector coordinates;
- absence of the declared direct g_A functional path.

The next operation is a read-only semantic review of whether this collection of controls is sufficient for the narrow permitted interpretation: a specified `g_A` policy-induced accessibility change under a fixed common regime and B1 scalar VCONT in the named synthetic DGP. The review must retain the distinction between that policy effect and a general intervention on abstract `T_acc`.

No scientific execution is authorized by this report.

`scientific_execution=false`  
`execution_authorized=false`  
`confirmatory_execution_authorized=false`  
`main_write_authorized=false`  
`claim_promotion_authorized=false`
