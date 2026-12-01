# C10-S — Direct Z_T Field Dictionary and Interface Map (Draft 001)

**Status:** READ-ONLY SOURCE-COMPATIBILITY DESIGN — PROPOSED SCHEMA; NOT FROZEN / NOT APPROVED FOR IMPLEMENTATION  
**Date:** 2026-12-01  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Canonical governance:** main README re-read; RMA v3.38; Evidence→Claim Matrix v1.47; traceability v3.38; STATUS 2026-11-06. **Reused C10-S decisions:** DEC-C10-095…103; Gate 128; Gate 131; Gate 154.  
**Reviewed branch sources:** TAU structural specification; TAU-FOCAL functional specification; Pτ semantic closure review; minimal-reuse crosswalk; source compatibility audits; `c10s_synthetic_components.py`, `c10s_functional_history.py`, `c10s_world_pipeline.py`.  
**Execution boundary:** no code, tests, DGP/data, assignments, calibration, seed/roster, workflow dispatch or scientific execution changed/run. No main/RMA/Matrix/traceability/STATUS write.

## 1. Decision summary

The design is sufficiently specified to define a field-level schema proposal. The existing harness provides reusable low-level algorithms and materializers, but its current treatment-axis contracts are D2-Z or g_A-specific. A direct intervention must therefore have its own identities, potential builder, adapters, functional mechanism and evaluator.

This document does not create another `tau` or `P_tau` concept. It translates the already selected `TAU-FOCAL`, `C_deploy_slot`, seven-condition tri-state predicate and downstream ordering into a proposed machine-readable contract.

**Important source-level incompatibility:** `StructuralSnapshot`, `TransformationalStateSnapshot`, `TransformationalDelta`, `FactorialStructuralPotential`, `FactorialReachPotential` and the current trajectory types encode potential axes as `Z` or `G_A`; `FunctionalHistoryRule` permits `D2`, `G_A`, `G_M` or `TRAJECTORY`, with trajectory axis restricted to `D2/G_A`. None currently declares `Z_T`. Do not pass a direct-`Z_T` object through these contracts by relabelling it D2-Z or g_A. New typed wrappers/adapters are required; low-level algorithm reuse is conditional on a namespaced projection contract that preserves the direct-`Z_T` identity end to end.

## 2. Field dictionary

Types below are proposed schema types, not implemented Python classes. Use immutable records, explicit versions and evidence references. Do not silently coerce UNKNOWN.

### 2.1 Direct intervention and world identity

| Field | Proposed type | Meaning / rule |
|---|---|---|
| `world_id`, `world_version` | non-empty string | New immutable direct-intervention world identity; not an existing D2 world relabel |
| `dgp_id`, `dgp_version` | non-empty string | New DGP identity/version |
| `intervention_id`, `intervention_version` | non-empty string | Frozen `I_T(0/1)` pair |
| `assignment_id` | non-empty string | Randomized assignment record identity |
| `z_t` | integer enum `{0,1}` | Direct structural assignment; not D2-Z or a g_A coordinate |
| `unit_id`, `baseline_history_ref` | non-empty string | Assignment/interference unit and paired baseline history |
| `q_x_id`, `q_x_version`, `q_x_support_sha256` | string | Target population/support contract |
| `r_common_id`, `r_common_version`, `r_common_fingerprint` | string | Common exogenous regime and exact paired-draw identity |
| `potential_id` | non-empty string | Deterministic key over world/DGP, unit/history, intervention version, z_t and r_common |
| `provenance_sha256` | 64-hex string | Digest of canonicalized identity and input evidence |

Required uniqueness key:
`(world_id, world_version, dgp_id, dgp_version, unit_id, baseline_history_ref, intervention_id, intervention_version, z_t, r_common_fingerprint)`.

The two potential records for one unit/history must share baseline history, q_X membership, invariant structural inputs and common-R fingerprint; only the assigned slot-entitlement condition differs in the structural intervention pair.

### 2.1.1 Baseline Need_preZ purpose record — separate from causal treatment

