# Chapters 4–6 — TGCV Source Readiness and Claim-Boundary Map

**Record ID:** TV-CH-04-06-SOURCE-READINESS-001  
**Version:** 0.5  
**Date:** 2026-12-08  
**Editorial branch:** `strategy/transformational-value-learning`  
**Scientific source of truth:** GitHub `main`  
**Related planning record:** `TV_LEARNING_22_CHAPTER_SOURCE_CROSSWALK_v0.1.md`  
**Status:** CHAPTER 4 CLOSED; CHAPTER 5 PRE-DRAFTING REVIEW; CHAPTER 6 SOURCE PREPARATION PENDING

## 1. Purpose and method

This record identifies the current authoritative TGCV sources relevant to Chapters 4–6 of the proposed book. It does not redefine TGCV, modify scientific claims, or approve chapter drafting.

Initial sources were checked on 2026-12-01; the Core and current claim matrix were rechecked during Chapter 5 preparation. Other blob references preserve the initial source snapshot unless explicitly updated. The editorial planning record is maintained on `strategy/transformational-value-learning`. The current TGCV Core and the current Evidence→Claim Matrix take precedence over older conceptual or exploratory documents.

Every proposed chapter statement must be classified as one of:

- **Conceptual definition:** a currently accepted analytical distinction or working definition.
- **Formal/conceptual result:** a formal relation or counterexample, not automatically empirical or causal evidence.
- **Bounded empirical evidence:** a finding supported only within its specified domain, data, design and scope.
- **Hypothesis:** a relation or contribution still requiring testing.
- **Open question / non-identified:** a link or construct for which the current source base does not establish a result.

A source's existence does not make every statement in it canonical. Non-canonical proposals and historical documents are identified as such.

## 2. Canonical source hierarchy and version controls

The following sources were verified on `main`:

| Source | Current Git blob SHA | Authority and use |
|---|---|---|
| `01_CORE/architecture/TGCV_CORE_v_current.md` | `cf3f88110928b1fc41191bdab2248c4eeded80ad` | Canonical stabilized conceptual Core; primary authority for Chapters 4–6. |
| `01_CORE/architecture/TGCV_ARCHITECTURE_CURRENT.md` | `fc4cced9c569269179406f3a7310ba403c0dc503` | Current research architecture and bounded scientific-status summary. |
| `00_GOVERNANCE/EVIDENCE_TO_CLAIM_MATRIX_CURRENT.md` | `a81b1486378f55b83731665808d87ea9aef7b465` | Current v1.51, verified 2026-12-08; supersedes historical v1.47 snapshot. |
| `00_GOVERNANCE/SIP/TGCV_CROSS_DOMAIN_END_TO_END_ACCESSIBILITY_OUTCOME_VALUE_MAP_001.md` | `d900f340281fa5c598d9783633ef94706f1e048f` | Consolidated chain-level evidence map; not a claim-status authority by itself. |
| `02_LITERATURE/TGCV_REACHABILITY_LINK_TRAJECTORY_SUFFICIENCY_GATE_v0.1.md` | `f51c3f1aeaa22b20550756301cbefd34e6242091` | Formal/conceptual gate; PASS for bounded analytical distinctions, not causal sufficiency. |
| `03_EXPERIMENTS/TR-131/execution/TR131_SCIENTIFIC_DISPOSITION_001.md` | `658dddd48d804af8a23e7ad605c5e99fec07e950` | Closed, bounded scientific finding on representation insufficiency. |
| `03_EXPERIMENTS/TR-131/execution/TR131_TRANSFORMATION_SPACE_DYNAMICS_ANALYSIS_001.md` | `6e44453788dcffd0d5fca9166864f8c0779d40f7` | Adopted descriptive analytical layer; not a causal theory or value model. |
| `03_EXPERIMENTS/TR-131/execution/TR131_TRANSFORMATION_SPACE_DYNAMICS_FORMAL_SPEC_001.md` | `5fcfd46aabb0ab8b60052392d5c3a9acfc6ddfef` | Candidate formal specification; formal/conceptual only, not experimental or Core status. |
| `03_EXPERIMENTS/TR-131/execution/TR131_TRANSFORMATION_SPACE_TRAJECTORY_FORMALISM_REVIEW_001.md` | `1a2bc9764006618d29cdb24742531583c4a299d4` | Literature/competitor review and hypothesis boundary; not a canonical definition. |
| `00_GOVERNANCE/SIP/TGCV_C09_KGFS_D5A_CLOSURE_RECORD_001.md` | `98068ff4a6ce6d086fb6a4a012133a04e3353e62` | Bounded real-world causal accessibility-intervention result for the studied KGFS setting. |
| `00_GOVERNANCE/SIP/TGCV_C09_KGFS_ACCESSIBILITY_TO_TRAJECTORY_BRIDGE_001.md` | `1823034e1a768fb76101267a1e7282cd25f8c68d` | Bounded bridge from randomized structural accessibility intervention to subsequent trajectories. |
| `00_GOVERNANCE/SIP/TGCV_C09_KGFS_TRAJECTORY_VARIABLE_AUDIT_001.md` | `8db1de5f55c8f0c9f5291e01cd529daa17ea3971` | Exact variable-level reproducibility audit, 74/74 files. |
| `05_ASSETS/Research_Prospectus/TGCV-EXT-RP-001_v0.2.md` | `819c8e97048c40abbde3013909d290b552722a76` | Historical research-programme snapshot; current matrix supersedes earlier claim status. |
| `05_ASSETS/Vision_Paper/TGCV-EXT-VP-001_v0.3.md` | `92c4409827906223b809767f4316e873c9a5d351` | Public-facing source snapshot; current matrix supersedes earlier claim status. |

