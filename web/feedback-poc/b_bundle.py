"""Git object transfer with an isolated, automatically removed quarantine."""

import fcntl
import os
from pathlib import Path
import re
from subprocess import CalledProcessError, TimeoutExpired
from tempfile import TemporaryDirectory
import zlib

from contract import Rejected, require
from git_adapter import FIXTURE, GIT_FILE_LIMIT, REF, LocalGitTree
from handoff import SHA, digest

BUNDLE_REF = "refs/tgcv-transfer/candidate"
MAX_BUNDLE = 256 * 1024
MAX_OBJECTS = 128
MAX_EXPANDED_BYTES = 2 * 1024 * 1024
# A single index-pack invocation writes a pack and SHA-1 index. Git's per-file
# cap bounds the pack even before inventory, alongside one bounded output spool.
PACK_NAME = re.compile(r"pack-([0-9a-f]{40})\.(pack|idx)")
MAX_PACK_INDEX = 4096 + 40 * MAX_OBJECTS
ZERO = "0" * 40


def describe(tree, candidate):
    parent = tree.initial
    require(SHA.fullmatch(candidate) and candidate != parent, "bundle-candidate")
    require(tree.git("rev-list", "--parents", "-n", "1", candidate) ==
            f"{candidate} {parent}", "bundle-parent")
    diff = tree.git("diff-tree", "--no-commit-id", "--raw", "--no-abbrev", "-r",
                    parent, candidate)
    require(re.fullmatch(r":100644 100644 [0-9a-f]{40} [0-9a-f]{40} M\t" +
                         re.escape(FIXTURE), diff), "bundle-scope")
    require(tree.git("rev-parse", f"{candidate}:{FIXTURE}") ==
            tree.git("hash-object", "--no-filters", "--stdin", data="fixed\n"), "bundle-fixture")
    return {"candidate": candidate, "parent": parent,
            "tree": tree.git("rev-parse", f"{candidate}^{{tree}}"),
            "diff": diff, "diffDigest": digest(diff.encode())}


def export_bundle(tree, path):
    candidate = tree.sha
    metadata = describe(tree, candidate)
    require(not path.exists(), "bundle-destination")
    tree.git("update-ref", BUNDLE_REF, candidate, ZERO)
    try:
        with TemporaryDirectory(dir=path.parent, prefix=".tgcv-export-") as temporary:
            bundle = Path(temporary) / "candidate.bundle"
            tree.git("bundle", "create", "--version=2", str(bundle), BUNDLE_REF, f"^{tree.initial}")
            with bundle.open("rb") as stream:
                raw = stream.read(MAX_BUNDLE + 1)
            inspect_header(raw, tree.initial, candidate)
            os.link(bundle, path)
    finally:
        tree.git("update-ref", "-d", BUNDLE_REF, candidate)
    return metadata | {"size": len(raw), "sha256": digest(raw)}


def pack_files(tree):
    files = sorted((tree.path / "objects/pack").iterdir())
    require(len(files) == 2 and all(path.is_file() and not path.is_symlink() and
            PACK_NAME.fullmatch(path.name) for path in files), "bundle-quarantine-files")
    index, pack = files
    require(index.suffix == ".idx" and pack.suffix == ".pack" and index.stem == pack.stem and
            index.stat().st_size <= MAX_PACK_INDEX and pack.stat().st_size <= GIT_FILE_LIMIT and
            index.stat().st_size + pack.stat().st_size <= GIT_FILE_LIMIT + MAX_PACK_INDEX,
            "bundle-quarantine-limit")
    return files


def publish(tree, candidate, files):
    directory = os.open(tree.path, os.O_RDONLY | os.O_DIRECTORY)
    try:
        fcntl.flock(directory, fcntl.LOCK_EX | fcntl.LOCK_NB)
        require(tree.git("rev-parse", REF) == tree.initial and
                candidate not in object_ids(tree), "bundle-stale")
        linked = []
        try:
            for source in files:
                destination = tree.path / "objects/pack" / source.name
                os.link(source, destination)
                linked.append(destination)
            tree.git("update-ref", REF, candidate, tree.initial)
        except BaseException:
            for destination in reversed(linked):
                destination.unlink()
            raise
    except BlockingIOError:
        raise Rejected("bundle-concurrent") from None
    finally:
        os.close(directory)


