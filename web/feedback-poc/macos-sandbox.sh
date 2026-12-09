#!/bin/bash
set -euo pipefail

[[ $(uname -s) == Darwin && $(uname -m) == x86_64 && $(id -u) != 0 ]]
[[ -x /usr/bin/sandbox-exec ]]
ROOT=$(mktemp -d)
ROOT=$(cd "$ROOT" && pwd -P)
OUTSIDE=$(mktemp)
trap 'rm -rf -- "$ROOT"; rm -f -- "$OUTSIDE"' EXIT
# Reject metacharacters before generating the sandbox policy.
PYTHON=$(python3 -c 'import os,sys; print(os.path.realpath(sys.executable))')
LIB=$(python3 -c 'import os,sysconfig; print(os.path.realpath(sysconfig.get_path("stdlib")))')
for path in "$ROOT" "$PYTHON" "$LIB"; do [[ "$path" =~ ^/[a-zA-Z0-9._/-]+$ ]]; done
mkdir -p "$ROOT/in" "$ROOT/out" "$ROOT/control"
for file in job.py contract.py adapters.py coordinator.py integration.py git_adapter.py handoff.py; do
  cp -- "$file" "$ROOT/control/"
done
# Only a regular archive enters the perimeter. The Python reader validates every ZIP entry.
[[ -d "$INBOUND" && ! -L "$INBOUND" ]]
shopt -s dotglob nullglob
files=("$INBOUND"/*)
[[ ${#files[@]} == 1 && -f "${files[0]}" && ! -L "${files[0]}" ]]
[[ $(stat -f %z "${files[0]}") -le 65536 ]]
cp -- "${files[0]}" "$ROOT/in/archive"
# Runtime access is narrowed to the C library and verified Python installation.
cat > "$ROOT/profile.sb" <<POLICY
(version 1)
(deny default)
(allow process-exec (literal "$PYTHON"))
(allow file-read-metadata)
(allow file-read-data (subpath "/usr/lib") (subpath "/System/Library")
  (subpath "$LIB") (literal "$PYTHON") (subpath "$ROOT/control") (subpath "$ROOT/in")
  (subpath "$ROOT/out") (literal "/dev/null"))
(allow file-write* (subpath "$ROOT/out") (literal "/dev/null"))
POLICY
run_confined() {
  env -i PATH=/usr/bin:/bin HOME="$ROOT/out" TMPDIR="$ROOT/out" \
    POC_RUN="$POC_RUN" POC_ATTEMPT="$POC_ATTEMPT" POC_CONTROL="$POC_CONTROL" \
    POC_CANDIDATE="$POC_CANDIDATE" POC_EPOCH="$POC_EPOCH" ARTIFACT_ID="$ARTIFACT_ID" \
    ARCHIVE_DIGEST="$ARCHIVE_DIGEST" MANIFEST_DIGEST="$MANIFEST_DIGEST" \
    INBOUND="$ROOT/in" OUTBOUND="$ROOT/out/manifest.json" GITHUB_OUTPUT="$ROOT/out/outputs" \
    /usr/bin/sandbox-exec -f "$ROOT/profile.sb" "$PYTHON" -B -S "$@"
}
run_confined - "$OUTSIDE" <<'PY'
import os
import socket
import subprocess
import sys

def denied(operation):
    try:
        operation()
    except PermissionError:
        return
    raise SystemExit("Perimeter probe unexpectedly allowed")

assert os.geteuid() != 0
assert not any("TOKEN" in key or "SECRET" in key or "KEY" in key for key in os.environ)
denied(lambda: open(sys.argv[1], "rb"))
denied(lambda: open(sys.argv[1], "wb"))
denied(lambda: socket.socket().connect(("127.0.0.1", 1)))
denied(lambda: subprocess.run(("/usr/bin/sudo", "-n", "true"), check=False))
print("Perimeter probes PASS")
PY
run_confined "$ROOT/control/job.py" correct
cp -- "$ROOT/out/manifest.json" "$OUTBOUND"
# Never copy arbitrary agent output into the Actions command channel.
printf 'manifest_digest=%s\n' "$(shasum -a 256 "$OUTBOUND" | cut -d' ' -f1)" >> "$GITHUB_OUTPUT"
