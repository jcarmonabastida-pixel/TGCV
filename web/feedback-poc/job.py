"""Entrypoint used by the inactive workflow template. All candidate data is synthetic."""

from dataclasses import asdict
import json
import os
from pathlib import Path
from subprocess import run, TimeoutExpired
import sys
from subprocess import CalledProcessError
from zipfile import BadZipFile
import time

from adapters import SimulatedAgent, SimulatedValidation
from contract import AUTHORIZED_BASE, Authorization, Rejected, require
from coordinator import Coordinator
from git_adapter import FIXTURE, LocalGitTree
from b_sandbox import correct_fixture, verify_controls
from linux.b_observe import CHILD_LABEL, ENVIRONMENT_KEYS, LAUNCHER_LABEL, LOADED_LABELS, PROFILE_SHA256
from linux.b_policy import policy
from b_bundle import MAX_BUNDLE, export_bundle, import_bundle
from handoff import HEX, ID, LIMIT, SHA, digest, identity, read_members, seal, unseal
from integration import Proposal, verified_edits

AUTH = Authorization("PT0-TRANS-04B.3a", "SP1", "web/pt0-feedback-poc", AUTHORIZED_BASE,
                     "Fixture sintético entre jobs", (FIXTURE,), "autonomous", "full",
                     ("Fixture corregido",), ("Home", "SP4"), 1, 1800, 1, 0)
EDIT = ((FIXTURE, "fixed\n"),)
TECHNICAL_BASE = "e3c9c84cf36f3b2bbe73bc4a0bdc3cca0d70928f"
BUNDLE_NAME = "candidate.bundle"


def stage_identity(run, attempt, control, base):
    require(base == TECHNICAL_BASE, "base-authorization")
    previous = identity(run, attempt, control, base)
    del previous["candidate"]
    return previous | {"package": "PT0-TRANS-04B-B.1", "authorizedBase": base,
                       "scenarioIterationLimit": 1, "runUrl": actions_url(run, attempt, control)}


def actions_url(run, attempt, control):
    if os.environ.get("GITHUB_ACTIONS") != "true":
        return None
    require(all(os.environ.get(key) == value for key, value in {
        "GITHUB_SERVER_URL": "https://github.com",
        "GITHUB_REPOSITORY": "jcarmonabastida-pixel/TGCV",
        "GITHUB_REF": "refs/heads/web/pt0-feedback-poc",
        "GITHUB_EVENT_NAME": "workflow_dispatch",
        "GITHUB_RUN_ID": run, "GITHUB_RUN_ATTEMPT": attempt,
        "GITHUB_WORKFLOW_SHA": control, "GITHUB_SHA": control,
    }.items()), "actions-context")
    return f"{os.environ['GITHUB_SERVER_URL']}/{os.environ['GITHUB_REPOSITORY']}/actions/runs/{run}"


def fixture(expected, initial="broken-a"):
    return LocalGitTree(Path(os.environ["GIT_FIXTURE"]), initial + "\n",
                        receipt=f'{expected["run"]}:{expected["attempt"]}:1')


def descriptor(prefix):
    return {key: os.environ[prefix + name] for key, name in
            (("id", "ARTIFACT_ID"), ("archiveDigest", "ARCHIVE_DIGEST"),
             ("manifestDigest", "MANIFEST_DIGEST"))}



def execution_origin(expected):
    return {"run": expected["run"], "attempt": expected["attempt"],
            "control": expected["control"], "url": expected["runUrl"]}


def run_report(ticket, observed, expected, browser=None):
    return {"run": ticket.run, "ticket": asdict(ticket), "execution": execution_origin(expected),
            "kind": "synthetic-git-fixture", "result": "PASS" if observed == "fixed" else "FAIL",
            "expected": "fixed", "observed": observed, "browser": browser}


def probe_browsers(expected, value):
    if expected["runUrl"] is None:
        return None
    script = Path(__file__).with_name("b_browser.mjs").resolve()
    try:
        result = run(["node", str(script), value], check=True, capture_output=True, timeout=75)
        require(len(result.stdout) <= 4096, "browser-output-limit")
        return json.loads(result.stdout)
    except (OSError, CalledProcessError, TimeoutExpired, ValueError):
        raise Rejected("browser-probe-unavailable") from None


