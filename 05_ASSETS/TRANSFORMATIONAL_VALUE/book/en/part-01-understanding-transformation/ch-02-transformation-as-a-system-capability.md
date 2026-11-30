---
content_id: TV-CH-02
language_pair_id: TV-CH-02
title: "Transformation as a System Capability"
language: en
content_type: chapter
status: draft
version: 0.1
created: 2026-11-30
updated: 2026-11-30
authors: []
reviewers: []
summary: "Distinguishes change, action, operation and transformation as a foundation for understanding the changes a system can perform."
part: TV-P1
chapter: TV-CH-02
parent_id: TV-P1-OV
tags:
  - systems-engineering
  - system-transformation
concepts:
  - TV-TERM-007
  - TV-TERM-008
prerequisites:
  - TV-CH-01
related: []
references:
  - TV-REF-007
  - TV-REF-008
  - TV-REF-009
epistemic_status:
  - established_external_knowledge
  - analytical_definition
source_assets:
  - 05_ASSETS/TRANSFORMATIONAL_VALUE/TRANSFORMATIONAL_VALUE_DETAILED_TOC_v0.1.md
  - 05_ASSETS/TRANSFORMATIONAL_VALUE/TRANSFORMATIONAL_VALUE_CONTENT_MODEL_EDITORIAL_WORKFLOW_v0.1.md
---

# Transformation as a System Capability

A system is understood not only through the elements of which it is composed or the service it provides. It also matters what it can do, how it carries out its operations and how it can modify its own configuration or condition. Reasoning about these possibilities requires distinguishing four ideas that everyday language sometimes treats as interchangeable: change, action, operation and transformation.

This distinction is not intended to impose universal terminology on every discipline. It is an analytical aid for describing more precisely what happens in a system and which aspects of that behaviour depend on its capability.

## 2.1 Change, action, operation and transformation

### Change: a difference between situations

In its broadest sense, change occurs when a property, condition, relationship or configuration differs between two moments or situations being compared. Change may affect the system itself, one of its elements or the environment in which it operates.

Not every change is produced by an action of the system. It may result from an external disturbance, evolving environmental conditions, wear, a variation in demand or the interaction of several factors. Nor must every change be relevant to the question guiding the analysis: relevance depends on what is observed, over what period and for what purpose.

For example, if water demand increases in one area of a supply network, that increase is a change in a contextual condition. If pressure at a point in the network subsequently falls, we also observe a change in system behaviour. Describing these differences does not yet explain what action was taken or whether the system changed its configuration.

### Action: something an actor or element does

An action is something performed by an actor or an element: opening a valve, activating a pump, issuing a control command, inspecting a pipeline or reporting an incident. Actions may be deliberate or part of an automated response; they may be performed individually or coordinated with others.

An action does not by itself imply that the system has undergone a transformation. It may not be executed, may fail to produce the expected effect or may simply maintain an existing condition. It may also contribute to a change without being its sole cause. It is therefore useful to identify who or what performs the action, what it acts upon and under which conditions.

In the supply network, a controller may issue a command to change a valve opening. The command is a control action. To establish what happened next, we need to observe whether the command was executed, what response it produced and how the network's operation was affected.

### Operation: organised system activity

An operation is an organised activity through which a system performs a function or provides a service. It may integrate numerous actions, resources, elements and relationships that must be coordinated under specified conditions.

In a supply network, water abstraction, treatment, storage, pumping, pressure regulation and distribution form part of the operations that enable the service to be provided. Some operations produce changes of state; others maintain conditions within required limits. Continuity of service therefore does not require the system to change its configuration constantly.

An operation should not be confused with an isolated action either. A valve-opening command may be an action; the coordinated regulation of flows and pressures is part of a broader operation. The boundary between these levels depends on the purpose and level of analysis, so the description should make clear what is being treated as an action and what organised activity is under examination.

### Transformation: an identifiable modification of a condition or configuration

