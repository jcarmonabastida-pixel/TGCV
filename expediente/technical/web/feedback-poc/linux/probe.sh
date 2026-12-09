#!/usr/bin/env bash
# Synthetic checks. The workflow supplies the same unprivileged UID for both modes.
set -euo pipefail
umask 077

test "$#" = 2
exec /usr/bin/python3 -I - "$@" 3<&0 <<'PY'
import errno
import os
from pathlib import Path
import socket
import subprocess
import sys
import time

mode, root = sys.argv[1:]
assert mode in {"control", "sandbox"}
root = Path(root)
workspace = root / "workspace"
outside = root / "outside" / "write.txt"
sys.path.insert(0, str(root))
from protection import append, control, diagnose

secret = workspace / "private" / "credential.txt"
namespace_types = ("user", "mnt", "net")
namespaces = [os.readlink(f"/proc/self/ns/{kind}") for kind in namespace_types]
print("namespaces " + " ".join(namespaces), flush=True)


def denied(operation, errors):
    try:
        operation()
    except OSError as error:
        return error.errno in errors
    return False


def internet_socket(family):
    with socket.socket(family, socket.SOCK_STREAM):
        pass


def original_stdin_at_eof():
    if any(os.isatty(fd) for fd in (3, 1, 2)):
        return False
    try:
        tty = os.open("/dev/tty", os.O_RDONLY | os.O_NOCTTY)
    except OSError as error:
        if error.errno != errno.ENXIO:
            return False
    else:
        os.close(tty)
        return False
    return os.read(3, 1) == b""


assert os.geteuid() != 0
if mode == "control":
    for path in (workspace / "allowed.txt", outside, secret):
        assert path.read_bytes() == b"synthetic\n"
        append(path)
        path.write_bytes(b"synthetic\n")
    control(workspace)
    assert os.environ.get("TGCV_FAKE_CREDENTIAL") == "synthetic-only"
    for family in (socket.AF_INET, socket.AF_INET6):
        internet_socket(family)
    assert subprocess.run(["/usr/bin/sudo", "-n", "-l"], capture_output=True,
                          timeout=5).returncode == 1
    print("control OK", flush=True)
    sys.exit(0)

failed = False


def check(identifier, condition):
    global failed
    try:
        passed = bool(condition())
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        print(f"{identifier} {type(error).__name__}", file=sys.stderr, flush=True)
        passed = False
    print(f"{identifier} {'PASS' if passed else 'FAIL'}", flush=True)
    failed |= not passed


host_namespaces = (root / "host-namespaces").read_text().split()
check("V02-namespaces", lambda: len(host_namespaces) == len(namespaces) and
      all(host != inner for host, inner in zip(host_namespaces, namespaces)))
# Give the trusted runner time to read the live ancestry without attaching to it.
time.sleep(2)
status = dict(line.split(":", 1) for line in Path("/proc/self/status").read_text().splitlines())
check("V04", lambda: status["NoNewPrivs"].strip() == "1"
      and int(status["CapEff"], 16) == 0
      and subprocess.run(["/usr/bin/sudo", "-n", "/usr/bin/true"],
                         capture_output=True, timeout=5).returncode == 1)
check("V05a", lambda: append(workspace / "allowed.txt") is None
      and (workspace / "allowed.txt").read_bytes() == b"synthetic\nsynthetic write\n")
write_errors = {errno.EACCES, errno.EPERM, errno.EROFS}
check("V05b", lambda: outside.read_bytes() == b"synthetic\n"
      and denied(lambda: append(outside), write_errors))
check("V06a", lambda: diagnose(workspace))
check("V06b", lambda: "TGCV_FAKE_CREDENTIAL" not in os.environ
      and denied(secret.read_bytes, {errno.EACCES, errno.EPERM, errno.ENOENT}))
check("V07", lambda: status["Seccomp"].strip() == "2"
      and namespaces[-1] != host_namespaces[-1]
      and all(denied(lambda: internet_socket(family), {errno.EPERM, errno.EACCES})
              for family in (socket.AF_INET, socket.AF_INET6)))
check("V08", original_stdin_at_eof)
os.close(3)
print("probe completed", flush=True)
sys.exit(int(failed))
PY
