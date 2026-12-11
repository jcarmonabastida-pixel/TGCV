"""Offline gate proposal. The caller must fetch run metadata from GitHub by exact ID."""

from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Run:
    repository: str
    workflow_id: int
    run_id: int
    attempt: int
    branch: str
    sha: str
    event: str
    status: str
    conclusion: str


@dataclass(frozen=True)
class Artifact:
    run_id: int
    attempt: int
    sha: str
    artifact_id: int
    digest: str
    expired: bool


def accept(run, expected, artifacts, reviewed_id, reviewed_digest):
    if run != expected or run is None or (
        run.attempt != 1
        or run.event != "workflow_dispatch"
        or run.status != "completed"
        or run.conclusion != "success"
        or len(artifacts) != 1
    ):
        return False
    artifact = artifacts[0]
    return (
        not artifact.expired
        and (artifact.run_id, artifact.attempt, artifact.sha) == (run.run_id, run.attempt, run.sha)
        and artifact.artifact_id == reviewed_id
        and artifact.digest == reviewed_digest
    )


if __name__ == "__main__":
    expected = Run("jcarmonabastida-pixel/TGCV", 1, 2, 1, "web/pt0-codex-real", "a" * 40,
                   "workflow_dispatch", "completed", "success")
    artifact = Artifact(2, 1, "a" * 40, 3, "b" * 64, False)
    cases = {
        "matching-terminal-success": (expected, [artifact], True),
        "cancelled-with-valid-artifact": (replace(expected, conclusion="cancelled"), [artifact], False),
        "not-terminal": (replace(expected, status="in_progress"), [artifact], False),
        "missing-metadata": (None, [artifact], False),
        "absent-artifact": (expected, [], False),
        "ambiguous-artifacts": (expected, [artifact, artifact], False),
        "stale-head": (replace(expected, sha="c" * 40), [artifact], False),
        "stale-attempt": (replace(expected, attempt=2), [artifact], False),
        "foreign-artifact": (expected, [replace(artifact, run_id=4)], False),
        "expired-artifact": (expected, [replace(artifact, expired=True)], False),
        "digest-mismatch": (expected, [replace(artifact, digest="c" * 64)], False),
    }
    for label, (run, artifacts, allowed) in cases.items():
        assert accept(run, expected, artifacts, 3, "b" * 64) is allowed, label
        print(f"{label}: PASS")
