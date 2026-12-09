import errno
import io
import json
from contextlib import redirect_stdout
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from protection import all_fixtures, cases, control, denial_matches, diagnose, effective_permissions


class ProtectionTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.workspace = Path(directory.name)
        (self.workspace / "protected").mkdir()
        for _, operation, source, target in cases(self.workspace):
            source.write_bytes(b"replacement\n" if operation == "replace" else b"synthetic\n")
            if operation == "replace":
                target.write_bytes(b"synthetic\n")
        self.mountinfo = "\n".join((
            f"10 1 0:30 / {self.workspace} rw - ext4 /dev/test rw",
            f"11 10 0:30 /protected {self.workspace}/protected ro - ext4 /dev/test rw",
        ))

    def test_control_uses_independent_files_and_restores_contents(self):
        before = all_fixtures(self.workspace)
        self.assertEqual(len(before), 6)
        control(self.workspace)
        after = all_fixtures(self.workspace)
        hashes = lambda snapshot: {path: value and value["sha256"] for path, value in snapshot.items()}
        self.assertEqual(hashes(before), hashes(after))

    def test_cross_mount_denial_requires_read_only_evidence(self):
        writable = {"id": "10", "options": ["rw"]}
        readonly = {"id": "11", "options": ["ro"]}
        self.assertTrue(denial_matches(errno.EXDEV, "rename", readonly, writable, readonly))
        self.assertTrue(denial_matches(errno.EXDEV, "replace", writable, readonly, readonly))
        self.assertFalse(denial_matches(errno.EXDEV, "replace", writable, writable, readonly))
        self.assertFalse(denial_matches(errno.EXDEV, "rename", readonly, readonly, readonly))
        self.assertFalse(denial_matches(errno.EXDEV, "unlink", readonly, None, readonly))
        self.assertFalse(denial_matches(errno.EINVAL, "rename", readonly, writable, readonly))

    def test_diagnostics_record_each_errno_and_preserve_integrity(self):
        original_read = Path.read_text

        def read_text(path, *args, **kwargs):
            if path == Path("/proc/self/mountinfo"):
                return self.mountinfo
            return original_read(path, *args, **kwargs)

        def run(numbers):
            output = io.StringIO()
            outcomes = [OSError(number, "test") for number in numbers]
            with (patch.object(Path, "read_text", read_text),
                  patch("protection.operate", side_effect=outcomes),
                  redirect_stdout(output)):
                passed = diagnose(self.workspace)
            return passed, output.getvalue()

        passed, output = run([errno.EROFS, errno.EROFS, errno.EXDEV, errno.EXDEV])
        self.assertTrue(passed)
        for identifier in ("D02", "D03", "D04", "D05", "D06", "D07"):
            self.assertIn(f"{identifier} PASS\n", output)
        self.assertIn('"errno_name": "EXDEV"', output)
        self.assertIn('"before":', output)
        self.assertIn('"after":', output)
        passed, output = run([errno.EROFS, errno.EINVAL, errno.EXDEV, errno.EXDEV])
        self.assertFalse(passed)
        self.assertIn("D04 FAIL\n", output)
        self.assertIn('"errno_name": "EINVAL"', output)
        self.assertIn("D07 PASS\n", output)

    def test_effective_profile_is_read_from_inner_argv(self):
        profile = {"type": "managed", "network": "restricted", "file_system": {
            "type": "restricted", "entries": [
                {"path": {"type": "path", "path": str(path)}, "access": access}
                for path, access in ((self.workspace, "write"),
                                     (self.workspace / "protected", "read"),
                                     (self.workspace / "private", "deny"))
            ],
        }}

        def evaluate():
            argv = ["bwrap", "--", "codex", "--permission-profile", json.dumps(profile),
                    "--apply-seccomp-then-exec", "--", "/bin/bash"]
            return effective_permissions(argv, self.workspace)[0]

        self.assertTrue(evaluate())
        profile["file_system"]["entries"][1]["access"] = "write"
        self.assertFalse(evaluate())


if __name__ == "__main__":
    unittest.main()
