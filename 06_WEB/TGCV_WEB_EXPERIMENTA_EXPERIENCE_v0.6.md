# TGCV Web · Experimenta Experience v0.6
Fecha: 2026-12-18
Estado — Arquitectura y dos ajustes ES aceptados por Dirección. Traducción EN propuesta. Validación visual pendiente.

## Referencias normativas
DEC-WEB-EXPERIMENTA-001 (incluido correctivo v0.6); DEC-WEB-HERO-001; Demostrator Experience v0.3 §§6, 11, 50, 62; TGCV-VALUE-IDENTITY-ARCH-001. Referencia de composición: TGCV-Experimenta-boceto-v0.6.html. Copy asociado: TGCV_WEB_EXPERIMENTA_COPY_v0.6.md.

## Arquitectura
Página principal bilingüe, con cabecera y pie comunes, navegación Explora / Investiga / Aprende / Experimenta / Conecta, selector ES/EN y tema claro/oscuro. Experimenta activo. Un único espacio protagonista: Demostrador Integrado TGCV. No duplicar Playground (Home), aplicaciones (MOI), Cross-Domain Demo, Full Chain o Value Explorer como instrumentos autónomos. ValueLabOS queda sujeto a reflexión específica, sin exclusión definitiva del ecosistema.

## Hero
Título y párrafo según Copy. Imagen aprobada: 06_WEB/assets/TGCV-HERO-001/hero-experimenta.webp, commit 6f214b56bc3c4f9b5a8c2be81d53a0082d1269a0, blob 9185572a1c895de26cc7482c2f1c13e39bec41f0. Motivo Configuraciones alternativas; original 1774 × 887. Misma imagen en ES/EN; no usar activo provisional v0.1. Columna textual 46%, imagen 50%, degradado desde superficie de papel; párrafo a todo el ancho textual. En móvil hasta 48rem, texto e imagen apilados, imagen a ancho completo y degradado vertical. Validar recorte, legibilidad y contraste en ambos temas.

## Demostrador
Título y CTA guía en primera fila; descripción a todo el ancho en segunda fila; apilado en móvil. CTA editorial con flecha, destino Starlight ES/EN pendiente PT4.11, no simular enlace operativo. Área de montaje a todo el ancho útil, altura mínima de referencia clamp(470px,64vh,650px) en escritorio; adaptación al contenido en móvil. Entrada de referencia con tres opciones: Diamond (computacional), ejemplo ficticio (metodológica), espacio libre. Tres columnas en escritorio, una en móvil. No duplicar la entrada real al montar el demostrador ni simular funcionalidades. Mantener advertencia didáctica y distinción entre resultado computacional y evidencia empírica. La nota de boceto no es copy público definitivo.

## Identidad y controles
IBM Plex Sans; TG #176B78 y CV #9C542F en claro; variantes accesibles en oscuro; monograma L1 y pie común. Conservar foco visible, teclado, equivalencia ES/EN, adaptación móvil/tablet/escritorio y movimiento reducido. El boceto no acredita QA funcional, accesibilidad ni navegación real.

## Responsabilidades y aceptación
PT1.5: contenedor ES/EN, navegación, accesibilidad y preparación de integración. PT4.10: montaje real; PT4.11: guía y aceptación funcional. Validar visualmente Hero original, recortes, ancho editorial, espacio protagonista, CTA, temas, idiomas y ausencia de duplicidades. Validación visual pendiente. Sin cambios en TRACK, WBS, main ni publicación.



## Revisión v0.6 · 2026-12-18

Dirección consolida la arquitectura de v0.5 y aprueba dos cambios de redacción. El Hero relaciona las posibilidades de transformación con las oportunidades de construir valor. La introducción explica cómo combinar TGCV y VALUE para explorar, evaluar y fundamentar decisiones. Se conserva la entrada única con tres opciones y el Hero original.

Referencias vigentes · [Boceto](design/experimenta-v0.6/TGCV-Experimenta-boceto-v0.6.html) · [Experience](TGCV_WEB_EXPERIMENTA_EXPERIENCE_v0.6.md) · [Copy](TGCV_WEB_EXPERIMENTA_COPY_v0.6.md).

Se avanza con el contenedor bilingüe PT1.5. Quedan pendientes las pruebas de integración, la revisión visual y la aceptación del paquete. PT4.10 mantiene el montaje y PT4.11 la guía y la aceptación funcional.

## INC-WEB-INTEGRATION-001 · Aceptación y cierre (2026-12-18)

