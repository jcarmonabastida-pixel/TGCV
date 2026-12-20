"""Conserva las matrices anteriores y prepara las filas de recepción R2."""
import csv
import pathlib

HERE = pathlib.Path(__file__).parent
PREVIOUS = HERE.parent / "pt4-i0" / "recepcion"

BLOCKS = {
    "B01": ("presentation.mjs, demonstrator.css, IntegratedDemonstrator.astro", "Q25/Q26/Q27 · distinguir regiones, alternar paneles, vista activa y profundidad al cambiar de instrumento"),
    "B02": ("value-orientation.mjs, presentation.mjs", "Q15/Q16/Q25/Q26 · revisar las siete fases, artefactos, A5 y separación de revisión, decisión y permiso"),
    "B03": ("presentation.mjs, browser.mjs", "Q01/Q02/Q04/Q14/Q23 · VSM, Sistema, TGCV, inspector, edición, candidatos e importación"),
    "B04": ("presentation.mjs, browser.mjs, case-activities.test.js", "Q03/Q05–07/Q09 · comparar escenarios por oráculo de motor y distinguir alcance exhaustivo de trayectorias acotadas"),
    "B05": ("presentation.mjs, browser.mjs", "Q09–Q12 · comparar criterios/perspectivas y registrar límites sin confundir ranking con decisión"),
    "B06": ("presentation.mjs, browser.mjs", "Q08/Q11/Q12/Q15 · construir y comparar secuencias, comprobar autorización y perspectivas"),
    "B07": ("result-context.mjs, store.mjs, browser.mjs", "Q17/Q18/Q20–Q22 · simular carrera, invalidar por entradas y verificar identidad e historial tras recuperación"),
    "B08": ("presentation.mjs, browser.mjs, store.mjs", "Q17/Q22/Q24/Q25/Q32 · abrir etapas desde el caso, navegar, exportar, revisar y recuperar"),
    "B09": ("case-activities.mjs, case-activities.test.js, browser.mjs", "Q05–Q08/Q25 · recorrer ocho actividades, comparar block_ac con copia y comprobar nueve descubrimientos"),
    "B10": ("fixtures/clinic-reference.mjs, fixtures/cases.mjs, presentation.mjs", "Q13–Q16/Q25 · contrastar fuente literal, dirección, denominadores, incertidumbre y bloqueo computacional"),
    "B11": ("IntegratedDemonstrator.astro, browser.mjs, fixtures/cases.mjs", "Q01/Q19/Q21–Q25 · crear casos independientes, revisar importación y recuperar con identidad"),
    "B12": ("browser.mjs, presentation.mjs, demonstrator.css", "Q27/Q28 · recorrer por teclado, inspeccionar estados, contrastar paridad y accesibilidad manual"),
    "B13": ("tgcv-web-browser-validation.yml, pt4-demonstrator.spec.ts, qa/pt4-r2", "Q27–Q32 · comparar código, construir web entera, recuperar evidencias y validar por criterio"),
}

LOCAL_PASS_GROUPS = {
    "Q03": "engine.test.js · condiciones TRUE, FALSE e UNKNOWN y rechazo de inválidas.",
    "Q04": "engine.test.js · candidatas, catálogo inalterado y aplicación condicionada.",
    "Q06": "candidate-concordance.mjs y case-activities.test.js · oráculo y delta Diamond.",
    "Q07": "engine.test.js y candidate-concordance.mjs · alcance exhaustivo frente a enumeración truncada.",
    "Q08": "engine.test.js · traza completada o bloqueada; rechazo de resultado completado para la bloqueada.",
    "Q09": "engine.test.js · exclusión, empates y preferencia configurable reproducibles.",
    "Q10": "store.test.js · evaluación de criterios heterogéneos.",
    "Q11": "store.test.js · abstención explícita y apartada de la autorización.",
    "Q13": "store.test.js · mantiene naturaleza y contexto de la evidencia.",
    "Q15": "store.test.js · decisión y permiso disjuntos; realización solo con autorización.",
    "Q16": "store.test.js · renovación y preservación de aprendizaje anterior.",
    "Q18": "store.test.js · cambio contextual invalida formalización y conserva historia.",
    "Q19": "store.test.js y case-activities.test.js · variante preserva referencia y copias independientes.",
    "Q20": "store.test.js, result-context.test.js y q20-carrera.json · carrera por modelo, correspondencia o escenario; reapertura e historial preservado.",
    "Q21": "store.test.js · escritura fallida conserva instantánea persistida y exportable.",
    "Q22": "store.test.js y engine.test.js · identidad de paquete y recuperación.",
    "Q24": "engine.test.js, browser-fixtures.mjs y additional-qa.mjs · replay v001/v002 y rechazo explícito de esquema desconocido.",
    "Q29": "candidate-concordance.mjs y browser-fixtures.mjs · O01–O07, 8 conjuntos y replay versionado.",
}

