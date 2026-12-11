"""Contract checks for the bounded trusted preflight and admitted STOP evidence."""
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import tarfile
import time
import unittest
from unittest.mock import patch

from hosted_step import checked_admission
from fixtures import git
from tree_archive import export_git_archive, verify_archive

ZERO_TREE = "0" * 40


def admission_environment(head, *, now=None):
    now = int(time.time()) if now is None else now
    ref = "refs/heads/web/pt0-c-trust-witness"
    nonce = "ef" * 16
    record = {"scope": "terminal_dispatch_gate", "workflow_id": 446927310, "attempt": 1,
              "head_sha": head, "ref": ref, "run_id": 42, "window_run_id": 42,
              "window_started_epoch": now - 60, "deadline_epoch": now + 1740,
              "mode": "witness", "case": "C03", "nonce": nonce}
    raw = json.dumps(record, sort_keys=True, separators=(",", ":"))
    return {"PT0_ADMISSION": raw, "PT0_ADMISSION_SHA": hashlib.sha256(raw.encode()).hexdigest(),
            "GITHUB_SHA": head, "GITHUB_WORKFLOW_SHA": head, "GITHUB_RUN_ID": "42", "GITHUB_RUN_ATTEMPT": "1",
            "GITHUB_REF": ref, "GITHUB_EVENT_NAME": "workflow_dispatch", "GITHUB_REPOSITORY": "jcarmonabastida-pixel/TGCV",
            "PT0_WITNESS_NONCE": nonce, "EXPIRY": str(now + 1740), "MODE": "witness", "CASE": "C03"}


def tar_bytes(members, *, fmt=tarfile.USTAR_FORMAT):
    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode="w", format=fmt) as archive:
        for name, kind, data in members:
            entry = tarfile.TarInfo(name)
            entry.type = kind
            entry.size = len(data)
            if kind in (tarfile.SYMTYPE, tarfile.LNKTYPE):
                entry.linkname = "/outside"
            archive.addfile(entry, io.BytesIO(data))
    return buffer.getvalue()