El contenedor ES/EN integrado sobre [38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5](https://github.com/jcarmonabastida-pixel/TGCV/commit/38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5) supera QA integral y revisión humana de Hero, composición y espacio protagonista; [acta](development/work-packages/EXEC-002/INC-WEB-INTEGRATION-001/README.md). Hero original verificado por blob `9185572a1c895de26cc7482c2f1c13e39bec41f0`. La revisión visual/integración pendiente de esta versión se considera satisfecha dentro del alcance de la incidencia; el cierre formal PT1.5 sigue pendiente. PT4.10 conserva el montaje real y PT4.11 la guía y aceptación funcional; no hay CTA con destino simulado ni ejecución del demostrador acreditada.

## Aceptación formal PT1.5 · 2026-12-18

Por autorización expresa de Dirección, [PT1.5-CLOSE-001](development/work-packages/EXEC-002/PT1.5-CLOSE-001.md) acepta y cierra el alcance de Experimenta ES/EN, incluyendo arquitectura, copy y Hero custodiado v0.6. Supera los estados históricos pendientes de validación/aceptación dentro de este alcance. PT4.10 y PT4.11 conservan su alcance independiente; no activa publicación ni enlace simulado.


## Reconciliación normativa PT2.6-COPY-05 · 2026-12-19
Producción exige montaje real PT4.10, guía PT4.11 y aceptación funcional. Integrar footer legal común y acceso contextual a privacidad/almacenamiento y licencias desde la guía; sin duplicar entrada.
Fuente editorial: [corpus legal aprobado](development/work-packages/EXEC-002/PT2.6-DESIGN-001.md). Condición de producción DEC-WEB-PT2.6-PROD-F4. Esta adenda prevalece sobre instrucciones incompatibles anteriores, sin alterar registros históricos ni autorizar publicación.

## Reconciliación transversal · DEMO R6 / GUÍA / LECTURAS · 2026-12-22

**Vigencia y alcance.** Dirección autoriza la reconciliación de los documentos maestros con todo el conjunto de cambios del demostrador, la guía y las lecturas. R6 y guía, incluidos CTA y ajuste tipográfico, están aceptados, cerrados e integrados en `web/integration-current-001` @ `cc7a619746626fa142627fc7774f57032315dd12`. Lecturas: candidato `web/pt2-readings-001` @ `34d86d81d5975785d823502b1581a3adee21785e`, [QA focalizada PASS](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/51069794047), revisión editorial/visual y autorización de integración pendientes. No se convierte esta reconciliación en aceptación anticipada de Lecturas; no publicar ni modificar main. Esta adenda prevalece sobre previsiones incompatibles de los antecedentes, que se conservan como histórico.

- Una única experiencia protagonista en Experimenta ES/EN, sin duplicar Playground (Home), aplicaciones (MOI), Full Chain o Value Explorer en modo autónomo. Hero y contenedor previamente aprobados se conservan.
- Tres accesos reales: Diamond (computacional abstracto), CLINIC-001 (caso ficticio, no formalización computacional ni intervención real) y caso propio libre, más recuperación de caso/paquete.
- Recorrido VALUE, seis instrumentos Modelizar / Experimentar / Explorar / Evaluar / Realizar / Valorar; expediente A1–A8, contexto/inspector, estados y registros separados; persistencia local y recuperación JSON con confirmación. Referencia preservada; variantes explícitas; ruta intermedia separada de candidatas completas; intervención con vista previa y confirmación; simulación y resultado sintético separados de realización efectiva y valoración; borradores A8 por sección y formalización completa separada.
- Guía bilingüe en Starlight Guías/Guides, entrada desde CTA editorial verde TG con flecha, arriba a la derecha junto al encabezado de entrada cuando el ancho lo permite y reflujo bajo encabezado en pantallas estrechas. Sin segundo acceso redundante ni paso obligatorio por la guía.
- El rótulo auxiliar y la lista numerada «Etapas de cálculo» / «Calculation stages» conservan sus identificadores, títulos y acciones: ajuste localizado de 13 px (12 px en 768–999 px), relleno reducido, reflujo y separación silábica según idioma. Notación matemática de las transformaciones accesibles es mejora futura no bloqueante; no cambiar identificadores técnicos ni equiparar transformación y transición.

**Evidencias y límites:** R6 Q28 acumulado 18/18 y recuperación 9/9 mediante revalidación focalizada, sin atribuir PASS global a runs fallidos. Guía: [PASS 4/4](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/51061873011), SHA anterior a los dos ajustes visuales finales, que Dirección acepta mediante revisión humana. Lecturas: [PASS 4/4](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/51069794047) para escritorio/móvil ES/EN; no equivale a aprobación editorial. Mantener reservas científicas, accesibilidad humana y dispositivos físicos, custodia limitada de artefactos, infraestructura/derechos/producción y autorización de publicación. La guía explica almacenamiento local y recuperación; los accesos legales contextuales específicos desde la guía no están acreditados como enlaces propios en su markdown, por lo que conservar ese requisito anterior como comprobación de prepublicación PT5.1, sin afirmar que está satisfecho ni reabrir la aceptación funcional.

Fuentes: [acta R6 y cierre de F4](development/work-packages/EXEC-003/PT4.8/R2-FID-008-ACTA-ACEPTACION-R6.md) · [acta guía PT4.11/PT2.7](development/work-packages/EXEC-003/PT4.11/PT4.11-PT2.7-GUIA-001.md) · [propuesta Lecturas PT2.8](development/work-packages/EXEC-003/PT2.8/PT2.8-LECTURAS-001.md).


## PT5.1-R6-COR-001 · 2026-12-23

Dirección solicita refinamiento final de R6 durante recepción PT5.1. Nombre público «Acceso a citas clínicas» / «Access to clinical appointments», procedencia legible sin perder IDs y fuentes, etapas de cálculo alineadas al comienzo sin particiones arbitrarias, tablas de registros de paneles apiladas por fila con campo/valor, matrices centrales intactas. Las actividades Diamond enfocan su explicación; las fases VALUE abren orientación y actividad/instrumento existente donde corresponde, ALIGN/SENSE sin actividad propia, sin inventar itinerario; flujo clínico completo intacto. Guía textual ES/EN reconciliada, capturas R6 históricas conservadas. [Candidato c2e61ae6](https://github.com/jcarmonabastida-pixel/TGCV/commit/c2e61ae6d88041e5a9979756ad5d572b76839ddb), rama `web/pt5-1-demonstrator-corrective-001`, pendiente de comprobación focalizada y aceptación/integración. [Expediente](https://github.com/jcarmonabastida-pixel/TGCV/blob/strategy/tgcv-web-master/06_WEB/development/work-packages/EXEC-003/PT5.1/PT5.1-R6-COR-001.md). Sin cambios motor ni datos ni publicación.


**Recepción parcial (2026-12-23):** Dirección confirma los demás correctivos y detecta guionado residual «ob-servación» en etapas de cálculo. El candidato e6eba33070f078b723ba6026bbf300da4fdfa1dc sustituye `hyphens: auto` por `hyphens: none` exclusivamente en los botones de etapas de cálculo (una línea CSS; resto de árboles idéntico). Se mantienen alineación inicial, salto entre palabras y tamaño auxiliar. Pendiente comprobar visualmente esta última corrección y formalizar recepción; sin repetir ciclos acumulativos.


**Convención de lectura y trazabilidad (2026-12-23, aprobada por Dirección):** denominaciones ES/EN en la superficie de lectura para identificadores internos del caso clínico, sin transformación de datos persistidos, valores de formularios, referencias, exportaciones ni algoritmos. EV-DELAY, EV-PRIORITY, EV-RETURN y EV-LOAD son evidencias sobre demoras, prioridad, devoluciones y carga de trabajo; SIM-CLINIC-001-DATA-v0.1 es «Datos de simulación clínica · v0.1» y SIM-CLINIC-001-EXEC-v0.1 es «Secuencia contrafactual ilustrativa · v0.1», conforme a la reclasificación de VALUE_FICTIONAL_CASE_CLINIC_001_v1.1 (no ejecución realizada). Originales consultables en A5 «Fuente, contexto y método», «Referencias técnicas», edición y exportación. A5 transversal, tablas de alternativas, diálogo de evaluación, indicador y lectura documental usan etiquetas; permanecen A–D, A1–A8, O0–O4, identificadores de modelización y notación matemática. Los códigos ajenos al diccionario no se renombran. Guía ES/EN y aserciones focalizadas actualizadas; candidato 491fdb7a03af99a2ca43f6c503da2b4d2772d7bf, seis archivos, un commit sobre e6eba33070f078b723ba6026bbf300da4fdfa1dc. Comprobación sintáctica y siete aserciones aisladas del diccionario PASS; compilación, E2E y recepción visual pendientes, incluida la corrección del guionado. No se repite matriz R6 ni se promueve a integración/main hasta recepción.
