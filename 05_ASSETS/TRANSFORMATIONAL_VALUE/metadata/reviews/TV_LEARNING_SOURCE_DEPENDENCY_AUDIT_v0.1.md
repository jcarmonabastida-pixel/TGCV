# TRANSFORMATIONAL VALUE — Source Dependency and Content-Gap Audit

**Record ID:** TV-LEARNING-SOURCE-AUDIT-001  
**Version:** 0.1  
**Date:** 2026-12-01  
**Branch:** `strategy/transformational-value-learning`  
**Baseline:** Learning Master Architecture v2.0; Detailed TOC v1.2; Content Model & Editorial Workflow v0.12  
**Status:** PRELIMINARY INVENTORY COMPLETED — DEPENDENCY RECONCILIATION OPEN

## 1. Purpose and boundaries

This audit begins the post-SR-01–SR-10 dependency and content-gap review. It inventories the content and source assets currently present on the editorial branch, identifies dependencies and discrepancies that must be reconciled, and distinguishes existing material from genuinely absent book content.

This is an inventory and editorial planning record. It does not approve or freeze the detailed contents, authorise new chapter drafting, approve manuscripts for publication, change TGCV scientific status, or validate VALUE. No canonical manuscript, VALUE methodology source, metadata registry or scientific asset was modified to produce this audit.

## 2. Governing constraints

The review follows these rules:

- GitHub on the editorial branch is the canonical source for this work; chat text is not a source of truth.
- The ten approved structural decisions SR-01–SR-10 govern reconciliation.
- Spanish and English are independently authored originals with equivalent conceptual scope; one language is not treated as the source translation of the other.
- Editorial status and epistemic status remain separate.
- Planned chapters must not be represented as drafted or complete. Do not create empty placeholder chapter files; planned content may be tracked in metadata until substantive drafting begins.
- Reuse compatible source assets and preserve their provenance. Do not silently relocate, duplicate, rewrite or promote assets from other repository areas.
- The existing Chapter 3 evidence in §3.8 and its linked research notes must be preserved as substantive evidence content, not reduced to decorative references.
- The clinic case is fictional and cannot be presented as empirical evidence or proof of VALUE effectiveness.
- The PoC preview remains closed for this review; no production implementation or publication is authorised.

## 3. Current content inventory

### 3.1 Core book manuscripts

The Detailed TOC proposes 22 chapters across three parts:

- Part I — Understanding Transformation: Chapters 1–6.
- Part II — Designing Value: Chapters 7–17.
- Part III — Evolving Value: Chapters 18–22.

The current `book/` tree contains only three substantive chapter pairs:

| Content ID | Chapter | Spanish / English status | Review evidence | Current disposition |
|---|---|---|---|---|
| TV-CH-01 | Thinking in Systems | Draft / Draft; manuscript v1.17 / v1.17 | Paired conceptual review recorded; no blocking issue in that pass | Existing draft; not approved or published |
| TV-CH-02 | Transformation as a System Capability | Draft / Draft; manuscript v0.3 / v0.3 | Conceptual decisions integrated; traceability refreshed | Existing draft; not approved or published |
| TV-CH-03 | The Space of Accessible Transformations | Draft / Draft; manuscript v0.23 / v1.5 | Paired review of §§3.1–3.10; structural reconciliation recorded | Existing draft; not approved or published |

The only current paired back-matter item found is TV-BM-06, references and further reading. No substantive manuscript files for Chapters 4–22 were found in the current `05_ASSETS/TRANSFORMATIONAL_VALUE/book/` tree. This is a content-development gap, not a reason to create empty placeholders.

### 3.2 Part I supporting assets

| Asset family | Inventory found | Assessment |
|---|---|---|
| Glossary | 24 paired Spanish/English term IDs, TV-TERM-001–024 | Useful existing foundation; entries remain draft and require controlled review/registry consistency |
| Diagrams | TV-DIA-001 and TV-DIA-002, with Spanish/English source files | Two reusable paired diagram assets exist; reuse by stable ID |
| Central references | `references/references.yml` and paired TV-BM-06 pages | Central reference infrastructure exists; claim-level support and bibliographic checks remain applicable |
| Research notes | Two registered bilingual learning resources (TV-LR-001 and TV-LR-002) | Relevant to Chapter 3; both are bounded research/evidence notes and remain draft |
| Chapter review records | Conceptual reviews for Chapters 1–3, Chapter 3 structural reconciliation, and a combined review-routing record | Useful history; do not treat a review record as manuscript approval |

