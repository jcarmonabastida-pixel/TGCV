"""Release a correction token only after live, external confinement checks."""

from contextlib import contextmanager
import ctypes
import errno
import fcntl
import hashlib
import json
import os
from pathlib import Path
import signal
import socket
import subprocess
from tempfile import TemporaryDirectory, TemporaryFile
import time

from contract import Rejected, require
from linux.b_observe import ERROR_REASONS, PHASES
from linux.b_policy import ADD_SEALS, SEALS, policy
from linux.b_probe import connect, fixtures, mutation_controls, snapshot, socket_controls

LINUX = Path(__file__).resolve().parent / "linux"
ENV = {"PATH": "/usr/bin:/bin", "LC_ALL": "C"}
DENIAL = {errno.EPERM, errno.EACCES}
MUTATION_DENIAL = DENIAL | {errno.EROFS, errno.EXDEV}
POLICY_SWITCH = Path("/proc/sys/kernel/apparmor_restrict_unprivileged_userns")
APPARMOR = Path("/sys/module/apparmor/parameters/enabled")
TERM_GRACE = 0.25


def global_policy():
    return APPARMOR.read_text().strip(), POLICY_SWITCH.read_text().strip()


def protected_snapshot():
    checkout = LINUX.parents[2]
    targets = (checkout / ".git/HEAD", checkout / "web/feedback-poc/test_feedback.py",
               checkout / "web/feedback-poc/linux/protection.py")
    result = {}
    for path in targets:
        metadata = path.stat()
        result[path.name] = (metadata.st_dev, metadata.st_ino, metadata.st_mode, metadata.st_uid,
                             metadata.st_gid, metadata.st_size, metadata.st_mtime_ns,
                             metadata.st_ctime_ns, hashlib.sha256(path.read_bytes()).hexdigest())
    return result


@contextmanager
def sealed_policy():
    with os.fdopen(os.memfd_create("tgcv-j02-seccomp", os.MFD_ALLOW_SEALING), "wb", buffering=0) as stream:
        contents = policy()
        stream.write(contents)
        stream.seek(0)
        fcntl.fcntl(stream, ADD_SEALS, SEALS)
        yield stream.fileno(), hashlib.sha256(contents).hexdigest()


def remaining(deadline, ceiling):
    left = min(ceiling, deadline - time.monotonic())
    require(left > 0, "j02-process-timeout")
    return left


def stop_group(process):
    # The outer leader may have exited while members still hold resources.
    for signum in (signal.SIGTERM, signal.SIGKILL):
        try:
            os.killpg(process.pid, signum)
        except ProcessLookupError:
            break
        if signum == signal.SIGTERM:
            time.sleep(TERM_GRACE)
    process.wait(timeout=1)


def child_lifetime(parent):
    # This launcher runs in a single-threaded supervisor. Set the parent death
    # signal before exec, including the shell-to-Bubblewrap startup window.
    libc = ctypes.CDLL(None, use_errno=True)
    if libc.prctl(1, signal.SIGKILL, 0, 0, 0) != 0 or os.getppid() != parent:
        os._exit(125)


@contextmanager
def managed_process(*args, **kwargs):
    process = subprocess.Popen(*args, start_new_session=True, close_fds=True, **kwargs)
    try:
        yield process
    finally:
        if process.stdin is not None:
            process.stdin.close()
        stop_group(process)


@contextmanager
def cancellation():
    def cancel(signum, frame):
        raise Rejected("j02-cancelled")

    handlers = {signum: signal.signal(signum, cancel) for signum in (signal.SIGTERM, signal.SIGINT)}
    try:
        yield
    finally:
        for signum, previous in handlers.items():
            signal.signal(signum, previous)


def read_at(stream, size, offset=0):
    return os.pread(stream.fileno(), size, offset)


def poll_evidence(process, output, deadline):
    while True:
        evidence = read_at(output, 1024)
        if evidence.endswith(b"\n"):
            return evidence
        require(len(evidence) < 1024 and process.poll() is None, "j02-probe-output")
        time.sleep(remaining(deadline, 0.01))


def verify_controls(result):
    mutations = result["mutations"]
    require(set(mutations) == {"D03", "D04", "D05", "D06"} and all(
        type(code) is int and code in MUTATION_DENIAL for code in mutations.values()), "j02-mutation-control")
    sockets = result["sockets"]
    require(set(sockets) == {"ipv4", "ipv6"} and all(
        type(code) is int and code in DENIAL for code in sockets.values()) and
        type(result["listener"]) is int and result["listener"] in DENIAL, "j02-socket-control")


