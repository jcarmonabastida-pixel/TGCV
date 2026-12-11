---
content_id: TV-CH-04
language_pair_id: TV-CH-04
title: "Conditions, Relations and Constraints"
language: en
content_type: chapter
status: approved
version: 0.4
created: 2026-12-01
updated: 2026-12-11
authors: []
reviewers: []
summary: "Examines how conditions, resources, information, relationships and constraints affect the accessibility of candidate transformations, and how changes in system configuration may reconfigure available possibilities."
part: TV-P1
chapter: TV-CH-04
parent_id: TV-P1-OV
concepts:
  - TV-TERM-007
  - TV-TERM-008
  - TV-TERM-012
  - TV-TERM-013
  - TV-TERM-014
  - TV-TERM-015
  - TV-TERM-016
  - TV-TERM-023
  - TV-TERM-024
prerequisites:
  - TV-CH-03
related:
  - TV-CH-05
  - TV-CH-06
references:
  - TV-REF-009
  - TV-REF-010
  - TV-REF-011
  - TV-REF-012
  - TV-REF-013
  - TV-REF-014
  - TV-REF-015
  - TV-REF-016
source_assets:
  - 01_CORE/architecture/TGCV_CORE_v_current.md
  - 05_ASSETS/TRANSFORMATIONAL_VALUE/TRANSFORMATIONAL_VALUE_DETAILED_TOC_v0.1.md
  - 05_ASSETS/TRANSFORMATIONAL_VALUE/metadata/reviews/TV_CH_04_SECTION_SOURCE_MAP_v0.1.md
  - 05_ASSETS/TRANSFORMATIONAL_VALUE/metadata/reviews/TV_CH_04_SOURCE_AND_ASSET_VERIFICATION_v0.1.md
---

# Chapter 4 — Conditions, Relations and Constraints

## Learning objectives

By the end of this chapter, readers should be able to:

1. **Distinguish** necessary, enabling and limiting conditions for a [candidate transformation](../../../glossary/en/candidate-transformation.md), recognising that their roles depend on the system, transformation and context being considered.
2. **Analyse** how resources, capabilities and dependencies may condition a transformation's accessibility, without confusing their existence with their effective availability.
3. **Recognise** the role of information and knowledge, distinguishing the information that is needed, the information that is available, and the information that can be properly interpreted and used.
4. **Examine** how actors, responsibilities, organisational relationships and institutional conditions may enable or constrain transformations.
5. **Differentiate** interfaces, coordination and interdependence, identifying how they may affect interactions between elements of a system.
6. **Identify** [constraints](../../../glossary/en/constraint.md), [bottlenecks](../../../glossary/en/bottleneck.md) and [competing requirements](../../../glossary/en/requirement.md), distinguishing actual limitations from [preferences](../../../glossary/en/preference.md), assumptions and situations of uncertainty.
7. **Analyse** how different capabilities may be combined, complement one another, substitute for one another or come into conflict, without assuming that their combination guarantees accessibility.
8. **Explain** how changes in conditions may reconfigure [accessible transformations](../../../glossary/en/accessible-transformation.md), distinguishing such reconfiguration from the realisation of transformations, trajectories and value construction.

## Introduction

A transformation cannot be understood simply by describing what change might occur in a system. It is also necessary to examine the conditions under which that change may be within the system's reach.

A candidate transformation may appear technically feasible and yet depend on resources that are unavailable, knowledge that has not been acquired, information that cannot be properly interpreted, permissions that have not been obtained, or interactions between organisations that remain unresolved. It may also encounter operational constraints, incompatible requirements or dependencies that condition its accessibility.

These circumstances show why transformations should not be analysed in isolation. Their accessibility depends on the system's configuration and on the conditions and limits relevant to the transformation under consideration.

In the previous chapter, we introduced the space of accessible transformations and distinguished a candidate transformation from an accessible transformation. This chapter examines in greater depth the conditions and relationships that may shape that distinction.

We will explore several dimensions of analysis: necessary, enabling and limiting conditions; resources, capabilities and dependencies; information and knowledge; social, organisational and institutional relations; interfaces, coordination and interdependence; constraints and competing requirements; and possible combinations of capabilities.

These dimensions do not constitute a universal taxonomy or a closed list of elements that must be present in every system. They are analytical perspectives that help formulate relevant questions about a particular transformation. Their significance depends on the system being studied, the transformation under consideration and the context in which it is assessed.

It is also important to distinguish what can be established from what remains uncertain. A lack of information, for example, may prevent us from determining whether a transformation is accessible without demonstrating that it is impossible. Similarly, identifying a capability or a relationship does not, by itself, demonstrate that the necessary conditions have been satisfied.

Finally, we will examine how changing conditions may alter the set of accessible transformations. This analysis closes our examination of accessibility conditions and prepares the transition to the next chapter: understanding how accessible possibilities relate to choices, transitions and system trajectories.

**The central boundary of this chapter is deliberate:** identifying a transformation as accessible does not mean that it will be selected, executed or produce a particular outcome. Nor does it demonstrate that value will be constructed. These questions require further analysis, which we will address in subsequent chapters.

![Contextual perspectives converge on an assessment that checks the accessibility criterion against the evidence and distinguishes three findings.](../../../assets/diagrams/TV-DIA-079/source/architecture-accessibility-conditions.en.svg)

*Figure 4.1. Architecture of accessibility conditions.*

---

## 4.1 Necessary, enabling and limiting conditions

An accessibility assessment does not end when a candidate transformation has been identified or when circumstances that appear relevant to it have been listed. The task is to determine **what role each condition plays in satisfying the accessibility criterion defined for a particular system, configuration and context**. The same circumstance may be decisive in one case and secondary or irrelevant in another.

In this section, a **necessary condition** is a condition whose absence prevents the accessibility criterion established for the specified transformation and configuration from being satisfied. An **enabling condition** contributes to making that criterion satisfiable, although it need not be sufficient on its own. A **limiting condition** restricts the circumstances, configurations, procedures or alternatives under which the transformation could satisfy the criterion.

These definitions are analytical and context-dependent: they do not form a universal, exhaustive or mutually exclusive classification. The same condition may play more than one role, and each attribution must be justified in relation to the transformation being examined, the criterion applied and the declared assumptions.

### Determining the role of a condition

Rather than assigning a label by intuition, analyse a condition through distinct questions:

- **Test of necessity.** If the condition is not satisfied, does the accessibility criterion established for this transformation and configuration cease to be met? The answer must be supported by the criterion and the assumptions of the case, not merely by the condition appearing important.
- **Enabling contribution.** How does the condition contribute to satisfying the criterion or make it possible to satisfy other conditions? Identify that specific contribution and establish what else is still required. A condition that facilitates a transformation is not thereby sufficient.
- **Limiting scope.** Which configurations, circumstances, procedures or alternatives are excluded or restricted by the condition? Describe the limitation relative to a defined scope; do not generalise beyond it.

These questions require us to distinguish the absence of a condition, a lack of evidence about it and the existence of an alternative. If it is not known whether a condition is satisfied, it cannot automatically be treated as unsatisfied. And if a condition is not met for one particular procedure, another configuration or procedure may still provide a different basis for assessing the transformation.

The TGCV formulation locates the analysis in relation to the system's state or configuration and the specified conditions and limits: $T_{acc}=F(S,C,L)$. For a candidate transformation, the criterion must be expressed through a predicate defined for the case, such as $P_\tau(S,C,L)$. The formulation does not itself provide a list of conditions. It requires us to make explicit which conditions are considered relevant, how they relate to the criterion and under which assumptions they are assessed. [TGCV Core, §2]

![Three overlapping circles show necessary, enabling and limiting roles, with examples of access permission, a compatible device and an operating window.](../../../assets/diagrams/TV-DIA-080/source/roles-of-conditions.en.svg)

*Figure 4.2. Roles of conditions.*

### Applying the distinctions without creating a taxonomy

Consider a team that must remotely inspect a particular section of pipe. For the selected procedure, authorisation to access the facility might be necessary; having a compatible device might contribute to enabling the inspection; and a two-hour operating window might limit the admissible procedures. These attributions are not universal properties of those elements. They depend, among other things, on the procedure, the technical configuration and the applicable access rules.

The analysis should make the reasoning explicit. For example:

| Case element | Analytical question | What needs to be justified |
|---|---|---|
| Access authorisation | Does its absence prevent the criterion from being met for the selected procedure? | Why no authorised alternative route exists within the defined scope. |
| Compatible device | What contribution does it make, and what other conditions does it require? | Compatibility, operational readiness and additional necessary contributions; its mere presence is not enough. |
| Operating window | Which procedures or configurations does it restrict? | Required duration and which alternatives are excluded or remain available. |

The table does not resolve the case by itself. It makes the claims that need to be examined visible and prevents a label from replacing justification. If the procedure or configuration changes, the role of each condition must be reassessed.

