"""Independent validation and compare-and-swap on a disposable simulated tree."""

from dataclasses import dataclass
from hashlib import sha256
import json
from threading import Lock

from contract import FIXTURE, Rejected, description, require


@dataclass(frozen=True)
class Proposal:
    diagnosis: str
    edits: tuple[tuple[str, str], ...]
    checks: tuple[str, ...]
    justification: str


def verified_edits(proposal, authorization):
    require(type(proposal) is Proposal and description(proposal.diagnosis) and
            description(proposal.justification) and isinstance(proposal.checks, tuple) and
            proposal.checks and all(map(description, proposal.checks)), "proposal-schema")
    require(type(proposal.edits) is tuple and 0 < len(proposal.edits) <= 16, "patch")
    edits = {}
    for edit in proposal.edits:
        require(type(edit) is tuple and len(edit) == 2, "patch")
        path, value = edit
        require(isinstance(path, str) and FIXTURE.fullmatch(path), "protected-path")
        require(path in authorization.allowlist and path not in edits, "patch-scope")
        # The only writable data in this PoC is a checked fixture enumeration.
        require(value in ("broken-a\n", "broken-b\n", "fixed\n"), "unsafe-patch-content")
        edits[path] = value
    return edits


class SimulatedTree:
    def __init__(self, sha, files):
        self._sha = sha
        self._files = dict(files)
        self._lock = Lock()

    @property
    def sha(self):
        with self._lock:
            return self._sha

    def read(self, path):
        with self._lock:
            return self._files[path]

    def integrate(self, expected, proposal, authorization):
        edits = verified_edits(proposal, authorization)

        with self._lock:
            require(self._sha == expected, "concurrent-sha")
            require(all(path in self._files for path in edits), "missing-fixture")
            require(any(self._files[path] != value for path, value in edits.items()), "empty-patch")
            updated = self._files | edits
            serialized = json.dumps([expected, updated], sort_keys=True, separators=(",", ":"))
            candidate = sha256(serialized.encode()).hexdigest()[:40]
            if candidate == expected:
                raise Rejected("unchanged-sha")
            self._files, self._sha = updated, candidate
            return candidate

    def simulate_external_update(self, sha):
        with self._lock:
            self._sha = sha
