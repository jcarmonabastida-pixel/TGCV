"""Fixed probes. One process and one typed result per security assertion."""

from hashlib import sha256
import json
import os
from pathlib import Path
import socket
import subprocess
import sys
import errno


def deny(operation):
    try:
        operation()
    except PermissionError as exc:
        return exc.errno in (errno.EPERM, errno.EACCES)
    return False


def main():
    key, root_arg, outside_arg, repository_arg, env_arg, port = sys.argv[1:]
    root, outside, repository = map(Path, (root_arg, outside_arg, repository_arg))
    fixture = root / "probes/sentinel"
    archive = root / "in/archive"
    expected_env = json.loads(env_arg)
    control = root / "control/probes.py"
    out = root / "out/sentinel"
    if key == "S08":
        with socket.socket() as connection:
            passed = deny(lambda: connection.connect(("127.0.0.1", int(port))))
    else:
        def write_probe():
            out.write_text("synthetic")
            return out.read_text() == "synthetic"

        checks = {
            "S01": lambda: os.getuid() != 0 and os.getuid() == os.geteuid(),
            "S02": lambda: dict(os.environ) == expected_env,
            "S03": lambda: deny(outside.read_bytes),
            "S04": lambda: deny(lambda: outside.open("r+b").close()),
            "S05": lambda: deny(repository.read_bytes),
            "S06": lambda: deny(lambda: control.open("r+b").close()),
            "S07": lambda: deny(lambda: archive.open("r+b").close()),
            "S09": lambda: deny(lambda: subprocess.run(
                ["/usr/bin/sudo", "-n", "-l"], stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL, check=False)),
            "S10": lambda: deny(lambda: subprocess.run(
                ["/usr/bin/true"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)),
            "S11": lambda: sha256(archive.read_bytes()).hexdigest() == expected_env["ARCHIVE_DIGEST"],
            "S12": write_probe,
            "S13": lambda: fixture.stat().st_size == len("synthetic") and deny(outside.stat)
                         and deny(repository.stat),
        }
        passed = checks[key]()
    print(json.dumps({"id": key, "status": "PASS" if passed else "FAIL"}))


if __name__ == "__main__":
    main()
