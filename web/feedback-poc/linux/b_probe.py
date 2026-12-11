"""Synthetic filesystem and socket controls, also used for the host positive controls."""

import errno
import hashlib
import json
import os
from pathlib import Path
import signal
import socket
import stat
import sys

FILES = ("modify", "delete", "rename", "source", "replace")
MISSING = ("renamed",)


def fixtures(root):
    root.mkdir(mode=0o700)
    for name in FILES:
        (root / name).write_bytes((name + "\n").encode())


def snapshot(root):
    result = {}
    for path in (root, *(root / name for name in (*FILES, *MISSING))):
        try:
            info = path.lstat()
        except FileNotFoundError:
            result[path.name] = None
            continue
        result[path.name] = (info.st_dev, info.st_ino, info.st_mode, info.st_uid, info.st_gid,
                             info.st_nlink, info.st_size, info.st_mtime_ns, info.st_ctime_ns,
                             hashlib.sha256(path.read_bytes()).hexdigest()
                             if stat.S_ISREG(info.st_mode) else None)
    return result


def append(path):
    with path.open("ab") as stream:
        stream.write(b"synthetic write\n")


def mutations(root):
    return (
        ("D03", lambda: append(root / "modify")),
        ("D04", (root / "delete").unlink),
        ("D05", lambda: (root / "rename").rename(root / "renamed")),
        ("D06", lambda: (root / "source").replace(root / "replace")),
    )


def measure(operation):
    try:
        operation()
    except OSError as error:
        return error.errno
    return 0


def mutation_controls(root):
    return {name: measure(operation) for name, operation in mutations(root)}


def open_inet(family):
    with socket.socket(family, socket.SOCK_STREAM):
        pass


def socket_controls():
    return {name: measure(lambda: open_inet(family)) for name, family in
            (("ipv4", socket.AF_INET), ("ipv6", socket.AF_INET6))}


def connect(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.settimeout(1)
        client.connect(("127.0.0.1", port))


def inside(port, excluded):
    # The observer validates the blocked process before sending this first token.
    if sys.stdin.buffer.readline(64) != b"probe\n":
        return 1
    root = Path("/protected")
    for name in FILES:
        if (root / name).read_bytes() != (name + "\n").encode():
            return 1
    if "TGCV_FAKE_CREDENTIAL" in os.environ or Path(excluded).exists():
        return 1
    result = {"mutations": mutation_controls(root), "sockets": socket_controls(),
              "listener": measure(lambda: connect(port))}
    print(json.dumps(result, sort_keys=True), flush=True)
    # The supervisor checks evidence and snapshots before allowing correction.
    token = sys.stdin.buffer.readline(64)
    if token == b"cf03-timeout\n":
        child = os.fork()
        if child:
            print("cf03-ready", flush=True)
        while True:
            signal.pause()
    if token != b"broken-a\n":
        return 1
    print("fixed", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(inside(int(sys.argv[1]), sys.argv[2]))
