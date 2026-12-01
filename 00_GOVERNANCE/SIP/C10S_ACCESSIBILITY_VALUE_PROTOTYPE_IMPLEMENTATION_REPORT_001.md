# C10-S Accessibility-to-Value Prototype — Implementation Report 001

**Status:** IMPLEMENTATION AUTHORED — TECHNICAL VALIDATION PENDING  
**Date:** 2026-12-01  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Scope:** research-branch software prototype only  
**Scientific execution:** NOT AUTHORIZED  
**Main write / claim promotion:** NOT AUTHORIZED

## 1. Work completed

### 1.1 Accessibility Evidence Bundle exposure

Updated `03_EXPERIMENTS/C10-S/harness/c10s_world_pipeline.py` so the DGP-driven complete-world result can expose the exact already-materialized:

- g_A factorial structural potentials and `TransformationalDelta` objects;
- corresponding factorial Reach potentials;
- corresponding potential trajectories;
- mapping ID/version and mapping SHA-256;
- direct `source == G_A` functional-history rule IDs;
- explicit structural mapping targets (component, semantic type, canonical ID, action);
- deterministic bundle SHA-256.

The pipeline forwards the objects produced by the existing cache/materialization path. It does not create a second independently generated copy. Result validation checks exact structural/Reach keys, Reach-to-structural snapshot binding, trajectory × target coverage, world/DGP/unit identity, mapping identity/hash, EventHistory-manifest support and bundle digest.

Null fixtures without a declared g_A trajectory pathway intentionally expose no accessibility bundle. This preserves the distinction between no structural accessibility intervention and an observed zero causal effect.

### 1.2 Accessibility-to-VCONT bridge

Added `03_EXPERIMENTS/C10-S/harness/c10s_accessibility_value_bridge.py`.

The bridge reuses the reserved evaluator-only theta_A B1 VCONT potential-outcome truth. It does not recompute the outcome or use realized selection/completion.

It:
- joins policy vector support to exact structural potentials under each history and common-R fingerprint;
- derives accessible-U transformation signatures from complete structural snapshots;
- checks that baseline accessibility is invariant across vector-specific potentials;
- checks whether g_A0 and g_A1 induce different distributions over accessible transformation signatures;
- checks whether the same policy contrast changes the downstream potential Reach/trajectory signature distribution, without adjusting the total VCONT contrast for those mechanisms;
- uses the canonical `ExecutedTrajectoryStep.executed_state` field in trajectory signatures;
- verifies the evidence-bundle digest;
- requires mapping targets to be U/TRANSFORMATION objects;
- fails closed if any direct `source == G_A` functional-history rule exists;
- reports the exact theta_A policy contrast and per-history contrasts;
- distinguishes an identified positive accessibility-policy effect, a zero/adverse effect, and non-identification/mapping non-specificity;
- emits a deterministic result hash.

This is still a bounded synthetic policy contrast. It is not a general causal theorem, not real-world empirical evidence and not general Value.

### 1.3 Focused tests authored

Added:
- `test_c10s_accessibility_evidence_bundle.py`
- `test_c10s_accessibility_value_bridge.py`

The tests cover:
- positive fixture evidence-bundle support and mapping provenance;
- tampered bundle digest rejection;
- missing Reach support rejection;
- positive synthetic accessibility-policy effect with a downstream trajectory-policy contrast;
- alternative direct g_A functional pathway forcing non-identification;
- common-R support mismatch forcing non-identification;
- null fixture with no accessibility bundle forcing non-identification;
- identical positive fixture replay producing an identical bridge result hash.

Tests are authored but have not yet been executed.

## 2. Workflow routing and observed Actions status

A branch-local technical workflow was added:
`.github/workflows/c10-s-accessibility-value-prototype-tests.yml`.

It is scoped to the prototype branch and is intended to:
- install the hash-locked harness dependencies;
- compile the changed pipeline, bridge and tests;
- run focused tests plus complete-world integration tests;
- repeat from an independently materialized identical source tree;
- verify bytecode/cache cleanliness.

The branch-local workflow repeatedly creates failed Actions runs with zero jobs (latest observed Run `46548086186`). A separate minimal branch-scoped smoke workflow also produced a failed run with zero jobs (`46547976178`) and was removed immediately afterward. This points to a repository Actions scheduling/approval/configuration issue affecting newly introduced branch workflows; the available API response does not expose a definitive cause. The code itself has therefore not been compiled or tested by Actions. These are workflow-registration failures, not test failures, and must not be reported as PASS or FAIL for the Python code.

The pre-existing EP-02 integrated workflow initially triggered on prototype-branch pushes and failed its explicit branch guard before checkout/compile/test (e.g. Run `46546049275`). Its push trigger was narrowed on this branch to `research/c10-s-consolidation-draft`, preventing recurrence on the prototype branch. No EP-02 tests ran in those guard-failure runs.

The existing theta_A technical-validation workflow ran only its registration step on prototype pushes; its fixture-validation job was skipped. The existing theta_A confirmatory-execution workflow likewise ran only its registration step; the historical-record verification, partition execution and result reconciliation jobs were skipped. These are not new scientific executions.

## 3. Current technical status

| Item | Status |
|---|---|
| Existing g_A structural/Reach/trajectory implementation reused | SOURCE VERIFIED |
| Evidence bundle exposure | IMPLEMENTED IN SOURCE |
| Bundle identity and digest validation | IMPLEMENTED IN SOURCE |
| Direct g_A pathway metadata | IMPLEMENTED IN SOURCE |
| Accessibility-to-VCONT bridge, including required policy-induced trajectory contrast | IMPLEMENTED IN SOURCE |
| Focused positive/negative-control tests | AUTHORED |
| Python compilation | NOT RUN |
| Focused tests | NOT RUN |
| Complete-world integration tests | NOT RUN |
| Deterministic clean replay | NOT RUN |
| Scientific execution | NOT AUTHORIZED |
| Confirmatory execution | NOT AUTHORIZED |
| Main write / claim promotion | NOT AUTHORIZED |

