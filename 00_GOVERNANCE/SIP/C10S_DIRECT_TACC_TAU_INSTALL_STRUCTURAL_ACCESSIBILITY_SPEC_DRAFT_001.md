# C10-S — Direct T_acc: TAU-FOCAL Installation / Structural Accessibility Specification (Draft 001)

**Status:** DESIGN DRAFT — SEMANTICALLY CONSOLIDATED / NOT FROZEN / NOT APPROVED FOR IMPLEMENTATION OR EXECUTION  
**Date:** 2026-12-01  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Canonical basis:** RMA v3.38; Evidence→Claim Matrix v1.47; RMA traceability v3.38; D5.2-S  
**Scientific status:** C09 PASS — bounded empirical causal support; C10 `Delta T_acc -> Delta V` OPEN  
**Authorization boundary:** design specification only. No code change, test execution, DGP generation, calibration, assignment generation or scientific execution.

## 1. Decision captured from design review

The selected synthetic meaning of `TAU-FOCAL` is:

> **Deploying, installing, configuring, validating and activating the frozen signed service admission-management module (`PKG-FOCAL-v1`) so the designated service gains the capability to evaluate eligible admission requests under the independent ENABLED/DISABLED state and emit the corresponding ADMIT/NO_ADMISSION decision.**

The single structural condition assigned by the experiment is a **resource-neutral, exclusive logical entitlement** to claim one already-existing deployment opportunity for this package, target and fixed window. The entitlement changes claimability only; it creates no physical slot, compute, storage, network, staff, budget, authorization, priority, service capacity or operational support.

This is a synthetic operational choice. It does not assert that the existing D2 variables already have this meaning. In particular, the new field defined below must not be silently mapped to or substituted for `D2Baseline.c_resource`.

## 2. Transformation identity and candidate universe

### 2.1 Frozen candidate identity for the proposed DGP

| Attribute | Proposed specification |
|---|---|
| `tau_id` | `TAU-FOCAL` |
| Package identity | `PKG-FOCAL-v1` |
| Source state | Target system is in the frozen eligible baseline configuration; package is not installed or active |
| Operation | Install and activate the signed package in the designated target |
| Target state | Same target system with `PKG-FOCAL-v1` installed and active |
| Analytical level `L` | One designated software-system deployment boundary |
| Candidate universe | `U_tau = {TAU-FOCAL}` |

The package artifact, target-system identity, compatibility specification and operation semantics must receive new immutable identifiers/hashes in the eventual DGP manifest. Those identifiers do not yet exist and are intentionally not invented here.

### 2.2 Candidate-universe rule

`U_tau` is fixed before assignment and before observing Reach, trajectory, execution, VCONT or any other outcome.

The singleton universe is deliberately bounded. The experiment can test only the accessibility of this one specified transformation. It cannot support a claim about the complete transformation space of a general software system.

Package existence in the frozen package registry and its candidate identity are invariant across treatment arms. Assignment does not create, rename or replace the candidate transformation.

## 3. Structural representation and accessibility predicate

### 3.1 Pre-intervention representation

The new DGP must provide an explicit, versioned pre-intervention record containing:

**System representation `S_0`**
- designated target-system identity and frozen deployment boundary;
- target baseline configuration/version;
- package installation state (absent at baseline);
- package-target compatibility result, computed from frozen compatibility metadata.

**Context/conditions `C_0`**
- `C_auth`: authorization to install the package;
- `C_signature`: package signature and integrity validation;
- `C_deploy_slot`: evidence-backed K7 entitlement to claim the pre-existing common deployment opportunity;
- any additional preconditions found necessary by the compatibility review, each with a documented semantic definition.

**Analytical level `L`**
- the single frozen target-system deployment boundary; no cross-system or enterprise-wide inference.

All fields must be recorded before assignment. Missing or unresolved fields must remain `UNKNOWN`; they must not be silently converted to false.

### 3.2 Predicate

The outcome-independent accessibility predicate is evaluated after assignment applies the entitlement and before any deployment attempt:

`P_tau(S_0,C_0(z),L)`

Candidate membership `TAU-FOCAL ∈ U_tau` is a separate, invariant guard. The seven structural leaves are:

1. **K1 — target/package identity and boundary:** exact frozen target, service, package, version, artifact and boundary match.
2. **K2 — eligible source state:** service exists; focal package is absent/inactive; no pre-existing focal capability.
3. **K3 — compatibility and dependencies:** target/package compatibility and all required dependencies/interfaces are available at frozen versions.
4. **K4 — authorization:** pre-existing installation/activation authority, identical across arms and not granted by Z_T.
5. **K5 — integrity:** package signature, artifact digest and trust validation.
6. **K6 — configuration prerequisites:** pre-deployment schema/API/configuration prerequisites are satisfied.
7. **K7 — deployment entitlement:** a valid, scoped, non-transferable entitlement token permits this package to claim the same pre-existing opportunity during the fixed window.

