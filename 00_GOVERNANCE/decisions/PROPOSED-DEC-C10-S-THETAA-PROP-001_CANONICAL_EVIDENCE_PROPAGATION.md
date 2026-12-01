# PROPOSED DEC-C10-S-THETAA-PROP-001 — Canonical registration and bounded evidence propagation

**Decision ID:** PROPOSED-DEC-C10-S-THETAA-PROP-001  
**Date:** 2026-12-01  
**Status:** DRAFT — PROPOSED FOR EXPLICIT USER ACCEPTANCE; NOT AN ACTIVE AUTHORIZATION  
**Draft branch:** `research/c10-s-canonical-propagation-draft`  
**Canonical baseline:** `main`  
**Evidence source branch:** `research/c10-s-consolidation-draft`  
**Evidence source commit:** `fb0852587e96f0a8e6ce70dd52e2e7a6eb3af110`  
**Related decisions:** `DEC-C10-S-THETAA-REF-001`; `DEC-C10-S-THETAA-EXEC-001`; `DEC-C10-S-THETAA-DISPATCH-RECON-001`; `DEC-C10-S-THETAA-AUDIT-REPLAY-IDENTITY-001`  
**Related closure records:** `00_GOVERNANCE/SIP/C10_S_THETA_A_FINAL_EXECUTION_RESULT_AUDIT_001.md`; `00_GOVERNANCE/SIP/C10_S_THETA_A_BOUNDED_SYNTHETIC_CONFIRMATORY_CLOSURE_001.md`

## 1. Purpose

Register the completed C10-S theta_A bounded synthetic confirmatory result in the canonical TGCV evidence architecture, while preserving the exact scope, provenance, residual limitations and open scientific questions.

This proposal separates:
1. the already completed and audited bounded synthetic experiment;
2. the scientific interpretation permitted by that experiment;
3. the proposed documentary propagation into canonical governance artifacts.

It does not reopen or rerun the experiment. It does not amend the experiment's frozen design or execution decisions.

## 2. Evidence package and closure status

The research-branch closure record classifies the first five-scenario theta_A confirmatory experiment as:

**CLOSED — BOUNDED SYNTHETIC CONFIRMATORY RESULT ONLY.**

The final execution-result audit classifies primary execution, primary audit and deterministic aggregation replay as:

**PASS — limited to `BOUNDED_SYNTHETIC_REFERENCE_CASE`.**

Frozen design and scope:
- Five scenarios: positive (`theta_A=+0.5`), null (`theta_A=0`), negative (`theta_A=-0.5`), alternative-common direct-policy truth zero, and structural target-support non-identification.
- N=738 per scenario/world; M=2 named fixed synthetic worlds; R=1,000 assignment replicates per world; 10,000 frozen assignment identities.
- Estimand: `THETA_A_QX_GA_RCOMMON_VCONT`.
- Outcome: `B1_SCALAR_VCONT`.
- Primary observation regime: `IDEAL_PERFECT_COMPLETE`.
- The DGP, estimator, denominator, seed bank, thresholds and acceptance criteria remained frozen.

Confirmatory decision outcomes:
- Positive and negative directional-recovery criteria: PASS in both fixed worlds.
- Null and alternative-common false-directional-attribution criteria: PASS in both fixed worlds.
- Structural target-support non-identification and required abstention reason `TARGET_HISTORY_OUTSIDE_SOURCE_SUPPORT`: PASS in both fixed worlds.
- All ten scenario × fixed-world cells met their pre-specified decision criteria.
- Three descriptive `POINT_RECOVERY_FAILED` cases remain disclosed; they were not confirmatory acceptance criteria.

## 3. Execution provenance

