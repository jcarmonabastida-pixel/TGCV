"""Integrated candidate entry; scientific authorization remains fail-closed."""
import json
import sys
from pathlib import Path
from hashlib import sha256
from c10s_direct_zt_confirmatory_phase import _run_one_phase
from c10s_direct_zt_confirmatory_world_adapter import _world_rows
from c10s_direct_zt_confirmatory_design import N_UNITS
from c10s_direct_zt_confirmatory_inventory import world_inventory, derive_seed
from c10s_direct_zt_confirmatory_provenance import source_closure, seed_inventory
from c10s_direct_zt_confirmatory_evaluator import audit_evaluator
from c10s_direct_zt_confirmatory_persistence import audit_phase, canonical_bytes
from c10s_direct_zt_confirmatory_aggregation import ObservedRecord
from c10s_direct_zt_confirmatory_runner_contract import aggregate_complete_inventory, summarize_contrasts

def audit_candidate_phase(output,name,provenance,root):
    worlds=world_inventory()
    package=json.loads(audit_phase(Path(output)/name))
    if package["provenance"]!=provenance:
        raise ValueError("provenance mismatch")
    expected=[(w.cell_id,w.world,i,a) for w in worlds for i,a in enumerate(w.assignment_ids)]
    rows=package["rows"]
    if len(rows)!=len(expected):
        raise ValueError("incomplete inventory")
    observed=[]
    for r,(cell,world,i,a) in zip(rows,expected):
        row=ObservedRecord(**r["observed"])
        if (row.cell_id,row.world,row.assignment,r["evidence"]["assignment_id"])!=(cell,world,i,a):
            raise ValueError("identity mismatch")
        if r["evidence"]["seed_commitment"]!=sha256(bytes.fromhex(derive_seed(root,"R_ASSIGN",a))).hexdigest():
            raise ValueError("seed mismatch")
        observed.append(row)
    summaries=aggregate_complete_inventory(observed)
    if any("estimate" not in s for s in summaries):
        raise ValueError("incomplete identification or measurement")
    if canonical_bytes(package["summaries"])!=canonical_bytes({"cells":summaries,"contrasts":summarize_contrasts(summaries)}):
        raise ValueError("summary mismatch")
    audit_evaluator(Path(output)/f"{name}-evaluator.json",worlds,package)

def _candidate_worker(output,name,provenance,root,issuer):
    if name not in ("primary","replay"):
        raise ValueError("invalid phase")
    def rows(w,sink):
        return _world_rows(w,root,issuer,N_UNITS,sink)
    _run_one_phase(Path(output),name,provenance,None,rows,lambda:None)
    audit_candidate_phase(output,name,provenance,root)

def verify_candidate_pins(repository,root,pins):
    actual={**source_closure(repository),**seed_inventory(root)}
    if any(pins.get(k)!=v for k,v in actual.items()):
        raise PermissionError("candidate pin mismatch")
    return actual

def _supervise_candidate(output,root,issuer,provenance,maximum_wall_seconds):
    from c10s_direct_zt_confirmatory_supervisor import _supervise
    import os
    def command(name,path):
        return [sys.executable,"-m","c10s_direct_zt_confirmatory_entry",
            "--worker",name,str(path),root.hex(),issuer.hex(),
            canonical_bytes(provenance).decode(),str(maximum_wall_seconds)]
    return _supervise(output=output,phase_command=command,
        cwd=Path(__file__).resolve().parent,env=os.environ.copy(),
        maximum_wall_seconds=maximum_wall_seconds,
        phase_audit=lambda path,name:audit_candidate_phase(path,name,provenance,root))

def require_authorization(repository,root,issuer,provenance,maximum_wall_seconds):
    import os
    from c10s_direct_zt_confirmatory_authorization import verify_authorization
    actual=verify_candidate_pins(repository,root,provenance)
    actual["issuer_key_commitment_sha256"]=sha256(issuer).hexdigest()
    verify_authorization(os.environ,actual,provenance,maximum_wall_seconds)

def run_confirmatory(output,root,issuer,provenance,maximum_wall_seconds):
    require_authorization(Path(__file__).parent,root,issuer,provenance,maximum_wall_seconds)
    import os
    from c10s_direct_zt_confirmatory_authorization import consume_authorization
    consume_authorization(os.environ,provenance["commit"])
    return _supervise_candidate(output,root,issuer,provenance,maximum_wall_seconds)

def main(argv):
    if len(argv)!=7 or argv[0]!="--worker":
        raise PermissionError("No authorized worker invocation")
    _,name,output,root_hex,issuer_hex,raw,budget=argv
    root,issuer=bytes.fromhex(root_hex),bytes.fromhex(issuer_hex)
    provenance=json.loads(raw)
    require_authorization(Path(__file__).parent,root,issuer,provenance,int(budget))
    import os
    from c10s_direct_zt_confirmatory_authorization import verify_consumption_owner
    verify_consumption_owner(os.environ,provenance["commit"])
    _candidate_worker(output,name,provenance,root,issuer)

if __name__=="__main__":
    main(sys.argv[1:])