In this chapter, *transformation* refers to an identifiable modification of the condition, state or configuration of a system, one of its elements or a relevant relationship between them. A transformation is described by comparing a starting situation with a resulting one and specifying what has been modified.

This formulation is deliberately general. It does not assume that every transformation is profound, permanent, beneficial or planned. A transformation may be temporary or lasting, deliberate or unintended, local or extended across several components. Nor does it necessarily mean that the system has improved, innovated or created value.

In the supply network, changing the valve configuration to divert part of the flow along an alternative route may constitute a transformation of the operating configuration. The change may result from a control decision, a failure or an unforeseen condition. Describing it requires more than mentioning the command issued: the previous configuration, the modification that actually took place and the resulting configuration must be identified.

### How the four concepts relate

The four concepts support different questions:

| Concept | Main question | Supply-network example |
|---|---|---|
| Change | What difference can be observed between two situations? | Demand increases or pressure falls |
| Action | What does an actor or element do? | The controller commands a valve adjustment |
| Operation | What organised activity does the system perform? | The network regulates and distributes flow |
| Transformation | Which condition or configuration has been modified? | Flow is redirected along an alternative route |

They do not form a mandatory sequence. A change may occur without an action by the system; an action may fail to produce a transformation; an operation may maintain the system in stable conditions; and a transformation may result from several coordinated actions or external factors. Sometimes the same situation can legitimately be described using more than one of these concepts, provided that the aspect being analysed is made explicit.

The distinction also helps prevent premature inference. Observing a difference does not establish what caused it. Recording an action does not prove that it was executed correctly. Describing an operation does not by itself identify every modification it produced. And establishing that a transformation occurred does not, without additional criteria and evidence, justify concluding that the result is better or valuable.

### Application: describe before explaining

When examining a change in a familiar system, it can be useful to separate the description into four questions:

1. **Observed difference:** which property, condition, relationship or configuration differs from the situation used for comparison?
2. **Relevant actions:** which actors or elements did something that may be related to that difference?
3. **System operation:** what organised activity was the system performing, and how were its components coordinated?
4. **Identified transformation:** which condition or configuration actually changed, in which part of the system and over what period?

There may not be enough information to answer every question. In that case, identify what has been observed, what is known about the actions and operations, and which causal relationship remains undetermined. The description should distinguish available facts from proposed explanations.

### Key idea

Change, action, operation and transformation are not interchangeable terms. Distinguishing them makes it possible to describe what happens, what the system does and what modification has occurred without confusing observation, activity and outcome. This precision prepares the analysis of states and the transitions between them, addressed in the next section.

## References

- International Council on Systems Engineering (INCOSE). (2023). *Systems Engineering Handbook: A Guide for System Life Cycle Processes and Activities* (5th ed.). John Wiley & Sons. TV-REF-008.
- Hirshorn, S. R., Voss, L. D., & Bromley, L. K. (2016). *NASA Systems Engineering Handbook* (NASA/SP-2016-6105 Rev 2). National Aeronautics and Space Administration. TV-REF-009.
- Meadows, D. H. (2008). *Thinking in Systems: A Primer*. Chelsea Green Publishing. TV-REF-007.

These references provide general foundations in systems thinking and systems engineering. The editorial distinction presented in this section is formulated for the book's teaching purposes and is not attributed as a verbatim definition from those publications.

## 2.2 States and transitions

### Describing a system through states

To understand how a system changes, it is useful to describe its situation at a particular moment or over a defined interval. In this chapter, a *state* is such a description, constructed from the properties, conditions, relationships and configurations that are relevant to the analysis.

A state is not a complete representation of everything that exists in the system. It is an explicit selection of aspects that helps answer a question. In a water-supply network, for example, it may be useful to describe which reservoirs are operating, which pumps are available, how particular valves are configured, what flows are present and what pressure levels are observed. A different problem may require other properties, such as water quality, energy consumption or maintenance condition.

A state description therefore depends on the purpose, the system boundary and the level of detail selected. Two descriptions may be compatible even if they do not include exactly the same variables, provided that they state what they cover and do not conceal differences that matter to the question being examined.