class AcceptanceClosureTests(unittest.TestCase):
    def test_real_git_tree_and_worker_materialization_without_git_filters(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            checkout = root / "repo"
            checkout.mkdir()
            git(checkout, "init", "--quiet")
            folder = checkout / "dir"
            folder.mkdir()
            # Git emits a bounded path-only PAX record for a long final component.
            long_name = "n" * 140
            (folder / long_name).write_bytes(b"opaque candidate content\n")
            executable = checkout / "dir-file"
            executable.write_bytes(b"not executed\n")
            executable.chmod(0o755)
            git(checkout, "add", ".")
            tree = git(checkout, "write-tree").decode().strip()
            archive = root / "input.tar"
            digest = export_git_archive(checkout, tree, archive)
            target = root / "target"
            target.mkdir()
            with patch("tree_archive.subprocess.run") as subprocess_call:
                verify_archive(archive, tree, digest)
                verify_archive(archive, tree, digest, target=target)
                subprocess_call.assert_not_called()
            self.assertEqual((target / "dir" / long_name).read_bytes(), b"opaque candidate content\n")
            self.assertEqual((target / "dir-file").stat().st_mode & 0o777, 0o700)
            self.assertFalse((target / ".git").exists())
            for wrong_tree, wrong_digest in ((ZERO_TREE, digest), (tree, "0"*64)):
                with self.assertRaises(ValueError):
                    verify_archive(archive, wrong_tree, wrong_digest)

    def test_rejects_paths_links_special_entries_and_malformed_tar(self):
        good = tar_bytes([("a", tarfile.REGTYPE, b"x")])
        cases = [
            (tar_bytes([(name, tarfile.REGTYPE, b"x")]), "archive-path")
            for name in ("/absolute", "../escape", "./relative", ".GiT/config", "drive:x", "a\\b")
        ] + [
            (tar_bytes([("a", kind, b"")]), "archive-format-or-entry-type")
            for kind in (tarfile.SYMTYPE, tarfile.LNKTYPE, tarfile.FIFOTYPE, tarfile.CHRTYPE)
        ] + [
            (tar_bytes([("a", tarfile.REGTYPE, b"x"), ("a", tarfile.REGTYPE, b"y")]), "archive-entry-contract"),
            (tar_bytes([("a/b", tarfile.REGTYPE, b"x")]), "archive-entry-contract"),
            (tar_bytes([("a", tarfile.DIRTYPE, b"x")]), "archive-directory-size"),
            (good[:512], "archive-size-or-type"),
            (good[:-512] + b"x"*512, "archive-trailing-data"),
            (good[:256] + bytes([good[256] ^ 1]) + good[257:], "checksum"),
            (tar_bytes([("m"*120+"\n", tarfile.REGTYPE, b"x")], fmt=tarfile.PAX_FORMAT), "archive-path"),
        ]
        with TemporaryDirectory() as tmp:
            archive = Path(tmp) / "in.tar"
            for data, reason in cases:
                with self.subTest(reason=reason):
                    archive.write_bytes(data)
                    with self.assertRaisesRegex((ValueError, tarfile.TarError), reason):
                        verify_archive(archive, ZERO_TREE, hashlib.sha256(data).hexdigest())
            link = archive.with_name("link.tar")
            link.symlink_to(archive)
            with self.assertRaises(OSError):
                verify_archive(link, ZERO_TREE, "0"*64)

    def test_all_archive_limits_are_effective(self):
        data = tar_bytes([("a", tarfile.REGTYPE, b"aaa"), ("b", tarfile.REGTYPE, b"bbb")])
        with TemporaryDirectory() as tmp:
            archive = Path(tmp) / "in.tar"
            archive.write_bytes(data)
            for limit, value, reason in (("MAX_TAR_BYTES", len(data)-1, "archive-size"),
                                          ("MAX_ENTRIES", 1, "archive-entry-count"),
                                          ("MAX_FILE_BYTES", 2, "archive-entry-contract"),
                                          ("MAX_PAYLOAD_BYTES", 5, "archive-payload-limit")):
                with self.subTest(limit=limit), patch("tree_archive."+limit, value):
                    with self.assertRaisesRegex(ValueError, reason):
                        verify_archive(archive, ZERO_TREE, hashlib.sha256(data).hexdigest())

    def test_admission_bound_to_context_instead_of_format_only(self):
        env = admission_environment("a"*40)
        admitted, digest = checked_admission(env)
        self.assertEqual(digest, env["PT0_ADMISSION_SHA"])
        self.assertEqual(admitted["scope"], "terminal_dispatch_gate")
        for field, value in (("GITHUB_SHA", "b"*40), ("GITHUB_RUN_ID", "43"), ("GITHUB_RUN_ATTEMPT", "2"),
                             ("PT0_WITNESS_NONCE", "00"*16), ("EXPIRY", "1"), ("CASE", "C02"),
                             ("GITHUB_REF", "refs/heads/another"), ("GITHUB_EVENT_NAME", "push"),
                             ("PT0_ADMISSION_SHA", "0"*64), ("PT0_ADMISSION", "{}")):
            with self.subTest(field=field), self.assertRaises(ValueError):
                checked_admission(env | {field: value})
        for field in ("PT0_ADMISSION", "PT0_ADMISSION_SHA"):
            missing = dict(env)
            del missing[field]
            with self.subTest(field=field), self.assertRaises(KeyError):
                checked_admission(missing)

    def test_invalid_admission_cannot_launch_child_or_emit_stop(self):
        with TemporaryDirectory() as tmp:
            proof = Path(tmp) / "pt0-terminal-stop.json"
            sentinel = Path(tmp) / "started"
            env = admission_environment("a"*40) | {"GITHUB_RUN_ID": "99", "RUNNER_TEMP": tmp}
            response = subprocess.run(["python3", "-B", str(Path(__file__).with_name("hosted_step.py")),
                                       "PREFLIGHT_HANDOFF", "/usr/bin/touch", str(sentinel)],
                                      env=os.environ | env, capture_output=True)
            self.assertEqual(response.returncode, 1)
            self.assertFalse(sentinel.exists())
            self.assertFalse(proof.exists())
