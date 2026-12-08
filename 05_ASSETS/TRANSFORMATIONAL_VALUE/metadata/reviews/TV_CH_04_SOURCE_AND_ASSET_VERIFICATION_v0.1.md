# Chapter 4 — Source, Glossary and Diagram Verification

**Record ID:** TV-CH-04-ASSET-VERIFICATION-001  
**Version:** 0.4  
**Date:** 2026-12-01  
**Branch:** `strategy/transformational-value-learning`  
**Status:** EDITORIAL AND TECHNICAL CLOSURE — BOTH LANGUAGE MANUSCRIPTS APPROVED; PUBLICATION NOT AUTHORISED
**Related records:** `TV_CH_04_SECTION_SOURCE_MAP_v0.1.md`; `TV_CH_04_SOURCE_GAP_RESEARCH_v0.1.md`  
**Authority:** Detailed TOC, Learning Master Architecture and Content Model v0.1 on the editorial branch; external sources are disciplinary references only.

**Updated:** 2026-12-08. Sections 1–11 record the historical preparation and drafting authorisation; the current disposition is in Section 12.

## 1. Executive decision

The source and asset review provides sufficiently precise reference locations for the systems-engineering claims in Chapter 4, confirms which glossary concepts already exist, and clarifies the role and limitations of TV-DIA-002.

It also reveals an important editorial dependency: Chapter 1 already introduces the water-network example, the diagram TV-DIA-002, system capability, resources, dependencies, constraints, actors, interfaces and system boundaries. Chapter 4 must therefore **deepen and organise the analysis rather than repeat Chapter 1**.

Chapter 4 remains **PARTIAL SOURCE COVERAGE — NOT READY FOR DRAFTING** until the editorial owner approves the boundary between the chapters and the planned application exercise. This review itself does not authorise drafting.

## 2. Verified systems-engineering source locations

### 2.1 NASA Systems Engineering Handbook

Registered source: **TV-REF-009**, Hirshorn, Voss & Bromley, *NASA Systems Engineering Handbook*, NASA/SP-2016-6105 Rev 2. NASA NTRS catalogue identifies the publication date as 17 February 2017; the report identifier retains 2016. The public PDF contents and printed page numbers were inspected.

| Chapter 4 use | Exact source location | What it supports | Limit |
|---|---|---|---|
| §4.1 conditions and constraints | §4.1.1.2.2, printed pp. 55–56 | Stakeholder expectations and bounds including resources, time, performance objectives, operational constraints and organisational needs | NASA project practice, not a TGCV condition taxonomy |
| §4.2 resources, enabling systems and dependencies | §4.1.2 guidance, printed pp. 62–63; §4.2.1, pp. 63–72 | Identification of external/enabling systems and physical/functional interfaces; requirements decomposition | Does not establish every dependency as necessary or sufficient |
| §4.4 stakeholder/organisational arrangements | §4.1.1.2.2, pp. 55–56; §6.3.1.1, printed p. 157 | Stakeholder expectations; organisational structure and boards as inputs to interface management | Engineering project arrangements, not a general social/institutional theory |
| §4.5 coordination and interfaces | §6.3, printed pp. 156–159, especially §§6.3.1.1–6.3.1.3 | Defining and controlling internal/external interfaces; interface requirements; organisational responsibilities; interface working groups; agreements and control documentation | Interface management should not be equated with all forms of social coordination |
| §4.6 constraints and competing requirements | §4.1.1.2.2, pp. 55–56; §4.2, pp. 63–72; §6.2, pp. 150–155 | Constraints, technical requirements, requirements management and change impact | Does not supply a universal bottleneck theory |
| §4.8 changed conditions | §4.1.2, pp. 62–63; §6.3, pp. 156–159 | Reassessment of expectations, interfaces and changes as system architecture evolves | Does not prove a causal TGCV chain from accessibility to trajectory or value |

**Important page correction:** the earlier map cited pp. 64–65 as candidate interface passages. The verified, directly relevant interface-management section is **§6.3, printed pp. 156–159**. NASA pp. 64–65 concern technical requirements definition and are relevant to requirement/interface requirements, but not the main interface-management source.

