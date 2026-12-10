---
content_id: TV-CH-05
language_pair_id: TV-CH-05
title: "From Accessible Possibilities to Trajectories"
language: en
content_type: chapter
status: approved
version: 1.2
created: 2026-12-08
updated: 2026-12-10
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
  - TV-TERM-009
  - TV-CH-06
  - TV-TERM-025
  - TV-TERM-026
  - TV-TERM-027
references:
  - TV-REF-007
  - TV-REF-016
  - TV-REF-017
  - TV-REF-018
  - TV-REF-019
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

| Transformation | Analytical question |
|---|---|
| Accessible | Can it be realised under the conditions being considered? |
| Selected | Has it been chosen for realisation? |
| Attempted | Has an attempt to realise it begun? |
| Realised | Has the corresponding change actually occurred? |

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

In Figure 5.1, the transitions available from S₀ lead directly only to S₁ or S₂. To determine whether S₅ is reachable, we must also examine the possibilities from those intermediate states and from S₃ or S₄. Immediate accessibility does not in itself describe the set of states reachable through multiple steps: that set depends on the conditions and rules applicable at each state and the chosen horizon.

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

## 5.3 Branching, convergence, path dependence and reversibility

### Branching and convergence

Several admissible continuations may exist from the same state. Realising one transformation rather than another may lead to different intermediate states and alter the possibilities available at subsequent steps. Branching allows us to examine alternative courses of evolution without assuming that all will be realised or assigning probabilities that we do not know.

Different sequences may also lead to the same represented state. We then speak of convergence relative to the variables and level of detail chosen to describe that state.

![From A, either B or C can be reached; both branches lead to D.](../../../assets/diagrams/TV-DIA-005/source/branching-convergence.en.svg)

*Figure 5.3. Branching and convergence.* Under stipulated conditions and deterministic rules, both sequences A → B → D and A → C → D are admissible within a two-transition horizon. D represents the same state according to the selected variables. The arrows do not demonstrate that either sequence occurred.

Convergence does not imply that both sequences required the same resources, took the same time or produced the same consequences. If any of those differences matters to the analytical question, it should be incorporated into the system description.

If two paths converge according to the selected variables but leave different capabilities, resources or commitments that affect subsequent possibilities, the state representation may need to be enriched to distinguish those conditions. Convergence depends on the chosen representation and does not imply restoration of all earlier conditions.

### Path dependence

A system's history may be relevant to understanding its current possibilities. Observing that two events followed one another, or that two systems followed different paths, is not sufficient. We need to examine which effects of those paths persist and how they condition subsequent possibilities.

> **[Path dependence](../../../glossary/en/path-dependence.md)**
>
> The property whereby prior events or sequences condition subsequent possibilities through persistent effects on relevant system states or conditions.