The aggregate result is TRUE only when candidate membership and K1–K7 are all TRUE; FALSE if candidate membership or any fully evidenced required leaf is FALSE; UNKNOWN if no observed FALSE settles the conjunction but one or more required elements are UNKNOWN. Preserve every leaf state and evidence reference. A missing token/evidence is not automatically FALSE unless its absence is affirmatively established.

`K_1,...,K_6` in the earlier shorthand meant six structural conditions after candidate membership. The later functional/source reconciliation made configuration prerequisites explicit and separated them from compatibility/dependencies, yielding seven auditable structural leaves. This is a clarification of the draft, not a change to the TGCV formal predicate.

The final machine-readable field names and complete evidence bindings must be frozen before implementation.

### 3.3 Information firewall

`P_tau` must not read or depend on:
- D2 take-up, installation receipt or post-assignment adoption;
- `C_dep*`, `A_f_post`, or any post-D2 variable;
- whether the package was actually installed, executed or succeeded;
- Reach, trajectory, EventHistory downstream fields, VCONT, Outcome or Value;
- any future observation unavailable at the pre-intervention decision time.

Accessibility is an ex-ante structural determination, not a retrospective inference from successful installation.

## 4. Direct structural intervention

### 4.1 Assignment

Introduce a new, independently randomized assignment:

`Z_T in {0,1}`.

It sets only the K7 entitlement state over the same pre-existing opportunity:

- `Z_T=0`: no entitlement token is issued for the focal package/target/opportunity/window;
- `Z_T=1`: a scoped entitlement token is issued for that exact package/target/opportunity/window.

The opportunity, owner, scheduler, agent, window, resources and allocation remain pre-existing and invariant. The token is not installation authorization and cannot create capacity or priority.

The assignment changes the structural input `C_deploy_slot`. It must **not** write `P_tau`, `T_acc`, the `TAU-FOCAL` accessibility label, Reach, trajectory or VCONT.

### 4.2 Potential structural states

For each baseline history `h_i`, construct both potential configurations:

`C_deploy_slot,i(0)=0` and `C_deploy_slot,i(1)=1`.

All other pre-intervention structural/context fields are held identical across the pair. In particular, target identity, package identity, source state, compatibility, authorization, signature validity and analytical level are invariant and must be satisfied in the primary positive-support world.

Then independently evaluate:

`P_tau,i(z) = P_tau(S_i,C_i(z),L)`

and derive:

`T_acc,i(z) = {tau in U_tau | P_tau,i(z)=1}`.

Evaluate the predicate at `t_Z ≤ t_P < t_deployment_attempt`. The intended first-stage contrast in the primary positive-support world is:

- `Z_T=0`: `T_acc,i(0) = empty set`;
- `Z_T=1`: `T_acc,i(1) = {TAU-FOCAL}`.

This contrast is a design target, not an observed result. The implementation must fail closed if the derived sets do not follow from the frozen predicate.

### 4.3 Material-component and exclusion audit

The entitlement is defined as an exclusive, resource-neutral right to claim the same pre-existing deployment opportunity; its only assigned consequence is whether `TAU-FOCAL` is structurally admissible. It does not change:
- general compute or storage available to the system;
- staff, skill, knowledge, authorization or package integrity;
- execution quality, runtime performance or reliability after installation;
- the VCONT scoring rule or opportunity to score B1 independently of the focal transformation;
- any D2/g_A variable or mechanism.

These are explicit synthetic-world invariants that must be enforced and tested, not merely assumed in prose. The deployment-request/attempt schedule is generated independently of Z_T and is identical across paired potential worlds under `R_common`; the same request may be issued in both arms, but is claimable only when K7 is TRUE. Z_T must not directly trigger an attempt or change its propensity.

If implementation requires the slot to change any of these quantities, that change must be represented as a material intervention component and the isolated-accessibility interpretation is blocked pending redesign. Under D5.2-S the estimand is, in the first instance, the effect of the assigned structural intervention; it must not be relabelled as a pure mediated effect or a universal effect of abstract `T_acc`.

## 5. Causal and downstream contract

### 5.1 Potential outcomes

For the fixed target population `q_X`, define:

`theta_T(q_X) = E_qX[V_cont^{Z_T=1}(h,R_common) - V_cont^{Z_T=0}(h,R_common)]`.

The same baseline history `h` and common exogenous random stream `R_common` must be used for the paired potential worlds. Only the K7 entitlement condition differs before deployment; the same request/attempt schedule is used in both worlds.

The outcome remains the existing operational B1 scalar `V_cont`, subject to a separate compatibility audit of the generator and scoring path. It is not general TGCV Value or `V_H`.

### 5.2 Downstream ordering

