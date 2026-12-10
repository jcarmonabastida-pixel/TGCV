# TV-ILLUSTRATION-TRANSFER-001 — Independent receipt and technical review

**Date:** 2026-12-10  
**Result:** **TRANSFER PASS · FOCUSED SVG REVIEW FAVORABLE · VALIDATOR INTEGRATION PENDING**  
**Authority:** TGCV editorial branch `strategy/transformational-value-learning`; temporary Exchange is not the canonical source.

## Evidence and exact provenance

- Private transfer repo: `jcarmonabastida-pixel/TGCV-Exchange`, branch `main`.
- **Exact delivery commit:** [`c2cb1bf28e601a16ef4cf713cf4c71aedc143b52`](https://github.com/jcarmonabastida-pixel/TGCV-Exchange/commit/c2cb1bf28e601a16ef4cf713cf4c71aedc143b52).
- [Original ZIP](https://github.com/jcarmonabastida-pixel/TGCV-Exchange/blob/c2cb1bf28e601a16ef4cf713cf4c71aedc143b52/BOOK/CH06/TV-ILLUSTRATION-TRANSFER-001/TV-ILLUSTRATION-VALIDATION-001-rsvg.zip) and [TRANSFER_MANIFEST.json](https://github.com/jcarmonabastida-pixel/TGCV-Exchange/blob/c2cb1bf28e601a16ef4cf713cf4c71aedc143b52/BOOK/CH06/TV-ILLUSTRATION-TRANSFER-001/TRANSFER_MANIFEST.json).
- Reported producer Codex Cloud; original editorial base `991f1514e407ea9cc2a9d2c8369d90eb8e096cd5`.
- **Independent ZIP byte count:** `525127`; **SHA-256:** `b63f0ffc5cf23b72ca7c57d2befc40254f70a0b39daf9dd993bdab6dc50851ce`. Both equal the transfer manifest. GitHub ZIP blob SHA: `e6a4699930662975a397005920d66885fd6593ad`.
- Exact commit inspection: precisely two added paths, ZIP plus manifest. No push-triggered Actions runs were returned for this commit. Exchange visibility rechecked: private; default branch main. Direct Actions settings remain inaccessible, so the prior documented administrative confirmation remains the governing evidence.
- Archive central directory inspected: 14 files plus one directory, including ES/EN PNGs, a bilingual sheet, candidate unified diff, technical report, per-file checksums, render manifest, typography trace, and three weight SVG/PNG pairs. No unsafe `..` or absolute member paths were observed. Archive payload was opened; this review did not execute its embedded code.

## Independent candidate review

- `INFORME.md` reports `rsvg-convert` 2.60.0 with official IBM Plex Sans TTFs Regular/Medium/SemiBold for CSS weights 400/500/600. `traza-tipografica.txt` records corresponding Fontconfig selections, official TTF SHA-256 values, and Debian `librsvg2-bin` package hash. This is source-reported trace evidence, not an independent rerun of the renderer in this chat.
- The two original SVG Git blob IDs in `manifest.json` independently match `TV-DIA-013` ES/EN fetched from editorial base SHA. Both rendered dimensions are 1440 × 885. The resulting ES/EN PNGs and the bilingual 2910 × 935 sheet were recovered; **independent visual inspection of the bilingual sheet favorable:** legible text, aligned dashed connectors and boxes, no evident clipping/overlap, and bilingual layout consistency.
- `candidato-validador.diff` applies a small substitution of CairoSVG with `subprocess.run(["rsvg-convert","--width","1440","--output",...],input=data,check=True)` and records `renderer` in JSON manifest. It otherwise keeps Git-blob, XML and pair-size checks. Codex reports `git apply --check` and direct/rendered PNG byte agreement; the independent review examined the actual patch but did not execute it.
- **Not yet production-ready as a reusable validated workflow:** the current inactive `workflow.template.yml` installs CairoSVG and Pillow but does not provision `rsvg-convert`, the official TTFs, or a controlled Fontconfig mapping. The trial's TTFs and renderer were staged in the Cloud user's working directory, not supplied by the diff. Reproducible dependency provenance and explicit fail-closed font selection must be part of a separately reviewed candidate before adopting the pipeline.
- Additional hardening to assess before full execution: output directory freshness and file counts; transparent-to-white compositing in comparison sheets (the script currently converts directly to RGB); stable, explicit error rather than bare `assert` for completeness; systematic evidence that all three font weights are selected rather than recording only the renderer version; per-figure review status (trial `manifest.json` still says `visual_review: pending`).

## Decision and next gate

**Accept the binary Exchange transfer and the focused illustration review. Do not equate this with approval to integrate the candidate, run all 66 renders, activate Actions, perform permanent custody, or close Chapter 6 control 5.**

Next: prepare a hardened, reproducible validator plus inactive workflow-template candidate, with isolated font/backend evidence, exact base/diff, regression checks and no changes to SVG editorial content; submit for explicit integration/full-validation authorization. TGCV remains canonical and TGCV-Exchange temporary. Evidence retention and cleanup require later separate decision.