In the study of technology adoption, [Arthur (1989)](../back-matter/bm-06-references-and-further-reading.md#tv-ref-018) analyses increasing-returns mechanisms through which accumulated experience may reinforce particular alternatives. [Pierson (2000)](../back-matter/bm-06-references-and-further-reading.md#tv-ref-019) examines these mechanisms in political analysis and distinguishes broader and narrower conceptions of path dependence.

These works illustrate particular mechanisms. The definition used here does not require increasing returns or permanent lock-in to a configuration.

Consider the pipe inspection again. Suppose two procedures produce equivalent diagnostic information. In one, the team develops and retains the capability to process images locally. In the other, a service relationship with a remote platform is established without acquiring that local capability. Suppose further that the acquired capabilities and commitments persist until the next inspection, and that each procedure then has only its corresponding processing option available.

![A branches into B and C, leading respectively to D₁ with local capability and D₂ with remote service; subsequent processing alternatives differ.](../../../assets/diagrams/TV-DIA-006/source/path-dependence.en.svg)

*Figure 5.4. Path dependence through persistent conditions.* In an illustrative model with two admissible transitions per path, D₁ and D₂ contain equivalent diagnostic information but differ in their retained processing conditions. We stipulate that τL, local processing, is accessible in D₁ but not D₂, and that τR, remote processing, is accessible in D₂ but not D₁. Other necessary conditions are assumed satisfied. The arrows do not constitute causal evidence.

Within this example, the difference in subsequent possibilities is explained by the persistence of capabilities and relationships acquired along the earlier paths. It does not follow merely from the paths being different. In a real system, those conditions, their persistence and the alternatives available under different paths would need to be established.

### Reversibility

A transformation may be reversible with respect to particular system properties if an admissible sequence can restore their previous values within the horizon being considered. This possibility must be assessed from the resulting state, rather than assumed from the accessibility of the initial transformation.

Recovering an observable configuration does not guarantee restoration of all earlier conditions. For example, returning to a remote platform after adopting a local procedure might require restoring the service, recovering knowledge or renewing permissions. If these conditions are not met, the intended return may not be admissible within the specified horizon.

Path dependence and reversibility are distinct questions. Persistent effects of a decision may condition subsequent possibilities without preventing recovery of an earlier configuration. Likewise, inability to restore a property within a given horizon does not establish permanent lock-in.

### Bringing the example together

The inspection procedures allow us to distinguish three questions: whether different sequences can produce equivalent diagnostic information; whether acquired capabilities and relationships condition future inspections; and whether an earlier procedure can be restored under current conditions.

Answering one question does not automatically resolve the others. In particular, equivalent information does not establish equivalent future possibilities or determine which procedure constructs more value.

The next section incorporates timing, delays and windows of opportunity into sequence analysis.

## 5.4 Timing, delay, sequencing and windows of opportunity

### Time as a condition of accessibility

The conditions enabling a transformation may vary over time. A resource may be available only during an interval, an authorisation may expire, or a necessary condition may disappear before an operation is completed.

When examining a sequence, it is therefore insufficient to establish that its transformations are accessible at some point. We must check that relevant conditions hold when each transformation requires them, for the necessary period and within the analytical horizon.

### Duration and delay

The duration of an operation is the time between its start and completion. A delay, by contrast, may postpone its start or the availability of a result relative to the expected time. A scheduled wait is not necessarily a delay.

While waiting, the system may continue to evolve. [Meadows (2008, pp. 38–39)](../back-matter/bm-06-references-and-further-reading.md#tv-ref-007) illustrates this issue through systems in which stocks continue changing while a response is pending, as with inventory awaiting replenishment.

A delay need not alter the duration of subsequent operations to affect their admissibility. It may simply shift their execution to a time when necessary conditions no longer hold.

### Sequencing and concurrency

Some operations require others to have been completed first. Others may proceed simultaneously or partially overlap, provided their requirements and effects are compatible. For example, equipment preparation and documentation review might proceed in parallel if they do not compete for indispensable resources.

In temporal planning, [Fox and Long (2003, section 5.1)](../back-matter/bm-06-references-and-further-reading.md#tv-ref-016) distinguish conditions required at an action's temporal endpoints from those that must hold throughout its execution. They also specify compatibility restrictions for concurrent actions in PDDL2.1 (Planning Domain Definition Language). This formulation illustrates the importance of specifying when conditions must hold; it is not a universal TGCV rule.

### Windows of opportunity

A window of opportunity, in this context, is an interval during which particular temporal conditions necessary for a transformation are satisfied. Depending on the requirements, starting an operation within the interval may suffice, or the entire operation may need to be completed within it.

Consider the pipe inspection again. Suppose a maintenance window extends from hour 3 to hour 5, measured from a common time origin. The inspection operation requires two uninterrupted hours within that window. Preparation takes two hours, followed by a required one-hour wait before inspection can begin. All other necessary conditions are assumed satisfied.

![Two timelines: A prepares from 0 to 2, waits from 2 to 3 and inspects from 3 to 5; B proposes the same operations one hour later, so inspection extends beyond the window.](../../../assets/diagrams/TV-DIA-007/source/sequences-time-windows.en.svg)

*Figure 5.5. Sequences and windows of opportunity.* Sequence A satisfies the temporal requirement. Proposed sequence B, with a one-hour initial delay, does not: inspection scheduled from hour 4 to hour 6 extends beyond the permitted interval. B does not represent a realised trajectory. The timings are hypothetical.

The operations and their durations are identical in both sequences. What changes is their timing relative to the maintenance window. In B, inspection is not admissible at the proposed time under the stipulated conditions.

This does not mean inspection is permanently impossible. A new window or an alternative procedure satisfying the requirements might enable it later. Determining whether the target state is reachable would require examining those alternatives and the relevant horizon.

Completing inspection does not in itself establish that diagnostic information meeting the requirements has been obtained, nor that value has been constructed.

The next section examines how disruptions and substitute alternatives may change the possibilities for continuing a sequence.

## 5.5 Disruption, substitution and loss of possibilities

### Disruption of a sequence

An admissible sequence may cease to be admissible if the conditions necessary for one of its transformations change. Loss of a resource, unavailability of a service or a new constraint may prevent continuation along the intended path.

Disruption does not necessarily mean that transformations already realised must be repeated. To examine how to continue, we need to start from the system's current state and check which conditions still hold and which have changed.

### Substitution and continuity

A substitute alternative allows progress towards a target state through a different transformation or sequence. Identifying an operation with a similar function is not sufficient: we must establish that it is accessible from the current state and that its results allow subsequent operations to meet their requirements.

Consider the pipe inspection again. Suppose that, after images have been acquired, the communications service needed to transfer them to a remote platform is disrupted. If the images remain available, compatible local storage exists, and the images can be retrieved and analysed within the specified time limit, an alternative sequence may allow the required diagnostic information to be obtained.

Substitution does not require the two procedures to be equivalent in duration, cost or resources used. Their admissibility and consequences must be assessed separately.

### Loss of accessibility and loss of reachability

Losing an accessible transformation reduces the alternatives available in the state considered if all other possibilities remain unchanged. However, a target state may remain reachable through another admissible sequence.

![Three graphs compare two paths from A to D, the loss of one path and the loss of both.](../../../assets/diagrams/TV-DIA-008/source/disruption-substitution-reachability.en.svg)

*Figure 5.6. Disruption, substitution and reachability.* The three graphs represent alternative assessments from A, with stipulated deterministic transition rules and a two-transition horizon. Initially, D is reachable through A → B → D and A → C → D. If the transformation from A to B ceases to be accessible, D remains reachable through C. If the transformation from A to C also ceases to be accessible, D is no longer reachable from A in this model. Crossed lines indicate transformations that have lost accessibility; grey states are not reachable from A. Subsequent transitions shown in grey retain their admissibility conditional on being in their source state. No realised trajectories are depicted.

In the pipe example, disruption of communications does not necessarily prevent the diagnostic information from being obtained. If no admissible local alternative exists either, and there are no other paths within the specified model and horizon, the target state is no longer reachable under those conditions.

Not having identified an alternative is not equivalent to demonstrating that none exists. This distinction matters when the system description or knowledge of its conditions is incomplete.

### Recovering possibilities

Restoring a service or introducing a resource may recover a lost possibility or enable a different alternative. To determine whether this allows the target state to be reached, the conditions, current state and remaining time must be reassessed. Restoring communications, for example, does not guarantee that the images remain available or that their analysis can be completed within the time limit.

Recovering a possibility does not in itself demonstrate an improved outcome or the construction of value.

The next section examines how realised transformations themselves may alter the conditions on which subsequent possibilities depend.

## 5.6 Feedback, adaptation and trajectory change

### Reconfiguration of accessible possibilities

So far, we have examined how changing conditions may alter the admissibility of a sequence. Realised transformations themselves may also modify the states and conditions relevant to assessing subsequent possibilities.

Acquiring knowledge, using resources or establishing new relationships may enable some transformations while leaving others outside the accessible space. Its membership may change without an increase or decrease in the total number of possibilities.

![Two states with their conditions and accessible sets of four elements, before and after realising τ₁; τ₃ disappears and τ₅ is added.](../../../assets/diagrams/TV-DIA-009/source/accessible-space-reconfiguration.en.svg)

*Figure 5.7. Reconfiguration of the accessible transformation space.* Two assessments are compared under the stipulated conditions for each state. After realising τ₁, the set changes from {τ₁, τ₂, τ₃, τ₄} to {τ₁, τ₂, τ₄, τ₅}. We assume that τ₁ is repeatable and remains accessible. Vertical lines associate each assessment with its state and conditions; the horizontal arrow represents a realised transformation, not proof that it caused all observed differences.

The comparison identifies which possibilities remain, which are lost and which emerge. Explaining why these changes occurred requires examining the mechanisms and other changes in conditions that may have contributed.

In Figure 5.7, three transformations remain, τ₃ is lost and τ₅ is added. The number of elements remains four, but the composition of the space changes. Comparing quantities alone may therefore conceal relevant changes in admissible sequences or their consequences. Evaluating those changes requires additional criteria and evidence.

### Feedback

As discussed in Chapter 1, a [feedback loop](../../../glossary/en/feedback-loop.md) involves a chain of influences returning to a system variable. Not every change in conditions following a transformation constitutes a feedback loop.

Consider the pipe inspection again. Suppose image analysis provides information indicating a possible defect. Under a procedure requiring such indications to be investigated, targeted inspection of a particular area may become admissible while routine inspection is suspended.

If the decision about what to inspect determines the information obtained, and that information in turn informs subsequent inspection decisions, a feedback mechanism exists. Identifying it requires specifying that chain of influences rather than merely observing a sequence of changes.

An indication of a possible defect is not equivalent to confirming its existence or physically modifying the pipe.

### System adaptation

A system may adjust its operation, capabilities or relationships in response to internal or environmental changes. Here, adaptation describes such adjustments without assuming that they are deliberate, effective or beneficial.

In the example, changing the inspection procedure in response to new information may constitute adaptation. However, the new procedure may require additional resources, restrict other operations or introduce new dependencies. Adaptation therefore does not necessarily expand the accessible space or improve outcomes.

### Possibilities for evolution and trajectories

When the accessible transformation space changes, admissible sequences from the current state and states reachable within the analytical horizon need to be reassessed.

A new possibility may enable a previously inadmissible path, but it may also provide an alternative way of reaching a state that was already reachable. Losing a possibility may eliminate a path without preventing its target state from being reached by other means.

These changes do not in themselves determine the trajectory that will be realised. Available possibilities must be distinguished from transformations that actually occur and the outcomes they produce.

The next section examines this distinction by comparing admissible, intended, realised and observed trajectories.

## 5.7 Intended trajectories versus observed trajectories

### Four perspectives on trajectories

When analysing system evolution, it is useful to distinguish four perspectives on trajectories:

- **Admissible:** those that can be followed through sequences of transformations satisfying the conditions and transition rules within the specified horizon.
- **Intended:** those that are meant to be followed according to a plan or decision.
- **Realised:** those that the system has actually followed.
- **Observed:** representations of realised trajectories that can be constructed from available observations and records.

These perspectives are not four stages that must necessarily occur in succession. An intended trajectory may be inadmissible, a realised trajectory may not have been intended, and an observation may be incomplete or inaccurate.

### From possibilities to the realised trajectory

Knowing the accessible transformations and admissible sequences helps delimit possibilities for evolution, but does not in itself determine which will be realised. Decisions, selection rules and changes in conditions during execution may influence the actual path.

![Three graphs show two admissible paths from A to F, the upper intended path and the lower observed path.](../../../assets/diagrams/TV-DIA-010/source/trajectory-perspectives.en.svg)

*Figure 5.8. Perspectives on trajectories.* Under the stipulated deterministic transition rules and conditions, with a three-transition horizon, both paths are admissible. A → B → D → F is intended, but A → C → E → F is observed. For this illustration alone, records are assumed complete and accurate, so the observed trajectory coincides with the realised trajectory. Grey paths are model alternatives, not possibilities inferred from observation.

### Departures from the intended path

Consider the pipe inspection again. Suppose the intended procedure comprises image acquisition, transfer to a remote platform, receipt and analysis. However, after acquisition, the communications service is disrupted.

If the conditions necessary for storing the images locally, retrieving them and analysing them within the time limit are satisfied, the system may follow that alternative path. Suppose it does so and obtains diagnostic information equivalent to that intended.

Departing from the original procedure does not necessarily constitute failure. Likewise, following an intended procedure exactly does not guarantee a favourable outcome. Equivalent diagnostic information does not establish that the two paths have identical costs, timings, risks or consequences for the physical state of the pipe, or that they construct the same value.

### The observed trajectory and the limits of records

Inspection records might document image acquisition, local retrieval and analysis, but omit intermediate storage or the time at which communications were disrupted.

In that case, the observed representation would be partial. Absence of an operation from the records does not demonstrate that it did not occur. Nor do the records alone identify all alternatives that were available or explain why one path was followed rather than another.

Comparing intended and realised trajectories requires examining the coverage and reliability of records and distinguishing observed facts from reconstructions requiring additional assumptions.

The next section examines the limits of inference about trajectories and unrealised possibilities in greater depth.

## 5.8 Uncertainty and limits of trajectory inference

### Uncertainty about accessible possibilities

When studying a system, we do not always know its state, the conditions affecting its transformations or their consequences with sufficient precision. Uncertainty may affect different aspects of the analysis:

- The system state and relevant conditions.
- The accessibility of candidate transformations.
- The effects of transitions on the state.
- The selection of transformations from available possibilities.
- The coverage and reliability of observations.

A transformation whose accessibility has not been established should be distinguished from one whose inaccessibility has been established under specified conditions. Lack of information does not make these situations equivalent.

### Inference from observed trajectories

An observed trajectory provides information about system evolution. If records are reliable and identify realised transformations, they can help us examine the conditions under which those transformations occurred. Knowing those transformations, however, is insufficient to reconstruct all the possibilities that existed at each state.

![Two models share the observed trajectory A → B → C but contain different postulated alternatives.](../../../assets/diagrams/TV-DIA-011/source/observational-inference-limits.en.svg)

*Figure 5.9. The same observed trajectory, different spaces of possibilities.* Two models with stipulated deterministic transition rules and a two-transition horizon are compared. The record of A → B → C is assumed complete and accurate. Dashed lines represent alternatives postulated in each model, not transformations whose accessibility has been established by that record. Observation of the shared trajectory alone cannot distinguish between the two models.

### Unrealised alternatives

Consider the pipe inspection again. If records show image acquisition, local retrieval and analysis, we know which operations have been recorded. Those data alone do not establish that remote transfer was inaccessible or that local retrieval was selected because of a communications failure.

Assessing these possibilities requires additional information: equipment availability and compatibility, communications service records, storage conditions, procedural requirements and the time limits applicable at that moment.

Reconstructing an unrealised alternative requires examining whether its accessibility conditions and those of subsequent transformations would have been satisfied. Describing an imaginable path or establishing that its first operation was accessible is insufficient.

### Anticipating future trajectories

Analysing admissible sequences allows us to explore how a system might evolve under specified assumptions. This requires specifying the initial state, conditions, transition rules and analytical horizon.

A trajectory that is admissible according to that model is not in itself a prediction. Anticipating which path will be realised also requires considering how transformations are selected, how conditions may change and what uncertainty affects transition effects.

When information is insufficient to estimate the probabilities of alternatives, it is preferable to describe the possibilities and assumptions under which they are considered admissible rather than assign unsupported probabilities.

### Limits of causal attribution

Observing that a change in conditions precedes a change in trajectory allows us to propose an explanation, but does not demonstrate that the former caused the latter.

In the inspection example, a communications disruption might explain abandonment of the remote path. Supporting that explanation would require examining, among other things, whether the disruption affected the conditions required for transfer, whether it occurred at the relevant time and whether other plausible explanations have been examined. Temporal coincidence alone is insufficient.

TGCV thus distinguishes characterising accessible possibilities, analysing trajectories permitted by the conditions, observing realised trajectories and establishing causal relationships between their changes. Results obtained under specific research conditions do not warrant automatically generalising those relationships to other systems.

These distinctions allow us to explore possibilities for evolution without confusing them with predictions, and to formulate explanations without presenting them as causal demonstrations before sufficient evidence is available.

| Analytical purpose | Information needed, among other things |
|---|---|
| Reconstructing past possibilities | States, conditions and requirements of alternatives at the relevant time. |
| Anticipating future trajectories | Transition rules, possible future conditions and selection mechanisms. |
| Establishing causal relationships | Evidence of the mechanism, relevant conditions and examination of alternative explanations. |

These tasks require different evidence; sufficient information for one does not guarantee sufficient information for the others.

## 5.9 Chapter synthesis and reflection questions

### From possibilities to system evolution

The accessible transformation space characterises the possibilities available under specified conditions, not the choices or transformations that will necessarily be realised. To study how a system may evolve, we must also consider admissible sequences from its initial state.

Reachability and admissible trajectories offer complementary perspectives: which states can be reached and through which paths. Expanding the accessible space may provide new paths without expanding the set of reachable states. Similarly, losing a transformation does not necessarily mean losing the possibility of reaching a target state.

Trajectories may branch and converge. Reaching the same represented state through different paths does not guarantee equivalent consequences. Persistent effects of earlier events may condition subsequent possibilities, and returning to a represented state does not imply restoring all previous conditions.

The order and duration of transformations, delays and time windows affect sequence admissibility. A disruption may prevent an intended path without necessarily preventing others. The availability of substitutes must be assessed from the current state and within the specified horizon.

Realised transformations may modify conditions and reconfigure subsequent possibilities. Where a closed mechanism of influences exists, we can identify a feedback loop. System adaptation does not necessarily expand its possibilities or improve its outcomes.

Finally, distinguishing admissible, intended, realised and observed trajectories separates what is possible, what is intended, what occurs and what we know about it. Even a complete record of a trajectory is insufficient on its own to reconstruct all unrealised alternatives, predict subsequent evolution or demonstrate the causes of observed changes.

### Reflection questions

**Possibilities and reachability**

1. Can the number of accessible transformations increase without expanding the set of reachable states? Under what conditions?
2. Can an accessible transformation be lost while the target state remains reachable? What would need to be established?

**Trajectories and time**

3. Why might two trajectories reaching the same represented state have different consequences?
4. How can delays and time windows modify the admissibility of a sequence?

**Feedback and adaptation**

5. How can realised transformations modify a system's subsequent possibilities?
6. Why does adaptation not necessarily expand the accessible transformation space?

**Evidence and inference**

7. What additional information would we need to identify unrealised alternatives from an observed trajectory?
8. Why is knowing the accessible transformation space insufficient to predict the trajectory that will be realised?
9. What evidence would we need to support the claim that a change in accessibility conditions caused a change in trajectory?

### Towards the analysis of outcomes and value

So far, we have studied which transformations are accessible, which states can be reached and how systems may evolve through different trajectories. Reaching a state or realising a trajectory, however, does not necessarily produce a favourable outcome or construct value.

The next chapter examines the relationship between transformations, their outcomes and value construction, distinguishing possibilities for evolution from the consequences relevant to their evaluation.

## Integrative exercise — Alternative inspection sequences

### Starting situation

Return to the pipe inspection case from Chapter 4. The objective is to reach a state in which diagnostic information satisfying stipulated requirements is available. The exercise does not seek to demonstrate repair, improved safety or value construction.

In its initial configuration, this teaching model considers only two sequences of operations: one using a remote platform and the other using local storage and retrieval. Operations are sequential, with no overlap or additional waiting. The horizon is measured from the start of preparation. Images remain available at the branching point and, except for the changes specified in each scenario, all other requirements of both sequences are satisfied. Durations are fictional, not estimates for an actual inspection.

![Preparation and image acquisition followed by two alternative sequences, remote and local, ending in analysis.](../../../assets/diagrams/TV-DIA-012/source/inspection-alternative-sequences.en.svg)

*Figure 5.10. Alternative inspection sequences.* The diagram represents operations and their ordering, not a state graph. Durations correspond to the initial exercise conditions.

| Operation | Duration | Relevant stipulated condition |
|---|---:|---|
| Preparation | 1 h | Resources and equipment available |
| Image acquisition | 2 h | Preparation completed and access to the area |
| Remote transfer | 1 h | Images available and communications operational |
| Platform receipt | 0.5 h | Transfer completed and platform available |
| Local storage | 0.5 h | Images available and compatible storage |
| Local retrieval | 2 h | Storage completed and compatible retrieval means |
| Image analysis | 1 h | Images received or retrieved and analysis means available |

Completing either sequence within the horizon while satisfying its conditions is stipulated to provide diagnostic information meeting the same requirements.

### Scenarios

| Scenario | Conditions |
|---|---|
| A | Both sequences available. Horizon of 7 h. |
| B | Communications become unavailable when acquisition ends and remain disrupted throughout the 7 h horizon. The local sequence remains available. |
| C | Conditions of B, with a 6 h horizon. |
| D | Conditions of B, but a compatible alternative means of local retrieval requiring 1 h instead of 2 h is available from the branching point. Its requirements are satisfied. Assess with both 7 h and 6 h horizons. |
| E | Independent observation case: available records document only image acquisition, local retrieval and analysis. They are not assumed to correspond to any preceding scenario. |

### Activities

1. **Possibilities, selection and realisation.** In A, identify candidate operations at the branching point and distinguish accessible operations from those selected and realised. Explain what information would be needed to establish that an operation was realised.
2. **Sequences and reachability.** Calculate the durations of the remote and local sequences. For A, B, C and D, determine which sequences are admissible and whether the target state is reachable within the corresponding horizon. Justify each answer using stipulated conditions and durations.
3. **Branching, convergence and path dependence.** Identify branching and convergence in the diagram. Explain why obtaining equivalent diagnostic information does not imply that all states and conditions are identical. Consider, as additional hypotheses, that one sequence leaves a persistent loss of remote capability or that the other preserves local retrieval knowledge. How might these effects influence subsequent possibilities? Would returning to the same information state necessarily restore previous conditions?
4. **Timing, disruption and substitution.** Compare B, C and D. Distinguish loss of accessibility of an operation from loss of reachability of the target state. Explain the role of the horizon and the alternative retrieval means.
5. **Feedback and adaptation.** Identify possibilities lost or added as conditions change from B to D, distinguishing those already lost relative to A. Suppose additionally that diagnostic information influences the choice of a new inspection and that this inspection updates that information. Describe the feedback mechanism under this assumption and explain why adaptation does not guarantee improvement.
6. **Intended, realised and observed trajectories.** Suppose that in B the remote sequence was intended and the local sequence was realised. Compare both with the admissible sequences in B. Separately, describe which part of a trajectory can be reconstructed from the records in E and which aspects remain unestablished.
7. **Limits of inference.** For E, identify additional information needed to assess accessibility of the remote alternative, anticipate future trajectories and support a causal explanation of the choice of local retrieval. Distinguish these three tasks.

Justify answers using the conditions, rules and horizons of the model. State any additional hypotheses explicitly. Do not extrapolate conclusions to an actual inspection or interpret target reachability as a demonstration of value.

### Answer guidance

Compare your reasoning with this guidance after completing the activities.


**1.** In A, at hour 3, remote transfer and local storage are accessible. Availability does not establish selection or realisation; records of execution and the resulting change are needed.

**2.** Remote: 1 + 2 + 1 + 0.5 + 1 = 5.5 h. Original local: 1 + 2 + 0.5 + 2 + 1 = 6.5 h. Faster local: 1 + 2 + 0.5 + 1 + 1 = 5.5 h.

| Scenario and horizon | Complete admissible sequences | Target state reachable |
|---|---|---|
| A, 7 h | Remote and original local | Yes |
| B, 7 h | Original local | Yes |
| C, 6 h | None | No |
| D, 7 h | Faster local; also original if retained | Yes |
| D, 6 h | Faster local | Yes |

D does not specify whether the original retrieval means remains available. Either interpretation is acceptable if stated; neither changes target reachability.


**3.** Branching occurs after acquisition and the sequences converge at analysis. Equivalent information does not guarantee identical conditions. Persistent capability loss or retained knowledge may alter subsequent possibilities. Recovering information does not necessarily restore other conditions.

**4.** B loses remote transfer but retains reachability. In C, the horizon prevents completion of the local sequence without necessarily making immediate storage inaccessible. D restores reachability within 6 h through faster retrieval, not restored communications.

**5.** From A to B, remote transfer is lost; from B to D, faster retrieval is added from the post-storage state. Removal of original retrieval is not assumed. Diagnostic information influences inspection choice, which produces new information, closing the stipulated loop. Adaptation does not establish improvement.

**6.** In B, the intended remote sequence ceases to be admissible and the realised local sequence is admissible. E records only acquisition, retrieval and analysis; not all operations, states, timings or alternatives are established.

**7.** Reconstructing accessibility requires contemporaneous records of communications, platform, images, resources and deadlines. Anticipating trajectories additionally requires rules, future conditions and selection mechanisms. Supporting a causal explanation requires evidence of the decision mechanism and a credible comparison or counterfactual, not merely observed ordering.

### Learning self-assessment

Check whether you can, without consulting the guidance:

- Distinguish accessible, selected, attempted and realised transformations.
- Determine reachability under stipulated conditions and horizons.
- Explain branching, convergence, path dependence and reversibility.
- Analyse delays, disruptions and substitution.
- Explain how feedback and adaptation may reconfigure possibilities.
- Distinguish admissible, intended, realised and observed trajectories.
- Differentiate the limits of reconstruction, anticipation and causal attribution.

If any distinction remains unclear, revisit the corresponding section and justify your answer using the inspection example.

## References

- [LaValle, S. M. (2006). *Planning Algorithms*. Cambridge University Press.](../back-matter/bm-06-references-and-further-reading.md#tv-ref-017)
- [Arthur, W. B. (1989). “Competing Technologies, Increasing Returns, and Lock-In by Historical Events”. *The Economic Journal, 99*(394), 116–131.](../back-matter/bm-06-references-and-further-reading.md#tv-ref-018)
- [Pierson, P. (2000). “Increasing Returns, Path Dependence, and the Study of Politics”. *American Political Science Review, 94*(2), 251–267.](../back-matter/bm-06-references-and-further-reading.md#tv-ref-019)
- [Meadows, D. H. (2008). *Thinking in Systems: A Primer*. Chelsea Green Publishing.](../back-matter/bm-06-references-and-further-reading.md#tv-ref-007)
- [Fox, M., & Long, D. (2003). “PDDL2.1: An Extension to PDDL for Expressing Temporal Planning Domains”. *Journal of Artificial Intelligence Research, 20*, 61–124.](../back-matter/bm-06-references-and-further-reading.md#tv-ref-016)
