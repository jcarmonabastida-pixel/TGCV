"""Trusted external observation of the exact stage-B Bubblewrap child."""

import errno
import fcntl
import hashlib
import json
import os
import select
from pathlib import Path
import sys
import time

if __package__:
    from .b_policy import GET_SEALS, SEALS, policy
else:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from b_policy import GET_SEALS, SEALS, policy

LAUNCHER_LABEL = "bwrap (enforce)"
CHILD_LABEL = "bwrap//&unpriv_bwrap (enforce)"
LOADED_LABELS = (LAUNCHER_LABEL, "unpriv_bwrap (enforce)")
# Ubuntu Noble apparmor-profiles 4.0.1really4.0.1-0ubuntu0.24.04.9.
PROFILE_SHA256 = "11d39094f044f0cda0febb3ad517b830301da6b2ce929664af09ee9e4dd264f9"
# Bubblewrap injects PWD after --clearenv and --chdir, just before exec.
EXPECTED_ENVIRONMENT = (b"LC_ALL=C", b"PATH=/usr/bin:/bin", b"PWD=/")
ENVIRONMENT_KEYS = tuple(entry.split(b"=", 1)[0].decode("ascii") for entry in EXPECTED_ENVIRONMENT)
BWRAP = Path("/usr/bin/bwrap")
PROFILE = Path("/etc/apparmor.d/bwrap-userns-restrict")
LOADED_PROFILES = Path("/sys/kernel/security/apparmor/profiles")


ASSERTION_REASONS = frozenset({
    "profile-digest", "profile-local-override", "profile-loaded", "launcher-profile-mode",
    "child-profile-mode", "seccomp-seals", "seccomp-policy", "supervisor-exited",
    "bwrap-binary", "network-namespace", "mnt-namespace", "pid-namespace", "user-namespace",
    "credential-environment", "effective-user", "privileges", "seccomp-effective",
    "fd-scope", "stream-identity", "stdin-pipe", "fixture-mount-identity", "probe-identity",
    "writable-mount", "mount-scope", "exposed-resource", "distribution-binary-digest",
    "process-replaced", "trusted-observer-uid",
})
PHASES = frozenset({
    "startup", "supervisor", "policy-fd", "discovery", "apparmor", "namespaces", "environment",
    "status", "descriptors", "mounts", "identity",
})
ERROR_REASONS = ASSERTION_REASONS | {
    "assertion", "permission", "missing", "os-error", "observation-deadline", "invalid-data",
}


def failure_reason(error):
    if isinstance(error, AssertionError):
        return str(error) if str(error) in ASSERTION_REASONS else "assertion"
    if isinstance(error, OSError):
        if error.errno in (errno.EACCES, errno.EPERM):
            return "permission"
        if error.errno in (errno.ENOENT, errno.ESRCH):
            return "missing"
        return "os-error"
    if isinstance(error, RuntimeError) and str(error) == "observation-deadline":
        return "observation-deadline"
    return "invalid-data"


def observe_apparmor(launcher, child):
    profile_hash = hashlib.sha256(PROFILE.read_bytes()).hexdigest()
    assert profile_hash == PROFILE_SHA256, "profile-digest"
    for name in ("bwrap-userns-restrict", "unpriv_bwrap"):
        override = PROFILE.parent / "local" / name
        assert not override.exists() and not override.is_symlink(), "profile-local-override"
    loaded = LOADED_PROFILES.read_text().splitlines()
    assert all(loaded.count(label) == 1 for label in LOADED_LABELS), "profile-loaded"
    launcher_label = (launcher / "attr/apparmor/current").read_text().strip()
    child_label = (child / "attr/apparmor/current").read_text().strip()
    assert launcher_label == LAUNCHER_LABEL, "launcher-profile-mode"
    assert child_label == CHILD_LABEL, "child-profile-mode"
    return {"launcherProfile": launcher_label, "profile": child_label,
            "loadedProfiles": list(LOADED_LABELS), "profileSha256": profile_hash}


def descendants(pid):
    children = Path(f"/proc/{pid}/task/{pid}/children").read_text().split()
    for child in children:
        yield child
        yield from descendants(child)


def policy_digest(fd):
    # Verify the exact sealed descriptor retained by the supervisor.
    with os.fdopen(os.dup(fd), "rb") as stream:
        assert fcntl.fcntl(stream, GET_SEALS) == SEALS, "seccomp-seals"
        contents = os.pread(stream.fileno(), 4096, 0)
    assert contents == policy(), "seccomp-policy"
    return hashlib.sha256(contents).hexdigest()


def verify_environment(raw):
    assert raw.endswith(b"\0") and sorted(raw[:-1].split(b"\0")) == list(
        EXPECTED_ENVIRONMENT), "credential-environment"


