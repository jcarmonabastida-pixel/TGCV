"""Conserva las filas literales y añade evidencia diferencial al corte R2-FID-004."""
import argparse
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
R2 = HERE.parent / "pt4-r2"
AB = HERE.parent / "pt4-r3-ab"

CAS = {
    "CAS01": "Entrada de ambos casos y recorridos con propósitos diferenciados.",
    "CAS02": "Procedencia de CLINIC visible en ampliado/técnico. Contrastar la lectura literal de las fuentes.",
    "CAS03": "Selección de los seis instrumentos desde el espacio de trabajo compartido.",
    "CAS04": "Ocho identidades y etiquetas distintas con persistencia, más fuente y copia hermana intactas en revisar-copias.mjs. INC-R4-E-04.",
    "CAS05": "Creación directa con y sin sesión previa, recuperación explícita y paquetes JSON válidos e inválidos. INC-R4-E-02 e INC-R4-E-03.",
    "CAS06": "Variante A→C y diferencias calculadas con referencia conservada.",
    "CAS07": "Diez etapas en la navegación instrumental y simulaciones bloqueada y concluida.",
    "CAS08": "Restaura A→C con incorporación de C y caminos alternativos a D. La UI presenta los conjuntos por separado.",
    "CAS09": "A5 accesible desde siete fases, A7 y A8 con borradores independientes.",
    "CAS10": "Ficción CLINIC, hipótesis pendientes y cálculos Diamond identificados.",
    "CAS11": "LEARN separa diferencias descriptivas, denominador supuesto y límites de inferencia. Pendiente cotejo con datos no ficticios.",
    "CAS12": "Actividad D08 enlaza Evaluar con criterios y perspectivas. La comprensión requiere revisión humana.",
    "CAS13": "Cambio de modo y profundidad, recarga y recuperación de escenario y revisión.",
    "CAS14": "A8 reutiliza el editor y conserva borrador; queda por comprobar la renovación integrada con aprendizaje explícito en recepción.",
    "CAS16": "A7 editable con propuesta ficticia. La realización efectiva no se ofrece y CLINIC de referencia sigue sin cómputo.",
}

Q = {
    "Q01": "Creación y recuperación local más rechazo de importación inválida.",
    "Q02": "Estados, transformaciones y VSM diferenciados. Cotejar edición de nuevas relaciones.",
    "Q03": "Variantes TRUE/FALSE/UNKNOWN con diferencias y condiciones contrastadas.",
    "Q05": "Diagnóstico local con motivo de bloqueo y estado consultado.",
    "Q06": "Concordancia independiente JS/Python y comparación de alcance exhaustivo.",
    "Q07": "Oráculos a profundidad 4 y 1 con enumeración truncada y alcance exhaustivo separado.",
    "Q08": "Concordancia O01–O07, prerrequisito T1 en fixture temporal y simulaciones Diamond.",
    "Q09": "Empate y exclusión por restricción en la clasificación de candidatas.",
    "Q10": "Comparación por criterio con perspectivas y unidades.",
    "Q11": "Incomparabilidad registrada, contradicción visible y abstención.",
    "Q12": "Valoraciones por observador, unidad, fuente e incertidumbre.",
    "Q13": "A5 transversal y referencias documentales en los recorridos.",
    "Q14": "Identidad VSM/edición y formalización CLINIC pendiente.",
    "Q15": "Decisión separada del permiso, navegación independiente y A7 ficticio.",
    "Q17": "Conservación de revisión, escenario, modo y profundidad al cambiar o recargar.",
    "Q19": "Referencia persistente al crear y comparar variantes. Falta prueba de copia hermana en el corte.",
    "Q20": "Carrera con cambios de modelo, correspondencia o escenario. Historial conservado.",
    "Q21": "Reapertura de la revisión confirmada. La prueba focal no simula caída de almacenamiento.",
    "Q22": "Exportación y replay del paquete Diamond; confirmación de importación separada.",
    "Q23": "Rechazo de importación inválida y simulación detenida en primer bloqueo.",
    "Q24": "Replay de referencias históricas verificables y paquete operativo Diamond.",
    "Q25": "Ambos recorridos con contexto, ficción, profundidad y enlaces de fundamentos.",
    "Q26": "Mismo expediente y caso bajo transiciones de guía, modos y escenarios.",
    "Q27": "24 combinaciones de anchura, idioma y tema, tres composiciones, captura y reflow.",
    "Q28": "Teclado, anuncios y axe en los perfiles probados. Revisión humana separada.",
    "Q29": "Oráculos independientes O01–O07, perfil operativo y replay histórico.",
    "Q30": "Matriz individual de capacidades. FC10 diferida.",
    "Q31": "Carga diferida, Home ES/EN idénticos y comparativas en el mismo runner. Muestra descriptiva.",
    "Q32": "SHA, manifiesto, configuración y reservas documentadas en la recepción.",
}

