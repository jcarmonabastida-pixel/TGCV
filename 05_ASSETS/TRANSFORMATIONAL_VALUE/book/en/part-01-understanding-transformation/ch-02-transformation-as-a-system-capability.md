---
content_id: TV-CH-02
language_pair_id: TV-CH-02
title: "Transformation as a System Capability"
language: en
content_type: chapter
status: approved
version: 0.6
created: 2026-11-30
updated: 2026-12-11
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
  - TV-TERM-017
  - TV-TERM-018
  - TV-TERM-019
  - TV-TERM-020
  - TV-TERM-021
  - TV-TERM-022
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

# Transformation as a [system capability](../../../glossary/en/system-capability.md)

## Learning objectives

By the end of this chapter, you should be able to:

1. Distinguish change, action, operation and transformation, explaining what each concept describes.
2. Describe states and transitions with an explicit scope, relevant properties and time scale.
3. Represent a transformation through its initial conditions, modification, operations, resulting state and evidence.
4. Analyse a system's capability to transform by identifying resources, competencies, relationships, mechanisms, dependencies and conditions.
5. Separate possibility, planning, attempt, execution and outcome confirmation, as well as intention, anticipation, desirability and emergence.

A system is understood not only through the elements of which it is composed or the service it provides. It also matters what it can do, how it carries out its operations and how it can modify its own configuration or condition. Reasoning about these possibilities requires distinguishing four ideas that everyday language sometimes treats as interchangeable: [change](../../../glossary/en/change.md), [action](../../../glossary/en/action.md), [operation](../../../glossary/en/operation.md) and [transformation](../../../glossary/en/transformation.md).

This distinction is not intended to impose universal terminology on every discipline. It is an analytical aid for describing more precisely what happens in a system and which aspects of that behaviour depend on its capability.

## 2.1 Change, action, operation and transformation

### Change: a difference between situations


> **Change**
>
> A difference between two comparable moments or situations in a property, condition, relationship or configuration of the system, one of its elements or its environment.

In its broadest sense, change occurs when a property, condition, relationship or configuration differs between two moments or situations being compared. Change may affect the system itself, one of its elements or the environment in which it operates.

Not every change is produced by an action of the system. It may result from an external disturbance, evolving environmental conditions, wear, a variation in demand or the interaction of several factors. Nor must every change be relevant to the question guiding the analysis: relevance depends on what is observed, over what period and for what purpose.

For example, if water demand increases in one area of a supply network, that increase is a change in a contextual condition. If pressure at a point in the network subsequently falls, we also observe a change in system behaviour. Describing these differences does not yet explain what action was taken or whether the system changed its configuration.

### Action: something an actor or element does


> **Action**
>
> An activity performed by an actor or element, deliberately or as part of an automated response. It describes what that actor or element does, but does not by itself demonstrate that a change or transformation of the system has occurred.

An action is something performed by an actor or an element: opening a valve, activating a pump, issuing a control command, inspecting a pipeline or reporting an incident. Actions may be deliberate or part of an automated response; they may be performed individually or coordinated with others.

An action does not by itself imply that the system has undergone a transformation. It may not be executed, may fail to produce the expected effect or may simply maintain an existing condition. It may also contribute to a change without being its sole cause. It is therefore useful to identify who or what performs the action, what it acts upon and under which conditions.

In the supply network, a controller may issue a command to change a valve opening. The command is a control action. To establish what happened next, we need to observe whether the command was executed, what response it produced and how the network's operation was affected.

### Operation: organised system activity


> **Operation**
>
> An organised activity through which a system performs a function or provides a service, integrating actions, resources, elements and relationships coordinated under specified conditions.

An operation is an organised activity through which a system performs a function or provides a service. It may integrate numerous actions, resources, elements and relationships that must be coordinated under specified conditions.

In a supply network, water abstraction, treatment, storage, pumping, pressure regulation and distribution form part of the operations that enable the service to be provided. Some operations produce changes of state; others maintain conditions within required limits. Continuity of service therefore does not require the system to change its configuration constantly.

An operation should not be confused with an isolated action either. A valve-opening command may be an action; the coordinated regulation of flows and pressures is part of a broader operation. The boundary between these levels depends on the purpose and level of analysis, so the description should make clear what is being treated as an action and what organised activity is under examination.

### Transformation: an identifiable modification of a condition or configuration


> **Transformation**
>
> A modification of the state, configuration or a relevant condition of the system of interest, described by comparing an initial situation with a resulting one. It does not by itself imply intention, desirability, complete execution or value creation.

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

![Four panels distinguish pressure decrease, control command, coordinated regulation and route change.](../../../assets/diagrams/TV-DIA-057/source/change-action-operation-transformation.en.svg)

*Figure 2.1. Four complementary perspectives on a network situation.*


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


## 2.2 States and transitions

### Describing a system through states


> **System state**
>
> A selective description of the system's properties, conditions, relationships and configurations that are relevant at a particular moment or interval for answering an analytical question. It does not represent everything that exists in the system and depends on the chosen purpose, scope and level of detail.

To understand how a system changes, it is useful to describe its situation at a particular moment or over a defined interval. In this chapter, a [*state*](../../../glossary/en/system-state.md) is such a description, constructed from the properties, conditions, relationships and configurations that are relevant to the analysis.

A state is not a complete representation of everything that exists in the system. It is an explicit selection of aspects that helps answer a question. In a water-supply network, for example, it may be useful to describe which reservoirs are operating, which pumps are available, how particular valves are configured, what flows are present and what pressure levels are observed. A different problem may require other properties, such as water quality, energy consumption or maintenance condition.

A state description therefore depends on the purpose, the system boundary and the level of detail selected. Two descriptions may be compatible even if they do not include exactly the same variables, provided that they state what they cover and do not conceal differences that matter to the question being examined.

### From one state to another: the transition


> **Transition**
>
> The passage from a situation described as one system state to another described using comparable criteria. It expresses the relationship between the states, but does not automatically explain why it occurred or by itself demonstrate causality.

A [*transition*](../../../glossary/en/transition.md) is the passage from a situation described as one state to another situation described using comparable criteria. It expresses that one or more properties, relationships or configurations have changed between an initial situation and a subsequent one.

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

![Active main route and available alternative versus isolated main and active alternative; pressure recovering.](../../../assets/diagrams/TV-DIA-058/source/comparable-states-transition.en.svg)

*Figure 2.2. Comparing states using equivalent properties.*


