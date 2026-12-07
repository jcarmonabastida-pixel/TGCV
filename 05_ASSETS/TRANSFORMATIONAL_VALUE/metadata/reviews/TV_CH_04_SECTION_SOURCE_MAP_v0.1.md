# Chapter 4 — Section-Level Source and Claim Map

**Record ID:** TV-CH-04-SOURCE-MAP-001  
**Version:** 0.3  
**Date:** 2026-12-01  
**Branch:** `strategy/transformational-value-learning`  
**Status:** EDITORIAL AND TECHNICAL CLOSURE — BOTH LANGUAGE MANUSCRIPTS APPROVED; PUBLICATION NOT AUTHORISED
**Baseline:** Detailed TOC v1.3; Learning Master Architecture v2.0; Content Model / Editorial Workflow v0.1; Chapter 4–6 Source Readiness v0.1; current TGCV Core and architecture on `main`.

**Updated:** 2026-12-07. Earlier readiness and drafting dispositions below are historical; the current status is stated above. This record does not authorise publication.

## 1. Purpose and governing rules

This record converts the nine Chapter 4 headings in the approved Detailed TOC into a section-level teaching and source map. It is a preparatory editorial record, not a chapter manuscript and not an amendment to TGCV's scientific architecture.

Every substantive teaching claim must be classified as one of:

- **Conceptual definition:** a working distinction or definition explicitly adopted by the current TGCV Core or clearly labelled as an editorial explanation.
- **Formal formulation:** a mathematical, logical or computational representation, with its status and assumptions stated.
- **Evidence:** an observed or reproduced result, with its scope, provenance and limitations.
- **Hypothesis:** a proposition that remains to be tested.
- **Open question:** an unresolved conceptual, formal, empirical or methodological issue.

A cited source must support the specific claim attached to it. General relevance is not sufficient. If the source does not establish the claim, the map must say so. External systems-engineering sources provide disciplinary background and practices; they do not define TGCV.

## 2. Canonical boundary for the whole chapter

The current TGCV Core remains authoritative. Its ontological minimum is the system state/configuration (S). Conditions and limits enter the analytical specification of accessibility, represented as (T_{acc}=F(S,C,L)), with candidate transformation accessibility evaluated through an independently specified predicate such as (P_\tau(S,C,L)).

Consequences for Chapter 4:

1. Do not introduce `R` as a primitive or expand the Core ontology.
2. Relations may be described as domain-specific structural features or analytical descriptions of how system elements are connected, coordinated or interdependent.
3. Do not imply that the mere existence of a relation, interface or network connection makes a transformation accessible.
4. Distinguish a condition required for admissibility from a factor that influences selection, preference, desirability or implementation.
5. Distinguish a formal representation or illustrative analogy from empirical evidence.
6. Do not infer accessibility retrospectively from a transformation having occurred or from a favourable outcome.
7. Do not present the candidate TR-131 formal specification as a canonical Core definition or universal implementation.

**Primary authority:** `01_CORE/architecture/TGCV_CORE_v_current.md`, especially §§1–2 and §8; corroborating architecture: `01_CORE/architecture/TGCV_ARCHITECTURE_CURRENT.md`, especially §§1–2 and §9. Both are read-only scientific authorities for this editorial work.

## 3. Section-level map

### 4.1 Necessary, enabling and limiting conditions

**Teaching purpose:** Help readers distinguish different roles conditions may play in determining whether a candidate transformation is admissible in a specified system configuration and context.

**Claims to teach**
- Conditions must be specified relative to a candidate transformation, a system/configuration and a declared context.
- A necessary condition is one whose absence makes the transformation inadmissible under the declared model.
- An enabling condition contributes to admissibility but should not automatically be described as individually sufficient.
- A limiting condition restricts the admissible set or the circumstances in which a transformation can be realised.
- The same factor may play different roles for different transformations or contexts.

**Classification and sources**
- **Conceptual definition:** (T_{acc}=F(S,C,L)) and the independently specified accessibility predicate — current Core §§1–2.
- **Formal formulation:** candidate accessibility predicate (P_\tau(S,C,L)) — current Core §2; TR-131 Transformation Space Dynamics Formal Specification §§3, 5–6 and 11 as a *candidate formal specification*, not Core.
- **External disciplinary background:** INCOSE Systems Engineering Handbook (TV-REF-008) and NASA Systems Engineering Handbook (TV-REF-009), for requirements, system context, constraints and lifecycle analysis. The exact passages supporting each example must be checked before manuscript drafting.

**Boundary / open work**
- Do not use “necessary”, “enabling” and “limiting” as a universal exhaustive taxonomy unless a source and scope justify it.
- Distinguish conditions of admissibility from decision criteria and desirability.
- Provide one simple worked example with explicitly stated assumptions; do not imply empirical evidence.

### 4.2 Resources, capabilities and dependencies

**Teaching purpose:** Explain how resources and capabilities may form part of the conditions for a transformation, and how dependencies can make admissibility contingent on other components, functions or systems.

**Claims to teach**
- Resources and capabilities can be relevant conditions for a transformation.
- A dependency describes a reliance that must be analysed; it is not automatically a necessary condition in every context.
- A dependency may be internal to a system or cross a system boundary.
- A capability label alone does not demonstrate that the capability is available, sufficient or operationally ready.

**Classification and sources**
- **Conceptual definition:** conditions and limits enter the accessibility mapping — current Core §2.
- **Formal / candidate analytical treatment:** TR-131 Formal Specification §§5–6 and 11; use only where the exact representation supports the claim and label its non-canonical status.
- **External disciplinary background:** INCOSE TV-REF-008 and NASA TV-REF-009 for system elements, functional decomposition, interfaces, resources and dependencies.

**Boundary / open work**
- Avoid conflating resource possession, capability existence, capability availability and operational readiness.
- Identify precise handbook sections/pages during source verification; current bibliography records identify the works but are not yet section-level citations.
- No universal dependency ontology is claimed.

### 4.3 Knowledge and information conditions

**Teaching purpose:** Show that knowledge and information can matter to transformation admissibility, while distinguishing information access from information quality, interpretation and use.

**Claims to teach**
- A transformation may depend on information or knowledge being available to relevant actors or system functions.
- Availability, timeliness, accuracy, completeness, accessibility and interpretability are distinct properties; which matter depends on the transformation and domain.
- Information may be a condition for action, a decision input, or merely an uncertainty-reducing factor; these roles must not be collapsed.

**Classification and sources**
- **Conceptual framing:** apply the Core's requirement to specify conditions relative to candidate transformations — current Core §2.
- **External disciplinary background:** NASA TV-REF-009 and INCOSE TV-REF-008 may support systems-engineering treatment of information, requirements, interfaces and decision processes, but do not by themselves establish a TGCV-specific information taxonomy.
- **Open question:** the current reviewed TGCV source set does not establish a canonical classification of information/knowledge conditions.

**Boundary / open work**
- A dedicated source check is required for information quality, uncertainty and knowledge dependencies (for example, relevant systems-engineering, information-quality or decision-analysis literature).
- Do not add a new TGCV taxonomy or glossary terms until definitions and authoritative sources are agreed.
- Do not imply that more information necessarily improves decisions or makes a transformation accessible.

### 4.4 Social, organisational and institutional relations

**Teaching purpose:** Explain, through domain-specific examples, how arrangements among people, organisations, roles, authorities and institutions may condition or constrain transformations.

**Claims to teach**
- Actors, roles, authority arrangements, agreements, rules and organisational structures may be relevant features of a system's context and conditions.
- Such features can enable, limit or condition a transformation depending on the case.
- A social or institutional connection does not by itself establish coordination, agreement, permission or capability.

**Classification and sources**
- **Conceptual boundary:** relations are not ontological primitives in the current Core; conditions and context are analysed through the accessibility specification — current Core §§1–2 and §8.
- **Illustrative asset:** TV-DIA-002 (water-supply network) depicts relationships in a concrete infrastructure system; it is not evidence for a general theory of social or institutional relations.
- **External disciplinary background:** INCOSE TV-REF-008 and NASA TV-REF-009 support systems-engineering treatment of stakeholders, system context, external systems and organisational interface arrangements, within their engineering scope.
- **Organisational relations:** Hillman, Withers and Collins (TV-REF-011) review resource-dependence theory and organisational responses to interdependence and uncertainty; Barringer and Harrison (TV-REF-013) review six perspectives on inter-organisational relationship formation and explicitly caution that no single perspective captures its complexity.
- **Institutional arrangements:** Scott (TV-REF-014) provides a broad synthesis of institutional approaches to organisations; Ostrom (TV-REF-015) provides the IAD framework for examining action situations, rules and community attributes. These sources offer distinct, bounded analytical lenses, not a unified or universal taxonomy.
- **Illustrative asset:** TV-DIA-002 (water-supply network) depicts relationships in a concrete infrastructure system; it is not evidence for a general theory of social or institutional relations.

