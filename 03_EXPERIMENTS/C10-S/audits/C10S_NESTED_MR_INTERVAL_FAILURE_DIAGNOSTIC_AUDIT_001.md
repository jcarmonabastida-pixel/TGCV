# C10-S — Tier A interval failure diagnostic audit

**ID:** C10S-NESTED-MR-INTERVAL-DIAGNOSTIC-AUDIT-001  
**Version:** 001  
**Date:** 2026-11-29  
**Status:** POST_HOC_DIAGNOSTIC_COMPLETE / DESCRIPTIVE_ONLY / NO_METHOD_CHANGE  
**Source:** GitHub Actions run `46104676103`, Artifact ID `15246882314`  
**Approved scope:** Existing 8,000 Tier A records only; no new datasets, bootstrap draws, seeds, or simulations.

## 1. Provenance and integrity

The original ZIP was downloaded again from the GitHub Actions artifact endpoint. Its SHA-256 was recalculated as:

`dfd0c0ebbc5a567db92328015762905b37a6dcc07b3014151e264103f7c5c20a`

This matches GitHub's published artifact digest. The archive contains eight JSONL files with 1,000 records each. The diagnostic used the existing point estimates, analytical truths, and percentile interval endpoints. All 16 cell/component pairs were retained.

The basic interval was derived without resampling:
`[2 × estimate − percentile_upper, 2 × estimate − percentile_lower]`.

No records were filtered. Negative `between_raw` estimates and interval endpoints were retained.

## 2. Results: miss direction, estimator error and percentile-centre displacement

For miss direction, the table reports **coverage; lower-side misses / upper-side misses**. A lower-side miss means the interval's upper endpoint is below the truth; an upper-side miss means its lower endpoint is above the truth.

Estimator error is `estimate − truth`. Centre displacement is the percentile interval midpoint minus the point estimate, reported as median [Q1, Q3]. It is shown once because it is unchanged by deriving the basic interval.

| Cell | Component | Percentile: coverage; lower/upper misses | Basic: coverage; lower/upper misses | Mean error | Median error | Percentile centre displacement: median [Q1,Q3] |
|---|---|---:|---:|---:|---:|---:|
| F1_balanced_M10_R5 | within | 84.0%; 160/0 | 91.3%; 26/61 | 0.0034 | -0.0157 | -0.1456 [-0.1766,-0.1177] |
| F1_balanced_M10_R5 | between_raw | 93.8%; 58/4 | 79.4%; 198/8 | -0.0008 | -0.0974 | 0.2156 [0.1553,0.2742] |
| F1_balanced_M30_R20 | within | 94.9%; 51/0 | 97.2%; 3/25 | -0.0002 | -0.0004 | -0.0432 [-0.0473,-0.0394] |
| F1_balanced_M30_R20 | between_raw | 90.7%; 79/14 | 85.6%; 139/5 | 0.0057 | -0.0109 | 0.0559 [0.0424,0.0728] |
| F1_high_between_M10_R5 | within | 84.3%; 157/0 | 89.8%; 41/61 | -0.0014 | -0.0077 | -0.0355 [-0.0431,-0.0285] |
| F1_high_between_M10_R5 | between_raw | 80.1%; 196/3 | 78.7%; 196/17 | 0.0203 | -0.1406 | -0.0135 [-0.1046,0.0568] |
| F1_high_between_M30_R20 | within | 93.8%; 62/0 | 97.5%; 2/23 | -0.0009 | -0.0019 | -0.0109 [-0.0118,-0.0098] |
| F1_high_between_M30_R20 | between_raw | 86.5%; 124/11 | 86.4%; 125/11 | 0.0131 | -0.0424 | 0.0161 [-0.0119,0.0494] |
| F1_low_between_M10_R5 | within | 79.9%; 201/0 | 91.1%; 45/44 | -0.0154 | -0.0296 | -0.1426 [-0.1732,-0.1142] |
| F1_low_between_M10_R5 | between_raw | 98.2%; 0/18 | 68.7%; 313/0 | 0.0034 | -0.0100 | 0.2352 [0.1960,0.2775] |
| F1_low_between_M30_R20 | within | 95.5%; 45/0 | 97.2%; 5/23 | 0.0024 | 0.0015 | -0.0438 [-0.0479,-0.0397] |
| F1_low_between_M30_R20 | between_raw | 87.8%; 0/122 | 62.9%; 371/0 | -0.0006 | -0.0028 | 0.0546 [0.0519,0.0579] |
| F5_beta22_M10_R5 | within | 94.2%; 58/0 | 76.6%; 6/228 | -0.0001 | 0.0000 | -0.0400 [-0.0500,-0.0350] |
| F5_beta22_M10_R5 | between_raw | 98.7%; 0/13 | 76.9%; 223/8 | -0.0007 | -0.0027 | 0.0366 [0.0270,0.0441] |
| F5_beta22_M30_R20 | within | 91.8%; 81/1 | 83.1%; 4/165 | -0.0006 | 0.0001 | -0.0113 [-0.0120,-0.0104] |
| F5_beta22_M30_R20 | between_raw | 95.4%; 1/45 | 84.9%; 144/7 | 0.0005 | -0.0003 | 0.0093 [0.0082,0.0103] |