The table is not a hydraulic model and does not demonstrate that reconfiguration was sufficient to restore the service. It is an illustrative representation that makes some differences between two situations explicit. Evaluating actual performance would require appropriate data, operating criteria and a more complete description of network conditions.

### Key idea

A state is a selective, situated description of a system's condition; a transition expresses the passage between two comparable states. Distinguishing these concepts makes it possible to describe what changed without confusing observation with causal explanation. The next section uses this foundation to specify more precisely the initial conditions, the operation and the resulting state of a transformation.


## 2.3 Transformation descriptions: starting conditions, operation and resulting state

Describing a transformation requires more than stating that a system has changed. It is necessary to define the starting situation, the modification being examined and the situation obtained afterwards. This structure makes it possible to communicate a transformation precisely enough to analyse it, compare it with others or investigate how it occurred. Its first purpose is to make explicit what is being compared and what is considered to have changed; it does not replace an explanation of mechanisms or establish causality by itself.

### Starting conditions: where the system begins

Starting conditions describe the relevant situation of the system before the transformation under consideration. They include the state of the elements involved, the configuration of their relationships, available resources and environmental conditions that may affect the modification.

In the supply-network example, if the subject is diverting flow through an alternative route, the starting conditions might include the main route being in service, the availability of the alternative route, valve positions, the pumping regime and demand conditions. It is not necessary to describe every aspect of the network: the description should select those that help explain the transformation being analysed.

Known starting conditions should be distinguished from those that are assumed or have not been observed. A rigorous description must not fill information gaps with invented values or present an inference as an established fact. When a relevant condition is unknown, that uncertainty should be stated.

### Operation or process of modification

In this context, the operation describes the activity or set of activities through which the modification under consideration is produced—or attempted. It may include actors' actions, component behaviour, control sequences, resource exchanges and coordination between elements.

In the example, the modification may involve isolating the affected pipeline, operating particular valves, adjusting pumping and routing flow through an alternative path. The order of these activities may be recorded when known and relevant, but the description should not assume that every transformation follows a linear sequence or that every planned action was actually carried out.

It is also important to distinguish the planned operation from the operation that was actually performed. A manoeuvre plan or control command expresses what was intended; execution records and observations help establish which activities took place. If such evidence is unavailable, the distinction should remain open.

### Resulting state: what situation is obtained

The resulting state describes the system's situation after the modification under examination, using criteria comparable with those used for the initial description. It should make it possible to identify which properties, relationships or configurations changed, which remained and which aspects cannot be determined.

In the supply network, the resulting state might show the main route isolated, the alternative route in service and a different distribution of flow. It may also include pressure conditions, equipment availability or continuity of service, provided those aspects fall within the scope of the description and information is available to characterise them.

The resulting state should not be assumed to match the desired state. The transformation may have been only partially completed, may have produced effects different from those intended or may have left the system in a transitional condition. It is therefore useful to distinguish the observed result from the objective that motivated the intervention.

### A minimum description structure

As a practical guide, a transformation description can be organised around the following elements:

| Element | What it should specify | Guiding question |
|---|---|---|
| System and scope | The system, subsystem or element considered and relevant boundaries | Which part of the system is being described? |
| Starting conditions | Relevant state and conditions before the modification | From what situation does it begin? |
| Modification under consideration | The property, relationship or configuration intended to change or observed to have changed | What changes? |
| Operation or process | Relevant activities and actions, distinguishing planned from executed | How was the modification attempted or brought about? |
| Resulting state | Subsequent situation described using comparable criteria | What situation was obtained? |
| Evidence and limitations | Available observations, uncertainties and undetermined aspects | What is known and what remains uncertain? |

![Scope, initial conditions, modification, operation, resulting state and evidence delimit the description.](../../../assets/diagrams/TV-DIA-059/source/transformation-description.en.svg)

*Figure 2.3. Six elements for describing a transformation and its limits.*


This structure is deliberately descriptive. By itself, it does not establish that the operation was the sole cause of the resulting state or that the transformation was effective. Such conclusions require further analysis appropriate to the system and the question.

### Comparing what was planned, executed and observed

In practice, three descriptions may differ and should be kept separate:

- **Planned transformation:** a modification whose implementation has been incorporated into a plan or procedure. Planning does not establish that it was authorised, attempted or executed.
- **Executed transformation:** the modification actually carried out through actions and operations.
- **Observed transformation:** the modification that can be established from the available observations and records.

The three may coincide, but they do not necessarily do so. An intervention may be planned but not executed; it may be carried out incompletely; or a modification may have occurred that available instruments cannot observe in sufficient detail. Conversely, an observed difference does not by itself identify the operation that produced it.

In the supply network, an operator may plan to divert the flow, but a valve may fail to respond to the command. The operation performed will then differ from the planned one, and the resulting state may not match the expected state. It is also possible for reconfiguration to be completed while available measurements are insufficient to confirm all its effects. The description should reflect these differences rather than reducing them to a single statement of success or failure.

### Limits of the description

A clear description is a necessary condition for reasoning about a transformation, but it does not resolve every question. On its own, it does not determine which mechanism explains the change, which conditions were indispensable, whether the system had sufficient capability to perform it or whether the modification produced an improvement.

Nor does it automatically establish that the transformation was accessible before it was executed, that it was selected from among alternatives or that it generated value. Those questions require specific concepts, criteria and analyses developed elsewhere in the book.

### Key idea

A transformation is described by comparing starting conditions with the resulting state and identifying the modification and the operation associated with it. Separating what was planned, executed and observed avoids confusing planning, activity and outcome, while making the limits of available information explicit. The next section addresses system capabilities and the possibility of performing transformations.


## 2.4 Capabilities and the ability to transform

Describing a transformation makes it possible to identify what is modified and compare the initial situation with the resulting one. A different question remains, however: what enables a system to perform a modification of this kind? Addressing it requires consideration of system capabilities and, within them, the ability to transform the system's own state, configuration or way of operating.

A capability does not necessarily reside in a single component. In a system considered as a whole, it depends on how resources, competencies, relationships and operating conditions are combined and coordinated. Having a piece of equipment, a technology or a person with specific knowledge therefore does not, by itself, demonstrate that the system can complete a transformation. Compatible interfaces, sufficient information, procedures, energy, coordination and suitable operating conditions may also be required.

### From resources to system capability

Resources contribute to a capability, but they are not equivalent to it. A pump installed in a water supply network, for example, provides a function and physical means. For the network to change the distribution of flow by using that pump, it may also need suitable connections, power, operating controls, information about network conditions and coordination with valves and other equipment.

