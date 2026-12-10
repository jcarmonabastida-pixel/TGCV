"""Local R02 contract checks. Process labels and privileged commands are doubles."""

from contextlib import ExitStack, contextmanager
import errno
import hashlib
import os
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import Mock, patch

import b_sandbox
from contract import Rejected
from job import integrate, propose, verify_isolation
from linux import b_observe
from linux.b_policy import policy


class AppArmorEvidenceTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        root = Path(directory.name)
        self.launcher = root / "launcher"
        self.child = root / "child"
        for process, label in ((self.launcher, "bwrap (enforce)"),
                               (self.child, "bwrap//&unpriv_bwrap (enforce)")):
            attr = process / "attr/apparmor"
            attr.mkdir(parents=True)
            (attr / "current").write_text(label + "\n")
        profile = root / "bwrap-userns-restrict"
        profile.write_bytes(b"synthetic distribution policy")
        self.profile_hash = hashlib.sha256(profile.read_bytes()).hexdigest()
        self.loaded = root / "profiles"
        self.loaded.write_text("unrelated (enforce)\nunpriv_bwrap (enforce)\nbwrap (enforce)\n")
        context = ExitStack()
        self.addCleanup(context.close)
        for key, value in (("PROFILE", profile), ("PROFILE_SHA256", self.profile_hash),
                           ("LOADED_PROFILES", self.loaded)):
            context.enter_context(patch.object(b_observe, key, value))

    def observe(self):
        return b_observe.observe_apparmor(self.launcher, self.child)

    def test_exact_observed_labels_and_policy(self):
        self.assertEqual(self.observe(), {
            "launcherProfile": "bwrap (enforce)",
            "profile": "bwrap//&unpriv_bwrap (enforce)",
            "loadedProfiles": ["bwrap (enforce)", "unpriv_bwrap (enforce)"],
            "profileSha256": self.profile_hash,
        })

    def test_child_rejects_unstacked_unconfined_and_mixed(self):
        attr = self.child / "attr/apparmor/current"
        for label in ("bwrap (enforce)", "unpriv_bwrap (enforce)", "bwrap (unconfined)",
                      "bwrap//&unpriv_bwrap (mixed)", "bwrap//&unpriv_bwrap (complain)",
                      "other//&bwrap//&unpriv_bwrap (enforce)", ""):
            with self.subTest(label=label):
                attr.write_text(label)
                with self.assertRaisesRegex(AssertionError, "child-profile-mode"):
                    self.observe()
        attr.unlink()
        with self.assertRaises(FileNotFoundError):
            self.observe()

    def test_wrong_launcher_label(self):
        (self.launcher / "attr/apparmor/current").write_text("bwrap (complain)")
        with self.assertRaisesRegex(AssertionError, "launcher-profile-mode"):
            self.observe()

    def test_wrong_loaded_profile_mode(self):
        self.loaded.write_text("bwrap (enforce)\nunpriv_bwrap (complain)\n")
        with self.assertRaisesRegex(AssertionError, "profile-loaded"):
            self.observe()

    def test_wrong_policy_and_local_override(self):
        profile = b_observe.PROFILE
        (profile.parent / "local").mkdir()
        (profile.parent / "local/unpriv_bwrap").symlink_to("missing")
        with self.assertRaisesRegex(AssertionError, "profile-local-override"):
            self.observe()
        profile.write_bytes(b"different policy")
        with self.assertRaisesRegex(AssertionError, "profile-digest"):
            self.observe()

    def evidence(self):
        hash_value = "0" * 64
        zeros = dict.fromkeys(("D03", "D04", "D05", "D06"), 0)
        return self.observe() | dict.fromkeys((
            "networkNamespaceIsolated", "protectedResourcesAbsent", "hostNetworkPositiveControl",
            "hostListenerUnreached", "protectedCanaryUnchanged", "processIdentityVerified",
            "fixtureSnapshotsUnchanged", "observedProcessExited"), True) | {
            "distributionExecutable": "/usr/bin/bwrap", "distributionSha256": hash_value,
            "environmentKeys": ["LC_ALL", "PATH", "PWD"], "protectedCanarySha256": hash_value,
            "protectedFileDigests": dict.fromkeys(("HEAD", "test_feedback.py", "protection.py"), hash_value),
            "seccompMode": 2, "seccompPolicySha256": hashlib.sha256(policy()).hexdigest(),
            "appArmorGlobalPolicy": "1", "inheritedDescriptors": [0, 1, 2],
            "fixtureSnapshot": dict.fromkeys(("protected", "modify", "delete", "rename",
                                              "source", "replace", "renamed")),
            "hostSocketControls": {"ipv4": 0, "ipv6": 0}, "hostMutationControls": zeros,
            "readOnlyMounts": ["/", "/protected"],
            "process": {"pid": 42, "startTicks": 1, "seccompFilters": 2, "launcherSeccompFilters": 1},
            "confinedControls": {"mutations": dict.fromkeys(zeros, errno.EROFS),
                                 "sockets": {"ipv4": errno.EPERM, "ipv6": errno.EPERM},
                                 "listener": errno.EPERM},
        }

    def test_integrator_consumes_observation(self):
        with patch("job.PROFILE_SHA256", self.profile_hash):
            verify_isolation(self.evidence())

    def test_hosted_integration_rejects_missing_or_contradictory_evidence(self):
        original = self.evidence()
        changes = {
            "profile": "bwrap (enforce)", "launcherProfile": "bwrap (unconfined)",
            "loadedProfiles": ["bwrap (enforce)", "unpriv_bwrap (complain)"],
            "profileSha256": "0" * 64, "appArmorGlobalPolicy": "0",
            "processIdentityVerified": False, "seccompMode": 0,
            "environmentKeys": ["LC_ALL", "PATH"],
            "process": original["process"] | {"seccompFilters": 1},
        }
        for key, wrong in changes.items():
            for value in (wrong, None):
                with self.subTest(key=key, value=value):
                    proof = original | {key: value}
                    if value is None:
                        del proof[key]
                    validation = {}
                    origin = {"id": "1"}
                    correction = {"proposal": {}, "validation": validation,
                                  "validationOrigin": origin, "iteration": 1, "isolation": proof}
                    with patch("job.PROFILE_SHA256", self.profile_hash), patch("job.inbound",
                        side_effect=[(correction, {"id": "2"}, b""), (validation, origin, b"")]), \
                        patch("job.fixture") as fixture:
                        with self.assertRaisesRegex(Rejected, "j02-(isolation|process)-proof"):
                            integrate({"runUrl": "synthetic-hosted"})
                        fixture.assert_not_called()