KERNEL_PASS = {
    "FC01": "Q06", "FC05": "Q04", "FC07": "Q04", "FC08": "Q04", "FC11": "Q03",
    "FC14": "Q06", "FC15": "Q07", "FC16": "Q07", "FC17": "Q06",
    "FC19": "Q09", "FC20": "Q09", "FC21": "Q09", "FC22": "Q09", "FC24": "Q08",
    "FC25": "Q08", "FC26": "Q08", "FC27": "Q15", "FC28": "Q15", "FC33": "Q22",
    "FC37": "Q29",
}

REQUISITOS_REPETIDOS = {
    "EX07": "Q17", "REC15": "Q15", "REC17": "Q16", "INS06": "Q04",
    "INS11": "Q07", "INS13": "Q09", "INS14": "Q10", "INS17": "Q15",
    "INS18": "Q08", "VSM07": "Q14", "UX06": "Q10", "VM06": "Q10",
    "INT02": "Q17", "MD12": "Q15", "MD13": "Q10", "ST08": "Q18",
    "ST13": "Q20", "CT10": "Q08", "CT14": "Q15", "CT17": "Q29",
    "CAS07": "Q25", "VIS02": "Q27", "VIS03": "Q27", "VIS04": "Q27", "AC06": "Q26",
}


FID_BROWSER_PASS = {
    "FID-01-C03": "Q15/Q17/Q25/Q26. Fases e instrumentos independientes en Playwright; Store preserva revisión y permisos al navegar.",
    "FID-01-C04": "Q27. Tres composiciones ejercitadas con Modelizar/Sistema, Experimentar/comparar y Valorar/CLINIC-001 en 24 capturas verificadas.",
    "FID-01-C08": "Q27/Q28. Seis anchuras, dos idiomas, ambos temas, paneles operables y sin desbordamiento de página en las configuraciones ejecutadas.",
    "FID-02-C03": "Matriz §32 contrastada con value-orientation.mjs. Q26 mantiene acceso a los seis instrumentos y conserva la selección al alternar modo.",
    "FID-02-C06": "Q15/Q25. G0–G6 con revisión editorial separada del permiso. El Store preserva decisión y autorización al navegar o revisar.",
    "FID-05-C01": "CAS01/CAS05/Q31. Entrada Diamond, CLINIC, creación y recuperación; carga del motor diferida y Home ES/EN preservados.",
    "FID-05-C11": "CAS04/CAS05 y paridad-render.json. Copias independientes; modelo y expediente validados, rechazo sin mutación, recuperación y continuación con identidad.",
}