If the direct-Z_T design retains the C10-S B1/UE Value interpretation, preserve the DEC-C10-095 semantics with new direct-experiment identities. This record is fixed at baseline t−1 before assignment and is not part of `P_tau).

| Field | Proposed type | Meaning / access |
|---|---|---|
| `b1_ue_service_binding_ref` | immutable reference | Exact B1–UE–service binding |
| `need_stipulation_id/version` | non-empty string | Explicit, versioned baseline objective stipulation |
| `need_stipulation_time` | governed timestamp | t−1, before Z_T at t0 |
| `need_truth_state` | enum `1/0/?` | Reserved truth derived deterministically from the stipulation; Evaluator/truth custodian only |
| `need_truth_basis_ref` | immutable reference | Reserved provenance of truth; never exposed to Analyzer/E1/E2 |
| `need_observation_opportunity_ref` | immutable reference | Separate observable S7 opportunity under DEC-C10-098 |
| `need_observed_state` | enum `1/0/?` | Separate E1/E2 adjudication output; not truth |
| `need_evidence_coverage` | enum `NONE/PARTIAL/COMPLETE` | Separate source-opportunity coverage under DEC-C10-097 |
| `need_truth_digest`, `need_observation_digest` | SHA-256 | Separate integrity digests |

Rules:
- explicit inclusion → truth=1; explicit focal exclusion within a closed B1–service scope → truth=0; explicit semantic indeterminacy → truth=?;
- omitted/missing/corrupt/misbinding stipulation is an integrity/materialization block, not truth=0 or truth=?;
- no stochastic Need generator and no derivation from configuration, ENABLED/PROFILE, Z_T, C_deploy_slot, T_acc, Reach, trajectory, installation, requests, outcomes or Value;
- truth and truth_basis remain reserved; observable evidence is generated separately; absence/loss/non-emission is never observed=0;
- Need_preZ is not a treatment, P_tau input, assignment covariate, causal eligibility criterion, ITT filter or post-treatment adjustment;
- DEC-C10-096's Need validation census is not automatically the causal target population;
- do not reuse historical B1/UE roster, Need truth, S7 source or theta_A identities in the new direct-Z_T DGP;
- exact mapping from per-unit Need truth to the value-relevance interpretation of V_CONT remains open and blocks an unqualified Value-attribution claim.

### 2.2 Frozen transformation card (invariant across arms)

| Field | Proposed type | Meaning / rule |
|---|---|---|
| `tau_id` | literal `TAU-FOCAL` | Candidate transformation identity |
| `tau_semantic_version` | non-empty string | Version of operation semantics |
| `candidate_universe_id` | non-empty string | Frozen universe identity |
| `candidate_universe_members` | tuple of IDs | Exactly `(TAU-FOCAL,)` for this bounded experiment |
| `package_id` | literal `PKG-FOCAL-v1` | User-selected service admission-management module |
| `package_version` | non-empty string | Immutable package version |
| `artifact_digest` | SHA-256 | Frozen package artifact identity |
| `target_service_id` | non-empty string | One designated synthetic service instance |
| `boundary_id` | non-empty string | Exact service/deployment boundary |
| `source_state_id`, `target_capability_id` | non-empty string | Capability absent at baseline; available after successful realization |
| `operation_spec_id`, `operation_spec_version` | string | Install/configure/validate/activate and service admission-control capability semantics |
| `compatibility_rule_id`, `compatibility_rule_version` | string | Frozen pre-intervention package/target compatibility rule |

All candidate-card fields are invariant across z_t=0/1. Installation, activation and controller success are downstream realization events, not accessibility inputs.

### 2.3 Baseline structural snapshot and post-assignment pre-attempt intervention state

**Chronology correction:** the invariant baseline fields are frozen before randomization, but `C_deploy_slot` is the assigned structural coordinate and therefore cannot truthfully be recorded as an observed pre-assignment value. The predicate is evaluated **after Z_T has assigned/applied the entitlement and before any deployment attempt or realization**. This is consistent with the canonical requirement that P_tau be pre-execution and outcome-independent; it is not required to be pre-randomization.

#### A. Frozen baseline inputs (pre-Z)

| Field | Proposed type | Layer | Treatment status |
|---|---|---|---|
| `target_system_id`, `target_service_id` | string | S | invariant |
| `target_boundary_id` | string | L | invariant |
| `target_baseline_config_id/version` | string | S | invariant |
| `package_baseline_state` | enum `ABSENT/INSTALLED/UNKNOWN` | S | invariant; eligible source requires ABSENT/inactive |
| `package_target_compatibility` | tri-state `1/0/?` | C | invariant |
| `dependency_interface_state` | tri-state `1/0/?` plus exact dependency/interface manifest | C | invariant; all required dependencies/interfaces available |
| `installation_authorization` | tri-state `1/0/?` | C | invariant; not granted by Z_T |
| `package_signature_integrity` | tri-state `1/0/?` | C | invariant |
| `configuration_prerequisites` | tri-state `1/0/?` plus versioned prerequisite manifest | C | invariant |
| `slot_id`, `slot_owner_id`, `slot_exclusive` | string/string/tri-state | C/L | invariant opportunity/allocation identity; exclusivity must be TRUE |
| `slot_window_start/end` | exact Decimal or governed timestamp type | C/L | invariant fixed window |
| `opportunity_id` | immutable string | C/L | pre-existing opportunity; unique to independent randomization unit |
| `opportunity_owner_unit_id` | immutable string | C/L | must equal randomization unit |
| `opportunity_exists_preZ` | evidence-backed tri-state | C/L | TRUE required; evidence timestamp pre-Z |
| `scheduler_id/version`, `deployment_agent_id/version` | immutable references | C/L | same scheduler/agent in both arms |
| `entitlement_scope` | exact package/target/opportunity/window tuple | C | invariant scope; no broader privilege |
| `resource_manifest_digest`, `allocation_manifest_digest` | SHA-256 | S/C/L | same resource/allocation state across arms; only entitlement state may differ |
| `interference_cluster_id` | immutable string | C/L | must match shared opportunity/resource allocation unit |
| `resource_limits`, `operator_support_id`, `toolchain_id/version` | versioned references | S/C/L | invariant; exact manifests |
| `baseline_snapshot_time` | exact Decimal or governed timestamp type | S/C/L | strictly pre-randomization |
| `baseline_evidence_refs` | mapping field → immutable evidence refs | E_T | evidence available by baseline snapshot time |
| `baseline_snapshot_digest` | SHA-256 | E_T | digest of complete invariant pre-Z snapshot |

#### B. Assigned structural intervention state (post-Z, pre-attempt)

| Field | Proposed type | Layer | Treatment status |
|---|---|---|---|
| `z_t` | enum `0/1` | assignment | randomized treatment assignment; never a direct P_tau input |
| `intervention_applied_at` | exact Decimal/timestamp | C | after assignment, before predicate evaluation |
| `c_deploy_slot` | tri-state `1/0/?` | C | sole assigned structural coordinate; entitlement only |
| `slot_entitlement_token_ref` | immutable reference or explicit absent state | E_T/C | evidence of the assigned entitlement, not an authorization credential |
| `entitlement_token_state` | enum `ABSENT/PRESENT/UNKNOWN` | C | sole assigned structural coordinate; K7 |
| `token_validity_evidence_ref` | immutable evidence reference | E_T/C | validates issuer, scope, validity and non-transferability; does not grant install authorization |
| `intervention_state_digest` | SHA-256 | E_T | digest of baseline plus assigned slot state |

Potential intervention states:
- z_t=0: `c_deploy_slot=0`, no entitlement token for the focal package/window;
- z_t=1: `c_deploy_slot=1`, entitlement token issued for the same focal package/window.

The physical opportunity, slot owner/allocation unit, window, scheduler, agent, resources and all authorization credentials remain identical. If the opportunity is shared across multiple service units, the randomization/interference unit must reflect that sharing.

### 2.4 P_tau adjudication record

Candidate membership is a frozen universe-level guard, not a mutable S/C/L condition. The predicate is evaluated at `t_P) satisfying:

`t_randomization ≤ t_intervention_applied ≤ t_P < t_deployment_attempt`.

The invariant baseline inputs are pre-Z; the assigned entitlement state `C_deploy_slot(z)` is post-Z. P_tau reads the resulting structural condition record, **not the assignment label Z_T itself**.

| Field | Proposed type | Meaning |
|---|---|---|
| `candidate_member` | tri-state + frozen universe ref | `TAU-FOCAL ∈ U_tau`; same in both arms |
| `target_package_identity_match` | tri-state | Target/package/card identity match |
| `eligible_source_state` | tri-state | Service exists; focal package absent/inactive at baseline |
| `compatibility_and_dependencies` | tri-state + evidence refs | Compatibility, dependencies, libraries and interfaces at frozen versions |
| `authorization` | tri-state | Required install authorization, pre-existing and invariant |
| `signature_integrity` | tri-state | Signature/artifact integrity |
| `configuration_prerequisites` | tri-state + evidence refs | All pre-deployment configuration/schema/API prerequisites |
| `dedicated_slot_entitlement` | tri-state | Assigned entitlement to claim the common opportunity |
| `condition_evidence_refs` | mapping condition → immutable refs | Evidence for every predicate input |
| `predicate_id`, `predicate_version` | string | Frozen deterministic rule identity |
| `evaluated_at` | exact Decimal/timestamp | Post-assignment, pre-attempt evaluation time |
| `input_snapshot_digest` | SHA-256 | Exact S/C/L and entitlement inputs used |
| `predicate_result` | tri-state `1/0/?` | Kleene conjunction, gated by candidate membership |
| `predicate_result_digest` | SHA-256 | Canonical result/evidence digest |

The condition list has seven structural leaves (identity, source state, compatibility/dependencies, authorization, integrity, configuration prerequisites, entitlement), plus the separate candidate-membership guard. If compatibility formally subsumes dependency/interface or configuration checks, those checks may be represented as typed subconditions under the same leaf, but every source prerequisite must remain individually evidenced and auditable.

Rules:
- candidate membership FALSE → predicate FALSE; UNKNOWN membership → UNKNOWN;
- among required structural leaves, any observed FALSE → FALSE; otherwise any UNKNOWN → UNKNOWN; all TRUE → TRUE;
- preserve every leaf state and evidence even when aggregate P_tau is FALSE;
- do not convert absent evidence to FALSE;
- P_tau may read the assigned `C_deploy_slot(z)` structural condition and its entitlement evidence, but must not read `Z_T` as a shortcut;
- P_tau must not read deployment attempt, receipt, installation, configuration completion, activation, controller runtime, D2 fields, Reach, trajectory, EventHistory, B1, V_CONT, S3 or evaluator truth;
- recompute P_tau independently for both potential intervention states using the same rule version.

Derive `T_acc(z)={tau ∈ U_tau | P_tau(z)=1}`; unknown accessibility must remain unknown and must not be encoded as empty set or false.

### 2.5 Structural snapshots and ΔT_acc

| Field | Proposed type | Meaning |
|---|---|---|
| `structural_potential_id` | string | Direct-`Z_T` potential key |
| `timepoint` | enum `BASELINE/POST` | Snapshot time |
| `u_tau_id` | string | Frozen candidate-universe identity |
| `accessible_transformations` | tuple of transformation IDs with tri-state | Derived exclusively from P_tau |
| `snapshot_id`, `snapshot_version` | string | Immutable snapshot identity |
| `component_completeness` | explicit U/R/C/X map of bool | Existing structural completeness semantics |
| `evidence_snapshot_ref` | string | Evidence-state provenance |
| `delta_t_acc` | tri-state / typed delta | Derived comparison of baseline and post T_acc |
| `delta_digest` | SHA-256 | Structural delta digest |

