# C10-S — Accessibility-to-VCONT Synthetic Experiment Protocol Draft 001

**Status:** SCIENTIFIC DESIGN DRAFT — NOT APPROVED / NOT FROZEN / NOT IMPLEMENTED AS A NEW EXPERIMENT / NOT EXECUTED  
**Date:** 2026-12-01  
**Research branch:** `research/c10-s-accessibility-value-prototype`  
**Validated software baseline:** code commit `42bdcecae11bedc40973fc175c6a3bd763bc7e91`  
**Latest branch context at drafting:** `e9c721e5ced1e8e486ec20b0cbba1281c525cb4d`  
**Technical software validation:** 370 tests PASS in primary and clean replay, Run `46555973242`  
**Scientific execution:** NOT AUTHORIZED  
**Confirmatory execution:** NOT AUTHORIZED  
**Main write / claim promotion:** NOT AUTHORIZED

## 1. Purpose and decision requested

This draft specifies the next scientific design gate after completion of the Accessibility Evidence Bundle and Accessibility-to-VCONT Bridge.

The question is narrow:

> Within explicitly named synthetic DGPs, does a specified policy-induced change in the accessible transformation set, under a fixed common regime and a declared structural mapping, produce a corresponding causal contrast in B1 scalar VCONT through the linked potential Reach/trajectory path?

This is a synthetic identification experiment. It is not a real-world empirical study, not a population-of-worlds study, not a general Value test, and not a closure of C10.

This document is a proposal for scientific-design review. It does not authorize implementation changes, DGP generation, assignment execution, workflow dispatch, or confirmatory use of any seed bank.

## 2. Canonical and historical boundary

### 2.1 Canonical main state recovered

The current canonical main state declares:
- RMA v3.38;
- Evidence→Claim Matrix v1.47;
- RMA traceability v3.38;
- C09: PASS — bounded empirical causal support;
- C10 `ΔT_acc → ΔV`: OPEN.

The canonical RMA preserves the distinction between accessibility, Reach/trajectory, outcome and Value. Outcome is not Value without a separate construction/validation argument. The general C10 link remains open.

### 2.2 Existing C10-S theta_A authorization is not transferable

The accepted `DEC-C10-S-THETAA-EXEC-001` authorizes only the already frozen theta_A continuation of 6,650 pending identities under its exact seed bank, DGP, estimator, N/M/R, five scenarios, acceptance criteria and dispatch preconditions. It does not authorize this changed accessibility-attribution question.

The 10,000-identity theta_A bank, the 3,350 historical committed records, and the 6,650 pending identities are excluded from this protocol. None may be rerun, relabelled, or treated as the roster for the new estimand.

### 2.3 Reuse-before-recreation

Reuse the technically validated:
- g_A structural-potential generation and declared mapping;
- Accessibility Evidence Bundle;
- Reach and potential trajectory objects;
- evaluator-only B1 VCONT potential truth;
- per-history q_X weighting and exact common-R linkage;
- fail-closed causal bridge;
- identity/hash, source-closure, primary/replay technical-validation machinery.

Do not rebuild the two cohorts, regenerate historical theta_A records, or change the frozen theta_A estimator/DGP to make it answer this new question.

## 3. Estimand and causal interpretation

### 3.1 Numerical estimand retained

The current bridge reuses the bounded policy contrast:

`theta_A(q_X) = E_{q_X}[V_cont^{g_A1}(h,R_common) - V_cont^{g_A0}(h,R_common)]`

where:
- `g_A1` and `g_A0` are the exact specified feasible policies;
- `q_X` is the declared common distribution over eligible baseline histories;
- `R_common` is the exact common regime;
- `V_cont` is the B1 scalar outcome under the declared horizon and outcome rule.

The estimate is a contrast of policy-specific potential outcomes, not a selected-versus-unselected or completed-versus-uncompleted comparison.

### 3.2 What the positive bridge classification can mean

