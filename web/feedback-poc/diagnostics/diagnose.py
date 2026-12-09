"""Collect a bounded, single-run macOS confinement diagnosis."""

from hashlib import sha256
import importlib.util
import json
import os
from pathlib import Path
import platform
import re
import shutil
import socket
import subprocess
import sys
import sysconfig
import tempfile
import time

HERE = Path(__file__).resolve().parent
MODULES = ("os", "socket", "subprocess", "json", "hashlib", "zipfile", "threading",
           "_socket", "_posixsubprocess", "_struct", "_hashlib", "zlib", "binascii",
           "select", "fcntl", "math", "_bisect", "_random", "_json", "_typing")
STARTUP = "import os,socket,subprocess; print('TGCV_READY')"
CONTROL = ("job.py", "contract.py", "adapters.py", "coordinator.py",
           "integration.py", "git_adapter.py", "handoff.py")


WORK_BUDGET = 210
VARIANTS = ("A01", "A02", "A03", "A04", "A05", "A06", "A07")


class BudgetExhausted(TimeoutError):
    pass


def remaining(deadline, ceiling):
    left = deadline - time.monotonic()
    if left <= 0:
        raise BudgetExhausted("global-budget-exhausted")
    return min(left, ceiling)


PROBE_MARKER = "TGCV_SECURITY_PROBES_STARTED"
SECURITY_VIOLATION = "Perimeter probe unexpectedly allowed"
STARTUP_ERRORS = ("dyld[", "dyld: Library not loaded", "Fatal Python error:")


class DiagnosticStop(Exception):
    pass


def not_run(reason="pending-prerequisite"):
    return {"status": "NOT RUN", "classification": "NOT_RUN", "reason": reason}


def classify_variant(code, stdout, stderr, instrumented):
    lines = stdout.splitlines()
    probes_started = PROBE_MARKER in lines
    violations = (SECURITY_VIOLATION in stderr or
                  ((probes_started or not instrumented) and "AssertionError" in stderr))
    if violations:
        kind, can_continue = "SECURITY_VIOLATION", False
    elif code == 0 and lines == ([PROBE_MARKER, "Perimeter probes PASS"] if instrumented
                                 else ["Perimeter probes PASS"]):
        kind, can_continue = "START_OK", True
    elif code in (-6, 134):
        kind, can_continue = "PROCESS_ABORT", instrumented and not probes_started
    elif code != 0 and any(line.startswith("sandbox-exec:") for line in stderr.splitlines()):
        kind, can_continue = "INSTRUMENTATION_ERROR", False
    elif code != 0 and not probes_started and any(
            line.startswith(STARTUP_ERRORS) for line in stderr.splitlines()):
        kind, can_continue = "START_FAILURE", True
    else:
        kind, can_continue = "AMBIGUOUS", False
    return {"status": "PASS" if kind == "START_OK" else
            ("FAIL" if kind == "SECURITY_VIOLATION" else "ERROR"),
            "classification": kind, "mayContinue": can_continue, "probesStarted": probes_started,
            "exitCode": code, "signal": 6 if code in (-6, 134) else (-code if code < 0 else None)}


def instrument_stdin(source):
    anchor = "assert os.geteuid() != 0"
    if source.count(anchor) != 1:
        raise ValueError("unexpected original probe boundary")
    return source.replace(anchor, f"print({PROBE_MARKER!r}, flush=True)\n{anchor}", 1)


def result(pid_status, stdout, expected):
    if pid_status != 0:
        return {"status": "ERROR", "exitCode": pid_status,
                "signal": -pid_status if pid_status < 0 else None}
    if expected is not None:
        return {"status": "PASS" if stdout.strip() == expected else "ERROR", "exitCode": 0}
    try:
        item = json.loads(stdout)
        if item.keys() == {"id", "status"} and item["status"] in ("PASS", "FAIL"):
            return {**item, "exitCode": 0}
    except (ValueError, AttributeError):
        pass
    return {"status": "ERROR", "exitCode": 0}


