#!/usr/bin/env bash
# PC01: scoped, ephemeral AppArmor user namespace compatibility.
# Run only on the authorized disposable Ubuntu 24.04 runner.
set -euo pipefail
[[ "${RUNNER_OS:-}" == Linux && "${GITHUB_ACTIONS:-}" == true ]]
. /etc/os-release
[[ "$ID" == ubuntu && "$VERSION_ID" == 24.04 ]]
[[ $# == 2 ]]
mode=$1
state=$2
[[ "$state" == "$RUNNER_TEMP/tgcv-apparmor" ]]
profile=tgcv-playwright-chromium
flag=/proc/sys/kernel/apparmor_restrict_unprivileged_userns
profiles=/sys/kernel/security/apparmor/profiles
case "$mode" in
prepare)
  umask 077
  mkdir -- "$state"
  cat "$flag" > "$state/global.before"
  [[ $(cat "$state/global.before") == 1 ]]
  sudo -n cat "$profiles" > "$state/profiles.before"
  if grep -Eq "^$profile " "$state/profiles.before"; then exit 1; else [[ $? == 1 ]]; fi
  printf 'PASS\n' > "$state/ownership"
  executable=$(cd "$GITHUB_WORKSPACE/candidate/web" && node -e 'process.stdout.write(require("@playwright/test").chromium.executablePath())')
  executable=$(realpath -e -- "$executable")
  [[ "$executable" =~ ^/[a-zA-Z0-9_./-]+/chromium-[0-9]+/chrome-linux(64)?/chrome$ ]]
  [[ -f "$executable" && -x "$executable" ]]
  printf 'abi <abi/4.0>,\ninclude <tunables/global>\nprofile %s "%s" flags=(unconfined) {\n  userns,\n}\n' "$profile" "$executable" > "$state/profile"
  sudo -n apparmor_parser -a -K "$state/profile"
  sudo -n cat "$profiles" > "$state/profiles.loaded"
  grep -Eq "^$profile " "$state/profiles.loaded"
  cmp -s "$flag" "$state/global.before"
  printf 'PASS\n' > "$state/prepare"
  ;;
cleanup)
  [[ -d "$state" && -f "$state/profiles.before" ]] || exit 1
  sudo -n cat "$profiles" > "$state/profiles.current"
  [[ -f "$state/ownership" && $(cat "$state/ownership") == PASS ]]
  if grep -Eq "^$profile " "$state/profiles.current"; then
    [[ -f "$state/profile" ]]
    sudo -n apparmor_parser -R -K "$state/profile"
  fi
  sudo -n cat "$profiles" > "$state/profiles.after"
  if grep -Eq "^$profile " "$state/profiles.after"; then exit 1; else [[ $? == 1 ]]; fi
  cmp -s "$flag" "$state/global.before"
  cmp -s <(sort "$state/profiles.before") <(sort "$state/profiles.after")
  printf 'PASS\n' > "$state/cleanup"
  ;;
*) exit 125 ;;
esac
