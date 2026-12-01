# Chapter 4 — Conditions, Relations and Constraints

> **Editorial status:** working draft. Includes learning objectives, introduction and sections 4.1–4.2. The chapter remains incomplete and has not been approved for publication.
>
> **Content ID:** TV-CH-04  
> **Language version:** English  
> **Coordinated version:** Spanish — `book/es/part-01-understanding-transformation/ch-04-condiciones-relaciones-y-restricciones.md`

## Learning objectives

By the end of this chapter, readers should be able to:

1. **Distinguish** necessary, enabling and limiting conditions for a candidate transformation, recognising that their roles depend on the system, transformation and context being considered.
2. **Analyse** how resources, capabilities and dependencies may condition a transformation's accessibility, without confusing their existence with their effective availability.
3. **Recognise** the role of information and knowledge, distinguishing the information that is needed, the information that is available, and the information that can be properly interpreted and used.
4. **Examine** how actors, responsibilities, organisational relationships and institutional conditions may enable or constrain transformations.
5. **Differentiate** interfaces, coordination and interdependence, identifying how they may affect interactions between elements of a system.
6. **Identify** constraints, bottlenecks and competing requirements, distinguishing actual limitations from preferences, assumptions and situations of uncertainty.
7. **Analyse** how different capabilities may be combined, complement one another, substitute for one another or come into conflict, without assuming that their combination guarantees accessibility.
8. **Explain** how changes in conditions may reconfigure accessible transformations, distinguishing such reconfiguration from the realisation of transformations, trajectories and value construction.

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

The TGCV formulation locates the analysis in relation to the system's state or configuration and the specified conditions and limits: (T_{acc}=F(S,C,L)). For a candidate transformation, the criterion must be expressed through a predicate defined for the case, such as (P_\tau(S,C,L)). The formulation does not itself provide a list of conditions. It requires us to make explicit which conditions are considered relevant, how they relate to the criterion and under which assumptions they are assessed. [TGCV Core, §2]

### Applying the distinctions without creating a taxonomy

Consider a team that must remotely inspect a particular section of pipe. For the selected procedure, authorisation to access the facility might be necessary; having a compatible device might contribute to enabling the inspection; and a two-hour operating window might limit the admissible procedures. These attributions are not universal properties of those elements. They depend, among other things, on the procedure, the technical configuration and the applicable access rules.

The analysis should make the reasoning explicit. For example:

| Case element | Analytical question | What needs to be justified |
|---|---|---|
| Access authorisation | Does its absence prevent the criterion from being met for the selected procedure? | Why no authorised alternative route exists within the defined scope. |
| Compatible device | What contribution does it make, and what other conditions does it require? | Compatibility, operational readiness and additional necessary contributions; its mere presence is not enough. |
| Operating window | Which procedures or configurations does it restrict? | Required duration and which alternatives are excluded or remain available. |

The table does not resolve the case by itself. It makes the claims that need to be examined visible and prevents a label from replacing justification. If the procedure or configuration changes, the role of each condition must be reassessed.

The *NASA Systems Engineering Handbook* provides systems-engineering context for analysing project expectations and bounds, including resources, time, performance objectives, operational constraints and organisational needs (§4.1.1.2.2, pp. 55–56). This reference supports the practice of making and managing bounds explicit in an engineering context; it does not establish TGCV's distinctions or a universal classification of conditions. [TV-REF-009]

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

**Resources** and **effective availability** were introduced in [Section 1.4, “Actors, capabilities, resources and dependencies”](../../../05_ASSETS/TRANSFORMATIONAL_VALUE/book/en/part-01-understanding-transformation/ch-01-thinking-in-systems.md) and revisited from the perspective of accessibility in [Section 3.4, “Capability, resources, knowledge and operational readiness”](../../../05_ASSETS/TRANSFORMATIONAL_VALUE/book/en/part-01-understanding-transformation/ch-03-space-of-accessible-transformations.md). Their explanations are not repeated here. **System capability** and **dependency** also have [dedicated glossary entries](../../../05_ASSETS/TRANSFORMATIONAL_VALUE/glossary/en/system-capability.md) and [glossary entries](../../../05_ASSETS/TRANSFORMATIONAL_VALUE/glossary/en/dependency.md), respectively; their first explanations in the book are likewise in Section 1.4.

