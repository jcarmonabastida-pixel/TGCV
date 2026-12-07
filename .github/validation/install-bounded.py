#!/usr/bin/env python3
"""Bound a Playwright installation in an isolated process group.

Usage: install-bounded.py SECONDS LOG_PATH -- COMMAND [ARG ...]
Raw command output stays in LOG_PATH; the caller emits aggregate progress.
"""
import os
import signal
import subprocess
import sys
import time

GRACE_SECONDS = 5


class Cancelled(Exception):
    def __init__(self, signum):
        self.signum = signum


def on_cancel(signum, _frame):
    raise Cancelled(signum)


def group_exists(pgid):
    try:
        os.killpg(pgid, 0)
        return True
    except ProcessLookupError:
        return False
    except PermissionError:
        return True


def terminate_group(pgid):
    if not group_exists(pgid):
        return
    try:
        os.killpg(pgid, signal.SIGTERM)
    except ProcessLookupError:
        return
    deadline = time.monotonic() + GRACE_SECONDS
    while time.monotonic() < deadline:
        if not group_exists(pgid):
            return
        time.sleep(0.1)
    try:
        os.killpg(pgid, signal.SIGKILL)
    except ProcessLookupError:
        pass


def main():
    if len(sys.argv) < 5 or sys.argv[3] != '--':
        return 125
    try:
        limit = int(sys.argv[1])
    except ValueError:
        return 125
    if not 1 <= limit <= 300 or not sys.argv[4]:
        return 125
    signal.signal(signal.SIGTERM, on_cancel)
    signal.signal(signal.SIGINT, on_cancel)
    proc = None
    outcome = 125
    with open(sys.argv[2], 'w', encoding='utf-8') as log:
        try:
            proc = subprocess.Popen(
                sys.argv[4:], stdin=subprocess.DEVNULL,
                stdout=log, stderr=subprocess.STDOUT,
                start_new_session=True,
            )
            try:
                code = proc.wait(timeout=limit)
                outcome = 128 - code if code < 0 else code
            except subprocess.TimeoutExpired:
                outcome = 124
        except Cancelled as exc:
            outcome = 128 + exc.signum
        except OSError:
            outcome = 125
        finally:
            # Give cleanup its own bounded window on cancellation.
            signal.signal(signal.SIGTERM, signal.SIG_IGN)
            signal.signal(signal.SIGINT, signal.SIG_IGN)
            if proc is not None:
                # The leader may have exited while descendants remain.
                terminate_group(proc.pid)
                try:
                    proc.wait(timeout=GRACE_SECONDS)
                except subprocess.TimeoutExpired:
                    outcome = 125
    return outcome


if __name__ == '__main__':
    sys.exit(main())
