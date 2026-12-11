from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from threading import Thread

class Reject(BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path != "/v1/responses":
            self.send_error(404)
            return
        self.server.requests += 1
        self.rfile.read(int(self.headers["Content-Length"]))
        self.send_response(self.server.code)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(b'{"error":{"message":"Synthetic preflight rejection"}}')

    def log_message(self, *_):
        pass

for code in (401, 403, 429):
    with TemporaryDirectory() as directory, ThreadingHTTPServer(("127.0.0.1", 0), Reject) as endpoint:
        endpoint.requests = 0
        endpoint.code = code
        worker = Thread(target=endpoint.serve_forever, daemon=True)
        worker.start()
        folder = Path(directory)
        (folder / "config.toml").write_text(f'''model_provider = "isolated_probe"
[model_providers.isolated_probe]
name = "Isolated preflight"
base_url = "http://127.0.0.1:{endpoint.server_port}/v1"
env_key = "TGCV_DUMMY_KEY"
wire_api = "responses"
request_max_retries = 0
stream_max_retries = 0
''')
        args = ["/opt/codex/bin/codex", "exec", "--ephemeral", "--skip-git-repo-check",
                "--sandbox", "read-only", "--json", "--model", "synthetic-placeholder", "Return READY."]
        env = {"HOME": directory, "CODEX_HOME": directory, "PATH": "/usr/bin:/bin",
               "TGCV_DUMMY_KEY": "synthetic-only"}
        try:
            result = subprocess.run(args, cwd=directory, env=env, capture_output=True, timeout=20)
            error_detected = str(code).encode() in result.stdout + result.stderr
            print(f"HTTP {code}: rc={result.returncode} requests={endpoint.requests} status_recorded={error_detected}")
            if endpoint.requests != 1 or result.returncode == 0:
                print((result.stdout + result.stderr).decode(errors="replace")[-2000:])
        finally:
            endpoint.shutdown()
            worker.join()