Chapter 3 explicitly contains bounded evidence discussion in §3.8 and links to the research notes. Its review record confirms that the evidence qualifications and limits in §§3.8–3.9 were retained. This material is part of the current content baseline and must survive subsequent structural reconciliation.

One additional English research-note file is present beside the registered TV-LR-001 English counterpart: `observing-transformation-space-reconfiguration-across-two-domains.md`. It is not listed as a separate content-registry item. Its relationship to the registered counterpart must be checked before either file is changed, removed or treated as canonical. No deletion or consolidation is authorised by this audit.

### 3.3 VALUE methodology and worked-case sources

The following substantive sources are present under `05_ASSETS/Business_Translation/`, rather than in the book's current content tree:

| Source | Current recorded status / role | Dependency |
|---|---|---|
| `VALUE_METHODOLOGY_LIFECYCLE_001.md` v0.4 | VALUE methodology architecture in evolution | Primary source for lifecycle, gates, VSM, A1–A8, CCV/IVS and boundaries |
| `VALUE_ARTIFACT_MASTER_SPECS_v0.1.md` | Working A1–A8 specifications; not empirical validation | Operational detail for artefacts and traceability |
| `VALUE_FICTIONAL_CASE_CLINIC_001_v1.1.md` | Consolidated fictional case for documentary review | Main source for the transversal worked case under SR-09 |
| `VALUE_STANDARD_A1_A8_COHERENCE_REVIEW_CLINIC_001_v0.1.md` and related reviews | Documentary coherence and correction history | Explains A1–A8 lessons and limits |
| `VALUE_A6_A7_A8_DECISION_EXECUTION_LEARNING_REVIEW_CLINIC_001_v0.1.md` | Clarifies selection, authorisation, hypothetical plan and non-observed outcomes | Protects DECIDE→ACT→LEARN distinctions |
| `VALUE_DISCOVERY_SPRINT_v0.1.md` | Pilot service design; pending real-case testing | Potential supplementary Learning resource, not a substitute for the VALUE lifecycle |

The clinic case v1.1 contains an end-to-end A1–A8 walkthrough. It explicitly labels the clinic, people, data, decisions and outcomes as fictional; execution is not authorised or claimed to have occurred; and the numerical outcomes are invented. The case is therefore a strong reusable source for the transversal teaching role approved in SR-09, but it is not evidence of method effectiveness.

The current inventory did not identify a native English counterpart for the cited VALUE lifecycle, A1–A8 specification or clinic case. This is a bilingual source-readiness gap to address during content adaptation; it must not be solved by treating a machine translation as the canonical English manuscript.

The VALUE sources remain in their existing repository location for now. Their presence under `Business_Translation/` does not by itself establish that they have been promoted into the book's canonical content model. Any future inclusion needs an explicit content identity, provenance, language-pair plan and editorial status.

## 4. Dependency crosswalk against the approved structure

| Planned content | Required source/dependency | Current coverage | Reconciliation finding |
|---|---|---|---|
| Chapters 1–3 | Systems foundations, transformation concepts, TGCV Core/research sources, references and glossary | Draft pairs and review records exist | Continue from current drafts; preserve their review history and exact claim boundaries |
| Chapters 4–6 | Conditions/relations/constraints; trajectories; transformation/value distinction; TGCV concepts and evidence | TOC defines the intended progression; no chapter manuscripts found | Exact source-to-section mapping still required before drafting |
| Chapters 7–8 | Value construction concepts and VALUE identity/architecture | VALUE lifecycle and identity architecture exist outside book tree | Reconcile definitions, terms and claim boundaries; do not conflate TGCV and VALUE |
| Chapters 9–12 | ALIGN, SENSE, CONNECT/VSM, DESIGN | VALUE lifecycle, VSM architecture, A1–A4 specifications and clinic case exist | Strong source coverage; map each chapter section to the current canonical methodology and case artefacts |
| Chapter 13 | Evidence across the VALUE lifecycle | A5 specification, methodology and case evidence record exist | Retain as cross-cutting integration, not as an additional VALUE phase; explain that A5 is an artefact used across phases |
| Chapters 14–16 | DECIDE, ACT, LEARN | Lifecycle, A6–A8 specifications and clinic review records exist | Preserve explicit decision/authorisation/execution states and distinguish simulated from observed results |
| Chapter 17 | CCV and IVS | Lifecycle v0.4 contains both, with IVS outside the mandatory flow | Preserve the distinction and exploratory status of IVS; VALUE does not require IVS calculation |
| Chapters 18–20 | Evaluation, governance principles, collective/organisational learning | Lifecycle and architecture contain related principles; further source mapping needed | Reconcile against SR-07; keep the book principles-led rather than an exhaustive governance manual |
| Chapters 21–22 | ValueLabOS, adoption, community and possible standardisation | Identity and methodology sources exist | Present capabilities and adoption as proposed/future unless independently demonstrated; no existing formal community or standard may be implied |
| Learning beyond the book | Tutorials, exercises, research notes, workshops, courses and other learning experiences | Content Model provides a separate learning-resources area; two research notes currently registered | The broader Learning environment is an approved direction; workshops/courses are future possibilities, not current inventory |