A positive bridge classification may support only this bounded interpretation:

> In the named synthetic DGP, the specified g_A policy contrast changes the declared accessible transformation set and its linked potential trajectory on the same histories, and produces the observed q_X-weighted B1 VCONT contrast under the fixed common regime, with the declared mapping-specificity and alternative-path controls satisfied.

The treatment contrast remains the specified g_A policy pair. The bridge does **not** identify an abstract intervention on all possible `T_acc` objects independently of that policy/mapping. It does not identify a natural indirect effect, controlled direct effect, mediated proportion, or additive decomposition of total/direct/indirect effects.

This wording is binding for any subsequent report unless a separate design explicitly identifies a different estimand.

### 3.3 Identification conditions

The positive accessibility-specific interpretation requires, jointly:
1. a versioned structural mapping from the policy contrast to declared U/TRANSFORMATION predicates;
2. a demonstrated policy-induced `ΔT_acc` on complete structural snapshots, independent of VCONT and realized execution;
3. fixed non-mapped policy-vector coordinates and exact common baseline/history regime;
4. linked Reach and potential-trajectory changes;
5. exact same-history linkage between structural change, trajectory change and VCONT contribution;
6. exact history/vector/common-R/world/DGP/unit identity joins;
7. no declared unblocked direct g_A-to-EventHistory/VCONT path in the positive DGP;
8. exact q_X support, mass, weighting, EventHistory-manifest and potential-outcome truth reconciliation;
9. no conditioning on post-policy selection, initiation, completion or observed success.

The absence of a direct path is a stipulated property of the named DGP and its inspected functional rules, not a universal proof about arbitrary systems.

## 4. Proposed scenario set

The experiment should use a deliberately small set of scientifically distinct DGP classes. Each scenario must be defined and frozen before any confirmatory roster is generated.

| ID | Scenario | Required DGP truth | Required bridge behaviour |
|---|---|---|---|
| P1 | Positive accessibility-mediated effect | g_A changes mapped accessibility; linked trajectory changes; B1 VCONT contrast is positive; no direct alternative path | Identify the bounded positive policy/accessibility-path effect |
| N1 | Mechanism-present null | g_A changes mapped accessibility and linked trajectory, but the B1 VCONT contrast is exactly null by an ex-ante outcome rule | Classify null; do not infer effect merely from first-stage/trajectory changes |
| A1 | Adverse accessibility-mediated effect | g_A changes mapped accessibility and linked trajectory; B1 VCONT contrast is negative; no direct alternative path | Preserve the negative sign; do not relabel as positive because accessibility expanded |
| D1 | Direct/alternative pathway | A g_A-related functional path affects EventHistory/VCONT outside the declared accessibility mapping, or the mapping cannot isolate it | Abstain: `NOT_IDENTIFIED_OR_MAPPING_NOT_SPECIFIC` |
| M1 | Mapping-null / no accessibility first stage | Policy vectors differ but the declared mapping yields no supported `ΔT_acc` | Abstain from accessibility-specific attribution; report policy contrast separately if defined |
| S1 | Target-support failure | Target histories or policy-vector/common-R combinations fall outside the admissible source support | Abstain with exact support-failure reason |

### 4.1 Critical requirement for N1

The existing mechanism-present null test is a development-only software fixture derived from the positive fixture with a compensating trajectory rule. It is not yet an accepted scientific DGP.

N1 must be a separately specified DGP whose null is structural and ex-ante. Prefer a B1 outcome rule that is insensitive to the particular changed trajectory feature while retaining the accessibility and trajectory first stages. Do not construct the null by inspecting a result and then tuning a compensating parameter to force `theta_A=0`.

N1 must establish exact zero truth by construction and separately test finite-sample false-positive behaviour under the chosen estimator.

### 4.2 A1 adverse case

