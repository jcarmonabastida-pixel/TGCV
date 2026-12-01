# Learning Publishing PoC — Integrated Chapters 1–3 Preview Plan

**Identifier:** TV-POC-LEARNING-001  
**Version:** 0.3  
**Date:** 2026-12-01  
**Status:** CURRENT PHASE ACCEPTED — FUNCTIONAL PREVIEW SUFFICIENT; FULL POC EXIT CRITERIA DEFERRED  
**Branch:** strategy/transformational-value-learning  
**Authority:** Master Architecture §22 — owner-approved scope expansion to Chapters 1–3  
**Related specifications:** Content Model & Editorial Workflow §15/§18; TGCV Web Learning Experience v0.2; Learning Publishing and Release Contract v0.2

> This version supersedes the Chapter 3-only scope in v0.1. It reuses and extends the existing Astro + Starlight scaffold; it does not recreate the PoC or authorise production implementation, public preview, publication, paid services or final framework selection.

---

## 1. Authorised objective

Build and inspect one temporary **local, non-production, non-public** preview of the first three canonical chapters as a continuous bilingual reading experience.

The preview includes:
- six canonical manuscripts: Chapters 1, 2 and 3 in Spanish and English;
- sequential chapter navigation and language pairing;
- existing glossary entries, bibliography appendices, linked research notes and diagram README resources required by chapter links;
- the diagrams already associated with/referenced by the chapters;
- desktop/mobile reading layouts, metadata, mathematical notation, links and accessibility.

This is a publishing and reader-experience test, not a substantive scientific review or a public release of three chapters.

## 2. Scope and canonical source inventory

All sources are read from the canonical strategy/transformational-value-learning branch. The current source blob identities recovered for the six manuscripts are:

| Content | Canonical path | Content ID / version | Blob SHA |
|---|---|---|---|
| Chapter 1 — ES | book/es/part-01-understanding-transformation/ch-01-pensar-en-sistemas.md | TV-CH-01 / 1.17 | de340ea356009249d465dea8221ba8e33dd7e3e9 |
| Chapter 1 — EN | book/en/part-01-understanding-transformation/ch-01-thinking-in-systems.md | TV-CH-01 / 1.17 | 83aed22d20a06e22816454f708ac55e2d69272b4 |
| Chapter 2 — ES | book/es/part-01-understanding-transformation/ch-02-transformacion-como-capacidad-del-sistema.md | TV-CH-02 / 0.3 | ca645dd975e9bc17f1ae209d2a81a5c90d13ce69 |
| Chapter 2 — EN | book/en/part-01-understanding-transformation/ch-02-transformation-as-a-system-capability.md | TV-CH-02 / 0.3 | a8f6d8ba6ad56e7a13644c0b96a44822554fa28b |
| Chapter 3 — ES | book/es/part-01-understanding-transformation/ch-03-espacio-de-transformaciones-accesibles.md | TV-CH-03 / 0.23 | 0793f2c5925f60ed34885021fda368c314c03239 |
| Chapter 3 — EN | book/en/part-01-understanding-transformation/ch-03-space-of-accessible-transformations.md | TV-CH-03 / 1.5 | d6c46866a04cda2f0d452788f362dce4b602f0f1 |

### 2.1 Linked resources and diagrams

The preview generator resolves the local Markdown dependencies used by these chapters:
- glossary entries linked from each language manuscript;
- the Spanish/English references and further-reading appendix, including cited anchors;
- Chapter 1's linked TV-DIA-002 README;
- Chapter 3's two linked research notes in both languages.

Existing diagram sources:
- TV-DIA-001: accessible transformation-space sequence, Spanish and English;
- TV-DIA-002: water-supply network relationships, Spanish and English.

| Diagram source | Blob SHA |
|---|---|
| TV-DIA-001 — ES | 8e42c3e3aa6ab94001d3b4f647339f95f433f630 |
| TV-DIA-001 — EN | 19c3fb4374abadc1334c4f498e20f0d4600f9a41 |
| TV-DIA-002 — ES | f487d1df35b846843a85c8a5ad5ecc84a9726121 |
| TV-DIA-002 — EN | 7b3819de59e5b260ff37a1c76b2063d2835c7fdd |

The content registry blob recovered for the initial source inventory was `76a19267a0745d42da7dffae46f64ae8549104f3`. Re-fetch the registry and diagram source identities at execution time and pin the resulting source commit; the values above are preparation-time provenance, not a substitute for a commit-pinned build.

Diagram placement in the preview:
- Chapter 1: TV-DIA-002;
- Chapter 2: no diagram is added;
- Chapter 3: TV-DIA-001 and TV-DIA-002.

The preview may reuse the same diagram in more than one chapter where the canonical material associates it. No new diagram or substantive chapter content is invented.

### 2.2 Source-state boundary

All six manuscripts currently carry status draft. This is expected for a private working preview. The generator marks disposable preview copies as Starlight drafts and displays a clear private/not-published notice. This PoC does not change manuscript status, approve any chapter, or permit a public partial-book release.

