# TV-ILLUSTRATION-VALIDATION-001 — Codex Cloud task

Owner approved hybrid model on 2026-12-10. Repository: `jcarmonabastida-pixel/TGCV`. Required source branch: `strategy/transformational-value-learning`. Do not modify `main`, activate workflows, deploy or use TinyFish. GitHub is the source of truth.

## Fresh task preflight (approved 2026-12-10)

The previous task is BLOCKED and must remain untouched: its attempted tracking switch failed because origin only configured main; HEAD remained on work and 378 changes were staged. Do not resume, reset or clean that checkout.

Start a fresh Codex task selecting strategy/transformational-value-learning as the source branch. A managed local branch named work is acceptable: source identity is established by commit, not local branch name. Verify repository identity, clean index and working tree, and exact HEAD equality with the current authorized remote branch SHA (obtain via read-only GitHub branch lookup or git ls-remote). Record both SHAs and selected source branch. Verify required manuscripts, procedure and validator exist at HEAD. If any check fails or remote identity cannot be established, STOP. Do not switch branches, alter refspecs or create worktrees. No push or remote changes are authorized.

## Scope

Chapter 6, TV-DIA-013 through TV-DIA-045, ES/EN. Read both manuscripts and current content registry. Use original tracked SVGs only.

## Procedure

1. Inspect `validate.py` and dependencies; check IBM Plex Sans availability and record actual font resolution. Stop before unapproved dependency installation or network expansion.
2. Run validator from repository root with `--chapter 6 --first-id 13 --last-id 45`. Record revision, versions, exit status, manifest and actual output count.
3. Inspect all 66 rendered PNGs and 33 pairs individually for clipping, overlaps, contrast, connectors, mathematical accuracy and language equivalence. If image inspection is unavailable, report BLOCKED rather than infer visual success.
4. Check each figure's placement, caption and alt text against both manuscripts. Harmonize standalone SVG title/desc and accessible naming; preserve approved concepts and numbers.
5. Correct only editorial defects in scope, rerender changed assets and repeat full validation. Record before/after hashes and findings per figure. Do not modify Core, evidence matrix or closed chapters.
6. Return report and candidate diff, with evidence access instructions. Do not commit or push until reviewed and separately authorized. Do not declare control 5 closed.

GitHub Actions template remains inactive. Technical reproducibility and durable evidence custody remain separate pending steps.
