set -euo pipefail
cd "$1"
test "$(git rev-parse HEAD)" = 412b1810be43c91d1d34dab1d7b900c5414b9862
test "$(git rev-parse HEAD^{tree})" = b18d938f2c99155406f125515bf89b9ea76e1a72
test "$(git rev-parse HEAD^)" = 7c33a16c1faa6936bd011248c4a27ca6e034cde7
test "$(git rev-parse HEAD^^)" = d82330cd8b396030c664c5fea8a5e271dba83463
test -z "$(git status --porcelain --untracked-files=normal)"
git log -3 --format='%H %T'
sha256sum web/package-lock.json .github/scripts/tgcv-chromium-{probe.mjs,sandbox.sh}
