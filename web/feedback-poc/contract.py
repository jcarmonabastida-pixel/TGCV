"""Inputs at the simulation boundary. Numeric budgets are simulated units."""

from dataclasses import dataclass
import re


class Rejected(ValueError):
    """Stop the package and escalate the reason."""


AUTHORIZED_BASE = "8314cbf205619f75f4a2222a5835eefdd1cbdcff"
FIXTURE = re.compile(r"web/feedback-poc/fixtures/[a-z0-9_-]+\.txt")
RUN = re.compile(r"[1-9][0-9]{0,19}")


def require(condition, reason):
    if not condition:
        raise Rejected(reason)


def integer(value, minimum, maximum):
    return type(value) is int and minimum <= value <= maximum


def description(value):
    return isinstance(value, str) and 0 < len(value.strip()) <= 4096


@dataclass(frozen=True)
class Authorization:
    package: str
    subproject: str
    branch: str
    initial_sha: str
    objective: str
    allowlist: tuple[str, ...]
    modality: str
    suite: str
    criteria: tuple[str, ...]
    exclusions: tuple[str, ...]
    corrections: int
    seconds: int
    budget: int
    retries: int

    def validate(self):
        require(self.package == "PT0-TRANS-04B.3a", "authorization")
        require(self.subproject in ("SP1", "SP2", "SP3", "SP4"), "subproject")
        require(self.branch == "web/pt0-feedback-poc", "branch")
        require(self.initial_sha == AUTHORIZED_BASE, "initial-sha")
        require(self.modality in ("direct", "auxiliary", "autonomous") and
                self.suite in ("e2e", "a11y", "full"), "modality")
        require(description(self.objective), "objective")
        for values in (self.criteria, self.exclusions):
            require(isinstance(values, tuple) and values and all(map(description, values)), "scope")
        require(isinstance(self.allowlist, tuple) and 0 < len(self.allowlist) <= 16 and
                all(isinstance(p, str) and FIXTURE.fullmatch(p) for p in self.allowlist) and
                len(set(self.allowlist)) == len(self.allowlist), "allowlist")
        require(integer(self.corrections, 0, 2) and integer(self.seconds, 1, 3600) and
                integer(self.budget, 0, 1000) and integer(self.retries, 0, 2), "limits")


@dataclass(frozen=True)
class Ticket:
    package: str
    branch: str
    sha: str
    run: str
    iteration: int


def feedback(report, ticket):
    require(type(report) is dict, "evidence-schema")
    fields = {"package", "branch", "sha", "run", "iteration", "link", "result",
              "test", "engine", "viewport", "expected", "observed", "errors", "axe", "artifacts"}
    require(report.keys() == fields, "evidence-fields")
    require((report["package"], report["branch"], report["sha"], report["run"], report["iteration"])
            == (ticket.package, ticket.branch, ticket.sha, ticket.run, ticket.iteration)
            and type(report["iteration"]) is int, "evidence-identity")
    require(report["link"] == f"https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/{ticket.run}",
            "evidence-link")
    require(report["result"] in ("PASS", "FAIL", "TRANSIENT", "AUTH", "SECURITY"), "result")
    require(report["engine"] in ("chromium", "firefox", "webkit") and
            report["viewport"] in ("desktop", "tablet", "mobile"), "matrix")
    require(all(description(report[key]) for key in ("test", "expected", "observed")), "evidence-text")
    if report["result"] == "PASS":
        require(report["expected"] == report["observed"] and not report["errors"] and
                not report["axe"], "contradictory-pass")
    if report["result"] == "FAIL":
        require(report["expected"] != report["observed"] or report["errors"] or report["axe"],
                "contradictory-fail")
    for key in ("errors", "axe", "artifacts"):
        entries = report[key]
        require(type(entries) is list and len(entries) <= 20 and all(map(description, entries)), key)
    require(report["artifacts"], "missing-artifacts")
    return report["result"]
