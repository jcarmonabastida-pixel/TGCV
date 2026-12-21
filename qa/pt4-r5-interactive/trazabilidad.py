"""Extend exact R4 matrices with explicit, independently recorded R5 results."""

import argparse
import csv
import json
from collections import Counter
from pathlib import Path


HERE = Path(__file__).resolve().parent
R4 = HERE.parent / "pt4-r4-cd"
BASE = "f60caa15878118b8d83ae423c2544089437bee54"
ORIGIN = f"https://github.com/jcarmonabastida-pixel/TGCV/blob/{BASE}/qa/pt4-r4-cd/"
MATRICES = {
    "correctivos.csv": ("id", 63, "criterio_original", "prueba_tarea"),
    "HV-FID.csv": ("hv", 113, "observacion_original", "tarea_oraculo_r4"),
    "AB-R.csv": ("reserva", 8, "criterio_HV002_literal", "oraculo_y_evidencia"),
    "requisitos.csv": ("id", 254, "criterio_original", "asercion_revisada"),
    "capacidades.csv": ("id", 40, "capacidad", "actuacion"),
    "grupos-qa.csv": ("id", 32, "estimulo", "oraculo"),
    "CAS.csv": ("id", 16, "criterio_original", "asercion_revisada"),
    "VIS.csv": ("id", 18, "criterio_original", "asercion_revisada"),
    "ACC-D.csv": ("id", 12, "criterio_original", "asercion_revisada"),
    "ACC-humana.csv": ("id", 8, "tarea", "oraculo"),
}
REQUIRED = ("prueba", "perfil", "sha", "evidencia", "reserva")


def load(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def write(path, rows):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def validate_baseline(matrices):
    fid = matrices["correctivos.csv"]
    assert sum(row["resultado"] == "PASS" for row in fid) == 7
    assert Counter(row["estado_r4"] for row in fid) == {"PARTIAL": 25, "NOT RUN": 38}
    assert Counter(row["resultado_diferencial"] for row in matrices["AB-R.csv"]) == {"PARTIAL": 8}
    assert Counter(row["estado_r4"] for row in matrices["CAS.csv"]) == {"PARTIAL": 15, "NOT RUN": 1}
    assert Counter(row["estado_r4"] for row in matrices["grupos-qa.csv"]) == {"PARTIAL": 29, "NOT RUN": 3}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidato", required=True, help="SHA técnico objeto de recepción")
    parser.add_argument("--resultados", type=Path, default=HERE / "resultados-por-id.json")
    parser.add_argument("--salida", type=Path, default=HERE / "matrices")
    args = parser.parse_args()
    results = json.loads(args.resultados.read_text(encoding="utf-8"))
    matrices = {name: load(R4 / name) for name in MATRICES}
    validate_baseline(matrices)
    known = set()
    args.salida.mkdir(parents=True, exist_ok=True)
    for name, (key, count, literal, oracle) in MATRICES.items():
        original = matrices[name]
        assert len(original) == count == len({row[key] for row in original}), name
        updated = []
        for line, row in enumerate(original, start=2):
            identifier = row[key]
            index = name + "#" + identifier
            known.add(index)
            result = results.get(index, {})
            status = result.get("resultado", "NOT RUN")
            assert status in {"PASS", "PARTIAL", "FAIL", "NOT RUN"}, index
            if status != "NOT RUN":
                assert all(result.get(field) for field in REQUIRED), index
            reserve = "Sin cotejo individual en R5. Consultar el criterio y su registro histórico."
            if name == "ACC-humana.csv":
                reserve = row["reserva"] or "Pendiente de comprobación humana."
            if identifier == "FC10":
                reserve = "Capacidad diferida según el mandato."
            updated.append({
                **row,
                "literal_r5": row[literal] or row.get("requisito", ""),
                "fuente_r5": row.get("fuente") or f"{ORIGIN}{name}#L{line}",
                "tarea_oraculo_r5": result.get("oraculo") or row[oracle] or row[literal],
                "prueba_prevista_r5": row.get("qa_acumulado") or row.get("qa_propuesto") or row[oracle],
                "sha_objetivo_r5": args.candidato,
                "prueba_r5": result.get("prueba", ""),
                "perfil_r5": result.get("perfil", ""),
                "sha_r5": result.get("sha", ""),
                "resultado_r5": status,
                "evidencia_r5": result.get("evidencia", ""),
                "reserva_r5": result.get("reserva", reserve),
            })
        write(args.salida / name, updated)
    assert set(results) <= known, sorted(set(results) - known)


if __name__ == "__main__":
    main()
