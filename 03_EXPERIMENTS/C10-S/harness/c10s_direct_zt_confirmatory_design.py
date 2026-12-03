"""Draft confirmatory design inventory; no world or assignment generation."""
from dataclasses import dataclass
from math import log, sqrt

STATUS = "DRAFT_NOT_AUTHORIZED"
N_UNITS = 744
CLUSTER_SIZE = 4
WORLDS_PER_CELL = 20
ASSIGNMENTS_PER_WORLD = 10
ALPHA = 0.05
CALIBRATED_SINGLE_ASSIGNMENT_RADIUS = 0.3983233384

@dataclass(frozen=True)
class Cell:
    cell_id: str
    profile: str
    condition: str

CELLS = (
    Cell("P1-F", "REFERENCE", "FAVORABLE"),
    Cell("P1-L", "REFERENCE", "NO_ATTEMPT"),
    Cell("P1-A", "REFERENCE", "ADVERSE_CONTROLLER"),
    Cell("P2-L", "STRUCTURAL", "INSUFFICIENT_REACH"),
    Cell("P3-F", "ALTERNATIVES", "REALIZABLE"),
    Cell("P3-L", "ALTERNATIVES", "RESTRICTED_EXECUTION"),
    Cell("P3-A", "ALTERNATIVES", "ADVERSE_CONTROLLER"),
    Cell("P4-F", "OPERATIONAL", "FAVORABLE"),
    Cell("P4-L", "OPERATIONAL", "RESTRICTED_INSTALLATION_ACTIVATION"),
)
CONTROLS = ("ALTERNATIVE_PATH", "D2_COINTERVENTION",
            "UNRESOLVED_INTERFERENCE", "INSUFFICIENT_S3")

def candidate_identity_inventory():
    """Design labels only; not authorized seed or assignment identities."""
    return tuple(
        (cell.cell_id, world, assignment)
        for cell in CELLS
        for world in range(WORLDS_PER_CELL)
        for assignment in range(ASSIGNMENTS_PER_WORLD)
    )

def conditional_radius():
    """Candidate bound for equal-weight fixed-bank mean; assumptions pending audit."""
    return CALIBRATED_SINGLE_ASSIGNMENT_RADIUS * sqrt(
        log(2 * len(CELLS) / ALPHA) / log(2 / ALPHA)
        / (WORLDS_PER_CELL * ASSIGNMENTS_PER_WORLD)
    )

def directional_disposition(lower, upper, *, identified, measurement_complete):
    if not identified:
        return "NOT_IDENTIFIED"
    if not measurement_complete:
        return "INDETERMINATE_MEASUREMENT"
    if not lower <= upper:
        raise ValueError("invalid interval")
    if lower > 0:
        return "POSITIVE"
    if upper < 0:
        return "NEGATIVE"
    return "DIRECTION_UNCERTAIN"

# Proposed prespecified contrasts; pending scientific freeze.
CONTRASTS = (
    ("REFERENCE_ATTEMPT", "P1-F", "P1-L"),
    ("REFERENCE_ADVERSE", "P1-F", "P1-A"),
    ("STRUCTURAL_REACH", "P1-F", "P2-L"),
    ("ALTERNATIVE_EXECUTION", "P3-F", "P3-L"),
    ("ALTERNATIVE_ADVERSE", "P3-F", "P3-A"),
    ("OPERATIONAL_RESTRICTION", "P4-F", "P4-L"),
)
