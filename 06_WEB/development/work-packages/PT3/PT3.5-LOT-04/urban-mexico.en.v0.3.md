# Urban infrastructure and transformation possibilities

Editorial candidate — not authorised for publication.

## Question

Does a randomized intervention change the net number of structurally accessible transformations?

## Context

McIntosh, Alegría, Ordóñez and Zenteno (2018) study urban investment in Mexico. 370 polygons were randomized, 176 treatment and 194 control.

## Main finding

No statistically detectable effect was found on the bounded outcome.

## Design

Openings and closures were defined for six dimensions: water, sewerage, electricity, curbs and medians, sidewalks and paving. Opening is feasible below full coverage; closure above zero coverage. Assignment is excluded from these rules.

![Twelve candidate transformations](figures/urban-universe.en.light.svg)

*Twelve candidate transformations.* ([Dark theme](figures/urban-universe.en.dark.svg))

## Results

The indicator is subsequent minus initial cardinality:

$\Delta T_{\mathrm{net}}=|T_{\mathrm{acc},1}^{*}|-|T_{\mathrm{acc},0}^{*}|$

Conceptual example: if the set changes from A, B, C, D to A, B, C, E, membership changes but the indicator is zero. The estimand concerns this bounded structural measure, not all effective accessibility.

Among 342 longitudinal polygons, 238 have changes in the accessible set and 217 have nonzero net cardinality change. The intention-to-treat estimate was −0.0314; 95% interval [−0.309, 0.246], p = 0.8354 using a cluster bootstrap with 9,999 draws.

![Changes in 342 polygons](figures/urban-changes.en.light.svg)

*Changes in 342 polygons.* ([Dark theme](figures/urban-changes.en.dark.svg))

![Estimate and 95% interval](figures/urban-effect.en.light.svg)

*Estimate and 95% interval.* ([Dark theme](figures/urban-effect.en.dark.svg))

## Checks

The outcome was frozen before testing as subsequent minus initial cardinality. Economic outcomes were excluded from accessibility rules.

## Limits and open questions

Municipal interference remains unresolved. The value pathway was not executed. Non-significance does not demonstrate zero effect.

## Relationship to TGCV

The case demonstrates bounded falsifiable testing, not general confirmation or refutation of TGCV.

## Scientific references

McIntosh, Alegría, Ordóñez and Zenteno (2018), The Neighborhood Impacts of Local Infrastructure Investment: Evidence from Urban Mexico. OpenICPSR 113705, version 1. TGCV causal closure report.
