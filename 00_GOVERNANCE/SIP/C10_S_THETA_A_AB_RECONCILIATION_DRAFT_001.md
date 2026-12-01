# C10-S — reconciliación del diseño confirmatorio theta_A con AB-01…AB-09

**ID:** C10-S-THETA-A-AB-RECON-001  
**Version:** Draft 001  
**Date:** 2026-11-30  
**Branch:** `research/c10-s-consolidation-draft`  
**Status:** BOUNDED SCOPE ACCEPTED BY USER FOR THIS RESEARCH PROPOSAL / NOT CANONICAL MAIN DECISION / NOT DESIGN FREEZE / NOT IMPLEMENTATION OR EXECUTION AUTHORIZATION.  
**Authority:** `00_GOVERNANCE/README.md` and `CHATGPT_BOOTSTRAP.md` on `main`; canonical AB ledger `00_GOVERNANCE/SIP/C10_S_AB_RESIDUAL_INPUT_CLOSURE_LEDGER_DRAFT_001.md` on `main`; accepted C10-S design decisions and the research-branch theta_A runner/DGP implementation.  
**Purpose:** record the user-accepted boundary for a first, narrow synthetic theta_A confirmation and distinguish (a) AB requirements represented by the current bounded synthetic theta_A experiment, (b) assumptions explicitly stipulated by its DGP, (c) AB requirements not represented by this experiment, and (d) the remaining canonical governance decision required before confirmatory execution. This document does not amend the AB ledger on main or close AB gates.

## 1. Governing interpretation and boundary

GitHub `main` remains the canonical governance source. The current bootstrap routes C10 work to recovery and consolidation of the canonical methodological state before new empirical execution and grants no execution authorization. The current canonical versions remain RMA v3.38, Evidence→Claim Matrix v1.47 and RMA traceability v3.38. C09 remains bounded empirical support; C10 ΔT_acc→ΔV remains open.

The AB ledger on main explicitly distinguishes DESIGN RESOLVED from MATERIAL INPUT OPEN, EVIDENCE GATE OPEN, TRANSFER TO C and NOT AUTHORIZED. In particular, its AB-06/07 sections require a 16-cell joint C_dep distribution (or validated equivalent), leave numerical probabilities and sensitivity open, and state that no executable fixture, simulation or experiment is authorized by that ledger. The current research DGP instead uses a single all-true point mass. User acceptance of the narrower estimand boundary does not silently resolve or override this canonical conflict. A synthetic stipulation can define a bounded DGP value for a simulation; it does not demonstrate that a corresponding material object, real-world mechanism, exhaustive inventory, measurement system or empirical condition exists.

The current theta_A runner is a narrower direct-`g_A` synthetic experiment embedded in a composed synthetic world. It is not a materialized service/configuration instance and is not, by itself, the full AB-01…AB-09 closure package. Its outcome is the direct-policy `THETA_A_QX_GA_RCOMMON_VCONT` contrast on the declared B1 scalar outcome. It does not test a general vector Value construct or establish the causal claim ΔT_acc→Value.

## 2. Source snapshot inspected

Research branch: `research/c10-s-consolidation-draft`.

| Artifact | Inspected identity | Role |
|---|---|---|
| `harness/theta_a_confirmatory_runner.py` | blob `3b4cc22c9ff9c8d70d51fd93f7e058bfe8ada20b` | Frozen five-scenario roster, N/M/R design, seed-bank binding, preflight/execution boundary and decision adjudication |
| `harness/theta_a_calibration_dgp.py` | blob `ca48e92fd06831e80798a1928694b43399356e40` | Synthetic world, D2 mechanism, Reach/trajectory, direct-`g_A`, functional history and interval S3 fixture |
| `harness/c10s_world_pipeline.py` | current research-branch source inspected | Composition and validation of structural potentials, Reach, trajectories, D2 VCONT truth, direct-`g_A`, S3, Sealer, Analyzer and Evaluator |
| `harness/README.md` | blob `31459af42e376478151514cc7ad88ff06aa73498` | Historical boundaries and implementation caveats |
| `00_GOVERNANCE/SIP/C10_S_AB_RESIDUAL_INPUT_CLOSURE_LEDGER_DRAFT_001.md` | main blob `8450b006262f19176d2ba31fb77a2f714554dcf1` | Canonical AB residual input/evidence ledger |

This is a static documentary/code inspection only. No code was changed, compiled or executed for this reconciliation.

## 3. AB-01…AB-09 crosswalk

