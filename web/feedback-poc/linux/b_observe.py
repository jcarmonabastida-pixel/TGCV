"""Trusted external observation of the exact stage-B Bubblewrap child."""

import fcntl
import hashlib
import json
import os
import select
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
from b_policy import GET_SEALS, SEALS, policy

LABEL = "bwrap (unconfined)"
BWRAP = Path("/usr/bin/bwrap")
PROFILE = Path("/etc/apparmor.d/bwrap-userns-restrict")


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


def observe(pid, canary, supervisor_pid, policy_fd, fixtures, parent_watch):
    # sudo closes inherited descriptors. Open the supervisor's live sealed copy.
    with open(f"/proc/{supervisor_pid}/fd/{policy_fd}", "rb") as source:
        digest_policy = policy_digest(source.fileno())
    horizon = time.monotonic() + 6
    inherited = {"PATH=/usr/bin:/bin", "LC_ALL=C"}
    namespace = os.readlink("/proc/self/ns/net")
    while time.monotonic() < horizon:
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
                assert (process / "attr/current").read_text().strip() == LABEL, "profile-mode"
                assert os.readlink(process / "ns/net") != namespace, "network-namespace"
                for kind in ("mnt", "pid", "user"):
                    assert os.readlink(process / "ns" / kind) != os.readlink(
                        Path("/proc/self/ns") / kind), f"{kind}-namespace"
                environment = (process / "environ").read_text().strip("\0").split("\0")
                assert set(environment) == inherited, "credential-environment"
                status = dict(line.split(":", 1) for line in (process / "status").read_text().splitlines())
                assert int(status["Uid"].split()[1]) != 0, "effective-user"
                assert status["NoNewPrivs"].strip() == "1" and int(status["CapEff"], 16) == 0, "privileges"
                launcher_status = dict(line.split(":", 1) for line in
                    Path(f"/proc/{pid}/status").read_text().splitlines())
                filters = int(status["Seccomp_filters"])
                assert status["Seccomp"].strip() == "2" and filters > int(
                    launcher_status["Seccomp_filters"]), "seccomp-effective"
                assert {fd.name for fd in (process / "fd").iterdir()} == {"0", "1", "2"}, "fd-scope"
                for fd in ("0", "1", "2"):
                    assert os.readlink(process / "fd" / fd) == os.readlink(
                        Path(f"/proc/{pid}/fd") / fd), "stream-identity"
                assert os.readlink(process / "fd/0").startswith("pipe:["), "stdin-pipe"
                assert (process / "root/protected").samefile(fixtures), "fixture-mount-identity"
                assert (process / "root/b_probe.py").samefile(
                    Path(__file__).with_name("b_probe.py")), "probe-identity"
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
                with (Path(f"/proc/{pid}/exe")).open("rb") as running:
                    digest = hashlib.file_digest(running, "sha256").hexdigest()
                installed = hashlib.sha256(BWRAP.read_bytes()).hexdigest()
                assert digest == installed, "distribution-binary-digest"
                assert (process / "stat").read_text().rsplit(")", 1)[1].split()[19] == start, "process-replaced"
                assert not parent_watch.poll(0), "supervisor-exited"
                return {"process": {"pid": int(child), "startTicks": int(start),
                                    "seccompFilters": filters,
                                    "launcherSeccompFilters": int(launcher_status["Seccomp_filters"])},
                        "profile": LABEL, "profileSha256": hashlib.sha256(PROFILE.read_bytes()).hexdigest(),
                        "distributionExecutable": str(BWRAP), "distributionSha256": digest,
                        "seccompMode": 2, "seccompPolicySha256": digest_policy,
                        "inheritedDescriptors": [0, 1, 2], "networkNamespaceIsolated": True, "environmentKeys": ["LC_ALL", "PATH"],
                        "processIdentityVerified": True, "protectedResourcesAbsent": True, "readOnlyMounts": sorted(observed)}
        except (FileNotFoundError, ProcessLookupError, AssertionError) as error:
            if isinstance(error, AssertionError) and str(error) != "bwrap-binary":
                raise
        time.sleep(0.05)
    raise RuntimeError("observation-deadline")


if __name__ == "__main__":
    try:
        assert os.geteuid() == 0, "trusted-observer-uid"
        fd = os.pidfd_open(int(sys.argv[3]))
        try:
            parent_watch = select.poll()
            parent_watch.register(fd, select.POLLIN)
            print(json.dumps(observe(*sys.argv[1:], parent_watch), sort_keys=True))
        finally:
            os.close(fd)
    except (OSError, ValueError, AssertionError, RuntimeError) as error:
        print(f"j02-observation: {error}", file=sys.stderr)
        raise SystemExit(1) from None
