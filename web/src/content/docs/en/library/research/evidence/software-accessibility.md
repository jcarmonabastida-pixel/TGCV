---
title: "Accessibility in software systems"
pagefind: false
---


## Scientific question
How can transformations defined by a system, those accessible in its current state, and those actually executed be distinguished? Software systems make these distinctions observable through semantics, states and execution records, without defining accessibility from outcomes.

![Distinction between structure, accessibility and execution.](/images/research/editorial/S01/software-chain.en.light.svg)

*Distinction between structure, accessibility and execution.* ([dark version](/images/research/editorial/S01/software-chain.en.dark.svg))

## Resource and service adaptation
SWIM provides a case of server and service-level adaptation. A defined action may be inadmissible: removing a server when only one remains. Reconstruction of the Reactive 0 variant separates prior admissibility from subsequent selection. Accessibility of adding servers changes in intervals 600–660 and 4680–4740, and of removing them in 660–3960 and 3960–4680. Capacity limits constrain both families; service adjustments form another family.

## Observed trajectories
A secondary analysis of the same execution, without a new simulation, reconstructs additions at 3960 and 4680: from one to two and from two to three servers, followed by service adjustments and removals. Temporal and structural association does not identify what would have happened under another intervention. These analyses are not counted as independent experiments.

![Observed resource trajectory in SWIM.](/images/research/editorial/S01/swim-traj-state.en.light.svg)

*Observed resource trajectory in SWIM.* ([dark version](/images/research/editorial/S01/swim-traj-state.en.dark.svg))

## Accessibility and policy
The second adaptation variant preserves the analytical separation of candidates, prior accessibility, selection and execution at inspected points. Temporal and partial variable matches do not establish complete state and context equivalence; histories and event order may differ. General invariance under policy changes is not established.

## Observing model transformations
VIATRA provides serial execution of a frozen model-transformation fixture. The contract specifies six rules in historical order, transformation and activation identity, event sequence and pre/post-state digests, with fixture and instrumentation provenance. The catalogue records scientific execution and replay; both hosted executions completed successfully. The executor contract does not compute accessibility, reachability, trajectories, utility or value. Execution success does not establish identification of these quantities. Replay output identity requires artifact comparison, not merely job status.

![Observation of model rule executions.](/images/research/editorial/S01/viatra-observation.en.light.svg)

*Observation of model rule executions.* ([dark version](/images/research/editorial/S01/viatra-observation.en.dark.svg))

## When accessibility cannot be determined
A reassessment of a transformation option distinguishes native candidate definition from material admissibility conditions. Of three material conditions, one was resolved through native evidence and two remained unresolved. Executor repair corrected an internal inconsistency without changing frozen inputs or the scientific conclusion: accessibility indeterminate. The prescribed stop was triggered; the comparative contrast was not completed. No subsequent outcomes were used and no causal or value estimate was introduced. Insufficient evidence is not equivalent to inaccessibility.

![One resolved question and two open questions: identification withheld.](/images/research/editorial/S01/o3-abstention.en.light.svg)

*One resolved question and two open questions: identification withheld.* ([dark version](/images/research/editorial/S01/o3-abstention.en.dark.svg))

## Contribution and limitations
SWIM contributes accessibility and trajectory reconstruction; VIATRA, controlled execution observability; the reassessment, disciplined abstention when conditions are missing. These are distinct methodological contributions, not proof of generality, superiority, causality or industrial utility. Reproducible execution and valid scientific identification are different requirements.

## Continue investigating
See the nuclear sheet on structural dynamics in Rust and the cross-domain contrasts synthesis. References: TGCV records on SWIM, VIATRA serial execution and accessibility reassessment; traceability in the editorial dossier.

## Related reading

- [Transformation dynamics in Rust](/en/library/research/evidence/rust-dynamics/)
- [Cross-cutting comparisons](/en/library/research/evidence/comparative-evidence/)
- [Empirical identification](/en/library/research/evidence/empirical-identification/)
- [Applications and demonstrators](/en/library/research/evidence/applications-demonstrators/)

[Return to evidence index](/en/library/research/evidence/)
