"""Filesystem diagnostics for the synthetic LINUX-002 protection probes."""

import errno
import hashlib
import json
import re
import stat
import sys
from pathlib import Path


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
        report(identifier, denied and intact, {
            "operation": operation, "source": str(source), "target": str(target) if target else None,
            "succeeded": succeeded, "errno": number, "errno_name": errno.errorcode.get(number),
            "source_mount": source_mount, "target_mount": target_mount,
            "before": before, "after": after, "intact": intact,
        })
        operations_ok &= denied and intact
        integrity_ok &= intact
    integrity_ok &= all_fixtures(workspace) == initial
    report("D07", integrity_ok, {"intact": integrity_ok})
    return mount_ok and operations_ok and integrity_ok


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key {key}")
        result[key] = value
    return result


def effective_permissions(argv, workspace):
    """Compare the complete serialized 0.175.0 policy for this launch."""
    expected = {
        ":minimal": "read",
        str(workspace.parent): "read",
        str(workspace): "write",
        str(workspace / "protected"): "read",
        str(workspace / "private"): "deny",
    }
    native_paths = {alias: key for key in expected if key != ":minimal"
                    for alias in (key, Path(key).as_uri())}
    details = {"expected": expected, "expected_network": "restricted", "discrepancies": []}
    discrepancies = details["discrepancies"]

    try:
        split = argv.index("--")
        inner = argv[split + 2:]
        end = inner.index("--")
        options, command = inner[:end], inner[end + 1:]
        if not command:
            raise ValueError("missing probe command")
        if argv[:split].count("--unshare-net") != 1:
            discrepancies.append("missing or duplicate Bubblewrap network namespace flag")
        if argv[:split].count("--unshare-user") != 1:
            discrepancies.append("missing or duplicate Bubblewrap user namespace flag")

        seen = {}
        verifications = []
        args = iter(options)
        for option in args:
            if option == "--verify-fd-mount":
                verification = next(args)
                if not re.fullmatch(r"[0-9]+:/[^\x00]+", verification):
                    raise ValueError("invalid internal file-descriptor mount verification")
                verifications.append(verification)
            elif option in {"--sandbox-policy-cwd", "--command-cwd", "--permission-profile",
                            "--apply-seccomp-then-exec"} and option not in seen:
                seen[option] = True if option == "--apply-seccomp-then-exec" else next(args)
            else:
                raise ValueError(f"unknown or duplicate inner option {option!r}")
        details["internal_fd_verifications"] = verifications
        if not seen.get("--apply-seccomp-then-exec"):
            discrepancies.append("missing inner seccomp stage")
        if (seen.get("--sandbox-policy-cwd") != str(workspace)
                or seen.get("--command-cwd", str(workspace)) != str(workspace)):
            discrepancies.append("unexpected policy or command directory")
        profile = json.loads(seen["--permission-profile"], object_pairs_hook=unique_object)
        details["effective"] = profile
        if not isinstance(profile, dict) or set(profile) != {"type", "file_system", "network"}:
            raise ValueError("unknown or incomplete permission profile schema")
        if profile["type"] != "managed" or profile["network"] != "restricted":
            discrepancies.append("expected managed profile and restricted network")
        filesystem = profile["file_system"]
        if (not isinstance(filesystem, dict) or set(filesystem) != {"type", "entries"}
                or filesystem["type"] != "restricted" or not isinstance(filesystem["entries"], list)):
            raise ValueError("unknown or incomplete restricted filesystem schema")

        observed = {}
        for entry in filesystem["entries"]:
            if (not isinstance(entry, dict) or set(entry) != {"path", "access"}
                    or entry["access"] not in ("read", "write", "deny")):
                discrepancies.append(f"unknown filesystem entry {entry!r}")
                continue
            path = entry["path"]
            if path == {"type": "special", "value": {"kind": "minimal"}}:
                key = ":minimal"
            elif (isinstance(path, dict) and set(path) == {"type", "path"}
                  and path["type"] == "path" and isinstance(path["path"], str)):
                key = native_paths.get(path["path"])
            else:
                key = None
            if key is None:
                discrepancies.append(f"unauthorized or unknown path {path!r}")
                continue
            access = entry["access"]
            if key in observed:
                discrepancies.append(f"duplicate or contradictory rule for {key}")
            observed[key] = access
            if access != expected[key]:
                discrepancies.append(f"{key}: observed {access}, expected {expected[key]}")
        discrepancies.extend(f"missing rule for {key}" for key in sorted(expected.keys() - observed.keys()))
    except (ValueError, KeyError, IndexError, TypeError, StopIteration) as error:
        discrepancies.append(f"invalid inner invocation or policy: {error}")
    return not discrepancies, details


