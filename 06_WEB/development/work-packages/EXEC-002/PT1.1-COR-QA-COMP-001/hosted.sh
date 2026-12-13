#!/usr/bin/env bash
set -euo pipefail
repo=$(realpath "$1")
cd "$(dirname "$0")"
test "${GITHUB_ACTIONS:-}" = true
test "${GITHUB_EVENT_NAME:-}" = workflow_dispatch
test "${GITHUB_RUN_ATTEMPT:-}" = 1
test "${GITHUB_RUN_ID:?}" = "${L1_RUN_ID:?}"
test "${L1_SHA:?}" = 522d3af1e8c9125b08ddc3c313da104468210265
test -x "${TGCV_CHROMIUM_EXECUTABLE:?}"
test ! -e ../result
export ASTRO_TELEMETRY_DISABLED=1
python3 guard.py "$repo"
sha256sum -c SHA256SUMS
(cd ../web && node ../package/sandbox-input.cjs "$repo")
python3 inventory.py
trap 'python3 guard.py "$repo" || exit 2' EXIT
setpriv --no-new-privs ../web/node_modules/.bin/playwright test -c config.cjs
