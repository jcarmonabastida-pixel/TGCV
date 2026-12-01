# Local Learning preview prototype

**Status:** Integrated bilingual Chapters 1–3 preview build passes in GitHub Actions; browser-based visual and accessibility validation remain pending.  
**Purpose:** Isolated, non-production preview build of the first three canonical chapters in Spanish and English. The generated site is not deployed or published; source visibility remains governed by the public repository.  
**Candidate:** Existing Astro + Starlight scaffold. This is not a final production framework decision.

## Requirements

- Node.js 20.19+ or 22.12+
- npm
- Chromium available to Mermaid CLI / Puppeteer (the Mermaid CLI may download a compatible browser on first use)
- In GitHub Actions only, Mermaid CLI uses a dedicated Puppeteer config with `--no-sandbox` because the hosted Ubuntu runner does not provide a usable Chromium sandbox. Local runs retain Puppeteer's default sandbox.

## Preferred execution and local fallback

GitHub Actions is the preferred execution environment for this PoC. The workflow on `strategy/transformational-value-learning` builds the preview, checks the six chapter routes and generated assets, runs browser checks, and retains temporary screenshots as a one-day Actions artifact. It does not deploy the site. Use local execution only when Actions cannot perform a required inspection or diagnostic adequately, and record the reason.

## Open the interactive preview in your browser

From this directory in WSL, run:

```bash
npm install
npm run dev -- --host 0.0.0.0
```

Then open **http://localhost:4321/** in your Windows browser. The preview serves both languages:

- Spanish: `http://localhost:4321/es/`
- English: `http://localhost:4321/en/`

Open any of the three chapter links and inspect the index, equations, diagrams and navigation in context. The development server watches the source files; stop it with `Ctrl+C`. This is a local, unpublished preview, not a deployment.

For a production-mode local build:

```bash
npm run build
npm run preview
```

The preview must not be deployed or published. The generator preserves canonical frontmatter, including `status: draft`, but does not add Starlight's `draft: true` exclusion flag. This allows preview routes to be built without changing the manuscript's editorial status.

## Source-of-truth behaviour

scripts/prepare-content.mjs reads the six canonical Chapter 1–3 Markdown manuscripts from the repository. It also resolves the linked bilingual glossary entries, the bibliography appendices, the linked learning resources and the diagram README referenced by the chapters.

It renders the existing diagram assets without changing their canonical Mermaid sources and inserts each figure at a contextual anchor in the copied chapter:
- TV-DIA-002 in Chapter 1, immediately after the paragraph introducing the simplified water-network diagram;
- TV-DIA-001 in Chapter 3, immediately after the analytical sequence defining the temporal evolution of the accessible transformation space;
- TV-DIA-002 in Chapter 3, immediately after the fictional water-network exercise is introduced and before its assessment table;
- no diagram is inserted in Chapter 2.

Generated files under src/content/docs/ and public/diagrams/ are disposable. Do not edit them manually or commit generated output. The Mermaid mobile variants change only the flow direction from LR to TB. The generated SVGs must be inspected to confirm that graph structure and labels remain intact.

The chapter prose is copied without editorial rewriting. Diagram placement is defined only in the preview generator through stable text anchors; the canonical manuscripts are not modified. The preview adds a private/not-published notice, language-specific diagram captions and accessible descriptions, and previous/next chapter links. It rewrites local Markdown links to the generated preview routes without changing the canonical manuscripts.

## Current limitations

- The preparation script copies the canonical `references/references.yml` registry unchanged to `public/references/references.yml`, making it available at `/references/references.yml` in the local preview. The YAML remains a data asset, not a Starlight content page.

- GitHub Actions run `46634238852` completed successfully on 2026-12-01 (commit `434361f6`). Astro/Starlight built 91 pages; Pagefind indexed 90 pages, 5,763 words and both languages. The workflow verified all six chapter routes and eight responsive SVG variants, and rejected duplicate content IDs.
- The workflow does not deploy the site or upload screenshots or build artifacts. The rendered output remains on the ephemeral runner. Because the repository is public, do not treat source material in the repository as private.
- A Starlight content schema extension preserves additional canonical TGCV metadata; actual parsing must be verified by a successful build.
- KaTeX rendering is configured through remark-math and rehype-katex, but inline and display equations have not been verified in a browser.
- The locale selector, generated chapter navigation and route behaviour must be checked in a browser.
- Linked glossary/reference/resource routes and their anchors still need systematic link validation.
- The sitemap integration reports that `site` is unset and skips sitemap generation. This is intentional until a canonical public URL is approved.
- SVG accessibility, diagram legibility, keyboard navigation, contrast and mobile layout remain unverified.

## Test record

**Build record:** GitHub Actions run `46634238852`; Node.js 22; `npm install --no-audit --no-fund`; `npm run build`; exit status 0; six chapter routes and eight responsive SVG files verified; no deployment or artifact upload.

**Outstanding validation:** Browser/viewport rendering, equations, locale selector, navigation, linked-route anchors, SVG accessibility, keyboard navigation, contrast and mobile layout. A successful build alone does not pass visual or accessibility criteria.

## Current validation record

Previous successful Actions runs validated bilingual routes, numbered sidebar section links, responsive layouts, language switching and sequential navigation. The current browser test additionally checks that all four bilingual figure instances appear after their intended contextual paragraphs, rather than at the end of the chapter. It performs no screenshot capture.

This is not full PoC acceptance. Systematic glossary/bibliography/research-resource anchors, equation rendering, keyboard and semantic accessibility, human editorial review of diagram legibility and placement, fault injection, and full source-blob traceability remain open. The interactive browser preview is intended for that human review. See `../LEARNING_PUBLISHING_POC_PLAN_v0.1.md` for the reconciled POC-01–POC-17 matrix.

The repository is public; only the generated preview is unpublished and the Actions screenshots are short-lived artifacts. Do not describe the source files as private.
