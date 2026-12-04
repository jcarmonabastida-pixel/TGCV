# TGCV — Learning Experience Specification

**Identifier:** TGCV-WEB-LEARNING-EXP-001  
**Version:** 0.2  
**Date:** 2026-12-01  
**Status:** EXPERIENCE DESIGN — WORKING SPECIFICATION  
**Branch:** `strategy/tgcv-web-master`  
**Parent documents:** Web Master Brief v2.2; Web Information Architecture v3.9; Web Content Blueprint v5.0; Learning Publishing Contract v0.1  
**Book authorities:** Learning Master Architecture v0.9; Content Model & Editorial Workflow v0.9; Detailed Table of Contents v0.4

> This document specifies the reader experience for the Learning destination. It authorises experience and content planning only. It does not select a web framework, authorise production implementation, publish book content, or alter scientific or VALUE methodological governance.

---

## 1. Purpose and product boundary

**Learning** is the public reading and knowledge-navigation environment for the complete reference work *TRANSFORMATIONAL VALUE — Understanding, Designing and Realizing Value in Changing Systems*.

It combines:
- the coherence and progressive reading experience of an online technical book;
- the navigability and cross-linking of a documentation environment;
- a bilingual reference experience with glossary, references and stable content links;
- a transparent route for readers to suggest corrections and improvements after launch.

Learning is not:
- a course catalogue, academy or learning-management system;
- a community platform, member directory or events programme;
- ValueLabOS or a feature of ValueLabOS;
- a public repository browser or a substitute for the canonical GitHub source.

The canonical manuscripts and their metadata remain version-controlled in GitHub. The website renders or builds the reader experience from those canonical sources.

## 2. Publication model — non-negotiable

The publication unit is **the complete book edition**.

- Spanish and English are parallel, complete editions and launch together.
- No chapter, part or partial batch is publicly released while the rest of the book is unfinished.
- Chapters may be drafted, reviewed, corrected and marked internally ready one by one.
- Website architecture, navigation, templates, metadata, publishing pipeline, accessibility and responsive behaviour may be prepared in parallel.
- Any preview containing manuscript content must remain non-public and access-controlled until the whole-book release decision.
- The initial public edition may be explicitly labelled as a work in progress and invite community review; that status does not imply scientific validation, external approval or community endorsement.

A coordinated launch requires the complete Spanish and English manuscripts, front matter, back matter, glossary, references, required assets, links and edition metadata to pass the whole-book readiness checks in the governing Content Model.

## 3. Navigation and information hierarchy

### 3.1 Working top-level placement

The current working proposal places **Learning immediately after Explore** in the TGCV top-level navigation:

```text
TGCV
├── Explore
├── Learning
│   ├── About this book
│   ├── How to use this book
│   ├── Part I — Understanding Transformation
│   │   ├── Chapter 1
│   │   ├── Chapter 2
│   │   └── …
│   ├── Part II — Designing Value
│   │   └── …
│   ├── Part III — Evolving Value
│   │   └── …
│   ├── Glossary
│   ├── References
│   └── How to contribute feedback
├── Research
├── Systems Engineering
├── Transformational Intelligence
├── Value Construction
├── Labs & Applications
├── About
└── Contact
```

This placement is a working proposal recorded in the Learning Master Architecture decision register as pending author confirmation. The book hierarchy follows the current Detailed TOC and must be generated from canonical content metadata, not maintained as a second independent manual list.

### 3.2 Book hierarchy

The reader can navigate through:
1. Book-level front matter.
2. Three parts.
3. Chapters within each part.
4. Sections within each chapter.
5. Shared reference resources: glossary and bibliography.

Each chapter and section has a stable content identity. The public route scheme and exact URL slugs are deferred to the technical publishing design; URLs must remain stable across ordinary content edits and language switching.

## 4. Core reader layout

### 4.1 Desktop

The preferred desktop pattern has three functional zones:

**A. Persistent book navigation**
- Hierarchical index of front matter, parts, chapters and shared resources.
- Expand/collapse parts and chapters.
- Clear active chapter/section state.
- Current reading position indicated without relying on colour alone.
- Search access and a compact language selector.
- Collapsible panel to preserve reading width.

