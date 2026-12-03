# DEC-C10-112 — Reduced-population Direct-ZT calibration authorization

**Decision ID:** DEC-C10-112  
**Date:** 2026-12-03  
**Canonical branch:** `main`  
**Status:** EXECUTED — PASS — AUTHORIZATION CONSUMED (see §10)  
**Authority:** The user explicitly approved the reduced scientific design and subsequently re-approved the amended exact executable candidate pin on 2026-12-03. The current ACCEPTED status applies to candidate `f4628e2542cfdfbe6be6396cf74a6e35f7cd2e2d` and the hashes recorded in §9.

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

## 5. Technical implementation and validation completed

The reduced design has been implemented and technically validated on the research branch. A dispatch-guard quoting defect was corrected so Bash compares literal backtick-delimited pins without command substitution. The preflight workflow-identity gate was updated to require this safe escaped form. The corrected exact candidate then passed the read-only workflow and all contract tests:

1. The frozen reduced plan contains exactly 64 configurations and 6,400 assignment identities, with 100 randomized assignment replicates per configuration and population sizes (16, 64, 256, 744).
2. The read-only preflight, identity inventory, seed commitments, plan digest, tests and workflow assertions are aligned to 6,400/64.
3. The output contract reports evaluator-only synthetic truth, mean HT estimate, bias, mean absolute error, RMSE, point-estimate sign recovery and measurement abstention. Hoeffding radius and interval coverage/zero-exclusion remain descriptive diagnostics only; no interval-power acceptance criterion or outcome-selected threshold is introduced.
4. The active workflow contains no benchmark, historical migration, resume or pilot stage. It is restricted to the research branch and enforces the 360-minute ceiling, 7 GiB process limit, five-replicate checkpoints, and exact primary/replay source identity.
5. The workflow checks the current `main` version of DEC-C10-112 before any explicitly confirmed dispatch. It requires the decision status to be `ACCEPTED` and verifies that the accepted decision pins both the exact dispatched candidate commit and expected plan SHA-256. The read-only preflight independently verifies that this authorization guard is present.
6. The exact-candidate read-only preflight and all relevant equivalence, contract, end-to-end, functional-history, measurement, estimator and checkpoint tests passed. No assignments, potential outcomes, calibration or replay were generated.
7. Exact candidate, workflow, plan, source-closure and preflight artifact identities are recorded in §9.

The corrected candidate commit is `f4628e2542cfdfbe6be6396cf74a6e35f7cd2e2d`. Because the approved decision previously pinned `b4cae0f87a7752e8bf49c627f6e402ebdac78c7f`, this changed executable identity requires explicit re-approval before dispatch.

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

The final research-branch candidate is pinned as follows:

- Candidate commit: `f4628e2542cfdfbe6be6396cf74a6e35f7cd2e2d`
- Workflow: `.github/workflows/c10-s-direct-zt-calibration.yml`
- Workflow Git blob SHA: `a5337f6f7d9416c33d2ced2b4a07294d7156d2fd`
- Workflow content SHA-256: `7b0208c224c18fde2418f117c1b4821ffb0fd1f7528c10a079135d65f768be8f`
- Frozen plan SHA-256: `c96d75bc18905c20b963f1ada85cb420792c015cb0462dd5b36a552cb0d586f8`
- Complete source-closure SHA-256: `c27f3a838116b71084e97acc2e866ee831eaaab7ef2f951c135f11db03dd9fd3`

The corrected exact-candidate read-only GitHub Actions validation run `47156452891` completed successfully on candidate `f4628e2542cfdfbe6be6396cf74a6e35f7cd2e2d`. Its preflight reported `disposition=PASS`, `dispatch_eligibility=PASS`, and all nine dispatch gates PASS, including the corrected workflow-identity gate. It enumerated exactly 64 configurations and 6,400 unique assignment identities and seed commitments; verified N=744 as 186 four-unit interference clusters with balanced factorial q_X mass 0.25 per cell and Hoeffding radius 0.3983233384; imported zero historical records; and generated neither assignments nor potential outcomes.