| AB gate | What the theta_A synthetic implementation actually represents | What remains outside / open | Disposition for this experiment |
|---|---|---|---|
| **AB-01 — CMP/PAR/REF/RUL/MET roster** | No physical CMP/PAR/REF/RUL/MET inventory is constructed by the theta_A DGP. The functional fixture has versioned profile/rule identifiers, but those are not proof of the accepted configuration-object roster or its physical binding coverage. | Snapshot-scoped object roster, IAM rows/cardinality, AST physical encoding/validation and evidence coverage remain open in the AB ledger. | **NOT REPRESENTED.** Not a numeric parameter to infer from the simulation. Does not block a purely abstract synthetic contrast if explicitly scoped as such; blocks claims that the runner represents a material configuration instance. |
| **AB-02 — C_src/C_dst/M, states and IAM** | The DGP stipulates functional states and a versioned profile configuration; it composes synthetic histories. | Physical source/destination schemas, payload serialization/canonicalization, concrete mapping M, IAM instance rows and snapshot evidence are not materialized. | **PARTIAL ABSTRACT STATE ONLY.** No physical mapping/IAM closure. |
| **AB-03 — F1/F2/A1/A2 transformation identity** | The canonical AB ledger §14 already records an abstract synthetic semantic specification for four DGP-local route cards (F1/F2/A1/A2). The current theta_A DGP itself generates one focal synthetic transformation `TAU-FOCAL`, one focal Reach route `ROUTE-FOCAL`, structural transitions and trajectories. | The four route cards are not materialized as four executable routes in this theta_A DGP; concrete material TID/SID/RID, actors, artifacts, dependencies and route-specific evidence remain open. Direct-`g_A` policy alternatives are not interchangeable with AB's A1/A2 transformation route. | **ABSTRACT DESIGN REUSED; NARROW DGP PARTIAL.** Do not recreate the abstract four-card design, but do not claim that this theta_A runner executes or validates the full four-route package. |
| **AB-04 — predicates and accessibility** | The composed pipeline retains structural U/R/C/X potentials, ΔT_acc*, Reach, trajectory, functional EventHistory and direct-`g_A` assignment. It keeps DGP truth separate from sealed observations and uses an independent Analyzer/Evaluator boundary. | Full AB predicate-to-field evidence crosswalk, material resource/dependency topology, exhaustive alternative-route truth, evidence coverage and real adjudication are not supplied by this narrow DGP. | **PARTIAL SYNTHETIC OPERATIONALISATION.** Supports a bounded synthetic estimand test, not full AB-04 material closure. |
| **AB-05 — F*, C0, G, H and oracle** | Synthetic world configuration, NeedPreZ stipulations, reserved `ThetaAVContTruthBundle`, common-regime certificates and versioned outcome/estimand are composed. Primary interval monitor selects `IDEAL_PERFECT_COMPLETE`; the Evaluator checks the reserved truth independently after Analyzer output. | This does not close the accepted atomic FP-01…08 profile, material C0/G roster, common H* anchor/value/unit or a generally validated independent oracle. Fixture stipulations are not material baseline evidence. | **PARTIAL SYNTHETIC TRUTH/ORACLE.** Exact B1 outcome oracle exists within the DGP; broader AB-05 requirements remain open. |
| **AB-06 — D2 policy/event mechanism** | D2 policy/event inputs are explicitly configured in the DGP and composed with functional EventHistory. The fixture distinguishes D2 programming from later functional and observation paths. | The current DGP hard-stipulates a narrow deterministic mechanism: `programmed_probability_by_z=(0,1)`, `attempt_if_programmed_by_z=(1,1)`, `background_attempt_by_z=(0,0)`, `receipt_given_attempt_by_z=(1,1)`, `install_given_receipt_by_z=(1,1)`, and a single joint technical-component vector `(True,True,True,True)` with mass 1.0. This is a synthetic reference fixture, not evidence that the AB event protocol, retries, rollback, background provision, actor/receipt evidence or material adapter exist. | **SYNTHETIC STIPULATION, NOT EMPIRICAL INPUT CLOSURE.** The perfect joint C_dep state must be described as a deliberate DGP boundary condition, not as observed success or a generally accepted probability model. |
| **AB-07 — joint C_dep distribution** | The code supplies a valid single-cell joint distribution for the four binary components: all four true with probability 1.0. It therefore preserves the joint representation rather than multiplying marginal probabilities. | No sensitivity family or calibrated numerical distribution for the 16 cells is exercised by this primary theta_A roster. AB ledger still requires justification/provenance and sensitivity for any broader D2 claim. | **ONE EXPLICIT SYNTHETIC POINT-MASS CASE ONLY.** Not a calibration, not evidence of independence, and not a robustness demonstration over the joint distribution. |
| **AB-08 — eligibility, q_X*, units and interference** | The reference DGP uses one baseline history class, equal unit masses `q_X=1/N`, direct-`g_A` assignment probability 0.5 by history, and a declared unit-independence condition for the Hoeffding interval. M=2 is a named fixed finite set; R=1,000 is within-world assignment replication. The target-support scenario adds an unsupported target history and expects structural abstention. | No general target population, empirical q_X distribution, multi-stratum support map, shared-resource cluster topology or empirical no-interference evidence is created. The independence condition is a model stipulation, not an observed fact. | **BOUNDED SYNTHETIC SUPPORT/WEIGHTING CONTRACT.** Valid only for the declared finite DGP and independence assumptions. No population transport or world-population inference. |
| **AB-09 — alternatives, R0–R3 and truth/observed** | Five scenario profiles include positive, null, negative, alternative-common direct-`g_A` truth zero, and target-support nonidentification. Truth is reserved for Evaluator; Analyzer receives sealed interval observations. Primary S3 is ideal/complete; imperfect observation is separate adversarial test territory. | The full alternative transformation universe and R0–R3 material truth/observation inventory are not closed. A single target-only support case does not prove exhaustive alternative-route coverage. The primary roster does not combine all missingness/censoring/interference/measurement adversaries. | **PARTIAL SCENARIO/SEPARATION COVERAGE.** Supports five declared DGP cases and the declared abstention case only; not full AB-09 closure. |

