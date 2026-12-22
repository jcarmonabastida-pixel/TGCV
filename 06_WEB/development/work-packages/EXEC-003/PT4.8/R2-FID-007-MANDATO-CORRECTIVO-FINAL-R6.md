# R2-FID-007 · Correctivo final de conformidad y recepción del Demostrador Integrado TGCV — R6

**Fecha:** 2026-12-22 (Europe/Madrid). **Versión:** 1.0, registro consolidado de ejecución. **Estado:** AUTORIZADO PARA LANZAMIENTO, condicionado a admisión; ejecución no iniciada por este registro. **Autoridad de aceptación:** Dirección TGCV Web.

Dirección revisó humanamente R6 y no otorgó conformidad de Puerta 2. Aprobó preparar un mandato único de cierre correctivo y respondió «Autorizado. Recuperada cuota de 5 horas» al mandato presentado en el chat. Este registro consolida sus cláusulas operativas, sin reducir las especificaciones ni las obligaciones de la propuesta autorizada. No acredita ejecución.

## 1. Objeto e identidad
Completar definitivamente R6, no iniciar otro rediseño, PoC, nueva arquitectura ni sucesión de correctivos parciales. Entregar un producto funcionalmente completo, profesional, coherente con el diseño aprobado y preparado para recepción. Conservar todo lo que funciona.

Repositorio jcarmonabastida-pixel/TGCV; continuar exclusivamente en la rama existente `web/pt4-demostrador-integrado-r6-conformidad`. Base técnica examinada `8b834bd08c4a1b0fa303401201593de4d2f37db9`; depósito de Puerta 2 `10d1536116004a0df2d5b0b954d5517ba3d52f3f`. Árbol web `49650ace161feae9eb2be83737c513f1d0c78b76`; árbol .github `19406d51a6c95dd9fc82062f57a3f38099f9e21d`. Verificar identidad, punta remota, estado, árboles, cambios materiales y AGENTS.md. Conservar expediente y evidencias. No partir de main, R5 ni otra integración.