class ObserverDiagnosticsTests(unittest.TestCase):
    def observe_output(self, stdout=b"", stderr=b"", status=0, failure=None):
        @contextmanager
        def observer(*args, **kwargs):
            kwargs["stdout"].write(stdout)
            kwargs["stdout"].flush()
            kwargs["stderr"].write(stderr)
            kwargs["stderr"].flush()
            yield Mock(wait=Mock(return_value=status, side_effect=failure))

        with patch.object(b_sandbox, "managed_process", observer):
            return b_sandbox.observe(Mock(pid=42), "/canary", "/protected", 3, time.monotonic() + 1)

    def test_environment_includes_only_fixed_bubblewrap_values(self):
        clean = b"PATH=/usr/bin:/bin\0LC_ALL=C\0PWD=/\0"
        b_observe.verify_environment(clean)
        for raw in (
                clean.replace(b"PWD=/", b"PWD=/home/runner"),
                clean.replace(b"PWD=/\0", b""),
                clean + b"PWD=/\0",
                clean + b"TGCV_FAKE_CREDENTIAL=synthetic-only\0",
                clean.replace(b"LC_ALL=C", b"LC_ALL=other"),
                clean[:-1]):
            with self.subTest(raw=raw), self.assertRaisesRegex(AssertionError, "credential-environment"):
                b_observe.verify_environment(raw)

    def test_denial_and_allowlisted_assertion_preserve_cause(self):
        for diagnostic in ("policy-fd permission", "apparmor child-profile-mode"):
            with self.subTest(diagnostic=diagnostic):
                with self.assertRaisesRegex(Rejected, f"reason={diagnostic.replace(' ', '/')} rc=1"):
                    self.observe_output(stderr=f"j02-observation {diagnostic}\n".encode(), status=1)
        self.assertEqual(b_observe.failure_reason(PermissionError(errno.EACCES, "restricted")), "permission")

    def test_failure_logs_exclude_raw_output(self):
        private = b"/private/synthetic-marker"
        for stderr, status, reason in (
                (private, 1, "unknown-exit"),
                (b"j02-observation policy-fd " + private, 1, "unknown-exit"),
                (private * 1000, 1, "stderr-limit"),
                (private, -signal.SIGXFSZ, "signal"),
                (private, 124, "child-timeout"),
                (private, 127, "wrapper-failure")):
            with self.subTest(reason=reason):
                with self.assertRaisesRegex(Rejected, f"reason={reason} rc={status} "
                                            r"elapsed_ms=\d+ stdout_bytes=25 stderr_bytes=\d+") as result:
                    self.observe_output(stdout=private, stderr=stderr, status=status)
                self.assertNotIn(private.decode(), str(result.exception))

    def test_success_and_invalid_output(self):
        valid = b'{"seccompPolicySha256":"synthetic","process":{"pid":42,"startTicks":1}}'
        self.assertEqual(self.observe_output(stdout=valid)["process"]["pid"], 42)
        for stdout, stderr, reason in (
                (b"", b"", "empty-output"), (b"x" * 4097, b"", "stdout-limit"),
                (b"{", b"", "invalid-json"), (b"[]", b"", "invalid-proof"),
                (valid, b"warning", "unexpected-stderr")):
            with self.subTest(reason=reason), self.assertRaisesRegex(Rejected, f"reason={reason} rc=0"):
                self.observe_output(stdout=stdout, stderr=stderr)

    def test_budget_timeout_and_startup(self):
        with patch.object(b_sandbox, "managed_process") as start:
            with self.assertRaisesRegex(Rejected, "reason=budget"):
                b_sandbox.observe(Mock(pid=42), "/canary", "/protected", 3, time.monotonic() - 1)
            start.assert_not_called()
            start.side_effect = FileNotFoundError(errno.ENOENT, "/private/path")
            with self.assertRaisesRegex(Rejected, "reason=startup") as result:
                b_sandbox.observe(Mock(pid=42), "/canary", "/protected", 3, time.monotonic() + 1)
            self.assertNotIn("/private/path", str(result.exception))
        with self.assertRaisesRegex(Rejected, "reason=supervisor-timeout"):
            self.observe_output(failure=subprocess.TimeoutExpired("observer", 1))

    def test_managed_process_reaped_on_timeout(self):
        with self.assertRaises(subprocess.TimeoutExpired):
            with b_sandbox.managed_process([sys.executable, "-c", "import time; time.sleep(30)"],
                                           stdin=subprocess.DEVNULL) as process:
                process.wait(timeout=0.01)
        self.assertIn(process.returncode, (-signal.SIGTERM, -signal.SIGKILL))

    def test_observation_failure_stops_proposal_and_handoff(self):
        with patch("job.inbound", return_value=({"report": {"observed": "broken-a"}}, {}, b"")), \
                patch("job.WorkflowValidation") as validation, patch("job.outbound") as outbound, \
                patch("job.SimulatedAgent") as agent, patch("job.correct_fixture") as correct:
            validation.return_value.classify.return_value = "FAIL"
            correct.side_effect = Rejected("j02-external-observation reason=policy-fd/permission")
            with self.assertRaisesRegex(Rejected, "policy-fd/permission"):
                propose({})
            agent.assert_not_called()
            outbound.assert_not_called()


class ProvisioningBudgetTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        here = Path(__file__).resolve().parent
        blocks = []
        for path in (here / "templates/feedback.yml",
                     here.parents[1] / ".github/workflows/tgcv-web-feedback-linux-002.yml"):
            setup = path.read_text().split("name: Prepare the LINUX-002 distribution profile\n")[1]
            body = setup.split("        run: |\n", 1)[1].split("      - name:", 1)[0]
            blocks.append("\n".join(line[10:] for line in body.splitlines()) + "\n")
        if blocks[0] != blocks[1] or b_observe.PROFILE_SHA256 not in blocks[0]:
            raise AssertionError("workflow/template/policy mismatch")
        cls.setup = blocks[0]

    def run_setup(self, prefix, **environment):
        return subprocess.run(["bash", "-c", prefix + self.setup], check=False,
                              capture_output=True, text=True, timeout=5,
                              env=os.environ | {"LC_ALL": "C"} | environment)

    def test_success_and_failure_stop_at_each_step(self):
        double = r'''
cat() {
  case "$1" in
    */enabled) echo Y ;;
    *) echo "${RESTRICTION:-1}" ;;
  esac
}
sudo() {
  local previous=
  for arg in "$@"; do
    if [[ -n "${FAIL_MATCH:-}" && "$previous $arg" == *"$FAIL_MATCH"* ]]; then
      return "${FAIL_CODE:-73}"
    fi
    previous="$arg"
  done
  return 0
}
'''
        deadline = str(time.monotonic() + 180)
        result = self.run_setup(double, TGCV_J02_DEADLINE=deadline)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("step=global-after rc=0", result.stdout)
        for match, step in (("apt-get", "apt-update"), ("install -y", "apt-install"),
                            ("dpkg-query", "package-owner"), ("sha256sum", "profile-source"),
                            ("bash -ec", "no-local-overrides"), ("install -m", "profile-install"),
                            ("apparmor_parser", "profile-load"), ("bwrap (enforce)", "launcher-loaded"),
                            ("unpriv_bwrap (enforce)", "child-loaded")):
            with self.subTest(step=step):
                result = self.run_setup(double, TGCV_J02_DEADLINE=deadline, FAIL_MATCH=match)
                self.assertEqual(result.returncode, 73, result.stderr)
                self.assertIn(f"step={step} rc=73 elapsed_s=", result.stdout.splitlines()[-1])
        result = self.run_setup(double, TGCV_J02_DEADLINE=deadline, RESTRICTION="0")
        self.assertEqual(result.returncode, 1)
        self.assertIn("step=global-before rc=1", result.stdout)

    def test_deadline_and_timeout_returns(self):
        double = 'cat() { case "$1" in */enabled) echo Y ;; *) echo 1 ;; esac; }\n'
        result = self.run_setup(double + "sudo() { exit 99; }\n", TGCV_J02_DEADLINE="0")
        self.assertEqual(result.returncode, 124)
        self.assertIn("step=apt-update rc=124", result.stdout)
        result = self.run_setup(double + "sudo() { exit 99; }\n", TGCV_J02_DEADLINE="nan")
        self.assertEqual(result.returncode, 125)
        self.assertIn("step=apt-update rc=125", result.stdout)
        result = subprocess.run(["timeout", "--kill-after=1s", "0.05s", "sleep", "2"], check=False)
        self.assertEqual(result.returncode, 124)


if __name__ == "__main__":
    unittest.main()
