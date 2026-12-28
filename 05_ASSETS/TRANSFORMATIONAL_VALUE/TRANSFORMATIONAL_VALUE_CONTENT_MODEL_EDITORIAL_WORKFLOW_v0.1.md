# TRANSFORMATIONAL VALUE — Content Model & Editorial Workflow

**Identifier:** TGCV-TV-CONTENT-MODEL-001  
**Version:** 0.30  
**Date:** 2026-12-28  
**Status:** CONTENT ARCHITECTURE PROPOSAL — FOR REVIEW  
**Governing document:** `TRANSFORMATIONAL_VALUE_LEARNING_MASTER_ARCH_v0.1.md`  
**Related specification:** `TRANSFORMATIONAL_VALUE_DETAILED_TOC_v0.1.md`  
**Branch:** `strategy/transformational-value-learning`

> This specification defines a proposed repository content model and editorial workflow for the *TRANSFORMATIONAL VALUE* reference work and the future Learning section. It is an authoring and publication architecture, not a selection of website framework, a publication authorisation, a licensing decision, or a change to TGCV scientific or VALUE methodological governance.

---

## 1. Purpose

Define how the book and future Learning resources are identified, organised, authored, reviewed, connected, versioned and prepared for publication.

The content model must support:
- one coherent reference work with independently addressable pages;
- original Spanish and English authoring for every content unit;
- stable identity across language versions and revisions;
- explicit editorial and review status for each language;
- references, glossary terms, diagrams, examples and cross-links;
- evidence and epistemic-status traceability where relevant;
- future contribution through a governed Git workflow;
- publication through a documentation-oriented web experience without coupling content to one framework.

## 2. Governing principles

1. **GitHub is the canonical source.** Published pages are generated from reviewed source content; the website is not the only place where the content exists.
2. **Content is independent of presentation.** Markdown files should remain readable outside the website and must not contain framework-specific components unless a later, explicit publishing specification approves a portable convention.
3. **One content identity, two original language versions.** Spanish and English versions share a stable content ID but are authored and reviewed natively and independently.
4. **No translation-first workflow.** Machine translation may assist drafting or quality checks but cannot replace native authorship and editorial review.
5. **Equivalent scope, not literal wording.** Language versions must preserve concepts, depth, examples, references, qualifications and learning objectives while using natural expression.
6. **No false bilingual completeness.** The status of each language is tracked separately. A content unit is bilingual-complete only when both language versions meet publication criteria.
7. **Canonical definitions and sources.** Shared concepts, references and diagrams should be reused rather than copied into conflicting versions.
8. **Separate content status from epistemic status.** A page can be editorially approved while explaining an open hypothesis; publication status does not validate its claims.
9. **Preserve authority boundaries.** TGCV scientific claims follow TGCV governance. VALUE method changes follow VALUE governance. Editorial workflow cannot approve either by itself.
10. **Portable and evolvable.** Stable IDs, metadata and simple formats should survive a future publishing-framework change.

## 3. Repository layout proposal

The following is the proposed content-root layout. It should be treated as a content architecture, not yet as an implementation of Learning routes.

```text
05_ASSETS/
└── TRANSFORMATIONAL_VALUE/
    ├── TRANSFORMATIONAL_VALUE_LEARNING_MASTER_ARCH_v0.1.md
    ├── TRANSFORMATIONAL_VALUE_DETAILED_TOC_v0.1.md
    ├── TRANSFORMATIONAL_VALUE_CONTENT_MODEL_EDITORIAL_WORKFLOW_v0.1.md
    │
    ├── book/
    │   ├── es/
    │   │   ├── front-matter/
    │   │   ├── part-01-understanding-transformation/
    │   │   ├── part-02-designing-value/
    │   │   ├── part-03-evolving-value/
    │   │   └── back-matter/
    │   └── en/
    │       ├── front-matter/
    │       ├── part-01-understanding-transformation/
    │       ├── part-02-designing-value/
    │       ├── part-03-evolving-value/
    │       └── back-matter/
    │
    ├── learning-resources/
    │   ├── es/
    │   └── en/
    │
    ├── glossary/
    │   ├── es/
    │   └── en/
    │
    ├── references/
    │   └── references.yml
    │
    ├── assets/
    │   ├── diagrams/
    │   ├── images/
    │   ├── tables/
    │   └── downloads/
    │
    ├── metadata/
    │   ├── content-registry.yml
    │   ├── terminology.yml
    │   ├── navigation.yml
    │   └── editorial-policy.yml
    │
    └── governance/
        ├── CONTRIBUTING.md
        ├── REVIEW_POLICY.md
        └── CHANGELOG.md
```

### 3.1 Layout rules

- The `book/es/` and `book/en/` trees mirror each other conceptually, not necessarily through identical translated filenames.
- The same content ID links counterpart pages even if their language-specific slugs differ.
- Shared assets live once in `assets/` unless language-specific rendering or text embedded in an image makes separate versions necessary.
- Learning resources are distinct from the core book. They may include tutorials, exercises, demonstrations and curated learning paths.
- Glossary entries have paired language files and a shared term ID.
- References are maintained centrally where feasible, with stable reference IDs.
- Metadata files describe content and navigation; they must not become alternative copies of chapter prose.
- Do not create empty placeholder files for every future chapter. Register planned content in the content registry and create page files when substantive drafting begins.
- The exact folder and file naming convention can be revised after a small publishing proof of concept, without changing stable content IDs.

## 4. Stable identity and naming

### 4.1 Content IDs

Every independently addressable content unit receives a stable, language-neutral ID. IDs should not encode mutable titles or language.

Suggested patterns:

| Content type | ID pattern | Example |
|---|---|---|
| Front matter | `TV-FM-NNN` | `TV-FM-001` |
| Part overview | `TV-PN-OV` | `TV-P1-OV` |
| Chapter | `TV-CH-NN` | `TV-CH-01` |
| Section page | `TV-CH-NN-SNN` | `TV-CH-03-S02` |
| Glossary term | `TV-TERM-NNN` | `TV-TERM-014` |
| Learning resource | `TV-LR-NNN` | `TV-LR-003` |
| Back matter item | `TV-BM-NN` | `TV-BM-06` |
| Case study | `TV-CASE-NNN` | `TV-CASE-001` |
| Diagram | `TV-DIA-NNN` | `TV-DIA-006` |

IDs are permanent. If a chapter is renamed, its ID remains. If content is split or merged, record redirects or supersession relationships in the registry rather than silently reusing an old ID.

### 4.2 Filenames and slugs

- Use lowercase kebab-case filenames.
- Avoid accents and punctuation in filenames for portability; visible titles retain correct language orthography.
- Language folders provide the language context, but metadata must also declare language explicitly.
- Do not use translated title text as the only identifier.
- Keep URLs stable once published; title changes should not automatically change published routes.

Example counterpart paths:

- `book/es/part-01-understanding-transformation/ch-01-pensar-en-sistemas.md`
- `book/en/part-01-understanding-transformation/ch-01-thinking-in-systems.md`

Both declare `content_id: TV-CH-01`.

## 5. Content types and required structure

The first content model supports:
- book front matter;
- part overview;
- chapter;
- section page;
- glossary entry;
- learning resource;
- case study;
- reference record;
- `back_matter` item (including appendices and consolidated reference collections);
- diagram or other reusable asset record.

A chapter may be a single page or a parent grouping several section pages. The content registry defines its position and relationships.

### 5.1 Common Markdown page structure

A normal chapter or learning page should use:
1. YAML front matter;
2. a single H1 matching the page title;
3. a short opening that establishes purpose and context;
4. learning objectives where appropriate to the content type;
5. the explanatory content;
6. examples and diagrams where they add learning value;
7. limitations or common misunderstandings where relevant;
8. summary or key takeaways;
9. reflection/application questions where appropriate;
10. related content and references.

This is a reusable guide, not a compulsory template for every content type. The mandatory minimum for substantive book chapters is specified in §5.2.

### 5.2 Mandatory learning-design requirements for every substantive book chapter

Every substantive chapter in the book, in both Spanish and English, must include the following elements. These are minimum requirements, not optional suggestions:

1. **Learning objectives at the beginning.** State explicitly what the reader should understand, distinguish, explain or be able to do by the end of the chapter. Objectives must be specific to the chapter and aligned across the two language versions.
2. **A chapter-end application exercise.** Include at least one practical exercise that asks the reader to apply the chapter's concepts to a case, system, situation or set of information. State the task clearly and make the expected output or form of reasoning understandable. Label fictional, synthetic, anonymised or real material accurately. An exercise is not satisfied by reflection questions alone.
3. **A closing synthesis and reflection/application questions.** Summarise the essential learning and include questions that encourage the reader to test understanding, transfer concepts and reason critically. These questions complement, and do not replace, the application exercise.
4. **Terminology and glossary traceability.** Identify the chapter's canonical concepts, explain each at first meaningful use, reuse existing term IDs where applicable, and register any genuinely new or materially revised canonical definition in `metadata/terminology.yml`. Link the chapter to the corresponding paired Spanish and English glossary entries and register those links in `metadata/content-registry.yml`.