**B. Main reading column**
- Breadcrumbs: Learning → Part → Chapter.
- Chapter/section title and concise introductory context.
- Main content with semantic heading hierarchy.
- Definitions, examples, diagrams, tables, exercises, reflection questions and references using consistent content patterns.
- Previous/next navigation at the end of a chapter or section, respecting the canonical TOC order.

**C. Contextual navigation**
- Optional table of contents for the current page.
- Anchor links to section headings.
- Related glossary terms and references where useful.
- The contextual panel may be omitted on narrower screens or short pages.

### 4.2 Mobile and narrow screens

- The book navigation becomes an accessible drawer or equivalent compact navigation.
- The current chapter and section remain visible in the reading context.
- Previous/next controls remain easy to reach.
- The contextual table of contents becomes a compact expandable control.
- No horizontal scrolling is required for ordinary prose; wide tables and diagrams need responsive alternatives.
- Keyboard, touch and assistive-technology operation must be supported.

### 4.3 Reading typography and content patterns

- Prioritise legibility, line length, spacing and clear heading hierarchy.
- Use semantic patterns for canonical definitions, examples, notes, limitations, exercises, reflection questions and references.
- Do not use colour as the sole indicator of epistemic or editorial status.
- Diagrams require meaningful alternative text or an adjacent explanation.
- Mathematical notation must remain readable and accessible.
- Footnotes and citations must be navigable without losing the reader's place.

## 5. Global Learning utilities

The Learning environment should provide:

- **Book search:** searches the complete published book, glossary and references; results identify language, part, chapter and section.
- **Language switch:** takes the reader to the equivalent location in the other complete language edition where a corresponding content ID exists. If exact section equivalence is not possible, route to the nearest meaningful counterpart and disclose the difference.
- **Glossary:** opens the canonical glossary entry and provides links back to relevant chapters.
- **References:** provides stable bibliographic records and links from in-text citations.
- **Breadcrumbs:** show the reader's position within the book.
- **Version information:** display the book edition, page/content revision where useful, publication date and last-updated date.
- **Progressive navigation:** previous/next chapter or section and return to the part overview.

Search, glossary and references must operate across the whole published edition. Do not expose unfinished manuscript content in public search indexes.

## 6. Bilingual behaviour

Spanish and English are original editorial versions, not a source text and its translation.

- Both complete editions launch together.
- A shared language-neutral content ID links corresponding ES/EN units.
- Language-specific URLs and files remain distinct.
- Language switching should preserve the reader's location and, where possible, the section anchor.
- Search results must identify their language and avoid silently mixing near-duplicate bilingual results.
- Terminology, glossary links, references, diagrams and captions must be checked across both editions.
- A language selector must not imply that a counterpart is complete if it is not.

No public launch occurs while either complete language edition remains materially incomplete.

## 7. Edition identity and status

At book level, display:
- official book title and subtitle;
- edition identifier;
- publication date;
- current editorial status;
- concise statement that the work is evolving and welcomes community review;
- link to the edition's change history.

Suggested first-release status wording:

**First public edition — work in progress; community review welcome.**

This wording describes editorial maturity only. It must not be interpreted as scientific validation, formal peer review, independent endorsement or proof of the claims discussed in the book.

Chapter-level revision dates may be shown where useful, but they must not create the impression that chapters are separate public releases.

## 8. Community feedback and contribution

The first public edition should invite readers to:
- report factual, typographical or conceptual errors;
- suggest clearer explanations or examples;
- propose additional references;
- identify ES/EN inconsistencies;
- suggest improvements to diagrams, exercises or navigation;
- offer alternative interpretations or counterarguments.

The feedback experience must distinguish:
1. Editorial and language suggestions.
2. Terminology and glossary proposals.
3. Bibliographic/source corrections.
4. Conceptual or technical comments.
5. Scientific or methodological claims that must remain subject to the relevant TGCV or VALUE governance.

A contribution is a proposal until the author/editor reviews and accepts it. Comments and contributor participation do not automatically constitute endorsement or independent validation.

