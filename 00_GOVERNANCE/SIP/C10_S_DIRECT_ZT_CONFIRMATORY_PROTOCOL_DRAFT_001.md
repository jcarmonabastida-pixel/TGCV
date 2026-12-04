# C10-S Direct Z_T — confirmatory protocol candidate
**Status:** SCIENTIFIC DESIGN FROZEN / EXECUTION AUTHORIZATION NOT GRANTED
**Date:** 2026-12-03

## Scope and precedence
DEC-C10-112 calibration is consumed; no historical assignment is reused. Preserve its §2 causal invariants and interpretation firewall. This candidate is separate from theta_A. C10 remains OPEN. C09 unchanged. The user authorized preparation, not scientific dispatch.

## Scientific target
Estimate the q_X-weighted direct-Z_T effect on V_CONT through the complete functional chain. Attribution to accessibility requires an effective accessibility contrast, common pre-Z conditions, no unresolved alternative pathways, valid interference and S3 measurement. Distinguish identified total assignment effect from accessibility attribution. Positive, negative, structurally null, uncertain and nonidentified are distinct dispositions. Synthetic results cannot establish material-system effects. H1: positive contribution in the specified favorable reference condition; H2: contribution differs across prespecified structural, trajectory and operational conditions; H3: attribution is blocked when exclusion/identification fails. H3 is a contract test, not a statistical discovery.

## Candidate matrix
P1 reference: favorable, limiting, adverse.
P2 structural restriction: limiting only; P1-F serves as favorable reference.
P3 alternative trajectories: favorable, limiting, adverse.
P4 operational restriction: favorable, limiting.
These are 9 approved candidate cells, not yet executable specifications. Freeze exact parameters and expected accessibility contrast before any execution; avoid choosing cells based on calibration outcomes. P3 requires explicit compatibility review; do not silently change the estimand, q_X support, Need_preZ census or cluster design. If incompatible, revise matrix by explicit decision. Controls: alternative causal path, D2 cointervention, unresolved interference, insufficient S3; require appropriate nonidentification or abstention, never zero imputation.

## Candidate workload and precision
N=744, 186 four-unit clusters, 20 independently seeded worlds per cell, 10 independent Bernoulli assignment draws per world; 1800 primary identities and exact clean replay, plus separately enumerated controls. New domain-separated seeds; no reuse. Counts are provisional, not a power calculation.
Define the primary target as the equal-weight average of the finite prespecified bank of 20 world-specific q_X effects in each cell. Conditional on the frozen potential worlds and independent assignments, average HT estimates over 200 draws. The DEC112 conservative radius 0.3983233384 scales to approximately 0.02817 for a single cell under the same bounded independent-cluster assumptions and equal weights; this is conditional assignment uncertainty only, not between-world uncertainty or a guarantee of power. For simultaneous 95% coverage across 9 cells, a Bonferroni Hoeffding radius is approximately 0.0355784882 (verify exact formula and assumptions in implementation). Contrasts between cells need their own prespecified simultaneous bounds or conservative differences of cell intervals. Do not treat 200 assignments as independent worlds. Report world-specific effects and heterogeneity descriptively; no superpopulation inference without a separate defined world distribution and valid uncertainty method. No claim that the proposed bank represents real systems.
User-approved 2026-12-03: no arbitrary practical equivalence margin. Use zero as directional boundary, not a practical relevance threshold. Positive/negative requires the simultaneous interval entirely above/below zero, conditional on identification. Otherwise direction is uncertain. Structural null is a separate evaluator-side property of a prespecified causal mechanism; an interval including zero is not proof of nullity or equivalence. Report magnitude and interval; no practical equivalence claim. Before freeze specify primary and secondary contrasts, familywise error policy, missingness disposition and exact classification rules. No post-outcome threshold selection. No automatic claim promotion. The favorable reference hypothesis must be distinguished from deterministic boundary tests whose outcome is built into the DGP.

## Implementation and gates
Reuse frozen candidate f4628e2542cfdfbe6be6396cf74a6e35f7cd2e2d contracts where compatible. First map profile parameters to actual causal inputs and verify common-arm invariants; inspect source and tests, then implement separately on research/c10-s-accessibility-value-prototype. Preserve truth/analyzer firewall, deterministic identity inventory, source closure, progress, checkpoints, resource limits and clean replay. Technical read-only preflight must not generate assignments or potential outcomes. No benchmark or calibration rerun. Pin exact candidate, workflow, plan, seed inventory and source hashes; obtain explicit approval and separate dispatch. GitHub Actions only for scientific execution, never main. Audit primary before replay and final evidence before scientific disposition. Resource budget must be justified for increased world construction; no assumed runtime from record count alone.