## 3. Paired coverage transitions

Counts are paired by the original `replicate_index`: both intervals cover; percentile-only covers; basic-only covers; neither covers.

| Cell | Component | Both | Percentile only | Basic only | Neither |
|---|---|---:|---:|---:|---:|
| F1_balanced_M10_R5 | within | 779 | 61 | 134 | 26 |
| F1_balanced_M10_R5 | between_raw | 793 | 145 | 1 | 61 |
| F1_balanced_M30_R20 | within | 924 | 25 | 48 | 3 |
| F1_balanced_M30_R20 | between_raw | 847 | 60 | 9 | 84 |
| F1_high_between_M10_R5 | within | 782 | 61 | 116 | 41 |
| F1_high_between_M10_R5 | between_raw | 774 | 27 | 13 | 186 |
| F1_high_between_M30_R20 | within | 915 | 23 | 60 | 2 |
| F1_high_between_M30_R20 | between_raw | 851 | 14 | 13 | 122 |
| F1_low_between_M10_R5 | within | 755 | 44 | 156 | 45 |
| F1_low_between_M10_R5 | between_raw | 669 | 313 | 18 | 0 |
| F1_low_between_M30_R20 | within | 932 | 23 | 40 | 5 |
| F1_low_between_M30_R20 | between_raw | 507 | 371 | 122 | 0 |
| F5_beta22_M10_R5 | within | 714 | 228 | 52 | 6 |
| F5_beta22_M10_R5 | between_raw | 763 | 224 | 6 | 7 |
| F5_beta22_M30_R20 | within | 754 | 164 | 77 | 5 |
| F5_beta22_M30_R20 | between_raw | 811 | 143 | 38 | 8 |

## 4. Interpretation

1. **Within:** percentile misses are predominantly on the lower side in all eight cells. The percentile interval centre is below the point estimate in all eight cells. The basic interval improves coverage in six cells, but worsens it in both F5 cells. It does not provide a general solution.
2. **Between raw:** the basic interval worsens coverage in all eight cells. In F1 low-between, the percentile interval centre is materially above the point estimate and the basic reflection moves the interval to the opposite side, producing a large increase in lower-side misses. F5 shows the same deterioration despite small mean point-estimator errors.
3. **Point-estimator error:** mean errors are generally small relative to the observed coverage failures, while medians can differ from means, notably in F1 high-between M10/R5. The signed error summaries alone do not explain interval calibration.
4. **Centre displacement:** the systematic negative within displacement and mostly positive between displacement indicate that the percentile distributions are not centred symmetrically around their point estimates. This is descriptive evidence of asymmetry/displacement, not proof of its cause.

## 5. Disposition and limits

- The diagnostic is **COMPLETE** for the four pre-specified descriptive questions.
- It uses only the existing Tier A artifact; no datasets, bootstrap draws, or simulations were generated.
- It does not establish a causal explanation for miscoverage, validate the basic interval, or select a replacement method.
- Percentile 1.2 remains the historical reference and Tier A remains **NOT VALIDATED** globally.
- Method 1.2, protocol v002, estimands, fixtures, seeds, and workflows remain unchanged.
- Tier B and scientific C10-S execution remain unauthorized and unexecuted.

**Next operation:** review this diagnostic and decide whether the evidence is sufficient to formulate a narrowly scoped mathematical design question about the within and between interval construction. Do not implement or execute a new method at this stage.
