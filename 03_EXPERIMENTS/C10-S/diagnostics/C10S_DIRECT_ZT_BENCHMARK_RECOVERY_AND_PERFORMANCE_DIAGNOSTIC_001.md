# C10-S Direct-Z_T benchmark recovery and performance diagnostic 001

**Status:** PARTIAL EXECUTION RECOVERED / PERFORMANCE BOTTLENECK IDENTIFIED / OPTIMIZATION COMMITTED / VERIFICATION PENDING  
**Date:** 2026-12-02  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Interrupted run:** [46934444309](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/46934444309)  
**Interrupted-run source commit:** `1f3bed8fdd38134d3c1b4f9aa45c288f8ac54e7c`  
**Optimization commit:** `a472944a3092db5e7374ebd809112f335f1cab64`

## 1. Execution disposition

GitHub Actions confirms run 46934444309 is `completed / cancelled`. It was dispatched on the research branch with `execution_stage=benchmark`.

The following stages completed:
- exact-branch/commit/authorization guard;
- pinned runtime and hash-locked dependency setup;
- read-only DEC-C10-106 pre-dispatch audit;
- primary and clean-replay source-closure materialization and equality check;
- native compilation and four-module contract test suite;
- benchmark/checkpoint artifact preservation.

The read-only preflight artifact records `disposition=PASS`, `assignment_draws_generated=false`, `potential_outcomes_generated=false`, and `confirmatory_execution_authorized=false`. Its own elapsed time was 109.18 seconds.

The benchmark step was cancelled. The retained job record shows:
- post-benchmark PASS gate: skipped;
- primary calibration: skipped;
- exact clean-source replay: skipped.

No full calibration or replay was executed. No calibration PASS or valid total-runtime projection was produced.

## 2. Recovered partial pilot records

The checkpoint artifact contains **nine** one-replicate rows across the five authorized population sizes. Each checkpoint has `completed=false`, because its configuration requires 100 assignment replicates.

| Population | Scenario | Recovered identity |
|---:|---|---|
| 16 | CENTRAL-REFERENCE | `CAL-000016-DIRECT-ZT-CENTRAL-REFERENCE-00000` |
| 16 | BOUNDARY-ADVERSE-CONTROLLER | `CAL-000016-DIRECT-ZT-BOUNDARY-ADVERSE-CONTROLLER-00000` |
| 64 | CENTRAL-REFERENCE | `CAL-000064-DIRECT-ZT-CENTRAL-REFERENCE-00000` |
| 64 | BOUNDARY-ADVERSE-CONTROLLER | `CAL-000064-DIRECT-ZT-BOUNDARY-ADVERSE-CONTROLLER-00000` |
| 256 | CENTRAL-REFERENCE | `CAL-000256-DIRECT-ZT-CENTRAL-REFERENCE-00000` |
| 256 | BOUNDARY-ADVERSE-CONTROLLER | `CAL-000256-DIRECT-ZT-BOUNDARY-ADVERSE-CONTROLLER-00000` |
| 744 | CENTRAL-REFERENCE | `CAL-000744-DIRECT-ZT-CENTRAL-REFERENCE-00000` |
| 744 | BOUNDARY-ADVERSE-CONTROLLER | `CAL-000744-DIRECT-ZT-BOUNDARY-ADVERSE-CONTROLLER-00000` |
| 11,808 | CENTRAL-REFERENCE | `CAL-011808-DIRECT-ZT-CENTRAL-REFERENCE-00000` |

The tenth pilot scenario, `N=11,808 / DIRECT-ZT-BOUNDARY-ADVERSE-CONTROLLER`, started but produced no durable assignment row before cancellation.

These nine identities map to predeclared configurations in the 74-configuration DEC-C10-106 profile and are therefore candidates to be counted within, not added to, the authorized 7,400-record total, consistent with DEC-C10-107 §4. They are partial pilot records, not completed configurations or scientific evidence. If counted, 7,391 authorized identities remain; the runner's expected 7,390 remaining after ten pilots is not applicable because only nine records were durably generated.

Artifact identities:
- preflight/payload artifact ID `15641441736`, SHA-256 `79a6e001b80facd1afe8199e6d944baed2fde6f3635a64bf76d2541ceca66f52`;
- checkpoint/budget artifact ID `15640794048`, SHA-256 `26d406ec3253816ddcb5fc3c87cd64e55a0f2329a70b52ebd968323fc90f4e69`.

The checkpoints bind plan SHA-256 `6abbe996220e364e2ffe44a2ed8aba8bf0b0d90c648f64b7014cadaafc204`, audit SHA-256 `2e949e4789c5c80a03a88eadd030e6469ab841981ea6ecb681139a7d58a887f0`, source-closure SHA-256 `59d9c5747e4e7bf82813106f1b0c26bd09878f540c9c34e632cd4eb08b2d8d27`, and the calibration root-seed commitment recorded in the checkpoints. All nine checkpoints have the same plan/audit/source-closure identity.