The exact-candidate equivalence and execution-contract suite passed: 103 tests in 3.013 seconds. The workflow stopped at its read-only guard as intended. Primary calibration, replay, assignment draws and potential-outcome generation were all skipped. The preflight artifact is GitHub Actions artifact `15751337908`, ZIP SHA-256 `e00c4287e827ff7d2ae9d49bcc676b1b95f8dc4fd8f218c42c0a575217a310ba`.

Earlier read-only attempts `47150060934`, `47150366812`, `47150621436`, `47152216160` and `47156203404` are retained as audit history. They generated no assignments or potential outcomes. Run `47156203404` exposed that the preflight identity assertion had not yet been updated to recognize the safely escaped Bash pin syntax; the preflight assertion was corrected, and run `47156452891` then passed.

This validation is technical/read-only evidence only. It does not authorize calibration, replay or any scientific execution.

## 8. Approval and operative status

The user explicitly approved the revised DEC-C10-112 on 2026-12-03, including the amended exact candidate pin and hashes:

> “sí”.

This approval was given in direct response to the explicit request to approve candidate `f4628e2542cfdfbe6be6396cf74a6e35f7cd2e2d` and its recorded hashes. It therefore applies to the amended candidate, not merely to the earlier design-only approval.

That approval accepted the reduced scientific design, population, estimand, scenario profile, replication count, resource limits, replay requirement, interpretation firewall and stop conditions. It also pinned the then-current candidate commit `b4cae0f87a7752e8bf49c627f6e402ebdac78c7f`.

A subsequent implementation review identified a shell-quoting defect in the exact-pin guard. The correction was made on the research branch, and the preflight's workflow-identity assertion was aligned with the safe literal comparison. The corrected candidate `f4628e2542cfdfbe6be6396cf74a6e35f7cd2e2d` passed the read-only preflight and 103 contract/equivalence tests in run `47156452891`.

Because the decision requires exact candidate pinning, the previous approval does not silently transfer to this changed executable commit. The scientific design is unchanged, but this amended candidate identity must receive explicit user re-approval before the decision returns to ACCEPTED.

**Current execution state:** ACCEPTED / NOT DISPATCHED. The user explicitly re-approved this exact amended candidate on 2026-12-03. The branch head, workflow blob and read-only preflight identities were rechecked immediately before recording approval. No assignment draws, potential outcomes, calibration or replay have been generated under this candidate. Execution still requires a separate explicit dispatch of the existing workflow with `confirm_calibration=true`, `expected_source_commit=f4628e2542cfdfbe6be6396cf74a6e35f7cd2e2d`, and `expected_plan_sha256=c96d75bc18905c20b963f1ada85cb420792c015cb0462dd5b36a552cb0d586f8`. This approval authorizes only the single primary calibration and exact clean-source replay under the controls in §6; it does not authorize retries, resumes, replacements or continuations after any stop condition.


## 10. Execution audit and descriptive calibration results — 2026-12-03

Execution PASS; authorization consumed, no further dispatch. Run [47157538554](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/47157538554), attempt 1, exact authorized research candidate, completed success including primary, replay and artifact preservation. Artifact [15756979198](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/47157538554/artifacts/15756979198), ZIP SHA-256 765ef3bad294190136ddbcbb9248501f0e265469eb33bd93f25c27cabd85ec5e, expires 2027-03-03. Independent read-only inspection of downloaded ZIP in isolated analysis environment verified ZIP digest, byte-identical primary/replay manifest, CSV and scenario JSON, and both result-file hashes against manifest. Primary: 6400 unique assignment IDs and seed commitments; replay identical. Budget ledger: 4412.375 of 21600 seconds. Independent recalculation from primary CSV of mean estimate, bias, MAE, RMSE, sign recovery and wrong-direction rate agrees with all 64 scenario summaries (maximum numerical difference 1.67e-16). No new experiment executed.

Mean metrics across ten common scenarios (sign metrics restricted to nonzero truth):