def import_bundle(tree, path, raw, expected):
    require(type(expected) is dict and expected.keys() ==
            {"candidate", "parent", "tree", "diff", "diffDigest", "size", "sha256"},
            "bundle-manifest")
    candidate = expected["candidate"]
    require(isinstance(candidate, str) and SHA.fullmatch(candidate) and
            expected["parent"] == tree.initial, "bundle-identity")
    require(type(expected["size"]) is int and 0 < len(raw) <= MAX_BUNDLE and
            len(raw) == expected["size"] and digest(raw) == expected["sha256"], "bundle-digest")
    packed_count = inspect_header(raw, tree.initial, candidate)
    preflight_pack(raw.partition(b"\n\n")[2], packed_count)
    require(tree.git("rev-parse", REF) == tree.initial, "bundle-stale")
    try:
        with TemporaryDirectory(dir=tree.path.parent, prefix=".tgcv-quarantine-") as temporary:
            root = Path(temporary)
            bundle = root / Path(path).name
            bundle.write_bytes(raw)
            quarantine = LocalGitTree(root / "repository")
            require(quarantine.initial == tree.initial, "bundle-base")
            before = object_ids(quarantine)
            require(candidate not in before, "bundle-stale")
            quarantine.git("bundle", "verify", str(bundle))
            quarantine.git("bundle", "unbundle", str(bundle))
            files = pack_files(quarantine)
            sizes = quarantine.git("cat-file", "--batch-all-objects",
                                   "--batch-check=%(objectname) %(objectsize)")
            added = [(oid, int(size)) for oid, size in (row.split() for row in sizes.splitlines())
                     if oid not in before]
            require(len(added) <= MAX_OBJECTS, "bundle-object-limit")
            require(sum(size for _, size in added) <= MAX_EXPANDED_BYTES, "bundle-expanded-limit")
            quarantine.git("fsck", "--strict", "--no-reflogs", candidate)
            reachable = set(quarantine.git("rev-list", "--objects", "--no-object-names", candidate).splitlines())
            require({oid for oid, _ in added} == reachable - before, "bundle-foreign-objects")
            require(packed_count == len(reachable - before), "bundle-redundant-objects")
            require(describe(quarantine, candidate) == {key: expected[key] for key in
                    ("candidate", "parent", "tree", "diff", "diffDigest")}, "bundle-description")
            publish(tree, candidate, files)
    except (CalledProcessError, TimeoutExpired):
        raise Rejected("bundle-pack-invalid") from None
    return candidate


def inspect_header(raw, parent, candidate):
    require(0 < len(raw) <= MAX_BUNDLE, "bundle-size")
    header, separator, pack = raw.partition(b"\n\n")
    lines = header.splitlines()
    require(separator and len(pack) >= 32 and pack.startswith(b"PACK") and
            len(lines) == 3 and
            lines[0] == b"# v2 git bundle" and
            lines[1].startswith(f"-{parent} ".encode()) and
            lines[2] == f"{candidate} {BUNDLE_REF}".encode(), "bundle-header")
    count = int.from_bytes(pack[8:12], "big")
    require(1 <= count <= MAX_OBJECTS, "bundle-object-limit")
    return count


def read_size(data, offset, first=0, bits=0):
    """Read Git's little-endian seven-bit size continuation."""
    for shift in range(bits, 63, 7):
        byte = data[offset]
        offset += 1
        first |= (byte & 127) << shift
        if byte < 128:
            return first, offset
    raise Rejected("bundle-pack-invalid")


def preflight_pack(pack, count):
    """Bound inflated entry data and the cumulative declared reconstruction."""
    require(pack[4:8] in (b"\0\0\0\2", b"\0\0\0\3"), "bundle-pack-invalid")
    data = pack[12:-20]  # Git verifies the pack checksum and actual delta graph.
    inflated_total = expanded_total = 0
    try:
        for _ in range(count):
            first = data[0]
            kind, size, offset = (first >> 4) & 7, first & 15, 1
            if first & 128:
                size, offset = read_size(data, offset, size, 4)
            inflated_total += size
            require(inflated_total <= MAX_EXPANDED_BYTES, "bundle-expanded-limit")
            require(kind in (1, 2, 3, 4, 6, 7), "bundle-pack-invalid")
            if kind == 6:
                # The offset encoding has a different value convention. Git
                # validates the actual offset, so only bound and skip it here.
                for _ in range(9):
                    byte = data[offset]
                    offset += 1
                    if byte < 128:
                        break
                else:
                    raise Rejected("bundle-pack-invalid")
            elif kind == 7:
                offset += 20
            inflater = zlib.decompressobj()
            entry = inflater.decompress(data[offset:], size + 1)
            require(inflater.eof and len(entry) == size, "bundle-pack-invalid")
            if kind in (6, 7):
                _, cursor = read_size(entry, 0)
                size, _ = read_size(entry, cursor)
            expanded_total += size
            require(expanded_total <= MAX_EXPANDED_BYTES, "bundle-expanded-limit")
            data = inflater.unused_data
        require(not data, "bundle-pack-invalid")
    except (IndexError, zlib.error):
        raise Rejected("bundle-pack-invalid") from None


def object_ids(tree):
    return set(tree.git("cat-file", "--batch-all-objects", "--batch-check=%(objectname)").splitlines())
