"""Atomic, content-addressed checkpoints for bounded Direct-ZT calibration."""
from __future__ import annotations
import hashlib, json, os, tempfile
from pathlib import Path

def canonical_sha(value):
    raw=json.dumps(value,sort_keys=True,separators=(",",":"),allow_nan=False).encode()
    return hashlib.sha256(raw).hexdigest()

class ScenarioCheckpoint:
    def __init__(self, root: Path, *, n: int, scenario_id: str, scenario_sha256: str,
                 plan_sha256: str, seed_commitment: str, source_closure_sha256: str,
                 audit_sha256: str, replicates: int):
        self.path=root/f"N{n:06d}"/(scenario_id+".checkpoint.json")
        self.identity={"schema":"TGCV-C10S-DIRECT-ZT-CHECKPOINT-001","n_units":n,
            "scenario_id":scenario_id,"scenario_sha256":scenario_sha256,
            "plan_sha256":plan_sha256,"root_seed_commitment_sha256":seed_commitment,
            "source_closure_sha256":source_closure_sha256,"audit_sha256":audit_sha256,
            "assignment_replicates":replicates}
        self.rows=[]
        self.completed=False
        self.last_block=0
        self.elapsed_seconds=0.0
        if self.path.exists():
            payload=json.loads(self.path.read_text(encoding="utf-8"))
            supplied_digest=payload.pop("checkpoint_sha256",None)
            if supplied_digest != canonical_sha(payload):
                raise ValueError(f"checkpoint content digest mismatch: {self.path}")
            if payload.get("identity") != self.identity:
                raise ValueError(f"checkpoint identity mismatch: {self.path}")
            rows=payload.get("rows")
            if not isinstance(rows,list):
                raise ValueError("checkpoint rows must be a list")
            ids=[r.get("assignment_replicate_id") for r in rows]
            if len(ids)!=len(set(ids)) or len(rows)>replicates:
                raise ValueError("checkpoint contains duplicate or excess replicate identities")
            expected=[f"CAL-{n:06d}-{scenario_id}-{i:05d}" for i in range(len(rows))]
            if ids!=expected:
                raise ValueError("checkpoint identities are not a contiguous deterministic prefix")
            self.rows=rows
            self.completed=bool(payload.get("completed",False))
            self.last_block=int(payload.get("last_block",0))
            self.elapsed_seconds=float(payload.get("elapsed_seconds",0.0))
            if self.completed and len(rows)!=replicates:
                raise ValueError("completed checkpoint does not contain all authorized replicates")
    @property
    def next_replicate(self): return len(self.rows)
    def save(self, rows, *, completed, last_block, elapsed_seconds):
        self.path.parent.mkdir(parents=True,exist_ok=True)
        payload={"identity":self.identity,"rows":rows,"completed":completed,
                 "last_block":last_block,"elapsed_seconds":elapsed_seconds}
        payload["checkpoint_sha256"]=canonical_sha(payload)
        fd,tmp=tempfile.mkstemp(prefix=self.path.name+".",suffix=".tmp",dir=self.path.parent)
        try:
            with os.fdopen(fd,"w",encoding="utf-8") as f:
                json.dump(payload,f,sort_keys=True,separators=(",",":"),allow_nan=False)
                f.write("\n"); f.flush(); os.fsync(f.fileno())
            os.replace(tmp,self.path)
        finally:
            if os.path.exists(tmp): os.unlink(tmp)
        self.rows=rows; self.completed=completed; self.last_block=last_block
        self.elapsed_seconds=elapsed_seconds


class RunBudgetLedger:
    """Atomic cumulative execution-time ledger shared by primary and replay."""
    def __init__(self, path: Path, *, source_closure_sha256: str,
                 audit_sha256: str, seed_commitment: str, maximum_wall_seconds: int):
        self.path=path
        self.identity={"schema":"TGCV-C10S-DIRECT-ZT-BUDGET-LEDGER-001",
            "source_closure_sha256":source_closure_sha256,"audit_sha256":audit_sha256,
            "root_seed_commitment_sha256":seed_commitment,
            "maximum_wall_seconds":maximum_wall_seconds}
        self.elapsed_seconds=0.0
        if self.path.exists():
            payload=json.loads(self.path.read_text(encoding="utf-8"))
            supplied=payload.pop("ledger_sha256",None)
            if supplied != canonical_sha(payload):
                raise ValueError(f"budget ledger content digest mismatch: {self.path}")
            if payload.get("identity") != self.identity:
                raise ValueError(f"budget ledger identity mismatch: {self.path}")
            self.elapsed_seconds=float(payload.get("elapsed_seconds",0.0))
            self.provenance=payload.get("provenance")
            if self.provenance is not None and not isinstance(self.provenance,dict):
                raise ValueError("budget ledger provenance must be an object")
            if self.elapsed_seconds < 0 or self.elapsed_seconds > maximum_wall_seconds:
                raise ValueError("budget ledger elapsed time is outside the authorized limit")
        else:
            self.provenance=None
    def save(self, elapsed_seconds: float):
        if elapsed_seconds < self.elapsed_seconds or elapsed_seconds > self.identity["maximum_wall_seconds"]:
            raise ValueError("cumulative calibration wall time exceeds or reverses the authorized budget")
        self.path.parent.mkdir(parents=True,exist_ok=True)
        payload={"identity":self.identity,"elapsed_seconds":elapsed_seconds}
        if self.provenance is not None:
            payload["provenance"]=self.provenance
        payload["ledger_sha256"]=canonical_sha(payload)
        fd,tmp=tempfile.mkstemp(prefix=self.path.name+".",suffix=".tmp",dir=self.path.parent)
        try:
            with os.fdopen(fd,"w",encoding="utf-8") as f:
                json.dump(payload,f,sort_keys=True,separators=(",",":"),allow_nan=False)
                f.write("\n"); f.flush(); os.fsync(f.fileno())
            os.replace(tmp,self.path)
        finally:
            if os.path.exists(tmp): os.unlink(tmp)
        self.elapsed_seconds=elapsed_seconds