def inbound(expected, producer, prefix="", with_bundle=False):
    origin = descriptor(prefix)
    members = {"manifest.json": LIMIT}
    if with_bundle:
        members[BUNDLE_NAME] = MAX_BUNDLE
    entries = read_members(os.environ[prefix + "INBOUND"], origin["id"],
                           origin["archiveDigest"], members, archive_limit=LIMIT + MAX_BUNDLE + 4096)
    payload = unseal(entries["manifest.json"], expected, producer, origin["manifestDigest"])
    return payload, origin, entries.get(BUNDLE_NAME)


class WorkflowValidation(SimulatedValidation):
    def __init__(self, expected):
        super().__init__()
        self.expected = expected

    def classify(self, report, ticket):
        require(type(report) is dict and report.get("observed") in ("fixed", "broken-a"),
                "stage-observation")
        browser = report.get("browser")
        require(report == run_report(ticket, report["observed"], self.expected, browser),
                "stage-report")
        if self.expected["runUrl"] is None:
            require(browser is None, "browser-local-origin")
        else:
            require(type(browser) is list and len(browser) == 3, "browser-matrix")
            for item, name in zip(browser, ("chromium", "firefox", "webkit")):
                require(type(item) is dict and item.keys() ==
                        {"engine", "version", "viewport", "observed", "result"} and
                        item["engine"] == name and isinstance(item["version"], str) and
                        0 < len(item["version"]) <= 64 and
                        item["viewport"] == {"width": 1440, "height": 900} and
                        item["observed"] == report["observed"] and
                        item["result"] == report["result"], "browser-result")
        return report["result"]


def time_gate():
    epoch = int(os.environ["POC_EPOCH"])
    require(0 <= int(time.time()) - epoch < AUTH.seconds, "workflow-time-limit")


def outbound(expected, producer, payload):
    time_gate()
    raw = seal(expected, producer, payload)
    Path(os.environ["OUTBOUND"]).write_bytes(raw)
    with Path(os.environ["GITHUB_OUTPUT"]).open("a") as output:
        print(f"manifest_digest={digest(raw)}", file=output)


def initial(expected):
    mode = os.environ["POC_CASE"]
    require(mode in ("initial-pass", "correction"), "scenario")
    observed = "fixed" if mode == "initial-pass" else "broken-a"
    tree = fixture(expected, observed)
    coordinator = Coordinator(AUTH, tree, WorkflowValidation(expected),
                              SimulatedAgent(()), lambda: 0)
    value = tree.git("show", f"{tree.initial}:{FIXTURE}")
    report = run_report(coordinator.pending, value, expected, probe_browsers(expected, value))
    validation = coordinator.validation
    require(validation.classify(report, coordinator.pending) == report["result"], "initial-result")
    if mode == "initial-pass":
        require(coordinator.receive(report) == "REVISIÓN HUMANA", "initial-pass")
    outbound(expected, "validate", {"report": report, "journal": coordinator.journal,
                                   "syntheticBase": tree.initial, "iteration": 0})
    with Path(os.environ["GITHUB_OUTPUT"]).open("a") as output:
        print(f"intervention={'yes' if mode == 'correction' else 'no'}", file=output)


def propose(expected):
    state, origin, _ = inbound(expected, "validate")
    validation = WorkflowValidation(expected)
    ticket = validation.request(AUTH, AUTHORIZED_BASE, 0)
    require(validation.classify(state["report"], ticket) == "FAIL" and
            state["report"]["observed"] == "broken-a", "proposal-without-failure")
    proof = correct_fixture()
    proposal = SimulatedAgent((EDIT,)).propose(1)
    require(verified_edits(proposal, AUTH) == dict(EDIT), "unexpected-correction")
    outbound(expected, "correct", {"proposal": asdict(proposal), "validation": state,
                                    "validationOrigin": origin, "iteration": 1,
                                    "isolation": proof})


class ReviewedProposal:
    def __init__(self, proposal):
        self.proposal = proposal

    def propose(self, iteration):
        require(iteration == 1, "unexpected-iteration")
        return self.proposal


