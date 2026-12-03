"""Deterministic candidate identity inventory; never generates assignments."""
from dataclasses import dataclass
from hashlib import sha256
import hmac
from c10s_direct_zt_confirmatory_design import CELLS, WORLDS_PER_CELL, ASSIGNMENTS_PER_WORLD, N_UNITS

DOMAIN = "TGCV-C10S-DIRECT-ZT-CONFIRMATORY-CANDIDATE-001"

@dataclass(frozen=True)
class WorldIdentity:
    cell_id: str
    world: int
    dgp_id: str
    assignment_ids: tuple[str, ...]

def world_inventory():
    return tuple(WorldIdentity(c.cell_id,w,f"CONF-{c.cell_id}-W{w:03d}",
        tuple(f"CONF-{c.cell_id}-W{w:03d}-A{a:03d}" for a in range(ASSIGNMENTS_PER_WORLD)))
        for c in CELLS for w in range(WORLDS_PER_CELL))

def derive_seed(root: bytes, purpose: str, identity: str) -> str:
    if len(root) != 32:
        raise ValueError("root must contain exactly 32 bytes")
    if purpose not in ("WORLD","R_ASSIGN","S3"):
        raise ValueError("unsupported seed purpose")
    return hmac.new(root,f"{DOMAIN}:{purpose}:{identity}".encode(),sha256).hexdigest()

def validate_inventory():
    worlds=world_inventory()
    ids=tuple(i for w in worlds for i in w.assignment_ids)
    if len(worlds)!=len(CELLS)*WORLDS_PER_CELL or len({w.dgp_id for w in worlds})!=len(worlds):
        raise ValueError("invalid world inventory")
    if len(ids)!=len(worlds)*ASSIGNMENTS_PER_WORLD or len(set(ids))!=len(ids):
        raise ValueError("invalid assignment inventory")
    return {"population":N_UNITS,"worlds":len(worlds),"assignments":len(ids),"domain":DOMAIN}
