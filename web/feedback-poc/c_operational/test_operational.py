"""New local integration and production admission regressions, without API."""
from datetime import datetime, timedelta, timezone
from hashlib import sha256
from io import BytesIO
import json
from http.client import HTTPConnection
from http.server import HTTPServer
from pathlib import Path
import ssl
import sys
from tempfile import TemporaryDirectory
import time
from threading import Thread
import unittest

from j04_diagnostics import Failure
from unittest.mock import Mock, patch
from zipfile import ZipFile

import fixtures
from consume_c_terminal import BRANCH, REPOSITORY, consume
from producer import proposal
from terminal import gate_module, produce_package, require_validation_boundary, revalidate

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "c_boundary"))
from budget import Budget
from mediator import Handler, Session, make_tls_context
from protocol import Rejected

RATES = {"input_rate": 5_000_000, "output_rate": 20_000_000, "spent": 0, "cap": 800_000}
gate = gate_module()
NONCE = "a" * 32
WORKFLOW = ".github/workflows/tgcv-web-feedback-linux-002.yml"


def archive(base, head, patch_bytes, case="C02", nonce=NONCE):
    sink = BytesIO()
    with TemporaryDirectory() as directory:
        folder = Path(directory) / "proposal"
        proposal(folder, patch_bytes, 42, head, base, case, nonce)
        with ZipFile(sink, "w") as zipped:
            for file in sorted(folder.iterdir()):
                zipped.write(file, file.name)
    return sink.getvalue()


class FakeGitHub:
    def __init__(self, head, raw, blob, case="C02"):
        self.raw = raw
        self.blob = blob
        self.case = case
        self.title = f"TGCV PT0 C {case} {NONCE}"
        now = datetime.now(timezone.utc)
        self.started = (now - timedelta(seconds=40)).isoformat()
        self.completed = (now - timedelta(seconds=10)).isoformat()
        self.created = (now - timedelta(seconds=20)).isoformat()
        self.head = head
        self.expired = False
        self.conclusion = "success"
        self.downloads = 0
        self.expires_at = datetime.fromtimestamp(datetime.now(timezone.utc).timestamp() + 120,
                                                 timezone.utc).isoformat()

    def get_run(self, repo, run_id):
        return {"id": 42, "workflow_id": 446927310, "head_branch": BRANCH, "head_sha": self.head,
                "run_attempt": 1, "event": "workflow_dispatch", "status": "completed",
                "conclusion": self.conclusion, "display_title": self.title,
                "run_started_at": self.started, "updated_at": self.completed,
                "repository": {"full_name": repo},
                "head_repository": {"full_name": repo}}

    def get_workflow(self, repo, workflow_id):
        return {"id": 446927310, "path": WORKFLOW, "state": "active"}

    def get_workflow_blob(self, repo, path, head):
        return self.blob

    def get_head(self, repo, branch):
        return self.head

    def list_artifacts(self, repo, run_id):
        return [{"id": 9, "expired": self.expired, "name": "pt0-c-proposal-42-1",
                 "digest": "sha256:" + sha256(self.raw).hexdigest(),
                 "created_at": self.created, "expires_at": self.expires_at,
                 "workflow_run": {"id": 42, "head_sha": self.head, "head_branch": BRANCH}}]

    def download_artifact(self, repo, artifact_id):
        self.downloads += 1
        return self.raw


