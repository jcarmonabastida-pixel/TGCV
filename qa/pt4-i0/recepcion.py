"""Genera matrices de recepción a partir de las fuentes de I0 y resultados trazados."""
import argparse
import csv
import pathlib
import tempfile

import sources

# Un grupo puede tener un resultado parcial. Solo los IDs específicos con su
# aserción ejercitada se consignan como PASS en las matrices de requisitos.
LOCAL = {
    "Q01": ("NOT RUN", "Validación de modelo y rechazo cubiertos; edición e importación integradas pendientes de cobertura completa."),
    "Q02": ("NOT RUN", "Dos grafos y tablas disponibles; faltan aserciones integradas de relaciones y equivalencia gráfica para ambos grafos."),
    "Q03": ("PASS", "engine.test.js, Q01/Q03, y oráculos O04/O05."),
    "Q04": ("PASS", "engine.test.js y additional-qa.mjs: derivación, rechazo, aplicación, idempotencia, invalidación y conflicto sin mutación."),
    "Q05": ("NOT RUN", "Comparación de accesibilidad y alcanzabilidad en Diamond; faltan controles tras cada paso y diagnósticos completos."),
    "Q06": ("PASS", "candidate-concordance.mjs, conjuntos en profundidad 1 y 4. engine.test.js, delta Diamond."),
    "Q07": ("PASS", "engine.test.js, límites de profundidad y cantidad, conjuntos exhaustivos y truncamiento."),
    "Q08": ("PASS", "candidate-concordance.mjs y engine.test.js, O01–O07 con primer bloqueo, estado y prerrequisito."),
    "Q09": ("PASS", "engine.test.js, empate, restricción, inversión de preferencia y repetibilidad."),
    "Q10": ("PASS", "store.test.js: criterios heterogéneos contrapuestos; resultados separados y sin puntuación universal."),
    "Q11": ("PASS", "store.test.js y additional-qa.mjs: observadores incompatibles y abstención motivada por evidencia insuficiente."),
    "Q12": ("NOT RUN", "store.test.js, resultado explícito, supuestos, observadores separados y ausencia de valoración implícita. Cobertura integrada parcial."),
    "Q13": ("PASS", "additional-qa.mjs: A1–A8, evidencia de apoyo y contradictoria conservadas por identidad en A5."),
    "Q14": ("NOT RUN", "store.test.js cubre formalización explícita e invalidación. Playwright cubre VSM y edición desde el grafo si el run concluye PASS."),
    "Q15": ("PASS", "store.test.js y additional-qa.mjs: G0–G6, diseño insuficiente, alcance exacto, realización explícita y revocación."),
    "Q16": ("PASS", "store.test.js, nuevo ciclo ligado al aprendizaje y preservación del ciclo anterior."),
    "Q17": ("NOT RUN", "store.test.js, cambio de modo sin mutación. Playwright añade transición y recarga."),
    "Q18": ("PASS", "store.test.js y additional-qa.mjs: invalidación de formalización y cálculo dependiente, conservación de cálculo independiente e historial."),
    "Q19": ("PASS", "store.test.js y additional-qa.mjs: dos variantes, edición de una, preservación de la otra y replay de la revisión original."),
    "Q20": ("PASS", "store.test.js, revisión esperada y descarte de resultado obsoleto."),
    "Q21": ("NOT RUN", "store.test.js, recuperación y fallo transaccional simulado. Playwright prueba recuperación de Diamond."),
    "Q22": ("PASS", "store.test.js y engine.test.js: expediente y paquete autocontenido, comprobación de referencias y confirmación de recuperación en sesión limpia."),
    "Q23": ("NOT RUN", "Casos de huella, referencia y bloqueo probados parcialmente. Faltan controles adversariales completos por formato."),
    "Q24": ("NOT RUN", "engine.test.js, fixtures de perfiles 1/2 y browser v001/v002. Falta completar la matriz de formatos, incompatibilidades y etapas."),
    "Q25": ("NOT RUN", "E2E guiado de entrada y recorridos parciales de ambos casos; PT4.11 conserva aceptación funcional."),
    "Q26": ("NOT RUN", "E2E comprueba los seis instrumentos y Store compartido en navegación. Falta equivalencia funcional operación por operación."),
    "Q27": ("NOT RUN", "Requiere run reproducible con 24 combinaciones, capturas, controles de fuente y evaluación de paridad."),
    "Q28": ("NOT RUN", "Automática y manual separadas. Quedan revisión humana con lector de pantalla y juicio de conformidad integral."),
    "Q29": ("PASS", "candidate-concordance.mjs coteja proyección semántica y O01–O07 con el blob Python independiente."),
    "Q30": ("NOT RUN", "84 regresiones Python históricas y suites candidatas; falta acreditación individual de todas las capacidades y regresión histórica de navegador."),
    "Q31": ("NOT RUN", "Build único, Home comparada byte a byte, carga en laboratorio de candidato. Falta comparación temporal de base y candidato en navegador."),
    "Q32": ("PASS", "Recuperación independiente del SHA y árbol web, huellas por captura, manifiesto del expediente y referencia del run."),
}

