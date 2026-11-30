# DEC-C10-S-THETAA-EXEC-001 — Authorization for bounded continuation of the C10-S theta_A confirmation

**Decision ID:** DEC-C10-S-THETAA-EXEC-001  
**Date:** 2026-11-30  
**Canonical branch:** `main`  
**Status:** ACCEPTED — BOUNDED EXECUTION AUTHORIZATION, SUBJECT TO OPERATIONAL PRECONDITIONS  
**Decision authority:** Explicit user approval in the TGCV coordination session on 2026-11-30 to prepare and register a specific authorization for the remaining C10-S confirmatory assignments.  
**Related design decision:** `DEC-C10-S-THETAA-REF-001`  
**Authorized scope label:** `BOUNDED_SYNTHETIC_REFERENCE_CASE`

## 1. Decision

Authorize continuation of the already frozen five-scenario C10-S theta_A confirmatory experiment, limited to the **6,650 assignment records not present in the six audited historical checkpoint prefixes**.

This decision does not authorize restarting the 10,000-assignment experiment from zero. The 3,350 previously committed and audited records are immutable historical execution evidence and must be retained, not recalculated, overwritten, or counted twice.

The authorization is specific to the exact design and bounded synthetic reference DGP accepted by `DEC-C10-S-THETAA-REF-001`. It does not expand that decision's scope or close AB-06/07.

## 2. Frozen experiment identity

The following are unchanged and binding:

- Five scenarios: `THETA_A_POSITIVE_V1`, `THETA_A_NULL_V1`, `THETA_A_NEGATIVE_V1`, `THETA_A_ALTERNATIVE_COMMON_V1`, and `THETA_A_TARGET_SUPPORT_NONIDENTIFIED_V1`.
- N=738 per scenario/world; M=2 fixed synthetic worlds; R=1,000 assignment replicates per world.
- Total frozen bank: 10,000 assignment identities.
- Estimand: `THETA_A_QX_GA_RCOMMON_VCONT`.
- Outcome: `B1_SCALAR_VCONT`.
- Primary observation: `IDEAL_PERFECT_COMPLETE`.
- Existing DGP, estimator, denominator, thresholds, acceptance criteria, seed identities and interpretation limits.
- No recalibration, regeneration, replacement, reordering or alteration of the frozen seed bank.

## 3. Historical work to preserve

The six checkpoint artifacts below were produced by cancelled Run `46406849827`, on branch `research/c10-s-consolidation-draft`, source commit `d16f4255a57393f75319b1e51b39a853cfaf24a3`. They were independently audited in technical validation Run `46463535994`, against the corrected recovery implementation at commit `785913f349f2ef0ae5edff82624baf233a93611e`.

| Partition | Artifact ID | Committed records | Remaining |
|---|---:|---:|---:|
| Negative / world 0 | 15384083591 | 425 | 575 |
| Negative / world 1 | 15385265384 | 625 | 375 |
| Null / world 0 | 15384559263 | 450 | 550 |
| Null / world 1 | 15384863438 | 575 | 425 |
| Interaction / world 0 | 15386000577 | 650 | 2,350 |
| Interaction / world 1 | 15384959020 | 625 | 2,375 |
| **Total** | **6 artifacts** | **3,350** | **6,650** |

The six artifact archive digests recorded by GitHub Actions for Run `46406849827` are:

- `15384083591`: `sha256:ed8d2aca35a652237329dba3f94da7f036fd4fbdb69b9c62e681101be01bc9eb`
- `15385265384`: `sha256:a1e6b52c24262f8201ec41f128c0dc3c0e224d15747edcafe8ed608af3747f8d`
- `15384559263`: `sha256:70dd0e778c9f0374153bb75e5db231d0b569ca11499450d5491add13b601632f`
- `15384863438`: `sha256:e139dc5588179c955aad7289400ce1b038649f6695014136e14eb3da79fc2873`
- `15386000577`: `sha256:3e09abfc99ec1e767259e9b68c00dd67dce6d14ec366b4aab0c057c8b890f5dc`
- `15384959020`: `sha256:14479a8bd5f547ff0dd706d87f3285fd2e397f3a25eae26f959cd81deee3bb7f`

The independent checkpoint audit is recorded in artifact `15399462860` from Run `46463535994`. Its PASS establishes preservation and identity of the six committed prefixes; it does not itself execute or authorize the remaining assignments.

## 4. Frozen seed bank and executable identities

The frozen seed bank remains:

- Artifact ID: `15341979150`
- Source Run: `46342504124`
- ZIP SHA-256: `1daf5eb622c04b623f3869b71d118fe423091a5b6b50706554e2fc2bdc00aa8f`
- Manifest SHA-256: `d628cfe31f6aa822dedc558dc7ad274dc5d53697ef09ec574a8265844aa7ccc1`
- Payload SHA-256: `c40f10f5e4585db86d662bd52ce12562643a7cffb04023ec4f671db520783ab6`
- Rows: 10,000.

