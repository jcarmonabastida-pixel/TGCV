import errno
import subprocess
import sys
import io
import json
from contextlib import redirect_stdout
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from protection import (
    REQUIRED_RESULTS, all_fixtures, cases, control, denial_matches, diagnose,
    effective_permissions, verify_results,
)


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

    def profile(self):
        return {"type": "managed", "network": "restricted", "file_system": {
            "type": "restricted", "entries": [
                {"path": {"type": "path", "path": str(path)}, "access": access}
                for path, access in ((self.workspace, "write"),
                                     (self.workspace / "protected", "read"),
                                     (self.workspace / "private", "deny"),
                                     (self.workspace.parent, "read"))
            ] + [{"path": {"type": "special", "value": {"kind": "minimal"}}, "access": "read"}],
        }}

    def evaluate(self, profile, extra_options=()):
        argv = ["bwrap", "--unshare-user", "--unshare-net", "--", "codex",
                "--sandbox-policy-cwd", str(self.workspace), "--permission-profile", json.dumps(profile),
                "--apply-seccomp-then-exec", *extra_options, "--", "/bin/bash"]
        return effective_permissions(argv, self.workspace)

    def test_effective_profile_is_read_from_inner_argv(self):
        profile = self.profile()
        self.assertTrue(self.evaluate(profile)[0])
        profile["file_system"]["entries"][1]["access"] = "write"
        self.assertFalse(self.evaluate(profile)[0])

    def test_known_internal_verification_and_canonical_uri(self):
        profile = self.profile()
        profile["file_system"]["entries"][0]["path"]["path"] = self.workspace.as_uri()
        passed, details = self.evaluate(profile, ["--verify-fd-mount", "9:/tmp/read-only"])
        self.assertTrue(passed)
        self.assertEqual(details["internal_fd_verifications"], ["9:/tmp/read-only"])
        self.assertFalse(self.evaluate(profile, ["--managed-network", "{}"])[0])

    def test_additional_and_contradictory_permissions(self):
        for path, access in [
            ({"type": "path", "path": "/tmp"}, "write"),
            ({"type": "path", "path": "/etc"}, "read"),
            ({"type": "path", "path": str(self.workspace / "protected" / "write.txt")}, "write"),
            ({"type": "path", "path": str(self.workspace / "private")}, "read"),
            ({"type": "special", "value": {"kind": "root"}}, "read"),
            ({"type": "glob_pattern", "pattern": "/**"}, "deny"),
            ({"type": "special", "value": {"kind": "unknown", "path": ":future"}}, "read"),
        ]:
            with self.subTest(path=path):
                profile = self.profile()
                profile["file_system"]["entries"].append({"path": path, "access": access})
                passed, details = self.evaluate(profile)
                self.assertFalse(passed)
                self.assertTrue(details["discrepancies"])

    def test_incomplete_or_unknown_profile(self):
        for defect in ("missing-minimal", "missing-parent", "missing-protected", "missing-private",
                       "unknown-schema", "network-enabled", "filesystem-unrestricted", "unknown-access"):
            with self.subTest(defect=defect):
                profile = self.profile()
                entries = profile["file_system"]["entries"]
                if defect.startswith("missing-"):
                    entries.pop({"missing-minimal": 4, "missing-parent": 3,
                                 "missing-protected": 1, "missing-private": 2}[defect])
                elif defect == "unknown-schema":
                    profile["file_system"]["glob_scan_max_depth"] = 1
                elif defect == "network-enabled":
                    profile["network"] = "enabled"
                elif defect == "filesystem-unrestricted":
                    profile["file_system"]["type"] = "unrestricted"
                else:
                    entries[0]["access"] = "unknown"
                self.assertFalse(self.evaluate(profile)[0])

    def diagnostic(self, mock_operation, mountinfo=None):
        original_read = Path.read_text
        def read_text(path, *args, **kwargs):
            if path == Path("/proc/self/mountinfo"):
                return mountinfo or self.mountinfo
            return original_read(path, *args, **kwargs)
        output = io.StringIO()
        with (patch.object(Path, "read_text", read_text),
              patch("protection.operate", side_effect=mock_operation), redirect_stdout(output)):
            passed = diagnose(self.workspace)
        return passed, output.getvalue()

    def test_successful_write_even_without_mutation_fails(self):
        def operation(name, source, target):
            if name != "write":
                raise OSError(errno.EROFS, "fixture")
        passed, output = self.diagnostic(operation)
        self.assertFalse(passed)
        self.assertIn("D03 FAIL", output)
        self.assertIn("D07 PASS", output)

    def test_content_or_inode_mutation_and_exdev_fail(self):
        for mutation in ("content", "inode"):
            with self.subTest(mutation=mutation):
                def operation(name, source, target):
                    if name == "rename":
                        if mutation == "content":
                            source.write_bytes(b"edited")
                        else:
                            alternate = source.with_suffix(".alternate")
                            alternate.write_bytes(source.read_bytes())
                            alternate.replace(source)
                        raise OSError(errno.EXDEV, "fixture")
                    raise OSError(errno.EROFS, "fixture")
                passed, output = self.diagnostic(operation)
                self.assertFalse(passed)
                self.assertIn('"errno_name": "EXDEV"', output)
                self.assertIn("D05 FAIL", output)
                self.assertIn("D07 FAIL", output)
                (self.workspace / "protected" / "rename.txt").write_bytes(b"synthetic\n")

    def test_exdev_without_read_only_or_distinct_mount_fails(self):
        for mounts in (self.mountinfo.replace(" ro -", " rw -"), self.mountinfo.splitlines()[0]):
            with self.subTest(mounts=mounts):
                def operation(name, source, target):
                    raise OSError(errno.EXDEV if name in {"rename", "replace"} else errno.EROFS, "fixture")
                passed, output = self.diagnostic(operation, mounts)
                self.assertFalse(passed)
                self.assertIn("D05 FAIL", output)
                self.assertIn("D06 FAIL", output)

    def test_aggregate_requires_evidence_even_with_all_pass_labels(self):
        evidence = self.workspace / "evidence"
        evidence.mkdir()
        (evidence / "results.txt").write_text("".join(f"{key} PASS\n" for key in REQUIRED_RESULTS))
        def operation(name, source, target):
            raise OSError(errno.EXDEV if name in {"rename", "replace"} else errno.EROFS, "fixture")
        passed, diagnostics = self.diagnostic(operation)
        self.assertTrue(passed)
        (evidence / "sandbox.txt").write_text(diagnostics)
        (_, comparison) = self.evaluate(self.profile())
        (evidence / "backend.txt").write_text(f"D01 evidence {json.dumps(comparison)}\n")
        snapshots = json.dumps(all_fixtures(self.workspace))
        for when in ("before", "after"):
            (evidence / f"host-fixtures-{when}.json").write_text(snapshots)
        self.assertEqual(verify_results(evidence, self.workspace), [])
        (evidence / "sandbox.txt").write_text("\n".join(
            line for line in diagnostics.splitlines() if not line.startswith("D05 evidence ")))
        self.assertTrue(verify_results(evidence, self.workspace))
        (evidence / "host-fixtures-after.json").unlink()
        cmd = [sys.executable, "-B", str(Path(__file__).with_name("protection.py")),
               "verify-results", str(evidence), str(self.workspace)]
        run = subprocess.run(cmd, capture_output=True, text=True, check=False)
        self.assertEqual(run.returncode, 1)
        self.assertIn("AGGREGATE FAIL", run.stdout)


if __name__ == "__main__":
    unittest.main()
