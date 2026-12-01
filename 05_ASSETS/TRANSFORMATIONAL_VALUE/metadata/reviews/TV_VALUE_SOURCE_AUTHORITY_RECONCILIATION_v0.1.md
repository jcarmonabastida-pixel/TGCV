# TRANSFORMATIONAL VALUE — VALUE Source Authority and Version Reconciliation

**Record ID:** TV-VALUE-SOURCE-AUTHORITY-001  
**Version:** 0.1  
**Date:** 2026-12-01  
**Branch reviewed:** `strategy/transformational-value-learning`  
**Related audit:** `TV_LEARNING_SOURCE_DEPENDENCY_AUDIT_v0.1.md`  
**Status:** DOCUMENTARY RECONCILIATION COMPLETED — editorial integration decisions remain open

## 1. Purpose

Establish the current source authority, version precedence and documentary limits of the VALUE assets intended to support the book and its Learning environment. This record is a read-only reconciliation of existing files. It does not modify or promote the VALUE methodology, validate the method, approve the case for publication, or authorise chapter drafting.

## 2. Source authority and precedence

The following hierarchy applies to the present Learning content review:

| Priority | Asset | Version / status | Authority and use |
|---|---|---|---|
| 1 | `VALUE_METHODOLOGY_LIFECYCLE_001.md` | v0.4; reference methodology architecture in evolution | Governing source for VALUE's lifecycle, phases, gates, VSM, A1–A8 roles, CCV/IVS boundaries and relationship to TGCV. Use as the primary definition source, while retaining its explicit open decisions and non-validation status. |
| 2 | `VALUE_ARTIFACT_MASTER_SPECS_v0.1.md` | v0.1; working specification in evolution | Governing detailed specification for the function, fields, quality criteria and transitions of A1–A8. It explicitly defers stability until use with a case and further testing. It complements, and does not override, the lifecycle architecture. |
| 3 | `VALUE_FICTIONAL_CASE_CLINIC_001_v1.1.md` | v1.1; consolidated fictional case for documentary review | Current worked-case source. Its header explicitly states that it supersedes the older v0.2 snapshot as the working reference. It demonstrates the current lifecycle and A1–A8 documentary chain; all case content remains invented. |
| 4 | Focused review records for A1–A8 and CLINIC-001 | v0.1 review records, dated 2026-10-30 | Evidence of how documentary issues were found, classified and resolved. Use to understand provenance and limits, not as alternative methodology definitions or newer versions of the case. |
| 5 | Earlier snapshots and synthesis documents | e.g. CLINIC-001 v0.2; first-review synthesis | Historical records only where superseded or explicitly retrospective. Preserve them; do not use them to override v1.1 or later methodology wording. |

The lifecycle architecture v0.4 and A1–A8 specifications v0.1 are complementary, not competing authorities: the first defines the method architecture; the second defines the artefact specifications. The clinic case v1.1 is an illustration of these sources, not an authority capable of changing them.

## 3. Reconciled methodological baseline

### 3.1 Canonical lifecycle

The governing architecture selects the VCF lifecycle with ALIGN as entry/alignment and governance, followed by:

**ALIGN → SENSE → CONNECT → DESIGN → DECIDE → ACT → LEARN.**

The older five-step Value Construction Loop (SENSE → CONNECT → DESIGN → ACT → LEARN) is retained only as a high-level communication summary, not as a second competing process. DECIDE remains an explicit phase between design and execution.

The process is iterative, not a rigid cascade. Phases may be revisited when evidence, context or assumptions change. A decision gate may result in insufficient evidence, reformulation, delay or stopping; progression is not compulsory.

### 3.2 VSM and A1–A8