The systems engineering handbook published by the National Aeronautics and Space Administration (NASA), *NASA Systems Engineering Handbook*, provides systems-engineering context for analysing project expectations and bounds, including resources, time, [performance objectives](../../../glossary/en/performance-objective.md), operational constraints and organisational needs (§4.1.1.2.2, pp. 55–56). This reference supports the practice of making and managing bounds explicit in an engineering context; it does not establish TGCV's distinctions or a universal classification of conditions. [Hirshorn, Voss and Bromley (2016)](../back-matter/bm-06-references-and-further-reading.md#tv-ref-009)

### Recording conclusions and limits

A useful assessment records:

1. the candidate transformation and configuration being assessed;
2. the accessibility criterion and assumptions applied;
3. the role attributed to each condition and the corresponding justification;
4. the available evidence, uncertainties and alternatives considered;
5. the precise scope of the conclusion.

This prevents a condition necessary for one procedure from being treated as necessary for every way of performing the transformation, or a local limitation from being turned into a general impossibility. Where the evidence does not establish whether the criterion is satisfied, the conclusion may be that accessibility has not been identified. This expresses a limit of the assessment; it does not demonstrate that the transformation is impossible.

This section concerns the assessment of admissibility conditions. It does not decide which transformation is preferable, prescribe its selection or execution, or anticipate its outcomes. A more focused treatment of constraints, bottlenecks and competing requirements is provided in Section 4.6; changes in conditions and their possible effects on the accessible set are revisited in Section 4.8.

## 4.2 Resources, capabilities and dependencies

Having specified the role of conditions, the analysis must examine **how the contributions required by a transformation are assembled and made available**. In many cases, these contributions are not concentrated in a single system component: they may be distributed across equipment, people, functions, facilities, services and external systems. Identifying resources or attributing a capability to the system is therefore not enough to conclude that a transformation is accessible.

### Returning to concepts introduced earlier

**Resources** and **effective availability** were introduced in [Section 1.4, “Actors, capabilities, resources and dependencies”](./ch-01-thinking-in-systems.md) and revisited from the perspective of accessibility in [Section 3.4, “Capability, resources, knowledge and operational readiness”](./ch-03-space-of-accessible-transformations.md). The canonical definitions of [system capability](../../../glossary/en/system-capability.md) and [dependency](../../../glossary/en/dependency.md) are provided in the glossary.

This section uses those concepts to examine a more specific question: what contribution each resource, capability or dependency makes to the transformation under consideration, under what conditions it can be mobilised, and what evidence establishes its availability. The assessment may consider access, allocation, condition, compatibility, timing and conditions of use. These are analytical dimensions for the case, not a new definition or a universal scale.

### From existence to an available contribution

Several questions that are often taken for granted need to be kept separate:

- **Existence or possession:** the element is present, belongs to the system or can be identified in its inventory.
- **Access and allocation:** the system can obtain it for the transformation being examined, at the relevant place and time.
- **Condition and compatibility:** it is operational and compatible with the configuration, environment and procedure under consideration.
- **Opportunity for use:** it can be mobilised within the applicable time window and organisational conditions.
- **Sufficient contribution in combination:** together with the other necessary contributions, it enables the accessibility criterion defined for the transformation to be met.

These checks are not a universal scale and do not guarantee that the transformation will be executed. They help establish what is known about each element's contribution and what remains to be verified.

Capability must be analysed in relation to the system and the boundary selected for the analysis. A capability attributed to one component cannot automatically be transferred to the system as a whole: we must establish which other functions, resources and conditions allow that aptitude to contribute to the transformation. Similarly, the fact that the system has performed similar activities before does not demonstrate, without examining the current configuration and conditions, that the capability is available in the present case.

![Four checks on the device surround an assessment of joint sufficiency with the other contributions.](../../../assets/diagrams/TV-DIA-081/source/effective-contribution.en.svg)

*Figure 4.3. From existence to effective contribution.*

### Analysing dependencies

Dependency analysis begins by identifying what contribution is required and where it resides. A dependency may remain within the boundary of the system under consideration or cross it—for example, when a supplier, shared infrastructure, external authority or communications service is involved.

For each dependency, consider:

1. **Object of the dependency:** which element, function, service, decision or contribution is required.
2. **Relation to the transformation:** which part of the procedure or which capability relies on that contribution.
3. **Conditions of availability:** who can provide it, with what authorisation, capacity, lead time and operating conditions.
4. **Consequence of its absence:** which part of the accessibility criterion would no longer be satisfied if it were unavailable.
5. **Alternatives:** whether it can be substituted, avoided or provided through another configuration or procedure.

A dependency is not necessarily a blockage or a necessary condition in every case. Its indispensable character can be justified only after examining the alternatives within the declared scope. Nor is it enough to draw a connection between two components: we must specify what is exchanged or contributed, under what conditions and why that contribution matters to the transformation.

![Inside the system boundary, staff operate the device and it supplies images to the platform, which receives connectivity from an external service.](../../../assets/diagrams/TV-DIA-082/source/capabilities-and-dependencies.en.svg)

*Figure 4.4. Architecture of capabilities and dependencies.*

### Example: remote inspection of a pipe section

Suppose a team must remotely inspect a section of pipe. The inspection device is a resource, but its physical presence does not establish that it can be used: it must be compatible with the pipe's diameter and conditions, calibrated, operational and available during the required window. Personnel may have general experience, but the analysis must establish whether they have the relevant qualification and operational capability for that device and procedure.

The inspection may also depend on contributions that cross the maintenance team's system boundary. Access authorisation may rest with the facility operator; image transmission may require a network or external service; and analysis may depend on a platform managed by another provider. In each case, identify the specific contribution and its conditions rather than assuming that a contractual or technical connection guarantees its availability.

| Contribution | What must be checked | Possible dependency or alternative |
|---|---|---|
| Inspection device | Compatibility, calibration, operational condition, location and time availability | Another device or procedure might replace it, if it satisfies the criterion. |
| Personnel | Qualification and ability to operate the device and follow the procedure | Training, specialist support or an alternative team might change the configuration. |
| Facility access | Applicable authorisation and access window | Another window or authorisation may change the conditions of the case. |
| Image transfer and analysis | Connectivity, format, platform and service availability | Local storage, another channel or an alternative platform might avoid a particular dependency. |

The table identifies issues to investigate; it does not claim that the proposed alternatives are available or equivalent. Their viability must be assessed in the particular case.