FID_RESERVATIONS = {
    "FID-01-C01": "Q27 comprueba el primer viewport; queda medir proporciones y densidad conforme al cotejo humano de las seis regiones.",
    "FID-01-C05": "Se verificó apertura por teclado; falta tarea completa de cierre, persistencia y retorno del foco en todos los paneles.",
    "FID-02-C04": "Falta tarea longitudinal que compare los tres niveles sobre el mismo resultado calculado.",
    "FID-02-C05": "A5 visible y registros con procedencia; falta comprobar todas las referencias al cambiar ciclo y fase.",
    "FID-03-C02": "Pendiente lectura de etiquetas densas y contraste no cromático en ambos temas con grafos de tensión.",
    "FID-03-C04": "La tarea VSM ejercita sincronización; falta equivalencia integrada completa Sistema/TGCV y archivo inválido.",
    "FID-03-C05": "Q04 contractual pasa; falta tarea integrada con rechazo, ambigüedad, aplicación y revisión visible.",
    "FID-03-C08": "Origen e historial limitados al diagnóstico local; destino filtra candidatas observadas. No se altera el conjunto exhaustivo del escenario.",
    "FID-03-C09": "Q09–Q12 cubren el contrato; faltan simultaneidad, abstención y contradicción en una única tarea de interfaz.",
    "FID-03-C12": "Perspectivas y cifras ficticias visibles; falta tarea comparativa con resultados reales de distintas revisiones y observadores.",
    "FID-04-C02": "Vigencia vinculada a inputs y ejecución; queda recorrido de reapertura, cambio de mapping, revaloración y auditoría.",
    "FID-04-C03": "R0 reprodujo la carrera y R1 verifica el filtro. Pendiente concurrencia de navegador sobre mapeos y reapertura.",
    "FID-04-C08": "Replay versionado conserva perfiles 1/2 y rechazo de semántica sin evidencia; falta probar exportación/importación contextual completa en navegador.",
    "FID-05-C02": "Ocho actividades y nueve descubrimientos trazados; falta ejecutar las ocho tareas encadenadas sobre un mismo expediente.",
    "FID-05-C06": "H1–H6 estructuradas y separadas de H-V1; falta una tarea completa de contraste y revisión por hipótesis en A2/A5.",
    "FID-05-C07": "R03–R05 se representan con doble sentido. R02 y R07 mantienen referencias de sus desdoblamientos. Procedencia relacional requiere cotejo humano.",
    "FID-05-C08": "O0–O4, H-V1 y evidencias disponibles; queda validar los contrastes comparativos y la abstención recorridos de principio a fin.",
    "FID-05-C09": "Revisadas las cifras, denominadores y límites del original. Pendiente lectura contextual humana de incertidumbre y reparto de efectos.",
    "FID-05-C10": "Puente conceptual y enlaces bilingües a Fundamentos, Aprende e Investiga. La guía conserva su reserva editorial y el libro se consulta en PREVIEW_ONLY.",
    "FID-06-C08": "Q28 parcial; pendientes tarea solo teclado completa y comprobación humana de lector de pantalla.",
    "FID-06-C10": "Controles comunes y checkboxes dimensionados; quedan contraste de gráficos, foco, zoom al 200 %, objetivos efectivos y táctil.",
    "FID-06-C11": "Se miden cargas/cálculos comparables y se comprueba carga diferida. El muestreo no acredita ausencia de regresiones de tiempos.",
    "FID-06-C12": "Axe y Q27/Q28 documentados. Quedan controles manuales ACC, tareas visuales por requisito y evaluación de fidelidad de Dirección.",
}


INCREMENTS = {
    "R1": "6d4287e4", "R2": "8f7001fb", "R3": "3d474032",
    "R4": "6cdcf1b9", "R5": "dad19e75", "R6": "11a4f4f3/8cb80a7e/2ee7dd69/38128d4b",
}


