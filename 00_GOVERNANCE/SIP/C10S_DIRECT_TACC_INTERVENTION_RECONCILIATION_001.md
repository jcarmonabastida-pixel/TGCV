# C10-S — Direct Structural Accessibility Intervention Reconciliation 001

**Status:** DESIGN RECONCILIATION DRAFT — NOT APPROVED / NOT FROZEN / NOT IMPLEMENTED / NOT EXECUTED  
**Date:** 2026-12-01  
**Research branch:** `research/c10-s-accessibility-value-prototype`  
**Predecessor protocol:** `C10S_ACCESSIBILITY_VALUE_EXPERIMENT_PROTOCOL_DRAFT_001.md`  
**Canonical scientific boundary:** C09 = PASS — bounded empirical causal support; C10 `ΔT_acc → ΔV` = OPEN  
**Scientific execution:** NOT AUTHORIZED  
**DGP generation / calibration:** NOT AUTHORIZED  
**Main write / claim promotion:** NOT AUTHORIZED

## 1. Purpose

This note reconciles the proposed direct synthetic intervention on structural accessibility with existing TGCV methodology. It is not a new C09 rule and does not alter canonical governance.

The question is whether a synthetic experiment can estimate the bounded causal effect of an assigned structural accessibility intervention on B1 scalar VCONT, without defining treatment as a policy `g_A` that merely induces an accessibility change.

The governing historical precedent is the adopted C09 extension:

- `TGCV_C09_D5_2_STRUCTURAL_ACCESSIBILITY_INTERVENTION_EXTENSION_001.md` (D5.2-S);
- `TGCV_C09_KGFS_TACC_OPERATIONALISATION_AUDIT_001.md`;
- canonical RMA v3.38, KGFS Rural Banking bounded C09 closure;
- `TGCV_C10C002_CAUSAL_EXECUTION_SPECIFICATION_001.md`, which explicitly reserves a causal effect of `ΔT_acc` for a separately identified design.

These precedents must be reused. This proposal does not claim that the real-world KGFS result establishes a value effect or validates the proposed synthetic VCONT model.

## 2. Historical methodological rule: D5.2-S

D5.2-S admits a structural accessibility intervention where:

1. assignment is independently randomized or otherwise causally identified;
2. the assigned intervention itself implements a structural change from `T_acc,0` to `T_acc,1`;
3. both accessibility states are characterized independently of downstream outcomes and endogenous take-up;
4. the estimand is the causal effect of the structural intervention (typically ITT);
5. material intervention components are represented within the accessibility change, separately accounted for, bounded under explicit assumptions, or left as unresolved direct pathways;
6. adoption, use and realized outcomes do not define accessibility.

An additional endogenous mediation step is not required merely to establish the total causal effect of a randomized structural accessibility intervention.

**Application to this synthetic design:** assign the structural accessibility state itself (or an explicitly versioned structural implementation that deterministically realizes it), rather than assign `g_A` and infer the treatment from its downstream effect on the accessibility mapping.

## 3. Critical ontology constraint: T_acc is derived, not a free-standing label

The intervention must preserve the TGCV operational definition of accessibility. It must not simply overwrite a `T_acc` field while leaving its defining structural conditions inconsistent.

Let the frozen accessibility construction be:

`T_acc = F(S,C,L; U_τ, P_τ)`

where the exact arguments and semantics must be taken from the applicable frozen TGCV operationalisation, not redefined here.

A valid direct intervention operator `I_T(t)` must therefore produce a coherent structural configuration:

`(S_t, C_t, L_t, P_{τ,t}) = I_T(t; H, R_common)`

such that:

`F(S_t,C_t,L_t; U_τ,P_{τ,t}) = T_acc,t`

and the resulting `T_acc,t` is reconstructed independently of Reach, trajectory, EventHistory and VCONT.

Two implementation forms are conceptually admissible, subject to the source audit:

- **Structural-state assignment:** assign a pre-specified structural configuration whose accessibility signature is deterministically derived by the frozen F/Pτ rule.
- **Capability/permission assignment:** assign an explicitly versioned structural capability or permission that is itself the implementation of the accessibility transition, provided the mapping to the frozen transformation universe and admissibility predicates is complete.

A free-standing edit to the accessibility signature, without a coherent underlying structural state or implementation, is invalid.

