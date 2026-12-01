# TGCV — Learning Publishing and Release Contract

**Identifier:** TGCV-WEB-LEARNING-PUB-001  
**Version:** 0.1  
**Date:** 2026-12-01  
**Status:** FRAMEWORK-NEUTRAL PUBLISHING DESIGN — WORKING SPECIFICATION  
**Branch:** `strategy/tgcv-web-master`  
**Parent documents:** Web Master Brief v2.1; Web Information Architecture v3.8; Web Content Blueprint v4.9; Learning Experience v0.1  
**Book authorities:** Learning Master Architecture v0.9; Detailed TOC v0.4; Content Model & Editorial Workflow v0.9

> This contract specifies the publishing boundary and release controls for Learning. It does not select a framework, create or run a publishing workflow, authorise production implementation, grant licences, or authorise public release.

---

## 1. Purpose

Define how the complete bilingual *TRANSFORMATIONAL VALUE* book is to be transformed from canonical GitHub manuscripts and metadata into a reproducible, traceable and accessible website publication.

The contract protects five invariants:

1. **GitHub is canonical.** The website is a generated publication surface, never the sole authoring source.
2. **The book is published as a whole.** Spanish and English are released together; no chapter, part or partial batch is exposed as a public book release.
3. **A release is immutable and identifiable.** Every public edition maps to an exact source commit, content inventory and build output.
4. **No draft leakage.** Draft or incomplete content must not enter a public build, search index, sitemap or publicly accessible preview.
5. **The release is atomic.** The complete bilingual edition passes one release gate and is deployed as one coherent unit, with rollback to the previous complete edition.

## 2. Canonical inputs and source precedence

The publication process reads, but does not silently rewrite, the following canonical inputs from a pinned Git commit:

| Input | Purpose |
|---|---|
| `TRANSFORMATIONAL_VALUE_DETAILED_TOC_v0.1.md` | Expected book structure and ordering |
| `metadata/content-registry.yml` | Language-neutral content IDs, paths, types, titles, status and relationships |
| Chapter and front/back-matter Markdown | Canonical reader-facing prose and metadata |
| `metadata/terminology.yml` and paired glossary files | Canonical terms and bilingual definitions |
| `references/references.yml` and reference appendices | Bibliographic records and reader-facing references |
| Asset registry entries and source files | Diagrams, captions, alt text and asset provenance |
| Editorial review/readiness records | Evidence of author self-review and resolved material issues |
| Rights/licensing decisions and notices | Publication permission and attribution obligations |

The TOC defines the intended structure; the content registry identifies actual content files and stable IDs. Neither is silently treated as a substitute for the other. The build must reconcile them and report differences.

No empty chapter or placeholder file is required to satisfy the planned TOC. A missing planned chapter is an incomplete book, not a file to be generated automatically.

If an input is absent, malformed or contradictory, the build reports a validation failure. It must not infer a replacement path, invent a content ID, or silently omit a required chapter.

## 3. Source pinning and reproducibility

Every build is tied to an immutable Git commit, not a moving branch name.

The build record must identify:
- repository: `jcarmonabastida-pixel/TGCV`;
- source branch at build time;
- full source commit SHA;
- versions and content hashes of the TOC, content registry, terminology registry and reference registry;
- publishing-contract version;
- build-toolchain/dependency lock identity;
- build timestamp and workflow/run identifier, where applicable;
- output bundle digest.

A rerun against the same source commit and locked toolchain should produce an equivalent content inventory and semantically equivalent output. If byte-for-byte reproducibility is not achievable because of timestamps or toolchain behaviour, the non-deterministic fields must be isolated and documented; they must not obscure content changes.

The release must never be assembled from uncommitted local files or a mixture of commits.

## 4. Two build modes — strict separation

### 4.1 Non-public editorial preview

Purpose: allow the author to inspect the assembled book while writing continues.

