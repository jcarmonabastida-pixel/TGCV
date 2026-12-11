"""Produce one deterministic synthetic proposal for the terminal delivery preflight."""
import hashlib
import json
import os
from pathlib import Path

BASE = "fc7e9a939fb3757e4ddf440aa79142f79e9cfd84"
directory = Path(os.environ["RUNNER_TEMP"]) / "c-proposal"
directory.mkdir()
patch = Path(__file__).with_name("c-hosted-delivery.patch").read_bytes()
(directory / "proposal.patch").write_bytes(patch)
manifest = {"run_id": int(os.environ["GITHUB_RUN_ID"]), "attempt": 1,
            "head_sha": os.environ["GITHUB_SHA"], "base_sha": BASE,
            "patch_sha256": hashlib.sha256(patch).hexdigest()}
(directory / "manifest.json").write_text(json.dumps(manifest, sort_keys=True, separators=(",", ":")))
