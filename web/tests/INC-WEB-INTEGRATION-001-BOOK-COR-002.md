# INC-WEB-INTEGRATION-001 · BOOK-COR-002

Date: 2026-12-18. Diagnostic run [50327207314](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50327207314); candidate `aca201c4d88fcb8f2f6b07861f6ce1f8c4c10e40`.

Chromium job 155245196201: 357 E2E passed, 6 failed, 15 skipped; accessibility 83 passed, 1 skipped, zero failures. All remaining Chromium failures are the bilingual rendered-inventory case (three viewports): expected at least 12 distinct content-link destinations but received 11. The broken registry URL previously contributed to that count. The check runs before the HTTP/anchor audit, so the complete link audit must still pass in a fresh run. The other engines were not yet complete when the correction was prepared.

## Correction

Replace the proxy count with explicit reachability of every one of the twelve admitted book routes per locale via cross-page links. Include the actual Starlight book navigation alongside every original main-content link; the preview sidebar explicitly lists the cover and all eleven other routes. Preserve direct HTTP, language and book markers on all twelve routes, HTTP and anchor checks for every collected link, and page-error checks. Add explicit assertion against hyperlinks to the internal bibliography registry. No product files, editorial sources, test exclusions or Axe rules changed.

## Status

Full `mode=book` validation on the new exact candidate is required; no acceptance or publication yet.

## Final diagnostic addendum (all three browsers)

BOOK-COR-001 finished with 1,069 E2E passes, 20 failures and 45 skips; 249 accessibility passes, zero failures and 3 skips. Chromium and WebKit have six identical inventory failures each; Firefox has those six plus two English mobile reading scenarios (light/dark) failing the strict target-width assertion: measured 23.999984741210938 CSS px vs minimum 24. The 24px Axe checks passed in all engines. Increase the Starlight mobile language link minimum width and height to 26px to allow for subpixel rounding, retaining the strict >=24px checks unchanged. No editorial, other product, or test coverage changes. Full validation of the resulting candidate remains pending.
