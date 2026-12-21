# R2-FID-005 · M0 · Admisión y cotejo de diseño

21 de diciembre de 2026. La [revisión 3 del mandato](https://github.com/jcarmonabastida-pixel/TGCV/blob/02ab6d44a2348cb642a866d88f1930a6cd360960/06_WEB/development/work-packages/EXEC-003/PT4.8/R2-FID-005-MANDATO-CORRECTIVO-INTERACTIVO-R5-v01.md) autoriza el lanzamiento del mandato único. El corte técnico de M0 queda documentado. La lectura de capacidad de salida se solicita antes de comenzar M1.

## Identidad y garantías

| Control | Evidencia |
|---|---|
| Origen | `jcarmonabastida-pixel/TGCV`. En admisión, `main` resolvía a `d717c36831c7a203ec7cdc15c79bc23351f36e63`. La rama documental resolvía al commit fijado del mandato. |
| Base de entrega R4 | `f60caa15878118b8d83ae423c2544089437bee54` era la punta de `web/pt4-demostrador-integrado-r4-cd`. Se partió del árbol limpio de esa entrega, con su [expediente](../pt4-r4-cd/README.md). |
| Paridad con el SHA técnico | `080883f98846063b5338d477dd2a4cc9bde5dc2f` y la entrega contienen `web=31a23aa67160d1f6fba8e6a0a2fddbad59416a66` y `.github=118c582f06044a5254d1c4cffd86bb8ef19dfcd8`. `git diff` de ambos subárboles estaba vacío. |
| Rama | `web/pt4-demostrador-integrado-r5-interactive` no existía localmente ni en el remoto al comprobarla. El árbol de trabajo aislado se creó localmente desde la base exacta. La rama documental se consultó por objetos fijados. |
| Instrucciones | `AGENTS.md` y `web/AGENTS.md` de R4. Plan, flujo, paquetes, línea base, aceptación y contratos de encargo/retorno y validación de la rama documental. Puntero de evidencia científica v1.51 en el `main` consultado. |
| Fuentes | [Inventario Git de 126 fuentes fijadas](evidencia/M0/fuentes.tsv). Incluye los blobs aprobados de diseño, Experience y HV-003, los correctivos y dictámenes anteriores, PT4.4/5/6 y PREP. El delta documental desde `c4c4d6d0` incorpora el mandato, el acta de conformidad y el HTML aprobado. El expediente Experience conserva las 87 secciones y 113 IDs. |

## Cotejo de las composiciones

Se abrió el [HTML exacto R5-DISENO-001](https://github.com/jcarmonabastida-pixel/TGCV/blob/bfa17dc7cff3bb2b394279ee9c1829e84b638615/06_WEB/development/work-packages/EXEC-003/PT4.8/R5-DISENO-001-composiciones-v01.html), blob `e8b4998438ea87fab00e6b28379e34812ef4efa6`. Se observaron las nueve vistas en Chrome Cloud a 1180 CSS px y la vista estrecha simulada de Experimentar, Evaluar y Valorar. Se cotejaron a escala legible las páginas físicas 78–81 y 92–93 del PDF canónico para distinguir símbolos, comparación, capas documentales y reflujo. La comprobación de dispositivos e idiomas del producto corresponde a la suite y a la recepción.

| Composición | Adaptación del boceto a la operación real | Primera comprobación |
|---|---|---|
| Entrada | Tres tarjetas con propósito y CTA natural, recuperación explícita y nombre mínimo. Iconografía TGCV, L1 global y motor diferido hasta abrir la entrada. | Home → Experimenta → las tres opciones y recuperar. |
| Modelizar | Grafo sobre el pliegue, barra compacta VSM/Sistema/TGCV, cinco vistas VSM. Inspector nodal y de relaciones, comandos de alta visibles y equivalente estructurado. Actual/Deseada y comparación con leyenda textual. | Seleccionar nodo y arista por puntero y teclado, editar un actor, comparar y ampliar sin perder selección. |
| Experimentar | Referencia y variante adyacentes donde sean legibles. Métricas derivadas en cabecera, intervención en la arista o encabezado de variante y editor breve. Comparación de cambios identificados, con versión y referencia efectiva. | Abrir A→C, previsualizar, cancelar, confirmar y medir 3→4 estados y 1→2 candidatas con el motor. |
| Explorar | Grafo dominante, origen/objetivo en barra, accesibilidad local, alcanzabilidad y candidatas distinguibles. Inspector incorpora origen, límites y transferencia explícita. | Seleccionar candidata, verificar resaltado y transferir su secuencia sin ejecutar. |
| Evaluar | Matriz legible con criterios alineados, alternativas identificables y selector de par en ancho estrecho. Inspector con observación, unidad, contexto, observador, evidencia y contraevidencia. Registro de decisión, abstención y permisos por acciones distintas. | Contrastar O0–O4, abrir detalle o decisión desde DECIDE y distinguir ausencia, incompatibilidad y límites. |
| Realizar | Selector de candidata y secuencia visual encima de traza y grafo. Inspector identifica estado, primer bloqueo, causa y no ejecutados. A7 próximo al plan, con responsabilidades y salvaguardas. | Simular A→C→D en ambos escenarios y usar A→B→D como control. Abrir el editor del plan con autorización pendiente. |
| Valorar | Comparación de numeradores, denominadores, porcentajes y diferencias. Límites y dimensiones pendientes junto a indicadores. Borrador sintético desde traza vigente y observación separada de juicio. | Revisar LEARN, preparar registro sintético y A8 con procedencia, volver a SENSE conservando historial. |
| Expediente | Lectura documental A1–A8 con A5 transversal. Editor contextual y confirmación de revisión explícita. Retorno al disparador, selección, filtros y posición. | Abrir A8/A5 desde dos superficies, editar, cancelar y volver al objeto de origen conservado. |
| Caso propio | Lienzo vacío, alta del primer actor y relación desde superficie e inspector. Nombre mínimo y mensaje contextual sin precarga de ejemplo. | Crear dos actores, relacionarlos, editar uno y recuperar el caso aislado. |

En escritorio, mantener cabecera compartida, cabecera de caso, recorrido VALUE, herramientas, superficie y contexto. La región central toma prioridad. Tableta conserva barra de herramientas y contexto desplegable. Móvil mantiene fase, instrumento, acción principal y acceso corto al contexto. El comparador cambia de columnas a bloques cuando el gráfico o el texto dejen de ser legibles. La matriz estrecha conserva las asociaciones de criterio, alternativa e indicador. Las fechas, nombres y UUID se muestran íntegros o con detalle explícito. El panel estrecho usa diálogo accesible cuando requiera foco contenido. El teclado dispone de destinos equivalentes para seleccionar, editar, confirmar y cancelar. Escape restituye foco al disparador. Se anuncian cambios y errores localizados con texto y patrón visual.

Se reutilizan los tokens globales en claro y oscuro, IBM Plex Sans, L1 y navegación anfitriona. TG y CV identifican representación y énfasis en su contexto. Los estados de error, advertencia y éxito se distinguen con texto y símbolos. Los nombres de fase y códigos de contrato conservan su identidad y reciben descripción localizada. ES/EN comparten motor y datos. En modo Libre, ayuda y progreso se alcanzan por un control contextual. En Guiado, las instrucciones del instrumento se colocan junto a su superficie. La banda de revisión del HTML es de uso documental.

## Impacto técnico

- M1 concentra el shell, los patrones de foco y el adaptador de edición en `IntegratedDemonstrator.astro`, `demonstrator.css`, `presentation.mjs` y `browser.mjs`. R4 reemplaza `panel.innerHTML` y recompone foco, borradores y gráficos. La actualización por regiones debe conservar nodos estables, controles nativos, borradores y posición. Primer cotejo real con Diamond A→C, cancelación y ausencia de mutación.
- Los contratos FCAPI06/10/11 ya registran variante o cálculo. Para la previsualización, usar operaciones puras existentes sobre el modelo capturado, con control de identidad, revisión, escenario y generación. Para persistir una variante, usar el coordinador con confirmación e identidad independiente. Probar respuesta tardía y doble activación con Q20. Verificar identidad de referencia y copias hermanas.
- M2 aplica patrones compartidos en las seis superficies. Reutilizar `graph-layout.mjs`, `result-context.mjs`, `journey-copy.mjs` y el rotulado existente. Conservar persistencia, perfiles, fixture y motor. Las entradas estructuradas complejas mantienen los contratos de formalización, importación, autorización y evidencia.
- M3 mapea las ocho actividades Diamond a D01–D09 y liga ALIGN–LEARN al expediente CLINIC. Exigir origen y fecha cuando estén disponibles y dejar propuestas de juicio o actuación en borrador. Probar aislamiento, exportación, importación válida y rechazo, replay y recuperación de archivos en el reflujo. El perfil histórico de Dirección queda para revisión humana.
- M4 reserva la pasada acumulativa sobre un único SHA, con los tres motores, 24 combinaciones de anchura/idioma/tema para Q27 y cobertura de tareas por perfil. La lista de ramas del workflow R4 necesita una adaptación acotada para R5, conservando el cotejo del SHA del workflow, staging PREVIEW_ONLY y aislamiento. Reutilizar Q20, Q28–32 y las pruebas integradas. Examinar los cierres de Firefox con evidencia trazable. Tomar capturas comparables, con guía ES/EN y pasos WSL reproducibles en M5.

## Línea base y trazabilidad

Con Node 24.22.3 y npm 11.19.1, se instaló el lockfile con verificación estricta de motores y pares. En R4, Astro check informó 0 errores y 5 indicaciones. Pasaron 61 pruebas Vitest, 122 de MOI, 36 del generador de libro y build de 74 páginas. `npm run validate` se detuvo por 140 errores de ESLint en la base. Se ejecutaron pruebas y build individualmente en el mismo árbol. El build local general no acredita el libro en PREVIEW_ONLY.

En Chrome Cloud, se reprodujo la apertura Diamond y se inspeccionó Modelizar sobre R4. La orientación y el bloque de actividades precedían el área de representación. Los binarios humanos nombrados en HV-003 no se hallaron en el expediente R4. Se conserva el índice R4 y la captura de esta reproducción parcial en la traza de ejecución. [Evidencia R4 por perfil](../pt4-r4-cd/indice-capturas.csv).

Las matrices R4 conservan 63 FID, 113 HV históricas, 8 AB-R, 254 requisitos, 40 capacidades, Q01–32, CAS01–16, VIS01–18, ACC-D01–12 y ocho comprobaciones humanas. Los estados comprobados en CSV son 7 PASS históricos, 25 PARTIAL y 38 NOT RUN del diferencial FID R4, 8 PARTIAL AB-R, 15 PARTIAL y 1 NOT RUN CAS, 29 PARTIAL y 3 NOT RUN Q. La [matriz delta](delta-r5.csv) añade las 14 observaciones de R4 y los 12 bloques R5 con fuentes literales y tareas previstas. Toda aceptación diferencial R5 queda pendiente de ejecución.

## Capacidad y estado

La admisión registró lectura comunicada por Dirección, variación respecto del último dato, techo autorizado, reserva y previsión en la bitácora de sesión. Se conserva presupuesto de 25–30 para M4 y envolvente total de 160–220, incluida la contingencia de 30–40 si se requiere dentro del techo. Las cifras son orientativas. La cuota ordinaria tiene prioridad. El ejecutor no dispone de lectura del contador compartido, por lo que la lectura M0 queda pendiente en el checkpoint conforme a §8.

El expediente M0 contiene constataciones y planificación. La implementación, las lecturas posteriores, el workflow R5 y la recepción técnica corresponden a M1–M5. En este corte se trabajó solo en la rama local candidata.
