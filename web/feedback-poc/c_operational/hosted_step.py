"""Run a trusted workflow command under its absolute deadline and retain safe STOP metadata."""
import hashlib
import hmac
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time

from j04_diagnostics import LAUNCHER_PHASES, Failure, Phase, child_failure, run_cli

ALLOWED_FAILURES = {
    Phase.PREFLIGHT_HANDOFF: frozenset(phase for phase in Phase if phase.value.startswith(("GIT_", "WITNESS_")))
    | {Phase.SOURCE_IDENTITY, Phase.SUPERVISOR, Phase.PREFLIGHT_TREE},
    Phase.J04_LAUNCH: LAUNCHER_PHASES | {Phase.PREFLIGHT_HANDOFF, Phase.J04_LAUNCH, Phase.J04_PROOF,
                                       Phase.SUPERVISOR},
    Phase.OUTER_POLICY: frozenset({Phase.OUTER_POLICY, Phase.OUTER_NPM, Phase.OUTER_CHROMIUM}),
}


def checked_admission(environment):
    raw = environment["PT0_ADMISSION"].encode("ascii")
    digest = environment["PT0_ADMISSION_SHA"]
    if not 0 < len(raw) <= 1024 or not hmac.compare_digest(hashlib.sha256(raw).hexdigest(), digest):
        raise ValueError("admission-digest")
    admission = json.loads(raw)
    if json.dumps(admission, sort_keys=True, separators=(",", ":"), allow_nan=False).encode() != raw:
        raise ValueError("admission-canonical")
    mode, case = environment["MODE"], environment["CASE"]
    head, nonce = environment["GITHUB_SHA"], environment["PT0_WITNESS_NONCE"]
    run_id = int(environment["GITHUB_RUN_ID"])
    window_run = admission["window_run_id"]
    started = admission["window_started_epoch"]
    expiry = int(environment["EXPIRY"])
    ref = environment["GITHUB_REF"]
    expected = {"scope": "terminal_dispatch_gate", "workflow_id": 446927310, "attempt": 1,
                "mode": mode, "case": case, "head_sha": head, "nonce": nonce, "run_id": run_id,
                "ref": ref, "window_run_id": window_run, "window_started_epoch": started, "deadline_epoch": expiry}
    if (json.dumps(admission, sort_keys=True) != json.dumps(expected, sort_keys=True)
            or environment["GITHUB_RUN_ATTEMPT"] != "1" or environment["GITHUB_WORKFLOW_SHA"] != head
            or environment["GITHUB_EVENT_NAME"] != "workflow_dispatch"
            or environment["GITHUB_REPOSITORY"] != "jcarmonabastida-pixel/TGCV"
            or mode not in ("witness", "consume") or case not in ("C01", "C02", "C03", "C04")
            or re.fullmatch(r"[a-f0-9]{40}", head) is None or re.fullmatch(r"[a-f0-9]{32}", nonce) is None
            or run_id <= 0 or type(window_run) is not int or window_run <= 0
            or type(started) is not int or not 0 < started <= int(time.time()) or expiry != started + 1800
            or (mode == "witness" and (case != "C03" or window_run != run_id or ref != "refs/heads/web/pt0-c-trust-witness"))
            or (mode == "consume" and (window_run == run_id or ref != "refs/heads/web/pt0-codex-real"))):
        raise ValueError("admission-identity")
    return admission, digest


def main():
    phase = Phase(sys.argv[1])
    admission, digest = checked_admission(os.environ)
    expiry = admission["deadline_epoch"]
    remaining = expiry - int(time.time())
    if not 0 < remaining <= 1800:
        failure = Failure(phase, "TIMEOUT")
    else:
        env = {key: value for key, value in os.environ.items() if key not in ("PT0_ADMISSION", "PT0_ADMISSION_SHA")}
        env["PT0_WINDOW_RUN_ID"] = str(admission["window_run_id"])
        result = subprocess.run(["/usr/bin/timeout", "--kill-after=5", str(remaining), *sys.argv[2:]],
                                env=env, capture_output=True, stdin=subprocess.DEVNULL, close_fds=True)
        if result.returncode == 0 and time.time() < expiry:
            sys.stdout.buffer.write(result.stdout)
            return
        failure = (Failure(phase, "TIMEOUT", result.returncode) if result.returncode in (0, 124) else
                   child_failure(result, phase, ALLOWED_FAILURES[phase]))
    record = {"result": "STOP", "evidence_type": "terminal_diagnostic",
              "j04_positive_evidence": False, "admission": admission, "admission_sha256": digest,
              "phase": failure.phase.value, "category": failure.category, "returncode": failure.code}
    with (Path(os.environ["RUNNER_TEMP"]) / "pt0-terminal-stop.json").open("x") as stream:
        json.dump(record, stream, sort_keys=True)
    raise failure


if __name__ == "__main__":
    run_cli(main, Phase.SUPERVISOR)
