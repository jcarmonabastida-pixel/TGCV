# TV-ILLUSTRATION-CONSOLIDATION-001 — Independent receipt and technical continuity review

**Date:** 2026-12-10  
**Verdict:** **Exchange receipt and all 39 payload SHA-256 checks PASS; C01–C09 locally favorable on Debian 13 and isolated Ubuntu 24.04, based on immutable producer evidence; hosted runner accreditation PENDING.**  
**Authority:** TGCV editorial branch `strategy/transformational-value-learning`; Exchange is temporary, not canonical. **Not integrated.**

## Exact provenance and independent archive verification

- Producer: Codex Cloud. [Exact Exchange commit `df98bc4fc22b3f808ab3d33e7deed622acb60169`](https://github.com/jcarmonabastida-pixel/TGCV-Exchange/commit/df98bc4fc22b3f808ab3d33e7deed622acb60169).
- [Original ZIP](https://github.com/jcarmonabastida-pixel/TGCV-Exchange/blob/df98bc4fc22b3f808ab3d33e7deed622acb60169/BOOK/CH06/TV-ILLUSTRATION-CONSOLIDATION-001/TV-ILLUSTRATION-CONSOLIDATION-001.zip) and [TRANSFER_MANIFEST.json](https://github.com/jcarmonabastida-pixel/TGCV-Exchange/blob/df98bc4fc22b3f808ab3d33e7deed622acb60169/BOOK/CH06/TV-ILLUSTRATION-CONSOLIDATION-001/TRANSFER_MANIFEST.json).
- Independently retrieved the exact private repository files using the linked GitHub connector, recovered the binary, and calculated the ZIP SHA-256. **1,501,143 bytes, SHA-256 `d8d6e11b519ffddcc958e3393ab4936feffb9f45b1aa37043d76543e2c4f4186` — exact match.**
- ZIP central directory: **40 entries, CRC-32 40/40 PASS**, **39/39 SHA-256 hashes** from `SHA256SUMS` recomputed and matched. The remaining entry is `SHA256SUMS` itself. No absolute paths, traversal `..`, or Windows path separators. The ZIP was read but its embedded code was **not executed**.
- Exact commit added **only two paths** (ZIP and transfer manifest). GitHub returned **zero push-triggered workflow runs** associated with that commit. Exchange visibility: **private**; default branch: **main**. Actions administrative configuration cannot be directly read by this GitHub connector; Director's prior disabled confirmation recorded in Web Development Progress T03/T04 remains the governance evidence.
- Editorial base commit as stated in the manifest: `991f1514e407ea9cc2a9d2c8369d90eb8e096cd5`. Prior O1–O2 Exchange candidate: `c9897536b5f2f53136ad3451acdce08ac30e3ef5`.

## Technical evidence inspection (producer report and intact logs)

The archive contains `INFORME.md`, `candidate/RUNBOOK.md`, `candidate/provision.py`, `candidate/validate.py`, `candidate/workflow.template.yml`, lockfile, two diffs, Dockerfile, Ubuntu test script, and per-environment PNGs, manifests, diagnostic traces and regression logs. The report, runbook, platform-comparison evidence, both regression logs, and workflow template were read; the remaining code and diff files were confirmed as present and cryptographically intact but have **not** received a complete independent line-by-line review or execution. No extracted code was executed.

| Area | Finding and boundary |
|---|---|
| C01 | `rsvg-convert` 2.60.0 produced the same Figure 6.1 ES/EN and bilingual sheet hashes on Debian 13 and isolated Ubuntu 24.04, according to `evidence/platform-comparison.txt`. |
| C02 | Official IBM Plex Sans Regular 400, Medium 500, SemiBold 600: pinned upstream provenance and hashes, actual effective file selection and distinct probe rasters recorded for both environments. |
| C03 | Local installation, ELF linking and library versions recorded in both environments. Debian reports Cairo 1.18.4/Pango 1.56.3; Ubuntu reports Cairo 1.18.0/Pango 1.52.1. Different dynamic libraries did not alter tested Figure 6.1 PNG byte hashes. **Hosted Ubuntu Actions image is not accredited.** |
| C04–C06 | Failure-closed conditions, clean output publication, alpha compositing on white, dimensions, hashes, provenance and `visual_review=pending` described in the candidate and manifests. |
| C07 | **25/25 PASS in Debian and 25/25 PASS in Ubuntu as evidenced in the intact producer logs**; negative tests include missing fonts/backend, unresolved dependency, invalid SVG and a real render failure without partial publication. No separate execution by the independent reviewer. |
| C08 | Manual Ubuntu 24.04 workflow template source inspected. Read-only permissions, SHA-pinned actions, 10-minute maximum, provisional 14-day artifact retention, host image evidence, backend provisioning and render path. **Template remains outside `.github/workflows`; no hosted run or downloaded artifact.** |
| C09 | Runbook documents installation, offline cache, permitted ranges, Git traceability, editorial review, Exchange handoff and limitations. |

Additional focal results: the candidate validates Figures **6.1 and 6.2** in ES/EN, rather than all 66 originals. The O1 partial-range numbering is reported corrected using manuscript-derived mapping and regression-tested; independently reexecuting the completed candidate remains a separate validation gate.

## Remaining controls and decision boundary

1. **Hosted acceptance**: independently authorize exact candidate integration and manual workflow deployment where technically required, explicitly deciding any default-branch implication; no implicit changes to `main`. Prove runner image and dynamic linkage, actual fonts, focal output, duration, artifact upload, download, size and digest.
2. **Editorial execution**: separately authorize and perform the full set of **66 SVG and 33 bilingual sheets**, with human visual, bilingual, placement, captions and accessibility review, and bounded corrections.
3. **Custody and closure**: selected permanent evidence goes to TGCV-Evidence only after authorized selection and verified receipt; temporary Exchange artifacts are not deleted without an authorized lifecycle decision. Control 5 remains open.
4. **No code integration performed** by this review; the current editorial validator and inactive template remain as before.

```mermaid
flowchart TD
 A[Exchange exact commit: ZIP, 39 hashes PASS] --> B[Debian 13 + Ubuntu 24.04 isolated: 25 tests each, reported PASS]
 B --> C{Hosted GitHub Actions accredited?}
 C -->|No| D[Authorize scoped integration and hosted focal test separately]
 D --> C
 C -->|Yes| E[Authorize full 66 SVG / 33 pair validation]
 E --> F[Editorial ES/EN visual and accessibility review]
 F --> G[Independent technical custody and Control 5 closure]
```

**Conclusion:** **technical candidate favorable for controlled adoption review**, not yet *hosted-qualified*, not integrated and not sufficient to close Chapter 6.
