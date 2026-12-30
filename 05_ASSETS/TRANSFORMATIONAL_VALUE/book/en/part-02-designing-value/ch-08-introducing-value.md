---
content_id: TV-CH-08
language_pair_id: TV-CH-08
title: "Introducing VALUE"
language: en
content_type: chapter
status: approved
version: 0.15
created: 2026-12-28
updated: 2026-12-30
authors: []
reviewers: []
summary: "Introduces the identity, purpose, principles and architecture of VALUE for coordinating deliberate value construction, distinguishing methodology, research and supporting technology."
part: TV-P2
chapter: TV-CH-08
concepts:
  - TV-TERM-002
  - TV-TERM-003
  - TV-TERM-004
  - TV-TERM-005
  - TV-TERM-007
  - TV-TERM-008
  - TV-TERM-009
  - TV-TERM-010
  - TV-TERM-012
  - TV-TERM-014
  - TV-TERM-020
  - TV-TERM-023
  - TV-TERM-024
  - TV-TERM-025
  - TV-TERM-026
  - TV-TERM-028
  - TV-TERM-029
  - TV-TERM-030
  - TV-TERM-031
  - TV-TERM-033
  - TV-TERM-034
  - TV-TERM-035
  - TV-TERM-036
  - TV-TERM-037
  - TV-TERM-044
  - TV-TERM-045
  - TV-TERM-046
  - TV-TERM-047
prerequisites:
  - TV-CH-07
  - TV-CH-06
  - TV-P1-SYN
references:
  - TV-REF-039
  - TV-REF-040
  - TV-REF-041
  - TV-REF-042
source_assets:
  - 05_ASSETS/TRANSFORMATIONAL_VALUE/metadata/reviews/TV_CH_08_DIDACTIC_DESIGN_v0.1.md
  - 05_ASSETS/TRANSFORMATIONAL_VALUE/metadata/reviews/TV_CH_08_SECTION_SOURCE_MAP_v0.1.md
  - 05_ASSETS/Business_Translation/VALUE_METHODOLOGY_LIFECYCLE_001.md
  - 05_ASSETS/Business_Translation/VALUE_ARTIFACT_MASTER_SPECS_v0.1.md
  - 05_ASSETS/Business_Translation/VALUE_FICTIONAL_CASE_CLINIC_001_v1.1.md
  - 05_ASSETS/Business_Translation/TGCV_VALUE_VALUELABOS_IDENTITY_ARCH_v0.1.md
---

# Chapter 8 — Introducing VALUE

## Learning objectives

By the end of this chapter, readers should be able to:

1. Explain the purpose and scope of VALUE as an applied methodological framework for orienting deliberate, repeatable and sustainable value construction, distinguishing it from a validated scientific theory, a recognised standard, a predetermined solution and a technology product.
2. Relate value construction and a value opportunity to the functions of the Value Construction Framework (VCF), the Value System Model (VSM) and Value Architecture, distinguishing value construction capability (CCV) from the exploratory proposal to assess aspects of that capability through the system value index (IVS).
3. Explain the ten principles that guide VALUE and recognise their practical implications for understanding an opportunity, testing alternatives, justifying a decision and learning, distinguishing methodological design commitments from claims requiring evidence.
4. Reconstruct the VCF lifecycle, distinguishing ALIGN as entry and governance from its six phases, relating each phase's guiding question and function to artefacts A1–A8, and identifying the transversal role of A5, the evolving nature of A3 and A7's distinct states as a proposal and as a plan associated with explicitly authorised execution.
5. Justify when and why a phase needs to be revisited, a record updated or a decision reconsidered in light of new evidence, changing context or assumptions that no longer hold, preserving coherence and traceability without duplicating records or presuming linear progression.
6. Interpret the seven VCF decision gates (G0–G6) and justify the next action in light of available evidence, uncertainty, scope and authority, distinguishing option selection, authorisation to develop its design, explicit authorisation of operational preparations and authorisation to execute, as well as reformulating, deferring or stopping the intervention.
7. Identify the minimum roles and responsibilities of a VALUE intervention, distinguishing facilitation, knowledge contributions, participation by affected people, decision-making, execution and analytical support, and justify how roles may be combined without obscuring who contributes, verifies, decides and is accountable.
8. Explain how the methodological work can be carried out with or without digital tools, distinguishing canonical records from their views, maps and templates, and justifying the requirements for identity, versioning, provenance, review and human responsibility when analytical tools or artificial intelligence are used.
9. Explain the complementary relationship between TGCV, VALUE and ValueLabOS, distinguishing research, applied methodology and supporting ecosystem, and argue why modelling accessible transformations, applying VALUE or the outcomes of an intervention are not in themselves sufficient to establish a causal relationship between accessibility and realised value or the scientific validity of TGCV.

## Introduction

[Part I](../part-01-understanding-transformation/synthesis-and-reflection.md) taught us to examine a system in terms of both how it operates and how it might transform. In [Chapter 7](ch-07-understanding-value-construction.md), we built on that understanding to examine [value construction](../../../glossary/en/value-construction.md). We related needs and intended outcomes to the system's knowledge, capabilities and conditions, and considered the consequences an intervention might have for different [stakeholders](../../../glossary/en/stakeholder.md). We also distinguished possibilities for constructing value from the outcomes we expect and those we actually achieve.

These distinctions help us ask better questions, but they do not in themselves tell us how to organise the work needed to answer them. How can we move from an intention to construct value towards a justified intervention, without assuming which transformation should be undertaken or even whether intervention is necessary? Addressing this question requires us to bring together knowledge, perspectives, alternatives, evidence and decisions, and to learn as new knowledge emerges or the system's conditions change.

Consider a fictional outpatient clinic receiving complaints about delays in allocating appointments. Its management suspects difficulties in coordination between reception, administration and healthcare professionals, but does not yet know the causes. Improving timely access to appointments could be valuable to patients and carers, provided that the quality of care, access for those with greater needs and sustainable working conditions for staff were preserved. Identifying where delays occur, understanding why they occur and determining which changes might reduce them are distinct tasks. The intended intervention does not require changing clinical prioritisation criteria or presuppose the need for a technological solution.