class OperationalTests(unittest.TestCase):
    def test_budget_reserve_and_usage_fail_closed(self):
        with self.assertRaisesRegex(Rejected, "budget-limit"):
            Budget(RATES | {"spent": 9_999_999})
        budget = Budget(RATES | {"cap": 1})
        with self.assertRaisesRegex(Rejected, "budget-reserve"):
            budget.before_request(b"{}")
        self.assertEqual(budget.requests, 0)
        budget = Budget(RATES)
        budget.before_request(b"{}")
        usage = {"input_tokens": 10, "output_tokens": 20, "total_tokens": 30,
                 "input_tokens_details": {"cached_tokens": 3},
                 "output_tokens_details": {"reasoning_tokens": 9}}
        budget.record(usage)
        self.assertEqual(budget.evidence()["output_tokens"], 20)
        self.assertEqual(budget.evidence()["reasoning_output_tokens"], 9)
        self.assertEqual(budget.evidence()["estimated_micro_usd"], 450)
        with self.assertRaisesRegex(Rejected, "usage-required"):
            budget.record(None)
        with self.assertRaisesRegex(Rejected, "usage-overrun"):
            budget.record(usage | {"input_tokens": 9000, "total_tokens": 9020})

    def test_request_pins_model_and_excludes_native_tools(self):
        request = {"model": "gpt-5.5", "stream": True, "store": False,
                   "input": [{"type": "message", "role": "user", "content": "fixture"}],
                   "tools": [{"type": "custom", "name": "apply_patch"}],
                   "metadata": {"secret": "not forwarded"}}
        prepared = Session().prepare(request)
        self.assertEqual(prepared["tools"], [{"type": "tool_search"}])
        self.assertNotIn("metadata", prepared)
        self.assertFalse(prepared["parallel_tool_calls"])
        self.assertEqual(prepared["max_output_tokens"], 4096)

    def test_production_destination_and_429_with_transport_stub(self):
        upstream = Mock()
        response = Mock(status=429)
        upstream.getresponse.return_value = response
        with HTTPServer(("127.0.0.1", 0), Handler) as server:
            server.deadline = time.monotonic() + 10
            server.session_token = "test-session-token"
            server.inference_bearer = "test-inference-bearer"
            server.production = True
            server.session = Session()
            server.budget = Budget(RATES)
            server.tls = make_tls_context()
            self.assertTrue(server.tls.check_hostname)
            self.assertEqual(server.tls.verify_mode, ssl.CERT_REQUIRED)
            self.assertEqual(server.tls.minimum_version, ssl.TLSVersion.TLSv1_2)
            worker = Thread(target=server.serve_forever)
            worker.start()
            try:
                payload = json.dumps({"model": "gpt-5.5", "stream": True, "store": False,
                    "input": [{"type": "message", "role": "user", "content": "fixture"}]})
                with patch("mediator.HTTPSConnection", return_value=upstream) as connect:
                    client = HTTPConnection("127.0.0.1", server.server_port, timeout=3)
                    try:
                        headers = {"Authorization": "Bearer test-session-token", "Content-Type": "application/json"}
                        for _ in range(2):
                            client.request("POST", "/v1/responses", payload, headers)
                            reply = client.getresponse()
                            self.assertEqual(reply.status, 400)
                            self.assertNotIn(b"test-inference", reply.read())
                    finally:
                        client.close()
                    connect.assert_called_once_with("api.openai.com", 443, timeout=8, context=server.tls)
                args = upstream.request.call_args.args
                self.assertEqual(args[:2], ("POST", "/v1/responses"))
                self.assertEqual(args[3]["Authorization"], "Bearer test-inference-bearer")
                self.assertNotIn(b"test-inference", args[2])
                self.assertEqual(server.budget.requests, 1)
            finally:
                server.shutdown()
                worker.join()

    def test_J04_rejects_non_loopback_network(self):
        with patch("terminal.socket.if_nameindex", return_value=[(1, "lo"), (2, "eth0")]):
            with self.assertRaisesRegex(ValueError, "J04-loopback-only"):
                require_validation_boundary()

    def test_terminal_to_exact_tree_and_controlled_negative(self):
        with TemporaryDirectory() as directory:
            workspace = Path(directory)
            repo = workspace / "trusted"
            repo.mkdir()
            path = fixtures.PATHS["C02"]
            protected = "web/src/lib/social-links.test.ts"
            (repo / path).parent.mkdir(parents=True)
            original = fixtures.HERE.parents[2] / path
            (repo / path).write_bytes(original.read_bytes())
            (repo / protected).write_text("protected\n")
            (repo / WORKFLOW).parent.mkdir(parents=True)
            (repo / WORKFLOW).write_text("reviewed workflow\n")
            fixtures.git(repo, "init", "-q")
            fixtures.git(repo, "add", ".")
            fixtures.git(repo, "commit", "-qm", "base")
            head = fixtures.git(repo, "rev-parse", "HEAD").decode().strip()
            blob = fixtures.git(repo, "rev-parse", f"{head}:{WORKFLOW}").decode().strip()
            with patch.object(fixtures, "REPO", repo):
                with fixtures.fixture("C02", head) as (_, base):
                    pass
                # A fixture-only patch proves terminal wiring without using a model.
                def edit(root):
                    source = (root / path).read_text().splitlines(True)
                    import difflib
                    return "".join(difflib.unified_diff(source, [source[0].rstrip() + " // Local test.\n", *source[1:]],
                                                        "a/" + path, "b/" + path)).encode()
                with fixtures.fixture("C02", head) as (root, rebuilt):
                    self.assertEqual(rebuilt, base)
                    raw = archive(base, head, edit(root))
                    fake = FakeGitHub(head, raw, blob)
                    receipt = {"case": "C02", "workflow_id": 446927310, "run_id": 42,
                               "head_sha": head, "base_sha": base, "artifact_id": 9,
                               "workflow_sha": head, "workflow_blob": blob, "dispatch_nonce": NONCE,
                               "archive_digest": "sha256:" + sha256(raw).hexdigest()}
                    fake.expired = True
                    with self.assertRaisesRegex(gate.Rejected, "artifact-origin"):
                        consume(gate, fake, receipt, root)
                    self.assertEqual(fake.downloads, 0)
                    fake.expired = False
                    original_title = fake.title
                    for title in ("TGCV PT0 C C01 " + NONCE, "TGCV PT0 C C02 " + "b"*32):
                        fake.title = title
                        with self.assertRaisesRegex(gate.Rejected, "run-identity"):
                            consume(gate, fake, receipt, root)
                    fake.title = original_title
                    fake.blob = "b" * 40
                    with self.assertRaisesRegex(gate.Rejected, "workflow-blob"):
                        consume(gate, fake, receipt, root)
                    fake.blob = blob
                    expiry = fake.expires_at
                    fake.expires_at = fake.completed
                    with self.assertRaisesRegex(gate.Rejected, "artifact-window"):
                        consume(gate, fake, receipt, root)
                    fake.expires_at = expiry
                    self.assertEqual(fake.downloads, 0)
                bundle = workspace/"out"
                with patch("terminal.OperationalGitHub", return_value=fake):
                    summary = produce_package(receipt, bundle)
                with patch("terminal.require_validation_boundary"), patch("terminal.install"), \
                        patch("terminal.detect"), patch("terminal.run") as runner:
                    runner.return_value.returncode = 0
                    result = revalidate(bundle, summary["tree"], receipt, verify_boundary=lambda: None)
                    self.assertEqual(result["state"], "J04-validated-still-provisional")
                    with self.assertRaisesRegex(Failure, "phase=WORKER_RECEIPT error=REJECTED"):
                        revalidate(bundle, "b"*40, receipt, verify_boundary=lambda: None)
                with fixtures.fixture("C04", head) as (root, negative_base):
                    raw = archive(negative_base, head, fixtures.rejected_proposal(root), "C04")
                fake = FakeGitHub(head, raw, blob, "C04")
                bad = receipt | {"case": "C04", "base_sha": negative_base,
                                 "archive_digest": "sha256:" + sha256(raw).hexdigest()}
                negative_output = workspace/"negative"
                with patch("terminal.OperationalGitHub", return_value=fake):
                    self.assertEqual(produce_package(bad, negative_output)["verdict"],
                                     "protected-edit-rejected")
                self.assertFalse(negative_output.exists())


if __name__ == "__main__":
    unittest.main()
