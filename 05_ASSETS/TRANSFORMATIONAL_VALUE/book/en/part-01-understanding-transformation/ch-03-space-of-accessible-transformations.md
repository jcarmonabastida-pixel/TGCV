---
content_id: TV-CH-03
language_pair_id: TV-CH-03
title: "The Space of Accessible Transformations"
language: en
content_type: chapter
status: approved
version: 1.14
created: 2026-11-26
updated: 2026-12-11
authors: []
reviewers: []
summary: "Explains how to represent the transformations available for realisation by a system under specified conditions, and why accessibility, realisation, trajectory, outcome and value must remain distinct."
part: TV-P1
chapter: TV-CH-03
parent_id: TV-P1-OV
tags:
  - accessible-transformations
  - transformation-space
  - systems-engineering
concepts:
  - TV-TERM-001
  - TV-TERM-023
  - TV-TERM-024
prerequisites:
  - TV-CH-02
related:
  - TV-CH-02
  - TV-CH-04
  - TV-CH-05
  - TV-CH-06
  - TV-LR-001
  - TV-LR-002
  - TV-LR-003
references:
  - TV-REF-001
  - TV-REF-002
  - TV-REF-003
  - TV-REF-006
epistemic_status:
  - analytical_definition
  - bounded_empirical_evidence
  - open_hypothesis
source_assets:
  - 01_CORE/architecture/TGCV_CORE_v_current.md
  - 05_ASSETS/ARM/TGCV-EXT-ARM-001_v0.2.md
  - 03_EXPERIMENTS/TR-131/execution/TR131_TRANSFORMATION_SPACE_DYNAMICS_FORMAL_SPEC_001.md
  - 03_EXPERIMENTS/TR-131/execution/TR131_TRANSFORMATION_SPACE_DYNAMICS_ANALYSIS_001.md
  - 00_GOVERNANCE/EVIDENCE_TO_CLAIM_MATRIX_CURRENT.md
  - 00_GOVERNANCE/rma/TGCV_RMA_v3.38.md
  - 00_GOVERNANCE/SIP/TGCV_C09_CLAIM_LEVEL_CONSOLIDATION_RECORD_001.md
  - 00_GOVERNANCE/SIP/C10C002_BOUNDED_CAUSAL_EXPERIMENT_CLOSURE_001.md
  - 00_GOVERNANCE/SIP/TGCV_MT5_DYNAMIC_TRANSFORMATION_SPACE_RECONSTRUCTION_RESULT_001.md
  - 03_EXPERIMENTS/EXT-1.1_Rust/execution/RUST-DYN-2_SCIENTIFIC_INTEGRATION_CLOSURE_v01.md
  - 00_GOVERNANCE/SIP/TGCV_CROSS_DOMAIN_END_TO_END_ACCESSIBILITY_OUTCOME_VALUE_MAP_001.md
license: null
---

# The [space of accessible transformations](../../../glossary/en/accessible-transformation-space.md)

## Learning objectives

By the end of this chapter, you should be able to:

1. Construct a universe of [candidate transformations](../../../glossary/en/candidate-transformation.md) from an action catalogue.
2. Assess accessibility using an explicit criterion based on state, context, constraints, resources and operating conditions.
3. Distinguish the accessibility condition from the available evidence, including an undetermined status.
4. Compare accessible spaces over time, identifying added, removed and persistent transformations.
5. Explain why accessibility does not imply selection, execution, trajectory, outcome or value creation.

## 3.1 From a catalogue of actions to a space of possibilities


> **[Candidate transformation](../../../glossary/en/candidate-transformation.md)**
>
> A sufficiently concrete description of a possible change in a system, formulated as an object of analysis to determine its feasibility or accessibility. Its status as a candidate does not demonstrate that the system can perform it or that it is available for realisation.

A catalogue of actions can provide a useful starting point for examining a system. It helps identify what its actors or elements do, which operations they perform, and which interventions are available. However, that inventory is not, in itself, a transformation space. An action describes something an actor or element does; a transformation describes a change in the state or configuration of the system of interest. There is therefore no necessary one-to-one correspondence between actions and transformations: several actions may contribute to the same transformation, an action may produce no relevant change in the system, and a transformation may depend on the interaction of multiple actions and conditions.

The analysis must therefore move from an inventory of actions to the identification of system changes that merit examination. These changes are formulated as **candidate transformations**: sufficiently concrete descriptions of a possible change in the system, treated as objects of analysis. Their status as candidates does not imply that they are technically feasible, possible under specified conditions, or accessible to the system. Those questions require subsequent assessment.

The purpose of this step is not to assert in advance what the system can do, but to construct an explicit set of transformations that can be examined systematically. Distinguishing candidate transformations from [accessible transformations](../../../glossary/en/accessible-transformation.md) prevents the initial formulation of an alternative from being mistaken for evidence that the transformation is within the system's reach.

![Valve and pumping actions versus configuration changes; no one-to-one equivalence.](../../../assets/diagrams/TV-DIA-068/source/action-catalogue-candidate-universe.en.svg)

*Figure 3.1. Action catalogue and candidate universe.*

## 3.2 Candidate transformations and accessible transformations


> **[Accessible transformation](../../../glossary/en/accessible-transformation.md)**
>
> A candidate transformation that, under a specified system state and specified contextual conditions, constraints, resources and operating conditions, satisfies an explicit accessibility criterion and is available for realisation. Accessibility is assessed independently of subsequent selection, planning, attempt, execution and outcomes.

A candidate transformation is accessible when, under specified conditions, it is within the system's reach: that is, when the system state, context, and relevant constraints, resources and operating conditions make it available for realisation. Accessibility is a conditional assessment of that availability; it does not mean that the transformation has been selected, planned, attempted, executed or realised. In the current analytical model, the space is represented as a function of system state and relevant conditions and constraints:

\[
T_{acc}=F(S,C,L)
\]

Here, \(S\) denotes the relevant state or configuration of the system; \(C\), the contextual conditions being considered; and \(L\), the constraints, resources and operational conditions relevant to the analysis. The system state provides the ontological starting point. Contextual conditions and the elements represented by \(L\) are included to assess accessibility in each case; they are not posited as independent ontological entities and must not be confused with the transformation space itself.

An accessibility predicate can be defined for each candidate transformation:

\[
\tau \in T_{acc} \quad \text{if and only if} \quad P_{\tau}(S,C,L)=1
\]

![A–C accessible, D–F inaccessible, fully determined conditions.](../../../assets/diagrams/TV-DIA-069/source/candidate-accessible-space.en.svg)

*Figure 3.2. Candidate universe and accessible space.*

The predicate must be specified independently of downstream outcomes. It would be invalid to define a transformation as accessible simply because we observe that it succeeded, or to conclude that it was available because the system eventually achieved a favourable result. That would introduce retrospective reasoning and confuse starting conditions with what happened afterwards.

The predicate expresses a binary accessibility condition for a candidate transformation under specified assessment conditions: it is either satisfied or not satisfied. This truth condition is distinct from the analyst's ability to determine it from the available evidence. The assessment may therefore conclude that accessibility has been established, that inaccessibility has been established, or that the status is undetermined. Here, “undetermined” describes the state of knowledge and the limits of the evidence; it is not a third truth value of the predicate and is not equivalent to assigning it zero. Insufficient evidence must not automatically be interpreted as evidence that accessibility is absent.

![Binary predicate separate from accessible/inaccessible/undetermined assessment.](../../../assets/diagrams/TV-DIA-070/source/accessibility-predicate-evidence.en.svg)

*Figure 3.3. Condition and evidence.*

## 3.3 Accessibility as conditional, contextual and time-dependent

Accessibility is not an absolute property of a transformation considered independently of the system. It is assessed in relation to a particular state or configuration, contextual conditions, and relevant constraints and operational conditions. The same candidate transformation may therefore be accessible under one configuration and inaccessible under another.

The temporal dimension is part of this assessment. Relevant conditions may change, and a transformation that is available now may cease to be available—or the reverse—when the system state, context or operating conditions change.

In a water supply network, an alternative route may become available when a valve is repaired, even if no flow has yet been diverted. It may also become unavailable because of an external failure. Comparing two points in time therefore requires reassessing the conditions, not merely recording the operations performed.

To study change over time, we can compare the accessible space at two successive points. One useful analytical sequence is:

\[
(S_t,C_t,L_t)\rightarrow T_{acc,t}
\]

\[
T_{acc,t}\rightarrow T_{real,t}\rightarrow S_{t+1}
\]

\[
(S_{t+1},C_{t+1},L_{t+1})\rightarrow T_{acc,t+1}
\]

This sequence provides an analytical organisation of observations, not a universal dynamic or a claim that every state transition results exclusively from a transformation realised within the system. Changes in context and external conditions may also modify the accessible space.

![Two assessments of the accessible space, with optional realisation, successor state and independently changing external conditions.](../../../assets/diagrams/TV-DIA-001/source/accessible-transformation-space-sequence.en.svg)

*Figure 3.4. Temporal evolution of the accessible space.*

## 3.4 Capability, resources, knowledge and operational readiness

Practical accessibility depends, among other conditions, on whether the system can mobilise the capabilities, resources and knowledge required, and whether they are available in a form that can be used operationally. It is not enough for these elements to exist somewhere: what matters is whether they can be combined, coordinated and made available for the transformation under consideration, at the relevant time and in the relevant conditions.

> **[System capability](../../../glossary/en/system-capability.md)**
>
> The ability of the system, considered as a whole, to perform an action or achieve an outcome under specified conditions. This capability depends on the combination and coordination of its resources, competencies, relationships and operating conditions. The existence of a capability does not mean that it is always available or can be exercised effectively in every situation.

**Capability** refers to the ability of the system, considered as a whole, to perform an action or achieve an outcome under specified conditions. It may depend on competencies distributed across people, equipment, processes and other connected systems. It should therefore not be inferred solely from the capability of an individual component. Nor should the existence of a capability be confused with its effective availability in every circumstance: it may be limited by dependencies, competing priorities, time constraints or lack of coordination.

**Resources** include the material, financial, energy, information and infrastructure means required for the transformation. Their assessment should consider sufficiency, availability when needed, condition, location, compatibility and effective usability. A resource may exist without being accessible to the system: it may be committed to another activity, out of service, incompatible, or dependent on an external provider or actor. Nominal existence is therefore not equivalent to operational availability.

**Knowledge** includes the information, experience and know-how needed to understand, prepare and perform the operations involved. It may be explicit or tacit and distributed among different actors. Relevant questions include who holds it, whether it can be shared, whether it is current, and whether procedures or competencies exist to apply it. The presence of documentation alone does not demonstrate that knowledge can be used correctly in the situation at hand.

**Operational readiness** brings together the conditions that allow a potential capability to become practicable in the context being assessed. These may include available and qualified personnel, prepared equipment, compatible procedures, coordinated interfaces, up-to-date maintenance, feasible sequencing and adequate safety conditions. It does not assert that the transformation has been selected or executed; it forms part of the ex-ante assessment of whether it is within the system's reach.