## 5. Structural and metadata issues to reconcile

1. **Content registry coverage:** the current registry includes TV-CH-01–03, TV-BM-06, glossary terms, two diagrams and two registered learning resources. It now registers the clinic case as TV-CASE-001 with both language versions in planned status and the original source path recorded; planned Chapters 4–22 remain unregistered as content units. Planned chapters should not be given empty files; a controlled registry/navigation plan may be appropriate after the chapter structure is stabilised.
2. **Clinic case identity and language pairing:** SR-09 establishes the case as a complete transversal worked case, and the owner has approved TV-CASE-001 as its single content identity for the book and Learning. The registry records the existing Spanish source, both languages as planned, and the future English native-authoring requirement. The original source remains in Business_Translation; no copy or relocation is made.
3. **VALUE source provenance and location:** the current methodology, artefact specifications and clinic case are maintained in `Business_Translation/`. Confirm their canonical versions and intended relationship to the book before copying, moving or adapting them.
4. **Research-note duplicate/variant:** resolve the relationship between the registered TV-LR-001 English file and the additional unregistered English note without deleting or silently overwriting either.
5. **Evidence chapter placement:** Chapter 13 is a cross-cutting chapter retained by SR-05. The book must not teach it as a new lifecycle phase or imply that A5 is a standalone phase; the case already states that A5 is transversal and used especially in DESIGN and DECIDE.
6. **Part III reconciliation:** chapters on governance, organisational evolution, ValueLabOS and community must be checked against SR-07 and the current identity boundaries. Detailed operational governance belongs in a separately maintained guide where appropriate.
7. **Learning scope:** the Content Model already distinguishes supplementary Learning resources from core book chapters. It should eventually be reconciled with SR-10's broader environment, including the possibility of workshops and courses paced by adoption and programme maturity.
8. **Version/status consistency:** some older review-routing records refer to earlier versions of the TOC, architecture and workflow. The current workflow and later policy updates govern; historical records must be treated as historical evidence, not current release gates. In particular, optional specialist/community review must not be restated as a universal publication stopper where the later workflow supersedes that condition.

## 6. Confirmed non-actions

This audit does not:

- modify or approve Chapters 1–3;
- create empty chapter placeholders;
- begin drafting Chapter 4 or any other new chapter;
- move or duplicate VALUE methodology/case files;
- translate the clinic case or other VALUE source documents;
- delete the additional English research note;
- modify scientific governance, evidence status or research claims;
- reopen or extend the Learning preview PoC;
- implement Learning routes, deploy or publish the website.

## 7. Recommended next sequence

1. Complete a source-authority and version reconciliation for the VALUE lifecycle, A1–A8 specifications, clinic case and their review records.
2. Implement the approved TV-CASE-001 identity and bilingual editorial plan, preserving the original case source and its provenance.
3. Resolve the research-note duplicate/variant and validate registry consistency.
4. Build a chapter-by-chapter source crosswalk for the full 22-chapter proposal, identifying exact source assets, claim/evidence dependencies, glossary terms, diagrams, case links and missing material.
5. Reconcile Learning's broader resource model with the Content Model and metadata architecture.
6. Only after these checks, propose the stable chapter-level structure for owner approval.

**Current conclusion:** the project has a substantial and reusable foundation for Chapters 1–3 and for the VALUE lifecycle and clinic case. The main gap is not absence of all source material; it is the need to reconcile existing VALUE assets, bilingual readiness, content identities and chapter-level dependencies before drafting the remaining chapters.


## 8.1 Approved clinic-case identity update