def verify_isolation(proof):
    require(type(proof) is dict and proof.get("profile") == CHILD_LABEL and
            proof.get("launcherProfile") == LAUNCHER_LABEL and
            proof.get("loadedProfiles") == list(LOADED_LABELS) and
            proof.get("profileSha256") == PROFILE_SHA256 and
            proof.get("distributionExecutable") == "/usr/bin/bwrap" and
            proof.get("environmentKeys") == list(ENVIRONMENT_KEYS) and
            isinstance(proof.get("distributionSha256"), str) and HEX.fullmatch(proof["distributionSha256"]) and
            type(proof.get("protectedFileDigests")) is dict and
            set(proof["protectedFileDigests"]) == {"HEAD", "test_feedback.py", "protection.py"} and
            all(isinstance(value, str) and HEX.fullmatch(value)
                for value in proof["protectedFileDigests"].values()) and
            all(proof.get(key) is True for key in ("networkNamespaceIsolated",
                "protectedResourcesAbsent", "hostNetworkPositiveControl",
                "hostListenerUnreached", "protectedCanaryUnchanged")) and
            all(proof.get(key) is True for key in ("processIdentityVerified", "fixtureSnapshotsUnchanged", "observedProcessExited")) and
            proof.get("seccompMode") == 2 and proof.get("seccompPolicySha256") == digest(policy()) and
            proof.get("appArmorGlobalPolicy") == "1" and
            isinstance(proof.get("protectedCanarySha256"), str) and HEX.fullmatch(proof["protectedCanarySha256"]) and
            type(proof.get("fixtureSnapshot")) is dict and
            set(proof["fixtureSnapshot"]) == {"protected", "modify", "delete", "rename",
                                              "source", "replace", "renamed"} and
            proof["fixtureSnapshot"]["renamed"] is None and
            proof.get("inheritedDescriptors") == [0, 1, 2] and
            proof.get("hostSocketControls") == {"ipv4": 0, "ipv6": 0} and
            proof.get("hostMutationControls") == dict.fromkeys(("D03", "D04", "D05", "D06"), 0) and
            {"/", "/protected"} <= set(proof.get("readOnlyMounts", [])), "j02-isolation-proof")
    process = proof.get("process")
    require(type(process) is dict and
            set(process) == {"pid", "startTicks", "seccompFilters", "launcherSeccompFilters"} and
            all(type(value) is int and value >= 0 for value in process.values()) and
            process["pid"] > 0 and process["startTicks"] > 0 and
            process["seccompFilters"] > process["launcherSeccompFilters"], "j02-process-proof")
    verify_controls(proof["confinedControls"])


def integrate(expected):
    state, correction_origin, _ = inbound(expected, "correct")
    trusted, validation_origin, _ = inbound(expected, "validate", "VALIDATION_")
    require(state.keys() == {"proposal", "validation", "validationOrigin", "iteration", "isolation"} and
            state["validation"] == trusted and state["validationOrigin"] == validation_origin and
            type(state["iteration"]) is int and state["iteration"] == 1 and
            correction_origin["id"] != validation_origin["id"], "validation-changed")
    proof = state["isolation"]
    if expected["runUrl"] is not None:
        verify_isolation(proof)
    item = state["proposal"]
    require(type(item) is dict and item.keys() == {"diagnosis", "edits", "checks", "justification"}
            and type(item["edits"]) is list and type(item["checks"]) is list
            and all(type(edit) is list for edit in item["edits"]), "proposal-schema")
    proposal = Proposal(item["diagnosis"], tuple(map(tuple, item["edits"])),
                        tuple(item["checks"]), item["justification"])
    require(verified_edits(proposal, AUTH) == dict(EDIT), "unexpected-correction")
    tree = fixture(expected)
    require(trusted.get("iteration") == 0 and trusted.get("syntheticBase") == tree.initial,
            "stale-validation")
    coordinator = Coordinator(AUTH, tree, WorkflowValidation(expected),
                              ReviewedProposal(proposal), lambda: 0)
    require(trusted["journal"] == coordinator.journal and
            coordinator.validation.classify(trusted["report"], coordinator.pending) == "FAIL",
            "validation-state")
    require(coordinator.receive(trusted["report"]) == "VALIDANDO", "integration-stopped")
    bundle = export_bundle(tree, Path(os.environ["OUTBOUND"]).resolve().with_name(BUNDLE_NAME))
    outbound(expected, "integrate", {"bundle": bundle, "journal": coordinator.journal,
                                     "ticket": asdict(coordinator.pending), "iteration": 1,
                                     "validationOrigin": validation_origin,
                                     "correctionOrigin": correction_origin, "isolation": proof})