The editorial branch's existing Chapter 3 source-readiness record is a useful precedent for evidence handling, but it does not supersede current `main` sources.

## 3. Chapter 4 — Conditions, Relations and Constraints

### 3.1 What is currently supported

**Conceptual definitions and distinctions**

- The ontological minimum remains `S`, the relevant system state/configuration.
- Context, conditions, relations, reachability, trajectories and value are not independent ontological primitives.
- The current analytical object is `T_acc = F(S,C,L)`.
- A candidate transformation `τ` is accessible when its relevant realization conditions satisfy the independently specified predicate `P_τ(S,C,L)=1`.
- Conditions and constraints therefore belong to the analytical/operational specification of admissibility, not to an enlarged ontology.
- The relevant conditions, resources and constraints must be declared in a domain-appropriate way; they cannot be inferred retrospectively from a realised transformation or favourable outcome.

**Sources**

1. `TGCV_CORE_v_current.md`, §§1–2 and §8: authoritative boundary for `S`, `C`, `L`, `T_acc` and non-primitive status.
2. `TGCV_ARCHITECTURE_CURRENT.md`, §§1–2 and §9: corroborates the analytical role of explicit accessibility and the integrity constraints.
3. `TR131_TRANSFORMATION_SPACE_DYNAMICS_FORMAL_SPEC_001.md`, §§3, 5, 6 and 11: candidate formal treatment of independently specified accessibility, rules/constraints, comparability and domain-independent semantic roles. This is a candidate specification, not a Core amendment.
4. `D-OPS-20_FORMAL_TO_EMPIRICAL_BRIDGE_AUDIT_v0.1.md`: PDDL provides a strong example of action schemas with preconditions/effects and applicability assessed against a frozen symbolic state. It is an illustrative formal analogue, not TGCV's universal implementation.
5. Existing bilingual glossary entries include context, environment, constraint, dependency, system boundary, requirement and bottleneck. They provide reusable terminology, subject to their individual editorial status.
6. `TV-DIA-002` (water-network relationships) can illustrate components and relations in a concrete system. It does not by itself establish a general TGCV theory of relations.

### 3.2 Important limitation: relations

The current Core explicitly says relations are not ontological primitives. The source set reviewed does not yet provide a single canonical, general taxonomy of relations or a complete formal account of how all relations enter the accessibility mapping.

Accordingly, Chapter 4 may explain relations as domain-specific structural features that can affect whether transformations are admissible, and illustrate their role in system representations. It must not:

- add a primitive `R` to the canonical Core;
- treat all relations as equivalent or assume one universal relation taxonomy;
- imply that the candidate formal specification v0.3 is canonical;
- infer accessibility merely from the presence of a relationship or network connection.

The completed Chapter 4 source map and reviewed manuscripts provide the bounded treatment of relations; no universal taxonomy is claimed.

### 3.3 Chapter 4 readiness

**Status: EDITORIAL AND TECHNICAL CLOSURE — BOTH LANGUAGE MANUSCRIPTS APPROVED; PUBLICATION NOT AUTHORISED.**

See [section source map](TV_CH_04_SECTION_SOURCE_MAP_v0.1.md) and [closure verification](TV_CH_04_SOURCE_AND_ASSET_VERIFICATION_v0.1.md). The closed manuscripts are not reopened by this record.

## 4. Chapter 5 — From Accessible Possibilities to Trajectories

### 4.1 Supported analytical distinctions