## 3. Existing implementation reused

The PoC reuses PoC/preview/ (Astro + Starlight) and extends its existing prepare-content.mjs generator.

Changes in scope:
- replace the Chapter 3-only source array with the six paired Chapter 1–3 manuscripts;
- generate three ordered chapter pages per language;
- resolve chapter-local Markdown links to generated glossary, references, diagram and learning-resource routes;
- render the existing diagram sources in their correct language and chapter locations;
- add previous/next chapter links and explicit private-preview notices;
- preserve canonical chapter prose and metadata; all generated pages and SVGs remain disposable and ignored by Git.

No separate project, new framework or production site is created.

## 4. Provisional presentation text for diagrams

These captions and accessible descriptions are preview-level presentation fixtures. They do not alter canonical diagram metadata or manuscript content.

### TV-DIA-001

**ES caption:** De las condiciones del sistema al siguiente espacio de transformaciones accesibles.  
**ES accessible description:** El diagrama muestra que el estado del sistema y sus condiciones relevantes permiten evaluar el espacio de transformaciones accesibles. Una transformación accesible puede realizarse o no. Si se realiza, modifica el estado del sistema; junto con las nuevas condiciones, ese estado sirve para evaluar el siguiente espacio accesible. Se distinguen accesibilidad, realización, trayectoria, resultado y valor.

**EN caption:** From system conditions to the next accessible transformation space.  
**EN accessible description:** The diagram shows how system state and relevant conditions inform the assessment of the accessible transformation space. An accessible transformation may or may not be realised. If realised, it changes the system state; together with the next relevant conditions, that state informs the assessment of the next accessible space. Accessibility, realisation, trajectory, outcome and value are distinguished.

### TV-DIA-002

**ES caption:** Relaciones y estructura de una red de suministro de agua.  
**ES accessible description:** El diagrama representa una red de suministro de agua formada por depósito, tratamiento, estación de bombeo, red de distribución y zonas de consumo. También muestra mediciones, sensores, supervisión y control, órdenes y ajustes de válvulas, así como dependencias externas de energía y mantenimiento.

**EN caption:** Relationships and structure in a water supply network.  
**EN accessible description:** The diagram represents a water-supply network consisting of a reservoir, treatment, a pumping station, a distribution network and demand zones. It also shows measurements, sensors, monitoring and control, commands and valve adjustments, as well as external dependencies on electricity and maintenance.

## 5. Test matrix

| ID | Test | Expected result | Status |
|---|---|---|---|
| POC-01 | Load all six chapter manuscripts | Three chapter routes per language are generated and return successfully | **PASS** — Actions runs #26/#27 |
| POC-02 | Pair language counterparts | Each ES chapter switches to its EN counterpart and vice versa | NOT RUN |
| POC-03 | Sequential reading | Previous/next links connect Chapters 1 → 2 → 3 without broken routes | NOT RUN |
| POC-04 | Navigation/sidebar | Chapter order and language context are clear; numbered section links resolve | **PARTIAL** — numbered index and anchors verified; full navigation/language pairing not yet tested |
| POC-05 | Glossary links | All linked chapter terms resolve to the matching language entries | NOT RUN |
| POC-06 | Bibliography links | Chapter citations resolve to the correct anchors in the matching language appendix | NOT RUN |
| POC-07 | Other linked resources | TV-DIA-002 README and Chapter 3 research notes resolve | **PARTIAL** — references YAML endpoint verified; other resource links not systematically checked |
| POC-08 | Diagram rendering | TV-DIA-002 appears in Chapters 1 and 3; TV-DIA-001 appears in Chapter 3; no diagram is invented for Chapter 2 | **PARTIAL** — eight responsive SVG files verified and page screenshots inspected; placement/content not yet audited against the matrix |
| POC-09 | Diagram language and accessibility | Correct language-specific source, caption and accessible description | **PARTIAL** — bilingual SVG variants exist; captions and accessible descriptions not yet systematically asserted |
| POC-10 | Mathematical notation | Inline and display equations render correctly | NOT RUN |
| POC-11 | Desktop layout | Reading column, navigation, figures and links are usable | **PARTIAL** — desktop screenshots visually inspected; complete layout/link usability review remains |
| POC-12 | Mobile layout | Navigation and reading content work without horizontal prose overflow; diagrams remain legible | **PARTIAL** — 390px viewport has no horizontal overflow and screenshot inspected; diagram legibility not fully assessed |
| POC-13 | Keyboard and semantic accessibility | Heading order, focus, language metadata and image descriptions are usable | NOT RUN |
| POC-14 | Metadata and draft boundary | Content IDs, language, title and draft status are preserved; preview is unmistakably private | **PARTIAL** — build/schema and private-preview presentation verified; full metadata assertions remain |
| POC-15 | Fault injection: remove a language counterpart in a disposable fixture | Pairing validation fails with an explicit diagnostic | NOT RUN |
| POC-16 | Fault injection: break an internal link in a disposable fixture | Link validation fails with an explicit diagnostic | NOT RUN |
| POC-17 | Source traceability | Report identifies source commit and source blob identities for all six chapters | NOT RUN |

