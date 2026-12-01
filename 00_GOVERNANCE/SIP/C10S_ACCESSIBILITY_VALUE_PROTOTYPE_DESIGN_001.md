# C10-S — Accessibility-to-Value synthetic prototype design 001

**Status:** RESEARCH DESIGN DRAFT — PROTOTYPE AUTHORIZED BY USER; NOT IMPLEMENTED, NOT EXECUTED, NOT SCIENTIFICALLY ACCEPTED  
**Date:** 2026-12-01  
**Working branch:** `research/c10-s-accessibility-value-prototype`  
**Base:** `research/c10-s-consolidation-draft`  
**Canonical baseline:** GitHub `main`; no main-branch changes  
**Scientific scope:** bounded synthetic identification of a policy-induced accessibility contribution to B1 scalar VCONT  
**Execution status:** `scientific_execution=false`; this document does not authorize dispatch or confirmatory execution

## 1. Purpose

Build a small, auditable prototype that reuses the accepted C10-S synthetic world, structural, Reach, trajectory, EventHistory, VCONT-B1, S3, Analyzer/Evaluator and deterministic replay infrastructure to examine the specific causal path:

`g_A → ΔT_acc^* → ΔReach → Trajectory → EventHistory → V_cont(B1)`.

The target is not a general TGCV claim or general Value. It is a bounded synthetic contrast under named DGPs, fixed common conditions/history regime, explicit structural mapping and B1 scalar VCONT.

## 2. Historical reconstruction — key finding

The existing C10-S implementation already contains more of the proposed intervention than the first discussion assumed. Do not recreate it.

In `03_EXPERIMENTS/C10-S/harness/c10s_synthetic_components.py`:

- `GAStructuralTransitionRule` defines an explicit mapping from a complete g_A vector predicate to a structural atom action.
- `generate_factorial_structural_potentials(...)` materializes per-history, per-vector, common-R structural potentials, including exact baseline/post snapshots and a `TransformationalDelta` on axis `G_A`.
- `evaluate_factorial_structural_reachability(...)` derives Reach from those exact structural potentials.
- `evaluate_factorial_potential_trajectories(...)` derives potential trajectory states from the corresponding Reach potentials.
- `compute_theta_a_vcont_truth_from_event_histories(...)` computes evaluator-only potential B1 VCONT outcomes under the g_A policies and common R regime.

In `theta_a_calibration_dgp.py`, the current fixture defines g_A0/g_A1, a versioned structural mapping, and a functional-history rule that can consume the g_A trajectory state. The world pipeline uses the g_A structural potentials to derive Reach and trajectories and to construct potential histories.

This means the accessibility intervention/mapping and most downstream causal machinery are already implemented. The previous proposal to add a new intervention from scratch is unnecessary and would violate the reuse-before-recreation rule.

The existing result object `C10SCompleteWorldResult` exposes the D2/Z structural deltas and the g_A outcome truth, but does not expose a first-class, audit-ready g_A structural-potential/delta bundle alongside the outcome truth. The g_A structural potentials, Reach potentials and trajectory potentials are currently materialized inside the pipeline and used downstream, but their complete linkage is not promoted as a separately auditable result object in the same way as the D2/Z branch.

## 3. Two additions required for the prototype

### Addition A — explicit g_A accessibility evidence bundle

Expose and validate, without recomputation where possible, the already materialized g_A potential objects:

- exact g_A0/g_A1 policy support by q_X history and complete vector;
- baseline/post transformational snapshots;
- `G_A`-axis `TransformationalDelta` objects;
- mapping ID, version and SHA-256;
- exact corresponding factorial Reach potentials;
- exact corresponding potential trajectory records;
- common-R identity and support/feasibility identity.

The bundle must prove, per history and policy, what changed in the declared synthetic transformation universe. It must preserve the distinction between structural accessibility, epistemic evidence, Reach, trajectory feasibility, selection and execution. It must not infer accessibility from VCONT or from realized execution.

The bundle should be attached to `C10SCompleteWorldResult` or returned through a versioned companion result with immutable content hash. Avoid changing the existing D2/Z delta semantics.

### Addition B — explicit accessibility-to-VCONT causal bridge/adjudicator

Add a small, deterministic evaluator that joins Addition A with the existing evaluator-only `ThetaAVContTruthBundle` by exact history, vector, common-R fingerprint, unit and world/DGP identity.

It must calculate/report:

1. the policy-induced structural contrast between g_A0 and g_A1, including additions/removals/modifications and indeterminate/unknown states;
2. the corresponding policy-specific potential VCONT values under the same q_X and common-R regime;
3. the bounded causal contrast `theta_A(q) = E[V^{q,g1}] - E[V^{q,g0}]`, using the existing potential-outcome truth and weighting rules rather than comparing selected/realized groups;
4. whether the structural mapping changes only the declared accessibility object or also activates any direct/alternative path to VCONT;
5. exact support, positivity, common-r, identity, temporal and provenance checks;
6. a fail-closed classification: `ACCESSIBILITY_POLICY_EFFECT_IDENTIFIED_WITHIN_SYNTHETIC_DGP`, `ZERO_OR_ADVERSE_WITHIN_SYNTHETIC_DGP`, or `NOT_IDENTIFIED_OR_MAPPING_NOT_SPECIFIC`.