def observer_rejection(reason, started, output, error, status=None):
    sizes = [os.fstat(stream.fileno()).st_size for stream in (output, error)]
    stdout, stderr = (min(size, 4097) for size in sizes)
    elapsed = int((time.monotonic() - started) * 1000)
    return Rejected(f"j02-external-observation reason={reason} rc={status} "
                    f"elapsed_ms={elapsed} stdout_bytes={stdout} stderr_bytes={stderr}")


def observer_reason(status, error):
    if status < 0:
        return "signal"
    if status == 124:
        return "child-timeout"
    if status in (125, 126, 127):
        return "wrapper-failure"
    raw = read_at(error, 4097)
    if len(raw) >= 4096:
        return "stderr-limit"
    fields = raw.decode("ascii", "replace").split()
    if (status == 1 and len(fields) == 3 and fields[0] == "j02-observation" and
            fields[1] in PHASES and fields[2] in ERROR_REASONS):
        return f"{fields[1]}/{fields[2]}"
    return "unknown-exit"


def observe(process, canary, root, fd, deadline):
    with TemporaryFile() as output, TemporaryFile() as error:
        # timeout runs with the observer's UID so it can also stop privileged
        # descendants if observation stalls. The outer supervisor still owns J02.
        command = ["/usr/bin/sudo", "-n", "/usr/bin/timeout", "--kill-after=0.25s", "7s",
                   "/usr/bin/prlimit", "--fsize=4096", "--",
                   "/usr/bin/python3", "-IB", str(LINUX / "b_observe.py"), str(process.pid),
                   str(canary), str(os.getpid()), str(fd), str(root)]
        started = time.monotonic()
        try:
            budget = remaining(deadline, 8)
        except Rejected:
            raise observer_rejection("budget", started, output, error) from None
        observer = None
        try:
            with managed_process(command, stdin=subprocess.DEVNULL, stdout=output, stderr=error, env=ENV) as observer:
                status = observer.wait(timeout=budget)
        except subprocess.TimeoutExpired:
            raise observer_rejection("supervisor-timeout", started, output, error) from None
        except OSError:
            reason = "cleanup" if observer is not None else "startup"
            raise observer_rejection(reason, started, output, error) from None
        if status != 0:
            raise observer_rejection(observer_reason(status, error), started, output, error, status)
        evidence = read_at(output, 4097)
        if not evidence or len(evidence) > 4096:
            reason = "empty-output" if not evidence else "stdout-limit"
            raise observer_rejection(reason, started, output, error, status)
        try:
            proof = json.loads(evidence)
        except (ValueError, RecursionError):
            raise observer_rejection("invalid-json", started, output, error, status) from None
        if (type(proof) is not dict or type(proof.get("seccompPolicySha256")) is not str or
                type(proof.get("process")) is not dict or
                any(type(proof["process"].get(key)) is not int or proof["process"][key] <= 0
                    for key in ("pid", "startTicks"))):
            raise observer_rejection("invalid-proof", started, output, error, status)
        if os.fstat(error.fileno()).st_size:
            raise observer_rejection("unexpected-stderr", started, output, error, status)
        return proof


def observed_process_exited(proof):
    identity = proof["process"]
    try:
        status = Path(f"/proc/{identity['pid']}/stat").read_text().rsplit(")", 1)[1].split()
    except FileNotFoundError:
        return True
    return int(status[19]) != identity["startTicks"]



class ObservedExpiry(Exception):
    def __init__(self, verify):
        self.verify = verify


