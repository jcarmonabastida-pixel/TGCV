# C10-S — Direct ΔT_acc Minimal-Reuse Crosswalk and Implementation Boundary

**Status:** DESIGN-ONLY SOURCE-LEVEL CROSSWALK — NOT APPROVED FOR IMPLEMENTATION  
**Date:** 2026-12-01  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Sources reconciled:** C10-D1 protocol; integrated V_CONT contract and harness on `research/c10-s-consolidation-draft`; Value Gates 126–128 and DEC-C10-103; current direct-T_acc ontology, pipeline and EventHistory audits; current C10-S source files on this branch.  
**Execution:** no source code modified, no tests run, no DGP/data/assignments/calibration/execution. No main/governance write.

## 1. Decision

The minimum-change path is to preserve the existing C10-S V_CONT benchmark as the downstream outcome/analysis foundation and add a separate direct structural-intervention arm. Do not rebuild C10-D1, the V_CONT construct/measurement rule, the potential-outcome benchmark, common-R, Reach, trajectory, generic EventHistory materialization, B1 interval adjudication or the Analyzer/Evaluator architecture.

The new arm is not a relabelling of D2-Z or g_A. It requires a small number of new, treatment-axis-specific adapters and a new evaluator binding the direct structural potential histories to the already accepted bounded VCONT-B1-MIN outcome.

The exact scientific claim must be selected before implementation:

- **Structural-package effect:** `θ_T^{pkg}=E_{q_X}[V_CONT^{I_T(1)}-V_CONT^{I_T(0)}]`. This is the total effect of the specified upstream structural intervention package.
- **Accessibility-policy contribution:** `θ_A(q_X^*,r_common;V_CONT)=E[V_CONT^{q_X^*,g_1}]-E[V_CONT^{q_X^*,g_0}]`, following C10-D1 and DEC-C10-103. This is the accepted focal question.
- The first contrast instantiates the second only if the two structural intervention versions implement the specified accessibility policies under the same feasible common regime and do not differ through other Value-relevant pathways (or those pathways are separately identified under a compatible design). Otherwise report the package effect only. Do not rename `θ_T^{pkg}` as `θ_A`.

## 2. Source-level code map: what is already reusable

### 2.1 Existing functional truth and scoring

In `03_EXPERIMENTS/C10-S/harness/c10s_synthetic_components.py`:

| Existing symbol | Current responsibility | Reuse |
|---|---|---|
| `FunctionalState`, `FunctionalTransition`, `EventHistory` | Typed functional state, ordered transitions, provenance and potential identity | Reuse unchanged in semantics; new direct-Z_T identities |
| `EventHistoryGenerationSpec`, `generate_event_history` | Materializes one explicit potential functional history | Reuse unchanged as generic materializer |
| `IntervalGrid`, `adjudicate_intervals` | B1 interval scoring and UNKNOWN/bounds handling | Reuse unchanged |
| `StructuralReachabilityEngine.evaluate` | Evaluates supplied structural snapshots/routes | Reuse low-level engine |
| `StructuralSnapshot`, `TransformationalStateSnapshot`, `TransformationalDeltaEngine` | Structural state/delta representations | Reuse data concepts with a new explicit Z_T axis; current validators only allow Z or G_A |
| `D2PotentialTrajectory` and route/trajectory primitives | Trajectory outcomes under Reach | Reuse underlying algorithms with direct-Z_T adapter |
| `QXHistoryMass` and common-R certificates | Target history weighting and paired exogenous regime | Reuse after new DGP/history identities and support review |

### 2.2 Existing orchestrators and treatment-specific components

In `03_EXPERIMENTS/C10-S/harness/c10s_world_pipeline.py`:

- `materialize_c10s_complete_world` and `materialize_c10s_complete_world_from_dgp` are explicitly D2 + direct-g_A compositions. They must not be used unchanged as a direct-Z_T pipeline.
- `evaluate_factorial_structural_reachability`, `evaluate_g_a_potential_trajectories` (via the existing world-pipeline call), `generate_g_a_event_history_potentials`, and the g_A truth/evaluator path are treatment-axis specific. Do not relabel their vector keys as Z_T.
- `evaluate_d2_structural_deltas`, D2 trajectory generation and D2 EventHistory are also not the direct-Z_T path.
- `c10s_functional_history.py` currently defines `Source = D2 | G_A | G_M | TRAJECTORY`; trajectory rules accept `D2` or `G_A`. The current rule generator does not accept a direct structural Z_T axis.