- VSM is the single system model. Maps such as Value Network, Collective Intelligence, Capability and Flow are views of that model, not independently maintained models.
- A1 Value Intent belongs to ALIGN.
- A2 Value Opportunity Brief belongs to SENSE.
- A3 Value System Model has its main role in CONNECT and evolves across the lifecycle.
- A4 Value Hypothesis & Options Record belongs to DESIGN.
- A5 Evidence Record is transversal, especially supporting DESIGN and DECIDE; it is not an additional phase.
- A6 Value Decision Record belongs to DECIDE.
- A7 Value Blueprint & Delivery Plan spans design and execution but has distinct states. Selection of an option or approval to develop its design does not authorise execution. Without explicit competent authorisation, A7 remains a proposal and ACT does not begin.
- A8 Value Learning Record belongs to LEARN and must distinguish observed outcomes from hypotheses, simulations and other non-observed material.

The A1–A8 specification says records require stable IDs, versions, states, ownership, dates and provenance; evidence categories must remain distinct; absent data must not be interpreted positively; and accepted-for-case does not mean universally validated.

### 3.3 CCV and IVS

CCV is a capability objective, not a mandatory score or output of each VALUE cycle. The source records unresolved divergence in proposed maturity scales.

IVS remains an exploratory measurement line: no canonical formula, weights, numeric scale or validated comparison basis exists. VALUE can be applied without calculating IVS. The book must preserve the distinction and must not imply that IVS is ready for operational measurement.

### 3.4 TGCV relationship

The VALUE architecture explicitly describes VALUE as a proposed applied methodology and TGCV as a research programme. The possible bridge—whether explicit modelling of accessible transformations, conditions and constraints adds useful information to opportunity understanding and decision-making—remains to be examined in concrete cases against an appropriate reference.

Do not present VALUE as a scientifically validated translation of TGCV, equate a VSM map with the formal TGCV model, or infer that more accessible transformations automatically produce more value. Business or pilot outcomes do not by themselves validate TGCV scientific claims. This is consistent with the approved book decision SR-08.

## 4. Clinic case v1.1 — what it can and cannot support

The case v1.1 is the correct source to reuse for the transversal worked case approved in SR-09. It contains the complete A1–A8 path, a traceability chain and a VALUE Discovery Sprint walkthrough.

The case explicitly states that the clinic, people, figures, observations, decisions and outcomes are invented. The proposed operational test is not authorised; A7 is a proposal; the apparent execution sequence is counterfactual illustration; and A8 reconstructs a documentary exercise using invented data. It contains no observed results, real execution or empirical learning.

The case's documentary review history supports several specific teaching points:

- A1–A2 distinguish initial intent from contextualised opportunity.
- A3 should be a proportionate system model, not an exhaustive operating procedure. The proportionality audit accepted consolidation of A3 and did not authorise further scenario expansion.
- A4 hypotheses and options should trace to A3; A5 should make evidence coverage, contradictions and gaps visible.
- A5 is transversal and does not add a phase.
- A6 selection, explicit authorisation, A7 plan and actual execution are separate states.
- A8 must distinguish the learning from the discovery sprint, any later hypothetical test and actual observed outcomes.
- The A1–A8 chain and documentary review are not evidence of empirical usability, method effectiveness, causal attribution or TGCV validity.

The case v1.1 should be the source for future editorial adaptation. Do not copy its earlier v0.2 snapshot into the book or silently merge historical review comments into the current narrative.

## 5. Status of review evidence

