# Chapter 4 — Conditions, Relations and Constraints

> **Editorial status:** initial working draft. This document contains only the learning objectives and introduction. It is not a complete chapter and has not been approved for publication.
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

To analyse whether a candidate transformation is within a system's reach, we first need to specify which conditions matter for that transformation and for the configuration and context being considered. It is not enough to list factors in the environment: we need to explain the role each one plays in the assessment.

As an analytical distinction, we can examine three roles:

- **A necessary condition** must be satisfied for the transformation to be admissible under the specified conditions and assumptions. If it is not satisfied, the accessibility predicate defined for that case is not met.
- **An enabling condition** contributes to making the transformation admissible. Its presence may facilitate or make it possible to satisfy other conditions, but it does not by itself demonstrate that the transformation is accessible.
- **A limiting condition** restricts the circumstances, configurations or alternatives under which the transformation may be admissible. It may reduce the set of transformations considered or delimit when a particular transformation is within the system's reach.

These roles do not constitute a universal, mutually exclusive classification. The same condition may play different roles depending on the system, transformation and context. Permission, for example, may be necessary for an inspection in a particular facility, while in another context it may be an enabling condition or may not be relevant. Similarly, a time limit may exclude a transformation that requires more time than is available without necessarily excluding other ways of carrying out the task.

The TGCV formulation locates accessibility in relation to the system's state or configuration and the specified conditions and limits: (T_{acc}=F(S,C,L)). Assessing a candidate transformation also requires an explicit predicate for the case under consideration, such as (P_\tau(S,C,L)). This formulation helps keep the question bounded: it is not whether a transformation would be desirable in the abstract, but whether it satisfies the accessibility criteria defined for that system and those conditions. [TGCV Core, §2]

This distinction also prevents accessibility from being confused with selection or execution. A condition may be necessary for a transformation to be admissible, but satisfying it does not imply that anyone will select or execute the transformation. Conversely, the fact that a transformation has been executed does not justify retrospectively reconstructing a universal list of necessary conditions: the assessment must specify the system, context, transformation and criteria applied.

**Illustrative example.** Imagine that a team must inspect a specific section of pipe using a remote device. For the configuration being examined, permission to enter the facility might be a necessary condition; having a compatible device and qualified personnel might help enable the transformation; and a two-hour operating window might limit the alternatives if the procedure requires more time. These labels depend on the assumptions of the example: if the procedure, system or context changes, the role of each condition may also change.

The *NASA Systems Engineering Handbook* provides an example of analysing project expectations and bounds that includes resources, time, performance objectives, operational constraints and organisational needs (§4.1.1.2.2, pp. 55–56). It is a systems-engineering practice reference that helps contextualise the analysis; it does not establish TGCV's distinction or a universal taxonomy of conditions. [TV-REF-009]

When assessing a transformation, it is therefore useful to record not only the condition identified, but also why it is considered necessary, enabling or limiting, for which configuration and under which assumptions. If the available evidence does not allow us to determine its role, the appropriate conclusion may be that accessibility has not been identified, rather than that the transformation is impossible.


## 4.2 Resources, capabilities and dependencies

A transformation may require elements, aptitudes and contributions that are not concentrated in a single component of the system. To assess its accessibility, we need to examine how resources, capabilities and dependencies are involved, without treating them as interchangeable concepts.

A **resource** is an element that may be available or potentially mobilised for an activity or transformation: for example, equipment, materials, time, energy, information, facilities or services. Identifying a resource does not demonstrate that it can be used in the particular case. It may physically exist and yet be inaccessible, located elsewhere, inoperative or impossible to mobilise within the relevant temporal and organisational conditions.

A **capability** expresses the aptitude of a system—or of one of its components, where the analysis defines that boundary—to perform a class of transformation or activity. It should not be inferred automatically from the possession of resources. Equipment may be available without the system having the configuration, personnel, knowledge or operating conditions required to use it for the transformation being examined. Likewise, naming a capability does not demonstrate that it is sufficient to satisfy all the requirements of a particular transformation. The book's terminology distinguishes system capability from resources and observed performance; here we apply that distinction to the accessibility analysis. [TV-TERM-007]

By **effective availability**, this analysis means that the relevant resource or capability can actually be used in the specified configuration and context. It is not enough for it to exist or appear in an inventory: access, allocation, operational condition, compatibility and timing must also be considered. This expression describes a contextual assessment, not a new universal property or a guarantee of execution.

A **dependency** indicates that a transformation, or one of the capabilities it requires, relies on another element, function, actor, service or system. It may be internal or cross the boundary of the system under consideration. Identifying it prompts questions about what is required from that internal or external element, under what conditions its contribution can be obtained, and what alternatives may exist. A dependency, however, is not automatically a necessary condition and does not by itself mean that the transformation is blocked: its role depends on the configuration, the transformation and whether the dependency can be substituted, avoided or satisfied in another way. [TV-TERM-008]

These distinctions help separate four questions that are often conflated:

1. Does the resource or capability exist?
2. Is it effectively available to the system in the context being considered?
3. Is it relevant and sufficient for the candidate transformation, or must it be combined with other elements?
4. Does its availability depend on other components, actors or systems and, if so, under what conditions?

**Illustrative example.** In a remote inspection of a specific section of pipe, the inspection device may exist and be physically available but not be calibrated for the pipe's diameter or conditions. The team may have general experience but lack the specific qualification required to operate that device. The capability for remote inspection will therefore depend on the combined configuration: a compatible and operational device, qualified personnel, a suitable procedure and the ability to transfer images to the analysis platform. The latter may depend on a communications service or an external provider. The presence of each resource separately does not demonstrate that the system, in its current configuration, can perform the transformation.

The *NASA Systems Engineering Handbook* recommends identifying external and enabling systems, as well as the physical and functional interfaces relevant to the system of interest (§4.1.2, pp. 62–63). Its treatment of requirements definition and decomposition (§4.2.1, pp. 63–72) provides further context for examining how functions and conditions are distributed across system elements. These references support systems-engineering practices; they do not establish a universal ontology of resources or dependencies, nor do they demonstrate that every dependency is necessary or sufficient. [TV-REF-009]

The conclusion of the analysis should be proportionate to what is known. A dependency may be identified while its availability remains unconfirmed; in that case, accessibility may remain unidentified. It may also be concluded that a particular configuration does not satisfy a specified condition, without generalising that conclusion to other configurations or alternatives. Acquiring a resource, adding a capability or resolving a dependency could modify accessibility conditions, but none of these actions alone guarantees a change in (T_{acc}): the effect must be assessed for the relevant transformation and configuration.

