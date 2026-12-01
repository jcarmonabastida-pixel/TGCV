# C10-S Accessibility-to-Value Prototype — Implementation Preflight 001

**Status:** SOURCE-LEVEL PREFLIGHT COMPLETE — IMPLEMENTATION READY SUBJECT TO TEST-WORKFLOW ISOLATION  
**Date:** 2026-12-01  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Decision:** `DEC-C10S-ACCESSIBILITY-PROTOTYPE-IMPL-001`

## 1. Purpose

Record the source-level reconstruction performed after the bounded research-branch implementation authorization. This is a technical preflight only. No Python code was executed, no GitHub Actions workflow was dispatched, no synthetic fixture was generated, and no scientific execution occurred.

## 2. Source-level findings

### 2.1 Reusable implementation is already present

The current branch source blobs are identical to the historical consolidation branch for the inspected implementation files:

- `c10s_synthetic_components.py` — `a8e7b6eed8cff15f4f70a7b50bb5d5768ae338d3`
- `c10s_world_pipeline.py` — `ee875ac60c0b5921fe5931ca15d1793f01dd9bda`
- `theta_a_calibration_dgp.py` — `d0bc590158d7592e510a280648da009fbbc4f644`
- `c10s_theta_a_decision_binding_v1.json` — `5e6d354306c813446d041390be74387f74861363`

The structural generator already materializes g_A potentials keyed by (history_ref, vector_sha256, r_common_fingerprint). The Reach generator preserves the exact structural snapshot identity; the trajectory generator preserves the Reach key. The EventHistory oracle uses exact (history_ref, vector digest, common-R fingerprint) keys and produces evaluator-only VCONT truth.

### 2.2 First missing piece is a pipeline exposure/validation gap

Within `materialize_c10s_complete_world_from_dgp`, the g_A structural potentials, Reach potentials and potential trajectories are built as local variables and passed into the g_A EventHistory generator. They are not included in the returned `C10SCompleteWorldResult`. The current result exposes D2/Z structural pairs/deltas and theta_A truth, but not a first-class g_A accessibility bundle.

Minimum source change: preserve the already-built objects on the result, with explicit mapping ID/version and exact key alignment. Do not regenerate them in a separate adapter. Preserve backward compatibility for existing consumers.

### 2.3 Second missing piece is causal attribution, not the numerical contrast

The existing `ThetaATruth` already contains q_X-weighted policy-specific potential VCONT means and per-history contrasts. The prototype should reuse those values rather than recalculate the same estimand.

However, `THETA_A_QX_GA_RCOMMON_VCONT` is a g_A policy contrast. It becomes a specific accessibility-mediated contrast only if the declared g_A structural mapping is the only causal route by which g_A changes the EventHistory/VCONT outcome in the relevant comparison. The calibration DGP contains an explicit alternative direct path in its `alternative` mode (functional-history rule `GA-ALTERNATIVE-DISABLES-ADMISSION`, vector index 1). The bridge must detect and fail closed on that path; it must not infer mediation merely because a structural delta and an outcome contrast coexist.

### 2.4 Existing test workflow cannot run unchanged on this branch

`.github/workflows/c10-s-focal-harness-tests.yml` is a 17-module integrated suite. Its dispatch/push guard explicitly requires:
`refs/heads/research/c10-s-consolidation-draft`.

A push to this prototype branch would trigger the existing workflow but fail its hard-coded branch guard. Do not dispatch it unchanged and do not misclassify that failure as a test failure in the prototype.

Before automated validation, isolate the workflow routing so that:
- the existing 17-module workflow remains restricted to its original consolidation branch;
- a dedicated prototype technical-validation workflow runs only on `research/c10-s-accessibility-value-prototype`;
- the prototype workflow compiles and runs the existing 17-module baseline plus the new focused prototype tests, from identical primary/replay source materializations;
- its report labels all fixture generation/tests as software-contract validation, not scientific or confirmatory execution.

No workflow was dispatched during this preflight.

## 3. Minimal implementation sequence

1. Preserve g_A structural, Reach and trajectory potentials in `C10SCompleteWorldResult` without regenerating them.
2. Add result validation for exact history/vector/common-R keys, mapping provenance, world/DGP/unit identity, structural-to-Reach-to-trajectory links and EventHistory manifest coverage.
3. Add a versioned immutable Accessibility Evidence Bundle / Bridge Result, reusing `ThetaATruth.contributions` for policy-specific potential VCONT values and q_X weighting.
4. Implement a fail-closed attribution adjudicator:
   - `ACCESSIBILITY_POLICY_EFFECT_IDENTIFIED_WITHIN_SYNTHETIC_DGP`
   - `ZERO_OR_ADVERSE_WITHIN_SYNTHETIC_DGP`
   - `NOT_IDENTIFIED_OR_MAPPING_NOT_SPECIFIC`
5. Ensure the `alternative` direct-path scenario is blocked as accessibility-specific attribution; include mapping-null, common-R mismatch and support/identity failures.
6. Add focused unit tests.
7. Isolate/add the prototype technical-validation workflow and run exact primary + clean replay.
8. Produce a technical validation report; no scientific run or confirmatory roster use.

## 4. Stop conditions

Stop implementation/validation if:
- g_A policy-to-vector mapping or mapping-to-structural change cannot be traced exactly;
- the mapping changes no declared accessibility property in the positive fixture;
- the DGP has an unblocked direct g_A-to-EventHistory/VCONT path in a purported accessibility-only case;
- any common-R, q_X, feasibility, unit, world/DGP, vector or EventHistory identity does not join exactly;
- the prototype requires silently changing the existing theta_A estimand or frozen DGP semantics;
- workflow isolation cannot be guaranteed.

## 5. Status

- Historical reconstruction: COMPLETE for the inspected source closure.
- Reuse assessment: COMPLETE.
- Implementation authorization: ACCEPTED, research branch only.
- Accessibility Evidence Bundle: NOT IMPLEMENTED.
- Accessibility-to-VCONT Bridge: NOT IMPLEMENTED.
- Focused tests: NOT IMPLEMENTED.
- Automated technical validation: NOT RUN.
- Scientific execution: NOT AUTHORIZED.
- Confirmatory execution: NOT AUTHORIZED.
- Main write / claim promotion: NOT AUTHORIZED.