### 2.3 Existing integrated V_CONT benchmark

The historical integrated contract fixes:
- the synthetic Value dimension and B1/V_CONT rule;
- common-exogenous paired potentials;
- assignment and benchmark provenance;
- Analyzer/Sealer/Evaluator separation;
- explicit non-equivalence of `ITT_G` and `θ_A`;
- `theta_a_truth=None` in the integrated assignment benchmark.

Retain this benchmark as a regression/reference object. Do not silently change its estimands, DGP identity, seed bank, roster or frozen results to accommodate the new experiment.

## 3. Minimum new surfaces

The smallest coherent extension consists of six new or extended interfaces. These are design requirements, not authorization to code them.

### A. Pre-intervention structural world fields

Define a new direct-intervention DGP/world identity with a dedicated pre-Z structural field such as `C_deploy_slot`. It must be distinct from D2 `c_resource`, `c_install`, `C_dep*`, `A_f_post`, receipt/attempt/install events and all downstream states.

The intervention versions `I_T(0)` and `I_T(1)` must specify exactly which upstream field(s) change and why this is a coherent, realizable structural intervention. Any shared deployment slot requires the assignment/interference unit to reflect that sharing.

### B. Frozen, independent `U_τ/P_τ(S,C,L)` evaluator

Define a versioned candidate transformation `τ) and a deterministic tri-state predicate over pre-attempt structural conditions. The same predicate version must independently evaluate both potential structural snapshots:

`T_acc(z) = P_τ(S(z), C(z), L(z))`.

The predicate must not read Z_T as an accessibility shortcut, installation/activation success, Reach, trajectory, EventHistory, B1 state, S3, Outcome or Value. Preserve TRUE/FALSE/UNKNOWN with evidence/provenance. Accessibility universe, transformation identity/equivalence and evidence rule must be frozen ex ante.

### C. Direct-Z_T potential builder and Reach adapter

Create an immutable paired potential object keyed at minimum by:

`world × unit/history × intervention-version × Z_T × common-R`.

It binds the baseline history, pre-Z structural fields, intervention version, `P_τ) identity/result, reconstructed T_acc snapshot/delta and provenance.

The builder applies the same `P_τ) to both potential structural configurations, then supplies those reconstructed snapshots to the existing low-level Reach engine. It must not call D2 or g_A builders as a shortcut.

### D. Direct-Z_T trajectory adapter

Use existing route/trajectory algorithms and common-random-number primitives, but bind every trajectory to the exact direct-Z_T Reach object and potential identity. Preserve the same history and common exogenous draws across both potential arms. Unknown/unsupported states remain unknown/unsupported, not silently unreachable or successful.

### E. Direct-Z_T functional mechanism and EventHistory adapter

Reuse `FunctionalState`, `FunctionalTransition`, `EventHistory`, `EventHistoryGenerationSpec` and `generate_event_history`.

Add a separately specified causal mechanism that maps declared downstream realization/trajectory events and other ex-ante allowed causes into ENABLED and/or admission-behavior transitions. It must not set B1 compliance merely because `Z_T=1), `P_τ=TRUE) or installation succeeded.

The direct-Z_T EventHistory generator should produce one complete immutable history per unit/history × Z_T × common-R, with provenance for:
- intervention and pre-attempt structural state;
- `P_τ) and T_acc reconstruction;
- Reach and trajectory;
- functional mechanism and each transition;
- B1 profile/grid/rule versions.

The generic EventHistory materializer can then materialize those explicit state paths.

### F. Direct-Z_T truth evaluator and bridge

Add evaluator-only paired-potential truth over the declared target `q_X^*) and common-R regime, applying the existing unchanged B1 adjudicator to each potential EventHistory. It must keep separate:
- `theta_T^{pkg}) structural-package truth;
- `theta_A(q_X^*,r_common;V_CONT)) only if the accessibility-policy contrast is actually instantiated/identified;
- first-stage `ΔT_acc);
- Reach/trajectory mechanism contrasts;
- observed/S3 estimates and their measurement uncertainty.

Truth oracle, observed evidence, Analyzer and Evaluator must remain firewalled. Existing D2/g_A evaluators are not substitutes.

## 4. Minimal dependency chain

`Z_T → I_T(z) → [S(z),C(z),L(z)] → P_τ → T_acc(z) → Reach(z) → Trajectory(z) → functional mechanism → EventHistory(z) → B1 → V_CONT(z)`

