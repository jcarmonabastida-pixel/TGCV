# DEC-C10-112 — Reduced-population Direct-ZT calibration authorization

**Decision ID:** DEC-C10-112  
**Date:** 2026-12-03  
**Canonical branch:** `main`  
**Status:** DRAFT — NOT AUTHORIZED  
**Authority:** Preparation record only. No assignment generation, potential-outcome generation, calibration, replay or workflow dispatch is authorized by this draft.

## 1. Purpose and relationship to prior decisions

This draft prepares a redesigned, reduced-population C10-S Direct-Z_T synthetic calibration after cancellation of run `47118094472`.

The run is recorded by GitHub Actions as `completed / cancelled`. Its primary calibration step was cancelled and the exact clean-source replay was skipped. No result from that run is accepted as a completed calibration.

DEC-C10-111 is consumed by that cancellation under its own finality clause. It is not amended, revived or reused. All partial outputs, checkpoints, assignments, seeds and intermediate material from run `47118094472`, and all earlier partial runs excluded by DEC-C10-111, remain immutable historical audit material. They must not be imported, resumed, counted, rebound or reused.

This draft is a new design proposal. It must pass implementation, read-only validation and exact-candidate pinning before it can be considered for explicit user approval.

## 2. Scientific objective and unchanged causal design

The objective remains to evaluate, in a falsifiable synthetic setting, whether randomized access to the focal transformation changes the value outcome measured through the complete functional chain.

The following remain invariant unless a separately approved design review establishes a necessary change:

- Direct intervention and assignment axis: `Z_T`.
- Causal estimand: the existing q_X-weighted direct-Z_T effect on `V_CONT`.
- Independent Bernoulli(0.5), unstratified assignment at the evidence-backed interference-cluster level.
- Four-service-unit interference clusters, preserving the shared rival deployment opportunity and the existing no-between-cluster-interference evidence gate.
- Balanced `ENABLED × initial admission` factorial support and the separate `Need_preZ` census.
- The full chain: accessibility pair / structural and Reach evaluation / trajectory / deployment / EventHistory / evaluator-side `V_CONT` truth / assigned-arm S3 observation / restricted q_X weighting / observed-data HT estimator.
- Missing, censored, delayed or unresolved measurement remains indeterminate; no conversion of absence to zero.
- Estimator truth separation, source provenance, deterministic seed derivation, exact identity checks and interpretation firewall.

The change proposed here is population scope and the statistical interpretation of the calibration outputs. It does not redefine the estimand or weaken the randomization and interference controls.

## 3. Proposed reduced population and workload

Proposed population sizes:

`(16, 64, 256, 744)`

The maximum population is therefore 744 service units, a sixteen-fold reduction from 11,808. Each population remains divisible by eight and supports the four-cell factorial balance. At N=744, the existing four-unit cluster structure yields 186 independently randomized clusters; the Need_preZ inclusion/exclusion alternation remains balanced across clusters.

Proposed scenario allocation:

- N=16: the complete 27-scenario probability/boundary grid plus the seven predeclared effect-curve scenarios = 34 configurations.
- N=64, 256 and 744: the three frozen sample-size scenarios (central reference, no-attempt boundary, adverse-controller boundary) plus the seven predeclared effect-curve scenarios = 10 configurations per population.
- Total: 64 configurations.
- Assignment replicates: 100 per configuration.
- New primary identities: 6,400 (64 × 100).
- Exact clean-source replay: the same 6,400 identities.
- Historical records imported or reused: zero.
- Benchmark/pilot execution: none.

This preserves the full sensitivity grid at the smallest population and carries the central, key boundary and predeclared effect-curve checks across the reduced size range. It removes the 11,808 population rather than treating its prior precision target as a scientific necessity.

## 4. Statistical interpretation redesign

The current four-unit cluster design and equal q_X weights imply:

`r_95(N) = sqrt(118.044... / N)`

The conservative finite-sample Hoeffding radii are approximately:

| N | Independent clusters | 95% Hoeffding radius |
|---:|---:|---:|
| 16 | 4 | 2.716 |
| 64 | 16 | 1.358 |
| 256 | 64 | 0.679 |
| 744 | 186 | 0.398 |
| 2,952 | 738 | 0.200 |
| 11,808 | 2,952 | 0.100 |

The existing predeclared controller-error effect curve has maximum absolute effect 1/6 (approximately 0.167). Therefore, at N=744, the conservative 95% Hoeffding interval is not a useful per-replicate zero-exclusion/power criterion. The reduced design must not retain interval exclusion as a pass/fail criterion or interpret an interval containing zero as evidence that the causal effect is absent.

The calibration output contract must be revised to report, without outcome-selected thresholds:

- evaluator-only synthetic causal truth for each scenario;
- observed-data HT point estimate for each assignment replicate;
- mean estimate, mean bias, mean absolute error and RMSE across the 100 assignment replicates;
- point-estimate sign recovery and wrong-direction rate for nonzero truth;
- measurement abstention rate;
- the existing 95% Hoeffding radius and empirical interval coverage as conservative descriptive diagnostics only.

The existing Hoeffding interval may remain in the output for transparency, but its power/sign-exclusion fields must be explicitly labelled diagnostic and must not determine calibration PASS/FAIL. No inferential acceptance threshold is introduced by this draft. No p-value, confirmatory claim, real-world causal claim or claim promotion is authorized.

The synthetic evaluator truth remains separate from the Analyzer-facing estimator. Calibration evaluates recovery of known synthetic truth under repeated randomized assignments; it does not establish that a real-world system has the same effect.

