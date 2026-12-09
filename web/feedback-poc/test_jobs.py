"""B01–B12 local controls. Hosted runner checks remain separately pending."""

from pathlib import Path
import os
import subprocess
import sys
import tempfile
import time
import unittest
from zipfile import ZipFile, ZipInfo

from contract import AUTHORIZED_BASE, Rejected
from git_adapter import FIXTURE, REF, LocalGitTree
from handoff import digest, identity, read_artifact, seal, unseal
from integration import Proposal
from job import AUTH, EDIT

HERE = Path(__file__).resolve().parent
BASE = "0a5995e33539dbcd516e4f834dd5a7ade958e713"
PRESERVATION_BASE = "ce224f279dd061d4d8a4845eb761181ddeb1cadc"


class JobsTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.identity = identity("22", "1", "a" * 40, BASE)

    def archive(self, name, raw, member="manifest.json", mode=0o100644):
        path = self.root / name
        path.mkdir()
        archive = path / "raw.zip"
        entry = ZipInfo(member)
        entry.create_system = 3
        entry.external_attr = mode << 16
        with ZipFile(archive, "w") as bundle:
            bundle.writestr(entry, raw)
        key = {"INBOUND": str(path), "ARTIFACT_ID": "1",
               "ARCHIVE_DIGEST": digest(archive.read_bytes()), "MANIFEST_DIGEST": digest(raw)}
        return key

    def stage(self, stage, scope=None, succeed=True, **inputs):
        root = self.root / stage
        root.mkdir()
        out = root / "manifest.json"
        outputs = root / "outputs"
        env = dict(os.environ, POC_RUN="22", POC_ATTEMPT="1", POC_CONTROL="a" * 40,
                   POC_CANDIDATE=BASE, POC_EPOCH=str(int(time.time())), GIT_FIXTURE=str(root / "git"),
                   OUTBOUND=str(out), GITHUB_OUTPUT=str(outputs), POC_CASE="correction",
                   PYTHONDONTWRITEBYTECODE="1")
        env.update(inputs)
        result = subprocess.run([sys.executable, str(HERE / "job.py"), stage], env=env,
                                text=True, capture_output=True)
        self.assertEqual(result.returncode == 0, succeed, result.stderr)
        if succeed:
            self.assertIn(f"{stage} PASS", result.stdout)
            self.assertIn(f"manifest_digest={digest(out.read_bytes())}", outputs.read_text())
            if scope:
                self.assertIn(scope, outputs.read_text())
            return out.read_bytes()

    def test_B01(self):
        validation = self.archive("v", self.stage("validate", "intervention=yes"))
        proposal = self.archive("p", self.stage("correct", **validation))
        trusted = {f"VALIDATION_{key}": value for key, value in validation.items()}
        integration = self.archive("i", self.stage("integrate", **proposal, **trusted))
        result = self.stage("revalidate", **integration)
        proof = unseal(result, self.identity, "revalidate", digest(result))
        self.assertEqual(proof["journal"][-1]["state"], "REVISIÓN HUMANA")

    def test_B02(self):
        raw = seal(self.identity, "validate", {})
        with self.assertRaisesRegex(Rejected, "handoff-digest"):
            unseal(raw, self.identity, "validate", "0" * 64)
        with self.assertRaisesRegex(Rejected, "manifest-origin"):
            unseal(raw, self.identity | {"candidate": "b" * 40}, "validate", digest(raw))
        key = self.archive("fixture", raw)
        with self.assertRaisesRegex(Rejected, "archive-digest"):
            read_artifact(key["INBOUND"], "1", "0" * 64)

    def test_B03(self):
        raw = seal(self.identity, "validate", {})
        with self.assertRaisesRegex(Rejected, "artifact-directory"):
            read_artifact(self.root / "absent", "1", "a" * 64)
        with self.assertRaisesRegex(Rejected, "manifest-origin"):
            unseal(raw, self.identity | {"run": "23"}, "validate", digest(raw))
        with self.assertRaisesRegex(Rejected, "manifest-origin"):
            unseal(raw, self.identity, "correct", digest(raw))

    def test_B04(self):
        script = HERE / "macos-sandbox.sh"
        subprocess.run(["bash", "-n", script], check=True)
        if sys.platform != "darwin":
            result = subprocess.run(["bash", script], capture_output=True)
            self.assertNotEqual(result.returncode, 0)
        # macOS UID, credential, network and escalation probes require the hosted runner.

    def test_B05(self):
        for index, (member, mode) in enumerate((("../manifest.json", 0o100644),
                                                ("manifest.json", 0o120777),
                                                ("manifest.json", 0o100755))):
            key = self.archive(str(index), b"payload", member, mode)
            with self.assertRaisesRegex(Rejected, "archive-entry"):
                read_artifact(key["INBOUND"], "1", key["ARCHIVE_DIGEST"])

    def test_B06(self):
        tree = LocalGitTree(self.root / "git")
        for path in ("web/tests/e2e/home.spec.ts", "../manifest.json", FIXTURE.upper()):
            with self.assertRaisesRegex(Rejected, "protected-path"):
                tree.integrate(AUTHORIZED_BASE, Proposal("d", ((path, "fixed\n"),), ("c",), "j"), AUTH)
        with self.assertRaisesRegex(Rejected, "patch-scope"):
            tree.integrate(AUTHORIZED_BASE,
                           Proposal("d", ((FIXTURE.replace("defect", "other"), "fixed\n"),), ("c",), "j"),
                           AUTH)
        self.assertEqual(tree.sha, AUTHORIZED_BASE)

    def test_B07(self):
        tree = LocalGitTree(self.root / "git")
        commit = tree.integrate(AUTHORIZED_BASE, Proposal("d", EDIT, ("c",), "j"), AUTH)
        self.assertEqual(tree.git("rev-parse", f"{commit}^"), tree.initial)
        self.assertEqual(tree.git("diff-tree", "--no-commit-id", "--name-only", "-r", commit), FIXTURE)
        self.assertEqual(tree.git("show", f"{commit}:{FIXTURE}"), "fixed")

    def test_B08(self):
        tree = LocalGitTree(self.root / "git")
        original = tree.git

        def concurrent(*args, **kwargs):
            if args == ("update-ref", "--stdin"):
                intermediate = tree.commit("broken-b\n", tree.initial)
                original("update-ref", REF, intermediate, tree.initial)
            return original(*args, **kwargs)

        tree.git = concurrent
        with self.assertRaises(subprocess.CalledProcessError):
            tree.integrate(AUTHORIZED_BASE, Proposal("d", EDIT, ("c",), "j"), AUTH)
        self.assertEqual(original("show", f"{REF}:{FIXTURE}"), "broken-b")
        self.assertEqual(original("for-each-ref", "refs/tgcv-feedback"), "")

    def test_B09(self):
        tree = LocalGitTree(self.root / "git")
        proposal = Proposal("d", EDIT, ("c",), "j")
        commit = tree.integrate(AUTHORIZED_BASE, proposal, AUTH)
        with self.assertRaisesRegex(Rejected, "duplicate-proposal"):
            tree.integrate(AUTHORIZED_BASE, proposal, AUTH)
        self.assertEqual(tree.sha, commit)

    def test_B10(self):
        self.stage("validate", succeed=False, POC_EPOCH=str(int(time.time()) - 901))
        self.assertFalse((self.root / "validate/manifest.json").exists())

    def test_B11(self):
        raw = self.stage("validate", "intervention=no", POC_CASE="initial-pass")
        proof = unseal(raw, self.identity, "validate", digest(raw))
        self.assertEqual(proof["journal"][-1]["state"], "REVISIÓN HUMANA")
        template = (HERE / "templates/feedback.yml").read_text()
        self.assertIn("needs.validate.outputs.intervention == 'yes'", template)

    def test_B12(self):
        import test_feedback
        result = unittest.defaultTestLoader.loadTestsFromModule(test_feedback).run(unittest.TestResult())
        self.assertEqual(result.testsRun, 15)
        self.assertTrue(result.wasSuccessful(), (result.errors, result.failures))
        subprocess.run(["git", "diff", "--exit-code", PRESERVATION_BASE, "--", ".github", "web/src",
                        "web/tests", "web/playwright.config.ts", "web/package-lock.json"],
                       cwd=HERE.parents[1], check=True)
