# INC-WEB-INTEGRATION-001 · BOOK-COR-001

Date: 2026-12-18. Diagnostic run: [50322087742](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50322087742). Candidate: `130a76a902fbbd9480d74e570b4c0a8a337bfa5f`. Branch: `web/integration-current-001`. Editorial source unchanged: `5861c6e4f302f49efa07b39ab5acf3c3c5cffc1f`.

## Observed results

All three browser jobs (Chromium 155227318410, Firefox 155227317795 and WebKit 155227318323) completed with identical counts: 351 E2E passed, 12 failed, 15 skipped; 75 accessibility passed, 8 failed, 1 skipped per engine. Unit and contract checks: 29 Vitest, 122 MOI and 22 book-sync passed. Total: 1451 checks passed, 60 failed and 48 skipped. All failing scenarios belong to tests/book; the cumulative non-book E2E and accessibility scenarios passed or had their existing intentional skips.

## Corrective measures

- Bibliography: retain the editorial register name as narrative text, not an internal repository hyperlink; keep all 35 stable reference anchors per language and external links. Consistent with DEC-WEB-PT2.4-REF-001.
- Glossary/reference search: mark actual generated entries, handle Markdown and Starlight heading wrappers, hide complete nonmatching entries (and glossary index entries), retain canonical text, and restore on clearing or anchor navigation.
- Reading tables: include horizontally scrollable tables in keyboard tab order and refresh on font loading, viewport resize and table-size changes without altering table semantics.
- Shared Starlight mobile header: establish a minimum 24 × 24 CSS-pixel target for the language link.
- Extend existing book tests to verify markers, nonempty matching subsets, hidden result content, restoration, keyboard focus of overflowing tables and mobile language-target size; add a bibliography generator regression. Preserve all cumulative tests and Axe rules.

## Status

Local static checks: Node syntax checks for changed JS/MJS and stripped TS; actual admitted bilingual bibliography fixture rendered with exactly 35 unique marked reference IDs per language and no internal registry hyperlink. No new browser result yet. Full `mode=book` hosted validation remains mandatory; no production publication, source editorial edits, or TRACK acceptance in this corrective commit.