The technical-validation source commit is `785913f349f2ef0ae5edff82624baf233a93611e`. The bound confirmatory runner remains `theta_a_confirmatory_runner.py`, commit `1e904787bf0d2766e13d42ab2fae69bfc0aa8c41`, Git blob `78e4f1d64983af48f45a9af929a9919317e5a187`. The decision-binding sidecar and the six historical manifests preserve their respective historical provenance; this authorization does not rewrite either.

## 5. Mandatory operational preconditions before dispatch

This authorization is **not permission to dispatch the currently registered workflow unchanged**.

The current execution workflow already has basic `resume_from_run_id` → artifact-download → `--resume-dir` plumbing. However, the original path selects checkpoints by artifact name rather than the six pinned artifact IDs and archive digests; it also lacks a mandatory execution-time read-only reconciliation of all 3,350 committed and 6,650 pending identities. In addition, the runner's v1 recovery path must compare the stable scientific identity while preserving the historical runner/sidecar provenance, rather than requiring historical implementation identity to equal the current one. The bounded implementation authorized below closes these gaps; until it is validated, a dispatch remains prohibited.

Before any scientific dispatch, all of the following must be implemented on the research branch and pass a separate technical validation. The present decision does not itself authorize that implementation; a narrowly scoped technical implementation authorization must be obtained first:

1. Retrieve the six exact artifacts listed in §3 from Run `46406849827` using their pinned IDs and verify their archive digests.
2. Materialize each artifact into the correct partition resume directory without modifying its bytes or committed prefix.
3. Pass the corresponding resume directory to the runner for each of the six matrix partitions.
4. Demonstrate, using a non-confirmatory/read-only resume test, that each partition skips exactly its committed prefix and schedules only its listed remainder.
5. Demonstrate exact identity matching for bank, decision, scientific design, partition, source provenance and checkpoint chain; fail closed on missing, duplicate, malformed, or mismatched artifacts.
6. Demonstrate that the combined execution plan contains exactly 6,650 new assignment identities, zero repeats, and zero omitted identities relative to the frozen bank.
7. Demonstrate that aggregation consumes both the six historical prefixes and the six resumed suffixes, producing exactly 10,000 unique bank identities.
8. Preserve the existing six historical artifacts immutably. Any new outputs must be separately named and attributable to the new run.
9. Record the exact research-branch commit and workflow blob used for the validated resume implementation in the pre-dispatch audit.

If any precondition fails, the workflow must stop before executing any assignment. Do not work around a failed condition by running the full bank, generating a replacement bank, or weakening identity checks.

## 6. Execution controls

Once §5 is fully satisfied and the read-only pre-dispatch audit records PASS:

- The bounded continuation may be dispatched on `research/c10-s-consolidation-draft` only.
- The explicit GitHub Actions boolean `confirm_scientific_execution=true` must be selected for that dispatch.
- The resume source must be Run `46406849827`, with the six artifact IDs in §3 pinned; a run ID alone is not sufficient identity.
- Maximum partition concurrency remains six; no additional parallelism or altered partitioning is authorized.
- Each assignment identity may be executed at most once.
- Primary execution, independent audit, replay gate, final execution-result audit and scientific closure must follow the canonical Technical Execution Workflow.
- No result-dependent changes to the protocol, estimator, thresholds, denominators, DGP or acceptance criteria are permitted.

## 7. Explicit exclusions

This decision does not authorize:

- execution of any of the 3,350 already committed assignments again;
- execution of a new or replacement 10,000-row bank;
- changes to N, M, R, scenarios, estimand, DGP, seed bank, observation design, estimator, denominators or acceptance criteria;
- material-system experiments, AB-06/07 closure, empirical calibration, transportability, general Value claims, or a general causal claim `ΔT_acc → ΔV`;
- changes to the canonical scientific core, RMA, Evidence→Claim Matrix, RMA traceability, C09 status or `STATUS.md` claim status;
- scientific interpretation beyond the exact bounded synthetic reference case.

## 8. Authorization flags

```text
design_change_authorized=false
implementation_change_authorized=true  # user explicitly approved the bounded resume integration on 2026-11-30
seed_bank_regeneration_authorized=false
historical_checkpoint_mutation_authorized=false
scientific_execution_authorized=true    # only the 6,650 uncommitted identities, after §5 PASS
full_bank_restart_authorized=false
general_material_system_claim_authorized=false
general_delta_t_acc_to_delta_v_claim_authorized=false
```

The implementation permission in this decision is limited to the technical resume integration described in §5. It does not permit changes to scientific definitions or experiment semantics.

## 9. Required reporting

The final execution record must report, separately:

- the 3,350 historical committed records and their preserved provenance;
- the 6,650 newly executed records and their new provenance;
- the exact 10,000-identity reconciliation against the frozen bank;
- primary and replay integrity results;
- each scenario's pre-specified decision outcome, including structural abstention;
- residual limitations and the bounded interpretation in `DEC-C10-S-THETAA-REF-001`.

A computational PASS must not be represented as empirical material-system evidence or as closure of the general C10 `ΔT_acc → ΔV` claim.
