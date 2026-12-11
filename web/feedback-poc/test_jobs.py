"""B01–B12 local controls. Hosted runner checks remain separately pending."""

from dataclasses import asdict
from pathlib import Path
import os
import subprocess
import sys
import tempfile
import time
import unittest
from zipfile import ZipFile, ZipInfo

from contract import AUTHORIZED_BASE, Rejected
from git_adapter import ENV, FIXTURE, REF, LocalGitTree
from handoff import digest, read_artifact, seal, unseal
from integration import Proposal
from job import AUTH, BUNDLE_NAME, EDIT, TECHNICAL_BASE, stage_identity

HERE = Path(__file__).resolve().parent
PRESERVATION_BASE = TECHNICAL_BASE
HISTORICAL_BASE = "7052a8cd66058cd047e8372d0019e4bd9d70b843"


class JobsTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.identity = stage_identity("22", "1", "a" * 40, TECHNICAL_BASE)

    def archive(self, name, raw, member="manifest.json", mode=0o100644,
                artifact_id="1", objects=None):
        path = self.root / name
        path.mkdir()
        archive = path / "raw.zip"
        entry = ZipInfo(member)
        entry.create_system = 3
        entry.external_attr = mode << 16
        with ZipFile(archive, "w") as bundle:
            bundle.writestr(entry, raw)
            if objects is not None:
                bundle.writestr(BUNDLE_NAME, objects)
        key = {"INBOUND": str(path), "ARTIFACT_ID": artifact_id,
               "ARCHIVE_DIGEST": digest(archive.read_bytes()), "MANIFEST_DIGEST": digest(raw)}
        return key

    def stage(self, stage, scope=None, rejection=None, **inputs):
        root = self.root / stage
        root.mkdir()
        out = root / "manifest.json"
        outputs = root / "outputs"
        env = dict(os.environ, POC_RUN="22", POC_ATTEMPT="1", POC_CONTROL="a" * 40,
                   POC_BASE=TECHNICAL_BASE, POC_EPOCH=str(int(time.time())), GIT_FIXTURE=str(root / "git"),
                   OUTBOUND=str(out), GITHUB_OUTPUT=str(outputs), POC_CASE="correction",
                   PYTHONDONTWRITEBYTECODE="1")
        env["GITHUB_ACTIONS"] = "false"
        env.update(inputs)
        result = subprocess.run([sys.executable, str(HERE / "job.py"), stage], env=env,
                                text=True, capture_output=True)
        self.assertEqual(result.returncode == 0, rejection is None, result.stderr)
        if rejection is not None:
            self.assertEqual(result.stderr.splitlines()[-1], f"PARADA: {rejection}")
            self.assertFalse(out.exists())
        else:
            self.assertIn(f"{stage} PASS", result.stdout)
            self.assertIn(f"manifest_digest={digest(out.read_bytes())}", outputs.read_text())
            if scope:
                self.assertIn(scope, outputs.read_text())
            return out.read_bytes()

    def integrated_artifact(self):
        raw = self.stage("validate", "intervention=yes")
        validation = self.archive("v", raw)
        validated = unseal(raw, self.identity, "validate", digest(raw))
        origin = {"id": validation["ARTIFACT_ID"], "archiveDigest": validation["ARCHIVE_DIGEST"],
                  "manifestDigest": validation["MANIFEST_DIGEST"]}
        # A local test vector for J03, independent of the unavailable hosted sandbox.
        proposal = asdict(Proposal("Defecto", EDIT, ("Fixture",), "Corrección determinista"))
        manifest = seal(self.identity, "correct", {"proposal": proposal, "iteration": 1,
                         "validation": validated, "validationOrigin": origin, "isolation": None})
        correction = self.archive("p", manifest, artifact_id="2")
        trusted = {f"VALIDATION_{key}": value for key, value in validation.items()}
        integration = self.stage("integrate", **correction, **trusted)
        objects = (self.root / "integrate" / BUNDLE_NAME).read_bytes()
        provenance = trusted | {f"CORRECTION_{key}": value for key, value in correction.items()}
        return integration, objects, provenance

    def test_B01(self):
        raw, objects, provenance = self.integrated_artifact()
        integration = self.archive("i", raw, artifact_id="3", objects=objects)
        result = self.stage("revalidate", **integration, **provenance)
        proof = unseal(result, self.identity, "revalidate", digest(result))
        self.assertEqual(proof["journal"][-1]["state"], "REVISIÓN HUMANA")
        self.assertEqual(proof["bundle"]["sha256"], digest(objects))
        self.assertEqual(proof["report"]["observed"], "fixed")

    def test_reject_modified_bundle(self):
        raw, objects, provenance = self.integrated_artifact()
        integration = self.archive("i", raw, artifact_id="3", objects=objects + b"bad")
        self.stage("revalidate", rejection="bundle-digest", **integration, **provenance)
        self.assertFalse((self.root / "revalidate/manifest.json").exists())

    def test_reject_missing_bundle(self):
        raw, _, provenance = self.integrated_artifact()
        integration = self.archive("i", raw, artifact_id="3")
        self.stage("revalidate", rejection="archive-members", **integration, **provenance)

    def test_reject_truncated_pack_with_matching_digest(self):
        raw, objects, provenance = self.integrated_artifact()
        state = unseal(raw, self.identity, "integrate", digest(raw))
        truncated = objects[:-9]
        state["bundle"].update(size=len(truncated), sha256=digest(truncated))
        altered = seal(self.identity, "integrate", state)
        integration = self.archive("i", altered, artifact_id="3", objects=truncated)
        self.stage("revalidate", rejection="bundle-pack-invalid", **integration, **provenance)

    def test_reject_foreign_bundle_ref(self):
        raw, objects, provenance = self.integrated_artifact()
        state = unseal(raw, self.identity, "integrate", digest(raw))
        foreign = objects.replace(b"refs/tgcv-transfer/candidate", b"refs/heads/foreign", 1)
        state["bundle"].update(size=len(foreign), sha256=digest(foreign))
        altered = seal(self.identity, "integrate", state)
        integration = self.archive("i", altered, artifact_id="3", objects=foreign)
        self.stage("revalidate", rejection="bundle-header", **integration, **provenance)

    def test_reject_bundle_with_extra_git_object(self):
        raw, objects, provenance = self.integrated_artifact()
        state = unseal(raw, self.identity, "integrate", digest(raw))
        repo = self.root / "integrate/git"
        foreign = subprocess.run(["git", "-C", str(repo), "hash-object", "-w", "--stdin"],
                                 input=b"unrelated synthetic blob", env=ENV,
                                 check=True, capture_output=True).stdout
        candidate = state["bundle"]["candidate"]
        parent = state["bundle"]["parent"]
        pack = subprocess.run(["git", "-C", str(repo), "pack-objects", "--stdout", "--revs"],
                              input=f"{candidate}\n^{parent}\n".encode() + foreign,
                              env=ENV, check=True, capture_output=True).stdout
        self.assertEqual(int.from_bytes(pack[8:12], "big"), 7)
        altered_bundle = objects.split(b"\n\n", 1)[0] + b"\n\n" + pack
        state["bundle"].update(size=len(altered_bundle), sha256=digest(altered_bundle))
        altered = seal(self.identity, "integrate", state)
        integration = self.archive("i", altered, artifact_id="3", objects=altered_bundle)
        self.stage("revalidate", rejection="bundle-foreign-objects", **integration, **provenance)

    def test_reject_stale_artifact_descriptor(self):
        raw, objects, provenance = self.integrated_artifact()
        integration = self.archive("i", raw, artifact_id="3", objects=objects)
        self.stage("revalidate", rejection="stale-origin", **integration,
                   **(provenance | {"CORRECTION_ARTIFACT_ID": "9"}))

    def test_reject_stale_journal(self):
        raw, objects, provenance = self.integrated_artifact()
        state = unseal(raw, self.identity, "integrate", digest(raw))
        state["journal"][-1]["sha"] = TECHNICAL_BASE
        altered = seal(self.identity, "integrate", state)
        integration = self.archive("i", altered, artifact_id="3", objects=objects)
        self.stage("revalidate", rejection="stale-journal", **integration, **provenance)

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

    def test_B04_launcher_syntax(self):
        subprocess.run(["bash", "-n", HERE / "linux/b_correct.sh"], check=True)

    def test_safe_stop_on_unsuitable_platform(self):
        os_release = Path("/etc/os-release").read_text()
        if 'ID=ubuntu' in os_release and 'VERSION_ID="24.04"' in os_release:
            self.skipTest("requires a platform outside the authorized Ubuntu runner")
        validation = self.archive("v", self.stage("validate", "intervention=yes"))
        self.stage("correct", rejection="j02-platform", **validation)

    def test_bundle_object_ceiling(self):
        from b_bundle import MAX_OBJECTS, inspect_header
        candidate, parent = "c" * 40, "a" * 40
        header = f"# v2 git bundle\n-{parent} base\n{candidate} refs/tgcv-transfer/candidate\n\n"
        pack = b"PACK" + bytes(4) + (MAX_OBJECTS + 1).to_bytes(4, "big") + bytes(20)
        with self.assertRaisesRegex(Rejected, "^bundle-object-limit$"):
            inspect_header(header.encode() + pack, parent, candidate)

    def test_hosted_context_rejects_misattributed_run(self):
        self.stage("validate", rejection="actions-context", GITHUB_ACTIONS="true",
                   GITHUB_RUN_ID="23")

    def test_fixture_reports_do_not_fabricate_browser_evidence(self):
        raw = self.stage("validate")
        state = unseal(raw, self.identity, "validate", digest(raw))
        self.assertEqual(state["report"]["kind"], "synthetic-git-fixture")
        self.assertIsNone(state["report"]["browser"])
        self.assertIsNone(state["report"]["execution"]["url"])

    def test_browser_observation_must_agree_with_fixture(self):
        from job import WorkflowValidation, run_report
        expected = self.identity | {"runUrl": "https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/22"}
        validation = WorkflowValidation(expected)
        ticket = validation.request(AUTH, AUTHORIZED_BASE, 0)
        browser = [{"engine": name, "version": "test-version",
                    "viewport": {"width": 1440, "height": 900}, "observed": "broken-a", "result": "FAIL"}
                   for name in ("chromium", "firefox", "webkit")]
        self.assertEqual(validation.classify(run_report(ticket, "broken-a", expected, browser), ticket),
                         "FAIL")
        browser[1]["result"] = "PASS"
        with self.assertRaisesRegex(Rejected, "^browser-result$"):
            validation.classify(run_report(ticket, "broken-a", expected, browser), ticket)

    def test_bundle_byte_ceiling(self):
        from b_bundle import MAX_BUNDLE, inspect_header
        with self.assertRaisesRegex(Rejected, "^bundle-size$"):
            inspect_header(bytes(MAX_BUNDLE + 1), "a" * 40, "c" * 40)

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
        self.stage("validate", rejection="workflow-time-limit", POC_EPOCH=str(int(time.time()) - 1801))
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
        repo = HERE.parents[1]
        workflow = ".github/workflows/tgcv-web-feedback-linux-002.yml"
        protected = (
            ".github", "web/src", "web/tests", "web/playwright.config.ts",
            "web/package-lock.json", "web/package.json",
            "web/feedback-poc/test_feedback.py", "web/feedback-poc/linux/probe.sh",
            "web/feedback-poc/linux/protection.py", "web/feedback-poc/linux/test_protection.py",
            "web/feedback-poc/linux/workflow.yml", "06_WEB", "AGENTS.md", "web/AGENTS.md",
        )

        def git_output(*args):
            return subprocess.check_output(["git", *args], cwd=repo, text=True)

        # The historical transition is allowed only for this exact regular file.
        original_blob = "6a1c7058d2c4bbcd89815e86e3f39ff9f28ec22a"
        authorized_blob = "9b9a3ed81a6b55031c1d29a3f0d53f9fefe42940"
        self.assertEqual(git_output("ls-tree", PRESERVATION_BASE, "--", workflow),
                         f"100644 blob {original_blob}\t{workflow}\n")
        self.assertEqual(git_output("ls-files", "--stage", "--", workflow),
                         f"100644 {authorized_blob} 0\t{workflow}\n")
        workflow_file = repo / workflow
        self.assertFalse(workflow_file.is_symlink())
        self.assertTrue(workflow_file.is_file())
        self.assertEqual(workflow_file.stat().st_mode & 0o111, 0)
        self.assertEqual(git_output("hash-object", "--no-filters", "--", workflow).strip(),
                         authorized_blob)

        other_paths = (*protected, f":(exclude,literal){workflow}")
        subprocess.run(["git", "diff", "--no-ext-diff", "--exit-code", "--cached",
                        PRESERVATION_BASE, "--", *other_paths], cwd=repo, check=True)
        subprocess.run(["git", "-c", "core.fileMode=true", "diff", "--no-ext-diff",
                        "--exit-code", "--", *other_paths], cwd=repo, check=True)
        self.assertEqual(git_output("ls-files", "--others", "--exclude-standard",
                                    "-z", "--", *protected), "")

        # These are the only differences in the historical protected paths at the technical base.
        historical = subprocess.check_output(
            ["git", "diff", "--name-status", HISTORICAL_BASE, PRESERVATION_BASE, "--",
             ".github", "web/src", "web/tests", "web/playwright.config.ts",
             "web/package.json", "web/package-lock.json"], cwd=HERE.parents[1], text=True)
        self.assertEqual(historical.splitlines(), [
            "A\t.github/workflows/tgcv-web-feedback-diagnostic-002.yml",
            "A\t.github/workflows/tgcv-web-feedback-linux-002.yml",
        ])