If no coherent intervention can change the derived `T_acc` while preserving the required non-target features, the independent intervention is not well-defined in the current DGP. The design must then retain the policy estimand or report the direct-`T_acc` target as not identified; it must not force a synthetic intervention by semantic shortcut.

## 4. Proposed intervention contrast and estimand

For each eligible baseline history `h`, define two ex-ante intervention versions:

- `I_T(0)`: the frozen baseline structural accessibility configuration;
- `I_T(1)`: a frozen alternative structural configuration differing in the pre-declared accessibility components.

The target estimand is the q_X-standardized total effect:

`theta_T(q_X) = E_{q_X}[V_cont^{I_T(1)}(h,R_common) - V_cont^{I_T(0)}(h,R_common)]`

where:

- `q_X` is the frozen target distribution over baseline histories;
- `R_common` is the exact common external/common-R regime;
- `V_cont` is the existing B1 scalar outcome under its frozen horizon and outcome rule;
- both intervention versions and their potential outcomes are defined for the same eligible histories.

This is a **total causal effect of the assigned structural accessibility intervention** within the named synthetic DGP. It is not the previous `theta_A` policy contrast and must have new intervention/DGP identities and its own calibration/roster.

The estimand is not general TGCV Value or `V_H`. It does not close C10.

## 5. Invariance and isolation contract

Within each paired potential-outcome contrast, hold fixed:

1. baseline history and unit identity;
2. target history distribution `q_X` and its masses;
3. candidate transformation universe `U_τ`, transformation identities and equivalence rules;
4. non-target baseline structural coordinates and exogenous background state;
5. external environment, objectives, resources and constraints not explicitly constitutive of the accessibility intervention;
6. transition rules and system dynamics, except where the intervention version explicitly and necessarily changes the structural permission/capability that defines `T_acc`;
7. common-R assignment and exact common-R fingerprint;
8. time origin, observation horizon and B1 outcome rule;
9. observation/missingness regime;
10. all random streams other than those explicitly paired under the frozen common-randomness contract.

The intervention may change only the pre-declared structural coordinates needed to realize the accessibility contrast. It must not encode Reach, trajectory, EventHistory, VCONT, or their future values.

The source-level audit must identify every changed field and classify it as:
- constitutive of the accessibility-space change;
- invariant non-target feature;
- necessary implementation consequence, explicitly bounded;
- unintended co-intervention / unresolved direct pathway.

A claim of an isolated accessibility effect is blocked if a material non-accessibility component changes and is neither represented nor separately accounted for.

**Important feasibility qualification:** if `T_acc` is deterministically derived from `S,C,L`, holding every element of `S,C,L` fixed while changing `T_acc` is logically impossible. The contract therefore preserves non-target coordinates, not the complete structural state vector. The exact minimal intervention support must be derived from the frozen mapping.

## 6. Causal interpretation: total effect versus pathway attribution

This design must not conflate two questions.

### 6.1 Total structural-intervention effect

`I_T → T_acc → (all downstream consequences) → V_cont`

Randomized/assigned structural intervention can identify the bounded total effect `theta_T`, subject to consistency, positivity/support, correct intervention versions, valid assignment and absence or explicit handling of interference.

No additional mediation estimator is required merely to estimate this total effect.

### 6.2 Specific Reach → Trajectory pathway

A stronger mechanistic statement would assert that the effect operates through:

`T_acc → Reach → Trajectory → V_cont`

That statement is **not established merely because** the synthetic generator records corresponding changes in Reach, trajectory and VCONT on the same histories. It requires a separately specified causal structural model and assumptions sufficient to identify the relevant pathway contribution, including treatment-induced mediator confounding and any direct/alternative paths.