The adverse DGP must encode the negative consequence through an explicit downstream trajectory/outcome mechanism while preserving the same accessibility mapping and excluding a direct g_A bypass. It must not be a sign-flipped output or post-hoc relabelling of P1.

### 4.3 Deferred scenario

A heterogeneous-effect/cancellation scenario may be added later if the first design shows that an aggregate null could conceal materially opposed history-specific effects. It is not required for the minimum experiment and must not be added without documenting the additional inferential question.

## 5. Worlds, histories and target population

1. Define the finite target history population and `q_X` before generating assignments.
2. Keep the same baseline state, feasible policy support, common-R regime, horizon, B1 outcome definition and observation stipulation within each scenario's g_A contrast.
3. Treat each named synthetic world as a fixed DGP instance. Do not interpret a small number of worlds as a random sample from a population of worlds.
4. The existing two fixed worlds may be reused only if a source-level compatibility audit proves that the new scenario semantics do not alter their frozen identities. Otherwise create separately versioned DGP/world identities on the research branch.
5. Freeze the history roster and all policy/vector/common-R support before confirmatory assignment identities are generated.
6. No cross-world pooling may conceal a scenario-specific failure. Report each world/scenario cell separately before any aggregate summary.

## 6. Primary and supporting outcomes

### Primary outcome
- B1 scalar `V_cont` under the exact frozen outcome rule and horizon.

### Required mechanism/support outputs
- per-history structural `T_acc` signatures and `ΔT_acc` records;
- additions/removals/modifications and unknown/incomplete status;
- Reach potential signatures;
- potential trajectory signatures;
- per-history policy-specific VCONT values and contrasts;
- q_X masses and weighted aggregate;
- bridge classification and all fail-closed reason codes;
- direct-path and mapping-coordinate audit;
- exact world/DGP, policy, mapping, common-R, vector and EventHistory manifest identities.

Mechanism outputs are not adjusted away from the total policy contrast. They are used to verify the claimed path and expose heterogeneity.

## 7. Observation and missingness

The first synthetic experiment may retain the existing `IDEAL_PERFECT_COMPLETE` observation condition as an explicitly stipulated boundary condition, if the new DGP identity and protocol explicitly bind it.

This is not evidence that real-world accessibility, trajectory or VCONT can be measured perfectly. Imperfect measurement, missingness, censoring, partial observation and measurement-error sensitivity remain separate future work and must not be inferred from this experiment.

Unknown or incomplete structural state must remain unknown; it must never be silently converted to absence or zero.

## 8. Design calibration and sample/replication plan

No sample size, number of worlds, replicate count, seed, stopping rule or confirmatory threshold is approved by this draft.

A separate **non-confirmatory design-calibration gate** must:
1. implement the six scenario truth specifications above (or justify a smaller set);
2. establish exact finite-population truth for each scenario/world;
3. assess estimator bias, variance, interval coverage, sign error, false-positive rate under N1, false attribution under D1/M1/S1, and abstention sensitivity;
4. assess sensitivity to q_X weighting, history heterogeneity and finite support;
5. estimate runtime and resource use using the validated EP-02 technical workflow, with a target execution duration agreed before calibration;
6. select N/R and any number of fixed worlds from declared operating characteristics, not convenience or the previous theta_A roster;
7. freeze a new identity/seed roster only after the calibration report and design review pass.

The previous theta_A values N=738, M=2 and R=1,000 are historical design values for a different frozen experiment. They are reference information only and must not be copied into this protocol without fresh calibration.

## 9. Proposed acceptance framework

Before confirmatory execution, a separate decision must freeze numerical thresholds for:
- positive-effect bias and interval coverage in P1;
- exact-null calibration / false-positive rate in N1;
- negative-direction recovery in A1;
- false attribution rate and abstention behaviour in D1, M1 and S1;
- same-history linkage completeness;
- q_X weighting and common-R integrity;
- exact identity reconciliation and deterministic replay.

