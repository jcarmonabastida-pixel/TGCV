"""Bounded Git TAR reader. Verify the raw Git tree without running Git filters."""
from contextlib import contextmanager, nullcontext
import hashlib
import hmac
import os
from pathlib import Path
import stat
import subprocess
import tarfile
from tempfile import TemporaryDirectory

from fixtures import GIT_ENV
from j04_diagnostics import stage

BLOCK = 512
MAX_TAR_BYTES = 128 * 1024**2
MAX_FILE_BYTES = 32 * 1024**2
MAX_PAYLOAD_BYTES = 112 * 1024**2
MAX_ENTRIES = 8192
MAX_DEPTH = 32
MAX_PAX_PATH_RECORD = 1024


def export_git_archive(root, tree, path):
    """Write from trusted Git with a kernel file-size cap and no raw diagnostics."""
    with path.open("xb") as output:
        subprocess.run(["/usr/bin/prlimit", f"--fsize={MAX_TAR_BYTES}:{MAX_TAR_BYTES}", "--",
                        "git", "archive", "--format=tar", tree], cwd=root, env=GIT_ENV,
                       stdin=subprocess.DEVNULL, stdout=output, stderr=subprocess.PIPE,
                       close_fds=True, timeout=30, check=True)
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def object_hash(kind, size):
    return hashlib.sha1(f"{kind} {size}\0".encode("ascii"), usedforsecurity=False)


def path_parts(member):
    # TarInfo removes the directory's trailing slash. Check before any IO.
    parts = member.name.split("/")
    if (len(parts) > MAX_DEPTH or any(part in ("", ".", "..") or part.casefold() == ".git"
                                      for part in parts)
            or any(ord(char) < 32 or ord(char) == 127 or char in "\\:" for char in member.name)):
        raise ValueError("archive-path")
    return tuple(parts)


def verify_archive(path, tree, digest, *, target=None):
    """Validate Git USTAR with bounded path-only PAX records."""
    flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK
    with os.fdopen(os.open(path, flags), "rb") as stream:
        metadata = os.fstat(stream.fileno())
        size = metadata.st_size
        if not stat.S_ISREG(metadata.st_mode) or not 2 * BLOCK <= size <= MAX_TAR_BYTES or size % BLOCK:
            raise ValueError("archive-size-or-type")
        archive_hash = hashlib.sha256()
        remaining = size

        def read(count):
            nonlocal remaining
            if count > remaining:
                raise ValueError("archive-truncated")
            data = stream.read(count)
            if len(data) != count:
                raise ValueError("archive-truncated")
            remaining -= count
            archive_hash.update(data)
            return data

        directories = {(): {}}
        count = payload = 0
        pax_path = None
        while True:
            header = read(BLOCK)
            if not any(header):
                if pax_path is not None or any(read(BLOCK)):
                    raise ValueError("archive-trailer")
                while remaining:
                    if any(read(min(65536, remaining))):
                        raise ValueError("archive-trailing-data")
                if stream.read(1):
                    raise ValueError("archive-grew")
                break
            count += 1
            if count > MAX_ENTRIES:
                raise ValueError("archive-entry-count")
            if header[257:265] != b"ustar\x0000" or header[156:157] not in (
                    tarfile.REGTYPE, tarfile.DIRTYPE, tarfile.XHDTYPE):
                raise ValueError("archive-format-or-entry-type")
            member = tarfile.TarInfo.frombuf(header, "utf-8", "strict")
            if member.type == tarfile.XHDTYPE:
                if pax_path is not None or not 0 < member.size <= MAX_PAX_PATH_RECORD or member.linkname:
                    raise ValueError("archive-pax-contract")
                record = read(member.size)
                prefix = str(member.size).encode("ascii") + b" path="
                if not record.startswith(prefix) or not record.endswith(b"\n") or any(read(-member.size % BLOCK)):
                    raise ValueError("archive-pax-record")
                pax_path = record[len(prefix):-1].decode("utf-8", "strict")
                continue
            if pax_path is not None:
                member.name = pax_path.removesuffix("/") if member.isdir() else pax_path
                pax_path = None
            parts = path_parts(member)
            parent = directories.get(parts[:-1])
            name = parts[-1].encode("utf-8")
            if parent is None or name in parent or member.mode & ~0o777 or (
                    member.linkname or member.size < 0 or member.size > MAX_FILE_BYTES):
                raise ValueError("archive-entry-contract")
            destination = target.joinpath(*parts) if target is not None else None
            if member.isdir():
                if member.size:
                    raise ValueError("archive-directory-size")
                directories[parts] = {}
                parent[name] = (b"40000", parts)
                if destination is not None:
                    destination.mkdir(mode=0o700)
                continue
            payload += member.size
            if payload > MAX_PAYLOAD_BYTES:
                raise ValueError("archive-payload-limit")
            blob = object_hash("blob", member.size)
            with (destination.open("xb") if destination is not None else nullcontext()) as output:
                left = member.size
                while left:
                    data = read(min(65536, left))
                    blob.update(data)
                    if output is not None:
                        output.write(data)
                    left -= len(data)
            if any(read(-member.size % BLOCK)):
                raise ValueError("archive-nonzero-padding")
            executable = bool(member.mode & 0o100)
            parent[name] = (b"100755" if executable else b"100644", blob.digest())
            if destination is not None:
                destination.chmod(0o700 if executable else 0o600)
        if not hmac.compare_digest(archive_hash.hexdigest(), digest):
            raise ValueError("archive-digest")

    hashes = {}
    for location, entries in reversed(directories.items()):
        if not entries:
            raise ValueError("archive-empty-directory")
        records = []
        # Git sorts directories as names with a virtual trailing slash.
        for name, (mode, child) in sorted(entries.items(), key=lambda entry: entry[0] + (
                b"/" if entry[1][0] == b"40000" else b"")):
            oid = hashes[child] if mode == b"40000" else child
            records.append(mode + b" " + name + b"\0" + oid)
        raw = b"".join(records)
        calculated = object_hash("tree", len(raw))
        calculated.update(raw)
        hashes[location] = calculated.digest()
    if not hmac.compare_digest(hashes[()].hex(), tree):
        raise ValueError("archive-tree")


@contextmanager
def prepared_tree(bundle, expected, manifest, *, phase):
    with TemporaryDirectory(prefix="c-J04-") as directory:
        root = Path(directory)
        with stage(phase):
            verify_archive(bundle / "tree.tar", expected, manifest["archive_sha256"], target=root)
        yield root
