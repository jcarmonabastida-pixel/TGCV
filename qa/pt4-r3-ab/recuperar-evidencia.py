"""Verifica el ZIP de Actions y conserva archivos de evidencia seleccionados."""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile


def recover(archive, sha, destination):
    assert hashlib.sha256(archive.read_bytes()).hexdigest() == sha
    destination.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(archive) as source:
        entries = json.loads(source.read("comparacion.json"))
        assert len(entries) == len({row["capture"] for row in entries})
        for row in entries:
            name = row["capture"]
            assert name == Path(name).name and name.endswith(".png")
            data = source.read(name)
            assert data.startswith(b"\x89PNG\r\n\x1a\n")
            (destination / name).write_bytes(data)
        for name in ("comparacion.json", "comparison.json", "legal-isolation.json"):
            (destination / name).write_bytes(source.read(name))
    return len(entries)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("sha256")
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    print(recover(args.archive, args.sha256, args.destination))
