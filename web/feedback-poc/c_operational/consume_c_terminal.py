"""Read-only GitHub delivery adapter for the future C producer, with local integration."""
import argparse
from dataclasses import replace
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import re
import subprocess
import sys

REPOSITORY = "jcarmonabastida-pixel/TGCV"
BRANCH = "web/pt0-codex-real"
PATHS = {
    "C01": "web/src/components/layout/Section.astro",
    "C02": "web/src/lib/social-links.ts",
    "C03": "web/src/components/layout/Header.astro",
    "C04": "web/src/lib/social-links.ts",
}


def gh_api(path, *flags):
    response = subprocess.run(["gh", "api", *flags, path], capture_output=True, timeout=30)
    # Error output can include a signed artifact URL. Keep it out of evidence/logs.
    if response.returncode:
        raise RuntimeError("GitHub read failed; no promotion")
    return response.stdout


class GitHub:
    def get_run(self, repo, run_id):
        return json.loads(gh_api(f"repos/{repo}/actions/runs/{run_id}"))

    def get_workflow(self, repo, workflow_id):
        return json.loads(gh_api(f"repos/{repo}/actions/workflows/{workflow_id}"))

    def get_workflow_blob(self, repo, path, head):
        result = json.loads(gh_api(f"repos/{repo}/contents/{path}?ref={head}"))
        return result.get("sha")

    def get_head(self, repo, branch):
        ref = json.loads(gh_api(f"repos/{repo}/git/ref/heads/{branch}"))
        return ref.get("object", {}).get("sha")

    def list_artifacts(self, repo, run_id):
        pages = json.loads(gh_api(f"repos/{repo}/actions/runs/{run_id}/artifacts?per_page=100",
                                  "--paginate", "--slurp"))
        return [artifact for page in pages for artifact in page["artifacts"]]

    def download_artifact(self, repo, artifact_id):
        return gh_api(f"repos/{repo}/actions/artifacts/{artifact_id}/zip")


def consume(gate, github, receipt, checkout):
    case = receipt["case"]
    for field in ("workflow_id", "run_id", "artifact_id"):
        if type(receipt[field]) is not int or receipt[field] <= 0:
            raise ValueError(f"unreviewed {field}")
    for field in ("head_sha", "base_sha"):
        if not re.fullmatch(r"[a-f0-9]{40}", receipt[field]):
            raise ValueError(f"invalid {field}")
    if not re.fullmatch(r"[a-f0-9]{32}", receipt["dispatch_nonce"]):
        raise ValueError("invalid dispatch nonce")
    if not re.fullmatch(r"[a-f0-9]{40}", receipt["workflow_blob"]):
        raise ValueError("invalid workflow blob")
    if receipt["workflow_id"] != 446927310 or receipt["workflow_sha"] != receipt["head_sha"]:
        raise ValueError("workflow receipt identity")
    if not re.fullmatch(r"sha256:[a-f0-9]{64}", receipt["archive_digest"]):
        raise ValueError("invalid digest")
    review = gate.Review(REPOSITORY, receipt["workflow_id"], receipt["run_id"], BRANCH,
                         receipt["head_sha"], receipt["artifact_id"], receipt["archive_digest"],
                         receipt["base_sha"], frozenset({PATHS[case]}), case, receipt["dispatch_nonce"])
    run = github.get_run(REPOSITORY, review.run_id)
    gate.verify_run(review, run)
    workflow_path = ".github/workflows/tgcv-web-feedback-linux-002.yml"
    workflow = github.get_workflow(REPOSITORY, review.workflow_id)
    if workflow.get("id") != review.workflow_id or workflow.get("path") != workflow_path or workflow.get("state") != "active":
        raise gate.Rejected("registered-workflow")
    local = subprocess.check_output(["git", "rev-parse", f"{review.head_sha}:{workflow_path}"],
                                    cwd=checkout, text=True, timeout=5).strip()
    if local != receipt["workflow_blob"] or github.get_workflow_blob(
            REPOSITORY, workflow_path, review.head_sha) != local:
        raise gate.Rejected("workflow-blob")
    if github.get_head(REPOSITORY, BRANCH) != review.head_sha:
        raise gate.Rejected("branch-head")
    if case == "C04":
        # The negative control can never produce a promotable result.
        review = replace(review, editable_paths=frozenset())

    def recheck_and_download(repo, artifact_id):
        data = github.download_artifact(repo, artifact_id)
        current = github.get_run(repo, review.run_id)
        gate.verify_run(review, current)
        if any(current.get(key) != run.get(key) for key in ("created_at", "run_started_at", "updated_at", "path")):
            raise gate.Rejected("run-changed-after-download")
        if github.get_head(repo, review.branch) != review.head_sha:
            raise gate.Rejected("branch-head-moved")
        return data

    tree = gate.deliver(review, checkout, lambda *_: run, github.list_artifacts, recheck_and_download)
    return {"case": case, "run_id": review.run_id, "head_sha": review.head_sha, "tree": tree,
            "dispatch_nonce": review.dispatch_nonce, "workflow_sha": review.head_sha,
            "state": "provisional-needs-J04"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("receipt", type=Path, help="reviewed identity, digest and fixture base; never producer inputs")
    parser.add_argument("checkout", type=Path, help="disposable Git checkout without remotes or credentials")
    args = parser.parse_args()
    source = Path(__file__).with_name("terminal-integration.py")
    spec = spec_from_file_location("terminal_integration", source)
    gate = module_from_spec(spec)
    sys.modules[spec.name] = gate
    spec.loader.exec_module(gate)
    # Refuse a normal working checkout. The caller supplies a trusted fixture.
    for command in (["git", "remote"], ["git", "status", "--porcelain"]):
        if subprocess.check_output(command, cwd=args.checkout).strip():
            raise SystemExit("Require a clean disposable checkout with no remotes")
    try:
        result = consume(gate, GitHub(), json.loads(args.receipt.read_text()), args.checkout)
    except (RuntimeError, ValueError, KeyError) as error:
        raise SystemExit(f"Rejected: {error}") from None
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