This section uses those concepts to examine a more specific question: what contribution each resource, capability or dependency makes to the transformation under consideration, under what conditions it can be mobilised, and what evidence establishes its availability. The assessment may consider access, allocation, condition, compatibility, timing and conditions of use. These are analytical dimensions for the case, not a new definition or a universal scale.

### From existence to an available contribution

Several questions that are often taken for granted need to be kept separate:

- **Existence or possession:** the element is present, belongs to the system or can be identified in its inventory.
- **Access and allocation:** the system can obtain it for the transformation being examined, at the relevant place and time.
- **Condition and compatibility:** it is operational and compatible with the configuration, environment and procedure under consideration.
- **Opportunity for use:** it can be mobilised within the applicable time window and organisational conditions.
- **Sufficient contribution in combination:** together with the other necessary contributions, it enables the accessibility criterion defined for the transformation to be met.

These checks are not a universal scale and do not guarantee that the transformation will be executed. They help establish what is known about each element's contribution and what remains to be verified.

Capability must be analysed in relation to the system and the boundary selected for the analysis. A capability attributed to one component cannot automatically be transferred to the system as a whole: we must establish which other functions, resources and conditions allow that aptitude to contribute to the transformation. Similarly, the fact that the system has performed similar activities before does not demonstrate, without examining the current configuration and conditions, that the capability is available in the present case. The canonical definition of [system capability](../../../05_ASSETS/TRANSFORMATIONAL_VALUE/glossary/en/system-capability.md) remains in the glossary; the concern here is how its contribution is substantiated and brought together in an accessibility assessment.

### Analysing dependencies

Dependency analysis begins by identifying what contribution is required and where it resides. A dependency may remain within the boundary of the system under consideration or cross it—for example, when a supplier, shared infrastructure, external authority or communications service is involved.

For each dependency, consider:

1. **Object of the dependency:** which element, function, service, decision or contribution is required.
2. **Relation to the transformation:** which part of the procedure or which capability relies on that contribution.
3. **Conditions of availability:** who can provide it, with what authorisation, capacity, lead time and operating conditions.
4. **Consequence of its absence:** which part of the accessibility criterion would no longer be satisfied if it were unavailable.
5. **Alternatives:** whether it can be substituted, avoided or provided through another configuration or procedure.

The canonical definition of [dependency](../../../05_ASSETS/TRANSFORMATIONAL_VALUE/glossary/en/dependency.md) remains in the glossary; the analysis here concerns its role in the particular case. A dependency is not necessarily a blockage or a necessary condition in every case. Its indispensable character can be justified only after examining the alternatives within the declared scope. Nor is it enough to draw a connection between two components: we must specify what is exchanged or contributed, under what conditions and why that contribution matters to the transformation.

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

The *NASA Systems Engineering Handbook* recommends identifying external and enabling systems, as well as the physical and functional interfaces relevant to the system of interest (§4.1.2, pp. 62–63). Its treatment of systems integration provides further context for examining how contributions from different elements are coordinated and integrated (§6.3, pp. 156–159). These practices support the identification and management of contributions and interfaces; they do not establish a universal ontology of resources or dependencies, nor demonstrate that every dependency is indispensable. [TV-REF-009]

### Drawing conclusions within the evidence available

The result should state which contributions are confirmed, which are unavailable, which have not been verified and which alternatives have been examined. If a relevant contribution is unconfirmed, accessibility may remain unidentified; a lack of information must not be turned into a claim of impossibility. If a configuration does not satisfy the criterion, the conclusion must remain limited to that configuration and the declared conditions.

The Core recognises resource acquisition and organisational change among the possible mechanisms or occasions of system transition, without treating them as unique mechanisms or guarantees of changed accessibility. [TGCV Core, §5] Acquiring a resource, adding a capability or changing a dependency may alter the conditions under which a transformation is assessed. However, none of these actions alone guarantees a change in the set of accessible transformations: the criterion must be reassessed for the new configuration. Nor can they establish that the transformation will be selected, executed or produce a particular outcome.

This analysis prepares the way for the following sections: the information and knowledge needed to assess and use these contributions (4.3), relations among actors and organisations (4.4), and interfaces, coordination and interdependence (4.5).
