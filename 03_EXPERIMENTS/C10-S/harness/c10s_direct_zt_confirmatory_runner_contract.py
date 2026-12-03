"""Non-executable orchestration contract. Dispatch remains prohibited."""
from c10s_direct_zt_confirmatory_inventory import world_inventory, validate_inventory
from c10s_direct_zt_confirmatory_aggregation import aggregate_cell, contrast
from c10s_direct_zt_confirmatory_design import CELLS, CONTRASTS

def execution_schedule():
    """Pure schedule; no seeds, worlds, assignments or potential outcomes generated."""
    validate_inventory()
    return tuple((w.cell_id,w.dgp_id,w.assignment_ids) for w in world_inventory())

def aggregate_complete_inventory(records):
    """Reject extra, missing or duplicate observed identities before aggregation."""
    rows=tuple(records)
    expected={(w.cell_id,w.world,a) for w in world_inventory()
              for a in range(len(w.assignment_ids))}
    actual={(r.cell_id,r.world,r.assignment) for r in rows}
    if actual!=expected or len(rows)!=len(expected):
        raise ValueError("confirmatory inventory incomplete or inconsistent")
    return tuple(aggregate_cell(c.cell_id,(r for r in rows if r.cell_id==c.cell_id))
                 for c in CELLS)

def execute_confirmatory(*args, **kwargs):
    raise PermissionError("Confirmatory runner not authorized: implementation and dispatch gates pending")

def summarize_contrasts(summaries):
    by_cell={s["cell_id"]:s for s in summaries}
    if len(summaries)!=len(CELLS) or set(by_cell)!={c.cell_id for c in CELLS}:
        raise ValueError("incomplete cell summaries")
    return tuple({"contrast_id":name,"left":left,"right":right,
        **contrast(by_cell[left],by_cell[right])} for name,left,right in CONTRASTS)
