# TV-ILLUSTRATION-VALIDATION-001 — Codex Cloud task

Owner approved hybrid model on 2026-12-10. Repository: `jcarmonabastida-pixel/TGCV`. Required source branch: `strategy/transformational-value-learning`. Do not modify `main`, activate workflows, deploy or use TinyFish. GitHub is the source of truth.

## Fresh task preflight and authorized source preparation

Owner authorization 2026-12-10: when the Cloud interface has no source-branch selector, a fresh clean checkout from main is an admissible starting point, not the editorial source. Preserve all prior blocked tasks. Verify repository identity and clean index/worktree (including untracked files), record initial HEAD and branch, and verify Git integrity. Obtain the exact authorized remote SHA with git ls-remote or a read-only GitHub branch lookup. If HEAD differs, fetch only the authorized ref and verify FETCH_HEAD equals that SHA before switching. Use a new local branch without upstream tracking:

```bash
git fetch origin refs/heads/strategy/transformational-value-learning
git switch --no-track -c tv-illustration-validation FETCH_HEAD
```

Execute commands separately, checking exit status and SHA between them. Stop if the local branch already exists, fetch fails, SHA differs, or any unexpected state occurs. After switching verify HEAD equals the authorized remote SHA, index/worktree are clean, and required manuscripts, procedure and validator exist. Record all results. If HEAD already matches, no switch is needed. No reset, clean, stash, forced switch, refspec change, worktree creation, push or remote branch change. On failure preserve the checkout and report BLOCKED. This preparation is authorized; dependency installation and integration remain separately gated.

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
