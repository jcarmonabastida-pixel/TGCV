---
title: "Dynamics of transformation spaces in Rust"
pagefind: false
---


Editorial candidate v0.5 — unpublished.

## Question

Do changes in accessible transformations necessarily change reachable futures?

## Context

The Rust package ecosystem enables comparison of consecutive versions. The accessible transformation set (T_acc) is distinguished from the set of potential one-step successors (Reach¹_pot).

A package is a unit of software distributed in versions. Consecutive versions are compared using a frozen structural representation. One step means a potential successor in that representation, not a program execution.

## Main finding

In the frozen population these objects are distinguishable: transformations can change without changing potential successors.


![Two different transformation sets lead to the same potential successors. Conceptual example.](/images/research/editorial/Rust/rust-distinction.en.light.svg)

*Two different transformation sets lead to the same potential successors. Conceptual example.* ([dark version](/images/research/editorial/Rust/rust-distinction.en.dark.svg))

## Design

The analysis covered 516,061 adjacent version pairs ordered by creation time, at horizon H=1. Cargo was not executed and runtime outcomes were not observed.


![Examples of persistence, expansion, contraction and reconfiguration of sets.](/images/research/editorial/Rust/rust-changes.en.light.svg)

*Examples of persistence, expansion, contraction and reconfiguration of sets.* ([dark version](/images/research/editorial/Rust/rust-changes.en.dark.svg))

## Results

Persistence: 77,858; expansion: 8,295; contraction: 3,786; reconfiguration: 426,122. In 159,921 pairs T_acc changed without Reach changing; in 278,282 both changed. In 266,201 pairs Reach retained its cardinality but changed membership; this count is not an additional temporal classification category.


![Distribution of 516,061 temporal pairs by change type.](/images/research/editorial/Rust/rust-results.en.light.svg)

*Distribution of 516,061 temporal pairs by change type.* ([dark version](/images/research/editorial/Rust/rust-results.en.dark.svg))

84.91% of pairs exhibit changes. Among the 438,203 nonpersistent pairs, 36.5% retain potential successors and 63.5% change them. These percentages describe that population, not a sample.

### Two different dimensions of change

An accessible transformation describes a possibility of intervention in the frozen representation; a potential successor describes a state that can result from such a transformation at the specified horizon. Distinct transformations may lead to the same successor. Neither object describes an observed execution.

| Temporal classification | Pairs | Share |
|---|---:|---:|
| Persistence | 77,858 | 15.09% |
| Expansion | 8,295 | 1.61% |
| Contraction | 3,786 | 0.73% |
| Reconfiguration | 426,122 | 82.57% |

Among all pairs, 159,921 (30.99%) change accessible transformations without changing potential successors, while 278,282 (53.92%) change both. The 266,201 pairs with unchanged successor cardinality but changed membership (51.58% of all pairs) describe a different property, not an additional disjoint category. Counting successors alone therefore loses structural information.

These descriptive frequencies concern the frozen population and representation at one step. They do not measure the probability of successful software execution, nor do they establish that a structural change produces value. This distinction also motivates the separate analysis of composition and cardinality in the urban Mexico evidence, without assuming that the two domains share a causal mechanism.

## Checks

The primary execution and replay matched field by field according to the closure; byte equality of independent files was not established.

## Limits and open questions

No causality, prediction, value, observed runtime reachability or multi-step trajectory sufficiency is established.

## Relation to TGCV

Provides bounded empirical structural evidence distinguishing accessibility from potential futures.

## Scientific references

TGCV research records; exact correspondence in internal dossier. Public links pending admission.

## Related reading

- [Urban infrastructure in Mexico](/en/library/research/evidence/urban-mexico/)
- [Accessibility in software systems](/en/library/research/evidence/software-accessibility/)
- [Cross-cutting comparisons](/en/library/research/evidence/comparative-evidence/)

[Return to evidence index](/en/library/research/evidence/)