These dimensions are related but not interchangeable. A system may have resources without the required knowledge, possess knowledge without authority to act, or have technical capability without sufficient operational readiness. The analysis should identify which conditions matter for each candidate transformation and what evidence can establish whether they are met. Where the information is insufficient, the classification should remain undetermined rather than turning a lack of evidence into a conclusion of inaccessibility.

![Pump, staff, knowledge and coordination; isolated resources are insufficient.](../../../assets/diagrams/TV-DIA-071/source/operational-accessibility-conditions.en.svg)

*Figure 3.5. Operational accessibility conditions.*

## 3.5 Permissions, authority, rules and institutional conditions

A transformation may be technically feasible and sufficiently resourced, yet remain unavailable to the system if the necessary permissions, access rights or institutional conditions are absent. Practical accessibility depends not only on what a system can do technically or operationally, but also on what it is entitled and authorised to do in the context being assessed.

Several dimensions should be distinguished:

- **Permissions and access rights:** determine whether actors may use facilities, data, equipment, spaces, services or resources that they do not directly control. The physical existence of a resource does not automatically confer the right to use it.
- **Authority and responsibility:** establish who may decide, authorise or oversee a transformation and who is accountable for its consequences. The ability to propose or perform an operation does not necessarily confer authority to approve it.
- **Rules and procedures:** include legal, regulatory, contractual, technical, organisational and safety requirements that condition action. They may define obligations, limits, approval sequences or compliance conditions.
- **Institutional conditions:** include agreements, coordination structures, inter-organisational relationships, governance mechanisms and recognised practices that make the required cooperation possible—or prevent it.

These conditions may originate inside or outside the analytical boundary of the system. An authorisation may depend on a regulator, owner, customer, public authority or partner whose participation is necessary. The analysis should therefore make relevant institutional dependencies visible without automatically attributing control over them to the system of interest.

Rules do not always operate as absolute prohibitions. They may permit a transformation subject to conditions, require safeguards, limit its scope or establish an authorisation process. The analytical question is not simply whether a rule exists, but what it requires, who is responsible for meeting it and whether the required conditions are satisfied in the context being assessed.

The absence of a necessary authorisation may prevent a transformation from currently being within the system's reach, even when capability and resources are present. However, missing information about who holds authority or the status of a permission does not demonstrate that the authorisation is absent. As with the other dimensions, the actual condition must be distinguished from the evidence available to assess it.

Accessibility is assessed for a specific transformation under specified conditions. It should not be confused with whether performing the transformation is desirable, with a decision to proceed, or with the operational authorisation that may subsequently be issued within an intervention process. Assessing existing permissions and authority is part of describing current conditions; it does not replace the applicable decision and control procedures.

![Neighbouring connection, access rights, authority and rules; physical availability is not permission.](../../../assets/diagrams/TV-DIA-072/source/institutional-accessibility-conditions.en.svg)

*Figure 3.6. Institutional conditions.*

## 3.6 Technical feasibility versus practical accessibility

Technical feasibility addresses a bounded question: whether a transformation can be performed according to the technical principles, components, interfaces and constraints being considered. Practical accessibility asks a broader question: whether the system can draw on that transformation under the specific state, contextual, resource, operational and authority conditions that have been defined.

A solution may be technically feasible in the abstract yet remain beyond the system's reach at the time being assessed. It may require equipment that is unavailable, personnel with specific competencies, coordination with other actors, a time window that has passed, or permissions that have not yet been obtained. In such cases, the limitation does not necessarily refute technical feasibility; it shows that not all conditions required for practical accessibility are present.

Conversely, accessibility does not require that a transformation has already been selected, planned or executed. A transformation may be within the system's reach even when nobody has decided to use it. The assessment must remain independent of subsequent choice and observed outcomes, as established in §3.2.

To avoid confusion, at least the following dimensions should be examined:

- **Technical feasibility:** the components, interfaces and infrastructure can jointly perform the described operation within the relevant technical specifications and limits.
- **Availability of capabilities and resources:** the required competencies, knowledge and means can be mobilised when needed (§3.4).
- **Operational readiness:** procedures, coordination, activity sequencing, maintenance and safety conditions make it possible to carry out the transformation in the specific case (§3.4).
- **Permission and authority:** access rights, authorisations and applicable rules permit the transformation (§3.5).
- **Contextual and temporal conditions:** external dependencies, environmental conditions and the relevant time window are compatible with the transformation.

Not every dimension has the same relevance in every domain. Nor do they form a universal checklist that can be applied without adaptation. The analysis should justify which conditions are necessary for each candidate transformation and what criterion is used to assess their fulfilment. If a relevant condition has not been investigated or the evidence is insufficient, the assessment should remain undetermined rather than assuming that the condition is either met or absent.

The distinction can be summarised as follows: technical feasibility is one dimension of the assessment; practical accessibility depends on the concurrence of the necessary conditions defined for the system and transformation under consideration. Confusing the two can lead either to overestimating the system's actual possibilities or to dismissing options that could become accessible under different conditions.

![Same technical solution, different operational and authorisation conditions; no execution guarantee.](../../../assets/diagrams/TV-DIA-073/source/technical-feasibility-practical-accessibility.en.svg)

*Figure 3.7. Technical feasibility and practical accessibility.*

## 3.7 Latent, newly accessible and no-longer-accessible transformations

The accessible transformation space need not remain constant. It can change when the system's state or any relevant condition changes. Such change can be described along several dimensions, which are not necessarily mutually exclusive:

- **Expansion:** transformations become accessible that were not accessible before.
- **Contraction:** some transformations cease to be available.
- **Reconfiguration:** the composition of the space changes, regardless of whether its total size increases, decreases or remains the same.
- **Substitution:** some transformations cease to be accessible and others take their place.