The current source base supports a careful explanation of the following non-equivalent objects:

- `T_acc`: transformations accessible under specified current conditions and rules.
- `T_real`: transformations actually realised.
- `Reach`: future states/configurations reachable through admissible sequences under declared transition semantics.
- `Trajectory`: temporal sequence or structure of realised transformations and resulting states, or a declared structure of admissible paths where the analysis is counterfactual.
- `Outcome`: domain-specific observed consequence.
- `Value`: downstream evaluated consequence, requiring an explicit valuation context/definition.

The current Core's chain `ΔT_acc → ΔReach → ΔTrajectory` is a conditional analytical architecture, not a universal causal law. The Reachability Link / Trajectory Sufficiency Gate explicitly provides counterexamples to universal implications:

- `ΔT_acc ≠ 0` with `ΔReach = 0` where a changed transformation is redundant under fixed semantics;
- `ΔT_acc ≠ 0` with `ΔReach ≠ 0` where a new transformation enables a previously unreachable configuration;
- same Reach with different trajectory/path structure;
- same observed trajectory with different counterfactual trajectory sets;
- Reach changes caused by constraints or initial conditions without identical `ΔT_acc`.

### 4.2 Sources and evidentiary role

1. `TGCV_CORE_v_current.md`, §4: current high-level dynamic chain and its conditional wording.
2. `TGCV_REACHABILITY_LINK_TRAJECTORY_SUFFICIENCY_GATE_v0.1.md`, §§2–5 and §§8–10: formal/conceptual distinction and counterfactual constructions. Gate PASS is bounded to analytical sufficiency distinctions; empirical causal effect and predictive superiority are explicitly not established.
3. `TR131_TRANSFORMATION_SPACE_DYNAMICS_FORMAL_SPEC_001.md`, §§3–10 and §16: separates accessibility, realisation, trajectory, outcome and value; feedback from realised transformations to future accessibility is explicitly a hypothesis.
4. `TR131_TRANSFORMATION_SPACE_DYNAMICS_ANALYSIS_001.md`, §§1–10: adopted descriptive TSDA layer; records identity turnover and trajectory-level accessibility reconfiguration, while explicitly denying causal or value inference.
5. `TR131_SCIENTIFIC_DISPOSITION_001.md`: TR-131 closed PASS for representation insufficiency. Under its frozen construction, equal tested `(S,C,T_acc)` representations were compatible with different realised transformations/trajectories. This does not establish formal irreducibility, generality, causal value creation or cross-domain predictive validity.
6. `TR131_TRANSFORMATION_SPACE_TRAJECTORY_FORMALISM_REVIEW_001.md`: establishes prior-art pressure. State/action/transition/trajectory machinery, affordance formalisms and dynamic-capability pathways are not novel merely by being named. The possible contribution remains a hypothesis about explicit transversal representation of `T_acc` and its evolution.
7. `TGCV_CROSS_DOMAIN_END_TO_END_ACCESSIBILITY_OUTCOME_VALUE_MAP_001.md`: consolidates case-level roles and boundaries across SWIM, KGFS, IT-G1 and boundary cases.

### 4.3 Bounded empirical evidence that may be used

**A. TR-131 / VisitAll and PRISM**

The two-domain reconstruction contains 36 transition records (20 VisitAll and 16 PRISM). The adopted TSDA record reports zero invalid records and zero descriptor mismatches in the independent mathematical audit. This supports bounded operational reconstruction of realised transformations, successor states and successor accessibility using common descriptors while preserving domain-specific transformation identities.

It does **not** establish that `ΔT_acc` caused a trajectory change, that the representation is universally transversal, or that it creates value.

**B. KGFS / C09**

The randomized early expansion of rural financial-service infrastructure provides the current bounded real-world causal support for the proposition that a structural accessibility intervention affected subsequent household/economic trajectories in the studied setting. The D5-A record identifies the structural intervention independently of downstream take-up and outcomes. The trajectory audit reports exact variable-level reproducibility across 74/74 public data files.

The current Evidence→Claim Matrix v1.51 classifies C09 as **PASS — BOUNDED EMPIRICAL CAUSAL SUPPORT**. This is a bounded claim-level result, not a universal law. It does not show that every accessibility change changes trajectories, establish a universal effect size, or demonstrate causal `ΔT_acc → ΔV`.

### 4.4 Chapter 5 readiness and preparation

**Status: OWNER-APPROVED DIDACTIC DESIGN — INTEGRATED PRE-DRAFTING REVIEW PENDING.**

