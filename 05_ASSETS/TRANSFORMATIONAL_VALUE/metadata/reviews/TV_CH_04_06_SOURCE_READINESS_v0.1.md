# Chapters 4–6 — TGCV Source Readiness and Claim-Boundary Map

**Record ID:** TV-CH-04-06-SOURCE-READINESS-001  
**Version:** 0.4  
**Date:** 2026-12-01  
**Editorial branch:** `strategy/transformational-value-learning`  
**Scientific source of truth:** GitHub `main`  
**Related planning record:** `TV_LEARNING_22_CHAPTER_SOURCE_CROSSWALK_v0.1.md`  
**Status:** SOURCE RECONNAISSANCE COMPLETED — EDITORIAL OWNER REVIEW REQUIRED; NO CHAPTER DRAFTING AUTHORISED BY THIS RECORD

## 1. Purpose and method

This record identifies the current authoritative TGCV sources relevant to Chapters 4–6 of the proposed book. It does not redefine TGCV, modify scientific claims, or approve chapter drafting.

Sources were checked against GitHub `main`, the canonical scientific branch, on 2026-12-01. The editorial planning record is maintained on `strategy/transformational-value-learning`. The current TGCV Core and the current Evidence→Claim Matrix take precedence over older conceptual or exploratory documents.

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
| `00_GOVERNANCE/EVIDENCE_TO_CLAIM_MATRIX_v1.47.md` | `5fccfc99af7172b6a2777c93bdbeddd8d4997de8` | Current claim-level evidence and no-upgrade boundaries; pointer confirms v1.47. |
| `00_GOVERNANCE/SIP/TGCV_CROSS_DOMAIN_END_TO_END_ACCESSIBILITY_OUTCOME_VALUE_MAP_001.md` | `d900f340281fa5c598d9783633ef94706f1e048f` | Consolidated chain-level evidence map; not a claim-status authority by itself. |
| `02_LITERATURE/TGCV_REACHABILITY_LINK_TRAJECTORY_SUFFICIENCY_GATE_v0.1.md` | `f51c3f1aeaa22b20550756301cbefd34e6242091` | Formal/conceptual gate; PASS for bounded analytical distinctions, not causal sufficiency. |
| `03_EXPERIMENTS/TR-131/execution/TR131_SCIENTIFIC_DISPOSITION_001.md` | `658dddd48d804af8a23e7ad605c5e99fec07e950` | Closed, bounded scientific finding on representation insufficiency. |
| `03_EXPERIMENTS/TR-131/execution/TR131_TRANSFORMATION_SPACE_DYNAMICS_ANALYSIS_001.md` | `6e44453788dcffd0d5fca9166864f8c0779d40f7` | Adopted descriptive analytical layer; not a causal theory or value model. |
| `03_EXPERIMENTS/TR-131/execution/TR131_TRANSFORMATION_SPACE_DYNAMICS_FORMAL_SPEC_001.md` | `5fcfd46aabb0ab8b60052392d5c3a9acfc6ddfef` | Candidate formal specification; formal/conceptual only, not experimental or Core status. |
| `03_EXPERIMENTS/TR-131/execution/TR131_TRANSFORMATION_SPACE_TRAJECTORY_FORMALISM_REVIEW_001.md` | `1a2bc9764006618d29cdb24742531583c4a299d4` | Literature/competitor review and hypothesis boundary; not a canonical definition. |
| `00_GOVERNANCE/SIP/TGCV_C09_KGFS_D5A_CLOSURE_RECORD_001.md` | `98068ff4a6ce6d086fb6a4a012133a04e3353e62` | Bounded real-world causal accessibility-intervention result for the studied KGFS setting. |
| `00_GOVERNANCE/SIP/TGCV_C09_KGFS_ACCESSIBILITY_TO_TRAJECTORY_BRIDGE_001.md` | `1823034e1a768fb76101267a1e7282cd25f8c68d` | Bounded bridge from randomized structural accessibility intervention to subsequent trajectories. |
| `00_GOVERNANCE/SIP/TGCV_C09_KGFS_TRAJECTORY_VARIABLE_AUDIT_001.md` | `8db1de5f55c8f0c9f5291e01cd529daa17ea3971` | Exact variable-level reproducibility audit, 74/74 files. |
| `05_ASSETS/Research_Prospectus/TGCV-EXT-RP-001_v0.2.md` | `819c8e97048c40abbde3013909d290b552722a76` | Current research-programme summary and explicit no-claims/open questions. |
| `05_ASSETS/Vision_Paper/TGCV-EXT-VP-001_v0.3.md` | `92c4409827906223b809767f4316e873c9a5d351` | Current controlled public-facing research summary; subordinate to current Core and matrix. |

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