The *NASA Systems Engineering Handbook* recommends identifying external and enabling systems, as well as the physical and functional interfaces relevant to the system of interest (§4.1.2, pp. 62–63). Its treatment of systems integration provides further context for examining how contributions from different elements are coordinated and integrated (§6.3, pp. 156–159). These practices support the identification and management of contributions and interfaces; they do not establish a universal ontology of resources or dependencies, nor demonstrate that every dependency is indispensable. [Hirshorn, Voss and Bromley (2016)](../back-matter/bm-06-references-and-further-reading.md#tv-ref-009)

### Drawing conclusions within the evidence available

The result should state which contributions are confirmed, which are unavailable, which have not been verified and which alternatives have been examined. If a relevant contribution is unconfirmed, accessibility may remain unidentified; a lack of information must not be turned into a claim of impossibility. If a configuration does not satisfy the criterion, the conclusion must remain limited to that configuration and the declared conditions.

The Core recognises resource acquisition and organisational change among the possible mechanisms or occasions of system transition, without treating them as unique mechanisms or guarantees of changed accessibility. [TGCV Core, §5] Acquiring a resource, adding a capability or changing a dependency may alter the conditions under which a transformation is assessed. However, none of these actions alone guarantees a change in the set of accessible transformations: the criterion must be reassessed for the new configuration. Nor can they establish that the transformation will be selected, executed or produce a particular outcome.

This analysis prepares the way for the following sections: the information and knowledge needed to assess and use these contributions (4.3), relations among actors and organisations (4.4), and interfaces, coordination and interdependence (4.5).

## 4.3 Knowledge and information conditions

Section 3.4 has already explained that practical accessibility may depend on the knowledge needed to understand, prepare and perform a transformation, and on whether that knowledge can be used under the relevant conditions. We do not repeat that explanation here. Instead, we examine more precisely **what information and knowledge a transformation requires, who or which system function needs them, when they are needed, and what characteristics they must have to contribute to accessibility**.

The presence of information does not mean that it is available to those who need it; availability does not guarantee quality; and information that is accurate and accessible may still be difficult to interpret or use. Similarly, possessing knowledge does not necessarily mean that it can be applied to a particular situation. These distinctions must be examined in relation to the transformation and accessibility criterion under consideration, not through a universal checklist.

### Identifying the required informational contribution

The analysis begins by specifying what must be known, observed, communicated or interpreted to assess or perform the candidate transformation. It is useful to identify:

1. **Required content:** which data, signal, description, instruction, model, experience or know-how is relevant.
2. **Recipient or function:** which actor, component or system function needs that contribution.
3. **Timing and opportunity:** when it must be available and for how long it remains useful.
4. **Provenance and access conditions:** where it comes from, who generates or maintains it, and what conditions allow it to be obtained and used.
5. **Intended use:** whether it supports an action, informs a decision, controls an operation, verifies a condition or reduces uncertainty.

This specification avoids treating “needing information” as a generic claim. A transformation may require a parameter to be known before action, an instruction to be available during an operation, or a signal to be interpreted to verify that a condition is met. In each case, the informational contribution and the time at which it is needed are different.

### Availability, quality and interpretation

The assessment should keep several related questions separate:

- **Availability:** does the information exist and can the actor or function that needs it obtain it, within the relevant time and under the applicable access conditions?
- **Quality:** are its characteristics adequate for the intended use? Depending on the case, accuracy, completeness, consistency, credibility, currency, traceability or relevance may matter.
- **Interpretability:** can the recipient understand its meaning in the context of use? This may depend on formats, conventions, models, references, competencies and contextual knowledge.
- **Effective use:** can it be incorporated into the activity, procedure or decision it is meant to support, without obstacles incompatible with the transformation?

These dimensions do not constitute a new TGCV taxonomy or a checklist that must be applied in full in every case. The 25012 standard jointly issued by the International Organization for Standardization (ISO) and the International Electrotechnical Commission (IEC), designated ISO/IEC 25012, provides a model of data-quality characteristics for structured data retained in computer systems. It is a useful reference for formulating data-quality requirements and evaluations, but its scope should not automatically be extended to every kind of information, experience or tacit knowledge. The relevant characteristic and required level depend on the context of use and the transformation being examined. [ISO/IEC 25012:2008](../back-matter/bm-06-references-and-further-reading.md#tv-ref-010)

A database may therefore be available and contain complete records, yet be out of date for the current decision; a report may be accurate but arrive after the operational window; an image may have been transmitted correctly but lack sufficient resolution to identify the relevant defect; or a procedure may be documented even though personnel lack the knowledge needed to apply it. These are not equivalent failures and require different evidence.

![Image capture is linked to availability, quality, interpretation and use. Two branches distinguish information required for action from information that provides evidence about a condition.](../../../assets/diagrams/TV-DIA-083/source/usable-information-and-knowledge.en.svg)

*Figure 4.5. Usable information and knowledge.*

### The role of information in a transformation

Information and knowledge may play different roles. At least three should not be conflated:

- **Condition for action:** the transformation requires specific information or knowledge to satisfy its accessibility criterion. For example, identifying a facility with sufficient certainty before intervening may be a necessary condition of the procedure.
- **Input to a decision:** information allows alternatives to be compared, consequences to be estimated or a decision to be made about whether to select a transformation. It may influence selection without being a condition for the transformation to be within the system's reach.
- **Uncertainty-reducing factor:** additional information may improve what is known about the system's state or possible consequences without necessarily changing the conditions that determine accessibility.

The same information may play more than one of these roles, but they should not be treated as equivalent. Information that is useful for a decision is not thereby shown to be necessary for accessibility; and information that reduces uncertainty does not necessarily expand the set of accessible transformations. Conversely, the absence of information that is a condition for action may leave accessibility unidentified if it has not been established whether that condition is met.

Knowledge may also be distributed across people, procedures, tools and external systems. As noted in Section 3.4, the mere existence of documentation or experience somewhere is not enough: the analysis must examine who can access, interpret and apply it in the particular situation. The loss of an expert, a failure to transfer knowledge or an inability to consult an external system may affect the contribution available. It should not be assumed that all knowledge can readily be codified, transferred or substituted.

### Example: information for a remote inspection

In the remote inspection of a pipe section, the team may obtain images of the interior, but merely capturing or transmitting images does not demonstrate that the information needed to assess the condition of the section is available. It is necessary to check whether the images cover the relevant area, have sufficient resolution, are associated with the correct location and reach a competent person before the operational window expires. It is also necessary to establish whether the person interpreting them knows the applicable technical criteria and can distinguish a relevant anomaly from a capture artefact.

Information about the location and condition of the section may be a condition for carrying out a safe intervention. A comparative report on alternative methods may be an input to the decision about which procedure to select. An additional measurement may reduce uncertainty about the severity of an anomaly without, by itself, changing the material or authorisation conditions that determine whether the inspection is accessible.

If the images do not allow the defect to be assessed and no alternative source or procedure has been confirmed as available, it does not follow automatically that the inspection is impossible. The appropriate conclusion may be that accessibility is not identified on the available evidence. If, by contrast, a particular datum is established as indispensable to satisfying the criterion and cannot be obtained under the conditions considered, the conclusion must remain limited to that configuration and scope.

### Recording the assessment and its limits

For traceability, the analysis should record the information or knowledge required, its recipient, the time of use, provenance, access conditions, relevant quality characteristics, the ability to interpret and apply it, the available evidence and the alternatives examined. It should also state the role played by the information: condition for action, input to a decision or uncertainty-reducing factor.

The analysis must distinguish information that does not exist, information that is unavailable, information that is available but inadequate for its intended use, and situations in which one of these circumstances has not been verified. These are not interchangeable states. Lack of evidence does not demonstrate that information does not exist or that the transformation is inaccessible. Nor should it be assumed that accumulating more information always leads to better decisions: its usefulness depends on the question, its quality, the ability to interpret it, and the cost or delay involved in obtaining it.

The purpose of this section is not to establish a universal classification of information and knowledge. It is to ensure that, when a transformation is assessed, the relevant informational contribution is specified, including for whom it is needed, when, and on what evidence it can be considered available and usable. This precision prepares the analysis of relations among actors, organisations and institutions in Section 4.4.

## 4.4 Social, organisational and institutional relations

Accessibility conditions do not depend solely on the capabilities, resources and information available. In many systems, **the way roles and authority are distributed among actors, the relationships among the organisations involved, and the rules and agreements governing their actions** also matter. Actors and relationships were introduced in Chapter 1 (Sections 1.4–1.5), while Chapter 3 (Section 3.5) examined permissions, authority, rules and institutional conditions from the perspective of accessibility. Here, we revisit these elements to analyse their configuration in a particular case, rather than defining them again.

### Identifying who must contribute and with what authority

A transformation may require the participation of several actors, but they do not all contribute in the same way. Depending on the case, it is useful to distinguish who:

- proposes or requests the transformation;
- provides resources, knowledge, facilities or services;
- performs the technical or operational activities;
- authorises access or intervention;
- establishes requirements, supervises or verifies compliance;
- assumes responsibility for risks and consequences;
- receives the information or result needed for subsequent work.

These roles may be held by one organisation or distributed across several. Nor should we assume that the person with technical knowledge has the authority to approve an activity, that the person who can authorise it can perform it, or that the party assuming responsibility controls all the resources required.

To assess each actor's contribution, identify the specific role it performs, the decisions it can make, the scope of its authority and the conditions under which it can participate. Practical influence, formal responsibility, technical capability and decision-making authority are related but distinct dimensions.

### Examining relationships between organisations

When a transformation crosses organisational boundaries, its accessibility may depend on agreements and arrangements governing the exchange of resources, information, services and responsibilities. A relationship between organisations may provide access to capabilities that neither organisation possesses alone. It may also introduce dependencies, coordination costs, power asymmetries, exchange risks or additional conditions.

Resource-dependence research examines how organisations respond to interdependence with their environments and to uncertainty, including through relationships with other organisations. Reviews of inter-organisational relationships, in turn, bring together different perspectives—such as transaction costs, resource dependence, stakeholder theory, organisational learning and institutional theory—and show why not all relationships should be explained through a single rationale. These contributions provide disciplinary background; they do not prove that a particular partnership enables a transformation, nor do they constitute a general theory adopted by TGCV. [Hillman, Withers and Collins (2009)](../back-matter/bm-06-references-and-further-reading.md#tv-ref-011) [Barringer and Harrison (2000)](../back-matter/bm-06-references-and-further-reading.md#tv-ref-013)

It is therefore not enough to record that two organisations have a relationship or that a contract exists. We need to examine what the agreement actually covers, what commitments it establishes, what resources or access it guarantees, how it allocates responsibilities, what exchange conditions it imposes and what happens if one party cannot fulfil its obligations. It is also worth checking whether alternatives, substitutes or independent authorisation routes exist. A formal relationship may be in force and still fail to cover the activity, asset, period or data use required by the transformation.

### Distinguishing organisations, institutions and effective rules

An organisation is a collective actor with a particular structure and set of functions; an institution should not be treated simply as another name for an organisation. In institutional analysis, the term refers to rules, norms and shared patterns that shape expectations and conduct in a social setting. Scott offers a synthesis of different institutional perspectives and of the regulative, normative and cultural-cognitive dimensions that may guide analysis. [Scott (2014)](../back-matter/bm-06-references-and-further-reading.md#tv-ref-014)

It is also important not to restrict the assessment to formal documents. Ostrom's Institutional Analysis and Development (IAD) framework makes it possible to examine action situations and the rules operating within them, taking account of community context and material conditions. Its contribution helps us ask which rules operate in practice and how they structure interactions; it does not turn the IAD framework into a universal template for every system. [Ostrom (2005)](../back-matter/bm-06-references-and-further-reading.md#tv-ref-015)

In a particular case, relevant conditions may include legislation and regulation, contracts, safety protocols, internal procedures, data-sharing agreements, professional norms and practices actually followed. These sources may coincide, complement one another or come into tension. The analysis should identify which ones apply to the transformation under consideration, who is competent to interpret or enforce them, and what evidence establishes their current status and compliance. We should not infer that customary practice is equivalent to formal authorisation, or that the existence of a rule demonstrates how it is applied.

### Applying the analysis to remote pipe inspection

Consider again the team seeking to inspect a section of pipe remotely. The operation may involve the asset-owning organisation, the facility operator, a specialist company providing the inspection equipment, the personnel interpreting the images and, depending on the case, an authority or body responsible for establishing or verifying requirements.

The participation of these actors does not guarantee that the inspection is within the system's reach. It would be necessary to establish, for example, whether the owner has authorised access to the section; whether the operator can stop or isolate the facility during the planned window; whether the contract permits the inspection and the use or transfer of images; whether the specialist company has qualified personnel available; and whether responsibilities for safety, incidents and acceptance of results have been allocated. We would also need to identify the applicable regulatory, contractual and operational rules and determine whether the agreements are sufficient to address dependencies among the organisations.

| Analytical dimension | Question | Evidence to check |
|---|---|---|
| Actor roles | Who requests, provides, performs, authorises, supervises and receives? | Documented responsibilities and roles actually performed. |
| Authority and permissions | Who can authorise access and intervention? | Delegations, current permissions and the scope of each authorisation. |
| Inter-organisational agreements | Which resources, services, data and commitments does the agreement cover? | Contracts, schedules, service agreements and exchange conditions. |
| Institutional rules | Which formal requirements and applicable practices condition the activity? | Regulations, procedures, protocols and evidence of their application. |
| Dependencies and alternatives | What happens if an actor cannot contribute or conditions change? | Substitutes, alternative routes, deadlines, responsibilities and constraints. |

The table is not a universal checklist and does not replace any legal, contractual, regulatory or safety review that may be required. Its purpose is to make the questions needed to assess the case explicit and to prevent a nominal relationship from being mistaken for an available contribution.

![The owner, operator, provider and interpreter are linked to inspection through distinct access authorisation, operational responsibility and technical contributions.](../../../assets/diagrams/TV-DIA-084/source/actors-authority-and-relations.en.svg)

*Figure 4.6. Actors, authority and relationships.*

### Recording what is known and what remains undetermined

The analysis should record the relevant actors and their position relative to the system boundary; the roles, competencies and authority attributed to them; the applicable agreements and rules; evidence that these are in force and can be complied with; dependencies between organisations; the alternatives considered; and any remaining uncertainties.

A permission verified as absent must be distinguished from one whose existence could not be verified and from an existing permission whose scope does not cover the transformation under consideration. Similarly, the existence of an agreement does not demonstrate that all participants can fulfil their commitments when required. Where evidence is insufficient, the conclusion should reflect that limitation rather than turning it into a claim of absence or impossibility.

Social, organisational and institutional relations may enable, limit or condition accessibility, depending on the configuration and context. **Their mere existence does not establish effective coordination, agreement, permission, sufficient authority or available capability.** Nor does it allow us to infer that the transformation will be selected, executed or produce a particular outcome. The assessment must remain tied to the accessibility criterion specified for the system, transformation and conditions under consideration.

The analysis of how activities are coordinated, how interfaces are managed and how interdependencies arise is developed in Section 4.5. This separation keeps the focus here on actors, organisational arrangements and institutional conditions without conflating them with the specific mechanisms of coordination.

## 4.5 Coordination, interfaces and interdependence

The preceding sections have examined the conditions, resources, capabilities, dependencies, information, actors and organisational arrangements that may affect the accessibility of a transformation. The next step is to analyse **how the elements and activities involved interact in practice**. It is not enough to identify who participates or what contribution they provide: we must also determine how that contribution is exchanged, which activities need to be aligned, and how the operation or availability of one element may affect others.

Three related but non-equivalent concepts need to be kept distinct:

- **Interface:** a point or boundary of interaction between elements, functions or systems. Depending on the case, it may be physical, functional, informational or organisational. Describing an interface requires specifying which elements it connects and what is exchanged, transferred or coordinated across it.
- **Coordination:** the alignment of activities, decisions or actions among different actors or functions so that their contributions can fit together in the context under consideration. It may require arrangements concerning sequence, timing, responsibilities, information or operating conditions.
- **Interdependence:** a situation in which the operation, availability or modification of one element may affect another. Analysis requires identifying which element depends on which, in what direction and under what conditions.

These concepts overlap in some cases, but they should not be used as synonyms. An interface may exist without effective coordination; activities may be coordinated without a direct technical interface; and an interdependence may be present even when the elements involved do not interact simultaneously. Nor is every interdependence a constraint: its effect depends on the configuration, available alternatives and the accessibility criterion being applied.

### Analysing interfaces as points of interaction

Identifying an interface requires more than drawing a connection between two components. We need to specify which elements or functions interact, what information, matter, energy, service or decision crosses the boundary, what formats or conditions are required, and who is responsible for maintaining the interaction where relevant.

The nature of an interface depends on the system architecture and the analysis being undertaken. A physical connection between a device and a facility, for example, raises different questions from the exchange of data between a platform and an analysis system. An organisational interface, in turn, may establish how a request is transferred or who receives a decision. In each case, the relevant properties must be identified without assuming that a defined connection guarantees compatibility, interoperability or joint operation.

The *NASA Systems Engineering Handbook* treats the identification of external and enabling systems and interface management as systems-engineering practices, including interfaces relevant to architecture and their organisational management (§4.1.2, pp. 62–63; §6.3, pp. 156–159). This source provides context for examining and managing interfaces in engineering projects; it does not establish a TGCV definition or a universal classification of all interfaces. [Hirshorn, Voss and Bromley (2016)](../back-matter/bm-06-references-and-further-reading.md#tv-ref-009)

### Examining the coordination required by a transformation

Coordination concerns the practical relationship between activities and decisions, not merely the existence of actors, agreements or communication channels. For a particular transformation, it is useful to ask:

- which activities need to be aligned and which can be carried out independently;
- what order or time window each contribution requires;
- who must communicate, confirm or authorise each step;
- what information must be available to other participants and when;
- what happens if an activity is delayed, changed or cannot be carried out;
- what alternative arrangements could allow the operation to be adjusted.

These questions do not assume that every transformation requires complex coordination or that there is a single suitable mechanism. The coordination required may be minimal in one configuration and critical in another. Moreover, a documented procedure or a scheduled meeting does not by itself demonstrate that activities are effectively aligned when needed. Evidence must relate to the conditions and timing relevant to the transformation under examination.

### Specifying interdependencies

An interdependence should be described by identifying which element or activity may affect which other element, through what contribution and under what conditions. It is also useful to examine whether the effect is reciprocal or asymmetric, whether it occurs directly or through other elements, and whether alternatives exist that reduce or avoid the dependence.

In the remote pipe-inspection example developed below, the availability of the monitoring platform may depend on an external communications service. If that service becomes unavailable, the transfer or analysis of the pipe images may be affected. However, we should not conclude that the inspection is impossible without checking whether local storage, another transmission channel or an alternative procedure could satisfy the specified criterion. Interdependence identifies a possible pathway of influence; it does not by itself establish a blockage.

Distinguishing dependency from interdependence also helps avoid overly broad claims. The fact that one element requires a contribution from another does not mean that both depend on each other to the same degree. The direction, scope and conditions of the relationship must be specified rather than inferred from proximity, connection or membership of the same network.

### Applying the distinctions to remote pipe inspection

Consider the team seeking to inspect a section of pipe remotely. The inspection device transmits images to a monitoring platform, creating a technical interface between the inspection equipment and the system receiving the data. The device supplier and the maintenance team must agree when the inspection will take place and how it will be coordinated with the facility's access window. In turn, platform availability may depend on an external communications service.

These are different issues. The technical interface requires checking whether the systems can exchange the necessary data under the expected conditions. Coordination requires checking whether the participants' activities and decisions fit together in time and under the relevant operating conditions. Interdependence requires examining how the availability of the communications service may affect the platform and what alternatives exist if the service fails.

| Dimension | Analytical question | Relevant evidence or check |
|---|---|---|
| Interface | Which elements interact and what crosses the boundary? | Specifications, formats, compatibility, connection tests and maintenance responsibilities. |
| Coordination | Which activities or decisions must be aligned, by whom and when? | Work plans, confirmations, authorisations, sequences and participants' actual availability. |
| Interdependence | Which element may affect another and under what conditions? | Technical or operational dependencies, service conditions, availability records and alternatives. |
| Response to change | What happens if an interface fails, an activity is delayed or a contribution becomes unavailable? | Alternative procedures, substitutes, time margins and conditions for reconfiguring the operation. |

The table organises questions for this hypothetical case; it is not a universal checklist and does not claim that the interfaces, agreements or alternatives described have been implemented or are available. Each conclusion requires evidence appropriate to the configuration and accessibility criterion under consideration.

![Three distinct connections show image transfer to the platform, scheduling agreement between teams and the platform’s dependence on the communications service.](../../../assets/diagrams/TV-DIA-085/source/interfaces-coordination-interdependence.en.svg)

*Figure 4.7. Interfaces, coordination and interdependencies.*

### Recording interactions and the limits of the conclusion

The analysis should record the relevant interfaces and their endpoints; what is exchanged across them; the activities and decisions requiring coordination; the identified interdependencies, including their direction and conditions; the alternatives considered; and the evidence supporting each claim. It should also record what has not been verified and distinguish an interaction that has been shown not to work from one that could not be tested and from one whose existence or conditions remain unknown.

Interfaces and interdependencies may introduce conditions, constraints or failure points relevant to a transformation. But not all of them do, and their effects cannot be inferred merely from the existence of a connection or relationship. Likewise, identifying a coordination mechanism does not demonstrate that it operates effectively at the required time. Where the evidence cannot resolve these questions, accessibility should remain unidentified within the relevant scope rather than leading to a conclusion that the transformation is impossible.

This analysis also does not decide which transformation should be preferred, selected or executed. It examines only how interactions among elements and activities may condition satisfaction of the specified accessibility criterion. The next section considers in greater depth the constraints, bottlenecks and competing requirements that may arise in these configurations.

## 4.6 Constraints, Bottlenecks and Competing Requirements

The preceding sections have examined different conditions that may affect the accessibility of a transformation. At this point, it is useful to clarify **what actually limits the available alternatives, when a limitation becomes a bottleneck, and how to deal with requirements that cannot be met simultaneously or that create tensions with one another**. The analysis is not a matter of collecting every unfavourable factor. It is about determining its effect in relation to a candidate transformation, a system and specified conditions.

Chapter 1 (Section 1.8) has already introduced the distinctions among constraints, bottlenecks, requirements, performance objectives and preferences. They are not redefined here; instead, they are applied to the examination of a particular transformation and to determining which conditions affect its admissibility. These categories are related, but they are not interchangeable.

### Determining what kind of limit is being observed

A constraint reduces the available alternatives, actions or operating conditions, or limits the performance or outcomes that can be achieved in a given situation. To analyse one, we need to specify what it limits, in relation to which transformation or objective, under what conditions and on what evidence. The same condition may constrain one transformation but not another.

Not every observed difficulty constitutes an effective constraint. It is useful to distinguish at least among:

- **Mandatory or non-negotiable limits within the framework under consideration:** for example, an applicable legal prohibition, a safety condition that must be met, or an authorisation without which an intervention cannot be carried out. Whether a limit is mandatory depends on the relevant rule and decision framework.
- **Resource and operational-capacity limits:** insufficient availability of personnel, equipment, budget, time, energy or processing capacity. They may constrain a transformation in one configuration and cease to do so if additional resources are mobilised or the operation is changed.
- **Organisational rules and policies:** procedures, priorities, access criteria or contractual conditions that limit what an organisation permits or can perform. Their validity, scope and applicability must be checked; not every policy has the same status as a legal obligation or mandatory requirement.
- **Assumptions and uncertainties:** conditions adopted for the analysis or aspects whose value, existence or effect are not sufficiently known. They may influence the conclusion, but should not automatically be presented as verified constraints.

This distinction prevents every shortage, difficulty, policy or uncertainty from being turned into an impossibility. A resource limitation may be real at the time under consideration but contingent; a rule may be modifiable by someone with the relevant authority; and an uncertainty may require further information before we can conclude whether a constraint exists. Likewise, a condition that has not been verified is not equivalent to an absent condition.

### Identifying when a limitation is a bottleneck

A bottleneck is a limitation that significantly constrains system performance, operational capacity or flow in relation to a specified transformation or objective under defined conditions. It is not an absolute property of a component, nor is it a synonym for any constraint.

To identify one, we need to explain:

- which transformation, flow or objective is being examined;
- which element, capability, process or condition limits its achievement;
- how that limitation affects the operation of the whole;
- what evidence shows that the effect is significant under the conditions considered;
- which other limitations or alternative routes might change the conclusion.

An element with a lower nominal capacity than others is not necessarily the relevant bottleneck. There may be redundant capacity, an alternative route or a level of demand that does not use the resource. Conversely, an apparently minor limitation may be decisive if it affects an indispensable activity and no viable substitute exists. Identification depends on the configuration, transformation and objective under consideration.

Nor should we infer that a single bottleneck explains all system behaviour. Several limitations may exist simultaneously, and the one that is dominant for one transformation may not be dominant for another. If the configuration changes or one limitation is eased, another may become more significant; but this shift must be established rather than assumed.

### Distinguishing constraints, requirements, objectives and preferences

Constraints and requirements play different roles in the analysis. A constraint delimits the available alternatives, actions or operating conditions. A requirement states a condition, capability or characteristic that a solution must satisfy to be acceptable within a given decision framework. A performance objective expresses an outcome or level intended to be achieved or improved. A preference helps compare alternatives that already meet the applicable requirements, according to the importance assigned to particular attributes.

This distinction matters when assessing whether a transformation satisfies the conditions of admissibility. An ambitious objective should not become a mandatory threshold without justification; a preference should not be presented as a prohibition; and failure to meet an applicable mandatory requirement is not automatically offset by a better result against another criterion. Whether a requirement is mandatory depends on the decision framework, its source and the conditions under which it applies.

In practice, requirements may come from different sources: legislation and regulation, safety conditions, technical specifications, contracts, organisational policies or criteria established for accepting a solution. Before treating them as incompatible, we need to check whether they concern the same system, scope, period, configuration and operating scenario. Two requirements that appear to conflict may apply to different contexts or may be accommodated through an alternative configuration. If the conflict persists and both requirements are mandatory, it is not appropriate to resolve it by weighting them as preferences. The competent authority must be identified, and it must be determined whether either requirement can legitimately be changed, whether an admissible alternative exists, or whether the transformation fails to meet the current framework.

Systems engineering provides practices for making expectations, constraints and requirements explicit, managing their traceability and examining alternatives. The *NASA Systems Engineering Handbook* addresses stakeholder expectations and project constraints (§4.1.1.2.2, pp. 55–56), technical requirements (§4.2, pp. 63–72) and requirements management (§6.2, pp. 150–155). These references support engineering practices for identifying and managing requirements and limits; they do not establish TGCV's conceptual distinctions or a universal rule for resolving every conflict. [Hirshorn, Voss and Bromley (2016)](../back-matter/bm-06-references-and-further-reading.md#tv-ref-009)

### Applying the analysis to remote pipe inspection

Consider the candidate transformation of remotely inspecting a section of pipe within a specified operating window. The analysis might identify access authorisation and a safety condition as mandatory requirements; limited availability of specialist personnel as a resource constraint; and the ability to process the images within the required time as a possible operational limitation.

Not all these factors necessarily constitute bottlenecks. A shortage of personnel would be a bottleneck for this inspection only if it significantly limits the possibility of carrying it out within the relevant window and no viable substitute or alternative exists. Processing capacity might be more significant if the volume of images and the required deadline exceed what the platform can handle. Identification requires data about the actual configuration and conditions, not merely an isolated comparison of nominal capacities.

Requirements or criteria may also come into tension. For example, the operation might have to respect a short access window, a minimum level of inspection coverage and a limit on service interruption at the same time. If all three are mandatory, we need to determine whether a configuration exists that satisfies them jointly. If one expresses an objective or preference, its degree of attainment or the acceptable trade-off may be assessed without implicitly downgrading mandatory requirements.

| Analytical element | Question | What needs to be checked |
|---|---|---|
| Constraint | Which alternatives, actions or conditions are limited? | Source, scope, conditions of application and evidence of its effect. |
| Bottleneck | Which limitation significantly constrains the inspection relative to the objective and window under consideration? | Effect on the whole, effective capacity, demand and available alternatives. |
| Requirement | Which conditions must be met for the inspection to be acceptable? | Source, mandatory status, acceptance criterion and competent authority. |
| Performance objective | What outcome or level is intended? | Relevant indicator and expected degree of attainment. |
| Preference | Which attributes are valued more when comparing admissible alternatives? | Priorities, relative importance and acceptable trade-offs. |
| Uncertainty or assumption | Which condition is unverified or adopted for the analysis? | Outstanding evidence, rationale and effect on the conclusion. |

The table organises the analysis of this hypothetical case; it is not an exhaustive taxonomy and does not determine in advance which factors are mandatory, constraining or dominant. Those conclusions depend on the applicable evidence and decision framework.

![The access window, minimum coverage and interruption limit converge on a joint assessment. A possible bottleneck is examined in the specific configuration and preferences apply among admissible options.](../../../assets/diagrams/TV-DIA-086/source/constraints-and-competing-requirements.en.svg)

*Figure 4.8. Constraints and competing requirements.*

### Using formal models without confusing them with the real system

A formal action model can help represent that an action is applicable only when certain preconditions are met in a declared symbolic state. The Planning Domain Description Language (PDDL) is a formal language for representing planning domains and parameterised actions. In PDDL2.1, the extension of PDDL described in the cited reference, action schemas include parameters, preconditions and effects, and applicability is assessed relative to the represented state [Fox & Long (2003)](../back-matter/bm-06-references-and-further-reading.md#tv-ref-016). This structure provides a bounded illustration of how a condition can delimit the applicability of an action.

However, the representation depends on the objects, predicates, rules and assumptions included in the model. It does not automatically capture every material, institutional, temporal or informational constraint in a real system. An internal methodological audit examined PDDL as a formal candidate but concluded that no valid bridge to an independent, execution-ready longitudinal empirical domain had been identified. This example should therefore be understood as a formal analogy, not as empirical evidence, a universal TGCV implementation or validation of accessibility in real systems.

### Recording the scope and limits of the conclusion

For each relevant constraint or requirement, it is useful to record its source, scope, conditions of application, mandatory status where relevant, available evidence, uncertainties, alternatives and relationship to the candidate transformation. If a bottleneck is identified, the objective relative to which it is limiting and the evidence of its effect on the whole should also be documented.

The conclusion should distinguish among a transformation whose accessibility criterion is not met under the specified conditions, a situation in which no admissible configuration has been identified, and one in which the evidence is insufficient to determine the matter. General impossibility should not be inferred from a contextual constraint, nor should accessibility be inferred from the mere existence of an unverified alternative.

The analysis of constraints, bottlenecks and competing requirements makes it possible to delimit more precisely the conditions under which a transformation may be considered accessible. It does not determine which alternative should be preferred, nor does it demonstrate that it will be selected, executed or produce an outcome or value. The next section examines how capabilities may be combined or complement one another, and why such combinations do not in themselves guarantee that a configuration is sufficient.

## 4.7 Complementarity and Capability Combinations

A candidate transformation may depend on several conditions and capabilities being available together. However, identifying several necessary or relevant elements is not enough to conclude that they complement one another, that their combination is sufficient, or that the system acquires an effective capability. The analysis must examine **what each element contributes, how those contributions interact, and what changes when they are considered within the same configuration**.

Chapter 1 (Sections 1.4 and 1.8) has already introduced system capability and the importance of reasoning about the whole rather than only its components. Section 4.2 examined resources, capabilities and dependencies; Sections 4.5 and 4.6 addressed interfaces, interdependencies and constraints. The focus here is different: examining what happens when several contributions are considered together in relation to a particular transformation. This section does not propose a new definition of capability or a universal taxonomy of combinations.

### Not every combination implies complementarity

Several capabilities may contribute to the same transformation without being complementary. It is useful to distinguish the following case-dependent analytical possibilities:

- **Jointly necessary contributions:** two or more conditions must be met for the transformation to be admissible. Their joint necessity does not show that their effects reinforce one another.
- **Complementarity:** the contribution of one element increases or improves the contribution another can make in relation to a specified outcome. The relationship must be observed or justified in the domain under consideration; it cannot be inferred merely from the elements being present at the same time.
- **Substitution:** one capability, resource or procedure can replace all or part of another's contribution under specified conditions. Substitution may be limited by scope, quality, cost, time or mandatory requirements.
- **Redundancy:** alternative or duplicated contributions are available and may provide continuity, fault tolerance or operational margin. Their presence does not mean that both are necessary for every execution.
- **Conflict or interference:** a combination may create incompatibilities, competition for resources, additional loads or effects that reduce the joint contribution.

These possibilities are neither mutually exclusive nor an exhaustive classification. A configuration may, for example, combine complementarity between two capabilities with redundancy between two alternative channels. It may also be complementary for one objective and conflicting for another.

Complementarity requires particular care because it is often associated with the idea that the whole produces more than the sum of its parts. In the empirical literature on organisations, Ennen and Richter (2010) review studies examining interactions among resources and organisational elements. Their review identifies examples in which the appropriate matching of heterogeneous resources generates returns beyond those produced by the resources separately. It also reports mixed empirical findings for certain organisational practices and cautions that no general theory can predict which elements will be complementary or the conditions under which such a relationship will emerge. The review therefore supports the relevance of studying combinations in specific contexts; it does not establish a universal law or a general measure of complementarity applicable to TGCV. [Ennen and Richter (2010)](../back-matter/bm-06-references-and-further-reading.md#tv-ref-012)

![Five diagrams distinguish joint necessity, complementarity, substitution, redundancy and conflict, with questions for assessing each relationship.](../../../assets/diagrams/TV-DIA-087/source/capability-combinations.en.svg)

*Figure 4.9. Capability combinations.*

### Analysing the joint contribution

To examine a combination, it is useful to specify:

1. **The transformation and reference outcome.** What is to be done, and which criterion allows us to assess whether the configuration can contribute to it?
2. **The required contributions.** What does each capability, resource, function or condition contribute, and what evidence supports that attribution?
3. **The relationship between contributions.** Are they jointly necessary, complementary, substitutable, redundant, conflicting, or is their relationship still unidentified?
4. **The conditions for integration.** Which interfaces, coordination, timing, information, compatibility or dependencies allow the contributions to be brought together?
5. **The sufficiency of the configuration.** Which other conditions may still be missing, and which criterion must be met for the transformation to be considered admissible?

The analysis must distinguish the existence of a capability, its availability when required and its effective contribution within the configuration. It should also consider whether the elements can operate simultaneously, require a particular sequence, compete for a shared resource or depend on external conditions. A list of capabilities does not, by itself, describe how they work together.

### Applying the analysis to remote pipe inspection

Consider again the remote inspection of a pipe section. The hypothetical configuration may include an image-capture device, a person able to operate it and interpret the information, a transmission channel and an analysis platform. Each element may contribute something different, but their presence does not guarantee that the inspection will meet the specified criterion.

For example, there might be a complementary relationship between image quality and the personnel's ability to interpret the images: clearer images may facilitate the identification of defects, while staff experience may help extract relevant information from images that do not, on their own, support a sufficient conclusion. This is an illustrative hypothesis about a possible interaction, not an empirically demonstrated result for pipe inspection. To substantiate it, we would need to define image quality and adequate interpretation, specify the inspection outcome, and provide evidence that the joint contribution exceeds what would be expected from each element separately.

By contrast, local storage might temporarily substitute for continuous transmission if it allows images to be retained and transferred later without violating the deadline or other requirements. Two communications channels might provide redundancy if one maintains transmission when the other fails. But if both depend on the same external infrastructure, that redundancy may be only apparent. The device and platform might also conflict if they use incompatible formats or if capture resolution exceeds available processing capacity.

| Possible relationship | Question for the case | Evidence that could support an assessment |
|---|---|---|
| Jointly necessary contributions | Which elements or conditions must be present to meet the inspection criterion? | Explicit criterion, specifications and tests of each condition. |
| Complementarity | Does one element's contribution improve what another can contribute? | Comparison of outcomes with separate and combined contributions, while making relevant conditions explicit. |
| Substitution | Can another capability or procedure cover the function if the intended element fails? | Testing the alternative against the same criterion, deadline and constraints. |
| Redundancy | Is there an alternative route that maintains the function when a failure occurs? | Failure analysis and verification that the alternatives do not share the same critical dependency. |
| Conflict or interference | Does the combination introduce incompatibilities or competition for resources? | Integration tests, available capacity, operating sequences and incident records. |

The table does not determine which relationship exists in a real case. It organises questions that require specific evidence. A combination may appear complementary from a technical perspective but not in relation to the selected inspection criterion; it may also be sufficient for a preliminary inspection but not for one requiring greater coverage or accuracy.

### A combination does not establish sufficiency

Even when several capabilities complement one another, their combination may fail to satisfy the accessibility criterion. An authorisation, safety condition, adequate information, operating window or compatible interface may still be missing. It is also possible that contributions exist but are not available when required or cannot be integrated within the configuration under consideration.

Three questions must therefore remain distinct:

- **Which capabilities and conditions exist?** This identifies the elements and potential contributions.
- **How are they related when combined?** This examines complementarity, substitution, redundancy, conflict and dependencies.
- **Does the configuration satisfy the accessibility criterion?** This assesses the complete combination against the specified conditions and predicate.

An answer to one question does not automatically resolve the others. In particular, complementarity is not proof of sufficiency, and a configuration that satisfies an accessibility criterion does not by itself demonstrate that it will be selected, executed or generate value.

### Recording combinations and what remains undetermined

For the analysis to be reviewable, it is useful to record the candidate transformation, system and configuration under consideration; the contributions attributed to each element; the proposed relationship between them and its justification; conditions of availability and integration; alternatives or substitutes; conflicts and shared dependencies; the accessibility criterion; and the evidence supporting or limiting the conclusion.

When complementarity is only plausible, it should be recorded as a hypothesis or an outstanding question, not as a demonstrated property of the configuration. If the joint effect is unknown, the appropriate conclusion is that the relationship has not been identified. The absence of evidence for complementarity does not demonstrate that the capabilities are independent or incompatible either.

The analysis of combinations makes it possible to understand more clearly how different contributions may participate in the accessibility of a transformation. It does not establish that a combination necessarily produces a new capability, a net improvement or value. The next section examines how changes in conditions may alter the assessment of the set of accessible transformations, while keeping these possibilities distinct from their effects on reachability and trajectories.

## 4.8 Changes in Conditions and the Reconfiguration of Possibilities

The conditions under which a transformation is assessed are not necessarily stable. The state of resources, the availability of capabilities, access to knowledge, relationships with other actors, applicable rules, operating conditions or the surrounding environment may change. The requirements and constraints that define what is admissible may also change. As a result, a transformation that did not meet an accessibility criterion in one configuration may meet it in another; conversely, a transformation that was previously accessible may cease to be so.

Determining whether the set of accessible transformations has been reconfigured requires more than observing that something has changed. We need to make explicit the system being examined, the candidate transformation, the accessibility criterion and the conditions under which each assessment is made. If these elements change simultaneously and are not distinguished, it may be impossible to determine what explains the observed difference.

### What may change in an accessibility assessment

A change in a condition may remove a limitation, introduce a new one, alter the contribution of a resource or change the compatibility among elements. It may also have no effect on the relevant criterion. We should not assume that every change in conditions necessarily changes accessibility.

A comparison may lead, for example, to four descriptive conclusions:

- **A transformation becomes accessible:** it did not meet the criterion in the earlier configuration but meets it in the new one.
- **A transformation ceases to be accessible:** it met the criterion in the earlier configuration but no longer meets it.
- **Accessibility is maintained:** the change in conditions does not alter the assessment against the criterion being considered.
- **The change cannot be determined:** the available information does not establish whether the transformation meets the criterion in one or both configurations.

These expressions describe the result of a particular comparison; they are not an exhaustive classification and do not imply that one condition is the sole cause of the difference. Several conditions may change at once, interact with one another or remain uncertain in their actual configuration.

### Comparing configurations without confusing change with explanation

A rigorous comparison should make at least the following explicit:

| Aspect | Analytical question |
|---|---|
| Time reference | Which moment or period corresponds to each configuration? |
| System and scope | Are the same system of interest and analytical boundary being retained? |
| Candidate transformation | Is the same transformation being assessed, described at the same level of specificity? |
| Criterion | Is the same accessibility criterion applied in both situations? |
| Conditions | Which conditions have changed and which have remained stable? |
| Combined configuration | How do the changes interact with the remaining resources, capabilities, dependencies and constraints? |
| Evidence | Which observations support each assessment, and what remains unknown? |

Keeping the criterion constant does not mean that all conditions must remain unchanged: the purpose is precisely to examine what happens when some of them change. It means avoiding an inadvertent change to the rule used to determine whether the transformation is available. If the criterion or the system scope itself changes, that modification must be identified and justified separately.

Nor should the result automatically be attributed to the most visible condition. A new tool may coincide with improved connectivity, a change in permissions, staff training or revised procedures. The comparison may show that accessibility differs between configurations without identifying which of these changes explains the difference. Causal attribution requires further analysis and appropriate evidence; it cannot be established merely by observing a temporal sequence.

![Two configurations are assessed using the same candidate and criterion. The comparison may show a gain, a loss, no change or an undetermined result, without attributing causality to concurrent changes.](../../../assets/diagrams/TV-DIA-088/source/changing-conditions-and-reassessment.en.svg)

*Figure 4.10. Changing conditions and reassessment.*

### Example: changes in the remote inspection of a pipe

Suppose that remotely inspecting a section of pipe requires obtaining images, transmitting them or making them available locally, analysing them and producing a report that meets a previously specified technical criterion.

In an initial configuration, the team has a suitable camera and trained personnel, but the available connectivity does not allow the images to be transferred within the required operating window. The remote inspection, as defined, therefore does not meet the accessibility criterion. Later, an alternative transmission channel is made available. If the other relevant conditions remain adequate and it is verified that the new channel allows the transfer to be completed within the specified window, the transformation may now be considered accessible under this new configuration.

However, merely installing the alternative channel is not enough to reach that conclusion. Coverage may be irregular, the volume of images may exceed available capacity, the procedure may not allow local storage, or personnel may not be authorised to use the channel. It is also possible that the alternative already existed and that the relevant change was a revision to the procedure or permissions. The assessment must address the effective configuration and the evidence, not simply the presence of a new technology.

The reverse change is also possible. An inspection that previously met the criterion may cease to do so if access to the pipe section is lost, an authorisation is withdrawn, an indispensable resource becomes unavailable or safety conditions change. However, losing a particular resource does not by itself demonstrate that the transformation has become inaccessible if a substitute or alternative procedure meets the same criterion.

### Reconfiguration of possibilities and what follows

A change in the set of accessible transformations changes what is available to the system under the conditions being examined. It does not determine which option will be chosen, whether anyone will attempt it, whether it will be executed or what outcome it will produce. Nor does it by itself demonstrate that a different trajectory has begun.

The relationship between accessible possibilities, choices, actual transitions and trajectories is examined in the next chapter. Similarly, making a new transformation accessible does not imply that it creates value: its significance depends on what is done with that possibility, the outcomes produced and how they are valued in the relevant context. These distinctions are developed in Chapter 6.

The analysis should therefore conclude at the level supported by the evidence: which transformations appear to have gained or lost accessibility, which retain their status and which cannot be assessed on a sufficiently sound basis. When concurrent changes prevent the contribution of a particular condition from being identified, that limitation must remain explicit. This is how we describe the reconfiguration of possibilities without turning an accessibility comparison into an unsupported claim about causality, trajectories or value.

## 4.9 Chapter Synthesis and Reflection Questions

Assessing whether a transformation is accessible requires examining the specific conditions under which it may be within a system's reach. It is not enough to describe a candidate transformation or identify resources and capabilities that appear relevant: we must determine how conditions, relationships and constraints affect the satisfaction of an explicit criterion.

Throughout this chapter, we have distinguished necessary, enabling and limiting conditions; examined the effective availability of resources and capabilities and the dependencies that may condition it; and considered the role of information, knowledge, organisational and institutional relations, interfaces, coordination and interdependence. We have also analysed constraints, bottlenecks, competing requirements and combinations of capabilities without assuming that the presence or combination of elements guarantees accessibility.

These dimensions are analytical perspectives, not a universal taxonomy or a checklist to be applied identically to every system. Their relevance depends on the transformation being examined, the accessibility criterion, the system configuration and the context. Conclusions should therefore make their scope explicit, together with the available evidence, assumptions and remaining uncertainties.

### A sequence for integrating the analysis

The following sequence may help organise a particular assessment. It is a teaching aid for structuring questions, not a universal recipe or a validated procedure. It may be necessary to revisit earlier steps when new dependencies emerge, the system boundary changes or the candidate transformation is reconsidered.

1. **Delimit the system:** specify the system, configuration and relevant context or boundary.
2. **Specify the transformation:** identify the candidate transformation to be assessed.
3. **Identify the conditions:** state the conditions and limits relevant to that transformation.
4. **Examine resources and capabilities:** identify the resources, capabilities and dependencies that may be involved.
5. **Examine information and knowledge:** specify what information is needed, what is available and how it can be interpreted and used.
6. **Analyse the social and organisational context:** identify the actors, responsibilities, agreements, authority and applicable rules.
7. **Analyse interactions and constraints:** examine interfaces, coordination, interdependencies, constraints and bottlenecks.
8. **Examine combinations and changes:** consider how capabilities interact and what may change when conditions are reconfigured.
9. **Evaluate and state limitations:** assess accessibility only against the specified predicate and available evidence, making assumptions and unidentified aspects explicit.

![Nine manuscript steps are grouped in three rows. A return arrow allows earlier steps to be revisited when assessing the limits of the analysis.](../../../assets/diagrams/TV-DIA-089/source/integrated-analytical-sequence.en.svg)

*Figure 4.11. Integrated analytical sequence.*

### Interpreting the assessment outcome

The conclusion should distinguish among three possible outcomes:

- **Accessibility identified:** the available conditions and evidence make it possible to determine that the candidate transformation's accessibility predicate is satisfied.
- **Inaccessibility identified:** the predicate is not satisfied under the specified configuration and conditions. This conclusion is limited to that scope; it does not demonstrate general impossibility under every configuration.
- **Accessibility not identified:** the available information or supporting basis is insufficient to determine whether the predicate is satisfied.

The third outcome is essential: insufficient evidence does not demonstrate impossibility. These outcomes describe the status of a particular assessment; they do not constitute a new ontological classification within TGCV.

Changes in conditions may lead to an expansion, contraction, reconfiguration or substitution within the accessible transformation space. A change in the number of transformations, by itself, does not necessarily describe which possibilities have been added, lost or replaced. Moreover, observing a difference between configurations does not automatically identify which change caused it.

Determining that a transformation is accessible does not demonstrate that it will be selected, attempted or executed, that a sequence exists to reach a particular state, or that a particular trajectory will occur. Nor does it demonstrate that the transformation will produce a valuable outcome or establish a causal relationship between a change in accessibility and value construction. These levels require independent analysis and evidence.

### Reflection questions

**A. Conditions and dependencies**

1. Which conditions are genuinely necessary for the transformation being considered?
2. Which factors appear enabling but are not individually sufficient?
3. Which dependencies cross the system boundary?
4. Which restrictions are effective constraints, and which are preferences or assumptions?

**B. Information and relationships**

5. What information is needed, and what is actually available?
6. Who can interpret and use that information?
7. Does an identified relationship also establish authority, agreement or coordination?
8. Which interfaces or interdependencies may affect the transformation?

**C. Combinations and changes**

9. Which capabilities need to be combined for the transformation to be admissible?
10. Are alternatives, substitutions or redundancies available?
11. Which conditions would need to change to alter the assessment?
12. Could reconfiguration introduce new dependencies or constraints?

**D. Evidence and limits**

13. What evidence supports the accessibility assessment?
14. What is assumed, and what remains unidentified?
15. What additional information could change the conclusion?
16. Are accessibility, reachability, trajectory realisation and value construction being kept distinct?

The analysis of conditions helps establish under what circumstances a candidate transformation may satisfy its accessibility predicate. However, identifying an accessible transformation does not demonstrate that a sequence exists to reach a particular state, that such a sequence will be executed, or that it will produce a valuable outcome.

The next chapter addresses the subsequent analytical level: accessible possibilities, choices, actual transitions, reachability and trajectories. The dynamic relationship among these elements must be developed with its conditions and limits explicit, without turning it into a universal empirical claim. The subsequent connection to outcomes and value requires independent evaluation.

## Application Exercise

### Assessing a reconfiguration of possibilities

A company carries out remote inspections of pipelines. In the initial configuration, it has a suitable camera and trained personnel, but connectivity does not allow images to be transferred within the specified operating window. The organisation subsequently installs an alternative transmission channel. During the same period, it revises the inspection procedure and updates access authorisations.

![In the initial configuration, the camera and staff are available, but the link does not allow images to be transferred in time. A second panel shows the channel installed, procedure revised and authorisations updated in the same period.](../../../assets/diagrams/TV-DIA-090/source/remote-inspection-scenario.en.svg)

*Figure 4.12. Remote inspection scenario.*

Prepare a structured assessment sheet covering:

1. **System and candidate transformation:** delimit the system and the configurations being compared, identify the specific transformation and state the criterion it must meet to be considered accessible.
2. **Conditions:** distinguish the necessary, enabling and limiting conditions for that transformation, and justify each attribution.
3. **Resources, capabilities and dependencies:** identify the required contributions, their effective availability, relevant dependencies and possible alternatives or substitutes.
4. **Information and knowledge:** specify what information is needed, who must have access to it, its availability, quality and interpretability, and the uncertainties that remain.
5. **Actors and relationships:** identify relevant actors, functions, responsibilities, authority, authorisations, agreements, rules and interfaces, as well as coordination requirements.
6. **Constraints and combinations:** examine constraints, possible bottlenecks, competing requirements and combinations of capabilities; distinguish complementarity, substitution, redundancy and conflict where there is a basis for doing so.
7. **Comparison of configurations:** determine which conditions change and which remain stable, assess the accessibility predicate in each configuration, and identify the evidence required and the aspects that must not be assumed.
8. **Conclusion and limitations:** state, for each configuration, whether accessibility is identified, the predicate is not satisfied under the specified conditions, or accessibility cannot be identified. If the comparison shows a difference, consider alternative explanations and explain why temporal sequence alone is insufficient to attribute causality to the installation of the channel, the procedure revision or the updated authorisations.

**Expected output:** a reasoned accessibility-assessment sheet making the conditions, assumptions, available evidence, uncertainties and limits of the conclusion explicit. The case is fictional and does not constitute industrial evidence. The exercise is a learning activity, not a validated TGCV procedure or a substitute for VALUE.

### Reasoned answer guidance

The following is one possible assessment sheet. Compare your reasoning with it after completing the exercise.

1. **System and criterion.** Delimit the inspection process from image acquisition to receipt of usable images within the operating window. The candidate transformation is performing that remote inspection under the stipulated requirements; processing images later would be a different candidate if the criterion changes.
2. **Conditions.** Timely transfer is necessary for the chosen criterion. The camera and trained personnel are enabling contributions whose sufficiency has not been established. Initial connectivity is limiting. The alternative channel may remove that limitation, but installation does not demonstrate timely operation.
3. **Resources and dependencies.** Identify the camera, personnel, power supply, transmission and receiving facilities. Check availability, compatibility and effective capacity. The alternative channel could substitute for the initial link if it meets the same requirements; that equivalence is not assumed.
4. **Information.** Adequate image quality, identification and timing data, receipt requirements and transfer records are needed. The staff responsible for analysis must be able to access and interpret them. The scenario does not establish the new channel's quality, integrity or latency.
5. **Actors and relationships.** Identify inspection, communications, analysis and access-authorisation roles. Verify who may authorise, operate and receive information, and how these roles are coordinated. Updated authorisations do not by themselves establish that all permissions are sufficient or effective.
6. **Constraints and combinations.** The operating window is a stipulated requirement; initial connectivity is a bottleneck for timely transfer. Camera, transmission and reception are complementary contributions. The channels could substitute for each other or provide redundancy if their operation is verified; possible capacity or security conflicts require further evidence.
7. **Comparison.** The initial configuration does not satisfy the timely-transfer criterion. The channel, procedure and authorisations change in the later configuration; continued satisfaction of other conditions is not established. Use transfer tests, records, procedure review and effective authorisations to check whether the combined conditions are sufficient.
8. **Conclusion.** The candidate is initially inaccessible under the stipulated criterion; its accessibility in the later configuration is undetermined on the available evidence. If all sufficient conditions are verified, it can be identified as accessible. Even then, the comparison would not isolate the causal effect of the channel from the procedure and authorisations. It does not establish execution, diagnosis, repair or value.

This guidance illustrates reasoning conditional on the scenario, not an industrial assessment or validated procedure.

### Learning self-assessment

Check whether you can justify each statement without consulting the answer guidance:

1. I justify the roles of necessary, enabling and limiting conditions.
2. I distinguish existence from effective availability of resources and capabilities, and identify dependencies.
3. I identify required, available and interpretable information and its uncertainties.
4. I analyse actors, responsibilities, authority and institutional conditions.
5. I distinguish interfaces, coordination and interdependence.
6. I identify constraints, bottlenecks and competing requirements without confusing them with preferences or assumptions.
7. I justify complementarity, substitution or conflict without presuming accessibility.
8. I compare configurations and distinguish accessibility, realisation, trajectory, value and causal attribution.

If any criterion is not met, revisit the relevant section and revise your reasoning.

## References

- [Hirshorn, S. R., Voss, L. D., & Bromley, L. K. (2016). *NASA Systems Engineering Handbook*.](../back-matter/bm-06-references-and-further-reading.md#tv-ref-009)
- [International Organization for Standardization & International Electrotechnical Commission (2008). *ISO/IEC 25012:2008 — Data quality model*.](../back-matter/bm-06-references-and-further-reading.md#tv-ref-010)
- [Hillman, A. J., Withers, M. C., & Collins, B. J. (2009). “Resource Dependence Theory: A Review”.](../back-matter/bm-06-references-and-further-reading.md#tv-ref-011)
- [Ennen, E., & Richter, A. (2010). “The Whole Is More Than the Sum of Its Parts—Or Is It? A Review of the Empirical Literature on Complementarities in Organizations”.](../back-matter/bm-06-references-and-further-reading.md#tv-ref-012)
- [Barringer, B. R., & Harrison, J. S. (2000). “Walking a Tightrope: Creating Value Through Interorganizational Relationships”.](../back-matter/bm-06-references-and-further-reading.md#tv-ref-013)
- [Scott, W. R. (2014). *Institutions and Organizations: Ideas, Interests, and Identities*.](../back-matter/bm-06-references-and-further-reading.md#tv-ref-014)
- [Ostrom, E. (2005). *Understanding Institutional Diversity*.](../back-matter/bm-06-references-and-further-reading.md#tv-ref-015)
- [Fox, M., & Long, D. (2003). “PDDL2.1: An Extension to PDDL for Expressing Temporal Planning Domains”.](../back-matter/bm-06-references-and-further-reading.md#tv-ref-016)