The [section source map](TV_CH_05_SECTION_SOURCE_MAP_v0.1.md) and [didactic design](TV_CH_05_DIDACTIC_DESIGN_v0.1.md) govern nine sections, seven bilingual learning objectives, the approved fictional pipe-inspection exercise and ten approved figures (twenty ES/EN SVG assets planned). The chapter is registered as planned. External source selection comprises Meadows, Fox and Long, LaValle, Arthur and Pierson; direct passage retrieval provenance remains to be confirmed before citation reliance. Sterman remains a deferred candidate. No final figures or manuscripts are created by this record.

The current matrix v1.51 distinguishes bounded empirical trajectory causality (C09), bounded synthetic causal value support (C10, V_CONT only), and open general trajectory sufficiency, causal identification, empirical value causality and predictive validity. C08 remains a hypothesis. The Core is unchanged. C09 does not imply C10.

### 4.5 Terminology and teaching boundaries

The three owner-approved bilingual glossary definitions are TV-TERM-025 (reachability), TV-TERM-026 (trajectory) and TV-TERM-027 (path dependence). Their canonical wording and first-use guidance are maintained in [terminology.yml](../terminology.yml). Reuse earlier terms where relevant rather than duplicate definitions. Preserve Spanish “bucle de realimentación”. Distinguish immediate accessibility, bounded potential reach, admissible sequences, actual transitions and partial observations. Explain path dependence through persistent mechanisms and reversibility relative to declared state variables and conditions. No new Core primitive.

The next gate is integrated editorial reconciliation, bilingual design equivalence and explicit owner drafting authorisation. Publication remains unauthorised.

## 5. Chapter 6 — Transformation and Value: The Necessary Distinctions

### 5.1 Current canonical position

The current Core places Value downstream:

`ΔT_acc → ΔReach → ΔTrajectory → Outcome → Value`

Value is an evaluative layer, not an ontological primitive and not a retrospective justification for the Core. The analytical chain does not itself establish that every link is causal or even identified in every domain.

The Research Prospectus v0.2 states explicitly that each relation requires its own definition, operationalisation and evidence. It keeps accessibility, Reach, Trajectory, Outcome and Value separate. Its historical open-question framing is qualified by the current bounded synthetic result; general and empirical value causality remain open.

### 5.2 Evidence and open boundary

1. The current Evidence→Claim Matrix v1.51 classifies C10 as **PASS — BOUNDED SYNTHETIC CAUSAL SUPPORT** for the causal-generation component of V_CONT under the frozen synthetic identification contract (C10-S Direct Z_T). This is not independent material-system evidence, predictive validation or a universal valuation function. The experiment is closed; no rerun is authorised.
2. C09/KGFS provides bounded empirical causal trajectory support, not causal value support. Income, poverty and wellbeing variables are not automatically TGCV Value.
3. Earlier cross-domain maps and C10C-002/003 remain qualifying historical evidence: C10C-002 did not execute a value regression; C10C-003 did not identify accessibility. Neither provides positive causal value evidence.
4. VSL paired E1/E2 demonstrates that increased accessibility can coexist with unchanged synthetic value under its frozen construction. No universal positive value implication follows.
5. The Reachability Gate excludes value creation from its PASS. Value remains separate from accessibility; the chain is not a definition of causal contribution.
6. G4 general causal identification and G5 empirical value causality, predictive validation and general Value remain open. Independent replication and broader endpoints are required.

### 5.3 Required conceptual work for the chapter

Chapter 6 should teach distinctions, not offer a premature TGCV theory of value. The source map should cover:

- transformation vs state change, action, operation and realised transition;
- accessible possibilities vs realised transformation;
- Reach vs Trajectory;
- Outcome vs Value;
- value-relevant outcome vs explicitly evaluated value;
- potential, expected and realised value only where an appropriate authoritative definition/source is identified;
- contribution vs attribution and causal effect, with no unsupported inference from the upstream chain;
- whose value, under what evaluative criteria, time horizon and distributional perspective.

The current TGCV sources establish the downstream placement, bounded synthetic causal support and open general/empirical causal boundary, but do not yet supply a complete canonical TGCV definition of Value, a universal valuation function, or a settled method for aggregating value across stakeholders/domains. These must be sourced, explicitly proposed as editorial framing, or left as open questions—not invented as settled TGCV science.

### 5.4 Historical-source warning

`05_ASSETS/Research_Notes/TGCV_FOUNDATIONAL_MANIFESTO_v0.1.md` is useful for intellectual provenance and the history of the programme. Its earlier vocabulary, axioms and capability architecture are not the current canonical Core and must not be silently imported as current TGCV definitions. The current Core and current governed claim state take precedence.

