"""Focused offline tests of the new operator utilities and hosted handoff."""
from argparse import ArgumentTypeError, Namespace
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest

from j04_diagnostics import Failure
from unittest.mock import patch

from economic_receipt import verify
from finance import amount, fingerprint, issue, sha256_file, write_new
from hosted_terminal import digest, load_receipt, receipt_bytes, validate
from j04_entry import isolation_evidence


class TrustClosureTests(unittest.TestCase):
    def test_exact_usd_and_invalid_amounts(self):
        self.assertEqual(amount("0,000001"), 1)
        self.assertEqual(amount("10"), 10_000_000)
        for value in ("-1", "1e-6", "0.0000001", "NaN", "1,000.00"):
            with self.subTest(value=value), self.assertRaises(ArgumentTypeError):
                amount(value)

    def test_issue_signed_admission_and_refuse_overwrite_or_wrong_anchor(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            private, public = root / "key", root / "key.pub"
            subprocess.run(["/usr/bin/openssl", "genpkey", "-algorithm", "Ed25519", "-out", private], check=True)
            subprocess.run(["/usr/bin/openssl", "pkey", "-in", private, "-pubout", "-out", public], check=True)
            evidence = root / "evidence"
            evidence.write_bytes(b"synthetic reconciliation only")
            args = Namespace(head="a" * 40, nonce="b" * 32, case="C02", input_rate=amount("5.00"),
                             output_rate=amount("30"), spent=amount("8.5"), cap=amount("1.5"),
                             public=public, private=private, fingerprint=fingerprint(public),
                             evidence=evidence, output=root / "receipt")
            self.assertEqual(issue(args), sha256_file(evidence))
            self.assertEqual(args.output.stat().st_mode & 0o777, 0o600)
            safe_values, _ = verify(args.output.read_text(), args.case, args.head, args.nonce, key=public)
            self.assertEqual(safe_values["cap"], amount("1.5"))
            with self.assertRaises(FileExistsError):
                write_new(args.output, b"overwrite")
            with self.assertRaises(ValueError):
                verify(args.output.read_text(), args.case, args.head, args.nonce)
            args.fingerprint = "0" * 64
            with self.assertRaisesRegex(ValueError, "Huella"):
                issue(args)
            args.cap += 1
            with self.assertRaisesRegex(ValueError, "margen"):
                issue(args)

    def test_reviewed_receipt_is_canonical_and_digest_bound(self):
        record = {"case": "C01", "run_id": 42}
        raw = receipt_bytes(record)
        self.assertEqual(load_receipt(raw, digest(raw)), record)
        for changed in (raw.replace(b"C01", b"C02"), raw + b"\n"):
            with self.assertRaises(ValueError):
                load_receipt(changed, digest(raw))
        duplicate = b'{"case":"C01","case":"C01","run_id":42}'
        with self.assertRaises(ValueError):
            load_receipt(duplicate, digest(duplicate))

    def test_handoff_clears_credentials_and_checks_deadline_and_tree(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            manifest = {"tree": "a" * 40, "expires_at": "future", "state": "provisional-needs-J04"}
            args = Namespace(cache=root / "cache", cache_sha="b" * 64, toolchain=root / "node", chromium=None)
            proof = manifest | {"state": "J04-validated-still-provisional", "cache_sha256": args.cache_sha,
                                "j04_isolation": isolation_evidence(False), "chromium_renderer_sandbox": False}
            with patch("hosted_terminal.seconds_left", return_value=11) as clock, patch(
                "hosted_terminal.subprocess.run", return_value=subprocess.CompletedProcess([], 0, stdout=json.dumps(proof).encode(), stderr=b"")
            ) as child, patch.dict("os.environ", {"GH_TOKEN": "synthetic"}):
                result = validate(root, {"case": "C01"}, root / "receipt", manifest, args)
                self.assertEqual(result, proof)
                self.assertEqual(clock.call_count, 2)
                self.assertEqual(child.call_args.kwargs["timeout"], 11)
                self.assertNotIn("GH_TOKEN", child.call_args.kwargs["env"])
                self.assertTrue(child.call_args.kwargs["close_fds"])
                proof["tree"] = "0" * 40
                child.return_value.stdout = json.dumps(proof).encode()
                with self.assertRaisesRegex(Failure, "phase=J04_PROOF error=REJECTED"):
                    validate(root, {"case": "C01"}, root / "receipt", manifest, args)


if __name__ == "__main__":
    unittest.main()
