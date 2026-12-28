---
content_id: TV-CH-08
language_pair_id: TV-CH-08
title: "Introducing VALUE"
language: en
content_type: chapter
status: draft
version: 0.2
created: 2026-12-28
updated: 2026-12-28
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

The example raises questions that cannot be answered by immediately proposing a solution. Who should participate in understanding the situation? What information needs to be gathered and checked? Which capabilities and conditions should be examined? Who has the authority to decide whether to investigate further, design an alternative or carry out an intervention? We will use this case throughout Part II, drawing on the [complete fictional clinic appointment-access case, version 1.1](../back-matter/bm-06-references-and-further-reading.md#tv-ref-041). The clinic and the situations we examine are invented for teaching purposes. They constitute neither real healthcare data nor evidence of the effectiveness of an intervention or of VALUE.

VALUE offers a way to structure this work. It is an evolving, applied methodological framework intended to guide deliberate, repeatable and sustainable value construction. It brings together an operational process, a model of the system under study, records that preserve knowledge and decisions, and explicit responsibilities. Its [integrated methodology design, version 0.4](../back-matter/bm-06-references-and-further-reading.md#tv-ref-039), and [artefact specifications, version 0.1](../back-matter/bm-06-references-and-further-reading.md#tv-ref-040), provide reference points for understanding this architecture. The process is not a sequence that must be completed: a better understanding of the situation may justify reframing an intention, revisiting an alternative, deferring a decision or stopping the work. If an authorised intervention is carried out, we still need to examine the outcomes observed, the value they have and the evidence that supports attributing them to the intervention.

This chapter introduces VALUE's identity, purpose, principles and components before exploring how to apply them in detail. It distinguishes the framework from the TGCV research programme and the ValueLabOS digital and collaborative ecosystem (see the [TGCV–VALUE–ValueLabOS identity architecture, version 0.1](../back-matter/bm-06-references-and-further-reading.md#tv-ref-042)). The ability to apply the method with or without digital tools does not remove the need to check knowledge and take responsibility. Nor does applying the method guarantee that value will be constructed or establish TGCV's scientific validity in itself.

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

We call it a **methodological framework** because it establishes a way of organising and connecting the work without prescribing in advance which transformation should be undertaken in each system. The [integrated VALUE design (version 0.4)](../back-matter/bm-06-references-and-further-reading.md#tv-ref-039) sets out this reference architecture. The framework is evolving: applying, evaluating and reviewing it may provide grounds for refining it.

Our starting point is the concept of value construction examined in Chapter 7. From this perspective, the aim is not solely to obtain a valuable outcome from a particular intervention. VALUE seeks to help the system develop the [capability](../../../glossary/en/system-capability.md) to combine knowledge, capabilities and opportunities to construct value in other situations as well. The framework guides work towards that aim; whether the capability actually develops depends on the system's conditions, how the methodology is applied and the outcomes that can be examined.

### Constructing value deliberately, repeatedly and sustainably

These three expressions characterise what VALUE seeks to achieve. It is helpful to distinguish them.

- **Deliberately.** Make the intention to construct value explicit, including for whom and according to which criteria, so that it guides the exploration of possibilities and the evaluation of alternatives. For the clinic, the aim of improving access to appointments does not yet determine which change should be made.
- **Repeatedly.** Be able to organise further value-construction efforts by drawing on acquired knowledge, capabilities and learning, and revising them where necessary. This allows different situations to be addressed without imposing the same solution or expecting identical outcomes. If the clinic's conditions change, the team will need to reconsider which transformations are appropriate.
- **Sustainably.** Consider both the conditions needed to sustain benefits and the renewal of capabilities that make continued value construction possible. As we saw in [Section 7.5](ch-07-understanding-value-construction.md), achieving an improvement at one point in time does not guarantee its continuity. In the clinic, we would need to consider, among other factors, the costs, risks and workload involved in sustaining a possible new practice.

These orientations do not constitute a different definition of value construction or conditions that every instance of value construction must satisfy. They express what VALUE aims to support. Nor are they demonstrated outcomes merely because the framework has been applied.

### What VALUE is not and what it does not guarantee

Understanding the scope of a methodology also requires distinguishing the work it helps to structure from what it cannot establish in itself.

| VALUE is not… | Distinction |
|---|---|
| A validated scientific theory | It proposes a way to organise value-construction work. Coherence among its components does not demonstrate empirical effectiveness or verify scientific hypotheses about the transformation of systems. |
| A recognised standard or certification | It is an evolving methodological reference architecture. Having a documented version does not amount to recognition, accreditation or external adoption. |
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

The [TGCV–VALUE–ValueLabOS identity architecture (version 0.1)](../back-matter/bm-06-references-and-further-reading.md#tv-ref-042) distinguishes three complementary elements. TGCV develops and tests knowledge about the possibilities and dynamics of system transformation; VALUE structures the methodological effort of value construction; and ValueLabOS is a proposed digital and collaborative ecosystem intended to facilitate application, experimentation, evaluation and evolution of the framework. VALUE is not a mandatory implementation of a theory, nor does it depend on using that ecosystem. We will return to this relationship at the end of the chapter.

Having established the purpose and scope of VALUE, we can ask which elements of the work need to be connected to put it into practice. How can we bring together the opportunities to be understood, the system model, the process that guides the intervention and the decisions that govern it? The next section introduces the architecture that connects these elements.

## References

- [VALUE — Diseño integrado del estándar metodológico](../back-matter/bm-06-references-and-further-reading.md#tv-ref-039). Version 0.4 (2026-10-30). Unpublished internal methodological document.
- [VALUE — Fichas maestras de artefactos canónicos](../back-matter/bm-06-references-and-further-reading.md#tv-ref-040). Version 0.1 (no documented date). Unpublished internal methodological document.
- [VALUE — Caso ficticio integral: mejora del acceso a citas en una clínica](../back-matter/bm-06-references-and-further-reading.md#tv-ref-041). Version 1.1 (no documented date). Unpublished internal methodological document.
- [Arquitectura de identidad TGCV–VALUE–ValueLabOS](../back-matter/bm-06-references-and-further-reading.md#tv-ref-042). Version 0.1 (2026-10-30). Unpublished internal methodological document.