## 4. Important interpretation corrections

1. **The perfect D2/C_dep values are explicit synthetic stipulations.** The DGP sets the joint component vector to all-true with probability 1.0. This must not be presented as a measured rate, calibrated mechanism, empirical fact, or evidence that AB-06/07 have been materially closed.
2. **The alternative-common theta_A scenario is not AB's A1/A2 route.** It is an alternative direct-policy mechanism inside the `g_A` estimand. It tests whether the direct-`g_A` estimator falsely attributes a zero direct contrast; it does not instantiate the complete alternative transformation route universe.
3. **The target-support nonidentified scenario is a structural support test, not proof of exhaustive alternative-route enumeration.** Its expected abstention is conditional on the declared target/source support contract.
4. **Ideal S3 is a primary measurement condition, not measurement validation.** `IDEAL_PERFECT_COMPLETE` removes observation degradation by stipulation in the primary DGP. Imperfect/missing/censored observation belongs to separate adversarial robustness work and cannot be silently mixed into the primary estimand.
5. **The two fixed worlds do not define a population of worlds.** The equal-weight summary over M=2 is descriptive. No inferential MCSE or generalization across worlds is authorized.
6. **N=738 and the ±0.20 Hoeffding radius are conditional design calculations.** They rely on the accepted fixed q_X weights, p=0.5, bounded [0,1] outcome, complete interval observation and declared unit independence/no interference. The design is not empirical proof that these assumptions hold in any material system.
7. **The outcome remains B1 scalar VCONT.** It does not establish a general vector Value outcome or the broader causal claim ΔT_acc→ΔV.

## 5. What is covered sufficiently for the narrow synthetic question

Within the exact declared DGP and implementation, the current architecture provides a coherent bounded test target:

- a direct-`g_A` estimand and versioned scenario roster;
- explicit synthetic world and D2 inputs;
- structural potentials, ΔT_acc*, Reach and trajectory composition;
- direct-policy assignment with common-regime certificates;
- functional EventHistory generation and realized-history selection;
- interval S3 evidence, Sealer, observation-only Analyzer and independent Evaluator;
- a reserved truth for the four identified cases and the structural target-support abstention case;
- exact seed-bank provenance and a read-only preflight that validates the 10,000 planned assignment identities without executing them.

This is sufficient to define the *scope of the proposed synthetic evaluation*, not to claim that all AB requirements are satisfied. Software suite PASS and seed-bank preflight PASS establish software-contract and input-integrity evidence only.

## 6. Residual blockers before scientific execution

The blockers should be separated rather than reopening already resolved design decisions:

### 6.1 Required documentary closure for this narrow experiment

- Bind the accepted theta_A five-scenario roster and its exact DGP profiles to the AB ledger as a **bounded synthetic specialization**, including an explicit statement that AB-01/02 material schemas are out of scope rather than implicitly satisfied.
- Record the deterministic D2/C_dep point-mass fixture as an explicit synthetic boundary condition, with its limited interpretation and no empirical/calibration claim.
- Confirm that the primary ideal/complete S3 condition and the separate adversarial measurement tests match the accepted confirmatory protocol.
- Reconcile the direct-`g_A` alternative-common scenario with AB's A1/A2 terminology to prevent conflation.
- Record which AB gates are not needed to answer the narrow estimand and which would become mandatory if the claim is broadened to material configuration transformations, complete alternative routes, general Value or transport beyond the named DGPs.

### 6.2 Material/evidence gates that remain open for broader AB claims