## 3. Measured runtime bottleneck

The runner logs expose the time spent constructing the potential chain before the pilot assignment/observation:

| Population | Scenario | `potential_chain_ready` elapsed |
|---:|---|---:|
| 16 | Central and adverse | approximately 0.11 s each |
| 64 | Central and adverse | approximately 0.35 s each |
| 256 | Central and adverse | approximately 2.03–2.07 s each |
| 744 | Central and adverse | approximately 12.09–12.20 s each |
| 11,808 | Central | **2,487.807 s (41.46 min)** |

The second 11,808-unit scenario began at 18:39:47 UTC and was cancelled at 18:58:26 UTC before a `potential_chain_ready` event or a checkpoint row. The total workflow duration was about 73.7 minutes. The budget ledger's 3,043.13 seconds is a partial cumulative execution ledger, not a valid projected total runtime.

The 11,808-unit central chain's 41.46-minute construction time is the dominant measured bottleneck. Assignment/observation timings for the large-population second scenario are unavailable. The benchmark report was not created, so no extrapolated total runtime or PASS can be claimed.

## 4. Code-level cause

In `c10s_direct_zt_isolation_evidence.py`, `derive_dgp_interference_partition()` first derives connected components, but then, for every component, scans all resource memberships and all allocation edges again to assemble the component manifest. With thousands of components this creates repeated work proportional to approximately `O(C × (R + E))`, where `C` is the component count, `R` the resource count and `E` the allocation-edge count.

The optimized implementation at commit `a472944a3092db5e7374ebd809112f335f1cab64`:
- builds a unit-to-component map once;
- indexes resource memberships by component in one pass;
- indexes allocation edges by component in one pass;
- constructs each component manifest from its indexed members.

The output ordering, component membership, resource membership, interference-resource membership and canonical cluster digest are intended to remain unchanged. A reference full-scan equivalence test was added, including a shared immutable resource that belongs to multiple distinct components.

This is an implementation-level optimization only. It does not change the DGP, interference semantics, randomization, q_X, estimand, measurement, scenarios, replicate count, seed derivation or replay contract.

**Verification status:** the new equivalence test and integrated suite have not yet been observed passing against the optimization commit. No performance gain is claimed until tests and a valid measurement establish it.

## 5. Additional reuse opportunity

The benchmark pilot's central-reference and adverse-controller scenarios differ in the controller-error probability while sharing the same pre-intervention population and much of the upstream structural chain. The current runner invokes `run_direct_zt_potential_chain()` separately for each scenario, rebuilding source materialization, roster, accessibility, structural potentials, Reach and trajectories.

A second optimization may separate invariant pre-deployment work from scenario-dependent deployment, EventHistory, V_CONT truth and attribution. It must preserve scenario-specific identities, random streams, manifests and hashes. This is not included in commit `a472944`; it requires a separate refactor and equivalence tests.

## 6. Governance and execution boundary

DEC-C10-106 authorizes one bounded batch only, subject to all §6 pre-dispatch conditions. DEC-C10-107 §4 requires any pilot assignment records to be mapped to the frozen plan and counted within 7,400, not added on top. The interrupted run has nine such records, no benchmark PASS, and no primary/replay completion.

The optimization commit changes the source closure. The nine checkpoints bind the prior source closure and therefore must not be resumed under the new commit as though they belonged to its exact source identity. The current workflow also expects ten pilot records and a retained benchmark PASS before the complete stage. Those conditions are not met.

Accordingly:
- no new calibration dispatch is authorized by this diagnostic;
- no assignment or outcome record may be repeated or silently discarded;
- the nine recovered identities must remain preserved and separately classified;
- a governance reconciliation is required before deciding whether/how the same bounded batch can be completed using the remaining authorized identities and the revised source;
- any revised execution must retain the 7,400-record ceiling and all DEC-C10-106/107 conditions;
- theta_A and Direct-Z_T identities, seeds, runners and artifacts remain separate;
- C10 scientific status remains unchanged and `ΔT_acc → ΔV/Value` remains OPEN.

## 7. Next technical gates

1. Run the new partition equivalence test and the integrated C10-S suite on the exact optimization commit.
2. Confirm identical partition outputs and canonical digests against the former full-scan reference across normal, shared immutable, shared rival, unknown-resource and fail-closed fixtures.
3. Add a deterministic non-assignment performance fixture or profiling instrumentation; do not generate additional assignment/outcome records for profiling.
4. Only then assess the second invariant-chain reuse refactor.
5. Prepare, but do not dispatch, a governance-compliant continuation proposal reconciling the nine existing identities, the remaining 7,391 identities, exact source closure, and the one-batch rule.
