# Planning and transformation spaces

Editorial candidate v0.2 — unpublished.

## Question

Does explicit accessibility representation add information distinct from the conventional model?

## Context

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

TGCV documentary source; public link pending admission.