![Expansion, contraction, reconfiguration and substitution; non-exclusive dimensions.](../../../assets/diagrams/TV-DIA-074/source/accessible-space-dynamics.en.svg)

*Figure 3.8. Accessible-space dynamics.*

The term **latent possibilities** is sometimes used for transformations that are already accessible but have not yet been realised. It should be used carefully: it does not refer to a mysterious capability or a merely imaginable possibility. It is meaningful only where the accessibility conditions can be justified independently. A transformation that becomes accessible may be described as newly enabled; one that no longer meets the relevant conditions ceases to belong to the accessible space.

Suppose that, at an initial point, the system has transformations \(A\), \(B\), \(C\) and \(D\) available. Later, \(C\) and \(D\) are no longer accessible, while \(E\) and \(F\) become accessible:

\[
T_{acc,t}=\{A,B,C,D\}
\]
\[
T_{acc,t+1}=\{A,B,E,F\}
\]

Both spaces contain four transformations. Looking only at their size would suggest that nothing changed. Their composition, however, is different: two transformations persist, two disappear and two new ones are added. Reconfiguration has occurred while cardinality is conserved.

This introduces an important distinction: **the number of transformations does not, by itself, describe the identity or structure of the space**. Two spaces of equal size may contain different transformations. An increase in number does not necessarily imply improvement either: the new transformations may be irrelevant, costly, harmful or less valuable to some stakeholders. Their evaluation requires a subsequent analysis and cannot be inferred from the expansion of the space alone.

Comparisons of cardinality are meaningful only when the system boundaries, candidate universes, transformation identities and levels of granularity are sufficiently compatible. Otherwise, an apparent difference in the number of accessible transformations may reflect differences in how the spaces were delimited or represented rather than a change in the system itself. Even when cardinalities are comparable, a larger space does not necessarily indicate greater capability or improvement.

Where transformations can be identified consistently across time, it is useful to distinguish:

- added transformations;
- removed transformations;
- persistent transformations;
- the net change in the number of elements;
- the combined volume of identity substitution or turnover.

These are structural descriptions, not quality scores. The appropriate way to compare them depends on how transformation identities are defined in each domain. Different labels should not automatically be treated as different transformations, and identical labels do not guarantee semantic equivalence.

## 3.8 Describing and comparing accessible transformation spaces

Once candidate transformations have been delimited and an accessibility criterion specified, we can represent the set—or structure—of transformations that are available for realisation by the system under the conditions being considered. We call this representation the **accessible transformation space**, denoted by \(T_{acc}\).

> **[Accessible transformation space](../../../glossary/en/accessible-transformation-space.md)**
>
> An analytical representation of the set or structure of transformations accessible to a system under a specified state and relevant conditions. In the TGCV formulation, it is derived from the system state and the relevant conditions, constraints and relationships through an explicit accessibility criterion.

The word *space* does not necessarily imply a geometric space or a collection that must be exhaustively enumerated. It refers to an analytical structure of delimited possibilities. Depending on the domain, that structure may be represented through sets, relations, functions, admissibility states or other suitable forms. A set-based representation identifies transformations as elements of \(T_{acc}\). However, membership alone may not capture all the relevant information. In some domains, relationships, dependencies, ordering constraints or other structural properties between transformations are also necessary to describe the accessible space adequately. The choice of representation should therefore reflect the analytical requirements of the domain and the question being addressed.

Its content depends on three methodological decisions:

1. **System boundary:** which elements and relationships belong to the unit being analysed.
2. **Candidate transformation universe:** which changes are relevant to the question.
3. **Accessibility rule:** which conditions must be satisfied for each transformation to be considered available.

These decisions must be explicit and defensible. It will not always be possible to observe every relevant condition or identify every conceivable transformation. The absence of exhaustive enumeration does not automatically invalidate the analysis, but it requires the scope and excluded transformations to be stated.

The accessible transformation space is a representation derived from system state and relevant conditions. It is not an additional force acting on the system, nor an independent ontological component. Its value lies in making analytically visible which changes are available under a particular configuration.

Nor should it be confused with a general measure of capability. A system may have many accessible transformations in one domain and be severely constrained in another. Quantity, diversity, importance and distribution are different questions. Interpreting them requires understanding what each transformation means and the context in which it can be realised. Even comparing counts requires caution: they depend on the candidate universe and the identification and grouping of transformations. Greater cardinality under one representation does not necessarily imply greater system capability.

### Composition and change indicators

First consider a fictional example with comparable identities: A, B, C and D are initially accessible; subsequently C, D, E and F are accessible. Two identities are added, two removed and two persist. The total number remains unchanged, but the available options change. The following indicators formalise this comparison.

![ABCD→CDEF; P=2 G=2 Q=2 R=4 D=0; R is not a rate.](../../../assets/diagrams/TV-DIA-075/source/composition-cardinality-comparison.en.svg)

*Figure 3.9. Comparing composition and cardinality.*

Where transformations can be identified consistently across two points in time, change can be described using several indicators:

\[
\begin{aligned}
A_t &= |T_{acc,t}| \\
A_{t+1} &= |T_{acc,t+1}| \\
G_t &= |T_{acc,t+1} \setminus T_{acc,t}| \\
Q_t &= |T_{acc,t} \setminus T_{acc,t+1}| \\
P_t &= |T_{acc,t} \cap T_{acc,t+1}| \\
R_t &= G_t + Q_t \\
D_t &= A_{t+1}-A_t = G_t-Q_t
\end{aligned}
\]

