# C10-S — Direct Structural Accessibility: G2 Binding & Functional-History Audit 001

**Status:** READ-ONLY DESIGN AUDIT — G2-T1 BLOCKED FOR CANONICAL T_acc; DOWNSTREAM REUSE CONDITIONAL  
**Date:** 2026-12-01  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Audited branch head before this record:** `68a54a16e875d98149f4db79c813adee1bcff01c`  
**Canonical main:** RMA v3.38; Evidence→Claim Matrix v1.47; traceability v3.38; C09 bounded empirical causal support; C10 `ΔT_acc → ΔV` OPEN  
**Execution:** no tests, DGP generation, calibration, assignments or scientific execution performed.

## 1. Executive finding

The direct-intervention design remains methodologically plausible under adopted C09 D5.2-S, but the current C10-S implementation does **not** yet establish the required mapping from its focal U atom to canonical `T_acc`.

Two separate questions were audited:

1. **G2-T1 — semantic binding:** does the intervention change a structural condition from which the canonical `T_acc = F(S,C,L)` is independently reconstructed using a pre-specified candidate universe `Uτ` and admissibility predicate `Pτ`?
2. **Downstream compatibility:** can the current Reach/trajectory/EventHistory pipeline consume the resulting direct structural intervention without treating it as D2 or `g_A`?

Results:
- **G2-T1: BLOCKED for the canonical `T_acc` interpretation.** The current focal U atom stores an explicit accessibility state; it is copied directly into the Reach transformation's `accessible_state`. The audited path does not compute that state from an explicit `Pτ(S,C,L)` rule. Assigning the atom state 0/1 would therefore directly assign the accessibility label, not yet demonstrate a coherent intervention on upstream structural conditions followed by independent reconstruction of accessibility.
- **Downstream compatibility: CONDITIONAL.** Reach and trajectory evaluators are reusable in principle once they receive correctly reconstructed direct-intervention structural potentials. The current generator and EventHistory adapters are not wired for a new direct `Z_T` treatment axis. Existing D2-Z and `g_A` pathways must not be relabelled as `Z_T`.

This audit narrows the next design task. It does not reject the direct-intervention research question; it prevents a semantic shortcut.

## 2. Canonical semantic requirements recovered from main

### 2.1 Inherited architecture and transversal construction

RMA v3.38 retains:
- Core state ontology `S`;
- analytical accessible transformation space `T_acc = F(S,C,L)`;
- central phenomenon `ΔT_acc`;
- downstream chain `ΔT_acc → ΔReach → ΔTrajectory → Outcome → Value`.

The transversal methodology candidate extraction gives the operational construction:

`S / relevant conditions → Uτ → Pτ → T_acc → ΔT_acc → executed transformation / subsequent state → trajectory → outcome → Value`.

It states that:
- `Uτ` is specified before accessibility/outcome inspection;
- `Pτ` is an ex-ante admissibility predicate;
- `T_acc = {τ ∈ Uτ | Pτ(S,C,L)=1}`;
- observed execution, treatment, take-up, adoption and outcomes do not define accessibility.

### 2.2 Existing accepted operational precedents

**SWIM Reactive-0** reconstructs a bounded candidate universe and evaluates pre-decision `Pτ(S_t,C_t)` using the system's state/context and frozen execution semantics. It reconstructs `T_acc,t` before native selection, execution and outcome. This is a bounded operational precedent; it does not license copying SWIM-specific predicates into the C10-S synthetic world.

**Rust present-state predicate** freezes a finite candidate identity and a pre-outcome predicate using canonical focal identity, dependency declaration, target release metadata, frozen grammar and historical exclusions. It demonstrates that accessibility is computed from independent upstream structural facts, not assigned as a downstream label.

**C10C-002** explicitly derives `T_acc,t*` from a bounded universe of opening/closure transformations and structural state levels. Its specification separately prohibits using treatment, value and downstream outcomes as inputs to `Pτ`.

These precedents agree on the key requirement: an intervention may change upstream structural conditions, but accessibility must then be independently derived from the frozen candidate universe and predicate.

### 2.3 D5.2-S causal rule

The adopted D5.2-S extension permits a randomized intervention itself to implement a structural accessibility transition. The valid structure is:

`Z → structural transition → ΔT_acc → downstream trajectory/Y`.

An additional endogenous mediation step is not required merely to identify the total causal effect of the assigned structural intervention. However:
- `T_acc,0` and `T_acc,1` must be reconstructed/characterized independently of outcomes and take-up;
- material intervention components outside accessibility must be included, separately accounted for, bounded or left unresolved;
- the intervention-package ITT must not automatically be relabelled as a pure accessibility effect.