Capability is therefore found in the combined configuration that enables an action to be performed or an outcome to be achieved under specified conditions. It may depend on several elements that could not produce the outcome individually. It may also be limited by a single critical component or relationship, even when the remaining resources are available.

This perspective prevents the capability of an individual component from being attributed automatically to the system. The fact that a valve can be opened does not mean that the network can be reconfigured safely; the existence of an alternative route does not mean that it can be used under every circumstance. The capability of the whole depends on the conditions and coordination required for its parts to contribute to the outcome under consideration.

### The ability to transform

> **Ability to transform**
>
> The ability of the system, considered as a whole, to modify its state, configuration or a relevant condition under specified conditions, through the combination and coordination of its resources, competencies and relationships.

The ability to transform can be understood as the system's aptitude for modifying its state, configuration, relationships or mode of operation. It is not necessarily a separate capability or an additional resource: it is usually supported by a combination of more specific capabilities and by the way they are integrated.

In the supply network, the ability to divert flow through an alternative route may require the pipeline to be connected and suitable, valves to be operable, pumping to provide sufficient conditions, the control system to coordinate the manoeuvres and information to be available for monitoring the result. The ability to make the modification does not depend on a single component, but on the configuration of the system as a whole.

Nor does the ability to transform mean that the system can modify any aspect of itself. Its scope is limited by its design, resources, internal relationships, environmental conditions and operating constraints. A system may be able to perform some modifications but not others; even a technically feasible transformation may fall outside its effective capability under certain conditions.

### Capability, availability and performance

Three questions that are often confused should be distinguished:

- **Capability:** the system's aptitude for performing an action or achieving an outcome under specified conditions.
- **Availability:** whether the necessary elements, resources or services can be relied upon in a particular context and at a particular time.
- **Observed performance:** the behaviour or result the system displays during a particular operation.

A capability may exist without being available at all times. A pump may be part of the configuration that can support a reconfiguration but be temporarily out of service. Likewise, the availability of resources does not guarantee that the capability can be exercised effectively: coordination, information or suitable operating conditions may be missing.

Nor is observed performance a direct and complete measure of capability. A system may perform below expectations because of adverse conditions even though it retains the relevant capability; conversely, a good result in one situation does not demonstrate that the system can reproduce it under other conditions. Interpreting performance requires knowledge of the context and conditions in which it occurred.

![Four panels separate coordinated aptitude, available conditions, observed performance and performed manoeuvre.](../../../assets/diagrams/TV-DIA-060/source/capability-availability-performance-execution.en.svg)

*Figure 2.4. Capability, availability, performance and execution are distinct claims.*


### Capability is not the same as an executed transformation

The fact that a system has the ability to transform does not mean that a transformation will take place. Capability describes an aptitude; execution means that specific actions and operations are carried out. Decisions, priorities, authorisations, timing and constraints may intervene between the two. These matters should not be treated as resolved merely because the capability exists.

In the supply network, the configuration may allow flow to be diverted, but operators may decide to keep the current route, wait for a maintenance window or refrain from carrying out the manoeuvre because demand conditions are unsuitable. In each case, the system's capability and the transformation actually performed are different questions.

A capability may also be exercisable only within a limited range of conditions. When describing it, the relevant conditions and limits should be stated where they are known. It is not enough to claim that a system "can" perform a transformation without specifying the circumstances under which that claim holds.

### Examining a transformation capability

To examine whether a system can perform a particular transformation, it is useful to ask:

- What modification of state, configuration, relationships or mode of operation is being considered?
- Which elements, resources and competencies must contribute?
- Which relationships, interfaces and coordination mechanisms are necessary?
- Which operating and environmental conditions must be met?
- Which constraints or dependencies could prevent or limit the modification?
- What information supports the claim that the system has this capability, and under which conditions?

These questions guide the analysis without assuming that every identified capability is always available or that the transformation will be executed. They also help distinguish a capability supported under specified conditions from a possibility that is merely assumed.

### Limits of this notion

Capability describes a system-level aptitude in relation to a class of actions or outcomes and the conditions that support it. Possibility, by contrast, is a more specific claim: it states that a particular transformation could be performed in a defined scenario if the specified conditions are met. That claim should be supported by the relevant capability and by examination of the conditions of the case; it does not mean that the transformation has been executed.

Nor should the possibility of an individual transformation be confused with analysing the set of transformations within the system's reach. The latter requires a systematic examination of how technical, operational, relational and contextual conditions delimit that set. Chapter 3 will develop the concept of the space of accessible transformations and its analytical criteria. For now, the distinction is sufficient: capability is a system aptitude; possibility is a conditional claim about a particular transformation; accessibility is the contextual and systematic analysis of the set of transformations within the system's reach.

### Key idea

The ability to transform is an aptitude of the system considered as a whole, supported by the combination and coordination of resources, competencies, relationships and operating conditions. It is not equivalent to having resources, having them available at a particular moment, displaying a given level of performance or executing a transformation. The next section examines the mechanisms and dependencies involved in producing transformations.


## 2.5 Transformation mechanisms and [dependencies](../../../glossary/en/dependency.md)

A system's ability to perform a transformation depends on more than the presence of resources and competencies. It is necessary to understand how its elements contribute, how they are coordinated and which conditions allow their interactions to produce the modification under consideration. This requires distinguishing between the mechanisms through which a transformation unfolds and the dependencies that shape or constrain its operation.

The two perspectives are related, but they are not equivalent. A mechanism helps explain how a modification is produced through the actions and interactions of particular elements. A dependency exists when the operation, availability or ability to achieve an outcome is conditioned by a contribution, service, state or condition provided by another element. Describing a dependency does not, by itself, explain the entire mechanism; describing a sequence of activities does not automatically identify all the relevant dependencies.

### How mechanisms contribute

> **Transformation mechanism**
>
> An organised set of processes, actions and interactions through which a modification of the system occurs.

In systems analysis, a transformation mechanism can be examined as the organisation of actions, processes and interactions through which a modification comes about. It may include physical phenomena, component operations, control signals, actors' decisions and coordination between subsystems. Its description should show how these contributions relate to one another rather than merely listing the elements involved.

In a water supply network, diverting flow through an alternative pipeline may involve a coordinated sequence: isolating one section, changing the position of particular valves, adjusting pumping and monitoring pressures and flow rates. The transformation is not explained simply by the existence of valves and pumps. It is necessary to understand how their states and interactions make it possible to change the water route while maintaining the required behaviour of the network.

