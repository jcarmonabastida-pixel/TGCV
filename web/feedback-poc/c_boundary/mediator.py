"""Fail-closed Responses mediator for the pinned C protocol.

Only completed, validated items are emitted to Codex. By default forwards only
to a loopback endpoint. Real inference requires an explicit bootstrap mode.
"""
from http.client import HTTPConnection, HTTPSConnection
from http.server import BaseHTTPRequestHandler, HTTPServer
import hmac
import json
import re
import ssl
import sys
import time

from protocol import EXPECTED_WITNESS, MAX_CALLS, MAX_HTTP, MAX_SSE, MODEL, NAMESPACE, TOOL, Rejected, json_load, operation, require

ITEM_TYPES = {"tool_search_call", "function_call", "message", "reasoning"}
from budget import Budget

SAFE_EVENTS = {
    "response.created", "response.in_progress", "response.output_item.added",
    "response.content_part.added", "response.content_part.done",
    "response.output_text.delta", "response.output_text.done",
    "response.function_call_arguments.delta", "response.function_call_arguments.done",
    "response.reasoning_summary_part.added", "response.reasoning_summary_part.done",
    "response.reasoning_summary_text.delta", "response.reasoning_summary_text.done",
    "response.output_item.done", "response.completed",
}
ITEM_ID = re.compile(r"[A-Za-z0-9_-]{1,128}")


def text(value, limit=65536):
    require(type(value) is str and len(value) <= limit, "invalid-text")
    return value


def identifier(value):
    require(type(value) is str and ITEM_ID.fullmatch(value), "invalid-id")
    return value


def output_item(raw):
    kind = raw["type"]
    require(raw.get("status", "completed") in ("completed", None), "item-status")
    if kind == "tool_search_call":
        arguments = raw["arguments"]
        require(raw["execution"] == "client" and type(arguments) is dict
                and set(arguments) <= {"query", "limit"} and bool(text(arguments["query"], 256)),
                "search-schema")
        if "limit" in arguments:
            require(type(arguments["limit"]) is int and 1 <= arguments["limit"] <= 8, "search-limit")
        return {"type": kind, "call_id": identifier(raw["call_id"]),
                "execution": "client", "arguments": arguments, "status": "completed"}
    if kind == "function_call":
        require((raw.get("namespace"), raw.get("name")) == (NAMESPACE, TOOL), "tool-not-allowed")
        args = json_load(text(raw["arguments"], 256))
        operation(args)
        result = {"type": kind, "call_id": identifier(raw["call_id"]), "status": "completed",
                  "namespace": NAMESPACE, "name": TOOL, "arguments": json.dumps(args)}
    elif kind == "message":
        require(raw["role"] == "assistant" and isinstance(raw["content"], list)
                and 0 < len(raw["content"]) <= 4, "message-role")
        content = []
        for part in raw["content"]:
            require(part["type"] == "output_text", "message-part")
            content.append({"type": "output_text", "text": text(part["text"]), "annotations": []})
        result = {"type": kind, "role": "assistant", "status": "completed", "content": content}
    elif kind == "reasoning":
        summary = raw.get("summary", [])
        require(isinstance(summary, list) and len(summary) <= 8, "reasoning-summary")
        result = {"type": kind, "summary": [
            {"type": "summary_text", "text": text(part["text"], 4096)} for part in summary
            if part["type"] == "summary_text"]}
        require(len(result["summary"]) == len(summary), "reasoning-part")
        if raw.get("encrypted_content") is not None:
            result["encrypted_content"] = text(raw["encrypted_content"], 65536)
    else:
        raise ValueError("unapproved-item")
    result["id"] = identifier(raw["id"])
    return result