### 2.2 INCOSE Systems Engineering Handbook, 5th edition

Registered source: **TV-REF-008**, INCOSE, *Systems Engineering Handbook: A Guide for System Life Cycle Processes and Activities*, 5th edition, Wiley, 2023, ISBN 978-1-119-81429-0.

The publisher's table of contents was inspected. It verifies the following section locations:

- **§1.3.3 — Interfacing Systems, Interoperating Systems, and Enabling Systems:** useful for Chapter 4's system-boundary and interface vocabulary.
- **§2.3.2 — Agreement Processes:** acquisition and supply arrangements.
- **§2.3.3.6 — Knowledge Management Process:** organisational knowledge-management process.
- **§2.3.4.6 — Information Management Process:** information-management process.
- **§2.3.5.2 — Stakeholder Needs and Requirements Definition Process:** stakeholder needs and requirements.
- **§2.3.5.4 — System Architecture Definition Process:** architecture.
- **§3.2.4 — Interface Management:** explicit method heading for interface management.
- **§4.3.6 — Systems of Systems:** context where inter-system dependencies and coordination may be relevant.

**Access limitation:** only the publisher's table of contents and bibliographic record were verified; the full handbook text and page-level arguments were not available in the inspected source. Use these section numbers as navigation locators, not as evidence for detailed claims until the actual text is consulted. No page numbers are asserted.

## 3. Glossary and terminology audit

The bilingual glossary files and the terminology register were inspected. Existing concepts relevant to Chapter 4 include:

| ID | Spanish / English | Existing status | Chapter 4 treatment |
|---|---|---|---|
| TV-TERM-007 | Capacidad del sistema / System capability | Draft; terminology source says author-approved for its Chapter 1 definition | Reuse; distinguish system capability from component capability, resources and observed performance |
| TV-TERM-008 | Dependencia / Dependency | Draft; terminology source says author-approved for its Chapter 1 definition | Reuse; preserve distinction from a generic relationship and non-reciprocal dependence |
| TV-TERM-012 | Restricción / Constraint | Draft; first-use guidance assigns Chapter 1 §1.8 | Reuse; distinguish from bottleneck, requirement, preference and assumption |
| TV-TERM-013 | Cuello de botella / Bottleneck | Existing paired entry | Reuse only where performance limitation relative to an objective is discussed |
| TV-TERM-014 | Requisito / Requirement | Existing paired entry | Reuse; distinguish acceptance requirement from system constraint |
| TV-TERM-015 | Objetivo de rendimiento / Performance objective | Existing paired entry | Reuse for performance-related limits and trade-offs |
| TV-TERM-016 | Preferencia / Preference | Existing paired entry | Reuse; a preference does not necessarily exclude alternatives |

**Editorial caution:** the glossary files currently have `status: draft`, and the terminology register contains pending synonym review for some entries. Do not describe the glossary as finally approved. Chapter 4 should reuse the IDs and definitions as current editorial working definitions, while the chapter-level review confirms their first meaningful use and consistency.

No new canonical term is needed on the evidence reviewed. In particular:
- Do not create a generic `relationship` term merely because the chapter title includes “relations”.
- Do not introduce `R` as a TGCV primitive.
- Do not create new glossary entries for “interface”, “coordination”, “complementarity” or “information condition” unless the author decides these are canonical concepts requiring stable definitions under the Content Model.

## 4. TV-DIA-002 inspection and placement decision

Asset: **TV-DIA-002 — Relationships and structure in a water supply system**, version 0.1.

The README and both Mermaid sources were inspected. The figure distinguishes:
- the principal physical flow of water;
- measurements and information signals;
- monitoring/control commands and valve adjustments;
- external electricity and maintenance dependencies.

The README explicitly states that it is a simplified teaching schematic, not an engineering design, complete process-flow diagram, control-system specification or validated model of an installation. It also notes that the system boundary is a modelling choice and that omitted features include treatment stages, storage arrangements, network topology, safety systems, demand variability and detailed control logic.

