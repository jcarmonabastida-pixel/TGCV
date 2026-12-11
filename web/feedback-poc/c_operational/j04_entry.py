"""Trusted namespace entry; fails before loading the candidate if a witness is absent."""
import errno
import hashlib
import json
import os
from pathlib import Path
import socket
import subprocess
import sys
import tarfile
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parent))
import terminal
from j04_diagnostics import Phase, run_cli, stage

APPARMOR_PROFILE = "bwrap//&unpriv_bwrap (enforce)"


def ns_identity(name):
    stat = Path(f"/proc/self/ns/{name}").stat()
    return f"{stat.st_dev}:{stat.st_ino}"


def isolation_evidence(chromium):
    evidence = {"distinct_namespaces": ["net", "pid", "mnt"], "local_loopback": True,
                "host_loopback_denied": True, "ipv4_ipv6_route_denied": True,
                "host_paths_absent": True, "cap_eff_zero": True, "no_new_privs": True,
                "apparmor_profile": APPARMOR_PROFILE, "descriptors_checked": True,
                "reviewed_mounts_readonly": True}
    if chromium:
        evidence["chromium_mount_readonly"] = True
    return evidence


def witness():
    with stage(Phase.WORKER_NAMESPACES):
        for name in ("net", "pid", "mnt"):
            if ns_identity(name) == os.environ["PT0_HOST_" + name.upper()]:
                raise ValueError("J04-host-namespace")
        terminal.require_validation_boundary()
    with stage(Phase.WORKER_APPARMOR):
        label = Path("/proc/self/attr/current").read_text().strip()
        if label != APPARMOR_PROFILE:
            raise ValueError("J04-effective-AppArmor-profile")
        status = dict(line.split(":", 1) for line in Path("/proc/self/status").read_text().splitlines())
        if int(status["CapEff"].strip(), 16) != 0 or status["NoNewPrivs"].strip() != "1":
            raise ValueError("J04-effective-process-privileges")
    with stage(Phase.WORKER_MOUNTS):
        if any(Path(path).exists() for path in ("/run", "/root", "/home", "/workspace")):
            raise ValueError("J04-host-path")
        for fd in Path("/proc/self/fd").iterdir():
            try:
                target = fd.readlink()
            except FileNotFoundError:
                continue
            if int(fd.name) > 2 or str(target).startswith("socket:"):
                raise ValueError("J04-inherited-descriptor")
        reviewed_mounts = {"/usr", "/input", "/reviewed-receipt.json", "/npm-cache.tar", "/toolchain",
                          "/opt/tgcv/web/feedback-poc/c_operational"}
        chromium = os.environ.get("TGCV_CHROMIUM_EXECUTABLE")
        if chromium:
            reviewed_mounts.add(str(Path(chromium).parent.parent))
        mounts = {line.split()[4]: line.split()[5].split(",")
                  for line in Path("/proc/self/mountinfo").read_text().splitlines()}
        if not all("ro" in mounts.get(path, []) for path in reviewed_mounts):
            raise ValueError("J04-writable-reviewed-mount")
    with stage(Phase.WORKER_EGRESS):
        # Positive in-namespace loopback, with a different namespace from the host sentinel.
        with socket.socket() as good:
            good.bind(("127.0.0.1", 0))
            good.listen()
            with socket.create_connection(good.getsockname(), timeout=1):
                pass
        with socket.socket() as denied:
            denied.settimeout(1)
            if denied.connect_ex(("127.0.0.1", int(os.environ["PT0_HOST_LOOPBACK"]))) != errno.ECONNREFUSED:
                raise ValueError("J04-host-loopback-exposed")
        # UDP connect chooses a route without sending packets. Both families must deny it.
        for family, address in ((socket.AF_INET, "192.0.2.1"), (socket.AF_INET6, "2001:db8::1")):
            with socket.socket(family, socket.SOCK_DGRAM) as probe:
                code = probe.connect_ex((address, 443))
                if code not in (errno.ENETUNREACH, errno.EHOSTUNREACH, errno.EACCES, errno.EPERM):
                    raise ValueError("J04-egress-route-present")
    return isolation_evidence(bool(chromium))



def main():
    proof = witness()
    bundle, tree, receipt_path = sys.argv[1:]
    with stage(Phase.WORKER_RECEIPT):
        receipt = json.loads(Path(receipt_path).read_text())
        if receipt["case"] == "C03":
            binary = Path(os.environ["TGCV_CHROMIUM_EXECUTABLE"])
            if not binary.is_file():
                raise ValueError("J04-Chromium-required")
    with stage(Phase.WORKER_TOOLCHAIN):
        for executable, version in (("node", "v22.23.5"), ("npm", "10.9.9")):
            observed = subprocess.check_output([executable, "--version"], text=True, timeout=5).strip()
            if observed != version:
                raise ValueError("J04-toolchain-version")
    with stage(Phase.WORKER_CACHE):
        with Path("/npm-cache.tar").open("rb") as stream, TemporaryDirectory(prefix="J04-cache-") as directory:
            if hashlib.file_digest(stream, "sha256").hexdigest() != os.environ["PT0_CACHE_SHA"]:
                raise ValueError("J04-cache-integrity")
            stream.seek(0)
            with tarfile.open(fileobj=stream) as archive:
                archive.extractall(directory, filter="data")
            os.environ["npm_config_cache"] = directory
            result = terminal.revalidate(Path(bundle), tree, receipt, verify_boundary=witness)
    print(json.dumps(result | {"j04_isolation": proof, "cache_sha256": os.environ["PT0_CACHE_SHA"]},
                     sort_keys=True))


if __name__ == "__main__":
    run_cli(main, Phase.WORKER_RECEIPT)