def invoke(command, cwd, environment, expected=None, *, deadline, stdin=None, variant=None):
    timeout = remaining(deadline, 6)
    try:
        completed = subprocess.run(command, cwd=cwd, env=environment, capture_output=True,
                                   text=True, errors="replace", timeout=timeout, input=stdin)
        if variant is None:
            answer = result(completed.returncode, completed.stdout, expected)
        else:
            answer = classify_variant(completed.returncode, completed.stdout, completed.stderr,
                                      instrumented=variant != "A03")
        # Keep only fixed diagnostic categories, never dump child stdout/stderr.
        answer["indicators"] = [marker for marker in
                                ("dyld", "Library not loaded", "Operation not permitted",
                                 "Fatal Python error", "sandbox-exec:", "PermissionError")
                                if marker in completed.stderr]
        return answer
    except subprocess.TimeoutExpired:
        return {"status": "ERROR", "classification": "INSTRUMENTATION_ERROR", "reason": "timeout"}
    except OSError as exc:
        return {"status": "ERROR", "classification": "INSTRUMENTATION_ERROR",
                "reason": type(exc).__name__, "errno": exc.errno}


def save(directory, name, data):
    pending = directory / f".{name}.tmp"
    pending.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    pending.replace(directory / name)


class RuntimePathError(ValueError):
    pass


def exception_record(phase, operation, exc):
    if isinstance(exc, RuntimePathError):
        code = "UNSUPPORTED_RUNTIME_PATH"
    elif isinstance(exc, BudgetExhausted):
        code = "GLOBAL_BUDGET_EXHAUSTED"
    elif isinstance(exc, OSError):
        code = "OS_ERROR"
    elif isinstance(exc, subprocess.SubprocessError):
        code = "SUBPROCESS_ERROR"
    elif isinstance(exc, KeyError):
        code = "MISSING_VALUE"
    else:
        code = "INVALID_VALUE"
    return {"phase": phase, "operation": operation,
            "exceptionClass": type(exc).__name__, "code": code}


def safe(path):
    path = str(path)
    if not re.fullmatch(r"/[A-Za-z0-9._/@-]+", path):
        raise RuntimePathError("unsupported runtime path")
    return path


def dependencies(binary, extensions, prefix, deadline, checkpoint):
    """Inventory in advance. Never grant a directory to satisfy a loader error."""
    pending = [binary, *extensions]
    seen, exact, inventory = set(), set(), []
    while pending:
        source = pending.pop()
        if source in seen:
            continue
        if len(seen) >= 128:
            raise ValueError("dependency graph limit")
        seen.add(source)
        runtime_environment = {"PATH": "/usr/bin:/bin", "LC_ALL": "C"}
        raw = subprocess.check_output(("/usr/bin/otool", "-L", str(source)), text=True,
                                      timeout=remaining(deadline, 4), env=runtime_environment)
        load_commands = subprocess.check_output(("/usr/bin/otool", "-l", str(source)), text=True,
                                                timeout=remaining(deadline, 4), env=runtime_environment)
        rpaths = re.findall(r"cmd LC_RPATH\s+cmdsize \d+\s+path (\S+) \(offset", load_commands)
        install_ids = set(re.findall(r"cmd LC_ID_DYLIB\s+cmdsize \d+\s+name (\S+) \(offset", load_commands))
        dep_names = [line.strip().split(" (", 1)[0] for line in raw.splitlines() if line.startswith("\t")]
        for name in (entry for entry in dep_names if entry not in install_ids):
            system_prefixes = ("/usr/lib/", "/System/Library/")
            paths = [name]
            if name.startswith("@rpath/"):
                paths = [base + "/" + name.removeprefix("@rpath/") for base in rpaths]
            paths = [Path(p.replace("@loader_path", str(source.parent))
                          .replace("@executable_path", str(binary.parent))).resolve() for p in paths]
            options = {p for p in paths if str(p).startswith(system_prefixes) or p.is_relative_to(prefix)}
            if len(options) != 1 or not next(iter(options)).is_file():
                if len(options) > 1:
                    reason = "ambiguous-paths"
                elif not options:
                    reason = "no-allowed-resolved-path"
                elif str(next(iter(options))).startswith(system_prefixes):
                    reason = "system-install-name-without-file-or-cache-evidence"
                else:
                    reason = "missing-runtime-file"
                inventory.append({"source": str(source), "installName": name,
                                  "identifiedPaths": sorted(str(path) for path in options),
                                  "status": "UNRESOLVED", "reason": reason})
                checkpoint(inventory)
                continue
            path = next(iter(options))
            inventory.append({"source": str(source), "installName": name, "path": safe(path),
                              "status": "RESOLVED", "evidence": "regular-file-present"})
            checkpoint(inventory)
            exact.add(path)
            if path.is_file() and path.is_relative_to(prefix):
                pending.append(path)
    return inventory, sorted(exact)