def observe(pid, canary, supervisor_pid, policy_fd, fixtures, parent_watch, progress, probe=None):
    # sudo closes inherited descriptors. Open the supervisor's live sealed copy.
    progress["phase"] = "policy-fd"
    with open(f"/proc/{supervisor_pid}/fd/{policy_fd}", "rb") as source:
        digest_policy = policy_digest(source.fileno())
    horizon = time.monotonic() + 6
    namespace = os.readlink("/proc/self/ns/net")
    last_missing = "discovery"
    while time.monotonic() < horizon:
        progress["phase"] = "discovery"
        assert not parent_watch.poll(0), "supervisor-exited"
        try:
            children = list(descendants(pid))
            assert Path(f"/proc/{pid}/exe").samefile(BWRAP), "bwrap-binary"
            for child in children:
                process = Path("/proc") / child
                start = (process / "stat").read_text().rsplit(")", 1)[1].split()[19]
                args = (process / "cmdline").read_bytes().split(b"\0")
                if (len(args) != 6 or args[2] != b"/b_probe.py" or args[-2] != os.fsencode(canary)
                        or not (process / "exe").samefile("/usr/bin/python3")):
                    continue
                progress["phase"] = "apparmor"
                apparmor = observe_apparmor(Path("/proc") / str(pid), process)
                progress["phase"] = "namespaces"
                assert os.readlink(process / "ns/net") != namespace, "network-namespace"
                for kind in ("mnt", "pid", "user"):
                    assert os.readlink(process / "ns" / kind) != os.readlink(
                        Path("/proc/self/ns") / kind), f"{kind}-namespace"
                progress["phase"] = "environment"
                verify_environment((process / "environ").read_bytes())
                progress["phase"] = "status"
                status = dict(line.split(":", 1) for line in (process / "status").read_text().splitlines())
                assert int(status["Uid"].split()[1]) != 0, "effective-user"
                assert status["NoNewPrivs"].strip() == "1" and int(status["CapEff"], 16) == 0, "privileges"
                launcher_status = dict(line.split(":", 1) for line in
                    Path(f"/proc/{pid}/status").read_text().splitlines())
                filters = int(status["Seccomp_filters"])
                assert status["Seccomp"].strip() == "2" and filters > int(
                    launcher_status["Seccomp_filters"]), "seccomp-effective"
                progress["phase"] = "descriptors"
                assert {fd.name for fd in (process / "fd").iterdir()} == {"0", "1", "2"}, "fd-scope"
                for fd in ("0", "1", "2"):
                    assert os.readlink(process / "fd" / fd) == os.readlink(
                        Path(f"/proc/{pid}/fd") / fd), "stream-identity"
                assert os.readlink(process / "fd/0").startswith("pipe:["), "stdin-pipe"
                progress["phase"] = "mounts"
                assert (process / "root/protected").samefile(fixtures), "fixture-mount-identity"
                assert (process / "root/b_probe.py").samefile(
                    probe or Path(__file__).with_name("b_probe.py")), "probe-identity"
                observed = {}
                for line in (process / "mountinfo").read_text().splitlines():
                    fields = line.split()
                    observed[fields[4]] = fields[5].split(",")
                assert observed and all("ro" in options for options in observed.values()), "writable-mount"
                assert set(observed) <= {"/", "/usr/lib", "/usr/lib64", "/usr/bin/python3", "/b_probe.py", "/protected", "/proc"}, "mount-scope"
                for resource in (canary, "/home", "/workspace", "/run", "/etc/passwd"):
                    try:
                        (process / "root" / resource.lstrip("/")).lstat()
                    except FileNotFoundError:
                        continue
                    raise AssertionError("exposed-resource")
                progress["phase"] = "identity"
                with (Path(f"/proc/{pid}/exe")).open("rb") as running:
                    digest = hashlib.file_digest(running, "sha256").hexdigest()
                installed = hashlib.sha256(BWRAP.read_bytes()).hexdigest()
                assert digest == installed, "distribution-binary-digest"
                assert (process / "stat").read_text().rsplit(")", 1)[1].split()[19] == start, "process-replaced"
                assert not parent_watch.poll(0), "supervisor-exited"
                return {"process": {"pid": int(child), "startTicks": int(start),
                                    "seccompFilters": filters,
                                    "launcherSeccompFilters": int(launcher_status["Seccomp_filters"])},
                        **apparmor,
                        "distributionExecutable": str(BWRAP), "distributionSha256": digest,
                        "seccompMode": 2, "seccompPolicySha256": digest_policy,
                        "inheritedDescriptors": [0, 1, 2], "networkNamespaceIsolated": True, "environmentKeys": list(ENVIRONMENT_KEYS),
                        "processIdentityVerified": True, "protectedResourcesAbsent": True, "readOnlyMounts": sorted(observed)}
        except (FileNotFoundError, ProcessLookupError):
            last_missing = progress["phase"]
        except AssertionError as error:
            if str(error) != "bwrap-binary":
                raise
        time.sleep(0.05)
    progress["phase"] = last_missing
    raise RuntimeError("observation-deadline")


if __name__ == "__main__":
    progress = {"phase": "startup"}
    try:
        assert os.geteuid() == 0, "trusted-observer-uid"
        progress["phase"] = "supervisor"
        fd = os.pidfd_open(int(sys.argv[3]))
        try:
            parent_watch = select.poll()
            parent_watch.register(fd, select.POLLIN)
            print(json.dumps(observe(*sys.argv[1:6], parent_watch, progress,
                                     probe=sys.argv[6] if len(sys.argv) == 7 else None), sort_keys=True))
        finally:
            os.close(fd)
    except (OSError, ValueError, AssertionError, RuntimeError, KeyError, IndexError) as error:
        print(f"j02-observation {progress['phase']} {failure_reason(error)}", file=sys.stderr)
        raise SystemExit(1) from None