| Stage | Record | Result / identity |
|---|---|---|
| Frozen seed bank | Artifact `15341979150` | Payload SHA-256 `c40f10f5e4585db86d662bd52ce12562643a7cffb04023ec4f671db520783ab6` |
| Primary aggregated result package | Run `46513791307`; artifact `15425857834` | SHA-256 `64d6068f652bf7615303c2f97e8cca7b64c0bb9417713171534fce412f57ed51` |
| Replay workflow technical validation | Run `46540934959` | SUCCESS; bounded technical validation |
| Primary audit + deterministic aggregation replay | Run `46541553368`; artifact `15436676991` | SUCCESS; artifact SHA-256 `8393ccddcf60cce6e3a942187d24839d3c1d3b143f68a853cc10625516e0afad` |
| Integrated synthetic contract suite | Run `46542316659` | SUCCESS; exact 17-module suite and replay passed |
| Nested M/R static/software-contract validation | Run `46542325070` | SUCCESS; authorized modules passed |

The primary audit verified 10,000 frozen bank rows, 10,000 unique bank identities, 10,000 result records, 10,000 unique result keys, zero missing/extra keys and ten scenario-world cells with 1,000 records each. The execution source identity, decision binding, runner identity and bounded scope matched the frozen protocol.

The replay re-ran the production aggregation path over the same six immutable partition artifacts; it did not execute assignments. The three declared deterministic outputs were byte-for-byte identical:
- `confirmatory_decisions.json`: `99cc56afe591404933bfa6351b33844010bdca058f8dd9fd0e31abe875d60923`
- `descriptive_summaries.json`: `f89193c5ac9bd76ef066ee2ec4d9d0f28625725d1bb275e97d31be18724f4d34`
- `replicate_records.jsonl`: `86721dd868add24b4e7799fe50e412e503453d572a7db4249e232e91e2e0ed74`

The audit/review classification is assisted author self-review, not independent human review.

## 4. Scientific interpretation and strict limits

The result supports only this bounded conclusion:

Under the exact accepted synthetic DGPs, fixed worlds, direct-policy estimand, B1 scalar VCONT outcome and ideal/complete observation regime, the pre-specified procedure met its directional-recovery, false-attribution and structural-abstention criteria.

The result is **not a direct test or estimate of the causal contribution of `Delta T_acc` to `Delta V`**. The estimand is a direct-`g_A` policy contrast. The D2/C_dep point-mass inputs and ideal/complete S3 condition are stipulated synthetic boundary conditions, not empirical observations or calibrated probabilities.

It does not establish:
- general causal or predictive `Delta T_acc -> Delta V`;
- general Value construction or outcomes beyond B1 scalar VCONT;
- material-system validity, field validity, empirical calibration, transportability or industrial validation;
- inference to a population of worlds (M=2 is a named finite set);
- formal Type-I error or power (these remain `NOT_DEFINED_NO_TEST_PROCEDURE`);
- closure of AB-06/07 beyond the accepted bounded reference-case exception;
- closure of AB-01/02 or the wider AB requirements;
- a general TGCV claim, theory confirmation, or any claim-level status/level change.

C10's general value linkage remains OPEN. C09 remains PASS only at its existing bounded empirical causal-support level and is unchanged.

## 5. Proposed canonical propagation

Subject to acceptance of this decision, authorize one coordinated documentary propagation from the research-branch evidence package into the canonical evidence architecture:

### 5.1 RMA

Create the next immutable RMA version (proposed v3.39), preserving all v3.38 content and adding a concise bounded C10-S evidence record. The RMA must state that this is a synthetic direct-policy procedure-confirmation result, not a causal `Delta T_acc -> Delta V` test. Keep C10 open and the TGCV Core unchanged.

### 5.2 Evidence→Claim Matrix

Create the next cumulative Matrix version (proposed v1.48), preserving the full v1.47 schema and evidentiary content. Add an enriched material-evidence section for C10-S with the quantitative findings, frozen scope, execution/replay provenance, residual diagnostics and interpretation limits.

If routed to C10, describe it as a bounded methodological/identification qualification only: it tests direct-`g_A` procedure behavior under the named synthetic reference case and does not provide positive evidence for the proposition that accessibility changes generate or predict Value. Do not describe it as an estimate of `Delta T_acc -> Delta V`. Do not upgrade or downgrade C10 or any other claim. No C09 propagation is proposed.

