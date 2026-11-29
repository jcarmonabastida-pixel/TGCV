# C10-S M1 — Run #26 exploratory result record

**Record status:** PERSISTED EXPLORATORY EVIDENCE — NOT CONFIRMATORY  
**Workflow run:** [46302296131](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/46302296131)  
**Run number:** 26  
**Run event:** `push`  
**Research branch:** `research/c10s-m1-execution-temp-20261129`  
**Executed source commit:** `79acdc74ce506df42fefad1312e3505f870de472`  
**Post-run restored branch head:** `b92dabeacc55e28334cfced4723192fd022e9d07`  
**Workflow:** `.github/workflows/c10-s-m1-launch.yml`

## Scope

One typed positive synthetic scenario, `THETA_A_POSITIVE_V1`, N=32, equal-support contract, complete-interval best-case observation. Exactly one pipeline invocation; no replay, no additional scenarios, and no confidence interval.

## Result

| Measure | Value |
|---|---:|
| Reserved DGP truth | +0.50 |
| Independent Evaluator truth | +0.50 |
| Analyzer point estimate | +0.59375 |
| Absolute error | 0.09375 |
| Evaluator tolerance | 0.25 |
| Analyzer bounds | [-1.00, +1.00] |
| Target q_X coverage | 100% |
| Evaluator disposition | `POINT_RECOVERED` |
| Bounds informative | No |
| Confidence interval | Not calculated |

The independent Evaluator reports matching oracle truth, correct adjudication, and truth within Analyzer bounds. This is a positive point-recovery result for this single synthetic world only.

## Provenance and artifact integrity

- Source commit: `79acdc74ce506df42fefad1312e3505f870de472`.
- Python: `3.12.10`.
- Original Actions artifact: `c10s-m1-positive-n32-46302296131.zip`.
- Artifact SHA-256: `e17c0fcdae2eb52b7fb26481984c63311b738753dd8168e33a7e278a2a3870a5`.
- Original `result.json` SHA-256: `797f19e480d76320115715cff3fe4ea0a3e9dcdd0cbbba670ad29c9aa4a86065`.
- Normalized JSON SHA-256 (terminal literal `\\n` removed only): `6969a3cffdac43c49ed4c0227cb4fd7bfdec02b63caa3927a9b4127f93ba2fed`.
- Analyzer input SHA-256: `413d52bba7132023db0136821486d0b78082b4c6f3cf35267557e63d0f1b1a81`.
- Analyzer output SHA-256: `0ca71b24655da96662df98d0ba9c06fbf37f8988ccdaf895f858de067702c33e`.
- Structural support SHA-256: `cd3f672ae0e47e6be874b9aad532796bdea30416d4cce3cbce6d2bd8b78f9f04`.

The original uploaded artifact's `result.json` ended with the two literal characters `\\n`, so it was not valid JSON as emitted. The adjacent machine-readable record is a normalized copy with only that trailing serialization defect removed; no scientific values were changed. The original artifact and its digest remain identified above.

## Interpretation and limits

1. Supports point recovery in one positive synthetic scenario under complete observation and equal support.
2. Does not establish operating characteristics, sampling uncertainty, confidence-interval coverage, calibration, robustness, or generalization.
3. The Analyzer bounds have width 2.0 and are non-informative for this result.
4. Does not test null or negative effects, incomplete support, missingness, adverse observation conditions, or alternative DGPs.
5. Does not establish the general C10-S proposition, and does not establish real-world causal contribution of `ΔT_acc` to independent Value (`ΔV`).

## Governance boundary

This record preserves the execution as exploratory evidence only. It does not upgrade C10/C10-S status, amend the canonical RMA or Evidence→Claim Matrix, or authorize further scientific execution. The canonical `main` branch is not modified by this record.

## Next governed work

Recover the latest C10-S gate chain and its explicit authorization state from canonical GitHub history. Then identify the minimum next operation that converts this single point-recovery check into a scientifically interpretable evaluation, reusing existing frozen harness and cohort assets. Prioritize a bounded, pre-specified evaluation of positive/null/negative behavior, support and missingness, independent evaluation, informative uncertainty, and reproducibility. Do not start a new harness, rebuild cohorts, or add instrumentation that does not answer a named scientific question. Any further execution must be explicitly authorized by the applicable C10-S governance decision.
