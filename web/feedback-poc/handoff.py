"""Verify immutable same-run handoffs before decoding or using their contents."""

from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import re
import stat
from zipfile import ZipFile

from contract import require

LIMIT = 65536
REPO = "jcarmonabastida-pixel/TGCV"
BRANCH = "web/pt0-feedback-poc"
PACKAGE = "PT0-TRANS-04B.3b.2"
HEX = re.compile(r"[0-9a-f]{64}")
SHA = re.compile(r"[0-9a-f]{40}")
ID = re.compile(r"[1-9][0-9]{0,19}")


def digest(content):
    return sha256(content).hexdigest()


def encode(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()


def unique_object(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs), "duplicate-keys")
    return result


def decode(raw):
    require(len(raw) <= LIMIT, "oversize-content")
    data = json.loads(raw, object_pairs_hook=unique_object)
    require(raw == encode(data), "noncanonical-json")
    return data


def identity(run, attempt, control, candidate):
    require(ID.fullmatch(run) and attempt == "1", "run-attempt")
    require(SHA.fullmatch(control) and SHA.fullmatch(candidate), "sha")
    return {"package": PACKAGE, "repository": REPO, "branch": BRANCH, "run": run,
            "attempt": attempt, "control": control, "candidate": candidate, "iteration": 0}


def seal(expected, producer, payload):
    body = encode(payload)
    return encode({"version": 1, "identity": expected, "producer": producer,
                   "payloadDigest": digest(body), "payload": payload})


def unseal(raw, expected, producer, expected_digest):
    require(HEX.fullmatch(expected_digest) and digest(raw) == expected_digest, "handoff-digest")
    data = decode(raw)
    require(type(data) is dict and data.keys() ==
            {"version", "identity", "producer", "payloadDigest", "payload"}, "manifest-schema")
    require(type(data["version"]) is int and data["version"] == 1 and
            encode(data["identity"]) == encode(expected) and data["producer"] == producer,
            "manifest-origin")
    require(digest(encode(data["payload"])) == data["payloadDigest"], "payload-digest")
    return data["payload"]


def read_artifact(directory, artifact_id, archive_digest):
    return read_members(directory, artifact_id, archive_digest, {"manifest.json": LIMIT})["manifest.json"]


def read_members(directory, artifact_id, archive_digest, members, *, archive_limit=LIMIT):
    # The producer's artifact ID and digests come from trusted needs outputs.
    # The pinned download action binds the requested ID to the current run.
    require(ID.fullmatch(artifact_id) and HEX.fullmatch(archive_digest), "artifact-descriptor")
    root = Path(directory)
    require(root.is_dir() and not root.is_symlink(), "artifact-directory")
    entries = list(root.iterdir())
    require(len(entries) == 1, "artifact-count")
    descriptor = os.open(entries[0], os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(descriptor, "rb") as stream:
        metadata = os.fstat(stream.fileno())
        require(stat.S_ISREG(metadata.st_mode) and metadata.st_size <= archive_limit, "archive-file")
        zipped = stream.read(archive_limit + 1)
    require(len(zipped) == metadata.st_size and digest(zipped) == archive_digest, "archive-digest")
    with ZipFile(BytesIO(zipped)) as archive:
        entries = archive.infolist()
        require(len(entries) == len(members), "archive-members")
        contents = {}
        for item in entries:
            mode = item.external_attr >> 16
            name = item.filename
            require(name in members and name not in contents and item.orig_filename == name and
                    stat.S_IFMT(mode) in (0, stat.S_IFREG) and not (mode & 0o7111) and
                    item.file_size <= members[name], "archive-entry")
            with archive.open(item) as stream:
                raw = stream.read(members[name] + 1)
            require(len(raw) == item.file_size, "archive-size")
            contents[name] = raw
    return contents