Existing `StructuralAtom` supports U/R/C/X and tri-state state, and explicitly forbids Outcome, Value, selection and execution as structural atom attributes. Existing `TransformationalStateSnapshot` records world/DGP/unit, potential axis, timepoint, boundary/context/catalog and U/R/C/X atoms. Existing `TransformationalDeltaEngine` derives the delta and completeness. However, the current potential-axis enum is only `Z/G_A`; direct-Z_T identity must remain in a new wrapper and must not be relabelled to satisfy that enum.

### 2.6 Reach and trajectory binding

| Field | Proposed type | Meaning |
|---|---|---|
| `reach_id`, `reach_version` | string | Exact result identity |
| `source_structural_potential_id` | string | Exact direct-Z_T structural input |
| `target_universe_id` | string | Frozen Reach target set |
| `target_states` | tuple of target ID × tri-state | Reach result |
| `route_evaluations` | tuple | Existing route evaluation structure |
| `enumeration_complete`, `catalog_exhaustive`, `search_truncated` | bool | Existing Reach completeness controls |
| `reach_digest` | SHA-256 | Result fingerprint |
| `trajectory_id`, `trajectory_version` | string | Exact trajectory identity |
| `source_reach_id` | string | Exact Reach potential consumed |
| `trajectory_status` | enum | Existing COMPLETED/PARTIAL/NOT_SELECTED/EXECUTION_FAILED/NOT_REACHABLE/UNKNOWN |
| `selection_state`, `execution_state` | tri-state | Preserve distinction between reach, selection and execution |
| `executed_steps` | ordered tuple | Actual executed prefix only |
| `terminal_state` | optional string | Present only when an executed prefix establishes it |
| `r_common_fingerprint` | string | Paired common randomness identity |

The existing `StructuralReachabilityEngine` is a viable low-level reuse candidate because it consumes a validated structural snapshot, explicit routes and completeness declarations. Existing higher-level Reach/trajectory wrappers are g_A/D2 keyed and require new direct-Z_T wrappers.

### 2.7 Functional mechanism, EventHistory and V_CONT

Reuse the existing B1 contract unchanged; add the direct-Z_T causal input and event provenance outside the scorer.

| Field | Proposed type | Meaning |
|---|---|---|
| `functional_mechanism_id/version` | string | Ex-ante event-driven service/controller mechanism |
| `service_enabled_process_id/version` | string | Independent service state process |
| `admission_policy_id/version` | string | Frozen policy evaluated by controller |
| `request_process_id/version` | string | Ex-ante eligible request stream |
| `deployment_attempt_id` | string | Attempt identity |
| `deployment_claim_schedule_id/version` | immutable reference | Same exogenous claim-request schedule in both paired potential worlds; independent of Z_T. Actual deployment attempts are downstream and may differ by arm |
| `deployment_request_id`, `scheduled_attempt_time` | immutable ID / governed timestamp | Same request identity/time under paired R_common; request may be rejected in arm 0 and claimable in arm 1 |
| `receipt_state`, `installation_state`, `configuration_state`, `activation_state` | tri-state/event enums | Distinct realization events |
| `controller_runtime_state` | enum | Actual controller availability/fault state |
| `decision_event_ref` | string | Provenance of actual emitted admission decision |
| `fault/retry/rollback` | typed event records | Failure/adverse paths |
| `event_time/observation_time/ingestion_time` | exact Decimal or governed timestamp | Distinct clocks |
| `functional_state` | existing FunctionalState | enabled, admission_behavior, PROFILE and config identity/version |
| `transition_manifest` | ordered immutable IDs | Generator-side EventHistory manifest |
| `event_history_id/version` | string | New direct-Z_T history identity |
| `potential_id` | string | Must bind the direct-Z_T potential exactly |
| `b1_rules_version`, `interval_grid_id/version` | string | Existing adjudication contract identity |
| `v_cont_truth` | existing bounded scalar/bounds contract | B1 result over the same governed intervals |

The service-enabled process and deployment-claim-request schedule remain independent of Z_T and common across paired potential arms under the same R_common. The same claim request may be emitted in both arms; without K7 entitlement it is denied, while with K7 it may be accepted. Any actual deployment attempt follows an accepted claim and is a downstream arm-specific event. The controller reads the service-enabled process; it does not set it. Admission behavior changes only from actual policy/controller evaluation events. Assignment, P_tau, installation or activation alone must never set B1-compliant state. Failures, delay, policy error, stale configuration, rollback and adverse outcomes remain possible under an ex-ante mechanism.

The current `FunctionalState` fields and `EventHistory` schema, `EventHistoryGenerationSpec`/`generate_event_history`, `IntervalGrid` and `adjudicate_intervals` are reusable as typed state/history/scoring contracts. Under Gate 154, A_B1/V_CONT temporally adjudicates admission/non-admission behaviour under ENABLED only; PROFILE remains a declarative contract field, but PROFILE exposure is outside the current V_CONT temporal score. The current `FunctionalHistoryRule` and D2/g_A truth evaluators are not direct-Z_T mechanisms/evaluators.

## 3. Interface map and reuse disposition

| New direct-Z_T interface | Existing source surface | Reuse decision | Required adapter |
|---|---|---|---|
| `DirectZTWorld/StructuralBaseline` | `SyntheticWorldConfig`, `SyntheticWorldUnit`, `D2Baseline` | D2 baseline is not a semantic substitute | New world/baseline type with independent C_deploy_slot and new identities |
| `DirectZTAssignment` | D2 potential assignment / theta_A policy assignment | Not reusable as treatment axis | New Z_T randomization and assignment provenance |
| `DirectZTPotentialBuilder` | `generate_d2_structural_potential_pairs`, `generate_factorial_structural_potentials` | Neither is a direct-Z_T builder | New paired structural builder; call P_tau on both potential snapshots |
| `DirectZTReachAdapter` | `StructuralReachabilityEngine.evaluate` | Low-level engine reusable | Convert direct-Z_T derived T_acc into engine input while preserving external potential identity and completeness |
| `DirectZTTrajectoryAdapter` | `evaluate_factorial_potential_trajectories` / D2 trajectory engine | Underlying route logic reusable; wrappers not drop-in | New history × Z_T × common-R key and exact Reach binding |
| `DirectZTFunctionalMechanism` | `FunctionalHistoryRule`, D2/g_A generators | Not reusable as causal rule source | New event-driven mechanism, no outcome shortcut |
| `DirectZTEventHistoryAdapter` | `EventHistoryGenerationSpec`, `generate_event_history` | Generic materializer reusable | Supply explicit complete paths with new potential IDs and sidecar provenance |
| `DirectZTVContTruthEvaluator` | `adjudicate_intervals`, D2 VCONT truth, theta_A truth | B1 scorer reusable; existing evaluators not | New evaluator-only paired-potential contrast over declared q_X/common-R |
| `DirectZTOrchestrator` | `materialize_c10s_complete_world_from_dgp` | Existing D2/g_A composition is not drop-in | New orchestrator; do not modify frozen D2/g_A route |

### 3.1 Exact current source facts

- `StructuralSnapshot.potential_axis` and `TransformationalStateSnapshot.potential_axis` currently allow only `Z` and `G_A`.
- `FactorialStructuralPotential` and `FactorialReachPotential` require history × vector × common-R keys.
- `FactorialPotentialTrajectory` validates against that exact g_A Reach potential.
- `FunctionalHistoryRule.Source` is `D2 | G_A | G_M | TRAJECTORY`; trajectory axis is `D2 | G_A`.
- `EventHistory` is treatment-neutral at the generic materialization layer and can carry a new potential ID, subject to complete identity and transition-manifest validation.
- `StructuralReachabilityEngine` consumes explicit `StructuralSnapshot`, routes and completeness flags; it does not itself assign treatment.
- `adjudicate_intervals` consumes the completed functional history and grid, not the treatment or accessibility object.

This confirms **high reuse of low-level algorithms/contracts, but no existing end-to-end direct-Z_T pipeline**.

## 4. Required causal and estimand separation

The primary estimand for the intended resource-neutral structural-accessibility intervention is the bounded synthetic total effect `theta_T`:

