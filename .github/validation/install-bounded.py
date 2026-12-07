#!/usr/bin/env python3
"""Linux subreaper supervisor for unprivileged browser downloads."""
import ctypes
import os
import signal
import subprocess
import sys
import time

POLL = 0.02
GRACE = 5


def enable_subreaper():
    libc = ctypes.CDLL(None, use_errno=True)
    enabled = ctypes.c_int()
    if libc.prctl(36, 1, 0, 0, 0) or libc.prctl(37, ctypes.byref(enabled), 0, 0, 0) or enabled.value != 1:
        raise OSError("subreaper unavailable")
    fd = os.pidfd_open(os.getpid())
    try:
        signal.pidfd_send_signal(fd, 0)
    finally:
        os.close(fd)


def direct_children():
    with os.scandir("/proc") as entries:
        for entry in entries:
            if not entry.name.isdecimal():
                continue
            try:
                with open(entry.path + "/stat", "rb") as stream:
                    fields = stream.read().rsplit(b")", 1)[1].split()
                if int(fields[1]) == os.getpid():
                    yield int(entry.name)
            except (OSError, ValueError, IndexError):
                continue


def signal_child(pid, sig):
    try:
        fd = os.pidfd_open(pid)
    except ProcessLookupError:
        return
    try:
        if os.waitid(os.P_PIDFD, fd, os.WEXITED | os.WNOHANG | os.WNOWAIT) is None:
            signal.pidfd_send_signal(fd, sig)
    except (ChildProcessError, ProcessLookupError):
        pass
    finally:
        os.close(fd)


def clean(proc):
    for sig in (signal.SIGTERM, signal.SIGKILL):
        signalled = set()
        deadline = time.monotonic() + GRACE
        while True:
            try:
                while True:
                    pid, status = os.waitpid(-1, os.WNOHANG)
                    if pid == 0:
                        break
                    signalled.discard(pid)
                    if pid == proc.pid:
                        proc.returncode = os.waitstatus_to_exitcode(status)
                    if time.monotonic() >= deadline:
                        break
            except ChildProcessError:
                return True
            if time.monotonic() >= deadline:
                break
            for pid in direct_children():
                if time.monotonic() >= deadline:
                    break
                if pid not in signalled:
                    try:
                        signal_child(pid, sig)
                    except PermissionError:
                        pass
                    signalled.add(pid)
            time.sleep(min(POLL, max(0, deadline - time.monotonic())))
    return False


def main(args):
    if len(args) < 4 or args[2] != "--" or not args[3]:
        return 125
    try:
        limit = int(args[0])
    except ValueError:
        return 125
    if not 1 <= limit <= 300:
        return 125
    cancelled = None

    def request_cancel(signum, _frame):
        nonlocal cancelled
        if cancelled is None:
            cancelled = signum

    try:
        signal.signal(signal.SIGTERM, request_cancel)
        signal.signal(signal.SIGINT, request_cancel)
        enable_subreaper()
        with open(args[1], "wb") as log:
            if cancelled is not None:
                return 128 + cancelled
            proc = subprocess.Popen(args[3:], stdin=subprocess.DEVNULL,
                                    stdout=log, stderr=subprocess.STDOUT,
                                    start_new_session=True)
            outcome = 125
            try:
                deadline = time.monotonic() + limit
                while cancelled is None:
                    code = proc.poll()
                    if code is not None:
                        outcome = 128 - code if code < 0 else code
                        break
                    remaining = deadline - time.monotonic()
                    if remaining <= 0:
                        outcome = 124
                        break
                    time.sleep(min(POLL, remaining))
                else:
                    outcome = 128 + cancelled
            finally:
                if not clean(proc):
                    outcome = 125
            if outcome != 125 and cancelled is not None:
                return 128 + cancelled
            return outcome
    except (OSError, AttributeError):
        return 125


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
