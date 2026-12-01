# C10-S theta_A — Final execution-result audit 001

**Status:** AUDITED — PASS WITH BOUNDED SYNTHETIC SCOPE  
**Date:** 2026-12-01  
**Working branch:** `research/c10-s-consolidation-draft`  
**Canonical scientific decisions:** `DEC-C10-S-THETAA-REF-001` and `DEC-C10-S-THETAA-EXEC-001`  
**Audit mode:** AUTHOR_SELF_REVIEW / ASSISTED / NOT_INDEPENDENT  
**Purpose:** classify the completed primary execution, primary audit and deterministic aggregation replay as one execution-result record. This record does not amend scientific design, acceptance criteria, canonical claims or execution authorization.

## 1. Audit conclusion

**Final execution-result classification: PASS**, limited to the exact `BOUNDED_SYNTHETIC_REFERENCE_CASE`.

The primary result package contains the complete 10,000-assignment frozen bank identity set. The independent primary integrity/criteria audit passed. The production aggregation path was re-run over the same six immutable partition artifacts without executing assignments, and all three declared deterministic outputs matched the original package byte-for-byte. The research workflow completed successfully and published its audit evidence.

This conclusion is a computational and confirmatory result for the five pre-specified synthetic scenarios and two fixed worlds. It is not closure of the general C10 causal `ΔT_acc → ΔV` claim, nor evidence about material systems, transportability, general Value, AB-06/07, or a population of worlds.

## 2. Governing frozen scope

The audit applies only to the scope and rules already accepted in:
- `00_GOVERNANCE/SIP/DEC-C10-S-THETAA-REF-001_BOUNDED_REFERENCE_DGP.md`;
- `00_GOVERNANCE/decisions/DEC-C10-S-THETAA-EXEC-001.md`;
- `00_GOVERNANCE/decisions/DEC-C10-S-THETAA-DISPATCH-RECON-001.md`.

Frozen design:
- Five scenarios: positive (+0.5), null (0), negative (−0.5), alternative-common direct-policy truth zero, and structural target-support non-identification.
- N=738 per scenario/world; M=2 fixed synthetic worlds; R=1,000 assignment replicates per world; 10,000 total frozen assignment identities.
- Estimand `THETA_A_QX_GA_RCOMMON_VCONT`; outcome `B1_SCALAR_VCONT`; primary observation `IDEAL_PERFECT_COMPLETE`.
- M=2 is a named finite fixed set, not a sample from a population of worlds. No inferential generalization between worlds is made.
- The frozen bank, scenarios, estimand, DGP, estimator, denominators, thresholds and acceptance criteria were not changed.

## 3. Execution and evidence identities

### 3.1 Original scientific execution and result package

- Final aggregated package source Run: `46513791307`.
- Original result-package artifact: `15425857834`.
- Original result-package SHA-256 (recorded in the execution history): `64d6068f652bf7615303c2f97e8cca7b64c0bb9417713171534fce412f57ed51`.
- Frozen evaluation seed-bank artifact: `15341979150`.
- Frozen bank payload SHA-256: `c40f10f5e4585db86d662bd52ce12562643a7cffb04023ec4f671db520783ab6`.
- Six partition archives retrieved by the replay workflow: `15420069385`, `15422235931`, `15413271926`, `15409674806`, `15412695202`, and `15425857749`. Their archive checksum verification passed in the replay run.

### 3.2 Validated replay workflow

- Technical validation Run: `46540934959`, conclusion `success`.
- Replay workflow commit: `17bb0037699914b9db508ff74aa6363b54a9c90b`.
- Replay Run: `46541553368`, conclusion `success`.
- Replay branch: `research/c10-s-consolidation-draft`.
- Replay artifact ID: `15436676991`.
- Replay artifact SHA-256: `8393ccddcf60cce6e3a942187d24839d3c1d3b143f68a853cc10625516e0afad`.
- Replay workflow URL: https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/46541553368

## 4. Primary audit findings

The Run `46541553368` primary-audit step passed the following assertions against the frozen bank and original result package:

