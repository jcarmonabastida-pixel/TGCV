---
content_id: TV-CH-05
language_pair_id: TV-CH-05
title: "From Accessible Possibilities to Trajectories"
language: en
content_type: chapter
status: draft
version: 0.3
created: 2026-12-08
updated: 2026-12-08
authors: []
reviewers: []
summary: "Examines how accessible transformations relate to admissible sequences and the actual evolution of a system."
part: TV-P1
chapter: TV-CH-05
parent_id: TV-P1-OV
concepts:
  - TV-TERM-001
  - TV-TERM-020
  - TV-TERM-021
  - TV-TERM-022
  - TV-TERM-024
prerequisites:
  - TV-CH-04
related:
  - TV-CH-06
  - TV-TERM-025
  - TV-TERM-026
references:
  - TV-REF-017
source_assets:
  - 01_CORE/architecture/TGCV_CORE_v_current.md
  - 05_ASSETS/TRANSFORMATIONAL_VALUE/metadata/reviews/TV_CH_05_DIDACTIC_DESIGN_v0.1.md
  - 05_ASSETS/TRANSFORMATIONAL_VALUE/metadata/reviews/TV_CH_05_SECTION_SOURCE_MAP_v0.1.md
---

# Chapter 5 — From Accessible Possibilities to Trajectories

## Learning objectives

By the end of this chapter, the reader should be able to:

1. **Distinguish** between accessible, selected and actually realised transformations.
2. **Analyse** the reachability of states through admissible sequences of transformations under specified conditions and analytical horizons.
3. **Interpret** branching, convergence, path dependence and reversibility in the evolution of a system.
4. **Analyse** how timing, delays, disruptions and substitution alternatives may affect the possibilities for continuing a trajectory.
5. **Understand** how realised transformations, feedback mechanisms and adaptation may reconfigure the system's future possibilities.
6. **Distinguish** between admissible, intended, realised and observed trajectories, and interpret the differences between them.
7. **Recognise** the limitations of available information and of explanatory, predictive and causal inferences about a system's possibilities and trajectories.

## Introduction

In earlier chapters, we examined which transformations are within a system's reach and how conditions, relationships and constraints may alter those possibilities. We now turn to how the system may evolve from them.

Knowing the possibilities available at a particular moment is not enough to determine what happens next. Some may never be used; others may cease to be available before they are realised. A realised transformation may, in turn, alter the conditions under which subsequent transformations are assessed.

Our analysis must therefore consider the succession of states and transformations, the conditions under which a sequence can continue, and the time available. It must also distinguish possible courses of evolution from what actually happens and what we can establish through observation.

This chapter develops those distinctions and lays the groundwork for the subsequent analysis of outcomes and value.

## 5.1 Possibilities, choices and actual transitions

### From possibilities to choices

The [space of accessible transformations](../../../glossary/en/accessible-transformation-space.md) helps us examine which transformations are within a system's reach under specified conditions. It does not necessarily describe the transformations that will be realised.

Where a deliberate decision is involved, several [accessible transformations](../../../glossary/en/accessible-transformation.md) may be considered, and one selected according to the relevant objectives, priorities or decision criteria. Selection expresses a choice; it does not necessarily alter the available possibilities in itself.

Consider again the remote pipe inspection example from the previous chapter. Suppose that, under the conditions being considered, images acquired during inspection can either be transferred to a remote platform or stored locally for later retrieval. Both alternatives satisfy the specified image-handling requirements. The responsible team may choose the first without the second ceasing to be accessible.

### From choice to realisation

Selecting a transformation does not guarantee its realisation. Between selection and execution, the conditions that made it accessible may change. An attempt may also be made without producing the intended change.

In the pipe example, if communications are disrupted before remote transfer begins, the selected alternative must be reassessed. If transfer requires that service and no compatible alternative channel exists, the planned procedure cannot be carried out while that condition persists.

Local storage may provide a way to continue, provided the images remain available and the conditions required for storage and retrieval are still satisfied. Its inclusion in the initial assessment does not remove the need to check its accessibility in the new situation.

It is therefore useful to distinguish which transformation was within reach, which was selected, which was attempted and what change actually occurred. These distinctions support analysis; they are not a mandatory sequence of stages.

### Deliberate and non-deliberate transitions

Not every change a system undergoes results from a conscious choice. Some arise through automatic mechanisms; others are unintended or unwanted changes.

For example, a drop in pressure might automatically activate a protective mechanism in the installation if its activation conditions are met. This response is a separate change from the inspection and requires no new human decision at the moment it occurs.

An analysis of system evolution must account for such possibilities without attributing intentions to every change. Likewise, acquiring information about the pipe changes the information state but does not imply that the pipe's physical condition has changed.