### Placement decision

1. **Keep TV-DIA-002 associated with Chapter 1**, where the current English and Spanish manuscripts already link it and explain how diagrams select and represent different aspects of a system.
2. **Do not duplicate the full diagram in Chapter 4 by default.** Chapter 1 already uses the water-network example to introduce boundaries, actors, resources, system capability, dependencies, constraints, interfaces and relationships.
3. Chapter 4 may cross-reference TV-DIA-002 when analysing interfaces and dependencies, but should use a new focused view or a textual worked analysis only if the editorial owner decides that a distinct teaching need cannot be met by the Chapter 1 figure.
4. The diagram remains **Draft — conceptual and visual review pending**. Its publication checks (rendering, accessibility, rights/licence and conceptual review) remain open. It must not be presented as a fully approved asset.
5. The diagram cannot support claims about social/institutional relationships or capability complementarity: those concepts are not explicitly represented in its current node/edge model.

## 5. Chapter 1 / Chapter 4 boundary — duplication control

Chapter 1 already contains a substantial introductory treatment of:
- system boundaries and relevant interfaces;
- system capability and its relation to competence, resources and effective availability;
- resources and their distinction from capabilities;
- dependency versus generic relationship;
- dependency versus constraint;
- actors, roles, authorisation and operational contributions;
- coordination and integration of contributions;
- the water-network example and TV-DIA-002.

Accordingly, Chapter 4 should not re-teach those introductory definitions. Its added value should be to examine **how conditions and dependencies affect the admissibility of a specified candidate transformation**, how different conditions combine or conflict, and how the analysis changes when conditions change.

Suggested division:
- **Chapter 1:** introduce system thinking vocabulary and show that system behaviour depends on configuration, actors, resources, boundaries and relationships.
- **Chapter 4:** apply those distinctions analytically to candidate transformations: necessary/enabling/limiting conditions; dependencies; information/data conditions; organisational arrangements; interfaces; constraints; qualified complementarity; reassessment under changed conditions.
- **Chapter 5:** analyse sequences, reachability and trajectories; do not anticipate those claims in Chapter 4.

This is an editorial boundary recommendation consistent with the approved TOC purpose; it does not change the TOC.

## 6. Content Model compliance implications

The Content Model v0.1 requires every substantive chapter in both languages to include:
1. explicit learning objectives at the beginning;
2. at least one chapter-end application exercise (reflection questions alone do not satisfy this);
3. closing synthesis and reflection/application questions;
4. terminology traceability using existing term IDs, paired glossary files and Content Registry links.

It also requires references to identify precise pages or sections where possible, diagrams to retain stable IDs and editable sources, and the two language versions to maintain equivalent scope and qualifications.

For Chapter 4 this means:
- the future exercise must ask the reader to analyse a candidate transformation and its conditions/dependencies/constraints, not merely identify components in a water-network diagram;
- any use of the water-network case must be labelled illustrative, not empirical;
- the Spanish and English versions must reuse the same term IDs and preserve the same epistemic qualifications;
- TV-DIA-002 must not be copied into a second diverging asset.

## 7. Remaining decisions and readiness

**Verified and reusable**
- NASA exact printed-page locators for stakeholder expectations, requirements and interface management.
- INCOSE section-level table-of-contents locators.
- Existing bilingual glossary IDs for capability, dependency and constraint and their related distinctions.
- TV-DIA-002's actual content, limitations and existing Chapter 1 use.

**Still open**
- Full-text consultation of INCOSE sections for detailed claims; publisher TOC only was accessible.
- Whether to develop a new focused Chapter 4 figure or use a cross-reference to TV-DIA-002.
- Final editorial approval of the Chapter 1/Chapter 4 boundary and a chapter-end exercise.
- Final review/approval of the draft glossary terms and TV-DIA-002 visual asset.

**Readiness:** the reference-location and reuse audit is complete, but Chapter 4 remains **PARTIAL SOURCE COVERAGE — NOT READY FOR DRAFTING** until the author approves the scope and the remaining asset/editorial decisions are resolved.

