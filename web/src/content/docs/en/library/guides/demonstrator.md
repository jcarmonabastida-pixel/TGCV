---
title: "TGCV Demonstrator user guide"
description: "Experiment with Diamond, the fictional clinical case and your own models; interpret outcomes and preserve learning."
---

The TGCV Integrated Demonstrator is a workspace for discovering transformation possibilities and exploring how to build value in context. It combines computational model analysis with the VALUE methodology.

You do not need to master the theory before starting. Choose a case, change a condition, observe the consequences and ask what remains to be checked.

[**Experiment with the demonstrator**](/en/experiment/)

## Choose your starting point

<table tabindex="0" aria-label="Demonstrator entries">
<thead><tr><th scope="col">Entry</th><th scope="col">What you can discover</th></tr></thead>
<tbody>
<tr><th scope="row"><strong>Discover new possibilities</strong> · Diamond</th><td>How an intervention changes the accessible possibilities of a model.</td></tr>
<tr><th scope="row"><strong>Build value in context</strong> · Access to clinical appointments</th><td>How to connect intentions, alternatives, evidence, decisions and learning.</td></tr>
<tr><th scope="row"><strong>Work with your own models</strong> · Own case</th><td>How to build a system model and develop your own case record.</td></tr>
</tbody>
</table>

![Three demonstrator entries: Diamond, clinical case and own case.](/assets/guide-demonstrator/en-entrada.png)

*Three ways to begin, depending on the question you want to explore.*

**Guided** mode supports a journey; **Free** mode lets you choose actions according to your question. In **Mode and detail**, Essential, Expanded and Technical offer different levels of information. Changing the detail level does not change the model or validate an outcome.

The screenshots illustrate the instruments of the accepted R6 version. The clinical indicator images were updated during the final PT5.1 review.

ALIGN, SENSE, CONNECT, DESIGN, DECIDE, ACT and LEARN orient VALUE work. They are not a compulsory linear procedure: you can return to an earlier phase when new information emerges.

## The six instruments

<table tabindex="0" aria-label="The six demonstrator instruments">
<thead><tr><th scope="col">Instrument</th><th scope="col">Question it helps answer</th><th scope="col">What you obtain</th></tr></thead>
<tbody>
<tr><th scope="row">Model</th><td>How do we represent the system?</td><td>Value system model (VSM) elements and relationships, or a computational model where a valid formalisation exists.</td></tr>
<tr><th scope="row">Experiment</th><td>What changes if we intervene?</td><td>A variant compared with a preserved reference.</td></tr>
<tr><th scope="row">Explore</th><td>What possibilities does the model open?</td><td>Reachable states, paths and candidate trajectories in the selected context.</td></tr>
<tr><th scope="row">Evaluate</th><td>Which alternatives are relevant?</td><td>Observations by criterion, context and observer, with rationale and limitations.</td></tr>
<tr><th scope="row">Realize</th><td>What happens when we follow a sequence or propose action?</td><td>A simulated trace or proposed plan; actual delivery requires separate recording and authorisation.</td></tr>
<tr><th scope="row">Assess value</th><td>What does the outcome mean, and what have we learned?</td><td>Outcomes, contextual assessments and learning.</td></tr>
</tbody>
</table>

Select an element on the canvas to inspect its properties in the context and inspector panel. Use **Fit** and **Zoom in** to examine graphs. Where an action requires confirmation, review the content before recording it. On narrow screens the instruments and inspector rearrange; you can also navigate by keyboard, activate controls with Enter or Space and cancel a dialog with Escape.

## Journey 1 · Diamond: opening transformation possibilities

**Question:** what possibilities emerge when we enable a transition?

Diamond offers a bounded computational walkthrough. VALUE phases open the guidance and, where available, a corresponding activity; ALIGN and SENSE have no dedicated Diamond activity. The clinical case develops the full cycle.

1. In Experiment, choose **Open Diamond**. Open **Experiment**. The reference has A → C disabled.
2. Observe the indicators: three states are reachable from A (including A) and there is one candidate trajectory towards D, A → B → D.
3. In the variant, select **A → C · Disabled**. You can also open the intervention from the graph edge or inspector. Review the preview and confirm **Create variant**. Cancelling leaves the reference unchanged.
4. Check the change: four reachable states and two trajectories towards D. The reference remains available in its original configuration.

