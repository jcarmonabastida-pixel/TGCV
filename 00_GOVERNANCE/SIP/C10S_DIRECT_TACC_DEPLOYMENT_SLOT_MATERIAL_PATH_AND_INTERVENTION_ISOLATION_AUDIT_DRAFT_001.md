# C10-S — Deployment Slot Material-Path and Intervention-Isolation Audit (Draft 001)

**Status:** READ-ONLY DESIGN AUDIT — CONDITIONAL / NOT FROZEN / NOT APPROVED FOR IMPLEMENTATION OR EXECUTION  
**Date:** 2026-12-01  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Scope:** `TAU-FOCAL`, `PKG-FOCAL-v1`, `C_deploy_slot`, direct intervention `Z_T).  
**Governance:** `00_GOVERNANCE/README.md` on main; RMA v3.38; Evidence→Claim Matrix v1.47; traceability v3.38; C09 bounded support; C10 `ΔT_acc → ΔV` OPEN.  
**Execution boundary:** no code, tests, DGP/data, calibration, assignments, roster, workflow dispatch or scientific execution changed/run. No main/canonical governance write.

## 1. Executive conclusion

The existing specification defines the deployment slot as an exclusive entitlement whose intended consequence is structural admissibility of installing/configuring/activating `PKG-FOCAL-v1`. It also explicitly prohibits the slot from being a disguised increase in compute, staffing, budget, authorization, information, demand, service capacity or operational support.

However, the repository does **not yet operationally define the slot as a resource-neutral entitlement**, nor does it provide an exhaustive component manifest demonstrating that every dependency needed by deployment is invariant across arms. The prior assertion that only `C_deploy_slot` changes is therefore a design target, not a verified property of the proposed synthetic intervention.

**Disposition: CONDITIONAL.** A clean isolated-accessibility intervention is semantically possible if `C_deploy_slot` is implemented as a narrowly scoped scheduler/deployment eligibility token (a permission to consume a pre-existing, identical deployment opportunity), with all material resources and services already present and held invariant. If the “slot” includes additional compute, storage, network, staff time, operator assistance, budget, privileged authorization, service capacity, or a changed deployment window, it is a multi-component intervention. Its total effect may still be estimable as `θ_T_pkg`, but it cannot be called isolated `θ_T` without separately identifying/bounding those paths. The legacy `θ_A` label is reserved for DEC-C10-103 and is not the estimand in this new direct-Z_T design.

## 2. Intervention pair: precise proposed semantics

The intervention should not create a deployment environment or provision a new resource. Define:

- **Common environment:** the target system, deployment agent, package registry, signed package artifact, deployment toolchain, scheduler, configuration interface, credentials/authorization, pre-existing compute/storage/network, operator process, service request stream and service-enabled process exist identically in both arms.
- **Common opportunity:** one fixed deployment window and one pre-existing deployment execution opportunity are available to both arms, whether or not the focal package is eligible to claim it.
- **Treatment coordinate:** `C_deploy_slot` is a binary, exclusive entitlement/eligibility token in the scheduler for the focal package/target/window.
- **Z_T=0:** the focal package has no entitlement token and cannot claim the common deployment opportunity during the fixed window.
- **Z_T=1:** the focal package has the entitlement token and can claim the same common deployment opportunity during the same fixed window.
- **No treatment-created resources:** entitlement does not add execution capacity, extend the window, change queue priority for unrelated workloads, allocate staff, grant package integrity or compatibility, or change authorization.
- **Downstream:** if eligible, an ordinary deployment request may be made and may succeed, fail, time out, be rejected, roll back or never be attempted. These are post-accessibility events and are not guaranteed by the token.

This is a candidate operational definition, not an already existing implementation fact. The synthetic DGP must encode it explicitly and verify the arm-difference manifest.

### 2.1 Minimum typed entitlement record (required before implementation)

The entitlement cannot be represented as a bare treatment Boolean. The following references must exist in the invariant baseline and arm-specific entitlement record:

| Field | Type / constraint | Causal role |
|---|---|---|
| `opportunity_id` | Immutable ID; unique to one independently randomized service unit | Identifies the pre-existing opportunity; must not be created by Z_T |
| `opportunity_owner_unit_id` | Must equal the randomization unit's owner | Establishes allocation ownership |
| `opportunity_exists_preZ` | Evidence-backed TRUE | Confirms the opportunity exists before assignment |
| `opportunity_window_id/version` | Frozen immutable reference | Same fixed window in both arms |
| `scheduler_id/version` | Frozen immutable reference | Same scheduler and claim rules in both arms |
| `deployment_agent_id/version` | Frozen immutable reference | Same automated agent/toolchain in both arms |
| `entitlement_scope` | Exact package + target + opportunity + window tuple | Prevents broader permission or priority changes |
| `entitlement_token_state` | Arm-specific `ABSENT/PRESENT/UNKNOWN` | The sole assigned structural coordinate |
| `entitlement_token_ref` | Immutable token reference when PRESENT; explicit ABSENT otherwise | Evidence of the actual scheduler entitlement |
| `token_validity_evidence_ref` | Verifiable evidence of scope, issuer, validity and non-transferability | Supports K7 independently of Z_T label |
| `resource_manifest_digest` | Same digest across arms | Demonstrates no resource creation or allocation change |
| `allocation_manifest_digest` | Same digest except entitlement state | Demonstrates same underlying opportunity and ownership |
| `interference_cluster_id` | Immutable allocation/interference unit | Must match the randomization unit where opportunities/resources are shared |

The entitlement is K7 in the consolidated predicate. K1–K6 must be established TRUE in the primary positive-support pair; K7 alone differs. Candidate membership `TAU-FOCAL ∈ U_tau` is a separate, invariant guard, not an assigned leaf. The aggregate predicate is tri-state: any evidenced FALSE leaf yields FALSE; otherwise any UNKNOWN leaf yields UNKNOWN; all seven leaves TRUE plus candidate membership TRUE yields TRUE.

**Non-rivality rule:** independently randomized service units must not share an `opportunity_id`, mutable scheduler capacity, operator allocation or any resource whose use by one unit changes another unit's access/outcome. If that cannot be established, the assignment unit is the shared interference cluster, not the individual service instance.


## 3. Material-path inventory

Classification:
- **I — invariant:** same object/state/process in both potential arms.
- **A — accessibility-defining coordinate:** the one intended assigned structural difference.
- **D — downstream realization:** may differ as a consequence of access, but is not an input to `P_tau`.
- **C — co-intervention/direct-path risk:** if changed by assignment other than through the defined access eligibility, isolated-accessibility attribution is blocked or requires a separate design.

| Component | Required semantics / evidence | Class | Audit finding |
|---|---|---:|---|
| Target service/system and deployment boundary | Same immutable target ID, baseline config and boundary | I | Must be fixed in the world manifest |
| `TAU-FOCAL` candidate and `U_tau` | Same predeclared candidate universe and transformation semantics | I | Ex-ante, treatment-blind |
| `PKG-FOCAL-v1` artifact | Same bytes, version, signature and registry location | I | Artifact digest required |
| Compatibility metadata | Same target/package compatibility result | I | Must be pre-Z and evidence-backed |
| Installation authorization | Same principal, scope, role and authorization decision | I | Must not be granted by Z_T |
| Signature/integrity validation | Same trust root and validation process | I | Not a treatment component |
| Deployment toolchain/agent | Same scheduler, installer, orchestrator, API and versions | I | No arm-specific tooling |
| Deployment execution opportunity | Same pre-existing opportunity, duration and window | I | No extra window or faster queue |
| Dedicated entitlement token | Binary eligibility to claim the common opportunity | A | Only intended treatment coordinate |
| Compute, CPU, memory, storage | Same pre-existing resource pool and limits | I/C | If slot provisions/adds any, direct co-intervention |
| Network, bandwidth, connectivity | Same routes, bandwidth, firewall and endpoints | I/C | If entitlement opens a new path or capacity, co-intervention |
| Staff/operator/skills | Same operator availability, effort budget, training and support | I/C | Extra human support is a co-intervention |
| Budget/price/cost allocation | Same costs, credits and financial constraints | I/C | Cost changes are material |
| Privileges/credentials | Same authority and credential set | I/C | Slot must not implicitly grant install authorization |
| Package dependencies/libraries | Same versions and availability | I | Missing dependency must not be treatment-specific |
| Configuration/interface prerequisites | Same APIs, schemas, endpoint and service contract | I | Must be pre-Z and testable |
| Service capacity / request demand | Same capacity, request process and load | I/C | No demand shaping or extra service capacity |
| Service ENABLED/DISABLED process | Same exogenous state process | I | Module reads state; does not control it |
| Admission policy and eligible request definition | Same policy/version and eligibility rule | I | Frozen independently of B1 |
| Deployment attempt / actor / request | May or may not occur after entitlement | D | Must be event-recorded, not guaranteed |
| Receipt and integrity result | May fail or be delayed | D | Separate from accessibility |
| Installation/configuration/validation | May succeed, partially succeed or fail | D | No automatic success from Z_T |
| Activation and policy synchronization | May succeed, fail, stale or roll back | D | No automatic B1 compliance |
| Controller runtime/fault state | Post-activation operational process | D | Must allow faults/adverse response |
| Admission decisions / FunctionalState | Generated by actual controller and independent service state | D | No direct assignment-to-score shortcut |
| EventHistory / B1 / V_CONT | Downstream record and adjudication | D | Evaluator remains assignment/package blind |

## 4. Direct-path tests the DGP must satisfy

The following are design-time invariants, not yet executable tests:

1. **Resource equivalence:** both arms expose identical compute, storage, network, deployment agent, operator capacity and service resources.
2. **Authorization equivalence:** package installation authority is pre-existing and identical; entitlement token is not an authorization grant.
3. **Opportunity equivalence:** same fixed window, scheduler and execution opportunity; no arm-specific priority or queue delay for unrelated work.
4. **No demand/service effect:** the entitlement does not change request arrival, service-enabled state, service capacity or admission policy.
5. **No information effect:** no arm-specific information, training, notification or configuration guidance is supplied to the operator.
6. **No cost/support effect:** no budget, credit, staff support or operational assistance is added by treatment.
7. **No downstream leakage:** `P_tau` reads only the pre-assignment frozen structural conditions and the assigned entitlement state; it cannot read attempt, receipt, install, activation, controller, EventHistory, B1 or V_CONT.
8. **Failure permissibility:** the same post-accessibility failure mechanisms are possible under Z_T=1; Z_T=1 must not deterministically imply installation or B1 success.
9. **Interference:** if the entitlement reserves a shared slot and prevents another unit using it, the randomization unit must be the shared slot/queue cluster or interference must be explicitly modelled. A per-service independent assignment is invalid under shared capacity.
10. **Crossover/contamination:** no alternate route, manual bypass, pre-existing package installation or cross-arm slot transfer may silently change the intended contrast.

11. **Attempt-process invariance:** the deployment-request/attempt schedule is generated independently of Z_T and is identical across paired potential worlds under the same `R_common`. The same request may be issued in both arms; without entitlement it is rejected/not claimable, while with entitlement it may proceed. Do not let token visibility, operator notification, extra prompting or assignment-dependent attempt propensity create a second treatment path.
12. **No assignment-to-attempt shortcut:** Z_T must not directly trigger an attempt, install, activation, controller decision or B1 state. The entitlement changes claimability; the common attempt process and downstream event mechanisms determine what happens next.
13. **P_tau structural derivation:** K7 is TRUE only from the actual entitlement/token evidence bound to the pre-existing opportunity, not from copying the Z_T assignment label. The independent predicate evaluator must recompute K1–K7 and candidate membership for both potential arms before any attempt.

Any failed invariant is either a redesign item or a declared co-intervention/direct path. It must not be waived in prose.

## 5. Consequences for estimands

### 5.1 If the narrow entitlement definition passes

The intervention has a plausible single structural coordinate that changes the pre-deployment admissibility predicate and derived `T_acc`, while the deployment environment and downstream operating conditions are invariant. Under adopted D5.2-S, the randomized total effect of this intervention is the primary causal estimand `θ_T(q_X)`; no separate mediation estimator is required merely to identify that total effect. The contrast may support a bounded causal effect of the specified structural accessibility intervention, conditional on:
- verified first stage `Z_T → P_tau → T_acc`;
- common q_X and common-R;
- no interference/crossover;
- resource and authorization invariance;
- a valid independent outcome mapping and evaluator.

It still does not establish a general effect of all possible accessibility changes or a natural indirect effect.

### 5.2 If the slot provisions a material resource or privilege

If the slot includes compute/storage/network capacity, staff/operator support, privileged authorization, budget, a changed deployment window, queue priority or service capacity, the assignment is a package intervention. The total assigned-package contrast can be labelled `θ_T_pkg`; isolated `θ_T` cannot be interpreted as isolated `θ_T` unless the extra component is separately randomized, measured under defensible identification assumptions, or bounded.

### 5.3 V_CONT and Value boundary

The outcome remains `V_CONT`, interpreted only through the already accepted bounded mapping to the specified Value dimension: continuity of service-admission capability under the Gate 128 acceptance. It is not the entirety of TGCV Value. A positive `V_CONT) contrast must be causally attributable under the intervention design and must not be described as proof of all Value construction, a universal accessibility effect, or C10 closure.