def revalidate(expected):
    state, origin, raw = inbound(expected, "integrate", with_bundle=True)
    require(state.keys() == {"bundle", "journal", "ticket", "iteration", "validationOrigin",
                             "correctionOrigin", "isolation"} and type(state["iteration"]) is int and
            state["iteration"] == 1, "integration-state")
    for prefix, field in (("VALIDATION_", "validationOrigin"), ("CORRECTION_", "correctionOrigin")):
        require(state[field] == descriptor(prefix), "stale-origin")
    ids = {origin["id"], state["validationOrigin"]["id"], state["correctionOrigin"]["id"]}
    require(len(ids) == 3 and all(ID.fullmatch(value) for value in ids), "artifact-provenance")
    tree = fixture(expected)
    candidate = state["bundle"]["candidate"]
    require(isinstance(candidate, str) and SHA.fullmatch(candidate), "bundle-candidate")
    validation = WorkflowValidation(expected)
    initial = validation.request(AUTH, AUTHORIZED_BASE, 0)
    pending = validation.request(AUTH, candidate, 1)
    require(state["ticket"] == asdict(pending), "stale-ticket")
    journal = state["journal"]
    require(type(journal) is list and len(journal) == 7, "intervention-journal")
    transitions = (
        ("AUTORIZADO", "authorization-verified"), ("VALIDANDO", "initial-sha-verified"),
        ("CLASIFICANDO", "FAIL"), ("CORRIGIENDO", "one-simulated-unit-reserved"),
        ("VERIFICANDO", "proposal-received"), ("NUEVO SHA", "independent-integration-passed"),
        ("VALIDANDO", "integrated-sha-verified"),
    )
    for index, (phase, reason) in enumerate(transitions):
        require(journal[index] == {"package": AUTH.package, "branch": AUTH.branch,
                "state": phase, "reason": reason, "sha": AUTHORIZED_BASE if index < 5 else candidate,
                "iteration": int(index >= 3), "budget": int(index < 3), "retries": 0,
                "run": None if index == 0 else (pending.run if index == 6 else initial.run)},
                "stale-journal")
    import_bundle(tree, tree.path / BUNDLE_NAME, raw, state["bundle"])
    value = tree.git("show", f"{candidate}:{FIXTURE}")
    report = run_report(pending, value, expected, probe_browsers(expected, value))
    require(validation.classify(report, pending) == "PASS", "revalidation-stopped")
    journal.extend((journal[-1] | {"state": "CLASIFICANDO", "reason": "PASS"},
                    journal[-1] | {"state": "REVISIÓN HUMANA", "reason": "pass-awaits-acceptance"}))
    outbound(expected, "revalidate", {"sha": candidate, "journal": journal, "report": report,
                                       "integrationOrigin": origin, "bundle": state["bundle"], "isolation": state["isolation"]})


if __name__ == "__main__":
    try:
        # The trusted first job's epoch travels as a bounded workflow output.
        time_gate()
        expected = stage_identity(os.environ["POC_RUN"], os.environ["POC_ATTEMPT"],
                                  os.environ["POC_CONTROL"], os.environ["POC_BASE"])
        stages = {"validate": initial, "correct": propose, "integrate": integrate, "revalidate": revalidate}
        stages[sys.argv[1]](expected)
        print(f"{sys.argv[1]} PASS")
    except Rejected as error:
        print(f"PARADA: {error}", file=sys.stderr)
        raise SystemExit(1) from None
    except (ValueError, KeyError, OSError, RuntimeError, BadZipFile, CalledProcessError, TypeError, AttributeError, IndexError) as error:
        print(f"PARADA: {type(error).__name__}", file=sys.stderr)
        raise SystemExit(1) from None