KGFS is a real-world precedent for this methodological category, not a validation of the current synthetic U-atom representation or VCONT generator.

## 3. C10-S source audit — semantic binding

### 3.1 Structural representation

In `c10s_synthetic_components.py`:
- `StructuralAtom` contains component, canonical ID, semantic type/version, tri-state `state` and attributes;
- `TransformationalStateSnapshot` stores atoms across U/R/C/X and completeness flags;
- `StructuralReachabilityEngine` is separate and consumes a `StructuralSnapshot`;
- `evaluate_factorial_structural_reachability` maps each configured transformation ID to the corresponding U atom's `state`, then copies that value into `StructuralTransformation.accessible_state`.

The separation between structural snapshot and Reach is useful. But the audited code path does not contain a pre-Reach evaluator that takes the complete structural state/conditions/resources and independently applies a versioned `Pτ` predicate to derive accessibility.

The current atom state is therefore the accessibility truth supplied to Reach. It is not, by itself, evidence that the canonical `Pτ(S,C,L)` construction has been implemented.

### 3.2 Positive fixture and g_A mapping

The positive fixture identifies `TAU-FOCAL` as a U/`TRANSFORMATION` atom. The configured `GAStructuralTransitionRule` modifies that atom when a complete `g_A` vector predicate is met. Its post-state is then consumed as the transformation accessibility state by Reach.

This correctly keeps vector coordinates semantically opaque and makes the policy-to-atom mapping explicit. Nevertheless, the transition rule writes the focal atom's state; it does not modify independently represented upstream conditions and then derive `Pτ`.

Consequently:
- the atom is a valid **candidate identity** for `Uτ`;
- the current state field can represent a declared accessibility result;
- the current source path does not prove that the result is derived from canonical `S,C,L` conditions;
- direct assignment of that state would be a direct assignment of the accessibility flag unless a separate upstream structural predicate is added.

### 3.3 G2-T1 disposition

**BLOCKED for calling the proposed treatment a direct intervention on canonical `T_acc`.**

A narrower label remains technically accurate: “assignment to the focal U/transformation-atom accessibility state”. That narrower operation would be a useful software fixture or measurement-path test, but it is not sufficient for the stronger scientific question requested.

## 4. What a valid direct intervention must change

The minimum compliant design is not `Z_T → U/TAU-FOCAL.state`.

It must be:

1. Freeze a finite candidate universe containing `TAU-FOCAL` and any required comparison transformations.
2. Define a versioned, outcome-blind `Pτ` for the focal transformation using explicit upstream structural state/context/conditions/resources represented in the synthetic world.
3. Define intervention versions `I_T(0)` and `I_T(1)` that alter only pre-specified upstream structural coordinate(s) that enter that predicate.
4. Assign `Z_T` independently of `g_A`, D2, Reach, trajectory, EventHistory and VCONT.
5. Reconstruct `T_acc(z)` by applying the same frozen `Pτ` to each potential upstream structural configuration.
6. Verify that the changed accessibility membership follows from the predicate and that no downstream object enters its construction.
7. Classify any other intervention-induced structural changes under the D5.2-S material-component rule.

The exact upstream coordinate(s), predicate and structural interpretation are **not selected by this audit**. They must not be invented merely to make the current fixture pass. If the current DGP cannot represent a defensible upstream condition for `TAU-FOCAL`, the correct disposition is that this DGP cannot identify the intended direct-`T_acc` contrast without a new, explicitly versioned structural model.

## 5. C10-S downstream functional-history audit

### 5.1 What is reusable

The Reach engine evaluates accessibility, applicability, relations and temporal feasibility as distinct predicates. The trajectory engine consumes Reach potentials and applies the declared route-selection/execution rules. These deterministic components are candidates for reuse once supplied with the correct direct-intervention potential snapshots and common-R pairing.

The structural snapshot and trajectory data models already distinguish potential axes named `Z` and `G_A`. This is a data-model capability only; it does not establish a direct `Z_T` assignment generator.

### 5.2 What is not wired for direct Z_T

The current `generate_factorial_structural_potentials` accepts `g_A0/g_A1`, feasible policy vectors and common-R certificates, and applies `GAStructuralTransitionRule`. It is a g_A potential generator, not a generic direct structural-assignment generator.

The `FunctionalHistoryRule` trajectory axis is allowlisted as `D2` or `G_A`. Its validation rejects a third direct structural axis. The rule application path selects:
- D2 trajectory rules when materializing D2 EventHistory;
- G_A trajectory rules when materializing G_A EventHistory.

