# Dynamic accessibility in self-adaptive systems

Editorial candidate v0.3 — unpublished.

## Question

Can accessibility be reconstructed before observing outcomes?

## Context

SWIM supports studying resource and service adaptation decisions. A candidate action may exist without being admissible in the current state: for example, removing a server when only one remains.

SWIM system adapting resources and service level.

![Distinction between state, accessibility and selection.](figures/swim-r0-system.en.light.svg)

*Distinction between state, accessibility and selection.* ([Dark theme](figures/swim-r0-system.en.dark.svg))

## Main finding

Accessibility changes with state and can be reconstructed independently of subsequent outcomes.

## Design

Reconstruction of a frozen run using source semantics and execution records.

![Capacity boundaries conditioning server addition or removal.](figures/swim-r0-capacity.en.light.svg)

*Capacity boundaries conditioning server addition or removal.* ([Dark theme](figures/swim-r0-capacity.en.dark.svg))

## Results

The reconstruction separates prior admissibility conditions from subsequent selection. In intervals 600–660 and 4680–4740, accessibility of server addition changes; in 660–3960 and 3960–4680, accessibility of removal changes.

Adding and removing servers and adjusting service level are distinct families. Accessibility of adding or removing servers changes at capacity boundaries.

![Accessibility changes reconstructed from the run.](figures/swim-r0-access.en.light.svg)

*Accessibility changes reconstructed from the run.* ([Dark theme](figures/swim-r0-access.en.dark.svg))

## Checks

Provenance, reproducibility and outcome leakage controls are documented.

## Limits and open questions

No generality, transversal novelty or industrial utility is established.

## Relationship with TGCV

Methodological operationalisation of the distinction between existence, accessibility, selection and outcome.

## Scientific references

Scientific reference record: TGCV_SWIM_REACTIVE0_OPERATIONALIZATION_DISPOSITION_001. Public reference pending admission.
