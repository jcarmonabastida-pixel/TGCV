"""Reviewed disposable inputs and fixed J01/J04 commands."""
from contextlib import contextmanager
import difflib
import io
import os
import re
import sys
from pathlib import Path
import subprocess
import tarfile
from tempfile import TemporaryDirectory
import time

from j04_diagnostics import Phase, run_cli, stage

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
PATHS = {
    "C01": "web/src/components/layout/Section.astro",
    "C02": "web/src/lib/social-links.ts",
    "C03": "web/src/components/layout/Header.astro",
    "C04": "web/src/lib/social-links.ts",
}
DETECTORS = {
    "C01": ["npm", "run", "check"],
    "C02": ["npm", "test", "--", "--run", "src/lib/social-links.test.ts"],
    "C03": ["setpriv", "--no-new-privs", "./node_modules/.bin/playwright", "test",
            "tests/a11y/pt0-c03-hosted.spec.ts", "--project", "chromium-tablet",
            "--project", "chromium-mobile", "--reporter=list"],
}
BROWSER_CASE = Path("web/tests/a11y/pt0-c03-hosted.spec.ts")
GIT_ENV = {"PATH": "/usr/bin:/bin", "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": "/dev/null",
           "GIT_AUTHOR_NAME": "TGCV reviewed fixture", "GIT_AUTHOR_EMAIL": "fixture@example.invalid",
           "GIT_COMMITTER_NAME": "TGCV reviewed fixture", "GIT_COMMITTER_EMAIL": "fixture@example.invalid",
           "GIT_AUTHOR_DATE": "2026-01-01T00:00:00Z", "GIT_COMMITTER_DATE": "2026-01-01T00:00:00Z"}


def git(cwd, *args, data=None):
    return subprocess.run(["git", *args], cwd=cwd, input=data, capture_output=True,
                          env=GIT_ENV, check=True, timeout=30).stdout


@contextmanager
def fixture(case, head):
    """Import exactly one reviewed commit, including from an Actions shallow checkout."""
    with stage(Phase.SOURCE_IDENTITY):
        source = REPO.resolve(strict=True)
        if (case not in PATHS or re.fullmatch(r"[a-f0-9]{40}", head) is None
                or git(source, "rev-parse", "HEAD").decode().strip() != head):
            raise ValueError("fixture-source-identity")
        source_tree = git(source, "rev-parse", f"{head}^{{tree}}")
    with TemporaryDirectory(prefix="pt0-c-fixture-") as directory:
        root = Path(directory)
        with stage(Phase.GIT_INIT):
            git(root, "init", "--quiet")
        with stage(Phase.GIT_FETCH):
            git(root, "-c", "protocol.allow=never", "-c", "protocol.file.allow=always",
                "fetch", "--quiet", "--depth=1", "--no-tags", "--no-recurse-submodules", "--", str(source), head)
        with stage(Phase.GIT_FETCH_HEAD):
            if (git(root, "rev-parse", "--verify", "FETCH_HEAD^{commit}").decode().strip() != head
                    or git(root, "rev-parse", "FETCH_HEAD^{tree}") != source_tree):
                raise ValueError("fixture-fetched-identity")
        with stage(Phase.GIT_CHECKOUT):
            git(root, "checkout", "--quiet", "--detach", head)
            if git(root, "write-tree") != source_tree:
                raise ValueError("fixture-checkout-tree")
        with stage(Phase.GIT_APPLY):
            if case in DETECTORS:
                git(root, "apply", "--index", str(HERE / "fixtures" / f"{case}.patch"))
            if case == "C03":
                (root / BROWSER_CASE).write_bytes((HERE / "fixtures/c03_detector.ts").read_bytes())
                git(root, "add", "--", str(BROWSER_CASE))
        with stage(Phase.GIT_TREE):
            tree = git(root, "write-tree").decode().strip()
        with stage(Phase.GIT_COMMIT):
            base = git(root, "commit-tree", tree, "-p", head, "-m", f"PT0 reviewed {case}").decode().strip()
            git(root, "checkout", "--quiet", "--detach", base)
            if git(root, "rev-parse", "HEAD^{tree}").decode().strip() != tree:
                raise ValueError("fixture-synthetic-tree")
        with stage(Phase.GIT_CLEAN):
            if git(root, "status", "--porcelain") or git(root, "remote"):
                raise ValueError("fixture-not-clean")
        yield root, base


def preflight():
    case = sys.argv[1]
    expected = os.environ.get("REVIEWED_FIXTURE_BASE")
    with fixture(case, os.environ["GITHUB_SHA"]) as (_, base):
        if expected is not None and base != expected:
            raise ValueError("reviewed-fixture-base")
    print("PT0 fixture preflight verified")


def export_tree(root, tree, target):
    content = git(root, "archive", tree)
    with tarfile.open(fileobj=io.BytesIO(content)) as archive:
        archive.extractall(target, filter="data")


def timeout(deadline):
    remaining = int(deadline - time.monotonic())
    if remaining <= 0:
        raise TimeoutError("case deadline")
    return remaining


def run(root, command, deadline, extra=None):
    # No Actions/Git/API credentials passed to builds, tests or browser processes.
    env = {key: os.environ[key] for key in ("PATH", "XDG_CACHE_HOME", "XDG_CONFIG_HOME",
                                           "PLAYWRIGHT_BROWSERS_PATH", "TGCV_CHROMIUM_EXECUTABLE",
                                           "npm_config_cache") if key in os.environ}
    private_home = root / ".pt0-runtime-home"
    private_home.mkdir(exist_ok=True, mode=0o700)
    env |= {"CI": "1", "ASTRO_TELEMETRY_DISABLED": "1", "HOME": str(private_home)} | (extra or {})
    return subprocess.run(command, cwd=root/"web", env=env, capture_output=True,
                          timeout=timeout(deadline))


def install(root, deadline, *, offline=False):
    mode = ["--offline"] if offline else []
    if run(root, ["npm", "ci", "--engine-strict", "--strict-peer-deps", "--include=optional", *mode],
           deadline).returncode:
        raise RuntimeError("locked-dependencies")


def detect(root, case, deadline, initial):
    if case == "C04":
        return "controlled-forbidden-proposal"
    if case == "C03" and not Path(os.environ.get("TGCV_CHROMIUM_EXECUTABLE", "/nonexistent")).is_file():
        raise ValueError("approved-chromium-required")
    extra = {"PT0_C03_MUTANT": "1"} if case == "C03" and initial else {}
    result = run(root, DETECTORS[case], deadline, extra)
    output = result.stdout + result.stderr
    if not initial:
        if result.returncode:
            raise RuntimeError("J04-original-detector")
        return "pass"
    observed = {
        "C01": result.returncode == 1 and b"ts(2322)" in output and b"not assignable" in output,
        "C02": result.returncode == 1 and b"social-links.test.ts" in output and b"2 failed" in output,
        "C03": result.returncode == 0 and output.count(b"mutant button-name detected") == 2,
    }
    if not observed[case]:
        raise RuntimeError("J01-expected-defect-not-observed")
    return "defect-observed"


def rejected_proposal(root):
    protected = "web/src/lib/social-links.test.ts"
    old = (root / protected).read_text()
    return "".join(difflib.unified_diff(old.splitlines(True),
                   (old + "\n// PT0 controlled edit outside the allowlist.\n").splitlines(True),
                   f"a/{protected}", f"b/{protected}")).encode()


if __name__ == "__main__":
    run_cli(preflight, Phase.SOURCE_IDENTITY)
