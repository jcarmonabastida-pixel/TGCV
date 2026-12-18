# TGCV — Plan de trabajo y paquetes

## Enmienda de alcance PT1.5 · 2026-12-18

Conforme a [DEC-WEB-EXPERIMENTA-001](../DEC-WEB-EXPERIMENTA-001.md), PT1.5 se centra en la página contenedora ES/EN del Demostrador Integrado TGCV y su preparación de integración. No desarrollar catálogo de laboratorios ni ámbitos de aplicación adicionales: Home y MOI conservan sus responsabilidades. Esta enmienda prevalece sobre el alcance histórico de PT1.5 sin modificar la WBS, los estados de TRACK ni PT4.10/PT4.11.

## DEC-WEB-PT1.3-COR-002 · Aceptación del correctivo y preparación de QA

PT1.3-QA-FINAL-001 es una actuación de PT1.3, sin ampliar la WBS. El correctivo está aceptado. La preparación habilita la solicitud de un despacho completo, sin autorizarlo. No se reabren otros paquetes por verificar sus regresiones. [Expediente único](work-packages/PT1.3-QA-FINAL-001/README.md).

## DEC-WEB-PT1.3-DESIGN-001 · Investiga

PT1.3 conserva su alcance y número en la WBS. Antes de corregir Investiga, Dirección revisará la correspondencia ES/EN y resolverá el cierre y sus destinos. [Matriz de reconciliación](../design/investiga-v2/README.md). En las páginas restantes, aplicar el [procedimiento transversal](../TGCV_WEB_MASTER_BRIEF_v0.1.md#procedimiento-para-las-páginas-restantes) con elaboración concurrente de Copy, Experience y boceto, reconciliación y persistencia previa al mandato de implementación.

Los ajustes N1 y las correcciones funcionales N2 pertenecen al WP autorizado. Se conserva la WBS de 46 paquetes. Las tareas independientes continúan ante un bloqueo parcial.

## 1. Cómo leer el plan

El proyecto se organiza en seis fases y cuatro subproyectos. Cada paquete produce un resultado verificable, pero su numeración no equivale a una autorización de ejecución. La ficha aprobada fija objetivos, fuentes, límites y criterios de cierre.

El desarrollo se realiza en Codex Cloud; la validación de navegadores se obtiene mediante GitHub Actions sobre candidatos autorizados. Los resultados se revisan de forma humana y, cuando hay fallos, se trasladan a Codex para corregir y volver a validar.

![Planificación general](figures/planificacion-general.svg)

Los 41 paquetes originales se complementan con cinco paquetes permanentes de integración editorial. Los desgloses de PT1.1 y los exploradores Learning no deben interpretarse como nuevos paquetes aprobados.

El diagnóstico inicial de solo lectura, autorizado y aceptado por Dirección, precede a PT1.1, PT3.1 y PT4.1. Cada sesión verifica su admisión. PT4.1 comienza por localización documental; la auditoría exige confirmar expediente, revisión y acceso. INIT-001 está aceptado y EXEC-001 v0.2 es la planificación provisional vigente. Las fichas v0.3 están contrastadas y autorizadas mediante DEC-WEB-EXEC-003: PT1.1 y PT3.1 completos dentro de permisos, PT4.1 solo localización. [Acta](work-packages/EXEC-002/ACTA-DE-AUTORIZACION.md). PT3.1 abarca C01–C16 de la matriz v1.51. [Acta de aceptación INIT-001](work-packages/TGCV-WEB-INIT-001-ACTA-DE-ACEPTACION.md). No se añade ningún paquete experimental.

## 2. F0 · Preparación de la plataforma

F0 establece las fuentes, instrucciones, herramientas y controles antes de la implementación. La arquitectura Cloud-first ha superado las pruebas de integración técnica en el candidato actual. Los originales de las suites se recuperaron, contrastaron y quedaron custodiados de forma permanente en TGCV-Evidence; las actuaciones finales de planificación y backup están cerradas y F0 ha sido aceptada formalmente.

| Paquete | Resultado |
|---|---|
| PT0.1 | Repositorio y referencias de partida comprobados |
| PT0.2 | Inventario de documentación, código y activos |
| PT0.3 | Mapa de fuentes autorizadas |
| PT0.4 | Instrucciones AGENTS.md raíz y web |
| PT0.5 | Comandos y herramientas de desarrollo |
| PT0.6 | Línea base técnica y visual |
| PT0.7 | Consolidación documental y aceptación del entorno |

PT0-TRANS-05 ya acredita la validación de navegadores y la [custodia íntegra de los ZIP](work-packages/PT0/PT0-TRANS-05-CUSTODY-RECEIPT.md). El [expediente de aceptación](work-packages/PT0/PT0-TRANS-05-ACCEPTANCE-DOSSIER.md) reúne la reconciliación documental y registra la observación ARIA, cuya corrección Dirección ha aprobado como requisito obligatorio de PT1.1. El circuito autónomo no bloquea esta puerta. Dirección ha aceptado PT0 y decidirá por separado autorizar los primeros paquetes de F1, F3 o F4.

### Actuaciones finales de preparación

| Actuación | Entregable y condición de cierre |
|---|---|
| PT0-TRANS-06 | Paquete integral Work, WBS, dependencias, Excel/CSV, cronograma, concurrencia y evaluación de viabilidad; modelo consolidado y decisión de adopción |
| PT0-TRANS-07 | Mirror, bundle, inventario, manifiesto, custodia y restauración verificada de LB0; CERRADO por Dirección (2026-12-11) |

Ambas actuaciones están aprobadas por Dirección y preceden a la aceptación formal de PT0. No alteran los 46 paquetes canónicos. Véanse §§7.1 y 8.1 del [Plan Maestro](TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md).

## 3. F1 · Web principal (SP1)

### DEC-WEB-ID-002 · Identidad corporativa · 2026-12-12

**PT1.1-COR-001 · N1 aceptado y cerrado en 3d01e076 por Dirección.** Partir del candidato aceptado en DEC-WEB-ACC-001 y sustituir el wordmark por [L1 refinado](../identity/TGCV-ID-002/v0.1/assets/monograma-color.svg) en la cabecera compartida, con el descriptor de [Home](../TGCV_WEB_HOME_EXPERIENCE_v0.1.md). Limitar el alcance a identidad, cabecera, iconos y configuración Starlight pertinente. Retirar referencias al favicon de Astro y comprobar SVG preferente, ICO alternativo y Apple Touch PNG opaco de 180 px.

Para la futura recepción, aportar evidencia de rutas ES/EN, pestañas, escritorio y móvil, dispositivo Apple, ambos temas, contraste, teclado, foco, nombre accesible, ausencia de desbordamientos y regresiones. Revisar la pérdida de detalle a 16 px. La maqueta es solo referencia. Se conservan la ficha v0.3 y su huella. No se autoriza integración, publicación ni ejecución de Actions.


| Paquete | Alcance |
|---|---|
| PT1.1 | Infraestructura compartida: layout general, cabecera, identidad, navegación, footer, enlaces legales, componentes editoriales, sistema de diseño, tipografía, rutas bilingües, conexión Starlight, metadatos y accesibilidad. Extraer elementos comunes de Home sin alterar su apariencia aprobada. |
| PT1.2 | Explora: comprender propuesta, propósito y conceptos TGCV; priorizar comprensión conceptual y descubrimiento. |
| PT1.3 | Investiga: formulación, preguntas científicas, métodos y evidencia; conexión con investigación detallada y expedientes. |
| PT1.4 | Aprende: fundamentos, cursos y guías, lecturas; entrada al libro Transformational Value y futura sección editorial; conexión principal con Starlight. |
| PT1.5 | Experimenta: presentar experiencias interactivas y ámbitos de aplicación; preparar integración del Demostrador Integrado TGCV. |
| PT1.6 | Conecta: programa, gobernanza, participación, contribución y contacto; formulario pendiente de definición funcional. |
| PT1.7 | Verificar las seis páginas principales, navegación, coherencia visual, responsive, rendimiento, SEO y accesibilidad. |

### PT1.1 · Infraestructura compartida y Home bilingüe

| Actividad | Alcance y entregable |
|---|---|
| PT1.1.1 | Infraestructura compartida completa del paquete padre; rutas y gestión de idioma, selector ES/EN funcional entre páginas equivalentes disponibles, navegación, cabecera, footer, metadatos y componentes reutilizables. |
| PT1.1.2 | Home EN implementada con los mismos componentes, estilos, ilustraciones e iconos que Home ES; parametrizar textos y destinos por idioma, reconciliar copy inglés con decisiones vigentes de Home Experience y obtener aceptación editorial. |
| PT1.1.3 | Validación integral Cloud-first de Home ES/EN: escritorio, tableta, móvil, accesibilidad, navegación, cambio de idioma, metadatos, compilación y ausencia de regresiones en Home ES. Registrar destinos futuros pendientes sin simular funcionalidad ni anticipar SP4. |

La corrección de la observación axe `aria-prohibited-attr` (incomplete/serious) del selector de idioma es obligatoria en PT1.1. Se revisará la semántica, corregirá y revalidará en los tres motores y tamaños antes de aceptar el paquete.

PT1.1 se acepta antes de iniciar PT1.2. Después se desarrollan y revisan las parejas de páginas ES/EN de forma sucesiva. La Home ES aprobada no se rediseña; los componentes y estilos compartidos se reutilizan.

## 4. F2 · Contenidos y aprendizaje (SP2)

| Paquete | Alcance |
|---|---|
| PT2.1 | Arquitectura, identidad y navegación Starlight |
| PT2.2 | Fundamentos: pensamiento sistémico, ingeniería de sistemas, inteligencia transformacional y construcción de valor; referencia principal por concepto, sin duplicar definiciones. |
| PT2.3 | Investigación: visión y posicionamiento, concepto y Core, evidencias y preguntas abiertas, impacto y transferencia, mapa de oportunidades, guía de investigación y evidencias. |
| PT2.4 | Libro Transformational Value: partes I Comprendiendo las transformaciones, II Diseñando el valor, III Evolucionando el valor, anexos, glosario y referencias; base inicial: Parte I completa aprobada (capítulos 1–6 ES/EN, síntesis, glosario e ilustraciones); preservar contenido aprobado, adaptar navegación, referencias cruzadas, diagramas y legibilidad; aplicar SP2-IE. |
| PT2.5 | Guía de contribución |
| PT2.6 | Información legal, privacidad, licencias de investigación abierta y software; enlazar desde footer y obtener aprobación de condiciones antes de publicación. |
| PT2.7 | Guía del demostrador: estructura anticipable; cierre dependiente de implementación y aceptación SP4 |
| PT2.8 | Revisión editorial y técnica integrada |

| Identificador | Paquete | Objetivo |
|---|---|---|
| SP2-IE.1 | Contrato de integración editorial | Definir el contrato de integración editorial |
| SP2-IE.2 | Mecanismo reproducible de sincronización | Construir el mecanismo de sincronización |
| SP2-IE.3 | Integración de capítulos y recursos aprobados | Integrar los capítulos y recursos ya aprobados |
| SP2-IE.4 | Validación de fidelidad editorial y visual | Validar la fidelidad editorial y visual |
| SP2-IE.5 | Procedimiento permanente de actualización | Establecer el procedimiento de actualización continua |

SP2-IE.5 establece una capacidad permanente, no una tarea que termine con la primera versión de la web.

La fuente del libro es la rama editorial. **La base de partida es la Parte I completa, capítulos 1–6 ES/EN**, con síntesis, ilustraciones y glosario. La PoC Starlight solo sirve para estudiar mecanismos técnicos; INIT-001 acredita por inspección del preparador capítulos 1–3 ES/EN, pendiente de contraste de la referencia histórica al cuarto capítulo.

La sincronización será unidireccional: se selecciona una revisión editorial aprobada, se recuperan los recursos, se integra su presentación y se valida que el significado no cambió. Las correcciones del manuscrito se realizan en el proyecto editorial, no en la web. SP2-IE.5 mantiene esta capacidad después del primer despliegue.

## 5. F3 · Evidencias científicas (SP3)

| Paquete | Alcance |
|---|---|
| PT3.1 | Inventario documental EV-01 v0.1 · cerrado con reservas según [DEC-WEB-PT3.1-001](work-packages/EXEC-002/DEC-WEB-PT3.1-001.md) |
| PT3.2 | PT3.2 queda integrado y cerrado con reservas documentales según [DEC-WEB-PT3.2-001](work-packages/EXEC-002/DEC-WEB-PT3.2-001.md). |
| PT3.3 | [Plantilla pública ES/EN y contrato ST/EV](work-packages/EXEC-002/PT3.3.md) para Aprende, Investiga y Experimenta · integrado y cerrado con reservas documentales según [DEC-WEB-PT3.3-001](work-packages/EXEC-002/DEC-WEB-PT3.3-001.md) |
| PT3.4 | Inventario y verificación material de originales · [PT3.4 v0.1](work-packages/EXEC-002/PT3.4.md) pendiente de aceptación. [DEC-WEB-PT3.4-RS-001](work-packages/EXEC-002/DEC-WEB-PT3.4-RS-001.md) · [PT3.4-CORR-001 v0.1](work-packages/EXEC-002/PT3.4-CORR-001.md) con primera fase documental revisada según [DEC-WEB-PT3.4-CORR-RC-001](work-packages/EXEC-002/DEC-WEB-PT3.4-CORR-RC-001.md) y segunda fase sin autorización |
| PT3.5 | Elaboración de fichas ES/EN, síntesis editorial diferenciada del original y manifiesto de publicación |
| PT3.6 | Integración en Starlight, referencias del mismo idioma y rutas reutilizables |
| PT3.7 | Revisión de coherencia científica y trazabilidad |

Cada expediente debe explicar pregunta, método, resultados, interpretación, límites y procedencia. La matriz vigente determina el alcance de las afirmaciones. Los artefactos originales se publican solo cuando existen permisos y destino adecuados; en los demás casos se informa de la limitación sin inventar enlaces.

SP2 y SP3 comparten identificadores estables y fichas ES/EN. La distribución organizativa es selectiva y no reproduce íntegramente los repositorios de investigación.

## 6. F4 · Experiencias interactivas (SP4)

### Etapa 1 · Playground y Demostrador Integrado

Los paquetes existentes de estas dos experiencias pueden comenzar en paralelo con F1 y F3 tras F0 y su autorización. No se renumeran paquetes.

| Paquete | Alcance |
|---|---|
| PT4.1 | Auditoría del experimento de referencia |
| PT4.2 | Diseño funcional del Playground: comparación antes/después, intervención guiada sobre condición del sistema, observación de transformaciones accesibles; evaluar escenarios precalculados, resultados reproducibles o modelo ligero fiel antes de elegir implementación. No presentar esquemas como resultados reales. |
| PT4.3 | Implementación e integración en Home |
| PT4.4 | Auditoría de TGCV Full Chain |
| PT4.5 | Auditoría de fuentes metodológicas VALUE y diseño de capacidades de interacción; no existe código Value Explorer |
| PT4.6 | Arquitectura conjunta del demostrador único: motor Full Chain, recorrido VALUE, estado compartido y trazabilidad |
| PT4.7 | Adaptación y pruebas del motor Full Chain y componentes de interacción |
| PT4.8 | Diseño de la experiencia guiada completa |
| PT4.9 | Implementación de la interfaz interactiva |
| PT4.10 | Integración en Experimenta |
| PT4.11 | Guía de uso y aceptación funcional del Demostrador Integrado TGCV |

El Playground ofrece una introducción al cambio de posibilidades accesibles; el Demostrador Integrado reúne el motor Full Chain y el recorrido VALUE en una interfaz única. El Value Explorer no tiene implementación anterior, por lo que su funcionalidad deberá diseñarse dentro de ese demostrador.

PT4.3-AUTO es la actividad interna aprobada de implementación autónoma; PT4.3 conserva el montaje y aceptación. PT2.7-PREP anticipa la preparación de la guía; PT2.7 conserva su cierre tras PT4.11. SP2-IE.5 converge en PT2.8 sin bloquear la aceptación inicial de Parte I. No cambia el catálogo canónico. Véase [Decisión de Dirección PT0-TRANS-06](work-packages/PT0/PT0-TRANS-06-DIRECTION-DECISION.md).

### Etapa 2 · Exploradores conceptuales

La implementación comienza tras aceptar la integración de la Parte I completa en Starlight (F2), con diseño y paquete autorizados. Los exploradores didácticos se vinculan al libro. El siguiente desglose es una propuesta de planificación y requiere aprobar las especificaciones y el diseño de cada experiencia.

| Desglose provisional | Resultado |
|---|---|
| SP4-LR.1 | Catálogo, fuentes, estado editorial y activos recuperados |
| SP4-LR.2 | Diseño funcional y didáctico aprobado |
| SP4-LR.3 | Implementación Astro/Starlight autorizada |
| SP4-LR.4 | Pruebas, aceptación e integración |

Las pruebas, dependencias y reglas de sincronización están descritas en el [contrato de exploradores](technical/TGCV_WEB_LEARNING_EXPLORERS_CONTRACT.md). No es necesario terminar el demostrador para implementar exploradores cuyas fuentes y dependencias propias estén resueltas.

## 7. F5 · Aceptación integrada

| Paquete | Alcance |
|---|---|
| PT5.1 | Validación integrada de la candidata, manifiesto, enlaces, paridad ES/EN e independencia organizativa conforme a §2.1 del Plan Maestro; infraestructura pendiente bloquea publicación, no desarrollo previo; sin autorización implícita de publicación |

F5 verifica el conjunto de la candidata: recorridos, correspondencia ES/EN, rendimiento, SEO, accesibilidad, coherencia científica y editorial, seguridad, enlaces y manifiesto de distribución. Su aceptación no autoriza publicar.

## 8. Planificación concurrente y dependencias

La planificación es concurrente: las fases identifican ámbitos de trabajo y aceptación, no intervalos consecutivos. Tras aceptar F0 y autorizar cada paquete, F1, F3 y la primera etapa de F4 pueden avanzar en paralelo. F2 comienza cuando dispone de la infraestructura Starlight necesaria, sin esperar al cierre de F1.

F4 se organiza en dos etapas. La primera prioriza Playground TGCV y Demostrador Integrado TGCV desde el comienzo, con auditoría, diseño, lógica y pruebas independientes de la interfaz. Su integración utiliza los componentes comunes conforme estén disponibles. La segunda incorpora los exploradores conceptuales después de aceptar la integración de la Parte I (capítulos 1–6 ES/EN) en Starlight, sin esperar al cierre de la primera etapa.

La estructura de Home puede aceptarse por su alcance sin presentar el Playground pendiente como funcional; su integración y aceptación funcional se completan después. PT2.7 puede preparar la guía del demostrador, pero su cierre depende del demostrador aceptado. F5 converge cuando todos los entregables exigidos están integrados y aceptados.

![Dependencias de desarrollo](figures/dependencias-desarrollo.svg)

Los diagramas expresan orden relativo y dependencias, no fechas ni duraciones comprometidas.

## 9. Contrato de cada paquete

Aplicar el [contrato operativo Work–Codex](technical/TGCV_WEB_WORK_CODEX_CONTRACT.md) y el [Work Workflow](TGCV_WEB_WORK_WORKFLOW.md). La ficha de planificación no sustituye la autorización. Registrar versión, huella, sesión, intento, custodio, interfaces y aceptación de predecesores.

La ficha operativa incluirá objetivo, alcance y exclusiones; fuentes y revisión Git; dependencias; entregables; validación; aceptación; consolidación y autorizaciones. No se ejecutan pruebas, escrituras o despliegues que no estén comprendidos en el permiso aplicable.

Al cerrar, se comparan resultados con la ficha, se documentan carencias, se conserva la evidencia necesaria y se verifican los cambios remotos. El [procedimiento](TGCV_WEB_CODEX_WORKFLOW.md), la [línea base](TGCV_WEB_TECHNICAL_BASELINE.md) y los [criterios de aceptación](TGCV_WEB_ACCEPTANCE_CRITERIA.md) desarrollan estas reglas.

El seguimiento del estado actual reside en [Development Progress](TGCV_WEB_DEVELOPMENT_PROGRESS.md). Las actuaciones preparatorias y autorizaciones anteriores se conservan en el [Expediente histórico fijado](https://github.com/jcarmonabastida-pixel/TGCV/tree/7f95a7258652a67a48e35283284f59938e04cdfd/06_WEB/development).

### Cierre PT0-TRANS-07 · 2026-12-11

Dirección acepta y cierra PT0-TRANS-07. LB0 queda custodiada en TGCV-Evidence (commit `3a3286281a489acf4e7f3371562bc1b353ae3cf3`) y descargada localmente por Dirección. Restauración desde custodia PASS reportado por Codex; recepción independiente confirma cuatro archivos y tamaños. [Acta de cierre PT0-TRANS-07](work-packages/PT0/PT0-TRANS-07-ACTA-DE-CIERRE.md). PT0-TRANS-06 está cerrado; PT0 y F0 están cerrados por aceptación global expresa.

### Aceptación global · 2026-12-11

PT0 y F0: CERRADOS por Dirección con reservas controladas. [Acta de cierre global](work-packages/PT0/PT0-FINAL-CLOSURE.md). No se autoriza todavía la implementación ni nuevos despachos.

### DEC-WEB-ACC-001 · 2026-12-12

PT1.1 aceptado; WEB-01 superada dentro del alcance evaluado. La ficha v0.3 y su huella se preservan. Integración técnica y comprobaciones del candidato integrado pendientes de autorización; no se inicia PT1.2 ni se habilita automáticamente ningún consumidor de WEB-01. Referencia funcional de F1 [d82330cd](https://github.com/jcarmonabastida-pixel/TGCV/commit/d82330cd8b396030c664c5fea8a5e271dba83463) con reservas de QA ordinaria según [DEC-WEB-PT1.1-002](TGCV_WEB_DEVELOPMENT_DECISION_REGISTER.md). PT1.2 requiere autorización específica. [Acta inicial](work-packages/EXEC-002/DEC-WEB-ACC-001.md). Sin modificación de main, publicación ni nuevos despachos de Actions.

### Seguimiento de cada paquete

Aplicar [DEC-WEB-TRACK-007](work-packages/TRACK-002/DEC-WEB-TRACK-007.md) con el ID canónico y el alcance exacto de cada actuación. Vincular intentos, correcciones y revisiones al paquete de origen. Actualizar por separado aceptación, cierre, integración, bloqueo y siguiente actuación sin ampliar la WBS ni habilitar sucesores.


### PT1.2 · DEC-WEB-PT1.2-001
Autorizado N3; aplicar [Experience v2.0](../TGCV_WEB_EXPLORE_EXPERIENCE_v2.0.md) y [Copy v2.0](../TGCV_WEB_EXPLORE_COPY_v2.0.md). Sin nuevo Playground; implementación pendiente. WBS y criterios de aceptación sin cambios.

## DEC-WEB-F3-CONC-001 · 2026-12-15

Dirección adopta [DEC-WEB-F3-CONC-001](work-packages/EXEC-002/DEC-WEB-F3-CONC-001.md): PT3.4 sigue abierto con todos los STOP y reservas; la preparación de PT3.5 puede avanzar sobre corte documental admisible sin esperar su cierre total. Catálogo y contraste ST/EV–Starlight, piloto ES/EN, producción selectiva, integración PT3.6 coordinada con PT2.2/PT2.3 y revisión PT3.7. Ejecución, integración y publicación requieren autorización separada. Sin cambios de WBS, estados reales, permisos ni criterios de aceptación.

## DEC-WEB-PT3.5-PREP-001 · 2026-12-15

Dirección aprueba [preparación documental PT3.5](work-packages/EXEC-002/DEC-WEB-PT3.5-PREP-001.md), dos tipos de ficha, CAT-01/02, REL-01, ST/EV v0.2 y [ficha de trabajo](work-packages/EXEC-002/PT3.5.md). NEXT2 piloto previsto. Producción e integración no autorizadas; PT3.4 y sus restricciones intactas. TRACK-007 pendiente de regeneración canónica.

## DEC-WEB-F3-PERM-001 · 2026-12-15
Dirección confirma facultades editoriales sobre producción propia TGCV, incluido NEXT2. Régimen común condicionado a titularidad y alcance acreditados; terceros y recursos restringidos excluidos de autorización automática. Registrar permiso nuevo por recurso y operación, sin alterar registros históricos PT3.4. Descarga y redistribución de originales específicas. Sin autorización de producción, integración ni publicación por esta decisión. TRACK-007 pendiente de regeneración canónica.

## Cierre formal PT1.5, PT2.4 y PT4.3 · 2026-12-18

Dirección autoriza el cierre formal de [PT1.5-CLOSE-001](work-packages/EXEC-002/PT1.5-CLOSE-001.md), [PT2.4-CLOSE-001](work-packages/EXEC-002/PT2.4-CLOSE-001.md) y [PT4.3-CLOSE-001](work-packages/EXEC-002/PT4.3-CLOSE-001.md) (2026-12-18), sobre [38d5dbdbe0b5](https://github.com/jcarmonabastida-pixel/TGCV/commit/38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5) y [run 50330858546](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50330858546). PT1.5 aceptación definitiva de Experimenta contenedora; PT2.4 aceptación y cierre de Parte I en previsualización aislada, sin promoción ni publicación, Partes II/III fuera del corte; PT4.3 aceptación y cierre con reservas A8, A9, A10 y A13 no acreditadas específicamente. Se preservan las puertas independientes de publicación y de futuros WP. No se modifica código ni se autoriza main. Los estados de aceptación pendientes en registros anteriores quedan superados únicamente en este alcance.

## DEC-WEB-CONTINUITY-001 · Secuencia restante aprobada (2026-12-18)

Dirección aprueba el [orden de ejecución](work-packages/EXEC-002/DEC-WEB-CONTINUITY-001.md): completar web principal (CTA, Conecta, contribución, corpus legal); reconciliar SP2-IE; experiencias interactivas (exploradores y demostrador, con dependencias y autorizaciones diferenciadas); guías, informes y aceptación integrada. La inspección del candidato acumulativo identifica CTAs ya diseñados, pendientes de activación en Explora, Investiga y Aprende, y copy histórico de Home. Propuesta precisa en la decisión, pendiente de conformidad; sin modificación técnica, de estados TRACK o de reservas. No autoriza promoción ni publicación.