The application exercise may be concise and its format may vary with the chapter's subject. It may use a worked or fictional case, a structured analysis, a comparison, a diagramming task or another suitable activity. Do not force an artificial exercise where the chapter's content does not support one: in that exceptional case, record the rationale and obtain explicit editorial approval before the chapter can pass its learning-design gate.

For terminology, do not create a glossary entry for every technical-sounding word. Register concepts that function as canonical definitions in the book, are needed for consistent use across chapters, or preserve a distinction essential to the reader's understanding. Do not duplicate an existing concept under a new ID. The terminology register is the persistent definition log and the source of truth; chapter-local notes or review records may identify candidates, but do not replace the register.

A substantive chapter cannot pass editorial completion until these requirements have been checked in both language versions. The check must confirm equivalent learning intent and exercise difficulty, natural language-specific wording, correct glossary links, and consistency between the terminology register, glossary pages and content registry.

## 6. Metadata model

### 6.1 Required common metadata

Each published Markdown page must declare:

| Field | Required | Meaning |
|---|---|---|
| `content_id` | Yes | Stable language-neutral content identity |
| `title` | Yes | Natural title in the page language |
| `language` | Yes | `es` or `en` |
| `content_type` | Yes | Controlled content type |
| `status` | Yes | Editorial lifecycle status for this language |
| `version` | Yes | Content revision, independent of book edition |
| `created` | Yes | Initial creation date |
| `updated` | Yes | Last substantive update |
| `authors` | Yes | Native author(s) of this language version |
| `reviewers` | At review stage | Relevant reviewers |
| `summary` | Yes | Short description in the page language |
| `part` | Book pages | Part identifier |
| `chapter` | Chapter/section pages | Chapter identifier |
| `parent_id` | Where applicable | Parent content ID |
| `translation_of` | No | Must not be used to imply translation-first authorship; use `language_pair_id` instead |
| `language_pair_id` | Yes for bilingual content | Shared content ID connecting native language versions |
| `tags` | Recommended | Controlled or reviewed topics |
| `concepts` | Recommended | Glossary term IDs |
| `prerequisites` | Where relevant | IDs of prior learning content |
| `related` | Where relevant | Related content IDs |
| `references` | Where relevant | Central reference IDs |
| `epistemic_status` | Where claims require it | Claim/content status classification |
| `source_assets` | Where relevant | Authoritative source artefact paths or IDs |
| `license` | When approved | Explicit approved licence identifier; never infer one |

### 6.2 Example chapter metadata

```yaml
---
content_id: TV-CH-01
language_pair_id: TV-CH-01
title: "Pensar en sistemas"
language: es
content_type: chapter
status: draft
version: 0.1
created: 2026-11-26
updated: 2026-11-26
authors: []
reviewers: []
summary: "Fundamentos para razonar sobre sistemas, sus límites y su contexto."
part: TV-P1
chapter: TV-CH-01
parent_id: TV-P1-OV
tags:
  - systems-thinking
  - systems-engineering
concepts: []
prerequisites: []
related: []
references: []
epistemic_status:
  - established_external_knowledge
source_assets: []
license: null
---
```

English counterpart uses the same content and pair IDs, `language: en`, an original English title and summary, its own editorial status, authors, reviewers and revision.

### 6.3 Metadata validation

Before publication, automated checks should validate:
- required fields and allowed values;
- unique content IDs in the registry;
- counterpart language records for content marked bilingual;
- valid references to existing content IDs;
- valid glossary and reference IDs;
- allowed status transitions;
- absence of duplicate routes;
- no broken local asset paths.

Automation should report missing or inconsistent metadata; it must not automatically approve content.

## 7. Language pairing and bilingual completeness

### 7.1 Pairing rules

- Spanish and English pages share `content_id` and `language_pair_id`.
- Each page is an original authored text in its declared language.
- Pairing does not require identical paragraph counts, sentence order or literal phrasing.
- Both versions must have equivalent conceptual coverage, learning objectives, examples, references, qualifications and depth.
- If one version changes substantively, the counterpart must be flagged for equivalence review.
- A content unit is bilingual-complete only when both versions are approved and publishable.
- If staged publication is chosen, the site must clearly indicate which language is available; it must not silently route readers to an incomplete counterpart.

### 7.2 Language status

Track editorial status separately for each language:

- `planned`
- `draft`
- `editorial_review`
- `subject_review`
- `cross_language_review`
- `approved`
- `published`
- `needs_revision`
- `retired`

Not every page requires every review stage. The applicable route depends on content type and claim category. The status field records the current state; review history and decisions should be traceable in GitHub discussions/PRs or the approved editorial record.

### 7.3 Cross-language review checklist

- Are all concepts present in both versions?
- Are the claims and evidence qualifications equivalent?
- Are examples and numerical values consistent?
- Are references and links equivalent or appropriately localised?
- Is terminology consistent with the shared terminology register?
- Are proper names and approved labels preserved exactly?
- Does each version read naturally to a proficient reader of that language?
- Are diagrams, captions, alt text and navigation labels available in both languages where required?

## 8. Shared terminology and glossary

The terminology register is the control point for preferred terms and their language equivalents.

Each term record should contain:
- stable term ID;
- canonical concept name;
- Spanish preferred term;
- English preferred term;
- definition in Spanish;
- definition in English;
- accepted synonyms;
- terms to avoid or distinctions to preserve;
- first-use explanation guidance;
- related term IDs;
- source and review status.

The glossary pages themselves are paired Spanish and English content units. Definitions should be authored natively and then checked for conceptual equivalence.

For each chapter, terminology work must follow a persistent sequence:
1. identify candidate canonical concepts during drafting and review;
2. check whether each concept already has a term ID and reuse it where appropriate;
3. record each accepted new or materially revised definition in this register, including native Spanish and English definitions, first-use guidance, related terms, source and review status;
4. create or update the paired glossary pages and their entries in the content registry;
5. link the chapter to those term IDs in its front matter and content-registry record;
6. verify that the chapter's first-use explanation, register definition and glossary entry agree conceptually.

The terminology register is the definition log. Do not maintain a separate informal list as the only record, and do not treat a term as glossary-ready merely because it appears in chapter prose.

The register must explicitly preserve distinctions such as:
- transformation versus change, action or outcome;
- candidate transformation versus accessible transformation;
- accessibility versus execution or adoption;
- transformation versus value;
- Value Construction versus VCF, VSM and Value Architecture;
- CCV as a capability concept versus IVS as an exploratory measurement proposal;
- VALUE as a framework versus ValueLabOS as a proposed supporting ecosystem.

Do not create a new canonical term merely to avoid explaining an existing one.

## 9. References and source traceability

### 9.1 Central reference records

Use stable reference IDs, for example `REF-0001`. Each record should include, where applicable:
- authors or responsible organisation;
- title;
- publication or release date;
- publisher / venue;
- DOI or stable URL;
- source type;
- access date for web resources;
- relevant pages or sections;
- language;
- notes on relevance and limitations.

### 9.2 Claim traceability

For substantive claims, especially TGCV scientific statements and empirical results:
- identify the authoritative source asset or publication;
- link to the precise evidence or section where possible;
- state the scope and limitations;
- distinguish an external source from a TGCV result or VALUE proposal;
- avoid treating an editorial reference list as proof of a claim.

A future claim register may be warranted if the book contains many scientific claims. Do not duplicate the TGCV Evidence→Claim Matrix; reference it and follow its governance.

### 9.3 Reference rendering

The publishing system may format references differently by language, but reference identity and bibliographic facts should be maintained once in the central registry where possible.

### 9.1 Reusable bilingual research detail sheets and publication mapping

Under DEC-PUB-ORG-001, assign a stable evidence identity independent of chapter, with one ES and one EN editorial sheet. Each sheet records purpose, context, method, results, scope and limitations, original scientific source and revision; label summaries as editorial, not full translations or scientific authority. Chapter references resolve to the matching language. Reuse across Learning, Research and Experiment; do not duplicate sheets by chapter. Existing Chapter 6 grouped sheets are provisional and must be mapped to the shared catalogue before production.