No manuscript, TOC, Master Architecture, Core, scientific record, glossary entry, terminology definition or diagram source has been modified by this verification record.


## 8. Author approval — Chapter 1 / Chapter 4 boundary

**Decision: APPROVED — 2026-12-01.**

The author approved the proposed editorial boundary without changing the Detailed TOC:

- Chapter 1 introduces the system vocabulary and the water-network example.
- Chapter 4 deepens the analysis by examining how conditions, dependencies, constraints and their combinations affect a specified candidate transformation in a defined context.
- Chapter 4 does not repeat introductory definitions or duplicate TV-DIA-002; it may cross-reference Chapter 1.
- The analysis distinguishes accessible, not accessible under specified conditions, and not identified with available information.
- Interactions and changes in conditions may be examined, but no universal causal rule is presumed.
- Sequence, reachability and trajectory analysis remains for Chapter 5.
- The chapter-end exercise must apply the analysis to a candidate transformation, rather than repeat component identification.

The detailed section-level implications are recorded in §11 of `TV_CH_04_SECTION_SOURCE_MAP_v0.1.md`.

This approval resolves the previously pending author decision on the Chapter 1/Chapter 4 boundary. It does not itself close source coverage, approve the draft glossary or diagram, or authorise chapter drafting.


## 9. Author approval — Chapter 4 application exercise

**Decision: APPROVED — 2026-12-01.**

The author approved the chapter-end application exercise design:

- A fictional remote-inspection case involving a specified pipeline segment.
- The reader assesses the candidate transformation and its conditions, dependencies, information, actors, interfaces, constraints and capability combinations.
- The reader compares an alternative configuration and justifies one of three assessment outcomes: accessibility identified, predicate not satisfied under specified conditions, or accessibility not identified.
- The exercise output is a reasoned assessment sheet with assumptions, evidence and limitations.
- The exercise does not require sequence construction, reachability analysis, trajectory prediction/realisation or proof of Value.
- The case is illustrative, not industrial evidence, and the exercise is not a validated TGCV procedure or a substitute for VALUE.

**Asset decision:** no new diagram is required or approved. Use a structured worksheet and, if useful, a simple conditions table. Do not duplicate TV-DIA-002.

The design must be implemented in both language versions with equivalent scope, assessment categories, epistemic qualifications and terminology IDs.

### Reconciled remaining items

- The previously pending author approval of the Chapter 1/Chapter 4 boundary is resolved by §8.
- The previously pending author approval of the chapter-end exercise is resolved by this decision.
- The option to create a new focused Chapter 4 figure is closed: no new diagram is required for the approved exercise; TV-DIA-002 remains associated with Chapter 1.
- Full-text consultation of the cited INCOSE sections remains unavailable. The Chapter 4 claims must therefore continue to rely only on source content actually inspected; INCOSE may be cited only for the verified section headings/locator context, not detailed propositions.
- Draft glossary entries and TV-DIA-002 remain subject to their own review and approval. The existing glossary IDs may be used as editorial working definitions, but must not be described as finally approved.
- The detailed section source map now contains approved coverage for §§4.1–4.9 and the approved exercise design. This does not, by itself, close all source/asset readiness checks or authorise chapter drafting.

**Updated readiness:** the previously open author decisions on chapter boundary and exercise design are resolved. Chapter 4 is structurally specified and its section-level source map is approved; final drafting readiness remains conditional on the separate terminology/asset review and continued observance of the documented source limitations.


## 10. Author-approved terminology reconciliation — Chapter 4

**Decision: APPROVED AND PERSISTED — 2026-12-01.**

The author approved the Chapter 4 terminology policy: reuse existing preferred terms and stable IDs; do not introduce new canonical glossary concepts for the analytical distinctions in §§4.1–4.8; retain the current epistemic classification as analytical definitions; and distinguish author approval of a definition from scientific validation and publication status.

### Reviewed term set

The Chapter 4 working set reuses the following existing bilingual IDs:

