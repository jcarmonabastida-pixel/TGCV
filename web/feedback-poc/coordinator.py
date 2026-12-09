"""Bounded feedback state machine. Decisions only use validated, structured data."""

from hashlib import sha256
import json
from threading import Lock

from contract import Rejected, require


class Coordinator:
    def __init__(self, authorization, tree, validation, agent, clock):
        self.authorization = authorization
        self.tree, self.validation, self.agent, self.clock = tree, validation, agent, clock
        self.sha = authorization.initial_sha
        self.iteration = self.retries = 0
        self.budget = authorization.budget
        self.state = "INICIO"
        self.journal = []
        self.pending = None
        self.seen = {}
        self.lock = Lock()
        try:
            authorization.validate()
            require(tree.sha == self.sha, "initial-sha-mismatch")
            self.started = self.last_time = clock()
            self.transition("AUTORIZADO", "authorization-verified")
            self.request("initial-sha-verified")
        except Rejected as error:
            self.transition("PARADA", str(error))

    def transition(self, state, reason):
        self.state = state
        self.journal.append({"package": self.authorization.package, "branch": self.authorization.branch,
                             "state": state, "reason": reason, "sha": self.sha,
                             "iteration": self.iteration, "budget": self.budget,
                             "retries": self.retries,
                             "run": self.pending.run if self.pending else None})

    def gate(self):
        now = self.clock()
        require(type(now) is int and type(self.started) is int and now >= self.last_time,
                "invalid-clock")
        self.last_time = now
        require(now - self.started < self.authorization.seconds, "time-limit")
        require(self.tree.sha == self.sha, "concurrent-sha")

    def request(self, reason):
        self.gate()
        self.pending = self.validation.request(self.authorization, self.sha, self.iteration)
        self.transition("VALIDANDO", reason)

    def receive(self, report):
        with self.lock:
            if self.state in ("PARADA", "REVISIÓN HUMANA"):
                return self.state
            try:
                self.gate()
                require(type(report) is dict and isinstance(report.get("run"), str), "evidence-schema")
                duplicate = report["run"] in self.seen
                ticket = self.seen[report["run"]][0] if duplicate else self.pending
                result = self.validation.classify(report, ticket)
                digest = sha256(json.dumps(report, sort_keys=True).encode()).hexdigest()
                if duplicate:
                    require(digest == self.seen[ticket.run][1], "duplicate-conflict")
                    self.transition(self.state, "duplicate-ignored")
                    return self.state
                self.seen[ticket.run] = (ticket, digest)
                self.transition("CLASIFICANDO", result)
                self.handle(result)
            except Rejected as error:
                self.transition("PARADA", str(error))
            return self.state

    def handle(self, result):
        if result == "PASS":
            self.gate()
            self.transition("REVISIÓN HUMANA", "pass-awaits-acceptance")
            return
        if result == "TRANSIENT":
            require(self.retries < self.authorization.retries, "retry-limit")
            self.retries += 1
            self.request("authorized-infrastructure-retry")
            return

        require(result == "FAIL", f"validation-{result.lower()}")
        require(self.authorization.modality == "autonomous", "correction-unauthorized")
        require(self.iteration < self.authorization.corrections, "correction-limit")
        require(self.budget >= 1, "budget-limit")
        self.gate()
        self.iteration += 1
        self.budget -= 1
        self.transition("CORRIGIENDO", "one-simulated-unit-reserved")
        proposal = self.agent.propose(self.iteration)
        self.transition("VERIFICANDO", "proposal-received")
        self.gate()
        self.sha = self.tree.integrate(self.sha, proposal, self.authorization)
        self.transition("NUEVO SHA", "independent-integration-passed")
        self.request("integrated-sha-verified")