| Indicator | Meaning | Example |
|---|---|---:|
| Aₜ | Initial cardinality | 4 |
| Aₜ₊₁ | Subsequent cardinality | 4 |
| Pₜ | Persistent identities | 2 |
| Gₜ | Added identities | 2 |
| Qₜ | Removed identities | 2 |
| Rₜ | Volume of identity change | 4 |
| Dₜ | Net change | 0 |

Here, \(A_t\) and \(A_{t+1}\) are the initial and successor cardinalities; \(G_t\) counts added identities; \(Q_t\), removed identities; \(P_t\), persistent identities; \(R_t\), the combined volume of added and removed identities; and \(D_t\), the net change in cardinality. These operations presuppose compatible identification criteria across both moments. Changes in granularity, transformation definition or identification procedure may reflect changes in representation rather than in the system itself. These quantities describe different aspects of change: net change alone does not reveal how many identities have been replaced, while the combined volume of added and removed identities does not indicate whether the space has increased or decreased overall.

These quantities are related by the following identities:

\[
A_{t+1}=P_t+G_t
\]
\[
A_t=P_t+Q_t
\]

They show that the successor cardinality consists of persistent and added transformations, while the initial cardinality consists of persistent and removed transformations. \(R_t\) is not a normalised turnover rate: it expresses the absolute total of added and removed identities. It should therefore not be compared directly across spaces of very different sizes as though it were a relative measure.

There is no need to reduce all dynamics to a single indicator. A system may retain the same number of transformations while undergoing substantial substitution. Another may expand its space by adding options that barely alter the trajectories it can actually follow. The choice of descriptors should respond to the analytical question, data quality and domain semantics. None of these descriptors is, by itself, a score of quality, capability or value.

### One-step potential reach

Some analyses also examine **potential one-step reach**: the set of structurally possible successor states from a given state, under a specified representation and set of transition rules. Its composition and cardinality depend on how states and transitions are defined in the model. This construct is not equivalent to observed execution or effective runtime reachability. Available evidence shows that changes in the accessible space and changes in potential one-step reach can be distinguished; they should therefore not be treated as the same quantity.

![A and B lead to X and Y; added C leads to X; one-step reach unchanged.](../../../assets/diagrams/TV-DIA-076/source/accessible-space-potential-reach.en.svg)

*Figure 3.10. Accessible space and potential reach.*

Cross-domain comparison requires an additional precaution. The same analytical structure may be usable in different systems without assuming that their specific transformations are equivalent. Consistency should be sought in the role played by the concepts—state, accessibility, realisation and successor state—and in the validity of the operations applied, not by imposing identical labels on different phenomena. Equivalence between mechanisms or effects must be established through domain-specific evidence.

### Bounded evidence: findings and scope

The available evidence comes from distinct studies and analyses. It is not one combined test, and their sample sizes or scopes cannot be pooled. Each result addresses a different question.

**Temporal evidence from a software-package ecosystem.** An analysis of 516,061 adjacent temporal package-version pairs, constructed from a historical Rust dataset, examined changes in the accessible transformation space under a one-step operationalisation. It identified 438,203 non-persistent pairs (approximately 84.91%): 77,858 persistence cases, 8,295 expansions, 3,786 contractions and 426,122 reconfigurations. The comparison also distinguished changes in the accessible space from changes in one-step potential reach (\(Reach^{1}_{pot}\)): the accessible space changed without a change in one-step potential reach in 159,921 pairs; both changed in 278,282 pairs. In a further 266,201 pairs, potential reach had the same cardinality but different membership. The primary execution and its mandatory replay produced identical structured results. Within this frozen representation and one-step horizon, the analysis supports the empirical distinction between changes in the accessible space and changes in potential successor reach, and shows that cardinality alone does not describe composition. It does not establish runtime reachability, trajectory sufficiency at longer horizons, causality, predictive capacity, effects on outcomes or value, or universal validity. The [companion research note](../../../learning-resources/research-notes/en/temporal-analysis-of-a-software-package-ecosystem.md) documents the operationalisation, provenance and limits of the result.

**A common representation across two computational domains.** A bounded study reconstructed 36 transitions across two structurally different domains. Validation found no invalid records, and an independent mathematical audit found no discrepancies in the calculated descriptors. Both domains showed changes in the identity of accessible transformations. In the probabilistic coordination model, identities changed without a change in cardinality; the grid-planning domain also showed identity turnover and some net reductions. The domain-specific audit of the latter found that its changes could be fully reconstructed from the native state-and-action model: distinct representational gain was not demonstrated. Taken together, the result supports the possibility of operationalising a common transition structure in these two cases, not its superiority or universal validity. The [companion research note on reconstruction across two domains](../../../learning-resources/research-notes/en/observing-the-reconfiguration-of-the-transformation-space-in-two-domains.md) documents the method, results and limits.

**Bounded causal evidence concerning subsequent trajectories.** An experimental evaluation of rural financial-services expansion in southern India used randomised branch openings to change local infrastructure for access to formal financial services. The intervention introduced structural access to a package of services that included loans, savings, insurance and tailored financial advice. The identified effect corresponds to the structural access intervention as implemented; it does not allow independent effects to be attributed to each of the services in the package. TGCV's consolidated evidence interprets this structural intervention as an expansion of accessibility and finds bounded causal support that it affected subsequent household trajectories in the setting studied. The interpretation keeps structural access separate from later use of financial products and from observed changes in employment, economic activity and income. This is evidence for a bounded relationship in a specific setting; it does not establish that every accessibility change produces a trajectory change, or that accessibility is its only cause.

