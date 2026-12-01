# C10-S — Tier A post-hoc interval comparison audit

**Audit ID:** C10S-NESTED-MR-INTERVAL-COMPARISON-AUDIT-001  
**Date:** 2026-11-29  
**Status:** EXECUTED / DETERMINISTIC_POST_HOC / BASIC_INTERVAL_NOT_VALIDATED  
**Protocol:** C10S-NESTED-MR-INTERVAL-COMPARISON-001 v001  
**Scope:** Existing Tier A records only; no simulation or bootstrap regeneration.

## 1. Provenance and authorization

- Repository: `jcarmonabastida-pixel/TGCV`
- Original workflow run: `46104676103`
- Original run URL: https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/46104676103
- Artifact ID: `15246882314`
- Artifact: `c10s-nested-mr-validation-6406d22ab5d94ca4db05bdd37cef5d5b37b39dc7-A`
- Artifact SHA-256: `dfd0c0ebbc5a567db92328015762905b37a6dcc07b3014151e264103f7c5c20a`
- Original code commit: `6406d22ab5d94ca4db05bdd37cef5d5b37b39dc7`
- Original method: `TGCV_NESTED_MR_BOOTSTRAP` v1.2
- Original numerical protocol: `C10S-NESTED-MR-BOOTSTRAP-VALIDATION-001` v002
- Tier: A; eight frozen cells; K=1,000 and B=1,000; 1,000 records per cell.
- Authorization: explicit user authorization in this conversation for the deterministic post-hoc comparison of the existing Tier A records only.

The ZIP was downloaded from the original GitHub Actions artifact. Its SHA-256 was recalculated and matched GitHub's published digest.

## 2. Integrity preflight

**PASS.** The ZIP is readable and contains 19 files. All 18 entries in `SHA256SUMS.txt` match their file contents. The eight JSONL files contain exactly 1,000 records each (8,000 total); replicate indices 0–999 are complete and unique within each cell. Dataset seeds and bootstrap seeds are each unique across all 8,000 records. All records identify the original run, code commit and protocol hash. All 1,000 bootstrap replicates are valid in every record, and all required point estimates, truths and percentile endpoints are finite.

The original summary files were independently reconciled against the record-level recalculation: all 16 percentile success counts, coverage values and Wilson limits match.

## 3. Comparison performed

For each record and component, the original percentile interval `[L,U]` was retained. The basic interval was derived as `[2 × estimate − U, 2 × estimate − L]`. No data, datasets or bootstrap replicates were generated. No records were excluded. Negative estimates and endpoints were retained.

Coverage was recomputed against the record's analytical truth. The 95% Wilson interval was calculated with the standard two-sided 95% normal critical value. The frozen v002 rule was applied separately to every cell/component: empirical coverage in [0.93, 0.97] and Wilson interval containing 0.95.

Interval width was checked as an invariant. Percentile and reflected basic widths agree to floating-point precision in all 16 comparisons.

## 4. Results

Coverage is shown as percent (95% Wilson interval). Paired change is the number of datasets newly covered by basic minus those covered by percentile.

| Cell | Component | Percentile | Basic | Paired change | Percentile | Basic |
|---|---|---:|---:|---:|---|---|
| F1_balanced_M10_R5 | within | 84.0 (81.6–86.1) | 91.3 (89.4–92.9) | +73 | FAIL | FAIL |
| F1_balanced_M10_R5 | between_raw | 93.8 (92.1–95.1) | 79.4 (76.8–81.8) | −144 | PASS | FAIL |
| F1_balanced_M30_R20 | within | 94.9 (93.4–96.1) | 97.2 (96.0–98.1) | +23 | PASS | FAIL |
| F1_balanced_M30_R20 | between_raw | 90.7 (88.7–92.3) | 85.6 (83.3–87.6) | −51 | FAIL | FAIL |
| F1_low_between_M10_R5 | within | 79.9 (77.3–82.3) | 91.1 (89.2–92.7) | +112 | FAIL | FAIL |
| F1_low_between_M10_R5 | between_raw | 98.2 (97.2–98.9) | 68.7 (65.8–71.5) | −295 | FAIL | FAIL |
| F1_low_between_M30_R20 | within | 95.5 (94.0–96.6) | 97.2 (96.0–98.1) | +17 | PASS | FAIL |
| F1_low_between_M30_R20 | between_raw | 87.8 (85.6–89.7) | 62.9 (59.9–65.8) | −249 | FAIL | FAIL |
| F1_high_between_M10_R5 | within | 84.3 (81.9–86.4) | 89.8 (87.8–91.5) | +55 | FAIL | FAIL |
| F1_high_between_M10_R5 | between_raw | 80.1 (77.5–82.5) | 78.7 (76.1–81.1) | −14 | FAIL | FAIL |
| F1_high_between_M30_R20 | within | 93.8 (92.1–95.1) | 97.5 (96.3–98.3) | +37 | PASS | FAIL |
| F1_high_between_M30_R20 | between_raw | 86.5 (84.2–88.5) | 86.4 (84.1–88.4) | −1 | FAIL | FAIL |
| F5_beta22_M10_R5 | within | 94.2 (92.6–95.5) | 76.6 (73.9–79.1) | −176 | PASS | FAIL |
| F5_beta22_M10_R5 | between_raw | 98.7 (97.8–99.2) | 76.9 (74.2–79.4) | −218 | FAIL | FAIL |
| F5_beta22_M30_R20 | within | 91.8 (89.9–93.3) | 83.1 (80.7–85.3) | −87 | FAIL | FAIL |
| F5_beta22_M30_R20 | between_raw | 95.4 (93.9–96.5) | 84.9 (82.5–87.0) | −105 | PASS | FAIL |

*Coverage values are percentages. PASS/FAIL uses both frozen v002 conditions.*

### Summary

- Percentile: 6 of 16 cell/component comparisons satisfy the frozen rule.
- Basic: 0 of 16 satisfy the frozen rule.
- Within component: basic coverage increases in 6 of 8 cells and decreases in 2.
- Raw-between component: basic coverage decreases in all 8 cells.
- The largest deterioration is F1_low_between_M10_R5 raw-between: 98.2% to 68.7%.
- Width is unchanged to floating-point precision; this is expected by construction.
- The original point estimates and their bias/RMSE are unchanged. They are not evidence of interval validity.

## 5. Interpretation and disposition

**The basic/reflected interval is NOT VALIDATED for the Tier A scope.** It does not satisfy the frozen coverage rule in any of the 16 cell/component comparisons. It improves some within-component coverages, but this does not generalize to F5 and comes with a consistent deterioration in raw-between coverage.

This comparison answers only whether reflecting the existing percentile endpoints around the point estimate improves coverage. It does not validate or invalidate the underlying bootstrap resampling law in general, and it does not identify the cause of the original percentile failures.

The percentile v1.2 result remains unchanged: Tier A global disposition **NOT VALIDATED**. The basic interval is not selected as a replacement. No estimator, resampling law, fixture, seed, protocol v002, code or workflow was modified.

MCSE was outside the comparison; its original availability and abstention results remain unchanged.

## 6. Execution boundary

This was a deterministic post-hoc calculation over the original 8,000 records. No new simulation, bootstrap, calibration, holdout, Tier B, Generator/Analyzer/Evaluator C10-S execution, causal analysis or Value analysis was performed.

**Final audit disposition:** POST_HOC_COMPARISON_COMPLETE / BASIC_INTERVAL_NOT_VALIDATED / TIER_A_GLOBAL_NOT_VALIDATED / NO_METHOD_CHANGE.