### What can be inferred from a transition

A [transition](../../../glossary/en/transition.md) connects two [system states](../../../glossary/en/system-state.md). Observing the subsequent state does not automatically reveal all the possibilities that existed before the change or identify the mechanism that produced it.

If we know that the pipe images are available for analysis, that fact alone does not establish whether they were transferred through the remote platform or retrieved from local storage. Nor does it establish whether both alternatives were available when the decision was made.

To understand how the system evolves, we must consider the transformations that were possible in each situation, those that were actually realised, and the conditions under which they followed one another. The next section examines how such sequences can be analysed.

## 5.2 Transformation sequences and trajectories

### From individual transformations to sequences

An accessible transformation from one state may lead to another state with a different set of available possibilities. Analysing a sequence therefore requires more than identifying the transformations accessible at the outset: each step must be assessed in the situation in which it could take place.

In the pipe example, preparing equipment, acquiring images, transferring or retrieving them, and analysing them may each require different conditions. Having the equipment available initially does not guarantee that the images can subsequently be transferred. The sequence is admissible if each transformation can be realised from the corresponding state, within the specified conditions, transition rules and time limits.

Discrete planning provides a useful formal representation of this distinction. [LaValle (2006, Section 2.1.1)](../back-matter/bm-06-references-and-further-reading.md#tv-ref-017) describes actions whose applicability depends on the state, together with rules specifying the state resulting from their application. We use this model as an explanatory resource, not as a universal description of systems.

### Reachability of states

> **[Reachability](../../../glossary/en/reachability.md)**
>
> The property of a state or configuration of being reachable from an initial state through an admissible sequence of transformations, under specified conditions, transition rules and analytical horizon.

Accessibility concerns a transformation assessed in a particular situation, whereas reachability concerns a state that can be reached. A state may be reachable even if no single transformation leads directly to it from the initial state.

![Two branches leave S₀ for S₁ and S₂, followed by S₃ and S₄ respectively; both lead to S₅. All five subsequent states are shaded.](../../../assets/diagrams/TV-DIA-003/source/admissible-sequences-reachability.en.svg)

*Figure 5.1. Admissible sequences and reachable states.* Arrows represent admissible transitions under stipulated deterministic rules and conditions. The horizon is up to three transitions. Shading identifies states reachable through one or more transitions, excluding S₀ by convention in this figure. Arrows do not necessarily represent realised changes or establish causality.

S₅ cannot be reached in a single step from S₀, but it is reachable through either of the two three-transition sequences shown. If the horizon were reduced to two transitions, S₅ would no longer be reachable within that horizon and model.

### System trajectories

> **[Trajectory](../../../glossary/en/trajectory.md)**
>
> A temporal sequence of system states and the transitions connecting them, within a specified analytical scope.

In the preceding figure, S₀ → S₁ → S₃ → S₅ and S₀ → S₂ → S₄ → S₅ represent two admissible trajectories. Both reach the same represented state, but pass through different intermediate states. Reachability addresses whether an admissible sequence to a state exists; trajectory analysis examines how states and transitions follow one another.

An admissible trajectory is not necessarily the intended or actually realised trajectory. In the inspection example, two image-handling procedures might produce diagnostic information satisfying the same requirements. This does not imply equal duration, cost or consequences, or any physical change to the pipe.

### Changes in accessible possibilities and reachable states

Adding an accessible transformation may expand the set of reachable states, but need not do so. Consider two configurations of a simple model with the same states A and B.

![In the first configuration, τ₁ connects A to B; in the second, τ₁ and τ₂ connect A to B. In both, B is the only state reachable in at least one step.](../../../assets/diagrams/TV-DIA-004/source/alternatives-same-reachable-states.en.svg)

*Figure 5.2. More accessible alternatives, same reachable states.* The represented states, existing transformation rules, remaining conditions and one-transition horizon are held fixed. The new alternative τ₂ leads to the same state B as τ₁.

In the second configuration, two transformations rather than one are accessible from A, but the set of states reachable in one transition remains {B}. If subsequent possibilities from B remain unchanged, that change alone does not expand the reachable set over longer horizons either.

In the inspection example, an additional transfer channel might deliver the same diagnostic information as the existing channel. Although it does not expand the reachable states in the chosen representation, it might reduce a dependency or provide an alternative during a disruption. Such potential benefits require separate assessment; they cannot be inferred solely from the number of accessible transformations.

The next section examines how trajectories may branch, converge and condition subsequent possibilities.

## References

- [LaValle, S. M. (2006). *Planning Algorithms*. Cambridge University Press.](../back-matter/bm-06-references-and-further-reading.md#tv-ref-017)
