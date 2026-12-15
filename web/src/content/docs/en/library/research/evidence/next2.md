---
title: "Decision selection under future correspondences"
pagefind: false
---

**Isolated review candidate — not authorized for publication.**
TI-001 · V012 NEXT2 · B196 · sheet v0.4 · EN

**Methodological evidence — non-confirmatory primary result.** Case closed with a secondary traceability limitation. This neither confirms nor falsifies TGCV as a whole.

## What is being investigated?
Whether the relationship between action identity and reassigned future correspondence differs under informative mapping versus an uninformative negative control. This tests one operationalization of a decision-selection mechanism, not generated value.

## Context and conceptual explanation
Before deciding, the agent receives the current state, four candidate actions and a descriptor of their correspondence with future space. It does not know the realized successor, realized accessible transformations, trajectory or value. The simulator executes the chosen action after the decision. The question is whether selection changes systematically with reassigned correspondence when it provides predictive information, compared with similar-looking descriptors that do not.

![Information available before deciding and subsequent realization](/images/research/next2/ILL-01.en.svg)

## Main finding
The global contrast did not provide sufficient evidence of the predicted difference between conditions. This does not demonstrate equivalence or that the mechanism is impossible.

## Experimental design
The design crosses four domains, five future-space operationalizations, four presentations, four mapping conditions, 24 balanced A/B/C/D permutations and 3 replicates per cell (23,040 units per execution under the implemented design). The four conditions are informative, surface-permuted, uninformative null and contradictory. Only informative and null form the primary contrast. The two planned executions are not claimed to have occurred.

![Design and primary contrast](/images/research/next2/ILL-02.en.svg)

The pre-specified direct contrast compares INFORMATIVE and UNINFORMATIVE_NULL. There were 22,435 valid decisions overall and 11,182 in the primary comparison. Mixed-effects logistic regression used a decision-unit random intercept and adjusted for presentation, operationalization and domain. The full model includes the three-way action identity × future assignment × mapping condition interaction; the reduced model omits that three-way interaction.

## Primary result
The Akaike information criterion (AIC) compares model fit and complexity; a lower value favors the model in that comparison. The p-value is not the probability that the hypothesis is true.

| Indicator | Result |
|---|---:|
| Likelihood-ratio χ²(9) | 13.9707 |
| Global p | 0.1234 |
| Reduced AIC (Akaike information criterion) | 32015.8285 |
| Full AIC | 32019.8579 |

The global contrast does not establish the predicted mechanism direction: stronger action-selection dependence on reassigned future correspondence under the informative condition. Two individual slot-3 terms have nominal p-values below 0.05, but do not replace the global contrast. Replication cannot be assessed from a single execution.

## Secondary check
Mutual information quantifies statistical dependence between variables; it does not establish causality.

The exploratory mutual-information (MI) difference MI(action;f) − MI(action;z) under the negative control is documented as 0.002143 bits. The audit found no reproducible computation artifact within the TI-001 scope: NOT_EXECUTED. It is not reproduced computational evidence and cannot replace the primary result.

## What remains open?
The result does not confirm the specific mechanism, but does not falsify the broader theory. Independent replication and evaluation of other operationalizations remain open. It establishes no causal, value, superiority or general Transformational Intelligence claim.

## Related claims
C16: bounded, non-confirmatory methodological qualification; no level change. C02, C07, C08, C10 and C11: no status change or positive propagation. It does not identify a general admissibility predicate, general temporal T_acc dynamics, a causal trajectory effect, a value pathway or cross-domain validity.

## Provenance and access
Traceability note: the design specification declares 30 replicates per cell, but the generator implements three (REPLICATES = range(1,4)). The factorial product with three matches the 23,040 units in the audit, freeze and execution records. This describes the implemented design; the specification discrepancy remains recorded without changing the scientific source.

Matrix v1.51, B196, lines 196–240; audited revision d717c36831c7a203ec7cdc15c79bc23351f36e63. Primary result and secondary audit: integrity contrasted according to PT3.4; closure audit: repeatable without independent reference digest. Closure audit is not a new scientific execution. Own-material editorial authorization DEC-WEB-F3-PERM-001; links and downloads disabled in this candidate. See internal admission record.