**Boundary / open work**
- The material source gap identified in the initial map is sufficiently addressed for a bounded, introductory section. It does not close the wider literature review of social, organisational and institutional relations.
- Distinguish organisations from institutions; distinguish formal rules from practices/rules-in-use where relevant; do not imply that one theoretical lens explains every arrangement.
- Do not create a universal taxonomy of relations.
- Do not introduce `R` as a Core primitive or imply that the current Core has a formal relational ontology.

### 4.5 Coordination, interfaces and interdependence

**Teaching purpose:** Distinguish coordination among actors/functions, interfaces between system elements or systems, and interdependence among activities or components.

**Claims to teach**
- An interface is a defined point or boundary of interaction between elements or systems; the relevant interface properties depend on the system architecture.
- Coordination concerns the alignment of actions, decisions or activities; an interface alone does not guarantee coordination.
- Interdependence means that changes or operation in one element may affect another; the nature and direction of that dependence must be specified.
- Interfaces and interdependencies can create conditions, constraints or failure points relevant to a candidate transformation.

**Classification and sources**
- **External disciplinary background:** NASA Systems Engineering Handbook TV-REF-009, particularly architecture/interface material (the existing source-readiness review identifies pp. 64–65 as candidate passages; verify against the exact edition before quoting or final citation); INCOSE Systems Engineering Handbook TV-REF-008.
- **Conceptual boundary:** apply Core §2; do not elevate interface or relation concepts into TGCV primitives.
- **Illustrative asset:** TV-DIA-002 may support a concrete network/interface example if its actual visual semantics fit.

**Boundary / open work**
- Verify exact page/section references and distinguish physical, functional, information and organisational interfaces where the cited source supports those distinctions.
- Do not treat all forms of coordination or interdependence as equivalent.

### 4.6 Constraints, bottlenecks and competing requirements

**Teaching purpose:** Explain how limits and competing requirements can restrict admissibility or make a transformation conditional, and distinguish a local bottleneck from a global system limitation.

**Claims to teach**
- A constraint limits the set of admissible states, actions or transformations under a specified model.
- A bottleneck is a limiting element or condition relative to a particular objective, flow or transformation; it is not necessarily a permanent property of the whole system.
- Requirements may conflict; the conflict and its resolution criteria must be made explicit.
- A formal action-precondition model can illustrate how applicability is conditional on a state, but it is not a universal model of real systems.

**Classification and sources**
- **Conceptual definition:** conditions/limits in the current Core §2; existing glossary entries for constraint, dependency, requirement and bottleneck may be reused after status review.
- **Formal analogy:** D-OPS-20 Formal-to-Empirical Bridge Audit and its PDDL examples, where action schemas have preconditions/effects and applicability is assessed against a declared symbolic state. This is an analogy and bounded operational representation, not a universal TGCV implementation.
- **External disciplinary background:** NASA TV-REF-009 and INCOSE TV-REF-008 for requirements, technical constraints, trade studies and system analysis.

**Boundary / open work**
- Do not infer that a single observed bottleneck explains all system behaviour.
- Distinguish hard constraints from preferences, resource limits, policies and uncertain assumptions.
- Verify the relevant NASA/INCOSE passages before finalising examples.

### 4.7 Complementarity and capability combinations

**Teaching purpose:** Explain why some transformations may depend on combinations of conditions or capabilities, while avoiding the assumption that combining capabilities automatically creates sufficiency or value.

**Claims to teach**
- Multiple conditions or capabilities may jointly be required for a candidate transformation.
- The effect of a combination may be complementary, substitutive, redundant or conflicting; the relationship must be established in the specific domain.
- The presence of several capabilities does not, by itself, prove that their combination is sufficient for accessibility.
- Complementarity is a useful analytical possibility, not a universal law of TGCV.

**Classification and sources**
- **Conceptual framing:** independently specified transformation conditions in current Core §2.
- **Formal / candidate support:** TR-131 Formal Specification only where it explicitly represents conjunctions, rules or dependencies; retain candidate status.
- **External disciplinary background:** systems-engineering architecture and interface analysis in INCOSE TV-REF-008 and NASA TV-REF-009.
- **Open question:** the reviewed source set does not establish a general TGCV law or measure of capability complementarity.

**Boundary / open work**
- Find a source that explicitly supports the selected example of complementarity (not merely a source mentioning multiple components).
- Avoid importing CCV's Create/Integrate/Amplify/Renew operations as if they were a formal theory of capability combination in Part I.
- Avoid mathematical claims about synergy unless a model and evidence are supplied.

### 4.8 Changes in conditions and the reconfiguration of possibilities

**Teaching purpose:** Connect changing conditions to changes in the set of accessible transformations, preparing the reader for Chapter 5 without asserting that all accessibility changes alter reachability or trajectories.

**Claims to teach**
- If relevant conditions or limits change, the accessibility assessment may change.
- A change in one condition need not change (T_{acc}); its effect depends on the candidate transformations and the specified predicate.
- A change in (T_{acc}) does not by itself establish a change in Reach, realised trajectory, Outcome or Value.
- Accessibility should be reassessed against explicit conditions rather than inferred from a subsequent outcome.

**Classification and sources**
- **Formal formulation:** (T_{acc}=F(S,C,L)) — current Core §2.
- **Formal/conceptual counterexamples:** Reachability Link / Trajectory Sufficiency Gate v0.1, used only to preserve the distinction between accessibility, reachability and trajectories; detailed teaching belongs primarily in Chapter 5.
- **Candidate specification:** TR-131 Formal Specification; not canonical Core.
- **Evidence:** no Chapter 4-specific empirical causal claim is required. Any KGFS/C09 illustration should be reserved for Chapter 5 and retain its bounded causal scope.

**Boundary / open work**
- Do not present (Delta T_{acc}ightarrowDelta Reach) as an unconditional law.
- Do not imply a causal effect on trajectories or value.
- Keep this section a transition to Chapter 5, not a duplicate of its trajectory analysis.

### 4.9 Chapter synthesis and reflection questions

**Teaching purpose:** Consolidate a disciplined way to analyse the conditions surrounding a candidate transformation.

**Synthesis sequence (editorial teaching device, not a new TGCV model)**
1. State the system/configuration and relevant boundary.
2. Specify the candidate transformation.
3. Declare the conditions and limits being considered.
4. Identify resources, capabilities and dependencies.
5. Examine relevant information/knowledge conditions.
6. Describe relevant actor, organisational, institutional and technical relationships without treating them as primitives.
7. Identify interfaces, coordination requirements, constraints and possible bottlenecks.
8. State what is known, assumed, uncertain or not identified.
9. Assess accessibility only against the declared predicate and evidence.

**Classification:** editorial synthesis derived from the current Core and the chapter's sourced explanations; it is not an empirically validated procedure or a replacement for VALUE.

**Reflection prompts**
- Which conditions are genuinely necessary, and what supports that judgement?
- Which factors are enabling but not individually sufficient?
- Which dependencies cross the system boundary?
- Does a described relationship establish authority, coordination or merely connection?
- Which constraints are hard limits, and which are preferences or assumptions?
- What additional evidence would change the accessibility assessment?
- What remains uncertain or unidentified?

## 4. Consolidated claim-to-source register

| ID | Claim / teaching point | Classification | Primary source | Boundary |
|---|---|---|---|---|
| C4-01 | System state/configuration (S) is the ontological minimum; conditions/limits enter the analytical mapping | Conceptual definition | Current Core §§1–2, §8 | No new primitives |
| C4-02 | Accessibility is evaluated through an independently specified predicate for a candidate transformation | Conceptual/formal formulation | Current Core §2 | Do not infer from realised action/outcome |
| C4-03 | Conditions may be necessary, enabling or limiting relative to a specified transformation | Editorial conceptual distinction grounded in Core §2 | Current Core §2; supporting engineering sources to verify | Not a universal exhaustive taxonomy |
| C4-04 | Resources/capabilities/dependencies may condition admissibility | Conceptual application + external disciplinary background | Core §2; INCOSE TV-REF-008; NASA TV-REF-009 | Dependency is not automatically necessity |
| C4-05 | Knowledge/information may be a transformation condition or decision input | Domain-specific hypothesis/example pending source review | Core §2; external sources pending | No canonical TGCV information taxonomy |
| C4-06 | Social/organisational/institutional arrangements may condition transformations | Domain-specific analytical framing | Core §§1–2; external sources pending | No primitive R; no universal relation taxonomy |
| C4-07 | Interfaces, coordination and interdependence are distinct analytical concepts | External systems-engineering concepts | NASA TV-REF-009; INCOSE TV-REF-008 | Verify exact passages; not TGCV primitives |
| C4-08 | Constraints and bottlenecks can limit admissibility | Conceptual application + formal analogy | Core §2; D-OPS-20/PDDL; NASA/INCOSE | PDDL is not universal implementation |
| C4-09 | Multiple capabilities/conditions may be complementary, but combination does not guarantee sufficiency | Open/domain-specific proposition | Core §2; TR-131 candidate spec; external source pending | No general synergy law |
| C4-10 | Changed conditions may change (T_{acc}), but effects on Reach/Trajectory are conditional | Formal formulation + bounded analytical distinction | Core §2; Reachability Link / Trajectory Sufficiency Gate | No unconditional causal chain |
| C4-11 | Chapter synthesis sequence is a disciplined editorial reasoning aid | Editorial synthesis | C4-01–C4-10 | Not a validated procedure |