`theta_T(q_X)=E_{q_X}[V_CONT^{I_T(1)}-V_CONT^{I_T(0)}]`.

This is the notation used by the existing direct-intervention assignment contract. It is a causal effect of the assigned structural intervention, not the legacy `theta_A` policy contrast in DEC-C10-103. If the material-path audit finds treatment-induced resources, privileges, support or other co-interventions beyond the defined accessibility transition, the result must instead be labelled as an intervention-package effect (for example `theta_T_pkg`) and must not be attributed solely to accessibility. Do not relabel `theta_T` as the legacy `theta_A`; the estimands have different treatment definitions and identities.

Reach and trajectory contrasts are mechanism diagnostics, not a mediation decomposition. A positive V_CONT contrast does not prove that the effect travelled through Reach/trajectory; a null V_CONT contrast despite a T_acc/Reach first stage is an admissible and informative result.

Value→V_CONT→B1 remains the accepted bounded synthetic outcome mapping, narrowed by Gate 154 to admission-behaviour continuity; PROFILE exposure is outside the current temporal score. Need_preZ truth must be preserved separately per B1/UE, but its value-relevance role remains unresolved. The claim is limited to the V_CONT dimension and must not be generalized to all TGCV Value.

## 5. Open items and blocking decisions

1. **Material-path isolation:** verify the slot does not alter compute, staffing, permissions, service capacity, quality, cost, risk, timing or other Value-relevant pathways. If it does, classify the intervention as a package and do not claim isolated accessibility.
2. **Assignment/interference unit:** define slot ownership and sharing; assignment unit must match the allocation unit.
3. **Predicate schema finalization:** resolve exact source/target identifiers, condition evidence, temporal availability and the candidate-membership guard as specified above.
4. **Structural wrapper compatibility:** choose a safe, explicit adapter to the low-level Reach engine without relabelling Z_T as D2-Z or g_A. Existing source classes cannot represent Z_T as a first-class potential axis.
5. **Trajectory adapter:** bind exact Reach and trajectory objects to direct-Z_T potential keys and common-R.
6. **Functional mechanism:** specify baseline controller, request eligibility, policy evaluation, runtime faults and adverse transitions ex ante.
7. **Truth/evidence firewall:** implement separate truth oracle, observed evidence and analyzer interfaces; no evaluator truth leakage.
8. **Estimand naming:** the direct-intervention assignment contract defines `theta_T(q_X)` as the primary total effect. Do not relabel it as DEC-C10-103 `theta_A`; use a package-effect label only if material non-accessibility co-interventions remain.
9. **Governance:** separate design approval, implementation/technical-validation authorization, DGP/calibration authorization and scientific-execution authorization.

## 6. Next operation

The next operation is a **read-only material-path and intervention-isolation audit of the dedicated deployment slot**. Enumerate every resource, permission, dependency, service interface, operator action and runtime side effect required for `PKG-FOCAL-v1`; compare the z_t=0/1 intervention pair; classify each difference as (a) part of the accessibility structural condition, (b) downstream realization, or (c) a material co-intervention/direct path. This determines whether the target can be `theta_A` or must remain `theta_T_pkg`.

No implementation, code modification, tests, DGP generation, calibration, assignments, roster, workflow dispatch or scientific execution is authorized by this draft.

## 7. Governance boundary

Research-branch design artifact only. It does not freeze or supersede earlier drafts, alter D2/g_A/theta_A identities, modify main/RMA/Matrix/traceability/STATUS, or promote C10. Existing theta_A identity banks and historical records remain immutable.

**Disposition:** `FIELD_SCHEMA_MAPPED / LOW_LEVEL_REUSE_CONFIRMED / DIRECT_Z_T_PIPELINE_ABSENT / MATERIAL_PATH_AUDIT_NEXT / DESIGN_ONLY`.


## 2.8 Canonical schema delta — field ownership and collision resolution

**Status:** proposed canonical naming/ownership delta for review; not schema-frozen and not approved for implementation. This section resolves naming/ownership collisions found in the read-only reconciliation. It does not change the scientific estimand or authorize code.

| Existing names / collision | Canonical field or owner | Classification | Canonical rule / derivation |
|---|---|---|---|
| `z_t` used in potential identity and assignment record; `potential_arm` also labels 0/1 | `potential_arm ∈ {0,1}` in each counterfactual record; `z_t` only in realized `assignment_record` | Potential identity vs realized treatment | Potential records are built for both counterfactual arms before realized assignment is joined. The assignment record stores the observed randomized draw only. Never copy realized `z_t` into both potential arms. |
| `assignment_id` appears near potential fields | `assignment_id` belongs only to `assignment_record` | Realized assignment | Counterfactual potential keys do not depend on a realized assignment ID. |
| `potential_id` currently keyed by `z_t` | Key by `world_id/version, dgp_id/version, unit_id, baseline_history_ref, intervention_id/version, potential_arm, r_common_fingerprint` | Derived identity | Replace `z_t` in the potential key with `potential_arm`. Keep `R_common` as paired-process identity; do not include `R_assign` in potential identity. |
| `c_deploy_slot` and `entitlement_token_state` independently mutable | One evidence-backed `entitlement_evidence_ref` plus derived `k7_entitlement_state ∈ {1,0,?}` | Treatment evidence → derived predicate leaf | Token verifier derives K7 from issuer, token identity, package/target/opportunity/window scope, issue/expiry, validity and non-transferability. `C_deploy_slot` is a semantic projection of K7, not a second independently set field. |
| Token absence vs missing token evidence | `entitlement_evidence_status ∈ {PRESENT_VALID, ABSENT_CONFIRMED, PRESENT_INVALID, UNKNOWN}` | Observed structural evidence | Complete evidence of absence yields K7=FALSE; valid scoped token yields TRUE; confirmed invalid/expired/mis-scoped token yields FALSE; incomplete evidence yields UNKNOWN. Absence of a record is not by itself proof of absence. |
| `slot_id` vs `opportunity_id` | `deployment_opportunity_id` as canonical logical opportunity | Invariant baseline | Opportunity identity denotes the pre-existing claimable opportunity and has one owner/randomization unit. Use `physical_slot_id` only if a distinct physical slot truly exists, with an evidenced one-to-one/many-to-one relation; otherwise omit `slot_id`. |
| `slot_owner_id` vs `opportunity_owner_unit_id` | `opportunity_owner_unit_id` | Invariant baseline | Must identify the unit owning the opportunity. It must equal the randomization/interference unit, or the assignment unit must be elevated to the shared-resource cluster. |
| `request_process_id` vs `deployment_request_process_id` | Keep both, with explicit namespaces | Invariant processes | `service_request_process_id/version` describes exogenous eligible service demand. `deployment_claim_schedule_id/version` describes the ex-ante common request/opportunity to claim deployment. They are different processes and must never alias. |
| `deployment_request_id`, `scheduled_attempt_time`, `deployment_attempt_id`, actual event time | `deployment_claim_schedule` in shared baseline; actual `deployment_attempt_event` in each arm | Shared invariant vs downstream arm event | Store common scheduled request ID/time/rule/version/`R_common` once. An actual attempt/claim event may be absent, rejected or arm-specific and is never required in both arms. |
| `t_randomization`, `t_Z`, `intervention_applied_at`, `t_P`, scheduled opportunity and actual attempt time | `t_randomized`, `t_intervention_applied`, `t_predicate_evaluated`, `t_opportunity_scheduled`, optional `t_attempt_actual` | Distinct event clocks | Enforce baseline snapshot < randomization ≤ intervention application ≤ predicate evaluation < scheduled opportunity; any actual attempt follows its scheduled opportunity. Keep event, observation and ingestion clocks separate. |
| Generic P_tau names vs seven structural conditions | `candidate_membership_guard` + `k1_target_identity`, `k2_eligible_source_state`, `k3_compatibility_dependencies`, `k4_authorization`, `k5_integrity`, `k6_configuration_prerequisites`, `k7_entitlement` | Derived predicate inputs | Exactly seven tri-state, evidence-backed leaves plus a separate frozen candidate guard. Compatibility/dependency/configuration subconditions may be nested only if each remains individually evidenced and no prerequisite is lost or counted twice. |
| K1–K6 duplicated in baseline and potential-arm records | One immutable `unit_baseline` owner; arm predicates reference its evidence | Invariant inputs | Do not maintain independently mutable copies. Arm-level predicate output records reference the baseline field IDs/digests; only K7 evidence is arm-specific. |
| `R_common` vs `R_assign` | Separate `r_common_id/version/fingerprint` and `r_assign_id/version/fingerprint` | Paired exogenous process vs randomization | R_common couples exogenous potential processes; R_assign generates realized assignment. They are never interchangeable or seeded from the legacy theta_A bank. |
| `q_X` support vs `q_i` weight | Shared support identity in design; exact weights in evaluator/analysis contract | Invariant support vs evaluator-only | Both potential arms share membership/support. Keep exact weights evaluator-side and sealed from assignment and outcome generation. |
| `Need_preZ` and primary `theta_T(q_X)) | Reserved `need_truth_state/basis_ref` sidecar | Invariant reserved truth | Need_preZ is not a P_tau input, assignment covariate, filter, weight or primary-estimator adjustment. Layer B remains a separate governance decision. |
| `FunctionalState.admission_behavior` vs request-level ADMIT/NO_ADMISSION | Persistent B1 mode in FunctionalState; separate request decision event | Downstream truth vs event | Only a versioned controller projection may transition persistent mode. Individual request decisions do not themselves define the interval-level B1 state. |
| DGP truth, B1 truth, observed events, Analyzer evidence | Separate `dgp_truth`, `evaluator_truth`, `observed_event_stream`, `analyzer_evidence` access domains | Truth/evidence firewall | Analyzer receives only passive observed records/adjudication; no Generator or evaluator truth. Ideal-perfect-complete remains a proposed synthetic observation assumption, not direct truth access. |
| Direct `Z_T` potential identity vs current `potential_axis=Z/G_A` | New `DirectZTPotentialKey` wrapper with `potential_arm` | New identity interface | Do not modify/relabel existing D2-Z or G_A keys. A namespaced projection into low-level algorithms is conditional on preserving the direct key and provenance end to end. |

### 2.8.1 Canonical logical record nesting

```text
DirectZTExperiment
├── design_identity
├── unit_baseline[unit_id]
│   ├── invariant structural inputs K1–K6 + evidence
│   ├── deployment_opportunity + owner + non-rival resource manifest
│   ├── common deployment_claim_schedule + R_common
│   ├── service_request_process + ENABLED process + admission policy
│   └── q_X support membership
├── potential_pair[unit_id]
│   ├── arm_0 {potential_arm=0, K7 evidence, P_tau, derived T_acc, downstream refs}
│   └── arm_1 {potential_arm=1, K7 evidence, P_tau, derived T_acc, downstream refs}
├── assignment_record[unit_id, replicate_id]
│   ├── z_t, p_i, R_assign, observed_arm_ref
└── evaluator_bundle
    ├── q_X weights, both potential V_CONT truths, theta_T_truth
    └── access_control=EVALUATOR_ONLY
