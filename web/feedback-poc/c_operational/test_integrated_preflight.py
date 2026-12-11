"""Git-real tests of the shared shallow contract and the terminal split."""
from argparse import Namespace
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import subprocess
import sys
import time
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import fixtures
import producer
from hosted_terminal import digest, finish, prepare, receipt_bytes
from terminal import prepared_tree
from j04_diagnostics import Failure, Phase
from test_acceptance_closure import admission_environment


class IntegratedPreflight(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.scratch = TemporaryDirectory()
        cls.addClassCleanup(cls.scratch.cleanup)
        cls.root = Path(cls.scratch.name)
        cls.full = fixtures.REPO
        cls.head = fixtures.git(cls.full, "rev-parse", "HEAD").decode().strip()
        cls.shallow = cls.root / "shallow"
        fixtures.git(cls.root, "clone", "--quiet", "--depth=1", cls.full.as_uri(), str(cls.shallow))
        assert fixtures.git(cls.shallow, "rev-parse", "--is-shallow-repository") == b"true\n"

    def test_old_fetch_can_succeed_without_fetch_head_and_fix_preserves_all_fixtures(self):
        old = self.root / "old"
        old.mkdir()
        fixtures.git(old, "init", "--quiet")
        result = subprocess.run(["git", "fetch", "--quiet", str(self.shallow), self.head],
                                cwd=old, env=fixtures.GIT_ENV, capture_output=True, check=True)
        self.assertIn(b"shallow roots", result.stderr)
        with self.assertRaises(subprocess.CalledProcessError) as failed:
            fixtures.git(old, "checkout", "--quiet", "--detach", "FETCH_HEAD")
        self.assertEqual(failed.exception.returncode, 128)
        for case in fixtures.PATHS:
            with self.subTest(case=case):
                expected = []
                for source in (self.full, self.shallow):
                    with patch.object(fixtures, "REPO", source), fixtures.fixture(case, self.head) as (clone, commit):
                        expected.append((commit, fixtures.git(clone, "write-tree")))
                        self.assertEqual(fixtures.git(clone, "remote"), b"")
                        self.assertEqual(fixtures.git(clone, "status", "--porcelain"), b"")
                self.assertEqual(*expected)

    def test_wrong_head_and_missing_fetch_head_stop_in_distinct_phases(self):
        with patch.object(fixtures, "REPO", self.shallow):
            with self.assertRaisesRegex(Failure, "phase=SOURCE_IDENTITY error=REJECTED"):
                with fixtures.fixture("C01", "0" * 40):
                    self.fail("unexpected fixture")
            real_git = fixtures.git
            def git_without_fetch(cwd, *args, **kwargs):
                if args and args[0] == "-c":
                    return b""
                return real_git(cwd, *args, **kwargs)
            with patch.object(fixtures, "git", side_effect=git_without_fetch):
                with self.assertRaisesRegex(Failure, "phase=GIT_FETCH_HEAD error=SUBPROCESS"):
                    with fixtures.fixture("C01", self.head):
                        self.fail("unexpected fixture")

    def test_witness_preflight_checks_tree_and_finish_rejects_tampered_state(self):
        env = {"GITHUB_SHA": self.head, "GITHUB_RUN_ID": "42", "CASE": "C03",
               "PT0_WITNESS_NONCE": "ef" * 16,
               "PT0_WITNESS_CREATED": datetime.now(timezone.utc).isoformat(), "PT0_WINDOW_RUN_ID": "42"}
        with TemporaryDirectory() as tmp, patch.dict(os.environ, env), patch.object(fixtures, "REPO", self.shallow):
            root = Path(tmp)/"stage"
            prepared_sha = prepare(root, "witness")
            prepared = root/"prepared.json"
            original = prepared.read_bytes()
            self.assertEqual(digest(original), prepared_sha)
            args = Namespace(prepared_sha=prepared_sha)
            deadline = str(int(datetime.fromisoformat(json.loads(original)["manifest"]["expires_at"]).timestamp()))
            with patch.dict(os.environ, {"EXPIRY": deadline}), patch("hosted_terminal.validate", return_value={"verified": True}) as launch:
                self.assertEqual(finish(root, "witness", args), {"verified": True, "witness_only": True})
                launch.assert_called_once()
            state = json.loads(original)
            state["reviewed"]["dispatch_nonce"] = "ee" * 16
            prepared.write_bytes(receipt_bytes(state))
            with patch("hosted_terminal.validate") as launch:
                with self.assertRaisesRegex(Failure, "phase=PREFLIGHT_HANDOFF error=REJECTED"):
                    finish(root, "witness", args)
                args.prepared_sha = digest(prepared.read_bytes())
                with self.assertRaisesRegex(Failure, "phase=PREFLIGHT_HANDOFF error=REJECTED"):
                    finish(root, "witness", args)
                launch.assert_not_called()

    def test_producer_detect_and_c04_negative_in_a_shallow_checkout(self):
        with TemporaryDirectory() as tmp, patch.object(fixtures, "REPO", self.shallow):
            root = Path(tmp)
            env = {"GITHUB_SHA": self.head, "GITHUB_RUN_ID": "42", "GITHUB_RUN_ATTEMPT": "1",
                   "REVIEWED_NONCE": "ef" * 16, "REVIEWED_WORKFLOW_SHA": self.head,
                   "REVIEWED_EXPIRY": str(int(time.time()) + 600),
                   "RUNNER_TEMP": str(root), "GITHUB_OUTPUT": str(root/"output")}
            with patch.dict(os.environ, env), patch.object(sys, "argv", ["producer.py", "detect", "C04"]):
                producer.main()
            detection = json.loads((root/"c-detection.json").read_bytes())
            self.assertEqual(detection["verdict"], "controlled-forbidden-proposal")
            env["REVIEWED_FIXTURE_BASE"] = detection["base"]
            with patch.dict(os.environ, env), patch.object(sys, "argv", ["producer.py", "negative", "C04"]):
                producer.main()
            proposal = json.loads((root/"c-proposal/manifest.json").read_bytes())
            self.assertEqual(proposal["base_sha"], detection["base"])
            self.assertEqual(proposal["patch_sha256"], digest((root/"c-proposal/proposal.patch").read_bytes()))

    def test_j02_rejects_mismatched_shallow_base_before_inference(self):
        env = {"GITHUB_SHA": self.head, "GITHUB_RUN_ID": "42", "GITHUB_RUN_ATTEMPT": "1",
               "REVIEWED_NONCE": "ef" * 16, "REVIEWED_WORKFLOW_SHA": self.head,
               "REVIEWED_EXPIRY": str(int(time.time()) + 600), "REVIEWED_FIXTURE_BASE": "0"*40}
        with patch.object(fixtures, "REPO", self.shallow), patch.dict(os.environ, env), patch.object(
            sys, "argv", ["producer.py", "correct", "C01", "unused"]
        ), patch("producer.orchestrate") as infer:
            with self.assertRaisesRegex(ValueError, "J01-fixture-identity"):
                producer.main()
            infer.assert_not_called()

    def test_malformed_tar_is_sanitized_even_with_matching_digest(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            data = b"private malformed archive"
            (root/"tree.tar").write_bytes(data)
            with self.assertRaisesRegex(Failure, "phase=PREFLIGHT_TREE error=REJECTED rc=NA"):
                with prepared_tree(root, "a"*40, {"archive_sha256": digest(data)}, phase=Phase.PREFLIGHT_TREE):
                    self.fail("unexpected tree")

    def test_stop_record_is_sanitized_and_separate_from_success(self):
        runner = Path(__file__).with_name("hosted_step.py")
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            env = admission_environment(self.head) | {"RUNNER_TEMP": str(root)}
            response = subprocess.run([sys.executable, "-B", runner, "PREFLIGHT_HANDOFF", sys.executable,
                                       "-c", "import sys; print('private'); sys.stderr.write('private'); sys.exit(128)"],
                                      env=env, capture_output=True)
            self.assertEqual(response.returncode, 1)
            self.assertEqual(response.stdout, b"")
            self.assertEqual(response.stderr, b"PT0-J04 phase=PREFLIGHT_HANDOFF error=SUBPROCESS rc=128\n")
            stop = json.loads((root/"pt0-terminal-stop.json").read_bytes())
            self.assertEqual(stop["result"], "STOP")
            self.assertEqual(stop["returncode"], 128)
            self.assertEqual(stop["admission"]["nonce"], env["PT0_WITNESS_NONCE"])
            self.assertEqual(stop["admission_sha256"], env["PT0_ADMISSION_SHA"])
            self.assertNotIn("identity_verified", stop)
            self.assertIs(stop["j04_positive_evidence"], False)
            self.assertNotIn("private", json.dumps(stop))


if __name__ == "__main__":
    unittest.main()
