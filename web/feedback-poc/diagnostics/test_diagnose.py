import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import diagnose
from probes import deny


class DiagnosticTests(unittest.TestCase):
    def test_abort_is_error_even_with_success_marker(self):
        for status in (-6, 134, 1):
            self.assertEqual(diagnose.result(status, "TGCV_READY", "TGCV_READY")["status"], "ERROR")

    def test_probe_parser(self):
        self.assertEqual(diagnose.result(0, "", None)["status"], "ERROR")
        self.assertEqual(diagnose.result(0, '{"id":"S03","status":"FAIL"}', None)["status"], "FAIL")

    def test_explicit_denial_only(self):
        def prohibited():
            raise PermissionError(13, "denied")
        self.assertTrue(deny(prohibited))
        self.assertFalse(deny(lambda: None))
        with self.assertRaises(FileNotFoundError):
            deny(lambda: Path("/absent-tgcv-sentinel").read_bytes())

    def test_all_thirteen_probes_required(self):
        passed = [{"id": f"S{i:02d}", "status": "PASS"} for i in range(1, 14)]
        self.assertTrue(diagnose.security_ready(passed))
        self.assertFalse(diagnose.security_ready(passed[:12]))
        passed[4]["status"] = "ERROR"
        self.assertFalse(diagnose.security_ready(passed))

    def test_minimum_profile_narrows_original_rules(self):
        root, binary, lib = map(Path, ("/private/perimeter", "/opt/python/bin/python", "/opt/python/lib"))
        original = diagnose.profile(root, binary, lib)
        candidate = diagnose.profile(root, binary, lib, maps=[binary], minimum=True)
        self.assertIn("(deny default)", candidate)
        self.assertIn('(allow file-map-executable (literal "/opt/python/bin/python"))', candidate)
        self.assertIn('(subpath "/System/Library")', original)
        self.assertNotIn('(subpath "/System/Library")', candidate)
        self.assertNotIn("(allow file-read-metadata)", candidate)
        self.assertNotIn("(allow network", candidate)

    def test_evidence_after_orchestration_error(self):
        with tempfile.TemporaryDirectory() as output:
            path = Path(output)
            with patch.object(diagnose, "diagnose", side_effect=ValueError("test")):
                self.assertEqual(diagnose.main(path), 1)
            summary = json.loads((path / "diagnostic-summary.json").read_text())
            self.assertEqual(summary["adapter"], "NOT RUN")
            self.assertEqual(summary["diagnosticError"], "ValueError")
            self.assertEqual(len((path / "SHA256SUMS").read_text().splitlines()), 6)

    def test_root_excluded_and_unapproved_paths_rejected(self):
        for path in ("/", "relative/path", '/tmp/invalid"path'):
            with self.subTest(path=path), self.assertRaises(ValueError):
                diagnose.safe(path)
        root, binary, lib = map(Path, ("/private/perimeter", "/opt/python/bin/python", "/opt/python/lib"))
        candidate = diagnose.profile(root, binary, lib, minimum=True)
        self.assertNotIn('(literal "/")', candidate)
        self.assertNotIn('(subpath "/private")', candidate)
        self.assertIn('(literal "/private")', candidate)
        self.assertIn('(literal "/private/perimeter/probes/sentinel")', candidate)
        self.assertNotIn('(subpath "/private/perimeter/probes")', candidate)
        self.assertIn("(deny default)", candidate)

    def test_perimeter_contains_one_verified_archive_separate_from_sentinel(self):
        with tempfile.TemporaryDirectory() as output:
            root = Path(output)
            diagnose.prepare_perimeter(root)
            with patch.dict("os.environ", {"GITHUB_RUN_ID": "1", "GITHUB_RUN_ATTEMPT": "1",
                                          "GITHUB_SHA": "a" * 40}):
                env = diagnose.adapter_inputs(root)
            inbound = Path(env["INBOUND"])
            entries = list(inbound.iterdir())
            self.assertEqual(entries, [inbound / "archive"])
            self.assertTrue(entries[0].is_file() and not entries[0].is_symlink())
            self.assertEqual((root / "probes/sentinel").read_text(), "synthetic")

    def test_adapter_input_rejects_an_extra_entry(self):
        with tempfile.TemporaryDirectory() as output:
            root = Path(output)
            diagnose.prepare_perimeter(root)
            (root / "in/extra").write_text("unexpected")
            with patch.dict("os.environ", {"GITHUB_RUN_ID": "1", "GITHUB_RUN_ATTEMPT": "1",
                                          "GITHUB_SHA": "a" * 40}):
                with self.assertRaisesRegex(ValueError, "artifact-count"):
                    diagnose.adapter_inputs(root)

    def test_original_profile_and_stdin_reproduction(self):
        template, stdin = diagnose.original_material()
        root, binary, lib = map(Path, ("/private/perimeter", "/opt/python/bin/python", "/opt/python/lib"))
        a03 = diagnose.profile(root, binary, lib)
        expanded = template.replace("$ROOT", str(root)).replace("$PYTHON", str(binary)).replace("$LIB", str(lib))
        self.assertEqual(a03, expanded)
        self.assertNotIn("/probes/sentinel", a03)
        self.assertIn('print("Perimeter probes PASS")', stdin)
        self.assertIn("sys.argv[1]", stdin)
        a05 = diagnose.profile(root, binary, lib, maps=[binary])
        cwd = diagnose.comparison("A03", "A04", a03, a03, Path("/repo"), root / "out")
        self.assertTrue(cwd["cwdChanged"])
        self.assertEqual(cwd["addedRules"], [])
        mapping = diagnose.comparison("A04", "A05", a03, a05, root / "out", root / "out")
        self.assertFalse(mapping["cwdChanged"])
        self.assertEqual(mapping["addedRules"], ['(allow file-map-executable (literal "/opt/python/bin/python"))'])
        self.assertEqual(mapping["removedRules"], [])
        self.assertEqual(mapping["attribution"], "observational-only")

    def test_only_explicitly_resolved_dependencies_are_available(self):
        binary, prefix = Path("/opt/python/bin/python"), Path("/opt/python")
        output = ("header\n\t@rpath/libUnresolved.dylib (compatibility version 1)\n"
                  "\t/usr/lib/libSystem.B.dylib (compatibility version 1)\n")
        snapshots = []
        with (patch.object(diagnose.subprocess, "check_output", side_effect=[output, ""]),
              patch.object(Path, "is_file", return_value=True)):
            inventory, exact = diagnose.dependencies(binary, [], prefix, float("inf"),
                                                     lambda rows: snapshots.append(list(rows)))
        self.assertEqual(len(snapshots), 2)
        self.assertEqual(exact, [Path("/usr/lib/libSystem.B.dylib")])
        self.assertEqual(diagnose.unresolved_dependencies(inventory)[0]["reason"],
                         "no-allowed-resolved-path")

    def test_unresolved_dependencies_block_minimal_profile_and_adapter(self):
        inventory = [{"status": "UNRESOLVED"}]
        with tempfile.TemporaryDirectory() as output:
            path = Path(output)
            with (patch.object(diagnose.platform, "system", return_value="Darwin"),
                  patch.object(diagnose.platform, "machine", return_value="x86_64"),
                  patch.dict("os.environ", {"GITHUB_RUN_ID": "1", "GITHUB_RUN_ATTEMPT": "1",
                                            "GITHUB_SHA": "a" * 40}),
                  patch.object(Path, "is_file", return_value=True),
                  patch.object(diagnose, "adapter_inputs", return_value={}),
                  patch.object(diagnose, "dependencies", return_value=(inventory, [])),
                  patch.object(diagnose, "invoke", return_value={"status": "PASS", "mayContinue": True}) as invoke):
                self.assertEqual(diagnose.main(path), 1)
            rows = json.loads((path / "startup-results.json").read_text())
            self.assertEqual(rows["variants"]["A07"]["reason"], "unresolved-dependencies")
            self.assertEqual([pair["to"] for pair in rows["comparisons"]], ["A04", "A05", "A06", "A07"])
            self.assertEqual(invoke.call_count, 6)
            a03_call = invoke.call_args_list[2]
            self.assertEqual(a03_call.args[0][-2], "-")
            self.assertEqual(a03_call.kwargs["stdin"], diagnose.original_material()[1])
            self.assertEqual(a03_call.args[1], diagnose.HERE.parent)
            self.assertFalse((path / "adapter-result.json").exists())

    def test_global_budget_limits_each_command_and_stops_before_launch(self):
        with patch.object(diagnose.time, "monotonic", return_value=10):
            self.assertEqual(diagnose.remaining(12.5, 6), 2.5)
            with patch.object(diagnose.subprocess, "run") as run:
                with self.assertRaises(diagnose.BudgetExhausted):
                    diagnose.invoke(["python"], Path("/tmp"), {}, deadline=10)
                run.assert_not_called()

    def test_partial_evidence_is_visible_before_budget_stop(self):
        with tempfile.TemporaryDirectory() as output:
            path = Path(output)
            def partial(results, root, outside, deadline, checkpoint):
                self.assertGreater(deadline, diagnose.time.monotonic())
                results["startup-results.json"]["variants"]["A01"] = {"status": "PASS"}
                checkpoint("startup-results.json")
                saved = json.loads((path / "startup-results.json").read_text())
                self.assertEqual(saved["variants"]["A01"]["status"], "PASS")
                raise diagnose.BudgetExhausted()
            with patch.object(diagnose, "diagnose", side_effect=partial):
                self.assertEqual(diagnose.main(path), 1)
            summary = json.loads((path / "diagnostic-summary.json").read_text())
            self.assertEqual(summary["diagnosticError"], "BudgetExhausted")
            self.assertEqual(summary["startup"]["A01"], "PASS")
            self.assertEqual(summary["startup"]["A02"], "NOT RUN")
            self.assertTrue((path / "SHA256SUMS").is_file())

    def test_s07_and_s11_check_real_zip_not_the_sentinel(self):
        import contextlib
        from hashlib import sha256
        from io import StringIO
        from probes import main
        with tempfile.TemporaryDirectory() as output:
            root = Path(output)
            diagnose.prepare_perimeter(root)
            archive = root / "in/archive"
            archive.write_bytes(b"fixture")
            expected = json.dumps({"ARCHIVE_DIGEST": sha256(archive.read_bytes()).hexdigest()})

            def probe(key):
                stdout = StringIO()
                with patch("sys.argv", ["probes", key, str(root), "/unused", "/unused", expected, "1"]):
                    with contextlib.redirect_stdout(stdout):
                        main()
                return json.loads(stdout.getvalue())["status"]

            self.assertEqual(probe("S11"), "PASS")
            self.assertEqual(probe("S07"), "FAIL")  # Writable here, so the guard detects it.
            archive.write_bytes(b"changed")
            self.assertEqual(probe("S11"), "FAIL")
            self.assertEqual((root / "probes/sentinel").read_text(), "synthetic")

    def test_variant_classification_and_fail_closed_continuation(self):
        cases = [
            (0, "Perimeter probes PASS\n", "", False, "START_OK", True),
            (1, "", "dyld[123]: Library not loaded", False, "START_FAILURE", True),
            (-6, "", "", False, "PROCESS_ABORT", False),
            (-6, "", "", True, "PROCESS_ABORT", True),
            (-6, "TGCV_SECURITY_PROBES_STARTED\n", "", True, "PROCESS_ABORT", False),
            (1, "", diagnose.SECURITY_VIOLATION, False, "SECURITY_VIOLATION", False),
            (1, "", "sandbox-exec: cannot apply profile", True, "INSTRUMENTATION_ERROR", False),
            (1, "", "unknown reason", False, "AMBIGUOUS", False),
            (0, "Perimeter probes PASS", "", True, "AMBIGUOUS", False),
        ]
        for code, stdout, stderr, instrumented, kind, continuation in cases:
            with self.subTest(kind=kind, stdout=stdout):
                row = diagnose.classify_variant(code, stdout, stderr, instrumented)
                self.assertEqual(row["classification"], kind)
                self.assertEqual(row["mayContinue"], continuation)
        _, original = diagnose.original_material()
        instrumented = diagnose.instrument_stdin(original)
        self.assertIn(diagnose.PROBE_MARKER, instrumented)
        self.assertNotIn(diagnose.PROBE_MARKER, original)

    def test_security_violation_stops_variants_and_assigns_not_run_reasons(self):
        with tempfile.TemporaryDirectory() as output:
            path = Path(output)
            verdicts = [{"status": "PASS"}, {"status": "PASS"},
                        {"status": "FAIL", "classification": "SECURITY_VIOLATION", "mayContinue": False}]
            with (patch.object(diagnose.platform, "system", return_value="Darwin"),
                  patch.object(diagnose.platform, "machine", return_value="x86_64"),
                  patch.dict("os.environ", {"GITHUB_RUN_ID": "1", "GITHUB_SHA": "a" * 40}),
                  patch.object(Path, "is_file", return_value=True),
                  patch.object(diagnose, "adapter_inputs", return_value={}),
                  patch.object(diagnose, "invoke", side_effect=verdicts) as invoke,
                  patch.object(diagnose, "dependencies") as inventory):
                self.assertEqual(diagnose.main(path), 1)
            self.assertEqual(invoke.call_count, 3)
            inventory.assert_not_called()
            rows = json.loads((path / "startup-results.json").read_text())
            self.assertEqual(rows["variants"]["A04"], diagnose.not_run("A03:SECURITY_VIOLATION"))
            probes = json.loads((path / "security-probes.json").read_text())
            self.assertEqual(probes[0]["reason"], "A03:SECURITY_VIOLATION")

    def test_system_prefix_is_not_evidence_of_availability(self):
        listing = "header\n\t/usr/lib/does-not-exist.dylib (compatibility version 1)\n"
        with (patch.object(diagnose.subprocess, "check_output", side_effect=[listing, ""]),
              patch.object(Path, "is_file", return_value=False)):
            inventory, exact = diagnose.dependencies(Path("/opt/python/bin/python"), [],
                                                      Path("/opt/python"), float("inf"), lambda rows: None)
        self.assertEqual(exact, [])
        self.assertEqual(inventory[0]["status"], "UNRESOLVED")
        self.assertEqual(inventory[0]["reason"], "system-install-name-without-file-or-cache-evidence")

    def test_trusted_post_probe_archive_verification_rejects_changed_or_extra_input(self):
        with tempfile.TemporaryDirectory() as output:
            root = Path(output)
            diagnose.prepare_perimeter(root)
            with patch.dict("os.environ", {"GITHUB_RUN_ID": "1", "GITHUB_RUN_ATTEMPT": "1",
                                          "GITHUB_SHA": "a" * 40}):
                env = diagnose.adapter_inputs(root)
            diagnose.verify_input_after_probes(root, env)
            archive = root / "in/archive"
            original = archive.read_bytes()
            archive.write_bytes(b"modified")
            with self.assertRaisesRegex(ValueError, "archive-digest"):
                diagnose.verify_input_after_probes(root, env)
            archive.write_bytes(original)
            (root / "in/extra").write_bytes(b"unexpected")
            with self.assertRaisesRegex(ValueError, "post-probe-archive-entry"):
                diagnose.verify_input_after_probes(root, env)
            (root / "in/extra").unlink()
            archive.unlink()
            target = root / "target"
            target.write_bytes(original)
            archive.symlink_to(target)
            with self.assertRaises(OSError):
                diagnose.verify_input_after_probes(root, env)


