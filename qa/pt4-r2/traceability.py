"""Verifica las fuentes fijadas y conserva la traza individual R2."""
import csv
import hashlib
import json
import re
import subprocess
from pathlib import Path

BASE = "34f9af293c731b0afbe52075dbf9a15663e7344a"
TESTED = "72bc8f497c3c15d992c6c64c53c676d42ba892e2"
DOCUMENTAL = "b8aef4232a40bc27c0d13649aa9d4350ec44d74b"
DESIGN = "d837910d8ca9595d716f7463a21eade5b775f054"
MANDATE = "cc2d5f36094643a401ce36ccaa4251f1b1ed933f"
REGISTER = "e37513c28bc47ee8fa08296bf782a86311fd79a7"
LAUNCH = "ad977ac916a8a1b9dc752cda03335b2552623548"
DIRECTORY = "06_WEB/development/work-packages/EXEC-003/PT4.8"
OUTPUT = Path(__file__).parent


def git(*args):
    return subprocess.check_output(["git", *args])


def content(revision, name):
    return git("show", f"{revision}:{DIRECTORY}/{name}")


def main():
    web = git("rev-parse", f"{BASE}:web").decode().strip()
    assert web == git("rev-parse", f"{TESTED}:web").decode().strip()
    print("Árbol web", web)
    mandate = content(MANDATE, "R2-FID-002-MANDATO-CORRECTIVO-CODEX-v02.md")
    register_name = "R2-FID-001-REGISTRO-CORRECTIVOS.md"
    register = content(REGISTER, register_name)
    launch = content(LAUNCH, "DEC-WEB-R2-FID-002-LAUNCH-001.md")
    assert git("rev-parse", f"{REGISTER}:{DIRECTORY}/{register_name}").decode().strip() ==         "f644a60024b747648aa304fde9675efa28b314a9"
    for label, blob in (("mandato", mandate), ("registro", register), ("autorización", launch)):
        print(label, hashlib.sha256(blob).hexdigest())
    manifest = json.loads(content(DESIGN, "manifest.json"))
    assert len(manifest) == 71
    for name, metadata in manifest.items():
        data = content(DESIGN, name)
        assert metadata["sha256"] == hashlib.sha256(data).hexdigest() and metadata["bytes"] == len(data), name
    for page in range(62, 102):
        assert content(DOCUMENTAL, f"diagramas/pagina-{page:03}.svg")
    print("Manifiesto", len(manifest), "figuras", 40)
    v06 = content(DOCUMENTAL, "PREP-001-ENCARGO-CODEX-v06.md").decode()
    for name, revision in re.findall(r"^- (.+?) @ ([0-9a-f]{40})$", v06, re.M):
        git("cat-file", "-e", f"{revision}^{{commit}}")
        if "." in name and not re.fullmatch(r"PT4\.[456]", name):
            print("Fuente", name, revision, hashlib.sha256(content(revision, name)).hexdigest())
        else:
            print("Corte", name, revision)
    assigned = {}
    for block, increment, number, ids in re.findall(
        r"^\| (B\d\d) \| .*? \| (R\d) \| (\d+) \| (FID.*?) \|$", mandate.decode(), re.M
    ):
        keys = re.findall(r"FID-\d\d-C\d\d", ids)
        assert len(keys) == int(number)
        for key in keys:
            assert key not in assigned
            assigned[key] = (block, increment)
    rows = re.findall(r"^\| (FID-\d\d-C\d\d) \| (.+?) \| (.+?) \|$", register.decode(), re.M)
    assert len(rows) == len(assigned) == 63 and len({row[0] for row in rows}) == 63
    matrix = OUTPUT / "correctivos.csv"
    canonical_rows = {key: (*assigned[key], finding, criterion) for key, finding, criterion in rows}
    if matrix.exists():
        with matrix.open(encoding="utf-8", newline="") as stream:
            stored = {
                row["id"]: (row["bloque"], row["incremento"], row["correctivo_original"], row["criterio_original"])
                for row in csv.DictReader(stream)
            }
        assert stored == canonical_rows
    else:
        with matrix.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream, lineterminator="\n")
            writer.writerow(["id", "bloque", "incremento", "correctivo_original", "criterio_original",
                             "implementacion", "prueba_tarea", "resultado", "sha", "evidencia", "reserva"])
            for key, values in canonical_rows.items():
                writer.writerow([key, *values, "", "", "NOT RUN", "", "",
                                 "Criterio íntegro pendiente de verificación individual."])
    print("Correctivos", len(rows), "bloques", len({block for block, _ in assigned.values()}))


if __name__ == "__main__":
    main()
