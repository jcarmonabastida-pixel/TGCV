# C10-S — TAU-FOCAL / Pτ and Direct-Intervention Semantic Closure Review

**Status:** READ-ONLY DESIGN RECONCILIATION — PROPOSED SEMANTIC CLOSURE, NOT FROZEN / NOT APPROVED FOR IMPLEMENTATION  
**Date:** 2026-12-01  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Reviewed sources:** `C10S_DIRECT_TACC_TAU_INSTALL_STRUCTURAL_ACCESSIBILITY_SPEC_DRAFT_001.md`; `C10S_DIRECT_TACC_TAU_FOCAL_ADMISSION_MODULE_FUNCTIONAL_SPEC_DRAFT_001.md`; `C10S_DIRECT_TACC_ASSIGNMENT_AND_POTENTIAL_OUTCOME_CONTRACT_DRAFT_001.md`; `C10S_DIRECT_TACC_MINIMAL_REUSE_CROSSWALK_AND_IMPLEMENTATION_BOUNDARY_DRAFT_001.md`; source-level G2, pipeline, EventHistory and B1 audits; existing C10-S source.  
**Governance:** `00_GOVERNANCE/README.md` on `main` re-read before work. Historical reconstruction rule applied.  
**Execution:** no code or tests changed/run; no DGP, data, assignments, calibration, seed/roster or scientific execution. No main/RMA/Matrix/traceability/STATUS write.

## 1. Executive conclusion — do not reopen already specified elements

The proposed direct structural intervention and `P_τ) are **already substantially specified** in the existing `TAU_INSTALL_STRUCTURAL_ACCESSIBILITY_SPEC_DRAFT_001`. In particular, that draft already fixes:
- `U_τ={TAU-FOCAL});
- one designated synthetic service-system boundary;
- pre-intervention target/package identity, eligible source state and package-target compatibility;
- pre-intervention authorization and package signature/integrity;
- a dedicated `C_deploy_slot);
- a tri-state, outcome-blind `P_τ(S,C,L));
- `Z_T=0/1) changing only the dedicated slot;
- paired potential structural configurations with all other listed fields held invariant;
- downstream Reach → trajectory → EventHistory → B1/V_CONT ordering;
- material-component and alternative-path restrictions.

Therefore **we do not need to invent a new τ, C_deploy_slot or generic Pτ design**. The next work should reconcile the already selected service admission-management semantics with that existing specification and turn its provisional fields into a source/schema contract. This review identifies a small set of exact corrections/clarifications; it does not replace the prior draft.

## 2. Semantic reconciliation: the two TAU-FOCAL drafts must be read together

The structural draft describes the operation as installation and activation of `PKG-FOCAL-v1`. The user-selected functional supplement narrows the package's meaning: it is a service admission-management module that provides a capability to coordinate admission decisions with an independently maintained service-enabled state.

The coherent transformation is therefore:

> **TAU-FOCAL:** acquire, through installation, configuration, validation and activation of the frozen `PKG-FOCAL-v1` module, the capability for the designated synthetic service to evaluate eligible requests under a frozen admission policy and emit admission decisions consistent with its independently maintained ENABLED/DISABLED state.

This is a capability acquisition. It does not:
- create or change the service-enabled state;
- guarantee that deployment/installation/activation succeeds;
- guarantee correct runtime decisions or uninterrupted availability;
- guarantee a positive B1/V_CONT result;
- imply general service quality or broad TGCV Value.

The singleton candidate universe remains appropriate for this bounded experiment: `U_τ={TAU-FOCAL}).

## 3. Pτ — minimal canonical predicate contract

The existing proposed predicate is retained. The source/schema contract should expose the following inputs as independently evidenced, pre-assignment values:

| Predicate input | Required semantic test | Treatment status |
|---|---|---|
| Candidate membership | `TAU-FOCAL ∈ U_τ`, frozen ex ante | Invariant |
| Target/package identity | Target boundary, package ID/version and artifact identity match the frozen transformation card | Invariant |
| Eligible source state | Designated service exists; module absent/inactive at baseline | Invariant |
| Compatibility | Frozen package/target compatibility predicate is satisfied | Invariant |
| Authorization | Required installation authorization is present | Invariant |
| Signature/integrity | Frozen package artifact is signed and integrity-valid | Invariant |
| Dedicated deployment slot | Exclusive slot is available for this package and intervention window | **Only assigned structural coordinate** |

