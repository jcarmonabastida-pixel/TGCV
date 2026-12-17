---
title: "Decision selection under future correspondences"
pagefind: false
---

**Isolated review candidate — not authorized for publication.**

**Methodological evidence — non-confirmatory primary result.** Case closed with a secondary traceability limitation. This neither confirms nor falsifies TGCV as a whole.

## What is being investigated?
Whether the relationship between action identity and reassigned future correspondence differs under informative mapping versus an uninformative negative control. This tests one operationalization of a decision-selection mechanism, not generated value.

## Context and conceptual explanation
Before deciding, the agent receives the current state, four candidate actions and a descriptor of their correspondence with future space. It does not know the realized successor, realized accessible transformations, trajectory or value. The simulator executes the chosen action after the decision. The question is whether selection changes systematically with reassigned correspondence when it provides predictive information, compared with similar-looking descriptors that do not.

![Information available before deciding and subsequent realization](/images/research/editorial/TI/ILL-01.en.light.svg)

[Dark version](/images/research/editorial/TI/ILL-01.en.dark.svg)

## Main finding
The global contrast did not provide sufficient evidence of the predicted difference between conditions. This does not demonstrate equivalence or that the mechanism is impossible.

## Experimental design
The design crosses four domains, five future-space operationalizations, four presentations, four mapping conditions, 24 balanced A/B/C/D permutations and 3 replicates per cell (23,040 units per execution under the implemented design). The four conditions are informative, surface-permuted, uninformative null and contradictory. Only informative and null form the primary contrast. The two planned executions are not claimed to have occurred.

![Design and primary contrast](/images/research/editorial/TI/ti-design.en.light.svg)

[Dark version](/images/research/editorial/TI/ti-design.en.dark.svg)

The pre-specified direct contrast compares the informative and uninformative null conditions. There were 22,435 valid decisions overall and 11,182 in the primary comparison. Mixed-effects logistic regression used a decision-unit random intercept and adjusted for presentation, operationalization and domain. The full model includes the three-way action identity × future assignment × mapping condition interaction; the reduced model omits that three-way interaction.

The analysis specification included random effects for decision unit and domain block. The model reported in the results includes a decision-unit random intercept and domain as a fixed effect. This difference is documented; its impact on the result has not been established.

## Primary result
The Akaike information criterion (AIC) compares model fit and complexity; a lower value favors the model in that comparison. The p-value is not the probability that the hypothesis is true.

| Indicator | Result |
|---|---:|
| Likelihood-ratio χ²(9) | 13.9707 |
| Global p | 0.1234 |
| Reduced AIC (Akaike information criterion) | 32015.8285 |
| Full AIC | 32019.8579 |

The global contrast does not establish the predicted mechanism direction: stronger action-selection dependence on reassigned future correspondence under the informative condition. Two individual coefficients associated with the third future-assignment position have nominal p-values below 0.05. These partial results do not replace the global contrast or establish the mechanism under investigation. Replication cannot be assessed from a single execution.

### Reading the result

The full model has an AIC approximately 4.03 points higher than the reduced model (32019.8579 − 32015.8285). Thus the comparison does not favor adding the three-way interaction by this criterion. The global p-value of 0.1234 does not establish the predicted difference. Neither statistic proves equivalence or excludes effects under other operationalizations. The 11,182 primary decisions are observations in the contrast, not 11,182 independent replications of the experiment.

## Secondary check
Mutual information quantifies statistical dependence between variables; it does not establish causality.

The exploratory mutual-information comparison has a documented value of 0.002143 bits. The computational artifact needed to reproduce the calculation has not been located; it is therefore not considered verified computational evidence.

## What remains open?
The result does not confirm the specific mechanism, but does not falsify the broader theory. Independent replication and evaluation of other operationalizations remain open. It establishes no causal, value, superiority or general Transformational Intelligence claim.

The editorial importance of this study lies in its explicit negative control and the separation between a global test and exploratory findings. It belongs to the experimental research programme on Transformational Intelligence; its individual presentation does not imply positive evidence for the construct.

## Relationship to TGCV research

The study provides a bounded, non-confirmatory methodological qualification of decision selection. It establishes no general transformation admissibility criterion, general temporal dynamics of accessible transformations, causal trajectory effect, value construction pathway or cross-domain validity. It does not change the scientific support for these questions.

## References and scientific materials

Study sources: design specification, experimental generator, execution record, primary contrast report, closure and secondary traceability audits. Links to original materials will be added when enabled.

The specification declares thirty replicates per cell, whereas the generator implements three, consistent with the 23,040 registered decisions. The implemented design is described here. No reproducible computation has been located for the secondary check.

## Related reading

- [Transformational Intelligence experimental programme](/en/library/research/evidence/transformational-intelligence-programme/)

[Return to evidence index](/en/library/research/evidence/)
