#!/usr/bin/env bash
set -u

echo "=== TGCV CLOUD PREFLIGHT v2 START ==="
if cd /workspace/TGCV && git rev-parse --show-toplevel; then
  git branch --show-current
  git rev-parse HEAD
  git status --short --branch
  git config --get-all remote.origin.fetch || true
else
  echo "Repository unavailable at setup time."
fi
node --version || true
npm --version || true
git --version || true
echo "Dependency installation deferred."
echo "=== TGCV CLOUD PREFLIGHT v2 END ==="