def validated_sse(wire):
    require(0 < len(wire) <= MAX_SSE, "sse-size")
    normalized = wire.replace(b"\r\n", b"\n")
    require(normalized.endswith(b"\n\n"), "sse-truncated")
    frames = normalized[:-2].split(b"\n\n")
    require(0 < len(frames) <= 2048, "sse-frame-count")
    done = []
    completed = None
    for index, frame in enumerate(frames):
        if frame == b"data: [DONE]":
            require(completed is not None and index == len(frames) - 1, "sse-trailer")
            continue
        require(completed is None, "sse-after-terminal")
        data_lines = []
        for line in frame.split(b"\n"):
            if line.startswith(b"data:"):
                data_lines.append(line[5:].lstrip(b" "))
            elif not (line.startswith(b":") or line.startswith(b"event:")):
                raise ValueError("sse-field")
        ev = json_load(b"\n".join(data_lines))
        kind = ev["type"]
        require(kind in SAFE_EVENTS, "sse-event-not-allowed")
        if kind == "response.output_item.added":
            require(ev["item"]["type"] in ITEM_TYPES, "unapproved-item")
        if kind == "response.output_item.done":
            require(ev.get("output_index") == len(done), "sse-item-order")
            done.append(output_item(ev["item"]))
        elif kind == "response.completed":
            response = ev["response"]
            require(response.get("status") == "completed", "response-status")
            require([output_item(item) for item in response["output"]] == done, "sse-item-mismatch")
            completed = {"id": identifier(response["id"]), "object": "response",
                         "status": "completed", "output": done}
            usage = response.get("usage")
            if usage is not None:
                completed["usage"] = {}
                for key in ("input_tokens", "output_tokens", "total_tokens"):
                    require(type(usage[key]) is int and 0 <= usage[key] <= 2_000_000, "usage")
                    completed["usage"][key] = usage[key]
                for field, key in (("input_tokens_details", "cached_tokens"),
                                   ("output_tokens_details", "reasoning_tokens")):
                    if usage.get(field) is not None:
                        count = usage[field][key]
                        require(type(count) is int and 0 <= count <= 2_000_000, "usage-detail")
                        completed["usage"][field] = {key: count}
    require(completed is not None and 0 < len(done) <= 5, "sse-no-terminal-output")
    actionable = [i for i in done if i["type"] != "reasoning"]
    require(len(actionable) == 1, "sse-multiple-actions")
    return completed, actionable[0]


def validate_content(parts):
    if isinstance(parts, str):
        return text(parts)
    require(isinstance(parts, list) and len(parts) <= 32, "input-content")
    clean = []
    for part in parts:
        require(part["type"] in ("input_text", "output_text"), "input-media")
        clean.append({"type": part["type"], "text": text(part["text"])})
    return clean


def worker_output(value, source):
    parts = validate_content(value)
    require(isinstance(parts, list) and len(parts) == 2, "broker-unverified")
    require(re.fullmatch(r"Wall time: [0-9.]+ seconds\nOutput:", parts[0]["text"]),
            "broker-output-envelope")
    try:
        witness = json_load(parts[1]["text"])
    except ValueError as exc:
        # Fixed marker from the local broker, consumed here instead of being sent upstream.
        if parts[1]["text"] == "PT0 broker linux-002-policy-unavailable":
            raise Rejected("broker-linux-policy-unavailable") from None
        raise Rejected("broker-unverified") from exc
    offset = operation(json_load(source["arguments"]))
    require(type(witness) is dict and witness.keys() == {"offset", "hex", "more", "isolation"}
            and witness["isolation"] == EXPECTED_WITNESS
            and type(witness["offset"]) is int and witness["offset"] == offset
            and type(witness["more"]) is bool and type(witness["hex"]) is str
            and re.fullmatch(r"(?:[a-f0-9]{2}){0,96}", witness["hex"]), "broker-witness")
    return [{"type": "input_text", "text": json.dumps(witness, sort_keys=True)}]


