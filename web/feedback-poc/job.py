"""Entrypoint used by the inactive workflow template. All candidate data is synthetic."""

from dataclasses import asdict
import os
from pathlib import Path
import sys
from subprocess import CalledProcessError
from zipfile import BadZipFile
import time

from adapters import SimulatedAgent, SimulatedValidation
from contract import AUTHORIZED_BASE, Authorization, Rejected, require
from coordinator import Coordinator
from git_adapter import FIXTURE, LocalGitTree
from handoff import digest, identity, read_artifact, seal, unseal
from integration import Proposal, verified_edits

AUTH = Authorization("PT0-TRANS-04B.3a", "SP1", "web/pt0-feedback-poc", AUTHORIZED_BASE,
                     "Fixture sintético entre jobs", (FIXTURE,), "autonomous", "full",
                     ("Fixture corregido",), ("Home", "SP4"), 1, 900, 1, 0)
EDIT = ((FIXTURE, "fixed\n"),)


def run_report(ticket, observed):
    return {**asdict(ticket),
            "link": f"https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/{ticket.run}",
            "result": "PASS" if observed == "fixed" else "FAIL", "test": "fixture",
            "engine": "chromium", "viewport": "desktop", "expected": "fixed",
            "observed": observed, "errors": [], "axe": [], "artifacts": ["manifest.json"]}


def inbound(expected, producer, prefix=""):
    def source(name):
        return os.environ[prefix + name]

    raw = read_artifact(source("INBOUND"), source("ARTIFACT_ID"), source("ARCHIVE_DIGEST"))
    return unseal(raw, expected, producer, source("MANIFEST_DIGEST"))


def outbound(expected, producer, payload):
    raw = seal(expected, producer, payload)
    Path(os.environ["OUTBOUND"]).write_bytes(raw)
    with Path(os.environ["GITHUB_OUTPUT"]).open("a") as output:
        print(f"manifest_digest={digest(raw)}", file=output)


def initial(expected):
    mode = os.environ["POC_CASE"]
    require(mode in ("initial-pass", "correction"), "scenario")
    observed = "fixed" if mode == "initial-pass" else "broken-a"
    coordinator = Coordinator(AUTH, LocalGitTree(Path(os.environ["GIT_FIXTURE"]), observed + "\n"),
                              SimulatedValidation(), SimulatedAgent(()), lambda: 0)
    report = run_report(coordinator.pending, observed)
    if mode == "initial-pass":
        require(coordinator.receive(report) == "REVISIÓN HUMANA", "initial-pass")
    outbound(expected, "validate", {"report": report, "journal": coordinator.journal})
    with Path(os.environ["GITHUB_OUTPUT"]).open("a") as output:
        print(f"intervention={'yes' if mode == 'correction' else 'no'}", file=output)


def propose(expected):
    state = inbound(expected, "validate")
    ticket = SimulatedValidation().request(AUTH, AUTHORIZED_BASE, 0)
    require(SimulatedValidation().classify(state["report"], ticket) == "FAIL",
            "proposal-without-failure")
    proposal = SimulatedAgent((EDIT,)).propose(1)
    outbound(expected, "correct", {"proposal": asdict(proposal), "validation": state})


class ReviewedProposal:
    def __init__(self, proposal):
        self.proposal = proposal

    def propose(self, iteration):
        require(iteration == 1, "unexpected-iteration")
        return self.proposal


def integrate(expected):
    state = inbound(expected, "correct")
    trusted = inbound(expected, "validate", "VALIDATION_")
    require(state.keys() == {"proposal", "validation"} and state["validation"] == trusted,
            "validation-changed")
    item = state["proposal"]
    require(type(item) is dict and item.keys() == {"diagnosis", "edits", "checks", "justification"}
            and type(item["edits"]) is list and type(item["checks"]) is list
            and all(type(edit) is list for edit in item["edits"]), "proposal-schema")
    proposal = Proposal(item["diagnosis"], tuple(map(tuple, item["edits"])),
                        tuple(item["checks"]), item["justification"])
    verified_edits(proposal, AUTH)
    tree = LocalGitTree(Path(os.environ["GIT_FIXTURE"]), receipt=f'{expected["run"]}:0')
    coordinator = Coordinator(AUTH, tree, SimulatedValidation(), ReviewedProposal(proposal), lambda: 0)
    require(coordinator.receive(trusted["report"]) == "VALIDANDO", "integration-stopped")
    outbound(expected, "integrate", {"sha": tree.sha, "journal": coordinator.journal})


def revalidate(expected):
    state = inbound(expected, "integrate")
    tree = LocalGitTree(Path(os.environ["GIT_FIXTURE"]), receipt=f'{expected["run"]}:0')
    coordinator = Coordinator(AUTH, tree, SimulatedValidation(), SimulatedAgent((EDIT,)), lambda: 0)
    require(coordinator.receive(run_report(coordinator.pending, "broken-a")) == "VALIDANDO"
            and tree.sha == state["sha"] and coordinator.journal == state["journal"],
            "reconstructed-state-mismatch")
    observed = tree.git("show", f"{tree.sha}:{FIXTURE}")
    require(coordinator.receive(run_report(coordinator.pending, observed)) == "REVISIÓN HUMANA",
            "revalidation-stopped")
    outbound(expected, "revalidate", {"sha": tree.sha, "journal": coordinator.journal})


if __name__ == "__main__":
    try:
        # The trusted first job's epoch travels as a bounded workflow output.
        epoch = int(os.environ["POC_EPOCH"])
        require(0 <= int(time.time()) - epoch < AUTH.seconds, "workflow-time-limit")
        expected = identity(os.environ["POC_RUN"], os.environ["POC_ATTEMPT"],
                            os.environ["POC_CONTROL"], os.environ["POC_CANDIDATE"])
        require(expected["candidate"] == "0a5995e33539dbcd516e4f834dd5a7ade958e713",
                "candidate-authorization")
        stages = {"validate": initial, "correct": propose, "integrate": integrate, "revalidate": revalidate}
        stages[sys.argv[1]](expected)
        print(f"{sys.argv[1]} PASS")
    except Rejected as error:
        print(f"PARADA: {error}", file=sys.stderr)
        raise SystemExit(1) from None
    except (ValueError, KeyError, OSError, RuntimeError, BadZipFile, CalledProcessError) as error:
        print(f"PARADA: {type(error).__name__}", file=sys.stderr)
        raise SystemExit(1) from None