## 4. Stop conditions and next action

Do not interpret source authoring or workflow registration as technical validation.

Next required action is to obtain a runnable, isolated technical-validation route for the research-branch code, then compile and run the focused tests and complete-world integration tests with deterministic replay. If any test fails, diagnose and correct on this branch only.

After technical validation, inspect the positive and alternative pathway adjudications and confirm that the bridge only attributes accessibility-specific effects when the structural mapping is U/TRANSFORMATION-specific, the policy contrast changes downstream potential trajectories, and no direct g_A functional-history path is declared.

A separate scientific-execution decision is still required before any development fixture run that is classified as scientific, any new roster, or any confirmatory dispatch. The frozen theta_A seed bank is not authorized for this new estimand.

`scientific_execution=false`  
`execution_authorized=false`  
`confirmatory_execution_authorized=false`  
`main_write_authorized=false`  
`claim_promotion_authorized=false`


## 5. Subsequent implementation hardening (2026-12-01)

The bridge was tightened after source review. It now compares the g_A0/g_A1 distributions over exact downstream potential-trajectory signatures (including Reach, selection, route, execution and executed-step states) and will not classify an accessibility-specific VCONT effect unless both the accessible-transformation distribution and the downstream trajectory distribution change. The total evaluator theta_A VCONT contrast remains untouched; Reach/trajectory are treated as linked mechanisms, not adjustment variables.

The trajectory signature uses the canonical `ExecutedTrajectoryStep.executed_state` field. The positive fixture test now asserts a downstream trajectory-policy change. The primary and clean-replay workflow commands now execute the same three suites, including the bridge suite.

Additional workflow diagnosis:
- Prototype workflow Run `46548086186`: failed, zero jobs.
- Minimal branch-scoped smoke workflow Run `46547976178`: failed, zero jobs; temporary smoke workflow removed in commit `4e807f99b665bed5dcddfcfc9e4de0b71388ceaa`.
- Existing theta_A push registration jobs remained successful and their scientific/preflight jobs remained skipped. No confirmatory or scientific assignments were executed.

This hardening is source-level only. Compilation, focused tests, integration tests and replay remain NOT RUN pending a functioning technical-validation route.


## 6. Workflow routing recovery (2026-12-01)

The standalone prototype workflow and a temporary scheduling smoke workflow were removed after repeated zero-job failures. An attempted branch-local job insertion into the established C10-S technical-validation workflow also produced zero-job failures; that workflow was immediately restored byte-for-byte from `main` on this research branch.

After restoration, the established workflow returned to its prior behavior: Run `46548401826` completed successfully with the existing `register` job only and the preflight job skipped. This is a workflow-registration success, not execution of the new prototype tests.

The accepted implementation Decision Record excludes workflow dispatch. No workflow dispatch was attempted. The next valid route must preserve that exclusion and avoid altering the established workflow unless a separately reviewed, syntactically validated change is available.

Latest relevant source changes:
- trajectory-linkage hardening: `d681c3f32c5241d55011ca0e7591d12fcd78f5c5`
- canonical trajectory step-field correction: `544517260fd71034736d88a546698174ceda36c6`
- deterministic bridge replay test: `fcca397729c005a18719aa1845579a8370dcb27a`
- common-R mismatch negative control: `6c1cd31042289b219c619a653296e381917763ee`

The established C10-S technical-validation workflow was restored from main in commit `0a8e6d18f9191e9c79dd871240b8ba288b747eb8`. No changes were made to main. No confirmatory assignment or scientific execution occurred.


## 7. Same-history causal-linkage hardening (2026-12-01)

A source review identified a material attribution gap: the previous bridge required some histories to show an accessibility-distribution change and some (not necessarily the same histories) to show a downstream trajectory-distribution change, while the VCONT contrast was aggregated across q_X histories. That could allow a positive aggregate policy contrast to be labelled accessibility-specific even when its non-zero history contributions did not share the declared accessibility/trajectory pathway.

The bridge now applies a fail-closed history-level linkage rule:
- every history with a non-zero evaluator VCONT policy contrast must also show both a g_A-induced accessible-U transformation distribution change and a downstream potential-trajectory distribution change;
- at least one history must exhibit the linked accessibility/trajectory mechanism;
- zero-effect cases remain classifiable as bounded zero only when the mechanism support itself is present;
- the aggregate theta_A policy contrast is unchanged and remains the existing evaluator-only estimand;
- the per-history attribution-support decisions are included in the deterministic result hash.

The bridge also rejects a theta_A truth bundle whose world/DGP identity differs from the world carrying the accessibility bundle, even if the altered truth bundle has a self-consistent content hash.

New source-level tests cover:
- non-zero VCONT contrast outside same-history accessibility/trajectory support → linkage rejected;
- zero VCONT contrast with mechanism support → linkage accepted for bounded zero adjudication;
- cross-world/DGP truth-bundle identity mismatch → rejected.

Relevant commits:
- history-level bridge hardening: `69d0f4268c30019fe729fab483b511b1ad1440d7`
- history-linkage and identity tests: `9f06af62b6089e4e963e6bbb1f5ce77686439b28`

These changes are IMPLEMENTED IN SOURCE and tests are AUTHORED only. No Python compilation, focused test run, integration suite or replay has been executed. No workflow dispatch, scientific execution, confirmatory execution, main write or claim promotion occurred.