The world pipeline invokes the g_A structural/Reach/trajectory path only when the versioned g_A mapping inputs and g_A trajectory rules are supplied. It then generates G_A EventHistory potentials keyed by history, vector and common-R fingerprint.

There is no current `Z_T`-keyed structural potential builder, trajectory adapter, or EventHistory generator. The existence of a generic `Z=0/1` field in structural snapshots must not be confused with an implemented direct-`Z_T` causal pipeline; the existing D2 `Z` arm is a different intervention.

### 5.3 Required new adapter boundary

A future implementation will need a separate, explicitly named direct structural intervention path, for example:
- treatment assignment schema and `Z_T` randomizer;
- paired upstream structural potential builder;
- `Pτ` reconstruction bundle;
- direct-intervention Reach and trajectory potential keys;
- a direct-`Z_T` FunctionalHistory rule axis or a separate adapter that consumes the exact direct-intervention trajectory;
- EventHistory and VCONT potential bundles keyed by history/unit/`Z_T`/common-R;
- evaluator-only `theta_T` truth, separate from the assignment estimator.

This adapter must not change the existing D2 or `g_A` behaviour, and must not relabel their identities.

## 6. Corrections required to the existing draft contract

The document `C10S_DIRECT_TACC_ASSIGNMENT_AND_POTENTIAL_OUTCOME_CONTRACT_DRAFT_001.md` is a useful high-level estimand and information-firewall draft, but it must be read with these qualifications:

1. `I_T(0/1)` cannot yet be defined as merely changing the U atom's accessibility state.
2. The formula `T_acc=F(S,C,L)` must be executable in the new synthetic world through an explicit frozen `Uτ/Pτ` pair.
3. The proposed `Z_T` assignment is not currently supported by the existing G_A generator or EventHistory adapter.
4. Reusing the existing B1 VCONT rule is conditional on preserving the exact history, outcome, horizon, observation and common-R contracts under the new potential axis.
5. The proposed total effect is a D5.2-S intervention effect only after the assigned intervention is shown to implement the reconstructed structural accessibility transition and material co-interventions are classified.
6. Mechanism diagnostics on Reach/trajectory are not a mediation decomposition; this boundary remains correct.

No amendment to frozen theta_A artifacts or canonical main governance is required. The draft contract should be amended before implementation to reflect this audit.

## 7. Gate reconciliation

| Gate | Finding |
|---|---|
| G2-T1 canonical ontology binding | **BLOCKED** — no executable upstream `Pτ(S,C,L)` binding for TAU-FOCAL |
| G2-T2 coherent intervention | OPEN — upstream structural coordinate and intervention versions not selected |
| G2-T3 independent assignment | OPEN — no direct `Z_T` assignment schema |
| G2-T4 paired downstream potentials | CONDITIONAL — Reach/trajectory components reusable; direct potential/event-history path absent |
| G2-T5 oracle separation | OPEN — no direct `theta_T` truth bundle |
| G2-T6 D5.2-S material-component audit | OPEN — changed-field manifest depends on intervention definition |
| G3 calibration | NOT STARTED |
| G4 design freeze | NOT STARTED |
| G5 scientific execution | NOT AUTHORIZED |

## 8. Minimum next operation

Do **not** begin by adding a `Z_T` field or cloning the g_A generator.

First produce a small, design-only `Uτ/Pτ` specification for the synthetic focal transformation:
- what `TAU-FOCAL` means operationally;
- which upstream structural fields determine its admissibility;
- how those fields map to the existing `S/C/L` conceptual layers (and, if the harness uses U/R/C/X, how those components map without conflation);
- why the predicate is ex-ante and independent of Reach, trajectory, EventHistory and VCONT;
- which intervention version changes the upstream conditions and why this is a coherent structural intervention rather than direct assignment of the derived accessibility label.

Only if this specification is semantically defensible should the assignment and downstream adapter be implemented. If it cannot be specified within the current DGP, record a bounded incompatibility and decide whether a new synthetic DGP is necessary. No calibration or scientific execution is implied.

## 9. Authorization boundary

This is a read-only source audit and design reconciliation. It does not modify source code, frozen DGP identities, theta_A results, RMA, Evidence→Claim Matrix, traceability, STATUS or `main`.

`scientific_execution=false`  
`execution_authorized=false`  
`DGP_generation_authorized=false`  
`calibration_authorized=false`  
`workflow_dispatch_authorized=false`  
`main_write_authorized=false`  
`claim_promotion_authorized=false`
