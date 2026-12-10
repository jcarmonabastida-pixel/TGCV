# TV-ILLUSTRATION-VALIDATION-001 — Codex Cloud task

Owner approved hybrid model on 2026-12-10. Repository: `jcarmonabastida-pixel/TGCV`. Required source branch: `strategy/transformational-value-learning`. Do not modify `main`, activate workflows, deploy or use TinyFish. GitHub is the source of truth.

## Checkout recovery after BLOCKED (2026-12-10)

Previous preflight: current local branch `work`, HEAD `b77a2f8e169aa7adc503778dd464888b600fd81b`, clean working tree; task stopped before validation. This is a local checkout mismatch, not evidence that the remote source branch is missing. The owner has approved the hybrid workflow, but **has not yet explicitly authorised changing the existing Codex checkout branch**. This subsection is a **conditional recovery plan**, not permission to execute a checkout change.

After the owner explicitly authorises local checkout recovery, perform the following:

1. Verify repository identity, `git status --porcelain`, current HEAD and current branch; ensure no uncommitted changes. STOP on any unexpected state. Do not reset, clean, stash or overwrite local work.
2. Fetch the exact source branch from `origin` without modifying remote refs: `git fetch origin refs/heads/strategy/transformational-value-learning`. If outbound Git is unavailable, STOP and report the blocker.
3. Verify that `FETCH_HEAD` represents the requested GitHub branch. Check that the task document, procedure, both manuscripts and validator exist at that commit. Do not assume the former remote head is still current.
4. Switch only the **local** checkout to the authorized source branch, using `git switch -c strategy/transformational-value-learning --track origin/strategy/transformational-value-learning` when absent or `git switch strategy/transformational-value-learning` when already present. If remote tracking was not established by fetch, use `git fetch origin refs/heads/strategy/transformational-value-learning:refs/remotes/origin/strategy/transformational-value-learning` first. Do not use `git switch -f`, `git reset --hard`, or detached-HEAD hacks to evade the check.
5. Verify the resulting branch is exactly `strategy/transformational-value-learning`, `HEAD` matches `origin/strategy/transformational-value-learning` and the working tree is clean. Record SHA and continue only after those checks pass. Never push or change remote branches in this recovery phase.

If Codex's managed checkout does not support a normal branch switch, stop and instruct the operator to select the required branch through Codex's task branch selector and launch a fresh task. Do not treat `work` as an equivalent branch merely because its files appear similar.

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
