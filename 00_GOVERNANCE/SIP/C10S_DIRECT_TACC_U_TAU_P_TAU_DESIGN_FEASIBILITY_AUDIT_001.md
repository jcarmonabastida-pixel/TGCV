# C10-S — Direct T_acc: U_tau / P_tau Design Feasibility Audit 001

**Status:** READ-ONLY DESIGN FEASIBILITY AUDIT — CANONICAL T_acc OPERATIONALISATION BLOCKED IN CURRENT DGP  
**Date:** 2026-12-01  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Canonical main state:** RMA v3.38; Evidence→Claim Matrix v1.47; RMA traceability v3.38; C09 PASS — bounded empirical causal support; C10 `Delta T_acc -> Delta V` OPEN  
**Execution:** no code changes, tests, DGP generation, calibration, assignments or scientific execution performed.

## 1. Question

Can the current C10-S synthetic world provide a defensible candidate transformation universe `U_tau` and an outcome-independent accessibility predicate `P_tau(S,C,L)` for a direct structural intervention on `TAU-FOCAL`, without redefining an existing D2 or g_A variable as canonical accessibility?

## 2. Canonical requirements recovered

The current RMA v3.38 fixes:

`T_acc = F(S,C,L)`

The historical operationalisation gates specify:

`T_acc,t = {tau in U_tau | P_tau(S_t,C_t,L)=1}`

They require:
- an independently specified candidate transformation identity;
- a candidate universe constructed before accessibility and outcome inspection;
- a computable/reconstructable predicate using present system/context/conditions at a frozen analytical level;
- no dependence on execution, selection, take-up, future success, Outcome or Value;
- explicit unknown/incomplete states rather than converting them to zero.

Relevant canonical/historical sources:
- `00_GOVERNANCE/rma/TGCV_RMA_v3.38.md`
- `02_LITERATURE/TGCV_ARCHITECTURE_DEVELOPMENT_OPERATIONALIZATION_GATE_v0.1.md`
- `02_LITERATURE/TGCV_OPERATIONAL_REPRESENTATION_SPECIFICATION_GATE_v0.1.md`
- `02_LITERATURE/TGCV_REACHABILITY_LINK_TRAJECTORY_SUFFICIENCY_GATE_v0.1.md`
- `02_LITERATURE/TGCV_VALUE_LINK_OUTCOME_SUFFICIENCY_GATE_v0.1.md`
- `00_GOVERNANCE/SIP/TGCV_C09_D5_2_STRUCTURAL_ACCESSIBILITY_INTERVENTION_EXTENSION_001.md`

D5.2-S permits the randomized assignment itself to implement a structural accessibility transition. It does not waive independent characterisation of both accessibility states or the audit of material intervention components outside T_acc.

## 3. What the current C10-S source actually supplies

### 3.1 Candidate identity

The positive fixture declares:
- focal ID: `TAU-FOCAL`;
- component: `U`;
- semantic type/version: `TRANSFORMATION/1`;
- metadata: `role=D2_FOCAL`, `boundary_id=BOUNDARY-1`;
- route template: `ROUTE-FOCAL`, `S0 -> S1`, target `TARGET`.

This is enough to identify a software fixture and a Reach route. It is not yet a full transformation identity under the operational representation gate: the source-state, target-state and operation semantics of the transformation are not specified beyond generic route labels. The fixture therefore does not yet justify a domain-semantic `U_tau` membership claim.

A singleton `U_tau={TAU-FOCAL}` is a possible *bounded candidate-universe shape*, but its membership and transformation semantics remain under-specified. It must not be treated as a completed canonical universe.

### 3.2 Candidate upstream conditions

The existing `D2Baseline` carries:
- `c_auth_base`;
- `c_resource`;
- `c_capacity`;
- `c_info`;
- `c_domain`;
- `c_other`.

These are pre-existing baseline Booleans. However:
1. the current positive DGP sets all corresponding generation probabilities to `1.0`, so they provide no treatment-relevant structural variation or support;
2. they are not represented as a separately versioned, complete `S/C/L` condition bundle in the `TransformationalStateSnapshot` consumed by the accessibility/Reach construction;
3. the D2 generator combines them with post-D2 `C_dep*` to derive `A_f_post`;
4. `A_f_post` is therefore downstream of D2 installation and cannot be reused as an outcome-independent `P_tau` input;
5. the source contract explicitly says no `C_dep*` field is promoted to `T_acc`, applicability, relation or context.

The separate `C_c` baseline vector is generated independently, but the current source does not assign it a semantic relationship to `TAU-FOCAL` or to an admissibility predicate. Using it as a predicate input now would invent a mapping.

### 3.3 Current structural atom path

The current structural-potential builder writes the focal atom state from:
- baseline `focal_accessible_pre`; and
- post-D2 `stage.a_f_post`.

The Reach adapter then copies the `U/TAU-FOCAL` atom state into `StructuralTransformation.accessible_state`.

