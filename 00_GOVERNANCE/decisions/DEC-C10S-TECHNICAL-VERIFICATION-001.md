# DEC-C10S-TECHNICAL-VERIFICATION-001 — Narrow GitHub Actions exception for Direct-ZT regression verification

**Decision ID:** DEC-C10S-TECHNICAL-VERIFICATION-001  
**Date:** 2026-12-02  
**Status:** ACCEPTED — NARROW TECHNICAL VERIFICATION EXCEPTION  
**Canonical branch:** `main`  
**Authority:** Explicit user approval in the TGCV coordination session on 2026-12-02.  
**Related implementation commit:** `a472944a3092db5e7374ebd809112f335f1cab64`  
**Affected workflow:** `.github/workflows/c10-s-focal-harness-tests.yml`

## 1. Purpose

Enable a reproducible GitHub Actions verification of the Direct-ZT DGP interference-partition optimization committed on the research branch. The current integrated suite workflow on `main` was restricted to a different research branch and its source allowlist omitted the Direct-ZT partition regression test. The requested verification therefore could not be performed against the exact optimization commit.

## 2. Authorized change

This decision authorizes only the minimum changes to the integrated technical test workflow on `main`:

- Add a required `target_commit` input, fail-closed to `a472944a3092db5e7374ebd809112f335f1cab64`.
- Require dispatch of the workflow definition from `main`.
- Check out the exact pinned research commit and verify it is an ancestor of `research/c10-s-accessibility-value-prototype`.
- Extend source materialization, compile, test and manifest allowlists with the Direct-ZT partition implementation and its direct test dependencies.
- Run the existing integrated sixteen-module suite plus `test_c10s_direct_zt_isolation_evidence`, followed by the same clean-source replay.
- Preserve source commit, workflow-definition commit/blob identity, runtime, dependencies, tests and artifacts in the execution manifest.

This Decision Record and the single workflow edit are the only changes to `main) authorized here.

## 3. Exact verification scope

The immutable target is `a472944a3092db5e7374ebd809112f335f1cab64`. The added source closure is limited to:
- `c10s_direct_zt_isolation_evidence.py`
- `test_c10s_direct_zt_isolation_evidence.py`
- `c10s_direct_zt_isolation_test_support.py`
- `c10s_direct_zt_pipeline.py`
- Existing allowlisted `c10s_synthetic_components.py` and `c10s_functional_history.py`

The technical question is whether indexed component-manifest construction preserves the former full-scan reference output: component membership, resource membership, interference-resource membership and canonical cluster digests. The pre-existing integrated contracts and clean-source replay remain included.

## 4. Prohibited operations

This decision does not authorize calibration/benchmark dispatch, assignment draws, potential-outcome generation, use or mutation of the nine partial pilot records from run `46934444309`, theta_A execution, changes to DEC-C10-105/106/107, scientific or methodological changes, modification of the Direct-ZT runner/calibration workflow, changes to canonical scientific status, or any scientific claim promotion.

A technical test PASS is not a performance benchmark, calibration result, scientific evidence, or authorization for further execution.

## 5. Dispatch and stop conditions

Fail closed unless dispatch originates from `main`, the target matches the pinned SHA, the target is an ancestor of the authorized research branch, source and replay materializations are identical, locked dependencies and compilation pass, the primary suite passes, and clean replay passes. No automatic calibration or other workflow may follow.

## 6. Interpretation and expiry

PASS supports only the specified software regression and integrated contracts on the exact commit/runtime/replay boundary. It does not establish speedup, calibration resource-budget compliance, correctness of untested Direct-ZT modules, or any scientific conclusion. This exception expires after verification of the pinned commit.