![Reference with A → C disabled and enabled variant, showing four reachable states and two paths towards D.](/assets/guide-demonstrator/en-diamond.png)

*The intervention preserves the reference and opens an additional trajectory.*

<table tabindex="0" aria-label="Diamond comparison: reference and variant">
<thead><tr><th scope="col">Indicator</th><th scope="col">Reference</th><th scope="col">Variant</th></tr></thead>
<tbody>
<tr><th scope="row">Reachable states from A</th><td>3</td><td>4</td></tr>
<tr><th scope="row">Candidate trajectories towards D</th><td>1</td><td>2</td></tr>
</tbody>
</table>

5. In **Explore**, select origin A and target D. Examine A → B → D and A → C → D. Change the target to C: A → C appears as a path to an intermediate state, not as a complete candidate towards D; the number of candidates ending in C is 0 in this example.

![Diamond graph with origin A, goal D, two candidate paths and A → C → D selected.](/assets/guide-demonstrator/en-explore.png)

*Explore distinguishes reachability from candidate paths towards the selected goal.*

6. Return to target D, select A → C → D and choose **Open Realize**. The preview shows the result of simulating the sequence. In the variant it reaches D; in the reference the A → C transition is blocked. Confirm the simulation you want to record. Inspect the trace steps and the first blockage if present.

![Simulation preview of A → C → D, completed at D, with trace steps highlighted in the graph.](/assets/guide-demonstrator/en-trace.png)

*The trace is a simulation; recording requires confirmation.*

7. In **Assess value**, review the synthetic outcome: state D, model state as the unit, scenario, source, date, uncertainty and trace provenance. **Review and record synthetic outcome** lets you confirm the record. Recording an outcome is a separate decision from assessing its value.

The illustrative counterfactual sequence does not represent actual delivery.
8. In A8 learning, save one section as a draft. You can later complete open questions and next action before choosing **Formalise learning**.

**What you have discovered:** enabling A → C opens an additional possibility. It does not by itself establish that the transformation creates value or that it can be delivered in a real system. Try returning to the reference or changing the origin: what information would you need to decide whether a new trajectory is worth pursuing?

## Journey 2 · Access to clinical appointments: building value in context

**Question:** how can we assess a possible improvement in appointment access without mistaking a hypothesis for a proven outcome?

The case is fictional. Select **Explore the clinical case**. Explore ALIGN and SENSE to understand the value intention and the decision problem. In CONNECT, open the value system map: patients or carers, reception, appointment administration and coordination, resources, needs and constraints. Select elements to inspect their relationships.

In DESIGN and DECIDE, examine the hypotheses and compare the options:

- O0 · Maintain and measure.
- O1 · Daily review of pending requests.
- O2 · Improve completeness at entry.
- O3 · Increase capacity.
- O4 · Comprehensive redesign.

In **Evaluate**, compare alternatives in terms of delays, timely priority, workload, equity and coverage. Select a matrix cell and add an observation; identify its unit, context and observer, and document rationale, uncertainty and A5 evidence. You can abstain if there is insufficient basis for assessment. Recording an observation does not select an alternative automatically.

![Observation matrix for Maintain and measure and Daily review of pending requests, with four criteria and no observations.](/assets/guide-demonstrator/en-clinic-matrix.png)

*Comparing alternatives does not select them: record observations when you have grounds to do so.*

In the clinical case, evidence and sources use reader-friendly labels. Original codes remain in “Source, context and method”, “Technical references”, and the exported case record.

In A5, consult supporting, uncertain and contradicting evidence. A fictional reduction in delays supports a difference in the example, but does not identify a causal mechanism. The reported increase in workload warrants attention even though a comparable measure is unavailable.

In ACT / **Realize**, consult plan A7. Review scope, actions, owner, resources and dependencies; editing a proposal does not grant authorisation to carry it out. Computational formalisation of this case is pending: there is no valid clinical simulation equivalent to Diamond.

In LEARN / **Assess value**, select an indicator and change perspective between organisation and patients. The fictional values do not change with the observer, but the questions and criteria used to interpret them do.

![Fictional indicators from the patients perspective: delays 28 to 18%, priority 96%, returns 15 to 12%, with limitations.](/assets/guide-demonstrator/en-clinic-indicators.png)