Do not relabel `THETA_A_QX_GA_RCOMMON_VCONT` as a direct intervention on abstract `T_acc` by assertion. The bridge must demonstrate that the two g_A policies differ through the declared structural accessibility mapping, that the common regime is held fixed, and that no unblocked direct g_A-to-Value path is being mistaken for an accessibility-mediated contribution. If the mapping cannot support that interpretation, retain the result as a g_A policy effect and classify the specific accessibility attribution as not identified.

## 4. Prototype design — reuse matrix

| Existing asset | Prototype treatment |
|---|---|
| Two fixed synthetic worlds and existing world builder | Reuse unchanged initially |
| D2 / C_dep boundary stipulations | Reuse as explicit named synthetic conditions; do not generalize |
| g_A0/g_A1 policies and vector feasibility | Reuse; inspect exact contrast |
| g_A structural transition mapping | Reuse; bind its version/hash |
| Factorial structural potentials and `TransformationalDelta` | Reuse; expose as Addition A |
| Factorial Reach and potential trajectories | Reuse; expose and link as Addition A |
| Functional EventHistory generation | Reuse, after auditing all direct/alternative pathways |
| B1 scalar VCONT truth | Reuse; retain as bounded outcome only |
| Existing theta_A estimator/truth/evaluator | Reuse as the potential-outcome contrast; add explicit structural bridge |
| Seed bank and 10,000 confirmatory identities | Preserve immutable; do not reuse as authorization for this changed question |
| Primary audit/replay machinery | Reuse/adapt to cover the new structural bundle and bridge outputs |

## 5. Minimal prototype sequence

1. **Static reconciliation:** pin the exact source commit/blob identities for the DGP, world pipeline, structural components, theta_A truth/evaluator and closure.
2. **Read-only structural trace:** for one existing synthetic fixture, extract g_A0/g_A1 structural potentials, deltas, Reach and trajectories and verify exact identity alignment with EventHistory potential keys.
3. **Bridge implementation:** implement Addition A and Addition B with unit tests and deterministic serialization/hashes.
4. **Negative controls:** retain null and alternative-common scenarios. The alternative-common scenario must demonstrate that a non-accessibility/direct alternative path is not misattributed to accessibility. Include a mapping-null case and structural-support failure.
5. **Small non-confirmatory prototype:** use a small deterministic fixture or a separately generated development roster. Do not dispatch the frozen 10,000-row bank or describe development tests as scientific confirmation.
6. **Technical validation/replay:** verify exact output identities, hashes, deterministic replay and fail-closed behavior.
7. **Design review:** only after prototype results, specify whether a new confirmatory design is warranted, its estimand, scenarios, seed bank, sample/replicate plan and acceptance criteria.

## 6. Required causal safeguards

- Define `q` as the exact common, feasible condition/history regime. Do not conflate D2/Z assignment with the g_A accessibility policy.
- Keep the same world, units, baseline state, common R, B1 rule, horizon, observation regime and outcome rule across g_A0/g_A1.
- The g_A policy must alter `T_acc` through the declared versioned structural mapping. A vector coordinate alone is not accessibility.
- Accessibility classification must be based on the structural snapshots/delta and declared completeness/feasibility, not on VCONT, admission or realized execution.
- Reach and trajectory are downstream mechanisms. Do not adjust them away when estimating the total effect of the accessibility policy; report them as linked potential mechanisms.
- Keep selection/non-selection, execution/partial failure and completion distinct. Do not condition the primary contrast on selected or completed trajectories.
- Any direct alternative path from g_A or its vector to EventHistory/VCONT must be absent in the primary accessibility-specific contrast or explicitly isolated as a competing path/negative control.
- Preserve the existing D2/Z structural delta as a distinct object; do not substitute it for the g_A policy-induced delta.
- Report the result only for the exact synthetic DGP, fixed worlds, B1 scalar VCONT and declared policy contrast.

## 7. Expected scientific interpretation

If all gates pass and the bridge identifies a non-zero contrast, the permitted conclusion would be:

> Within the named synthetic DGP(s), under the declared common regime, structural mapping, support and B1 VCONT rule, the specified policy-induced change in the accessible transformation set produced the observed bounded causal contrast in VCONT.

This is synthetic causal identification in a stipulated DGP. It is not real-world empirical evidence, not general Value, not transportability, not an inference to a population of worlds, and not a general C10 closure.

A null or adverse result limits the specified synthetic policy/DGP only. Failure of mapping specificity, support or identification is an abstention, not confirmation or refutation.

## 8. Governance boundary

This research branch and this design document do not modify `main`, TGCV Core, RMA, Evidence→Claim Matrix, RMA traceability, `STATUS.md`, C09 or any claim status.

The accepted `DEC-C10-S-THETAA-REF-001` is a narrow exception for the already completed bounded reference case. It explicitly does not authorize implementation or execution of a new DGP/prototype. The existing `DEC-C10-S-THETAA-EXEC-001` is limited to the previous frozen bank and its specified continuation; it is not authorization for this new accessibility-specific prototype.

The user's current instruction authorizes proceeding with this prototype work on a research branch. It does not by itself authorize a new scientific execution or confirmatory dispatch. A separate technical implementation authorization/decision record must be reconciled with the governing rules before code changes that alter the frozen implementation; a separate explicit scientific-execution authorization is required before any new scientific run.

`scientific_execution=false`  
`execution_authorized=false`  
`main_write_authorized=false`  
`claim_promotion_authorized=false`