## 5. Technical implementation required before authorization

The research-branch implementation must be updated and validated before this decision can be accepted:

1. Freeze the reduced population/scenario plan and its exact 6,400-identity inventory.
2. Update the read-only preflight, identity audit, plan digest, tests and workflow assertions from 7,400/74 to 6,400/64.
3. Implement and test the revised estimator-recovery summaries in §4 without changing the estimator or truth boundary.
4. Remove obsolete 11,808-specific workload assumptions from the active calibration workflow. Historical benchmark/migration tools may remain archived but must not be invoked by the new workflow.
5. Preserve source-closure hashing, deterministic seeds, exact primary/replay source identity, atomic checkpoints and phase-level progress.
6. Run the exact-candidate read-only audit and all relevant equivalence, contract, end-to-end, functional-history, measurement, estimator and checkpoint tests.
7. Record exact candidate commit, workflow blob/content hashes, plan digest, source-closure digest and read-only preflight artifact identity in the final authorization.
8. Verify that no execution path can start calibration without a separate accepted decision and explicit workflow-dispatch confirmation.

The exact reduced-design candidate has now been technically validated on `research/c10-s-accessibility-value-prototype` at commit `365820ce44ad5e2b6fd182bf523d61eb3a3b4364`. Its workflow and preflight pins are recorded in §9. This candidate remains unauthorized for calibration until this decision is finalized and explicitly approved.

## 6. Proposed resource and execution controls

Subject to exact-candidate validation and later explicit approval:

- One serial GitHub Actions job on `research/c10-s-accessibility-value-prototype`; never `main`.
- Maximum workflow/job and cumulative primary-plus-replay wall time: 360 minutes.
- Maximum process address-space: 7 GiB.
- Durable atomic checkpoints every five assignment replicates.
- Phase-level progress events for shared preparation, trajectory generation, deployment, EventHistory, V_CONT truth and attribution.
- No benchmark-only run, pilot, historical migration, import, resume or continuation.
- Primary and replay must use identical clean source closures and compare replicate CSV, scenario summaries and manifests byte-for-byte.
- Any failed gate, identity mismatch, interruption, incomplete primary/replay, output mismatch, memory breach or budget breach results in PARTIAL / INDETERMINATE. No retry or replacement is authorized by this draft.

## 7. Scientific interpretation firewall

Even if the reduced calibration and exact replay complete and agree:

- Results remain synthetic calibration evidence only.
- The run is non-confirmatory.
- It does not authorize material-system work.
- It does not promote C10 `ΔT_acc → ΔV/Value` from OPEN.
- It does not alter C09 or any other scientific status.
- It does not support general, predictive, universal or real-world value claims.

## 9. Reduced-design implementation and read-only validation status

The reduced implementation is committed on the research branch:

- Candidate commit: `365820ce44ad5e2b6fd182bf523d61eb3a3b4364`
- Workflow: `.github/workflows/c10-s-direct-zt-calibration.yml`
- Workflow Git blob SHA: `691a5cd4d78ede06d3769d0a87c493ef92983062`
- Workflow content SHA-256: `a2cbbe8e6cc4838289793403e9c8315845a2dfa3cae277bfdc22a874ebff490c`
- Frozen plan SHA-256: `c96d75bc18905c20b963f1ada85cb420792c015cb0462dd5b36a552cb0d586f8`
- Complete source-closure SHA-256: `8e84fba2707b8c2a2ae0ba6f344e1845041f511938b350edc03fb315f2272e43`

The read-only GitHub Actions validation run `47151597085` completed successfully on the exact candidate commit. Its preflight reported `disposition=PASS`, `dispatch_eligibility=PASS`, and all nine dispatch gates PASS. It enumerated exactly 64 configurations and 6,400 unique assignment identities and seed commitments; verified N=744 as 186 four-unit interference clusters with balanced factorial q_X mass 0.25 per cell and Hoeffding radius 0.3983233384; imported zero historical records; and generated neither assignments nor potential outcomes.

The exact-candidate equivalence and execution-contract suite passed: 103 tests in 3.455 seconds. The workflow then stopped at its read-only guard as intended. Primary calibration, replay, assignment draws and potential-outcome generation were all skipped. The preflight artifact is GitHub Actions artifact `15747604313`, ZIP SHA-256 `d8418a1758870a087c1230086fc8cb8097c334a833a1af21f98c0caace662836`.

An earlier read-only run `47150621436` on parent candidate `7d96c5118873f89c0c2f6f0080f91d120a31cdba` stopped because that commit's workflow identity did not satisfy gate 8. It generated no assignments or potential outcomes and is superseded as a technical validation attempt by the successful exact-candidate run above. The workflow was subsequently aligned in commit `365820ce44ad5e2b6fd182bf523d61eb3a3b4364`.

This validation is technical/read-only evidence only. It does not authorize calibration, replay or any scientific execution.

## 8. Approval and operative status

This document remains:

`DRAFT / REDUCED-POPULATION DESIGN PROPOSAL / NO EXECUTION AUTHORIZED`.

It becomes an authorization only after:
1. the research-branch implementation and exact-candidate read-only validation are complete;
2. all pins, hashes, resource controls and stop conditions are recorded in this decision;
3. the user explicitly approves the final version; and
4. the decision status is then changed to ACCEPTED with the approval recorded.

Until then, no assignment draw, potential-outcome generation, calibration, replay or workflow dispatch may occur under DEC-C10-112.