Then:

`P_τ(S_i,C_i(z),L)=AND(K_1,...,K_7)`

with tri-state conjunction:
- return `1` only if every required condition is established true;
- return `0` if at least one required condition is established false;
- return `?` if no required condition is false but at least one is unknown/unobserved.

If both a false and an unknown condition occur, the conjunction is false because the necessary condition is already disproven; retain the individual condition evidence so uncertainty is not hidden.

The same versioned predicate, same candidate identity, same evidence rules and same target boundary must evaluate both potential structural configurations. It must not read `Z_T` directly; `Z_T` changes the slot field, and the predicate independently reads that field.

### Required firewall

Inputs to Pτ are limited to the frozen candidate card and the pre-assignment `S,C,L) fields above. It must not read:
- D2 `c_resource`, `C_dep*`, `A_f_post`, D2-Z, g_A or their post-stage fields;
- receipt, attempt, installation, configuration completion, activation or controller runtime;
- Reach, trajectory, EventHistory, B1, V_CONT, S3 or any outcome;
- assignment as a shortcut, evaluator truth, future information or observed post-treatment state.

A source-level implementation should produce a condition-level evidence record, aggregate tri-state result, predicate/version identity and digest. Do not reduce missing evidence to false or true.

## 4. C_deploy_slot — definition that prevents resource/entitlement conflation

Retain the existing meaning: **an exclusive deployment entitlement/capacity reservation for the focal package at the one designated target boundary during the frozen deployment window**.

It is not:
- general compute, storage, network, staff or operator availability;
- budget or funding;
- installation authorization;
- package delivery/receipt;
- compatibility, integrity or dependency satisfaction;
- a general service capacity or operational-performance resource.

Potential structural states:
- `I_T(0)`: no exclusive deployment slot is reserved/available for `TAU-FOCAL` in the intervention window;
- `I_T(1)`: one exclusive slot is reserved/available for `TAU-FOCAL` in the same window.

All other Pτ inputs remain paired and invariant. The slot's owner, target boundary, exclusivity, reservation window, evidence source and unit of allocation must be specified. If one slot serves multiple target units, randomization/interference unit must reflect the shared allocation; no unit-level SUTVA assumption may be silently applied.

This is a synthetic intervention on one upstream structural condition. The primary first stage is a design property only if all invariant conditions are TRUE and the slot evidence is valid:
- under `I_T(0)`, Pτ should be FALSE;
- under `I_T(1)`, Pτ should be TRUE.

If invariant conditions are false or unknown, the pair must remain FALSE/UNKNOWN as dictated by tri-state logic. Do not force all histories into a positive first stage. Define target support and the population to which the estimand applies before assignments.

## 5. Important distinction: accessibility is not realization

The following states must remain separate and time-ordered:

1. `Z_T` assignment to the slot intervention;
2. `C_deploy_slot` structural condition;
3. pre-attempt `P_τ/T_acc` accessibility adjudication;
4. deployment request/attempt and actor;
5. artifact receipt and verification;
6. installation;
7. configuration and policy validation;
8. activation;
9. controller runtime evaluation and admission decisions;
10. functional-state history;
11. B1 interval adjudication and `V_CONT).

This preserves the intended meaning: the capability is structurally accessible before it is realized. A failed install does not retroactively make it inaccessible; a successful install does not prove that the controller operates correctly.

The module reads the independent service-enabled state. Its runtime behavior may fail, lag, misconfigure, emit an incorrect decision, roll back or be unavailable. These possibilities are necessary to prevent `P_τ=1` or activation from mechanically forcing B1/V_CONT.

## 6. Value and B1 boundary — carry the accepted decision, do not overclaim

The accepted bounded `VCONT-B1-MIN` rule and DEC-C10-103 should be reused without redefining the outcome. The experiment-specific chain is:
- TGCV Value: construct;
- `V_CONT`: the accepted bounded synthetic operationalization/dimension selected for this experiment;
- B1: interval-level functional-state adjudication rule used to calculate `V_CONT`.

The module's stated functional purpose is close to the B1 criterion. That is a deliberate criterion-aligned mechanism/outcome pairing and must be disclosed. It is not independent validation of a broader service benefit, user welfare, demand satisfaction, throughput, economic value, or all of TGCV Value.

