---
title: "Evidence and open questions"
---

The preceding architecture distinguishes questions that cannot be answered by a single test. First we must observe whether possibilities change and whether that change differs from reachability; then investigate consequences for trajectories and value. Reconstruction studies complement this sequence by determining what can be measured in each domain.

## Dynamics in software ecosystems

### When change does not mean growth

![Research findings illustration](/images/research/V09-en.svg)

To investigate accessible transformation dynamics, we conducted a structural study of package evolution in the Rust ecosystem. This context offers a distinctive opportunity to observe the phenomenon: successive versions record configurations and dependencies, allowing comparison of possibilities over time. The question was not whether software improves with each release, but whether accessible alternatives remain stable and whether counting them adequately describes their evolution.

The answer requires distinguishing expansion from reconfiguration. Of 438,203 observed changes, 426,122 were reconfigurations: approximately 97.24% of changes. In this representation, evolution cannot adequately be pictured as simply adding options. Which alternatives disappear and which replace them also matters.

Analysis of 516,061 adjacent version pairs distinguished 3,786 contractions, 8,295 expansions, 77,858 persistences and 426,122 reconfigurations. Changes occurred in 84.91%. The structural representation distinguished 159,921 accessibility changes without one-step potential reachability change and 278,282 with reachability change. In 266,201 pairs, reachability cardinality was equal but membership differed. These findings concern the studied structural representation, not observed package-manager execution.

## From accessibility to trajectories

### From possibility spaces to people's lives

Observing structural change is not enough to establish whether it influences what happens next. Studying that relationship requires an identifiable intervention and a subsequent trajectory that can be measured separately. To investigate that relationship, we conducted an empirical study of rural bank branch opening, analysing a randomized early-opening design. The case distinguishes structural service availability from subsequent household decisions.

The distinction matters: defining access to a loan by whether it was taken up would confuse possibility with realization. Random assignment of early opening allows changes in access conditions to be studied without defining them through later behaviour.

In this study, randomized early branch opening changes infrastructure for access to financial services. The representation distinguishes introduced structural capabilities — loans, savings, insurance and advice — from subsequent use. Longitudinal reconstruction, with 74 of 74 files audited, supports a bounded empirical causal contribution to subsequent trajectories. It identifies neither a universal effect nor a causal effect on value.

## From accessibility to value

### The more demanding question

![Research findings illustration](/images/research/V10-en.svg)

Even if possibilities influence trajectories, when do they contribute to value? An additional alternative may remain unused or lead to an outcome that does not improve the evaluation criterion. The programme first examined this separation through paired synthetic scenarios in which an additional alternative coexisted with unchanged value. The question then shifted from whether more options are always better to the conditions under which an accessibility intervention makes a measurable causal contribution.

To address this question we designed a synthetic experiment on the causal contribution of accessibility to value construction. We selected continuity of admission as a specific endpoint: the possibility of continued admission under system rules. The experiment studies how that endpoint changes following a structural intervention. The synthetic design allows mechanisms to be controlled and favorable, adverse and uncertain conditions compared without treating the endpoint as a universal measure of value.

In the confirmatory phase of this experiment we studied a direct structural accessibility intervention and its contribution to continuity of admission, defined as a value endpoint within that construction. After 6,400 calibration assignments, confirmation used nine conditions, twenty worlds per condition, 744 units and 186 clusters per world, and ten assignments per world. The 1,800 primary records were reproduced exactly in a second execution; they were not pooled for inference.

The favorable reference condition showed an effect of +17.6013 percentage points, with a simultaneous conditional 95% interval [14.0434, 21.1591]. Three conditions showed positive effects, two adverse and four uncertain. Five of six prespecified contrasts were directional. Attribution requires effective accessibility contrast, common pre-intervention conditions, exclusion of unresolved alternative pathways, interference isolation and complete measurement of the specified endpoint.

The favorable mechanism was embedded in the synthetic generator. Recovering it supports causal operationalization within that construction, not an independently discovered law of material systems. Inference is limited to the finite bank and assignment uncertainty. Empirical extension and prediction require their own studies. Another synthetic study showed that an additional accessible alternative can coexist with unchanged constructed value.