## 5. Existing assets and terminology to reuse

- **TV-REF-008:** INCOSE Systems Engineering Handbook, 5th edition. Existing registered bibliographic identity; exact sections/pages still to be mapped.
- **TV-REF-009:** NASA Systems Engineering Handbook. Existing registered bibliographic identity; exact sections/pages still to be mapped.
- **TV-REF-007:** Donella Meadows, *Thinking in Systems: A Primer*. Complementary background for relationships, feedback and system behaviour; not authority for Core definitions.
- **TV-DIA-002:** water-supply network relationships diagram. Reuse only if its source README and actual semantics support the specific teaching point; it is not a general TGCV relation model.
- Existing glossary entries to inspect before reuse: context, environment, constraint, dependency, system boundary, requirement and bottleneck. Do not create duplicate terms or assume draft glossary entries are approved.

## 6. Gaps and work required before drafting

**P1 — Social, organisational and institutional relations**
- Identify suitable authoritative sources for organisational arrangements, institutional rules, authority and inter-organisational coordination.
- Map each source to a narrow claim; do not build a universal taxonomy.

**P1 — Complementarity**
- Find a source and a concrete example that genuinely supports capability complementarity.
- Decide whether this remains a short explanatory subsection or is narrowed to combinations/dependencies if stronger support is unavailable.

**P1 — Knowledge and information**
- Identify sources for information/knowledge as conditions, including distinctions among availability, quality, timeliness, interpretation and use.
- Avoid a new TGCV-specific taxonomy unless formally approved and supported.

**P1 — Exact systems-engineering citations**
- Inspect INCOSE TV-REF-008 and NASA TV-REF-009 at source level and record exact chapter/section/page ranges for interfaces, dependencies, requirements, constraints, architecture and system context.
- Verify NASA page references against the exact registered edition.

**P2 — Examples and diagram fit**
- Inspect TV-DIA-002 source and rendered variants; decide whether it illustrates 4.4/4.5 or remains primarily a Chapter 1 asset.
- Select one worked example and one reflection exercise, clearly labelled illustrative rather than empirical.

**P2 — Terminology**
- Audit current glossary status for condition, constraint, dependency, interface, capability, resource, coordination, complementarity and bottleneck.
- Add or revise terms only after definitions and sources are agreed; preserve bilingual conceptual equivalence.

## 7. Content Model compliance checklist

Before a future manuscript is authorised:
- [ ] Chapter purpose and learning outcomes align with the approved TOC and Master Architecture.
- [ ] Each section has a clear learning objective and a claim/source classification.
- [ ] Definitions and equations match current Core; candidate specifications are labelled.
- [ ] External references support the exact claims and have verified section/page citations.
- [ ] Examples are identified as illustrative, not empirical evidence.
- [ ] Diagram IDs and glossary IDs are reused or formally registered; none are invented ad hoc.
- [ ] Reflection questions and a practical exercise reinforce the chapter's learning objectives.
- [ ] Spanish and English versions are natively authored and conceptually aligned.
- [ ] Limitations, assumptions, unknowns and non-claims are explicit.
- [ ] No changes are made to scientific canonical sources through editorial work.

## 8. Non-actions and readiness decision

This map does not:
- amend the TGCV Core, RMA, Evidence→Claim Matrix, scientific status or any experiment;
- introduce `R` as a primitive or create a universal relational ontology;
- upgrade any scientific claim or infer causal effects on trajectories or value;
- register new glossary terms or diagram IDs;
- modify the approved Detailed TOC, Master Architecture or chapter manuscripts;
- author Chapter 4 or authorise its drafting;
- alter the Learning preview or publish/deploy the website.

**Readiness decision: PARTIAL SOURCE COVERAGE — NOT READY FOR DRAFTING.**

The Core-level boundary and the broad systems-engineering foundation are available. The map now makes the section-level teaching claims and source roles explicit. Drafting remains blocked pending exact reference verification and targeted source work on social/organisational/institutional relations, knowledge/information conditions and complementarity. No Core amendment is needed or authorised.


## 9. Targeted source-gap research update

The targeted investigation is documented in [TV_CH_04_SOURCE_GAP_RESEARCH_v0.1.md](TV_CH_04_SOURCE_GAP_RESEARCH_v0.1.md). It registers TV-REF-010–013 and narrows the three priority gaps:
- §4.3 is supported for structured data quality, not a general knowledge taxonomy.
- §4.4 is supported for bounded organizational/interorganizational arrangements, not a universal social or institutional taxonomy.
- §4.7 is supported for a cautious explanation of complementarity, not a universal or TGCV-specific law.

Chapter 4 remains **PARTIAL SOURCE COVERAGE — NOT READY FOR DRAFTING**. Exact INCOSE/NASA passage verification and glossary/diagram review remain.


## 10. Verified source, glossary and asset locations

Detailed verification is recorded in [TV_CH_04_SOURCE_AND_ASSET_VERIFICATION_v0.1.md](TV_CH_04_SOURCE_AND_ASSET_VERIFICATION_v0.1.md).

- NASA TV-REF-009 exact locators: §4.1.1.2.2 pp. 55–56; §4.1.2 pp. 62–63; §4.2 pp. 63–72; §6.2 pp. 150–155; §6.3 pp. 156–159. Correct the earlier candidate reference to pp. 64–65 as the primary interface source: the main interface-management source is §6.3, pp. 156–159.
- INCOSE TV-REF-008 publisher contents verify §1.3.3, §2.3.2, §2.3.3.6, §2.3.4.6, §2.3.5.2, §2.3.5.4 and §3.2.4. Full-text passages and page numbers remain unverified; use these as navigation locators only.
- Reuse existing glossary IDs: TV-TERM-007 system capability, TV-TERM-008 dependency, TV-TERM-012 constraint, TV-TERM-013 bottleneck, TV-TERM-014 requirement, TV-TERM-015 performance objective and TV-TERM-016 preference. Their glossary files remain draft; do not create duplicate terms.
- TV-DIA-002 is already linked and explained in Chapter 1. Keep its primary placement there; Chapter 4 may cross-reference it but should not duplicate the full figure by default. It remains a draft asset with visual/publication checks pending.
- Chapter 1 already introduces the water-network case, actors, capabilities, resources, dependencies, constraints, interfaces and system boundaries. Chapter 4 must deepen the analysis of conditions affecting candidate transformations rather than repeat those introductions.

Chapter 4 remains **PARTIAL SOURCE COVERAGE — NOT READY FOR DRAFTING** pending author approval of the Chapter 1/Chapter 4 boundary, full-text consultation of relevant INCOSE passages if detailed claims are needed, and final decisions on the exercise and any new focused figure.


## 11. Approved editorial boundary with Chapter 1

**Author decision: APPROVED — 2026-12-01.**

Chapter 4 retains the nine sections defined in the approved Detailed TOC. The Chapter 1/Chapter 4 boundary is now explicit:

- **Chapter 1 introduces** systems-thinking vocabulary and the initial understanding of system boundaries, actors, resources, capabilities, dependencies, constraints, interfaces, coordination and the illustrative water-network example.
- **Chapter 4 analyses** how conditions, dependencies, constraints and combinations affect the accessibility of a specified candidate transformation in a defined system context.
- Chapter 4 must not repeat introductory definitions or re-teach the water-network example. It may refer back to Chapter 1 and TV-DIA-002 where useful.
- Chapter 4 examines whether relevant conditions are enabling, necessary, limiting, conflicting, uncertain or not yet identified. These are analytical descriptions for a candidate transformation and context, not a new TGCV ontology.
- Multiple conditions may combine, conflict or change. The chapter may analyse those interactions without asserting universal rules or assuming that a change in one condition necessarily changes accessibility.
- Examples must distinguish **accessible**, **not accessible under the specified conditions**, and **not identified with the available information**. Absence of evidence must not be presented as evidence of impossibility.
- Chapter 4 stops before sequence, reachability and trajectory analysis. Those topics belong to Chapter 5.
- The chapter-end application exercise must require analysis of a candidate transformation and its conditions/dependencies/constraints, not merely component identification in the Chapter 1 water-network figure.

