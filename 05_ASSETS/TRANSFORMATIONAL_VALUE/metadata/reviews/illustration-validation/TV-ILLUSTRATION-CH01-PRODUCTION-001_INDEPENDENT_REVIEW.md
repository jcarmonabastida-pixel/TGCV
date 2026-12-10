# TV-ILLUSTRATION-CH01-PRODUCTION-001 — Independent editorial review

**Decision:** APTO PARA INTEGRACIÓN EDITORIAL CONTROLADA / SUITABLE FOR CONTROLLED EDITORIAL INTEGRATION.
**Date:** 2026-12-10.
**Editorial baseline:** cf70ed244f258335ce54783848d324e725e3e952 (branch `strategy/transformational-value-learning`).
**Transfer:** `jcarmonabastida-pixel/TGCV-Exchange`, exact commit `508aff92330d7e42545ebe7855dd4057b4a880f2`, path `BOOK/CH01/TV-ILLUSTRATION-CH01-PRODUCTION-001/`.
**ZIP SHA-256:** `1e69e7167fc87f7b2c2ca9ca98c0a29fec5ff315dce6edd35c5ad25388d33111`.
**Owner-approved design:** `metadata/reviews/TV_CH_01_ILLUSTRATION_DESIGN_v0.1.md` v0.2 (11 figures, ES/EN). Independent technical and editorial acceptance of the candidate is not yet a claim of owner approval of integrated manuscript or publication.

## Independent reception and verification

The ZIP supplied to this conversation was opened and examined directly; CRC PASS. 99 ZIP entries, including directories; 69 regular files, 68 covered by internal `SHA256SUMS`, all 68 hashes PASS and no unlisted payload files beyond `SHA256SUMS`. There are exactly 22 paired SVG candidate sources, 22 PNGs at 1440 px, 11 ES/EN comparison sheets, the patch, manifest, proposals, report and renderer/reproducibility material. Every SVG source SHA-256, every individual PNG SHA-256, every paired-sheet SHA-256 and recorded dimensions agree with `manifest.json`; every paired sheet contains the exact corresponding individual PNG panels. All 22 sources parse as XML, carry the expected `xml:lang`, SVG `title` and `desc`, role=image and contain no scripts, embedded foreign objects, images, remote references or event handlers. The 22 new-file patch sections were independently reconstructed and reproduce all 22 SVG source bytes exactly; no manuscript, registry, workflow or existing asset modifications are contained in that patch.

The supplied ZIP SHA-256 matches the external `SHA256SUMS` fetched from exact Exchange commit. The independently calculated Git blob SHAs of `INFORME.md`, `PROPUESTAS.md` and `manifest.json` inside the ZIP match the same files re-fetched at that Exchange commit. The remote ZIP binary itself was not downloaded again with the GitHub connector in this session; identity is established by the attached ZIP and the remotely stored hash, not by a second remote binary read.

The producer reports Debian 13, librsvg/rsvg-convert 2.60.0, Fontconfig 2.15.0, Pillow 13.0.0, official IBM Plex Sans Regular/Medium/SemiBold and successful font-weight probes. Their execution was not independently repeated. The probe assets and source/font hashes were examined as supplied; successful file/hash and visual verification do not constitute a hosted-environment validation or complete WCAG/browser test.

## Independent bilingual visual and conceptual inspection

All 11 paired sheets were visually inspected against the approved design, headings, captions and alternative texts; layout, bilingual content, numerical examples, connectors, distinguished links, text fit and didactic value were assessed. Detailed review covered the two requested retention decisions and TV-DIA-050. No blocking error was identified within this static 1440 px scope.