At launch, provide a visible and functional feedback route. GitHub may support detailed issue/PR workflows, but the public experience must not assume every reader is a GitHub user. A non-technical route (for example, a monitored web form or contact channel) must be selected and tested, with proportionate privacy information, before the feedback invitation is activated. Do not publish a dead link or unmonitored form.

## 9. Accessibility, performance and quality

The experience must be:
- responsive across desktop, tablet and mobile;
- keyboard navigable with visible focus;
- compatible with screen readers and semantic document structure;
- sufficiently contrasted and not colour-dependent;
- usable at browser zoom and with text resizing;
- designed for fast reading and predictable navigation;
- robust for diagrams, equations, tables, citations and long chapters;
- indexable and shareable through stable canonical URLs after publication.

Test at minimum:
- chapter navigation and previous/next sequence;
- sidebar behaviour and mobile drawer;
- language switching at book, chapter and section levels;
- search and glossary/reference links;
- deep links and browser back/forward behaviour;
- accessibility of headings, focus, tables, diagrams and mathematical notation;
- rendering of long chapters and wide content.

## 10. Content-source and publishing principles

The detailed source-to-publication process, whole-book release gate, release manifest and deployment/rollback requirements are specified in `06_WEB/TGCV_WEB_LEARNING_PUBLISHING_CONTRACT_v0.1.md`.

- GitHub Markdown manuscripts and structured metadata remain canonical.
- The website is a rendered/publication surface, not the only copy of the book.
- Stable content IDs connect language variants, glossary entries, references and assets.
- The publishing pipeline must build from an identified Git commit and record the source commit in the edition manifest.
- A release manifest identifies all included content IDs, language files, source versions, shared assets, references, licences, edition identifier and publication date.
- A failed build, missing language counterpart, broken canonical link or material rights issue blocks the complete release until resolved.
- Ordinary post-launch corrections follow the documented contribution and change process and are recorded in the book's change history.

## 11. Explicitly out of scope for the first release

- User accounts, reader profiles or saved reading progress.
- Certificates, quizzes or learning-management functionality.
- Course enrolment, cohorts or instructor workflows.
- A social network, member directory, forums or events platform.
- AI-generated personalised learning paths.
- A graph visualisation of the knowledge model.
- ValueLabOS integration or dependency.
- Public access to incomplete chapter previews.
- Framework-specific technical implementation decisions in this experience document.

## 12. Decisions deferred

| ID | Decision | Current position |
|---|---|---|
| LEX-01 | Exact Learning navigation position | Working proposal: immediately after Explore; author confirmation pending |
| LEX-02 | URL and locale route pattern | Defer to technical publishing design; stable bilingual routes required |
| LEX-03 | Search implementation | Requirement established; technology deferred |
| LEX-04 | Public feedback endpoint | Must be functional at launch; choose monitored non-technical route and GitHub workflow before activation |
| LEX-05 | Final visual design and typography | Defer to visual design phase |
| LEX-06 | Publishing framework | Defer; this specification is framework-neutral |
| LEX-07 | Release-manifest implementation | Required for whole-book release; schema and automation to be specified |

## 13. Acceptance criteria for the experience design

The Learning experience design is sufficiently specified when:
- its role and boundaries are consistent with the TGCV website architecture;
- the complete bilingual book is the sole initial publication unit;
- the navigation and page hierarchy derive from canonical TOC/content metadata;
- desktop and mobile reading patterns are defined;
- language switching, search, glossary, references and version display have explicit requirements;
- a functional community feedback route is a launch requirement without implying an existing organised community;
- accessibility and quality checks are testable;
- deferred technical and editorial decisions are explicit;
- no production implementation or public release is implied by this specification.

## 14. Change history

- **v0.1 — 2026-12-01:** Initial framework-neutral Learning experience specification for the complete bilingual book, including whole-book release, reader navigation, bilingual behaviour, feedback, accessibility and source/publishing requirements.


## 14. Change history

- **v0.2 — 2026-12-01:** Synchronises parent-document versions and links the framework-neutral Learning Publishing and Release Contract.