A dedicated source synthesis is still required for the chapter's detailed treatment of relational structures and their role in transformation preconditions.

### 3.3 Chapter 4 readiness

**Status: PARTIAL SOURCE COVERAGE — NOT READY FOR DRAFTING.**

The Core-level distinction and a set of usable examples/analogues are available. The missing work is a claim-to-source map for the intended section structure, a precise treatment of relations that respects the Core, and a reviewed set of systems-engineering references. No new Core definition is required or authorised.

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
6. `TR131_TRANSFORMATION_SPACE_TRAJECTORY_FORMALISM_REVIEW_001.md`: establishes prior-art pressure. State/action/transition/trajectory machinery, affordance formalisms and dynamic-capability pathways are not novel merely by being named. The possible contribution remains a hypothesis about explicit transversal representation of `T_acc) and its evolution.
7. `TGCV_CROSS_DOMAIN_END_TO_END_ACCESSIBILITY_OUTCOME_VALUE_MAP_001.md`: consolidates case-level roles and boundaries across SWIM, KGFS, IT-G1 and boundary cases.

### 4.3 Bounded empirical evidence that may be used

**A. TR-131 / VisitAll and PRISM**

The two-domain reconstruction contains 36 transition records (20 VisitAll and 16 PRISM). The adopted TSDA record reports zero invalid records and zero descriptor mismatches in the independent mathematical audit. This supports bounded operational reconstruction of realised transformations, successor states and successor accessibility using common descriptors while preserving domain-specific transformation identities.

It does **not** establish that `ΔT_acc` caused a trajectory change, that the representation is universally transversal, or that it creates value.

**B. KGFS / C09**

The randomized early expansion of rural financial-service infrastructure provides the current bounded real-world causal support for the proposition that a structural accessibility intervention affected subsequent household/economic trajectories in the studied setting. The D5-A record identifies the structural intervention independently of downstream take-up and outcomes. The trajectory audit reports exact variable-level reproducibility across 74/74 public data files.

The current Evidence→Claim Matrix v1.47 classifies C09 as **PASS — BOUNDED EMPIRICAL CAUSAL SUPPORT**. This is a bounded claim-level result, not a universal law. It does not show that every accessibility change changes trajectories, establish a universal effect size, or demonstrate causal `ΔT_acc → ΔV`.

### 4.4 Chapter 5 readiness

**Status: STRONG CONCEPTUAL/FORMAL COVERAGE + BOUNDED EMPIRICAL SUPPORT — SECTION-LEVEL MAP STILL REQUIRED.**

This chapter has the strongest source base of the three. It can eventually combine formal distinctions, counterexamples and carefully bounded empirical illustrations. Before drafting, it still needs a section-by-section source map and a clear separation between:
- formal/conceptual reachability constructions;
- descriptive TSDA evidence;
- bounded real-world causal C09/KGFS evidence;
- open questions about generality, predictive value and value linkage.


### 4.5 Updated Chapter 5 foundation and approved preparation plan — 2026-12-07

The owner approved the preparation plan and inclusion of explanatory illustrations where pedagogically useful. Chapter 4 is internally closed. Chapter 5 remains in preparation; no manuscript drafting or publication is authorised by this record.

Current scientific authority: main, Core blob cf3f88110928b1fc41191bdab2248c4eeded80ad; canonical state blob e6c205ac7531223564d447456c2695626b48744a; Evidence-to-Claim Matrix current v1.51 blob a81b1486378f55b83731665808d87ea9aef7b465. The earlier v1.47 source snapshot is historical. C09 remains bounded empirical causal support in rural financial access; C08 and general trajectory sufficiency remain open. C10 now has bounded synthetic causal support for the stipulated continuous value endpoint only; empirical value causality and predictive validity remain open. This is principally a Chapter 6 boundary, not a consequence of C09.

Rechecked sources: reachability gate f51c3f1aeaa22b20550756301cbefd34e6242091 (formal counterexamples); TR-131 disposition 658dddd48d804af8a23e7ad605c5e99fec07e950 (tested representation insufficiency only); descriptive dynamics layer 6e44453788dcffd0d5fca9166864f8c0779d40f7 (36 records, zero invalid records and descriptor mismatches); rural banking bridge 1823034e1a768fb76101267a1e7282cd25f8c68d (historical provisional status superseded by current matrix). No scientific execution or Core change.

External reference candidates checked at bibliographic/abstract or contents level, pending precise section-level claim locators and bibliography integration:
- LaValle (2006), Planning Algorithms, ch. 2, https://msl.cs.uiuc.edu/~lavalle/planning/book.html — discrete state-space planning.
- Fox and Long (2003), PDDL2.1, existing TV-REF-016, https://doi.org/10.1613/jair.1129 — temporal planning under declared semantics.
- Arthur (1989), Economic Journal 99(394), 116–131, https://ideas.repec.org/a/ecj/econjl/v99y1989i394p116-31.html — increasing returns and technology lock-in under specified mechanisms.
- Pierson (2000), APSR 94(2), 251–267, https://doi.org/10.2307/2586011 — institutional path dependence under increasing returns.
- Sterman (2000), Business Dynamics, chapters 8, 10, 11, https://www.mheducation.com/highered/product/business-dynamics-sterman.html — feedback, path dependence and delays.
- Meadows (2008), existing TV-REF-007, and Field/Pande, existing TV-REF-001, retained for targeted verification. Distinguish original study findings from TGCV secondary reconstruction.

Illustration design candidates (not yet approved assets): 5.2 accessibility vs reachability; 5.3 branching and convergence; 5.6 changing accessible sets along a trajectory; 5.7 observed path vs admissible alternatives. Prefer reusable SVG, bilingual labels/captions/alt text, explicit model assumptions and no causal implication from arrows alone. Register and review assets before use. Water-network inspection example is proposed for continuity, not yet a fixed scenario.

Preparation sequence: source update; terminology/glossary review; section-level source map; nine section designs; application exercise; cross-check and drafting approval; paired ES/EN drafting; integral review and closure. Next: terminology and glossary review, followed by precise source-to-section mapping. External full-text locators remain pending.


### 4.6 Chapter 5 terminology review — 2026-12-07

Registry inspected: metadata/terminology.yml, blob bf925e8c5fdd5556bd59a5cd2dfae997f390c691, 24 existing terms. Reuse existing terms 001, 008–010, 012, 017–018, 020–024 as applicable; link first substantive use rather than duplicate definitions. Preserve Spanish “bucle de realimentación” (009). Chapter 3 already explains bounded one-step potential reach and observed trajectory distinctions; Chapter 4 prepares the transition to reachability and trajectories. Do not equate bounded potential reach with runtime reachability.

Owner-approved glossary definitions (2026-12-07), registered as TV-TERM-025 and TV-TERM-026 respectively:
- Alcanzabilidad / Reachability. ES: Propiedad de un estado o configuración de poder alcanzarse desde un estado inicial mediante una secuencia admisible de transformaciones, bajo las condiciones, reglas de transición y horizonte de análisis especificados. EN: The property of a state or configuration of being reachable from an initial state through an admissible sequence of transformations, under specified conditions, transition rules and analytical horizon. Distinguish reachable-state set from immediate accessible transformations; no guarantee of realisation.
- Trayectoria / Trajectory. ES: Sucesión temporal de estados del sistema y de las transiciones que los conectan, dentro de un alcance de análisis determinado. EN: A temporal sequence of system states and the transitions connecting them, within a specified analytical scope. Distinguish admissible, intended and realised trajectories; observation may be partial; do not infer causal mechanisms from temporal order.

Chapter-level explanations proposed for branching, convergence, path dependence, reversibility, timing/delay, opportunity windows, disruption, substitution and adaptation. Explain path dependence as more than chronological order, reversibility relative to declared state variables and conditions, and feedback as a causal loop rather than any successor-state change. Reassess need for further glossary entries during section design; no new Core primitives. Both definitions are author-approved; glossary publication remains pending. Verify bilingual glossary file paths and earlier English treatment before manuscript integration.

## 5. Chapter 6 — Transformation and Value: The Necessary Distinctions

### 5.1 Current canonical position

The current Core places Value downstream:

`ΔT_acc → ΔReach → ΔTrajectory → Outcome → Value`

Value is an evaluative layer, not an ontological primitive and not a retrospective justification for the Core. The analytical chain does not itself establish that every link is causal or even identified in every domain.

The Research Prospectus v0.2 states explicitly that each relation requires its own definition, operationalisation and evidence. It keeps accessibility, Reach, Trajectory, Outcome and Value separate and frames the `ΔT_acc`–Value relationship as an open research question.

### 5.2 Evidence and open boundary

1. The cross-domain end-to-end map states that the final `ΔT_acc → Value` linkage remains open.
2. The current Evidence→Claim Matrix v1.47 classifies C10 (“Accessibility changes generate/predict value”) as **HYPOTHESIS** and states that C09/KGFS, SWIM, RUST-DYN-2 and other cases do not establish causal `ΔT_acc → ΔV) or predictive value.
3. KGFS supports a bounded causal accessibility-to-trajectory relation and includes value-relevant downstream variables such as income, poverty and wellbeing. Those variables are not by themselves a TGCV Value measure, and their presence does not close the TGCV value pathway.
4. C10C-002 had value endpoint variables but deliberately did not execute a `ΔT_acc → ΔV) regression. Its value pathway is not established.
5. The Reachability Link / Trajectory Sufficiency Gate explicitly excludes value creation from its PASS.
6. The TR-131 formal specification and trajectory review require Value to remain separate from accessibility and prohibit treating `ΔT_acc → ΔValue` as a definition or assumed causal relation.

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

The current TGCV sources establish the downstream placement and open causal boundary, but do not yet supply a complete canonical TGCV definition of Value, a universal valuation function, or a settled method for aggregating value across stakeholders/domains. These must be sourced, explicitly proposed as editorial framing, or left as open questions—not invented as settled TGCV science.

### 5.4 Historical-source warning

`05_ASSETS/Research_Notes/TGCV_FOUNDATIONAL_MANIFESTO_v0.1.md` is useful for intellectual provenance and the history of the programme. Its earlier vocabulary, axioms and capability architecture are not the current canonical Core and must not be silently imported as current TGCV definitions. The current Core and current governed claim state take precedence.

### 5.5 Chapter 6 readiness

**Status: PARTIAL SOURCE COVERAGE — CONCEPTUAL DISTINCTIONS SUPPORTED; VALUE DEFINITION AND EVALUATION LITERATURE GAP REMAINS.**

The chapter can be grounded in the current downstream boundary and the explicit non-claims. It cannot yet present a complete definition or model of Value as a settled TGCV construct. A dedicated literature/source review and a clear decision about what the book explains versus what it leaves open are required.

## 6. Consolidated claim/source matrix

| Chapter | Claim or teaching point | Classification | Primary source(s) | Boundary |
|---|---|---|---|---|
| 4 | `S` is the ontological minimum; conditions/context/constraints enter the analytical mapping | Conceptual definition | Current Core §§1–2 | Do not add primitives. |
| 4 | `T_acc) is derived through an independently specified predicate | Conceptual/formal definition | Current Core §2; TR-131 Formal Spec §§3, 11 | Do not infer accessibility from realised actions or outcomes. |
| 4 | Relations can be relevant to system structure and admissibility | Domain-specific analytical framing | TV-DIA-002; systems-engineering references; candidate TR-131 specification | No canonical universal relation taxonomy; no primitive `R`. |
| 5 | `T_acc`, `T_real`, Reach and Trajectory are distinct | Conceptual/formal distinction | Current Core §4; Reachability Gate; TR-131 Formal Spec | Analytical distinction is not causal proof. |
| 5 | A change in `T_acc` can, but need not, alter Reach/Trajectory | Formal/conceptual result | Reachability Gate §§3–5 | Conditional relation; no universal implication. |
| 5 | TSDA can describe bounded temporal accessibility reconfiguration | Bounded empirical/methodological evidence | TR-131 TSDA §§6–10 | 36 records / two domains; no causal or value inference. |
| 5 | Structural accessibility intervention affected subsequent trajectories in KGFS | Bounded empirical causal evidence | KGFS D5-A, bridge, 74/74 audit; Evidence Matrix v1.47 C09 | One bounded setting; no universal generalisation or value effect. |
| 6 | Value is downstream of Outcome in the current analytical architecture | Conceptual definition | Current Core §6; Research Prospectus v0.2 §3 | Does not define a universal valuation function. |
| 6 | `ΔT_acc → ΔV` is not established | Open hypothesis / no-claim | Evidence Matrix v1.47 C10; cross-domain end-to-end map | C10 remains HYPOTHESIS. |
| 6 | Outcome/value-relevant variables are not automatically TGCV Value | Conceptual/evidentiary boundary | KGFS D5-A and variable audit; cross-domain map; C10 evidence records | Do not equate income, poverty, wellbeing or other endpoints with Value without an explicit valuation framework. |