A mechanism may include simultaneous activities, control loops, feedback and adjustments during operation. It should therefore not be assumed that every transformation follows a linear and fully predetermined chain. In complex systems, different interactions may contribute to the same outcome, and the same action may produce different effects depending on the conditions under which it takes place.

### Dependencies that condition a transformation

> **Dependency**
>
> A dependency exists when the operation, availability or ability of an element, process or system to achieve an outcome is conditioned by a contribution, service, state or condition provided by another element. The dependency may be total or partial, critical or substitutable, and does not necessarily imply a reciprocal relationship.

A dependency exists when the operation, availability or ability of an element, process or system to achieve an outcome is conditioned by a contribution, service, state or condition provided by another element. Not every relationship between elements constitutes a dependency: there must be an actual condition affecting the operation or outcome under consideration.

In the network example, the ability to use an alternative pipeline may depend on a valve being operable, on electrical power being available for pumping equipment, or on the control system having reliable information. It may also depend on external conditions, such as sufficient inlet pressure or the availability of a water source. Each dependency should be described in relation to the particular outcome and context; it is not an absolute property detached from operating conditions.

Dependencies may be total or partial, critical or substitutable, and need not be reciprocal. If a function depends on a single piece of equipment with no available alternative, its unavailability may prevent the transformation. If a redundant unit or an operational alternative route exists, dependence on a particular element may be substitutable. Substitution should not, however, be assumed: the alternative must be compatible, available and able to perform the required function under the relevant conditions.

### The relationship between mechanisms and dependencies

Mechanisms and dependencies provide complementary perspectives. A mechanism describes how the actions and interactions that produce a modification are organised; dependencies show which contributions or conditions are necessary for particular elements of the mechanism to operate or achieve the expected outcome.

For example, the sequence of manoeuvres used to divert flow forms part of the mechanism's description. The need for power to operate a pump, communication between the control system and actuators, or sufficient pressure in the inlet pipeline expresses dependencies that condition the operation of that mechanism. If one of these conditions is no longer met, the mechanism may fail to operate, operate only partially or produce a result different from the one intended.

This distinction helps identify sensitive points in a transformation. It can also indicate where redundancy may need to be introduced, an interface modified, an operating sequence changed or operating conditions reviewed. However, identifying a dependency does not prove that it is the sole cause of an outcome, nor that removing it will guarantee completion of the transformation.

![Coordinated isolation, valves, pumping and monitoring; energy, information and alternative route as dependencies.](../../../assets/diagrams/TV-DIA-061/source/transformation-mechanisms-dependencies.en.svg)

*Figure 2.5. Diversion mechanism and dependencies conditioning its operation.*


### Critical dependencies, alternatives and the propagation of effects

Not all dependencies have the same significance. Some condition an essential function and have no available substitutes; others allow alternatives or may be compensated for through a different configuration. Their criticality depends on the scope of the transformation, the state of the system and the specific conditions under which it is to be performed.

A dependency may also transmit constraints or disturbances between elements. If the electricity supply fails, for example, pumping equipment may become constrained and, through it, the ability to maintain particular flow rates or pressures. The effect may extend to other parts of the network that depend on those services. The extent and magnitude of this propagation will depend on the system architecture, its protective measures, the alternatives available and the conditions at that time.

For this reason, analysis should not stop at identifying a direct dependency. Where relevant, it should examine indirect dependencies, possible substitutes, shared constraints and effects that may propagate through several relationships. This does not mean that every disturbance will necessarily propagate or that its consequences can be determined without analysing the context.

### What the analysis can support

Identifying mechanisms and dependencies improves the technical explanation of a transformation, but conclusions must remain proportionate to the available evidence. A functional representation or operating procedure may show how the system is expected to behave; it does not, by itself, demonstrate that the mechanism works as described under all conditions. Similarly, an observed failure may reveal a dependency that had not been considered, but further investigation is needed to establish whether that dependency explains the outcome and under which circumstances.

It is therefore useful to distinguish between dependencies specified in the design, dependencies identified during analysis and dependencies observed during operation. Assumptions, unverified conditions and alternatives whose availability has not been confirmed should also be stated. An explanation of a mechanism may remain partial when data about a component's behaviour or interactions between subsystems are missing.

### Key idea

Mechanisms make it possible to examine how a system's actions and interactions produce a transformation; dependencies identify the contributions and conditions on which this operation depends. Analysing them together helps explain what enables a modification, where it may be constrained and how its effects might propagate, without confusing a dependency with a complete causal explanation. The next section examines transformations through the dimensions of intention, anticipation and desirability, and considers emergence as an explanatory property of patterns arising from system interactions.


## 2.6 Intention, anticipation, desirability and emergence in transformations

Transformations can be examined along several dimensions that should be kept separate. One concerns the **intention** of actors: whether or not they sought to produce the modification. Another concerns **anticipation**: whether the outcome was included in their expectations, models or forecasts. A third concerns **desirability**: whether the outcome is judged compatible with the objectives, constraints or preferences of the affected actors. Finally, **emergence** describes how certain patterns or behaviours arise from interactions among elements of the system.

These dimensions are neither equivalent nor mutually exclusive categories. A transformation may be intended and anticipated, intended but accompanied by unanticipated effects, or unintended even though it had been anticipated as a risk. It may also be desired by some actors and undesired by others. Emergence, in turn, is not simply another label for intention or prediction: it concerns the explanation of the observed pattern and the interactions from which it arises.

To use these distinctions rigorously, it is necessary to identify who held the intention or expectation, which outcome is being assessed, which actors apply the desirability criterion, and at what system level and time horizon the system is being examined.

### Intention: intended and unintended transformations

A transformation is **intended** when one or more actors seek to produce it as part of a decision, design, plan or intervention. It is **unintended** when it is not the outcome those actors sought to produce. Intention should be attributed to identifiable actors and situated in relation to the specific outcome being examined; it should not be inferred merely because an operation took place.

In the water supply network, deliberately diverting flow to isolate a pipeline that requires maintenance is an intended transformation on the part of the team planning the manoeuvre. An additional pressure variation in another area may be unintended, even though the manoeuvre that triggered it was intended.

The intention to produce a transformation does not guarantee that it will be executed or that the intended outcome will be achieved. The plan may change, the operation may be interrupted or actual conditions may prevent completion. Intention, execution and observation of the outcome must therefore remain distinct, as established in section 2.3.

