# R2-FID-007 · Correctivos y criterios de recepción

## Hallazgos de Dirección

| Hallazgo | Diagnóstico y tratamiento en el candidato | Evidencia a revisar |
| --- | --- | --- |
| R6-01 | Las acciones quedaban a alturas distintas por la recuperación de sesión de la tercera tarjeta. Las tarjetas comparten filas base a partir de tableta y se apilan en móvil. | V01, tres tamaños. |
| R6-02 | El editor ocupaba una zona central aunque hubiera espacio junto al objeto. Se posiciona junto al control cuando cabe y cerca del borde inferior en móvil. | V03, V05 y V09 en edición. |
| R6-03 | El grafo de Explorar dejaba márgenes amplios. Aumenta la escala de ajuste dentro del espacio disponible y se conserva la ampliación. | V04, tres tamaños. |
| R6-04 | El motor devolvía cuatro estados y dos trayectorias completas con fin en D. El filtro por último estado excluía C. Explorar muestra aparte el prefijo A → C que devuelve una ruta del sistema. Con el escenario de referencia, el prefijo desaparece. Se conserva la enumeración TGCV y su contador. | Oráculo Diamond, prueba de prefijos y V04 seleccionado en C. |
| R6-05 | Los accesos ejecutaban el mismo comando, pero el foco del inspector se restauraba en el control adyacente tras redibujar el grafo. Cada acceso recupera su propia referencia de foco. | Preview, cancelación y confirmación; persistencia y acceso a Explorar. |
| R6-06 | La traza y el grafo tenían marcos independientes y competían con acciones de preparación. Comparten superficie con tratamiento diferenciado de vista previa y traza registrada. | V06 completado y bloqueado. |
| R6-07 | Los pasos se espacian y envuelven, con selección y explicación de primer bloqueo. | V06, pasos ejecutados y pendientes. |
| R6-08 | El resultado calculado se muestra en una ficha con origen, valor, unidad y metadatos. | V07, resultado D en lectura. |
| R6-09 | El registro precargado separa la fecha y la incertidumbre editables del origen, valor, unidad y fuente derivados. Se verifica la vigencia antes de confirmar. | V07, ficha, revisión y confirmación. |
| R6-10 | A1–A8 abren en lectura. El editor solo contiene el segmento activo. La revisión del estado documental se confirma por separado. Los registros vinculados, A5 y el historial se mantienen consultables. | A1–A8 en lectura, edición, cancelación y retorno; V08. |
| R6-11 | El editor parcial invocaba VAPI15, que requiere tres campos. El nuevo guardado de sección conserva el borrador en A8; VAPI15 y sus validaciones se usan en la formalización. | V08; persistencia, exportación y rechazo de formalización incompleta. |
| R6-12 | Las relaciones del actor se consultan en una lista compacta y se seleccionan desde el inspector. | V02 CLINIC-001 y V09. |
| R6-13 | Los criterios iniciales muestran las bases y salvaguardas de las propuestas en su contexto. Las celdas siguen indicando qué observaciones faltan. | V05, matriz inicial. |
| R6-14 | La celda conserva criterio y alternativa y muestra primero la observación. Unidad, contexto, observador, fundamento y evidencia despliegan el detalle cuando procede. | V05, edición y regreso a la comparación. |
| R6-15 | A5 presenta el enunciado, naturaleza, relación y límites en fichas. Fuente, contexto y método se despliegan por evidencia. | V05 y V07, acceso a A5; V08, ficha. |
| R6-16 | A7 presenta alcance, actuaciones, responsables, dependencias, recursos y salvaguardas como segmentos. Editar un segmento mantiene los valores conocidos y los permisos separados. | V06 CLINIC-001 y edición del responsable. |
| R6-17 | Las barras conservan los denominadores y diferencias de la fuente. La selección de indicador expone su evidencia y límites. Las perspectivas ofrecen preguntas de interpretación sin cambiar los datos. | V07, perspectiva Pacientes y selección de Demoras. |
| R6-18 | Móvil agrupa modo y profundidad y conserva las acciones de navegación. La apertura y edición se comprueban en 390 × 844. | V00 y V01–V09, acciones de teclado y controles móviles. |
| R6-19 | El subgrid del par de grafos tenía dos filas para tres hijos. El escenario y la escala comparten ahora una barra que refluye. La tableta reduce el ancho de navegación y adapta el inspector al espacio disponible. | V03 a 768 × 1024 y separación de etiquetas y controles. Pendiente el ajuste tipográfico localizado del rótulo auxiliar «Etapas computacionales». |

## Matriz V00–V09 y trazabilidad C01–C12

| Composición | Requisitos R2-FID-005 | Comprobación focalizada |
| --- | --- | --- |
| V00 · Shell | C01, C02, C03, C11 | Jerarquía y navegación, contexto, ajuste y reflujo. |
| V01 · Entrada | C01, C10, C12 | Tres experiencias, acceso directo y procedimiento de recuperación. |
| V02 · Modelizar | C03, C04, C11 | Selección de elementos y relaciones, consulta y edición. |
| V03 · Experimentar | C03, C05, C11 | Comparación, tres accesos, preview, confirmación y recuperación. |
| V04 · Explorar | C03, C06, C11 | Alcance, objetivo, trayectorias completas y prefijos con transferencia. |
| V05 · Evaluar | C02, C03, C07, C10 | Matriz, observación contextual, abstención y A5. |
| V06 · Realizar | C03, C08, C11 | Comparación de trazas, bloqueo, control y A7. |
| V07 · Valorar | C03, C09, C11 | Registro trazable por simulación, indicadores, perspectivas y límites. |
| V08 · Expediente | C02, C03, C09, C10, C12 | Lectura, edición independiente, borradores, historial y retorno. |
| V09 · Caso propio | C01, C04, C10, C12 | Creación desde el lienzo, relación editable y recuperación. |

Se conserva el expediente histórico con sus pruebas, oráculos y reservas. La conformidad visual e interactiva de Puerta 2 corresponde a Dirección. La validación acumulativa y el resultado Q28 se documentarán al llegar a esa fase. [Acta anterior de Puerta 2](PUERTA-2.md) · [Guion humano ES/EN](REVISION-FID-007.md)

Las pruebas focalizadas corresponden al [run 51033398155](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/51033398155). La evidencia visual se vincula por composición, tamaño y estado. [Índice de capturas](CAPTURAS-FID-007.md)