| Check | Observed result |
|---|---:|
| Frozen bank rows | 10,000 |
| Unique frozen bank identities | 10,000 |
| Result records | 10,000 |
| Unique result assignment keys | 10,000 |
| Missing or extra assignment keys | 0 |
| Scenario-world cells | 10 |
| Records per scenario-world cell | 1,000 |
| Bank payload hash | Exact match |
| Execution source commit | Exact match to `75e7864898908110622712610e42427129a48d80` |
| Decision binding and scope | Exact match to `DEC-C10-S-THETAA-REF-001` / `BOUNDED_SYNTHETIC_REFERENCE_CASE` |
| Runner implementation identity | Exact expected blob identity |
| General causal Value claim flag | Explicitly false |

All ten scenario-world cells passed their pre-specified decision rule:
- positive: lower confidence bound above zero in at least 95% of valid replicates;
- negative: upper confidence bound below zero in at least 95%;
- null and alternative-common: false directional attribution no greater than 5%;
- structurally non-identified: correct abstention with `TARGET_HISTORY_OUTSIDE_SOURCE_SUPPORT` in 100%.

Three `POINT_RECOVERY_FAILED` cases remain in descriptive diagnostics. They are disclosed as a diagnostic limitation; they are not a confirmatory acceptance criterion and were not used to alter the pre-specified rules.

## 5. Deterministic replay findings

The replay invoked the production `aggregate_confirmatory_partitions` path over the same six immutable partition artifacts. It did not execute any assignment. Six base-world bundle materializations were reported, and the reconstructed package contained 10,000 replicate records.

The replay workflow additionally verified:
- the replay output directory was absent before the runner created it;
- the original and replay manifests declared exactly the same deterministic-output roster;
- the stable scientific/design/provenance fields in both manifests matched;
- every declared deterministic output was compared;
- original and replay SHA-256 values each matched the expected manifest hash.

| Deterministic output | SHA-256 | Result |
|---|---|---|
| `confirmatory_decisions.json` | `99cc56afe591404933bfa6351b33844010bdca058f8dd9fd0e31abe875d60923` | BYTE-FOR-BYTE IDENTICAL |
| `descriptive_summaries.json` | `f89193c5ac9bd76ef066ee2ec4d9d0f28625725d1bb275e97d31be18724f4d34` | BYTE-FOR-BYTE IDENTICAL |
| `replicate_records.jsonl` | `86721dd868add24b4e7799fe50e412e503453d572a7db4249e232e91e2e0ed74` | BYTE-FOR-BYTE IDENTICAL |

The job log explicitly reports: `PASS: all deterministic outputs match byte-for-byte across original aggregation and replay.`

## 6. Integrity, provenance and residual limitations

- The six source partition archives and the frozen bank/original package were retrieved by pinned artifact IDs; archive checksum verification passed.
- Original artifacts were used read-only. No bank, partition, original result package, runner or scientific criterion was modified by the replay.
- No new confirmatory assignments were executed during technical validation or replay.
- The replay evidence artifact retains `primary-audit-report.json` and the reconstructed `result_manifest.json`; the replay's three deterministic output files were compared in the runner workspace and their hashes recorded, but the workflow did not publish a second copy of the full replay output package as an artifact.
- The three descriptive `POINT_RECOVERY_FAILED` cases remain visible and should accompany any report of the result.
- The audit is an assisted author self-review, not an independent human audit. No independent reviewer status is claimed.

## 7. Final classification and non-claims

**Primary execution + primary audit + deterministic replay: PASS.**

The bounded synthetic confirmation demonstrates that, under the exact five named DGP scenarios and two fixed synthetic worlds, the pre-specified procedure met the registered directional-recovery, false-attribution and structural-abstention criteria. The result is conditional on the accepted synthetic stipulations, including D2/C_dep point-mass boundary conditions and ideal complete S3 observation.

It does not establish:
- a general causal relationship between accessibility and Value (`ΔT_acc → ΔV`);
- empirical or material-system validity, calibration or transportability;
- closure of AB-06/07;
- a general Value claim or inference beyond the two fixed worlds;
- inferential Type-I error or power, which remain `NOT_DEFINED_NO_TEST_PROCEDURE`.

This record classifies the execution result only. It does not update `STATUS.md`, RMA, Evidence→Claim Matrix, RMA traceability, C09, the scientific Core, or any general claim status. Any canonical promotion or broader scientific claim requires its own applicable governance route and explicit authorization.
