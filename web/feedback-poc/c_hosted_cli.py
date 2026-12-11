from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import sys
import subprocess
from tempfile import TemporaryDirectory
from threading import Thread

class Reject(BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path != "/v1/responses":
            self.send_error(404)
            return
        self.server.requests += 1
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        self.server.matches += (
            self.headers.get("Authorization") == "Bearer synthetic-only"
            and body.get("model") == "gpt-5.5"
        )
        self.send_response(self.server.code)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(b'{"error":{"message":"Synthetic preflight rejection"}}')

    def log_message(self, *_):
        pass

for code in (429,):
    with TemporaryDirectory() as directory, ThreadingHTTPServer(("127.0.0.1", 0), Reject) as endpoint:
        endpoint.requests = 0
        endpoint.matches = 0
        endpoint.code = code
        worker = Thread(target=endpoint.serve_forever, daemon=True)
        worker.start()
        folder = Path(directory)
        (folder / "config.toml").write_text(f'''model_provider = "isolated_probe"
check_for_update_on_startup = false
[model_providers.isolated_probe]
name = "Isolated preflight"
base_url = "http://127.0.0.1:{endpoint.server_port}/v1"
env_key = "TGCV_DUMMY_KEY"
wire_api = "responses"
request_max_retries = 0
stream_max_retries = 0
''')
        args = [sys.argv[1], "exec", "--ephemeral", "--skip-git-repo-check",
                "--sandbox", "read-only", "--json", "--model", "gpt-5.5", "Return READY."]
        env = {"HOME": directory, "CODEX_HOME": directory, "PATH": "/usr/bin:/bin",
               "TGCV_DUMMY_KEY": "synthetic-only"}
        try:
            result = subprocess.run(args, cwd=directory, env=env, capture_output=True, timeout=20)
            error_detected = str(code).encode() in result.stdout + result.stderr
            print(f"HTTP {code}: rc={result.returncode} requests={endpoint.requests} status_recorded={error_detected}")
            assert endpoint.requests == endpoint.matches == 1
            assert result.returncode != 0
            assert code == 500 or error_detected
            assert b"synthetic-only" not in result.stdout + result.stderr
        finally:
            endpoint.shutdown()
            worker.join()
