# Microcredit and empowerment indicator reconstruction

Editorial candidate — not authorised for publication.

## Question

Can a historical indicator be reproduced from original questions through calculation?

## Context

The Moroccan microcredit study includes questions about women's productive and commercial autonomy.

## Main finding

The documented independent reconstruction reproduces the historical indicator, including a specification anomaly.

## Design

Questions, physical variables and household aggregation rules were linked; fourteen indicators were standardized and the historical sum reproduced.

![From questionnaire to indicator](figures/morocco-trace.en.light.svg)

*From questionnaire to indicator.* ([Dark theme](figures/morocco-trace.en.dark.svg))

## Results

For the first nine dimensions and the tenth (a separate question), the household indicator equals one if at least one of the eleven response slots contains a yes. For the last four dimensions, it equals one if the corresponding response is 3 or 4. Each indicator is standardized using its sample mean and sample standard deviation before the historical sum.

Standardization allows dimensions expressed on different scales to be combined. Reconstruction must preserve correspondence between question, variable, aggregation and historical weight. Duplication and omission affect weighting; reproducing them does not endorse them.

Across 5,551 records, the reconstructed index has mean zero, sample standard deviation 8.2181 and no missing values. The second dimension is counted twice and the third omitted.

![Indicator construction](figures/morocco-standard.en.light.svg)

*Indicator construction.* ([Dark theme](figures/morocco-standard.en.dark.svg))

## Checks

The independent implementation preserved the historical anomaly rather than retrospectively correcting it.

![Preserved historical anomaly](figures/morocco-anomaly.en.light.svg)

*Preserved historical anomaly.* ([Dark theme](figures/morocco-anomaly.en.dark.svg))

## Limits and open questions

Reconstruction does not estimate microcredit effects. The reconstruction does not identify an independent admissibility predicate or the accessible transformation space.

## Relationship to TGCV

It illustrates traceability from semantics to data and indicator, without identifying accessibility or value.

## Scientific references

Crépon, B., Devoto, F., Duflo, E. and Parienté, W. (2015). *Estimating the Impact of Microcredit on Those Who Take It Up: Evidence from a Randomized Experiment in Morocco*. [DOI 10.1257/app.20130535](https://doi.org/10.1257/app.20130535). Replication data: openICPSR, version 1 (2019), [DOI 10.3886/E116333V1](https://doi.org/10.3886/E116333V1). TGCV operational reconstruction report for Moroccan empowerment.