## Open gates
Exact profile mapping and compatibility; inferential family and contrast definitions; workload and resource justification; control inventory; implementation and read-only preflight; exact-candidate authorization. No scientific execution authorized.

## Profile compatibility review (2026-12-03)
Frozen scenario-grid source shows NO-REACH sets selection_probability_by_target to zero, not structural Reach. Treat it as a selection blockade; do not relabel it as structural evidence. P1 and P4 can reuse existing probability configurations; P2 requires an actual structural Reach restriction, P3 route alternatives require compatibility review before implementation. Preserve within-world arm invariants and recompute the full profile identity digest, not only trajectory/deployment configuration. No new outcomes or assignments authorized.

## Approved candidate reduction (2026-12-03)
User approved nine cells: P1-F/L/A, P2-L, P3-F/L/A, P4-F/L. P2-F duplicates the favorable reference; P5 is deferred because Need_preZ census changes have no established distinct V_CONT mechanism. Preserve all four controls. 180 worlds, 1800 primary and 1800 replay identities. This is design approval only, not freeze or dispatch authorization.

## Candidate contrasts and technical audit
Prespecified candidate contrasts: REFERENCE_ATTEMPT (P1-F minus P1-L), REFERENCE_ADVERSE (P1-F minus P1-A), STRUCTURAL_REACH (P1-F minus P2-L), ALTERNATIVE_EXECUTION (P3-F minus P3-L), ALTERNATIVE_ADVERSE (P3-F minus P3-A), OPERATIONAL_RESTRICTION (P4-F minus P4-L). These compare finite-bank cell means; do not interpret as isolated mechanism effects unless profile compatibility establishes the relevant invariants. Use conservative differences of simultaneous cell intervals. Candidate contrasts remain pending freeze.
Technical workflow run 47198127523 at e4b9d91391ceacb82775bcb9b474bc9429b30ab4 completed successfully, including inventory sealing and artifact upload. This is technical validation only. Individual persisted records are checked against the phase package before replay and again at final comparison. Remaining gates include functional adapter validation, complete source closure, seed commitments, evaluator truth audit, resource limits, independent clean replay and explicit authorization. No scientific dispatch authorized.


## Scientific design freeze — 2026-12-04
User approved the separation of H3 deterministic contract controls from the nine-cell statistical inventory. Candidate source: 5c507418c56adacfa3590a0bf010babf341e17c0. The scientific design is frozen at N=744, 186 clusters, 20 worlds per cell, 10 assignments per world, 1800 primary and 1800 exact replay records. The nine cells and six contrasts above are prespecified. Earlier provisional design language is superseded by this section. No practical equivalence margin; simultaneous conditional assignment intervals and conservative contrast intervals; no superpopulation or material-system inference. Missing or nonidentified observations must not be imputed as zero.

H3 controls are deterministic contract tests, not additional scientific assignments:
- ALTERNATIVE_PATH: test_c10s_direct_zt_end_to_end.py::test_alternative_direct_trajectory_path_blocks_positive_attribution.
- D2_COINTERVENTION: test_c10s_direct_zt_end_to_end.py::test_d2_cointervention_in_one_potential_blocks_attribution.
- UNRESOLVED_INTERFERENCE: test_c10s_direct_zt_isolation_evidence.py::test_assignment_entrypoint_fails_before_first_draw_when_graph_is_unresolved.
- INSUFFICIENT_S3: test_c10s_direct_zt_estimator.py::test_uncalibrated_missing_s3_forces_measurement_indeterminate.
These controls do not establish identification of future scientific observations.

Technical preflight 47234929868, artifact 15788316469, 73 tests passed; audit SHA256 791ec512e5e80ad57c872e40f78034d2e833fe0b83c5a18e74f7f2496d301e0c. User confirmed manual workflow availability. Proposed authorization remains NOT_GRANTED. Operational freeze is conditional on resolving worker consumption ownership: the current worker verifies authorization but does not bind the consumed marker to its owning run. No scientific dispatch until this gap is resolved and exact candidate pins refreshed. C10 remains OPEN.

## Execution and acceptance reconciliation — 2026-12-04
Historical pending gates above were superseded by candidate 9c17fcf, preflight 47238207344, accepted authorization ac0718f, successful run 47239499158, scientific acceptance 01a4d585 and claim consolidation 936ec1d. Authorization consumed; no new dispatch. C10 synthetic tier PASS; empirical/predictive extensions OPEN.
