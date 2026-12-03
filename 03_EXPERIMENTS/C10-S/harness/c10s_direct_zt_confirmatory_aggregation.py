"""Candidate observed-only aggregation; no experimental execution."""
from dataclasses import dataclass
from math import isfinite, fsum, sqrt, log
from c10s_direct_zt_confirmatory_design import (
    CELLS, WORLDS_PER_CELL, ASSIGNMENTS_PER_WORLD, ALPHA,
    directional_disposition,
)

@dataclass(frozen=True)
class ObservedRecord:
    cell_id: str
    world: int
    assignment: int
    estimate: float | None
    identified: bool
    measurement_complete: bool
    single_draw_radius: float

def aggregate_cell(cell_id, records):
    """Fixed-bank equal weights; radii must be certified cluster Hoeffding bounds."""
    if cell_id not in {c.cell_id for c in CELLS}:
        raise ValueError("unknown cell")
    rows = tuple(records)
    expected = {(w,a) for w in range(WORLDS_PER_CELL)
                for a in range(ASSIGNMENTS_PER_WORLD)}
    if (len(rows) != len(expected)
        or {(r.world,r.assignment) for r in rows} != expected
        or any(r.cell_id != cell_id for r in rows)):
        raise ValueError("incomplete or inconsistent identity inventory")
    if any(not r.identified for r in rows):
        return {"cell_id":cell_id,"disposition":"NOT_IDENTIFIED"}
    if any(not r.measurement_complete for r in rows):
        return {"cell_id":cell_id,"disposition":"INDETERMINATE_MEASUREMENT"}
    if any(r.estimate is None or not isfinite(r.estimate)
           or not isfinite(r.single_draw_radius) or r.single_draw_radius <= 0
           for r in rows):
        raise ValueError("invalid observed estimate or radius")
    n = len(rows)
    mean = fsum(r.estimate for r in rows)/n
    radius = sqrt(fsum(r.single_draw_radius**2 for r in rows)
                  * log(2*len(CELLS)/ALPHA)/log(2/ALPHA))/n
    lower, upper = mean-radius, mean+radius
    return {"cell_id":cell_id,"estimate":mean,"lower":lower,"upper":upper,
            "radius":radius,"disposition":directional_disposition(
                lower,upper,identified=True,measurement_complete=True),
            "world_means":tuple(fsum(r.estimate for r in rows if r.world==w)
                               /ASSIGNMENTS_PER_WORLD for w in range(WORLDS_PER_CELL))}

def contrast(left, right):
    """Conservative difference of simultaneously covered cell intervals."""
    if any(k not in row for row in (left,right) for k in ("estimate","lower","upper")):
        return {"disposition":"INDETERMINATE_CONTRAST"}
    lower, upper = left["lower"]-right["upper"], left["upper"]-right["lower"]
    return {"estimate":left["estimate"]-right["estimate"],"lower":lower,"upper":upper,
            "disposition":directional_disposition(lower,upper,identified=True,measurement_complete=True)}