The material evidence section and claim-table routing must be bidirectionally consistent, in accordance with the Matrix material-section completeness rule.

### 5.3 RMA traceability

Create the next immutable traceability version (proposed v3.39) and update the stable current alias. Add distinct rows for the bounded synthetic closure record and final execution-result audit, with exact canonical locations, source branch/commit, decision dependencies and artifact/run provenance. Preserve all historical rows and the existing Matrix dependency chain.

### 5.4 STATUS and CHANGELOG

Update `STATUS.md` and `CHANGELOG.md` to report the bounded synthetic closure and its limits, while retaining:
- C09 = `PASS — BOUNDED EMPIRICAL CAUSAL SUPPORT`;
- C10 `Delta T_acc -> Delta V` = OPEN;
- no claim-level status/level change;
- no TGCV Core change;
- no new general execution authorization.

### 5.5 Canonical consistency

Update `CANONICAL_STATE.json`, stable pointers, versioned artifacts and aliases only as required by the accepted version increments. The final coordinated change must pass both read-only validators:
- `00_GOVERNANCE/tools/validate_current_state.py`;
- `00_GOVERNANCE/tools/validate_chatgpt_bootstrap.py`.

All versioned artifacts must be immutable after acceptance; stable aliases must match their versioned counterparts exactly. Historical versions must remain preserved.

## 6. Explicit exclusions

This proposal does not authorize:
- any new scientific execution, simulation, calibration, replay or data search;
- changes to the frozen C10-S design, DGP, estimator, seed bank, results or acceptance criteria;
- modification of C09 or any C01–C16 claim status/level;
- changes to TGCV Core, primitives, relations or falsification criteria;
- closure of general C10, AB-06/07, material-system, transportability or industrial claims;
- direct writes to `main` before explicit acceptance of this Decision Record and a reviewed, coordinated canonical change.

## 7. Authorization state and required approval

Current state:

```text
bounded_synthetic_experiment = CLOSED
primary_execution_and_audit = PASS
deterministic_aggregation_replay = PASS
independent_human_audit = NOT_PERFORMED
canonical_evidence_propagation = NOT_YET_AUTHORIZED
main_write_authorized = false
claim_status_change_authorized = false
scientific_execution_authorized_by_this_proposal = false
```

**Approval requested:** explicitly accept or reject this proposed Decision Record, including its scope and the coordinated propagation in §5. Until acceptance is recorded through the applicable governance process, this proposal is not an active authorization and no canonical artifact is to be modified.

## 8. Source records

- `00_GOVERNANCE/SIP/C10_S_THETA_A_FINAL_EXECUTION_RESULT_AUDIT_001.md` — final execution-result audit.
- `00_GOVERNANCE/SIP/C10_S_THETA_A_BOUNDED_SYNTHETIC_CONFIRMATORY_CLOSURE_001.md` — bounded scientific closure.
- `00_GOVERNANCE/decisions/DEC-C10-S-THETAA-REF-001_BOUNDED_REFERENCE_DGP.md` — accepted bounded reference DGP.
- `00_GOVERNANCE/decisions/DEC-C10-S-THETAA-EXEC-001.md` — bounded execution authorization.
- `00_GOVERNANCE/decisions/DEC-C10-S-THETAA-DISPATCH-RECON-001.md` — dispatch and precondition reconciliation.
- `00_GOVERNANCE/decisions/DEC-C10-S-THETAA-AUDIT-REPLAY-IDENTITY-001.md` — replay identity authorization.
- Research source commit: `fb0852587e96f0a8e6ce70dd52e2e7a6eb3af110`.

**Proposed disposition:** record C10-S as CLOSED — BOUNDED SYNTHETIC CONFIRMATORY RESULT ONLY; propagate it as bounded methodological/identification qualification; leave C10 OPEN and all broader claims unchanged.
