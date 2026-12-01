# Chapter 4 — Source, Glossary and Diagram Verification

**Record ID:** TV-CH-04-ASSET-VERIFICATION-001  
**Version:** 0.1  
**Date:** 2026-12-01  
**Branch:** `strategy/transformational-value-learning`  
**Status:** VERIFICATION COMPLETED — EDITORIAL OWNER REVIEW REQUIRED  
**Related records:** `TV_CH_04_SECTION_SOURCE_MAP_v0.1.md`; `TV_CH_04_SOURCE_GAP_RESEARCH_v0.1.md`  
**Authority:** Detailed TOC, Learning Master Architecture and Content Model v0.1 on the editorial branch; external sources are disciplinary references only.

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
