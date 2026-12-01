# C10-S Accessibility-to-Value Prototype — Semantic Scope Audit 001

**Status:** READ-ONLY SEMANTIC REVIEW COMPLETE — BOUNDED POLICY INTERPRETATION ONLY  
**Date:** 2026-12-01  
**Branch:** `research/c10-s-accessibility-value-prototype`  
**Reviewed code commit:** `42bdcecae11bedc40973fc175c6a3bd763bc7e91`  
**Technical validation:** [Run 46555495315 — SUCCESS](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/46555495315)  
**Scientific execution:** NOT AUTHORIZED  
**Main write / claim promotion:** NOT AUTHORIZED

## 1. Audit question

Does the implemented bridge justify describing its positive output as a specific accessibility-mediated causal effect, or does it only establish the pre-existing g_A policy contrast?

## 2. Exact estimand retained

The numerical contrast remains the existing evaluator-only estimand:

`theta_A(q) = E_{q_X}[ E(V_cont^{g_A1} | h, R_common) - E(V_cont^{g_A0} | h, R_common) ]`

It is a contrast between two specified joint g_A policies, standardized over the explicit q_X history masses and the fixed common-R regime, with B1 scalar VCONT as the outcome.

The bridge does not redefine this estimand as an intervention directly setting abstract `T_acc`. It reuses the exact policy-specific potential VCONT contributions and weighted aggregate.

## 3. Conditions supporting the bounded accessibility-mediated interpretation

The positive classification is permitted only when all of the following software checks hold:

1. **Declared structural mapping:** the g_A mapping is versioned and maps explicitly declared vector predicates to U / TRANSFORMATION atoms.
2. **Mapping-coordinate specificity:** the bridge derives the mapped vector indices from the explicit structural rules and verifies that the joint distribution of all non-mapped vector coordinates is fixed across g_A0/g_A1, by history.
3. **Structural evidence:** complete baseline/post U snapshots show a policy-induced change in the declared accessible transformation signature; unknown/incomplete U state does not count as a known absence.
4. **Downstream mechanism:** the exact corresponding Reach and potential trajectory objects show a policy-induced trajectory-distribution change.
5. **No direct g_A functional-history route:** any explicit `source=G_A` functional-history rule forces non-identification of the accessibility-specific attribution.
6. **Same-history linkage:** every non-zero VCONT history contribution must have both accessibility and trajectory change support on that same history.
7. **Exact common regime:** structural, Reach and trajectory object keys and the corresponding VCONT contribution use the same per-history common-R fingerprint.
8. **Exact outcome binding:** the truth bundle's q_X, g_A0 and g_A1 fingerprints match the source q_X and supplied policies; EventHistory manifest keys cover the exact history × policy-vector × common-R support.
9. **Weighting integrity:** per-history q_X masses match the source masses and their weighted VCONT contrasts reproduce the reported theta_A aggregate.

These checks support a narrow interpretation: within the named synthetic DGP, the specified g_A policy contrast changes the declared accessible transformation set, changes downstream potential trajectories, and yields a q_X-weighted B1 VCONT contrast on the same histories, without a declared direct g_A-to-functional-history path.

## 4. What the bridge does not identify

Even when the positive classification is returned, the bridge does not identify:

- a general intervention effect of abstract `T_acc` independent of the particular g_A policy and structural mapping;
- a natural indirect effect, controlled direct effect, or mediated proportion;
- a decomposition of the total policy contrast into separately quantified direct and indirect effects;
- the causal effect of each transformation or vector coordinate in isolation;
- a general effect on TGCV Value or `V_H`;
- transportability to other DGPs, worlds, populations or material systems;
- closure of the general C10 claim `ΔT_acc → ΔV`.

The absence of a declared direct g_A rule is a property of the specified DGP configuration and tested support. It is not a universal proof that every possible alternative pathway has been excluded in all possible systems.

## 5. Classification interpretation

| Bridge classification | Permitted interpretation |
|---|---|
| `ACCESSIBILITY_POLICY_EFFECT_IDENTIFIED_WITHIN_SYNTHETIC_DGP` | Positive bounded g_A policy contrast with the specified accessibility-mediated path supported in the named synthetic DGP |
| `ZERO_OR_ADVERSE_WITHIN_SYNTHETIC_DGP` | Bounded null/adverse result for the specified policy and DGP; inspect the signed `theta_A` value to distinguish zero from adverse |
| `NOT_IDENTIFIED_OR_MAPPING_NOT_SPECIFIC` | The specific accessibility-mediated interpretation is not identified under the tested mapping/support; this is abstention, not general refutation |

The positive label is not a claim that `ΔT_acc` alone is a separately randomized treatment. The treatment contrast remains g_A0 versus g_A1. The mapping and pathway checks justify the accessibility-mediated interpretation only within the exact synthetic construction.

## 6. Residual scientific limitation

The mechanism-present null case is currently a development-only software fixture derived from the positive fixture with a compensating trajectory rule. It has not been accepted as a separate DGP scenario. The adverse case uses the existing negative calibration fixture. The target-only support case uses the existing typed development materializer.

These tests validate software behavior, not a scientific distribution of worlds or a population-level causal effect.

## 7. Conclusion

**Semantic review: PASS WITH EXPLICIT SCOPE LIMITATION.**

The current bridge can support a bounded, accessibility-mediated interpretation of the specified g_A policy contrast within the named synthetic DGP, provided its positive classification and all integrity flags pass.

The scientifically safe wording is:

> Within the named synthetic DGP, under the declared common regime, versioned structural mapping, exact q_X support and B1 scalar VCONT outcome, the specified g_A policy-induced change in the accessible transformation set is linked to a bounded causal contrast in VCONT through the corresponding potential Reach/trajectory path.

Do not shorten this to a general claim that abstract `ΔT_acc` causes general `ΔV`. C10 `ΔT_acc → ΔV` remains OPEN.

## 8. Required next gate

Any scientific study of the changed estimand requires a separate decision specifying:
- the exact estimand and causal interpretation;
- accepted positive, null, adverse, alternative-path and support-failure DGPs;
- a new or explicitly justified identity/seed roster;
- sample size, replications and stopping criteria;
- acceptance thresholds and uncertainty treatment;
- technical resource/time budget;
- audit, deterministic replay and artifact requirements;
- explicit scientific-execution and dispatch authorization.

This audit authorizes none of those actions.

`scientific_execution=false`  
`execution_authorized=false`  
`confirmatory_execution_authorized=false`  
`main_write_authorized=false`  
`claim_promotion_authorized=false`
