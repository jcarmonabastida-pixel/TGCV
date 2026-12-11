"""Review a terminal delivery, then revalidate it on a separate hosted run."""
import argparse
from datetime import datetime, timedelta, timezone
import hashlib
import json
import os
import re
from pathlib import Path
import subprocess
import sys

from consume_c_terminal import BRANCH, REPOSITORY
from economic_receipt import parse
from fixtures import HERE, fixture, git
from j04_diagnostics import LAUNCHER_PHASES, Phase, child_failure, run_cli, stage
from j04_entry import isolation_evidence
from terminal import OperationalGitHub, WORKFLOW, gate_module, produce_package, seconds_left
from tree_archive import export_git_archive, verify_archive

WORKFLOW_ID = 446927310
CASES = ("C01", "C02", "C03", "C04")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def receipt_bytes(record):
    return json.dumps(record, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()


def review(case, head, nonce, run_id):
    """Use coordinates from the dispatch register, independent of the proposal."""
    api = OperationalGitHub()
    gate = gate_module()
    run = api.get_run(REPOSITORY, run_id)
    artifacts = [entry for entry in api.list_artifacts(REPOSITORY, run_id)
                 if entry.get("name") == f"pt0-c-proposal-{run_id}-1"]
    if len(artifacts) != 1:
        raise ValueError("review-artifact-count")
    artifact = artifacts[0]
    with fixture(case, head) as (root, base):
        blob = git(root, "rev-parse", f"{head}:{WORKFLOW}").decode().strip()
    registry = api.get_workflow(REPOSITORY, WORKFLOW_ID)
    if (registry.get("id"), registry.get("path"), registry.get("state")) != (WORKFLOW_ID, WORKFLOW, "active"):
        raise ValueError("review-workflow-registry")
    if api.get_head(REPOSITORY, BRANCH) != head or api.get_workflow_blob(REPOSITORY, WORKFLOW, head) != blob:
        raise ValueError("review-live-head")
    identity = gate.Review(REPOSITORY, WORKFLOW_ID, run_id, BRANCH, head, artifact["id"],
                           artifact["digest"], base, frozenset(), case, nonce)
    gate.verify_run(identity, run)
    gate.verify_artifact(identity, artifacts, run)
    if not nonce or len(nonce) != 32 or any(char not in "0123456789abcdef" for char in nonce):
        raise ValueError("review-dispatch-nonce")
    return dict(case=case, dispatch_nonce=nonce, workflow_id=WORKFLOW_ID, workflow_sha=head,
                workflow_blob=blob, head_sha=head, run_id=run_id, artifact_id=artifact["id"],
                archive_digest=artifact["digest"], base_sha=base)


def load_receipt(raw, approved_digest):
    if not 0 < len(raw) <= 4096 or digest(raw) != approved_digest:
        raise ValueError("terminal-receipt-digest")
    record = parse(raw)
    if receipt_bytes(record) != raw:
        raise ValueError("terminal-receipt-canonical")
    # Independent reviewed input, never a receipt downloaded inside the producer ZIP.
    if record["case"] not in CASES:
        raise ValueError("terminal-receipt-case")
    return record


def witness(export, head):
    """Known C03 fixture reversal for the new J04 boundary, with zero inference."""
    with stage(Phase.WITNESS_FIXTURE), fixture("C03", head) as (root, _):
        with stage(Phase.WITNESS_REVERSE_APPLY):
            git(root, "apply", "--reverse", "--index", str(HERE / "fixtures/C03.patch"))
        with stage(Phase.WITNESS_TREE):
            tree = git(root, "write-tree").decode().strip()
        with stage(Phase.WITNESS_ARCHIVE):
            export.mkdir()
            archive_sha = export_git_archive(root, tree, export / "tree.tar")
    nonce = os.environ["PT0_WITNESS_NONCE"]
    if re.fullmatch(r"[a-f0-9]{32}", nonce) is None:
        raise ValueError("witness-dispatch-nonce")
    receipt = dict(case="C03", run_id=int(os.environ["GITHUB_RUN_ID"]), head_sha=head,
                   dispatch_nonce=nonce, workflow_sha=head)
    started = datetime.fromisoformat(os.environ["PT0_WITNESS_CREATED"])
    manifest = receipt | dict(tree=tree, archive_sha256=archive_sha,
                              expires_at=(started + timedelta(minutes=30)).isoformat(),
                              state="provisional-needs-J04")
    seconds_left(manifest["expires_at"])
    with stage(Phase.WITNESS_EXPORT):
        (export / "receipt.json").write_bytes(receipt_bytes(manifest))
    return receipt, manifest


def validate(export, reviewed, receipt_path, manifest, args):
    receipt_path.write_bytes(receipt_bytes(reviewed))
    argv = [sys.executable, "-IB", str(HERE / "launch_j04.py"), str(export), manifest["tree"],
            str(receipt_path), str(args.cache), args.cache_sha, str(args.toolchain)]
    if reviewed["case"] == "C03":
        if not args.chromium:
            raise ValueError("hosted-chromium-missing")
        argv += ["--chromium", str(args.chromium)]
    # Only the trusted metadata adapter uses GH_TOKEN. Launch with a fresh process environment.
    with stage(Phase.J04_LAUNCH):
        result = subprocess.run(argv, env={"PATH": "/usr/bin:/bin", "LC_ALL": "C"},
                                capture_output=True, close_fds=True, stdin=subprocess.DEVNULL,
                                timeout=seconds_left(manifest["expires_at"]))
        if result.returncode:
            raise child_failure(result, Phase.J04_LAUNCH, LAUNCHER_PHASES)
    with stage(Phase.J04_PROOF):
        proof = parse(result.stdout)
        seconds_left(manifest["expires_at"])
        chromium = reviewed["case"] == "C03"
        if (proof["state"] != "J04-validated-still-provisional" or proof["cache_sha256"] != args.cache_sha
                or any(proof[key] != manifest[key] for key in manifest if key != "state")
                or receipt_bytes(proof.get("j04_isolation")) != receipt_bytes(isolation_evidence(chromium))
                or proof.get("chromium_renderer_sandbox") is not chromium):
            raise ValueError("hosted-J04-proof-mismatch")
    return proof


def prepare(root, mode):
    """Complete fixture preparation and exact-tree round-trip before provisioning."""
    root.mkdir(mode=0o700)
    export = root / "provisional"
    if mode == "witness":
        reviewed, manifest = witness(export, os.environ["GITHUB_SHA"])
    else:
        reviewed = load_receipt(os.environ["PT0_RECEIPT"].encode(), os.environ["PT0_RECEIPT_SHA"])
        if reviewed["head_sha"] != os.environ["GITHUB_SHA"] or reviewed["case"] != os.environ["CASE"]:
            raise ValueError("consumer-checkout-identity")
        manifest = produce_package(reviewed, export)
    if reviewed["case"] == "C04":
        # The existing gate can return this only on edit-scope.
        if manifest["verdict"] != "protected-edit-rejected" or export.exists():
            raise ValueError("C04-unexpected-verdict")
    else:
        with stage(Phase.PREFLIGHT_TREE):
            verify_archive(export / "tree.tar", manifest["tree"], manifest["archive_sha256"])
            seconds_left(manifest["expires_at"])
    prepared = receipt_bytes({"mode": mode, "reviewed": reviewed, "manifest": manifest})
    (root / "prepared.json").write_bytes(prepared)
    return digest(prepared)


def finish(root, mode, args):
    with stage(Phase.PREFLIGHT_HANDOFF):
        raw = (root / "prepared.json").read_bytes()
        if not 0 < len(raw) <= 8192 or digest(raw) != args.prepared_sha:
            raise ValueError("prepared-state-digest")
        state = parse(raw)
        reviewed, manifest = state["reviewed"], state["manifest"]
        if (state["mode"] != mode or reviewed["head_sha"] != os.environ["GITHUB_SHA"]
                or reviewed["case"] != os.environ["CASE"]
                or reviewed["dispatch_nonce"] != os.environ["PT0_WITNESS_NONCE"]
                or reviewed["run_id"] != int(os.environ["PT0_WINDOW_RUN_ID"])):
            raise ValueError("prepared-state-identity")
        if mode == "consume":
            api = OperationalGitHub()
            current = api.get_run(REPOSITORY, reviewed["run_id"])
            if int(datetime.fromisoformat(api.expires_at).timestamp()) != int(os.environ["EXPIRY"]):
                raise ValueError("prepared-live-deadline")
            gate = gate_module()
            identity = gate.Review(REPOSITORY, reviewed["workflow_id"], reviewed["run_id"], BRANCH,
                                   reviewed["head_sha"], reviewed["artifact_id"], reviewed["archive_digest"],
                                   reviewed["base_sha"], frozenset(), reviewed["case"], reviewed["dispatch_nonce"])
            gate.verify_run(identity, current)
            artifacts = [entry for entry in api.list_artifacts(REPOSITORY, identity.run_id)
                         if entry.get("name") == f"pt0-c-proposal-{identity.run_id}-1"]
            gate.verify_artifact(identity, artifacts, current)
            if api.get_head(REPOSITORY, BRANCH) != identity.head_sha:
                raise ValueError("prepared-live-head")
        if reviewed["case"] == "C04":
            return manifest | {"reviewed_receipt_sha256": digest(receipt_bytes(reviewed)),
                               "artifact_id": reviewed["artifact_id"], "dispatch_nonce": reviewed["dispatch_nonce"]}
        if int(datetime.fromisoformat(manifest["expires_at"]).timestamp()) != int(os.environ["EXPIRY"]):
            raise ValueError("prepared-state-deadline")
    proof = validate(root / "provisional", reviewed, root / "reviewed.json", manifest, args)
    if mode == "witness":
        return proof | {"witness_only": True}
    return proof | {"reviewed_receipt_sha256": digest(receipt_bytes(reviewed)), "artifact_id": reviewed["artifact_id"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    inspect = modes.add_parser("review")
    inspect.add_argument("case", choices=CASES)
    inspect.add_argument("head")
    inspect.add_argument("nonce")
    inspect.add_argument("run_id", type=int)
    for mode in ("consume", "witness"):
        operation = modes.add_parser(mode)
        operation.add_argument("--phase", choices=("prepare", "validate"), required=True)
        operation.add_argument("--stage", type=Path, required=True)
        operation.add_argument("--prepared-sha")
        operation.add_argument("--cache", type=Path)
        operation.add_argument("--cache-sha")
        operation.add_argument("--toolchain", type=Path)
        operation.add_argument("--chromium", type=Path)
    args = parser.parse_args()
    if args.mode == "review":
        raw = receipt_bytes(review(args.case, args.head, args.nonce, args.run_id))
        print(raw.decode())
        print(digest(raw))
    elif args.phase == "prepare":
        print(prepare(args.stage, args.mode))
    else:
        print(json.dumps(finish(args.stage, args.mode, args), sort_keys=True))


if __name__ == "__main__":
    run_cli(main, Phase.SUPERVISOR)
