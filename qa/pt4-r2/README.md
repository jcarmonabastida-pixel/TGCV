# Recepción técnica · R2-FID-002 v0.2

Rama candidata `web/pt4-demostrador-integrado-r2-fid`. SHA técnico `38128d4bfae2da6c894e62321a277dba56e1af81`. Árbol web `4a6cda614ee1fb1802f3f7e899c539c9399a1e6b`. El commit documental de recepción es el que contiene este expediente. La comprobación de identidad del árbol web y del workflow con el corte técnico precede a la verificación remota.

La base entregada `34f9af293c731b0afbe52075dbf9a15663e7344a` y la probada `72bc8f497c3c15d992c6c64c53c676d42ba892e2` comparten el árbol web `7f169f0cc3d69a808e45dbb2d45149ccee1ddbf7`. R0 fija los documentos, el manifiesto visual y el riesgo de vigencia reproducido. [Admisión R0](R0.md) · [Diff técnico](https://github.com/jcarmonabastida-pixel/TGCV/compare/34f9af293c731b0afbe52075dbf9a15663e7344a...38128d4bfae2da6c894e62321a277dba56e1af81)

| Incremento | Commit | Resultado en el candidato |
|---|---|---|
| R0 | `70fe197a` | Admisión de fuentes, igualdad de árbol, 63 criterios y reproducción basal Q20 |
| R1 | `6d4287e4` | Espacio de trabajo dominante y vigencia por entradas, caso, escenario y revisión |
| R2 | `8f7001fb` | Selector VSM/Sistema/TGCV, edición estructurada, comparación y exploración |
| R3 | `3d474032` | VALUE, profundidad, comparación por criterios, simulación y etapas Full Chain |
| R4 | `6cdcf1b9` | Diamond, CLINIC-001, procedencia, casos propios y recuperación |
| R5 | `dad19e75` | Foco, estados bilingües y reflow en los controles |
| R6 | `11a4f4f3`, `8cb80a7e`, `2ee7dd69` y `38128d4b` | Prueba del sitio completo y refuerzo de correspondencias, continuidad, teclado y comparación de rendimiento |

[Checkpoints R0–R6](checkpoints.md) · [Rama en GitHub](https://github.com/jcarmonabastida-pixel/TGCV/tree/web/pt4-demostrador-integrado-r2-fid)

## Evidencias y trazabilidad

- [63 correctivos con bloque, criterio literal y reserva](correctivos.csv)
- [254 requisitos](requisitos.csv) · [40 capacidades](capacidades.csv) · [Q01–Q32](grupos-qa.csv)
- [CAS01–16](CAS.csv) · [VIS01–18](VIS.csv) · [ACC-D01–12](ACC-D.csv) · [Controles humanos](ACC-humana.csv)
- [Ejecución técnica anterior](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50563626767), SHA `11a4f4f3d9574b2ce11c7b4875051168a5468719`. Chromium, Firefox y WebKit completaron sus jobs con éxito.
- [Ejecución técnica de recepción](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50564808072), SHA `38128d4bfae2da6c894e62321a277dba56e1af81`. Resultado final PASS. 132 casos en Chromium, 108 en Firefox y 108 en WebKit. 58 pruebas Vitest, 122 MOI y 36 del generador del libro. Las exclusiones previstas se contabilizan aparte.
- En el primer intento de recepción, Chromium y WebKit completaron sus jobs. Firefox completó 107 pruebas y su proceso de página se cerró durante axe en inglés móvil. El segundo intento repitió solo el job de Firefox en el mismo SHA y completó sus 108 pruebas. [Intento 1](evidencias/actions-50564808072-intento-1.json) · [Intento 2](evidencias/actions-50564808072-intento-2.json)
- [Guía WSL](WSL.md) para el build de la web completa y la generación aislada de la Parte I ES/EN. · [Verificación de custodia](custodia.md)

El barrido de render comparó 1.512 combinaciones de caso, fase, instrumento, modo, profundidad e idioma. Conservó la identidad del caso y comparó las operaciones disponibles y las sugerencias de §32. [Resultado de render](evidencias/paridad-render.json) · [Contraste de tokens](evidencias/contraste-tokens.json)
[Resumen de cobertura](evidencias/cobertura.json). El estado de cada fila se refiere al criterio completo. La evidencia basal conserva su SHA. Las aserciones revisadas, transversales y asociaciones heredadas siguen en la matriz. Se computan como pruebas únicamente las ejecuciones consignadas. Los datos de carga son de laboratorio. Un solo recorrido por origen y ruta permite comprobar carga diferida y obtener tiempos descriptivos. Se reserva la inferencia de rendimiento sostenido.

- [24 capturas Chromium conservadas byte a byte](capturas/README.md) · [Informe Playwright Chromium](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50564808072/artifacts/17340438448) · [Cotejo técnico](fidelidad.md)
- [Comparación base/candidato bajo el mismo runner](evidencias/q31-comparacion-actions.json) · [Home y activos de los builds](evidencias/q31-build.json) · [Aislamiento legal](evidencias/legal-isolation.json)
- [Manifiesto resumido del libro ES/EN](evidencias/libro-actions.json) · [Prueba de staging para WSL](evidencias/wsl-staging.json)
- [Concordancia O01–O07](evidencias/concordancia.log) · [Replay histórico de navegador](evidencias/fixtures-browser.log) · [Pruebas adversariales](evidencias/qa-adicional.log) · [Q20 con cambio concurrente y reapertura](evidencias/q20-carrera.json)

## Cotejo visual y revisión humana

Las 24 combinaciones de Q27 se distribuyen en tres composiciones, con cuatro configuraciones de idioma/tema por anchura. En 320 y 1440 px se captura Modelizar/Sistema en Diamond. En 390 y 1920 px se captura Experimentar comparando `block_ac` con `diamond-restored`. En 768 y 1024 px se captura Valorar/LEARN de CLINIC-001 con resultados descriptivos. Q28 cubre navegación por teclado, reapertura de instrumentos, foco, anuncios y axe en los perfiles de navegador registrados. El cotejo técnico confirma que se quitó la cabecera editorial del caso activo, la orientación se puede plegar en móvil y el cuadro CLINIC precede a la captura de datos. La revisión de fidelidad por Dirección sigue pendiente.

- Figuras 066–067 y 069. Contrastar cabecera, sesión, navegación VALUE, instrumento dominante, accesos a instrumentos y contexto plegable. Comparar además densidad, anclajes visuales y continuidad en móvil.
- Figuras 068 y 094. Contrastar estados, transformaciones, relaciones, etiquetas, selección, bloqueo, nuevas posibilidades y alternativa estructurada. Revisar zoom, paso de foco y navegación por lector de pantalla en las tres representaciones.
- Secciones 51–58 y figuras 093–101. Contrastar ocho actividades Diamond y nueve descubrimientos, carácter provisional del VSM CLINIC, decisiones y salvaguardas, y vuelta al caso tras consulta de fuentes.
- Pendiente revisión manual de los ocho controles de `DEC-WEB-ACC-001` y ACC-D01–12 con teclado, lector de pantalla y táctil. Incluir foco no oculto, etiquetas asociadas al error, contraste de estados/objetivos, ampliación y reflow. Axe registró cero infracciones en los 18 informes de los tres motores y dejó comprobaciones inconclusas del contraste SVG y de encabezados cuando la tabla de valoraciones está vacía. [Axe en los tres motores](evidencias/q28-axe-tres-motores.json) · [Objetivos inconclusos en Chromium](evidencias/q28-axe-resumen.json)

## Reservas y continuación

La alcanzabilidad exhaustiva del perfil 3 sigue siendo la referencia operativa. La enumeración acotada y los diagnósticos locales por estado e historial tienen sus propios resultados y límites. Los perfiles 1 y 2 siguen reservados a replay histórico versionado donde existe fixture verificable. FC10 sigue diferida. CLINIC-001 es ficticio, sus cifras son descriptivas y la formalización computacional de referencia requiere revisión. La realización efectiva exige autorización explícita y vigente. La reconciliación documental R1 del expediente I0 sigue separada. El lint focalizado pasa y el lint global conserva 140 errores de la base.

La aceptación final se tramita en PT4.11. El siguiente paso técnico es cerrar las filas `NOT RUN` mediante las pruebas integradas y las comprobaciones humanas indicadas. Prioridades de verificación para continuar desde el SHA técnico de arriba. Q20 con carrera en navegador y encadenamiento de etapas, Q01/Q02/Q04/Q23 de extremo a extremo, accesibilidad manual de los tres grafos, tareas VALUE completas y evaluación comparativa por perspectiva. El [expediente anterior](../pt4-i0/recepcion/README.md) conserva su evidencia independiente.

Saldo inicial comunicado por Dirección de 277 créditos, con 225 de estimación y 52 de reserva. Uso real y saldo restante sin telemetría observable.
