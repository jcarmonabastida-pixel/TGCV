#!/usr/bin/env bash
set -euo pipefail

echo "=== TGCV | Environment preflight ==="

echo "--- Working directory ---"
pwd

echo "--- Repository ---"
cd /workspace/TGCV
git rev-parse --show-toplevel

echo "--- Initial branch ---"
git branch --show-current

echo "--- Initial commit ---"
git rev-parse HEAD

echo "--- Working tree ---"
git status --short --branch

echo "--- Runtime versions ---"
node --version
npm --version
git --version

echo "--- Project directory ---"
cd /workspace/TGCV/web

test -f package.json
test -f package-lock.json

echo "=== Preflight completed ==="
echo "Dependency installation deferred."
echo "Authorized branch verification required."
