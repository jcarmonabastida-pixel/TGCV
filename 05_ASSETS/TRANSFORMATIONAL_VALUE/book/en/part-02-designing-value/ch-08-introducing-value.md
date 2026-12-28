---
content_id: TV-CH-08
language_pair_id: TV-CH-08
title: "Introducing VALUE"
language: en
content_type: chapter
status: draft
version: 0.1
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

## References

- [VALUE — Diseño integrado del estándar metodológico](../back-matter/bm-06-references-and-further-reading.md#tv-ref-039). Version 0.4 (2026-10-30). Unpublished internal methodological document.
- [VALUE — Fichas maestras de artefactos canónicos](../back-matter/bm-06-references-and-further-reading.md#tv-ref-040). Version 0.1 (no documented date). Unpublished internal methodological document.
- [VALUE — Caso ficticio integral: mejora del acceso a citas en una clínica](../back-matter/bm-06-references-and-further-reading.md#tv-ref-041). Version 1.1 (no documented date). Unpublished internal methodological document.
- [Arquitectura de identidad TGCV–VALUE–ValueLabOS](../back-matter/bm-06-references-and-further-reading.md#tv-ref-042). Version 0.1 (2026-10-30). Unpublished internal methodological document.
