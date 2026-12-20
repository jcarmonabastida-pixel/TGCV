"""Indexa capturas comparables y sus huellas a partir del manifiesto del runner."""
import csv
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).parent
columns = (
    "corte", "version", "captura", "sha256", "caso", "fase", "instrumento",
    "modo", "profundidad", "id_tarea", "anchura_css", "idioma", "tema",
)
rows = []
for cut in ("A", "AB"):
    directory = HERE / "evidencias" / cut
    metadata = directory / "comparacion.json"
    if not metadata.is_file():
        continue
    for entry in json.loads(metadata.read_text(encoding="utf-8")):
        case = entry["scenario"]
        capture = directory / entry["capture"]
        rows.append((
            cut, entry["label"], capture.relative_to(HERE), hashlib.sha256(capture.read_bytes()).hexdigest(),
            case["fixture"], case.get("phase", "CONNECT" if case["fixture"] == "diamond" or cut == "AB" else "ALIGN"),
            case.get("tool", ""), "libre" if case.get("free") else "guiado",
            case.get("depth", "essential"), case["id"], case["width"], case["lang"], case["theme"],
        ))
assert rows
with (HERE / "indice-capturas.csv").open("w", encoding="utf-8", newline="") as stream:
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(columns)
    writer.writerows(rows)
print(len(rows))
