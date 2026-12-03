"""Candidate persistence primitives; no experimental execution."""
from dataclasses import asdict
from hashlib import sha256
from pathlib import Path
import json
import os

def canonical_bytes(value):
    return json.dumps(value,sort_keys=True,separators=(",",":"),allow_nan=False).encode("utf-8")

def atomic_write(path, payload):
    path=Path(path)
    tmp=path.with_suffix(path.suffix+".tmp")
    with tmp.open("xb") as f:
        f.write(payload)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp,path)

class CleanPhase:
    def __init__(self, path, expected_ids, provenance):
        self.path=Path(path)
        self.expected=tuple(expected_ids)
        if not self.expected or len(set(self.expected))!=len(self.expected):
            raise ValueError("invalid expected inventory")
        self.path.mkdir(parents=True,exist_ok=False)
        self.provenance=provenance
        self.count=0
        self.rows=[]
        atomic_write(self.path/"provenance.json",canonical_bytes(provenance))

    def append(self, row, evidence):
        if self.count>=len(self.expected) or evidence["assignment_id"]!=self.expected[self.count]:
            raise ValueError("unexpected assignment identity or order")
        payload={"observed":asdict(row),"evidence":evidence}
        atomic_write(self.path/f"{self.count:06d}.json",canonical_bytes(payload))
        self.rows.append(payload)
        self.count+=1

    def finish(self, summaries):
        if self.count!=len(self.expected):
            raise ValueError("incomplete phase")
        payload=canonical_bytes({"provenance":self.provenance,"rows":self.rows,"summaries":summaries})
        atomic_write(self.path/"complete.json",payload)
        return sha256(payload).hexdigest()

def verify_exact_replay(primary, replay):
    p,r=Path(primary),Path(replay)
    if p.resolve()==r.resolve():
        raise ValueError("replay must be separate")
    a,b=(p/"complete.json").read_bytes(),(r/"complete.json").read_bytes()
    if a!=b:
        raise ValueError("primary/replay mismatch")
    return sha256(a).hexdigest()
