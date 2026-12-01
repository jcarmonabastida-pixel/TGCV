# C10-S — Nested M/R bootstrap interval comparison protocol

**ID:** C10S-NESTED-MR-INTERVAL-COMPARISON-001  
**Version:** 001  
**Date:** 2026-11-29  
**Status:** DESIGN_DRAFT / NOT_APPROVED_FOR_EXECUTION  
**Parent:** `C10_S_NESTED_MR_BOOTSTRAP_NUMERICAL_VALIDATION_PROTOCOL_DRAFT_001.md`, version 002  
**Method reference:** `TGCV_NESTED_MR_BOOTSTRAP` version 1.2  
**Scope:** post-hoc comparison of the existing 95% percentile component intervals with 95% basic intervals, using the already-produced Tier A dataset records.

## 1. Purpose and boundary

Determine whether changing only the interval construction improves the coverage of the within and raw-between component intervals.

This protocol does not change the estimator, bootstrap law, point estimates, fixture generator, seed schedule, or method 1.2. It does not repeat the Tier A simulation or generate new bootstrap samples. It does not validate Tier B, the C10-S scientific experiment, causal recovery, or any Value claim.

Protocol v002 remains frozen and its original result remains **NOT VALIDATED**. This document defines a separate, bounded comparison; it does not replace v002 or retroactively upgrade its result.

## 2. Existing evidence to reuse

Use the eight Tier A cells and their existing 1,000 dataset records per cell (8,000 records total), from the integrity-verified Tier A artifact.

The required fields already present in each record are:
- cell identity, M, R and replicate index;
- dataset and bootstrap seeds;
- analytical within and between truths;
- point estimates `estimate_within` and `estimate_between_raw`;
- existing 95% percentile endpoints in `intervals_95.within_ms` and `intervals_95.between_raw`;
- original run identity, code commit and protocol hash.

Before comparison, verify the artifact ZIP digest, all internal manifest hashes, exactly 8,000 records, 1,000 records per cell, unique expected replicate indices, and the original Tier A K/B and protocol-v002 identities. If any check fails, stop; do not reconstruct or regenerate missing records.

## 3. The only interval change

For each dataset and component, retain the original point estimate and percentile interval `[L, U]`. Derive the basic interval by reflecting the percentile endpoints around the point estimate `theta_hat`:

`[2 × theta_hat − U, 2 × theta_hat − L]`.

Apply this separately to:
- within: `estimate_within` and `intervals_95.within_ms`;
- raw between: `estimate_between_raw` and `intervals_95.between_raw`.

No endpoint is truncated at zero. In particular, negative raw-between values and negative basic-interval endpoints must be retained. No positive-only conditioning, selective removal, winsorisation, or scale adjustment is permitted.

The transformation uses the recorded percentile endpoints; it does not require the individual bootstrap draws. It is a comparison of interval construction only. It does not correct or validate the underlying bootstrap resampling law.

## 4. Comparison and reporting

For each of the eight cells and each component, report percentile and basic intervals side by side:

1. empirical coverage against the existing analytical truth;
2. 95% Wilson interval for coverage;
3. count of intervals containing the truth;
4. count of intervals with endpoints outside the nonnegative region, reported descriptively and never treated as a reason to truncate;
5. paired dataset-level change in coverage (basic minus percentile).

The interval width is mathematically identical for percentile and basic intervals because both endpoints are reflected around the same point estimate. Report width once as an integrity check, not as a comparative performance measure. Any non-zero paired width difference indicates a calculation or data error.

Use the existing v002 coverage rule unchanged: coverage in [0.93, 0.97] and the 95% Wilson interval contains 0.95. Adjudicate every cell/component separately. Do not average across cells or components.

The ZIP artifact locator and workflow-run/artifact identity must be bound in the audit record before analysis. The current research branch tree contains the protocol and harness source but no Tier A result ZIP or 8,000-record dataset file. The previously reported SHA-256 and manifest checks are not a substitute for locating and retrieving the actual artifact. If the artifact cannot be retrieved from its original GitHub Actions run or supplied through an authorized project file, classify the comparison as NOT EVALUABLE; do not reconstruct the records.

Point-estimate bias and RMSE are unchanged by construction; report them once from the original records as context, not as evidence that one interval is superior.

The projected MCSE interval and its availability/abstention rule are out of scope for this interval comparison. Preserve and report their original v002 results separately; do not derive a basic MCSE interval or alter the rule that any negative raw-between bootstrap draw triggers abstention.

## 5. Interpretation and decision rule

The comparison answers one narrow question: does the basic interval, derived from the same existing percentile endpoints and point estimates, meet the frozen coverage criterion in cells where the percentile interval did not, without concealing failures in other cells?

- If the basic interval meets the criterion in every applicable Tier A cell/component, it may be proposed as a candidate interval construction for a separately reviewed method version. This is not universal validation and does not change the v002 result.
- If any applicable cell/component fails, classify the basic-interval comparison as **NOT VALIDATED** for the complete Tier A scope. Report cell-level results; do not select only favourable cells.
- If artifact integrity or required fields cannot be verified, classify the comparison as **NOT EVALUABLE**.

A coverage improvement alone does not establish that the nested bootstrap law is correctly centred or otherwise valid. Any remaining failure requires a separate methodological review before changing the resampling law.

## 6. Scope exclusions and authorization

- Tier A is not rerun; no datasets or bootstrap replicates are generated.
- Tier B is excluded and remains unauthorized.
- No code, fixtures, seed schedules, workflows, v002 protocol or historical Tier A artifact is modified.
- No C10-S scientific execution or causal/value analysis is authorized.
- This draft does not itself authorize even the post-hoc comparison audit. A separate explicit authorization is required before producing or publishing its comparative result.

**Disposition:** DESIGN_DRAFT / NOT_EXECUTED / NO_METHOD_CHANGE.  
**Next gate:** bind and retrieve the original Tier A ZIP artifact, complete a read-only integrity preflight, then obtain explicit authorization for the deterministic post-hoc audit of the existing records only.