```

### 2.8.2 Required arm-difference semantics

The only allowed pre-deployment difference in the primary positive-support pair is the evidence-backed K7 entitlement state. The scheduled deployment claim opportunity is shared and identical; the actual claim/attempt and all later realization/controller events are downstream potential outcomes and may differ. The future validator must diff the complete canonical records, classify every difference and fail closed on unclassified fields.

### 2.8.3 Explicit non-freeze boundary

This delta resolves naming and ownership proposals only. It does not decide the final randomization unit/strata/probability, freeze `p_i=0.5`, establish opportunity non-rivality, prove the focal transformation's general mapping to TGCV-wide `T_acc`, close G2-T1/G2-T4, validate S3, or authorize implementation/execution.


## 2.9 P_tau binary truth and epistemic evidence status

This section controls the interpretation of the earlier shorthand “tri-state P_tau leaves”. TGCV's canonical Contribution Formalization Gate defines `P_tau(S,C,L) ∈ {0,1}` and requires deterministic truth for a frozen, sufficiently specified input tuple. Accordingly, **UNKNOWN is not a third truth value of P_tau**.

For each K1–K7 leaf, distinguish:
- `leaf_truth ∈ {0,1}`, present only when established by complete, authoritative evidence under the frozen rule;
- `leaf_evidence_status ∈ {ESTABLISHED_TRUE, ESTABLISHED_FALSE, UNRESOLVED}`;
- evidence references, authority, scope, completeness, as-of cutoff and rule version.

The aggregate predicate is:
- `P_tau_value=0` if any required K leaf is established FALSE;
- `P_tau_value=1` if all required K leaves are established TRUE and the candidate `tau` is in the frozen `U_tau);
- `P_tau_evaluation_status=UNRESOLVED` with no `P_tau_value` if no leaf is established FALSE but one or more required leaves are unresolved.

The candidate-membership guard `tau ∈ U_tau` is outside the K1–K7 conjunction. If candidate membership fails, the experiment's candidate-domain integrity gate fails; do not encode this as `P_tau=0`.

### 2.9.1 S/C/L ownership

K1–K7 are typed evidence projections of the canonical inputs, not new ontological primitives:

| Leaf | Canonical owner | Scope |
|---|---|---|
| K1 target/package identity and boundary | `tau` identity + `S_t` | Defined operation, target/service/boundary and package identity/digest |
| K2 eligible source state | `S_t` | Existing service/source state and absence of pre-existing focal capability |
| K3 compatibility/dependencies | `S_t,C_t,L` | Operation/target compatibility, dependencies/interfaces and version constraints |
| K4 authorization | `C_t,L` | Pre-existing principal/scope/permission and applicable authorization rule |
| K5 integrity | `C_t,L` | Artifact signature/digest/trust evidence and integrity rule |
| K6 configuration prerequisites | `S_t,C_t,L` | Pre-deployment configuration/schema/API state and declared constraints |
| K7 deployment entitlement | `C_t,L` | Evidence-backed entitlement over the same pre-existing opportunity, target, package and window |

The analytical level `L` must explicitly declare applicable admissibility, compatibility, integrity, authorization, dependency, configuration and resource constraints. K3/K6 may be nested only where their non-duplicative semantics and evidence ownership are explicit. The evaluator receives the frozen `S_t,C_t,L,tau` projection and evidence references, never the realized `z_t`, assignment ID or downstream outcomes.

### 2.9.2 Paired-world interpretation

For the primary positive-support `q_X), K1–K6 are established TRUE in the shared pre-assignment baseline. Arm 0 has K7 established FALSE from confirmed absence of a valid entitlement; arm 1 has K7 established TRUE from a valid, correctly scoped entitlement. Thus the intended determinate predicate pair is `P_tau(0)=0`, `P_tau(1)=1`. An unresolved token/evidence state is a preflight failure, not a coerced Boolean and not a third predicate truth.

**Disposition:** `CANONICAL_P_TAU_BINARY / EVIDENCE_UNRESOLVED_SEPARATE / S_C_L_LEAF_OWNERSHIP_PROPOSED / DESIGN_ONLY`.


### 2.9.3 Binary T_acc membership and unresolved predicate handling

`T_acc) membership is binary because it is derived from the canonical binary predicate:
- `P_tau_value=1` → membership TRUE/1;
- `P_tau_value=0` → membership FALSE/0;
- `P_tau_evaluation_status=UNRESOLVED` → no membership value is materialized; the direct accessibility snapshot is blocked for that potential.

Do not encode unresolved P_tau evidence as `accessible_state="?"` for `TAU-FOCAL`. The existing Reach engine may legitimately carry UNKNOWN for downstream applicability, relation, resource or enumeration states; that is distinct from the binary T_acc membership input. The direct Reach adapter may be invoked only with determinate 0/1 accessibility membership.


