# DEC-C10S-TECHNICAL-VERIFICATION-002 — Research-branch dispatch routing amendment

**Decision ID:** DEC-C10S-TECHNICAL-VERIFICATION-002  
**Date:** 2026-12-03  
**Status:** ACCEPTED — NARROW ROUTING AMENDMENT  
**Canonical branch:** `main`  
**Authority:** Explicit user direction that C10-S execution must not run from `main`; this record corrects the dispatch-routing conflict in DEC-C10S-TECHNICAL-VERIFICATION-001.  
**Related decision:** `DEC-C10S-TECHNICAL-VERIFICATION-001`  
**Affected workflow:** `.github/workflows/c10-s-focal-harness-tests.yml`  
**Pinned source commit:** `a472944a3092db5e7374ebd809112f335f1cab64`

## 1. Amendment and precedence

This record supersedes only the dispatch-origin requirement in DEC-C10S-TECHNICAL-VERIFICATION-001 §§2 and 5. The earlier requirement to dispatch from `main` is withdrawn because the execution branch must be the authorized research branch.

All other scope limits, pinned source identity, prohibited operations, provenance requirements, replay requirements, interpretation limits and expiry conditions in DEC-C10S-TECHNICAL-VERIFICATION-001 remain in force.

## 2. Required branch separation

- The workflow definition remains present on `main` so GitHub Actions can discover the manually dispatched workflow.
- The operator must select `research/c10-s-accessibility-value-prototype` as the dispatch ref.
- The workflow must fail closed unless both the event is `workflow_dispatch` and `github.ref` is exactly `refs/heads/research/c10-s-accessibility-value-prototype`.
- The shell-level dispatch validation must independently enforce the same research-branch ref and the pinned target commit.
- No job in this technical-verification workflow may execute when the selected ref is `main`.

## 3. Separation of the two suites

The workflow copy on `research/c10-s-accessibility-value-prototype` must expose two distinct jobs:

1. **Existing integrated synthetic contract suite:** preserve the existing 29-module suite and its push trigger exclusively on `research/c10-s-consolidation-draft`. It must not run on manual dispatch.
2. **Direct-ZT technical regression verification:** a separate manual-dispatch job, guarded to `research/c10-s-accessibility-value-prototype`, using the pinned source commit and the 17-module suite (the 16 legacy modules plus `test_c10s_direct_zt_isolation_evidence`) with its clean-source replay.

The workflow copy on `main` contains only the manual-dispatch technical-verification entry point and the same research-branch guard. The 29-module push suite remains on its existing research branch.

## 4. Integrity and prohibited operations

The manual verification must preserve exact target-commit ancestry checks, identical primary/replay source materializations, hash-locked dependencies, compilation, test execution, runtime and provenance manifests, and artifact capture.

This amendment does not authorize calibration or benchmark dispatch, assignment draws, potential-outcome generation, use or mutation of the partial pilot records from run `46934444309`, theta_A execution, modification of DEC-C10-105/106/107, scientific or methodological changes, modification of the Direct-ZT calibration runner/workflow, canonical scientific-status changes, or scientific claim promotion.

A technical PASS is not a performance benchmark, calibration result, scientific evidence, or authorization for any subsequent execution.

## 5. Expiry

This narrow routing amendment expires with the one-time verification of pinned commit `a472944a3092db5e7374ebd809112f335f1cab64`. It authorizes no workflow launch by itself.
