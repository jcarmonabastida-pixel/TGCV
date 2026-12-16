# Accessibility and observed trajectories

Editorial candidate v0.3 — unpublished.

## Question

Can trajectories following accessibility changes be traced?

## Context

This study reuses Reactive 0 evidence to examine the sequence of actions actually performed, not every possible trajectory.

Secondary analysis of Reactive 0, without a new simulation.

![Reconstructed analytical sequence, without causal inference.](figures/swim-traj-sequence.en.light.svg)

*Reconstructed analytical sequence, without causal inference.* ([Dark theme](figures/swim-traj-sequence.en.dark.svg))

## Main finding

A bounded temporal and structural association is reconstructable, not causality.

## Design

Ordering events and transitions using existing records and system semantics.

![Observed evolution from one to three servers through two additions.](figures/swim-traj-state.en.light.svg)

*Observed evolution from one to three servers through two additions.* ([Dark theme](figures/swim-traj-state.en.dark.svg))

## Results

An observed trajectory is a concrete sequence of transformations and states. Reconstructing it does not establish what would have happened under an alternative intervention or that accessibility change caused the trajectory.

Server additions recorded at 3960 and 4680 correspond to transitions from one to two and two to three servers; subsequent service adjustments and server removals are observed.

![Observed association does not identify a causal effect.](figures/swim-traj-limit.en.light.svg)

*Observed association does not identify a causal effect.* ([Dark theme](figures/swim-traj-limit.en.dark.svg))

## Checks

Provenance, predecision separation and event-order controls are recorded as passed.

## Limits and open questions

Coincident timestamps do not guarantee equivalent prior states; no counterfactual contrast.

## Relationship with TGCV

Methodological linkage between accessibility changes and observed trajectory, without causal attribution.

## Scientific references

Scientific reference record: TGCV_SWIM_TRAJECTORY_LINKAGE_DISPOSITION_001. Public reference pending admission.