- May be built from a working branch or a pull-request commit.
- Must require authentication or equivalent access control.
- Must not be indexed by public search engines.
- Must not appear in the production sitemap, public navigation or canonical URL set.
- Must display an unmistakable **PRIVATE EDITORIAL PREVIEW — NOT PUBLISHED** notice.
- Must not be treated as an edition or public release.
- Must be disposable and replaceable; no preview URL is promised as permanent.

A preview may contain incomplete chapters because it is private. Access control is mandatory; a robots directive alone is not access control.

### 4.2 Public whole-book release build

Purpose: generate the complete first public bilingual edition or a complete subsequent edition.

- Builds only from a release-candidate commit/tag selected for that edition.
- Includes the complete Spanish and English book inventories together.
- Excludes any content whose publication-readiness checks have not passed.
- Generates one release manifest for both languages.
- Runs all whole-book, bilingual, link, asset, rights and accessibility checks before deployment.
- Publishes both language editions atomically from the same source commit and release manifest.

There is no public “chapter release” mode.

## 5. Whole-book release gate

A public release is eligible only when all applicable checks below pass.

### 5.1 Structural completeness

- Every chapter in the approved release TOC has one canonical content ID and a Spanish and English counterpart.
- All required front matter, part introductions/overviews, back matter and book-level pages are present in both languages.
- The release inventory agrees with the Detailed TOC and content registry.
- The ordering and parent/child relationships are valid.
- No planned chapter is represented by a placeholder or empty file.
- No unexplained orphan chapter or duplicate content ID exists.

### 5.2 Bilingual completeness

- Every required language-neutral content ID has both ES and EN source counterparts.
- Titles, summaries, section structure, figures, captions, exercises, references and navigation counterparts are checked.
- The language switch resolves to the corresponding unit, or explicitly identifies a documented non-equivalence.
- A complete language edition cannot be published alone while the other is incomplete.

### 5.3 Editorial readiness

- The author has completed and recorded proportionate self-review for all chapters and book-level content in both languages.
- Material issues affecting accuracy, coherence, safety, rights, interpretation or reader comprehension are resolved or explicitly disclosed and judged non-blocking by the author.
- Chapter-level readiness is an internal preparation state, not permission for partial publication.
- Independent subject-matter review is optional and is not a blanket release prerequisite.
- The release record must not claim peer review, independent endorsement or community validation unless separately evidenced.

The exact machine-readable readiness field and its permitted values must be aligned with the Content Model before implementation. Until that schema is adopted, no automated publisher may infer readiness from the existing `draft` status or from the existence of a review file alone.

### 5.4 Terminology, references and assets

- Every glossary term and reference linked from included content resolves to a canonical registry entry and the required reader-facing resource.
- ES/EN glossary counterparts exist for every term required by the release.
- Bibliographic IDs, in-text links and reference appendices agree.
- Every included asset exists, has an identified source and has publication rights/permission recorded.
- Diagrams and meaningful images have appropriate alternative text or an equivalent accessible explanation in both language experiences.
- No third-party material with unresolved permission or attribution conditions is included.

### 5.5 Links, navigation and public-surface hygiene

- All internal links, anchors, previous/next links, breadcrumbs and language-switch destinations resolve.
- Public routes are stable and have a canonical URL policy.
- Draft-only and internal editorial files are excluded from rendered pages, feeds, sitemap, search index and downloadable public bundles.
- No private review records, internal-only identifiers or working notes are exposed unless expressly intended for readers.
- No public link points to a private preview, dead feedback form or unmonitored contact route.

### 5.6 Accessibility and rendering

- Semantic heading hierarchy, keyboard navigation, visible focus, contrast and screen-reader labels pass the agreed checks.
- Tables, diagrams, equations, footnotes and long chapters render without loss of meaning.
- Desktop, mobile and narrow-screen layouts pass the Learning Experience test set.
- Language metadata and document direction/encoding are correct.

A failure in any mandatory check blocks the complete public release. The system must not “succeed with warnings” by omitting the failing language or content unit.

