#!/usr/bin/env bash
# Run only in the trusted outer runner, before importing any producer bytes.
set -euo pipefail
umask 077
phase=OUTER_POLICY
trap 'rc=$?; printf "PT0-J04 phase=%s error=SUBPROCESS rc=%s\n" "$phase" "$rc" >&3; exit "$rc"' ERR
exec 3>&2
# The supervisor publishes only the fixed diagnostic record on failure.
exec >/dev/null 2>&1
stage=$1
case_id=$2
[[ "$case_id" =~ ^C0[123]$ ]]
test "$(node --version)" = v22.23.5
test "$(npm --version)" = 10.9.9
test "$(cat /sys/module/apparmor/parameters/enabled)" = Y
test "$(cat /proc/sys/kernel/apparmor_restrict_unprivileged_userns)" = 1
sudo -n apt-get -o Acquire::Retries=0 update
sudo -n apt-get -o Acquire::Retries=0 install -y --no-install-recommends \
  bubblewrap apparmor-profiles apparmor-utils
dpkg-query -S /usr/bin/bwrap >/dev/null
profile=/usr/share/apparmor/extra-profiles/bwrap-userns-restrict
installed=/etc/apparmor.d/bwrap-userns-restrict
profile_sha=11d39094f044f0cda0febb3ad517b830301da6b2ce929664af09ee9e4dd264f9
dpkg-query -S "$profile" >/dev/null
sha256sum --status --check <<< "$profile_sha  $profile"
for file in /etc/apparmor.d/local/{bwrap-userns-restrict,unpriv_bwrap}; do
  [[ ! -e "$file" && ! -L "$file" ]]
done
sudo -n install -m 0644 "$profile" "$installed"
sha256sum --status --check <<< "$profile_sha  $installed"
sudo -n apparmor_parser -r "$installed"
profiles=$(sudo -n cat /sys/kernel/security/apparmor/profiles)
grep -Fxq 'bwrap (enforce)' <<< "$profiles"
grep -Fxq 'unpriv_bwrap (enforce)' <<< "$profiles"
test "$(cat /proc/sys/kernel/apparmor_restrict_unprivileged_userns)" = 1
phase=OUTER_NPM
mkdir -m 700 "$stage" "$stage/cache" "$stage/home"
toolchain=$(dirname "$(dirname "$(command -v node)")")
lock=$(sha256sum package-lock.json | cut -d' ' -f1)
# A fresh cache and HOME, with distinct private npm configs for each layer.
: > "$stage/home/npm-user.npmrc"
: > "$stage/home/npm-global.npmrc"
chmod 600 "$stage/home/npm-user.npmrc" "$stage/home/npm-global.npmrc"
env -i "PATH=$PATH" "HOME=$stage/home" CI=1 npm ci --ignore-scripts --no-audit --no-fund \
  --userconfig "$stage/home/npm-user.npmrc" --globalconfig "$stage/home/npm-global.npmrc" \
  --engine-strict --strict-peer-deps \
  --include=optional --cache "$stage/cache"
test "$lock" = "$(sha256sum package-lock.json | cut -d' ' -f1)"
tar -C "$stage/cache" -cf "$stage/npm-cache.tar" _cacache
cache_sha=$(sha256sum "$stage/npm-cache.tar" | cut -d' ' -f1)
printf 'lock=%s\ncache_sha=%s\ncache=%s\ntoolchain=%s\n' \
  "$lock" "$cache_sha" "$stage/npm-cache.tar" "$toolchain" >> "$GITHUB_OUTPUT"
if [[ "$case_id" == C03 ]]; then
  phase=OUTER_CHROMIUM
  env -i "PATH=$PATH" "HOME=$stage/home" CI=1 ./node_modules/.bin/playwright install-deps chromium
  bash ../.github/scripts/tgcv-chromium-sandbox.sh prepare
fi