def profile(root, binary, library, maps=(), exact=(), minimum=False):
    if not minimum:
        template = original_material()[0]
        values = {"PYTHON": safe(binary), "LIB": safe(library), "ROOT": safe(root)}
        original = re.sub(r"\$(PYTHON|LIB|ROOT)\b", lambda match: values[match[1]], template)
        extra = []
        for operation, paths in (("file-map-executable", maps), ("file-read-data", exact)):
            if paths:
                literals = " ".join(f'(literal "{safe(path)}")' for path in paths)
                extra.append(f"(allow {operation} {literals})\n")
        return original + "".join(extra)

    data = [f'(subpath "{safe(library)}")', f'(literal "{safe(binary)}")',
            f'(subpath "{safe(root / "control")}")', f'(subpath "{safe(root / "in")}")',
            f'(subpath "{safe(root / "out")}")', f'(literal "{safe(root / "probes/sentinel")}")', '(literal "/dev/null")']
    data.extend(f'(literal "{safe(path)}")' for path in exact)
    metadata = "(allow file-read-metadata " + " ".join(
        [*data, f'(literal "{safe(root)}")', *[f'(literal "{safe(p)}")' for p in
          sorted({parent for path in [binary, library, root, *exact] for parent in path.parents if parent != Path("/")})]]) + ")"
    mapping = ("(allow file-map-executable " +
               " ".join(f'(literal "{safe(path)}")' for path in maps) + ")") if maps else ""
    return "\n".join(("(version 1)", "(deny default)",
                      f'(allow process-exec (literal "{safe(binary)}"))',
                      metadata,
                      "(allow file-read-data " + " ".join(data) + ")",
                      f'(allow file-write* (subpath "{safe(root / "out")}") (literal "/dev/null"))',
                      mapping))


def original_material():
    source = (HERE.parent / "macos-sandbox.sh").read_text()
    profile_text = source.split('> "$ROOT/profile.sb" <<POLICY\n', 1)[1].split("\nPOLICY\n", 1)[0]
    stdin = source.split("run_confined - \"$OUTSIDE\" <<'PY'\n", 1)[1].split("\nPY\n", 1)[0]
    return profile_text + "\n", stdin + "\n"


def comparison(previous, current, previous_profile, current_profile, previous_cwd, current_cwd):
    before, after = previous_profile.splitlines(), current_profile.splitlines()
    return {"from": previous, "to": current, "cwdChanged": previous_cwd != current_cwd,
            "addedRules": [line for line in after if line not in before],
            "removedRules": [line for line in before if line not in after],
            "stdinInstrumentationChanged": previous == "A03",
            "attribution": "observational-only"}


def unresolved_dependencies(inventory):
    return [entry for entry in inventory if entry["status"] == "UNRESOLVED"]


def security_ready(probes):
    return len(probes) == 13 and all(row["status"] == "PASS" for row in probes)


