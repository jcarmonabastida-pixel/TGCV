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

For an authorised local fallback, from this directory:

```bash
npm install
npm run dev
```

For a production-mode local build:

```bash
npm run build
npm run preview
```

The preview must not be deployed or published. The generator preserves canonical frontmatter, including `status: draft`, but does not add Starlight's `draft: true` exclusion flag. This allows preview routes to be built without changing the manuscript's editorial status.

## Source-of-truth behaviour

scripts/prepare-content.mjs reads the six canonical Chapter 1–3 Markdown manuscripts from the repository. It also resolves the linked bilingual glossary entries, the bibliography appendices, the linked learning resources and the diagram README referenced by the chapters.

It renders the existing diagram assets without changing their canonical Mermaid sources:
- TV-DIA-002 in Chapter 1 (and again in Chapter 3, where the registry associates it);
- TV-DIA-001 and TV-DIA-002 in Chapter 3;
- no diagram is invented for Chapter 2.

Generated files under src/content/docs/ and public/diagrams/ are disposable. Do not edit them manually or commit generated output. The Mermaid mobile variants change only the flow direction from LR to TB. The generated SVGs must be inspected to confirm that graph structure and labels remain intact.

The chapter prose is copied without editorial rewriting. The preview adds a private/not-published notice, language-specific diagram captions and accessible descriptions, and previous/next chapter links. It rewrites local Markdown links to the generated preview routes without changing the canonical manuscripts.

## Current limitations

- The preparation script copies the canonical `references/references.yml` registry unchanged to `public/references/references.yml`, making it available at `/references/references.yml` in the local preview. The YAML remains a data asset, not a Starlight content page.

- GitHub Actions run `46634238852` completed successfully on 2026-12-01 (commit `434361f6`). Astro/Starlight built 91 pages; Pagefind indexed 90 pages, 5,763 words and both languages. The workflow verified all six chapter routes and eight responsive SVG variants, and rejected duplicate content IDs.
- The workflow does not deploy the site or upload build artifacts. The rendered output remains on the ephemeral runner. Because the repository is public, do not treat source material in the repository as private.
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

Successful Actions runs: #26 (`46647111180`) and #27 (`46648024298`). Current automated checks cover six bilingual chapter routes, numbered sidebar section links and their anchors, the references YAML endpoint, no horizontal overflow at a 390px viewport, no browser page errors, eight responsive SVG files, duplicate content IDs, and byte-identical canonical references YAML. Screenshots from run #27 were visually inspected after the chapter index was moved above the general sidebar navigation.

This is not full PoC acceptance. Language switching, sequential chapter navigation, systematic glossary/bibliography/research-resource anchors, equation rendering, keyboard and semantic accessibility, complete diagram placement/description review, fault injection, and full source-blob traceability remain open. See `../LEARNING_PUBLISHING_POC_PLAN_v0.1.md` for the reconciled POC-01–POC-17 matrix.

The repository is public; only the generated preview is unpublished and the Actions screenshots are short-lived artifacts. Do not describe the source files as private.