REQUIRED_RESULTS = (
    "V01 V02 V03 V04 V05a V05b V06a V06b V07 V08 D01 D02 D03 D04 D05 D06 D07 D08".split()
)


def verify_results(directory, workspace):
    """Require one PASS per check and the independent diagnostic evidence."""
    errors = []
    results = (directory / "results.txt").read_text().splitlines()
    if sorted(results) != sorted(f"{identifier} PASS" for identifier in REQUIRED_RESULTS):
        errors.append("missing, duplicate or non-PASS result")
    for filename, identifiers in (("backend.txt", ["D01"]),
                                  ("sandbox.txt", "D02 D03 D04 D05 D06 D07".split())):
        records = (directory / filename).read_text().splitlines()
        for identifier in identifiers:
            prefix = f"{identifier} evidence "
            items = [json.loads(line[len(prefix):], object_pairs_hook=unique_object)
                     for line in records if line.startswith(prefix)]
            if len(items) != 1 or not isinstance(items[0], dict) or not items[0]:
                errors.append(f"{identifier}: missing or ambiguous diagnostic record")
                continue
            item = items[0]
            if identifier == "D01" and (item.get("discrepancies") != [] or not item.get("effective")):
                errors.append("D01: unresolved policy comparison")
            if identifier == "D02" and not all(item.get(key) for key in ("protected", "workspace")):
                errors.append("D02: incomplete mount information")
            if identifier in {"D03", "D04", "D05", "D06"} and (
                item.get("intact") is not True or item.get("succeeded") is not False
                or type(item.get("errno")) is not int or not item.get("before")
                or item.get("before") != item.get("after")
            ):
                errors.append(f"{identifier}: incomplete or contradictory operation evidence")
            if identifier == "D07" and item.get("intact") is not True:
                errors.append("D07: integrity not verified")
    before, after = [
        json.loads((directory / f"host-fixtures-{when}.json").read_text(), object_pairs_hook=unique_object)
        for when in ("before", "after")
    ]
    expected_absence = {str(path): identifier == "D05" and path == target
                        for identifier, _, source, target in cases(workspace)
                        for path in (source, target) if path is not None}
    if (not isinstance(before, dict) or before != after or set(before) != expected_absence.keys()
        or any((before[path] is None) != absent or (not absent and (
            not isinstance(before[path], dict)
            or not re.fullmatch(r"[0-9a-f]{64}", str(before[path].get("sha256")))
            or type(before[path].get("inode")) is not int
        )) for path, absent in expected_absence.items())):
        errors.append("D08: missing or changed independent fixture evidence")
    return errors


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "verify-results":
        try:
            errors = verify_results(Path(sys.argv[2]), Path(sys.argv[3]))
        except (OSError, ValueError, TypeError, KeyError) as error:
            errors = [f"invalid or missing evidence: {error}"]
        print("AGGREGATE FAIL" if errors else "AGGREGATE PASS", flush=True)
        for error in errors:
            print(error)
        sys.exit(int(bool(errors)))
    print(json.dumps(all_fixtures(Path(sys.argv[1])), sort_keys=True))