## 2.10 Minimal typed evidence-source contract for K1–K7

**Purpose:** convert the semantic leaves into a minimum auditable synthetic-world input contract without pretending that the current harness already contains these objects. The record names below are proposed types, not existing Python classes, real-world integrations, observed data, or approved schema freeze.

### 2.10.1 Shared evidence envelope

Every K-leaf evidence record must reference one immutable envelope with:

| Field | Required meaning |
|---|---|
| `evidence_id`, `evidence_type`, `schema_version` | Stable identity, typed assertion and schema version |
| `subject_ref`, `object_ref`, `scope_ref` | Exact subject/object and bounded scope of the assertion |
| `issuer_id`, `issuer_role`, `authority_rule_id/version` | Synthetic authority identity, role and rule under which it can assert this fact |
| `issued_at`, `valid_from`, `valid_until`, `as_of_cutoff` | Exact event/validity times and the evidence-completeness cutoff |
| `evidence_state` | `ESTABLISHED_TRUE / ESTABLISHED_FALSE / UNRESOLVED` |
| `source_record_refs`, `source_snapshot_digest` | Immutable supporting records and exact snapshot digest |
| `completeness_scope`, `completeness_attestation` | What the source searched/covers and how completeness is established |
| `rule_id/version`, `adjudication_digest` | Frozen deterministic truth rule and reproducible result digest |

An evidence envelope is admissible only if issuer authority, scope, validity, source completeness and provenance all validate. A missing record, empty query result, expired source, incomplete inventory or digest mismatch is UNRESOLVED unless an authoritative closed-world rule establishes a FALSE assertion.

The synthetic DGP may instantiate these authorities and records as deterministic synthetic inputs. It must not infer them from `Z_T`, `P_tau`, Reach, trajectory, deployment success, EventHistory, B1 or V_CONT. These are structural/evidence inputs to the experiment, not S3 observations. Any later Analyzer-facing observation of them remains subject to Gate 131 and the truth/evidence firewall.

### 2.10.2 Minimum typed evidence objects and leaf rules

| Leaf | Proposed typed source object | Minimum payload and authoritative source | TRUE rule | FALSE rule / unresolved boundary |
|---|---|---|---|---|
| K1 | `TargetPackageIdentityEvidence` | Frozen `TAU-FOCAL` transformation card; target service registry record; package identity/version and operation-to-target/boundary binding | Exact candidate, package, target, service, boundary and operation identities match the frozen card | Authoritative identity/boundary mismatch → FALSE; incomplete registry/card binding → UNRESOLVED |
| K2 | `EligibleSourceStateEvidence` | Pre-Z service-state snapshot plus complete package/capability inventory for the target | Service exists; focal package is absent, inactive and not already providing the focal capability at baseline | Authoritative evidence of service absence or pre-existing focal package/capability → FALSE; incomplete inventory or unknown service state → UNRESOLVED |
| K3 | `CompatibilityDependencyEvidence` | Versioned compatibility assessment; package target constraints; dependency lock/manifest; interface and API/schema version records | All required package-target compatibility, dependencies, interfaces and version constraints are satisfied at the frozen baseline | Any authoritative incompatible/missing required dependency/interface → FALSE; incomplete dependency closure or unresolved version → UNRESOLVED |
| K4 | `InstallationAuthorizationEvidence` | Pre-Z identity/access authority decision for the fixed principal/agent, operation set and target scope; role/policy/credential references | Same valid install/configure/activate authorization is established before assignment in both arms | Authoritative denial/revocation → FALSE; absent/incomplete authorization evidence → UNRESOLVED. Primary q_X requires TRUE |
| K5 | `ArtifactIntegrityEvidence` | Exact package artifact digest; signature; signer identity; trust-root/key status; verification rule and timestamp | Artifact digest matches K1 package version and signature verifies under the frozen trusted issuer/key policy | Authoritative digest/signature/trust failure → FALSE; missing signature, unavailable trust status or incomplete chain → UNRESOLVED |
| K6 | `ConfigurationPrerequisiteEvidence` | Pre-deployment target configuration snapshot; versioned schema/API/configuration prerequisite manifest; deterministic compatibility checks | All declared pre-deployment configuration/schema/API prerequisites are satisfied without changing the target | Any authoritative unmet prerequisite → FALSE; incomplete config snapshot or unknown prerequisite → UNRESOLVED |
| K7 | `DeploymentEntitlementEvidence` plus `OpportunityRegistrySnapshot` | Separate scheduler entitlement authority; token registry; pre-existing opportunity identity/owner/window; exact claim-only token scope | Arm-specific valid, signed, unexpired, non-transferable token matches the exact package/target/opportunity/window and is claim-only | Authoritative complete registry establishes no valid token, or a token is authoritatively invalid/mis-scoped → FALSE; incomplete registry/scope/issuer evidence → UNRESOLVED |

### 2.10.3 Canonical record nesting and source ownership

Use one minimal record family rather than seven independent subsystems:

- `DirectZTUnitBaselineEvidence`: immutable pre-Z record owning K1–K6 evidence references, candidate-card reference, target/service identity, common opportunity and resource manifests, common claim-request schedule and `R_common` identity.
- `DirectZTArmEntitlementEvidence`: one arm-specific K7 evidence reference and the corresponding authoritative registry snapshot; it contains no install privilege, role or resource allocation.
- `DirectZTPredicateEvidenceBundle`: references the shared baseline bundle and one arm entitlement bundle, then stores the seven adjudicated leaf states, evidence references, rule version, candidate guard and predicate digest.
- `DirectZTAssignmentRecord`: separately stores realized randomization `z_t` and `R_assign`; it is not an input to the predicate evaluator.

K1–K6 evidence IDs and digests must be byte-identical across the two potential records. Only K7 entitlement evidence may differ before the predicate evaluation. The opportunity, scheduler, agent, request schedule, resource/allocation manifest, principal, K4 authorization, package artifact and all baseline clocks remain shared.

### 2.10.4 Positive-support q_X preflight

A unit may enter the frozen primary positive-support `q_X` only from pre-assignment evidence that K1–K6 are each established TRUE, the candidate guard is valid, the opportunity is pre-existing and the randomization unit matches its non-rival allocation/interference unit. This is a pre-treatment design-support rule; it is not a Need_preZ filter.

For each such unit, both potential entitlement evidence records must be constructible under the same frozen opportunity:
- arm 0: authoritative complete registry snapshot establishes no valid claim entitlement (K7 FALSE);
- arm 1: the separate scheduler authority issues and verifies the exact claim-only entitlement (K7 TRUE).

If either arm's evidence cannot be established, the unit fails structural preflight before assignment. Do not alter q_X after observing downstream outcomes. The intended predicate pair is then binary and determinate: `P_tau(0)=0`, `P_tau(1)=1`, with corresponding binary `T_acc) membership. This is a design target, not a result already established in source.

### 2.10.5 K3/K6 and K4/K7 non-overlap tests

- K3 answers whether the package and target can technically work together; K6 answers whether this target's pre-deployment configuration state satisfies the package's declared prerequisites. A dependency/API requirement may be referenced by both only if its canonical owner is assigned once and no prerequisite is double-counted.
- K4 answers whether the fixed principal may install/configure/activate; K7 answers whether the package may claim the one opportunity. The K7 issuer cannot issue K4 credentials, and the installer must re-check K4 independently after claim acceptance.
- K5 verifies the artifact and trust chain; K1 identifies which artifact is intended. A matching name or digest alone does not establish signature integrity.
- K2 establishes the source state before intervention; it must not be inferred from a failed deployment attempt.

### 2.10.6 Implementation boundary

Current inspected C10-S source does not contain these typed evidence objects, authority namespaces, completeness attestations, or independent truth evaluators. Existing structural atoms, generic digests, route predicates, PROFILE identity and EventHistory provenance are not substitutes for them.