This is the required data/provenance chain, not proof of mediation. Each arrow needs a versioned rule and explicit causal timing. Any additional path from `Z_T), the deployment slot, package, staffing, resources or other co-intervention directly to functional state/V_CONT must be represented.

## 5. Identification: the non-negotiable distinction

A randomized `Z_T) can identify the total effect of assignment to the specified intervention package on V_CONT under the synthetic DGP's assumptions. It does not automatically identify the accessibility-specific `θ_A).

To support `θ_A(q_X^*,r_common;V_CONT)`, the intervention pair must be an operational implementation of `g_1/g_0) under a common feasible regime. The design must establish:
1. same target history/population and common baseline;
2. same q_X and common-R distribution;
3. independent first stage on T_acc, measured before downstream outcomes;
4. ex-ante intervention-version equivalence for Value-relevant pathways;
5. no unaccounted direct path from the intervention or its components to functional state/V_CONT;
6. support/positivity and no unhandled interference;
7. independent T_acc and V_CONT measurement;
8. pre-specified sensitivity and falsification rules.

If the intervention changes both accessibility and another Value-relevant feature (e.g. service capacity, resources, permissions, quality, cost, risk or timing), the result is a package effect unless the additional path is separated by design. Setting a DGP coefficient to zero is a model assumption, not empirical evidence of exclusion; it must be declared as part of the bounded synthetic DGP and challenged with alternative-path scenarios.

## 6. Reuse-versus-build matrix

| Layer | Reuse | Build/adapt |
|---|---|---|
| C10-D1 estimand logic and identification gates | Yes | Instantiate, do not rewrite |
| VCONT-B1-MIN / Gate 126–128 / DEC-C10-103 | Yes | Carry exact scope and version |
| Common-R and q_X primitives | Yes | New world/history keys and support checks |
| FunctionalState/EventHistory schemas | Yes | New Z_T potential identities |
| EventHistory generic materializer | Yes | Supply direct-Z_T state paths |
| B1 IntervalGrid/adjudicator | Yes | No scoring change |
| Low-level Reach engine | Yes | Direct-Z_T snapshot adapter |
| Trajectory algorithms | Yes | Direct-Z_T trajectory adapter |
| D2/g_A structural builders | No | New upstream structural potential builder |
| D2/g_A FunctionalHistory rules | No | New direct-Z_T causal mechanism/adapter |
| D2/g_A orchestrator | No | New thin direct-Z_T orchestrator |
| D2/g_A truth evaluators | No | New paired-potential evaluator |
| Analyzer/Sealer/Evaluator principles | Yes | New evidence/estimand bindings and provenance |

## 7. Recommended sequence — no parallel rebuild

1. **Freeze the design boundary:** accept the reuse map and decide whether the target is `θ_A(q_X^*,r_common;V_CONT)` (preferred scientific target) or only `θ_T^{pkg}`. No code yet.
2. **Close the intervention ontology:** specify `τ), pre-Z `C_deploy_slot), intervention versions, and `P_τ(S,C,L)). This is the immediate next design task.
3. **Run a static compatibility review of the proposed field schema** against existing `StructuralSnapshot`, `TransformationalStateSnapshot`, `TransformationalDelta`, Reach and trajectory contracts. No test execution.
4. **Specify the functional causal rule** from trajectory/realization to B1 states without forcing B1 compliance.
5. **Specify the six interfaces and identity keys** above, then produce a file-level change list.
6. Only after explicit user/governance authorization: implement on the research branch; run technical tests separately from any scientific DGP execution; obtain separate authorization for DGP generation/calibration/assignments/experiment runs.

## 8. Explicit non-goals

- No rebuilding the Value construct, V_CONT selection or B1 scorer.
- No changes to existing D2, g_A, theta_A frozen identities or seed banks.
- No relabelling of D2-Z or g_A as Z_T.
- No reuse of the original theta_A identity bank for the new intervention.
- No claims that a synthetic positive closes C10 generally or demonstrates real-world empirical causality.
- No code, tests, DGP, data, assignments, calibration, sample-size, CI or workflow dispatch authorized by this crosswalk.

**Disposition:** `HIGH_REUSE_CONFIRMED / SIX_NARROW_INTERFACES_REQUIRED / THETA_A_REMAINS_DISTINCT_FROM_STRUCTURAL_PACKAGE_TE / DESIGN_ONLY`.