Accordingly:
- report `theta_T` as the primary total-effect estimand;
- report Reach/trajectory changes as pre-specified mechanism diagnostics;
- do not call them a mediated effect, indirect effect, or decomposition unless a separate mediation design and estimator are specified and validated;
- retain the current bridge as a bounded `g_A)-policy attribution tool, not as an estimator for `theta_T`.

## 7. Required synthetic scenario family

The following are candidate design classes, not yet frozen DGPs:

| ID | Scenario | Structural truth | Required interpretation |
|---|---|---|---|
| T-POS | Positive | Assigned structural accessibility changes; total B1 VCONT effect positive | Recover positive bounded total effect |
| T-NULL | Null | Assigned structural accessibility changes; VCONT total effect exactly zero by ex-ante DGP construction | Control false-positive attribution |
| T-NEG | Adverse | Assigned accessibility changes; total VCONT effect negative through an explicit downstream rule | Recover negative sign |
| T-CO | Co-intervention | Assigned package changes accessibility plus a material non-accessibility component | Identify total package effect but abstain from isolated accessibility attribution unless component is separately identified |
| T-M0 | No first stage | Assigned label differs but reconstructed `T_acc` does not | No accessibility-effect claim |
| T-SUP | Support failure | One or both intervention versions unsupported for target histories | Fail closed / no extrapolated causal claim |
| T-INV | Invalid structural edit | Direct signature overwrite conflicts with frozen `F(S,C,L;U,P)` | Reject intervention as incoherent |

The previous policy-protocol scenarios P1/N1/A1/D1/M1/S1 may be reused conceptually only after mapping their roles to this direct-intervention design. They must not be mechanically relabelled as the new DGP family.

## 8. Required design and implementation work before calibration

### G2-T — Intervention coherence and historical compatibility

1. Recover the exact frozen `T_acc = F(S,C,L)` and `P_τ` operational semantics relevant to the prototype.
2. Trace the existing g_A structural mapping and identify which underlying structural coordinates it changes.
3. Determine whether the existing two fixed worlds support a coherent direct structural assignment without changing their frozen identities.
4. Specify the minimal intervention operator and its versioned intervention pair.
5. Produce a complete changed-field/invariant-field manifest.
6. Demonstrate that `T_acc` is reconstructed from structural inputs and never read from outcome/trajectory fields.
7. Demonstrate consistency, intervention-version uniqueness, positivity/support, and exact same-history/common-R pairing.
8. Decide whether the total-effect target is identifiable and whether a separate Reach/trajectory mediation target is scientifically and technically feasible.

### G2-T decision outcomes

- **PASS — DIRECT STRUCTURAL INTERVENTION WELL-DEFINED:** a coherent operator exists and passes all invariance/support checks.
- **CONDITIONAL — WELL-DEFINED WITH BOUNDED CO-INTERVENTION:** total assigned-package effect is estimable, but isolated `T_acc` attribution requires explicit bounds or a second randomized factor.
- **NOT IDENTIFIED — NO ISOLATED OPERATOR:** the mapping cannot vary `T_acc` without inseparable non-target changes, or intervention versions are not well-defined.
- **BLOCKED — HISTORICAL IDENTITY CONFLICT:** direct assignment would require mutating frozen DGP/world semantics; new versioned worlds or an explicit design decision are required.

No code modification, DGP generation, calibration or assignment execution is included in G2-T.

## 9. Reuse and separation plan

Reuse only after compatibility is demonstrated:

- Accessibility Evidence Bundle schema and validation;
- structural `T_acc` signature and completeness logic;
- Reach and potential trajectory objects as diagnostics;
- evaluator-only B1 VCONT potential truth, if its input contract is compatible with direct structural assignment;
- q_X weighting and exact common-R identity machinery;
- fail-closed classification, provenance, hash and deterministic replay infrastructure.

Do not reuse the previous `theta_A` assignment roster, historical 10,000-identity bank, or policy-specific potential outcome objects as direct-`T_acc` truth. Do not silently change the meaning of the validated g_A bridge.

The direct-intervention design requires a new estimand ID, intervention ID/version, DGP/world identity, source closure, and (after calibration and separate authorization) a new roster and artifact namespace.

## 10. Decision boundary and next operation

This reconciliation is a design document only. It does not approve or freeze the direct intervention, authorize code changes, generate DGPs, calibrate, execute assignments, dispatch workflows, modify `main`, update RMA/Matrix/traceability/STATUS, or promote claims.

**Recommended next operation:** conduct a read-only source compatibility audit of the frozen accessibility mapping, g_A operator and two existing synthetic worlds against the G2-T requirements. The audit should answer whether a direct structural intervention can be realized without changing frozen identities, and produce the exact minimal changed-field/invariant-field manifest.

---

**Control flags**

`scientific_execution=false`  
`execution_authorized=false`  
`DGP_generation_authorized=false`  
`calibration_authorized=false`  
`workflow_dispatch_authorized=false`  
`main_write_authorized=false`  
`claim_promotion_authorized=false`