**Disposition:** `MINIMAL_TYPED_EVIDENCE_CONTRACT_PROPOSED / K1_K7_DOMAIN_SOURCE_OBJECTS_NOT_IMPLEMENTED / PRIMARY_QX_PREFLIGHT_RULE_SPECIFIED / SOURCE_COVERAGE_NOT_PASS / DESIGN_ONLY`.

No Python classes, schema freeze, validators, tests, fixtures, DGP/data, calibration, assignments, seed/roster, workflow dispatch or scientific execution are authorized or performed by this section.


### 2.10.7 Explicit analytical-level L record

The shared evidence envelope's `scope_ref` is not a substitute for the canonical analytical level `L). The design must carry one frozen `AnalyticalLevelDefinition` with:
- `analytical_level_id/version`;
- system/service boundary and unit-of-analysis definition;
- declared transformation granularity and operation scope for `TAU-FOCAL`;
- applicable admissibility, compatibility, dependency, integrity, authorization, configuration and resource constraints;
- explicit inclusions/exclusions and domain-specific assumptions;
- candidate-universe and predicate-rule references;
- effective time and immutable content digest.

K1–K7 evidence is interpreted relative to this same L definition in both potential worlds. The evidence envelope's `scope_ref` points to the specific bounded assertion scope within L; it does not define or silently modify L. Any change to L, its boundary, applicable constraints or transformation granularity creates a different intervention/predicate version and cannot be introduced in one arm only.

**S/C/L alignment:** K1–K2 principally instantiate `tau/S_t); K3 and K6 project jointly from `S_t,C_t,L`; K4, K5 and K7 project from `C_t,L), with K5 bound to the exact `tau)/package artifact. The evidence objects do not replace the canonical inputs: they provide auditable, typed evidence for the declared `(S_t,C_t,L,tau)` tuple.


## 2.11 Pre-deployment field closure across the four evidence contracts

**Review basis:** manifest §§4–6 and 10; field dictionary §§2.8–2.10; source coverage §§16–19; existing `FunctionalState`, `EventHistory`, `EventHistoryGenerationSpec`, `IntervalGrid`, `adjudicate_intervals`, structural snapshot/Reach code and `RCommonPairCertificate`. This is a design-level ownership closure, not a frozen executable schema.

### 2.11.1 Four-record ownership matrix

| Manifest field/group | Canonical owner | Evidence/source and cutoff | Rule / disposition |
|---|---|---|---|
| World/DGP/intervention/`tau`/`U_tau`/predicate identities and versions | `DirectZTDesignIdentity` (design header; governance-owned) | Frozen design artifacts and transformation card; before any potential construction | Immutable IDs/digests; candidate `tau) membership checked independently of assignment |
| Boundary, target/service identity, package identity/version/artifact | `DirectZTUnitBaselineEvidence` → K1 | Target/service registry, approved transformation card and immutable package manifest; pre-Z cutoff | Exact target, service, boundary, operation and package match; mismatch FALSE, incomplete binding UNRESOLVED |
| Source state and focal-capability absence | `DirectZTUnitBaselineEvidence` → K2 | Complete pre-Z service/package/capability inventory and source snapshot | Service exists and focal capability is absent; authoritative counter-evidence FALSE; incomplete inventory UNRESOLVED |
| Compatibility, dependency closure and interfaces | `DirectZTUnitBaselineEvidence` → K3 | Versioned compatibility matrix, dependency lock/manifest, API/schema/interface records; pre-Z cutoff | All declared constraints satisfied; authoritative incompatibility FALSE; incomplete closure UNRESOLVED |
| Install/configure/activate authority | `DirectZTUnitBaselineEvidence` → K4 | Fixed principal/agent, role, policy, credential and target-scope decision from independent IAM/target authority; pre-Z cutoff | Must be established TRUE and byte-identical across arms; K7 cannot issue or modify it |
| Artifact integrity | `DirectZTUnitBaselineEvidence` → K5 | Package digest, signature, signer and trust-root/key status; pre-Z cutoff | Signature/digest/trust rule passes; authoritative failure FALSE; unavailable trust evidence UNRESOLVED |
| Target configuration prerequisites | `DirectZTUnitBaselineEvidence` → K6 | Frozen target configuration plus package-declared schema/API/config prerequisite manifest; pre-Z cutoff | All prerequisites satisfied; authoritative unmet prerequisite FALSE; incomplete snapshot UNRESOLVED |
| Analytical level, boundary, unit and admissibility constraints | `AnalyticalLevelDefinition` | Governance-frozen L record, effective before predicate evaluation | Version/digest fixed across both arms; evidence `scope_ref` only narrows an assertion within L and cannot replace L |
| Pre-existing opportunity ID, owner, window, scheduler and existence | `DirectZTUnitBaselineEvidence` → opportunity registry section | Authoritative synthetic opportunity registry and scheduler snapshot; pre-Z cutoff | Opportunity must exist before randomization; owner maps to final assignment/interference unit |
| Non-rivality, resource/tool/operator/queue/priority/capacity manifests | `DirectZTUnitBaselineEvidence` → resource/interference section | Complete resource-allocation and ownership manifests, including shared-resource cluster; pre-Z cutoff | Identical across arms and non-rival at the chosen assignment unit; any shared resource requires cluster randomization or redesign |
| Common claim-request schedule and scheduled opportunity time | `DirectZTUnitBaselineEvidence` → claim-schedule section | Frozen schedule rule, request identity and opportunity window; before assignment | Same exogenous claim-request schedule in both potential worlds; it is not the actual attempt event |
| Common exogenous pairing identity | Pair-level `DirectZTCommonRandomnessCertificate`, referenced by baseline and both potential records | Frozen R_common regime, coupling rule and exogenous-draw commitments; before potential outcome generation | Exact common-R fingerprint across arms; distinct from R_assign; no reuse of legacy theta_A bank or seed identities |
| Arm label and K7 entitlement | `DirectZTArmEntitlementEvidence` | Separate scheduler entitlement issuer and complete token-registry snapshot; post-intervention, pre-opportunity | Arm 0 ABSENT_CONFIRMED; arm 1 PRESENT_VALID, exact claim-only scope; unresolved registry is a preflight failure |
| `C_deploy_slot` / entitlement projection | Derived field in `DirectZTArmEntitlementEvidence` | Derived only from verified K7 evidence | Never hand-set independently of token verification; cannot grant K4, resources, privilege or priority |
| Candidate membership guard and K1–K7 leaf results | `DirectZTPredicateEvidenceBundle` | Frozen U_tau catalogue, baseline evidence refs and arm K7 evidence; at `t_predicate_evaluated) | Guard separate from conjunction; leaf truth binary when established, evidence status may be UNRESOLVED |
| `P_tau) value/status, rule version, evidence refs and digest | `DirectZTPredicateEvidenceBundle` | Deterministic evaluator over S_t,C_t,L,tau evidence; post-assignment/intervention, pre-opportunity | Any established false leaf → 0; all seven true plus valid candidate membership → 1; otherwise no value/UNRESOLVED; evaluator does not read Z_T label or outcomes |
| Derived T_acc membership and structural snapshot reference | Direct potential record, referencing `DirectZTPredicateEvidenceBundle` | Derived from U_tau and P_tau only | Binary 0/1; unresolved P_tau blocks structural snapshot; no UNKNOWN membership input |
| Need_preZ truth, stipulation and S7 observation sidecar | Separate `NeedPreZBaselineSidecar`, not one of K1–K7 or P_tau | DEC-C10-095…103 reserved stipulation at t−1; distinct S7 evidence/coverage record | Not a P_tau input, assignment covariate, filter, weight or primary-estimator adjustment; Layer B still requires formal decision |
| Service ENABLED process, service request process and admission policy | Immutable functional-mechanism definition referenced by baseline; realized paths are downstream potential outcomes | Frozen ex-ante mechanism definitions and common-R exogenous processes | Not P_tau inputs and not altered by Z_T; service requests are distinct from deployment claim requests |
| Assignment probability and realized assignment | `DirectZTAssignmentRecord` (separate from all four evidence records) | Approved randomization design and R_assign; assignment time | Known 0<p_i<1 at final randomization unit; p_i=0.5 candidate only; Z_T never enters predicate inputs |
| q_X support membership and weights | Support membership in design/baseline index; exact q_X weights in evaluator-only bundle | Frozen target support before assignment; weights sealed from Generator/Analyzer | Do not put mutable q_i weights in unit baseline. If q_i denotes per-unit mass, it belongs only to evaluator-side q_X weights |
| Reach, trajectory, actual claim/attempt, receipt, install, configuration, activation, controller and EventHistory | Downstream potential record / direct-Z_T adapters | Post-predicate events and existing generic EventHistory provenance | Not pre-deployment evidence and never P_tau inputs; actual attempt is optional and arm-specific |
| B1, V_CONT truth and theta_T truth | Evaluator-only outcome bundle | Existing B1 rule, IntervalGrid and adjudicator applied to complete potential EventHistory | Keep truth separate from observed S3 and Analyzer output; Gate 154 scope remains admission-behaviour continuity only |

