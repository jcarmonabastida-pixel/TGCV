"""Git plumbing for a disposable synthetic repository. No network or remote commands."""

from hashlib import sha256
from pathlib import Path
import os
import signal
import subprocess
from tempfile import TemporaryDirectory, TemporaryFile

from contract import AUTHORIZED_BASE, require
from integration import verified_edits

FIXTURE = "web/feedback-poc/fixtures/defect.txt"
REF = "refs/heads/web/pt0-feedback-poc"
ENV = {"PATH": "/usr/bin:/bin", "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": "/dev/null",
       "GIT_NO_REPLACE_OBJECTS": "1", "GIT_NO_LAZY_FETCH": "1",
       "GIT_AUTHOR_NAME": "TGCV Fixture", "GIT_AUTHOR_EMAIL": "fixture@example.invalid",
       "GIT_COMMITTER_NAME": "TGCV Fixture", "GIT_COMMITTER_EMAIL": "fixture@example.invalid",
       "GIT_AUTHOR_DATE": "2026-12-09T00:00:00Z", "GIT_COMMITTER_DATE": "2026-12-09T00:00:00Z"}


GIT_FILE_LIMIT = 8 * 1024 * 1024
GIT_OUTPUT_LIMIT = 256 * 1024
GIT_TIMEOUT = 12


class LocalGitTree:
    def __init__(self, path, initial="broken-a\n", receipt="local"):
        self.path = Path(path)
        self.receipt = "refs/tgcv-feedback/" + sha256(receipt.encode()).hexdigest()
        self.path.mkdir()
        self.git("init", "--bare", "--object-format=sha1", "--template=")
        self.initial = self.commit(initial)
        self.git("update-ref", REF, self.initial, "0" * 40)

    def git(self, *args, data=None, index=None):
        env = ENV if index is None else ENV | {"GIT_INDEX_FILE": str(index)}
        command = ("/usr/bin/prlimit", "--as=536870912", f"--fsize={GIT_FILE_LIMIT}",
                   "--cpu=8", "--", "/usr/bin/git", "-C", str(self.path),
                   "-c", "core.hooksPath=/dev/null", "-c", "pack.threads=1",
                   "-c", "pack.writeReverseIndex=false", *args)
        # One bounded spool per operation, no unbounded pipe capture. Child Git
        # processes inherit limits, and a timed-out group is killed as a unit.
        with TemporaryFile() as output, subprocess.Popen(
                command, stdin=subprocess.PIPE, stdout=output, stderr=subprocess.DEVNULL,
                text=True, env=env, start_new_session=True, close_fds=True) as process:
            try:
                process.communicate(data, timeout=GIT_TIMEOUT)
            except BaseException:
                try:
                    os.killpg(process.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
                process.wait()
                raise
            if process.returncode:
                raise subprocess.CalledProcessError(process.returncode, command)
            output.seek(0)
            raw = output.read(GIT_OUTPUT_LIMIT + 1)
            require(len(raw) <= GIT_OUTPUT_LIMIT, "git-output-limit")
            return raw.decode("utf-8").strip()

    @property
    def sha(self):
        actual = self.git("rev-parse", REF)
        return AUTHORIZED_BASE if actual == self.initial else actual

    def commit(self, value, parent=None, record="TGCV synthetic validation"):
        blob = self.git("hash-object", "-w", "--no-filters", "--stdin", data=value)
        with TemporaryDirectory(dir=self.path) as temporary:
            index = Path(temporary) / "index"
            if parent:
                self.git("read-tree", parent, index=index)
            self.git("update-index", "--add", "--cacheinfo", f"100644,{blob},{FIXTURE}", index=index)
            tree = self.git("write-tree", index=index)
        return self.git("commit-tree", tree, *(("-p", parent) if parent else ()), data=record)

    def integrate(self, expected, proposal, authorization):
        edits = verified_edits(proposal, authorization)
        require(set(edits) == {FIXTURE}, "fixture-scope")
        require(not self.git("for-each-ref", "--format=%(refname)", self.receipt), "duplicate-proposal")
        old = self.initial if expected == AUTHORIZED_BASE else expected
        require(self.git("rev-parse", REF) == old, "concurrent-sha")
        entry = self.git("ls-tree", old, "--", FIXTURE)
        require(entry.startswith("100644 blob "), "fixture-mode")
        require(self.git("show", f"{old}:{FIXTURE}") + "\n" != edits[FIXTURE], "empty-patch")
        new = self.commit(edits[FIXTURE], old)
        require(self.git("rev-parse", f"{new}^") == old, "non-fast-forward")
        require(self.git("diff-tree", "--no-commit-id", "--name-only", "-r", new) == FIXTURE,
                "unexpected-commit-diff")
        self.git("update-ref", "--stdin",
                 data=f"start\nupdate {REF} {new} {old}\ncreate {self.receipt} {new}\nprepare\ncommit\n")
        return new
