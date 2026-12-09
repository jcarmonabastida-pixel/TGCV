"""Local substitutes for workflow dispatch and an agent. Neither has a Git or API client."""

from contract import RUN, Ticket, feedback, require
from integration import Proposal


class SimulatedValidation:
    def __init__(self):
        self.tickets = []

    def request(self, authorization, sha, iteration):
        run = str(len(self.tickets) + 1)
        require(RUN.fullmatch(run), "run-id")
        ticket = Ticket(authorization.package, authorization.branch, sha, run, iteration)
        self.tickets.append(ticket)
        return ticket

    def classify(self, report, ticket):
        return feedback(report, ticket)


class SimulatedAgent:
    def __init__(self, edits):
        self.edits = tuple(edits)
        self.calls = 0

    def propose(self, iteration):
        require(self.calls < len(self.edits), "missing-simulated-proposal")
        edits = self.edits[self.calls]
        self.calls += 1
        return Proposal("Defecto de fixture", edits, ("Propuesta simulada",), f"Iteración {iteration}")