| Review record | Reconciled status | Correct interpretation |
|---|---|---|
| `VALUE_COHERENCE_REVIEW_v0.1.md` | Initial coherence review against earlier lifecycle v0.2 and earlier working branch | Historical; later lifecycle v0.3/v0.4 and focused reviews take precedence. |
| `VALUE_A3_A4_A5_COHERENCE_REVIEW_CLINIC_001_v0.1.md` | Documentary review; adjustments incorporated; evidence gaps explicit | Supports proportionality, A3→A4 traceability and A5 epistemic distinctions; not empirical validation. |
| `VALUE_A3_PROPORTIONALITY_AUDIT_CLINIC_001_v0.1.md` | Accepted and applied in the case | A3 consolidation is complete as a documentary correction; SR-062 was not approved as a new scenario. |
| `VALUE_A6_A7_A8_DECISION_EXECUTION_LEARNING_REVIEW_CLINIC_001_v0.1.md` | Documentary clarifications incorporated | Supports strict distinction between decision, authorisation, proposal, execution and observed result. |
| `VALUE_STANDARD_A1_A8_COHERENCE_REVIEW_CLINIC_001_v0.1.md` | Documentary coherence review; minimal DECIDE→ACT clarification incorporated in lifecycle v0.3 | Does not declare the standard stable or validated. |
| `VALUE_FIRST_REVIEW_SYNTHESIS_CLINIC_001_v0.1.md` | Historical first-pass synthesis with later closure addendum | Its earlier pending statements are historical; later addendum records closure with partial coverage. |
| `VALUE_REVIEW_COMPARISON_CLINIC_001_2026-10-30.md` | Comparison completed; individual self-review closed with partial coverage | Not a quantitative reliability study, inter-rater reproducibility result, independent usability test or empirical validation. |
| `VALUE_FICTIONAL_CASE_REVIEW_v0.1.md` | Documentary follow-up; H1, H2, H3, H4/H6/H7 addressed, H5 partially addressed | Retains unresolved sample/comparability assumptions; does not justify inventing further case data. |

Historical records may mention earlier branches, PRs or older versions. Those references document provenance at the time and are not current branch or release instructions.

## 6. Open decisions and constraints to preserve

The lifecycle architecture itself lists unresolved matters, including:
- whether to retain Value Architecture as an umbrella concept/name;
- formal VSM ontology, relation types, cardinalities and consistency rules;
- definitive CCV scale and IVS design/validation;
- the relationship between VALUE and TGCV scientific hypotheses;
- detailed evidence and outcome-evaluation rules;
- open licence, contribution governance and intellectual-property policy;
- duration, price, scope and commercial criteria for Value Discovery Sprint.

These are not all blockers to explaining the current conceptual/methodological architecture in the book. They must, however, be identified as open where relevant and must not be silently decided by editorial wording.

The source files are currently located under `05_ASSETS/Business_Translation/`. This record does not move or duplicate them. Their location and the absence of native English source counterparts require a later editorial integration decision under the Learning content model.

## 7. Recommended editorial integration rules

1. Use lifecycle v0.4 for the overall VALUE story and A1–A8 specifications v0.1 for detailed artefact explanations.
2. Use clinic case v1.1 as the single working source for the complete transversal fictional case.
3. Link to or adapt the original assets with explicit provenance and stable content identity; do not create competing copies of the methodology.
4. Keep review records as provenance and audit history. Extract only the durable methodological lessons into the book; do not reproduce the review log as if it were the method.
5. Label the method as proposed and evolving, and distinguish documentary coherence from empirical usability or effectiveness.
6. Maintain a native-authored English version when the material is selected for the bilingual book or Learning resource; no native English counterpart was found in the reviewed source set.
7. Do not resolve the open decisions listed in the lifecycle by assumption.
8. Do not begin chapter drafting or alter the canonical VALUE sources as part of this reconciliation.

## 8. Next operation

The next operation should define the clinic case's editorial identity and Learning placement, including:
- whether the complete case is a book-level transversal case, a supplementary Learning resource, or both through a single canonical content identity;
- how it is referenced from each VALUE phase without duplicating the full case;
- how the Spanish source and native English authoring will be governed;
- how the case links to A1–A8, the glossary, references and relevant diagrams.

After that, complete the chapter-by-chapter source crosswalk for the full 22-chapter proposal. Do not draft chapters until this dependency map is reviewed and approved.

**Conclusion:** the VALUE source set has a clear working authority chain: lifecycle v0.4 → A1–A8 specifications v0.1 → fictional case CLINIC-001 v1.1, supported by historical documentary reviews. The method is internally more coherent than the older drafts, but remains proposed and in evolution; the case remains wholly fictional. The principal next task is editorial identity, bilingual adaptation and integration—not reconstruction of VALUE or further expansion of the clinic scenario.