**TOC treatment:** no section titles or chapter structure are changed by this decision. The decision refines the instructional purpose and claim boundaries of the existing nine sections.

**Status:** editorial boundary approved; Chapter 4 remains **PARTIAL SOURCE COVERAGE — NOT READY FOR DRAFTING** until the remaining source and asset readiness checks are resolved.


## 12. Section 4.1 — Necessary, enabling and limiting conditions

**Author decision: APPROVED — 2026-12-01.**

### Instructional purpose

Section 4.1 teaches the reader to analyse the role played by a condition with respect to a specified candidate transformation and a defined system context. It must not repeat Chapter 1's introductory definitions of conditions, resources, capabilities or constraints.

### Analytical distinctions

- **Necessary condition:** within the specified case and accessibility criterion, its absence means the candidate transformation does not satisfy the defined accessibility predicate.
- **Enabling condition:** contributes to making the candidate transformation accessible, but does not by itself guarantee accessibility.
- **Limiting condition:** restricts the circumstances or configurations under which the candidate transformation may be accessible.

These are editorial analytical distinctions, not a new formal taxonomy or TGCV ontology. They are context- and transformation-dependent and need not be mutually exclusive. The chapter must not claim that they form an exhaustive or universal classification.

### Claim classification and support

| Claim | Classification | Support and qualification |
|---|---|---|
| Accessibility is evaluated relative to system configuration and specified conditions/limits. | Formal formulation | Current Core, §§1–2: (T_{acc}=F(S,C,L)). |
| A candidate transformation is accessible when the relevant predicate is satisfied. | Formal formulation | Current Core §2: (P_\tau(S,C,L)=1). |
| A necessary condition must hold for the defined predicate to be satisfied. | Conceptual definition for this explanation | Logical interpretation within the declared case; do not present as a new Core primitive. |
| An enabling condition contributes but need not be sufficient by itself. | Conceptual definition for this explanation | Illustrate with an explicitly hypothetical case; not an empirical universal. |
| Requirements and constraints can delimit system conditions. | External engineering foundation | NASA Systems Engineering Handbook §4.1.1.2.2, printed pp. 55–56; engineering practice, not a TGCV definition. |
| The role of a condition depends on the candidate transformation and context. | Application question | Determine case by case; do not present as a universal empirical finding. |

No section-specific empirical evidence has been identified that establishes these three categories as a universal classification.

### Illustrative case

Use a fictional, bounded example: a system seeking to perform a remote internal inspection of a pipe segment. Under explicitly stated assumptions, a physical access point may be necessary for the chosen procedure, an inspection device may be enabling without being sufficient by itself, and pipe dimensions may limit the available procedure. These are assumptions for teaching the analysis, not universal claims about pipe inspection.

Do not reuse the water-supply network diagram TV-DIA-002 as the main example; it already serves Chapter 1.

### Boundaries with other sections and chapters

- Section 4.6 retains the deeper treatment of constraints, bottlenecks and conflicting requirements.
- Section 4.8 treats changed conditions and possible effects on accessibility.
- Chapter 5 retains reachability, sequences and trajectories.
- Do not equate necessary conditions automatically with Core element (C), or limiting conditions automatically with (L), without an explicit formal mapping.
- Do not conflate accessibility with desirability, preference or a decision to execute the transformation.

**Section 4.1 status:** instructional purpose and claim boundaries approved; source coverage adequate for this bounded treatment. No additional bibliography is required at this stage. This approval does not authorise drafting of Chapter 4.


## 13. Section 4.2 — Resources, capabilities and dependencies

**Author decision: APPROVED — 2026-12-01.**

### Instructional purpose

Section 4.2 analyses how resources, system capabilities and dependencies condition a specified candidate transformation in a defined context. It deepens, rather than repeats, Chapter 1's introductory definitions.

### Required distinctions

- **Resource:** an element available to, or potentially mobilised by, the system.
- **Capability:** the system's ability to perform a transformation; it must not be inferred solely from the presence of resources.
- **Effective availability:** whether relevant resources and capabilities can actually be used under the conditions of the case.
- **Dependency:** a reliance relation involving another element, function, actor or system. It may be internal or cross a chosen system boundary.

A dependency is not automatically a necessary condition. It may be necessary, substitutable or avoidable depending on the candidate transformation and the procedure considered. These are analytical distinctions, not a new formal TGCV taxonomy.

### Claim classification and support

| Claim | Classification | Support and qualification |
|---|---|---|
| Conditions and limits participate in determining accessible transformations. | Formal formulation | Current Core §2: (T_{acc}=F(S,C,L)). |
| Resource acquisition and organisational changes may participate in system transitions. | Conceptual formulation in Core | Current Core §5; examples of possible mechanisms, not a universal explanation. |
| Enabling systems and interfaces should be identified and managed in systems engineering. | External engineering foundation | NASA Systems Engineering Handbook §4.1.2, printed pp. 62–63, and §6.3, pp. 156–159. Supports engineering practice, not a TGCV ontology. |
| Resource possession alone does not guarantee effective capability for a transformation. | Editorial conceptual distinction | Based on keeping resources, capability and conditions of use distinct; illustrate, do not claim as experimental finding. |
| A dependency may be internal or external, and its relevance depends on the transformation. | Editorial conceptual distinction | Consistent with systems/interface analysis; not a formal TGCV taxonomy. |
| An identified dependency may be necessary, substitutable or avoidable. | Case-analysis question | Must be assessed in each case; do not assume every dependency is indispensable. |

### TR-131 evidence boundary

Do not cite TR-131 as empirical evidence for claims about resources, capabilities or dependencies. The Transformation-Space Dynamics specification is marked `CANDIDATE — FORMAL / NOT EXPERIMENTAL`; the formal irreducibility assessment is marked `CANDIDATE — NOT EXECUTED`. The bounded TR-131 representation-insufficiency finding does not establish a theory of resources, capabilities or dependencies. The candidate formal specification may be mentioned only if a later explanation needs to distinguish representation from realization, and is not required for this section's foundation.

### Illustrative case

Use a hypothetical maintenance team seeking to inspect a pipe segment remotely:
- inspection device: resource;
- trained personnel able to operate it: relevant capability;
- calibrated, operational device available at the required time: effective-availability conditions;
- access authorisation and communications connection: possible external dependencies;
- alternative technical procedure: may substitute for or remove a dependency.

The example is illustrative, not an observed industrial case or empirical evidence.

### Boundaries

- Chapter 1 introduces the vocabulary of resources, capabilities and dependencies.
- Section 4.1 analyses necessary, enabling and limiting conditions.
- Section 4.2 analyses resources, capabilities and dependencies in relation to a candidate transformation.
- Section 4.3 addresses information and knowledge.
- Section 4.4 addresses social, organisational and institutional relations.
- Chapter 5 retains sequences, reachability and trajectories.

Do not claim that all resources become capabilities, every dependency blocks a transformation, or acquiring a resource necessarily increases (T_{acc}).

### Source readiness

The conceptual scope and claim boundaries are approved. NASA source locators are verified. INCOSE full-text passages—especially §§1.3.3 and 3.2.4—remain unconsulted; only publisher table-of-contents headings have been verified. This limitation must remain visible if the section makes detailed claims about interface or enabling-system practice.

**Section 4.2 status:** instructional purpose and claim boundaries approved; partial source coverage. No new bibliography entry is required at this stage. This approval does not authorise drafting of Chapter 4.


## 14. Section 4.3 — Knowledge and information conditions

**Author decision: APPROVED — 2026-12-01.**

### Instructional purpose

Teach the reader to identify when information and knowledge matter to a specified candidate transformation, distinguishing the information the system needs, the information actually available, and the knowledge required to interpret and use it.

### Analytical dimensions

Use the following as practical questions, not as an exhaustive classification or formal TGCV taxonomy:

- **Availability:** does relevant information exist and can the people or functions that need it access it?
- **Quality and fitness for purpose:** is it sufficiently reliable and appropriate for the particular use?
- **Currency:** does it correspond to the relevant time and state of the system?
- **Interpretation:** is there sufficient knowledge to understand its meaning?
- **Application:** can it inform a decision or be used in carrying out the transformation?
- **Uncertainty:** what remains unknown, insufficiently determined or unverified?

Do not collapse data, information and knowledge into synonyms. Do not introduce a general theory of observability or a new TGCV ontology of knowledge.

### Claim classification and support