def read(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def write(path, rows):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def prior(row, sha):
    row["resultado_base"] = row["resultado_candidato"]
    row["evidencia_base"] = row["evidencia"]
    row["sha_base"] = row["sha_candidato"]
    row["sha_candidato"] = sha
    if row["resultado_base"] in {"DEFERRED", "DIFERIDO"}:
        row["resultado_candidato"] = "DEFERRED"
        row["evidencia"] = "Diferida por el mandato R2 §3. OCR/importación de imágenes queda fuera de esta intervención."
    else:
        row["resultado_candidato"] = "NOT RUN"
        row["evidencia"] = "Criterio íntegro sobre R2 sin evidencia individual suficiente. Consulte tarea/oráculo y resultados vinculados."
    return row


def generate(sha, run, browser_pass, semantic_pass, custody_pass):
    evidence = f"Actions {run}, SHA {sha}; lógicas y rutas según evidencias/."
    criteria = read(HERE / "correctivos.csv")
    for row in criteria:
        files, action = BLOCKS[row["bloque"]]
        row.update(implementacion=f"{INCREMENTS[row['incremento']]} · {files}", prueba_tarea=action,
                   sha=sha, evidencia=evidence,
                   reserva=FID_RESERVATIONS.get(row["id"],
                       "Queda ejecutar el criterio íntegro por tarea. La prueba focalizada cubre efectos parciales."))
        proof = FID_BROWSER_PASS.get(row["id"]) if browser_pass else None
        if proof:
            row.update(resultado="PASS", evidencia=f"{proof} {evidence}", reserva="")
    write(HERE / "correctivos.csv", criteria)

    for name in ("requisitos", "capacidades", "grupos-qa"):
        rows = [prior(row, sha) for row in read(PREVIOUS / f"{name}.csv")]
        for row in rows:
            key = row["id"]
            proof = None
            if semantic_pass and name == "grupos-qa":
                proof = LOCAL_PASS_GROUPS.get(key)
            if semantic_pass and name == "capacidades" and row["resultado_base"] == "PASS":
                group = KERNEL_PASS.get(key)
                if group:
                    proof = f"{group} repetido en R2; núcleo con identidad Git. {row['evidencia_base']}"
            if browser_pass and key == "Q27":
                proof = "24 combinaciones de anchura/idioma/tema con tres composiciones, fuente efectiva y reflow; valoración humana separada."
            if browser_pass and key == "Q17":
                proof = "Store y Playwright en ES/EN conservan revisión y resultado al pasar de guiado a libre."
            if browser_pass and key == "Q31":
                proof = "Dos builds ordinarios con el mismo Chromium y runner. Portadas idénticas, carga diferida y tareas medidas. Playground pasa en el E2E."
            if semantic_pass and key == "CAS04":
                proof = "paridad-render.json · copias Diamond y CLINIC; edición aislada e identidad de la fuente y copia hermana preservada."
            if browser_pass and semantic_pass and key == "CAS05":
                proof = "Creación y recuperación local en Playwright. paridad-render.json prueba modelo válido, paquete validado y rechazo sin mutación."
            if custody_pass and key == "Q32":
                proof = "Procedimiento de custodia aplicado desde clon independiente. SHA y workflow exactos, árbol web y manifiesto comprobados."
            if browser_pass and semantic_pass and name == "requisitos" and key in REQUISITOS_REPETIDOS:
                proof = f"{REQUISITOS_REPETIDOS[key]} repetido en R2. {row['evidencia_base']}"
            if proof:
                row.update(resultado_candidato="PASS", evidencia=f"{proof} {evidence}")
        write(HERE / f"{name}.csv", rows)
        if name == "requisitos":
            for prefix in ("CAS", "VIS", "ACC-D"):
                write(HERE / f"{prefix}.csv", [row for row in rows if row["id"].startswith(prefix)])

    assert len(criteria) == 63 and len({row["id"] for row in criteria}) == 63
    assert [len(read(HERE / f"{name}.csv")) for name in
            ("requisitos", "capacidades", "grupos-qa", "CAS", "VIS", "ACC-D")] == [254, 40, 32, 16, 18, 12]


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sha")
    parser.add_argument("run")
    parser.add_argument("--browser-pass", action="store_true")
    parser.add_argument("--semantic-pass", action="store_true")
    parser.add_argument("--custody-pass", action="store_true")
    args = parser.parse_args()
    generate(args.sha, args.run, args.browser_pass, args.semantic_pass, args.custody_pass)