At minimum, the acceptance logic must require:
- P1: correct positive classification and recovery of the pre-specified sign/magnitude within calibrated tolerance;
- N1: no positive attribution beyond the pre-specified false-positive threshold;
- A1: correct negative direction, with no forced positive interpretation;
- D1/M1/S1: fail-closed abstention, never a positive accessibility-specific classification;
- every cell: exact history/world/DGP/common-R identity, complete denominator accounting, no duplicate/missing assignment identity, and replay agreement.

Numerical tolerances and statistical procedures remain OPEN until design calibration. They must be fixed before confirmatory data are inspected.

## 10. Execution architecture and audit

Reuse the existing technical infrastructure where compatible:
- frozen source closure and dependency lock;
- identity-bound assignment manifests;
- partitioned primary execution;
- immutable raw outputs and artifact digests;
- independent result audit;
- replay from a clean equivalent source materialization;
- exact primary/replay output comparison;
- final execution-result audit.

The new experiment must have a new protocol ID, DGP identities, assignment roster and artifact namespace. It must not write into, overwrite, or be aggregated with the theta_A historical checkpoint chain.

No workflow dispatch is permitted by this draft. A new execution workflow must fail closed unless its own explicit scientific-execution input is true and all preflight/identity gates pass.

## 11. Required gates before any scientific execution

| Gate | Required result | Current status |
|---|---|---|
| G0 — Software prototype | Evidence Bundle and Bridge technically validated | PASS |
| G1 — Semantic interpretation | Positive classification limited to specified g_A policy/accessibility path | PASS WITH SCOPE LIMITATION |
| G2 — Scenario DGP specification | P1/N1/A1/D1/M1/S1 fully defined and independently reviewed | OPEN |
| G3 — Finite truth and design calibration | Bias/power/coverage/false-attribution/runtime assessed | NOT STARTED |
| G4 — Sample/roster/acceptance freeze | New N/R, seeds, stopping and numeric thresholds frozen | NOT STARTED |
| G5 — Execution authorization | Separate accepted decision explicitly authorizes scientific execution and dispatch | NOT AUTHORIZED |
| G6 — Preflight and execution | Exact source/DGP/roster/workflow identities and all preconditions pass | NOT AUTHORIZED |
| G7 — Audit, replay and scientific closure | Primary/replay and interpretation independently reconciled | NOT STARTED |

Passing G0/G1 does not imply G2–G7.

## 12. Explicit exclusions

This draft does not:
- authorize scientific or confirmatory execution;
- authorize DGP/world generation or calibration runs;
- authorize reuse of the theta_A 10,000-identity bank or any of its pending/historical partitions;
- alter the accepted theta_A estimand, DGP, seed bank, N/M/R, criteria or historical records;
- establish a general effect of abstract `T_acc`;
- establish general TGCV Value, transportability, industrial validity, or a population-of-worlds result;
- close C10 `ΔT_acc → ΔV`;
- modify main, RMA, Evidence→Claim Matrix, RMA traceability, STATUS, TGCV Core, C09 or claim status.

## 13. Review questions requiring explicit disposition

1. Is the bounded policy-induced accessibility interpretation in §3.2 the intended scientific target, or is a separate intervention directly setting the structural accessibility object required?
2. Are P1/N1/A1/D1/M1/S1 sufficient as the minimum DGP family?
3. Should the existing two fixed worlds be retained, subject to identity compatibility, or should the new DGPs define new fixed worlds?
4. What target execution-time ceiling should govern design calibration and the eventual confirmatory run?
5. What operating characteristics and numeric thresholds should govern the confirmatory decision?

These questions must be resolved in a formal design review/Decision Record before G2 is frozen. No answer is inferred from this draft.

---

**Control flags**

`scientific_execution=false`  
`execution_authorized=false`  
`confirmatory_execution_authorized=false`  
`DGP_generation_authorized=false`  
`main_write_authorized=false`  
`claim_promotion_authorized=false`