### 5.5 Chapter 6 readiness

**Status: PARTIAL SOURCE COVERAGE — CONCEPTUAL DISTINCTIONS SUPPORTED; VALUE DEFINITION AND EVALUATION LITERATURE GAP REMAINS.**

The chapter can be grounded in the current downstream boundary and the explicit non-claims. It cannot yet present a complete definition or model of Value as a settled TGCV construct. A dedicated literature/source review and a clear decision about what the book explains versus what it leaves open are required.

## 6. Consolidated claim/source matrix

| Chapter | Claim or teaching point | Classification | Primary source(s) | Boundary |
|---|---|---|---|---|
| 4 | `S` is the ontological minimum; conditions/context/constraints enter the analytical mapping | Conceptual definition | Current Core §§1–2 | Do not add primitives. |
| 4 | `T_acc` is derived through an independently specified predicate | Conceptual/formal definition | Current Core §2; TR-131 Formal Spec §§3, 11 | Do not infer accessibility from realised actions or outcomes. |
| 4 | Relations can be relevant to system structure and admissibility | Domain-specific analytical framing | TV-DIA-002; systems-engineering references; candidate TR-131 specification | No canonical universal relation taxonomy; no primitive `R`. |
| 5 | `T_acc`, `T_real`, Reach and Trajectory are distinct | Conceptual/formal distinction | Current Core §4; Reachability Gate; TR-131 Formal Spec | Analytical distinction is not causal proof. |
| 5 | A change in `T_acc` can, but need not, alter Reach/Trajectory | Formal/conceptual result | Reachability Gate §§3–5 | Conditional relation; no universal implication. |
| 5 | TSDA can describe bounded temporal accessibility reconfiguration | Bounded empirical/methodological evidence | TR-131 TSDA §§6–10 | 36 records / two domains; no causal or value inference. |
| 5 | Structural accessibility intervention affected subsequent trajectories in KGFS | Bounded empirical causal evidence | KGFS D5-A, bridge, 74/74 audit; Evidence Matrix v1.51 C09 | One bounded setting; no universal generalisation or value effect. |
| 6 | Value is downstream of Outcome in the current analytical architecture | Conceptual definition | Current Core §6; Research Prospectus v0.2 §3 | Does not define a universal valuation function. |
| 6 | Accessibility change contributes causally to V_CONT under the frozen synthetic contract | Bounded synthetic causal evidence | Current Evidence Matrix v1.51 C10 | No empirical causal value, predictive or general Value claim. |
| 6 | General and empirical causal value linkage and predictive validity remain open | Open question | Current Evidence Matrix v1.51 G4/G5 | C09 does not imply C10; no universal causal law. |
| 6 | Outcome/value-relevant variables are not automatically TGCV Value | Conceptual/evidentiary boundary | KGFS D5-A and variable audit; cross-domain map; C10 evidence records | Do not equate income, poverty, wellbeing or other endpoints with Value without an explicit valuation framework. |

## 7. Priority work still required

### Chapter 4
Closed; preserve reviewed manuscripts and separate publication gates.

### Chapter 5
Complete source provenance checks, source-map and asset-register reconciliation, bilingual design review and explicit drafting gate. Then draft and review paired sections, construct and verify approved SVGs, and reconcile actual citations and glossary links. No new scientific execution.

### Chapter 6
Identify and review value literature (multi-stakeholder value, value theory/evaluation, public/social value and systems engineering as appropriate). Separate external concepts, editorial framing and governed TGCV evidence. Preserve contribution/attribution, outcomes, evaluation criteria and the bounded synthetic versus empirical distinction. Do not anticipate chapter design or approval.

### Shared assets
Reuse existing diagrams only where their semantics fit; register approved new figures and verify bilingual labels, captions, alt text and links before manuscript closure.

## 8. Non-actions

This record does not:
- modify `TGCV_CORE_v_current.md`, RMA, Evidence→Claim Matrix, scientific STATUS or any experiment;
- upgrade C08, C09, C10 or any other scientific claim;
- make the non-canonical TR-131 formal specification a Core definition;
- treat the older Foundational Manifesto as current authority;
- create Chapter 4, 5 or 6 manuscripts or empty placeholders;
- alter the detailed table of contents or approve drafting;
- change the Learning preview or publish/deploy the website.

**Conclusion:** Chapter 4 is closed. Chapter 5 has a bounded conceptual, formal and scientific foundation and an approved didactic design; integrated editorial checks and drafting authorisation remain pending. Chapter 6 requires dedicated literature and design work, respecting the bounded synthetic causal result and open general, empirical and predictive questions.