- TV-TERM-007 — system capability / capacidad del sistema.
- TV-TERM-008 — dependency / dependencia.
- TV-TERM-012 — constraint / restricción.
- TV-TERM-013 — bottleneck / cuello de botella.
- TV-TERM-014 — requirement / requisito.
- TV-TERM-015 — performance objective / objetivo de rendimiento.
- TV-TERM-016 — preference / preferencia.
- TV-TERM-023 — candidate transformation / transformación candidata.
- TV-TERM-024 — accessible transformation / transformación accesible.

The author-approved definitions for TV-TERM-007, 008 and 012–016 are reused without changing their meaning. Their preferred terms remain unchanged. The synonym review remains pending and is not a blocker for using the preferred terms.

### Approved definition adjustments

**TV-TERM-013 — Bottleneck / Cuello de botella**

The bilingual definition has been broadened beyond system performance alone. It now covers a significant limitation of system performance, operational capacity or flow relative to a specified transformation or objective under defined conditions. The distinction remains explicit: not every constraint is a bottleneck, and low performance of an isolated element is not sufficient without examining its effect on the whole.

**TV-TERM-023 — Candidate transformation / Transformación candidata**

The Spanish and English glossary entries have been aligned with the complete central terminology definition: a sufficiently concrete description of a possible system change, formulated as an object of analysis to determine feasibility or accessibility. Candidate status does not demonstrate that the system can perform it or that it is available for realisation.

**TV-TERM-024 — Accessible transformation / Transformación accesible**

The Spanish and English glossary entries have been aligned with the complete central terminology definition. The definition explicitly includes the specified system state, contextual conditions, constraints, resources and operating conditions; satisfaction of an explicit accessibility criterion; and availability for realisation. Accessibility remains independent of selection, planning, attempt, execution and subsequent outcomes.

### Persistence and status boundaries

- Both language versions of glossary entries TV-TERM-013, 023 and 024 were updated and re-read after persistence.
- Central terminology definitions for TV-TERM-013, 023 and 024 were reconciled.
- The definition review status for TV-TERM-023 and TV-TERM-024 is now `author_approved`; TV-TERM-013 already carried that status.
- The glossary content `status: draft` is deliberately preserved. Author approval of a definition does not approve the glossary page for publication.
- `accepted_synonyms.review_status: pending` remains unchanged. Synonym review is a separate activity.
- No new term IDs were created, and no scientific Core or VALUE methodology definitions were changed.
- The terms remain analytical definitions; this editorial decision does not constitute scientific validation.

**Chapter 4 terminology disposition:** the nine-term working set is approved for consistent use in the planned Chapter 4 manuscript, subject to the source qualifications already recorded. Final chapter drafting, bilingual manuscript review and publication readiness remain separate gates.


## 11. Final cross-check and bounded drafting authorisation

**Decision: APPROVED — 2026-12-01.**

The author approved the final cross-check correction and the readiness disposition for controlled drafting.

### Content Registry correction

The Chapter 4 reference list in `content-registry.yml` has been corrected to include exactly:

- `TV-REF-008` — INCOSE Systems Engineering Handbook, 5th edition.
- `TV-REF-009` — NASA Systems Engineering Handbook.
- `TV-REF-010` — ISO/IEC 25012:2008.
- `TV-REF-011` — Hillman et al. (2009).
- `TV-REF-012` — Ennen & Richter (2010).
- `TV-REF-013` — Barringer & Harrison (2000).

`TV-REF-007` (Meadows) has been removed from the Chapter 4 reference association. It remains available elsewhere in the book registry and is not deleted from the bibliography. The six retained references exist in the source register; their use remains subject to the scope and access qualifications documented above and in the section source map.

The nine approved working glossary IDs remain associated with Chapter 4: `TV-TERM-007`, `008`, `012`, `013`, `014`, `015`, `016`, `023` and `024`. No orphaned term IDs were identified in this set.

### Readiness decision

**Chapter 4 is BOUNDED DRAFTING READY.** Controlled drafting of the Spanish and English manuscripts may begin, subject to all of the following:

