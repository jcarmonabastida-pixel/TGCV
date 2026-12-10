#!/usr/bin/env bash
# Distribution launcher. No production credentials are passed into the namespace.
set -euo pipefail

fail() { printf '%s\n' "$1" >&2; exit 1; }
. /etc/os-release
[[ "$ID:$VERSION_ID" == ubuntu:24.04 && "$(uname -m)" == x86_64 ]] || fail j02-platform
[[ "$(id -u)" != 0 ]] || fail j02-uid
[[ "$(cat /sys/module/apparmor/parameters/enabled)" == Y ]] || fail j02-apparmor
[[ "$(cat /proc/sys/kernel/apparmor_restrict_unprivileged_userns)" == 1 ]] || fail j02-global-policy
[[ "$(readlink -f /usr/bin/bwrap)" == /usr/bin/bwrap ]] || fail j02-bwrap-path
[[ "$(stat -c '%u:%a' /usr/bin/bwrap)" == 0:755 ]] || fail j02-bwrap-mode
dpkg-query -S /usr/bin/bwrap >/dev/null || fail j02-bwrap-package
profile=/usr/share/apparmor/extra-profiles/bwrap-userns-restrict
dpkg-query -S "$profile" >/dev/null || fail j02-profile-package
cmp -s "$profile" /etc/apparmor.d/bwrap-userns-restrict || fail j02-profile-copy

ulimit -f 1
exec /usr/bin/env -i PATH=/usr/bin:/bin \
  /usr/bin/bwrap --unshare-all --die-with-parent --new-session --cap-drop ALL \
    --seccomp "$1" --ro-bind /usr/lib /usr/lib --ro-bind /usr/lib64 /usr/lib64 \
    --ro-bind /usr/bin/python3 /usr/bin/python3 \
    --symlink usr/lib /lib --symlink usr/lib64 /lib64 \
    --ro-bind "$2" /b_probe.py --ro-bind "$3" /protected \
    --proc /proc --remount-ro /proc --remount-ro / --chdir / \
    --clearenv --setenv PATH /usr/bin:/bin --setenv LC_ALL C -- \
    /usr/bin/python3 -IB /b_probe.py "$4" "$5"