There is no intervening `P_tau(S,C,L)` evaluator. Thus the current atom state is an accessibility label supplied to Reach, not a result independently reconstructed from an upstream structural condition bundle.

### 3.4 Direct intervention status

A new assignment that writes `TAU-FOCAL.state=0/1` would be a direct assignment to the accessibility label. It would not solve the semantic problem identified in G2-T1.

Changing one of the current `D2Baseline.c_*` Booleans is not a defensible shortcut:
- its relationship to the focal transformation has not been specified;
- current support is degenerate at 1.0;
- some of these fields participate in D2's `A_f_post` mechanism;
- changing them may constitute a material co-intervention or alter D2 semantics.

No existing upstream coordinate can therefore be selected as the direct intervention target without adding and freezing a new semantic model.

## 4. Feasibility disposition

| Requirement | Current disposition |
|---|---|
| Stable focal identifier | PARTIAL — `TAU-FOCAL` exists |
| Transformation identity under OR-2 | BLOCKED — operation/source/target semantics incomplete |
| Ex-ante bounded `U_tau` | PARTIAL — singleton candidate possible, membership semantics incomplete |
| Explicit `P_tau(S,C,L)` | BLOCKED — no defensible predicate over represented upstream conditions |
| Intervention on upstream structural condition | BLOCKED — no justified, independently represented target coordinate |
| Outcome-blind reconstruction of `T_acc(z)` | BLOCKED |
| Existing Reach engine | REUSABLE after valid T_acc reconstruction |
| Existing trajectory engine | REUSABLE WITH ADAPTER, subject to prior audit |
| Existing D2 / g_A paths | MUST REMAIN UNCHANGED |

**Conclusion:** the current frozen C10-S DGP cannot support the requested canonical direct-`T_acc` intervention by merely adding a new assignment axis or by changing the existing focal atom. The blocker is semantic/structural, not an estimator or randomisation implementation detail.

## 5. Minimum defensible route forward

A new, separately versioned direct-intervention DGP specification is required before implementation. It must first supply:

1. **Transformation semantics:** define what `TAU-FOCAL` does, including source state, target state and operation; do not infer this from `S0/S1` labels alone.
2. **Candidate universe:** freeze `U_tau` independently of accessibility, assignment, execution and outcomes; declare coverage and exclusions.
3. **Present structural condition model:** define the relevant components of `S`, `C` and fixed `L` as explicit pre-intervention fields, with source semantics and provenance.
4. **Predicate:** define a deterministic, versioned `P_tau(S,C,L)` that is computable before selection/execution and excludes D2 take-up, `C_dep*`, `A_f_post`, Reach, trajectory, EventHistory, Outcome and Value.
5. **Intervention versions:** specify `I_T(0)` and `I_T(1)` as changes to named upstream structural field(s) entering the frozen predicate. List every changed field and every invariant field.
6. **Material-component audit:** establish which intervention components are constitutive of the T_acc transition and which are co-interventions/residual pathways under D5.2-S.
7. **Potential reconstruction:** apply the same frozen predicate to both potential structural configurations on each same baseline history; only then derive T_acc, Reach, trajectory, EventHistory and VCONT.
8. **Identity boundary:** issue new DGP/world/intervention identities. Existing theta_A worlds, source hashes and assignment bank remain immutable and are not relabelled as the new DGP.

The semantic domain of `TAU-FOCAL` is not supplied by the existing source or the recovered canonical definitions. It must be selected explicitly as a scientific design choice before a predicate can be responsibly written. No candidate condition is selected in this audit.

## 6. Estimand and interpretation boundary

Once a valid intervention is specified, the primary total-effect estimand may be:

`theta_T(q_X) = E_qX[V_cont^{I_T(1)}(h,R_common) - V_cont^{I_T(0)}(h,R_common)]`

Under D5.2-S this can identify the effect of the assigned structural intervention without requiring a separate mediation estimator. Its interpretation as an isolated accessibility effect still depends on the changed-field/material-component audit.

Reach and trajectory contrasts remain pre-specified mechanism diagnostics. They do not by themselves identify a mediated effect or decomposition. The outcome remains B1 scalar VCONT, not general TGCV Value or V_H.

## 7. Next operation

The next operation is **a scientific semantic choice, not code work**:

> Select and define the synthetic transformation represented by `TAU-FOCAL` (source state, target state, operation and analytical level) and its real present-time enabling/constraint conditions.

After that choice, the minimum `U_tau/P_tau` pair can be specified and independently reviewed. If no defensible transformation semantics can be selected within the intended synthetic world, create a new explicitly versioned synthetic domain rather than retrofitting a predicate to the existing fixture.

## 8. Governance and execution boundary

- This audit is a research-branch design record only.
- It does not modify `main`, RMA, Evidence→Claim Matrix, traceability or STATUS.
- It does not amend any Decision Record or authorization.
- No code, tests, DGP, calibration, assignment roster or scientific execution was changed or generated.
- The previous `theta_A` experiment and its frozen identities remain untouched.
- C09 remains PASS at its bounded empirical causal-support level; C10 remains OPEN.