**A non-detectable causal result in urban infrastructure.** A second TGCV analysis used the replication data from an experiment involving infrastructure investment in urban neighbourhoods in Mexico. On the basis of a bounded minimal structural feasibility operationalisation—six infrastructure dimensions and twelve elementary opening or closure families—it estimated the effect of treatment assignment on the net cardinality change of that set, not on a complete reconstruction of the accessible transformation space. The estimate was not statistically detectable: the effect was approximately \(-0.031\) (clustered standard error: 0.165; p-value: 0.849), and the 95% confidence interval included both negative and positive effects. Wild-cluster-bootstrap inference also did not detect an effect. This does not show that the true effect is exactly zero or refute the general proposition. Possible interference between units remains unresolved, and minimal structural feasibility is not a complete mechanistic identification of the accessibility predicate. This TGCV analysis has its own estimand and must not be confused with the original authors' published results on infrastructure access, housing investment or property values.

**A case of partial identification in street paving.** In the experimental study of residential street paving in Acayucan, Mexico, candidate functions—such as enabling vehicle, pedestrian and bicycle movement—could be specified in advance, and longitudinal changes in connectivity could be reconstructed. However, the data did not permit independent identification of the complete accessibility predicate or reconstruction of the full accessible transformation space. The case shows why a physical intervention and an observed change in connectivity do not automatically amount to an identified change in \(T_{acc}\).

**A synthetic illustration of non-equivalence.** In a controlled synthetic environment, an intervention changed the accessible space while the specified realised trajectory remained unchanged and the value outcome defined for that exercise did not change. Its purpose is to show that these levels can vary independently under a specified construction, not to estimate how frequently this situation occurs in real systems. It is not evidence about real-world behaviour and does not demonstrate that accessibility changes generally have no effect on trajectories or value.

**Synthetic causal evidence concerning value construction.** A controlled TGCV experiment assessed the causal contribution of structural changes in accessibility to a predefined value indicator concerning continuity of admission in the system studied. The confirmatory phase comprised 1,800 experimental assignments across nine configurations. In the favourable reference configuration, the estimated positive effect was 17.6 percentage points, with a simultaneous 95% confidence interval of 14.0 to 21.2 points, conditional on the set of synthetic worlds studied. Three configurations showed positive effects, two negative effects, and four did not establish the direction of the effect. These findings provide causal evidence bounded by the synthetic system and the specified identification conditions, with a favourable mechanism built into its design. They do not demonstrate that expanding accessibility necessarily generates positive value, establish a general causal relationship in real systems, or establish predictive capacity. The [companion research note](../../../learning-resources/research-notes/en/causal-contribution-of-accessibility-to-value-construction.md) documents the design, findings and limitations.

| Evidence | Contribution | Main limitation |
|---|---|---|
| Rust | Dynamics and composition | Does not establish runtime reachability |
| Two computational domains | Common operationalisation | Does not establish superiority |
| Rural financial services | Bounded causal support for trajectories | Not automatically generalisable |
| Urban infrastructure | Non-detectable effect | Does not establish a zero effect |
| Urban paving | Identification limits | Full predicate not identified |
| Synthetic illustration | Non-equivalence between levels | Does not estimate real-world frequency |
| Synthetic value experiment | Bounded causal contribution | Empirical validation remains open |

Taken together, these results support bounded operations and relationships: the empirical distinction between changes in the accessible space and changes in potential one-step reach; the operationalisation of a common structure across two computational domains; and a bounded causal relationship with subsequent trajectories in one real-world setting. They also show limits of identification and non-detectable results. In addition, they provide bounded synthetic causal evidence concerning a specific measure of value. They do not demonstrate a universal theory of transformation dynamics or resolve the general relationship between accessibility and value.

## 3.9 What accessibility does not imply: execution, adoption or value

Consider a system for which four transformations, \(A\), \(B\), \(C\) and \(D\), are available. Their presence in its accessible space does not mean that any of them will necessarily be realised. The system may choose \(B\), take no action, postpone a decision or follow a different trajectory at another time.

Five related but non-equivalent analytical levels should be kept distinct:

1. **Accessibility:** which transformations are available under the specified conditions.
2. **Realisation:** which transformation actually occurs.
3. **Trajectory:** the observed sequence of realised transformations and successive states.
4. **Outcome:** a specific consequence in the domain being considered.
5. **Value:** an evaluation of that consequence against relevant criteria, actors and time horizons.

![Five separate levels, conditional links, no necessary causal chain.](../../../assets/diagrams/TV-DIA-077/source/accessibility-realisation-trajectory-outcome-value.en.svg)

*Figure 3.11. Accessibility, realisation, trajectory, outcome and value.*

No level should be defined retrospectively from the next. The observed realisation of a transformation provides evidence that it could be carried out under the specific conditions of that case. However, it does not automatically reconstruct the full space of alternatives or, by itself, demonstrate that the accessibility criterion has been correctly specified. Similarly, a favourable outcome does not by itself demonstrate that every preceding transformation was accessible or that a particular change in the accessible space caused the outcome.

The distinction also works in the opposite direction. A transformation may be accessible but not realised because there is no demand, because a decision is deliberately made not to act, because of uncertainty or opportunity costs, or because the system prioritises another trajectory. Non-realisation does not necessarily show that the transformation was inaccessible.

In some domains, it is also necessary to distinguish the **adoption or use** of a service or capability from its structural availability. The fact that infrastructure or a service is available does not mean that people or organisations will use it. Observed use may be relevant to the analysis of a trajectory or outcome, but it should not automatically be used to define which transformations were accessible.

This separation avoids two symmetrical errors: treating every possibility as an action, and treating every observed action as if it exhausted the system's possibilities.

### Representation and operationalisation decisions