The publication manifest maps evidence ID and language to authorised destination, source revision, digest where applicable, rights, status and link validation. Production links use stable organisational URLs; selected originals may be hosted in authorised scientific repositories. Restricted originals remain in custody. Validate bilingual parity, traceability, access and absence of obligatory personal-account dependencies. See [Web Development Master Plan](https://github.com/jcarmonabastida-pixel/TGCV/blob/strategy/tgcv-web-master/06_WEB/development/TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md#21-arquitectura-de-publicación-organizativa-y-selectiva). No full repository clone, transfer or deployment authorised.

## 10. Diagrams, images and reusable assets

- Every substantive diagram should have a stable asset ID, source/editable file where available, version, title, description, owner and source provenance.
- Text embedded in an image must be language-neutral or supplied as paired language variants.
- Captions, explanatory notes and alternative text must be authored in Spanish and English.
- A diagram that communicates different claims in each language is not a valid language variant.
- Prefer editable source formats and accessible text/diagram descriptions.
- Do not use a screenshot as the only source of a model that should be maintained.
- Reuse shared diagrams by ID; do not copy diverging versions into chapter folders.
- Licence and third-party rights must be checked before publication.

## 11. Editorial workflow

### 11.1 Workflow overview

`Planned → Draft → Editorial review → Subject review (when required) → Cross-language review → Approved → Published`

A page may return to `needs_revision` at any review stage. Publication is a separate release action; approval alone does not publish it automatically.

#### Mandatory holistic reread of the first complete chapter draft

Owner decision 2026-12-09; applies to every chapter at its first complete paired ES/EN draft, including Chapter 6. This is a separate required editorial gate before final chapter approval, in addition to section-by-section review. Read each entire manuscript continuously from the reader's perspective, then compare the pair against the approved chapter design, learning objectives, source map and book-level editorial expectations. Do not equate section presence or prior section approval with chapter completeness.

Assess and actively improve:
- Completeness and depth: every approved objective, concept, distinction, argument and planned learning component is developed sufficiently, not merely mentioned. Explain why distinctions matter, relevant assumptions, consequences and limits.
- Enriched self-contained character: supply the context, reasoning, explanations, examples, analogies, illustrations or tables needed for understanding, without forcing the reader to consult internal TGCV records or external sources to fill essential gaps. Respect stated prerequisites; link earlier canonical definitions and glossary entries instead of unnecessarily repeating them. Introduce examples before referring to them.
- Didactic and narrative coherence: progression, transitions, balance of abstraction and application, integration of figures and captions, exercises, answer guidance and synthesis where specified; avoid abrupt jumps, fragmented exposition, unnecessary repetition or padding.
- Editorial quality: precise, clear, natural, readable prose in each language, adequate depth for the intended audience, consistent terminology and notation, accessible illustrations and meaningful references. Enrichment is driven by learning needs, not a length quota.
- Scientific and bibliographic integrity: trace claims to authorised sources, preserve epistemic qualifications, distinguish illustrative examples from evidence, and avoid unsupported causal, predictive or normative claims. Essential explanation belongs in the chapter; references support verification and further reading.
- Bilingual and book-wide coherence: equivalent scope, depth, examples, qualifications and pedagogical quality in native ES/EN; respect preceding chapters and prepare subsequent ones. Maintain deferred-content registers and avoid silently expanding approved scope.

Operational sequence: retrieve the complete committed paired drafts and approved design; perform whole-chapter reread; record findings with locations, rationale, proposed treatment and parity implications; resolve substantive conceptual/scope decisions explicitly; implement necessary corrections and enrichment in both canonical manuscripts; re-read the revised whole chapters and verify committed files; record residual limitations and gate verdict. The review report alone is not completion. Exit requires documented coverage of the approved design, sufficient self-contained explanatory depth and editorial quality, resolved material findings, verified bilingual integration, and explicit final chapter approval through the existing workflow. Asset, link, scientific and other required technical checks remain applicable. No automatic reopening of closed chapters or publication authorisation.

#### Chapter-level conceptual review and correction cycle

For substantive book chapters, editorial review must include a distinct conceptual review before corrections are integrated into the canonical manuscripts. This cycle applies independently to the Spanish and English originals while treating them as a paired content unit.

1. **Review the chapter section by section.** Examine the corresponding Spanish and English passages for conceptual accuracy, definitions, reasoning, scope, assumptions, examples, omissions, internal consistency and alignment with authoritative source material.
2. **Record findings in a persistent review record.** Give the review a stable identifier and record, at minimum, the section/content location, issue or question, rationale, proposed treatment, language-parity implications, relevant sources and resolution status. The review record is a decision and traceability artefact; it is not a substitute for either manuscript.
3. **Separate findings from decisions.** Distinguish confirmed corrections from editorial suggestions, unresolved conceptual choices, source-verification needs and matters requiring subject-matter authority. Do not silently resolve substantive ambiguity by assumption.
4. **Resolve open decisions before editing.** Where a finding depends on a choice of scope, definition, model or interpretation, obtain an explicit decision from the responsible owner or reviewer and record it.
5. **Integrate accepted corrections into both original manuscripts.** Apply the agreed conceptual changes to the relevant Spanish and English texts, composing each naturally in its own language. Do not create the English text by translating the Spanish text, or vice versa.
6. **Verify the integration.** Re-read the modified passages in both manuscripts, confirm that every accepted finding has been addressed, and check conceptual equivalence, examples, qualifications, references and terminology across languages. Record any intentionally different expression and any deferred item.
7. **Verify repository persistence.** Re-fetch or otherwise inspect the committed files after changes. A review record marked resolved does not prove that the manuscript was updated; manuscript changes are not complete until the canonical files have been verified.
8. **Continue the editorial workflow.** Only after this cycle is complete for the chapter should it proceed to the remaining applicable editorial, subject-matter and cross-language review gates. Do not treat completion of one section's review as completion of the whole chapter.

The cycle may be iterative: a later section can reveal a dependency that requires revisiting an earlier finding. Preserve the review history and record superseded decisions rather than erasing their rationale.

**Status distinction:** reviewed means findings have been recorded; decided means the relevant choices have been resolved; integrated means accepted corrections have been applied to the canonical manuscript(s); verified means the committed manuscript(s) have been re-read and checked. These states must not be conflated. The chapter remains in draft/review until its applicable gates are satisfied.


### 11.2 Drafting

1. Confirm the page ID, purpose, audience, prerequisites and source dependencies.
2. Confirm that the chapter-level structure has been approved sufficiently to support drafting.
3. Draft the Spanish and English versions as original texts. They may be developed in parallel or in either order, but neither is treated as the source translation of the other.
4. Add metadata, references, glossary links and asset references.
5. Label examples and claims accurately.
6. Record unresolved questions rather than filling gaps by assumption.

### 11.3 Editorial review

#### Chapter-level conceptual review and correction cycle

For substantive book chapters, editorial review must include a distinct conceptual review before corrections are integrated into the canonical manuscripts. This cycle applies independently to the Spanish and English originals while treating them as a paired content unit.

1. **Review the chapter section by section.** Examine corresponding Spanish and English passages for conceptual accuracy, definitions, reasoning, scope, assumptions, examples, omissions, internal consistency and alignment with authoritative source material.
2. **Record findings in a persistent review record.** Give the review a stable identifier and record the section/location, issue or question, rationale, proposed treatment, language-parity implications, relevant sources and resolution status. The review record is a traceability artefact; it is not a substitute for either manuscript.
3. **Separate findings from decisions.** Distinguish confirmed corrections from editorial suggestions, unresolved conceptual choices, source-verification needs and matters requiring subject-matter authority. Do not silently resolve substantive ambiguity by assumption.
4. **Resolve open decisions before editing.** Where a finding depends on a choice of scope, definition, model or interpretation, obtain an explicit decision from the responsible owner or reviewer and record it.
5. **Integrate accepted corrections into both original manuscripts.** Apply agreed changes to the Spanish and English texts, composing each naturally in its own language. Neither language is the translation source of the other.
6. **Verify the integration.** Re-read the modified passages in both manuscripts; confirm every accepted finding has been addressed; check conceptual equivalence, examples, qualifications, references and terminology. Record intentionally different expression and deferred items.
7. **Verify repository persistence.** Re-fetch or otherwise inspect the committed files. A review record marked resolved does not prove that the manuscript was updated; manuscript changes are not complete until the canonical files have been verified.
8. **Continue the editorial workflow.** Once this cycle is complete, the chapter may be marked internally ready for inclusion in the complete book edition. This does not authorise standalone or partial public chapter publication. The complete Spanish and English editions are released together under §11.6. Independent subject-matter review may be invited but is not a general publication prerequisite. Completion of one section's review does not complete the whole chapter.

The cycle may be iterative: later sections can reveal dependencies that require revisiting earlier findings. Preserve the review history and record superseded decisions rather than erasing their rationale.

**Status distinction:** reviewed means findings have been recorded; decided means relevant choices have been resolved; integrated means accepted corrections have been applied to the canonical manuscript(s); verified means committed manuscripts have been re-read and checked. These states must not be conflated.

**Solo-author and community-publication rule:** the book is currently authored and maintained by a solo author. Independent subject-matter review, external editorial approval and community participation are desirable quality-enhancement paths, not prerequisites or stoppers for progress toward publication. The author performs and records proportionate conceptual, editorial and cross-language self-review. The absence of an independent reviewer must be stated honestly but must not prevent progress. Public availability is governed by §11.6: the complete Spanish and English book editions are released together as one coherent edition; no chapter or partial batch is published separately. Community feedback is invited after that whole-book launch and handled through the contribution workflow in §12.

This rule does not waive scientific governance, source traceability, legal/licensing obligations, privacy, safety or other material risk controls. It does not convert an unreviewed claim into an established result. Where specialist verification is unavailable, material claims must be appropriately qualified, their epistemic status and limitations made visible, and unresolved questions recorded. A genuinely high-risk legal, safety, privacy or rights issue may block the affected content or asset, not automatically the entire chapter or book.

Review for:
- clarity, structure and didactic progression;
- consistency with the book's editorial voice;
- correct introduction of terms;
- useful examples and learning objectives;
- readability and accessibility;
- duplication or contradiction with other pages;
- appropriate links and references.

### 11.4 Subject-matter review and epistemic safeguards

Route specialist review according to content and risk:
- TGCV scientific claims: preserve the current TGCV scientific governance, evidence hierarchy, claim boundaries and authorised evidence sources.
- VALUE methodology: preserve current VALUE methodology governance and source specifications.
- Systems engineering or external technical material: invite suitable domain review where available.
- Legal, licensing, privacy or safety claims: obtain competent specialist advice where required before making claims or taking actions that create material exposure.

**Independent specialist review is not a blanket gate for public draft publication.** When no specialist is available, the author must not imply that such review occurred. Instead, qualify claims, cite traceable sources, distinguish established external knowledge from TGCV findings, hypotheses and proposals, and record unresolved issues. Where the lack of verification creates a material legal, safety, privacy or rights risk, withhold or qualify only the affected claim, asset or passage until the risk is addressed.

Editorial review cannot change scientific status, approve a scientific execution, or substitute for TGCV or VALUE governance. Public availability is not scientific validation.

### 11.5 Cross-language review

The author checks both versions for equivalent scope, meaning, claims, examples, qualifications, references and terminology, then separately checks that each reads naturally. A bilingual community reviewer may contribute additional feedback, but their participation is optional and must not be represented as having occurred when it has not. If one language is materially less complete, record that clearly in the internal readiness record and continue the work; neither language edition is released publicly until the complete Spanish and English books are ready together under §11.6.

### 11.6 Whole-book readiness and coordinated public release

**Publication unit:** the complete book edition, not individual chapters or sequential chapter batches. Chapters may be drafted, reviewed, corrected and marked internally ready one by one, but they are not to be released publicly as standalone instalments while the rest of the book remains unfinished. The public Learning experience will launch the complete book as one coherent edition, in Spanish and English.

This does not prevent preparation of the website, navigation, templates, bilingual routes, metadata, contribution mechanisms or a non-public preview while the manuscript is being completed. Such preparation must not expose partial book content as the public release.

Before the complete book edition is released, the author checks:

- All chapters and required front matter, back matter, glossary, references, exercises and shared assets included in the edition are present and internally coherent.
- The author has completed and recorded proportionate conceptual and editorial self-review across the complete book, not only isolated chapters.
- Spanish and English editions have equivalent scope, depth, structure, examples, references, learning objectives and epistemic qualifications.
- Canonical definitions, term IDs, glossary entries, bibliography, internal links, navigation and metadata have been checked across the complete work.
- Claims are traceable and their epistemic status, limitations and open questions are represented accurately.
- No unresolved material legal, licensing, privacy, safety or third-party rights issue affects any content or asset included in the release.
- The website presents the book as one complete edition with a clear edition identifier, publication/update date and an explicit editorial status (for example, **First public edition — work in progress; community review welcome**).
- A visible and functional route exists for readers to submit corrections, questions, references and proposals.

Independent subject-matter review and external editorial approval are desirable but are not general prerequisites for this solo-author public release. The absence of such review must not be concealed. Public release does not imply community endorsement, finality, scientific validation or a change in TGCV/VALUE governance.

After launch, individual chapters and supporting resources may be updated through the documented contribution and change process. Such maintenance does not turn the initial publication into a chapter-by-chapter release. A later curated edition may receive a new edition identifier and an explicit author/editor release decision. Record reviewers and approvals only when they have actually occurred.

### 11.7 Part I closure — retrospective improvement and harmonisation

Owner decision 2026-12-10. Follow the ordered five-step Part I closure plan in the Learning Master Architecture. Step 3 is mandatory before the integrated Chapters 1–6 review.

**3A — Chapter 5 holistic reread and improvement.** Retrieve both approved manuscripts and their design, source map, review records and existing assets at an explicit Git reference. Apply the same sequence used for Chapter 6: (1) structural completeness; (2) conceptual completeness and enriched self-contained character; (3) narrative progression, guiding examples and didactic quality; (4) scientific and bibliographic integrity and traceability; (5) illustration validation; (6) native bilingual editorial equivalence; (7) final integrated verification and closure decision. Reuse verified prior evidence where still applicable, recording its scope and any gaps rather than repeating work without justification. Record findings, resolve substantive decisions explicitly, integrate accepted improvements in both manuscripts, verify remotely and obtain renewed owner approval of the revised pair. Existing approval remains historical evidence, not proof of the new review.

**3B — Chapters 1–4 illustration assessment and integration.** Inventory existing illustrations and assess each chapter against its approved learning objectives, conceptual difficulty, examples and narrative. Identify missing or inadequate visuals and justify each proposed addition, replacement or retention; no numerical illustration quota. Present chapter-specific proposals for owner review before production. For approved proposals, apply the Chapter 5–6 design and validation criteria, including conceptual fidelity, readable layout and typography, native ES/EN equivalence, captions, alt text, accessibility, placement, cross-references, canonical asset IDs and paths. Use the existing [illustration validation procedure](metadata/reviews/illustration-validation/PROCEDURE.md), Cloud rendering and iterative correction, and applicable technical validation and evidence custody gates in §24. Integrate both language versions and affected metadata, verify committed assets and manuscripts, and record chapter-level acceptance. Do not silently change scientific claims or reopen unrelated content. Existing workflow activation and publication restrictions remain in force.

**Exit criteria:** both blocks have persistent review records, resolved material findings, approved scope, verified bilingual changes and documented residual limits; any chapter requiring no new illustration has a reasoned disposition. Only then proceed to step 4. Step 5 requires explicit Part I owner approval and verified persistence. Chapter 6 remains closed unless a specific cross-chapter finding warrants an explicitly approved correction.


## 12. GitHub contribution workflow

GitHub is the proposed review and contribution mechanism, subject to future governance approval.

### 12.1 Change categories

- editorial;
- terminology;
- technical/domain;
- methodological;
- scientific;
- asset/diagram;
- reference or citation;
- publishing metadata/navigation.

### 12.2 Pull request requirements

A substantive PR should state:
- affected content IDs and language versions;
- purpose and reason for change;
- change category;
- source references or evidence;
- impact on related chapters, glossary, diagrams and references;
- whether the counterpart language version is included or needs follow-up;
- review path required.

### 12.3 Review routing and community participation

- Editorial-only changes: author/editor review; community suggestions are welcome.
- Technical/domain claims: route to a suitable subject reviewer when available; if not, retain explicit qualifications and unresolved status.
- VALUE method changes: follow VALUE method governance and authorised source specifications.
- TGCV scientific claims: follow TGCV scientific governance; an ordinary editorial merge or community comment cannot change scientific status or authorise execution.
- Cross-cutting changes: apply the relevant governance paths proportionately.
- Legal, licensing, privacy, safety and third-party rights: do not publish materially risky claims or assets until the relevant issue is resolved.

Community members may report errors, suggest improvements, provide references, propose alternative explanations or submit pull requests. Contributions are proposals until reviewed and accepted by the author/editor. A contributor's participation does not automatically confer endorsement or approval.

A contribution must not be merged merely because automated checks pass. Automated checks validate structure, not truth or methodological authority. Equally, the absence of an external reviewer must not by itself block publication of a clearly labelled public draft.

## 13. Versioning model

Keep four version dimensions distinct:

1. **Document revision:** the version of an individual page, tracked in metadata and Git history.
2. **Book edition:** a curated release of the complete reference work, for example `0.1`, `1.0`.
3. **Method/science source version:** the exact version of VALUE or TGCV material on which a page depends.
4. **Website release:** the build or deployment version of Learning.

These are not interchangeable. Updating a website does not automatically create a new book edition; a new book edition does not imply a new TGCV scientific status.

For each book edition, maintain a release manifest listing:
- included content IDs and language versions;
- page revisions;
- source versions relied upon;
- known omissions and limitations;
- publication date;
- change summary.

## 14. Licensing and rights — decision deferred

No licence is assigned by this document.

The project should decide separately, after reviewing ownership and third-party constraints:
- book prose and editorial content;
- research material and evidence-derived figures;
- original diagrams and visual assets;
- code, demos and interactive examples;
- user/community contributions;
- third-party quotations, images and data.

Do not assume that one Creative Commons licence applies to all content or that an open-source software licence is suitable for prose. Do not promise contributor rights or reuse permissions until the relevant licence and contribution terms are approved.

## 15. Publication-system requirements (framework-neutral)

A future publishing implementation should support:
- rendering Markdown and front matter;
- hierarchical left navigation;
- part/chapter/section ordering;
- paired Spanish/English routes;
- language switch between true counterparts;
- stable canonical URLs and redirects;
- contextual table of contents;
- search;
- glossary and reference links;
- previous/next navigation;
- responsive and accessible behaviour;
- visible content version and update information;
- build-time metadata and link validation;
- draft exclusion from public builds;
- versioned release manifests.

This is a requirements list, not a decision to use Starlight or another specific framework. The detailed framework-neutral source-to-publication, whole-book release, manifest and atomic deployment contract is maintained in `06_WEB/TGCV_WEB_LEARNING_PUBLISHING_CONTRACT_v0.1.md`. Its machine-readable publication-readiness field must be reconciled with this Content Model before any automated release implementation; current `draft` status and the existence of review records alone do not establish release eligibility.

## 16. Initial decision register

| ID | Decision | Initial position | Status |
|---|---|---|---|
| CM01 | Canonical content source | GitHub version-controlled Markdown | Proposed |
| CM02 | Content identity | Stable language-neutral IDs | Proposed |
| CM03 | Languages | Native Spanish and English for every content unit | Governing requirement from master architecture |
| CM04 | Pairing | Shared content ID; independent language files and status | Proposed |
| CM05 | Metadata | YAML front matter plus central registries | Proposed |
| CM06 | Glossary | Shared term IDs with paired native definitions | Proposed |
| CM07 | References | Central reference registry with stable IDs | Proposed |
| CM08 | Assets | Shared asset library with paired captions/alt text | Proposed |
| CM09 | Editorial workflow | Solo-author self-review; optional community/specialist review; coordinated whole-book bilingual release; post-publication community feedback | Updated for solo-author/community whole-book release phase |
| CM10 | Contributions | GitHub PRs with category-based review routing | Future proposal |
| CM11 | Versioning | Separate page, book edition, source and website versions | Proposed |
| CM12 | Licensing | Separate decision by content class; no licence presumed | Open |
| CM13 | Publishing framework | Defer pending requirements and proof of concept | Open |

## 17. Open questions before implementation

1. Should section-level pages be used from the first edition, or should some chapters remain single Markdown files until content length justifies splitting?
2. Should the central content registry be manually maintained or generated from page metadata?
3. Which metadata fields should be mandatory for every page versus only specific content types?
4. What bilingual publication policy should apply if one language version is delayed?
5. Which terminology register source should be authoritative, and how should it relate to existing TGCV/VALUE glossaries?
6. Should references use a simple YAML registry initially or a bibliographic format such as BibTeX/CSL JSON?
7. Which checks can run in GitHub Actions without creating excessive maintenance?
8. What release policy defines a public book edition?
9. What licence and contributor agreement are appropriate for each content class?
10. Which publication framework best fits the existing TGCV website and the requirements in the master architecture?

## 18. Recommended proof of concept

The owner-authorised bounded Learning Publishing PoC is defined by Master Architecture §22 and operationalised in `PoC/LEARNING_PUBLISHING_POC_PLAN_v0.1.md` (v0.2). It reuses the existing Astro + Starlight scaffold and extends it to the integrated first three chapters, rather than recreating the Chapter 3-only fixture:

- six paired chapter manuscripts (`TV-CH-01`, `TV-CH-02`, `TV-CH-03`) in Spanish and English;
- existing diagrams `TV-DIA-001` and `TV-DIA-002`, with language-specific sources and chapter associations;
- the chapters' linked glossary terms, bibliography appendices, diagram README and research notes;
- desktop/mobile reading, language switching, metadata, accessibility and draft/private-preview checks;
- temporary fault-injection cases in a disposable copy to prove that missing counterparts and broken links fail validation.

The detailed source blob identities, provisional PoC-only diagram descriptions, 17-test matrix and current execution blocker are recorded in the PoC plan. The PoC tests the publishing/reader experience, not the book's substantive scientific claims. The existing authorisation permits only a temporary local, non-production, non-public preview; it does not authorise production implementation, public release, paid services or final framework selection.

## 19. Version history

- **v0.1 — 2026-11-26:** Initial proposal for repository organisation, stable content IDs, bilingual native authoring, metadata, glossary and references, assets, editorial workflow, GitHub contribution routing, versioning, licensing boundaries and a representative proof of concept.


## 20. Repository directory layout

The canonical root is `05_ASSETS/TRANSFORMATIONAL_VALUE/`. Keep only these three governing documents directly in that root:

- `TRANSFORMATIONAL_VALUE_LEARNING_MASTER_ARCH_v0.1.md`
- `TRANSFORMATIONAL_VALUE_DETAILED_TOC_v0.1.md`
- `TRANSFORMATIONAL_VALUE_CONTENT_MODEL_EDITORIAL_WORKFLOW_v0.1.md`

All proof-of-concept specifications, source-readiness records, test results and evaluation decisions belong under `PoC/`.

The book and shared learning content follow this structure:

```text
TRANSFORMATIONAL_VALUE/
  [three governing documents]
  PoC/
  book/
    es/
      part-01-understanding-transformation/
    en/
      part-01-understanding-transformation/
  learning-resources/
    research-notes/
      es/
      en/
  glossary/
  references/
  assets/
    diagrams/
    images/
  metadata/
  governance/
```

Spanish and English book content must be stored in their respective language trees. Shared assets, references, metadata and terminology records must not be duplicated by language unless the resource genuinely requires language-specific variants. Bilingual research notes and evidence summaries belong under `learning-resources/research-notes/es/` and `learning-resources/research-notes/en/`, sharing a language-neutral content ID and receiving independent editorial status. Their reader-facing text must use descriptive study titles and must not expose internal experiment or repository identifiers. Internal provenance paths may be retained in metadata. The `PoC/` directory is a project-validation workspace, not a fourth governing-document layer. Directories may initially contain short `README.md` orientation files; do not create empty chapter files or placeholders for all planned content. New chapter and section files are created only when their drafting gate is reached.

## 21. Version history

- **v0.2 — 2026-11-26:** Formalised the repository directory layout, reserved the root for three governing documents, and assigned PoC artefacts to `PoC/`.


## 22. Public-facing terminology and internal research identifiers

This is a book-wide editorial rule for every reader-facing component of *TRANSFORMATIONAL VALUE*, not a rule limited to the pilot chapter or to scientific research summaries. Readers are not expected to understand TGCV's internal research organisation, experiment labels, workstreams, repository structure or artefact naming conventions.

### 22.1 Scope: all reader-facing surfaces

The rule applies independently to the Spanish and English versions and to every surface that a reader may encounter, including:

- book and part titles, chapter and section titles, headings and subheadings;
- body text, examples, case studies, exercises, questions, summaries and callouts;
- tables, charts, diagrams, labels, legends, captions, figure notes and alternative text;
- glossary entries, sidebars, navigation labels, page summaries and search descriptions;
- public bibliographies, footnotes, endnotes, acknowledgements and appendices;
- downloadable reader-facing resources and content embedded in demonstrations.

A code is not acceptable merely because it appears outside the main prose. If it is visible to the reader, it is in scope.

### 22.2 What counts as an internal identifier

Internal identifiers include, without limitation, names or codes for:

- experiments, studies, workstreams, projects and research packages;
- gates, milestones, runs, jobs, cohorts, test fixtures and benchmark cells;
- datasets, evidence records, claim records and internal evaluation outputs;
- repository documents, branches, commits, workflows, scripts and implementation artefacts;
- internal teams, review processes, issue numbers and operational tracking records.

Examples include short alphanumeric codes, project-specific acronyms, run numbers, commit hashes, branch names and filenames. The list is illustrative, not exhaustive: the test is whether the label is an internal lookup key rather than a meaningful reader-facing concept.

### 22.3 Reader-facing treatment

- Replace internal identifiers with a precise, meaningful name or a concise description of the underlying study, method, result, evidence or limitation.
- Explain what was examined, under what conditions, and what the evidence does and does not support. Do not substitute a code with a vague promotional label.
- Do not invent a polished public name for an internal artefact unless that name has been deliberately approved through the relevant governance.
- Do not imply that an internal study label is a recognised scientific term, a public product name or an established method.
- Preserve scientific precision and qualifications when rewriting. Removing a code must not remove provenance, scope or limitations.

For example, instead of writing “TR-131/V007 demonstrates…”, describe the relevant study in ordinary language, state the examined setting and result, and cite an accessible public source where one exists. If no public source exists, do not make an internal artefact appear to be a published reference.

### 22.4 Permitted internal use and exceptional public disclosure

Internal identifiers may remain in non-reader-facing material where needed for operational traceability, including:

- source maps, editorial working files and private review records;
- repository paths, filenames, metadata and internal registries;
- private evidence and claim traceability records;
- source references that allow editors to locate the authoritative artefact.

Their presence in internal metadata or a source path does not authorise their reproduction in the public-facing citation or narrative.

A public technical appendix, reproducibility package or formal citation may retain an identifier only when it is genuinely necessary for independent verification and no stable descriptive reference is sufficient. Such an exception must:
1. be approved by the relevant scientific or methodological authority, as applicable;
2. explain the identifier in plain language at first use;
3. state why disclosure is necessary;
4. avoid exposing unrelated internal codes or operational details; and
5. be recorded in the editorial review record for each affected language version.

An exception is not created merely because an identifier is present in a source document.

### 22.5 Acronyms, abbreviations and technical notation

Acronyms and abbreviations may appear in reader-facing content only when at least one of the following applies:

1. the abbreviation is widely established in the relevant discipline and materially helps the reader;
2. it is an approved public name or term used consistently by the book; or
3. it is a necessary recurring concept, introduced at first use with its full form and a clear definition.

Avoid creating acronyms for phrases used only once or a few times. Do not expose internal shorthand merely because it appears in source artefacts. Do not assume that an acronym familiar to the author is familiar to the intended reader.

Recognised technical symbols and notation belonging to the conceptual framework (for example, (T_{acc}), once defined) are not repository identifiers. They may be used where they improve precision, provided that they are explained and applied consistently. A project-specific code does not become a technical term simply by being formatted as a symbol or acronym.

Spanish and English versions must make their own first-use explanations natural to each language. An acronym retained in one language is not automatically appropriate in the other.

### 22.6 Mandatory bilingual editorial gate

Before a language version can move to `approved`, reviewers must complete and record the following check for that version. Spanish and English must be checked independently; passing one does not imply that the other passes.

- [ ] Inspect every reader-facing surface listed in §22.1, not only the chapter body.
- [ ] Identify acronyms, abbreviations, alphanumeric codes, named experiments, internal labels and opaque references.
- [ ] For each item, determine whether it is an established disciplinary term, an approved public name, necessary technical notation or an internal identifier.
- [ ] Remove or replace internal identifiers with precise reader-facing descriptions unless a documented exception under §22.4 applies.
- [ ] Check that retained acronyms are defined at first use and genuinely useful to the reader.
- [ ] Check diagrams, tables, captions, legends, alternative text, glossary, navigation, references and downloadable material as well as prose.
- [ ] Check that public terminology is consistent with the terminology register and that Spanish and English express equivalent concepts naturally.
- [ ] Record any permitted exception, its rationale, approving authority and affected locations.
- [ ] Re-run the check after substantive edits that may introduce or expose new labels.

Automated searches and linting should support this review by flagging likely codes, unexplained capitalised terms and patterns from internal registries. They are aids, not substitutes for semantic human review; a clean automated scan alone is not evidence of compliance.

### 22.7 Approval rule

An unexplained internal identifier, opaque project-specific acronym or unjustified internal label on any reader-facing surface is an editorial defect. The affected language version must not be approved until it is removed or an explicit exception is documented and approved. The bilingual content unit is complete only when both language versions independently pass this gate.

This editorial gate controls reader-facing clarity and traceability. It does not certify the truth, validity or epistemic status of the underlying scientific or methodological claims.

## 23. Version history

- **v0.3 — 2026-11-26:** Added a binding editorial rule separating reader-facing terminology from internal TGCV research and repository identifiers, including acronym policy and review checks.
- **v0.4 — 2026-11-26:** Expanded the rule to every reader-facing surface, defined internal identifiers and permitted exceptions, distinguished technical notation from repository codes, and introduced a mandatory independently recorded bilingual approval gate supported by automated checks and human review.
- **v0.5 — 2026-11-26:** Added a bilingual `learning-resources/research-notes/` structure for reader-facing evidence notes, with independent language status, descriptive public titles and internal provenance retained only in metadata.
- **v0.6 — 2026-11-27:** Added a mandatory chapter-level conceptual review and correction cycle, including persistent findings, explicit resolution of open decisions, integration into both native-language manuscripts, and post-commit verification.
- **v0.8 — 2026-11-30:** Established coordinated whole-book public release in Spanish and English; chapter-level readiness is internal preparation, not permission for partial chapter publication.
- **v0.9 — 2026-12-01:** Reconciled chapter-level self-review and solo-author policy with the whole-book-only release rule; public access begins only when both complete language editions are ready.
- **v0.7 — 2026-11-30:** Made learning objectives, a chapter-end application exercise, synthesis/reflection questions and terminology-to-glossary traceability mandatory minimums for every substantive book chapter; established the terminology register as the persistent definition log and specified its integration workflow.

- **v0.10 — 2026-12-01:** References the Learning Publishing and Release Contract and records the need to formalise machine-readable publication readiness before automation.

- **v0.11 — 2026-12-01:** Replaces the generic PoC fixture with the authorised Chapter 3 package and references the publishing contract and persistent PoC execution record.
- **v0.12 — 2026-12-01:** Updates the PoC description to the owner-approved integrated bilingual preview of Chapters 1–3, reusing the existing scaffold and linked resources.


## 24. Mandatory parallel Spanish–English authoring workflow

The Spanish and English versions of the book must advance **in parallel, unit by unit**. This is a binding operational rule for drafting and editorial progression; the general pairing and bilingual-completeness principles in §7 remain in force.

### 24.1 Parallel progression

- Every new chapter or section begins as a paired Spanish–English editorial unit. Neither language is treated as the master text from which the other is translated afterwards.
- Draft both language versions for the same editorial unit during the same work cycle. Do not complete a sequence of sections in one language and defer the other language to a later translation phase.
- Progress through the chapter in corresponding units: learning objectives and opening/introduction first, followed by each section, exercises, synthesis and other required components.
- The two versions may differ in sentence structure, paragraphing, examples of expression and idiom where appropriate. They must preserve equivalent conceptual scope, depth, reasoning, learning intent, examples, references, qualifications and epistemic limits.
- Translation tools may assist, but neither machine translation nor literal translation constitutes the English or Spanish authoring and review process.

### 24.2 Paired review and approval

For each unit:
1. Prepare the Spanish and English drafts in parallel.
2. Review each version for accuracy, clarity and natural expression in its own language.
3. Conduct a cross-language conceptual-equivalence review, checking that neither version adds, omits, strengthens or weakens a material claim, distinction, qualification, example or learning objective.
4. Check shared terminology, references, source traceability and epistemic-status classifications across both versions.
5. Present the paired unit for editorial approval. Record unresolved differences rather than silently harmonising them.
6. Only after approval, persist both language versions and their associated metadata/review records as one coordinated editorial change in the designated GitHub branch.

A unit is not approved, closed or treated as complete until **both** language versions have been reviewed and approved. Approval of one version does not authorise the other. If either version requires substantive revision, the paired unit returns to review.

### 24.3 Status and traceability

- Keep language-specific manuscript statuses and histories explicit, while ensuring the paired unit's overall completion state cannot imply bilingual completion when one language remains incomplete.
- Use the same stable content ID and language-pair identity for both versions, with corresponding section-level identities where the content model requires them.
- Maintain common source and claim traceability for the paired unit; language-specific wording and references may be localised where justified, but the evidential basis and limitations must remain equivalent.
- Record the paired review outcome, outstanding issues and approval together in the relevant editorial record. Persist both sides in the same commit where practicable, or in a clearly linked coordinated change if repository constraints prevent this.
- This workflow governs editorial sequencing and completeness. It does not alter scientific or methodological authority, convert hypotheses into findings, or authorise publication or release.

### 24.4 Immediate application to Chapter 4

Chapter 4 drafting must start with the **learning objectives and chapter introduction in Spanish and English together**. After that paired unit is reviewed and approved, proceed through sections 4.1–4.9 in order, applying the same paired drafting, equivalence review and approval gate to every section. Do not begin by drafting the complete Spanish chapter and translating it later, or vice versa.

### 24.5 Definitions and conceptual introductions

- Do not avoid definitions merely to prevent repetition. A concept must be defined or explicitly clarified when it has not been adequately introduced in the preceding chapters, or when the Master Architecture, Detailed TOC, Content Model, section source map or an approved editorial decision requires a definition or analytical distinction in the current unit.
- Before drafting, check how the concept was treated in the preceding chapters and in the governing editorial documents. If it is already adequately defined, do not repeat its definition: link its first substantive occurrence in the current unit to the canonical glossary entry, where one exists, and cross-reference the earlier chapter section when that helps the reader recover its introduction or application. If no glossary entry exists, link to the earlier explanation rather than creating a duplicate definition.
- Distinguish among a **canonical conceptual definition**, a **chapter-level explanation**, and an **operational or analytical definition for a particular assessment**. State the intended scope so that a local explanation is not mistaken for a new universal definition or formal TGCV primitive. An operational discussion may identify dimensions, evidence or questions relevant to the current analysis without redefining the underlying term.
- Where a definition is needed to make an argument, distinction, example or exercise intelligible, provide it at the point of use, even if a related concept has appeared earlier. The new explanation should add the required precision rather than repeat material without purpose.
- Do not create a new canonical glossary term or alter an existing canonical definition merely because a chapter needs a working explanation. Follow the terminology governance and record any genuinely necessary change separately.
- Apply the same definitional scope and qualifications in Spanish and English. Each version must be natural in its own language and conceptually equivalent.

**VALUE-specific didactic progression (owner clarification, 2026-12-28; all chapters and sections).** Do not introduce the proper name of a technique, tool, template, working method, report or historical variant simply because it occurs in internal VALUE documentation. First establish why it matters to the current learning purpose; introduce its meaning, function, context, relationship to the canonical method, and relevant conditions and limits, before relying on it in explanation, examples, diagrams or exercises. If teaching it is not appropriate at this point, refer to the general function in plain language or defer the named item until the relevant chapter. Mention and document historical names only where comparison adds genuine learning value. A first substantive definition with an explanation and application in the same unit is valid; do not require a separate prior chapter, force artificial glossary entries or create new canonical artefacts. Retain the approved operational phase and artefact labels when they are being taught. Apply to both languages, every drafting unit and the integrated review.

### 24.6 Chapter references and in-text citations

- Every chapter must include a dedicated **References** / **Referencias** section at the end of the chapter, in both language versions. The section lists the sources actually cited in that chapter; do not include uncited registry entries merely because they exist.
- In-text citations must be human-readable author–date (or standard/organisation–date) citations and must link directly to the corresponding entry in the coordinated References and Further Reading back matter using its stable anchor. Do not expose internal registry identifiers such as `TV-REF-XXX` as the reader-facing citation.
- The chapter-end reference list must also link each bibliographic entry to its corresponding anchored entry in the consolidated back matter. Bibliographic metadata remains maintained centrally in `references/references.yml` and the bilingual back matter; avoid divergent duplicate records.
- Where a chapter cites a source not yet represented in the consolidated back matter, add and verify the corresponding bilingual entry and stable anchor before using the citation.
- Maintain equivalent citation coverage and source scope in Spanish and English. Localise author conjunctions, punctuation and spelling naturally, without changing the source or its evidential role.
- While a chapter is still being drafted section by section, keep its References section at the end of the current manuscript and insert subsequent sections before it. Reconcile the list as the chapter grows.

**VALUE-specific reader-facing citations and references (owner clarification, 2026-12-28; all chapters and sections).** Refer to unpublished internal VALUE methodological documents using a clear descriptive title/name linked to the anchored consolidated bibliography. Do not reproduce document revision numbers, dates of technical revisions, internal identifiers, commit hashes or historical document-control details in reader-facing prose, citation labels, figures, tables or exercises when they merely identify a source. Use the document's original title, source nature, relevant scope or access qualification and a link wherever available in both chapter-end reference lists and the consolidated bibliography; omit its revision numbers, dates of technical revisions and other internal document-control details from these reader-facing lists as well. Keep the exact version, documented revision date, source provenance and immutable source link in the internal reference registry and editorial traceability records. The bibliographic links may continue to point to the exact consulted source, without making the technical identifiers display labels; do not imply public access or reuse rights. Do not confuse these source metadata with the method's own substantive versioning requirements for records, hypotheses and decisions; retain the latter where taught. Ordinary scholarly citations and identifiers needed to understand an actual standard or substantive comparison remain governed by their own requirements. The book remains enriched and self-contained; links support verification and deeper reading, not essential explanations. Apply these checks unit-by-unit ES/EN and in the whole-chapter reread.

### 24.7 Illustration validation and chapter closure

Apply [TV-ILLUSTRATION-VALIDATION-001](metadata/reviews/illustration-validation/PROCEDURE.md) to each chapter's bilingual illustration set before editorial closure. GitHub remains the source of truth; Codex Cloud performs iterative rendering, visual inspection and editorial corrections, while GitHub Actions provides independent reproducible technical validation and evidence custody. The procedure contains the governing operational diagrams, acceptance criteria, authorization boundaries and reusable assets. Source review alone does not establish visual validation. Record actual rendering, bilingual inspection, accessibility, corrections and evidence recovery before closing the illustration control. No main modification or workflow activation is authorized by this editorial rule.

For managed Cloud checkouts, verify authorized source branch provenance, exact remote commit identity and clean index/worktree rather than requiring the local branch name to match. Where no branch selector exists, a fresh clean default-branch checkout may be prepared by explicitly fetching the authorized source ref, verifying FETCH_HEAD against its remote SHA, and creating a new local branch without upstream tracking. Verify exact HEAD identity, cleanliness and required assets before editorial work. Stop on failure; never mutate a blocked checkout. See the procedure for safeguards.

Rendering environment preparation requires explicit authorization, isolated pinned dependencies, official font provenance and effective font resolution, and a preliminary render gate. Preserve the verified execution base when subsequent commits only record authorization; record the authorization revision separately. See TV-ILLUSTRATION-VALIDATION-001.

### 24.8 Cloud evidence exchange and custody for editorial reviews

Use the approved three-repository arrangement in TGCV Web Development Master Plan §11.3 (DEC-CLOUD-EXCHANGE-002): TGCV is canonical; private TGCV-Exchange is a temporary bidirectional handoff channel; TGCV-Evidence stores only selected, expressly authorized permanent records. An Exchange transfer is bounded to an approved operation and unique path, requires source identity, size, SHA-256, delivery commit and independent exact-commit readback, and must not run transmitted code. Verify the prior Director administrative confirmation when the Actions settings API is inaccessible, and stop on contradictory evidence. Treat binary handoff as independently verified only after byte/hash validation; textual T04 accreditation alone does not prove a ZIP transfer.

```mermaid
flowchart TD
 A[Codex Cloud: candidate and ZIP] --> B[TGCV-Exchange: private temporary handoff]
 B --> C[ChatGPT: exact commit and SHA-256 verification]
 C --> D{Independent editorial review}
 D -->|Canonical approved results| E[TGCV: editorial source of truth]
 D -->|Selected permanent evidence with approval| F[TGCV-Evidence]
 D -->|Review still open| G[Keep temporary package and track pending decisions]
```

Chapter 6 transfer TV-ILLUSTRATION-TRANSFER-001 independently passed on 2026-12-10 (Exchange commit `c2cb1bf28e601a16ef4cf713cf4c71aedc143b52`, ZIP 525127 bytes, SHA-256 `b63f0ffc5cf23b72ca7c57d2befc40254f70a0b39daf9dd993bdab6dc50851ce`). See [independent review](metadata/reviews/illustration-validation/TRANSFER_001_INDEPENDENT_REVIEW.md). The focused visual pass does not authorize validator integration, full-chapter validation, Actions activation, cleanup or final custody. Preserve original evidence until these gates close.

### 24.9 Reusable illustration validator architecture

```mermaid
flowchart TD
 A[Entradas: capítulo, rango, revisión Git] --> B[Control de originales: Git, XML, inventario]
 A --> C[Control del entorno: librsvg, IBM Plex Sans, pesos]
 B --> D[Motor rsvg-convert: resolución controlada]
 C --> D
 D --> E[PNG individuales]
 D --> F[Láminas ES/EN]
 D --> G[Manifiesto: hashes y metadatos]
 E --> H[Codex Cloud: inspección y corrección editorial]
 F --> H
 G --> H
 E --> I[GitHub Actions: validación técnica independiente]
 F --> I
 G --> I
 H --> J[Dictamen de aceptación y custodia]
 I --> J
 J --> K[TGCV: resultados canónicos]
 J --> L[TGCV-Evidence: evidencias seleccionadas y autorizadas]
 H -. Entrega temporal autorizada .-> X[TGCV-Exchange]
 X --> R[Revisión independiente ChatGPT]
 R --> J
```

Parameterized chapter/range/revision inputs pass source identity, XML and inventory gates and isolated renderer/font provenance and effective weight gates before rendering. Individual PNGs, bilingual sheets and hash manifests support iterative Cloud editorial review and separately authorized independent Actions technical validation. Technical success is not visual acceptance. Use private temporary TGCV-Exchange under DEC-CLOUD-EXCHANGE-002 for authorized handoffs, TGCV for canonical results and TGCV-Evidence for selected authorized permanent custody. The owner approved candidate preparation and validation V01–V10 on 2026-12-10, not integration or full chapter execution. Detailed scope and acceptance: [procedure](metadata/reviews/illustration-validation/PROCEDURE.md).

V01–V10 technical candidate was delivered through TGCV-Exchange (commit `bcbfa00410cd56541bd4117e21fd409fdc895713`) and independently recovered and checked on 2026-12-10: ZIP SHA-256 exact, 21/21 declared file hashes, 18/18 regressions reported by producer, and preliminary static vocabulary compatibility of 66 SVGs. **Do not adopt the reusable pipeline before correcting the figure-numbering defect for non-initial subsets and proving the Debian-packaged renderer on the Ubuntu 24.04 hosted runner.** This does not authorize integration, workflows, 66 renders or Control 5 closure. See [independent V01–V10 review](metadata/reviews/illustration-validation/V01_V10_INDEPENDENT_REVIEW.md).

The owner authorized the O1–O2 corrective iteration on 2026-12-10, including isolated Ubuntu 24.04 compatibility testing and a new Exchange handoff. If no authorized Ubuntu environment is available, O2 remains BLOCKED. Integration and Actions activation remain separately gated.

The reusable rendering architecture and authorized C01–C09 consolidation scope are governed by the [illustration validator procedure](metadata/reviews/illustration-validation/PROCEDURE.md). Owner authorization 2026-12-10 covers candidate preparation and focused regression only; integration and full validation remain separately gated.

### 24.10 C01–C09 consolidation and independent receipt

The chapter 6 reusable validator consolidation has a verified [independent acceptance report](metadata/reviews/illustration-validation/CONSOLIDATION_001_INDEPENDENT_REVIEW.md). The temporary Exchange package at commit `df98bc4fc22b3f808ab3d33e7deed622acb60169` passes exact ZIP SHA-256, 40/40 CRC and 39/39 internal hashes. Producer regression logs report 25 tests each in Debian 13 and isolated Ubuntu 24.04, with the same Figure 6.1 PNG hashes across environments. This does **not** substitute for running the approved candidate in the actual GitHub Actions hosted runner or independent editorial inspection. Integration in the editorial branch, workflow activation (including default-branch constraints), 66 SVG/33 pair inspection, selected permanent custody and control 5 closure are separate authorization gates. The inactive template remains inactive; no `main` changes are authorized.

## 25. Version history

- **v0.30 — 2026-12-28:** Owner extends the VALUE internal-source metadata rule to both chapter-end reference lists and the consolidated bibliography. Display original title, source nature, necessary qualification and link; exact source revision/date/provenance remain in internal source and review records. Ordinary scholarly references and methodological record versioning remain unchanged.

- **v0.29 — 2026-12-28:** Owner clarifies VALUE-wide editorial requirements: source document versions and provenance belong in bibliography and editorial records, not unnecessary reader-facing citation labels; techniques, tools and historical names require a purposeful introduction before use or are deferred. Applies to every paired unit and holistic reread; see §§24.5–24.6 and Chapter 8 review.

- **v0.27 — 2026-12-10:** Adds the mandatory Part I retrospective improvement and illustration harmonisation gate in §11.7.

- **v0.26 — 2026-12-10:** Records independently verified C01–C09 Exchange package and local platform results; preserves hosted and editorial acceptance gates.

- **v0.25 — 2026-12-10:** Records authorized reusable rendering consolidation C01–C09 and links its governing diagram and scope.

- **v0.24 — 2026-12-10:** Records owner authorization for O1–O2 corrective iteration.

- **v0.23 — 2026-12-10:** Records independent V01–V10 receipt and adoption gates O1/O2, reconciles unique section numbering.

- **v0.22 — 2026-12-10:** Integrates the Cloud Exchange/custody model, Chapter 6 binary-transfer accreditation, the reusable validator architecture and authorization of candidate V01–V10, with explanatory Mermaid diagrams.

- **v0.21 — 2026-12-10:** Records rendering environment authorization and gates; Cloud source preparation reported successful.

- **v0.20 — 2026-12-10:** Records approved explicit source preparation without upstream tracking for Cloud environments without a branch selector.

- **v0.19 — 2026-12-10:** Clarifies managed Cloud checkout identity and safe fresh-task recovery.

- **v0.18 — 2026-12-10:** Integrates the approved reusable hybrid illustration validation procedure and its operational diagrams into chapter closure.

- **v0.16 — 2026-12-01:** Requires a chapter-end references section in both languages and reader-facing author–date citations linked to stable entries in the consolidated bilingual bibliography; prohibits exposing internal TV-REF identifiers as in-text citations.

- **v0.13 — 2026-12-01:** Formalises mandatory parallel Spanish–English drafting and approval, unit-by-unit progression, cross-language conceptual-equivalence review, coordinated persistence, and immediate application to Chapter 4.
- **v0.14 — 2026-12-01:** Establishes a positive definition policy: introduce or clarify concepts when required by prior-chapter coverage or governing architecture and content specifications; distinguish canonical, explanatory and operational definitions; preserve bilingual equivalence and terminology governance.
- **v0.15 — 2026-12-01:** Clarifies that previously defined concepts should be linked to their glossary entry and/or earlier chapter explanation rather than redefined; permits focused operational analysis without repeating canonical definitions.


## Part II design decision — 2026-12-11

Owner approved enriched self-contained depth for Part II: concepts, principles, procedures, worked examples and exercises in the book; specialised advanced formalism in linked supplements; manipulable scenarios in Learning; complete operational templates in VALUE resource library. Supplements must not replace explanations needed to understand and apply the method. Preserve bilingual parity, source provenance and distinction between canonical functions and complementary techniques. Track all 17 transfers through drafting, review and verification.

Decision source: [approved transfer register](metadata/reviews/TV_CH_06_PART_II_TRANSFER_REGISTER_v0.1.md), commit `b8db09c7afa54ae06e357323c2a970fdc5e093f9`. No VALUE methodology change, scientific claim upgrade or publication authorised.


## Part II conceptual programme — owner approval 2026-12-11

Approved five didactic blocks (7–8, 9–11, 12–14, 15–16, 17), thirteen global learning objectives OA-II-01–13, seven transversal axes and integrated application outcome. See [complete approved programme, matrices and diagrams](metadata/reviews/TV_PART_II_CONCEPTUAL_PROGRAMME_v0.1.md). Chapter design and review must trace objectives and axes, preserve all 17 transfer obligations, bilingual parity and canonical VALUE boundaries. Blocks are didactic, not new formal divisions or mandatory lifecycle sequence. Step 3 approved; next step: narrative continuity. No publication or methodology change.

## Part II narrative continuity — owner approval 2026-12-27

Owner explicitly approved the [Part II narrative continuity design v0.1](metadata/reviews/TV_PART_II_NARRATIVE_CONTINUITY_v0.1.md), reviewed at `2230ecf41580e16dc737634114c97aadc9b1d28f`: thesis, chapter-to-chapter progression, five narrative threads, and the role of the single transversal fictional case TV-CASE-001. Preserve the existing five blocks, thirteen objectives, seven transversal axes, all 17 transfers and VALUE authority boundaries. Step 4 closed; proceed to step 5, reconciliation of sources, terminology and contents. Detailed chapter structure remains provisional; no manuscript drafting, methodological change, scientific upgrade or publication is authorised by this decision.

## Part II documentary reconciliation — owner approval 2026-12-27

The owner approved the design reconciliation and limited corrections on 2026-12-27. Terminology approval applies to the internal editorial scope only; preserve scientific and publication gates. Consolidated BM-06 now covers the 35 reference IDs used in Part I, with paired canonical anchors; preserve Chapter 6 legacy local anchors and approved wording. BM-06 remains draft for whole-book publication. Record bounded alternate consultation routes without replacing primary source identity. Step 5 closure requires remote verification; each later chapter must have a section-level source map, terminology fit and clear evidential scope before drafting.

Decision and source-check evidence: [TV-PART-II-RECONCILIATION-001](metadata/reviews/TV_PART_II_SOURCE_TERMINOLOGY_CONTENT_RECONCILIATION_v0.1.md), approved proposal at `01058008a4b55b3b84f27223fbd033e94e1e2df3`. No new scientific or methodological claim, manuscript drafting, web integration or publication is authorised.

Verification and closure (2026-12-27): correction commit `2d0903798f1ff903b7744bb60d63a763881d6d07` remotely verified, 12/12 file contents and blob identities exact; GitHub comparison confirms precisely the 12 intended files. P2-REC-001–003 and step 5 CLOSED within the approved documentary scope. Proceed to step 6; section-level source verification and separate publication gates remain open.

## Part II detailed structural stabilisation — owner approval 2026-12-27

Owner explicitly approved (“Sí”) [TV-PART-II-STRUCTURE-001](metadata/reviews/TV_PART_II_DETAILED_STRUCTURE_STABILISATION_v0.1.md), proposal commit `79e623dd6df568637d569cbe5f5d49f425354b2e`. Implement the approved 103 stable numbered scope units, paired section headings and Chapter 7–17 priorities without redesigning Part I or Part III. Apply native ES/EN authoring by corresponding unit; share scope not literal translations. Each chapter requires a source/terminology map and approved didactic design before drafting, with explicit objectives, self-contained enriched explanations, justified definitions (link prior canonical terms), examples, illustrations where beneficial, an application exercise with reasoned solution, synthesis/reflection and linked references. Conduct holistic rereading of the first paired draft for completeness, enriched self-contained character, fidelity to design and editorial quality. Preserve all 17 transfer obligations, provenance, source limitations and separate verification gates; deep internal units in 7.6, 12.5–6, 13.2/4/9, 14.2–3, 15.6 and 16.3 remain proposals within approved scope, to be detailed and sourced during chapter design. Neither methods nor manuscripts nor publication are approved by this structural decision. Proceed to Chapter 7 editorial preparation after remote reconciliation.
