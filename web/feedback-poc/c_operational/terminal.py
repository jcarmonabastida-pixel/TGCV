"""External terminal consumer J03 and isolated exact-tree J04."""
from datetime import datetime, timezone
import hashlib
from importlib.util import module_from_spec, spec_from_file_location
import json
import os
from pathlib import Path
import shutil
import socket
import sys
import tarfile
from tempfile import TemporaryDirectory
import time

from consume_c_terminal import BRANCH, GitHub, REPOSITORY, consume
from fixtures import HERE, detect, fixture, git, install, run
from j04_diagnostics import Phase, stage

WORKFLOW = ".github/workflows/tgcv-web-feedback-linux-002.yml"


def gate_module():
    spec = spec_from_file_location("terminal_integration", HERE / "terminal-integration.py")
    module = module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def seconds_left(expires_at):
    remaining = (datetime.fromisoformat(expires_at) - datetime.now(timezone.utc)).total_seconds()
    if remaining <= 0 or remaining > 1800:
        raise ValueError("case-window")
    return remaining


class OperationalGitHub(GitHub):
    def get_run(self, repo, run_id):
        record = super().get_run(repo, run_id)
        if record.get("path", "").split("@")[0] != WORKFLOW:
            raise ValueError("workflow-path")
        started = datetime.fromisoformat(record["created_at"])
        expires_at = datetime.fromtimestamp(started.timestamp() + 1800, timezone.utc).isoformat()
        seconds_left(expires_at)
        self.expires_at = expires_at
        return record


def produce_package(receipt, export):
    adapter = OperationalGitHub()
    gate = gate_module()
    with fixture(receipt["case"], receipt["head_sha"]) as (root, base):
        if receipt["base_sha"] != base:
            raise ValueError("receipt-fixture-base")
        try:
            integrated = consume(gate, adapter, receipt, root)
        except gate.Rejected as exc:
            if receipt["case"] == "C04" and str(exc) == "edit-scope":
                return {"case": "C04", "run_id": receipt["run_id"], "head_sha": receipt["head_sha"],
                        "verdict": "protected-edit-rejected"}
            raise
        if receipt["case"] == "C04":
            raise ValueError("negative-must-not-integrate")
        seconds_left(adapter.expires_at)
        export.mkdir()
        archive = git(root, "archive", integrated["tree"])
        bundle = export / "tree.tar"
        bundle.write_bytes(archive)
        summary = integrated | {"archive_sha256": hashlib.sha256(archive).hexdigest(),
                                "expires_at": adapter.expires_at}
        (export / "receipt.json").write_text(json.dumps(summary, sort_keys=True) + "\n")
        return summary


def require_validation_boundary():
    if {name for _, name in socket.if_nameindex()} != {"lo"}:
        raise ValueError("J04-loopback-only-required")
    if any(name in os.environ for name in ("OPENAI_API_KEY", "GITHUB_TOKEN", "GH_TOKEN", "GH_ENTERPRISE_TOKEN")):
        raise ValueError("J04-credential-free-host-required")


def revalidate(bundle, expected, receipt, *, verify_boundary):
    # The receipt is supplied independently by trusted J03. This stage runs on a
    # separate credential-free validation worker with a confined browser for C03.
    verify_boundary()
    with stage(Phase.WORKER_RECEIPT):
        manifest = json.loads((bundle/"receipt.json").read_text())
        if (expected != manifest["tree"] or manifest["state"] != "provisional-needs-J04"
                or any(manifest[key] != receipt[key] for key in ("run_id", "head_sha", "case", "dispatch_nonce", "workflow_sha"))
                or manifest["case"] not in ("C01", "C02", "C03")):
            raise ValueError("J04-receipt")
        deadline = time.monotonic() + seconds_left(manifest["expires_at"])
    with stage(Phase.WORKER_TREE), TemporaryDirectory(prefix="c-J04-") as directory:
        root = Path(directory)
        with (bundle / "tree.tar").open("rb") as stream:
            if hashlib.file_digest(stream, "sha256").hexdigest() != manifest["archive_sha256"]:
                raise ValueError("J04-archive-digest")
            stream.seek(0)
            with tarfile.open(fileobj=stream) as raw:
                raw.extractall(root, filter="data")
        git(root, "init", "--quiet")
        git(root, "add", "-f", "-A")
        if git(root, "write-tree").decode().strip() != expected:
            raise ValueError("J04-exact-tree")
        shutil.rmtree(root / ".git")
        with stage(Phase.WORKER_INSTALL):
            install(root, deadline, offline=True)
        if manifest["case"] == "C03":
            with stage(Phase.WORKER_CHROMIUM):
                browser = run(root, ["setpriv", "--no-new-privs", "node", str(HERE / "chromium_witness.cjs")],
                              deadline)
                browser.check_returncode()
        with stage(Phase.WORKER_DETECTOR):
            detect(root, manifest["case"], deadline, initial=False)
        with stage(Phase.WORKER_VALIDATE):
            run(root, ["npm", "run", "validate"], deadline).check_returncode()
    return manifest | {"state": "J04-validated-still-provisional",
                       "chromium_renderer_sandbox": manifest["case"] == "C03"}


def main():
    mode, location = sys.argv[1:3]
    if mode == "consume":
        receipt = json.loads(Path(location).read_text())
        result = produce_package(receipt, Path(sys.argv[3]))
    elif mode == "revalidate":
        raise ValueError("use launch_j04.py for mandatory namespace and filesystem isolation")
    else:
        raise ValueError("mode")
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, RuntimeError, OSError) as exc:
        # Fixed category only: archives and gh failures may carry untrusted text.
        raise SystemExit("PT0 terminal stopped (" + type(exc).__name__ + ")") from None