### From one state to another: the transition

A *transition* is the passage from a situation described as one state to another situation described using comparable criteria. It expresses that one or more properties, relationships or configurations have changed between an initial situation and a subsequent one.

In the supply network, an initial state might describe a main route in service, a valve in the open position and a particular pressure pattern. Following an incident in a pipeline, the network may move to a situation in which that route is isolated and flow is distributed through an alternative route. Comparing the two states makes it possible to identify what changed in the configuration and operating conditions.

A transition describes the relationship between the situations being compared; it does not automatically explain why the transition occurred. Explaining it requires investigating the actions, operations, mechanisms and conditions involved. Temporal sequence alone does not establish causality.

### States, observations and models

It is important to distinguish the state of a system from the information available about it. The state refers to the system's situation according to the adopted description; an observation is a datum, signal, record or account used to learn about some aspect of that situation. Observations may be incomplete, indirect, delayed or uncertain.

For example, a sensor may record pressure below the expected level. That reading provides evidence about one property of the network's state, but it does not by itself describe the complete state or identify the cause of the observed pressure. It may need to be checked against other sensors, operating records, inspections or demand information.

Accordingly, an unknown state must not be confused with a state in which a property has a value of zero. If a reliable measurement of a reservoir's level is unavailable, the appropriate conclusion is that the value is undetermined, not that the reservoir is empty. The quality and coverage of information constrain what can be asserted about states and transitions.

### Time scale and level of description

Transitions can be described over different time scales. Some occur abruptly, such as the closure of a valve after a pipe rupture is detected. Others develop gradually, such as the progressive reduction in reservoir level or the deterioration of a pipeline. Some changes become apparent only when longer periods are compared.

The observation interval affects what is identified as a state and a transition. If a network is observed every few seconds, brief pressure variations and control responses may be distinguished. If states are compared at the beginning and end of a working day, many intermediate variations may be summarised in an aggregated description. No single scale is universally correct: it must be appropriate to the phenomenon and the question.

The level of the system being considered also matters. A transition in one component—for example, a change in valve position—may not appreciably alter the overall state of the service. By contrast, several local transitions combined may change the configuration of an entire network zone. The description should specify whether it concerns an element, a subsystem or the system of interest as a whole.

### A transition may have different triggers

A transition may be associated with a deliberate action, a routine operation, an external disturbance or the interaction of several factors. It may or may not have been anticipated, and its effects may only partly match expectations.

In the supply network, moving to an alternative configuration may result from an operational decision planned to enable maintenance. It may also be an automatic response to a pressure drop or an unintended consequence of a failure. In all three cases, states are compared and a transition is identified, but the explanation of how it occurred will differ.

A system may also undergo several simultaneous or linked transitions. While one valve changes position, a pump may alter its operating regime and a reservoir level may continue to fall. Analysing such situations requires distinguishing the relevant transitions without assuming a single cause or a simple sequence.

### Representing a comparison of states

A useful comparison should indicate at least which system or part is being described, which properties are considered, when each description applies and which differences have been identified. The following table illustrates a simplified comparison of the supply network:

| Observed aspect | Initial state | Subsequent state |
|---|---|---|
| Main route | In service | Isolated following an incident |
| Alternative route | Available, not carrying the flow under consideration | In service |
| Valve configuration | Normal configuration | Reconfigured |
| Flow distribution | Main route | Alternative route |
| Pressure in the affected area | Within the observed operating range | Recovering after reconfiguration |

The table is not a hydraulic model and does not demonstrate that reconfiguration was sufficient to restore the service. It is an illustrative representation that makes some differences between two situations explicit. Evaluating actual performance would require appropriate data, operating criteria and a more complete description of network conditions.

### Key idea

A state is a selective, situated description of a system's condition; a transition expresses the passage between two comparable states. Distinguishing these concepts makes it possible to describe what changed without confusing observation with causal explanation. The next section uses this foundation to specify more precisely the initial conditions, the operation and the resulting state of a transformation.
