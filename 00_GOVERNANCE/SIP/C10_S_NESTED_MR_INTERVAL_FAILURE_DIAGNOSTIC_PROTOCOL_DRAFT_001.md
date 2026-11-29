# C10-S — Tier A interval failure diagnostic protocol

**ID:** C10S-NESTED-MR-INTERVAL-DIAGNOSTIC-001  
**Version:** 001  
**Date:** 2026-11-29  
**Status:** DESIGN_DRAFT / NOT_APPROVED_FOR_EXECUTION  
**Inputs:** Existing Tier A artifact ID `15246882314`; audit `C10S_NESTED_MR_INTERVAL_COMPARISON_AUDIT_001`.  
**Purpose:** Explain the direction of interval misses and the relationship between estimator error and percentile-interval asymmetry.

## 1. Why this diagnostic

The completed comparison shows that reflecting percentile intervals around the point estimate does not solve coverage. The basic interval improves some within cells but reduces raw-between coverage in all eight cells. This diagnostic asks whether the pattern is associated with:
- predominantly lower-tail or upper-tail misses;
- displacement of the percentile interval centre from the point estimate;
- the direction and size of the point-estimate error.

These are descriptive diagnostics of the existing records, not a new method or a causal explanation.

## 2. Scope and inputs

Use only the original 8,000 Tier A JSONL records from Artifact ID `15246882314`, after confirming its previously recorded SHA-256 and manifest integrity. Retain all eight cells, all 1,000 records per cell, and both components (`within`, `between_raw`).

Required existing fields:
- analytical truth;
- point estimate;
- percentile lower and upper endpoints.

Do not generate datasets, bootstrap draws, simulations, or new seeds. Do not use Tier B or any C10-S scientific Generator, Analyzer or Evaluator.

## 3. Minimal diagnostics

For each cell and component, report:

1. **Miss direction:** count and percentage of intervals whose upper endpoint is below the truth (lower-side miss), whose lower endpoint is above the truth (upper-side miss), and which cover the truth. Report this for percentile and basic intervals.
2. **Point-estimate error:** signed difference between estimate and analytical truth; summarize mean and median, without treating either as a standalone validity test.
3. **Percentile-centre displacement:** midpoint of the percentile interval minus the point estimate; summarize median and interquartile range.
4. **Paired transitions:** counts for percentile-only coverage, basic-only coverage, both, and neither.

Do not add formal regression, hypothesis testing, distribution fitting, new confidence intervals, or an expanded family of metrics. Keep F1 and F5 visible separately; do not aggregate away cell-level failures.

## 4. Interpretation limits

The diagnostics may indicate whether the basic-interval deterioration is associated with directional misses or interval-centre asymmetry. They cannot, by themselves, establish the exact cause of bootstrap miscalibration or validate a replacement interval.

In particular:
- negative `between_raw` estimates are retained;
- no truncation or positive-only filtering is permitted;
- no method, estimator, resampling law, acceptance threshold, or protocol v002 is changed;
- percentile v1.2 remains the historical reference and Tier A remains **NOT VALIDATED**.

## 5. Execution boundary

This document is a design only. It does not authorize the post-hoc diagnostic. A separate explicit authorization is required before computing and recording its results.

**Disposition:** DESIGN_DRAFT / NOT_EXECUTED / NO_METHOD_CHANGE.