## 7. Priority work still required

### P1 — Chapter 4
- Build a section-level map for conditions, context, rules, constraints, dependencies and relations.
- Identify authoritative systems-engineering literature for conditions/preconditions, interfaces, dependencies and constraints.
- Decide whether the chapter presents a modest analytical treatment of relations or whether a narrower title/scope is needed. Do not decide this by silently adding `R` to the Core.

### P1 — Chapter 6
- Identify and review relevant value literature (multi-stakeholder value, value theory/evaluation, public/social value and systems engineering value frameworks as appropriate).
- Separate established external concepts from a proposed TGCV framing.
- Define what the book can responsibly explain without resolving the scientific C10 question.
- Keep contribution/attribution, outcomes and valuation criteria explicit.

### P2 — Chapter 5
- Convert the source map above into a section-by-section teaching sequence.
- Choose one formal counterexample and one bounded empirical illustration for each key distinction, avoiding unnecessary proliferation of experiment labels.
- Verify reader-facing descriptions against the latest C09 and C10 claim boundaries before drafting.

### P2 — Shared assets
- Check which current glossary entries need refinement and whether Chapter 4 or 6 genuinely requires new entries.
- Do not create a term or diagram ID until its definition, source and role are agreed.
- Reuse existing diagrams only where their semantics fit; do not force TV-DIA-001/002 into sections they do not explain.

## 8. Non-actions

This record does not:
- modify `TGCV_CORE_v_current.md`, RMA, Evidence→Claim Matrix, scientific STATUS or any experiment;
- upgrade C08, C09, C10 or any other scientific claim;
- make the non-canonical TR-131 formal specification a Core definition;
- treat the older Foundational Manifesto as current authority;
- create Chapter 4, 5 or 6 manuscripts or empty placeholders;
- alter the detailed table of contents or approve drafting;
- change the Learning preview or publish/deploy the website.

**Conclusion:** Chapter 5 has a strong and carefully bounded source base. Chapter 4 has a sound Core-level foundation but needs a more precise treatment of relations and supporting systems-engineering sources. Chapter 6 has a clear and important scientific boundary—Value is downstream and the causal value link remains open—but still needs a proper literature/source foundation for explaining value without inventing a settled TGCV value model. The next decision should focus on the intended scope of Chapters 4 and 6, after the section-level maps and external source review are prepared.
