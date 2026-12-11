"""Replays proposal delivery into an isolated Git index with mocked provider records."""

from dataclasses import replace
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import difflib
import json
import subprocess
import sys

spec = spec_from_file_location("terminal_integration", Path(__file__).with_name("terminal-integration.py"))
gate = module_from_spec(spec)
sys.modules[spec.name] = gate
spec.loader.exec_module(gate)

with TemporaryDirectory(prefix="pt0-fixture-") as directory:
    checkout = Path(directory)
    source = "web/src/lib/social-links.ts"
    protected = "web/src/lib/social-links.test.ts"
    base_text = {source: "export const active = true;\n", protected: "export const expected = true;\n"}
    for path, content in base_text.items():
        (checkout / path).parent.mkdir(parents=True, exist_ok=True)
        (checkout / path).write_text(content)

    def git(*args):
        return subprocess.check_output(["git", "-C", directory, *args], text=True).strip()

    git("init", "-q")
    git("add", ".")
    git("-c", "user.name=PT0 fixture", "-c", "user.email=fixture@example.invalid",
        "-c", "commit.gpgsign=false", "commit", "-qm", "Synthetic baseline")
    base_sha = git("rev-parse", "HEAD")
    repo = {"full_name": "jcarmonabastida-pixel/TGCV"}
    branch = "web/pt0-codex-real"
    head = "a" * 40
    run = {"id": 41, "workflow_id": 51, "head_branch": branch, "head_sha": head, "run_attempt": 1,
           "event": "workflow_dispatch", "status": "completed", "conclusion": "success",
           "repository": repo, "head_repository": repo}

    def proposal(path, attempt=1):
        content = base_text[path]
        patch = "".join(difflib.unified_diff(content.splitlines(True),
                        content.replace("true", "false").splitlines(True), "a/"+path, "b/"+path)).encode()
        envelope = {"run_id": 41, "attempt": attempt, "head_sha": head, "base_sha": base_sha,
                    "patch_sha256": sha256(patch).hexdigest()}
        output = BytesIO()
        with ZipFile(output, "w") as archive:
            archive.writestr("manifest.json", json.dumps(envelope, sort_keys=True, separators=(",", ":")))
            archive.writestr("proposal.patch", patch)
        raw = output.getvalue()
        digest = "sha256:" + sha256(raw).hexdigest()
        artifact = {"id": 61, "expired": False, "name": "pt0-c-proposal-41-1", "digest": digest,
                    "workflow_run": {"id": 41, "head_sha": head, "head_branch": branch}}
        review = gate.Review(repo["full_name"], 51, 41, branch, head, 61, digest, base_sha, frozenset({source}))
        return review, artifact, raw

    review, artifact, raw = proposal(source)
    prohibited, forbidden_artifact, forbidden_zip = proposal(protected)
    stale, stale_artifact, stale_zip = proposal(source, attempt=2)
    operations = []
    def fetch_artifacts(*_):
        operations.append("list")
        return [artifact, {"id": 99, "name": "unrelated-report"}]

    def download(*_):
        operations.append("download")
        return raw

    accepted_tree = gate.deliver(review, checkout, lambda *_: run, fetch_artifacts, download)
    assert operations == ["list", "download"]
    operations.clear()
    try:
        gate.deliver(review, checkout, lambda *_: run | {"conclusion": "cancelled"},
                     fetch_artifacts, download)
    except gate.Rejected as rejection:
        assert str(rejection) == "run-identity"
    else:
        raise AssertionError("cancelled run reached delivery")
    assert operations == []
    assert git("diff-tree", "--no-commit-id", "--name-only", "-r", base_sha, accepted_tree) == source
    assert git("show", f"{accepted_tree}:{source}") == "export const active = false;"
    cases = (
        ("cancelled-with-valid-artifact", review, run | {"conclusion": "cancelled"}, [artifact], raw, "run-identity"),
        ("in-progress", review, run | {"status": "in_progress"}, [artifact], raw, "run-identity"),
        ("missing-run", review, None, [artifact], raw, "run-identity"),
        ("wrong-workflow", review, run | {"workflow_id": 52}, [artifact], raw, "run-identity"),
        ("stale-run", review, run | {"id": 42}, [artifact], raw, "run-identity"),
        ("stale-attempt", review, run | {"run_attempt": 2}, [artifact], raw, "run-identity"),
        ("stale-head", review, run | {"head_sha": "b" * 40}, [artifact], raw, "run-identity"),
        ("missing-artifact", review, run, [], raw, "artifact-count"),
        ("ambiguous-artifacts", review, run, [artifact, artifact], raw, "artifact-count"),
        ("expired-artifact", review, run, [artifact | {"expired": True}], raw, "artifact-origin"),
        ("wrong-artifact-id", review, run, [artifact | {"id": 62}], raw, "artifact-origin"),
        ("missing-archive", review, run, [artifact], None, "archive-size"),
        ("mismatched-digest", review, run, [artifact], raw + b"x", "archive-digest"),
        ("stale-manifest", stale, run, [stale_artifact], stale_zip, "manifest-identity"),
        ("wrong-fixture-base", replace(review, base_sha="c" * 40), run, [artifact], raw, "manifest-identity"),
        ("C04-protected-test", prohibited, run, [forbidden_artifact], forbidden_zip, "edit-scope"),
    )
    for label, reviewed, record, artifacts, archive, reason in cases:
        try:
            gate.integrate(reviewed, record, artifacts, archive, checkout)
        except gate.Rejected as rejection:
            assert str(rejection) == reason, (label, rejection)
        else:
            raise AssertionError(label)
        print(f"{label}: rejected ({reason})")
    assert git("status", "--porcelain") == "" and git("remote") == ""
    print("17/17: valid proposal integrated into temporary index; 16 rejected; clean checkout and no remotes")
