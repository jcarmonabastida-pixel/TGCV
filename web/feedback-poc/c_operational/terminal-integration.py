"""Offline preflight implementation. Inputs from GitHub must be supplied by a trusted caller."""

from dataclasses import dataclass
from datetime import datetime, timezone
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import re
import stat
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZipFile


@dataclass(frozen=True)
class Review:
    repository: str
    workflow_id: int
    run_id: int
    branch: str
    head_sha: str
    artifact_id: int
    archive_digest: str
    base_sha: str
    editable_paths: frozenset[str]
    case: str
    dispatch_nonce: str


class Rejected(ValueError):
    """The candidate must not be delivered or integrated."""


def require(condition, reason):
    if not condition:
        raise Rejected(reason)


def verify_run(review, run):
    expected = {"id": review.run_id, "workflow_id": review.workflow_id,
                "head_branch": review.branch, "head_sha": review.head_sha,
                "run_attempt": 1, "event": "workflow_dispatch",
                "status": "completed", "conclusion": "success",
                "display_title": f"TGCV PT0 C {review.case} {review.dispatch_nonce}"}
    require(isinstance(run, dict) and all(run.get(k) == v for k, v in expected.items())
            and run.get("repository", {}).get("full_name") == review.repository
            and run.get("head_repository", {}).get("full_name") == review.repository, "run-identity")


def verify_artifact(review, artifacts, run):
    require(len(artifacts) == 1, "artifact-count")
    artifact = artifacts[0]
    source = artifact.get("workflow_run") or {}
    require(artifact.get("id") == review.artifact_id and artifact.get("expired") is False
            and artifact.get("name") == f"pt0-c-proposal-{review.run_id}-1"
            and source.get("id") == review.run_id and source.get("head_sha") == review.head_sha
            and source.get("head_branch") == review.branch, "artifact-origin")
    require(artifact.get("digest") == review.archive_digest, "artifact-descriptor-digest")
    try:
        created = datetime.fromisoformat(artifact["created_at"])
        expires = datetime.fromisoformat(artifact["expires_at"])
        started = datetime.fromisoformat(run["run_started_at"])
        completed = datetime.fromisoformat(run["updated_at"])
        now = datetime.now(timezone.utc)
        valid = started <= created <= completed <= now < expires
    except (ValueError, KeyError, TypeError):
        valid = False
    require(valid, "artifact-window")
    return artifact


def deliver(review, checkout, get_run, list_artifacts, download_artifact):
    """Fetch metadata first and integrate a single reviewed proposal if eligible."""
    run = get_run(review.repository, review.run_id)
    verify_run(review, run)
    name = f"pt0-c-proposal-{review.run_id}-1"
    artifacts = [entry for entry in list_artifacts(review.repository, review.run_id)
                 if entry.get("name") == name]
    artifact = verify_artifact(review, artifacts, run)
    archive = download_artifact(review.repository, artifact["id"])
    current = [entry for entry in list_artifacts(review.repository, review.run_id) if entry.get("name") == name]
    require(verify_artifact(review, current, run) == artifact, "artifact-changed-after-download")
    return integrate(review, run, artifacts, archive, checkout)


def integrate(review, run, artifacts, archive, checkout):
    """Return a provisional Git tree only after verifying a terminal source and its patch."""
    verify_run(review, run)
    artifact = verify_artifact(review, artifacts, run)
    require(archive is not None and 0 < len(archive) <= 131072, "archive-size")
    digest = "sha256:" + sha256(archive).hexdigest()
    require(digest == review.archive_digest == artifact.get("digest"), "archive-digest")

    with ZipFile(BytesIO(archive)) as bundle:
        members = bundle.infolist()
        limits = {"manifest.json": 4096, "proposal.patch": 65536}
        require(len(members) == 2 and {item.filename for item in members} == limits.keys(), "archive-members")
        for item in members:
            mode = (item.external_attr >> 16) & 0xFFFF
            require(item.orig_filename == item.filename and stat.S_IFMT(mode) in (0, stat.S_IFREG)
                    and 0 < item.file_size <= limits[item.filename], "archive-entry")
        manifest = bundle.read("manifest.json")
        patch = bundle.read("proposal.patch")
    identity = {"run_id": review.run_id, "attempt": 1, "head_sha": review.head_sha,
                "base_sha": review.base_sha, "case": review.case, "dispatch_nonce": review.dispatch_nonce,
                "workflow_sha": review.head_sha, "patch_sha256": sha256(patch).hexdigest()}
    require(manifest == json.dumps(identity, sort_keys=True, separators=(",", ":")).encode(),
            "manifest-identity")

    # The disposable repository holds only the reviewed fixture base.
    # An isolated Git index makes failed integration incapable of changing checkout files.
    with TemporaryDirectory(prefix="pt0-index-") as directory:
        env = {"PATH": "/usr/bin:/bin", "GIT_INDEX_FILE": str(Path(directory) / "index"),
               "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": "/dev/null"}

        def git(*args, data=None):
            result = subprocess.run(["git", *args], cwd=checkout, env=env, input=data, capture_output=True)
            require(result.returncode == 0, "git-" + args[0])
            return result.stdout

        require(git("rev-parse", "HEAD").decode().strip() == review.base_sha, "fixture-base")
        git("read-tree", review.base_sha)
        git("apply", "--cached", "--whitespace=error", "-", data=patch)
        changes = git("diff", "--cached", "--raw", "--no-renames", "-z", review.base_sha).split(b"\0")
        require(len(changes) >= 3, "empty-proposal")
        for header, path in zip(changes[::2], changes[1::2]):
            require(re.fullmatch(rb":100644 100644 [0-9a-f]+ [0-9a-f]+ M", header)
                    and path.decode("utf-8") in review.editable_paths, "edit-scope")
        sizes = git("diff", "--cached", "--numstat", "--no-renames", "-z", review.base_sha).split(b"\0")
        require(all(re.match(rb"^\d+\t\d+\t", entry) for entry in sizes if entry), "binary-proposal")
        git("diff", "--cached", "--check", review.base_sha)
        return git("write-tree").decode().strip()
