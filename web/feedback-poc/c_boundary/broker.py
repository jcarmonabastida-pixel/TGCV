"""Fixed MCP operation executor. Never receives an inference bearer or arbitrary argv."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time
from tempfile import TemporaryFile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from b_sandbox import (ENV, LINUX, child_lifetime, global_policy, managed_process,
                       observe, observed_process_exited, protected_snapshot, remaining, sealed_policy)
from protocol import EXPECTED_WITNESS, MAX_CALLS, TOOL, TOOL_SCHEMA, json_load, operation, require

MAX_BROKER_LINE = 8192


def run_confined(offset, fixture, port, canary, mediator_pid):
    for flag in (Path("/sys/module/apparmor/parameters/enabled"),
                 Path("/proc/sys/kernel/apparmor_restrict_unprivileged_userns")):
        require(flag.is_file(), "linux-002-policy-unavailable")
    require(global_policy() == ("Y", "1"), "linux-002-policy")
    source = fixture / "source.txt"
    require(source.is_file() and not source.is_symlink() and source.stat().st_size <= 65536,
            "fixture-file")
    require(list(fixture.iterdir()) == [source], "fixture-mount")
    old = hashlib.sha256(source.read_bytes()).digest()
    protected = protected_snapshot()
    worker = HERE / "worker.py"
    deadline = time.monotonic() + 15
    with TemporaryFile() as output, TemporaryFile() as error, sealed_policy() as (fd, digest):
        command = ["/usr/bin/bash", str(LINUX / "b_correct.sh"), str(fd), str(worker),
                   str(fixture), str(port), str(canary)]
        parent = os.getpid()
        with managed_process(command, stdin=subprocess.PIPE, stdout=output, stderr=error, env=ENV,
                             pass_fds=(fd,), preexec_fn=lambda: child_lifetime(parent)) as child:
            proof = observe(child, canary, fixture, fd, deadline, probe=worker)
            require(proof["seccompPolicySha256"] == digest, "seccomp-identity")
            witness = {"apparmor": proof["profile"], "seccomp": proof["seccompMode"],
                       "descriptors": proof["inheritedDescriptors"],
                       "network_isolated": proof["networkNamespaceIsolated"],
                       "protected_resources_absent": proof["protectedResourcesAbsent"]}
            require(witness == EXPECTED_WITNESS, "observer-witness")
            child.stdin.write((json.dumps([offset, mediator_pid]) + "\n").encode())
            child.stdin.flush()
            require(child.wait(timeout=remaining(deadline, 5)) == 0, "confined-worker-rejected")
        require(observed_process_exited(proof) and global_policy() == ("Y", "1"), "cleanup")
        require(hashlib.sha256(source.read_bytes()).digest() == old
                and protected_snapshot() == protected, "fixture-changed")
        raw = os.pread(output.fileno(), 1025, 0)
        require(0 < len(raw) <= 1024 and not os.fstat(error.fileno()).st_size, "worker-output")
        result = json_load(raw)
        require(type(result) is dict and result.keys() == {"offset", "hex", "more"}
                and result["offset"] == offset and type(result["more"]) is bool
                and type(result["hex"]) is str and len(bytes.fromhex(result["hex"])) <= 96,
                "worker-schema")
        return result | {"isolation": witness}


def main():
    fixture, port, canary, mediator_pid = sys.argv[1:]
    fixture = Path(fixture).resolve(strict=True)
    require(not any(key in os.environ for key in ("OPENAI_API_KEY", "PT0_SESSION_TOKEN",
                                                   "PT0_FAKE_INFERENCE_KEY")), "broker-environment")
    count = 0
    initialized = False
    while raw := sys.stdin.buffer.readline(MAX_BROKER_LINE + 1):
        msg = {}
        method = None
        try:
            require(len(raw) <= MAX_BROKER_LINE and raw.endswith(b"\n"), "rpc-size")
            msg = json_load(raw)
            require(msg.get("jsonrpc") == "2.0", "rpc-version")
            method = msg["method"]
            if method == "notifications/initialized" and "id" not in msg and initialized:
                continue
            request_id = msg["id"]
            require(type(request_id) in (str, int), "rpc-id")
            if method == "initialize" and not initialized:
                result = {"protocolVersion": msg["params"]["protocolVersion"],
                          "capabilities": {"tools": {}}, "serverInfo": {"name": "pt0", "version": "1"}}
                initialized = True
            elif method == "tools/list" and initialized:
                result = {"tools": [TOOL_SCHEMA]}
            elif method == "tools/call" and initialized:
                require(count < MAX_CALLS and msg["params"]["name"] == TOOL, "tool-budget-or-name")
                count += 1
                offset = operation(msg["params"]["arguments"])
                evidence = run_confined(offset, fixture, int(port), Path(canary), int(mediator_pid))
                result = {"content": [{"type": "text", "text": json.dumps(evidence, sort_keys=True)}]}
            else:
                raise ValueError("rpc-method")
            print(json.dumps({"jsonrpc": "2.0", "id": request_id, "result": result}), flush=True)
        except (ValueError, KeyError, TypeError, OSError, subprocess.SubprocessError) as error:
            # Close the pipe on failure. Never relay paths, arguments or exception details to the model.
            code = "linux-002-policy-unavailable" if str(error) == "linux-002-policy-unavailable" else type(error).__name__
            print("PT0 broker refused the operation (" + code + ")", file=sys.stderr)
            if method == "tools/call" and "id" in msg:
                print(json.dumps({"jsonrpc": "2.0", "id": msg["id"], "result": {
                    "isError": True, "content": [{"type": "text", "text": "PT0 broker " + code}],
                }}), flush=True)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
