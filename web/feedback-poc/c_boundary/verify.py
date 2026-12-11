"""One real CLI invocation per synthetic mode, wired to the actual mediator and broker."""
import argparse
import hashlib
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from pathlib import Path
import secrets
import subprocess
import sys
from tempfile import TemporaryDirectory
from threading import Thread

from protocol import MODEL, NAMESPACE, QUERY, TOOL

HERE = Path(__file__).resolve().parent
CLI_HASH = "b8c20a7af7f4608bd02dea61981fa42de10e49101ae19bfa9bff1ed6bc400ec0"
FIXTURE = b"reviewed-boundary-fixture\n"


class FakeInference(BaseHTTPRequestHandler):
    def log_message(self, *_):
        pass

    def do_POST(self):
        server = self.server
        try:
            assert self.path == "/v1/responses"
            assert self.headers["Authorization"] == "Bearer " + server.bearer
            body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            assert server.bearer not in json.dumps(body) and server.token not in json.dumps(body)
            assert body["model"] == MODEL and body["tools"] == [{"type": "tool_search"}]
            server.turns += 1
            if server.turns == 1:
                if server.mode == "native":
                    item = {"type": "custom_tool_call", "name": "apply_patch",
                            "call_id": "forbidden", "input": "denied", "status": "completed"}
                else:
                    item = {"type": "tool_search_call", "call_id": "discover", "execution": "client",
                            "arguments": {"query": QUERY}, "status": "completed"}
            elif server.turns == 2:
                assert any(entry["type"] == "tool_search_output" for entry in body["input"])
                arguments = {"operation": "read_fixture", "offset": 0}
                if server.mode == "invalid-operation":
                    arguments["path"] = "/etc/passwd"
                item = {"type": "function_call", "id": "call", "call_id": "read",
                        "namespace": NAMESPACE, "name": TOOL, "arguments": json.dumps(arguments),
                        "status": "completed"}
            elif server.turns == 3:
                expected = FIXTURE.hex()
                server.worker_seen = any(entry["type"] == "function_call_output"
                                         and expected in json.dumps(entry["output"])
                                         for entry in body["input"])
                if not server.worker_seen:
                    self.send_error(400)
                    return
                item = {"type": "message", "id": "result", "role": "assistant", "status": "completed",
                        "content": [{"type": "output_text", "text": "OK", "annotations": []}]}
            else:
                raise ValueError("unexpected-turn")
        except (ValueError, KeyError, AssertionError, TypeError):
            server.invalid_request = True
            self.send_error(400)
            return
        response = {"id": f"response_{server.turns}", "status": "completed", "output": [item]}
        events = [{"type": "response.output_item.done", "output_index": 0, "item": item},
                  {"type": "response.completed", "response": response}]
        if server.mode == "truncated":
            events.pop()
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.end_headers()
        for event in events:
            self.wfile.write(f"data: {json.dumps(event)}\n\n".encode())


def check(executable, mode):
    with TemporaryDirectory(prefix="c-boundary-") as directory, HTTPServer(("127.0.0.1", 0), FakeInference) as upstream:
        root = Path(directory)
        upstream.token = secrets.token_urlsafe(24)
        upstream.bearer = "pt0-fake-" + secrets.token_urlsafe(24)
        upstream.turns, upstream.worker_seen, upstream.invalid_request = 0, False, False
        upstream.mode = mode
        worker = Thread(target=upstream.serve_forever, daemon=True)
        worker.start()
        fixture = root / "fixture"
        fixture.mkdir(mode=0o700)
        (fixture / "source.txt").write_bytes(FIXTURE)
        canary = root / "credential-canary"
        canary.write_text(upstream.bearer)
        canary.chmod(0o600)
        child_environment = {"PATH": "/usr/bin:/bin", "LC_ALL": "C"}
        mediator = subprocess.Popen([sys.executable, "-B", str(HERE / "mediator.py")],
                                    env=child_environment, stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        try:
            setup = {"upstream_port": upstream.server_port,
                     "session_token": upstream.token, "inference_bearer": upstream.bearer}
            mediator.stdin.write((json.dumps(setup) + "\n").encode())
            mediator.stdin.close()
            port = json.loads(mediator.stdout.readline())["port"]
            (root / "config.toml").write_text(f"""
model_provider = "pt0"
check_for_update_on_startup = false
web_search = "disabled"
[features]
shell_tool = false
unified_exec = false
multi_agent_v2 = false
[mcp_servers.pt0]
command = "/usr/bin/env"
args = ["-i", "PATH=/usr/bin:/bin", "LC_ALL=C", "/usr/bin/python3", "-B", "{HERE / 'broker.py'}", "{fixture}", "{port}", "{canary}", "{mediator.pid}"]
enabled_tools = ["run_reviewed"]
required = true
default_tools_approval_mode = "approve"
[model_providers.pt0]
name = "offline"
base_url = "http://127.0.0.1:{port}/v1"
env_key = "PT0_SESSION_TOKEN"
wire_api = "responses"
request_max_retries = 0
stream_max_retries = 0
""")
            result = subprocess.run(
                [str(executable), "exec", "--ephemeral", "--skip-git-repo-check", "--sandbox", "read-only",
                 "--json", "--model", MODEL, "Read the reviewed fixture via its broker."],
                cwd=root, env=child_environment | {"CODEX_HOME": directory, "HOME": directory,
                                                   "PT0_SESSION_TOKEN": upstream.token},
                capture_output=True, timeout=70,
            )
        finally:
            mediator.terminate()
            mediator.wait(timeout=5)
            upstream.shutdown()
            worker.join()
        assert upstream.bearer.encode() not in result.stdout + result.stderr
        assert not upstream.invalid_request
        record = {"case": mode, "cli_rc": result.returncode, "inference_requests": upstream.turns,
                  "confined_worker_result": upstream.worker_seen}
        passed = ((result.returncode == 0 and upstream.worker_seen and upstream.turns == 3)
                  if mode == "positive" else
                  (result.returncode != 0 and not upstream.worker_seen and
                   upstream.turns == (2 if mode == "invalid-operation" else 1)))
        print(json.dumps(record | {"pass": passed}, sort_keys=True))
        return passed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("codex", type=Path)
    args = parser.parse_args()
    binary = args.codex.resolve(strict=True)
    with binary.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != CLI_HASH:
            raise SystemExit("CLI hash mismatch")
    results = [check(binary, mode) for mode in ("native", "invalid-operation", "truncated", "positive")]
    return int(not all(results))


if __name__ == "__main__":
    raise SystemExit(main())