VIS = {
    **dict.fromkeys(("VIS04", "VIS05", "VIS12", "VIS17"), Q["Q27"]),
    **dict.fromkeys(("VIS06", "VIS07", "VIS09"), "Vistas y geometría estable en la comparación VSM. Evidencia R acumulativa."),
    "VIS08": "Comparación simultánea, estado de referencia y delta. Queda el cotejo humano de legibilidad.",
    "VIS11": "Símbolos y tipos junto al color. Revisar contraste visual y lectura humana.",
    "VIS13": "Barrido ES/EN y recorridos E2E. Pendiente cotejo editorial íntegro.",
    "VIS16": "Contención y recuperación operable del panel lateral con nombre y paquete JSON largos en nueve perfiles. INC-R4-E-01 e INC-R4-E-04.",
    "VIS18": Q["Q31"],
}

ACC = {
    **dict.fromkeys(("ACC-D01", "ACC-D02", "ACC-D03", "ACC-D08"), Q["Q28"]),
    "ACC-D04": "Selección VSM y edición estructurada por teclado con identidad común.",
    "ACC-D06": VIS["VIS11"],
    "ACC-D07": "Axe incluye reglas de contraste y registra resultados inconclusos. Pendiente medición humana de superficies y SVG.",
    "ACC-D10": Q["Q27"] + " Escala VSM y vuelta al ajuste medidas. Formularios laterales contenidos en nueve perfiles.",
    "ACC-D11": "Capturas comparativas con movimiento reducido y CSS de orientación preservado. Validación humana pendiente.",
}

FC = {
    "FC01": Q["Q06"], "FC02": ACC["ACC-D04"], "FC03": Q["Q23"],
    "FC05": Q["Q03"], "FC06": Q["Q02"],
    "FC09": Q["Q20"], "FC11": Q["Q19"], "FC12": CAS["CAS06"],
    "FC13": Q["Q05"], "FC14": Q["Q06"], "FC15": CAS["CAS08"],
    "FC16": "Dos candidatas hacia D y filtro por destino.", "FC17": Q["Q07"],
    "FC19": Q["Q09"], "FC20": Q["Q09"], "FC21": Q["Q09"], "FC22": Q["Q09"],
    "FC23": Q["Q11"], "FC24": Q["Q10"], "FC25": Q["Q15"],
    "FC26": Q["Q08"], "FC27": Q["Q08"], "FC28": "Inspección de pasos y primer bloqueo.",
    "FC29": Q["Q12"], "FC30": "Dos trazas comparadas en el mismo expediente.",
    "FC31": Q["Q12"], "FC32": Q["Q11"],
    "FC34": Q["Q22"], "FC35": Q["Q22"], "FC36": Q["Q24"], "FC37": Q["Q29"],
    "FC38": Q["Q20"], "FC39": Q["Q25"], "FC40": Q["Q28"],
}

FID = {
    "FID-03-C02": Q["Q02"], "FID-03-C03": Q["Q14"], "FID-03-C04": ACC["ACC-D04"],
    "FID-03-C06": CAS["CAS06"], "FID-03-C07": Q["Q05"], "FID-03-C08": Q["Q07"],
    "FID-03-C09": Q["Q11"], "FID-03-C10": Q["Q08"], "FID-03-C11": Q["Q15"],
    "FID-03-C12": Q["Q12"], "FID-04-C03": Q["Q20"],
    "FID-05-C01": "Tres opciones explicadas en cada acceso con o sin sesión previa, creación propia y recuperación explícita. INC-R4-E-02 e INC-R4-E-03. Control de carga diferida Q31.",
    "FID-05-C02": "Ocho actividades con guía, tareas, retorno libre y recuperación en el mismo expediente.",
    "FID-05-C03": CAS["CAS08"], "FID-05-C04": Q["Q08"] + " Identificadores de descubrimiento visibles en Técnico.",
    "FID-05-C05": "ALIGN muestra afectados, propósito y salvaguardas. Comprobación humana pendiente.",
    "FID-05-C06": "SENSE permite revisar las seis hipótesis con necesidades de información y acceso a A2 y A5.",
    "FID-05-C07": Q["Q14"] + " Cotejo de E01–E07 y R01–R07 en CONTROL-D.",
    "FID-05-C08": Q["Q11"] + " CLINIC conserva O0–O4, H-V1 y autorización separada.",
    "FID-05-C09": CAS["CAS11"], "FID-05-C11": CAS["CAS04"] + " " + CAS["CAS05"] + " Renombrado y eliminación pendientes de definición.",
    "FID-05-C12": "Matriz CAS individual con evidencia diferencial y recepción humana pendiente.",
    "FID-01-C08": VIS["VIS16"], "FID-06-C10": Q["Q27"], "FID-06-C11": Q["Q31"],
}

FILES = (
    (R2 / "correctivos.csv", "correctivos.csv", "id", 63, FID),
    (AB / "HV-FID.csv", "HV-FID.csv", "hv", 113, {}),
    (R2 / "requisitos.csv", "requisitos.csv", "id", 254, CAS | VIS | ACC),
    (R2 / "capacidades.csv", "capacidades.csv", "id", 40, FC),
    (R2 / "grupos-qa.csv", "grupos-qa.csv", "id", 32, Q),
    (R2 / "CAS.csv", "CAS.csv", "id", 16, CAS),
    (R2 / "VIS.csv", "VIS.csv", "id", 18, VIS),
    (R2 / "ACC-D.csv", "ACC-D.csv", "id", 12, ACC),
    (R2 / "ACC-humana.csv", "ACC-humana.csv", "id", 8, {}),
)