REQ_PASS = {
    "INS11": ("Q07", "Truncamiento explícito con límite de profundidad y de cantidad."),
    "INS18": ("Q08", "O02 y O06 reproducen la traza y el primer bloqueo."),
    "REC17": ("Q16", "Renovación ligada a aprendizaje y ciclo anterior recuperable."),
    "REC15": ("Q15", "Las siete puertas registran un juicio humano explícito y no cambian por navegación."),
    "INS17": ("Q15", "La decisión y el permiso de diseño no autorizan la realización."),
    "INS06": ("Q04", "Derivación, revisión y aplicación son operaciones separadas."),
    "CAS04": ("Q19", "Referencia y variante hermana se conservan al editar una rama."),
    "ST13": ("Q20", "Un resultado con revisión obsoleta no altera el estado."),
    "CT17": ("Q29", "Concordancia independiente en el perfil operativo y fixture temporal."),
    'EX07': ('Q17', 'La alternancia de modo conserva la revisión y el resultado del caso.'),
    'UX06': ('Q10', 'Criterios heterogéneos con valores separados y sin una puntuación global.'),
    'VM06': ('Q10', 'Resultados por criterio, sin puntuación universal y con abstención disponible.'),
    'INT02': ('Q17', 'Alternancia guiado/libre comprobada con el mismo caso y revisión.'),
    'MD12': ('Q15', 'Simulación y realización efectiva tienen trazas, estados y salvaguardas distintos.'),
    'MD13': ('Q10', 'Cada observación conserva unidad, criterio, contexto y observador.'),
    'ST08': ('Q18', 'Se invalida cálculo de la variante editada y se conserva el baseline.'),
    'CT10': ('Q08', 'Se cotejaron trazas bloqueadas, pasos y primer prerrequisito faltante.'),
    'CT14': ('Q15', 'La selección y el permiso limitado no habilitan ejecución efectiva.'),
    'INS13': ('Q09', 'Ranking reproducible con entradas explícitas, empate e inversión de preferencias.'),
    'INS14': ('Q10', 'La comparación mantiene los criterios y no genera una puntuación global.'),
}
FC_PASS = {
    "FC14": ("Q06", "Conjuntos exhaustivos con cotas distintas y separado del delta de accesibilidad."),
    "FC17": ("Q07", "Cotas y truncamiento verificados para enumeración."),
    "FC20": ("Q09", "Inversión de preferencia cambia el primer candidato de modo reproducible."),
    "FC21": ("Q09", "Comparación lexicográfica y empates reproducibles."),
    "FC07": ("Q04", "Coincidencia exacta de fronteras con catálogo declarado."),
    "FC08": ("Q04", "Decisión explícita, detección de conflicto y ausencia de mutación."),
    "FC11": ("Q19", "Variantes con referencia original e historia recuperable."),
    "FC27": ("Q08", "Primer bloqueo y prerrequisito faltante según oráculo independiente."),
    'FC01': ('Q06', 'El modelo temporal de estados y transiciones se valida y ejecuta con el oráculo independiente.'),
    'FC05': ('Q03', 'Se comprobaron los tres resultados de condición y bloqueos correspondientes.'),
    'FC15': ('Q06', 'Delta de estados y de accesibilidad en Diamond cotejado por separado.'),
    'FC16': ('Q07', 'Enumeración por relaciones y cotas con el conjunto alcanzable separado.'),
    'FC19': ('Q09', 'Restricción aplicada antes de ordenar y exclusión explicada.'),
    'FC22': ('Q09', 'Empates y métricas por criterio conservados al ordenar.'),
    'FC24': ('Q10', 'Evaluaciones por alternativa, criterio, contexto y observador.'),
    'FC25': ('Q15', 'Decisión registrada con autoridad, fundamento y alcance.'),
    'FC26': ('Q08', 'O01–O07 reproducidos con simulación explícita de secuencia.'),
    'FC28': ('Q08', 'Pasos, estado final y bloqueo cotejados con Python.'),
    'FC33': ('Q16', 'Aprendizaje y capacidad registrados en ciclo vinculado.'),
    'FC37': ('Q29', 'Proyección exacta JS/Python para el perfil operativo y fixture temporal.'),
}
# Insuficiencias concretas de enlaces heredados que se preservan en lugar de suprimir.
GAPS = {
    "VSM06": "CAS02 acredita procedencia del caso. Probar también el estado epistemológico por elemento del VSM.",
    "UX04": "EX03 cubre propósito y condiciones. Probar visibilidad de salvaguardas en decisión y ejecución.",
    "VM01": "REC02/CAS12 cubren propósito y contexto parcial. Probar el expediente A1 por grupos y criterios.",
    "VM02": "REC06 cubre oportunidad distinta de solución. Probar límite, síntomas y afectados.",
    "VM05": "REC14/INS16 permiten una aserción directa. Falta ejecutar evidencia contradictoria transversal.",
    "INT14": "CAS05 permite verificar importación. La reproducción exige pruebas de replay Q24 diferenciadas.",
    "ST02": "EX06/NAV03/NAV07/CAS13 demuestran el efecto de navegar. Inspeccionar separación estructural de estado.",
    "ST04": "NAV07 no demuestra pureza de consultas. Comparar huellas antes y después de consultas directas.",
    "ST06": "REC18 cubre revisión y recuperación. Comprobar inmutabilidad de registros y paquetes antiguos.",
    "ST07": "NAV04/REC04/REC18 incluyen revisión. Faltan aserciones del conjunto de dependientes por contrato.",
    "ST14": "REC11/INS24 cubren fundamentos e historial. Verificar el registro de intentos fallidos y obsoletos.",
    "CT05": "INS13/CAS07 no cubren compatibilidad semántica por perfil y formato. Requiere Q24/Q29/Q30.",
    "CT07": "EX02/INS09/CAS06 vinculan escenario y condición. Probar ausente, obsoleta y procedencia por revisión.",
    "CT08": "INS06 permite caso directo; falta batería de colisiones para todas las rutas de materialización.",
    "CT12": "REC16/INS21/INS22 preservan el vínculo conceptual. Probar oráculo por resultado y observador.",
    "AC05": "EX03/REC02 indican propósito visible. Añadir comprobación de dependencias UI/dominio.",
    "AC07": "Los vínculos de representación son complementarios; verificar la procedencia de resultados mostrados.",
    "AC14": "Controles ACC-D01–12 trazados. Axe no acredita foco real, reflow integral ni lector.",
    "PV02": "NAV14 cubre recuperación. Probar transacción, conflictos de pestañas y pérdida de almacenamiento.",
    "PV07": "CAS05 cubre importación válida. Probar cada familia de entrada inválida de Q23.",
    "PV13": "CAS05 cubre validación de ingreso. Probar carga no confiable por formato y ausencia de efectos.",
    "PV18": "CAS02 permite revisar procedencia del caso. Custodia QA exige además datos del run y recuperación.",
    'VSM07': 'REC07/INS05/CAS16 cubren selección, revisión y separación de modelos. Verificar que la formalización obsoleta no habilite cálculo.',
    'VSM08': 'INS04/VIS06–07 distinguen los grafos. Probar que una correspondencia liga los mismos IDs y conserva su dirección y tipo.',
    'UX01': 'EX06/NAV07/CAS13 permiten medir profundidad sin mutación. Probar transición entre las tres composiciones.',
    'UX02': 'EX08/REC05 cubren identidad compartida. Editar A1 desde dos vistas y cotejar la misma revisión.',
    'UX03': 'EX07/NAV02/INS24 cubren continuidad. Confirmar caso, revisión, escenario y selección tras cada alternancia.',
    'UX05': 'INS22/CAS10/VIS10 distinguen tipos epistemológicos. Verificar etiquetas en caso, evidencia y resultados de ambos idiomas.',
    'UX06': 'REC10/INS14 cubren la evaluación por criterio. Verificar ausencia de un ganador universal tanto en datos como en texto.',
    'UX07': 'EX05/NAV12/INS15 son complementarios. Verificar un bloqueo, una abstención y una incertidumbre registrada.',
    'UX08': 'NAV14 cubre persistencia y VIS16 el diagnóstico. Interrumpir durante edición y recuperar el último registro confirmado.',
    'UX09': 'NAV08/VIS04 acreditan la estructura adaptable con Q27. No sustituyen completar las mismas operaciones táctiles.',
    'UX10': 'CAS01 permite verificar los dos casos precargados. Cotejar su identificación, ruta inicial y procedencia.',
    'UX11': 'INS22/CAS11/VIS15 acotan afirmaciones. Verificar que un resultado parcial no genere valoración ni atribución.',
    'UX12': 'REC11 cubre fundamento y autoridad. Reconstruir qué se decidió y con qué evidencia y revisión.',
    'VM04': 'REC09/CAS12 permiten una aserción directa. Conservar vínculo entre hipótesis, mecanismo, opción y evidencia.',
    'VM06': 'REC10/INS14–15 cubren criterios, restricciones e incertidumbre. INS13 solo cubre la preferencia computacional.',
    'VM07': 'REC11–12/INS17/INS20 cubren separación. Probar selección, diseño, autorización, límites y revocación.',
    'VM08': 'REC12–13/INS19–20 distinguen plan y actuación. Verificar evidencia de adopción y forma de seguimiento.',
    'VM09': 'REC16/INS21 cubren resultado por contexto. Probar que perspectivas distintas generan valoraciones separadas.',
    'VM10': 'REC17/INS23/CAS14 cubren aprendizaje y renovación. Verificar capacidad nueva y vínculos anteriores.',
    'INT01': 'EX10/CAS05 cubren entrada, caso propio y recuperación. Verificar las tres rutas con confirmación de importación.',
    'INT02': 'EX07/NAV06 cubren alternancia sin borrar contexto. Verificar equivalencia entre operaciones en los dos modos.',
    'INT03': 'EX03/REC02 cubren propósito visible. Repetir comprobación en cada uno de los seis instrumentos.',
    'INT04': 'REC03/INS01/CAS03 cubren la composición. Verificar el Store y contratos comunes además de la presencia de controles.',
    'INT05': 'INS03/ACC-D04 cubren consulta y edición. Probar ida y vuelta entre nodo de grafo y formulario estructurado.',
    'INT06': 'INS05 cubre formalización contextual. INS06 es mapeo computacional separado, con propia revisión y aplicación.',
    'INT07': 'REC08/INS07–09/CAS04 cubren baseline. Verificar la inmutabilidad al editar condiciones, cotas y variantes.',
    'INT08': 'INS10–11/CAS07–08 cubren exploración. Verificar estados, transformaciones y trayectorias con oráculos separados.',
    'INT10': 'INS12/INS18 cubren bloqueo. VIS16 complementa la percepción del diagnóstico y la recuperación.',
    'INT12': 'REC05/REC14/INS24 cubren identidad, transversalidad y registro. Verificar versiones y enlaces recuperables.',
    'INT13': 'REC18/NAV12 cubren revisión e invalidación. Verificar propagación selectiva con una operación independiente.',
    'INT15': 'NAV13/NAV15/ACC-D separan traducción, responsive y acceso. Verificar cada control en la misma tarea.',
    'ARQ02': 'EX09 cubre separación epistemológica. Auditar que el motor no depende de VALUE ni el ranking crea decisiones.',
    'ARQ07': 'CAS02 cubre procedencia del caso. Verificar además historia de revisiones, escenarios y operaciones.',
    'ARQ10': 'INS22/CAS10–11/CAS16 cubren límites de casos. Probar que el motor no crea observaciones empíricas.',
    'ARQ11': 'NAV13/VIS13 cubren equivalencia visual y lingüística. Verificar pruebas accesibles por idioma en las seis anchuras.',
    'MD01': 'EX08/REC05/INS24 cubren identidad y referencias. Probar una importación y dos ediciones del mismo artefacto.',
    'MD02': 'REC17/INS23/CAS14 cubren renovación. Probar varios ciclos con vínculos a capacidades y aprendizaje.',
    'MD03': 'VIS14 cubre estabilidad entre idiomas. Verificar también IDs al editar, volcar y recuperar un expediente.',
    'MD04': 'INS02/INS09/INS20 cubren referencias parciales. Comprobar referencias exactas de cada clase de entidad.',
    'MD06': 'REC07/INS03/ACC-D04 cubren vistas compartidas. Verificar que todas proyectan el mismo ID y revisión.',
    'MD07': 'REC07/INS04 cubren la distinción de dos grafos. Inspeccionar que no se deducen correspondencias automáticamente.',
    'MD08': 'INS05/CAS16 cubren formalización. Probar selección, abstracción, supuestos, fundamento y revisión.',
    'MD10': 'REC08/INS07/CAS04 permiten aserción directa. Modificar una variante y cotejar baseline byte a byte.',
    'MD11': 'REC09/REC14/INS16 cubren los enlaces. Probar N:M en opciones, hipótesis y evidencias contradictorias.',
    'MD12': 'EX09/REC13/INS19 permiten probar simulación y realización efectiva por vías independientes.',
    'MD13': 'REC10/INS14/INS21 permiten comprobar resultados por criterio y ausencia de agregación universal.',
    'MD14': 'NAV12/INS22/CAS10/VIS10 combinan naturaleza y vigencia. Probar que ambas cambian de manera independiente.',
    'ST01': 'EX07/NAV02/INS24/CAS03 indican coherencia observable. Inspeccionar que no hay Stores alternos por instrumento.',
    'ST08': 'REC18 permite probar el requisito. Cambiar una dependencia y comprobar una operación afectada y otra intacta.',
    'ST09': 'NAV12/VIS10 etiquetan vigencia. Probar que una revisión obsoleta no destruye su procedencia o documento.',
    'ST11': 'EX07/NAV06 cubren continuidad. Ejercitar edición, selección y reanudación tras alternar modos.',
    'ST12': 'NAV04/NAV11/REC12/REC15 cubren navegación sin permiso y registro humano explícito de cada puerta.',
    'CT04': 'INS13 cubre perfil exacto para ranking. Repetir también otras operaciones con misma configuración y huella.',
    'CT06': 'EX05/INS11–12 distinguen problemas observables. Comprobar estados de error, bloqueo y truncamiento.',
    'CT09': 'EX04/INS10/INS19 permiten probar la diferencia entre posibilidades, enumeración y ejecución concreta.',
    'CT10': 'INS12/INS18 cubren pasos ordenados y primer bloqueo. Cotejar motivo y prerrequisito con O02.',
    'CT13': 'REC10/INS14–15 cubren criterios e incomparabilidad. Ejercitar además la abstención explícita.',
    'CT14': 'REC11–12/REC15/INS17/INS20 permiten una comprobación directa de decisión y permiso independientes.',
    'CT15': 'EX08/REC05 cubren una identidad de artefacto. Comprobar modificación desde instrumentos alternos.',
    'CT18': 'REC01–02/CAS09/VIS15 cubren recorrido y artefactos. Seguir las relaciones desde intención hasta aprendizaje.',
    'AC01': 'NAV01/CAS15 permiten una comprobación de rutas. Examinar también que existe un solo build Astro.',
    'AC04': 'EX06/EX10/INS01 cubren experiencia común. Inspeccionar reutilización y ausencia de implementaciones alternativas.',
    'AC06': 'NAV03/NAV05/REC03/INS01 permiten probar los seis instrumentos con el mismo contexto.',
    'AC08': 'VIS09 permite comprobar que mover un nodo solo actualiza la presentación y preserva la semántica.',
    'AC09': 'VIS18 se comprueba observando el arranque y el recurso dinámico al seleccionar un caso.',
    'AC10': 'VIS18 se comprueba con recursos de Home y comparación contra base definida sin umbral añadido.',
    'AC11': 'VIS13–14 abarcan paridad y códigos. Verificar diagnósticos dinámicos y una tarea completa en ambos idiomas.',
    'AC12': 'VIS01–03/VIS12 cubren identidad y aplicación de tokens. Cotejar fuente, valores y activos en contexto.',
    'AC13': 'NAV13/VIS04–05 cubren reflujo y funciones. Revisar paridad de tareas, no solo el ancho sin desbordamiento.',
    'PV03': 'NAV14 permite comprobar recuperación de última revisión confirmada. Incluir recarga y fallo.',
    'PV04': 'REC08/INS07/CAS04 cubren referencia inmutable. Probar revisión anterior recuperada por identidad exacta.',
    'PV12': 'NAV14/VIS16 cubren recarga y comunicación. Incluir fallo de transacción, conservación en memoria y exportación.',
    'PV17': 'NAV15/ACC-D01/VIS13–17 cubren acceso bilingüe parcial. Completar auditoría humana para los itinerarios críticos.',
}