**System boundary and candidate universe.** If the system boundary is inappropriate, decisive external conditions may be omitted, or capabilities that depend on other actors and infrastructure may be attributed to the system itself. The candidate transformation universe must be delimited in a way that is defensible for the question being studied. It will not always be possible to enumerate every conceivable transformation; the analysis must explain what is included, what is excluded and why the adopted operational closure is adequate for the stated question and estimand. This justification does not make the delimited universe an exhaustive representation of all possible transformations.

**Transformation identity and equivalence.** To compare spaces over time, we need to know when a transformation persists, when it changes and when it should be treated as different. Across domains, labels cannot be equated automatically: a common analytical structure does not imply semantic identity between transformations. Equivalence must be justified by considering the meaning and function of transformations in each system.

**Accessibility criterion and evidence assessment.** The accessibility predicate must be defined independently of realisation and downstream outcomes. Its specification should state which conditions are considered necessary, what evidence is sufficient to establish that they are met, and how indeterminate cases are handled. These rules must be fixed independently of the realisations and outcomes subsequently observed. Otherwise, there is a risk of retrospectively adapting the definition to the data. Structural availability must also be distinguished from adoption or actual use.

**Measurement and scalarisation.** Cardinality is only one descriptor. It can conceal substitution, changes in identity and semantic differences. Reducing the space to one number may be useful for a specific estimand, but it is not equivalent to measuring its full structure. Results based on a scalar operationalisation must be interpreted within that boundary and not automatically extrapolated to dimensions that were not measured.

### Limits of observation and inference

**External dependencies and interference.** External dependencies may form part of the conditions that make a transformation accessible, even when they lie outside the analytical boundary of the system. Separately, in causal studies, interference between units may compromise the interpretation of effects if an intervention affects units other than those to which it was assigned. These are not necessarily the same problem and cannot be resolved through a single strategy. Both require the analytical boundary, relevant dependencies and assumptions to be stated explicitly.

**Cross-domain heterogeneity.** A common analytical structure does not mean that mechanisms, transformations or their meanings are identical across systems. Generality must be tested, not assumed. Transferring a criterion or result between domains requires justification of which aspects are comparable and which remain context-dependent.

**Scope of the available evidence.** The studies examined do not support the same type of inference. The computational analyses provide structural and methodological evidence under bounded operationalisations. The temporal analysis of a software-package ecosystem identifies changes and differences between accessible-space composition and one-step potential reach, but does not establish effective reachability or causality. The rural financial-services intervention provides bounded causal evidence concerning subsequent trajectories in its setting. The urban infrastructure analysis does not detect an effect for the structural estimand examined, without establishing that the effect is universally null, while the street-paving case permits only partial identification. The synthetic illustration shows a logical possibility under a specified construction; the synthetic causal experiment provides evidence concerning a value measure within its design. Neither establishes an empirical regularity. These differences must be preserved when assessing the evidence as a whole.

### Open scientific questions

**Relationship with trajectories.** Bounded causal evidence exists that a structural expansion of accessibility affected subsequent trajectories in one studied setting. Other analyses provide structural or methodological evidence, but do not all identify a causal relationship. The generality of this relationship, the mechanisms involved and the conditions under which it holds remain open questions.

**Relationship with value.** Value requires an additional evaluation: which outcomes count, for whom, against which criteria and over what time horizon. The fact that a transformation is accessible—or even realised—does not determine the value of its consequences. Bounded synthetic evidence supports a causal contribution of accessibility changes to a specific measure of value. Empirical validation, generalisation to other systems and the predictive capacity of this relationship remain open.

These limitations do not make the concept unusable. They define the conditions under which it can be applied rigorously, delimit the inferences supported by the available evidence and identify the additional research that would be needed.

## 3.10 Chapter synthesis and reflection questions

The accessible transformation space represents which transformations are available for realisation by a system under a specified state and set of conditions. It is derived from the relevant system configuration and an explicit accessibility criterion; it is neither an independent cause nor an unlimited list of imaginable possibilities.

Its composition may change through expansion, contraction, reconfiguration or substitution. For this reason, observing only the number of transformations may be insufficient: it also matters which transformations appear, which disappear and which persist. Nor should accessible-space dynamics be confused with changes in the potential reach of successor states or with observed execution.

The evidence examined provides results of different kinds. The temporal analysis of a software-package ecosystem shows that changes in the accessible space and in one-step potential reach can differ under the operationalisation examined. The study across two computational domains shows that a common transition structure can be operationalised in those cases, without demonstrating representational superiority or universal validity. A rural financial-services intervention provides bounded causal evidence concerning subsequent changes in household trajectories, attributable to the intervention package as implemented and within that context.

Other cases delimit what cannot yet be identified. The urban infrastructure analysis did not detect an effect for the structural estimand examined; the street-paving study permitted partial identification but did not allow the full accessible transformation space to be reconstructed. The synthetic illustration, in turn, shows that accessibility, trajectory and value can vary independently under a specified construction, but does not establish that this pattern is frequent in real systems. The synthetic causal experiment provides complementary evidence that accessibility changes can contribute to a specific measure of value under bounded conditions.

These results do not constitute a single test, nor can their inferential scope be combined. Each addresses a different question and supports a different type of inference.

The fundamental distinction must be maintained throughout the analysis:

**accessibility is not realisation; realisation is not trajectory; trajectory is not outcome; outcome is not automatically value.**

The causal contribution to a specific measure of value has bounded synthetic support; the general relationship between changes in the accessible space and value creation requires further evidence and evaluation.

### Reflection questions

1. Think of a system you know. Which transformations are available for it to realise today that were not available a year ago? Which conditions changed?
2. How would you distinguish a transformation that is technically feasible in principle from one that is genuinely accessible under the system's conditions?
3. Could the accessible space change substantially without changing its total number of transformations? Construct an example.
4. What information would you need to determine whether a transformation was accessible before it was realised?
5. What errors might arise if you used observed outcomes to define accessibility retrospectively?
6. What additional evidence would be needed to claim that a change in the accessible space contributed to value creation?

