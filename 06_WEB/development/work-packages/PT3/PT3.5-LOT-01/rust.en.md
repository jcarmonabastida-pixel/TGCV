# Dynamics of transformation spaces in Rust

Editorial candidate v0.1 — unpublished.

## Question

Do changes in accessible transformations necessarily change reachable futures?

## Context

The Rust package ecosystem enables comparison of consecutive versions. The accessible transformation set (T_acc) is distinguished from the set of potential one-step successors (Reach¹_pot).

## Main finding

In the frozen population these objects are distinguishable: transformations can change without changing potential successors.

## Design

The analysis covered 516,061 adjacent version pairs ordered by creation time, at horizon H=1. Cargo was not executed and runtime outcomes were not observed.

## Results

Persistence: 77,858; expansion: 8,295; contraction: 3,786; reconfiguration: 426,122. In 159,921 pairs T_acc changed without Reach changing; in 278,282 both changed. In 266,201 pairs Reach retained its cardinality but changed membership; this count is not an additional temporal classification category.

## Checks

The primary execution and replay matched field by field according to the closure; byte equality of independent files was not established.

## Limits and open questions

No causality, prediction, value, observed runtime reachability or multi-step trajectory sufficiency is established.

## Relation to TGCV

Provides bounded empirical structural evidence distinguishing accessibility from potential futures.

## Scientific references

TGCV research records; exact correspondence in internal dossier. Public links pending admission.
