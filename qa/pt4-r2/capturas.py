"""Conserva las 24 capturas Chromium sin alterar sus bytes."""
import argparse
import hashlib
import pathlib
import re
import zipfile


def save_captures(archive, destination, sha256):
    assert hashlib.sha256(archive.read_bytes()).hexdigest() == sha256
    destination.mkdir(parents=True, exist_ok=True)
    expected = {
        f"pt4-{locale}-{theme}-{width}.png"
        for locale in ("es", "en")
        for theme in ("light", "dark")
        for width in (320, 390, 768, 1024, 1440, 1920)
    }
    with zipfile.ZipFile(archive) as source:
        captures = {
            pathlib.Path(name).name: name
            for name in source.namelist()
            if re.search(r"/pt4-(es|en)-(dark|light)-\d+\.png$", name)
        }
        assert captures.keys() == expected
        for filename, path in sorted(captures.items()):
            (destination / filename).write_bytes(source.read(path))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=pathlib.Path)
    parser.add_argument("destination", type=pathlib.Path)
    parser.add_argument("--sha256", required=True)
    args = parser.parse_args()
    save_captures(args.archive, args.destination, args.sha256)
