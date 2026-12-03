# DEC-C10-110 — Preparation for a final optimized Direct-ZT calibration decision

**Decision ID:** DEC-C10-110  
**Date:** 2026-12-03  
**Canonical branch:** `main`  
**Status:** DRAFT — NOT ACCEPTED / NOT AUTHORIZED  
**Authority:** Preparatory governance record only. No scientific execution authorization is granted by this document.

## 1. Purpose

Prepare a replacement governance decision after the single attempt authorized by DEC-C10-109 was consumed by cancelled run `47093236464`.

The purpose is to assess whether the optimized Direct-ZT implementation is ready for one final, clean, bounded calibration of the frozen 7,400-record design, followed by its exact clean-source replay. This is not a new experiment or a change to the scientific design.

This draft does not authorize dispatch, assignment draws, potential-outcome generation, calibration, replay, continuation, or retry. A separate explicit user approval and a completed accepted decision are required before any such operation.

## 2. Current execution history and evidence

1. Run `47043347038` did not complete its primary calibration. Its partial records (reported as 6,405) are immutable historical audit material and must not be imported, resumed, counted, rebound, or reused.
2. Run `47093236464` was cancelled. Its partial records are also immutable historical audit material and must not be imported, resumed, counted, rebound, or reused.
3. DEC-C10-109's single replacement attempt is consumed. Its authorization cannot be interpreted as permitting another run.
4. The optimization candidate is documented in `03_EXPERIMENTS/C10-S/diagnostics/C10S_DIRECT_ZT_SHARED_PREPARATION_AND_SCALE_OPTIMIZATION_001.md`.
5. Candidate implementation commit: `974df950d3fc79d90457e7ea28547f3d29bdfd68`.
6. Latest research-branch head, including the optimization note: `219f88ee31d4f1aab77c23b88eb8c40f11ef0f50`.
7. Read-only validation run `47112221553` passed the nine pre-dispatch gates and optimized-source equivalence / execution-contract tests. Primary calibration and replay were skipped.
8. Read-only documentation-push validation run `47112569962` also completed successfully. Its head was `219f88ee31d4f1aab77c23b88eb8c40f11ef0f50`; its artifact was ID `15722112400`, SHA-256 `0cde812fa536c2429ad5d35c7bc090ad8cc865061d7c3bdefdd3858b40a39de6`. The workflow stopped after read-only preflight and tests; assignment generation, primary calibration, and replay were skipped.

## 3. Optimized implementation under consideration

The candidate includes the following technical changes, without changing the estimand, DGP, scenario definitions, assignment mechanism, seed derivation, outcome rules, estimator, or scientific interpretation:

- Reuse invariant potential-chain preparation across scenarios within each population size.
- Reuse trajectory potentials only when invariant-plan identity, canonical trajectory configuration, and trajectory seed commitment match.
- Validate and index the roster once, then use guarded fast paths in inner loops.
- Replace repeated linear q_X lookups with a prebuilt history-reference index.
- Group unit contributions by interference cluster in one pass for V_CONT attribution.
- Cache invariant parameterization digests and statistical preflight by exact identity.
- Emit phase-level progress events and elapsed-time checkpoints.

The equivalence suite supports output and contract equivalence between cached and uncached paths. It does **not** establish measured wall-clock performance at population size 11,808. The first shared-layer construction at 11,808 still runs once, and scenario-dependent downstream stages still require runtime evidence.

## 4. Frozen calibration scope proposed for consideration

Subject to a future accepted authorization:

- Exactly 7,400 new assignment-replicate records: 74 frozen configurations × 100 replicates.
- Frozen population sizes: 16, 64, 256, 744, and 11,808.
- One primary calibration followed by its exact clean-source replay.
- Scope remains `CALIBRATION_ONLY / NON_CONFIRMATORY`.
- No benchmark-only run, pilot batch, migration, or historical-record import.
- No changes to the frozen estimand, DGP envelope, assignment mechanism, measurement contract, estimator, seed design, or interpretation firewall.
- No confirmatory execution, material-system work, claim promotion, or scientific status change.