| Figure | ID | Finding |
|---|---|---|
| 1.1 | TV-DIA-046 | PASS — identical six-element inventory vs connected water/control representation; ES/EN consistent. |
| 1.2 | TV-DIA-047 | PASS — two analytical boundaries, external environment and context as interpretive circumstance; not merely a spatial context box. |
| 1.3 | TV-DIA-048 | PASS — nominal 100 m³/h vs selected 65 m³/h at 10:00, graph 50→65→75 m³/h and explicit hypothetical qualification. |
| 1.4 | TV-DIA-049 | PASS — competent maintenance team remains an actor; resources, safe access and pending permission separated from effective availability. |
| 1.5 | TV-DIA-050 | PASS — hydraulic, informational, energy and operational-dependency links distinguishable by labels/styles; derived from TV-DIA-002, no replacement of the original authorised at this stage. |
| 1.6 | TV-DIA-051 | PASS — pressure/measurement/control/pump loop and independent external setpoint; balancing action is conditional and stability not guaranteed. |
| 1.7 | TV-DIA-052 | **RETAIN** — teaches material, energy and information crossings of a selected boundary, including the direction of exchange and an external influence. Unlike Figure 1.2, it does not teach how to choose between alternate boundaries; different didactic function. |
| 1.8 | TV-DIA-053 | PASS — 3 m at 10:00 matches the marked point and hypothetical temporal series; selected snapshot distinct from temporal history. |
| 1.9 | TV-DIA-054 | PASS — different analytical questions produce explicit inclusions and omissions of hydraulic, energy and organisational models. |
| 1.10 | TV-DIA-055 | PASS — possible rather than guaranteed effects; applicable pressure requirement separated from continuity objective and cost preference, with horizon qualification. |
| 1.11 | TV-DIA-056 | **RETAIN** — all seven dimensions are applied to a concrete drought/continuity question, adding case-specific interpretation to the seven-row synthesis table. Dotted links denote analytical relevance, not a mandatory sequence or a proven causal graph. Place after table in §1.9. |

## Existing asset TV-DIA-002: reconciliation finding

Important inconsistency in the existing editorial baseline: both CH01 manuscripts already link `TV-DIA-002/README.md` as a supporting diagram in §1.5 (line 477 at baseline), while `metadata/content-registry.yml` lists TV-DIA-002 among CH03 assets; neither CH03 manuscript embeds/mentions that ID in current source text. The original TV-DIA-002 README describes a **water-network systems-structure teaching diagram**, with explicit CH01 publication checks. Therefore TV-DIA-050 is a bilingual SVG development of the same theme and is editorially suitable for §1.5, but the history and its canonical association must be reconciled in the CH03 review. Do not delete/overwrite TV-DIA-002; do not silently relabel its existing registry association. At CH01 integration, avoid showing two equivalent diagrams together: embed new TV-DIA-050 in the agreed location and replace the old supporting-diagram link within CH01, recording the derivation. CH03 remains pending.

## Integration gate and limitations

**Editorial candidate: PASS within documented scope. Owner approval of the integrated ES/EN chapter and final block 3B CH01 closure: PENDING.** Next, on the editorial branch only: verify IDs 046–056 still free; apply the exact 22-source patch against `cf70ed244f258335ce54783848d324e725e3e952` (or rebase with explicit conflict review), add canonical registry entries with truthful pending statuses, add both languages' figures, captions, alt texts and placement anchors without changing scientific prose; preserve TV-DIA-002 and note CH03 reconciliation; update review/asset evidence; commit and independently read back all changed paths. Narrow-width enlargement, mobile browser accessibility, licensing/publication, and full website validation remain later acceptance gates. No main modifications, workflow activation or public release authorised.

## Controlled integration — 2026-12-10

The original ZIP was recovered directly from [the exact Exchange revision](https://github.com/jcarmonabastida-pixel/TGCV-Exchange/tree/508aff92330d7e42545ebe7855dd4057b4a880f2/BOOK/CH01/TV-ILLUSTRATION-CH01-PRODUCTION-001). Its SHA-256 matched both the transfer checksum and the independent review above. All 99 ZIP entries passed the archive check, and SHA-256 verification covered all 68 payload files listed in the internal checksum inventory. The report, proposals and manifest also matched their separate copies in Exchange byte for byte.

The production base is an ancestor of editorial revision `fa2620e0f27bebdc915a64dd97f2905d6f680359`. The original patch (SHA-256 `76949c843bff8c33746a132d4710aacfdb7e2acdd9623798d32c869b39330b16`) added exactly 22 SVG files. The [original manifest](TV-ILLUSTRATION-CH01-PRODUCTION-001.manifest.json) retains the production-time status and checksums. The integrated SVGs matched the candidate byte for byte and passed XML, language, accessible metadata, dimension and hash checks. All 22 PNGs and 11 paired sheets matched the manifest, and their 22 panels matched the individual PNGs pixel for pixel after compositing on white. The three IBM Plex Sans font checksums matched the pinned upstream revision.

Both v1.17 manuscripts retain draft status. The eleven placements, captions and alternative texts in each language match the accepted proposals. All local manuscript links resolve. Removing the inserted figure blocks and accounting for the retired TV-DIA-002 link reproduces the baseline manuscripts byte for byte. TV-DIA-050 is registered as derived from TV-DIA-002. The original files and CH03 registry association were verified against the baseline. Final editorial approval and CH03 reconciliation remain pending.