For each potential arm, the pipeline order is:

`Z_T -> K7 entitlement -> P_tau -> T_acc(z) -> Reach(z) -> Trajectory(z) -> common scheduled deployment request -> claim/reject -> receipt/install/configure/activate (may fail) -> controller runtime -> EventHistory(z) -> B1 -> V_CONT(z)`.

Reach and trajectory are downstream consequences/diagnostics. They must never be inputs to `P_tau`.

EventHistory must record the new assignment and the derived structural condition/accessibility decision with its own intervention identity. Existing D2/`g_A` EventHistory is not a substitute and must remain unchanged.

### 5.3 Interpretation

A positive estimate would support only a bounded causal effect of this specified randomized structural-accessibility intervention in the newly specified synthetic world, on the B1-adjudicated V_CONT dimension, if the verified first stage and all material-path/invariance gates pass. Under D5.2-S this is the total effect of the assigned structural intervention; no separate mediation estimator is required for that total effect.

It would not by itself establish:
- a causal effect of every possible change in canonical `T_acc`;
- a natural indirect effect, mediation proportion or causal decomposition;
- general TGCV Value or `V_H`;
- an empirical real-world effect;
- closure of C10.

## 6. Required scenario families — proposed, not frozen

The DGP design review should assess at least:

1. **Positive first-stage / positive downstream response:** slot assignment changes derived `T_acc` and the specified trajectory/VCONT mechanism yields a positive contrast.
2. **Structural null:** the assigned slot changes (or fails to change) the structural predicate according to a separately specified null mechanism, with no downstream VCONT effect. The null must be independently specified, not produced by post-hoc compensation.
3. **Adverse response:** accessibility expands but the specified downstream mechanism produces a negative VCONT contrast.
4. **No first stage:** assignment does not alter a required structural condition or the predicate, so no `Delta T_acc` occurs.
5. **Residual/direct-path diagnostic:** the intervention changes a material non-accessibility variable; the bridge must abstain from isolated-accessibility attribution.
6. **Target-support failure:** the target population lacks support for one or both potential structural configurations; the estimator must return non-identification/abstention rather than extrapolate.

These families require independent formal DGP definitions and are not yet approved as the final roster.

## 7. Reuse and non-reuse boundary

Potentially reusable after compatibility review:
- existing Reach computation, consuming only the newly derived `T_acc`;
- existing trajectory generator, with a new adapter and intervention identity;
- common-history/common-random-stream infrastructure;
- B1 VCONT outcome/scoring path, only if its inputs remain downstream and do not leak into `P_tau`;
- hashing, replay and Evidence Bundle infrastructure.

Must not be reused as the new treatment or relabelled:
- existing D2 assignment;
- existing `g_A` treatment;
- `TAU-FOCAL` atom state as an assignment input;
- post-D2 `C_dep*` or `A_f_post` as accessibility conditions;
- the previous `theta_A` 10,000-identity bank, its historical records or its assignment identities.

New DGP, intervention, scenario, roster and source identities are required. No prior frozen world is silently mutated.

## 8. Required design reviews before implementation

The following are open gates:

- **T1 — Semantic identity:** approve the exact package, source/target state and operation semantics.
- **T2 — Structural schema:** freeze the full `S,C,L` field dictionary, temporal availability, missingness and provenance.
- **T3 — Predicate review:** verify `P_tau` is deterministic, independently computable, outcome-blind and does not use Reach/Trajectory/VCONT.
- **T4 — Intervention isolation:** verify only `C_deploy_slot` changes between potential configurations and enumerate all material components.
- **T5 — Potential-world compatibility:** show the same baseline histories can support both configurations without altering frozen D2/g_A semantics.
- **T6 — Outcome compatibility:** prove the B1 VCONT generator/scorer remains downstream and has no direct input from the assigned slot except through the specified transformation/trajectory path.
- **T7 — Scenario and operating-characteristic design:** specify scenario truths, target support, estimators, thresholds, sample size, replications, seeds, runtime budget and abstention rules ex ante.

No gate is considered PASS by the existence of this document.

## 9. Next operation

Perform a **read-only source/schema compatibility design review** against the existing Reach, trajectory, EventHistory and VCONT components, using this specification as a proposal. Identify the minimum new schema and adapter surfaces, and test whether the same baseline histories can support both potential structural configurations without changing D2/`g_A`.

Only after T1–T6 are reviewed should implementation be proposed. Scientific execution additionally requires a separate protocol freeze, explicit authorization, and the canonical technical execution workflow.

## 10. Governance record

- This document is a research-branch design draft only.
- No RMA, Evidence→Claim Matrix, traceability, `STATUS.md` or `main` artifact was changed.
- No code, tests, DGP, data, seeds, roster, calibration or scientific execution was created or run.
- Existing `theta_A` identities and historical results remain immutable.
