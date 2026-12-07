#!/usr/bin/env python3
"""Run an installer with a bounded lifetime and Linux descendant-tree cleanup.

Usage: install-bounded.py SECONDS LOG_PATH -- COMMAND [ARG ...]
Only the command's raw output is recorded in LOG_PATH.
"""
import os
import signal
import subprocess
import sys
import time

GRACE_SECONDS = 5
POLL_SECONDS = 0.1


class Cancelled(Exception):
    def __init__(self, signum):
        self.signum = signum


def on_cancel(signum, _frame):
    raise Cancelled(signum)


def read_proc_stat(pid):
    """Return (ppid, state, starttime) or None; starttime limits PID reuse."""
    try:
        with open(f'/proc/{pid}/stat', encoding='ascii') as handle:
            line = handle.read()
        # comm may contain spaces and parentheses: split after final ')'.
        fields = line[line.rfind(')') + 2:].split()
        return int(fields[1]), fields[0], int(fields[19])
    except (OSError, ValueError, IndexError):
        return None


def descendants(root):
    """Snapshot descendants by PPID, across process groups and sessions."""
    processes = {}
    try:
        entries = os.listdir('/proc')
    except OSError:
        return {}
    for entry in entries:
        if entry.isdecimal():
            stat = read_proc_stat(int(entry))
            if stat is not None:
                processes[int(entry)] = stat
    found = {}
    pending = [root]
    while pending:
        parent = pending.pop()
        for pid, (ppid, state, born) in processes.items():
            if ppid == parent and pid not in found:
                found[pid] = born
                pending.append(pid)
    return found


def still_same(pid, born):
    stat = read_proc_stat(pid)
    return stat is not None and stat[2] == born and stat[1] != 'Z'


def signal_snapshot(snapshot, sig):
    for pid, born in snapshot.items():
        if still_same(pid, born):
            try:
                os.kill(pid, sig)
            except (ProcessLookupError, PermissionError):
                pass


def group_signal(group, sig):
    try:
        os.killpg(group, sig)
    except (ProcessLookupError, PermissionError):
        pass


def cleanup(proc, tracked):
    """Kill tracked descendants, including ones that left the initial group."""
    if proc is None:
        return True
    # Snapshot before signalling: descendants may be reparented on leader exit.
    tracked.update(descendants(proc.pid))
    # Prefer descendants first so that parents can reap them.
    signal_snapshot(tracked, signal.SIGTERM)
    group_signal(proc.pid, signal.SIGTERM)
    deadline = time.monotonic() + GRACE_SECONDS
    while time.monotonic() < deadline:
        tracked.update(descendants(proc.pid))
        if not any(still_same(pid, born) for pid, born in tracked.items()):
            break
        time.sleep(POLL_SECONDS)
    tracked.update(descendants(proc.pid))
    signal_snapshot(tracked, signal.SIGKILL)
    group_signal(proc.pid, signal.SIGKILL)
    try:
        proc.wait(timeout=GRACE_SECONDS)
    except subprocess.TimeoutExpired:
        return False
    return not any(still_same(pid, born) for pid, born in tracked.items())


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
    tracked = {}
    try:
        with open(sys.argv[2], 'w', encoding='utf-8') as log:
            try:
                proc = subprocess.Popen(
                    sys.argv[4:], stdin=subprocess.DEVNULL,
                    stdout=log, stderr=subprocess.STDOUT,
                    start_new_session=True,
                )
                deadline = time.monotonic() + limit
                while True:
                    tracked.update(descendants(proc.pid))
                    remaining = deadline - time.monotonic()
                    if remaining <= 0:
                        outcome = 124
                        break
                    try:
                        code = proc.wait(timeout=min(POLL_SECONDS, remaining))
                    except subprocess.TimeoutExpired:
                        continue
                    outcome = 128 - code if code < 0 else code
                    break
            except Cancelled as exc:
                outcome = 128 + exc.signum
            except OSError:
                outcome = 125
            finally:
                signal.signal(signal.SIGTERM, signal.SIG_IGN)
                signal.signal(signal.SIGINT, signal.SIG_IGN)
                if not cleanup(proc, tracked):
                    outcome = 125
    except OSError:
        return 125
    return outcome


if __name__ == '__main__':
    sys.exit(main())