def rows(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--actions", type=Path, default=HERE / "evidencias/actions-E.json")
    args = parser.parse_args()
    action = json.loads(args.actions.read_text(encoding="utf-8"))
    assert action["status"] == "completed" and action["conclusion"] in {"success", "failure"}
    sha = action["headSha"]
    run = action["url"]
    before_ab = {row["fid"]: row for row in rows(AB / "FID-delta.csv")}
    reservations = rows(HERE / "AB-R.csv")
    hv_evidence = {
        identifier: "Cotejo técnico de " + ", ".join(row["reserva"] for row in reservations
            if identifier in row["HV"].split()) + ". Revisar el hallazgo en la recepción humana."
        for identifier in {item for row in reservations for item in row["HV"].split()}
    }
    hv_evidence.update({
        "HV-02": VIS["VIS16"], "HV-22": FID["FID-05-C02"], "HV-63": Q["Q25"], "HV-64": FID["FID-05-C02"],
        "HV-65": FID["FID-05-C04"], "HV-66": CAS["CAS13"],
        "HV-67": FID["FID-05-C05"], "HV-68": FID["FID-05-C05"],
        "HV-69": FID["FID-05-C05"], "HV-70": Q["Q14"],
        "HV-71": FID["FID-05-C06"], "HV-72": FID["FID-05-C06"],
        "HV-73": Q["Q13"], "HV-74": FID["FID-05-C06"],
        "HV-81": VIS["VIS09"], "HV-85": ACC["ACC-D04"],
        "HV-87": "O0 como comparador y O1–O4 como propuestas distintas.",
        "HV-89": FID["FID-05-C08"], "HV-90": Q["Q15"], "HV-92": Q["Q15"],
        "HV-95": CAS["CAS11"], "HV-96": CAS["CAS16"], "HV-98": CAS["CAS16"],
        "HV-99": CAS["CAS16"],
    })
    assert len(reservations) == 8
    incident_evidence = {
        "CAS04": "INC-R4-E-04.md · evidencias/E/copias-y-paridad.json",
        "CAS05": "INC-R4-E-02-03.md · evidencias/E/incidencias-por-perfil.json",
        "FID-05-C01": "INC-R4-E-02-03.md · evidencias/E/incidencias-por-perfil.json",
        "FID-05-C11": "INC-R4-E-04.md · INC-R4-E-02-03.md · evidencias/E/copias-y-paridad.json",
        "FID-01-C08": "INC-R4-E-01.md · evidencias/E/incidencias-por-perfil.json",
        "VIS16": "INC-R4-E-01.md · INC-R4-E-04.md · evidencias/E/incidencias-por-perfil.json",
    }
    for source, target, key, count, evidence in FILES:
        preserved = rows(source)
        assert len(preserved) == count
        assert len({row[key] for row in preserved}) == count
        if target == "correctivos.csv":
            assert sum(row["resultado"] == "PASS" for row in preserved) == 7
        updated = []
        for original in preserved:
            identifier = original[key]
            row = original.copy()
            if target == "correctivos.csv":
                baseline = before_ab[identifier]
                row.update(estado_ab=baseline["resultado_diferencial"], evidencia_ab=baseline["evidencia"],
                           reserva_ab=baseline["reserva"])
            assertion = evidence.get(identifier)
            if target == "HV-FID.csv":
                assertion = hv_evidence.get(identifier)
            state = "PARTIAL" if assertion else "NOT RUN"
            note = (
                "Evidencia diferencial del corte. Revisar alcance literal y reservas en la recepción."
                if assertion else "Sin aserción individual nueva. Se conserva la evidencia anterior."
            )
            if target == "ACC-humana.csv":
                note = original["reserva"] or "Comprobación humana pendiente."
            if action["conclusion"] == "failure" and (
                identifier in {"Q28", "FC40", "ACC-D01", "ACC-D02", "ACC-D03", "ACC-D08"}
                or "Q28" in original.get("qa_acumulado", "").split()
            ):
                note += " Q28 Firefox: cada perfil pasó en algún intento; hubo cierres de página en ambos y falta un resultado acumulativo reproducible."
            if identifier == "FC10":
                state, assertion, note = "DIFERIDA", None, "FC10 permanece diferida en el mandato."
            links = [run, incident_evidence[identifier]] if identifier in incident_evidence else [run]
            row.update(
                estado_r4=state, sha_r4=sha, evidencia_r4=" · ".join(links) if assertion else "",
                configuracion_r4="Chromium, Firefox, WebKit y pruebas de contrato según el alcance de la tarea" if assertion else "",
                tarea_oraculo_r4=assertion or "", reserva_r4=note,
            )
            updated.append(row)
        with (HERE / target).open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=updated[0], lineterminator="\n")
            writer.writeheader()
            writer.writerows(updated)


if __name__ == "__main__":
    main()