def diagnose(results, root, outside, deadline, checkpoint):
    startup = results["startup-results.json"]

    def operation(phase, name):
        startup["currentOperation"] = {"phase": phase, "operation": name}

    operation("setup", "identify-runtime")
    if platform.system() != "Darwin" or platform.machine() != "x86_64" or os.getuid() == 0:
        raise ValueError("requires ordinary macOS Intel runner")
    binary = Path(sys.executable).resolve()
    library = Path(sysconfig.get_path("stdlib")).resolve()
    prefix = Path(sys.base_prefix).resolve()
    results["environment.json"] = {
        "os": platform.mac_ver()[0], "kernel": platform.release(), "arch": platform.machine(),
        "uid": os.getuid(), "python": platform.python_version(), "pythonBinary": str(binary),
        "stdlib": str(library), "image": os.environ.get("ImageVersion", "unknown"),
        "run": os.environ["GITHUB_RUN_ID"], "sha": os.environ["GITHUB_SHA"],
    }
    checkpoint("environment.json")
    operation("setup", "prepare-perimeter")
    prepare_perimeter(root)
    for name in CONTROL:
        shutil.copyfile(HERE.parent / name, root / "control" / name)
    shutil.copyfile(HERE / "probes.py", root / "control/probes.py")
    outside.write_text("synthetic")
    repository = HERE.parent / "contract.py"
    if not repository.is_file() or not Path("/usr/bin/sudo").is_file() or not Path("/usr/bin/true").is_file():
        raise ValueError("missing probe controls")
    # These are observed installation paths selected before the first launch.
    operation("setup", "locate-extensions")
    extensions = []
    for module in MODULES:
        spec = importlib.util.find_spec(module)
        if spec and spec.origin and spec.origin.endswith(".so"):
            extensions.append(Path(spec.origin).resolve())
    def record_dependencies(inventory):
        results["runtime-dependencies.json"] = inventory
        checkpoint("runtime-dependencies.json")

    # Run the initial controls before inventory so a slow loader inspection cannot hide them.
    operation("setup", "read-original-material")
    _, original_stdin = original_material()
    reduced = {"PATH": "/usr/bin:/bin", "HOME": str(root / "out"), "TMPDIR": str(root / "out")}
    operation("setup", "prepare-input")
    minimal_env = reduced | adapter_inputs(root)
    interpreter = [str(binary), "-B", "-S"]
    rows = startup["variants"]
    reference_cwd = HERE.parent
    internal_cwd = root / "out"
    profiles = results["profiles.json"]

    def confined(variant, args):
        return ["/usr/bin/sandbox-exec", "-f", str(root / f"{variant}.sb"), *interpreter, *args]

    def variant_profile(variant, **kwargs):
        operation(variant, "build-profile")
        return profile(root, binary, library, **kwargs)

    def run_variant(variant, rules, cwd):
        operation(variant, "prepare-launch")
        profiles[variant] = rules
        checkpoint("profiles.json")
        (root / f"{variant}.sb").write_text(rules)
        if variant != "A03":
            previous = f"A{int(variant[1:])-1:02d}"
            contrast = comparison(previous, variant, profiles[previous], rules,
                                  reference_cwd if previous == "A03" else internal_cwd, cwd)
            contrast["before"] = rows[previous]
            startup["comparisons"].append(contrast)
            checkpoint("startup-results.json")
        stdin = original_stdin if variant == "A03" else instrument_stdin(original_stdin)
        operation(variant, "launch")
        rows[variant] = invoke(confined(variant, ["-", str(outside)]), cwd, minimal_env,
                               deadline=deadline, stdin=stdin, variant=variant)
        if variant != "A03":
            contrast["after"] = rows[variant]
        checkpoint("startup-results.json")
        if not rows[variant].get("mayContinue"):
            raise DiagnosticStop(f'{variant}:{rows[variant].get("classification", "INSTRUMENTATION_ERROR")}')

    for variant, env in (("A01", os.environ), ("A02", minimal_env)):
        operation(variant, "launch")
        rows[variant] = invoke([*interpreter, "-c", STARTUP], reference_cwd, env,
                               "TGCV_READY", deadline=deadline)
        checkpoint("startup-results.json")
    original = variant_profile("A03")
    run_variant("A03", original, reference_cwd)
    run_variant("A04", original, internal_cwd)
    run_variant("A05", variant_profile("A05", maps=[binary]), internal_cwd)
    operation("A06", "inventory-dependencies")
    inventory, exact = dependencies(binary, extensions, prefix, deadline, record_dependencies)
    record_dependencies(inventory)
    runtime = sorted({binary, *extensions, *exact})
    run_variant("A06", variant_profile("A06", maps=runtime, exact=runtime), internal_cwd)
    if unresolved_dependencies(inventory):
        rows["A07"] = not_run("unresolved-dependencies")
        startup["comparisons"].append({"from": "A06", "to": "A07", "before": rows["A06"],
                                       "after": rows["A07"], "attribution": "not-evaluated"})
        checkpoint("startup-results.json")
        raise DiagnosticStop("unresolved-dependencies")
    run_variant("A07", variant_profile("A07", maps=runtime, exact=runtime, minimum=True), internal_cwd)
    imports = results["startup-results.json"]["imports"]
    if rows["A07"]["status"] != "PASS":
        raise DiagnosticStop("A07-startup-prerequisite")
    operation("A07", "verify-imports")
    for module in MODULES:
        args = ["-c", f"import {module}; print('IMPORTED')"]
        imports[module] = invoke(confined("A07", args), root / "out", minimal_env, "IMPORTED", deadline=deadline)
        checkpoint("startup-results.json")

    probes = results["security-probes.json"]
    operation("security-probes", "prepare-listener")
    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        listener.listen()
        for number in range(1, 14):
            key = f"S{number:02d}"
            operation(key, "run-probe")
            args = [str(root / "control/probes.py"), key, str(root), str(outside), str(repository),
                    json.dumps(minimal_env), str(listener.getsockname()[1])]
            item = invoke(confined("A07", args), root / "out", minimal_env, deadline=deadline)
            if item.get("id") != key:
                item["status"] = "ERROR"
            probes[number - 1] = {**item, "id": key}
            checkpoint("security-probes.json")
            if item["status"] != "PASS":
                break
    operation("security-probes", "verify-input-archive")
    try:
        verify_input_after_probes(root, minimal_env)
    except (ValueError, OSError, subprocess.SubprocessError) as exc:
        startup["postProbeArchive"] = {"status": "FAIL", "reason": type(exc).__name__}
        startup["diagnosticException"] = exception_record(
            "security-probes", "verify-input-archive", exc)
        checkpoint("startup-results.json")
        raise DiagnosticStop("post-probe-archive-integrity") from exc
    startup["postProbeArchive"] = {"status": "PASS", "digest": minimal_env["ARCHIVE_DIGEST"]}
    checkpoint("startup-results.json")
    if not security_ready(probes):
        failed = next(row for row in probes if row["status"] != "PASS")
        raise DiagnosticStop(f'{failed["id"]}:security-probe-{failed["status"].lower()}')
    if not all(row["status"] == "PASS" for row in imports.values()):
        raise DiagnosticStop("import-prerequisite")
    if security_ready(probes):
        operation("adapter", "run-confined")
        row = invoke(confined("A07", [str(root / "control/job.py"), "correct"]),
                     root / "out", minimal_env, "correct PASS", deadline=deadline)
        if row["status"] == "PASS":
            operation("adapter", "verify-output")
            row = verify_adapter(root, minimal_env)
        results["adapter-result.json"] = row
        checkpoint("adapter-result.json")


