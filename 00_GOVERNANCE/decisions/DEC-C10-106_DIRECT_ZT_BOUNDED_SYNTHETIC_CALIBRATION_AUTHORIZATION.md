# DEC-C10-106 — Bounded authorization for direct-Z_T synthetic calibration

**Decision ID:** DEC-C10-106  
**Date:** 2026-12-02  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Status:** ACCEPTED — BOUNDED CALIBRATION AUTHORIZATION; DISPATCH CONDITIONAL ON READ-ONLY PREFLIGHT  
**Related design:** DEC-C10-105 — Direct Z_T statistical, measurement and Value-relevance protocol  
**Authority:** Explicit user approval in the TGCV coordination session on 2026-12-02: authorization to generate synthetic calibration data and perform the executions necessary to calibrate the direct-Z_T DGP, while keeping confirmatory execution blocked.

## 1. Decision

Authorize a bounded, non-confirmatory synthetic calibration workstream for the direct-Z_T C10-S design frozen by DEC-C10-105.

This is a new authorization for calibration only. It does not reinterpret the protocol acceptance in DEC-C10-105 as having authorized calibration retroactively.

The authorization covers preparation and, after the mandatory pre-dispatch gate in §6, execution of calibration-only synthetic populations, source-derived cluster rosters, assignment realizations, potential outcomes, observed-arm data and calibration analyses needed to assess and calibrate the DGP and its statistical operating characteristics.

## 2. Bound scope

The calibration must remain within the direct-Z_T design and accepted definitions in DEC-C10-105:

- Direct structural intervention (Z_T), not D2-Z, g_A or the legacy theta_A design.
- Target estimand `theta_T(q_X)`; Layer B `theta_T(q_X+)` remains secondary and evaluator-only.
- Deployment-opportunity interference clusters; independent, unstratified Bernoulli(0.5) assignment.
- The accepted balanced ENABLED × initial-admission synthetic support design.
- The accepted 27-profile DGP design envelope: central reference, one-factor sensitivity, joint boundaries and interaction/identification challenges.
- The accepted t0=0, T*=3, K=3 ideal-complete S3 primary measurement regime, with fail-closed abstention for unresolved measurement.
- The finite-sample 95% Hoeffding procedure; no unvalidated normal approximation or result-dependent estimator changes.

Calibration may evaluate a range of cluster counts, q_X mass concentrations, replicate counts and effect magnitudes to produce operating-characteristic curves. It must not choose a favourable parameter point merely because it yields a positive estimate.

## 3. Permitted calibration outputs

After §6 passes, the calibration may generate and retain, under new calibration-only identities:

1. Synthetic baseline populations and q_X support.
2. DGP-derived U_G/resource/opportunity graphs and cluster partitions.
3. Calibration-only cluster rosters and Bernoulli assignment realizations.
4. Paired potential outcomes and assigned-arm observations under the frozen measurement contract.
5. Calibration summaries for estimator bias, interval coverage, type-I error, sign recovery, power/operating characteristics, abstention and sensitivity to DGP parameters.
6. Runtime/resource measurements and replayable manifests.

All outputs must be marked `CALIBRATION_ONLY / NON_CONFIRMATORY`, carry new domain-separated seed commitments and be distinguishable from any confirmatory bank or result package.

## 4. Explicit exclusions

This decision does not authorize:

- Any confirmatory execution, confirmatory roster or confirmatory assignment bank.
- Any execution of the legacy theta_A 10,000-assignment bank or its 6,650 pending identities; that is governed solely by DEC-C10-S-THETAA-EXEC-001 and its own preconditions.
- Reuse of the legacy theta_A seed bank, assignments, outcomes or calibration DGP as if they were direct-Z_T calibration identities.
- Material-system or real-world data collection, migration cases, transportability claims, or industrial execution.
- Changes to DEC-C10-105 scientific definitions, q_X estimand, assignment probability, interval, temporal grid, Gate-154 V_CONT scope, Need_preZ firewall or accepted scenario envelope.
- Changes to main, RMA, Evidence→Claim Matrix, RMA traceability, STATUS, TGCV Core, C09 status or claim-level status.
- Promotion of calibration results to empirical evidence or a claim that `ΔT_acc → ΔV/Value` has been established.

## 5. Scientific interpretation firewall

Calibration is used to assess whether the specified DGP and estimator behave as intended under known synthetic truth. It is not evidence that the effect exists in a material system.

