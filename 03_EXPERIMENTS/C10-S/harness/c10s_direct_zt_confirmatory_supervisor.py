"""Candidate supervisor. Public scientific entry remains disabled."""
from pathlib import Path
from time import monotonic
from c10s_direct_zt_confirmatory_resources import run_isolated_phase
from c10s_direct_zt_confirmatory_persistence import verify_exact_replay, audit_phase
from c10s_direct_zt_confirmatory_evaluator import verify_evaluator_replay

def _supervise(*, output, phase_command, cwd, env, maximum_wall_seconds, phase_audit=None):
    """Internal orchestration for technical fixtures; not authorization."""
    output=Path(output).resolve()
    output.mkdir(parents=True,exist_ok=False)
    started=monotonic()
    for name in ("primary","replay"):
        run_isolated_phase(phase_command(name,output),started=started,
            maximum_wall_seconds=maximum_wall_seconds,cwd=cwd,env=env)
        audit_phase(output/name)
        if not (output/f"{name}-evaluator.json").is_file():
            raise ValueError("mandatory evaluator output missing")
        if phase_audit is not None:
            phase_audit(output,name)
    verify_evaluator_replay(output/"primary-evaluator.json",output/"replay-evaluator.json")
    digest=verify_exact_replay(output/"primary",output/"replay")
    if monotonic()-started>=maximum_wall_seconds:
        raise TimeoutError("cumulative budget exhausted during audit")
    return digest

def run_confirmatory(*args,**kwargs):
    raise PermissionError("No frozen authorization or scientific dispatch gate")