| N | Bias | MAE | RMSE | Sign recovery | Wrong direction |
|---:|---:|---:|---:|---:|---:|
|16|-0.008708|0.391792|0.512669|0.66000|0.30000|
|64|0.002146|0.199958|0.249805|0.65500|0.34375|
|256|0.004917|0.101245|0.127348|0.77125|0.22875|
|744|0.000907|0.055435|0.069033|0.86625|0.13375|

N=744 effect curve and controls, 100 assignments each:

| Scenario | Truth | Mean estimate | Sign recovery |
|---|---:|---:|---:|
| Effect -0.167 | -0.166667 | -0.163799 | 1.00 |
| Effect -0.111 | -0.113351 | -0.116102 | 0.97 |
| Effect -0.056 | -0.052419 | -0.054453 | 0.81 |
| Effect +0.000 | -0.002240 | 0.000439 | 0.50 |
| Effect +0.056 | 0.051075 | 0.047984 | 0.79 |
| Effect +0.111 | 0.113799 | 0.114767 | 0.88 |
| Effect +0.167 | 0.166667 | 0.166039 | 0.98 |
| Central reference | 0 | 0.006559 | N/A |
| No attempt | 0 | -0.000968 | N/A |
| Adverse controller | -0.166667 | -0.161201 | 1.00 |

All 6400 records have ideal complete S3 point identification, zero abstentions, coverage true and intervals including zero. Nominal zero effect setting is not exact zero truth. Matched-scenario RMSE decreases 86.5%. Small mean bias does not establish unbiasedness across worlds. Assignment replicates are conditional on fixed synthetic worlds; replay adds no independent evidence. Hoeffding diagnostics are not acceptance gates. No post-outcome threshold adopted.

Scientific consequence: favorable descriptive recovery of known synthetic direct-Z_T effects on V_CONT, including negative and null controls; weaker directional recovery near zero. Calibration only, non-confirmatory. C10 OPEN; C09 unchanged. Durable raw archive preservation beyond Actions retention and full independent checkpoint/seed-derivation provenance audit remain outstanding. Review confirmatory design/readiness separately before authorization. No new execution authorized.


## 11. Final preservation and inventory reconciliation — 2026-12-03

**Disposition: PASS — calibration execution and evidence closure complete.** Preservation run [47178763185](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/47178763185), research commit 0407bd62c91b4589bcde005dd0128188beb600cd, completed success: archive digest, per-record seed derivation, 128 checkpoint hashes and identity bindings, budget ledger. Original archive and audit report preserved and downloaded back byte-identically in [dedicated release](https://github.com/jcarmonabastida-pixel/TGCV/releases/tag/c10s-direct-zt-dec112-evidence). Archive SHA-256 765ef3bad294190136ddbcbb9248501f0e265469eb33bd93f25c27cabd85ec5e; audit JSON SHA-256 4dd05a61161e3d7e4bccc4761e6b82d3cdeda271c0c015af1a2383449e9919f6.

Supplementary independent read-only analysis of original archive used frozen digest serialization (JSON sorted keys, compact separators, UTF-8, no NaN) on ordered primary CSV identity and seed-commitment lists. Both global digests and all eight population-specific digests match original pre-dispatch inventory exactly. Counts: N16 3400, N64 1000, N256 1000, N744 1000. Global identity digest 2fe31b42d0bd7662f3a2ce812d58fd4c858acaa34ecc043857f74710c8ad802b; global seed inventory digest 70c323361bd4584737787da027f78bc9947217868815b9031a18e748a8593363. This reconciles observed records against frozen inventory; it is not an independent reconstruction of synthetic worlds or potential outcomes. No new assignments or replay. Analysis used an isolated environment, not user's local machine.

Scientific interpretation remains §10: descriptive synthetic calibration only; no accepted minimum relevant effect or confirmatory threshold, no general causal claim promotion. C10 OPEN, C09 unchanged. Next: review confirmatory design and identification/readiness requirements; no confirmatory execution authorized.
