# DEC-C10-107 — Reconciliation of bounded Direct-Z_T calibration authorization with the canonical bootstrap

**Decision ID:** DEC-C10-107  
**Date:** 2026-12-02  
**Canonical branch:** `main`  
**Status:** ACCEPTED — NARROW GOVERNANCE RECONCILIATION  
**Authority:** Explicit user approval in the TGCV coordination session on 2026-12-02 to create this reconciliation decision and update only `00_GOVERNANCE/CHATGPT_BOOTSTRAP.md` on `main`.  
**Related decision:** DEC-C10-106 — Bounded authorization for direct-Z_T synthetic calibration.

## 1. Purpose

Resolve the operational routing conflict between the canonical bootstrap, which states that no general C10 execution is authorized and identifies DEC-C10-S-THETAA-EXEC-001 as a specific C10-S exception, and the separately accepted DEC-C10-106, which authorizes one bounded Direct-Z_T synthetic calibration batch subject to its mandatory §6 pre-dispatch conditions.

This decision is a governance-index reconciliation only. It does not create a new scientific design or broaden the calibration authorization.

## 2. Reconciled interpretation

The canonical bootstrap shall recognize two independent, non-interchangeable C10-S execution exceptions:

1. **Theta_A bounded continuation:** exclusively DEC-C10-S-THETAA-EXEC-001, limited to its six pinned historical checkpoint partitions and 6,650 pending identities, after its own preconditions.
2. **Direct-Z_T bounded synthetic calibration:** exclusively DEC-C10-106, limited to its one 7,400-record calibration batch on `research/c10-s-accessibility-value-prototype`, after every mandatory §6 pre-dispatch condition has been implemented, audited and recorded PASS on the exact code/configuration/workflow identity.

Neither exception authorizes any other C10 execution. Their designs, seeds, runners, identities, outputs and authorization conditions must never be mixed.

## 3. Supersession and narrow exception

This decision supersedes only the bootstrap's omission of DEC-C10-106 and its implication that the theta_A decision is the sole specific C10-S exception.

For the sole purpose of recording DEC-C10-106 as a conditional, bounded exception, this decision authorizes one narrowly scoped change to `00_GOVERNANCE/CHATGPT_BOOTSTRAP.md` on `main`, notwithstanding DEC-C10-106 §4's general exclusion of changes to main. This supersession does not authorize any other main-branch change.

No changes are authorized to:
- `00_GOVERNANCE/CANONICAL_STATE.json`;
- `STATUS.md`;
- RMA, Evidence→Claim Matrix, RMA traceability, TGCV Core or scientific claim status;
- DEC-C10-105 scientific definitions or DEC-C10-106 calibration scope;
- any workflow, runner, experiment code, dataset, seed, assignment or outcome artifact on `main`.

## 4. Binding Direct-Z_T conditions

The bootstrap entry for DEC-C10-106 must preserve all of the following:

- Exactly 74 authorized configurations and 100 assignment replicates per configuration: 7,400 assignment-replicate records total.
- Population sizes 16, 64, 256, 744 and 11,808.
- One bounded calibration batch only, one job, maximum 180 minutes and 7 GB.
- Calibration-only, synthetic, non-confirmatory outputs.
- Dedicated workflow on `research/c10-s-accessibility-value-prototype`, explicit `confirm_calibration=true`, exact commit and plan digest pinning.
- Every mandatory condition in DEC-C10-106 §6 must PASS before the first assignment draw, including actual builder/runner benchmarking on representative cells, resource projection, source fidelity, support/cluster analysis, statistical operating criteria, scenario selection, seed separation, measurement checks and read-only identity audit.
- No automatic continuation from a benchmark into the full calibration unless the workflow has been explicitly designed, audited and authorized to do so under DEC-C10-106. Benchmark records, if included in the authorized 7,400, must not be added on top of that total.
- No confirmatory execution, material-system work, general `ΔT_acc → ΔV/Value` claim, claim promotion or scientific status change.
- Any incomplete or over-budget run is PARTIAL/INDETERMINATE, not a completed calibration. No second batch or repeat calibration is authorized.

The 10-record benchmark split discussed in the coordination session is an implementation proposal, not an amendment to the frozen 7,400-record design. Its records may only be counted within the 7,400 if their exact configuration and identity mapping are shown to be part of the DEC-C10-106 plan; otherwise a benchmark must use non-assignment technical measurements that do not generate calibration assignment/outcome records. The workflow must not silently alter the approved plan.

## 5. Effect on bootstrap and operational routing

The bootstrap must:
- list both exceptions separately with links to their authoritative decisions;
- state that DEC-C10-106 is conditional and is not dispatch permission until §6 PASS is recorded;
- require exact branch, commit, workflow and plan identity verification;
- explicitly state that no general C10 execution is authorized;
- retain theta_A's distinct authorization and preconditions without modification.

The bootstrap remains an index and must not duplicate or reinterpret scientific definitions.

## 6. Authorization flags

```text
bootstrap_reconciliation_authorized=true
bootstrap_only_file_update_on_main_authorized=true
canonical_state_or_status_update_authorized=false
scientific_design_change_authorized=false
experiment_code_or_workflow_change_on_main_authorized=false
direct_zt_dispatch_authorized_by_this_decision=false
confirmatory_execution_authorized=false
claim_promotion_authorized=false
```

**Operative disposition:** `BOOTSTRAP_RECONCILED_WITH_DEC-C10-106 / CONDITIONAL_CALIBRATION_AUTHORIZATION_ONLY / PRE_DISPATCH_GATE_STILL_MANDATORY`.
