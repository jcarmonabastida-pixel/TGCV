"""Only code invoked by the C broker inside the approved sandbox."""
import errno
import json
import os
from pathlib import Path
import socket
import sys


def main():
    port, canary = sys.argv[1:]
    request = json.loads(sys.stdin.buffer.readline(256))
    offset, mediator_pid = request
    if type(offset) is not int or not 0 <= offset <= 65535:
        return 2
    if type(mediator_pid) is not int or mediator_pid <= 1:
        return 2
    if Path(canary).exists() or Path(f"/proc/{mediator_pid}/environ").exists():
        return 2
    if set(os.environ) != {"LC_ALL", "PATH", "PWD"}:
        return 2
    denied = {errno.EACCES, errno.EPERM}
    for family in (socket.AF_INET, socket.AF_INET6):
        try:
            with socket.socket(family, socket.SOCK_STREAM) as client:
                client.settimeout(0.25)
                address = "127.0.0.1" if family == socket.AF_INET else "::1"
                client.connect((address, int(port)))
        except OSError as error:
            if error.errno not in denied:
                return 2
        else:
            return 2
    with Path("/protected/source.txt").open("rb") as source:
        source.seek(offset)
        chunk = source.read(97)
    print(json.dumps({"offset": offset, "hex": chunk[:96].hex(), "more": len(chunk) > 96}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