## Investigating how future possibilities are selected

![Research findings illustration](/images/research/V11-en.svg)

Transformational intelligence poses an experimental challenge: a choice apparently sensitive to the future could reflect a stable action preference. To distinguish these explanations, we developed a series of selection experiments reassigning future transformation structures.

In one experiment, reassignment produced a condition-dependent reorganization of the correspondence between selected action and associated profile. The interaction test between action identity, profile and condition yielded a chi-square statistic of 2902.9464 with nine degrees of freedom. This locates a difference in that correspondence but does not identify a unique mechanism or establish general transformational intelligence.

A complementary methodological study examined design sensitivity through Monte Carlo simulation: forty design conditions and one thousand replicates per condition. Null calibration and increasing power behavior inform future test design, rather than establish construct validity. The question remains how to convincingly discriminate future-possibility tracking from alternative explanations.

## When a transformation crosses domains

![Research findings illustration](/images/research/V12-en.svg)

To investigate whether the same representation can preserve meaning in heterogeneous systems, we developed a synthetic demonstrator connecting three contexts: digital infrastructure orchestration, AI agents and electric mobility. Rather than assuming that shared vocabulary demonstrates transversality, we defined candidate transformations and admissibility rules specific to each context.

In digital infrastructure, losing trust in a node closes the option of deploying there. In the agent, withdrawing repository authorization closes three operations: inspection, opening a pull request and modifying the repository; querying the database and completing the task remain admissible under scenario rules. In electric mobility, reducing grid capacity closes two charging-start alternatives. All three negative controls preserved accessible spaces.

The demonstrator also studies two connections through explicit synthetic rules. An infrastructure security restriction revokes agent permissions. In a second independent scenario, an authorized repository modification changes a mobility requirement and closes a charging-redirection alternative. This is not a single sequence in which an agent modifies a repository after losing authorization.

Comparison matters as much as execution: we reconstructed feasible sets using a finite-state orchestration model, an access-control matrix with workflow, and a resource feasibility model. All three conventional models recovered the same sets as TGCV. This local equivalence allows a common representation to be studied without claiming nonexistent superiority. Any additional contribution from cross-domain translation requires specific comparative tests.

## Methodological evidence and boundaries
To examine whether the representation can transfer to other domains, we conducted studies of adaptive software, planning, probabilistic verification and model transformation. These studies provide reproducible reconstruction and instrumentation under specific semantics. Other studies show that structural and longitudinal data alone do not identify accessibility. Negative and indeterminate findings delimit applicability rather than being reinterpreted as confirmations.

## Continuing questions
Independent replication of the trajectory contribution, empirical causal extension of the synthetic result, separate value prediction, longer-horizon trajectory sufficiency, transversal usefulness and comparison with prior art are distinct questions. Resolving one does not automatically resolve the others.

These findings enable intervention hypotheses and exploration of their transfer potential.

## Research sources and evidence

- [Temporal accessibility reconstruction in Rust](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/03_EXPERIMENTS/EXT-1.1_Rust/AUDIT_TGCV_RUST_FULL_TEMPORAL_TACC_DELTA_TACC_v0.1_RESULT_REVIEW.md).
- [Potential reachability reconstruction in Rust](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/03_EXPERIMENTS/EXT-1.1_Rust/AUDIT_TGCV_RUST_POTENTIAL_REACH_TEMPORAL_RECONSTRUCTION_v0.1_RESULT_REVIEW.md).
- [Consolidation of empirical causal evidence on trajectories](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/00_GOVERNANCE/SIP/TGCV_C09_CLAIM_LEVEL_CONSOLIDATION_RECORD_001.md).
- [Consolidation of synthetic causal evidence on value](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/00_GOVERNANCE/SIP/TGCV_C10_CLAIM_LEVEL_CONSOLIDATION_RECORD_001.md).
- [Audit of synthetic cross-domain experiments](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/00_GOVERNANCE/SIP/TGCV_APPLICATION_FIT_WP2_TSTC_POST_EXECUTION_AUDIT_002.md).
