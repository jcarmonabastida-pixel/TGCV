# TGCV — Plan de trabajo y paquetes

## 1. Cómo leer el plan

La adopción permanente de Work queda condicionada a acreditar comunicación automática bidireccional con Codex Cloud y beneficio operativo neto. El relevo humano es contingencia inicial; si es exclusivamente manual, Dirección coordina Codex directamente y utiliza Work puntualmente. Si es parcial, Dirección decide según beneficio neto. El piloto no bloquea el desarrollo autorizado.

El Initial Prompt autorizado, de solo lectura, precede a PT1.1, PT3.1 y PT4.1. Work intenta despacho, seguimiento y recepción automática del diagnóstico; registra sesión, canal, acuse, tiempos y evidencia, sin simular capacidades ni usar TinyFish o API de pago. Si falla, completar por dirección directa. Dirección acepta el diagnóstico y autoriza persistencia; cada sesión sucesora verifica su preflight. Durante ejecución autorizada acreditar concurrencia efectiva y realimentación automática. Medir carga humana, esperas, duplicación y retrabajo evitado. No añadir fases preparatorias.

PT4.1 comienza por localización documental; la auditoría exige confirmar expediente, revisión y acceso. EXEC-001 y las tres fichas están pendientes de aceptación/autorización.

La adopción permanente de Work como oficina técnica queda condicionada a acreditar comunicación automática bidireccional con Codex Cloud y beneficio operativo neto. El relevo humano de D01–D06 es una contingencia inicial, no el modelo objetivo. Si la comunicación es exclusivamente manual, Dirección coordinará Codex directamente y utilizará Work puntualmente para planificación y análisis; si es parcial, decidirá según beneficio neto. El desarrollo autorizado no queda subordinado al piloto.

El Initial Prompt será el primer encargo real, de solo lectura y con autorización expresa, antes de PT1.1, PT3.1 y PT4.1. Intentar desde Work despacho, seguimiento y recepción automática del diagnóstico, con identidad de sesión y evidencia verificable; no simular capacidades ni usar TinyFish o API de pago. Si falla, comunicar el límite y completar el reconocimiento por dirección directa. Dirección acepta el diagnóstico y autoriza su persistencia; cada sesión sucesora verifica su propio preflight. Durante ejecución autorizada acreditar concurrencia efectiva, retorno y correcciones bidireccionales sin relevo manual. Medir horas humanas de coordinación, intervenciones, transferencias, esperas, duplicación, esfuerzo activo y retrabajo evitado; distinguir QA útil de administración. El 10–15 % de sobrecarga administrativa sobre esfuerzo activo total es referencia propuesta, no umbral validado ni aprobado. Dirección decide continuidad según evidencia.

PT4.1 comienza por localización documental; la auditoría exige confirmar expediente, revisión y acceso. Las tres fichas EXEC-001 son propuestas pendientes de autorización; no añadir paquetes preparatorios.

El proyecto se organiza en seis fases y cuatro subproyectos. Cada paquete produce un resultado verificable, pero su numeración no equivale a una autorización de ejecución. La ficha aprobada fija objetivos, fuentes, límites y criterios de cierre.

El desarrollo se realiza en Codex Cloud; la validación de navegadores se obtiene mediante GitHub Actions sobre candidatos autorizados. Los resultados se revisan de forma humana y, cuando hay fallos, se trasladan a Codex para corregir y volver a validar.

![Planificación general](figures/planificacion-general.svg)

Los 41 paquetes originales se complementan con cinco paquetes permanentes de integración editorial. Los desgloses de PT1.1 y los exploradores Learning no deben interpretarse como nuevos paquetes aprobados.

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

La fuente del libro es la rama editorial. **La base de partida es la Parte I completa, capítulos 1–6 ES/EN**, con síntesis, ilustraciones y glosario. La PoC Starlight de cuatro capítulos solo sirve para estudiar mecanismos técnicos.

La sincronización será unidireccional: se selecciona una revisión editorial aprobada, se recuperan los recursos, se integra su presentación y se valida que el significado no cambió. Las correcciones del manuscrito se realizan en el proyecto editorial, no en la web. SP2-IE.5 mantiene esta capacidad después del primer despliegue.

## 5. F3 · Evidencias científicas (SP3)

| Paquete | Alcance |
|---|---|
| PT3.1 | Inventario completo de la matriz de evidencias |
| PT3.2 | Localización y auditoría de expedientes |
| PT3.3 | Diseño de plantilla pública de evidencia por ID estable e idioma, compartida entre Aprende, Investiga y Experimenta |
| PT3.4 | Recopilación y verificación de artefactos |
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