### Anticipation: anticipated and unanticipated outcomes

An outcome is **anticipated** when it was included in the relevant expectations, models, analyses, requirements or forecasts before it occurred. It is **unanticipated** when it was not included in that prior reference. Anticipation is not the same as intention: an actor may foresee a consequence without seeking it, just as an actor may pursue an outcome without anticipating all its effects.

In the supply network, a pressure variation may have been identified in the prior analysis as a likely consequence of a manoeuvre. If it occurs, it is an anticipated outcome even though it was not the objective of the intervention. By contrast, an oscillation not included in the models or plan is unanticipated relative to those references, even if it can be explained afterwards.

This classification requires identifying the temporal and documentary reference being used. An effect should not be labelled unanticipated merely because it surprises an observer: it is necessary to specify which model, plan, analysis or set of expectations is being used as the reference. Expectations may differ across design, operations, maintenance, users and other actors.

### Desirability: desired and undesired outcomes

**Desirability** expresses an assessment against objectives, constraints or preferences. An outcome is desired from the perspective of an actor or group when it is considered compatible with those criteria; it is undesired when it conflicts with them. This assessment cannot be inferred from whether the outcome was intended or anticipated.

An effect may be intended and anticipated but undesired by another affected group. It may also be unintended and unanticipated yet prove acceptable or even beneficial. In the supply network, a temporary pressure reduction may have been anticipated and accepted by the operations team, while users in one area consider it undesired because it affects service. Both assessments may coexist and should be attributed to their respective perspectives.

When describing desirability, it is therefore useful to state who assesses the outcome, against which objectives or criteria, and over what time horizon. The term should not be used as a synonym for failure, objective harm or absence of value: it expresses a situated assessment that may be plural and sometimes conflicting.

### Emergence: patterns arising from interactions

A pattern or behaviour is **emergent** when it arises from interactions among system elements and cannot be adequately explained by the isolated action of any one of them. The outcome depends on how multiple contributions combine and on the relationships that develop across the whole. Emergence therefore concerns a property of the observed behaviour or configuration and its system-level explanation; it does not, by itself, determine whether the outcome was intended, anticipated or desired.

In a supply network, local control decisions in different zones may interact with variations in demand, pressure and response times. Under certain conditions, these interactions could produce a collective pattern of oscillations or successive adjustments that cannot be explained by examining a single controller or valve. The pattern may have been anticipated or not, and may be desired or undesired by operators and users.

Emergence does not simply mean that something is accidental, unexpected or unplanned. Emergent behaviour may be known, modelled and even deliberately harnessed once understood. Likewise, the fact that an effect was not anticipated does not demonstrate that it is emergent: it may result from an isolated failure, an omitted external condition or a local mechanism that has not yet been identified.

Attributing emergence requires evidence and an adequate explanation of the relevant interactions and of the system level at which the pattern appears. When the evidence does not support such an explanation, it is preferable to describe the outcome as unanticipated or insufficiently explained rather than prematurely classifying it as emergent.

### Combining the dimensions when analysing a transformation

The dimensions can be combined without reducing one to another. For example:

- A flow-diversion manoeuvre may be intended and anticipated; its effects may be desired by the operations team.
- A pressure variation may be unintended but anticipated in the prior analysis as a likely consequence.
- An unintended and unanticipated effect may be acceptable to some actors and undesired by others.
- An emergent pattern may be anticipated through a model or first detected during operation; it may also be desired or undesired according to the criteria applied.

When documenting a case, it is useful to record separately:

- what outcome each relevant actor sought to produce;
- which outcomes and effects were anticipated, and according to which prior model, plan or expectation;
- which outcomes were observed and which could not be confirmed;
- which actors consider those outcomes desired or undesired, and according to which criteria;
- whether sufficient evidence exists to explain any pattern as emergent and which interactions support that explanation.

This separation makes it possible to review expectations and intentions without confusing them with observed facts or their assessment. It also avoids attributing intention to outcomes that arose from distributed interactions or presenting every effect whose explanation is still unknown as emergent.

![Intention, anticipation, desirability and emergence surround the analysed outcome as different questions.](../../../assets/diagrams/TV-DIA-062/source/transformation-analysis-dimensions.en.svg)

*Figure 2.6. Four distinct and combinable dimensions of analysis.*


### Key idea

Intention indicates whether actors sought to produce an outcome; anticipation, whether they had included it in their expectations or models; desirability, how they assess it against their objectives and preferences; and emergence, whether a pattern arises from system interactions. These are distinct dimensions that may combine and should be analysed from an explicit perspective, system level and time horizon. The next section examines how a transformation may affect different system levels and scales.
## 2.7 Transformation at different system levels and scales

A transformation does not necessarily affect an entire system in the same way. It may modify a component, alter the coordination of a subsystem or change the behaviour of the system considered as a whole. It may also unfold across different spatial and temporal scales. To understand its scope, it is necessary to state which system level is transformed, which other levels are affected and over what interval the change is observed.

Levels and scales are not interchangeable. A level refers to the position of an element or group within a system organisation—for example, component, subsystem or system. A scale refers to the extent or resolution at which a phenomenon is examined and may be spatial or temporal. Functional scope, by contrast, defines the functions or aspects of system operation included in the analysis. The same transformation may be analysed at several levels and scales, and the resulting description may vary with the chosen perspective.

### Levels: component, subsystem and system

In a hierarchical description, a component forms part of a subsystem, which may in turn be integrated into a larger system. The boundary depends on the purpose of the analysis: what is treated as a system in one study may be treated as a subsystem within a wider one. It is therefore important to state the system boundary and the relationship between the level being observed and the larger whole of which it forms part.

In a water supply network, operating a valve may constitute a transformation at component level: its state changes from closed to open. If that manoeuvre changes the flow route together with other valves and equipment, the transformation affects the configuration of a distribution subsystem. If the new configuration alters the continuity, capacity or supply pattern of the entire network, it may also have consequences at system level.

These levels do not necessarily describe three independent transformations. They may be different descriptions of the same sequence of related modifications. However, it should not be assumed that every local change translates into a relevant change in the system as a whole. Effects at higher levels depend on connections, interactions, constraints and operating conditions.

![Valve, distribution subsystem and network service connected through conditional effects.](../../../assets/diagrams/TV-DIA-063/source/transformation-system-levels.en.svg)

*Figure 2.7. Effects across levels depend on system relationships.*


### Spatial scale and functional scope