Layer A remains the all-unit primary estimand and is never filtered or adjusted by Need_preZ. Layer B may be assessed only as a separate evaluator-side algorithm over explicitly stipulated Need_preZ=1 units; synthetic stipulations do not establish observable E1/E2 evidence or validate the substantive value-relevance construct.

The calibration report must separate:
- known DGP truth;
- generated assignment and observed data;
- Analyzer estimate and interval;
- evaluator-only diagnostics;
- operating-characteristic assessment;
- unresolved assumptions and failure/abstention cases.

## 6. Mandatory pre-dispatch conditions

This authorization does not permit immediate dispatch with an improvised or incomplete plan. Before the first calibration assignment draw, all of the following must be recorded in a read-only pre-dispatch audit bound to exact code/configuration hashes:

1. **DGP source fidelity:** the calibration builder must bind the generated world, source records, U_G graph, cluster partition and Generator dependency inventory. Any uncovered resource, shared state, transmission, route or Generator dependency must fail closed or be explicitly excluded from the bounded DGP with a documented reason.
2. **Population and support:** define the calibration-only q_X population, balanced factorial cell masses, cluster composition and cluster-mass distribution. Compute (C_{eff}=1/\sum_c q_c^2) and the actual Hoeffding radius.
3. **Statistical operating criteria:** report precision/coverage and type-I-error criteria, plus power/sign-recovery curves over a declared range of effect magnitudes. Do not invent a single minimum relevant effect if it has not been accepted; report the curve and candidate decision thresholds separately.
4. **Scenario selection:** bind the exact DEC-C10-105 scenarios and sensitivity levels included in the calibration batch. Preserve null, adverse, no-first-stage, alternative-path, interference and measurement-abstention cases.
5. **Replication and seeds:** define calibration replicate counts, deterministic identity derivation, seed commitments and domain separation from R_common and all historical/confirmatory identities.
6. **Measurement:** confirm the bounded ideal-complete S3 primary route; imperfect/unresolved S3 must abstain unless a separately specified measurement calibration is added.
7. **Resource budget:** benchmark the actual builder/runner on representative calibration cells, then bound total wall time, concurrency, memory and artifact volume. Do not dispatch a plan exceeding the project's operational budget without a revised plan.
8. **Workflow identity:** create a dedicated calibration-only GitHub Actions workflow on this research branch. It must reject dispatches from main, require the explicit input `confirm_calibration=true`, pin the exact authorized code commit and calibration plan digest, and be incapable of invoking the confirmatory runner.
9. **Read-only audit:** verify the complete plan, code, input, seed and workflow identities; assert no confirmatory identifiers or legacy theta_A bank references are consumed; and record PASS before dispatch.

If any condition fails, stop before generating assignments or calibration outcomes. Technical contract tests and read-only diagnostics may continue.

## 7. Execution and audit controls

After §6 passes, calibration may be dispatched only through the dedicated calibration workflow. The workflow must:
- execute primary calibration and an exact clean-source replay;
- capture raw outputs, logs, manifests and SHA-256 digests;
- reconcile every generated calibration identity exactly once;
- preserve calibration artifacts as immutable outputs;
- fail closed on missing, duplicate, mismatched or untraceable identities;
- keep calibration artifacts separate from confirmatory artifacts;
- record the exact branch, commit, workflow blob, plan digest, run ID and attempt.

No result-dependent change to the frozen protocol is permitted. Any genuine scientific design change requires a separate decision before the affected calibration is repeated.

## 8. Authorization flags

```text
direct_zt_protocol_change_authorized=false
direct_zt_calibration_design_and_runner_implementation_authorized=true
calibration_population_and_roster_generation_authorized=true  # after §6 PASS
calibration_assignment_and_outcome_generation_authorized=true # after §6 PASS
calibration_execution_authorized=true                         # dedicated workflow only, after §6 PASS
confirmatory_execution_authorized=false
legacy_theta_a_execution_authorized_by_this_decision=false
material_system_execution_authorized=false
main_or_canonical_claim_state_change_authorized=false
claim_promotion_authorized=false
```

**Operative disposition:** `DIRECT_ZT_CALIBRATION_AUTHORIZED_CONDITIONALLY / PRE_DISPATCH_PLAN_AND_AUDIT_REQUIRED / CONFIRMATORY_EXECUTION_BLOCKED`.
