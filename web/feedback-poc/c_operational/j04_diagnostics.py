"""Fixed diagnostic records for trusted J04 processes, never raw subprocess output."""
from contextlib import contextmanager
from enum import Enum
import re
import subprocess
import sys
import tarfile
import zipfile


class Phase(str, Enum):
    SUPERVISOR = "SUPERVISOR"
    SOURCE_IDENTITY = "SOURCE_IDENTITY"
    GIT_INIT = "GIT_INIT"
    GIT_FETCH = "GIT_FETCH"
    GIT_FETCH_HEAD = "GIT_FETCH_HEAD"
    GIT_CHECKOUT = "GIT_CHECKOUT"
    GIT_APPLY = "GIT_APPLY"
    GIT_TREE = "GIT_TREE"
    GIT_COMMIT = "GIT_COMMIT"
    GIT_ARCHIVE = "GIT_ARCHIVE"
    GIT_CLEAN = "GIT_CLEAN"
    PREFLIGHT_TREE = "PREFLIGHT_TREE"
    PREFLIGHT_HANDOFF = "PREFLIGHT_HANDOFF"
    OUTER_POLICY = "OUTER_POLICY"
    OUTER_NPM = "OUTER_NPM"
    OUTER_CHROMIUM = "OUTER_CHROMIUM"
    WITNESS_FIXTURE = "WITNESS_FIXTURE"
    WITNESS_REVERSE_APPLY = "WITNESS_REVERSE_APPLY"
    WITNESS_TREE = "WITNESS_TREE"
    WITNESS_ARCHIVE = "WITNESS_ARCHIVE"
    WITNESS_EXPORT = "WITNESS_EXPORT"
    J04_LAUNCH = "J04_LAUNCH"
    J04_PROOF = "J04_PROOF"
    LAUNCH_INPUTS = "LAUNCH_INPUTS"
    LAUNCH_APPARMOR = "LAUNCH_APPARMOR"
    LAUNCH_CHROMIUM = "LAUNCH_CHROMIUM"
    LAUNCH_BWRAP = "LAUNCH_BWRAP"
    WORKER_NAMESPACES = "WORKER_NAMESPACES"
    WORKER_APPARMOR = "WORKER_APPARMOR"
    WORKER_MOUNTS = "WORKER_MOUNTS"
    WORKER_EGRESS = "WORKER_EGRESS"
    WORKER_TOOLCHAIN = "WORKER_TOOLCHAIN"
    WORKER_CACHE = "WORKER_CACHE"
    WORKER_RECEIPT = "WORKER_RECEIPT"
    WORKER_TREE = "WORKER_TREE"
    WORKER_INSTALL = "WORKER_INSTALL"
    WORKER_CHROMIUM = "WORKER_CHROMIUM"
    WORKER_DETECTOR = "WORKER_DETECTOR"
    WORKER_VALIDATE = "WORKER_VALIDATE"


WORKER_PHASES = frozenset(phase for phase in Phase if phase.value.startswith("WORKER_"))
LAUNCHER_PHASES = WORKER_PHASES | frozenset(phase for phase in Phase if phase.value.startswith("LAUNCH_"))
ERRORS = {
    subprocess.CalledProcessError: "SUBPROCESS",
    subprocess.TimeoutExpired: "TIMEOUT",
    TimeoutError: "TIMEOUT",
    OSError: "OS",
    ValueError: "REJECTED",
    KeyError: "MISSING",
    TypeError: "TYPE",
    RuntimeError: "REJECTED",
    tarfile.TarError: "REJECTED",
    zipfile.BadZipFile: "REJECTED",
}
RECORD = re.compile(rb"PT0-J04 phase=([A-Z_0-9]+) error=([A-Z]+) rc=(-?[0-9]{1,3}|NA)")


class Failure(RuntimeError):
    def __init__(self, phase, category, code=None):
        self.phase = phase
        self.category = category
        self.code = code
        super().__init__(f"PT0-J04 phase={phase.value} error={category} rc={code if code is not None else 'NA'}")


@contextmanager
def stage(phase):
    try:
        yield
    except Failure:
        raise
    except tuple(ERRORS) as error:
        category = next((name for kind, name in ERRORS.items() if isinstance(error, kind)), "ERROR")
        raise Failure(phase, category, getattr(error, "returncode", None)) from None


def child_failure(result, fallback, allowed):
    # Only one entire record from the expected process is admissible. App output and
    # raw bwrap diagnostics are never relayed and cannot be interpreted as a success.
    match = RECORD.fullmatch(result.stderr.removesuffix(b"\n")) if len(result.stderr) <= 128 else None
    if match is not None:
        phase, category, code = (part.decode("ascii") for part in match.groups())
        if phase in {item.value for item in allowed} and category in ERRORS.values():
            return Failure(Phase(phase), category, None if code == "NA" else int(code))
    return Failure(fallback, "SUBPROCESS", result.returncode)


def run_cli(main, fallback):
    try:
        with stage(fallback):
            main()
    except Failure as error:
        print(error, file=sys.stderr)
        raise SystemExit(1) from None
