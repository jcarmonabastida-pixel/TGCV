"""Linux resource guard for candidate runner; no dispatch capability."""
import resource
import subprocess
from time import monotonic

MAX_WALL_SECONDS=21600
MAX_ADDRESS_SPACE_BYTES=7*1024**3

def run_isolated_phase(argv, *, started, maximum_wall_seconds, cwd, env):
    if not 0 < maximum_wall_seconds <= MAX_WALL_SECONDS:
        raise ValueError("invalid cumulative wall budget")
    remaining=maximum_wall_seconds-(monotonic()-started)
    if remaining<=0:
        raise TimeoutError("cumulative budget exhausted")
    def limits():
        _,hard=resource.getrlimit(resource.RLIMIT_AS)
        limit=MAX_ADDRESS_SPACE_BYTES if hard==resource.RLIM_INFINITY else min(hard,MAX_ADDRESS_SPACE_BYTES)
        resource.setrlimit(resource.RLIMIT_AS,(limit,limit))
    subprocess.run(argv,cwd=cwd,env=env,check=True,timeout=remaining,
        preexec_fn=limits)
    if monotonic()-started>=maximum_wall_seconds:
        raise TimeoutError("cumulative budget exhausted")
