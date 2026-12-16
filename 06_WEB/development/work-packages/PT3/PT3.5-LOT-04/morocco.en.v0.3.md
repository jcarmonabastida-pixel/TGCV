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

Standardization allows dimensions expressed on different scales to be combined. Reconstruction must preserve correspondence between question, variable, aggregation and historical weight. Duplication and omission affect weighting; reproducing them does not endorse them.

Across 5,551 records, the reconstructed index has mean zero, sample standard deviation 8.2181 and no missing values. The second dimension is counted twice and the third omitted.

![Indicator construction](figures/morocco-standard.en.light.svg)

*Indicator construction.* ([Dark theme](figures/morocco-standard.en.dark.svg))

## Checks

The independent implementation preserved the historical anomaly rather than retrospectively correcting it.

![Preserved historical anomaly](figures/morocco-anomaly.en.light.svg)

*Preserved historical anomaly.* ([Dark theme](figures/morocco-anomaly.en.dark.svg))

## Limits and open questions

Reconstruction does not estimate microcredit effects. Documentary correspondence of the alternative source remains subject to ratification.

## Relationship to TGCV

It illustrates traceability from semantics to data and indicator, without identifying accessibility or value.

## Scientific references

TGCV operational reconstruction report for Moroccan empowerment; questionnaire and historical specification described in the report.
