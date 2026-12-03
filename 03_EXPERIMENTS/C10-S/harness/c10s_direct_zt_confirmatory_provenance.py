"""Read-only candidate provenance; no potential outcomes or assignments."""
from hashlib import sha256
from pathlib import Path
import subprocess
from c10s_direct_zt_confirmatory_inventory import world_inventory, derive_seed
from c10s_direct_zt_confirmatory_persistence import canonical_bytes

def seed_inventory(root):
    worlds=world_inventory()
    entries=[]
    for w in worlds:
        entries.append(("WORLD",w.dgp_id))
        for a in w.assignment_ids:
            entries.extend((("R_ASSIGN",a),("S3",a)))
    commitments=[(purpose,identity,sha256(bytes.fromhex(
        derive_seed(root,purpose,identity))).hexdigest()) for purpose,identity in entries]
    if len({c[2] for c in commitments})!=len(entries):
        raise ValueError("duplicate seed commitment")
    return {"root_seed_commitment_sha256":sha256(root).hexdigest(),
        "seed_inventory_sha256":sha256(canonical_bytes(commitments)).hexdigest(),
        "seed_count":len(entries)}

def source_closure(repository):
    repository=Path(repository).resolve()
    def git(*args):
        return subprocess.check_output(["git","-C",str(repository),*args])
    if git("status","--porcelain","--untracked-files=all"):
        raise ValueError("source tree must be clean")
    commit=git("rev-parse","HEAD").decode().strip()
    tree=git("rev-parse","HEAD^{tree}").decode().strip()
    listing=git("ls-tree","-r","-z","HEAD")
    return {"commit":commit,"tree":tree,
        "source_closure_sha256":sha256(listing).hexdigest()}
