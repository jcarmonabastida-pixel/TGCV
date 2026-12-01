# Learning preview prototype

**Status:** Integrated bilingual Chapters 1–3 preview. Automated build and browser validation run in GitHub Actions; human editorial inspection is performed in the interactive local browser preview.

**Purpose:** Isolated, non-production preview of the first three canonical chapters in Spanish and English. The site is not deployed or published. The repository itself is public.

## Requirements

- Node.js 20.19+ or 22.12+
- npm
- Chromium available to Mermaid CLI / Puppeteer (the Mermaid CLI may download a compatible browser on first use)
- In GitHub Actions only, Mermaid CLI uses a dedicated Puppeteer config with `--no-sandbox`; local runs retain Puppeteer's default sandbox.

## Automated and human inspection

GitHub Actions is the preferred environment for reproducible build and automated browser checks. The workflow verifies six bilingual chapter routes, numbered section indexes and anchors, language switching, previous/next navigation, internal resources, references YAML, responsive SVG assets, contextual diagram placement, duplicate IDs and mobile overflow. It does not deploy the site and does not create or retain screenshots.

For human reading and visual inspection, use the interactive local preview below. This is the intended way to review the book in a real browser; it is not a deployment.

## Open the interactive preview in your browser

From this directory in WSL, run:

```bash
npm install
npm run dev -- --host 0.0.0.0
```

Then open **http://localhost:4321/** in your Windows browser.

- Spanish: `http://localhost:4321/es/`
- English: `http://localhost:4321/en/`

Open the three chapters from either landing page. Inspect the sidebar index, equations, diagrams, captions, language selector and chapter navigation in context. The development server watches source files; stop it with `Ctrl+C`.

For a production-mode local build, if needed:

```bash
npm run build
npm run preview
```

Do not deploy or publish this preview. The generator preserves canonical frontmatter, including `status: draft`, and does not add Starlight's `draft: true` exclusion flag.

## Source and diagram placement

`scripts/prepare-content.mjs` reads the six canonical Chapter 1–3 Markdown manuscripts, linked bilingual glossary entries, bibliography appendices, learning resources and diagram definitions. Generated files under `src/content/docs/` and `public/diagrams/` are disposable; do not edit or commit them manually.

Existing Mermaid sources are rendered without changing their canonical files. The preview inserts the figures at contextual anchors in the generated copies:

- **Chapter 1 — TV-DIA-002:** immediately after the paragraph introducing the simplified water-supply network diagram.
- **Chapter 3 — TV-DIA-001:** immediately after the analytical sequence describing the temporal evolution of the accessible transformation space.
- **Chapter 3 — TV-DIA-002:** immediately after the fictional water-network exercise is introduced and before its assessment table.
- **Chapter 2:** no diagram is assigned.

The placement anchors are configured in the preview generator, not in the canonical manuscripts. Chapter prose and editorial metadata remain unchanged. The generator adds the private/not-published notice, language-specific captions and accessible descriptions, and previous/next chapter links. It rewrites local Markdown links to generated preview routes.

The mobile Mermaid variants change only the flow direction from LR to TB. Human inspection should confirm that labels remain legible and graph structure remains understandable on desktop and mobile.

## Current limitations

- The canonical `references/references.yml` is copied unchanged to `public/references/references.yml`; it is a data asset, not a Starlight content page.
- KaTeX is configured through remark-math and rehype-katex; visual rendering still requires human browser review.
- Systematic glossary, bibliography and research-resource anchor coverage remains in progress.
- SVG accessibility, keyboard and semantic accessibility, contrast, diagram legibility and complete editorial presentation require human review.
- Sitemap generation is intentionally skipped while no canonical public URL is approved.
- The workflow does not deploy the site or upload screenshots/build artifacts. Its runner output is ephemeral.

## Validation record

The automated browser test checks all six chapter pages. It verifies all four bilingual figure instances appear after their intended contextual paragraphs, not at the end of the chapter. It also checks the sidebar index, section anchors, language counterparts, previous/next navigation, generated internal resource routes, references YAML, browser errors and mobile horizontal overflow.

This is not full PoC acceptance. Human editorial review, systematic linked-resource anchors, equation rendering, accessibility, fault injection and full source-blob traceability remain open. See `../LEARNING_PUBLISHING_POC_PLAN_v0.1.md` for the reconciled POC-01–POC-17 matrix.