1. Preserve the section-level claim/source classifications and the explicit limits of each source.
2. Do not attribute detailed propositions to INCOSE sections whose full text has not been inspected; use only the verified section headings as navigation/context.
3. Keep ISO/IEC 25012 within its data-quality scope; do not present it as a general theory of knowledge.
4. Keep organisational/inter-organisational sources within their respective domains; do not generalise them into universal theories of social relations or complementarity.
5. Keep the causal contribution of changes in accessibility to Reach, Trajectories, Outcome and Value open; do not present the chain as an established causal law.
6. Maintain equivalent scope, examples, qualifications, terminology IDs and exercise outcomes in Spanish and English.
7. Do not duplicate TV-DIA-002 or imply that its visual/publication review is complete.

The glossary pages and TV-DIA-002 retain their own draft/review states. Those are publication and asset-review gates, not blockers to controlled chapter drafting, provided the working definitions and diagram limitations above are respected.

The chapter manuscripts do not yet exist and remain uncreated. This decision authorises their controlled drafting; it does not approve their content, final glossary publication, visual-asset publication or book publication.

This final disposition supersedes earlier statements in this record that Chapter 4 was not ready for drafting. The earlier author approvals and source limitations remain in force.

**Registry disposition:** `source_readiness: bounded_drafting_ready`; manuscript language statuses remain `draft` / `draft`.

## 12. Current manuscript integration disposition — 2026-12-07

Both language manuscripts now contain Sections 4.1–4.9 and the application exercise. The current Chapter 4 reference association is TV-REF-009 through TV-REF-016, matching the manuscript reference lists. TV-REF-008 remains background only, not a cited Chapter 4 source. TV-REF-014 and TV-REF-015 are included in the manuscript references; TV-REF-016 (Fox and Long, 2003, DOI 10.1613/jair.1129) supports only the bounded PDDL2.1 formal illustration in Section 4.6. Both consolidated bibliographies contain the corresponding entry. The nine working glossary IDs remain unchanged. The source map v0.2 records the implemented exercise and updated source association.

The historical drafting authorisation and source limitations remain applicable; they do not imply scientific validation or publication approval. Glossary and diagram publication gates remain separate. Manuscript registry statuses are approved for both languages following final technical consistency verification. No Core amendment or Chapter 5 drafting is authorised by this record.

## Editorial and technical closure — 2026-12-07

Owner authorised closure of Chapter 4. Both v0.3 manuscripts are approved; Sections 4.1–4.9 and the application exercise have been reviewed in both languages. Final checks resolved all 19 distinct link destinations per language, including nine glossary entries and eight bibliography anchors (TV-REF-009–016). Reference registry and content registry reconciled; duplicate PDDL citation removed and verified. Manuscript approval commits: ES `2148c41d8d2edf4a42c6ef8a03458ddcfd6b2fc2`, EN `bbbf4e04c81de8ec1c31db7d5da7ad7d1bf9524e`. Earlier pending dispositions are superseded. Source limitations and separate glossary/asset publication gates remain in force. No scientific validation, publication or Chapter 5 drafting is authorised.

## Focused scientific consistency recheck — 2026-12-08

Both approved v0.3 manuscripts were retrieved from the editorial branch (ES blob `b020b45d6fdf638869944bcd72788149823e2c88`; EN blob `d8c56ae7446a812938b396fe2c142d3155445fa7`) and checked against the current Evidence-to-Claim Matrix v1.51 on main (`00_GOVERNANCE/EVIDENCE_TO_CLAIM_MATRIX_CURRENT.md`, blob `a81b1486378f55b83731665808d87ea9aef7b465`). The focused review of accessibility, causal attribution, trajectories and value, including §§4.6–4.9 and the exercise, found no obsolete claim requiring manuscript changes. Statements that accessibility or temporal comparison alone do not establish causal value contribution remain consistent with bounded empirical trajectory support and bounded synthetic causal value support; neither general nor empirical value causality or predictive validity is established. The PDDL example remains a bounded formal analogy. No new evidence insertion is necessary for the chapter's conceptual scope. Both manuscripts remain unchanged and closed; publication remains unauthorised. This is a focused consistency check, not a new full editorial review or scientific validation.