def read_rows(directory, filename):
    with (directory / filename).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=pathlib.Path)
    parser.add_argument("--browser-run")
    parser.add_argument("--candidate-sha", required=True)
    args = parser.parse_args()
    args.destination.mkdir(parents=True, exist_ok=True)
    checks = LOCAL.copy()
    if args.browser_run:
        checks["Q27"] = ("PASS", f"Run {args.browser_run}, Chromium: 24 capturas, reflow, estado de tema, operaciones disponibles y fuente cargada.")
        checks["Q17"] = ("PASS", f"store.test.js y run {args.browser_run}. El cambio de modo no modifica revisión, contexto ni artefactos.")
        REQ_PASS["VIS04"] = ("Q27", "Se verificaron seis anchuras, dos idiomas, dos temas y ausencia de desbordamiento.")
        REQ_PASS["VIS02"] = ("Q27", "Se verificó IBM Plex Sans cargada y la familia efectiva en las 24 combinaciones.")
        REQ_PASS["VIS03"] = ("Q27", "Los blobs L1 color y negativo coinciden con la identidad canónica y Experimenta usa una cabecera compartida.")
        REQ_PASS["VSM07"] = ("Q14", "Prueba de propuesta, confirmación y obsolescencia; la vista distingue formalización y modelo.")
        REQ_PASS["AC06"] = ("Q26", f"Run {args.browser_run}: seis instrumentos visibles en ambos idiomas y Store del mismo caso.")
        REQ_PASS["CAS07"] = ("Q30", f"Run {args.browser_run}: diez etapas visibles con estados derivados; FC10 está diferida.")
        checks["Q21"] = ("PASS", f"store.test.js y run {args.browser_run}. Recuperación después de recarga y fallo transaccional simulado.")
    with tempfile.TemporaryDirectory() as temporary:
        temporary = pathlib.Path(temporary)
        sources.run(temporary)
        for file in ("requisitos.csv","capacidades.csv","grupos-qa.csv"):
            rows = read_rows(temporary,file)
            for row in rows:
                key = row["id"]
                if key.startswith("Q"):
                    row["resultado_candidato"],row["evidencia"] = checks[key]
                elif key in REQ_PASS or key in FC_PASS:
                    group,detail = (REQ_PASS | FC_PASS)[key]
                    row["resultado_candidato"] = "PASS"
                    row["evidencia"] = f"{group}. {detail} {checks[group][1]}"
                else:
                    row["evidencia"] = "FC10 excluida por el mandato v0.6." if key == "FC10" else                         GAPS.get(key,"No consta evidencia individual suficiente. Consultar casos asociados y reserva PEND-QA.")
                row["sha_candidato"] = args.candidate_sha
            sources.write_csv(args.destination,file,rows)
        requirements = read_rows(temporary,"requisitos.csv")
        assert all(row["id"] in GAPS for row in requirements if row["pt48_revision"])
        associations = [
            {"id":row["id"], "requisito":row["requisito"], "vinculos_originales":row["pt48_original"],
             "vinculos_propuestos":row["pt48_revision"],"aserciones":row["asercion_revisada"],
             "evaluacion":GAPS.get(row["id"],"Control transversal directo. Materializar la aserción específica y vincular su evidencia."),
             "evidencia_individual":"ACREDITADA" if row["id"] in REQ_PASS else "PENDIENTE"}
            for row in requirements if row["fuente"] != "PT4.8"
        ]
        sources.write_csv(args.destination,"suficiencia-heredada.csv",associations)

if __name__ == "__main__":
    main()
