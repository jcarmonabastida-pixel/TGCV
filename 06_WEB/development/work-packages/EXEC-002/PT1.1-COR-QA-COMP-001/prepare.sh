#!/usr/bin/env bash
set -euo pipefail
repo=$(realpath "$1")
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
export ASTRO_TELEMETRY_DISABLED=1
test ! -e ../web
mkdir -p ../log
git -C "$repo" archive 522d3af1e8c9125b08ddc3c313da104468210265 web | tar -x -C ..
python3 guard.py "$repo"
(cd ../web && npm ci --engine-strict --strict-peer-deps --include=optional && node_modules/.bin/playwright test --list --reporter=list >../log/history)
node matrix.cjs | cmp - matrix.csv
../web/node_modules/.bin/playwright test -c config.cjs --list --reporter=list >../log/list
python3 inventory.py
python3 guard.py "$repo"
(cd ../web && node ../package/sandbox-input.cjs "$repo")
