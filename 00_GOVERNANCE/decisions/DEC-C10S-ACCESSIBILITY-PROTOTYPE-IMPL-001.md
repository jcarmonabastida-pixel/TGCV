# DEC-C10S-ACCESSIBILITY-PROTOTYPE-IMPL-001 — Bounded implementation authorization

**Status:** ACCEPTED FOR RESEARCH-BRANCH PROTOTYPE IMPLEMENTATION ONLY  
**Date:** 2026-12-01  
**Repository:** `jcarmonabastida-pixel/TGCV`  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Base research branch:** `research/c10-s-consolidation-draft`  
**Canonical main:** unchanged  
**Scientific execution:** NOT AUTHORIZED  
**Confirmatory execution:** NOT AUTHORIZED  
**Main writes / claim promotion:** NOT AUTHORIZED

## 1. Decision and authorization basis

The user explicitly instructed: “Si reutilizamos todo lo posible y añadimos las dos piezas que faltan, podemos ir adelante con el prototipo que indicas.”

This decision records that instruction as authorization to implement the bounded, non-confirmatory software prototype described in `00_GOVERNANCE/SIP/C10S_ACCESSIBILITY_VALUE_PROTOTYPE_DESIGN_001.md`, exclusively on the research branch named above.

This is a technical implementation authorization only. It is not authorization to dispatch a scientific experiment, use the frozen 10,000-identity confirmatory bank, change any accepted scientific result, or make/promote a scientific claim.

## 2. Canonical and historical boundary

The current `main` governance was read before work:
- `00_GOVERNANCE/README.md`
- `00_GOVERNANCE/CHATGPT_BOOTSTRAP.md`
- `00_GOVERNANCE/CANONICAL_STATE.json`
- `STATUS.md`
- `00_GOVERNANCE/workflows/HISTORICAL_RECONSTRUCTION_BEFORE_NEW_WORK_RULE_v0.1.md`
- `00_GOVERNANCE/workflows/TECHNICAL_EXECUTION_WORKFLOW_v0.1.md`

The current canonical state on main declares RMA v3.38, Evidence→Claim Matrix v1.47, traceability v3.38, C09 bounded empirical causal support, and C10 `ΔT_acc → ΔV` OPEN. The accepted theta_A execution exception remains restricted to its previously specified frozen-bank continuation and does not authorize this prototype.

Historical reconstruction on `research/c10-s-consolidation-draft` confirms that the following already exist and must be reused:
- `GAStructuralTransitionRule` and `generate_factorial_structural_potentials`;
- `FactorialStructuralPotential` with baseline/post snapshots and exact `TransformationalDelta`;
- `evaluate_factorial_structural_reachability`;
- `evaluate_factorial_potential_trajectories`;
- `compute_theta_a_vcont_truth_from_event_histories`;
- the DGP's versioned g_A structural mapping and trajectory-driven functional-history rules.

Exact source blob identities at authorization review:
- `c10s_synthetic_components.py`: `a8e7b6eed8cff15f4f70a7b50bb5d5768ae338d3`
- `c10s_world_pipeline.py`: `ee875ac60c0b5921fe5931ca15d1793f01dd9bda`
- `theta_a_calibration_dgp.py`: `d0bc590158d7592e510a280648da009fbbc4f644`
- `c10s_theta_a_decision_binding_v1.json`: `5e6d354306c813446d041390be74387f74861363`

The identified implementation gap is that g_A structural/Reach/trajectory potentials are materialized and used within the world pipeline, but are not exposed as a first-class, identity-bound, audit-ready bundle on `C10SCompleteWorldResult`. The current theta_A VCONT truth is evaluator-only and does not itself prove that the effect is specifically attributable to an accessibility change rather than an alternative g_A-to-functional-history path.

## 3. Authorized implementation scope

Implement only the two additions in the design document:

### A. Accessibility Evidence Bundle
Expose/reuse already-materialized g_A structural potentials, Reach potentials and trajectory potentials. Preserve exact history/vector/common-R keys, world/DGP/unit identity, mapping ID/version/hash, baseline/post snapshots and deltas. Validate complete support and cross-object linkage. Do not silently regenerate a second inconsistent set of potentials.

### B. Accessibility-to-VCONT Bridge
Join the bundle to existing evaluator-only `ThetaAVContTruthBundle` by exact history, vector, common-R fingerprint, unit and world/DGP identity. Report policy-specific potential VCONT values and the existing weighted contrast. Adjudicate whether the g_A policy contrast is specifically mediated by the declared accessibility mapping or confounded by an alternative/direct functional path. Fail closed where mapping specificity or support is not demonstrated.

## 4. Implementation constraints

- Work only on `research/c10-s-accessibility-value-prototype`.
- Prefer a backward-compatible optional result field or versioned companion result; do not silently alter existing theta_A estimand semantics.
- Do not infer the meaning of any Vector4 coordinate except where an explicit versioned mapping declares it.
- Do not use observed/realized selection or completed trajectories as the primary causal contrast; use potential-outcome truth.
- Do not adjust away Reach/trajectory when reporting the total policy contrast; report them as linked mechanisms.
- Keep alternative/direct pathway scenarios as negative controls. If the bridge cannot distinguish a direct path from accessibility mediation, classify the specific accessibility attribution as not identified.
- Keep D2/Z structural deltas separate from g_A structural deltas.
- Add focused unit/contract tests for exact identity joins, missing support, mapping-null, alternative direct path, common-R mismatch, and deterministic digest/replay.
- Do not modify the frozen 10,000-identity bank, its historical records, or prior run artifacts.
- Do not alter `main`, TGCV Core, RMA, Evidence→Claim Matrix, traceability, STATUS, C09 or claim statuses.

## 5. Required implementation output

The prototype implementation must produce:
1. a validated accessibility evidence bundle with immutable identity/provenance;
2. a bridge result with the exact bounded estimand and explicit attribution classification;
3. deterministic serialization and content hash;
4. focused tests and a reproducible technical validation record;
5. a short implementation report distinguishing implemented, technically tested, and not scientifically executed.

A code-level PASS is not a scientific result. Any development fixture run is non-confirmatory and must be labelled as such.

## 6. Explicitly excluded

This decision does not authorize:
- any new confirmatory or scientific execution;
- any workflow dispatch;
- any use/reuse/replay of the frozen confirmatory roster as evidence for the changed estimand;
- external/material-system data collection;
- generalization beyond the named synthetic DGPs/worlds and B1 scalar VCONT;
- claim promotion, RMA/Matrix/traceability/STATUS propagation;
- merge to main.

## 7. Gates before any later scientific run

A separate scientific-execution decision is required after implementation and technical validation. It must specify the new estimand, DGP scenarios, seed bank/identity roster, sample and replication plan, negative controls, acceptance criteria, runtime/resource budget, audit and replay requirements, and explicit dispatch authorization.

Until then:
- `scientific_execution=false`
- `execution_authorized=false`
- `confirmatory_execution_authorized=false`
- `main_write_authorized=false`
- `claim_promotion_authorized=false`

## 8. Acceptance

Accepted by the user's explicit instruction in the conversation dated 2026-12-01 to proceed with the prototype while maximizing reuse and adding the two missing pieces. This acceptance is scoped to the research-branch software prototype described above.
