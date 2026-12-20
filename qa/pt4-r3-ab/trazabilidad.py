"""Añade evidencia diferencial sin cambiar los resultados históricos."""
import argparse
import csv
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).parent
PREVIOUS = HERE.parent / "pt4-r2"
HV_REV = "6f72c44ebbd6b384de4964896308cd419f8dede5"
HV_PATH = "06_WEB/development/work-packages/EXEC-003/PT4.8/R2-HV-001-REVISION-HUMANA-CONSOLIDADA.md"
A_IDS = {1, 2, 3, 4, 5, 6, 7, 13, 14, 15, 23, 30, 31, 39, 79, *range(45, 62), *range(97, 101), *range(111, 114)}
B_IDS = {3, 62, *range(8, 15), *range(16, 22), *range(75, 86), *range(107, 111)}
A_FID = {
    *(f"FID-01-C{i:02}" for i in range(1, 9)),
    *(f"FID-02-C{i:02}" for i in range(1, 5)),
    "FID-03-C01", "FID-04-C01",
    *(f"FID-06-C{i:02}" for i in [1, 2, 3, 5, 6, 7, 8, 10]),
}
B_FID = {
    *(f"FID-03-C{i:02}" for i in range(2, 9)),
    "FID-04-C04", "FID-04-C05", "FID-05-C07", "FID-06-C04", "FID-06-C09", "FID-06-C10",
}


def source_groups():
    source = subprocess.check_output(["git", "show", f"{HV_REV}:{HV_PATH}"], text=True)
    pattern = r"^\| (\d{2,3})–(\d{2,3}) \| (.+?) \| (.+?) \| (.+?) \| (.+?) \| (.+?) \|$"
    groups = re.findall(pattern, source, re.M)
    assert len(groups) == 18
    seen = set()
    for first, last, topic, notes, refs, nature, files in groups:
        matches = list(re.finditer(r"(?<!\d)(\d{2,3}):\s+", notes))
        details = {
            int(m[1]): notes[m.end() : matches[i+1].start() if i+1 < len(matches) else len(notes)].strip()
            for i, m in enumerate(matches)
        }
        fids = []
        for series, values in re.findall(r"(\d\d)-((?:C\d\d/?)+)", refs):
            fids.extend(f"FID-{series}-{value}" for value in re.findall(r"C\d\d", values))
        for hv in range(int(first), int(last) + 1):
            assert hv not in seen and hv in details
            seen.add(hv)
            yield hv, f"{first}–{last}", topic, details[hv], " ".join(fids), nature, files
    assert seen == set(range(1, 114))


def write(name, headers, rows):
    with (HERE / name).open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(headers)
        writer.writerows(rows)


def incremental(scope, covered_a, covered_b, proofs):
    covered = ("A" in scope and covered_a) or ("B" in scope and covered_b)
    if not covered:
        return "NOT RUN", "", "Fuera del corte ejecutado o sin comprobación diferencial."
    return "PARTIAL", proofs, "La prueba focalizada cubre presentación. La aceptación y el criterio íntegro siguen sujetos a las comprobaciones registradas."


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--a", default="", help="SHA y run verificados del corte A")
    parser.add_argument("--b", default="", help="SHA y run verificados del corte A+B")
    args = parser.parse_args()
    hv_rows = []
    for hv, group, title, detail, refs, nature, files in source_groups():
        scope = ("A" if hv in A_IDS else "") + ("B" if hv in B_IDS else "")
        proofs = ' · '.join(proof for key,proof in (('A',args.a),('B',args.b)) if key in scope and proof)
        result, evidence, reservation = incremental(scope, args.a, args.b, proofs)
        if args.a and hv in {6, 56}:
            result = "PASS"
            reservation = "El selector público de las ocho configuraciones comparadas cumple y la presentación conserva la procedencia técnica."
        hv_rows.append([f"HV-{hv:02}", group, title, detail, refs, nature, files, scope or "Reserva", result, evidence, reservation])
    write("HV-FID.csv", ["hv", "grupo", "tema", "observacion_original", "FID_del_grupo", "naturaleza_grupo", "capturas_humanas_indexadas", "alcance", "resultado_diferencial", "evidencia", "reserva"], hv_rows)

    with (PREVIOUS / "correctivos.csv").open(encoding="utf-8", newline="") as stream:
        original = list(csv.DictReader(stream))
    assert len(original) == 63 and sum(row["resultado"] == "PASS" for row in original) == 7
    delta = []
    for row in original:
        fid = row["id"]
        scope = ("A" if fid in A_FID else "") + ("B" if fid in B_FID else "")
        proofs = ' · '.join(proof for key,proof in (('A',args.a),('B',args.b)) if key in scope and proof)
        result, evidence, reservation = incremental(scope, args.a, args.b, proofs)
        if args.a and fid == "FID-01-C04":
            result = "PASS"
            reservation = "Tarea y captura por composición en el control A. El cotejo humano se mantiene en recepción."
        if args.b and fid == "FID-03-C03":
            result = "PASS"
            reservation = "Las cinco vistas, Sistema y TGCV se ejercitan en AB. La selección por teclado y el retorno VSM se comprueban con casos reales del fixture."
        delta.append([fid, row["bloque"], row["criterio_original"], row["resultado"], row["sha"], scope or "Reserva", result, evidence, reservation])
    write("FID-delta.csv", ["fid", "bloque_original", "criterio_original", "resultado_R2", "sha_R2", "alcance", "resultado_diferencial", "evidencia", "reserva"], delta)


if __name__ == "__main__":
    main()
