"""Consume hosted GitHub metadata and the verified ZIP through the terminal integrator."""
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

folder = Path(sys.argv[1])
integration = Path(sys.argv[2])
local_repository = Path(sys.argv[3])
spec = spec_from_file_location("terminal_integration", integration)
gate = module_from_spec(spec)
sys.modules[spec.name] = gate
spec.loader.exec_module(gate)

run = json.loads((folder / "run.json").read_text())
artifacts = json.loads((folder / "artifacts.json").read_text())
candidate = (folder / "candidate").read_text().strip()
review = gate.Review("jcarmonabastida-pixel/TGCV", 446927310, 48688579260,
                     "web/pt0-c-preflight-hosted", candidate, int(sys.argv[4]), sys.argv[5],
                     "fc7e9a939fb3757e4ddf440aa79142f79e9cfd84",
                     frozenset({"web/src/lib/social-links.ts"}))
with TemporaryDirectory(prefix="c-hosted-delivery-") as workdir:
    def git(*args):
        return subprocess.check_output(["git", "-C", workdir, *args], text=True, stderr=subprocess.PIPE).strip()

    git("init", "--quiet")
    git("fetch", "--quiet", str(local_repository), review.base_sha)
    git("checkout", "--quiet", "--detach", "FETCH_HEAD")
    calls = []

    def fetch_list(repository, run_id):
        assert (repository, run_id) == (review.repository, review.run_id)
        calls.append("list")
        return artifacts

    def download(repository, artifact_id):
        assert (repository, artifact_id) == (review.repository, review.artifact_id)
        calls.append("download")
        return (folder / "proposal.zip").read_bytes()

    def before_delivery(record, expected_reason):
        calls.clear()
        try:
            gate.deliver(review, workdir, lambda *_: record, fetch_list, download)
        except gate.Rejected as error:
            assert str(error) == expected_reason, error
        else:
            raise AssertionError("Unexpected delivery")
        assert calls == []

    for label, record in {"cancelled": run | {"conclusion": "cancelled"}, "missing": None,
                          "stale-attempt": run | {"run_attempt": 2},
                          "stale-sha": run | {"head_sha": "a" * 40}}.items():
        before_delivery(record, "run-identity")
        print(f"{label}: rejected before list/download")
    if run["conclusion"] != "success":
        before_delivery(run, "run-identity")
        print("Actual hosted run rejected before list/download because it did not conclude successfully.")
    else:
        for label, supplied in {"absent": [], "ambiguous": artifacts + artifacts}.items():
            calls.clear()
            try:
                gate.deliver(review, workdir, lambda *_: run, lambda *_: supplied, download)
            except gate.Rejected as error:
                assert str(error) == "artifact-count", error
            else:
                raise AssertionError(label)
            assert calls == []
            print(f"{label}: rejected before download")
        tree = gate.deliver(review, workdir, lambda *_: run, fetch_list, download)
        assert calls == ["list", "download"]
        assert git("diff-tree", "--no-commit-id", "--name-only", "-r", review.base_sha, tree) == "web/src/lib/social-links.ts"
        print(f"Actual terminal artifact integrated to provisional tree {tree}")
    assert git("status", "--porcelain") == "" and git("remote") == ""