*The values remain unchanged when perspective changes; limitations remain visible.*

<table tabindex="0" aria-label="Access to clinical appointments fictional indicators">
<thead><tr><th scope="col">Fictional indicator</th><th scope="col">Reference</th><th scope="col">Follow-up</th></tr></thead>
<tbody>
<tr><th scope="row">Delays</th><td>28% (56/200)</td><td>18% (36/200)</td></tr>
<tr><th scope="row">Timely priority</th><td>96% (48/50)</td><td>96% (48/50)</td></tr>
<tr><th scope="row">Returns</th><td>15% (30/200)</td><td>12% (24/200)</td></tr>
</tbody>
</table>

Two fictional four-week windows. The priority denominator is assumed; workload has no comparable measure and coverage and equity are undetermined. Do not treat these differences as empirical evidence, proof of safety or causal effects.

Record in A8 what you have learned, which questions remain open and what you would propose next. For example: review open requests and validate denominators before comparing windows. You do not need to close every question to save a learning draft.

## Journey 3 · Build your own case

**Question:** what information do you need to represent to explore a transformation in your context?

1. At the demonstrator entrance, select **Create a case** and give it a name that contains no personal data.
2. In **Model**, use **Add first actor**. Create an actor, for example “Operations team”. Add another, “Coordination team”, and use **Add relationship** to connect them.
3. Select an actor or relationship on the map and examine the inspector. Adjust properties and distinguish what belongs to the current or proposed configuration. Extend the model with relevant needs, resources, capabilities or constraints.
4. Open A1 and describe what you want to achieve and for whom; add evidence and make hypotheses requiring investigation explicit.

![Own case map showing Operations team and Coordination team connected by a coordination relationship.](/assets/guide-demonstrator/en-own.png)

*An initial contextual model built on the canvas.*

5. If you want to perform computational operations, define or import a valid formalisation before computing. A contextual VSM is not automatically a graph of states and transitions.
6. Record alternatives, decisions and learning as you progress. You do not need to complete all documents at once. Keep gaps marked as pending.

## Preserve and recover your work

The A1–A8 case record organises your reasoning; it does not replace the model or establish the value of an intervention by itself.

<table tabindex="0" aria-label="A1–A8 case documents">
<thead><tr><th scope="col">Document</th><th scope="col">Content</th></tr></thead>
<tbody>
<tr><th scope="row">A1</th><td>Value intention</td></tr>
<tr><th scope="row">A2</th><td>Value opportunity</td></tr>
<tr><th scope="row">A3</th><td>Value system model</td></tr>
<tr><th scope="row">A4</th><td>Hypotheses and alternatives</td></tr>
<tr><th scope="row">A5</th><td>Evidence record</td></tr>
<tr><th scope="row">A6</th><td>Value decision</td></tr>
<tr><th scope="row">A7</th><td>Delivery plan and record</td></tr>
<tr><th scope="row">A8</th><td>Learning record</td></tr>
</tbody>
</table>

Read the sections and edit those you need. Distinguish drafts, confirmed records and authorised decisions.

In **Session and recovery**, consult the saved revision and use **Export case** to keep a JSON copy. Saved work can be recovered in the same browser via **Recover a case or package** and **Open saved case**. If several copies exist, select the one corresponding to your latest revision. To recover a JSON package, select the file, review the preview and confirm import. Verify elements, relationships and records after opening the case. The exported copy avoids relying solely on browser storage.

## Interpret outcomes

- **Possibility:** something accessible in a model and scenario, under their assumptions.
- **Synthetic trace:** the result of simulating a sequence, not actual delivery.
- **Empirical evidence:** requires appropriate observations, sources and methods.
- **Value:** built and assessed in context, considering observers, criteria, effects and limitations.

Do not turn a hypothesis, simulation or fictional indicator into an observed fact. Do not enter real clinical data, patient identifiers or confidential information in educational cases. The demonstrator is not a substitute for professional decisions and does not establish authorisations.

Revisiting what you thought you knew, correcting the model and preserving open questions is part of experimentation.

[**Return to the demonstrator**](/en/experiment/) · [Explore the foundations](/en/library/foundations/) · [Explore TGCV](/en/explore/)
