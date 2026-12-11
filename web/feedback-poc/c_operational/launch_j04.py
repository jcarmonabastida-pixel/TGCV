"""Trusted launcher for a disposable J04 worker; no fallback to host execution."""
import argparse
import hashlib
import re
from pathlib import Path
import socket
import subprocess
import sys

# Isolated Python deliberately excludes the script directory.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from j04_diagnostics import Phase, WORKER_PHASES, child_failure, run_cli, stage

BWRAP = "/usr/bin/bwrap"
CONTROL = "/opt/tgcv/web/feedback-poc/c_operational"
CHROMIUM_SHA = "24eb0a14de64ab0c9c2e283a5512ca817db64af8fd853cdb4d818f19a8e23b9b"


def ns_identity(name):
    status = Path(f"/proc/self/ns/{name}").stat()
    return f"{status.st_dev}:{status.st_ino}"


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def command(bundle, receipt, tree, cache, cache_sha, toolchain, chromium, host_port):
    argv = [BWRAP, "--unshare-all", "--die-with-parent", "--new-session", "--cap-drop", "ALL",
            "--clearenv", "--proc", "/proc", "--dev", "/dev", "--tmpfs", "/tmp",
            "--ro-bind", "/usr", "/usr", "--symlink", "usr/bin", "/bin",
            "--symlink", "usr/lib", "/lib", "--symlink", "usr/lib64", "/lib64",
            "--ro-bind", str(Path(__file__).parent.resolve()), CONTROL,
            "--ro-bind", str(bundle), "/input",
            "--ro-bind", str(receipt), "/reviewed-receipt.json",
            "--ro-bind", str(cache), "/npm-cache.tar",
            "--ro-bind", str(toolchain), "/toolchain",
            "--setenv", "PATH", "/toolchain/bin:/usr/bin:/bin",
            "--setenv", "LC_ALL", "C", "--setenv", "HOME", "/tmp",
            "--setenv", "PT0_HOST_NET", ns_identity("net"),
            "--setenv", "PT0_HOST_PID", ns_identity("pid"),
            "--setenv", "PT0_HOST_MNT", ns_identity("mnt"),
            "--setenv", "PT0_HOST_LOOPBACK", str(host_port),
            "--setenv", "PT0_CACHE_SHA", cache_sha]
    if chromium is not None:
        # Keep the protected absolute browser path so its existing AppArmor rule matches.
        package = chromium.parent.parent
        argv.extend(("--ro-bind", str(package), str(package),
                     "--setenv", "TGCV_CHROMIUM_EXECUTABLE", str(chromium)))
    return argv + ["--chdir", "/tmp", "--", "/usr/bin/python3", "-IB",
                   CONTROL + "/j04_entry.py", "/input", tree, "/reviewed-receipt.json"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bundle", type=Path)
    parser.add_argument("tree")
    parser.add_argument("receipt", type=Path)
    parser.add_argument("cache", type=Path, help="reviewed tar of the locked npm cache")
    parser.add_argument("cache_sha")
    parser.add_argument("toolchain", type=Path, help="reviewed Node 22.23.5 / npm 10.9.9 directory")
    parser.add_argument("--chromium", type=Path, help="binary produced by the approved Chromium preparation")
    args = parser.parse_args()
    with stage(Phase.LAUNCH_INPUTS):
        cache = args.cache.resolve(strict=True)
        if digest(cache) != args.cache_sha:
            raise ValueError("J04 cache digest mismatch")
        toolchain = args.toolchain.resolve(strict=True)
        trusted_env = {"PATH": "/usr/bin:/bin", "LC_ALL": "C"}
    with stage(Phase.LAUNCH_APPARMOR):
        bwrap = Path(BWRAP)
        meta = bwrap.stat()
        if bwrap.is_symlink() or meta.st_uid != 0 or meta.st_mode & 0o7777 != 0o755:
            raise ValueError("J04 requires distribution Bubblewrap")
        if (subprocess.run(["/usr/bin/dpkg-query", "-S", BWRAP], env=trusted_env,
                           capture_output=True, timeout=5).returncode or
                Path("/sys/module/apparmor/parameters/enabled").read_text().strip() != "Y" or
                Path("/proc/sys/kernel/apparmor_restrict_unprivileged_userns").read_text().strip() != "1"):
            raise ValueError("J04 requires the approved Linux/AppArmor policy")
    with stage(Phase.LAUNCH_CHROMIUM):
        chromium = args.chromium.resolve(strict=True) if args.chromium else None
        if chromium is not None:
            package = chromium.parent.parent
            if (package.parent not in (Path("/opt"), Path("/usr/local/lib"), Path("/var/lib"))
                    or not re.fullmatch(r"tgcv-chromium-1255\.[a-zA-Z0-9]{10}", package.name)
                    or chromium.name != "chrome-headless-shell"
                    or any(item.stat().st_uid != 0 or item.stat().st_mode & 0o6022
                           for item in (package, chromium.parent, chromium))
                    or digest(chromium) != CHROMIUM_SHA):
                raise ValueError("J04 Chromium integrity/policy mismatch")
            profiles = subprocess.run(["/usr/bin/sudo", "-n", "/usr/bin/cat",
                                       "/sys/kernel/security/apparmor/profiles"],
                                      env=trusted_env, capture_output=True, text=True, timeout=5)
            if profiles.returncode or f"{package.name} (unconfined)" not in profiles.stdout.splitlines():
                raise ValueError("J04 approved Chromium profile not loaded")
    with stage(Phase.LAUNCH_BWRAP):
        with socket.socket() as sentinel:
            sentinel.bind(("127.0.0.1", 0))
            sentinel.listen()
            argv = command(args.bundle.resolve(strict=True), args.receipt.resolve(strict=True), args.tree,
                           cache, args.cache_sha, toolchain, chromium, sentinel.getsockname()[1])
            result = subprocess.run(argv, env=trusted_env, close_fds=True, stdin=subprocess.DEVNULL,
                                    capture_output=True, timeout=1800)
        if result.returncode:
            raise child_failure(result, Phase.LAUNCH_BWRAP, WORKER_PHASES)
    sys.stdout.buffer.write(result.stdout)


if __name__ == "__main__":
    run_cli(main, Phase.LAUNCH_INPUTS)
