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
    if inputs.get("decision_sha256")!=sha256(raw).hexdigest():
        raise PermissionError("decision digest mismatch")
    if decision.get("pins")!=actual or decision.get("audit_sha256")!=provenance.get("audit_sha256"):
        raise PermissionError("decision pins mismatch")
    if not isinstance(budget,int) or not 0<budget<=21600 or decision.get("maximum_wall_seconds")!=budget:
        raise PermissionError("budget mismatch")
    return decision

def _marker(env,commit):
    event=json.loads(Path(env["GITHUB_EVENT_PATH"]).read_text())
    digest=event["inputs"]["decision_sha256"]
    run=env.get("GITHUB_RUN_ID","")
    if len(digest)!=64 or any(c not in "0123456789abcdef" for c in digest):
        raise PermissionError("invalid decision digest")
    if not run.isdecimal() or env.get("GITHUB_RUN_ATTEMPT")!="1":
        raise PermissionError("invalid run ownership")
    name="c10s-confirmatory-consumed-"+digest
    message=json.dumps({"decision_sha256":digest,"run_id":run,"attempt":"1","commit":commit},sort_keys=True)
    return name,message

def _api(env,path,data=None):
    import urllib.request
    req=urllib.request.Request(
        "https://api.github.com/repos/jcarmonabastida-pixel/TGCV/git/"+path,
        data=None if data is None else json.dumps(data).encode(),
        headers={"Authorization":"Bearer "+env["GITHUB_TOKEN"],
                 "Accept":"application/vnd.github+json","Content-Type":"application/json"},
        method="GET" if data is None else "POST")
    with urllib.request.urlopen(req,timeout=30) as response:
        if response.status!=(200 if data is None else 201):
            raise PermissionError("marker API failure")
        return json.load(response)

def consume_authorization(env,commit):
    name,message=_marker(env,commit)
    tag=_api(env,"tags",{"tag":name,"message":message,"object":commit,"type":"commit",
        "tagger":{"name":"C10-S Actions","email":"actions@users.noreply.github.com"}})
    _api(env,"refs",{"ref":"refs/tags/"+name,"sha":tag["sha"]})
    verify_consumption_owner(env,commit)

def verify_consumption_owner(env,commit):
    name,message=_marker(env,commit)
    ref=_api(env,"ref/tags/"+name)
    if ref["ref"]!="refs/tags/"+name or ref["object"]["type"]!="tag":
        raise PermissionError("invalid consumption ref")
    tag=_api(env,"tags/"+ref["object"]["sha"])
    if (tag["sha"]!=ref["object"]["sha"] or tag["tag"]!=name or
        tag["message"]!=message or tag["object"]["type"]!="commit" or
        tag["object"]["sha"]!=commit):
        raise PermissionError("consumption owner mismatch")
