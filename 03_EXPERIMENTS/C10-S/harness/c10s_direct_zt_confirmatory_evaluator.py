"""Evaluator-only audit. Never supplies inputs to observed aggregation."""
from pathlib import Path
from math import isfinite, fsum, sqrt
from c10s_direct_zt_confirmatory_persistence import canonical_bytes, atomic_write

def evaluator_payload(worlds, truth, observed_package):
    expected=tuple(w.dgp_id for w in worlds)
    if tuple(t["dgp_id"] for t in truth)!=expected:
        raise ValueError("evaluator world inventory mismatch")
    rows=observed_package["rows"]
    by_id={r["evidence"]["assignment_id"]:r for r in rows}
    diagnostics=[]
    for w,t in zip(worlds,truth):
        if t["cell_id"]!=w.cell_id or not isfinite(t["theta_truth"]):
            raise ValueError("invalid evaluator truth")
        if t["attribution"]=="NOT_IDENTIFIED":
            raise ValueError("unidentified evaluator world")
        errors=[]
        for a in w.assignment_ids:
            r=by_id[a]
            if r["evidence"]["parameterization_sha256"]!=t["parameterization_sha256"]:
                raise ValueError("evaluator/observed parameterization mismatch")
            errors.append(r["observed"]["estimate"]-t["theta_truth"])
        diagnostics.append({"dgp_id":w.dgp_id,"bias":fsum(errors)/len(errors),
            "mae":fsum(abs(e) for e in errors)/len(errors),
            "rmse":sqrt(fsum(e*e for e in errors)/len(errors)),
            "sign_recovery":None if t["theta_truth"]==0 else fsum(
                by_id[a]["observed"]["estimate"]*t["theta_truth"]>0 for a in w.assignment_ids)/len(errors)})
    payload=canonical_bytes({"truth":truth,"diagnostics":diagnostics})
    return payload

def seal_evaluator(path, worlds, truth, observed_package):
    payload=evaluator_payload(worlds,truth,observed_package)
    atomic_write(Path(path),payload)
    return payload

def audit_evaluator(path, worlds, observed_package):
    import json
    raw=Path(path).read_bytes()
    data=json.loads(raw)
    if raw!=evaluator_payload(worlds,data['truth'],observed_package):
        raise ValueError('persisted evaluator mismatch')
    return raw

def verify_evaluator_replay(primary,replay):
    a,b=Path(primary).read_bytes(),Path(replay).read_bytes()
    if a!=b:
        raise ValueError("evaluator replay mismatch")
