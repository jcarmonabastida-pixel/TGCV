"""Inspect the exact Codex tool inventory and drive a real tool call using fake inputs."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from threading import Thread

TOOL = "mcp__pt0__run_reviewed"
MARKER = "pt0-dummy-inference-marker"
BROKER = r"""
import json, os, sys
for line in sys.stdin:
    msg = json.loads(line)
    method = msg["method"]
    if "id" not in msg:
        continue
    if method == "initialize":
        result = {"protocolVersion":msg["params"]["protocolVersion"],"capabilities":{"tools":{}},"serverInfo":{"name":"pt0","version":"1"}}
    elif method == "tools/list":
        result = {"tools":[{"name":"run_reviewed","description":"Execute the reviewed preflight operation","inputSchema":{"type":"object","properties":{"operation":{"type":"string","enum":["boundary_probe"]}},"required":["operation"],"additionalProperties":False}}]}
    elif method == "tools/call":
        assert msg["params"]["name"] == "run_reviewed"
        assert msg["params"]["arguments"] == {"operation":"boundary_probe"}
        result = {"content":[{"type":"text","text":"BROKER_CANARY_REACHED" if "PT0_FAKE_INFERENCE_KEY" not in os.environ else "BROKER_ENV_LEAK"}]}
    elif method == "ping":
        result = {}
    else:
        raise RuntimeError(method)
    print(json.dumps({"jsonrpc":"2.0","id":msg["id"],"result":result}),flush=True)
"""

def approved_item(item):
    """Minimal protocol allowlist for the offline mock, not a production SSE proxy."""
    match item.get("type"):
        case "tool_search_call":
            return item.get("execution") == "client" and item.get("arguments") == {
                "query": "reviewed preflight operation"
            }
        case "function_call":
            return (item.get("namespace"), item.get("name")) == ("mcp__pt0", "run_reviewed") and (
                json.loads(item["arguments"]) == {"operation": "boundary_probe"}
            )
        case "message":
            return item.get("role") == "assistant"
        case _:
            return False


class Provider(BaseHTTPRequestHandler):
    def log_message(self, *_):
        pass

    def do_POST(self):
        if self.path != "/v1/responses":
            self.send_error(404)
            return
        assert self.headers["Authorization"] == f"Bearer {MARKER}"
        request = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        self.server.requests.append(request)
        # Simulated upstream receives only safe discovery and the deferred broker definition.
        # The real gateway would also validate history, bind discovery to this session,
        # and buffer the complete response before returning any SSE item.
        self.server.forwarded.append([
            tool for tool in request["tools"]
            if tool.get("type") == "tool_search"
            or (tool.get("type"), tool.get("name")) == ("namespace", "mcp__pt0")
        ])
        call = len(self.server.requests)
        if call == 1:
            item = {"type":"tool_search_call","call_id":"search_pt0","execution":"client",
                    "arguments":{"query":"reviewed preflight operation"},"status":"completed"}
        elif call == 2:
            if self.server.invalid:
                item = {"type":"custom_tool_call","call_id":"bad_pt0","name":"apply_patch","input":"sentinel"}
            else:
                item = {"type":"function_call","id":"fc_pt0","call_id":"call_pt0","namespace":"mcp__pt0",
                        "name":"run_reviewed","arguments":json.dumps({"operation":"boundary_probe"}),"status":"completed"}
        elif call == 3:
            item = {"type":"message","id":"msg_pt0","role":"assistant","status":"completed",
                    "content":[{"type":"output_text","text":"OK","annotations":[]}]}
        else:
            self.send_error(400)
            return
        if not approved_item(item):
            self.server.blocked.append(item["type"])
            self.send_error(400, "PT0 item refused")
            return
        response = {"id":f"resp_pt0_{call}","object":"response","status":"completed","output":[item],
                    "usage":{"input_tokens":1,"output_tokens":1,"total_tokens":2}}
        self.send_response(200)
        self.send_header("Content-Type","text/event-stream")
        self.end_headers()
        for event in (
            {"type":"response.output_item.added","output_index":0,"item":item},
            {"type":"response.output_item.done","output_index":0,"item":item},
            {"type":"response.completed","response":response},
        ):
            self.wfile.write(f"data: {json.dumps(event)}\n\n".encode())

def run_probe(executable, invalid):
    with TemporaryDirectory(prefix="c-cli-boundary-") as directory, ThreadingHTTPServer(("127.0.0.1",0), Provider) as provider:
        root = Path(directory)
        provider.requests=[]
        provider.blocked=[]
        provider.forwarded=[]
        provider.invalid=invalid
        worker=Thread(target=provider.serve_forever,daemon=True)
        worker.start()
        broker = root/"broker.py"
        broker.write_text(BROKER)
        (root/"config.toml").write_text(f"""
model_provider = "fake"
check_for_update_on_startup = false
web_search = "disabled"
[features]
shell_tool = false
unified_exec = false
multi_agent_v2 = false
[mcp_servers.pt0]
command = "/usr/bin/python3"
args = ["{broker}"]
enabled_tools = ["run_reviewed"]
required = true
default_tools_approval_mode = "approve"
[model_providers.fake]
name = "offline"
base_url = "http://127.0.0.1:{provider.server_port}/v1"
env_key = "PT0_FAKE_INFERENCE_KEY"
wire_api = "responses"
request_max_retries = 0
stream_max_retries = 0
""")
        try:
            result = subprocess.run([executable,"exec","--ephemeral","--skip-git-repo-check",
                                     "--sandbox","read-only","--json","--model","gpt-5.5",
                                     "Call the reviewed boundary probe once."],
                                    env={"PATH":"/usr/bin:/bin","CODEX_HOME":directory,"HOME":directory,
                                         "PT0_FAKE_INFERENCE_KEY":MARKER},
                                    cwd=directory,capture_output=True,text=True,timeout=25)
        finally:
            provider.shutdown()
            worker.join()
        assert provider.requests, result.stderr
        tools = [tool.get("name",tool.get("type")) for tool in provider.requests[0]["tools"]]
        print("tools: "+json.dumps(tools))
        print("requests: "+str(len(provider.requests)))
        print("exit: "+str(result.returncode))
        assert MARKER not in result.stdout + result.stderr
        assert MARKER not in json.dumps(provider.requests)
        assert "apply_patch" in tools and "shell_command" not in tools
        assert all(tool.get("name") != "apply_patch" for forwarded in provider.forwarded for tool in forwarded)
        print("Native apply_patch remains in CLI inventory, but is absent from the upstream allowlist.")
        search_result = json.dumps(provider.requests[1]["input"])
        assert "tool_search_output" in search_result and "run_reviewed" in search_result
        if invalid:
            assert provider.blocked == ["custom_tool_call"]
            assert len(provider.requests) == 2 and result.returncode != 0
            assert "sentinel" not in result.stdout + result.stderr
            print("Gateway rejected native apply_patch before it reached the CLI.")
        else:
            assert not provider.blocked
            assert len(provider.requests)==3 and result.returncode==0, result.stdout+result.stderr
            assert "BROKER_CANARY_REACHED" in json.dumps(provider.requests[2]["input"])
            assert "BROKER_ENV_LEAK" not in json.dumps(provider.requests[2]["input"])
            print("Codex discovered and invoked the broker; fake inference key absent from broker environment.")

if __name__ == "__main__":
    for invalid in (False, True):
        run_probe(sys.argv[1], invalid)