## 6. Proposed release manifest

One machine-readable manifest represents one complete bilingual edition. The example below is illustrative and defines the intended fields; values are not current release data.

```yaml
manifest_schema: "tgcv-learning-release/0.1"
book_id: "transformational-value"
edition_id: "TV-EDITION-001"
edition_version: "1.0.0"
release_status: "candidate" # candidate | validated | published | withdrawn
publication_unit: "complete_bilingual_book"
languages: ["es", "en"]

source:
  repository: "jcarmonabastida-pixel/TGCV"
  branch: "strategy/transformational-value-learning"
  commit: "<full-40-character-commit-sha>"
  toc_path: "05_ASSETS/TRANSFORMATIONAL_VALUE/TRANSFORMATIONAL_VALUE_DETAILED_TOC_v0.1.md"
  toc_sha256: "<sha256>"
  content_registry_path: "05_ASSETS/TRANSFORMATIONAL_VALUE/metadata/content-registry.yml"
  content_registry_sha256: "<sha256>"
  terminology_registry_sha256: "<sha256>"
  references_registry_sha256: "<sha256>"

build:
  contract_version: "0.1"
  toolchain_lock_digest: "<sha256>"
  workflow_run: "<run-id>"
  built_at_utc: "<ISO-8601>"
  output_bundle_sha256: "<sha256>"

content_inventory:
  - content_id: "TV-CH-01"
    content_type: "chapter"
    es:
      source_path: "05_ASSETS/TRANSFORMATIONAL_VALUE/book/es/..."
      source_blob_sha: "<git-blob-sha>"
      content_sha256: "<sha256>"
    en:
      source_path: "05_ASSETS/TRANSFORMATIONAL_VALUE/book/en/..."
      source_blob_sha: "<git-blob-sha>"
      content_sha256: "<sha256>"
    publication_readiness: "passed"

shared_resources:
  terminology_registry:
    path: "05_ASSETS/TRANSFORMATIONAL_VALUE/metadata/terminology.yml"
    sha256: "<sha256>"
  references_registry:
    path: "05_ASSETS/TRANSFORMATIONAL_VALUE/references/references.yml"
    sha256: "<sha256>"
  assets:
    - asset_id: "TV-DIA-001"
      source_paths: ["<es-source>", "<en-source>"]
      rights_check: "passed"
      accessibility_check: "passed"

validation:
  toc_coverage: "passed"
  bilingual_pairing: "passed"
  editorial_readiness: "passed"
  glossary_and_references: "passed"
  asset_rights: "passed"
  internal_links: "passed"
  accessibility: "passed"
  public_surface_hygiene: "passed"

release:
  publication_date: null
  public_base_url: null
  previous_edition: null
  change_summary: null
```

The manifest is generated by the build from the pinned source commit and validation results. It must not be hand-edited to claim a check passed. A candidate manifest is not a published edition. The final published manifest is immutable; corrections create a new build/edition record and preserve the previous manifest.

## 7. Release sequence and atomic deployment

The intended sequence is:

1. Select and freeze the release-candidate commit.
2. Resolve the TOC, content registry, terminology, references, assets, editorial records and rights records at that exact commit.
3. Generate the expected inventory and reconcile it against the actual files.
4. Validate metadata, IDs, language pairs, required sections and references.
5. Build Spanish and English outputs in the same pipeline run.
6. Run rendering, link, accessibility, mobile and public-surface checks.
7. Generate the candidate manifest and output digest.
8. Review the release report; record author approval for the complete edition.
9. Publish both languages and the manifest atomically.
10. Verify the production routes, language switching, sitemap, search and canonical metadata.
11. Mark the manifest as published and record the deployment identity.
12. Retain the previous complete release for rollback.

If either language or any mandatory validation fails, neither language is published. Rollback restores the previous complete bilingual release, not a mixture of old and new pages.