### 2.11.2 Canonical names and clock rules

Use these names consistently:
- `deployment_claim_schedule_id/version` for the common ex-ante claim schedule;
- `scheduled_deployment_request_id` and `scheduled_opportunity_time` for its scheduled request/opportunity;
- `deployment_attempt_id/time` only for an actual downstream attempt, if one occurs;
- `service_request_process_id/version` for eligible service demand, never for entitlement claims;
- `t_baseline_snapshot < t_randomized ≤ t_intervention_applied ≤ t_predicate_evaluated < t_scheduled_opportunity ≤ t_actual_deployment_attempt` when an actual attempt exists.

Do not use the ambiguous `t_Z` as a single timestamp for both randomization and intervention application. Do not put an actual attempt timestamp in the shared baseline or require an attempt in both arms.

### 2.11.3 Required additional wrappers and boundary decisions

The four named records are not, by themselves, the complete end-to-end experiment schema. They require separate wrappers:
1. `DirectZTDesignIdentity` for frozen world/DGP/intervention/`tau`/`U_tau`/predicate/B1/grid/observation identities;
2. `DirectZTCommonRandomnessCertificate` for the common exogenous coupling identity, separate from assignment randomness;
3. `DirectZTPotentialKey` and potential-outcome record for `potential_arm), Reach/trajectory/EventHistory and downstream outcomes;
4. `DirectZTAssignmentRecord` for realized `z_t), known `p_i), R_assign and observed-arm reference;
5. evaluator-only q_X weight/truth bundle;
6. separate Need_preZ/S7 sidecar and observed-evidence/Analyzer boundary.

The existing `RCommonPairCertificate` is g_A-specific (its fingerprints are named g_A0/g_A1); it is not a direct-Z_T certificate. Reuse its general pairing principle only through a new typed direct-Z_T wrapper. Do not reuse the historical theta_A seed bank or conflate common exogenous coupling with assignment randomness.

### 2.11.4 Residual closure blockers

The field owners and intended rules are now mapped, but the following are not established by current source:
- authoritative synthetic evidence constructors/registries and completeness attestations for K1–K7;
- a real pre-existing non-rival opportunity and owner-to-randomization-unit proof;
- exact resource/tool/operator/queue invariance manifests;
- final L content and digest;
- an explicit R_common coupling algorithm and direct-Z_T certificate;
- final q_X support/weights and final assignment/interference unit;
- the Layer B formal decision;
- direct-Z_T structural, Reach, trajectory and functional/EventHistory adapters;
- ideal-perfect-complete observation implementation and Analyzer truth firewall.

**Disposition:** `FIELD_OWNERSHIP_MAPPED / FOUR_EVIDENCE_RECORDS_INSUFFICIENT_ALONE_FOR_END_TO_END_SCHEMA / ADDITIONAL_IDENTITY_AND_RANDOMNESS_WRAPPERS_REQUIRED / SOURCE_COVERAGE_NOT_PASS / DESIGN_ONLY`.

No schema is frozen, no code/tests/fixtures/DGP/data/calibration/assignments/roster are created, and no workflow or scientific execution is authorized or performed by this section.


## Addendum — Randomization-cluster and composite EventHistory reconciliation (2026-12-01)

This addendum reconciles the earlier field proposals with the semantic closure in C10S_DIRECT_ZT_RANDOMIZATION_UNIT_AND_COMPOSITE_EVENTHISTORY_SEMANTIC_CLOSURE_DRAFT_001.md. Where earlier sections say that unit_id is the randomization unit, or define p_i at service-unit level, this addendum supersedes that wording for the direct-Z_T design. It does not change legacy D2 or g_A contracts.

### A. Separate service-unit and randomization-cluster identities

- service_unit_id identifies each B1/UE service unit and its baseline history.
- interference_cluster_id identifies the complete deployment-opportunity/resource-sharing cluster and is the independent randomization unit.
- cluster_member_service_unit_ids is the immutable, exhaustive membership list for the cluster.
- opportunity_owner_cluster_id must equal interference_cluster_id. opportunity_id is unique to the cluster; it need not be unique to each member service unit.
- realized assignment z_t and assignment probability p_c are keyed by interference_cluster_id and replicate_id, not by service_unit_id.
- each member service unit retains its own q_X mass q_i and its paired potential V_CONT outcomes under the cluster-level intervention. The cluster outcome is the q_X-normalized weighted mean of member outcomes.
- q_c is derived as the sum of member q_i values. Do not copy q_c into every member record or treat members as independent assignments.

A singleton cluster is valid only when non-rivality and no spillover are established for the deployment opportunity, scheduler, operator/staff, constrained resources and mutable support. Otherwise all affected service units belong to the same cluster.

### B. Direct potential and estimator identity

The direct potential key must bind world/DGP, intervention, interference_cluster_id, cluster membership digest, potential_arm, R_common identity and structural/predicate versions. It must not be keyed by a legacy unit-level randomized assignment or by a g_A vector identity.

The evaluator computes member V_CONT potential outcomes and aggregates them to Y_c(z) using fixed q_i/q_c weights. The primary target remains the q_X-weighted service-unit effect, equivalently the cluster-weighted sum over q_c. The observed estimator uses p_c and cluster assignment records. Exact stratified/cluster variance remains open until the assignment design is frozen.

### C. Composite FunctionalHistory inputs

The direct EventHistory generator accepts a typed composite input containing:
1. one common D2 background-stage identity/digest and its frozen potential-stage fields, identical across paired Z_T arms;
2. exact direct-Z_T trajectory potentials keyed by cluster, service unit, potential arm and target, bound into the downstream deployment-realization record;
3. one cluster-shared claim schedule/actual attempt and installation/configuration/activation/controller state;
4. the pre-specified controller read time and the independent ENABLED input at that time, with common source reference and SHA-256 evidence per service unit across arms;
5. the common initial FunctionalState, ENABLED/request processes, rule-set version and event ordering.

Rule selection is **D2 + DEPLOYMENT only**. A DEPLOYMENT rule may map an actual controller_output (ADMIT/NO_ADMISSION) to admission behavior; it cannot set ENABLED and cannot predicate on Z_T, K7, P_tau, T_acc, Reach or trajectory fields. Direct trajectory potentials are upstream inputs to deployment realization, not FunctionalHistory state-writing rules. G_A/G_M/TRAJECTORY rules are excluded from the primary direct-Z_T EventHistory path. The materializer derives ENABLED from the common D2 process and checks the recorded controller input; same-time ENABLED/controller ordering requires explicit suborders. D2 and g_A legacy outputs must remain unchanged.

### D. Revised field semantics

The existing opportunity_owner_unit_id and descriptions saying “must equal randomization unit” are to be interpreted as opportunity_owner_cluster_id for direct-Z_T assignment. Retain a service-unit owner reference separately only where the resource manifest genuinely assigns ownership at that finer level. This avoids conflating the B1 measurement unit with the independent randomization unit.

**Status:** design reconciliation only; proposed fields are not implemented or frozen.
