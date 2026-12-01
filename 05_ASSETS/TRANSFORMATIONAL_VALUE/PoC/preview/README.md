# Local Learning preview prototype

**Status:** Existing scaffold extended for the integrated Chapters 1–3 preview; execution and visual validation remain pending.  
**Purpose:** Isolated, non-production, non-public technical preview of the first three canonical chapters in Spanish and English.  
**Candidate:** Existing Astro + Starlight scaffold. This is not a final production framework decision.

## Requirements

- Node.js 20.19+ or 22.12+
- npm
- Chromium available to Mermaid CLI / Puppeteer (the Mermaid CLI may download a compatible browser on first use)
- In GitHub Actions only, Mermaid CLI uses a dedicated Puppeteer config with `--no-sandbox` because the hosted Ubuntu runner does not provide a usable Chromium sandbox. Local runs retain Puppeteer's default sandbox.

## Run locally

From this directory:

```bash
npm install
npm run dev
```

For a production-mode local build:

```bash
npm run build
npm run preview
```

The preview is local. Do not deploy it or publish its output. The generator preserves canonical frontmatter, including `status: draft`, but does not add Starlight's `draft: true` exclusion flag. This allows the preview routes to be built without changing the manuscript's editorial status. The preview is not deployed or published.

## Source-of-truth behaviour

scripts/prepare-content.mjs reads the six canonical Chapter 1–3 Markdown manuscripts from the repository. It also resolves the linked bilingual glossary entries, the bibliography appendices, the linked learning resources and the diagram README referenced by the chapters.

It renders the existing diagram assets without changing their canonical Mermaid sources:
- TV-DIA-002 in Chapter 1 (and again in Chapter 3, where the registry associates it);
- TV-DIA-001 and TV-DIA-002 in Chapter 3;
- no diagram is invented for Chapter 2.

Generated files under src/content/docs/ and public/diagrams/ are disposable. Do not edit them manually or commit generated output. The Mermaid mobile variants change only the flow direction from LR to TB. The generated SVGs must be inspected to confirm that graph structure and labels remain intact.

The chapter prose is copied without editorial rewriting. The preview adds a private/not-published notice, language-specific diagram captions and accessible descriptions, and previous/next chapter links. It rewrites local Markdown links to the generated preview routes without changing the canonical manuscripts.

## Current limitations

- The first local build completed, but the result was incomplete: only the two language landing pages were generated because the generator added Starlight's `draft: true` flag to copied content. The flag has now been removed; a complete build and route verification remain pending.
- GitHub Actions will run the build on pushes to this branch. Because this repository is public, the workflow will not upload the rendered site as an artifact; doing so would make the preview downloadable by repository readers.
- A Starlight content schema extension preserves additional canonical TGCV metadata; actual parsing must be verified by a successful build.
- KaTeX rendering is configured through remark-math and rehype-katex, but inline and display equations have not been verified in a browser.
- The locale selector, generated chapter navigation and route behaviour must be checked in a browser.
- Linked glossary/reference/resource routes must be checked for completeness and correct anchors.
- SVG accessibility, diagram legibility, keyboard navigation, contrast and mobile layout remain unverified.

## Test record

Record actual command, runtime versions, exit status, browser/viewport, observations and defects in the PoC validation workspace. A successful build alone does not pass visual or accessibility criteria.