Spatial scale indicates the physical extent being considered. A modification may affect a point in the network, a distribution zone, a city or a regional infrastructure. **Functional scope**, in turn, defines the function or set of functions included in the analysis: for example, pressure control, flow distribution or continuity of supply. It is not an additional scale in the same sense as spatial extent or temporal resolution; it specifies which aspects of system operation are being examined.

A localised modification may have a wide-ranging effect if it affects a critical point or a shared connection. Conversely, a geographically extensive modification may have limited functional consequences if alternative routes or isolation mechanisms exist. The geographical extent of a transformation does not, by itself, determine its significance for system operation.

The chosen spatial scale and functional scope should correspond to the question being addressed. Analysing a valve may be sufficient to verify a particular manoeuvre, but not to conclude that the network maintains the expected level of service. That conclusion requires observing or modelling the relevant zones and functions, as well as stating the limits of the assessment.

### Temporal scales: duration, sequence and delayed effects

Transformations also differ in temporal scale. Some occur in seconds or minutes, such as a control manoeuvre; others require hours or days, such as an operational reconfiguration or maintenance intervention; and others unfold over months or years, such as the progressive replacement of infrastructure or the adaptation of an organisation.

The duration of an operation does not necessarily match the duration of its effects. A brief manoeuvre may change the network configuration for a long time; a prolonged intervention may produce a change that is reversed when it ends. Delayed effects may also arise when an initial modification changes conditions that influence the system's subsequent behaviour.

Describing a transformation therefore requires stating the relevant time horizon: when it begins, how long the operation lasts, when the resulting state is observed and how long its effects persist. A single observation may be insufficient to distinguish a stable change from a temporary fluctuation.

![Qualitative time bands show manoeuvre, recovery and possible later effects.](../../../assets/diagrams/TV-DIA-064/source/time-scales-delayed-effects.en.svg)

*Figure 2.8. Manoeuvre duration, recovery and possible delayed effects.*


### Interactions and effects across levels

A transformation at one level may enable, constrain or modify the behaviour of other levels. Relationships between components may accumulate and alter subsystem operation; in turn, conditions at system level may restrict what a component can do. Influence may operate in both directions, although not necessarily with equal strength or at the same time.

In the supply network, a local change to a valve may redistribute pressures and flow rates across several zones. These variations may affect the operation of other equipment and require further adjustments. Conversely, a supply constraint at regional scale may limit the manoeuvres available in a particular zone. Understanding these effects requires tracing the relevant relationships across levels, without assuming that a local modification always propagates or that its consequences are proportional to its initial magnitude.

It is also useful to distinguish between the direct change in the element being modified and effects that appear in other elements or levels. The latter may be intended, unintended or require further investigation. The description should avoid automatically attributing them to a single action when several conditions and mechanisms are involved.

### Choosing an appropriate level and scale

There is no universally correct level or scale for describing every transformation. The choice depends on the purpose, the behaviour to be understood and the available evidence. An analysis that is too narrow may omit relevant effects on the whole; one that is too broad may obscure the specific mechanisms that explain the modification.

Before drawing a conclusion, it is useful to clarify:

- Which system is being considered, and where are its boundaries?
- At which level does the modification occur: component, subsystem or system?
- Which other levels may be affected, and through which relationships?
- Which spatial extent and functional scope are relevant?
- What time horizon makes it possible to distinguish the operation, the outcome and its effects?
- Which aspects have been directly observed, and which are inferred or remain unverified?

These questions help align the scope of the description with the evidence and avoid generalisations that the evidence cannot support. They also make it possible to compare transformations described at different scales, provided that differences in boundaries, resolution and conditions are made explicit.

### Key idea

A transformation should be described by stating the system level at which it occurs, the relevant spatial and temporal scales, and the functional scope considered. Changes in components, subsystems and systems may be related, but they are not automatically equivalent and do not necessarily propagate. The next section distinguishes between a transformation being possible for a system and its having actually been executed.


## 2.8 Distinguishing a possible transformation from an executed one

Throughout this chapter, we have examined system states, the transformations that can be described between them, the capabilities that support them, and the mechanisms and dependencies involved. These distinctions make it possible to address a fundamental question: the fact that a transformation is possible does not mean that it has taken place. Confusing the two leads to attributing to a system changes that were only within its capability, had been planned or were considered technically feasible.

A possible transformation is one that, on the basis of the relevant capability and under an explicit set of conditions, the system could perform in the scenario being considered. This is a conditional claim about a particular transformation, not an exhaustive account of all transformations within the system's reach. An executed transformation is one for which the relevant actions and operations have been carried out. To claim that the transformation has occurred, it is also necessary to examine the resulting state and the evidence that distinguishes it from the initial state. Possibility, execution and observed outcome are therefore different claims and require different grounds.

### From possibility to execution

The possibility of a transformation may be supported by the system design, known capabilities, resource availability, established procedures or technical analyses. These elements do not, however, demonstrate that the transformation was executed on a particular occasion. Decisions, authorisations, priorities, coordination, timing and operating conditions may intervene between possibility and execution.

In the water supply network, a configuration may allow flow to be diverted through an alternative pipeline. The existence of suitable valves, operational equipment and compatible procedures supports the claim that the manoeuvre is possible under certain conditions. But until the relevant operations are performed, flow continues to follow the current configuration. The ability to change the route is not the same as having changed it.

Even when a manoeuvre is initiated, it should not be assumed to have been completed. It may be interrupted, only partially carried out or fail to produce the intended change. It is therefore important to distinguish between a transformation considered possible, one that has been attempted, an operation that has been executed and a modification of the system state that has been confirmed.

### A sequence of distinct claims

To describe the relationship between possibility and execution precisely, it is useful to distinguish at least five situations:

1. **Possible under specified conditions:** there is a basis for claiming that the system could perform the transformation if certain conditions are met.
2. **Planned or authorised:** a decision has been made to perform it and a relevant plan or authorisation exists.
3. **Attempted or initiated:** the actions intended to produce it have begun.
4. **Executed:** the operations defined as necessary for the intervention have been carried out.
5. **Outcome confirmed:** the available evidence supports the claim that the system reached the resulting state under consideration.

These situations do not always form a linear progression. A transformation may be possible without being planned; an intervention may begin and then stop; and completing all planned operations may fail to produce the expected state. Confirming the outcome requires observation criteria appropriate to the system and transformation being examined.

