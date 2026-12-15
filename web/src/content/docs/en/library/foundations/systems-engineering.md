---
title: Systems Engineering
pagefind: false
---

![](/icons/systems-engineering.svg)

**Editorial review candidate — not approved for publication.**


Designed and built systems bring together components, relationships, interfaces and operating conditions. Developing or intervening in them requires more than studying each element separately: we need to understand how the whole system works and what it needs to fulfil its purpose.

**Systems engineering** provides practices and methods for addressing this complexity: defining the system and its context, understanding needs and requirements, representing its architecture, analysing alternatives, integrating components and evaluating system behaviour throughout the life cycle.

## Working with the system as a whole

The starting point is to define the system we intend to develop or modify. This involves establishing its boundaries, operating context, stakeholder needs and the requirements it must satisfy.

We then represent its elements and how they relate: subsystems, interfaces, dependencies, resources, configurations and constraints. These relationships matter. The capabilities of an individual component do not, by themselves, determine what the complete system can do; the connections between elements and the conditions under which the system operates matter too.


The figure connects stakeholder needs to requirements and architecture. Requirements express conditions the system must satisfy; architecture describes how components and interfaces are organised to address them. These relationships can be revisited as understanding improves.

![Needs, requirements and architecture](/images/foundations/IS-01.en.svg)

*Needs, requirements and architecture.*


## From representation to design and integration

Models and analyses help examine alternatives, compare trade-offs and anticipate problems. They can inform the development of solutions, the integration of components and the evaluation of the resulting system.

Two activities help assess the system from different perspectives:

- **Verification:** checking whether the realised system satisfies its specified requirements.
- **Validation:** evaluating whether it meets the needs and purpose for which it was conceived, in its context of use.

This is not a single recipe or necessarily linear sequence. Activities may recur, overlap and be applied at different system levels. Appropriate methods and levels of detail depend on the system, its context, the risks and the objectives of the work.


The figure distinguishes two complementary checks: verification against requirements and validation against stakeholder needs. Integration and assessment can reveal issues that require revisiting design decisions.

![Design, integration and assessment](/images/foundations/IS-02.en.svg)

*Design, integration and assessment.*


![Engineering activities and feedback. Feedback allows earlier decisions to be revisited; not a prescribed life cycle.](/images/foundations/IS-04.en.svg)

*Feedback allows earlier decisions to be revisited; not a prescribed life cycle.*

## An example: migrating a software configuration

Imagine that we need to move a software configuration from one environment to another.

From a systems-engineering perspective, the work begins by defining the system of interest: the application, its configuration, relevant dependencies, and the source and target environments.

Next, we identify the requirements: which functions must be preserved, what conditions the target environment must meet, and what the migration is expected to achieve. The architecture helps represent components and their interfaces; dependency analysis helps identify what each element needs in order to operate.

We also examine the conditions in each environment: available resources, permissions, compatibility and installed dependencies. This information can be used to compare migration alternatives, plan integration and define the necessary checks.

Verification and validation activities are planned and carried out throughout the work: verification provides evidence about compliance with specified requirements; validation evaluates whether the solution addresses the need in its context of use. These activities can inform further design or integration decisions and need not be left until the end.

This is an illustration of engineering reasoning, not a report of an executed migration or a validated case.


The figure compares two hypothetical target environments. A configuration that can be migrated when a relevant dependency is available may not be migratable when it is absent. Availability alone does not establish that all other conditions are satisfied.

![Configuration migration and dependencies](/images/foundations/IS-03.en.svg)

*Configuration migration and dependencies.*


## Describing a transformation precisely

A migration plan, an attempted operation and a confirmed change of configuration are not equivalent. To describe a transformation, identify the relevant initial state, the intended or actual modification, and the resulting state using comparable properties. Distinguish observed evidence from assumptions. A confirmed change does not establish that the desired outcome or value has been achieved.

## A complementary question: how do a system's possibilities change?

Representing a system and its conditions also makes it possible to ask a research question:

**What happens to the transformations within a system's reach when one of its dependencies or operating conditions changes?**

A dependency that becomes unavailable may prevent certain operations. If it is added or restored, some transformations may become accessible again. Other changes may open up possibilities, close them or alter the paths available. The answer depends on the system, its boundaries and the conditions being considered.

This question connects systems engineering with TGCV, without conflating their roles.

Systems engineering provides practices for defining, representing, designing, integrating and evaluating real systems. **TGCV is a programme of applied research and innovation that investigates how a system's conditions and relationships shape the transformations within its reach, and how those possibilities may change.**

A transformation being accessible does not mean it is executed. Execution does not guarantee a favourable outcome or the creation of value either. These are distinct questions requiring their own analysis and evidence.

## Related perspectives, different roles

**Systems Thinking — understanding the system**

A perspective for examining boundaries, elements, relationships, conditions and dynamics, rather than reducing a system to its individual components.

**Systems Engineering — working with the system**

An engineering discipline applying practices and methods to define needs and requirements, model, design, develop, integrate and evaluate systems.

**Value Construction — orienting and assessing change**

A perspective for considering opportunities, contextual criteria, decisions and outcomes, without assuming that successful execution guarantees value.

**Transformational Intelligence — reasoning about those possibilities**

An integrative capability concept under development, concerned with understanding systems, reasoning about accessible transformations and trajectories, and guiding change. It is not presented as a generally validated operational capability.

These perspectives are related, but they are not equivalent and do not necessarily form a prescribed sequence of work.

## Further reading

These references provide recognised frameworks and guidance for exploring the discipline further:

- [ISO/IEC/IEEE 15288:2023 — Systems and software engineering: System life cycle processes](https://www.iso.org/standard/81702.html). An international standard establishing a common framework of life-cycle processes; it does not prescribe one life-cycle model or a specific methodology.
- [INCOSE Systems Engineering Handbook, 5th edition](https://www.incose.org/resources-publications/technical-publications/se-handbook/). A reference guide to systems-engineering concepts, processes and practices.
- [NASA Systems Engineering Handbook](https://science.nasa.gov/wp-content/uploads/2023/04/nasa_systems_engineering_handbook_0.pdf). A publicly available practical reference.

## An integrated perspective on system transformation

Systems Thinking helps us understand the system in context; Systems Engineering provides methods to design, integrate and assess interventions; Transformational Intelligence explores a candidate capability for reasoning about accessible transformations and how they evolve; Value Construction guides the contextual assessment of opportunities, decisions and outcomes. Together they offer complementary perspectives for orienting system transformations, not a prescribed sequence or a guarantee of value. TGCV investigates their articulation without equating established disciplines with research hypotheses.

## Continue learning

- [Systems Thinking](/en/library/foundations/systems-thinking/)
- [Transformational Intelligence](/en/library/foundations/transformational-intelligence/)
- [Value Construction](/en/library/foundations/value-construction/)

![Four complementary perspectives](/images/foundations/INT-01.en.svg)