| Claim | Classification | Support and qualification |
|---|---|---|
| Accessibility is evaluated relative to conditions specified for a candidate transformation. | Formal formulation | Current TGCV Core §2: (T_{acc}=F(S,C,L)). The Core does not define an ontology of information or knowledge. |
| Information may be required for particular functions, decisions or transformations. | Applied conceptual definition | Establish for each case; do not present as a universal requirement. |
| Data quality should be assessed against relevant use and requirements. | External foundation | ISO/IEC 25012:2008, Data Quality Model. Its scope is data in structured formats within computer systems; it is not a general theory of knowledge or information. ISO confirmed its currency in 2025, as recorded in the research review. |
| Information and knowledge management are addressed in systems-engineering practice. | External foundation — limited verification | INCOSE Systems Engineering Handbook, 5th ed., §§2.3.3.6 and 2.3.4.6 (Knowledge Management and Information Management). The table of contents and starting pages have been identified, but the full text has not been consulted; do not attribute detailed recommendations until verified. |
| Lack of available information does not demonstrate that a transformation is impossible. | Epistemic/conceptual distinction | Keep system properties distinct from what an analyst can establish about them. Inadequate information may leave accessibility unidentified. |
| More information does not necessarily produce better decisions or greater accessibility. | Interpretive limit | Do not assert a general causal relationship without specific evidence. |

### Illustrative case

Use a hypothetical remote inspection of a pipe segment before deciding on an intervention:

- sensor readings exist, but some are out of date;
- technical drawings are available but do not reflect a recent modification;
- maintenance personnel have relevant experience for interpreting some indicators;
- available information is insufficient to determine the condition of a particular area with confidence.

Ask the reader to distinguish what information exists, what is accessible and relevant, what is inadequate in quality or currency, what knowledge is needed to interpret it, and what remains undetermined. The conclusion is not that intervention is impossible; its feasibility or accessibility may remain unidentified given the available information. This is a hypothetical teaching example, not observed industrial evidence.

### Boundaries

- Chapter 1 introduces the general vocabulary of systems, information and knowledge.
- Section 4.2 analyses resources, capabilities and dependencies.
- Section 4.3 analyses information and knowledge conditions relevant to a candidate transformation.
- Section 4.4 addresses social, organisational and institutional relations.
- Section 4.8 addresses changes in conditions and possible effects on accessibility.
- Do not equate uncertainty with impossibility, information with knowledge, or improved information with guaranteed accessibility.
- Reuse existing reference TV-REF-010 (ISO/IEC 25012); do not create a duplicate bibliographic identity or new glossary terms at this stage.

### Source readiness

ISO/IEC 25012 provides a sufficiently bounded foundation for data quality. INCOSE's relevant headings are identified, but full-text verification remains outstanding. The Core supplies the accessibility framing but does not define information or knowledge as primitives or establish a general causal relationship between information quality and accessibility.

**Section 4.3 status:** instructional purpose and claim boundaries approved; partial external source coverage, with the INCOSE full-text limitation explicitly retained. This approval does not authorise drafting of Chapter 4.


## 15. Section 4.4 — Social, organisational and institutional relations

**Author decision: APPROVED — 2026-12-01.**

### Instructional purpose

Analyse how arrangements among actors, people, teams, organisations and institutions may condition a specified candidate transformation in a defined system context. The section deepens Chapter 1's introductory vocabulary; it does not introduce a relational ontology into TGCV.

### Analytical dimensions

Use these as case-analysis questions, not as an exhaustive classification or formal TGCV taxonomy:

- **Actors and participation:** which people, teams or organisations are involved or affected?
- **Authority and responsibility:** who may decide, authorise, perform, supervise or accept consequences?
- **Agreements and commitments:** which contracts, agreements, permissions or commitments are relevant?
- **Rules and institutions:** which policies, regulations or institutional arrangements apply?
- **Trust and willingness to cooperate:** what conditions of trust, legitimacy or cooperation may matter in this case?

The relevance of each dimension depends on the transformation and context. Cooperation is not necessarily required in every case.

### Claim classification and support

| Claim | Classification | Support and qualification |
|---|---|---|
| Accessibility is analysed relative to system configuration and specified conditions/limits. | Formal formulation | Current TGCV Core §2: (T_{acc}=F(S,C,L)). Relations are not Core ontological primitives. |
| Organisational dependencies and uncertainty may influence organisational decisions and responses. | External theoretical foundation | Hillman et al. (2009), resource dependence theory review, registered as TV-REF-011. Its scope is organisational research; it does not establish a universal law for all systems. |
| Interorganisational relationships can be examined through different theoretical perspectives. | External literature review | Barringer & Harrison (2000), registered as TV-REF-013. Supports the plurality of perspectives, not a universal taxonomy or a TGCV relational model. |
| Authority, responsibility, agreements and institutional rules may condition whether actors can participate in or authorise a transformation. | Applied conceptual framing | Assess in the specific case; do not imply that the mere existence of a formal role or agreement guarantees effective authority, compliance or cooperation. |
| A relationship or agreement does not by itself establish effective coordination or cooperation. | Interpretive limitation | Treat the existence of a connection, agreement or formal responsibility as distinct from its actual operation. |
| Incomplete knowledge of actors, authority or institutional conditions may leave accessibility unidentified. | Epistemic distinction | Lack of information about arrangements is not evidence that the transformation is impossible. |

### Illustrative case

Use a hypothetical remote inspection of a pipe segment that crosses facilities managed by two organisations:

- the technical team has the equipment and personnel to perform the inspection;
- physical access depends on authorisation from the organisation managing the adjacent facility;
- an external provider supplies part of the service;
- responsibilities in the event of an incident have not been agreed;
- a cooperation protocol exists, but it is unclear who can authorise a change to the inspection procedure.

Ask the reader to identify the actors and interests, decision and authorisation rights, responsibilities, commitments, applicable institutional conditions and unresolved cooperation issues. The transformation may be technically feasible while not yet organisationally enabled; alternatively, accessibility may remain unidentified because relevant authority or permission conditions are unclear. This is a hypothetical teaching case, not observed evidence.

### Boundaries with other sections

- Chapter 1 introduces actors, responsibilities and relationships as systems vocabulary.
- Section 4.2 analyses resources, capabilities and dependencies.
- Section 4.3 analyses information and knowledge conditions.
- Section 4.4 analyses social, organisational and institutional arrangements that may condition a candidate transformation.
- Section 4.5 retains coordination, interfaces and interdependence.
- Section 4.6 retains constraints, bottlenecks and conflicting requirements.
- Do not introduce `R` as a primitive, a formal relational ontology or a universal taxonomy.
- Do not assume cooperation is always required, formal authority is always effective, or agreements guarantee cooperation.
- Do not attribute findings from organisational theories to TGCV or present them as empirical validation of the TGCV Core.

### Source readiness

Reuse existing references TV-REF-011 (Hillman et al., 2009) and TV-REF-013 (Barringer & Harrison, 2000); no new bibliography entry is required for this bounded treatment. These sources provide sufficient support for a cautious discussion of organisational dependencies and interorganisational relationships, but not for a universal social or institutional taxonomy. The current Core supplies the accessibility boundary and does not formalise relations as primitives.

**Section 4.4 status:** instructional purpose and claim boundaries approved; source coverage adequate for this limited treatment. This approval does not authorise drafting of Chapter 4.


## 16. Section 4.5 — Coordination, interfaces and interdependence

**Author decision: APPROVED — 2026-12-01.**

### Instructional purpose

Analyse how coordination among activities and actors, interfaces between elements or systems, and interdependencies may condition a specified candidate transformation. The section moves beyond identifying actors, resources and relationships (Sections 4.2–4.4) to examine how their interactions may affect accessibility in a defined context.

### Analytical distinctions

Use the following as case-analysis distinctions, not as a new TGCV ontology or formal taxonomy:

- **Interface:** a point or boundary of interaction between elements, functions or systems. Depending on the case, it may be physical, functional, informational or organisational; the specific type must be justified.
- **Coordination:** alignment of activities, decisions or actions among actors or functions. The existence of an interface does not guarantee effective coordination.
- **Interdependence:** a situation in which the operation, availability or change of one element may affect another. Specify the direction and scope of the dependence.

These concepts are related but not interchangeable. Do not assume that every interdependence is restrictive or that a technically defined interface guarantees interoperability or joint operation.

### Claim classification and support

| Claim | Classification | Support and qualification |
|---|---|---|
| Accessibility depends on the specified system configuration, conditions and limits. | Formal formulation | Current TGCV Core §2: (T_{acc}=F(S,C,L)). The Core does not define interfaces or coordination as primitives. |
| Interfaces should be identified and managed in systems engineering. | External disciplinary foundation | NASA Systems Engineering Handbook §6.3, printed pp. 156–159. Supports interface-management practice, not a TGCV definition. |
| Enabling systems and their interfaces may be relevant to operation of the system of interest. | External disciplinary foundation | NASA Systems Engineering Handbook §4.1.2, printed pp. 62–63. Their relevance depends on the architecture and case. |
| An interface does not, by itself, establish effective coordination. | Applied conceptual distinction | Explain through a bounded example; do not present as a universal empirical finding. |
| Interdependencies may create conditions or failure points relevant to a candidate transformation. | Contextual analytical hypothesis | Identify which element affects which other element and under what conditions; do not assume all interdependencies are restrictive. |
| An unidentified interface or dependency may leave accessibility undetermined. | Epistemic distinction | Failure to identify a relationship is not proof of impossibility. |

