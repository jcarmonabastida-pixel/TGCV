"""Fail-closed authorization against current canonical governance."""
import json
import subprocess
from pathlib import Path
from hashlib import sha256

BRANCH="refs/heads/research/c10-s-accessibility-value-prototype"
DECISION_PATH="00_GOVERNANCE/decisions/C10_S_DIRECT_ZT_CONFIRMATORY_AUTHORIZATION.json"

def verify_authorization(env,actual,provenance,budget):
    if (env.get("GITHUB_ACTIONS"),env.get("GITHUB_EVENT_NAME"),env.get("GITHUB_REF"),
        env.get("GITHUB_RUN_ATTEMPT"),env.get("GITHUB_REPOSITORY"))!=(
        "true","workflow_dispatch",BRANCH,"1","jcarmonabastida-pixel/TGCV"):
        raise PermissionError("not an eligible dispatch")
    event=json.loads(Path(env["GITHUB_EVENT_PATH"]).read_text())
    inputs=event.get("inputs",{})
    if inputs.get("confirm_confirmatory") not in ("true",True):
        raise PermissionError("explicit dispatch required")
    if inputs.get("expected_source_commit")!=actual["commit"] or env.get("GITHUB_SHA")!=actual["commit"]:
        raise PermissionError("dispatch commit mismatch")
    # Fetch current main from canonical origin, never trust caller-provided decision bytes.
    subprocess.run(["git","fetch","--no-tags","https://github.com/jcarmonabastida-pixel/TGCV.git",
        "refs/heads/main"],check=True,capture_output=True)
    raw=subprocess.check_output(["git","show","FETCH_HEAD:"+DECISION_PATH])
    decision=json.loads(raw)
    if decision.get("status")!="ACCEPTED" or decision.get("scope")!="C10-S-DIRECT-ZT-CONFIRMATORY":
        raise PermissionError("decision not accepted")
    if not env.get("GITHUB_RUN_ID") or decision.get("authorized_run_id")!=env["GITHUB_RUN_ID"]:
        raise PermissionError("authorization is bound to a single run")
    if inputs.get("decision_sha256")!=sha256(raw).hexdigest():
        raise PermissionError("decision digest mismatch")
    if decision.get("pins")!=actual or decision.get("audit_sha256")!=provenance.get("audit_sha256"):
        raise PermissionError("decision pins mismatch")
    if not isinstance(budget,int) or not 0<budget<=21600 or decision.get("maximum_wall_seconds")!=budget:
        raise PermissionError("budget mismatch")
    return decision