The outcome remains usable only for the already accepted bounded dimension. To prevent a tautological positive:
- service-enabled state must be generated independently and held under common exogenous processes across potential arms;
- module activation alone must not write compliant admission behavior;
- only actual runtime controller evaluation and emitted decisions may alter admission behavior;
- baseline controller behavior, installation/activation failure, delay, policy/configuration errors, runtime faults and adverse responses remain possible under ex-ante rules;
- B1 adjudication remains treatment-blind and unchanged.

If the final transition mechanism simply sets `admission_behavior := expected_B1(enabled)` whenever the module is active, then the experiment would be testing a near-definitional controller contract rather than a nontrivial accessibility-to-Value contribution. Such a mechanism is not acceptable as the confirmatory positive DGP. The mechanism must model the actual event sequence and allow imperfect operation; no parameter may be selected to force a positive V_CONT effect.

## 7. Estimand decision — resolve before code, no conflation

The existing direct structural draft defines the total effect of assignment to the specified deployment-slot intervention:

`θ_T^{pkg}(q_X)=E_{q_X}[V_CONT^{I_T(1)}-V_CONT^{I_T(0)}]`.

That is the immediately well-defined intervention estimand, conditional on target support and the frozen DGP.

It is not automatically DEC-C10-103's accessibility-policy contrast `θ_A(q_X^*,r_common;V_CONT)`. To call the result an accessibility-specific contribution, the design must show that:
1. the two intervention versions implement the specified `g_1/g_0` accessibility policies under the same feasible common regime;
2. only the declared accessibility condition differs;
3. no other Value-relevant pathway differs, or residual pathways are separately identified/bounded;
4. the target population, common-R and measurement/outcome contracts are aligned with DEC-C10-103.

Otherwise the correct report is the bounded structural-package effect on the accepted V_CONT dimension, not `θ_A`. The first-stage `ΔT_acc`, Reach and trajectory contrasts are separately reported mechanisms, not substitutes for the outcome estimand or proof of mediation.

## 8. Exact remaining design closures

The conceptual `τ/C_deploy_slot/Pτ` architecture is already drafted. The remaining items are concrete:

1. **Consolidated transformation card:** merge the install/activation wording with the admission-management semantics above; freeze source/target state and exact service boundary.
2. **Field dictionary:** specify exact names/types/units/time/evidence/provenance for the seven Pτ inputs, including tri-state values.
3. **Slot allocation semantics:** freeze exclusivity, target, owner, reservation window, evidence and interference unit.
4. **Predicate specification:** freeze deterministic tri-state conjunction and digest/version, with negative/unknown fixtures in the design contract (not yet executed).
5. **Material-component ledger:** confirm no compute/staffing/authorization/capacity/support changes are bundled with the slot; classify all event/realization components.
6. **Functional mechanism:** specify non-tautological event-driven controller behavior with explicit baseline, operation, failure and adverse paths; do not choose probabilities or scenario truths by looking at V_CONT.
7. **Estimand crosswalk:** decide whether the confirmatory target is `θ_T^{pkg}` or whether the intervention pair can validly instantiate DEC-C10-103 `θ_A`. Keep both labels separate until proven.
8. **Source adapter contract:** map this schema to new direct-Z_T world/potential/Reach/EventHistory identities while leaving D2/g_A unchanged.

No new generic architecture document or new transformation concept is needed. The next work should be a field-level schema and interface map against existing classes, not another conceptual redesign.

## 9. Disposition

- Existing `TAU-FOCAL`, `C_deploy_slot`, `P_τ) and intervention semantics: **ALREADY DRAFTED; REUSE**.
- Functional meaning of `PKG-FOCAL-v1`: **USER-SELECTED; CONSOLIDATE WITH STRUCTURAL DRAFT**.
- Exact machine-readable fields/evidence rules: **OPEN**.
- Non-tautological functional transition mechanism: **OPEN**.
- `θ_T^{pkg}) vs DEC-C10-103 `θ_A) equivalence: **OPEN**.
- Implementation and scientific execution: **NOT AUTHORIZED**.

**Disposition:** `NO_CONCEPT_REBUILD / P_TAU_ALREADY_SPECIFIED / SEMANTIC_CONSOLIDATION_AND_FIELD_SCHEMA_REMAIN / DESIGN_ONLY`.