**INCOSE verification boundary:** the 5th edition contents identify §1.3.3 (*Interfacing Systems, Interoperating Systems, and Enabling Systems*) and §3.2.4 (*Interface Management*), but the full text has not been consulted. Do not attribute detailed recommendations to these sections or use them as detailed support until the passages are verified.

### Illustrative case

Use a hypothetical remote inspection of a pipe segment:

- the inspection device transmits data to a monitoring platform, creating a technical interface;
- the device supplier and maintenance team must agree when the inspection will take place, creating a coordination requirement;
- platform availability depends on an external communications service, creating an interdependence;
- the technical protocol is defined, but no agreement specifies who reports an incident or who decides to stop the inspection.

Ask the reader to distinguish which interfaces exist, what coordination is needed, which interdependencies may affect the operation, and which arrangements are actually resolved. This is a hypothetical teaching case, not evidence that interfaces cause failures or that coordination is always necessary.

### Boundaries with other sections and chapters

- Section 4.2 analyses resources, capabilities and dependencies; Section 4.5 examines how they interact and condition one another.
- Section 4.4 analyses actors, authority, responsibilities and agreements; Section 4.5 examines effective coordination among them.
- Section 4.6 retains constraints, bottlenecks and conflicting requirements.
- Chapter 5 retains sequences, reachability and trajectories.
- Do not equate interface with coordination, treat every interdependence as a constraint, or assume a defined technical interface guarantees interoperability.
- Do not introduce `R` as a Core primitive.

### Source readiness

Reuse current Core §2 and NASA TV-REF-009, §4.1.2, pp. 62–63, and §6.3, pp. 156–159. INCOSE TV-REF-008 may be retained as a navigation lead only; its full-text passages remain unverified. No new bibliography entry or diagram is required for this bounded treatment. Existing visual assets may be cross-referenced if useful, without duplication.

**Section 4.5 status:** instructional purpose and claim boundaries approved; source coverage adequate for the limited treatment, with the INCOSE full-text limitation retained. This approval does not authorise drafting of Chapter 4.


## 17. Section 4.6 — Constraints, bottlenecks and competing requirements

**Author decision: APPROVED — 2026-12-01.**

### Instructional purpose

Analyse when conditions identified in the preceding sections operate as effective limits on a specified candidate transformation. Distinguish constraints, bottlenecks and competing requirements without assuming that one local limitation explains the behaviour of the whole system.

### Analytical distinctions

Use these as case-analysis distinctions, not as a universal TGCV taxonomy:

- **Constraint:** a condition or rule that delimits the states, actions or transformations admissible within a specified model and context.
- **Bottleneck:** an element or condition that limits performance, capacity or flow relative to a particular objective or transformation. It need not be permanent, and it should not automatically be treated as a global property of the system.
- **Competing requirements:** two or more requirements that cannot all be satisfied simultaneously under the stated conditions, or that require an explicit trade-off.
- **Hard constraint, preference, resource limitation and uncertainty:** keep these distinct. A preference does not necessarily exclude an option; a temporary resource limit may change; uncertainty may leave admissibility unidentified rather than demonstrate impossibility.

The relevance and effect of each factor must be assessed relative to the candidate transformation, configuration and declared context.

### Claim classification and support

| Claim | Classification | Support and qualification |
|---|---|---|
| Conditions and limits participate in the analytical determination of accessible transformations. | Formal formulation | Current TGCV Core §2: (T_{acc}=F(S,C,L)). The Core does not provide a universal taxonomy of constraints or bottlenecks. |
| Technical requirements and their management are established concerns in systems engineering. | External disciplinary foundation | NASA Systems Engineering Handbook §4.2, printed pp. 63–72, and §6.2, pp. 150–155. These support requirements engineering practice, not a TGCV-specific definition or universal conflict-resolution method. |
| A bottleneck is meaningful relative to an objective, flow or transformation. | Conceptual definition / glossary support | Existing draft glossary entry TV-TERM-013 may be reused after status review. Do not treat the draft glossary as independent empirical evidence or a universal theory. |
| Requirements may compete and require explicit consideration of trade-offs. | Applied systems-engineering framing | NASA §§4.2 and 6.2 provide the relevant requirements context. Attribute only claims directly supported by the verified passages; do not infer a particular method unless the source passage establishes it. |
| An action-precondition representation can illustrate conditional applicability. | Formal analogy | Fox and Long (2003), TV-REF-016, provide the public disciplinary reference for PDDL2.1 action schemas, preconditions and effects; D-OPS-20 remains internal background. This is a bounded analogy, not a universal model of real systems or empirical validation of TGCV. |
| A local bottleneck does not necessarily explain system-wide behaviour. | Interpretive limitation | Present as a caution about scope of inference; do not claim that identifying a bottleneck alone establishes a global causal explanation. |

INCOSE TV-REF-008 may be used as disciplinary context, but detailed recommendations must not be attributed to it until the relevant full-text passages are consulted. TR-131 is not evidence for a general theory of constraints or bottlenecks.

### Illustrative case

Use a hypothetical remote inspection of a pipe segment:

- the available maintenance window is two hours;
- the selected inspection device and procedure require approximately three hours;
- a regulation or site rule requires an authorised supervisor to be present;
- only one suitably qualified person is available during the proposed window and is also assigned to another critical activity;
- an alternative procedure may fit the available time but provide a different level of detail.

Ask the reader to distinguish the time constraint, the possible resource bottleneck, the authorisation requirement and the competing performance requirements. Consider whether another time window, additional personnel or an alternative procedure changes the assessment. Do not conclude automatically that the transformation is impossible: it may be inadmissible under the current configuration, possible under an alternative configuration, or not identifiable with the available information. The example is hypothetical, not observed industrial evidence.

### Boundaries with other sections and chapters

- Sections 4.1–4.5 identify conditions, resources, knowledge, organisational arrangements, interfaces and interdependencies; Section 4.6 examines when such factors act as effective limits or competing demands.
- Section 4.7 retains complementarity and combinations of capabilities.
- Section 4.8 retains changes in conditions and reconfiguration of possibilities.
- Chapter 5 retains sequences, reachability and trajectories.
- Do not conflate a constraint with a preference, a bottleneck with a permanent system property, or a local limitation with a global explanation.
- Do not infer impossibility from uncertainty or from a temporary limitation without specifying the relevant configuration and context.
- Do not introduce a new TGCV ontology or claim that a single identified constraint determines accessibility.

### Source readiness

Reuse current Core §2, NASA TV-REF-009 §§4.2 and 6.2, D-OPS-20 for its explicitly bounded PDDL analogy, and existing glossary draft entries TV-TERM-012 (constraint), TV-TERM-013 (bottleneck), TV-TERM-014 (requirement), TV-TERM-015 (performance objective) and TV-TERM-016 (preference), subject to their existing draft status. TV-REF-016 is included in both manuscripts and consolidated bibliographies for the bounded PDDL2.1 analogy. No new diagram is required. The precise claim made from each NASA passage must remain within what the verified text supports.

**Section 4.6 status:** instructional purpose and claim boundaries approved; source coverage adequate for a limited introductory treatment. This approval does not authorise drafting of Chapter 4.


## 18. Section 4.7 — Complementarity and combinations of capabilities

**Author decision: APPROVED — 2026-12-01.**

### Instructional purpose

Explain how a candidate transformation may depend on combinations of capabilities or conditions, and how the relationship among those elements matters. Distinguish the mere coexistence of capabilities from their effective combination, without assuming that combining capabilities automatically creates sufficiency, greater accessibility or value.

### Analytical distinctions

Use the following as case-analysis distinctions, not as a formal TGCV taxonomy or exhaustive classification:

- **Complementarity:** the effect or usefulness of one capability depends on its combination with another; the combination may enable something that neither element would provide in isolation.
- **Substitution:** one capability or resource may replace another for a specified function or transformation.
- **Redundancy:** multiple capabilities may provide overlapping or alternative coverage, for example to maintain a function if one becomes unavailable.
- **Conflict or incompatibility:** combining capabilities may introduce requirements, constraints or interference that hinder the candidate transformation.

Also distinguish:
- the existence of multiple capabilities;
- their effective availability in the context considered;
- the possibility of integrating or coordinating them; and
- the effect of their combination relative to a specified candidate transformation.

The significance of each relationship must be established in the particular case. Do not treat these distinctions as universal system laws.

### Claim classification and support

