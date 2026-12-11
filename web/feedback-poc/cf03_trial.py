"""One-shot observation for the isolated CF03 draft workflow."""

import hashlib
import json
import os
from pathlib import Path
import subprocess
import time

from b_sandbox import (ObservedExpiry, correct_fixture, global_policy, protected_snapshot,
                       read_at, remaining)
from contract import require
from linux.b_probe import snapshot


def identity(pid):
    fields = Path(f"/proc/{pid}/stat").read_text().rsplit(")", 1)[1].split()
    return int(fields[19]), fields[0]


def live(pid, start):
    try:
        ticks, state = identity(pid)
    except FileNotFoundError:
        return False
    return ticks == start and state != "Z"


def exercise():
    evidence_path = Path(os.environ["EVIDENCE"])
    proof = {"run": os.environ["GITHUB_RUN_ID"], "attempt": os.environ["GITHUB_RUN_ATTEMPT"],
             "sha": os.environ["GITHUB_SHA"], "passed": False}
    def observe_deadline(process, observation, output, offset, deadline, root, initial,
                         protected, canary, secret_hash):
        proof["isolation"] = observation
        pid = observation["process"]["pid"]
        start = observation["process"]["startTicks"]
        process.stdin.write(b"cf03-timeout\n")
        process.stdin.flush()
        trigger = time.monotonic() + remaining(deadline, 2)
        while read_at(output, 32, offset) != b"cf03-ready\n":
            time.sleep(remaining(trigger, 0.02))
        children = Path(f"/proc/{pid}/task/{pid}/children").read_text().split()
        require(live(pid, start) and len(children) == 1, "cf03-live-ancestry")
        child = int(children[0])
        child_start, child_state = identity(child)
        require(child_state != "Z", "cf03-live-child")
        proof["observedProcesses"] = [{"pid": pid, "startTicks": start},
                                      {"pid": child, "startTicks": child_start}]
        try:
            process.wait(timeout=remaining(trigger, 2))
        except subprocess.TimeoutExpired:
            require(time.monotonic() >= trigger and live(pid, start) and live(child, child_start),
                    "cf03-expiry")
        else:
            raise RuntimeError("cf03-unexpected-exit")
        proof["deadlineObserved"] = True

        def verify_cleanup():
            horizon = time.monotonic() + 1
            while live(pid, start) or live(child, child_start):
                time.sleep(remaining(horizon, 0.02))
            require(global_policy() == ("Y", "1") and protected_snapshot() == protected,
                    "cf03-global-integrity")
            require(snapshot(root) == initial and hashlib.sha256(canary.read_bytes()).hexdigest() == secret_hash,
                    "cf03-fixture-integrity")
            proof["finalIntegrity"] = True
            proof["observedProcessesExited"] = True

        raise ObservedExpiry(verify_cleanup)

    try:
        try:
            correct_fixture(observe_deadline)
        except ObservedExpiry:
            require(proof.get("finalIntegrity") is True, "cf03-missing-witness")
        else:
            raise RuntimeError("cf03-no-expiry")
        output_directory = evidence_path.parent
        require(all(not (output_directory / name).exists() for name in
                    ("manifest.json", "candidate.bundle")), "cf03-unexpected-handoff")
        proof["passed"] = True
    finally:
        with evidence_path.open("x") as stream:
            json.dump(proof, stream, sort_keys=True)


if __name__ == "__main__":
    exercise()