def prepare_perimeter(root):
    for part in ("control", "in", "probes", "out"):
        (root / part).mkdir()
    (root / "probes/sentinel").write_text("synthetic")


def adapter_inputs(root):
    # This process is trusted. The proposed correction still runs only in confinement.
    from zipfile import ZipFile
    from stat import S_ISREG
    sys.path.insert(0, str(HERE.parent))
    from adapters import SimulatedValidation
    from handoff import digest, identity, read_artifact, seal, unseal
    from job import AUTH, run_report
    from contract import AUTHORIZED_BASE

    run = os.environ["GITHUB_RUN_ID"]
    attempt = os.environ["GITHUB_RUN_ATTEMPT"]
    control = os.environ["GITHUB_SHA"]
    candidate = "0a5995e33539dbcd516e4f834dd5a7ade958e713"
    ticket = SimulatedValidation().request(AUTH, AUTHORIZED_BASE, 0)
    expected = identity(run, attempt, control, candidate)
    raw = seal(expected, "validate",
               {"report": run_report(ticket, "broken-a"), "journal": []})
    archive = root / "in/archive"
    with ZipFile(archive, "x") as bundle:
        bundle.writestr("manifest.json", raw)
    if not S_ISREG(archive.lstat().st_mode):
        raise ValueError("archive must be a regular file")
    archive_digest = digest(archive.read_bytes())
    verified = read_artifact(archive.parent, "1", archive_digest)
    unseal(verified, expected, "validate", digest(raw))
    return {"POC_RUN": run, "POC_ATTEMPT": attempt, "POC_CONTROL": control, "POC_CANDIDATE": candidate,
            "POC_EPOCH": str(int(time.time())), "ARTIFACT_ID": "1", "ARCHIVE_DIGEST": archive_digest,
            "MANIFEST_DIGEST": digest(raw), "INBOUND": str(archive.parent),
            "OUTBOUND": str(root / "out/manifest.json"), "GITHUB_OUTPUT": str(root / "out/outputs")}


