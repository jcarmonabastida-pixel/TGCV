"""Observe the synthetic command boundary with the existing LINUX-002 launcher."""
import json
import os
from pathlib import Path

from b_sandbox import correct_fixture

proof = correct_fixture()
assert proof["environmentKeys"] == ["LC_ALL", "PATH", "PWD"]
assert proof["inheritedDescriptors"] == [0, 1, 2]
assert proof["protectedResourcesAbsent"] and proof["protectedCanaryUnchanged"]
assert proof["networkNamespaceIsolated"] and proof["hostNetworkPositiveControl"] and proof["hostListenerUnreached"]
output = Path(os.environ["RUNNER_TEMP"]) / "c-isolation.json"
output.write_text(json.dumps({
    "run": os.environ["GITHUB_RUN_ID"], "sha": os.environ["GITHUB_SHA"],
    "attempt": int(os.environ["GITHUB_RUN_ATTEMPT"]), "scope": "synthetic LINUX-002 child",
    "evidence": proof,
}, sort_keys=True))
