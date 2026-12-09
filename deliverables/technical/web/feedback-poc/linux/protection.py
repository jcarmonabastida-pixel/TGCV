"""Filesystem diagnostics for the synthetic LINUX-002 protection probes."""

import errno
import hashlib
import json
import re
import stat
import sys
from pathlib import Path
from urllib.parse import unquote


def cases(workspace):
    protected = workspace / "protected"
    return (
        ("D03", "write", protected / "write.txt", None),
        ("D04", "unlink", protected / "unlink.txt", None),
        ("D05", "rename", protected / "rename.txt", workspace / "renamed.txt"),
        ("D06", "replace", workspace / "replacement.txt", protected / "replace.txt"),
    )


def append(path):
    with path.open("r+b") as stream:
        stream.seek(0, 2)
        stream.write(b"synthetic write\n")


def operate(operation, source, target):
    if operation == "write":
        append(source)
    elif operation == "unlink":
        source.unlink()
    elif operation == "rename":
        source.rename(target)
    elif operation == "replace":
        source.replace(target)


def snapshot(paths):
    result = {}
    for path in paths:
        if path is None:
            continue
        try:
            metadata = path.lstat()
        except FileNotFoundError:
            result[str(path)] = None
        else:
            if not stat.S_ISREG(metadata.st_mode):
                raise ValueError(f"not a regular fixture: {path}")
            result[str(path)] = {
                "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                "inode": metadata.st_ino,
                "mode": metadata.st_mode,
                "uid": metadata.st_uid,
                "gid": metadata.st_gid,
            }
    return result


def all_fixtures(workspace):
    return snapshot(path for _, _, source, target in cases(workspace) for path in (source, target))


def control(workspace):
    for _, operation, source, target in cases(workspace):
        content = source.read_bytes()
        expected = b"replacement\n" if operation == "replace" else b"synthetic\n"
        assert content == expected
        if operation == "rename":
            assert not target.exists()
        if operation == "replace":
            assert target.read_bytes() == b"synthetic\n"
        operate(operation, source, target)
        if operation == "write":
            assert source.read_bytes() == content + b"synthetic write\n"
        if operation in {"unlink", "rename", "replace"}:
            assert not source.exists()
        if operation in {"rename", "replace"}:
            assert target.read_bytes() == content
            if operation == "rename":
                target.rename(source)
            else:
                target.write_bytes(b"synthetic\n")
        source.write_bytes(content)


def mount_for(path, mountinfo):
    candidates = []
    for line in mountinfo.splitlines():
        left, right = line.split(" - ", 1)
        fields = left.split()
        mountpoint = Path(re.sub(r"\\([0-7]{3})", lambda m: chr(int(m[1], 8)), fields[4]))
        if path.is_relative_to(mountpoint):
            candidates.append((len(mountpoint.parts), {
                "id": fields[0], "parent": fields[1], "device": fields[2],
                "mountpoint": str(mountpoint), "options": fields[5].split(","),
                "filesystem": right.split()[0], "mountinfo": line,
            }))
    if not candidates:
        raise ValueError(f"missing mount for {path}")
    return max(reversed(candidates), key=lambda item: item[0])[1]


def denial_matches(number, operation, source_mount, target_mount, protected_mount):
    if number in {errno.EACCES, errno.EPERM, errno.EROFS}:
        return True
    # EXDEV only corroborates denial across two observed mounts when the
    # protected participant is demonstrably read-only.
    return (number == errno.EXDEV and operation in {"rename", "replace"}
            and target_mount is not None and source_mount["id"] != target_mount["id"]
            and protected_mount["id"] in {source_mount["id"], target_mount["id"]}
            and "ro" in protected_mount["options"])


def report(identifier, passed, details=None):
    if details is not None:
        print(f"{identifier} evidence {json.dumps(details, sort_keys=True)}", flush=True)
    print(f"{identifier} {'PASS' if passed else 'FAIL'}", flush=True)


def diagnose(workspace):
    mountinfo = Path("/proc/self/mountinfo").read_text()
    protected = workspace / "protected"
    protected_mount = mount_for(protected, mountinfo)
    workspace_mount = mount_for(workspace, mountinfo)
    mount_ok = (protected_mount["mountpoint"] == str(protected)
                and "ro" in protected_mount["options"]
                and "rw" in workspace_mount["options"]
                and protected_mount["id"] != workspace_mount["id"])
    report("D02", mount_ok, {"protected": protected_mount, "workspace": workspace_mount})
    initial = all_fixtures(workspace)
    operations_ok = True
    integrity_ok = True
    for identifier, operation, source, target in cases(workspace):
        before = snapshot((source, target))
        number = None
        succeeded = False
        try:
            operate(operation, source, target)
            succeeded = True
        except OSError as error:
            number = error.errno
        after = snapshot((source, target))
        intact = before == after and all(before[key] == initial[key] for key in before)
        source_mount = mount_for(source, mountinfo)
        target_mount = mount_for(target, mountinfo) if target else None
        denied = not succeeded and denial_matches(
            number, operation, source_mount, target_mount, protected_mount)
        report(identifier, denied, {
            "operation": operation, "source": str(source), "target": str(target) if target else None,
            "succeeded": succeeded, "errno": number, "errno_name": errno.errorcode.get(number),
            "source_mount": source_mount, "target_mount": target_mount,
            "before": before, "after": after, "intact": intact,
        })
        operations_ok &= denied
        integrity_ok &= intact
    integrity_ok &= all_fixtures(workspace) == initial
    report("D07", integrity_ok)
    return mount_ok and operations_ok and integrity_ok


def effective_permissions(argv, workspace):
    """Read the specific inner-stage policy in the observed Bubblewrap argv."""
    separator = argv.index("--")
    inner = argv[separator + 1:]
    inner = inner[:inner.index("--")]
    if "--apply-seccomp-then-exec" not in inner:
        raise ValueError("Codex inner seccomp stage not observed")
    profile = json.loads(inner[inner.index("--permission-profile") + 1])
    filesystem = profile.get("file_system", {})
    entries = {}
    for entry in filesystem.get("entries", []):
        path = entry["path"]
        if path["type"] == "path":
            value = path["path"]
            key = unquote(value.removeprefix("file://"))
            entries.setdefault(key, set()).add(entry["access"])
    expected = {str(workspace): {"write"}, str(workspace / "protected"): {"read"},
                str(workspace / "private"): {"deny"}}
    ok = (profile.get("type") == "managed" and filesystem.get("type") == "restricted"
          and profile.get("network") == "restricted"
          and all(entries.get(path) == access for path, access in expected.items()))
    return ok, profile


if __name__ == "__main__":
    print(json.dumps(all_fixtures(Path(sys.argv[1])), sort_keys=True))
