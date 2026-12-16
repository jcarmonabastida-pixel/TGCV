# Accessibility and adaptation policies

Editorial candidate v0.3 — unpublished.

## Question

Can accessibility be distinguished from the policy selecting actions?

## Context

The adaptation policy selects actions among admissible alternatives. Comparing policies requires distinguishing selection from the conditions making each action accessible.

Second SWIM adaptation variant with frozen infrastructure and inputs.

![Analytical separation between accessibility and selection.](figures/swim-r2-selection.en.light.svg)

*Analytical separation between accessibility and selection.* ([Dark theme](figures/swim-r2-selection.en.dark.svg))

## Main finding

Analytical separation is preserved at inspected points.

## Design

Reconstruction of candidates, prior accessibility, selection and execution.

![Policy comparison without established equivalence.](figures/swim-r2-policy.en.light.svg)

*Policy comparison without established equivalence.* ([Dark theme](figures/swim-r2-policy.en.dark.svg))

## Results

Coincident timestamps and some variables do not guarantee equality of the complete prior state: adaptation histories and event order may differ. Analytical separation therefore does not demonstrate accessibility invariance under a policy change.

Policy can change the selected sequence. Equivalent state-context pairs between variants were not established.

![Partial coincidences do not establish equivalent states and contexts.](figures/swim-r2-limit.en.light.svg)

*Partial coincidences do not establish equivalent states and contexts.* ([Dark theme](figures/swim-r2-limit.en.dark.svg))

## Checks

Integrity, provenance and candidate identity controls are documented.

## Limits and open questions

Cross-variant comparison is inconclusive due to differing histories and event ordering; general independence is not demonstrated.

## Relationship with TGCV

Bounded methodological support for separating accessibility from selection.

## Scientific references

Scientific reference record: TGCV_SWIM_REACTIVE2_POLICY_INDEPENDENCE_GATE_DISPOSITION_001. Public reference pending admission.