class Session:
    def __init__(self):
        self.last = None
        self.calls = 0
        self.turns = 0
        self.discovered = False
        self.terminal = False
        self.used_ids = set()
        self.history = {}
        self.outputs = {}

    def prepare(self, request):
        require(not self.terminal and self.turns < MAX_CALLS + 2, "session-closed")
        require(request.get("model") == MODEL and request.get("stream") is True
                and request.get("store") is False and "previous_response_id" not in request,
                "request-model-or-session")
        entries = request["input"]
        require(isinstance(entries, list) and 0 < len(entries) <= 64, "input-limit")
        clean_input = []
        expected_output = False
        for item in entries:
            kind = item.get("type")
            if kind == "message":
                require(item["role"] in ("user", "developer", "system", "assistant"), "input-role")
                clean_input.append({"type": kind, "role": item["role"],
                                    "content": validate_content(item["content"])})
            elif kind in ("reasoning", "function_call", "tool_search_call"):
                if kind == "function_call" and "id" not in item:
                    prior = self.history.get(item.get("call_id"), {})
                    item = item | {"id": prior.get("id")}
                clean = output_item(item)
                key = clean.get("call_id") or clean.get("id")
                require(self.history.get(key) == clean, "history-mismatch")
                clean_input.append(clean)
            elif kind in ("tool_search_output", "function_call_output"):
                call_id = identifier(item["call_id"])
                source = self.history.get(call_id)
                require(source is not None and source["type"] ==
                        ("tool_search_call" if kind == "tool_search_output" else "function_call"), "output-call")
                if kind == "tool_search_output":
                    tools = item["tools"]
                    require(len(tools) == 1 and (tools[0].get("type"), tools[0].get("name")) ==
                            ("namespace", NAMESPACE) and len(tools[0]["tools"]) == 1
                            and tools[0]["tools"][0].get("name") == TOOL, "discovered-namespace")
                    from protocol import TOOL_SCHEMA
                    clean = {"type": kind, "call_id": call_id, "status": "completed", "execution": "client",
                             "tools": [{"type": "namespace", "name": NAMESPACE,
                                        "description": "Reviewed LINUX-002 broker",
                                        "tools": [{"type": "function", "name": TOOL,
                                                   "description": TOOL_SCHEMA["description"],
                                                   "parameters": TOOL_SCHEMA["inputSchema"]}]}]}
                else:
                    clean = {"type": kind, "call_id": call_id, "output": worker_output(item["output"], source)}
                old = self.outputs.setdefault(call_id, clean)
                require(old == clean, "changed-tool-output")
                expected_output |= self.last is not None and call_id == self.last.get("call_id")
                clean_input.append(clean)
            else:
                raise ValueError("request-item-not-allowed")
        if self.last is not None:
            require(expected_output, "missing-latest-tool-output")
        return {"model": MODEL, "input": clean_input, "stream": True, "store": False,
                "parallel_tool_calls": False, "tool_choice": "auto",
                "tools": [{"type": "tool_search"}], "include": ["reasoning.encrypted_content"],
                "max_output_tokens": 4096}

    def accept(self, wire, budget=None):
        completed, action = validated_sse(wire)
        if budget is not None:
            budget.record(completed.get("usage"))
        kind = action["type"]
        if kind == "tool_search_call":
            require(not self.discovered, "duplicate-discovery")
            self.discovered = True
        elif kind == "function_call":
            require(self.discovered and self.calls < MAX_CALLS, "tool-before-discovery-or-budget")
            self.calls += 1
        else:
            require(self.calls > 0, "missing-broker-call")
            self.terminal = True
        for item in completed["output"]:
            key = item.get("call_id") or item["id"]
            require(key not in self.used_ids, "repeated-output-id")
            self.used_ids.add(key)
            self.history[key] = item
        self.last = action
        self.turns += 1
        events = [{"type": "response.output_item.done", "output_index": index, "item": item}
                  for index, item in enumerate(completed["output"])]
        events.append({"type": "response.completed", "response": completed})
        return b"".join(b"data: " + json.dumps(event).encode() + b"\n\n" for event in events)