The owner approved a single canonical content identity, `TV-CASE-001`, for the clinic appointment-management case across the book and Learning. The content registry records it as `case_study`, with Spanish and English statuses both `planned`, and points to the existing Spanish source `05_ASSETS/Business_Translation/VALUE_FICTIONAL_CASE_CLINIC_001_v1.1.md`. The English version is to be authored natively when adaptation begins. The book's BM.3 entry defines the transversal case and phase-linked access; chapters will link to relevant case sections and A1–A8 artefacts rather than reproducing the complete case. Future exercises or workshops receive separate content IDs. No source file was moved, copied, translated or modified.


## 9. Chapter 4 section-level source map

The approved next operation has been completed as a working editorial record: [TV_CH_04_SECTION_SOURCE_MAP_v0.1.md](TV_CH_04_SECTION_SOURCE_MAP_v0.1.md). It maps the nine approved TOC sections to intended teaching claims, classifies each claim as conceptual definition, formal formulation, evidence, hypothesis or open question, identifies source roles and limits, and records the work still required before drafting.

The map preserves the current Core boundary: no primitive `R`, no universal relational taxonomy, and no causal inference from accessibility to trajectories or value. It reuses TV-REF-008/009 and TV-DIA-002 only within their evidenced scope. Exact handbook passages and targeted sources for social/organisational/institutional relations, information conditions and complementarity remain to be verified.

**Status:** Chapter 4 has a section-level working source map, but remains **PARTIAL SOURCE COVERAGE — NOT READY FOR DRAFTING**. No manuscript, Core, TOC, glossary, diagram or scientific record was modified.


## 10. Chapter 4 targeted source-gap research

The investigation is recorded in [TV_CH_04_SOURCE_GAP_RESEARCH_v0.1.md](TV_CH_04_SOURCE_GAP_RESEARCH_v0.1.md). Four sources have been registered as TV-REF-010–013 and added to the existing TV-BM-06 references entry.

The findings narrow, but do not eliminate, the Chapter 4 gaps: structured data quality is supported but broader knowledge conditions remain open; organizational/interorganizational arrangements are supported within scope but not a universal social/institutional taxonomy; complementarity is supported as a cautious external concept but not as a universal or TGCV-specific law.

**Status:** Chapter 4 remains **PARTIAL SOURCE COVERAGE — NOT READY FOR DRAFTING**. No manuscript, Core, TOC or glossary amendment was made.


## 11. Chapter 4 source, glossary and diagram verification

The verification record is [TV_CH_04_SOURCE_AND_ASSET_VERIFICATION_v0.1.md](TV_CH_04_SOURCE_AND_ASSET_VERIFICATION_v0.1.md).

NASA TV-REF-009 has verified printed-page locators for stakeholder expectations (§4.1.1.2.2, pp. 55–56), enabling systems and interfaces (§4.1.2, pp. 62–63), technical requirements (§4.2, pp. 63–72), requirements management (§6.2, pp. 150–155) and interface management (§6.3, pp. 156–159). The primary interface-management reference is pp. 156–159, not the previously suggested pp. 64–65.

INCOSE TV-REF-008 publisher contents confirm relevant section numbers, but full-text arguments and page numbers remain unverified. Existing glossary terms TV-TERM-007, 008 and 012–016 should be reused; their glossary entries remain draft. TV-DIA-002 is already used in Chapter 1 and remains a draft asset; Chapter 4 should cross-reference it rather than duplicate it by default.

The review also identifies substantial Chapter 1/4 content overlap. Chapter 4 must add analytical depth on conditions, dependencies, interfaces and constraints relative to candidate transformations, rather than repeat Chapter 1's introductory explanations.

**Status:** source/asset verification is complete, but Chapter 4 remains **PARTIAL SOURCE COVERAGE — NOT READY FOR DRAFTING** pending author approval of the chapter boundary and exercise/asset decisions.


## 12. Author-approved Chapter 1 / Chapter 4 boundary

**Approved 2026-12-01.** Chapter 1 introduces systems-thinking vocabulary and the initial water-network example. Chapter 4 analyses how conditions, dependencies, constraints and their combinations affect a specified candidate transformation in a defined context. It must not repeat introductory definitions or duplicate TV-DIA-002. It distinguishes accessible, not accessible under specified conditions, and not identified with available information. Chapter 5 retains sequence, reachability and trajectory analysis. The Detailed TOC remains unchanged.

The section-level implementation is in `TV_CH_04_SECTION_SOURCE_MAP_v0.1.md` §11. This approval resolves the editorial boundary dependency only; it does not close source coverage or authorise drafting.