### Application exercise: comparing the accessible space of a water supply network

**Fictional situation.** Consider five candidate transformations: A) isolate a damaged section; B) divert flow through an alternative route; C) connect to a neighbouring municipality's network; D) install a mobile pump; E) use an emergency tank.

Assess two points in time:

| Transformation | Initial point \(t_0\) | Subsequent point \(t_1\) |
|---|---|---|
| A. Isolate the section | Valves operational and authorised staff available | Conditions remain unchanged |
| B. Divert flow | Valves operational and capacity verified | A critical valve actuator fails |
| C. Connect to neighbouring network | No physical connection exists | No physical connection exists |
| D. Install mobile pump | Pump and qualified staff availability not confirmed | Pump has arrived and qualified, authorised staff are available |
| E. Use the tank | Tank isolated for maintenance | Remains isolated for maintenance |


![Schematic of main and alternative routes, valves, unconnected neighbouring network, mobile pump and isolated tank; condition annotations at t₀ and t₁.](../../../assets/diagrams/TV-DIA-078/source/water-network-accessibility-exercise.en.svg)

*Figure 3.12. Water supply network scenario.*

For this exercise, assume that the listed conditions are sufficient and that all other relevant conditions remain satisfied. A real assessment would need to verify this assumption.

Complete these tasks:

1. Delimit the candidate universe and explain why the alternatives are not automatically accessible.
2. Specify the conditions required for each alternative to be considered accessible, independently of execution or outcome.
3. Classify each transformation as accessible, inaccessible or undetermined at both points in time, distinguishing the condition from the evidence.
4. Identify persistent, added and removed transformations. Compare cardinality and explain why it does not by itself describe reconfiguration.
5. Delimit what can be claimed and what information is missing. Explain why accessibility does not demonstrate selection, execution, a trajectory change or value creation.

The scenario is fictional and is intended only to practise the analytical criterion; it is not a real assessment or an empirical estimate.

### Worked solution

The candidate universe is {A, B, C, D, E}. For this exercise, assume that the listed conditions are sufficient and that all other relevant conditions remain satisfied. A real assessment would need to verify this assumption.

| Transformation | Assessment at t₀ | Assessment at t₁ | Rationale |
|---|---|---|---|
| A | Accessible | Accessible | Operational valves and authorisation available |
| B | Accessible | Inaccessible | A necessary actuator fails |
| C | Inaccessible | Inaccessible | Physical connection absent |
| D | Undetermined | Accessible | Initial availability is not established; subsequently confirmed |
| E | Inaccessible | Inaccessible | Tank remains isolated |

A persists and B is removed. D is established as accessible at the second point, but actual addition cannot be asserted without resolving its initial condition. The sets compatible with initial evidence are {A, B} and {A, B, D}; the subsequent set is {A, D}. In the first case, \(P_t=1\), \(G_t=1\), \(Q_t=1\), \(R_t=2\) and \(D_t=0\); in the second, \(P_t=2\), \(G_t=0\), \(Q_t=1\), \(R_t=1\) and \(D_t=-1\). Initial cardinality is therefore 2 or 3, not necessarily 2.

This example shows why absence of evidence is not inaccessibility and why set comparisons must declare uncertainty. We do not know which alternative was selected, whether it was executed successfully, how supply evolved or what value resulted.

### Learning self-assessment

Check whether you can justify each statement without consulting the answer guidance:

1. I delimit the candidate universe without confusing it with the accessible set.
2. I state the accessibility criterion and its conditions.
3. I distinguish accessibility from the evidence and justify undetermined cases.
4. I compare additions, removals and persistence, stating uncertainty and the limits of cardinality.
5. I explain why accessibility does not establish selection, execution, trajectory, outcome or value.

If any criterion is not met, revisit the relevant section and revise your reasoning.

### Transition to the next chapter

The accessible space depends on conditions, resources, relationships and constraints. The next chapter examines these elements in greater detail and shows how they interact to enable or limit a system's transformations.

## References and further reading

- [Field, E., & Pande, R. *Evaluating the economic impacts of rural banking: experimental evidence from southern India*](../back-matter/bm-06-references-and-further-reading.md#tv-ref-001). 3ie Impact Evaluation Report 85. https://doi.org/10.23846/OW3IE85
- [McIntosh, C., Alegría, T., Ordóñez, G., & Zenteno, R. (2018). The Neighborhood Impacts of Local Infrastructure Investment: Evidence from Urban Mexico](../back-matter/bm-06-references-and-further-reading.md#tv-ref-002). *American Economic Journal: Applied Economics, 10*(3), 263–286. https://doi.org/10.1257/app.20160429
- [Gonzalez-Navarro, M., & Quintana-Domeque, C. (2016). Paving Streets for the Poor: Experimental Analysis of Infrastructure Effects](../back-matter/bm-06-references-and-further-reading.md#tv-ref-003). *The Review of Economics and Statistics, 98*(2), 254–267. https://doi.org/10.1162/REST_a_00553. Replication data: https://doi.org/10.7910/DVN/6TC8RO
- [Figshare. *Full dataset*](../back-matter/bm-06-references-and-further-reading.md#tv-ref-006) [historical Rust software-package ecosystem dataset]. https://springernature.figshare.com/articles/dataset/Full_dataset/21345990. Declared licence: CC0.

The TGCV computational analyses cited in this chapter are documented through companion research notes describing their sources, methods, results and limits. These notes are project research documentation and should not be confused with independent external publications.
