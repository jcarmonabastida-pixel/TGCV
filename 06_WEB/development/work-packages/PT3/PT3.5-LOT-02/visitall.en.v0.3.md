# Planning and transformation spaces

Editorial candidate v0.3 — unpublished.

## Question

Does explicit accessibility representation add information distinct from the conventional model?

## Context

In VisitAll, an agent must visit connected grid locations. The evaluation does not seek to solve the entire task, but exhaustively examines alternatives in the first two steps.

VisitAll planning problem, five-by-five grid, exhaustive depth-two tree.

![Exhaustive tree: four initial alternatives and sixteen second-level nodes.](figures/visitall-tree.en.light.svg)

*Exhaustive tree: four initial alternatives and sixteen second-level nodes.* ([Dark theme](figures/visitall-tree.en.dark.svg))

## Main finding

No distinct representational gain was demonstrated.

## Design

Comparison of two independent records on the same frozen instance.

![All twenty evaluated transitions exhibit accessibility changes.](figures/visitall-change.en.light.svg)

*All twenty evaluated transitions exhibit accessibility changes.* ([Dark theme](figures/visitall-change.en.dark.svg))

## Results

The conventional applicable-action set exactly reconstructs accessibility. This negative result identifies where explicit representation adds no independent information.

Four initial alternatives, 16 second-level nodes and 20 transitions with accessibility changes. Zero mismatches against conventional reconstruction.

![No representational gain over the conventional model is demonstrated.](figures/visitall-baseline.en.light.svg)

*No representational gain over the conventional model is demonstrated.* ([Dark theme](figures/visitall-baseline.en.dark.svg))

## Checks

Independent comparison agrees on node count and initial accessibility.

## Limits and open questions

Accessibility depends deterministically on state and connectivity; same-state different accessibility cannot be tested.

## Relationship with TGCV

Bounded methodological instrumentation and a negative result for representational gain; no inference about value.

## Scientific references

Scientific reference record: TR131_VISITALL_DYNAMIC_SPACE_SCIENTIFIC_EVALUATION_AUDIT_001. Public reference pending admission.