- AB-01/02 physical roster, schemas, mapping, IAM, canonicalization and snapshot coverage.
- AB-03 four route cards and compatible transformation identities if a complete F/A route claim is intended.
- AB-04 complete predicate evidence and alternative universe.
- AB-05 atomic F* requirements, common H* and material C0/G definitions beyond the synthetic fixture.
- AB-06 event protocol/evidence beyond stipulated deterministic transitions.
- AB-07 broader joint C_dep distribution, provenance and sensitivity beyond the point mass.
- AB-08 target population, strata, q_X*, positivity/support and interference topology beyond the finite synthetic fixture.
- AB-09 exhaustive alternative universe, truth/observed coverage and adversarial measurement/interference cases.

These broader gates must not be represented as automatically closed by the theta_A experiment. The user has accepted the narrow boundary described in §9, so material AB-01/02 instantiation, executable four-route AB-03 and broader material-evidence requirements are excluded from the first theta_A estimand. That scope acceptance is recorded only on this research branch; it does not amend the canonical AB ledger on main. The AB-06/07 point-mass divergence is now resolved for this bounded reference case by canonical DEC-C10-S-THETAA-REF-001 on main. Broader AB-06/07 inputs and evidence remain OPEN. The decision does not authorize implementation or execution.

undefined


## 9. Accepted scope boundary and unresolved canonical authorization conflict

**User scope decision:** On 2026-11-30, the user explicitly accepted the following proposition for the *first narrow theta_A synthetic confirmation*: evaluate only the five declared scenarios within the two fixed synthetic worlds and the declared DGP assumptions; exclude material AB-01/02 configuration instantiation, executable/material four-route AB-03, and broader material-system evidence; treat deterministic D2/C_dep and ideal/complete S3 as synthetic stipulations; interpret results only for the direct theta_A estimand and B1 scalar VCONT within these declared DGPs. Do not infer general Value, transportability, or causal ΔT_acc→ΔV from this result alone.

**What this acceptance changes:** the research proposal's intended scope is now ACCEPTED BY USER. It removes the open question of whether the narrow scope is acceptable to the user.

**What it does not change:** it does not amend main, approve the AB ledger, grant Design Freeze, authorize new implementation, or authorize scientific execution. It does not convert AB-01…AB-09 material requirements into PASS.

**Specific canonical conflict to resolve:** the main AB ledger §§9–10 defines the four-component C_dep* joint distribution as a 16-cell conditional distribution (or validated equivalent), leaves numerical probabilities, structural zeros and sensitivity OPEN, and states that no executable fixture/parser/validator/code/simulation/experiment is authorized by that ledger. The current research DGP uses one all-true joint point mass with probability 1.0 and deterministic upstream D2 stage probabilities. Therefore the proposed first confirmation is a distinct, bounded synthetic specialization requiring an explicit canonical decision that either:
- authorizes this point-mass DGP as a deliberately restricted reference case for the theta_A estimand, without treating it as satisfying the broader AB-06/07 input requirements; or
- requires a different DGP consistent with the accepted AB-06/07 joint-distribution design before execution.

The user acceptance selected the narrow estimand boundary and Option A was subsequently adopted canonically by DEC-C10-S-THETAA-REF-001 on main. The canonical AB ledger §11 records the scoped exception while preserving the general 16-cell distribution and evidence requirements as OPEN.

**Next operation:** reconcile the governing C10-S mission/protocol, runner manifest, result schema and seed-bank identity to DEC-C10-S-THETAA-REF-001 and `BOUNDED_SYNTHETIC_REFERENCE_CASE`; then perform a read-only integrity preflight. This is preparation only. No scientific execution or assignment run is authorized.

`scientific_execution=false`  
`execution_authorized=false`


## 9. Supersession by accepted bounded-reference Decision Record

This reconciliation was drafted before the explicit canonical decision on main.
Its earlier statement that user acceptance did not override the AB-06/07
execution boundary is superseded, for the exact first theta_A confirmation
only, by main Decision Record
`00_GOVERNANCE/SIP/DEC-C10-S-THETAA-REF-001_BOUNDED_REFERENCE_DGP.md`
(`DEC-C10-S-THETAA-REF-001`, accepted 2026-11-30).

The accepted decision permits the already defined five-scenario synthetic
reference DGP under the exact frozen design and identities. The deterministic
D2 values and all-true joint C_dep point mass are stipulated synthetic
boundary conditions, not empirical observations or calibrated probabilities.
AB-06/07 remain OPEN for broader material-system claims. No additional AB-06/07
inputs, scenarios, sensitivity families or empirical materializations are
required for this bounded synthetic execution.

This supersession does not alter the remainder of the AB crosswalk or close
any broader AB gate. In any conflict concerning this bounded theta_A run, the
accepted main Decision Record governs.