## 2. Fuentes vinculantes e indivisibles
- [R2-FID-005 rev.3](https://github.com/jcarmonabastida-pixel/TGCV/blob/02ab6d44a2348cb642a866d88f1930a6cd360960/06_WEB/development/work-packages/EXEC-003/PT4.8/R2-FID-005-MANDATO-CORRECTIVO-INTERACTIVO-R5-v01.md): TODAS sus fuentes, C01–C12, garantías, criterios, oráculos y condiciones de entrega.
- [R2-FID-006 rev.4](https://github.com/jcarmonabastida-pixel/TGCV/blob/d073f2eca36659f6d16d292662a457a6c6a3470c/06_WEB/development/work-packages/EXEC-003/PT4.8/R2-FID-006-MANDATO-CORRECTIVO-CONFORMIDAD-R5.md): V00–V09, contrato visual y finalización autónoma.
- [Experience v0.4](https://github.com/jcarmonabastida-pixel/TGCV/blob/c4c4d6d0471f5e554d75b12e8dbac153d376690a/06_WEB/development/work-packages/EXEC-003/PT4.8/TGCV_WEB_DEMONSTRATOR_EXPERIENCE.md) y [R2-HV-003 v0.3](https://github.com/jcarmonabastida-pixel/TGCV/blob/c4c4d6d0471f5e554d75b12e8dbac153d376690a/06_WEB/development/work-packages/EXEC-003/PT4.8/R2-HV-003-CRITERIO-EXPERIENCIA-Y-REVISION-R4.md), decisión B, diagramas, patrones y especificaciones completas.
- [HTML aprobado R5-DISENO-001 v0.1](https://github.com/jcarmonabastida-pixel/TGCV/blob/bfa17dc7cff3bb2b394279ee9c1829e84b638615/06_WEB/development/work-packages/EXEC-003/PT4.8/R5-DISENO-001-composiciones-v01.html), blob e8b4998438ea87fab00e6b28379e34812ef4efa6.
- [Acta Puerta 2](https://github.com/jcarmonabastida-pixel/TGCV/blob/10d1536116004a0df2d5b0b954d5517ba3d52f3f/qa/pt4-r6-conformidad/PUERTA-2.md), CAPTURAS.md, WSL.md y expediente qa/pt4-r6-conformidad, run 50932286359.
- Revisión humana de Dirección consolidada en §4.

Este mandato complementa, no sustituye, reduce ni vuelve opcionales los mandatos precedentes. Leer las fuentes completas, no solo este resumen. La referencia de diseño es el HTML aprobado y los canónicos, no la apariencia de R6 ni los ejemplos ilustrativos del chat. No limitar la implementación a los ejemplos de edición aquí enumerados. El alcance es el paradigma completo, transversal, tal y como está especificado. Mantener semántica científica y garantías.

## 3. Contrato obligatorio de experiencia
**Show, don't tell. Experiment, don't just read.** En casos didácticos, resultado, representación o documento pertinente precargado y operativo al abrir; primera acción útil evidente. Caso propio con lienzo vacío accionable, sin datos inventados.
- Interacción directa sobre objetos pertinentes (nodos, relaciones, transiciones, condiciones, rutas, secuencias, celdas, indicadores, resultados, atributos, evidencias, segmentos, planes), según las especificaciones completas de cada instrumento.
- Edición inline, controles compactos, popover breve, inspector contextual y edición de segmentos independientes; diálogos accesibles justificados. No reintroducir datos conocidos. Distinguir editable de derivado/protegido.
- Actualización perceptible y fluida del resultado, cálculo o representación cuando corresponda al contrato; sin botón rutinario de cálculo ni salto a formulario. Distinguir preview, borrador, confirmación, registro formal, autorización y realización efectiva, mantener confirmación explícita cuando corresponda.
- NO basta trasladar formularios extensos a popovers, ocultarlos bajo acordeones como vía principal, duplicar flujos, exigir todos los campos para editar un atributo, esconder la acción bajo una representación extensa, mostrar resultados estáticos donde se exige interacción o incorporar controles sin efecto. Editores estructurados extensos solo si justificados por contrato/metodología/técnica/accesibilidad y fuera del flujo esencial habitual.
- V00 completo: IBM Plex Sans, identidad TGCV, colores y jerarquía canónicos, gráficos legibles, densidad equilibrada, controles y navegación discretos, inspector contextual, documentos en lectura editable, ausencia de huecos y repetición injustificados. Calidad homogénea en las nueve composiciones, no únicamente las primeras.

## 4. Hallazgos de revisión humana y correctivo consolidado
### P0 — Integridad funcional
| ID | Hallazgo y actuación |
| --- | --- |
| R6-04 | Diamond, A→C habilitada, origen A, objetivo C: cuatro alcanzables/0 candidatas. Reproducir y diagnosticar contra motor, contrato y oráculos. Si C objetivo admisible, enumerar A→C conforme a restricciones. Si hay distinción contractual entre alcanzabilidad y objetivos admisibles, explicitarla y evitar interpretación incorrecta del selector. No hardcodear ni cambiar ciencia/oráculos. |
| R6-05 | Creación de variante funciona pulsando flecha; comportamiento aparentemente desigual para otros accesos. Reproducir arista, control adyacente e inspector; equivalencia de preview, cancelación, confirmación, persistencia, referencia y continuidad. No presumir fallo general. |
| R6-11 | Editar aprendizaje exige preguntas abiertas y siguiente actuación. Permitir edición independiente y guardado parcial en borrador, reservando validaciones metodológicas necesarias a la formalización; no inventar campos. |
Comprobar transferencia de trayectoria seleccionada Explorar→Realizar, retorno contextual desde documentos y persistencia de casos propios: no quedaron íntegramente acreditados por Dirección. No presumir defecto ni conformidad.

### P1 — Conformidad de interacción y responsive
| ID | Actuación |
| --- | --- |
| R6-09 | Sustituir formulario vertical flotante de resultado sintético por ficha precargada y revisión/edición contextual de atributos legítimamente editables. Preservar origen, valor derivado, unidad, fecha, fuente, incertidumbre, escenario, vigencia y confirmación. |
| R6-10 | A1–A8 lectura primero y edición independiente de segmentos, sin abrir todos los campos injustificadamente. Preservar borradores, estados, versiones, historial, procedencia, validaciones y retorno. No limitar a A8. |
| R6-14 | Celda de Evaluar abre formulario extenso con scroll y alternativa/criterio repetidos. Edición contextual de observación y acceso progresivo a atributos, fundamento, límites y A5; preservar unidades, contexto, observador, abstención, incomparabilidad y actualización de matriz. |
| R6-17 | Indicadores CLINIC no interactivos. Contrastar V07/C09/Experience e implementar inspección/interacción exigida; preservar evidencia original, distinguir hipotético cuando contrato lo admita, sin añadir analítica ajena ni inventar resultados/causalidad. |
| R6-18 | Móvil 390: compactar navegación, priorizar objetos editables/resultados, legibilidad/tacto y edición/confirmación/cancelación/retorno. No exigir dos grafos en un viewport ni reproducción literal del escritorio. |
| R6-19 | Tableta 768×1024: resolver solapamiento descripción de escenario/Ajustar, proporciones de navegación y grafo e inspector desplazado. Adaptación efectiva y accesibilidad contextual, no mera reducción del escritorio. |

### P2 — Refinamiento visual/usabilidad
| ID | Actuación |
| --- | --- |
| R6-01 | Equilibrio/alineación de CTA de entrada. |
| R6-02 | Editores compactos y menos obstructivos. |
| R6-03 | Aprovechamiento del lienzo de Explorar. |
| R6-06 | Integración visual y densidad de traza/grafo en Realizar. |
| R6-07 | Espaciado, alineación y legibilidad de pasos. |
| R6-08 | Presentación estructurada del resultado sintético. |
| R6-12 | Relaciones VSM en inspector compactas/legibles. |
| R6-13 | Matriz inicial informativa sin inventar observaciones ni confundir evidencias anteriores/posteriores. |
| R6-15 | Jerarquía y legibilidad de fichas de evidencia. |
| R6-16 | Representación más visual/compacta y edición contextual A7, sin añadir gestión de proyectos no prevista. |
Resolver conjuntamente en componentes existentes y conforme al diseño. No incorporar nuevas funcionalidades por ejemplos ilustrativos ni degradar a P2 requisitos canónicos obligatorios.

## 5. Activos que deben preservarse
Entrada de tres experiencias, Diamond operativo, comparación referencia/variante, edición directa A→C y preview 3/1→4/2, referencia preservada, Modelizar con selección/inspector, creación visual de dos actores y relación, matriz Evaluar, trazas Realizar, edición independiente del responsable A7, indicadores CLINIC con denominadores/diferencias, evidencia A5 legible y expediente en lectura. Preservar motor, Store, coordinador, FCAPI/VAPI, fixtures, persistencia, revisiones, escenarios, vigencia, replay, permisos, salvaguardas, seis instrumentos, modos, profundidades, representaciones, cinco vistas VSM y navegación VALUE. Preservar ES/EN, temas, accesibilidad e integración web. No reconstruir Home, MOI, libro, Playground, contenidos, legal o Starlight salvo mínimo imprescindible justificado.

## 6. Ejecución única y autonomía
A. Admisión focalizada: identidad, fuentes, evidencia existente, diagnóstico P0 y componentes P1, capacidad. No repetir auditoría general ni ronda de diseño.
B. Consolidación funcional/interactiva: P0/P1 con patrones comunes y pruebas focalizadas proporcionadas, proteger lo existente.
C. Acabado visual/responsive: P2 y reflujo, contraste contra HTML/canónicos. Reutilizar capturas inequívocamente válidas para superficies no modificadas; actualizar evidencia de superficies cambiadas y edición real.
D. Presentar UN candidato consolidado para resolver Puerta 2. Una revisión humana breve centrada en los correctivos críticos, no repetir toda la revisión. Con conformidad expresa de Dirección, continuar dentro del mismo mandato a validación acumulativa y entrega. No QA full anticipado ni nueva ronda de bocetos.

Sin consultas intermedias sobre diseño aprobado, componentes, estilos, pruebas focalizadas, ajustes responsive, recuperación autorizada de evidencias o redistribución interna. Elevar solo conflicto material científico/contractual/de alcance, desviación material no resoluble conforme al canon, bloqueo crítico, riesgo real de techo/reserva, conformidad Puerta 2 y recepción definitiva. No detener por desviación menor de estimaciones internas. Si falta capacidad material, checkpoint recuperable y pendiente/impacto explícitos; no recortar calidad/garantías.

## 7. Validación y aceptación
Mantener ÍNTEGRAMENTE matrices, oráculos, pruebas y garantías históricas de FID-005/006. No alterar criterio para forzar PASS; adaptar localizadores cuando proceda sin alterar oráculo. Regresiones focalizadas P0/P1 y verificación de variante/persistencia, enumeración/objetivo, transferencia, observación contextual, borradores parciales, trazabilidad del registro, retorno A1–A8, caso propio/recuperación, recálculo sin formulario habitual, foco/teclado/tacto/cancelación, legibilidad y reflujo. Verificar los tres recorridos desktop/tablet/móvil y perfiles históricos ES/EN, temas, Chromium/Firefox/WebKit y web integrada. Resolver Q28 Firefox ES escritorio y EN tableta conservando axe, alcance y oráculos; si persiste, documentar causa si identificada, estado real y reserva pendiente/fallo, jamás PASS ni aceptación técnica total. Acumulativa única después de conformidad de Puerta 2, repetir solo comprobaciones justificadas. Conservar fallos históricos. No usar umbrales geométricos arbitrarios como sustituto de tareas reales y contraste visual.

Criterio de salida: P0 resueltos o concluyentemente delimitados conforme a contrato y con evidencia; P1 y paradigma completo implementados; V00–V09 conformes a fuentes; acabado profesional homogéneo; operaciones principales sin dependencia de formularios largos; responsive funcional; activos preservados; trazabilidad, ciencia, permisos y persistencia intactos; evidencia del SHA exacto y todos los criterios previos. No presentar como acabado si hay no conformidad sustancial de interacción, errores críticos de cálculo, pérdida de datos, controles principales inoperantes o desviación material. Pruebas automáticas no sustituyen conformidad humana.

## 8. Entrega
Depositar en rama candidata el SHA técnico probado y commit de entrega con árboles web/.github idénticos cuando haya documentación posterior; matriz de 19 hallazgos con diagnóstico/solución/evidencia/estado; matriz V00–V09/C01–C12 y trazabilidad histórica; evidencias visuales modificadas y edición/reflow; Actions focalizadas/acumulativa y Q28; WSL reproducible del SHA exacto con web integrada y libro ES/EN PREVIEW_ONLY; materiales de guía ES/EN y ayuda, actualizar los afectados; guion humano breve; capacidad, reservas y estado real. Mantener todos los entregables originales. Reutilizar evidencia válida, no generar expedientes redundantes ni relanzar pruebas solo para obtener un ZIP existente. Verificar depósito y recuperación.

## 9. Autorización y capacidad
Última lectura de saldo comunicada: 266 créditos; anteriormente 23% de cinco horas y 11% semanal. Dirección comunica ahora recuperación de cuota de cinco horas y autoriza R2-FID-007; saldo y cuota semanal actualizados se verifican en admisión, sin inferirlos. Límite adicional autorizado: menor de 150 créditos o saldo real menos reserva protegida histórica de 110 créditos. Incluye implementación, QA y entrega. No hay límites obligatorios por bloque ni nuevas puertas presupuestarias internas. Distribución a cargo de Codex; prioridad cuota ordinaria. No comprar ni recargar ni consumir reserva. No inferir consumo atribuible a mandato a partir del contador compartido, ni transformar porcentajes en horas/créditos ficticios. Ante riesgo material de techo/reserva, pausa recuperable. Esta autorización prevalece sobre techos anteriores únicamente para esta etapa. No implica autorización de una recarga, recorte de alcance, o ejecución paralela.

## 10. Cierre
No merge, main, publicación, cierre WP, TRACK aceptado ni aceptación automática. Dirección conserva conformidad de Puerta 2 y recepción definitiva. El objetivo no es acreditar formalmente pantallas, botones o pruebas verdes, sino entregar el producto completo según todas las especificaciones de diseño, interacción, ciencia y funcionalidad aprobadas. Sin interpretaciones reductoras, maquillaje, traslado de formularios antiguos ni implementación ilustrativa. **Entregar un producto acabado, no otro prototipo parcial.**