| Claim | Classification | Support and qualification |
|---|---|---|
| A candidate transformation may depend on several conditions or capabilities jointly. | Applied conceptual framing | Current TGCV Core §2: (T_{acc}=F(S,C,L)). Conditions must be specified for each candidate transformation; the Core does not define a theory of capability complementarity. |
| Combinations of capabilities may exhibit complementarity or substitution. | External literature foundation | Ennen & Richter (2010), registered as TV-REF-012, review empirical literature on organisational complementarities. Their review supports the relevance of complementarities within its organisational research scope; it does not establish a universal law for all systems. |
| The presence of several capabilities does not demonstrate that their combination is sufficient for a transformation. | Interpretive limitation | Sufficiency must be assessed against the independently specified accessibility predicate and declared conditions; it cannot be inferred from the number of capabilities. |
| Integrating capabilities may introduce additional dependencies or requirements. | Contextual hypothesis | Examine this in each case. Do not attribute a universal claim to Ennen & Richter. |
| Complementarity does not necessarily imply value construction. | Conceptual limitation / open empirical question | Any effect on Value requires separate analysis. The causal relationship between expanded accessibility and Value remains open in C10; do not imply that complementarity resolves it. |

**Source boundaries**

- **Current TGCV Core §2:** supplies the formal accessibility framing, not a theory of complementarity.
- **Ennen & Richter (2010), TV-REF-012:** the principal external source for a bounded discussion of organisational complementarities; retain its disciplinary scope and review status.
- **TR-131:** may be consulted only if a specific representation of joint conditions or dependencies is useful. It remains a candidate formal specification, not empirical evidence or a general theory of complementarity.

### Illustrative case

Continue the hypothetical remote pipe-inspection example, considering three capabilities:

1. A device capable of capturing images of difficult-to-access areas.
2. A platform capable of receiving and processing those images.
3. Personnel with the knowledge to interpret the results and decide what intervention may be required.

Use the example to examine different relationships:

- **Complementarity:** the device captures information, the platform processes it and personnel interpret it. Their combination may enable an inspection that none of these capabilities could perform alone.
- **Substitution:** another device or procedure may provide equivalent information for part of the inspection.
- **Redundancy:** two independent devices may provide alternative coverage.
- **Conflict or incompatibility:** the device's data format may not be compatible with the platform, or processing capacity may be insufficient for the volume generated.

The analytical question is not simply how many capabilities exist, but whether and how they can be combined and what the combination makes possible. This is a hypothetical teaching example, not industrial evidence and not proof of an increase in accessibility or Value.

### Boundaries with other sections and chapters

- Section 4.2 introduces resources, capabilities and dependencies; Section 4.7 examines relationships that may arise when capabilities are combined.
- Section 4.5 addresses interfaces, coordination and interdependence, which may become relevant when combinations require interaction among elements.
- Section 4.6 addresses constraints and competing requirements that a combination may introduce.
- Section 4.8 addresses changes in conditions and the reconfiguration of possibilities.
- Do not equate complementarity with coexistence, assume that all capabilities can be combined, or infer sufficiency merely because components are present.
- Do not introduce CCV's Create, Integrate, Amplify and Renew operations as a formal theory of capability combination in Part I.
- Do not claim that complementarity necessarily increases accessibility or creates Value.

### Source readiness

Reuse current Core §2 and TV-REF-012 (Ennen & Richter, 2010). TR-131 may be retained as a candidate formal reference only if a specific representation is needed, with its non-empirical status explicit. No new reference or diagram is required for this bounded instructional treatment. The organisational scope of the external review must remain visible; it does not support a universal theory of capability combinations across all system types.

**Section 4.7 status:** instructional purpose and claim boundaries approved; source coverage adequate for a limited introductory treatment. This approval does not authorise drafting of Chapter 4.


## 19. Section 4.8 — Changes in conditions and the reconfiguration of possibilities

**Author decision: APPROVED — 2026-12-01.**

### Instructional purpose

Close the Chapter 4 analysis of conditions affecting accessibility and prepare the transition to Reachability and Trajectories in Chapter 5. Explain how changes in system state/configuration, conditions or limits may alter the accessibility assessment of a specified candidate transformation.

Readers should understand that conditions are not necessarily permanent; a transformation inaccessible under one configuration may become accessible under another, and an accessible transformation may cease to be accessible when relevant conditions change. The effect must be assessed relative to a specific candidate transformation, not inferred from an isolated change in one factor.

### Analytical distinctions

Use the following as explanatory and analytical distinctions, not as a new formal taxonomy of the TGCV Core:

- **Change in a condition:** modification of a condition relevant to a candidate transformation, such as resource availability, operational capability, information, authorisation, interface or constraint.
- **System reconfiguration:** a change in the system state or configuration that may alter the conditions under which a transformation is assessed.
- **Change in accessibility:** a modification in the accessibility assessment of one or more candidate transformations. Not every change in a condition necessarily changes accessibility.
- **Persistence or reversibility:** a transformation may remain accessible while specified conditions persist, cease to be accessible when they disappear, and potentially recover accessibility if the conditions are restored.

### Claim classification and support

| Claim | Classification | Support and qualification |
|---|---|---|
| Accessibility depends on the specified state/configuration and conditions and limits. | Formal formulation | Current TGCV Core §2: (T_{acc}=F(S,C,L)). |
| A change in a condition may alter the accessibility assessment. | Conditional conceptual implication | Follows as a possibility from the formal framing; it does not mean every change necessarily has an effect. |
| The same candidate transformation may be assessed differently under different configurations. | Applied conceptual formulation | Keep the transformation definition constant and state explicitly which conditions have changed. |
| A change in (T_{acc}) does not by itself establish a change in Reach or a realised trajectory. | Formal/conceptual limit | Reachability Link / Trajectory Sufficiency Gate v0.1; the relationship requires additional conditions and analysis. |
| A change in accessibility does not by itself establish a change in Outcome or Value. | Open question / empirical limit | C10 leaves open the causal contribution of (\Delta T_{acc}) to Value. Do not present the relationship as validated. |

### Illustrative case

Continue the hypothetical remote inspection of a pipe segment.

In the first configuration, the inspection device exists but is not calibrated; trained personnel are available; the communications connection is unavailable in the relevant area; and remote access to the platform has not been authorised.

In a later configuration, the device has been calibrated, the connection has been enabled and the required authorisation has been granted.

The candidate transformation — carrying out a remote inspection of a specified pipe segment — could move from inadmissible under the first configuration to admissible under the second, provided the remaining conditions of the case are satisfied.

Keep three distinct outcomes visible:

1. **Accessibility:** the candidate transformation may now satisfy the accessibility predicate.
2. **Realisation:** an actor decides to undertake it and actually executes it.
3. **Outcome and Value:** the inspection produces an outcome; whether it contributes to Value must be analysed separately.

The example does not show that the new configuration automatically produces a trajectory, a favourable outcome or Value. It is a hypothetical teaching illustration, not industrial evidence.

### Transition to Chapter 5

Chapter 4 has examined which conditions may make a transformation admissible. Chapter 5 will analyse what it means for a transformation to be reachable and how reachability relates to sequences and trajectories.

Accessibility must not be confused with the existence of a sequence through which a state can be reached. Nor should a realised trajectory be inferred from an accessible possibility. The relationship among (\Delta T_{acc}), (\Delta Reach) and (\Delta Trajectory) requires further analysis and must not be presented as an already demonstrated causal chain.

### Boundaries with other sections and chapters

- Sections 4.1–4.7 provide the types of conditions, resources, dependencies, information, relationships, constraints and capability combinations whose changes may be analysed.
- Section 4.8 examines how changes may alter the accessibility assessment.
- Section 4.9 will synthesise the Chapter 4 analysis.
- Chapter 5 develops reachability and trajectories.
- Do not claim that every change in a condition modifies (T_{acc}), or treat (T_{acc}) as a quantity that must increase or decrease.
- Do not conflate accessibility with reachability, infer that an accessible possibility will be realised, or present (\Delta T_{acc}\rightarrow\Delta Reach\rightarrow\Delta Trajectory\rightarrow\Delta V) as an established causal law.
- Keep the example hypothetical and do not introduce new Core primitives or taxonomies.

### Source readiness

Reuse current TGCV Core §2 as the principal formal foundation; Reachability Link / Trajectory Sufficiency Gate v0.1 to preserve the distinctions among accessibility, reachability and trajectories; and the current C10 status to retain the open causal question concerning (\Delta T_{acc}) and Value. TR-131 may be consulted as a candidate formal reference only if a specific representation is useful; it is not essential to this introductory treatment and is not empirical evidence.

No new references are required. The available foundation is sufficient for a bounded conceptual and formal introduction, with explicit limits regarding Reach, Trajectory and Value.

**Section 4.8 status:** instructional purpose and claim boundaries approved; source coverage adequate for a limited introductory treatment. This approval does not authorise drafting of Chapter 4.


## 20. Section 4.9 — Chapter synthesis and reflection questions

**Author decision: APPROVED — 2026-12-01.**

