"""Indexa las capturas duraderas de la ejecución acumulativa."""
import csv
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
E = HERE / "evidencias" / "E"
meta = json.loads((HERE / "evidencias/actions-E.json").read_text(encoding="utf-8"))
BASE = "7f992c30930e80e12a5673b54946ba7f99742170"


def describe(path):
    name = path.stem
    if name.startswith("E-sesion-"):
        engine, device = name.removeprefix("E-sesion-").split("-")
        width = {"desktop": 1440, "tablet": 768, "mobile": 390}[device]
        return "INC-R4-E-01", "Caso propio", "Sesión y recuperación", width, "en" if device == "tablet" else "es", "auto", engine, "candidato"
    q27 = re.fullmatch(r"pt4-(es|en)-(light|dark)-(\d+)", name)
    if q27:
        lang, theme, width = q27.groups()
        width = int(width)
        case, space = (
            ("CLINIC-001", "Valorar / LEARN") if width in (768, 1024)
            else ("Diamond", "Experimentar") if width in (390, 1920)
            else ("Diamond", "Modelizar / Sistema")
        )
        return "Q27", case, space, width, lang, theme, "chromium", "candidato"
    clinic = re.fullmatch(r"R-clinic-(es|en)-(\d)-(current|compare)-(base|candidato)", name)
    if clinic:
        lang, view, layer, version = clinic.groups()
        return "AB-R02/03/08", "CLINIC-001", f"VSM vista {view} / {layer}", 1440, lang, "light", "chromium", version
    comparison = re.fullmatch(r"R-diamond-(es|en)-(light|dark)-(\d+)-(base|candidato)", name)
    if comparison:
        lang, theme, width, version = comparison.groups()
        return "AB-R01/05", "Diamond", "Experimentar", width, lang, theme, "chromium", version
    learning = re.fullmatch(r"E-clinic-learn-(es|en)-(light|dark)-1440-(base|candidato)", name)
    if learning:
        lang, theme, version = learning.groups()
        return "CAS09/11", "CLINIC-001", "Valorar / LEARN", 1440, lang, theme, "chromium", version
    cases = {
        "D-Diamond-ES-rutas": ("Diamond", "Explorar", "es"),
        "D-CLINIC-EN-learn": ("CLINIC-001", "Valorar / LEARN", "en"),
    }
    case, space, language = cases[name]
    return "R4-D", case, space, 1440, language, "auto", "chromium", "candidato"


with (HERE / "indice-capturas.csv").open("w", encoding="utf-8", newline="") as stream:
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(["tarea", "caso", "espacio", "anchura_css", "idioma", "tema", "motor", "version", "sha", "archivo", "sha256", "ejecucion"])
    for path in sorted(E.rglob("*.png")):
        values = describe(path)
        writer.writerow([*values, BASE if values[-1] == "base" else meta["headSha"],
            path.relative_to(HERE), hashlib.sha256(path.read_bytes()).hexdigest(), meta["url"]])