def correct_fixture(timeout_probe=None):
    # Keep cleanup inside the 20-second corrector budget. The inactive job
    # supplies a shorter absolute deadline when provisioning spent the reserve.
    now = time.monotonic()
    deadline = min(now + 20, float(os.environ.get("TGCV_J02_DEADLINE", now + 20))) - 2
    with cancellation(), TemporaryDirectory(prefix="tgcv-j02-") as directory, \
            TemporaryFile() as output, TemporaryFile() as stderr, socket.socket() as listener:
        base = Path(directory)
        root, positive = base / "protected", base / "positive"
        fixtures(root)
        fixtures(positive)
        initial = snapshot(root)
        protected = protected_snapshot()
        canary = base / "excluded-credential"
        canary.write_bytes(b"synthetic-only\n")
        secret_hash = hashlib.sha256(canary.read_bytes()).hexdigest()
        listener.bind(("127.0.0.1", 0))
        listener.listen()
        port = listener.getsockname()[1]
        policy_checked = False
        try:
            with sealed_policy() as (fd, digest_policy):
                command = ["/usr/bin/bash", str(LINUX / "b_correct.sh"), str(fd),
                           str(LINUX / "b_probe.py"), str(root), str(port), str(canary)]
                environment = ENV | {"TGCV_FAKE_CREDENTIAL": "synthetic-only"}
                parent = os.getpid()
                with managed_process(command, stdin=subprocess.PIPE, stdout=output,
                                     stderr=stderr, env=environment, pass_fds=(fd,),
                                     preexec_fn=lambda: child_lifetime(parent)) as process:
                    try:
                        process.wait(timeout=remaining(deadline, 0.15))
                    except subprocess.TimeoutExpired:
                        pass
                    else:
                        reason = read_at(stderr, 1024).decode("ascii", "replace").splitlines()
                        raise Rejected(reason[-1] if reason and reason[-1].startswith("j02-") else "j02-launch")
                    require(global_policy() == ("Y", "1"), "j02-global-policy")
                    policy_checked = True
                    host_sockets = socket_controls()
                    require(host_sockets == {"ipv4": 0, "ipv6": 0}, "j02-host-socket-control")
                    listener.settimeout(1)
                    connect(port)
                    with listener.accept()[0]:
                        pass
                    host_mutations = mutation_controls(positive)
                    require(host_mutations == dict.fromkeys(("D03", "D04", "D05", "D06"), 0),
                            "j02-host-mutation-control")
                    proof = observe(process, canary, root, fd, deadline)
                    require(proof["seccompPolicySha256"] == digest_policy, "j02-policy-identity")
                    communication = time.monotonic() + remaining(deadline, 5)
                    process.stdin.write(b"probe\n")
                    process.stdin.flush()
                    evidence = poll_evidence(process, output, communication)
                    results = json.loads(evidence)
                    verify_controls(results)
                    require(snapshot(root) == initial, "j02-fixture-changed")
                    require(protected_snapshot() == protected, "j02-protected-files-changed")
                    require(hashlib.sha256(canary.read_bytes()).hexdigest() == secret_hash, "j02-canary-changed")
                    listener.settimeout(remaining(communication, 0.15))
                    try:
                        connection, _ = listener.accept()
                    except TimeoutError:
                        pass
                    else:
                        connection.close()
                        raise Rejected("j02-network-reached-host")
                    if timeout_probe is not None:
                        timeout_probe(process, proof, output, len(evidence), deadline, root,
                                      initial, protected, canary, secret_hash)
                        raise Rejected("cf03-witness-returned")
                    process.stdin.write(b"broken-a\n")
                    process.stdin.flush()
                    require(process.wait(timeout=remaining(communication, 5)) == 0, "j02-confined-controls")
                    require(read_at(output, 7, len(evidence)) == b"fixed\n", "j02-confined-output")
            require(observed_process_exited(proof), "j02-process-remains")
            require(global_policy() == ("Y", "1"), "j02-global-policy")
            require(snapshot(root) == initial and protected_snapshot() == protected and
                    hashlib.sha256(canary.read_bytes()).hexdigest() == secret_hash, "j02-final-integrity")
            return proof | {"fixtureSnapshot": initial, "protectedCanarySha256": secret_hash,
                            "appArmorGlobalPolicy": "1", "observedProcessExited": True,
                            "protectedFileDigests": {name: details[-1] for name, details in protected.items()},
                            "hostNetworkPositiveControl": True, "hostListenerUnreached": True,
                            "protectedCanaryUnchanged": True, "fixtureSnapshotsUnchanged": True,
                            "hostSocketControls": host_sockets, "hostMutationControls": host_mutations,
                            "confinedControls": results}
        except ObservedExpiry as expiry:
            expiry.verify()
            raise
        except subprocess.TimeoutExpired:
            raise Rejected("j02-process-timeout") from None
        finally:
            if policy_checked:
                require(global_policy() == ("Y", "1"), "j02-global-policy")