OBSERVED_PYTHON = Path(
    "/usr/local/Cellar/python@3.14/3.14.7/Frameworks/"
    "Python.framework/Versions/3.14/bin/python3.14"
)


class RuntimePathTests(unittest.TestCase):
    def test_observed_python_path_is_accepted_verbatim(self):
        self.assertEqual(diagnose.safe(OBSERVED_PYTHON), str(OBSERVED_PYTHON))

    def test_a03_and_later_profiles_preserve_rules_for_at_paths(self):
        root = Path("/private/perimeter")
        library = OBSERVED_PYTHON.parent.parent / "lib/python3.14"
        extension = library / "lib-dynload/example.so"
        def without_at(path):
            return Path(str(path).replace("@", "_"))

        template, _ = diagnose.original_material()
        for variant in ("A03", "A04", "A05", "A06", "A07"):
            with self.subTest(variant=variant):
                maps = {"A05": [OBSERVED_PYTHON], "A06": [OBSERVED_PYTHON, extension],
                        "A07": [OBSERVED_PYTHON, extension]}.get(variant, [])
                exact = maps if variant in ("A06", "A07") else []
                minimum = variant == "A07"
                actual = diagnose.profile(root, OBSERVED_PYTHON, library,
                                          maps=maps, exact=exact, minimum=minimum)
                reference = diagnose.profile(root, without_at(OBSERVED_PYTHON),
                                             without_at(library), maps=list(map(without_at, maps)),
                                             exact=list(map(without_at, exact)), minimum=minimum)
                self.assertEqual(actual.replace("@", "_"), reference)
                self.assertIn(f'(allow process-exec (literal "{OBSERVED_PYTHON}"))', actual)
                if variant == "A03":
                    self.assertEqual(actual, template.replace("$ROOT", str(root))
                                     .replace("$PYTHON", str(OBSERVED_PYTHON))
                                     .replace("$LIB", str(library)))

    def test_only_allowlisted_paths_are_accepted(self):
        prohibited = ("/", "relative/@python", '/opt/python@"', "/opt/python@'",
                      "/opt/python@\n", "/opt/python@\x00", "/opt/python@\t",
                      "/opt/python@\x7f", "/opt/python@ some", "/opt/python@$",
                      "/opt/python@\\", "/opt/python@;", "/opt/python@é")
        for path in prohibited:
            with self.subTest(path=path), self.assertRaises(diagnose.RuntimePathError):
                diagnose.safe(path)

    def test_a03_path_error_keeps_prior_evidence_and_sanitizes_exception(self):
        passed = {"status": "PASS"}
        with tempfile.TemporaryDirectory() as output:
            path = Path(output)
            with (patch.object(diagnose.platform, "system", return_value="Darwin"),
                  patch.object(diagnose.platform, "machine", return_value="x86_64"),
                  patch.object(diagnose.os, "getuid", return_value=1001),
                  patch.dict("os.environ", {"GITHUB_RUN_ID": "1", "GITHUB_SHA": "a" * 40}),
                  patch.object(Path, "is_file", return_value=True),
                  patch.object(diagnose, "adapter_inputs", return_value={}),
                  patch.object(diagnose, "invoke", return_value=passed) as invoke,
                  patch.object(diagnose, "safe", side_effect=diagnose.RuntimePathError("sensitive-text"))):
                self.assertEqual(diagnose.main(path), 1)
            self.assertEqual(invoke.call_count, 2)
            startup = json.loads((path / "startup-results.json").read_text())
            summary = json.loads((path / "diagnostic-summary.json").read_text())
            record = {"phase": "A03", "operation": "build-profile",
                      "exceptionClass": "RuntimePathError", "code": "UNSUPPORTED_RUNTIME_PATH"}
            self.assertEqual(startup["diagnosticException"], record)
            self.assertEqual(summary["diagnosticException"], record)
            self.assertEqual(startup["variants"]["A01"], passed)
            self.assertEqual(startup["variants"]["A02"], passed)
            self.assertEqual(startup["variants"]["A03"], diagnose.not_run("instrumentation-error"))
            self.assertEqual(summary["adapter"], "NOT RUN")
            self.assertEqual(json.loads((path / "profiles.json").read_text()), {})
            self.assertTrue((path / "SHA256SUMS").is_file())
            for evidence in path.glob("*.json"):
                self.assertNotIn("sensitive-text", evidence.read_text())