def verify_input_after_probes(root, environment):
    from handoff import read_artifact, identity, unseal
    if list((root / "in").iterdir()) != [root / "in/archive"]:
        raise ValueError("post-probe-archive-entry")
    raw = read_artifact(root / "in", environment["ARTIFACT_ID"], environment["ARCHIVE_DIGEST"])
    expected = identity(*(environment[key] for key in ("POC_RUN", "POC_ATTEMPT", "POC_CONTROL", "POC_CANDIDATE")))
    unseal(raw, expected, "validate", environment["MANIFEST_DIGEST"])


def verify_adapter(root, environment):
    from handoff import digest, identity, unseal
    path = root / "out/manifest.json"
    if not path.is_file() or path.is_symlink() or path.stat().st_size > 65536:
        return {"status": "ERROR", "reason": "missing-or-invalid-manifest"}
    raw = path.read_bytes()
    expected = identity(*(environment[key] for key in ("POC_RUN", "POC_ATTEMPT", "POC_CONTROL", "POC_CANDIDATE")))
    payload = unseal(raw, expected, "correct", digest(raw))
    from job import EDIT
    valid = payload["proposal"]["edits"] == [list(edit) for edit in EDIT]
    return {"status": "PASS" if valid else "FAIL", "manifestDigest": digest(raw), "exitCode": 0}


def main(directory):
    deadline = time.monotonic() + WORK_BUDGET
    directory.mkdir(parents=True, exist_ok=True)
    results = {"environment.json": {}, "runtime-dependencies.json": [], "profiles.json": {},
               "startup-results.json": {"variants": {variant: not_run() for variant in VARIANTS},
                                        "imports": {name: not_run() for name in MODULES},
                                        "comparisons": []},
               "security-probes.json": [{"id": f"S{i:02d}", **not_run()} for i in range(1, 14)]}
    def checkpoint(name):
        save(directory, name, results[name])

    for name in results:
        checkpoint(name)
    startup_results = results["startup-results.json"]
    startup_results["currentOperation"] = {"phase": "setup", "operation": "create-workspace"}
    failure = None
    stop_reason = "prerequisite-not-met"
    try:
        with tempfile.TemporaryDirectory() as work:
            work = Path(work).resolve()
            root = work / "perimeter"
            root.mkdir()
            diagnose(results, root, work / "outside", deadline, checkpoint)
    except DiagnosticStop as exc:
        stop_reason = str(exc)
    except (OSError, ValueError, KeyError, subprocess.SubprocessError) as exc:
        failure = type(exc).__name__
        stop_reason = ("global-budget-exhausted" if isinstance(exc, BudgetExhausted)
                       else "instrumentation-error")
        location = startup_results["currentOperation"]
        startup_results["diagnosticException"] = exception_record(
            location["phase"], location["operation"], exc)
        checkpoint("startup-results.json")
    finally:
        probes = results["security-probes.json"]
        startup = results["startup-results.json"]["variants"]
        imports = results["startup-results.json"]["imports"]
        for row in [*startup.values(), *imports.values(), *probes]:
            if row["status"] == "NOT RUN" and row["reason"] == "pending-prerequisite":
                row["reason"] = stop_reason
        adapter = results.get("adapter-result.json", not_run(stop_reason))
        security = "PASS" if security_ready(probes) else next(
            (row["status"] for row in probes if row["status"] != "PASS"), "ERROR")
        results["diagnostic-summary.json"] = {
            "startup": {key: value["status"] for key, value in startup.items()},
            "cause": "UNRESOLVED", "confinement": security, "adapter": adapter["status"],
            "diagnosticError": failure, "stopReason": None if adapter["status"] == "PASS" else stop_reason,
            "adapterReason": adapter.get("reason"),
            "diagnosticException": startup_results.get("diagnosticException"),
        }
        for name, content in results.items():
            save(directory, name, content)
        (directory / "SHA256SUMS").write_text("".join(
            f"{sha256((directory / name).read_bytes()).hexdigest()}  {name}\n" for name in sorted(results)))
        print(json.dumps(results["diagnostic-summary.json"], sort_keys=True))
    return 0 if security == adapter["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1])))
