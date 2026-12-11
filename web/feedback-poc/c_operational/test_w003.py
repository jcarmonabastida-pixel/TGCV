"""Read-only, offline regression tests for the W-003 handoff."""
from argparse import Namespace
from datetime import datetime, timezone
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from hosted_terminal import digest, receipt_bytes, validate, witness
from fixtures import git
from j04_diagnostics import Failure, Phase, WORKER_PHASES, child_failure
from j04_entry import isolation_evidence
from terminal import revalidate


class WitnessTests(unittest.TestCase):
    def test_exact_git_archive_delivery_without_executing_payload(self):
        head = git(Path.cwd(), "rev-parse", "HEAD").decode().strip()
        meta = {"GITHUB_RUN_ID": "42", "PT0_WITNESS_NONCE": "ab" * 16,
                "PT0_WITNESS_CREATED": datetime.now(timezone.utc).isoformat()}
        with TemporaryDirectory() as directory, patch.dict("os.environ", meta):
            bundle = Path(directory) / "bundle"
            receipt, manifest = witness(bundle, head)
            self.assertEqual(receipt["dispatch_nonce"], meta["PT0_WITNESS_NONCE"])
            self.assertEqual(manifest["archive_sha256"], digest((bundle / "tree.tar").read_bytes()))
            # The exact archive is parsed and materialized using real Git. The
            # first executable-payload operation is intercepted and never runs.
            with patch("terminal.install", side_effect=RuntimeError("stop before payload")) as install:
                with self.assertRaisesRegex(Failure, "phase=WORKER_INSTALL error=REJECTED"):
                    revalidate(bundle, manifest["tree"], receipt, verify_boundary=lambda: None)
                install.assert_called_once()
            raw = bundle / "tree.tar"
            with raw.open("ab") as stream:
                stream.write(b"incorrect")
            with patch("terminal.install") as install:
                with self.assertRaisesRegex(Failure, "phase=WORKER_TREE error=REJECTED"):
                    revalidate(bundle, manifest["tree"], receipt, verify_boundary=lambda: None)
                install.assert_not_called()

    def test_allowlisted_child_failure_does_not_relay_stderr(self):
        valid = b"PT0-J04 phase=WORKER_MOUNTS error=REJECTED rc=NA"
        for stderr in (valid + b"\nsecret", b"secret " + valid, b"secret", b"", valid.replace(b"REJECTED", b"SECRET")):
            with self.subTest(stderr=stderr):
                result = subprocess.CompletedProcess(["secret"], 42, stdout=b"secret", stderr=stderr)
                error = child_failure(result, Phase.LAUNCH_BWRAP, WORKER_PHASES)
                self.assertEqual(str(error), "PT0-J04 phase=LAUNCH_BWRAP error=SUBPROCESS rc=42")
        result = subprocess.CompletedProcess([], 1, stderr=valid+b"\n")
        self.assertEqual(str(child_failure(result, Phase.LAUNCH_BWRAP, WORKER_PHASES)), valid.decode())

    def test_proof_requires_positive_chromium_and_isolation_evidence(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            args = Namespace(cache=root/"cache", cache_sha="a"*64, toolchain=root/"node", chromium=root/"chrome")
            manifest = {"tree": "b"*40, "expires_at": "future", "state": "provisional-needs-J04"}
            proof = manifest | {"state": "J04-validated-still-provisional", "cache_sha256": args.cache_sha}
            with patch("hosted_terminal.seconds_left", return_value=11), patch("hosted_terminal.subprocess.run") as child:
                for evidence, browser in ((None, True), (isolation_evidence(False), True),
                                          (isolation_evidence(True), False), (isolation_evidence(True), 1),
                                          (isolation_evidence(True), True)):
                    record = proof | {"j04_isolation": evidence, "chromium_renderer_sandbox": browser}
                    child.return_value = subprocess.CompletedProcess([], 0, stdout=receipt_bytes(record), stderr=b"")
                    if evidence == isolation_evidence(True) and browser is True:
                        self.assertEqual(validate(root, {"case": "C03"}, root/"receipt", manifest, args), record)
                    else:
                        with self.assertRaisesRegex(Failure, "phase=J04_PROOF error=REJECTED"):
                            validate(root, {"case": "C03"}, root/"receipt", manifest, args)

    def test_supervisor_reports_launcher_or_trusted_child_phase(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            args = Namespace(cache=root/"cache", cache_sha="a"*64, toolchain=root/"node", chromium=None)
            manifest = {"tree": "b"*40, "expires_at": "future", "state": "provisional-needs-J04"}
            with patch("hosted_terminal.seconds_left", return_value=11), patch("hosted_terminal.subprocess.run") as child:
                child.side_effect = subprocess.TimeoutExpired(["secret"], 11)
                with self.assertRaisesRegex(Failure, "phase=J04_LAUNCH error=TIMEOUT rc=NA"):
                    validate(root, {"case": "C01"}, root/"receipt", manifest, args)
                child.side_effect = None
                child.return_value = subprocess.CompletedProcess([], 1, stderr=b"PT0-J04 phase=WORKER_TREE error=SUBPROCESS rc=128\n")
                with self.assertRaisesRegex(Failure, "phase=WORKER_TREE error=SUBPROCESS rc=128"):
                    validate(root, {"case": "C01"}, root/"receipt", manifest, args)


if __name__ == "__main__":
    unittest.main()