## 5. Candidate identity and unresolved pins

The following identities are known and are evidence for preparation only:

| Item | Current identity |
|---|---|
| Optimization implementation commit | `974df950d3fc79d90457e7ea28547f3d29bdfd68` |
| Research branch head | `219f88ee31d4f1aab77c23b88eb8c40f11ef0f50` |
| Calibration workflow path | `.github/workflows/c10-s-direct-zt-calibration.yml` |
| Workflow blob SHA at the research branch head | `c28fdbd07c8c45fce3385ff0f49c3a827996bf7a` |
| Latest read-only validation run | `47112569962` |
| Latest read-only artifact ID | `15722112400` |
| Latest read-only artifact SHA-256 | `0cde812fa536c2429ad5d35c7bc090ad8cc865061d7c3bdefdd3858b40a39de6` |

The exact clean plan digest has **not yet been extracted and verified** from the latest preflight artifact. It must not be guessed or copied from an earlier candidate. The workflow currently retains DEC-C10-108 in its dispatch description and job name; those labels must be reconciled to this decision before final acceptance if this draft proceeds.

Before any decision can be accepted, the exact final candidate must be frozen and the following must be pinned from a fresh read-only preflight against that exact candidate:

1. research branch head commit and complete source closure;
2. workflow file blob SHA-256 and Git blob identity;
3. frozen plan SHA-256;
4. read-only preflight run ID and artifact ID / SHA-256;
5. 7,400 unique assignment identities and 7,400 unique seed commitments;
6. zero imported historical records;
7. all nine amended DEC-C10-106 §6 gates PASS;
8. no assignment draws or potential outcomes generated during preflight;
9. equivalence and execution-contract test suite PASS.

A preflight PASS is technical readiness evidence only; it is not execution authorization.

## 6. Resource and observability conditions proposed

The workflow currently specifies one serial job, a 360-minute job timeout, a cumulative primary-plus-replay budget of 360 minutes, a 7 GB process memory ceiling, and durable per-replicate checkpoints.

These limits must be re-evaluated against the optimized candidate before final acceptance. In particular, the decision must state unambiguously whether the 360-minute cumulative cap is retained or replaced by a justified alternative. No cap may be silently removed or exceeded by workflow behavior.

The final workflow must preserve phase-level progress events for shared preparation, trajectory generation, deployment, EventHistory, V_CONT truth, and attribution. Logs and checkpoints must make it possible to distinguish a slow first shared preparation at N=11,808 from scenario-specific downstream bottlenecks.

No runtime guarantee is claimed from the existing equivalence tests. If the proposed resource envelope cannot be justified from available evidence, the decision must remain DRAFT / NOT AUTHORIZED until the workflow and resource contract are reconciled.

## 7. Mandatory authorization and stop conditions

Any future accepted decision must explicitly authorize exactly one clean primary calibration and its exact clean-source replay, and must require:

- dispatch only on `research/c10-s-accessibility-value-prototype`, never `main`;
- exact candidate commit, workflow identity, and plan digest pinning;
- explicit `confirm_calibration=true`;
- all nine pre-dispatch gates PASS against the exact candidate before any assignment draw;
- 7,400 fresh records and no historical import;
- one serial job and the accepted resource envelope;
- durable per-replicate checkpoints and preserved preflight, primary, replay, and cumulative-budget artifacts;
- exact replay equality checks;
- calibration-only, non-confirmatory interpretation.

Any incomplete, interrupted, or over-budget run must be recorded as PARTIAL / INDETERMINATE. It must not be resumed, continued, or retried under the authorization. No automatic or implied subsequent authorization follows.

## 8. Required next governance action

This draft must be reconciled with the canonical decision history and the current bootstrap routing. Once the final workflow, plan, exact preflight pins, and resource envelope are verified, a revised decision may be presented for explicit user approval.

Until then, the operative state is:

`PREPARATION_ONLY / NO_DISPATCH_AUTHORIZATION / NO_ASSIGNMENT_GENERATION / NO_OUTCOME_GENERATION`.

