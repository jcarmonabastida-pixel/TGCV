#!/usr/bin/env bash
set -euo pipefail

version=159.0.8154.6
revision=1255
archive_sha=77a6442fd3c8acd3bef9e1067fc26f5ef464277d22f0e8cb58dc3e4077a3e458
binary_sha=24eb0a14de64ab0c9c2e283a5512ca817db64af8fd853cdb4d818f19a8e23b9b
bundle=chrome-headless-shell-linux64
profiles=/sys/kernel/security/apparmor/profiles

fail() { printf '%s\n' "$*" >&2; return 1; }

parents=(/opt /usr/local/lib /var/lib)

protected() {
  local details uid mode
  [[ ! -L "$1" ]] || return 1
  details=$(stat -c '%u %a' -- "$1") || return 1
  read -r uid mode <<< "$details"
  [[ "$uid" == 0 && "$mode" =~ ^[0-7]{3,4}$ ]] &&
    (( (8#$mode & 06022) == 0 ))
}

protected_chain() {
  local path=$1 component status=0
  local -a components
  IFS=/ read -ra components <<< "${path#/}"
  path=/
  for component in "" "${components[@]}"; do
    if [[ -n "$component" ]]; then path=${path%/}/$component; fi
    stat -c 'path=%n type=%F uid=%u gid=%g mode=%a' -- "$path" >&2 || status=1
    if [[ -L "$path" ]]; then
      printf 'symlink target: %s\n' "$(readlink -- "$path")" >&2
    fi
    if command -v getfacl >/dev/null && [[ -d "$path" && ! -L "$path" ]]; then
      getfacl -c -n -p -P -- "$path" >&2 || status=1
    fi
    if [[ ! -d "$path" ]] || ! protected "$path"; then
      printf 'Rejected component: %s\n' "$path" >&2
      # Never traverse an unsafe ancestor.
      return 1
    fi
  done
  return "$status"
}

select_parent() {
  local candidate selected=''
  for candidate in "${parents[@]}"; do
    printf 'Evaluating Chromium staging parent %s\n' "$candidate" >&2
    namei -l -- "$candidate" >&2 || true
    if protected_chain "$candidate" && [[ -z "$selected" ]]; then
      selected=$candidate
    fi
  done
  [[ -n "$selected" ]] || { fail 'No protected Chromium installation parent'; return 1; }
  printf '%s\n' "$selected"
}

profile_entries() {
  sudo -n /usr/bin/cat "$profiles" | awk -v name="$1" '$1 == name'
}

verify_digest() {
  printf '%s  %s\n' "$1" "$2" | sha256sum --check --status
}

cleanup() {
  local directory=$1 parent=${1%/*} name policy entries
  if [[ ! " ${parents[*]} " == *" $parent "* ||
        ! "${directory##*/}" =~ ^tgcv-chromium-1255\.[a-zA-Z0-9]{10}$ ]]; then
    fail 'Invalid Chromium staging directory'; return 1
  fi
  protected_chain "$parent" || return 1
  name=${directory##*/}
  policy=$directory/profile
  entries=$(profile_entries "$name") || return 1
  if [[ -n "$entries" ]]; then
    protected "$directory" && protected "$policy" &&
      sudo -n /usr/sbin/apparmor_parser -K -R "$policy" || return 1
  fi
  entries=$(profile_entries "$name") || return 1
  [[ -z "$entries" ]] || { fail "AppArmor profile still loaded: $name"; return 1; }
  if [[ -e "$directory" || -L "$directory" ]]; then
    protected "$directory" && sudo -n /usr/bin/rm -rf -- "$directory" || return 1
  fi
  [[ ! -e "$directory" && ! -L "$directory" ]] || return 1
  printf 'Verified removal of %s and its staging directory\n' "$name"
}

prepare() (
  directory=''
  archive=''
  [[ $EUID -ne 0 && $(uname -m) == x86_64 ]] || fail 'Expected an ordinary x86_64 runner user'
  [[ $(cat /sys/module/apparmor/parameters/enabled) == Y ]] || fail 'AppArmor must be active'
  [[ $(cat /proc/sys/kernel/apparmor_restrict_unprivileged_userns) == 1 ]] ||
    fail 'Expected AppArmor user namespace restriction'
  parent=$(select_parent)
  printf 'Selected Chromium staging parent: %s\n' "$parent"
  node --input-type=module - "$revision" "$version" <<'NODE'
import { readFileSync } from 'node:fs';
const [revision, browserVersion] = process.argv.slice(2);
const manifest = JSON.parse(readFileSync('node_modules/playwright-core/browsers.json', 'utf8'));
const shell = manifest.browsers.find(({ name }) => name === 'chromium-headless-shell');
if (shell?.revision !== revision || shell?.browserVersion !== browserVersion) {
  throw new Error('Locked Playwright Chromium no longer matches the approved browser');
}
NODE

  trap 'release_on_exit "$?" "${directory:-}" "${archive:-}"' EXIT
  trap 'exit 130' INT
  trap 'exit 143' TERM
  archive=$(mktemp)
  curl --fail --silent --show-error --location --proto "=https" --proto-redir "=https" --max-time 120 \
    "https://storage.googleapis.com/chrome-for-testing-public/$version/linux64/$bundle.zip" --output "$archive"
  directory=$(sudo -n /usr/bin/mktemp -d "$parent/tgcv-chromium-$revision.XXXXXXXXXX")
  printf 'directory=%s\n' "$directory" >> "$GITHUB_OUTPUT"
  name=${directory##*/}
  binary=$directory/$bundle/chrome-headless-shell
  protected "$directory" || fail 'Unprotected staging directory'
  sudo -n /usr/bin/install -m 0644 /dev/null "$directory/browser.zip"
  sudo -n /usr/bin/tee "$directory/browser.zip" < "$archive" >/dev/null
  printf '%s  %s\n' "$archive_sha" "$directory/browser.zip" |
    sudo -n /usr/bin/sha256sum --check --status || fail 'Unexpected Chromium archive digest'
  sudo -n /usr/bin/unzip -q "$directory/browser.zip" -d "$directory"
  sudo -n /usr/bin/rm -- "$directory/browser.zip"
  unsafe=$(sudo -n /usr/bin/find "$directory/$bundle" \( ! -type d ! -type f -o ! -uid 0 -o -perm /6022 \) -print -quit)
  [[ -z "$unsafe" ]] || fail "Unprotected Chromium bundle entry: $unsafe"
  sudo -n /usr/bin/chmod 0755 "$directory"
  [[ -f "$binary" && -x "$binary" ]] || fail 'Chromium executable unavailable'
  verify_digest "$binary_sha" "$binary" || fail 'Unexpected Chromium executable digest'
  installed_version=$(setpriv --no-new-privs "$binary" --version)
  [[ "$installed_version" == *" $version" ]] || fail 'Unexpected Chromium executable version'

  entries=$(profile_entries "$name")
  [[ -z "$entries" ]] || fail 'AppArmor profile name is already in use'
  sudo -n /usr/bin/install -m 0644 /dev/null "$directory/profile"
  sudo -n /usr/bin/tee "$directory/profile" >/dev/null <<PROFILE
abi <abi/4.0>,
profile "$name" "$binary" flags=(unconfined) {
  userns,
}
PROFILE
  protected "$directory/profile" || fail 'Unprotected AppArmor profile'
  sudo -n /usr/sbin/apparmor_parser -K -a "$directory/profile"
  entries=$(profile_entries "$name")
  [[ "$entries" == "$name (unconfined)" ]] || fail 'Expected AppArmor profile did not load'
  printf 'executable=%s\n' "$binary" >> "$GITHUB_OUTPUT"
  rm -- "$archive"
  trap - EXIT INT TERM
  printf 'Verified Chromium %s (Playwright revision %s), UID %s, exact-path AppArmor profile %s\n' \
    "$version" "$revision" "$EUID" "$name"
)

release_on_exit() {
  local status=$1 directory=$2 archive=$3
  trap - EXIT INT TERM
  if [[ -n "$directory" ]] && ! cleanup "$directory"; then
    printf 'Failed to clean up Chromium staging directory: %s\n' "$directory" >&2
    status=1
  fi
  if [[ -n "$archive" ]]; then rm -f -- "$archive" || status=1; fi
  exit "$status"
}

if [[ ${BASH_SOURCE[0]} == "$0" ]]; then
  case "${1:-}" in
    prepare) prepare ;;
    diagnose) select_parent ;;
    cleanup) cleanup "${2:?Missing staging directory}" ;;
    *) fail 'Expected diagnose, prepare or cleanup' ;;
  esac
fi
