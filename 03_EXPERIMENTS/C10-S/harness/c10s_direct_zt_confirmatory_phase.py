"""Candidate orchestration, not a dispatch entry point."""
from pathlib import Path
from c10s_direct_zt_confirmatory_evaluator import seal_evaluator, verify_evaluator_replay
import json
from c10s_direct_zt_confirmatory_aggregation import ObservedRecord
from time import monotonic
from c10s_direct_zt_confirmatory_inventory import world_inventory, validate_inventory
from c10s_direct_zt_confirmatory_runner_contract import aggregate_complete_inventory, summarize_contrasts
from c10s_direct_zt_confirmatory_persistence import CleanPhase, verify_exact_replay, audit_phase
from c10s_direct_zt_calibration_checkpoint import RunBudgetLedger

def _run_candidate_phases(*, output, provenance, maximum_wall_seconds, world_rows, evaluator_world_rows=None):
    """Dependency-injected orchestration for technical fixture testing only."""
    validate_inventory()
    worlds=world_inventory()
    expected=tuple(a for w in worlds for a in w.assignment_ids)
    output=Path(output)
    output.mkdir(parents=True,exist_ok=False)
    started=monotonic()
    ledger=RunBudgetLedger(output/"budget-ledger.json",
        source_closure_sha256=provenance["source_closure_sha256"],
        audit_sha256=provenance["audit_sha256"],
        seed_commitment=provenance["root_seed_commitment_sha256"],
        maximum_wall_seconds=maximum_wall_seconds)
    def budget():
        elapsed=monotonic()-started
        if elapsed>=maximum_wall_seconds:
            raise TimeoutError("cumulative phase budget exhausted")
        ledger.save(elapsed)
    for name in ("primary","replay"):
        budget()
        _run_one_phase(output,name,provenance,world_rows,evaluator_world_rows,budget)
        budget()
    if evaluator_world_rows is not None:
        verify_evaluator_replay(output/"primary-evaluator.json",output/"replay-evaluator.json")
    digest=verify_exact_replay(output/"primary",output/"replay")
    budget()
    return digest

def run_confirmatory(*args,**kwargs):
    raise PermissionError("No confirmatory execution authorization or dispatch gate")


def _run_one_phase(output,name,provenance,world_rows,evaluator_world_rows,budget):
    worlds=world_inventory()
    expected=tuple(a for w in worlds for a in w.assignment_ids)
    phase=CleanPhase(output/name,expected,provenance)
    rows=[]
    truth=[]
    for w in worlds:
        budget()
        source=world_rows(w) if evaluator_world_rows is None else evaluator_world_rows(w,truth.append)
        for row,evidence in source:
            budget()
            phase.append(row,evidence)
            rows.append(row)
            budget()
        print(f"{name}: {phase.count}/{len(expected)} records",flush=True)
    summaries=aggregate_complete_inventory(rows)
    if any("estimate" not in s for s in summaries):
        raise RuntimeError("phase identification or measurement gate failed")
    phase.finish({"cells":summaries,"contrasts":summarize_contrasts(summaries)})
    package=json.loads(audit_phase(output/name))
    persisted=package["rows"]
    if tuple(r["evidence"]["assignment_id"] for r in persisted)!=expected:
        raise ValueError("persisted assignment inventory mismatch")
    expected_keys=tuple((w.cell_id,w.world,a) for w in worlds for a in range(len(w.assignment_ids)))
    reconstructed=[ObservedRecord(**r["observed"]) for r in persisted]
    if tuple((r.cell_id,r.world,r.assignment) for r in reconstructed)!=expected_keys:
        raise ValueError("persisted observed identity mismatch")
    recomputed=aggregate_complete_inventory(reconstructed)
    if package["summaries"]!=json.loads(json.dumps({"cells":recomputed,"contrasts":summarize_contrasts(recomputed)})):
        raise ValueError("persisted summary mismatch")
    if evaluator_world_rows is not None:
        seal_evaluator(output/f"{name}-evaluator.json",worlds,truth,package)