Terminology should be used carefully. In some contexts, "executed" means that the operating procedure was completed; in others, it may be understood to mean that the transformation actually occurred. Where this distinction matters, it is useful to specify whether the claim concerns completed operations or a verified change of state. This precision prevents a statement about activity from being interpreted as evidence of an outcome.

![Five independent rows relate possibility, planning, attempt, execution and confirmation to their evidence.](../../../assets/diagrams/TV-DIA-065/source/possibility-confirmed-outcome.en.svg)

*Figure 2.9. Each claim requires evidence proportionate to its scope.*


### Conditions mediating between possibility and execution

The fact that a transformation is possible under certain conditions does not imply that those conditions are present when it is considered for execution. A resource may be missing, equipment may be unavailable, authorisation may not exist, demand may have changed or a constraint may arise that makes the intervention unsuitable.

In the supply network, an alternative route may be technically usable but unavailable during a repair, unable to carry the required flow or impossible to activate without compromising service in another area. The assessment must refer to specific conditions at a particular time, not to an abstract possibility detached from context.

Conditions may also change between planning and execution. A transformation that was initially feasible may cease to be so; another that was not practicable may become possible after a repair, a configuration change or the availability of new information. This does not retrospectively alter what the system could do at the earlier time: it means that each claim must be situated in its temporal context.

### Partial execution, interruption and reversal

Transformations are not always executed completely. An operation may achieve only part of the intended state, stop because of a safety condition or require an additional sequence that is never carried out. In such cases, describing the intervention simply as "completed" may conceal important differences between the expected and achieved outcomes.

In the network example, the intended pipeline may be isolated while the opening of the alternative route is not completed. A temporary configuration may also restore supply and later be reversed. Each case represents a different history of operations and states and should be documented according to what actually occurred.

Reversal does not necessarily mean that no transformation took place. A temporary change may have occurred and subsequently been undone. Describing it requires identifying the temporal sequence: initial state, intermediate modification, subsequent state and, where relevant, a return to an earlier configuration. The duration of the change and the persistence of its effects are part of the description.

![Three paths show completion, interrupted partial modification and later return to an earlier configuration.](../../../assets/diagrams/TV-DIA-066/source/partial-execution-interruption-reversal.en.svg)

*Figure 2.10. Complete execution, interruption and configuration reversal.*


### Evidence proportionate to the claim

Claims about possibility, execution and outcome require different kinds of evidence. A design or model may support a possibility under specified assumptions; a procedure and operating log may show that actions were carried out; measurements, inspections or observations of the system may help confirm the resulting state. No source should be interpreted beyond what it can establish.

For example, a manoeuvre order shows that an intervention was requested or authorised, not that it was executed. An actuation record may show that a command was sent to a valve, but not necessarily that it reached the required position. A flow measurement may show a change consistent with the diversion, although interpreting it may require additional information about the rest of the network. The strength of the conclusion depends on the quality, coverage and relevance of the evidence.

When the outcome cannot be confirmed, that limitation should be stated. The absence of evidence of execution does not, by itself, demonstrate that the transformation was impossible; similarly, the absence of an observed change does not automatically establish that the operation was not attempted. It is necessary to distinguish what is known, what is inferred and what remains undetermined.

### A discipline for describing what is possible and what has occurred

When documenting a transformation, it is useful to answer explicitly:

- What transformation is considered possible, and under which conditions?
- What evidence supports that possibility?
- Was it planned, authorised, attempted or initiated?
- Which operations were completed, and which remained pending or were interrupted?
- What resulting state was expected, and what was observed?
- What evidence supports confirmation of the outcome, and what are its limitations?
- Was the change temporary, partial, reversed or persistent?

This discipline makes it possible to compare capability and activity without confusing them and prevents plans from being presented as achievements or partial execution from being described as a complete transformation.

### Key idea

A possible transformation expresses what a system could perform under specified conditions; an executed transformation concerns the operations actually carried out; and a confirmed outcome requires evidence that the system reached the state under consideration. Keeping these claims separate is essential to describing systems rigorously and to avoiding the presentation of capabilities, plans or attempts as changes that have supposedly occurred. The final section synthesises the chapter and offers questions to consolidate these distinctions.


## 2.9 Chapter synthesis and reflection questions

This chapter has developed transformation as a modification that a system can perform, describing the conditions, capabilities, operations and relationships involved. Its purpose has been to establish a conceptual foundation for analysing what may change in a system and how to describe that change precisely, without confusing it with any observed difference or treating something as accomplished merely because it is possible, anticipated or planned.

### Summary of the main ideas

The distinctions introduced throughout the chapter can be summarised as follows:

- **Change, action, operation and transformation** are related but not equivalent. Change expresses a difference; action and operation describe activities; transformation identifies a system modification that can be analysed in terms of conditions and states.
- **States and transitions** make it possible to describe how a system is situated and how it moves from one configuration to another. The description depends on the chosen scope, variables and time horizon.
- **A transformation description** should make explicit the system and its scope, initial conditions, the modification being examined, the operation or process, the resulting state and the available evidence, including its limitations.
- **The ability to transform** is a system aptitude supported by the combination and coordination of resources, competencies, relationships and operating conditions. Possibility is a conditional claim about a particular transformation; accessibility, developed in Chapter 3, systematically analyses the set of transformations within the system's reach. None of these notions by itself implies execution.
- **Mechanisms and dependencies** help explain how a transformation occurs and which contributions or conditions enable or constrain it.
- **Intention, anticipation, desirability and emergence** are distinct dimensions: they indicate, respectively, whether actors sought an outcome, whether they had anticipated it, how they assess it and whether a pattern arises from system interactions. They may combine and must be situated within a particular perspective and level of analysis.
- **Levels, scales and functional scope** matter: a modification in a component may be related to changes in a subsystem or the system as a whole, but such propagation should not be assumed. Spatial and temporal scales must be considered, and the functional scope of the analysis must be defined.
- **Possibility, planning, attempt, execution and outcome confirmation** are distinct claims. Each requires appropriate evidence and wording proportionate to what is actually known.

Taken together, these ideas provide a discipline for description and analysis. Before explaining why a change has occurred or assessing its consequences, it is useful to clarify which system is being examined, what modification is under consideration, under which conditions it could take place, what operations occurred and what outcome can be supported by the available evidence.

### A practical reasoning sequence

The following sequence can be used as a guide when examining a particular transformation:

1. **Define the system:** establish the purpose of the analysis, the system boundaries and the relevant levels.
2. **Describe the initial situation:** identify the starting states and conditions that matter to the modification.
3. **Specify the transformation:** state which condition, configuration or behaviour is intended to change.
4. **Examine capability and conditions:** identify the relevant resources, competencies, relationships, mechanisms and dependencies.
5. **Separate dimensions and transformation states:** identify whether the outcome was anticipated and whether the transformation was intended; record separately whether it was planned, authorised, attempted or executed.
6. **Examine the outcome:** describe the state reached or observed, its scope and duration, and possible effects at other levels.
7. **Assess the evidence:** distinguish observations, inferences and undetermined aspects, without extending conclusions beyond their support.

This sequence is neither a universal procedure nor a guarantee that a transformation can be performed. It is a reasoning structure that helps formulate relevant questions and keep different kinds of claims separate.

### Reflection questions

The following questions provide an opportunity to check and deepen understanding of the distinctions developed in this chapter:

1. How does describing a change differ from identifying a transformation of a system? What additional information is needed?
2. Why do an isolated action or the availability of a resource not, by themselves, demonstrate that a system has the capability to transform its state?
3. In a water supply network, what initial conditions and evidence would be needed to describe a flow-diversion manoeuvre?
4. How would you distinguish the mechanism that produces a modification from the dependencies that condition its operation?
5. How may actors' intentions, anticipation of an effect and its desirability differ? Construct an example in which the three dimensions do not coincide.
6. What evidence would support the claim that a behaviour pattern is emergent rather than simply unanticipated or insufficiently explained? Could that pattern have been anticipated?
7. Why does a change in one component not necessarily imply an equivalent change in the system as a whole? Which relationships would need to be examined?
8. What is the difference between demonstrating that a transformation is possible under specified conditions and demonstrating that it was executed and produced the expected outcome?
9. How would you describe a transformation that was initiated, interrupted and subsequently reversed? Which states and moments would need to be documented?
10. Choose a system you know and describe a possible transformation in it using the six-element structure presented in section 2.3. Indicate which parts of your description are observed, which are inferred and what remains unverified.

### Application exercise: analysing a transformation in a water supply network

**Fictional situation.** An incident requires a section of the main pipeline to be isolated. An alternative route is available. The procedure calls for closing the isolation valves, opening those on the alternative route and adjusting pumping. The control log confirms that the commands were issued and that the valves reached the commanded positions. Sensors show that flow is moving through the alternative route and pressure is gradually recovering. No inspection is yet available to determine whether the damaged pipeline has been repaired.

![Alternative route with observed flow, confirmed valve positions and recovering pressure; repair unverified.](../../../assets/diagrams/TV-DIA-067/source/water-network-reconfiguration-exercise.en.svg)

*Figure 2.11. Fictional exercise situation: available data and unverified aspects.*


Prepare an analysis that:

1. Identifies an observed change, two actions, the organised operation and the system transformation, explaining their differences.
2. Compares the initial and subsequent states using equivalent properties and indicates what remains unknown.
3. Describes the system and scope, initial conditions, modification, operations, resulting state and evidence.
4. Identifies the resources, competencies, relationships, mechanisms and conditions supporting the manoeuvre, as well as its dependencies.
5. Distinguishes what was planned, attempted, executed and confirmed, and states what further evidence would support a claim that the incident was resolved.

Do not assume that pressure recovery proves the pipeline was repaired or that the manoeuvre improved the system overall. Separate supported conclusions, inferences and undetermined aspects.

### Worked solution

1. **Distinctions:** gradual pressure recovery is an observed change; issuing commands and actuating valves are actions; coordinated regulation and distribution constitute the operation; confirmed flow diversion constitutes the transformation of the operating configuration.
2. **States:** initially the main pipeline is used; afterwards the affected section is isolated and the alternative route carries flow. Pressure is recovering, but its final value and the repair status are unknown.
3. **Description:** the scope is the affected network area; the incident and alternative route are starting conditions; the modification is diversion; planned operations include isolation, opening and pumping adjustment. Valve positions and observed flow support the outcome; actual pumping adjustment is not confirmed.
4. **Capability and dependencies:** valves, pipelines, pumping, sensors, procedures and operating competencies support the manoeuvre. The mechanism depends on route availability, energy, information and coordination. These are relevant conditions, not all verified by the exercise.
5. **Evidence:** the procedure supports planning; commands and valve positions support performed actions; flow confirms diversion. Pressure recovery alone does not establish full service restoration or repair. Inspection of the section and measurements assessed against service criteria are required.

### Learning self-assessment

Check whether you can justify each statement without consulting the answer guidance:

1. I distinguish change, action, operation and transformation using justified examples.
2. I compare states and transitions using equivalent properties, scope and time horizon.
3. I describe initial conditions, modification, operations, resulting state and evidence.
4. I identify capabilities, resources, competencies, relationships, mechanisms and dependencies.
5. I separate possibility, planning, attempt, execution and confirmation, and distinguish intention, anticipation, desirability and emergence.

If any criterion is not met, revisit the relevant section and revise your reasoning.

### Transition to the next chapter

Possibility is used here in its descriptive sense, not as an independent formal category. Chapter 3 introduces accessible transformation to specify which modifications are within the system's reach in a given context.

This chapter has examined system transformations and the capabilities that enable them, considering their conditions, mechanisms, dependencies and operations. However, identifying what a system can transform does not yet provide a complete account of the set of transformations within its reach in a particular context.

Chapter 3 introduces the **space of accessible transformations**. The analysis will move from describing individual transformations and the capabilities that support them to examining how a system's conditions delimit, in each context, the transformations that are effectively within its reach. This transition should not be confused with claiming that accessible transformations will necessarily be executed, adopted or produce value.

## References

- [International Council on Systems Engineering (INCOSE). (2023). *Systems Engineering Handbook: A Guide for System Life Cycle Processes and Activities*](../back-matter/bm-06-references-and-further-reading.md#tv-ref-008) (5th ed.). John Wiley & Sons.
- [Hirshorn, S. R., Voss, L. D., & Bromley, L. K. (2016). *NASA Systems Engineering Handbook*](../back-matter/bm-06-references-and-further-reading.md#tv-ref-009) (NASA/SP-2016-6105 Rev 2). National Aeronautics and Space Administration.
- [Meadows, D. H. (2008). *Thinking in Systems: A Primer*](../back-matter/bm-06-references-and-further-reading.md#tv-ref-007). Chelsea Green Publishing.

These references provide general foundations in systems thinking and systems engineering. The editorial distinction presented in this section is formulated for the book's teaching purposes and is not attributed as a verbatim definition from those publications.