The example raises questions that cannot be answered by immediately proposing a solution. Who should participate in understanding the situation? What information needs to be gathered and checked? Which capabilities and conditions should be examined? Who has the authority to decide whether to investigate further, design an alternative or carry out an intervention? We will use this case throughout Part II, drawing on the [complete fictional clinic appointment-access case](../back-matter/bm-06-references-and-further-reading.md#tv-ref-041). The clinic and the situations we examine are invented for teaching purposes. They constitute neither real healthcare data nor evidence of the effectiveness of an intervention or of VALUE.

VALUE offers a way to structure this work. It is an evolving, applied methodological framework intended to guide deliberate, repeatable and sustainable value construction. It brings together an operational process, a model of the system under study, records that preserve knowledge and decisions, and explicit responsibilities. Its [integrated methodology design](../back-matter/bm-06-references-and-further-reading.md#tv-ref-039) and [artefact specifications](../back-matter/bm-06-references-and-further-reading.md#tv-ref-040) provide reference points for understanding this architecture. The process is not a sequence that must be completed: a better understanding of the situation may justify reframing an intention, revisiting an alternative, deferring a decision or stopping the work. If an authorised intervention is carried out, we still need to examine the outcomes observed, the value they have and the evidence that supports attributing them to the intervention.

This chapter introduces VALUE's identity, purpose, principles and components before exploring how to apply them in detail. It distinguishes the framework from the TGCV research programme and the ValueLabOS digital and collaborative ecosystem (see the [TGCV–VALUE–ValueLabOS identity architecture](../back-matter/bm-06-references-and-further-reading.md#tv-ref-042)). The ability to apply the method with or without digital tools does not remove the need to check knowledge and take responsibility. Nor does applying the method guarantee that value will be constructed or establish TGCV's scientific validity in itself.

By the end of this chapter, we will have a conceptual map for understanding how the work of a VALUE intervention is organised and how its phases, records and decisions relate to one another. The application exercise will help us reconstruct that map and justify a reasonable next action when there is insufficient evidence to make a decision. Building on this foundation, the next chapter will begin to explore the purpose, scope and mandate that guide an intervention.

## 8.1 What VALUE is—and what it is not

### From a difficulty to an organised effort

Return to the fictional clinic introduced earlier. Suppose that, in response to complaints about delays in allocating appointments, management suggested purchasing an appointment-management tool. What would we need to know to decide whether that proposal was appropriate?

Some of the difficulty might arise from insufficient coordination between reception, administration and healthcare professionals, as management suspects. It might also relate to resource availability, the way work is organised or other conditions that are not yet understood. Choosing a solution solely on the basis of the complaints and the initial suspicion would amount to treating open questions as if they had already been answered.

Reducing delays is not the only consideration. The aim is to improve access to appointments without compromising quality of care, changing clinical prioritisation criteria or imposing unsustainable workloads on staff. Examining a possible transformation requires us to bring together these needs, the perspectives of the people affected and the conditions that might enable or constrain it.

The challenge is not simply to ask these questions. It is to organise an effort in which the answers we obtain, the alternatives we consider and the decisions we make are coherent and can be revisited as we learn.

### What VALUE is and what it seeks to achieve

**VALUE is the name of an evolving applied methodological reference framework aimed at developing a system's ability to construct value deliberately, repeatedly and sustainably.** It provides a structure for understanding contexts and opportunities, connecting knowledge and evidence, designing and testing alternatives, grounding decisions, acting when appropriate and learning. Applying it does not guarantee value construction or require a specific digital tool.

VALUE has the working descriptor *Transformational Value Framework*, expressing its orientation towards value construction in changing systems. VALUE is its proper name, not an acronym.

We call it a **methodological framework** because it establishes a way of organising and connecting the work without prescribing in advance which transformation should be undertaken in each system. The [integrated VALUE design](../back-matter/bm-06-references-and-further-reading.md#tv-ref-039) sets out this reference architecture. The framework is evolving: applying, evaluating and reviewing it may provide grounds for refining it.

Our starting point is the concept of value construction examined in Chapter 7. From this perspective, the aim is not solely to obtain a valuable outcome from a particular intervention. VALUE seeks to help the system develop the [capability](../../../glossary/en/system-capability.md) to combine knowledge, capabilities and opportunities to construct value in other situations as well. The framework guides work towards that aim; whether the capability actually develops depends on the system's conditions, how the methodology is applied and the outcomes that can be examined.

### Constructing value deliberately, repeatedly and sustainably

These three expressions characterise what VALUE seeks to achieve. It is helpful to distinguish them.

- **Deliberately.** Make the intention to construct value explicit, including for whom and according to which criteria, so that it guides the exploration of possibilities and the evaluation of alternatives. For the clinic, the aim of improving access to appointments does not yet determine which change should be made.
- **Repeatedly.** Be able to organise further value-construction efforts by drawing on acquired knowledge, capabilities and learning, and revising them where necessary. This allows different situations to be addressed without imposing the same solution or expecting identical outcomes. If the clinic's conditions change, the team will need to reconsider which transformations are appropriate.
- **Sustainably.** Consider both the conditions needed to sustain benefits and the renewal of capabilities that make continued value construction possible. As we saw in [Chapter 7](ch-07-understanding-value-construction.md) (Section 7.5), achieving an improvement at one point in time does not guarantee its continuity. In the clinic, we would need to consider, among other factors, the costs, risks and workload involved in sustaining a possible new practice.

These orientations do not constitute a different definition of value construction or conditions that every instance of value construction must satisfy. They express what VALUE aims to support. Nor are they demonstrated outcomes merely because the framework has been applied.

### What VALUE is not and what it does not guarantee

Understanding the scope of a methodology also requires distinguishing the work it helps to structure from what it cannot establish in itself.

| VALUE is not… | Distinction |
|---|---|
| A validated scientific theory | It proposes a way to organise value-construction work. Coherence among its components does not demonstrate empirical effectiveness or verify scientific hypotheses about the transformation of systems. |
| A recognised standard or certification | It is an evolving methodological reference architecture. Having documented a methodology does not amount to recognition, accreditation or external adoption. |
| A predetermined solution or a universal recipe | It guides questioning, the examination of alternatives and decision-making in light of the [context](../../../glossary/en/context.md). It neither determines the transformation to undertake nor requires it to be carried out. |
| A technology product | It can be applied using different working tools, including without specific software. A tool may facilitate methodological work, but cannot replace knowledge of the system, evidence or the responsibility of those involved. |

The documentary consistency of a framework can be examined, for example, by checking whether its components are compatible and whether it can connect a decision to the information that supports it. Establishing whether it is useful in practice, under which conditions and with what limitations requires other forms of evaluation. These questions are related, but answering the first favourably does not settle the second.

**Check your understanding.** Consider the following statements about the fictional clinic. What misconception does each introduce?

| Statement | Reasoned interpretation |
|---|---|
| “We already know that coordination is causing the delays.” | Insufficient coordination is an initial suspicion rather than an established cause. It needs to be examined. |
| “VALUE will tell us which tool to introduce.” | VALUE guides how alternatives are understood and tested, and how decisions are justified. Choosing a tool would be a possible decision, not an automatic consequence of the method. |
| “If the team applies VALUE, it will have constructed value.” | Applying the method does not establish that valuable outcomes were obtained. The outcomes, evaluation criteria and relevant evidence would have to be examined. |
| “We cannot use the framework without ValueLabOS.” | Digital tools may support the work. They are not a prerequisite for applying VALUE. |

### Situating the framework and preparing its architecture

The [TGCV–VALUE–ValueLabOS identity architecture](../back-matter/bm-06-references-and-further-reading.md#tv-ref-042) distinguishes three complementary elements. TGCV develops and tests knowledge about the possibilities and dynamics of system transformation; VALUE structures the methodological effort of value construction; and ValueLabOS is a proposed digital and collaborative ecosystem intended to facilitate application, experimentation, evaluation and evolution of the framework. VALUE is not a mandatory implementation of a theory, nor does it depend on using that ecosystem. We will return to this relationship at the end of the chapter.

Having established the purpose and scope of VALUE, we can ask which elements of the work need to be connected to put it into practice. How can we bring together the opportunities to be understood, the system model, the process that guides the intervention and the decisions that govern it? The next section introduces the architecture that connects these elements.

## 8.2 Purpose and architecture of a value-construction framework

### From purpose to an architecture of functions

VALUE seeks to guide a process of [value construction](../../../glossary/en/value-construction.md) and develop the system's ability to undertake it deliberately, repeatedly and sustainably. Which elements need to be connected if that purpose is to guide a specific piece of work?

In Section 8.1, we began with delays in allocating appointments at a fictional clinic. We want to improve access without compromising quality of care or working conditions, while preserving clinical prioritisation criteria. We do not yet know whether coordination is causing the delays or which changes would be appropriate. The purpose clarifies what we intend to achieve and helps identify a situation worth studying; it is neither a solution nor an achieved outcome.

A methodological architecture connects several functions: understanding an opportunity, organising the work, representing the relevant system, examining alternatives, and relating decisions and possible actions to anticipated outcomes. Understanding VALUE requires us to distinguish these functions and their relationships. We are not yet describing a compulsory sequence of actions, a computer system or a chain of causes and effects.

### Value opportunity: what situation are we working on?

**Working definition — [Value opportunity](../../../glossary/en/value-opportunity.md)**

> A situation understood in its context, in which value could plausibly be constructed and which requires understanding, capabilities, hypotheses and testing.

The value opportunity is the main unit of work in a VALUE intervention: the situation around which we organise an effort to understand, design, decide and learn. Recognising an opportunity involves more than identifying a symptom or a need. We need to frame the situation and understand why it might offer possibilities for constructing value, for whom and under which conditions.

In the clinic, complaints about delays provide an initial signal. The need is to improve timely access to appointments while respecting the conditions identified earlier. The opportunity to examine might lie in the management of appointment requests in their particular context: are there possibilities for improving access, and what would we need to understand to evaluate them? We still need to learn, among other things, where delays originate and how they affect different groups of patients.

This framing keeps possible alternatives open. Purchasing a tool would, for example, be a candidate alternative whose appropriateness would have to be justified; it is not the opportunity itself. Reducing delays would be a possible intended outcome, not an observed outcome.

| Element | Distinction applied to the clinic |
|---|---|
| Initial signal | Complaints about delays that prompt examination of the situation. |
| Purpose | Improve timely access while preserving quality of care, clinical priority and a sustainable workload. |
| Value opportunity | A plausible possibility for constructing value in the context of appointment management, yet to be understood and tested. |
| Candidate alternative | A possible change to the way requests are managed, the suitability of which would need to be examined. |
| Anticipated outcome | What might be achieved under particular conditions and assumptions if an intervention based on that alternative were carried out. |

A plausible opportunity does not mean that a unique [accessible transformation](../../../glossary/en/accessible-transformation.md) has been identified, that its [potential value](../../../glossary/en/potential-value.md) under the relevant conditions and criteria has been established, that there is a well-founded estimate of its [anticipated value](../../../glossary/en/anticipated-value.md) or that action has been authorised. The study may lead to several alternatives, to reframing the opportunity or to deciding that it is not appropriate to intervene.

### Value Construction Framework (VCF): how do we organise the effort?

**Working definition — [Value Construction Framework (VCF)](../../../glossary/en/value-construction-framework.md)**

> The operational process that guides an intervention from understanding an opportunity through to action and learning.

The VCF is the operational process within VALUE. It proposes a way to organise the work through questions to be answered, phases with distinct functions, records of the knowledge being developed, and decisions about how to proceed. Understanding an opportunity helps determine which system to study; knowledge of that system supports the formulation and examination of alternatives; and the resulting evidence helps inform what should happen next.

In the clinic, for instance, this could involve organising the work of understanding delays, gathering and connecting relevant information, formulating alternatives and their assumptions, and examining what evidence would justify a decision. If relevant knowledge were missing, it might be necessary to revisit our understanding of the situation before developing a proposal. If intervention were not justified or authorised, the work could conclude without execution.

The operational nature of the VCF does not imply that every intervention must follow the same trajectory. Learning can take place during inquiry and the examination of alternatives, even without taking action. Deciding to study an alternative further is not equivalent to authorising its execution. When we examine the VCF lifecycle and its decision gates later in this chapter, we will see how these functions are organised and how the knowledge gained and decisions made remain traceable.

VCF is not another name for VALUE as a whole. It organises **how the work is conducted**; conducting that work also requires understanding **which system is being studied** and how its elements relate.

### Value System Model (VSM): what do we need to understand about the system?

**Working definition — [Value System Model (VSM)](../../../glossary/en/value-system-model.md)**

> A model of the system under study: purpose, actors, needs, capabilities, knowledge, relationships, flows, constraints and outcomes.

The VSM represents the [system of interest](../../../glossary/en/system-of-interest.md) relevant to the opportunity. It helps distinguish what is known, what remains to be understood and how different aspects relate. Its scope depends on the questions guiding the work; it is not intended to represent the entire organisation exhaustively.

“Value System Model” does not introduce a separate class of system. It denotes the model that VALUE maintains when examining a situation of value construction. It is not a mathematical function for calculating value, the real system itself or a formal TGCV model.

The [integrated VALUE design](../back-matter/bm-06-references-and-further-reading.md#tv-ref-039) distinguishes eleven families of components for representing different aspects of the work in the VSM:

| Component family | What it helps us understand or represent in the fictional clinic |
|---|---|
| Value intent | Purpose, opportunity, affected groups, anticipated outcomes, criteria and constraints. |
| Actors | Patients and carers, reception staff, administration, healthcare professionals and those responsible for the relevant work. |
| Needs and tensions | Timely access, quality, clinical priority and potential conflicts between needs and objectives. |
| Capabilities and resources | What functions could be performed with the knowledge, skills, processes, resources and supporting tools available, and what capabilities might be missing. |
| Knowledge and evidence | What information about delays is available, where it comes from, what has been examined and what remains an assumption or an open question. |
| Relationships | How actors might be connected through coordination, exchanges of information or shared learning. |
| Flows | How requests are received, recorded and processed, how decisions are communicated and what consequences might follow from interruption of those flows. |
| Frictions and constraints | Possible delays and blockages, dependencies, resource limitations and prioritisation rules that need to be understood. |
| Alternatives and hypotheses | Changes that might be considered, the conditions they require and the effects that would be anticipated if they were realised. |
| Decisions and actions | What has been decided, by whom, under what authorisation, and what would be or has been done, as applicable. |
| Outcomes and learning | What outcomes might be observed if an intervention were carried out, what unintended effects might be identified and what learning would need to be preserved. |

The table identifies families of elements and questions for representation; it does not assert that possible relationships, capabilities or frictions have been verified. Nor does it require every component to be filled in before examining an opportunity. The case model needs to represent what is relevant, distinguish the current situation from proposed alternatives, indicate the basis for assertions and make knowledge gaps and disagreements visible. Relationships must have an intelligible meaning: a line connecting two actors does not in itself explain what they exchange or depend on.

The model evolves as knowledge and decisions evolve. Different working media can be used to maintain its structure; the [artefact specifications](../back-matter/bm-06-references-and-further-reading.md#tv-ref-040) establish that views should reuse the same underlying elements and that material changes should be traceable. Detailed formalisation of element and relationship types remains open. Chapter 11 examines how to construct, review and use the VSM.

#### One model, several views

One way to use the model is to examine it from complementary perspectives. A view selects and organises elements and relationships relevant to a question without creating another model of the system.

| VSM view | What it is used for |
|---|---|
| Value System Map | The main view, giving an overall representation of the system relevant to the opportunity. |
| Value Network Map | Focuses on actors, relationships and knowledge exchanges. |
| Collective Intelligence Map | Makes perspectives, knowledge contributions, agreements, disagreements and knowledge gaps visible. |
| Value Capability Map | Distinguishes existing capabilities from those required for particular functions or possible changes. |
| Value Flow Map | Represents flows, transitions, blockages and losses of interest to the analysis. |

For instance, the clinic's reception staff might appear in the network view because of their relationships with the administrative team, in the capability view because of the functions they might perform, and in the flow view because of their involvement in recording and transmitting requests. The three views emphasise different aspects of the same model element. If checking the information revealed that a responsibility had wrongly been attributed to reception rather than administration, the shared information would need to be corrected and the affected views reviewed, rather than maintaining three incompatible versions of the same actor.

The notion of *Value Friction* helps identify and classify relevant frictions, such as a blockage or difficulty in coordination. In the clinic, if an interruption in the handover of requests from reception to administration were established, it could be recorded as a friction; complaints about delays are not sufficient to identify it as a cause.

*Value Gap* helps compare the current situation with a desired one in its context. We can examine the difference between observed and desired appointment access without yet explaining what causes that difference or estimating the value of reducing it. These notions provide ways to analyse the VSM; they are not mandatory maps or additional models that need to be maintained independently.

### Value Architecture: how do the pieces fit together?

*Value Architecture* is a working notion for the **overall design that connects purpose, the system model, decisions, the intervention and anticipated outcomes**. The name and its ultimate scope are still evolving. In its integrating function, this architecture connects the VSM with the VCF process, so that understanding the system informs alternatives and decisions, and the questions examined during the process can guide revision of the model.

Consider the relationship between the process and the model. If the clinic study raised the hypothesis that delays relate to the way requests are coordinated, the VCF would help organise how that hypothesis should be examined and what decision the evidence would justify. The VSM would help represent the relevant relationships, capabilities, flows and knowledge gaps. If information contradicted the hypothesis, the understanding of the system would need to be revised and subsequent work reconsidered. That connection helps maintain coherence between purpose, model, alternatives, decisions and anticipated outcomes.

| Architecture element | Question it helps address |
|---|---|
| Purpose and criteria | What value do we intend to construct, for whom and under what conditions? |
| Value opportunity | Which situation, understood in its context and still requiring investigation, is the focus of the effort? |
| VCF | How should questions, testing, decisions and learning be organised? |
| VSM | Which elements and relationships in the system need to be understood and revisited? |
| Value Architecture | How can we maintain coherence among purpose, the model, the process, decisions, a possible intervention and anticipated outcomes? |

These functions are related; they do not form a sequence of stages, demonstrate causality or provide authorisation to intervene. Value Architecture replaces neither the VCF nor the VSM, and does not require an additional artefact duplicating their contents.

### Value construction capability and prospective measurement

VALUE's purpose extends beyond constructing value in a single situation. It also seeks to develop the system's **value construction capability (CCV)**: its capability to construct value repeatedly and renew the capabilities that make that possible. This is the framework's target capability, not a result automatically obtained by applying the methodology.

In the clinic, outcomes concerning access to appointments might be accompanied by an interest in capabilities such as understanding needs more effectively, connecting knowledge across teams, testing hypotheses and learning from decisions to address new situations. If an intervention were carried out later, we would need to examine what capabilities had changed and under what conditions they could be sustained or renewed. Completing records or holding meetings is not enough to conclude that CCV has increased.

The **system value index (IVS)** is a proposal for assessing aspects of value construction capability. It is an exploratory line of work, not a validated or ready-to-use measure. Its definition, dimensions, indicators, scales and weightings require further development and evaluation. CCV and IVS denote different things: one is the capability to be developed; the other would be an instrument for assessing aspects of it. IVS does not in itself measure realised value, nor is it a requirement for applying VALUE.

This distinction draws on what we learned in Sections 7.5 and 7.7 about sustainability, measurement and evaluation: having indicators is not equivalent to developing capabilities, and measuring a property does not automatically settle how it should be valued. We will revisit these questions in Chapter 17.

Figure 8.1 brings together the functions of the methodological architecture and distinguishes them from the capability it aims to develop.

![Diagram of VALUE relating value construction to an evolving overall design: purpose, opportunity, VCF as process, VSM as a single model represented through several views, decisions, possible intervention and anticipated outcomes. A separate area distinguishes CCV as the target capability and IVS as an exploratory, non-mandatory and unvalidated measurement proposal.](../../../assets/diagrams/TV-DIA-100/source/value-architecture-functions.en.svg)

*Figure 8.1. VALUE architecture: related functions and target capability. VALUE relates purpose and a value opportunity to an operational process (VCF) and a shared system model (VSM). Value Architecture is the working notion that integrates these functions, while CCV denotes the target capability and IVS an exploratory proposal for assessing aspects of that capability. The relationships imply neither a linear sequence nor guaranteed value.*

### Check your understanding

Consider three descriptions of work that might be carried out in the fictional clinic:

1. The aim is to improve timely access to appointments while respecting quality of care, clinical priority and workload conditions, and to examine whether plausible possibilities for constructing value exist in the management of requests.
2. The team wants to organise the questions it needs to answer, the examination of hypotheses and the decisions about how to proceed.
3. To address some of these questions, the team needs to represent relationships between reception, administration and request flows, including what it does not yet know.

Which architectural functions do these descriptions correspond to? How do they relate? Would separate models be needed to examine capabilities and flows, or would an IVS have to be calculated to study the opportunity?

**Reasoned answer.** The first description connects purpose and value opportunity without prescribing a solution. The second concerns the VCF: it organises the work. The third concerns the VSM: it represents the system relevant to that work. The overall architecture connects these three functions with decisions, a possible intervention and anticipated outcomes in a revisable manner. The capability and flow perspectives reuse the same model; they do not need independent copies. CCV is what VALUE seeks to develop over time, and IVS is an exploratory proposal for assessing aspects of it, not a requirement for working on the opportunity.

Having related components helps us organise the work, but does not in itself guarantee that the situation is understood rigorously, alternatives are examined appropriately or decisions are justified. The next section examines the principles that guide the use of VALUE.

## 8.3 The principles that guide VALUE

An operational process, a system model and working records help organise an intervention, but they do not in themselves guarantee that the questions asked are relevant, that hypotheses are tested or that a decision is justified. The methodology needs to make explicit the principles that guide that work.

The [integrated VALUE design](../back-matter/bm-06-references-and-further-reading.md#tv-ref-039) sets out ten **guiding methodological principles**. These are design commitments of the framework: they guide how we understand a situation, examine alternatives, decide, act when appropriate and learn. They are not demonstrated scientific laws or conditions whose mere fulfilment guarantees value construction.

To help readers understand them, we will present them in four thematic groups, preserving their names and sequence. The groups are not VCF stages. Several principles may guide the same activity or decision at once, and they may be applied again as the system's conditions or available knowledge change.

### Situated understanding

**1. Understand before prescribing.**

Do not choose a solution before understanding the context and the [value opportunity](../../../glossary/en/value-opportunity.md). Prior understanding helps us recognise the need to be addressed, the aspects of the system involved and the questions that remain open. A request for a particular solution may contain a useful hypothesis, but it does not establish that the solution is the most suitable one.

In the fictional clinic, complaints about delays warrant examining when and where they arise, who is affected and what is not yet known about their possible causes. Suspected coordination difficulties are not sufficient grounds for deciding which tool to purchase or which process to modify.

Understanding before prescribing does not mean requiring complete certainty or conducting unlimited analysis. The understanding required depends on the decision to be supported. It may be sufficient to justify a more detailed study but not an intervention. Recognising that distinction allows work to continue without conflating the investigation of a possibility with the selection of a solution.

**2. Value is contextual.**

Specify who considers which outcome valuable, over what time horizon and under which constraints. As we learned in Chapters 6 and 7, describing an outcome as an improvement is not enough: we need to clarify the criteria and perspectives from which it is evaluated, and the conditions in which it has significance.

Suppose that someone proposed evaluating appointment access using average waiting time. A possible reduction in waiting time could be important, but it would not, in itself, answer questions about access for patients with clinical priority, quality of care or staff workload. A single alternative might have different consequences for different [stakeholders](../../../glossary/en/stakeholder.md).

The intention to construct value therefore needs to specify which outcomes matter, whom they affect and which conditions must be preserved. An improvement in one indicator is not assumed to compensate for harm in another. Binding constraints, such as the clinic's clinical prioritisation criteria, do not become negotiable preferences merely because other benefits are being considered.

**3. The system matters.**

Analyse the relevant actors, knowledge, capabilities, relationships, flows and blockages, not isolated departments or technologies alone. System elements may contribute to an outcome through their relationships; the behaviour of the whole cannot be inferred merely from assuming that an individual component performs better.

If requests accumulated at reception in the clinic, we would want to understand the functions performed there, the relationships with administration, the availability of information and the conditions other teams need to satisfy. Acquiring a resource would not demonstrate that the system had developed the [capability](../../../glossary/en/system-capability.md) needed to address the delays.

As we saw in Section 8.2, the [Value System Model (VSM)](../../../glossary/en/value-system-model.md) guides the representation of what is relevant to questions about the opportunity. We do not need to represent the entire clinic or treat every relationship as a demonstrated cause. We need to delimit the system and examine the relationships that may matter to understanding and transforming the situation.

**4. Knowledge must be connected.**

Bring complementary perspectives together and make disagreements and knowledge gaps visible. No individual participant necessarily has access to all the information needed to understand a situation. Connecting knowledge involves relating contributions to the questions guiding the work, retaining their provenance and distinguishing what is documented from what is inferred or assumed.

Those who process appointment requests may contribute knowledge of the reception process; healthcare professionals may contribute knowledge of care conditions and priority rules; and patients may contribute knowledge of the difficulties they encounter and the consequences of waiting. If their perspectives differed on where delays originate, the disagreement should be retained as a question to examine rather than concealed by an apparently conclusive summary.

Bringing participants together or sharing documents does not guarantee shared understanding, identification of all constraints or sufficient evidence. Nor does everyone have the same authority to decide. The aim is to develop a representation that makes contributions, gaps and disagreements intelligible, identifies what needs testing and clarifies what further work is worthwhile.

### Testing and decision-making

**5. Alternatives are hypotheses.**

When proposing an alternative, make explicit what would need to be true for it to contribute to the intended outcomes and what evidence might support or contradict that expectation. A proposal is a possibility for transformation whose behaviour and consequences still need to be examined, not a confirmed prediction.

Suppose someone proposed changing how outstanding appointment requests are followed up. Examining that alternative would involve asking how it might improve access, what capabilities and conditions it would require, what unintended effects might occur and what information would justify reconsidering the hypothesis. If evidence suggested that the difficulty arose from other conditions rather than the follow-up process, the proposal might no longer be justified.

The plausibility of an alternative makes it worth examining; it does not establish that the transformation is accessible, that its outcomes are reachable or that its anticipated value will be realised. Testing should make it possible to retain, modify or reject the alternative, rather than merely collecting arguments in favour of a solution selected in advance.

**6. Decisions must be traceable.**

Record the criteria, evidence, uncertainty, accountable decision-maker and reasons supporting the decision. A traceable decision allows us to reconstruct why it was considered appropriate, what was known at the time, what questions remained open and what activities fall within its scope.

If an option for following up appointment requests were selected, for instance, it should be clear what has been decided and which action, if any, has been authorised. Selection, authorisation to develop the design, authorisation of operational preparations and authorisation to execute are not equivalent. The scope of an authorisation cannot be extended by inference. We will examine how this distinction is retained in the lifecycle records (Section 8.4) and how it guides decisions (Section 8.6).

Documenting a decision does not establish that it is correct. It makes it possible to examine the grounds for it and revisit it when knowledge changes. If information used to justify it proves insufficient, the previous decision should be preserved together with the reasons for revising it and the person responsible. The [artefact specifications](../back-matter/bm-06-references-and-further-reading.md#tv-ref-040) establish this retention of provenance, identity, status and history.

Understanding before prescribing and examining alternatives do not require deferring a decision indefinitely. Traceability helps justify the next legitimate action, including reframing, deferring or stopping the work.

### From action to learning

**7. Execution and adoption matter.**

A design or recommendation is not a realised outcome. If an intervention is authorised and undertaken, we need to understand what was actually done, under which conditions, how the change was incorporated into the system's operations and what outcomes were observed.

Consider the hypothetical possibility of introducing an appointment-management tool. Having a documented proposal, purchasing the tool or even installing it would not demonstrate that people use it in their work or that the clinic operates as anticipated. If teams incorporated the tool into their activities, the outcomes would still have to be examined, including what happens to appointment access, clinical-priority access and workload. Adoption itself does not establish that these outcomes are valuable.

This distinction helps relate anticipated value to [realised value](../../../glossary/en/realised-value.md) and examine the intervention's possible effects. It does not mean that every VALUE engagement must culminate in execution. An opportunity may be reframed or rejected on justified grounds, and the team may acquire knowledge while studying it. In that case, we should describe the progress actually made, not outcomes of an intervention that has not been undertaken.

**8. Learning means changing capability.**

The organisational learning that VALUE seeks to support must be capable of informing changes in practices, criteria, tools or relationships, rather than simply accumulating documented information. The aim is to develop the system's ability to act, understand, decide and adapt in future situations.

During the clinic study, participants might discover that they need to distinguish sources of information about delays more clearly. Learning from that finding could lead to revising how records are collected and examined, or how knowledge from different teams is connected. Such learning can occur before a decision to intervene. If an authorised intervention were later undertaken, examining its outcomes and effects could provide another kind of learning, based on what was observed during execution.

It is important to distinguish having information, developing a new understanding and actually changing a system capability. Recording a lesson does not in itself demonstrate that value construction capability (CCV) has changed. We would need to examine how the learning has been incorporated and under which conditions it can be used or renewed in subsequent situations. No particular capability level is presumed to have been attained.

### Supporting tools and limits on claims

**9. Technology and AI support the process.**

Digital tools and artificial intelligence can help organise information, consult records, connect knowledge contributions, formulate questions and examine hypotheses. They do not replace human verification, judgement or responsibility. Their use should preserve the provenance of claims incorporated into the work and allow those claims to be reviewed.

If an AI tool were used in the clinic to summarise information about delays, its response might help identify questions worth investigating. Before incorporating a conclusion into the VSM or using it to support a decision, however, we would need to examine its provenance, check that it represents the available information accurately and recognise possible errors or gaps. A tool-generated response does not itself establish the cause of the delays or confer authority to decide what to do. In particular, work on appointment management does not imply automating clinical decisions or changing clinical priority rules.

The methodology can be applied without specific software. The role of technology depends on its contribution to the functions of the work, without reducing VALUE's operations to the features of a product. Later we will examine how to use manual and digital working media coherently.

**10. Claims must not exceed the evidence.**

Do not assume that having more information, alternatives or capabilities automatically produces greater value, or assert causal relationships without appropriate evaluation. Distinguish what is observed, what is reasonably inferred, what is assumed or anticipated and what remains unknown.

If, in a hypothetical scenario following an authorised intervention, waiting times in the clinic decreased, that observation would not be sufficient to attribute the improvement to the intervention. We would need to examine what was measured, against which reference situation, whether conditions were comparable and what other explanations might contribute to the change. The outcome would also need to be evaluated from relevant perspectives and against relevant criteria, including whether clinical priority and working conditions had been preserved.

A lack of information about harm is not evidence that no harm exists. The strength of a claim should match the knowledge and evidence available. Applying VALUE does not in itself establish that the framework produced an outcome, just as the outcomes of an intervention are not sufficient to validate TGCV's scientific hypotheses.

### Check your understanding

Imagine a meeting about the fictional clinic. One participant says:

> “Since there have been complaints and coordination is suspected, let's purchase a new tool; an AI-generated summary confirms it is the best option, so once we agree on it we can announce that access has improved.”

Another participant asks about possible effects on clinical priority and workload and acknowledges that the quality of available records is unknown.

Identify at least four relevant VALUE principles, explain which claims are unsupported and suggest how you would reframe the next step without introducing additional assumptions.

**Reasoned answer.** The principles complement one another and reveal several problems in the reasoning:

- **Understanding the system and connecting knowledge (principles 1, 3 and 4).** Complaints and the suspected coordination difficulty do not establish the cause of the delays. Information needs to be gathered and examined, including relevant perspectives and the quality of the records.
- **Contextual value (principle 2).** Clarify what improving access means for the people affected, over what timeframe and under which conditions; preserve clinical priority, quality of care and a sustainable workload.
- **Alternatives as hypotheses (principle 5).** The suggested tool is a possibility to examine, not a predetermined solution. Identify what would need to be true for it to contribute to the purpose.
- **Technological support and evidence (principles 9 and 10).** An AI-generated summary does not itself confirm that the tool is appropriate. Its claims need to be checked against sources and evidence relevant to the situation.
- **Traceable decision-making (principle 6).** Justify the proposed further inquiry or possible design work, what knowledge is missing, who may decide and what is actually authorised.
- **Execution, adoption and learning (principles 7 and 8).** Agreeing to purchase a tool does not demonstrate adoption, an observed outcome or a change in capability. Learning can take place while investigating the opportunity, without having executed an intervention.

A reasonable next action would be to frame and understand the opportunity better, examine the available information and determine what evidence is missing to justify a decision. We cannot yet conclude that the tool should be purchased or claim that access has improved. The example shows how all ten principles can guide the work together, rather than belonging exclusively to particular phases.

Having understood the methodological principles that guide VALUE, we need to examine how the [VCF](../../../glossary/en/value-construction-framework.md) organises questions, records, the working process and decisions. That is the purpose of the next section.

## 8.4 The VCF lifecycle: ALIGN as entry and governance, followed by six phases

The principles we have just examined guide reasoning throughout a VALUE intervention. The [Value Construction Framework (VCF)](../../../glossary/en/value-construction-framework.md) expresses that orientation as a lifecycle that helps connect the questions asked, the knowledge acquired, the alternatives considered and the decisions made.

To understand it, we should distinguish two aspects: the **functions of the work**, organised through ALIGN as entry and six reference phases, and the **methodological records**, which preserve and connect the information and reasoning supporting the work. A phase does not simply consist of completing a record, and having a record does not demonstrate that the corresponding function has been performed adequately.

### ALIGN: align before committing

Return to the fictional clinic. Before beginning an inquiry into the delays, we need to clarify what we intend to achieve, the limits of the work, who should participate and who may make the decisions that will be needed.

**ALIGN — Align on value** establishes entry and governance for the work: what value are we seeking, for whom, and what decision needs to be supported? Alignment means making explicit and sufficiently agreeing the purpose, scope, key stakeholders and affected groups, value criteria, constraints and decision responsibility. In the clinic, the purpose of improving appointment access needs to coexist with quality of care, existing clinical prioritisation criteria and sustainable working conditions.

This agreement provides a reference for guiding questions and judging whether an alternative or decision serves the purpose. It does not imply that the opportunity has been adequately understood, that a solution has been agreed or that its execution has been authorised. The purpose and conditions of the work may need to be revisited as knowledge develops or circumstances change.

ALIGN is documented through a single record, **A1 — Value Intent**, which maintains that intent and its conditions throughout the work. ALIGN is not a seventh phase of the lifecycle, nor does the need for alignment disappear once inquiry begins. Chapter 9 examines how the mandate is established, documented and revisited.

### Six questions, six functions of the work

The [integrated VALUE design](../back-matter/bm-06-references-and-further-reading.md#tv-ref-039) establishes six reference phases of the VCF, explicitly retaining decision-making between design and possible execution. The table presents the guiding question for each phase and the minimum information its work aims to produce.

| Phase | Guiding question | Function and minimum output |
|---|---|---|
| **SENSE — Sense and discover** | What is happening, and which opportunity deserves attention? | Examine signals, needs, context, affected people and open questions; frame a contextualised opportunity worth understanding. |
| **CONNECT — Understand and integrate** | How does the system work, and what knowledge needs to be connected? | Develop a shared representation of the relevant system: actors, capabilities, relationships, flows, frictions and gaps in knowledge and evidence. |
| **DESIGN — Design alternatives** | What plausible options could address the opportunity? | Formulate alternatives, value hypotheses, assumptions, risks and preliminary designs, making explicit the conditions that need testing. |
| **DECIDE — Decide with evidence** | What option or test is justified now? | Make and document a justified decision in light of criteria, evidence, uncertainty and authority: investigate further, continue designing, test if authorised, reformulate, defer or stop. |
| **ACT — Act and adopt** | What is needed to put the decision into practice? | Only with explicit execution authorisation, specify the plan and responsibilities, and record delivery, conditions, deviations, adoption and observable outcomes. |
| **LEARN — Learn and renew** | What have we learnt, and what needs to change in the system's capability? | Review learning against intent and criteria, observed outcomes if any, limitations, capabilities to renew and the decision about how to proceed. |

The order **SENSE → CONNECT → DESIGN → DECIDE → ACT → LEARN** describes a reference path. It does not imply that every intervention must complete it or that a phase is definitively closed when another begins. While designing an alternative, for example, we may find that some system relationships are not yet understood and need to revisit CONNECT.

The distinction between DESIGN, DECIDE and ACT is essential: designing an alternative is not equivalent to deciding that it should be undertaken or authorising its execution.

In the fictional clinic, the principles examined in Section 8.3 guide all six functions together. Understanding the access difficulty helps identify which system to study; representing it helps formulate alternatives in light of relevant relationships and constraints; testing hypotheses informs the decision. If an intervention were justified and authorised, its outcomes could be observed and learnt from. Learning acquired during inquiry may also justify reconsidering the opportunity or stopping work before execution.

### The eight canonical artefacts: what knowledge is retained

The lifecycle needs to retain information that can be examined, updated and connected. In this methodological context, an **artefact** is the record that maintains the information and reasoning associated with a function of the work, with identity and traceability. It need not be a file, printed form, screen or document of any particular format.

A working template can help create or consult a record; a map may represent part of its content. What matters is retaining a common reference to that information. A value intent, for instance, may be expressed through a visual template and consulted in a document without maintaining two independent intents.

VALUE normalises eight artefacts according to their management functions. The table retains their canonical names and explains what information they maintain and how they relate to the lifecycle.

| Artefact | Function | Relationship to the VCF |
|---|---|---|
| **A1 — Value Intent** | Make explicit what is sought and for whom, the criteria, scope, conditions and constraints, and the decision to be supported. | ALIGN; a revisable reference for understanding the opportunity, comparing alternatives and examining outcomes and learning. |
| **A2 — Value Opportunity Brief** | Frame the opportunity in context: signals, needs, affected people, sources, possible effects, open questions and assumptions. | SENSE; informs the questions and scope of the system model. |
| **A3 — Value System Model (VSM)** | Represent the system relevant to the opportunity, its elements and relationships, capabilities, perspectives, flows, conditions and gaps, distinguishing current and proposed situations. | Mainly CONNECT; evolves throughout the lifecycle through one model with shared views. |
| **A4 — Value Hypothesis & Options Record** | Retain alternatives, value hypotheses, assumptions, required capabilities, disconfirmation conditions, risks and anticipated effects. | DESIGN; connects the opportunity and model with examination of alternatives through evidence. |
| **A5 — Evidence Record** | Relate claims and hypotheses to evidence sources, methods, quality, limitations, contradictions, states and gaps. | Transversal to all phases, especially DESIGN and DECIDE. It is not an additional phase. |
| **A6 — Value Decision Record** | Retain criteria, alternatives considered, relevant evidence and uncertainty, reasons, the accountable person, authorised scope and review conditions. | DECIDE; documents what has been decided and which next action, if any, is explicitly authorised. |
| **A7 — Value Blueprint & Delivery Plan** | Develop the option's design where appropriate and authorised, specifying changes, capabilities, resources, dependencies, responsibilities, risks and intended measures. With explicit execution authorisation, maintain the plan and the record of actual delivery and deviations. | DESIGN and ACT, with different states and a single record retaining identity and history. |
| **A8 — Value Learning Record** | Record learning, compare observed outcomes if any with intent and criteria, examine effects and attribution limits, and inform which capabilities require renewal and how to proceed. | LEARN; learning may prompt revision of other records and decisions. |

The correspondence is functional, not a rigid assignment of one artefact to each phase. It does not create eight tasks that must be completed in order. Records may be partial or under review; what matters is what they allow us to understand and the grounds on which they support the relevant decision.

According to the [artefact specifications](../back-matter/bm-06-references-and-further-reading.md#tv-ref-040), each record must have a stable identity, with its version, state, accountable person, date, provenance, relationships to other records and history of material changes. It also needs to distinguish an observation, its source, an inference, a hypothesis, an assumption, a decision and an observed outcome. These controls allow us to recover what knowledge was available and what remains unknown, without turning a documented record or one accepted for the case into a universally validated claim.

Normalisation distinguishes records from the means used to develop and consult them. For example, a technique for exploring signals can help identify information relevant to A2; a scenario exploration tool can help examine the hypotheses in A4, without its output in itself constituting validated evidence; an option comparison table can assist the reasoning recorded in A6; and a report can communicate information derived from the records to others. In each case, the means serves a methodological function rather than constituting a new canonical information source. Its suitability depends on the situation and the decision to be supported; none is compulsory merely because VALUE is being applied. Subsequent chapters introduce relevant techniques and tools when explaining the functions they serve.

### An evolving model and transversal evidence

Two artefacts show why the lifecycle should not be understood as a chain of documents closed in succession.

**A3 — VSM** is particularly important in CONNECT, when work focuses on understanding the system. But the [Value System Model](../../../glossary/en/value-system-model.md) is not fixed when DESIGN begins. It may need revising when a required capability is identified for an alternative, a hypothesis is examined, a decision is made or learning occurs from an intervention. The model's views, examined in Section 8.2, reuse the underlying elements; a relevant update changes the shared model rather than creating a new VSM for each phase.

In the clinic, suppose a coordination relationship between two teams had initially been included in the VSM as a hypothesis. If information emerged during the study that contradicted it, that evidence should be retained and the represented relationship reconsidered, along with the hypotheses or alternatives that depend on it. The model and decisions benefit from preserving the provenance and state of knowledge.

**A5 — Evidence Record** serves precisely this transversal function. It can connect a claim about the opportunity to a source from SENSE, inform the system representation in CONNECT, support or contradict hypotheses in DESIGN, inform decisions in DECIDE, and document observations from execution or subsequent learning when available. It does not constitute an additional validation phase that begins after DESIGN. Examining evidence is an activity that can occur throughout the lifecycle.

Traceability connects the records. The minimum documentary reference chain, for example, can be expressed as follows:

**A1 → A2 → A3 → A4 ↔ A5 → A6 → A7 → A8**

These connections show provenance and information dependencies, not strict temporal order or causality. A4 connects alternatives and hypotheses with the opportunity and the model; A5 allows the evidence supporting or contradicting them to be examined; A6 grounds the decision in the relevant criteria and evidence; A7 refers to the decision authorising the work that may be carried out; and A8 connects learning to the original intent and criteria, decisions and what was actually observed. A5 may inform any artefact, A3 evolves and learning may prompt a new review of A1, A2, A3 or other records.

In particular, A5's position in this reference chain must not be interpreted as the point at which evidence starts being gathered. Missing information is not recorded as favourable evidence, and a documentary link between a decision and an outcome does not establish that the decision caused the outcome.

### Design, authorisation, delivery and learning

The relationship between DECIDE and ACT deserves particular attention. An option may have been selected because developing its design seems worthwhile, but selection alone does not authorise any subsequent activity. The competent authority must specify what action is permitted, within which scope and under what conditions.

**A6 — Value Decision Record** preserves this distinction. **A7 — Value Blueprint & Delivery Plan** maintains a single design and plan whose status depends on what has been authorised. We can distinguish the following situations:

| Situation | Implication for A7 and the work |
|---|---|
| An option is selected without authorisation for further work | A6 records the selection; this does not permit design development, operational preparation or execution. |
| Development of the design is explicitly authorised | A7 can be developed as a proposal within the permitted scope. ACT does not begin. |
| Specified operational preparations are authorised | A6 delimits the permitted preparations; A7 remains a proposal until execution is authorised. |
| Execution of the intervention is explicitly authorised | A7 now contains the authorised design and plan, preserving identity and history. ACT is limited to the authorised scope, resources, conditions and safeguards. |
| If the intervention is carried out | Update A7 with what was actually done, deviations from the plan, conditions, adoption and acceptance evidence. Completing tasks does not in itself demonstrate a valuable outcome. |

Maintaining one A7 allows continuity between what was proposed, authorised and delivered to be recognised without recreating a copy of the design that loses its relationships and rationale. An authorised plan is not a record of completed execution; and delivery, even when accepted against the plan, requires examination of its outcomes and value.

Learning is documented in A8. If the clinic team developed a better-founded understanding of the opportunity during inquiry, that learning could be used even without executing an intervention. But there would be no observed outcomes of an intervention that had not taken place. If an authorised intervention were carried out, we would want to examine its outcomes against intent and criteria, consider intended and unintended effects and attribution limits, and decide what to maintain, adapt, revisit or stop.

Figure 8.2 relates the entry and governance function, the six reference phases and the canonical records.

![ALIGN, separate from the six-phase reference route, is associated with A1; SENSE with A2, CONNECT with the evolving A3 model, DESIGN with A4, DECIDE with A6 and LEARN with A8. A5 provides transversal evidence, especially to design and decision; A7 connects proposal, authorised plan and actual delivery as one artefact. ACT requires explicit execution authorisation. Revisiting, not proceeding or stopping are alternatives, and learning can occur without execution.](../../../assets/diagrams/TV-DIA-101/source/vcf-lifecycle-artefacts.en.svg)

*Figure 8.2. The VCF lifecycle and its artefacts. ALIGN establishes entry and governance for VCF. The six phases relate guiding questions to reference records without making progression compulsory. The A3 model evolves, A5 maintains evidence across the lifecycle, and A7 retains one identity from proposal to authorised plan and the record of work actually carried out, if execution is authorised and occurs.*

### Check your understanding

Consider the following questions about the fictional clinic study. They are deliberately out of order. Match each question to the canonical artefact that maintains the relevant information and its function in the lifecycle.

| Question |
|---|
| **a.** What next action is justified, based on what evidence and constraints, and what is explicitly authorised? |
| **b.** Which elements, existing rules, relationships and request flows are involved, and what information is missing? |
| **c.** What should improve, for whom, using which criteria, and who could decide? |
| **d.** What has been learnt from investigating the opportunity and, if there were genuinely observed outcomes, what could they teach us against the criteria? |
| **e.** Which claims are supported, by which sources, and what contradictions and gaps remain? |
| **f.** What is the access difficulty, what is known, who is affected, and what needs investigating? |
| **g.** How would a possible test be specified, and what work could be carried out only if the competent authority authorised it? |
| **h.** What alternatives might address the opportunity and under what hypotheses, conditions and risks? |

Suppose also that, in this hypothetical situation, an option had been selected and the competent authority had explicitly authorised only development of its documentary design. Evidence gaps remain and execution has not been authorised. Which records could be maintained or developed, which might need revising, and what actions or claims would not be warranted?

**Reasoned answer.**

| Question | Record and function |
|---|---|
| a | A6 — DECIDE. Retain the decision, its grounds and authorised scope. |
| b | A3 — mainly CONNECT. Understand the system through a model that can be revisited throughout the lifecycle. |
| c | A1 — ALIGN. Establish the value intent and working conditions. |
| d | A8 — LEARN. Record learning and distinguish it from observed outcomes of a possible intervention. |
| e | A5 — transversal. Relate evidence to claims from any phase. |
| f | A2 — SENSE. Frame the opportunity and the questions worth understanding. |
| g | A7 — design and, only with execution authorisation, the plan and record of delivery. |
| h | A4 — DESIGN. Formulate testable alternatives and hypotheses. |

The limited authorisation permits development of A7 as a documentary proposal within the permitted scope. If knowledge gaps affect hypotheses about the option, they need to be examined in A5 and the hypotheses revisited in A4; if they affect the understanding of the system, A3 may need updating. New information may require reconsideration of the opportunity, value intent or decision recorded in A6. Revisiting those records does not require duplicating the model or creating another evidence source.

In this situation, authorisation for operational preparations cannot be inferred, nor can ACT begin. Execution outcomes that do not exist cannot be recorded in A8. Learning acquired during the study can be recorded, however, and reasons given for further work or for reformulating, deferring or stopping the intervention.

The exercise shows that reconstructing the lifecycle involves more than remembering a sequence of names. It requires understanding how questions, records and decisions relate, and how they can be revisited as available knowledge changes. The next section examines iteration, feedback and non-linear progression in the VCF in more depth.

## 8.5 Iteration, feedback and non-linear progression

### From a reference route to revisable work

The operational lifecycle presented in the previous section organises work around distinct functions. Its reference route helps us understand which questions need to be addressed and how the records that underpin decisions relate to one another. However, it does not prescribe an invariant sequence of activities. We may begin to formulate a hypothesis about an alternative and discover that we need to understand a relationship within the system more thoroughly; by examining that relationship, we may realise that the opportunity we originally framed needs reformulating.

The iterative nature of the [VCF](../../../glossary/en/value-construction-framework.md) lies precisely in the possibility of revisiting work when the grounds on which it rests change. This does not necessarily mean repeating an entire phase, but identifying the part of the reasoning worth reconsidering. Non-linear progression here refers to the order in which methodological work is developed and revisited, not to the mathematical properties of a function or to the transformation trajectories of a system studied in Part I.

It is useful to distinguish two related meanings of feedback:

- In methodological work, observations, discrepancies, additional information and learning can be fed back into reasoning and modify questions, assumptions, models, alternatives or decisions. This feedback can occur before any intervention is carried out.
- In the system of interest, a [feedback loop](../../../glossary/en/feedback-loop.md) is a structure of causal relationships in which effects feed back into the processes or conditions from which they arise, as discussed in Section 1.5. Identifying such a loop requires substantiating these relationships, rather than merely establishing that a team has reconsidered its model.

For example, discovering that an information source cannot answer a question about appointment management may lead the team to revisit that question. This changes what the team can substantiate about the system, but does not demonstrate a change in the clinic's operation or the existence of a causal loop within it. On the other hand, if a duly authorised intervention is carried out, its observed outcomes may provide knowledge that prompts reconsideration of the work. Even then, the methodological return does not in itself establish the causal nature of the effects.

### When reconsideration is appropriate

The [integrated VALUE design](../back-matter/bm-06-references-and-further-reading.md#tv-ref-039) identifies three circumstances that may warrant reopening a phase: the emergence of new evidence, a change in context and the loss of support for a critical assumption.

New evidence need not be contradictory. It may confirm a claim, enrich it, specify the conditions under which it is valid or reveal that its basis is weaker than previously thought. In some cases, it does not materially affect the question or decision under consideration.

The [context](../../../glossary/en/context.md) may also change while work is under way. An alternative that appeared feasible under certain conditions may require reassessment if resources, available capability, constraints or stakeholder needs change. This does not mean that all previous alternatives cease to be relevant.

An [assumption](../../../glossary/en/assumption.md) warrants particular attention when an important claim or decision depends on it. If that assumption is no longer supported, what relies on it must be reconsidered. Calling an assumption into question does not establish that its opposite is true; it may simply mean that the information available no longer warrants provisionally treating it as valid.

Consider three hypothetical situations relating to the fictional clinic case.

| Circumstance | Illustrative situation | What to examine |
|---|---|---|
| New evidence | An authorised review of record quality reveals that the status or hand-off time of some requests cannot be reconstructed. | Record the limitation in A5. Examine which A2 questions and A3 components depended on that information, as well as any hypotheses or decisions based on it. |
| Change in context | The availability of administrative staff for appointment management changes materially within the relevant horizon. | Review the affected capability and dependencies in A3 and the alternatives in A4 that relied on previous conditions. Examine A1, A6 and A7 if their criteria, decisions or plans are affected. |
| Critical assumption called into question | The case includes adequate handling of planned and unplanned absences as a working assumption. Information emerges that challenges this assumption. | Record the information and its scope in A5; reconsider the assumption in A2 and the relevant capabilities and interdependencies in A3. Determine whether any hypothesis or decision materially depends on the assumption. |

These situations are illustrative variants, not findings of the case or observations of a real clinic. Nor do they warrant inferring a cause of delay, a loss of quality of care or the desirability of a particular intervention. The three reasons for reconsideration may overlap: new evidence, for example, may challenge an assumption about available capability.

What matters is not simply that new information has appeared, but **what it changes in relation to the purpose, criteria, hypotheses, conditions and uncertainties of the work**. To determine this, we need to consider the information's scope, provenance and relevant conditions, comparing them with the grounds for the claims we intend to revisit.

### Revisiting the affected functions and records

The iterative nature of the VCF becomes meaningful when we can determine which functions need to be revisited. There is no reason to reopen the immediately preceding phase automatically: the issue affected may require reconsidering a much earlier function or merely examining a specific hypothesis.

Suppose a discrepancy emerges about a system's capability. If it affects our understanding of the relationships between demand and resources, we need to revisit the CONNECT work and update the model where appropriate. If it changes hypotheses about an alternative, the DESIGN work also needs examination. If the discrepancy affects the criteria that justified the intervention, ALIGN may need reconsideration. And if it undermines a decision, that decision itself must be revisited, even if the remaining work is still valid.

The artefacts presented in Section 8.4 allow us to examine these dependencies.

| If there is a change in… | A question worth asking is… |
|---|---|
| The purpose, criteria or conditions of the mandate | Which aspects of A1 need reconsideration? |
| The framing of the opportunity, discovery questions or assumptions | What needs to be specified or investigated again in A2? |
| The understanding of capabilities, relationships, flows or constraints | Which elements or views of the same VSM (A3) need to be examined or updated? |
| The basis for a hypothesis or an alternative | Which formulation, assumption or comparison criterion in A4 needs revisiting? |
| The information underpinning claims | What evidence, limitation, discrepancy or provenance should be added to A5, and to which claims does it relate? |
| The grounds or scope of a decision | Which reasons, conditions or authorisations in A6 need re-examination? |
| The conditions of a proposal or plan | Which elements of A7 need adjustment, and which activities are authorised? |
| Knowledge acquired during the work or from observed outcomes | What learning is worth recording in A8, and which earlier questions does it invite us to revisit? |

The table does not prescribe a mandatory route. A5 provides evidence to any phase and A3 evolves with knowledge of the system; neither needs to be duplicated because the team returns to a question. Examining a dependency does not mean that all related records need modifying. A review may confirm that the purpose, the representation of part of the system or an alternative remains sufficiently well grounded. Recording that conclusion allows us to retain what remains useful.

### Versioning without erasing reasons

For a review to contribute to the coherence of the work, we need to distinguish the current record from its previous states and be able to reconstruct the reasons for its evolution. The [artefact master specifications](../back-matter/bm-06-references-and-further-reading.md#tv-ref-040) establish common fields and traceability rules for this purpose. Their usefulness does not depend on implementing a particular digital tool.

When an existing artefact is updated, its identity is retained; the corresponding version and status, the date and person responsible for the update, the provenance of the information, what changed and why are recorded. Links identify which other records rely on that information or warrant review. If the repercussions of the change are not yet understood, the open question should be made explicit rather than presenting a pending review as accepted.

Adding evidence to A5 is therefore different from modifying a hypothesis in A4. The former record captures the source, what it contributes and its limitations; the latter reflects the implications of that evidence for the formulation of the hypothesis, once examined. If evidence conflicts, relevant disagreements need to be preserved alongside the reasons why an interpretation is or is not worth maintaining.

Similarly, a decision in A6 may be placed under review, retained, withdrawn or superseded by another duly substantiated decision. The earlier decision, its criteria, the conditions under which it was issued and the reasons for the change must never silently disappear. A reference to an earlier version makes it possible to reconstruct the evolution of reasoning without treating that version as another parallel source of truth. The VSM views are kept consistent with the model from which they derive.

This way of working enables us to distinguish changes already made from those under consideration and those not yet warranted. Preserving history is not about accumulating copies but about keeping the relationship between the knowledge available at each point and the decisions made on that basis intelligible.

### Application: selective review in the clinic

Let us return to the [fictional case of improving access to appointments](../back-matter/bm-06-references-and-further-reading.md#tv-ref-041). Before choosing an intervention, the team wants to understand where pending requests accumulate. To do so, it provisionally assumes that the records will enable the status of each request to be identified at the relevant stages.

Suppose a legitimate, limited review of data quality reveals that, for certain requests, the recorded information cannot be used to reconstruct their situation. The finding is hypothetical and concerns the suitability of an information source. It does not demonstrate a blockage at a particular point or that a specific alternative will reduce delays.

Figure 8.3 represents this selective review of reasoning in light of the new information.

![An assumption about record coverage is confronted with hypothetical new information that some request states cannot be reconstructed. A5 records the limitation; examining dependencies may prompt revisiting questions and the same VSM in A2/A3 and, if dependent on the assumption, A4 hypotheses or an A6 decision. Identities, versions, sources and reasons are retained. The work may continue investigating, be revisited, deferred or stopped without authorising execution.](../../../assets/diagrams/TV-DIA-102/source/selective-review-new-evidence.en.svg)

*Figure 8.3. Selective review in light of new evidence. New information can call an assumption into question and require particular questions, models, hypotheses or decisions to be revisited. Review is selective, retaining provenance, identity, versions and reasons; it neither requires restarting the lifecycle nor authorises execution.*

We can examine the repercussions of this information without restarting the entire lifecycle.

| Before considering the new information | Justified revision or open question | What to retain |
|---|---|---|
| A5 identifies the sources worth checking and the provisional assumption about record coverage. | Add the quality review, its scope, provenance and limitations. Distinguish claims that can be retained from those that remain unconfirmed. | The same A5, its previous version and links to the affected assumptions; date, responsible person and reason for review. |
| A2 asks where requests accumulate; A3 represents the flow and information needed to understand it. | Revisit the SENSE questions and the relevant representation in CONNECT. Specify which data are missing, which parts of the model depend on them, and which sources or questions might enable further examination. | The earlier formulation of the questions and the same VSM, with its views, history and explicit gaps. |
| A hypothesis or alternative might depend on identifying status and hand-offs. | If this dependency exists, revisit A4 in DESIGN and identify what requires further examination; do not automatically reject all options. | The original formulation, its assumptions, grounds and reasons for any eventual modification. |
| In this hypothetical situation, no intervention has been selected or authorised. | Do not assume that A6 or A7 is complete or begin ACT. If, in another situation, a decision relied on the information called into question, review its grounds and scope with the competent authority and adjust A7 only where appropriate. | The state of the decision and, when there are prior decisions, their reasons, limits and conditions. |

The value question motivating the study may remain relevant: nothing in the situation described necessarily requires A1 to change. What changes is the basis for certain inferences about the system. The immediate result is a limited review of questions, evidence and representations, together with examination of their implications for dependent hypotheses or decisions.

If further investigation is authorised within the established scope, it may be reasonable to seek another legitimate source or reformulate the question so that it can be answered with the available information. If sufficient evidence is unavailable, the decision may be deferred or the work stopped. What is not warranted is presenting missing information as favourable evidence.

### Learning, decisions and limits of iteration

Revisiting work may open possibilities that had not previously been considered, but **being able to progress is not equivalent to being justified or authorised to do so**. If a material condition of an earlier decision changes, the people responsible for deciding must review its grounds and the scope of authorisation before extending work to different activities. A7 can remain a documentary proposal; a further review of the model or evidence does not authorise ACT or operational preparations outside the mandate.

Learning can also occur during SENSE, CONNECT or DESIGN. Such learning may change questions, assumptions or representations without changes having occurred in the system under study. Where outcomes from an authorised intervention exist, A8 enables them to be related to the agreed criteria and records what has been learned, with the corresponding limitations. This information may lead to reconsideration of the value intent, the opportunity, the model, hypotheses or another decision. Not all feedback warrants another intervention, nor can every observed outcome be attributed to the application of VALUE.

The possibility of undertaking further iterations does not guarantee better understanding, greater capability or value construction either. A problem may remain unresolved, and the reasoned decision may be not to continue.

### Learning activity

Consider again the hypothetical situation involving the review of appointment request records.

1. Distinguish the review finding, the initial assumption and a conclusion that would not be warranted.
2. Identify the dependency between at least two records and explain which VCF questions or functions you would revisit.
3. Explain what information you would add, what you would retain from earlier versions and which activity is not authorised by the finding.
4. Have we identified a causal feedback loop in the clinic or are we revising methodological work? Justify your answer.

**Reasoned answer.** The hypothetical review identifies a limitation in reconstructing the status of certain requests using that source. The initial assumption was that the records would enable this. We cannot conclude that the cause of delays has been identified, that an alternative is feasible or that it will produce benefits.

A5 should incorporate information about source quality and link it to the A2 questions and A3 model elements that depend on the coverage assumption. SENSE and CONNECT may require further work; DESIGN need only be revisited where its hypotheses or alternatives are affected. An earlier decision, if one existed, should be examined if it materially depended on the same information. A1 does not need reformulation if the purpose and criteria remain appropriate.

The identities of the records, their versions and earlier grounds would be retained, adding the provenance, scope and limitations of the new information and the reasons for changes. The review does not authorise executing an intervention. Nor does it permit recording observed outcomes of an execution that has not taken place.

This is feedback into methodological reasoning: the basis for certain claims has been called into question, rather than a causal structure of the system established. Other reasoned responses are possible, provided they specify which information affects which record and justify the scope of review and the next action.

Iteration makes it possible to adapt work to what we come to understand. It remains to examine which conditions justify progressing, revisiting, deferring or stopping. This is the subject of the next section, on the VCF decision gates.


## 8.6 Decision gates and legitimate stopping points

### What justifies the next action?

In Section 8.5 we saw that work may be revisited as our knowledge of the system grows or conditions change. But how do we decide whether progression from understanding an opportunity towards designing alternatives, or from design towards an intervention, is warranted? What should we do if we do not yet have sufficient grounds for deciding?

To address these questions, the [integrated VALUE design](../back-matter/bm-06-references-and-further-reading.md#tv-ref-039) establishes seven decision gates within the [VCF](../../../glossary/en/value-construction-framework.md). A decision gate is a point of review at which we examine whether sufficient grounds exist for a specific decision about the next action. It helps distinguish what is sufficiently substantiated from what requires further work and identify which actions are permissible.

A gate is neither an additional phase nor an artefact. Nor is it a certification or a mechanism that makes decisions automatically. For example, having a system model and a document describing alternatives does not mean that the relationships on which a value hypothesis depends are sufficiently understood. Completing records is a means of substantiating work, not the criterion that alone determines whether progression is warranted.

In these reviews, it is useful to distinguish three issues:

- **Justification.** Which specific decision does the available evidence support? What relevant uncertainties remain, and what are their implications?
- **Authority.** Who is responsible for making that decision, and under what mandate? What action does the authorisation granted cover?
- **Conditions and limits.** Under what conditions may the action take place? When executing an intervention is at issue, are the relevant resources available and have the necessary safeguards and limits been established?

Answering one of these questions does not replace answering the others. We may have grounds to prefer an alternative without yet being authorised to develop it. There may also be a mandate to investigate an opportunity without sufficient evidence to select an alternative. And authorisation for an intervention under specified conditions does not imply that it may be carried out under different conditions.

This distinction extends an idea from Part I: recognising a possibility is not equivalent to establishing its realisation. In the methodological context, neither is it equivalent to justifying or authorising it, or demonstrating that it will construct value.

### The seven VCF decision gates

Each gate relates to a fundamental question in the work described in Section 8.4. Their names indicate what the review seeks to establish, not an outcome that must necessarily be obtained.

| Gate and VCF function | Review question | What needs to be established and how it can be substantiated |
|---|---|---|
| G0 — **Engagement accepted** (ALIGN) | Have the challenge, scope, accountable person, participants and working conditions been agreed? | Agreement on these elements is documented through A1. If the engagement is not sufficiently clear, it should be clarified before extending the work. Accepting it does not authorise execution of an intervention. |
| G1 — **Understandable opportunity** (SENSE) | Is it clear what opportunity warrants attention, for whom and in what context? | The opportunity describes its context, the people affected and the potential value. A2 documents these aspects, signals and open questions; a requested solution alone is insufficient. Understanding the opportunity does not establish the value that might be constructed. |
| G2 — **System sufficiently understood** (CONNECT) | Does the model distinguish observations from assumptions and unknowns? | A3 distinguishes observations, hypotheses, disagreements and gaps. Understanding must be sufficient for the question at hand, without requiring exhaustive knowledge of the system. |
| G3 — **Testable alternatives** (DESIGN) | Are the options and their assumptions explicit? Can critical hypotheses be tested? | A4 records options and their grounds; A5 supports examination of evidence and its limitations. The fact that a hypothesis is testable does not mean it is confirmed or authorise an operational test. |
| G4 — **Justified decision** (DECIDE) | Which specific decision does the available evidence support, or what uncertainty prevents a decision? | A6 records the reasons, limits and authorisation of the next step. It may justify selection, further investigation, reformulation, deferral or stopping, among other actions. |
| G5 — **Execution recorded** (ACT, if authorised) | Is it known what was done, under which conditions and what outcomes were observed? | A7 must allow the work actually performed, its status and deviations from the plan to be identified. A proposal or simulation does not establish execution or observed outcomes. Recording execution does not in itself demonstrate causal attribution or value construction. |
| G6 — **Learning translated into action** (LEARN) | What is to be maintained, changed, expanded, repeated or stopped? | A8 relates learning to the decision about what to do next. That decision may be to revisit or stop the work; it does not require starting another cycle. |

The correspondence between gates, functions and records helps us understand the reviews, but does not establish that each artefact can be used at only one gate. A5 contributes evidence throughout the lifecycle; A3 evolves with available knowledge and A7 retains its identity when updated. ALIGN continues to serve its entry and governance function; G0 does not introduce a seventh phase of the operational lifecycle.

A gate may need to be re-examined. For example, a limitation in the evidence discovered while comparing alternatives may affect the sufficiency of understanding of the system (G2) or the ability to test a critical hypothesis (G3). The aim is not automatically to invalidate everything that came before, but to examine the affected dependencies, as discussed in Section 8.5.

### Evidence sufficiency depends on the decision

The first question to ask is not how much evidence we have but which decision needs to be made and what we need to know to substantiate it. Framing a research question and authorising a change in the operation of a clinic are decisions of different nature and scope.

In the first case, sufficiently relevant signals may be enough to justify examining a situation. To select an alternative, we need to understand its relationship to the opportunity, the assumptions on which it depends, its potential contribution to value and its risks in comparison with other options. Authorising its execution also requires examining the conditions that make that particular intervention permissible and its implications for the people affected.

A large quantity of data does not necessarily compensate for missing relevant information, a lack of comparability between records or an inability to examine an assumption on which the decision depends. If we know of a material limitation, it should be retained in A5, explaining what the available evidence supports and what remains outstanding. If a decision is made, A6 should record how those limitations have been considered and under what conditions the decision should be revisited.

For example, a hypothesis that changing an administrative task could reduce certain waiting times may justify further questions to understand the process. If we do not yet know whether the task actually constitutes a relevant constraint, the same information may be insufficient to authorise the change. Sufficiency is assessed in relation to the action under consideration, not by a general threshold applicable to every gate and situation.

### Selecting, designing, preparing and executing are distinct acts

This distinction is particularly important at G4. The [artefact master specifications](../back-matter/bm-06-references-and-further-reading.md#tv-ref-040) establish what needs to be retained in A6, the decision record, and A7, the blueprint and delivery plan. A substantiated recommendation or preferred alternative does not become an execution commitment simply by being documented.

Consider four acts of different scope.

| Act | What it justifies or permits | What it does not imply |
|---|---|---|
| Select an alternative | Record a justified preference among the options considered. | Selection alone grants no authorisation for subsequent activities. |
| Authorise further design | Develop the documentary design of the alternative within the expressly authorised scope. A7 may remain a proposal. | It does not authorise operational preparations or execution. |
| Explicitly authorise operational preparations | Carry out only the preparatory activities explicitly included in the authorisation, under their conditions and limits. | It does not permit inferred extension of scope to other activities, people, resources or periods, or the commencement of ACT. |
| Authorise execution | Permit the intervention expressly authorised by the competent authority, with defined scope, resources, conditions, safeguards and limits. | It does not establish that the intervention has been carried out or produced value; nor does it permit action beyond its limits. |

The four acts do not constitute an additional sequence of phases or gates. They may correspond to separate decisions or form part of a decision that expressly records the relevant authorisations. What matters is that A6 allows us to identify unambiguously what has been decided, why, who has the authority to decide, exactly what is authorised and under what conditions.

An A7 proposal can therefore be developed without being authorised for execution. There may even be explicitly authorised preparations that do not yet permit the intervention. The same record distinguishes the status of each activity: a proposed action is not an authorised action, and an authorised action is not a completed action.

**Without explicit execution authorisation, A7 remains a proposal and ACT does not begin.** Where appropriate and once that authorisation has been obtained, the same A7 records the authorised execution plan. During ACT it records the work carried out and its deviations. Neither approval as a plan establishes that it has been executed, nor does completion of tasks alone demonstrate the value produced.

Figure 8.4 distinguishes the acts and their different scopes, retaining a single A7 record.

![A6 links to selection, design permission, explicit preparation permission and explicit execution permission, with no sequential arrows between these acts. A7 remains a proposal without execution authorisation; only this authorisation permits ACT within its scope.](../../../assets/diagrams/TV-DIA-103/source/selection-and-authorisation.en.svg)

*Figure 8.4. Separating option selection from authorisation to act. Selection and authorisations of distinct scope in a VALUE decision; execution can begin only with explicit authorisation and within its limits.*

### Reformulating, deferring or stopping are legitimate decisions too

The VCF does not require progressing through every phase or obtaining a favourable answer at every gate. A review may conclude that the evidence is insufficient or that continuing is unwarranted. Depending on the grounds and scope of the mandate, actions worth considering include:

- **Investigating further** within existing authorisation, when the uncertainty can be addressed and resolving it is relevant to the decision.
- **Reconsidering or reformulating** the opportunity, model, hypothesis or alternative when its grounds have changed.
- **Deferring** a decision while material conditions or information remain outstanding, recording what would allow it to be reconsidered.
- **Stopping** when there are insufficient grounds for continuing to devote resources to the work or when conditions, risks or limits make the proposed action unwarranted.
- **Proceeding with the action that has been justified and authorised**, without extending its scope to other activities.

Stopping may be appropriate during the understanding or design of an opportunity as well as after an intervention. It need not signify failure or irreversible abandonment. It may prevent insufficiently grounded action, preserve what has been learned and make explicit the conditions under which the matter could be reopened. Nor does the act of deciding to stop in itself constitute success or value construction.

Documenting a stop or deferral in A6 allows its grounds, evidence and uncertainties to be reconstructed. If there is relevant learning, A8 can retain it for future decisions. What matters is not that the work ends in an intervention, but that the chosen action is defensible under the known conditions.

### Application: deciding how far to proceed in the clinic

Let us return to the [fictional outpatient clinic case](../back-matter/bm-06-references-and-further-reading.md#tv-ref-041), whose purpose is to improve timely access to appointments while preserving quality, existing clinical priorities and a sustainable workload. The case does not presume that a cause of delays has been established.

Suppose an alternative is being considered for developing the design of a possible limited test. Before deciding, it would be appropriate to examine whether the alternative relates to the identified opportunity, which hypothesis it would allow us to test, what evidence motivates its consideration and which advantages, disadvantages and uncertainties it presents relative to other alternatives.

These grounds may justify a preference without resolving how to authorise a test. In the hypothetical case, prior decision criteria for the intervention have not yet been agreed and material questions remain outstanding.

| Outstanding question | Why it matters for deciding about the test |
|---|---|
| Access improvement criteria and information quality and comparability | Determine which observations would allow outcomes to be assessed and when information would be insufficient, avoiding retrospective adjustment of criteria to the outcome. |
| Team capacity and workload | Examine whether the resources and time required are compatible with functions that need to be maintained. |
| Protection of clinical priorities, privacy and quality | Establish relevant safeguards and their limits with the competent people, respecting existing clinical rules. |
| Responsibilities and stopping conditions | Clarify who is accountable for actions, who has authority to decide and under what circumstances the test should be stopped or revisited. |

If an alternative were selected and only the development of its documentary design authorised, A6 would record that decision, the grounds underpinning it and the limited scope of authorisation. A7 would allow the proposal to be developed and outstanding conditions made explicit, without presenting them as resolved.

Having that design would not permit convening the team to commence the test, accessing real data as an unauthorised preparatory activity or beginning the intervention. If an activity outside the mandate became necessary, its justification would need to be examined and the corresponding authorisation sought before performing it.

In light of what is known, it might be reasonable to continue the authorised design, investigate an uncertainty within the permitted scope, reconsider the alternative, or defer or stop the work. No approval thresholds have been set, nor is it claimed that the clinic has authorised or executed a real test or obtained outcomes from it.

### Learning activity

Consider an explicitly hypothetical variant of the preceding situation: an alternative has been selected and only development of its documentary design has been authorised. Prior decision criteria have not yet been agreed and execution has not been authorised. A participant proposes beginning the test because an A7 proposal already exists.

1. Which decision gate is relevant, and why?
2. What should A6 record and in what state does A7 remain?
3. What action is permissible now and what would be missing for execution authorisation?
4. If new information emerges that challenges a critical assumption of the alternative, what other decision could be legitimate?

**Reasoned answer.** G4 is the relevant gate, because we still need to establish which action is justified and authorised. G5 does not apply: there is no completed execution to record. The existence of a proposal does not resolve outstanding questions or grant additional permission.

A6 records the selected alternative, the grounds for the decision, the authorisation limited to documentary development, outstanding conditions and the absence of execution authorisation. A7 remains a proposal. The expressly authorised design may be developed and, where the mandate allows, relevant questions investigated. ACT may not begin, nor may authorisation automatically be extended to operational preparations.

To authorise the test, outstanding material questions would need to be resolved, its criteria agreed, and the intervention's scope, resources, conditions, safeguards and limits expressly specified in an authorisation issued by the competent authority. Even when the design is sufficiently developed, that does not replace this decision.

If new information challenges an assumption on which the alternative materially depends, it is legitimate to reopen analysis of the hypothesis or system, reconsider the recorded decision, defer it or decide not to continue. The reasons and scope of the review should be made explicit.

Understanding decision gates enables us to distinguish which work warrants undertaking from what would merely be possible to undertake. But the gate does not decide on its own. Who contributes knowledge, who verifies claims, who facilitates work, who may decide and who is accountable for execution? The next section addresses roles and responsibilities in a VALUE intervention.


## 8.7 Roles and responsibilities in a VALUE intervention

### The people who underpin methodological work

The decision gates examined in Section 8.6 help identify what needs to be substantiated when deciding on the next action. But people are the ones who contribute knowledge, examine claims, guide the work and make decisions. To understand how VALUE is applied, we need to distinguish the functions people perform and the responsibilities they assume.

In Part I we studied the relationships between a system and its [stakeholders](../../../glossary/en/stakeholder.md). A person may influence the operation of a system or be affected by it without belonging to the team exploring a value opportunity. In Chapter 7 we also saw that valuations can differ according to the needs, circumstances and perspectives of the people involved.

These two ideas have important implications for organising work with VALUE. Those with the greatest capacity to influence a decision are not necessarily those who will experience its most significant effects. Someone who knows a task well may contribute essential information about its operation without knowing all its effects on others. And someone who facilitates shared understanding of a situation does not thereby acquire authority to decide which changes should be made.

It is useful in this context to distinguish three aspects.

- **Role:** the function a person or team is expected to perform in the work.
- **Responsibility:** what a person is accountable for, such as the quality of a contribution, the grounds for a decision or the delivery of an agreed activity.
- **Authority:** the mandate that permits a specific decision or authorisation of an action within defined limits.

This distinction helps explain why listing team members is not sufficient. One person may assume several functions, and one function may require the contributions of several people. A job title does not automatically establish which responsibilities or authority have been agreed for a particular intervention.

### The six minimum roles in VALUE

The [integrated VALUE design](../back-matter/bm-06-references-and-further-reading.md#tv-ref-039) identifies six groups of minimum roles. The following table develops their contributions, responsibilities and limits.

| Role | Contribution and responsibility | Distinction and limit |
|---|---|---|
| **Sponsor / decision owner** | Defines the challenge and is accountable for the decision. Helps make explicit the purpose, scope, criteria, conditions of the engagement and grounds for decisions for which they are responsible. | Being a sponsor does not in itself establish authority to authorise a particular intervention. If that authority belongs to another person or body, or has yet to be confirmed, this must be stated in A1 and A6. |
| **VALUE facilitator** | Guides the process, safeguards its rigour and traceability, helps integrate perspectives and makes disagreements, assumptions and knowledge gaps visible. | Facilitating the work is not equivalent to deciding, personally verifying all the evidence or taking accountability for execution. |
| **Domain and operational participants** | Contribute specialist knowledge or knowledge gained through experience of the system's operation; challenge the model and help examine constraints, assumptions and alternatives. | Experience does not automatically turn an inference into an observation or confer decision authority. Differences of interpretation and their grounds need to be open to examination. |
| **Affected people / users / customers** | Contribute, when appropriate, their needs, experiences and relevant evidence to help understand what different people value, under which conditions and what effects they may experience. | One person's participation does not guarantee representation of an entire group, confer decision authority or establish accountability for execution. Their experience is not a demonstration of causation either. |
| **Execution owner** | Is accountable for the plan, adoption, risks and monitoring of the intervention when it is authorised. Makes action owners, activity status, deviations and matters requiring review explicit. | Identifying a potential owner or developing a plan does not authorise ACT. Executing planned activities does not in itself demonstrate value construction. |
| **Analytical or AI support** | Performs bounded tasks, such as organising information, identifying gaps or helping document analysis, retaining the provenance of contributions and their human review and verification. | An AI output is not in itself evidence of the facts it describes. An AI system cannot assume human accountability for deciding or executing. Nor does performing analysis confer decision authority. |

The six groups do not represent six mandatory separate job positions or exclude other functions relevant to a particular case. Their purpose is to make the contributions and responsibilities underpinning the work visible.

In particular, contributing knowledge needs to be distinguished from responsibility for verifying the claims included in the records. One participant may report a difficulty they have experienced; another may examine the relationship between that difficulty and a constraint on the system using information to which they have legitimate access. Verification requires identifying who has the appropriate knowledge, access and accountability to review the particular claim and its grounds. The facilitator can help coordinate that review but does not automatically replace the person who needs to carry it out.

### Understanding the perspectives of affected people

Participation by affected people is particularly relevant because the value we seek to construct cannot be understood solely from the objectives of those promoting an intervention.

For example, in an organisation, an alternative might seem attractive because it facilitates the coordination of a process. However, to examine its potential contribution to value, we would also need to understand the needs of those using the service, the tasks performed by the professionals involved and the effects the change might have on each group. Improvement in one aspect of operation does not establish that everyone will benefit.

Domain participants, the facilitator and the decision owner contribute to understanding those perspectives, but we cannot assume that any of them can speak on behalf of all affected people. Nor does an individual's account of their experience automatically apply to an entire group.

Listening to affected people and examining their experience may help identify previously unconsidered needs, revisit the framing of an opportunity or clarify the criteria applicable to a decision. This knowledge is incorporated into the work with due regard for its scope, provenance, privacy and representativeness. It is not equivalent to establishing a causal relationship or transferring accountability for deciding or executing to those people.

### Combining roles without losing clarity

A small team can combine roles without adopting a complex organisational structure. One person may facilitate the work and provide analytical support. A person with domain knowledge may also coordinate an intervention if that responsibility is assigned and the corresponding mandate established. The sponsor may own a decision when their authority to make it has been confirmed.

These combinations may be appropriate, but they do not make the functions interchangeable. For example, if the person facilitating the work also performs an analysis, that second contribution and who can examine its resulting claims should be identified. If the same person proposes an alternative and has the authority to decide about it, the grounds for the decision and the limits of their authority still need to be explicit.

To examine a possible allocation of functions, it is useful to ask four questions:

1. Who contributes knowledge of the system and who may be affected by the transformations under consideration?
2. Who examines the relevant claims and the evidence on which they rest?
3. Who holds the mandate to make the specific decision or authorise the next action?
4. Who is accountable for the agreed work and, if execution is authorised, its plan, adoption, risks and monitoring?

The answers do not depend on achieving a given number of people, but on clearly identifying accountability, enabling contributions to be reviewed and ensuring that each action respects the agreed mandate and conditions. When the rules applicable to the case require additional review or reserve a decision for a specific authority, combining roles does not permit those conditions to be bypassed.

The [artefact master specifications](../back-matter/bm-06-references-and-further-reading.md#tv-ref-040) allow this information to be retained in the records with which we are already familiar.

| Record | Information relevant to identifying accountability |
|---|---|
| A1 | The engagement, stakeholders, criteria, agreed conditions and decision owner. |
| A3 | The provenance of contributions to the model, different perspectives, and gaps or disagreements requiring examination. |
| A5 | The sources and authorship of evidence, its limitations, verification status and reviewer. |
| A6 | The decision authority, grounds for the decision, mandate and authorised scope of the next action. |
| A7 | The owners of each activity, its conditions and status, risks, deviations and monitoring of the plan. |

There is no need to create another artefact to identify these functions. Each record also retains its accountable owner, authorship and contributions, which do not necessarily correspond to the same person. This makes it possible to reconstruct who formulated a claim, who contributed information, who reviewed it and how it came to inform a decision.

### Application: different perspectives in the clinic

Let us return to the [fictional outpatient clinic case](../back-matter/bm-06-references-and-further-reading.md#tv-ref-041). We want to understand delays in access to appointments and examine how to improve timely access while preserving quality, existing clinical priorities and a sustainable workload. The cause of the delays has not been established.

To guide this work, we need to understand the contributions of people participating in the process and of those who may experience its effects.

| Perspective or function | Contribution to understand | Limit |
|---|---|---|
| Patients and carers | Experiences of access, uncertainties and needs, sought when appropriate and with due regard for privacy. | Do not attribute a particular experience to all patients or assume permission to access clinical data. |
| Reception and administration | Knowledge of appointment management and coordination, records and possible incidents. | Do not attribute causes to incidents without evidence or delegate clinical decisions. |
| Healthcare professionals and clinical safeguard function | Knowledge of healthcare constraints and the conditions needed to preserve existing clinical criteria. | Participating in the study does not authorise changing clinical priorities or executing an intervention. |
| Management and operations | Knowledge of engagement conditions, resources and decisions; a possible sponsorship function. | The competent authority to authorise an eventual test needs to be formally identified. |
| Appointment process coordination | Knowledge of the process and potential operational accountability for the plan if assigned and authorised. | ACT has not begun and operational preparations have not been authorised. |

In a hypothetical situation, these perspectives might be joined by a person who facilitates the study and supports the analysis. They could help relate questions about the process to available information, document divergent perspectives and make matters requiring review visible. They could not replace the professionals' knowledge, affected people's experiences or the mandate of the appropriate decision authority with their own interpretation.

The allocation of functions in this example does not represent actual appointments, permissions or activities performed. It helps examine which knowledge and responsibilities would be necessary, which might be combined and which matters remain outstanding before an eventual intervention.

### Learning activity

Imagine, as a variant of the fictional case, a team consisting of an operations representative, a person combining facilitation and analytical support, and another person familiar with appointment process coordination. Patients and carers, reception and administration staff and clinical representatives may be consulted where relevant and permitted.

Authority to authorise execution has not been formally confirmed. An AI tool has summarised information that has not yet been checked.

1. Which functions can be combined in this team, and what contributions can its members and the other people consulted make?
2. Who should verify the material claims in the summary, and how should the review be recorded?
3. Who could make a decision, and who would be accountable for eventual execution?
4. Which perspectives, responsibilities or mandates require confirmation? Which activities cannot legitimately begin?

**Reasoned answer.** The person facilitating the work may also perform analytical support tasks, keeping both functions and contributions explicit. The person familiar with the appointment process can contribute to the model and examine claims within their domain. Affected people, reception and administration staff and healthcare professionals may contribute relevant perspectives, respecting their different areas of knowledge and the conditions of participation.

Material elements of the AI-produced summary must be checked by a person with relevant knowledge and legitimate access to the sources. A5 should document its provenance, limitations and review status. An AI-generated claim cannot be presented as an observation of the system without verification.

The operations representative may help formulate or substantiate a decision within the relevant engagement, but their specific authority must be established in A1 and A6. The person familiar with coordination could take operational accountability for a plan if expressly assigned that responsibility and given the relevant mandate. Nothing in the example establishes that such an appointment or authorisation already exists.

The perspectives that need to be incorporated, review responsibilities, safeguards, accountability for an eventual plan and the competent authority should be confirmed. Work to understand the situation may continue within the current mandate. Execution or unauthorised operational preparations must not begin. Other combinations of functions may be proposed provided it is clear who contributes, who checks, who decides and who is accountable, and what remains outstanding.

The people performing these functions need to share and review knowledge, retain the provenance of their contributions and document decisions. They can do so using different media and tools. Which elements of the work need to remain intact even when those tools change? This question leads to the next section.


## 8.8 Applying VALUE with or without digital tools

### The method does not depend on the tool

Suppose two teams are trying to understand a value opportunity. One works with paper records, meetings and maps developed during its sessions. The other uses shared documents and applications that help organise information. Under what conditions can we consider both teams to be applying VALUE?

What matters is not that they use the same instruments, but that they preserve the meaning and relationships of the methodological elements we have studied: value intent, questions, models, hypotheses, evidence, decisions, responsibilities and learning.

The [integrated VALUE design](../back-matter/bm-06-references-and-further-reading.md#tv-ref-039) establishes that the method must be applicable without depending on specific software. For example, ValueLabOS, the supporting digital and collaborative ecosystem introduced in Section 8.1, is not a requirement for understanding or using VALUE, as made explicit in the [TGCV, VALUE and ValueLabOS identity architecture](../back-matter/bm-06-references-and-further-reading.md#tv-ref-042).

This does not mean that all media are equally appropriate in every situation. The volume and complexity of information, collaboration requirements, access possibilities, security, privacy, and the need to retain and review history may influence the choice. A small team may maintain a record using clearly identified physical forms, whereas another may need a digital system allowing controlled consultation and review of a larger set of related records. In either case, the grounds for claims and decisions must be reconstructable.

A tool may facilitate methodological work, but its implementation does not itself define the method. Adding a visualisation function that allows relationships within a system to be consulted differently, for example, does not introduce a new VALUE artefact. Changes in the meaning of its concepts, functions, artefacts or rules require methodological justification and review, as well as explicit incorporation into the reference specifications and their version history. Developing reference applications can help identify needs and opportunities for improvement; their existence does not demonstrate the validity or effectiveness of VALUE.

### Distinguishing the record from its media and representations

We have seen that artefacts A1–A8 structure the content of the work. When putting them into practice, it is important to distinguish which information is maintained as the reference record and how it is developed, retained or presented.

| Element | Function and example |
|---|---|
| **Canonical record** | Retains the identifiable, reviewable content of an artefact instance, with its status, provenance, accountability and links. For example, the A2 opportunity brief for a particular case. |
| **Medium** | The physical or digital medium in which the record is maintained: a paper form, documentary file or appropriate digital system. |
| **View** | A selection or representation of record information to facilitate understanding from a perspective or in response to a question. For example, an actor or capability map derived from the Value System Model (A3). |
| **Template or form** | A structure that helps capture, edit or consult the relevant artefact information. A blank template provides a way of working but does not establish that the required work has been performed. |

A paper form may constitute the reference record or be a consultation copy, depending on how the team agrees to maintain it. Similarly, a screen displaying information from an artefact may be used to update the record or simply to consult part of its content.

In VALUE, maintaining a single reference record does not mean forbidding multiple hypotheses about an opportunity, numerous evidence entries, contributions from different people or diverse representations of the same model. It means that each artefact instance must have a stable identity and a controlled reference version to which different representations, revisions and consultation copies relate.

Consider three practical implications:

- Value intent (A1) may be developed using a visual template and consulted through a document. They must not be maintained as two independent value intentions that could come to express different purposes and criteria for the same engagement.
- The Value System Model (VSM, A3) integrates knowledge about the system. Views of actors, capabilities, flows and perspectives help us understand distinct aspects of the same model; they must not become parallel models independently maintaining the same capabilities or relationships.
- A comparison matrix may facilitate examination of alternatives, and an executive report may communicate the grounds for a decision. Neither replaces the A6 decision record or the evidence records from which those grounds derive.

Views can be complementary, since each selects information relevant to particular purposes. If a view omits a relationship not relevant to the question it presents, that does not mean the relationship is absent from the model. Nor can a representation establish information that the team has not documented or checked.

### What must survive a change of medium

The [artefact master specifications](../back-matter/bm-06-references-and-further-reading.md#tv-ref-040) establish common requirements for identifying and reviewing each instance. Irrespective of the medium selected, it is useful to examine four dimensions.

| Dimension | Information to preserve |
|---|---|
| Identity and context | Stable record identifier, the case or initiative to which it belongs, purpose and links to related artefacts. References enable content to be located without duplicating it. |
| State and evolution | Version, working status, creation and last update dates, history of relevant changes and their reasons. Previous versions and decisions must be recoverable without silently overwriting them. |
| Accountability and contribution | Distinguishable record owner, authorship and contributions, reviewer of relevant claims and, where applicable, the authority accountable for the decision. |
| Grounds and limitations | Sources and provenance; distinctions between observations, hypotheses, assumptions, inferences, decisions and observed outcomes; conflicting evidence, open questions, limitations and missing data or inapplicable fields. |

These common requirements are complemented by the specific content of each artefact. For example, A2 captures the initial questions and assumptions about the opportunity, while A6 documents the decision and the mandate of the next step.

Each record's status must correspond to work undertaken and its review. A more recent version may be a draft introducing changes not yet accepted. Acceptance of another version for the case does not mean that the knowledge it contains has been universally validated.

In a physical medium, references can consist of legible identifiers and locations of other records and sources. Dated annotations, appropriate signatures or attributions, and controlled retention of versions can help reconstruct the evolution of work. In a digital medium, structured fields, consultation mechanisms, links and change histories can facilitate this work when they function and are used appropriately. A broken hyperlink or one whose content cannot legitimately be consulted does not itself enable verification of a claim.

When moving between media, therefore, it is necessary to identify the reference record and version, check the content and its relationships against the source, document the change and retain relevant versions and states. Consultation copies need to specify which record and version they derive from. They can then be used without becoming new authoritative sources that evolve independently.

If relevant information is lost during a change of medium, the limitation must be documented and examined to determine whether it prevents treating the resulting record as equivalent. Digitising documentation or changing its presentation does not justify removing uncertainties, modifying authorisation conditions or transferring information outside the permitted scope.

### Application: one value opportunity in two media

Let us return to the [fictional outpatient clinic case](../back-matter/bm-06-references-and-further-reading.md#tv-ref-041). The scenario mentions complaints about delays in access to appointments and suspected coordination problems. It has not yet been established which factors contribute to those delays, nor has the quality or availability of the records that would enable investigation been checked.

Consider how an extract from A2, the opportunity brief, might be maintained in two alternative media. The identity and version in the table are illustrative only. The content is partial and does not represent a complete, reviewed or accepted record within a real organisation.

| Information | Manual form | Digital record |
|---|---|---|
| Identity and version | Appointment opportunity (A2); illustrative version 1. | Appointment opportunity (A2); illustrative version 1. The same identity is retained. |
| Status and accountable owner | Exercise draft; accountable owner to be assigned. | Exercise draft; accountable owner to be assigned. |
| Context and signal | Fictional clinic; complaints about delays according to the scenario. | Fictional clinic; complaints about delays according to the scenario. The fictional nature of the information is explicit. |
| Interpretation and uncertainty | Suspected coordination problems, not a confirmed cause. Data quality and availability remain to be checked. | Suspected coordination problems, not a confirmed cause. Data quality and availability remain to be checked. |
| Provenance, references and outstanding requirements | Reference to Section 5 of the fictional case and its A1 value intent. No actual date, completed authorship, review or case owner is recorded in this extract. | The same locatable references, limitations and outstanding requirements; no entries are invented to fill the fields. |

Although the way information is entered and consulted changes, the elements of the record remain. If it were subsequently decided to maintain the record digitally, its identity would need to be retained, the transcription of its content and references checked, and the transfer and provenance documented. Any new version would need to be distinguished from its source version. The physical form could be kept as an identified copy of the latter, without maintaining it as another independent reference record.

Transcription does not mean that the opportunity has changed, that the questions have been answered or that the work has been reviewed. In particular, suspected coordination problems must retain their status as an unconfirmed hypothesis. Nor should a fictional owner be assigned or a review treated as completed merely to make the representation look complete. A summary view may omit some details of a full record, but must enable its source to be identified and retain relevant uncertainties to avoid misleading interpretation.

Figure 8.5 shows the same record across alternative media and ways to consult and capture it.

![One identified A2 record is shown as the common content of two alternative media, manual and digital, rather than two authoritative records. A summary view and capture template refer to the same record and version.](../../../assets/diagrams/TV-DIA-104/source/one-record-alternative-media.en.svg)

*Figure 8.5. One record, different media and representations. The way a record is maintained or consulted may change without altering its meaning, provided identity, provenance, status and traceability are preserved. Views and templates do not create competing sources of truth.*

### Analytical tools, artificial intelligence and human review

The ninth VALUE principle, presented in Section 8.3, establishes that technology and artificial intelligence support the process but do not replace human verification, judgement or responsibility. This distinction applies both to developing records and to analysing the system and exploring alternatives.

Digital tools can facilitate organising, searching and representing information, and analytical tools may help examine relationships or explore the hypothetical implications of particular conditions. AI may support tasks such as producing summaries or drafts and identifying matters worthy of examination. None of these contributions removes the need to examine the sources, criteria, assumptions and limitations of the result.

Suppose, for example, that when the clinic's A2 form is transcribed, a tool generates the statement: “Delays are caused by coordination problems.” The source only mentions a suspicion, so the generated statement introduces a causal claim not substantiated by the source material.

A person with relevant knowledge and legitimate access to the source must check that claim, restore the distinction between a suspicion and an established cause, and document the provenance and review of the proposed change. Relevant limitations and reasons for material changes must be retained. Correcting the record restores the meaning of the information that was intended to be documented; it does not demonstrate that the suspicion is true.

When examining a contribution from an analytical tool or AI, it is useful to be able to answer questions such as:

- What task was assigned to it, and from which sources does the information used derive?
- Which procedure or tool produced the result, and which conditions or assumptions are relevant to its interpretation?
- Which claims can be checked against the source material? What limitations, discrepancies or uncertainties remain?
- Who has reviewed the material elements of the contribution, and what remains to be verified?

A claim not yet checked must remain identified as such. If it is incorporated into the work to facilitate investigation, for example as a hypothesis to examine, it must not thereby become positive evidence in A5. Similarly, simulation results can help explore the implications of certain assumptions but do not establish an actual observation of the system or the effectiveness of an intervention.

Using a tool does not expand the team's mandate either. It does not authorise access to actual data, contact with affected people or operational preparations outside the permitted scope. Identifiable data or information whose processing is not authorised must not be supplied to a generative tool. Reviewing a contribution does not replace decision authorisation or justify presuming scientific validation.

### Learning activity

Consider two people maintaining the clinic's A2 extract, one using a manual form and the other through a digital representation. The latter uses a different identifier, omits the provenance of the information and, at the suggestion of AI, states that coordination problems cause the delays. It is also marked “accepted” even though no review has taken place.

1. Which differences relate to the change of medium and which alter the record's content or status?
2. What elements need to be restored, and how can we avoid two independently evolving reference sources?
3. What role can the tools play, and who should review the generated content?
4. What can we claim once the record is corrected, and what can we not infer from that correction?

**Reasoned answer.** Changing the medium or presentation can be compatible with maintaining the same record. Changing its identity, removing provenance, expressing a hypothesis as fact and assigning accepted status without review are not merely changes of presentation.

The reference record and source version must be identified; its identity, references, provenance and actual working status restored; the hypothesis retained as unconfirmed; and outstanding matters, including accountable owner, date and review, made explicit. The history must enable relevant changes and their reasons to be reconstructed. If the record is to be maintained digitally, consultation copies or views should indicate their relationship to the reference version without becoming other authoritative records.

Tools can help develop, transfer, organise or review information, but material generated claims remain proposals until an appropriate person checks them and documents the review. Limits on access and information processing still apply.

Correcting the statement about coordination restores the source's distinction between a suspicion and a confirmed cause. It does not provide causal evidence, demonstrate the value of an alternative or authorise ACT.

We have seen that VALUE can be maintained as a method independent of the tools that facilitate it. It remains to clarify the meaning of this independence in relation to TGCV as a research programme and ValueLabOS as a supporting digital ecosystem. We will address that complementarity in the final section of the chapter.


## 8.9 Relationship with TGCV and ValueLabOS: complementarity without equivalence

### Three domains with complementary functions

Throughout this chapter we have understood how VALUE organises deliberate value-construction work. In Part I we studied the transformation possibilities and dynamics of systems, and in Chapter 7 we examined how those possibilities relate to value assessment and value construction. We can now clarify the connection between those foundations, VALUE and the tools that may support its application.

The [TGCV, VALUE and ValueLabOS identity architecture](../back-matter/bm-06-references-and-further-reading.md#tv-ref-042) establishes three complementary domains with different functions.

| Domain | Distinctive question | Function and scope of its claims |
|---|---|---|
| **TGCV — Research programme** | How do systems' transformation possibilities change, under which conditions, and what trajectories can be considered? | Formulates and develops concepts, models and hypotheses that can be scientifically tested. It does not in itself prescribe which transformation or value criterion should be chosen in a case. |
| **VALUE — Applied reference methodology** | How can understanding, design, decision-making, authorised action and learning about value construction be organised? | Orients work through the VCF, VSM, artefacts, evidence and responsibilities. Its usefulness and effectiveness require assessment. It is neither a validated scientific theory nor a literal translation of TGCV. |
| **ValueLabOS — Supporting digital and collaborative ecosystem** | How can application, experimentation, documentation, evaluation, shared learning and evolution of the framework be supported? | Intended to facilitate working with VALUE and help examine and develop it through experience. It is not a requirement for applying VALUE, does not automatically redefine the methodology and does not establish its effectiveness or scientific foundations. |

The relationship between the three domains is not a chain of phases through which every intervention must proceed. Questions and models developed in research may guide matters worth exploring through VALUE. In turn, methodological work allows the assumptions, evidence, decisions and learning of cases to be documented. An ecosystem intended to support that work may facilitate shared examination of experience and the formulation of proposals for improvement and new research questions.

However, the possibility of establishing those relationships is not equivalent to demonstrating that every component of VALUE derives from TGCV or that intervention experience validates scientific hypotheses. For experience to contribute to testing a hypothesis, it is necessary to determine what pertinent evidence it provides, under which conditions it was obtained and through which evaluation design it can be interpreted.

TGCV retains its autonomy as a research programme, and its questions are not subordinated to product development or the need to justify a methodological proposal. VALUE, for its part, can be used to organise an intervention without TGCV's open scientific hypotheses having been confirmed. And, as we saw in Section 8.8, the methodology does not depend on use of ValueLabOS.

Figure 8.6 summarises the complementary functions of the three domains and the limits of their relationship.

![Three distinct domains: TGCV studies transformations and tests hypotheses, VALUE structures intervention, and ValueLabOS supports application and assessment. The research–methodology link remains to be tested; the ecosystem is not a prerequisite and none alone establishes causality.](../../../assets/diagrams/TV-DIA-105/source/tgcv-value-valuelabos-complementarity.en.svg)

*Figure 8.6. Research, methodology and ecosystem: complementary roles and limits. TGCV, VALUE and ValueLabOS perform complementary functions; the research–methodology bridge requires investigation, and implementation does not define or validate the methodology.*

### What might analysis of transformation possibilities contribute?

The [integrated VALUE design](../back-matter/bm-06-references-and-further-reading.md#tv-ref-039) poses a research question central to understanding the proposed articulation between TGCV and methodological work:

**Does explicitly modelling accessible transformations, their conditions and constraints provide additional information for understanding opportunities and justifying decisions?**

Knowing how a system currently operates, which relationships exist among its components and which outcomes are obtained enables us to identify needs and formulate questions about possible improvements. TGCV adds another perspective: examining which transformations might be accessible under the conditions of the system, and how those possibilities might change.

This question matters for VALUE because, when studying an opportunity, we may face not only a choice among available alternatives but also a need to change the conditions that would permit a transformation. Knowledge of the system's capabilities, dependencies, resources and constraints may help us understand those conditions and which questions remain outstanding.

However, recognising a [candidate transformation](../../../glossary/en/candidate-transformation.md) does not establish that it is an [accessible transformation](../../../glossary/en/accessible-transformation.md). Establishing accessibility requires examining whether the appropriate criterion is satisfied under the specified conditions. Similarly, accessibility of a transformation is not equivalent to [reachability](../../../glossary/en/reachability.md) of a particular state, and the [trajectories](../../../glossary/en/trajectory.md) that might be considered do not establish which will actually be realised.

VALUE's [Value System Model (VSM)](../../../glossary/en/value-system-model.md) allows information to be captured about the purpose, capabilities, relationships, knowledge, flows and constraints of a system. Some of that information may be relevant to studying its transformation possibilities. However, a VSM or a view derived from it is not in itself equivalent to a formal TGCV model, nor does it establish that accessible transformations or trajectories have been characterised. Applying VALUE does not require constructing a mathematical TGCV model for every case.

#### Examining the potential informational contribution

To investigate whether explicitly analysing possibilities adds something to the work, we need an appropriate reference against which to examine it. For example, we could compare two ways of addressing the same sufficiently specified question:

| Reference analysis | Analysis that explicitly incorporates transformation possibilities |
|---|---|
| Examines the system's operation, its conditions, relationships and obtained outcomes. | Also incorporates explicit examination of candidate transformations, their accessibility conditions and the constraints affecting their possibilities. |

The comparison should not be constructed so as to attribute the limitations of an inadequate analysis artificially to the absence of that additional perspective. Both analyses need to be examined in relation to the same question and sufficiently specified conditions.

We could ask, for example, whether the second analysis identifies pertinent alternatives not previously considered, makes previously overlooked conditions visible or provides verifiable grounds for a decision. It would be necessary to examine the provenance of the information, its assumptions, limits and possible alternative explanations for differences between the analyses. It would also be useful to determine which resources the work requires and whether its contribution is pertinent to the question motivating the comparison.

These are examples of questions to guide assessment, not universal criteria, a utility scale or a validated protocol. Listing more alternatives or producing a more detailed visual representation does not in itself demonstrate better understanding of the opportunity. The potential informational contribution needs assessment: it may be relevant and verifiable, but it may also be insufficient or of little relevance to a particular decision.

### Contributing knowledge and contributing causally to value are different questions

Having formulated the question about TGCV's potential informational contribution to VALUE work, we need to distinguish it from another scientific question: under what conditions do changes in the accessibility of transformations contribute causally to a change in realised value?

As we saw in Section 6.8 of [Chapter 6](../part-01-understanding-transformation/ch-06-transformation-and-value-the-necessary-distinctions.md), bounded evidence has been obtained in TGCV research: bounded empirical causal evidence on subsequent trajectories under a specific operationalisation of accessibility and bounded synthetic causal evidence on an experimentally defined value measure. Those results do not establish a general causal relationship between accessibility and value. Empirical investigation of that relationship, and questions concerning its scope, predictive capacity and generalisation, remain open.

Finding that an analysis of accessible transformations provides useful information for justifying a decision does not itself establish that the information produces an increase in realised value or that expanding the system's possibilities necessarily has that effect. Nor does establishing a causal contribution in a context and for a particular measure demonstrate that any application of VALUE will improve decisions or outcomes.

Complementarity between the domains allows different research and evaluation questions to be posed. But answering each requires evidence appropriate to the claim being made. In particular, establishing that a tool retains record information correctly is not equivalent to demonstrating that its use improves methodological work; demonstrating an improvement in methodological work is not equivalent to confirming a scientific causal relationship between accessibility and value.

### What the different kinds of evidence support

In Chapters 6 and 7 we distinguished the availability of possibilities, prospective value assessments, actions actually performed, their outcomes and causal attribution. These distinctions help us interpret claims that may be made when applying VALUE.

| Claim | What would support it | What it does not imply |
|---|---|---|
| A transformation is accessible or the set of possibilities has changed. | Identify the candidate transformation, accessibility criterion and relevant conditions. To establish a change, compare with a reference configuration under explicit conditions. | That the transformation will occur, is authorised, is desirable or contributes to realised value. |
| There is [potential value](../../../glossary/en/potential-value.md) or an estimate of [anticipated value](../../../glossary/en/anticipated-value.md). | Specify relevant value criteria, perspectives, reference and time horizon. For an estimate, also specify the information used, assumptions and uncertainty. | That the value has been obtained or that increasing the number of possibilities guarantees it. |
| A decision was made, action was authorised or action was performed. | A decision record and authorisation where applicable; to claim execution, evidence of actions actually performed under the relevant conditions. | That a useful outcome was obtained, value constructed or a causal relationship demonstrated. |
| An outcome has been observed and evaluated. | Evidence of the outcome, criteria and reference for assessing it, scope, horizon and stakeholders. | That all observed differences are attributable to VALUE, the supporting ecosystem or accessibility changes; that overall value has increased for everyone. |
| An action or change has made a [causal contribution](../../../glossary/en/causal-contribution.md) to an outcome. | A specified causal question, appropriate comparison and evaluation design, relevant evidence and assumptions, examination of alternative explanations and attribution limits. | That a single outcome establishes the general validity of the research programme, the effectiveness of the methodology or the usefulness of every implementation. |

These distinctions do not constitute a compulsory causal chain. For example, obtaining reliable information that addresses a knowledge need may itself be a valuable outcome. A subsequent intervention is not necessary to examine whether that kind of value has been constructed. The availability of a possibility may also be valued in the present if it meets needs and appropriate criteria and evidence exist. As we will see later, its assessment requires considering its conditions, costs and associated effects.

In either case, determining [realised value](../../../glossary/en/realised-value.md) requires examining what has actually been obtained and evaluating it within the relevant scope and horizon. Neither knowing about a possibility nor making it available suffices in itself to conclude that its valuation is favourable. And observing a favourably assessed outcome does not automatically allow [causal attribution](../../../glossary/en/causal-attribution.md).

We can therefore learn from applying VALUE, examine the grounds for decisions made and formulate new hypotheses about the system without transforming that learning into scientific proof of a causal relationship. The possibility of learning from experience is precisely one reason for retaining the provenance, limitations and history of records.

### Application: understanding what the three domains might contribute in the clinic

Let us return to the [fictional outpatient clinic case](../back-matter/bm-06-references-and-further-reading.md#tv-ref-041). The question posed is how to improve timely access to appointments while preserving quality, existing clinical priorities and a sustainable workload. Initial suspicions about coordination problems do not yet establish a cause of delays.

Suppose that, while studying how the appointment process is currently managed, the possibility emerges of examining different ways of organising its coordination.

- From **TGCV**, we could investigate which candidate changes are accessible under specified clinic conditions, which conditions or resources are lacking and what additional information that examination provides relative to an adequate reference analysis. No particular alternative is presumed accessible, nor is expansion of the set of possibilities presumed favourable.
- With **VALUE**, we could structure questions about the system and the opportunity, incorporate pertinent knowledge of capabilities, relationships and constraints into the VSM, relate hypotheses and alternatives to evidence and justify which work is worth undertaking next. The methodology allows criteria, responsibilities and authorisations to be made explicit without yet selecting a solution or presuming execution.
- An ecosystem such as **ValueLabOS** is intended to facilitate documentation and review of that work, knowledge sharing, learning and evaluation of experience. Its functionality would not in itself establish that greater value is available or that a scientific hypothesis is true.

The study might enable reliable information to be obtained that helps us understand what is happening and which possibilities merit examination. If such information is obtained, its contribution to the knowledge needs of the case must be assessed. As for improving access to appointments, this remains a possibility to examine: it has not been established that a new form of coordination will produce that improvement, nor has an intervention been authorised or executed.

### Learning activity

Consider, solely as a hypothetical variant of the case, that a team has produced a VSM map, listed more candidate alternatives and prepared a digital form. Someone claims: “We have expanded accessible transformations and therefore value in the clinic, and we have demonstrated the scientific relationship on which VALUE rests.”

1. Which functions correspond to TGCV, VALUE and ValueLabOS in this situation?
2. What information would we need to establish that candidate transformations are accessible and that the set of possibilities has changed?
3. How could we examine the informational contribution of the additional analysis?
4. What is missing to claim realised value or a causal contribution? Would starting an intervention be legitimate?

**Reasoned answer.** TGCV studies transformation possibilities and their conditions and formulates scientific questions amenable to testing. VALUE organises methodological work of understanding, design and decision-making through records, evidence and responsibilities. ValueLabOS is intended to facilitate application and assessment of the framework without defining or validating it. The VSM map does not in itself constitute a formal TGCV model.

Listing more candidate transformations establishes neither their accessibility nor a change in possibilities. We would need to identify the relevant criteria, conditions, resources and constraints and compare the possibilities with a reference configuration. To examine the informational contribution of the analysis, it would be necessary to specify what additional information it provides relative to an adequate reference analysis, whether it is verifiable and what relevance it would have to a particular decision.

Potential and anticipated value require value criteria and, for estimates, explicit assumptions and uncertainty. Claiming realised value would require outcomes actually obtained and substantiated assessment. This does not exclude information obtained during the study from being a valuable outcome; its contribution needs examination. Causally attributing a change to the analysis, use of VALUE or a modification of possibilities would require an appropriate question and evaluation design as well as examination of alternative explanations.

Neither the map nor the digital form constitutes authorisation to execute. ACT must not begin without explicit authorisation. The situation described establishes neither methodological effectiveness nor scientific validation.

### From understanding the architecture to justifying a decision

The fictional clinic's questions remain open. We have a methodological architecture with which to organise the work, not a predetermined solution, a mandate or permission to intervene. The following application exercise brings together the functions, records, evidence and responsibilities studied: use what you have learned to justify the next action, recognise its limits and explain what would call for reconsideration.


## Application exercise

### From a methodological architecture to the next justified decision

The purpose of this exercise is to bring together what we have studied in the chapter by representing the relationships between VCF functions, the VSM and the records underpinning methodological work, and using those relationships to justify the next appropriate action when the evidence has a limitation. The aim is not to complete every VALUE phase or to select or execute a solution.

Work individually or in a group. Allow roughly 45–60 minutes. Attempt the tasks before consulting the reasoned solution, then use the self-assessment to review your answers. You do not need software or external information.

### Case information

In the [fictional outpatient clinic case](../back-matter/bm-06-references-and-further-reading.md#tv-ref-041), complaints are received about delays in appointment allocation. Some requests remain pending. Management suspects coordination difficulties among reception, administration and healthcare professionals, but what explains the delays remains unknown.

The purpose is to improve timely access to appointments without compromising quality and safety of care, disadvantaging patients with greater clinical needs or placing a disproportionate burden on staff. The process under examination covers receipt, registration, prioritisation under existing rules, allocation and communication of scheduled appointments. Diagnosis and treatment of patients, changes to clinical rules and automation of clinical decisions are outside the scope.

For this exercise, consider a hypothetical variant independent of the situations illustrated in preceding sections, with four assumptions:

1. Solely within the fiction, an engagement has been agreed that is limited to understanding the opportunity, organising synthetic information and developing a preliminary documentary design. No additional access to actual data, operational preparations or test in the clinic has been authorised. The authority that could authorise real execution has not been formally established.
2. There are drafts of value intent and opportunity, and a provisional system representation describing actors, steps, capabilities and relationships still to be checked. A candidate option, which we will not identify, has been provisionally selected solely for development of its documentary design within the stipulated scope. There is a draft A7 proposal, not an authorised execution plan. The selection and this limited mandate must be distinguished when documenting the decision. No intervention has been executed or its outcomes observed.
3. The initial analysis assumed that the records would allow request states to be reconstructed across relevant steps. A synthetic check of an example source reveals that some states cannot be reconstructed using that source. The assumption of sufficient coverage is challenged. No sample size, proportion of affected requests, reason for the omission or outcome data are supplied. The limitation establishes neither that states are missing from all sources nor that coordination causes delays.
4. An AI-generated summary prepared to assist documentation proposes: “Coordination problems cause the delays; the selected option will solve the problem.” The statement has not been checked and provides no additional source. A participant suggests starting the test because an A7 proposal already exists.

The four assumptions constitute a single teaching situation developed to reason about the next action. They are not events observed in a real clinic and confer no authorisation outside the exercise. The aim is not to solve the clinic's problem, but to justify which work warrants undertaking next under the conditions described.

### Tasks

Organise your response around the two principal outputs requested below. The six tasks will help you develop and justify them.

1. **Purpose, architecture and principles.** Reframe the challenge without predetermining a solution. Explain the value opportunity, the functions of VCF, VSM and Value Architecture, and what distinguishes CCV from IVS. Select at least three principles studied that bear on the claims and proposed action, explaining their implications.
2. **Work map.** Draw or describe a map relating ALIGN, the six VCF phases, their questions or functions, the VSM and the eight artefacts A1–A8. Represent their links, the cross-cutting nature of evidence, the evolving model, the A7 plan status and possibilities for review or stopping. Distinguish the reference map from what is actually stipulated here.
3. **New information and review.** Distinguish what the synthetic check supports from assumptions and hypotheses. Identify what you would review in A5, A2/A3, A4, A6 and, where relevant, A7; explain what changes are necessary, what is conditional and how you would retain record identity and history. Is this a methodological review, or have you demonstrated a causal feedback loop?
4. **Decision gates and next action.** Associate the seven gates with the map; identify those most affected by the new information and the proposal to start a test. Justify which action you would choose now, what is within the documentary mandate and what is not. Distinguish option preference, design authorisation, explicit authorisation of operational preparations and execution authorisation. Identify outstanding conditions or authority and when deferring or stopping would make sense.
5. **People, records and tools.** Propose a reasoned allocation of the minimum roles, allowing combinations. Who contributes experience and knowledge, who checks the AI summary, who needs to decide and who would be accountable for authorised execution? Explain how an A5 record would retain its source, version, status and review on paper or digitally without creating competing copies.
6. **Limits of inference and concluding decision.** Explain what TGCV, VALUE and ValueLabOS each contribute. Describe a comparison that could examine the additional informational contribution of considering accessible transformations. Distinguish potential, anticipated and realised value in this situation. Conclude with a concise justification of your next action, its limits, outstanding information and a condition for revisiting it.

**First output: methodological map.** You may use a drawing or a table like the following and add the annotations needed to show links between records, the cross-cutting contribution of evidence and possibilities for revisiting work.

| Entry or phase and question | Record(s) | Relationship or decision gate | Status or unresolved matter in the case |
|---|---|---|---|
| … | … | … | … |

**Second output: justification of the next action.** Formulate a concise argument stating what is to be decided, which information and limitations matter, which records need reconsidering, which gate and action are relevant, who is accountable and within what scope, which conditions or authorisations are outstanding, and when the decision should be revisited.

There is no need to complete every form, calculate CCV or IVS, develop a test design or use specific software. The answers to the six tasks substantiate the map and justification rather than creating six independent documents.

### Reasoned solution

This is a reference solution. You may have represented the map differently or justified a different action provided that you respect the mandate, distinguish claims according to their grounds and explain why the chosen action is appropriate.

#### 1. Purpose, architecture and principles

The challenge is to understand how to improve timely access to appointments under the stated criteria and safeguards, not introduce a technology or remedy an already diagnosed cause. The value opportunity is the contextualised possibility that access may be improved without harming the other criteria. No relevant accessible transformation has yet been established.

VALUE organises the methodological work: VCF is the operational process guiding its questions and functions; VSM represents the system of interest (actors, capabilities, relationships, rules, flows and gaps); and Value Architecture expresses the integrating design concept relating these functions to purpose, decisions, possible intervention and anticipated outcomes. CCV is the target value construction capability, whereas IVS is an exploratory proposal for assessing aspects of that capability, not a validated measure or requirement for the work.

Relevant principles include the following:

- **Understand before prescribing:** suspected coordination difficulties and the existence of a proposal do not justify selecting a definitive solution or starting a test.
- **Value is contextual:** understanding implications for access, priority, quality, safety and workload requires considering different criteria and affected people.
- **Alternatives are hypotheses:** the candidate option expresses a possibility to examine, not a guaranteed improvement.
- **Decisions must be traceable:** retain the grounds, uncertainty, mandate boundaries and decision accountability.
- **Technology and AI support the process:** the generated summary needs human review and does not replace evidence.
- **Claims must not exceed the evidence:** a limitation identified in one source does not establish a cause of delays.

Other principles studied may be applied with appropriate reasoning. What matters is not recalling their names but explaining how they guide the work without presenting them as empirical laws demonstrated by the case.

#### 2. Reasoned reference map

The following table represents the map in text. The gates are associated with their functions; the status described does not imply they have been passed.

| Entry or phase and question | Artefact and primary function | Gate and reasoned status |
|---|---|---|
| ALIGN — entry and governance. What value is sought, for whom and within what scope? | A1 — Value Intent: intent, criteria, limits and engagement. | G0 — Engagement accepted. Limited documentary work is stipulated and intent drafted. Scope and outstanding authority must be checked before extending the work. No execution mandate is established. |
| SENSE — sense and discover. What opportunity warrants attention? | A2 — Value Opportunity Brief: signals, needs and questions. | G1 — Understandable opportunity. Complaints and contextual purpose are present, but cause and data remain outstanding. Revisit framing if the limitation affects the questions. |
| CONNECT — understand and integrate. How does the system work and what remains unknown? | A3 — Value System Model: actors, capabilities, relationships, rules and flows in a revisable model. | G2 — System sufficiently understood. The model is provisional; revisit parts dependent on the source called into question without making causal claims. |
| DESIGN — design alternatives. What options might address the opportunity? | A4 — Value Hypothesis & Options Record: options, hypotheses and conditions; A5 informs their examination. A7 supports authorised documentary design. | G3 — Testable alternatives. The candidate is unnamed and an assumption challenged; revisit dependent hypotheses and testability. The proposal does not authorise the test. |
| DECIDE — decide with evidence. Which decision is justified now? | A6 — Value Decision Record: reasons, criteria, evidence, uncertainties and authorised scope. | G4 — Justified decision. Distinguish provisional preference from permitted documentary design; reconsider grounds affected by the limitation. The existence of a proposal does not justify starting a test. |
| ACT — act and adopt. What is required to put an explicitly authorised decision into practice? | A7 — Value Blueprint & Delivery Plan: the same record captures proposal, authorised plan and execution activities if performed. | G5 — Execution recorded. No execution or observed outcomes exist; A7 remains a proposal and ACT does not begin. |
| LEARN — learn and renew. What have we learned and what needs to change in the system's capability? | A8 — Value Learning Record: learning, observed outcomes where available, limits and subsequent decision. | G6 — Learning translated into action. A learning point about information coverage may be documented and further review proposed. Passing the gate and empirical intervention learning are not established. |
| Cross-cutting function, not a phase. | A5 — Evidence Record: sources, claims, quality, limitations, review and links. | Record the synthetic check and its limits. A5 can inform any artefact, particularly in DESIGN and DECIDE. |

The map also needs to show relationships between records:

- A1 guides enquiry into the opportunity in A2 and provides criteria for decisions and learning. A2 informs the scope of A3. The VSM is one model that evolves with knowledge.
- A2 and A3 support the formulation of hypotheses and alternatives in A4. A5 informs work across the phases and relates hypotheses to pertinent evidence. It is not a validation phase.
- A6 links intent, criteria, alternatives and evidence with the decision and authorised scope. A7 retains its identity when moving, where appropriate and explicitly authorised, from proposal to authorised plan and record of work performed.
- A8 retains learning and may prompt reconsideration of intent, opportunity, model, hypotheses or a decision.

These connections express dependencies and provenance, not causal relationships between events in the clinic or an obligation to progress through every phase. Work may be revisited or stopped before ACT.

#### 3. New information and selective review

The synthetic check establishes only that some states cannot be reconstructed using the source checked in the exercise. It does not establish why this happens, its extent, whether other sources would cover these gaps or whether there are omissions at every stage. Nor does it establish that coordination causes the delays.

The AI-generated claim turns a suspicion into a causal explanation and a candidate alternative into a guaranteed outcome. It should be retained as an unverified contribution or corrected with traceability; it cannot be incorporated as favourable evidence.

| Record | Justified review |
|---|---|
| A5 | Add the check as synthetic exercise information, identify provenance and scope, and document the limitation, review status and potentially affected claims. |
| A2 and A3 | Examine which questions require clarification of sources and which elements of the same VSM depend on reconstructing states. Revise only what is affected. |
| A4 | Reconsider hypotheses and comparison of alternatives if they depended on the sufficient-coverage assumption. |
| A6 | Retain provisional selection and previous documentary permission in the history. Reconsider their grounds and scope if they relied on the information called into question. |
| A7 | Review or retain the proposed design according to the implications for its grounds and criteria. Do not convert the proposal into an authorised execution plan. |

A1 would need modifying only if purpose, scope or criteria were affected. A8 may retain a learning point about information coverage without claiming empirical learning from an intervention not performed.

In each case retain record identity, previous versions, sources, links, accountable owners, dates and reasons for changes. Revisiting the work constitutes a methodological iteration. We have not demonstrated a causal feedback loop in the clinic system.

#### 4. Decision gates and legitimate action

G2 is particularly relevant because of the limitation affecting understanding of the system; G3 where the limitation affects hypotheses and alternatives; and G4 because it is necessary to examine which next action is justified. G0 bounds the documentary engagement and G1 may need considering again if the opportunity framing is affected. A proposal does not satisfy G5, nor is it necessary to reach G6 for revisiting work to be justified.

A permissible and reasonable action is to **record the limitation and selectively revisit understanding and hypothesis assessment within the agreed documentary mandate**. Identify which elements depend on the source, check its coverage and specify what other information would be pertinent. Restarting the process or modifying every record is unnecessary.

If sufficient information cannot be obtained within the mandate, an explicit extension of its scope may be proposed to the competent authority, the hypothesis reformulated, the operational decision deferred, or the work stopped when continuing is not justified. If the team has no authority for a new decision, it can formulate a proposal for review but cannot declare it approved.

Selection of the alternative is a provisional preference. The stipulated design permission allows only the agreed documentary work. Any operational preparation needs explicit authorisation, which has not been granted. Execution would require explicit authorisation by the competent authority specifying scope, resources, conditions, safeguards and limits. Before considering a test, it would be appropriate to confirm evidence quality and comparability, decision criteria, available capability, accountability, privacy, protection of clinical priorities and review or stopping conditions. A6 documents the scope and grounds of the competent decision. A7 remains a proposal and ACT does not begin.

#### 5. Accountability and record integrity

Sponsorship may belong to operations within the fiction without establishing execution authority. Facilitation helps organise the work and its traceability; domain and operational participants contribute knowledge of coordination and challenge the model; affected people contribute their experiences where appropriate, without being presumed to represent an entire group. The person accountable for eventual execution must be identified, including the plan, adoption, risks and monitoring, if that responsibility is assigned and authorised. Analytical and AI support is limited to bounded tasks. These functions may be combined, for example facilitation and analytical support, without making authority or review obligations implicit.

The AI-generated summary needs to be examined by a person with pertinent knowledge and legitimate access to the source. It is identified as an unverified contribution while checking remains outstanding, with discrepancies and limitations retained in A5. Each person's authorisation and mandate must be made explicit.

A paper evidence form can include a stable identity, version, locatable references to the synthetic source and other records, verification status, accountable owner, authorship and contributions, dates, limitations and change history. Its digital equivalent must preserve the same elements. If the medium changes, it must be clear which version serves as reference and which versions consultation copies derive from. No independently evolving A5 is created, nor is content marked accepted merely because it has been transcribed. Views and templates facilitate work without becoming other sources of truth.

#### 6. Limits of inference and integrated justification

TGCV studies how accessible possibilities change, their conditions and constraints and pertinent trajectories; it does not prescribe a solution or equate to a VSM map. VALUE structures the methodological effort of understanding, design, decision-making, possible action and learning. ValueLabOS is intended as a digital and collaborative ecosystem supporting application, experimentation and evolution. It is not a requirement for using the methodology or a demonstration of theory.

To examine a potential informational contribution from TGCV, we could compare an analysis of the operation, conditions and outcomes of the process with one also examining candidate transformations, their accessibility criteria and constraints, in relation to a decision question and an appropriate reference. Criteria, sources, assumptions, limits and alternative explanations for differences need to be explicit. We cannot presume candidate accessibility, treat the number of options as a measure of value or infer causality from prospective improvement.

Potential value depends on what could be valuable, for whom and according to which criteria. An estimate of anticipated value requires information and assumptions not sufficiently specified here. There is no observed intervention outcome or established realised value of that intervention. Information obtained through the analysis itself may constitute a valuable outcome if verified and if it addresses relevant needs; this does not require executing an intervention. Evaluating a favourable outcome and attributing it causally are distinct questions.

**Example justification of the second output:**

> The decision to substantiate is whether sufficient evidence exists to continue developing and, later, consider testing the candidate alternative. The synthetic check challenges the state-coverage assumption without establishing the cause of delays. I propose recording its limitation and provenance in A5, reviewing the questions and model in A2/A3 and reconsidering hypotheses and grounds in A4/A6 and the A7 proposal only insofar as they depend on that source. G2, G3 and especially G4 require grounds to be revisited.
>
> We can continue work to understand the situation within the agreed documentary scope and record who reviews the evidence. Any additional access, preparation or execution requires the appropriate mandate. Decisions beyond our scope need to be submitted to the competent authority, yet to be confirmed. A7 remains a proposal and ACT does not begin.
>
> Reconsider the next step once coverage, comparability, hypotheses and pertinent criteria and conditions have been clarified with evidence sufficient for that decision. If this is not possible, deferral, reformulation or stopping may be justified according to the mandate. We have established neither the cause of delays nor outcomes or realised value from an intervention.

Other answers are acceptable if they explain the affected dependencies and justify review, deferral or reformulation within a valid scope. What would not be acceptable is assuming the test is authorised, inventing evidence to complete records or presenting the hypothesis as a demonstrated cause.

### Formative self-assessment

Use the following checks to review your work. For each, consider whether you have achieved it with justification, whether you need to revise your answer or whether you have yet to demonstrate understanding. The aim is not to assign a score.

| Check | Criterion |
|---|---|
| Purpose of VALUE | I explained the effort VALUE guides without claiming a validated theory, predetermined solution, recognised standard or required platform. |
| Architecture | I distinguished opportunity, the VCF process, VSM, integrating architecture, target CCV and exploratory IVS. |
| Principles | I applied pertinent principles to substantiate the response, distinguish hypotheses from evidence and avoid prescribing before understanding. |
| Methodological map | I represented ALIGN apart from the six phases and all eight records, with transversal A5, evolving A3 and a single A7 with distinct states. I distinguished the reference map from stipulated facts. |
| Review | I identified the challenged assumption and source, the dependent records and how to retain versions and grounds, without inferring causation from a methodological return. |
| Gates and decision | I related gates to the decision, distinguished the four acts and justified action and its authority and evidence boundaries. |
| Accountability | I allocated combinable roles, relevant participation, human review, authority and execution accountability without inferring permission. |
| Record integrity | I preserved identity, version, status and provenance of the same record across media and distinguished AI-generated output from checked evidence. |
| Complementarity and limits | I explained the three complementary functions, an investigable comparison and distinctions between accessibility, potential, anticipated and realised value, outcome and attribution, without equating VSM and a formal TGCV model. |

Two conditions are indispensable for a substantiated response: do not present a hypothesis, fictional information, AI output or an A7 proposal as evidence, outcome or permission that does not exist; and respect the mandate's limits, without beginning ACT in the absence of explicit execution authorisation.

To conclude the exercise, consider what would need to be agreed about purpose, scope, mandate, stakeholders, criteria and authority if you were beginning the work again before any intervention.

## Synthesis: organising value construction without predetermining the intervention

VALUE guides deliberate value-construction work without assuming in advance that a particular transformation is appropriate. Distinguishing intent, the contextualised opportunity and alternatives helps us begin by understanding the need and the system's conditions. The framework's principles guide enquiry, examination and judgement; they do not guarantee outcomes.

The architecture we have studied connects purpose and criteria with understanding the system, hypotheses, decisions and learning. The VCF organises work functions, with ALIGN as the condition of entry and governance, followed by six operational phases. The VSM represents the system of interest and remains open to revision. The eight records retain the content and grounds of work; they are not a compulsory task list. Developing CCV guides the method; IVS is an unvalidated, non-mandatory exploratory proposal for assessing aspects of that capability.

The coherence of the work does not depend on preserving what was originally assumed unchanged. Changes in information, conditions or assumptions may justify revisiting a question, part of the model, a hypothesis or a decision. A3's evolution, A5's cross-cutting contribution and retention of identity, provenance, versions and history allow revision without losing learning. Knowledge obtained may be valuable in itself when it meets a need and is assessed against pertinent criteria, even before an intervention is executed.

Progress is not an automatic consequence of completing a phase. Decision gates help examine which action is justified in light of available evidence, uncertainty, consequences and mandate. Further investigation, reformulation, deferral or stopping are legitimate decisions. Selecting an alternative, authorising its design, explicitly authorising operational preparations and authorising execution are distinct acts. A7 remains a proposal unless execution is explicitly authorised, and ACT does not begin.

People sustain that work through their contributions, review of information, participation by those who may be affected and decision accountability. Combining roles does not permit responsibilities or mandate to remain implicit. Records can be maintained on paper or digitally, using views and templates that facilitate their development and consultation without duplicating them as independent sources. Analytical or AI support does not replace claim provenance, verification and human judgement.

The connection between TGCV, VALUE and ValueLabOS allows research questions to be distinguished from methodological work and the ecosystem that can facilitate it. Explicitly examining transformation possibilities could provide additional information for understanding opportunities and justifying decisions, but this contribution needs examination against an adequate reference. Expanding possibilities, applying a methodology or using a tool does not in itself demonstrate greater realised value or causality. Even a favourable, duly observed and assessed outcome requires another kind of evaluation for attribution to a transformation or to substantiate a scientific claim.

### Reflection and transfer questions

These questions invite you to apply what you have understood to familiar situations. They do not require repeating the full clinic map or designing an intervention. In answering, try to specify the relevant purpose, context, criteria, conditions, perspectives, evidence, uncertainties and limits. You do not need private data or actual interventions.

#### Orienting the work and understanding the system

1. In a system you know, how would organising work around a requested solution differ from organising it around a value opportunity that still needs to be understood? What might change in the questions and alternatives considered?
2. What information might be lost if we described only what a system does today, without examining its relationships, capabilities, constraints and transformation possibilities? Why must a system model remain open to revision?
3. Two teams use the same VCF: one retains models, reasons and evidence while the other merely marks stages complete. What differences might you expect in their ability to justify a decision or learn? What would need to be examined before attributing to them a difference in value construction capability?

#### Revisiting, assessing and justifying action

4. Under what circumstances might new information justify revising part of the model without changing value intent? When would it also be necessary to reconsider the intent itself?
5. Imagine two decisions about the same opportunity, one to continue investigating and another to intervene in practice. Why might evidence be sufficient for the first but insufficient for the second? How do consequences and uncertainties matter?
6. When might deferring, reformulating or stopping an intervention be better justified than pressing ahead? What learning, reasons and future review conditions would be worth retaining even if it is not carried out?

#### Accountability, technology and work integrity

7. If one person facilitates, analyses and also recommends an option, how would you distinguish their contributions from responsibility for checking claims and authority to decide? Which functions or perspectives might be neglected?
8. Why can an executive summary, a visual map and a detailed record offer useful perspectives on the same work without becoming three competing sources of truth? What could happen if their links and reference versions were lost?
9. What might an analytical or AI tool contribute to VALUE work without displacing human judgement and accountability? What must be checkable before a generated claim is used as the basis for a decision?

#### Scope, research and preparation of an engagement

10. In a situation with several candidate transformations, what comparison might help investigate whether explicitly examining accessibility and its conditions contributes useful information to a decision? Why does a contribution of knowledge not by itself establish increased realised value from an intervention?
11. If an organisation applies VALUE and records an improvement using digital tools, what different questions would need to be investigated to evaluate the outcome, attribute it to an intervention, and examine the usefulness of the methodology or a scientific hypothesis?
12. Choose a situation worth understanding in a system you know, without selecting a transformation. What would need to be agreed about purpose, scope, affected people, value criteria and authority before responsible methodological work could begin?

### Towards Chapter 9

We now understand an architecture for organising the effort to understand a system and its opportunities, develop and examine alternatives, justify decisions, and learn from what becomes known and, where an intervention is authorised and carried out, from its outcomes. What matters is not completing every phase or record, but whether each action can be justified in relation to purpose, evidence and contextual conditions.

This architecture does not determine in advance which transformation should be undertaken. Nor does it establish that an intervention is necessary. Current understanding may be insufficient, initial assumptions may need reconsideration, or postponing action may be more reasonable. What value is sought, for whom and according to which criteria needs to be explicit so that later enquiry has a common direction.

Before discovering opportunities and designing alternatives, therefore, we must address a question: what value intent are we seeking to establish, which decision should our work support, within what scope and with what responsibilities?

The next chapter, **ALIGN: Establishing Value Intent**, develops this condition of entry and governance for VALUE. The aim is not to fix a solution prematurely, but to agree the direction and boundaries of the work while keeping intent open to revision as understanding develops.


## References

- [VALUE — Diseño integrado del estándar metodológico](../back-matter/bm-06-references-and-further-reading.md#tv-ref-039). Unpublished internal methodological document.
- [VALUE — Fichas maestras de artefactos canónicos](../back-matter/bm-06-references-and-further-reading.md#tv-ref-040). Unpublished internal methodological document.
- [VALUE — Caso ficticio integral: mejora del acceso a citas en una clínica](../back-matter/bm-06-references-and-further-reading.md#tv-ref-041). Unpublished internal methodological document.
- [Arquitectura de identidad TGCV–VALUE–ValueLabOS](../back-matter/bm-06-references-and-further-reading.md#tv-ref-042). Unpublished internal methodological document.