A test is marked PASS only after the actual build/rendered result and relevant output are inspected. Code changes and specifications alone do not constitute a test PASS.

## 6. Execution status and evidence boundary

The prototype has been built and browser-checked through GitHub Actions on the strategy branch. Relevant successful runs include #26 (`46647111180`, commit `4d492048`) and #27 (`46648024298`, commit `a404a215`). The browser check verifies all six chapter routes, the numbered section index and its anchors, the references YAML response, absence of horizontal overflow at a 390px viewport, and absence of browser page errors. The workflow also checks the eight responsive SVG files, duplicate content IDs and byte-identical references YAML.

Runs #26 and #27 generated temporary screenshots for desktop chapter pages and the Spanish Chapter 1 mobile view. These were visually inspected; the chapter index was moved before the general Starlight sidebar navigation and then re-captured in run #27. Screenshots are retained only as one-day GitHub Actions artifacts.

This evidence does **not** satisfy the full POC-01–POC-17 matrix. The statuses above distinguish PASS from PARTIAL and NOT RUN. In particular, systematic bilingual switching, sequential navigation, glossary/bibliography/resource anchors, equation rendering, keyboard/semantic accessibility, fault injection and complete source-blob traceability remain open.

The current workflow performs no deployment. The preview remains a non-production build on an ephemeral runner; the public repository itself is not private. No canonical manuscript prose, draft status or scientific claims have been changed by this PoC.
## 7. Explicit boundaries

Permitted:
- extend the existing local preview scaffold for Chapters 1–3;
- generate disposable preview pages and diagram exports;
- inspect the bilingual reading experience and linked resources;
- use temporary fault-injection fixtures in a disposable copy;
- record commands, versions, outcomes and defects.

Not permitted:
- adding Chapter 4 or later chapters to this PoC;
- production website implementation, migration or launch;
- public hosting, public indexing or an open preview URL;
- paid services, subscriptions or domain registration;
- final framework selection;
- changing canonical chapter prose, diagrams, registry entries or scientific claims as part of this PoC;
- treating the three-chapter preview as a public release or as evidence that the whole book is ready.

## 8. Exit criteria

The PoC is complete only when:
- mandatory tests POC-01–POC-17 have inspected outcomes;
- defects are recorded and classified as content, metadata, link, renderer, accessibility or environment issues;
- all generated files remain disposable and canonical sources remain unchanged;
- exact source commit, tool versions, commands and output identities are recorded;
- limitations and unresolved issues are explicit;
- a short evaluation states whether the existing approach is suitable for the next design decision, without selecting the final framework by default.

Completion does not authorise production implementation, migration, public release or final framework selection.

## 9. Current-phase acceptance decision — 2026-12-01

**Owner decision:** The current phase is accepted as complete for its bounded objective: provide and inspect a working, bilingual, local browser preview of Chapters 1–3. The preview has been run locally by the owner, and the interactive reading experience is considered sufficient to proceed to the next project activity. The successful GitHub Actions browser validation in run [#46](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/46668053834) confirms the automated checks recorded in that run.

This is a **phase-specific acceptance**, not a declaration that every POC-01–POC-17 exit criterion has passed. The uncompleted or partial items in the test matrix remain accurately classified; they are deferred and must not be silently relabelled PASS.

The owner noted three presentation differences during local browser inspection:
- The left navigation does not expose glossary and references entries.
- The right-hand contextual navigation panel is not displayed.
- The chapter index is not fully expanded across all three chapters.

These are **optional presentation alternatives**, not defects, mandatory requirements, or outstanding acceptance criteria. The current preview's navigation and layout are a valid implementation for this PoC. When the definitive website is designed, the project may retain this presentation or choose any of these alternatives if they better serve the intended reading experience. No decision is made now and no additional PoC iteration is required for them. No production implementation, public preview, publication, deployment, final framework selection or broader accessibility/editorial approval is authorised by this phase acceptance.

The next activity may proceed without reopening this preview to address these optional design choices. Any later publication or production decision must independently review the applicable content, link, accessibility, legal, technical and release criteria; the three presentation alternatives above are not mandatory gates.

## 10. Change history

- **v0.1 — 2026-12-01:** Initial bounded Chapter 3 preview source-readiness plan.
- **v0.2 — 2026-12-01:** By explicit owner approval, expands the same PoC to an integrated bilingual preview of Chapters 1–3, reusing the existing Astro + Starlight scaffold and canonical linked resources; replaces the Chapter 3-only test matrix.
- **v0.3 — 2026-12-01:** Records owner acceptance of the current functional-preview phase, the three optional presentation alternatives noted for future design consideration, and the distinction between phase acceptance and the still-incomplete full POC-01–POC-17 exit criteria.