def make_tls_context():
    context = ssl.create_default_context()
    context.minimum_version = ssl.TLSVersion.TLSv1_2
    return context


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *_):
        pass

    def setup(self):
        super().setup()
        self.connection.settimeout(8)

    def do_POST(self):
        server = self.server
        try:
            require(time.monotonic() < server.deadline and self.path == "/v1/responses"
                    and self.headers.get("Transfer-Encoding") is None
                    and self.headers.get("Content-Type", "").split(";")[0] == "application/json"
                    and hmac.compare_digest(self.headers.get("Authorization", ""),
                                            "Bearer " + server.session_token), "transport")
            lengths = self.headers.get_all("Content-Length")
            require(lengths is not None and len(lengths) == 1
                    and lengths[0].isdigit() and 0 < int(lengths[0]) <= MAX_HTTP, "request-size")
            request = server.session.prepare(json_load(self.rfile.read(int(lengths[0]))))
            wire_request = json.dumps(request).encode()
            if server.budget is not None:
                server.budget.before_request(wire_request)
            conn = (HTTPSConnection("api.openai.com", 443, timeout=8, context=server.tls) if server.production
                    else HTTPConnection("127.0.0.1", server.upstream_port, timeout=8))
            try:
                conn.request("POST", "/v1/responses", wire_request,
                             {"Authorization": "Bearer " + server.inference_bearer,
                              "Content-Type": "application/json", "Accept": "text/event-stream"})
                response = conn.getresponse()
                require(response.status not in (401, 403, 429), "upstream-auth-or-rate-limit")
                require(response.status == 200 and
                        response.getheader("Content-Type", "").split(";")[0] == "text/event-stream",
                        "upstream-status-or-type")
                chunks = bytearray()
                while True:
                    require(time.monotonic() < server.deadline, "response-deadline")
                    chunk = response.read1(min(8192, MAX_SSE + 1 - len(chunks)))
                    if not chunk:
                        break
                    chunks.extend(chunk)
                    require(len(chunks) <= MAX_SSE, "sse-size")
                wire = server.session.accept(bytes(chunks), server.budget)
                if server.budget is not None:
                    print(json.dumps({"usage": server.budget.evidence(),
                                      "complete": server.session.terminal}), flush=True)
            finally:
                conn.close()
        except (ValueError, KeyError, TypeError, AttributeError, OSError) as exc:
            code = str(exc) if isinstance(exc, Rejected) and re.fullmatch(r"[a-z-]+", str(exc)) else type(exc).__name__
            print("PT0 mediator refused (" + code + ")", file=sys.stderr, flush=True)
            server.session.terminal = True
            if server.budget is not None:
                print(json.dumps({"usage": server.budget.evidence(), "complete": False,
                                  "stop": code}), flush=True)
            self.send_error(400, "PT0 boundary refused")
            return
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.send_header("Content-Length", str(len(wire)))
        self.end_headers()
        self.wfile.write(wire)


def main():
    # Separate stdin pipe owned by the trusted bootstrap, never inherited by the CLI/broker.
    # J02 must explicitly select production mode after case admission. Offline tests
    # never start that path with an actual provider or credential.
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--production", action="store_true")
    args = parser.parse_args()
    setup = json_load(sys.stdin.buffer.readline(4097))
    keys = {"session_token", "inference_bearer"}
    require(setup.keys() == (keys | {"signed_budget", "economic_digest", "case", "head_sha", "dispatch_nonce"} if args.production else keys | {"upstream_port"})
            and len(text(setup["session_token"], 512)) >= 16
            and len(text(setup["inference_bearer"], 512)) >= 16
            and setup["session_token"] != setup["inference_bearer"], "bootstrap-schema")
    if not args.production:
        require(type(setup["upstream_port"]) is int and 1 <= setup["upstream_port"] <= 65535
                and setup["inference_bearer"].startswith("pt0-fake-"), "offline-bootstrap")
    budget = None
    if args.production:
        from pathlib import Path
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "c_operational"))
        from economic_receipt import verify
        amounts, digest = verify(setup["signed_budget"], setup["case"], setup["head_sha"],
                                 setup["dispatch_nonce"], min_remaining=90)
        require(digest == setup["economic_digest"], "economic-admission-digest")
        budget = Budget(amounts)
    with HTTPServer(("127.0.0.1", 0), Handler) as server:
        server.production = args.production
        server.budget = budget
        server.tls = make_tls_context() if args.production else None
        server.session = Session()
        server.deadline = time.monotonic() + 90
        server.session_token = setup["session_token"]
        server.inference_bearer = setup["inference_bearer"]
        server.upstream_port = setup.get("upstream_port")
        print(json.dumps({"port": server.server_port}), flush=True)
        server.serve_forever()


if __name__ == "__main__":
    main()