## 8. Post-publication corrections and edition evolution

- Editorial corrections are made in canonical GitHub source first.
- Every correction retains a traceable commit and change record.
- A corrected public build is generated through the same pipeline.
- The update may be classified as a patch/minor/major edition change under a versioning policy to be finalised; version numbers must not be assigned ad hoc.
- The release manifest identifies the previous edition and summarises the changes.
- The public change history distinguishes editorial corrections, substantive conceptual changes, new content and changes to references/assets.
- A public page must not be silently overwritten in a way that destroys edition provenance.

Community suggestions remain proposals until accepted and merged into canonical source. Scientific or methodological changes continue to follow their respective governance, regardless of the website publishing workflow.

## 9. Minimum proof of concept — scope and non-scope

A future PoC should validate the contract with a small representative fixture, not attempt to publish the unfinished book.

Required fixture:
- three paired ES/EN chapters with stable content IDs, representing sequential reading and prerequisites;
- the glossary entries, reference appendix and linked resources used by those chapters;
- one shared reference record;
- one bilingual diagram/caption pair;
- one deliberately missing language counterpart to prove the gate fails;
- one `draft` item to prove it is excluded from a public candidate;
- one deliberately broken internal link to prove link validation fails;
- a candidate manifest showing source commit, inventory and validation results;
- a private preview build that is not publicly accessible or indexed.

The PoC must demonstrate:
- a valid paired fixture passes structural and bilingual checks;
- each deliberately introduced defect fails the relevant gate;
- no incomplete content leaks into a public candidate;
- the output and manifest identify the same source commit;
- both language outputs are produced as one unit.

Out of scope: selecting Starlight/Astro or another framework; building the production TGCV site; migrating all book content; public release; licences or legal policy approval; user accounts; course functionality; a community platform.

The PoC specification, source-readiness record, test fixtures and results belong under the book's `PoC/` workspace as required by the Content Model. The current owner-authorised implementation fixture is the integrated bilingual preview of Chapters 1–3, reusing the existing Astro + Starlight scaffold; see `PoC/LEARNING_PUBLISHING_POC_PLAN_v0.1.md` in the editorial branch.

## 10. Decisions deliberately left open

| ID | Decision | Current position |
|---|---|---|
| PUB-01 | Publishing framework | Deferred; requirements and PoC first |
| PUB-02 | Exact release-readiness metadata schema | Must be reconciled with Content Model before automation |
| PUB-03 | Edition versioning policy | Required; semantic-versioning suitability to be evaluated |
| PUB-04 | Public feedback endpoint | Must be functional at launch; non-technical route and GitHub workflow to be selected |
| PUB-05 | Deployment provider and atomicity mechanism | Deferred to technical design |
| PUB-06 | Search engine/index implementation | Requirement established; technology deferred |
| PUB-07 | Content-registry generation vs manual maintenance | Open; PoC should test validation first, not assume generation |
| PUB-08 | Licence and rights policy | Separate explicit decision per content class |

## 11. Acceptance criteria for this contract

The publishing contract is ready to guide a PoC when:
- canonical inputs and source precedence are unambiguous;
- preview and public release modes are separated;
- the complete bilingual book is the sole public publication unit;
- the release gate covers structure, language pairs, editorial readiness, terminology, references, assets, rights, links, accessibility and draft exclusion;
- the manifest identifies source, inventory, build, validation and publication;
- release and rollback are atomic at the bilingual-edition level;
- the PoC can demonstrate both passing and failing cases;
- no framework, production implementation or public release is authorised by this specification.

## 12. Change history

- **v0.1 — 2026-12-01:** Initial framework-neutral publishing contract for reproducible complete bilingual editions, private previews, whole-book gates, release manifest, atomic deployment, rollback and a bounded PoC.
- **v0.2 — 2026-12-01:** Aligns the representative PoC fixture with the owner-approved integrated bilingual preview of Chapters 1–3, including linked glossary and reference resources.
