"""Independent B.2.7-A controls. These tests never launch the corrector."""

import errno
import hashlib
import json
import os
from pathlib import Path
import selectors
import signal
import struct
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import patch
import zlib

from b_bundle import MAX_EXPANDED_BYTES, export_bundle, import_bundle, object_ids, preflight_pack
from b_sandbox import managed_process, remaining, sealed_policy, verify_controls
from contract import AUTHORIZED_BASE, Rejected
from git_adapter import GIT_OUTPUT_LIMIT, LocalGitTree, REF
from handoff import digest
from integration import Proposal
from job import AUTH, EDIT
from linux.b_policy import policy
from linux.b_probe import fixtures, mutation_controls, snapshot


class ConfinementGuards(unittest.TestCase):
    def test_sealed_policy_has_exact_bytes_and_cannot_be_changed(self):
        with sealed_policy() as (fd, fingerprint):
            self.assertEqual(os.pread(fd, 4096, 0), policy())
            self.assertEqual(fingerprint, digest(policy()))
            with self.assertRaises(PermissionError):
                os.pwrite(fd, b"x", 0)

    def test_specific_filter_denies_both_families_in_innocuous_process(self):
        # Load the exact BPF in a standalone socket-only process. This tests the
        # filter independently of Bubblewrap/AppArmor, without claiming J02.
        code = """
import ctypes as c
import json
from linux.b_policy import policy
from linux.b_probe import socket_controls
class Filter(c.Structure):
    _fields_ = [('length', c.c_ushort), ('instructions', c.c_void_p)]
libc = c.CDLL(None, use_errno=True)
print(json.dumps(socket_controls()), flush=True)
data = policy()
instructions = c.create_string_buffer(data)
program = Filter(len(data) // 8, c.addressof(instructions))
assert libc.prctl(38, 1, 0, 0, 0) == 0, c.get_errno()
assert libc.prctl(22, 2, c.byref(program), 0, 0) == 0, c.get_errno()
print(json.dumps(socket_controls()))
"""
        run = subprocess.run([sys.executable, "-c", code], cwd=Path(__file__).parent,
                             check=True, capture_output=True, timeout=5)
        before, after = map(json.loads, run.stdout.splitlines())
        self.assertEqual(before, {"ipv4": 0, "ipv6": 0})
        self.assertEqual(after, {"ipv4": errno.EPERM, "ipv6": errno.EPERM})

    def test_mutation_fixture_positive_and_metadata_snapshot(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "protected"
            fixtures(root)
            before = snapshot(root)
            self.assertEqual(mutation_controls(root), dict.fromkeys(("D03", "D04", "D05", "D06"), 0))
            after = snapshot(root)
            self.assertNotEqual(before["modify"], after["modify"])
            self.assertIsNone(after["delete"])
            self.assertEqual(before["rename"][1], after["renamed"][1])
            self.assertEqual(before["source"][-1], after["replace"][-1])
            self.assertIsNone(after["source"])

    def test_successful_mutation_or_socket_invalidates_evidence(self):
        evidence = {"mutations": dict.fromkeys(("D03", "D04", "D05", "D06"), errno.EROFS),
                    "sockets": {"ipv4": errno.EPERM, "ipv6": errno.EPERM}, "listener": errno.EPERM}
        verify_controls(evidence)
        for key in evidence["mutations"]:
            with self.assertRaisesRegex(Rejected, "j02-mutation-control"):
                verify_controls(evidence | {"mutations": evidence["mutations"] | {key: 0}})
        with self.assertRaisesRegex(Rejected, "j02-socket-control"):
            verify_controls(evidence | {"listener": errno.ECONNREFUSED})

    def test_expired_deadline_rejects_before_launch(self):
        with self.assertRaisesRegex(Rejected, "j02-process-timeout"):
            remaining(time.monotonic() - 0.1, 5)
        self.assertLessEqual(remaining(time.monotonic() + 100, 8), 8)

    def test_supervisor_sigkill_terminates_innocuous_child(self):
        run = """
from b_sandbox import child_lifetime
import os
import subprocess
import sys
parent = os.getpid()
child = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)"],
                         preexec_fn=lambda: child_lifetime(parent))
print(child.pid, flush=True)
child.wait()
"""
        with subprocess.Popen([sys.executable, "-c", run], cwd=Path(__file__).parent,
                              stdout=subprocess.PIPE, start_new_session=True) as outer:
            with selectors.DefaultSelector() as selector:
                selector.register(outer.stdout, selectors.EVENT_READ)
                self.assertTrue(selector.select(2), "child did not start")
            child = int(outer.stdout.readline())
            try:
                outer.kill()
                outer.wait(timeout=2)
                stat = Path(f"/proc/{child}/stat")
                for _ in range(100):
                    if not stat.exists() or stat.read_text().rsplit(")", 1)[1].split()[0] in ("Z", "X"):
                        break
                    time.sleep(0.01)
                else:
                    self.fail("child survived its supervisor")
            finally:
                try:
                    os.killpg(outer.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass


    def test_group_cleanup_escalates_when_child_ignores_term(self):
        code = ("import signal,time; signal.signal(signal.SIGTERM, signal.SIG_IGN); "
                "print('ready', flush=True); time.sleep(60)")
        with managed_process([sys.executable, "-c", code], stdout=subprocess.PIPE) as child:
            with selectors.DefaultSelector() as selector:
                selector.register(child.stdout, selectors.EVENT_READ)
                self.assertTrue(selector.select(2), "child did not start")
            self.assertEqual(child.stdout.readline(), b"ready\n")
        child.stdout.close()
        self.assertEqual(child.returncode, -signal.SIGKILL)


class GitGuards(unittest.TestCase):
    @staticmethod
    def pack(entry_type, data):
        size = len(data)
        first = (entry_type << 4) | (size & 15)
        size >>= 4
        header = bytearray([first])
        while size:
            header[-1] |= 128
            header.append(size & 127)
            size >>= 7
        ref = bytes(20) if entry_type == 7 else b""
        raw = b"PACK" + struct.pack(">II", 2, 1) + header + ref + zlib.compress(data)
        return raw + hashlib.sha1(raw).digest()

    def test_expanded_blob_limit_before_git(self):
        raw = self.pack(3, bytes(MAX_EXPANDED_BYTES + 1))
        self.assertLess(len(raw), 256 * 1024)
        with self.assertRaisesRegex(Rejected, "bundle-expanded-limit"):
            preflight_pack(raw, 1)

    def test_expanded_delta_limit_before_git(self):
        # Base size 0, result size 2 MiB + 1. Reject before applying the delta.
        raw = self.pack(7, bytes((0, 129, 128, 128, 1)))
        with self.assertRaisesRegex(Rejected, "bundle-expanded-limit"):
            preflight_pack(raw, 1)

    def test_git_output_limit(self):
        with tempfile.TemporaryDirectory() as temporary:
            git = LocalGitTree(Path(temporary) / "git")
            blob = git.git("hash-object", "-w", "--stdin", data="x" * (GIT_OUTPUT_LIMIT + 1))
            with self.assertRaisesRegex(Rejected, "git-output-limit"):
                git.git("cat-file", "blob", blob)

    def test_quarantine_cleanup_on_cas_failure_and_retry(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            sender = LocalGitTree(root / "sender")
            receiver = LocalGitTree(root / "receiver")
            candidate = sender.integrate(AUTHORIZED_BASE, Proposal("d", EDIT, ("c",), "j"), AUTH)
            path = root / "transfer"
            manifest = export_bundle(sender, path)
            before = object_ids(receiver)
            real_git = receiver.git

            def concurrent(*args, **kwargs):
                if args == ("update-ref", REF, candidate, receiver.initial):
                    other = receiver.commit("broken-b\n", receiver.initial)
                    real_git("update-ref", REF, other, receiver.initial)
                return real_git(*args, **kwargs)

            with patch.object(receiver, "git", concurrent):
                with self.assertRaisesRegex(Rejected, "bundle-pack-invalid"):
                    import_bundle(receiver, receiver.path / "bundle", path.read_bytes(), manifest)
            self.assertFalse(list(root.glob(".tgcv-quarantine-*")))
            self.assertFalse(list((receiver.path / "objects/pack").iterdir()))
            self.assertNotIn(candidate, object_ids(receiver) - before)
            competing = receiver.git("rev-parse", REF)
            self.assertNotEqual(competing, receiver.initial)
            receiver.git("update-ref", REF, receiver.initial, competing)
            self.assertEqual(import_bundle(receiver, receiver.path / "bundle", path.read_bytes(), manifest), candidate)
            self.assertEqual(receiver.git("rev-parse", REF), candidate)
            self.assertFalse(list(root.glob(".tgcv-quarantine-*")))
