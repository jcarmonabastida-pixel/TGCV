# DEC-C10-111 — Final optimized Direct-ZT calibration authorization

**Decision ID:** DEC-C10-111  
**Date:** 2026-12-03  
**Canonical branch:** `main`  
**Status:** ACCEPTED — EXPLICIT USER APPROVAL RECORDED  
**Authority:** Accepted one-time authorization, limited strictly to the scope, candidate identity, controls and stop conditions below.

**Approval record:** On 2026-12-03, the user explicitly approved DEC-C10-111 in response to the request for approval of exactly one clean 7,400-record primary calibration and its exact clean-source replay under the pins and limits in this decision. Approval does not waive any gate or stop condition.

## 1. Purpose and relationship to prior decisions

This decision authorizes one final clean execution of the frozen C10-S Direct-Z_T calibration, using the optimized implementation and exact candidate identity recorded below.

The previous single replacement authorization under DEC-C10-109 was consumed by cancelled run `47093236464`. That run's partial records are immutable historical audit material and cannot be imported, resumed, counted, rebound or reused. The earlier partial records from run `47043347038` (reported as 6,405) and the nine records governed by DEC-C10-108 are likewise excluded.

DEC-C10-110 records the preparation, exact pins, read-only preflight and technical validation supporting this authorization. This decision does not reinterpret or revive DEC-C10-109.

## 2. Exact authorized scope

This decision authorizes exactly:

- One clean primary calibration of 7,400 new assignment-replicate records: 74 frozen configurations × 100 replicates.
- Frozen population sizes: 16, 64, 256, 744 and 11,808.
- One exact clean-source replay of those same 7,400 records, with the required byte-for-byte output comparisons.
- Output scope: `CALIBRATION_ONLY / NON_CONFIRMATORY`.

The scientific design remains unchanged: estimand, DGP envelope, scenario definitions, assignment mechanism, measurement contract, seed design, estimator, operating criteria and interpretation firewall remain those already frozen under the applicable C10-S decisions.

No benchmark-only execution, pilot, migration, historical-record import, alternative batch, partial continuation or resume is included.

## 3. Exact candidate and pre-dispatch evidence

The authorized execution is pinned to:

| Item | Exact identity |
|---|---|
| Repository | `jcarmonabastida-pixel/TGCV` |
| Execution branch | `research/c10-s-accessibility-value-prototype` |
| Candidate commit | `aaa0de4ad4c5bdad009ae92d3b718e142414a376` |
| Optimization implementation commit | `974df950d3fc79d90457e7ea28547f3d29bdfd68` |
| Workflow | `.github/workflows/c10-s-direct-zt-calibration.yml` |
| Workflow Git blob SHA | `099093f572ae45e0ffb6954e8b6d5b1bb8a1aef6` |
| Workflow content SHA-256 | `2752097c9ad93dff8007ccde5a712b4960b735ea26ab85dcdcd1b1226078a475` |
| Frozen plan SHA-256 | `bf3da6b1b528adfc2d1ee0dd4ad7700347726c5f1a3e7af3dcbff650faad88fd` |
| Complete source closure SHA-256 | `cad370c29467f642beac26a65bf8f3ef1613aac0f000de78ad18821fab648a50` |
| Read-only preflight run | `47115138167` |
| Preflight artifact ID | `15726925181` |
| Artifact ZIP SHA-256 | `1d94284b45af1d136dffeaba401f638feb5812cc8ad9e63a21163343a64fb36e` |
| Contained audit SHA-256 | `db7a1b06da1222bcd87c36352e52d00bfa1c1659534e3e60b6b090b47f7d8968` |

The exact-candidate read-only validation run `47115138167` completed successfully. Its preflight disposition and dispatch eligibility were PASS. All nine amended DEC-C10-106 §6 gates were PASS. The optimized-source equivalence and execution-contract test suite was PASS. The workflow stopped after read-only validation; primary calibration and replay were skipped.

The audit enumerated exactly 7,400 unique assignment identities and 7,400 unique assignment-seed commitments. Historical records imported: zero. Benchmark/pilot records generated: zero. Assignment draws generated: false. Potential outcomes generated: false. Confirmatory execution authorized: false.

These checks establish technical readiness and identity integrity only. They do not establish measured runtime at population size 11,808 or guarantee completion within the resource envelope.

## 4. Resource envelope and execution controls

The single workflow run must enforce:

- One serial GitHub Actions job on the research branch; never `main`.
- Maximum workflow/job wall time: 360 minutes.
- Maximum cumulative primary-plus-replay runtime: 360 minutes, recorded in the shared integrity-bound budget ledger.
- Maximum process address-space: 7 GiB.
- Durable atomic checkpoints every five replicates.
- Phase-level progress events for shared preparation, trajectory generation, deployment, EventHistory, V_CONT truth and attribution.
- Exact source commit and plan digest supplied as workflow inputs, with `confirm_calibration=true`.
- Identical primary and replay source closures, with exact comparisons of replicate CSV, scenario JSON and manifest outputs.
- Preservation of preflight, primary, replay and cumulative-budget artifacts.

No benchmark prerequisite is imposed. The optimization and equivalence evidence are the technical basis for attempting the frozen run, not a claim that the 11,808-unit scenario has already demonstrated acceptable runtime.

The 360-minute cumulative cap is not to be silently extended, removed or bypassed. If primary plus replay cannot complete within that cap, or if the memory ceiling is exceeded, the result is PARTIAL / INDETERMINATE.

## 5. Finality and stop conditions

This is one final attempt only:

1. All nine pre-dispatch gates must be re-run and PASS against the exact dispatched candidate before any assignment draw. The recorded preflight is supporting evidence; the dispatch-time exact-identity audit remains mandatory.
2. The workflow must reject any source commit, workflow identity or plan digest mismatch.
3. No partial output from any earlier run may be imported or reused.
4. Any interruption, failed gate, identity mismatch, incomplete primary, incomplete replay, output mismatch, cumulative-budget breach or memory breach stops the attempt.
5. An incomplete result is PARTIAL / INDETERMINATE. It must not be resumed, continued, retried or replaced under this decision.
6. No further calibration authorization is implied. Any future attempt would require a new independent governance decision and explicit user approval.

## 6. Scientific interpretation firewall

Even if the primary and replay both complete and agree:

- The result remains synthetic calibration evidence only.
- It does not constitute confirmatory execution.
- It does not authorize material-system work.
- It does not promote C10 `ΔT_acc → ΔV/Value` from OPEN.
- It does not alter C09 or any other scientific status.
- It does not support a general causal, predictive, universal or value claim without a separate governed scientific review.

## 7. Operative status

`ACCEPTED / ONE_FINAL_CALIBRATION_AND_EXACT_REPLAY_AUTHORIZED / CALIBRATION_ONLY / NON_CONFIRMATORY`.

This decision authorizes the operation described above. It does not itself constitute a workflow dispatch or evidence that execution has started.