## 6. Findings against existing repository specification

- The structural accessibility specification already states that the slot must not be disguised compute, staffing, budget, authorization, information, demand, service capacity or operational support.
- The functional specification requires the full condition set to include compatibility, integrity, authorization, slot availability, configuration prerequisites and dependencies/interfaces.
- The functional specification explicitly requires an event protocol for actor, artifact/version, request, receipt, validation, installation, retries, partial failure, rollback, background provision and crossover.
- The functional specification explicitly allows residual/direct-path scenarios in which resources, enabled-state policy, request volume, staffing or compute change, and requires abstention or bounding.
- The intervention reconciliation requires all changed fields to be classified as accessibility-defining, downstream, or unintended co-intervention/residual path.
- The source compatibility audit does not establish that the current DGP implements the resource-neutral slot or the complete `P_tau(S,C,L)` mapping. The slot semantics remain a proposal.

Therefore the documents already contain the high-level exclusion principle and many candidate components. What was missing was the operational interpretation of the entitlement and the arm-by-arm material-component inventory. This audit supplies that proposed interpretation and inventory; it does not prove the DGP satisfies it.

## 7. Required decisions before implementation

1. Approve or reject the **resource-neutral entitlement** interpretation of `C_deploy_slot` above.
2. Freeze the exact slot owner, token scope, scheduler, deployment window, common opportunity and interference unit.
3. Provide a machine-readable arm-difference manifest proving only the entitlement coordinate changes before deployment.
4. Freeze the common resource/permission/dependency manifest and evidence references.
5. Specify deployment event protocol and post-accessibility failure mechanisms independently of V_CONT.
6. Reconcile `theta_T_pkg) versus DEC-C10-103 `theta_A) after the material-path audit and first-stage contract are frozen.

No source code or DGP is changed by this audit. If any material component cannot be held invariant, retain `θ_T_pkg` or redesign with a second randomized factor; do not claim isolated `θ_T`.

## 8. Next operation

Before writing implementation code, perform a **read-only causal isolation gate review** against the schema contract above. Confirm that the proposed opportunity is pre-existing and unique to the randomization unit, that the entitlement is evidenced rather than represented as a naked Boolean, and that the deployment-attempt process is assignment-independent. Then authorize a schema-only two-arm diff validator as a separate technical step. The validator must compare the complete canonical records, prove that only K7/token state differs before deployment, independently recompute P_tau, and fail closed on any other difference. This remains design/schema validation; it must not generate the scientific roster, DGP outcomes, calibration data or run the experiment.

**Disposition:** `CONDITIONAL_RESOURCE_NEUTRAL_SLOT / MATERIAL_COMPONENT_INVENTORY_DEFINED / ARM_MANIFEST_NOT_YET_VERIFIED / DESIGN_ONLY`.