### Instructional purpose

Consolidate a disciplined way to examine the conditions affecting a specified candidate transformation. Readers should understand that accessibility is assessed relative to a candidate transformation and a specified system configuration; relevant conditions may be technical, material, informational, organisational or institutional; conditions may act individually or in combination; and their effects must be identified and justified rather than assumed.

The assessment may be positive, negative or not identified, depending on the specified predicate and available evidence. This section must not present a universal recipe for determining accessibility.

### Integrative synthesis

Use the following nine-step sequence as an editorial teaching device:

1. **Delimit the system:** state the system, configuration and relevant context/boundary (current Core §§1–2).
2. **Specify the transformation:** identify the candidate transformation to be assessed (Core §2).
3. **Identify conditions:** declare relevant conditions and limits (Section 4.1).
4. **Examine resources and capabilities:** identify resources, capabilities and dependencies (Section 4.2).
5. **Examine information and knowledge:** identify what information is needed, what is available and how it can be interpreted (Section 4.3).
6. **Analyse social and organisational context:** identify relevant actors, responsibilities, agreements and rules (Section 4.4).
7. **Analyse interactions and restrictions:** examine interfaces, coordination, interdependencies, constraints and bottlenecks (Sections 4.5–4.6).
8. **Examine combinations and changes:** consider how capabilities interact and what may change when conditions are reconfigured (Sections 4.7–4.8).
9. **Evaluate and state limitations:** assess accessibility only against the specified predicate and available evidence (Core §2).

This sequence is an editorial synthesis, not a new formal TGCV model or a validated procedure. It may be iterative: identifying a dependency, for example, may require revisiting the system boundary or the candidate transformation.

### Classification of assessment conclusions

Close the chapter by distinguishing three possible assessment outcomes:

- **Accessibility identified:** the available conditions and evidence permit assessment of the specified accessibility predicate for the candidate transformation.
- **Inaccessibility identified:** the predicate is not satisfied under the specified configuration and conditions.
- **Accessibility not identified:** the available information or supporting basis is insufficient to determine whether the predicate is satisfied.

The third outcome is essential: insufficient evidence does not demonstrate impossibility. These are outcomes of a case assessment, not a new ontological taxonomy in the Core.

### Reflection questions

Organise the questions into four groups.

**A. Conditions and dependencies**
- Which conditions are genuinely necessary for the transformation being considered?
- Which factors appear enabling but are not individually sufficient?
- Which dependencies cross the system boundary?
- Which restrictions are effective constraints, and which are preferences or assumptions?

**B. Information and relationships**
- What information is needed, and what is actually available?
- Who can interpret and use that information?
- Does an identified relationship also establish authority, agreement or coordination?
- Which interfaces or interdependencies may affect the transformation?

**C. Combinations and changes**
- Which capabilities need to be combined for the transformation to be admissible?
- Are alternatives, substitutions or redundancies available?
- Which conditions would need to change to alter the assessment?
- Could reconfiguration introduce new dependencies or constraints?

**D. Evidence and limits**
- What evidence supports the accessibility assessment?
- What is assumed, and what remains unidentified?
- What additional information could change the conclusion?
- Are accessibility, reachability, realisation and Value being kept distinct?

### Conceptual close and transition

The analysis of conditions helps establish under what circumstances a candidate transformation may satisfy its accessibility predicate. However, identifying an accessible transformation does not demonstrate that a sequence exists to reach a particular state, that such a sequence will be executed, or that it will produce a valuable outcome.

Chapter 5 will address the next analytical level: reachability and trajectories. The dynamic relationship in the TGCV architecture must be developed with its conditions and limits explicit, without turning it into a universal empirical claim. The subsequent connection to Outcome and Value requires separate evaluation.

### Claim classification and source coverage

| Claim / teaching element | Classification | Source and boundary |
|---|---|---|
| System state/configuration and conditions frame accessibility assessment. | Formal formulation | Current TGCV Core §§1–2. |
| The dimensions analysed in Chapter 4 may condition a candidate transformation. | Editorial synthesis grounded in prior sections | Sections 4.1–4.7 and their approved source maps; retain each section's individual source limitations. |
| The accessibility structure may undergo expansion, contraction, reconfiguration or substitution. | Formal/conceptual formulation | Current TGCV Core §3 and Section 4.8. Do not reduce change to expansion alone. |
| Accessibility does not itself establish reachability or a realised trajectory. | Conceptual/formal boundary | Current Core §4 and the current supporting architecture; detailed treatment belongs in Chapter 5. |
| Accessibility does not itself establish Outcome or Value. | Conceptual and empirical boundary | Current Core §6 and open C10 status; do not imply causal validation. |
| The nine-step sequence and reflection questions support disciplined analysis. | Editorial teaching device | Derived from the current Core and the chapter's approved section-level explanations; not an empirically validated procedure or replacement for VALUE. |
| The assessment may be identified, not identified, or show the predicate is not satisfied. | Applied assessment distinction | Ground in the independently specified predicate in Core §2; not a new ontological taxonomy. |

### Boundaries

- Do not turn the synthesis sequence into a universal or validated method.
- Do not imply the sequence must always be followed linearly; analysis may require iteration.
- Do not infer impossibility from missing evidence.
- Do not reduce changes in (T_{acc}) to expansion; the current Core also allows contraction, reconfiguration and substitution.
- Do not conflate accessibility with reachability, trajectory realisation, Outcome or Value.
- Do not present the dynamic chain as universal empirical validation, or imply that C10 has established the causal contribution of (\Delta T_{acc}) to Value.
- Do not create a new TGCV ontology, taxonomy or glossary entry through the synthesis.

### Source readiness

No new references, diagrams or glossary terms are required for this bounded synthesis. Reuse the current TGCV Core §§1–4 and §6, the approved section-level maps for 4.1–4.8, and the current C10 status. Preserve all source qualifications and limitations from those sections.

**Section 4.9 status:** instructional purpose, synthesis sequence, reflection prompts and claim boundaries approved; source coverage adequate for a bounded editorial synthesis. This approval closes the Chapter 4 source-fundamentation phase; it does not authorise drafting of Chapter 4.


## 21. Chapter-end application exercise — integrated accessibility assessment

**Author decision: APPROVED — 2026-12-01.**

### Exercise purpose

Provide a chapter-end application exercise that asks the reader to analyse a specified candidate transformation and its conditions, dependencies and constraints. The exercise must deepen the analysis introduced in Chapter 1 rather than repeat component identification or introductory system vocabulary.

### Case and task

Use a fictional remote-inspection case involving a specified segment of a pipeline. The candidate transformation is: **carry out a remote inspection of that particular pipeline segment**.

Ask the reader to prepare a structured assessment covering:

1. The system, its configuration and the candidate transformation.
2. Necessary, enabling and limiting conditions.
3. Resources, capabilities and dependencies.
4. Information available, its quality and relevant uncertainties.
5. Actors, responsibilities, authorisations and interfaces.
6. Constraints, competing requirements and capability combinations.
7. An alternative configuration and its possible effects on accessibility.
8. A justified conclusion: accessibility identified, the predicate not satisfied under the specified conditions, or accessibility not identified.

The expected output is a reasoned accessibility-assessment sheet stating conditions, assumptions, evidence and limitations.

### Learning boundary

The exercise does not ask the reader to construct a sequence, establish reachability, predict or demonstrate a realised trajectory, or prove Value. Those matters belong to later chapters and require separate analysis.

The case is fictional and must not be presented as industrial evidence. The exercise is not a validated TGCV procedure or a substitute for VALUE.

### Asset decision

**No new diagram is approved or required for this exercise.** Use a structured worksheet and, if useful, a simple table of conditions. Do not duplicate TV-DIA-002; a cross-reference to Chapter 1 may be used where it genuinely helps.

### Content Model alignment

The exercise satisfies the chapter-end application-exercise requirement when implemented in both language versions. The English and Spanish versions must preserve equivalent task scope, assessment categories and epistemic qualifications, and use the same terminology IDs.

**Exercise status:** design approved by author and implemented in both manuscripts; technical consistency verified.

## Editorial and technical closure — 2026-12-07

Owner authorised closure of Chapter 4. Both v0.3 manuscripts are approved; Sections 4.1–4.9 and the application exercise have been reviewed in both languages. Final checks resolved all 19 distinct link destinations per language, including nine glossary entries and eight bibliography anchors (TV-REF-009–016). Reference registry and content registry reconciled; duplicate PDDL citation removed and verified. Manuscript approval commits: ES `2148c41d8d2edf4a42c6ef8a03458ddcfd6b2fc2`, EN `bbbf4e04c81de8ec1c31db7d5da7ad7d1bf9524e`. Earlier pending dispositions are superseded. Source limitations and separate glossary/asset publication gates remain in force. No scientific validation, publication or Chapter 5 drafting is authorised.
