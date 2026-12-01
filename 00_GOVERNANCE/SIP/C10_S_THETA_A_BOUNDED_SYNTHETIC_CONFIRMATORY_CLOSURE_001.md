# C10-S theta_A — Bounded synthetic confirmatory closure 001

**Status:** CLOSED — BOUNDED SYNTHETIC CONFIRMATORY RESULT ONLY  
**Date:** 2026-12-01  
**Working branch:** `research/c10-s-consolidation-draft`  
**Governing decisions:** `DEC-C10-S-THETAA-REF-001`; `DEC-C10-S-THETAA-EXEC-001`; `DEC-C10-S-THETAA-DISPATCH-RECON-001`  
**Execution-result audit:** `00_GOVERNANCE/SIP/C10_S_THETA_A_FINAL_EXECUTION_RESULT_AUDIT_001.md`  
**Interpretation mode:** AUTHOR_SELF_REVIEW / ASSISTED / NOT_INDEPENDENT

## 1. Closure determination

The first five-scenario theta_A confirmatory experiment is scientifically closed **only within the named `BOUNDED_SYNTHETIC_REFERENCE_CASE`**.

The frozen confirmatory procedure met all pre-specified decision criteria in each of the ten scenario × fixed-world cells. The complete 10,000-assignment result package passed primary identity/integrity audit, and the production aggregation replay reproduced all three declared deterministic outputs byte-for-byte.

This closes the execution and confirmatory evaluation of this bounded synthetic reference case. It does not close the wider C10 research question or the full C10-S executable mission described in the broader mission contract.

## 2. Confirmatory findings

The five pre-specified scenario classes were evaluated without changing the DGP, estimator, denominator, seed bank, thresholds or acceptance criteria.

| Scenario | Pre-specified criterion | Result across both fixed worlds |
|---|---|---|
| Positive, θ_A=+0.5 | Lower interval bound >0 in at least 95% of valid replicates | PASS |
| Null, θ_A=0 | False directional attribution ≤5% | PASS |
| Negative, θ_A=−0.5 | Upper interval bound <0 in at least 95% of valid replicates | PASS |
| Alternative-common, direct-policy truth θ_A=0 | False direct attribution ≤5% | PASS |
| Structural target-support non-identification | Correct abstention with `TARGET_HISTORY_OUTSIDE_SOURCE_SUPPORT` in 100% | PASS |

The decisions were evaluated separately within each fixed world. M=2 remains a finite named set; the results do not support inference to a population of worlds. Numerical rates beyond the threshold classifications are not asserted in this closure record.

## 3. What the experiment establishes

Conditional on the exact accepted DGPs, estimand, observation condition and synthetic stipulations, the confirmatory evidence supports these bounded conclusions:

1. The direct theta_A procedure recovered the pre-specified positive and negative directions at the required rates in the two fixed synthetic worlds.
2. It controlled false directional attribution under the pre-specified null and alternative-common zero-direct-effect scenarios at the required operational threshold.
3. It correctly abstained when target support was structurally absent, with the pre-specified reason.
4. The primary result package and the deterministic production aggregation are reproducible and internally consistent under the frozen execution identity.

These are results about the behavior of the specified procedure under the five named synthetic DGP scenarios. They are not empirical findings about a material system.

## 4. Residual diagnostic and methodological limits

- Three `POINT_RECOVERY_FAILED` cases occurred in descriptive diagnostics. Point recovery was not a confirmatory acceptance criterion; these cases remain disclosed and are not erased by the PASS classification.
- The primary observation regime was `IDEAL_PERFECT_COMPLETE`. Imperfect, missing, delayed or censored S3 measurement was not validated by this confirmation.
- The upstream D2/C_dep point-mass values are explicit synthetic boundary conditions, not empirical frequencies, calibration or a general probability model.
- B1 scalar `V_cont` is the bounded outcome. It is not Value generally, net benefit or a vector of uninstantiated value dimensions.
- The two worlds form a fixed finite set. No population-of-worlds inference is made.
- Type-I error and power remain `NOT_DEFINED_NO_TEST_PROCEDURE`; the operational false-attribution criteria are not relabelled as a formal hypothesis-testing procedure.
- Audit/review mode is assisted author self-review, not independent human review.

## 5. Explicit non-claims and open research

This closure does **not** establish or authorize:
- a general causal relationship `ΔT_acc → ΔV`;
- material-system or field validity, empirical calibration, transportability or industrial validation;
- general Value construction or outcomes beyond B1 scalar `V_cont`;
- closure of AB-06 or AB-07;
- causal or inferential generalization across worlds;
- a general TGCV claim, theory confirmation or claim-level status change.

The general C10 value linkage remains OPEN. C09's bounded empirical causal-support status is unchanged. The TGCV scientific Core, RMA, Evidence→Claim Matrix, RMA traceability and `STATUS.md` are unchanged.

## 6. Evidence chain

- Frozen evaluation seed bank: artifact `15341979150`; payload SHA-256 `c40f10f5e4585db86d662bd52ce12562643a7cffb04023ec4f671db520783ab6`.
- Original aggregated result package: Run `46513791307`, artifact `15425857834`.
- Technical validation of consolidated replay workflow: Run `46540934959`, success.
- Final primary audit and deterministic replay: Run `46541553368`, success.
- Replay evidence artifact: `15436676991`; SHA-256 `8393ccddcf60cce6e3a942187d24839d3c1d3b143f68a853cc10625516e0afad`.
- Detailed final execution-result audit: `C10_S_THETA_A_FINAL_EXECUTION_RESULT_AUDIT_001.md`.

## 7. Governance and promotion boundary

This closure record is registered on `research/c10-s-consolidation-draft` as a research-branch result record. It does not amend the canonical decisions on `main`, change `STATUS.md`, or promote any claim.

The existing PR #116 remains Draft and currently targets `research/c10-d1-protocol-draft`, not `main`. Its base must not be changed implicitly as part of this closure. Any canonical promotion, main-branch status update or claim-matrix propagation requires a separate governed review and explicit authorization.

**Final bounded conclusion:** C10-S theta_A's five-scenario confirmatory evaluation is CLOSED — PASS within the exact bounded synthetic reference case. The broader C10 `ΔT_acc → ΔV` question remains OPEN.
