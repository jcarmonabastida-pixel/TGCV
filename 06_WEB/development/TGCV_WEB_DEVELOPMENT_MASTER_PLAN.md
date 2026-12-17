# TGCV — Plan maestro de desarrollo e integración web

Dirección y Codex coordinan el desarrollo en GitHub. Work apoya la planificación. Según [DEC-WEB-GOV-003](TGCV_WEB_DEVELOPMENT_DECISION_REGISTER.md), cada WP ordinario reúne mandato, ejecución autónoma y retorno para aceptación. El seguimiento distingue entregas funcionales, incidencias y gestión.

**Restricción de recursos de EXEC-001 y sucesores (15-12-2026):** la ampliación vinculante de [DEC-WEB-GOV-003](TGCV_WEB_DEVELOPMENT_DECISION_REGISTER.md#ampliación-vinculante-de-dec-web-gov-003--2026-12-15--aprobada-por-dirección) fija 0 créditos adicionales de Codex cada 30 días, indefinidamente hasta nueva decisión expresa. La cuota incluida es el único recurso Codex autorizado. Priorizar trabajo C0 en ChatGPT, agrupar encargos técnicos y QA, y adaptar concurrencia y calendario a disponibilidad de cuota. La restricción prevalece sobre fechas estimadas; no modifica WBS, dependencias, estados, autorizaciones ni criterios de aceptación. No se inventan consumos ni se recalculan fechas sin datos suficientes. La planificación detallada deberá reflejar esta restricción en su próxima actualización ordinaria, sin consumir Codex para formalizarla.

## 1. Propósito y visión de conjunto

La web TGCV conecta la comunicación pública del programa con sus fundamentos, los resultados de investigación, el libro TRANSFORMATIONAL VALUE y las experiencias interactivas. Debe permitir descubrir las ideas, estudiarlas con profundidad, examinar sus evidencias y experimentar con escenarios sin confundir una ilustración didáctica con un resultado científico.

Partimos de una Home ya implementada en Astro, cuyo diseño y contenido aprobados se conservan. Construiremos **una sola plataforma Astro**, con componentes, identidad y navegación compartidos; las páginas de descubrimiento se desarrollarán con Astro y los contenidos de consulta y aprendizaje se organizarán con Starlight.

Las cinco entradas principales son **Explora, Investiga, Aprende, Experimenta y Conecta**. La experiencia será bilingüe (ES/EN), responsive, accesible y mantenible.

![Visión de conjunto de los activos](figures/vision-activos-proyecto.svg)

| Área | Función y resultado |
|---|---|
| SP1 · Web principal | Home, navegación e introducciones a las cinco áreas |
| SP2 · Contenidos y aprendizaje | Fundamentos, investigación detallada, libro, guías y actualización editorial |
| SP3 · Evidencias científicas | Expedientes públicos trazables y enlaces a los originales autorizados |
| SP4 · Experiencias interactivas | Playground, Demostrador Integrado TGCV y exploradores de Learning |

El [mapa de fuentes](TGCV_WEB_AUTHORIZED_SOURCE_MAP.md) identifica la autoridad de cada contenido; el [inventario](TGCV_WEB_SOURCE_INVENTORY.md) distingue lo existente de lo pendiente.

## 2. Experiencia web y sistema de diseño

SP1 construye la estructura compartida y las páginas principales. La Home ES es la referencia de composición, identidad, tono y componentes. La versión inglesa utilizará esa misma arquitectura, con redacción natural y equivalencia conceptual, sin alterar la Home aprobada.

Las páginas Astro abren cada área y enlazan con contenidos detallados o experiencias funcionales. Starlight resuelve la lectura y consulta en profundidad; no es una segunda web ni una segunda fuente editorial.

El diseño debe conservar la identidad L1 de TGCV, IBM Plex Sans, la paleta aprobada, las convenciones de navegación y el orden de la Home. Los recorridos y controles deben funcionar mediante teclado y en pantallas de escritorio, tableta y móvil. No se mostrarán enlaces, formularios o demostraciones como funcionales cuando estén pendientes de implementación.

La secuencia de SP1 comienza por la infraestructura compartida y Home ES/EN (PT1.1); después incorpora, página a página, Explora, Investiga, Aprende, Experimenta y Conecta. La aceptación de cada pareja lingüística precede a la siguiente. La revisión global del subproyecto corresponde a PT1.7.

## 3. Contenidos y Learning

SP2 integra los fundamentos TGCV, la investigación en profundidad, las guías y el libro TRANSFORMATIONAL VALUE. La fuente editorial del libro conserva autonomía: la web presenta una **representación derivada de versiones aprobadas**, no un texto paralelo editable.

La base editorial disponible para integrar comprende la **Parte I completa (capítulos 1–6 ES/EN)**, su síntesis y reflexión, el glosario bilingüe y las ilustraciones correspondientes. Las Partes II y III tienen desarrollo editorial propio y se incorporarán conforme a su aprobación. La antigua prueba de concepto de Starlight es una referencia técnica de reutilización, no un límite del contenido disponible. INIT-001 localizó un preparador para capítulos 1–3 ES/EN; el cuarto capítulo de la referencia histórica queda pendiente de contraste.

![Integración editorial del libro](figures/integracion-editorial.svg)

El mecanismo de sincronización identificará las revisiones editoriales autorizadas, recuperará capítulos, ilustraciones y referencias, adaptará únicamente su representación técnica y comprobará la fidelidad ES/EN. Una modificación conceptual deberá aprobarse en la rama editorial antes de llegar a la web.

SP2 incluye cinco capacidades permanentes: contrato editorial, sincronización reproducible, integración de contenidos aprobados, validación de fidelidad y mantenimiento de actualizaciones (SP2-IE.1–IE.5). El libro conserva la redacción y aprobación; la web asume navegación, búsqueda, glosario, fórmulas, accesibilidad y representación responsive.

La guía del demostrador puede prepararse en estructura, pero no cerrarse antes de aceptar el demostrador. La información legal, licencias y privacidad exige aprobación específica antes de publicar.

## 4. Evidencias científicas y publicación selectiva

SP3 organiza las evidencias a partir de la matriz científica vigente. PT3.1 integrado y cerrado con reservas por [DEC-WEB-PT3.1-001](work-packages/EXEC-002/DEC-WEB-PT3.1-001.md). EV-01 v0.1 queda consolidado como inventario documental inicial. PT3.2 queda integrado y cerrado con reservas documentales según [DEC-WEB-PT3.2-001](work-packages/EXEC-002/DEC-WEB-PT3.2-001.md). PT3.3 v0.1 integrado y cerrado con reservas por [DEC-WEB-PT3.3-001](work-packages/EXEC-002/DEC-WEB-PT3.3-001.md). La aceptación cubre la plantilla y ejemplos ES/EN y el contrato conceptual [ST/EV v0.1](work-packages/PT3/pt3.3-contrato-st-ev.md). F3 sigue abierta. [PT3.4 v0.1](work-packages/EXEC-002/PT3.4.md) pendiente de aceptación. [DEC-WEB-PT3.4-RS-001](work-packages/EXEC-002/DEC-WEB-PT3.4-RS-001.md) · [PT3.4-CORR-001 v0.1](work-packages/EXEC-002/PT3.4-CORR-001.md) con primera fase documental revisada según [DEC-WEB-PT3.4-CORR-RC-001](work-packages/EXEC-002/DEC-WEB-PT3.4-CORR-RC-001.md) y segunda fase sin autorización. La verificación material de originales corresponde a PT3.4. Cada ficha explicará qué cuestión se investiga, qué método se ha utilizado, qué resultados se sostienen, cuáles son sus límites y dónde pueden verificarse los originales.

La evidencia científica, la demostración funcional de software y el ejemplo didáctico tienen alcances diferentes. Las fichas públicas distinguirán esas categorías sin presentar una simulación como validación empírica.

![Fuentes y evidencias](figures/fuentes-evidencias.svg)

La arquitectura de publicación es **selectiva**: los originales científicos y editoriales mantienen su autoridad, mientras que la web distribuye fichas ES/EN y copias públicas expresamente autorizadas. Una evidencia tendrá un identificador estable y una ficha por idioma, reutilizable desde Aprende, Investiga o Experimenta. La web no clonará íntegramente los repositorios de investigación.

Los destinos públicos organizativos —dominio, alojamiento y eventual titularidad institucional— están pendientes de definición y autorización. Esta dependencia afecta a la publicación, pero no impide continuar con desarrollo y pruebas privadas. La selección, procedencia, licencia, integridad y permisos de cada artefacto se registrarán en el [registro de evidencias](TGCV_WEB_EVIDENCE_ARTIFACT_REGISTER.md).

## 5. Experiencias interactivas

SP4 construye tres familias de recursos que comparten identidad y componentes, pero cumplen funciones distintas:

| Experiencia | Propósito | Base de partida |
|---|---|---|
| Playground de Home | Introducir el cambio en las transformaciones accesibles mediante una comparación guiada | Experimento sintético de referencia; implementación por definir |
| Demostrador Integrado TGCV | Explorar y recorrer una transformación con motor y razonamiento metodológico | TGCV Full Chain y fuentes canónicas VALUE |
| Exploradores de Learning | Investigar pequeños escenarios contrafactuales, económicos y distributivos vinculados al libro | Especificaciones didácticas; sin código implementado acreditado |

![Experiencias de SP4](figures/sp4-experiencias.svg)

### 5.1 Playground

La experiencia será breve, comprensible y fiel al modelo aprobado. Debe distinguir la modificación de una condición, los cambios en las posibilidades accesibles y la interpretación de resultados. La elección entre escenarios precalculados, un modelo ligero o cálculo reproducible se hará tras auditar el experimento de referencia. No se mostrarán cifras inventadas como resultados del motor.

### 5.2 Demostrador Integrado TGCV

Se desarrollará **un único demostrador**, no dos aplicaciones independientes. Full Chain proporciona la base computacional; VALUE aporta el recorrido metodológico, los criterios de valor, la evaluación de alternativas y el aprendizaje. La interfaz compartirá estado, transformaciones, decisiones y trazabilidad.

![Demostrador integrado](figures/demostrador-integrado.svg)

El orden de trabajo es auditar Full Chain y las fuentes de VALUE, diseñar sus interfaces y contratos, preservar equivalencia funcional al migrar a Astro, construir el recorrido guiado y validar el conjunto. **Value Explorer no tiene una implementación existente que auditar**: sus capacidades se diseñarán dentro del demostrador integrado. La equivalencia de métodos y cálculos no puede presumirse sin contrastar las fuentes canónicas.

### 5.3 Exploradores del libro

Learning contará con exploradores didácticos complementarios al texto. La especificación identificada comprende tres recursos del capítulo 6: contrafactual, posibilidades y valor, y distribución/mejora de Pareto. Se han definido sus objetivos, pero su implementación, aceptación funcional y publicación no están acreditadas.

SP2 gobierna textos, objetivos y fidelidad conceptual; SP4 implementa controles, lógica, visualización e integración. La arquitectura separa cuatro capas —editorial, lógica, presentación e integración— y utiliza una sola lógica de cálculo para ES/EN. La experiencia debe incluir instrucciones, escenario inicial, controles accesibles, resultados interpretables, límites y restablecimiento.

Los casos funcionales e invariantes detallados, los requisitos de responsive, teclado y axe-core, la matriz de dependencias SP2/SP4 y las carencias del catálogo se conservan en el [contrato técnico de exploradores](technical/TGCV_WEB_LEARNING_EXPLORERS_CONTRACT.md). Los identificadores SP4-LR.1–LR.4 son un desglose propuesto, todavía no un aumento del catálogo aprobado de paquetes.

## 6. Modelo de ingeniería y validación

El desarrollo es **Cloud-first con realimentación humana**. Codex Cloud analiza, implementa, ejecuta comprobaciones técnicas, redacta pruebas, diagnostica y corrige. GitHub conserva código, fuentes y decisiones. GitHub Actions permite ejecutar las pruebas de navegador sobre candidatos autorizados. Una persona revisa los informes, solicita correcciones y comprueba la revalidación.

```mermaid
flowchart TD
 D[Dirección: alcance y autorización] --> C[Codex Cloud: ingeniería y pruebas técnicas]
 C --> G[GitHub: candidato identificado por SHA]
 G --> A[Actions: E2E, responsive y accesibilidad]
 A --> R[Revisión humana: informes y evidencias]
 R -->|fallos| C
 R -->|criterios satisfechos| V[Aceptación y consolidación]
```

El ensayo de Codex Cloud acreditó instalación y validación técnica, pero no navegación efectiva en ninguno de los tres motores Playwright bajo las protecciones requeridas. Chrome gestionado permitió comprobar un fixture funcional y accesible, pero no sustituye las pruebas integradas de Playwright. Por eso las pruebas de navegador se mantienen en Actions. El [contrato técnico](technical/TGCV_WEB_BROWSER_VALIDATION_CONTRACT.md) delimita suites, aislamiento, ejecución, informes y límites.

El circuito de corrección autónoma es un activo experimental **congelado**. No forma parte de la arquitectura operativa ni es una condición para Fase 1. R03 sigue abierto y las ejecuciones C01–C04 no están autorizadas. Sus evidencias permanecen recuperables en el registro histórico.

## 7. Desarrollo por fases y dependencias

![Planificación general](figures/planificacion-general.svg)

| Fase | Entregable principal | Dependencia |
|---|---|---|
| F0 · Preparación | Entorno, fuentes, instrucciones y validación operativa | Aceptación formal de PT0 |
| F1 · SP1 | Home bilingüe y páginas principales | F0 y autorización del paquete |
| F2 · SP2 | Starlight, libro, guías y sincronización editorial | Infraestructura y contenidos aprobados |
| F3 · SP3 | Evidencias y expedientes públicos seleccionables | Matriz vigente y permisos |
| F4 · SP4, etapa 1 | Playground y Demostrador Integrado | F0 aceptada; fuentes y paquetes autorizados |
| F4 · SP4, etapa 2 | Exploradores conceptuales | Parte I integrada y aceptada en Starlight; paquete autorizado |
| F5 · Integración | Candidata verificada para eventual publicación | Subproyectos aceptados |

La planificación es concurrente: las fases identifican ámbitos de trabajo y aceptación, no intervalos consecutivos. Tras aceptar F0 y autorizar cada paquete, F1, F3 y la primera etapa de F4 pueden avanzar en paralelo. F2 comienza cuando dispone de la infraestructura Starlight necesaria, sin esperar al cierre de F1.

F4 se organiza en dos etapas. La primera prioriza Playground TGCV y Demostrador Integrado TGCV desde el comienzo, con auditoría, diseño, lógica y pruebas independientes de la interfaz. Su integración utiliza los componentes comunes conforme estén disponibles. La segunda incorpora los exploradores conceptuales después de aceptar la integración de la Parte I (capítulos 1–6 ES/EN) en Starlight, sin esperar al cierre de la primera etapa.

La estructura de Home puede aceptarse por su alcance sin presentar el Playground pendiente como funcional; su integración y aceptación funcional se completan después. PT2.7 puede preparar la guía del demostrador, pero su cierre depende del demostrador aceptado. F5 converge cuando todos los entregables exigidos están integrados y aceptados.

![Dependencias de desarrollo](figures/dependencias-desarrollo.svg)

Los diagramas expresan orden relativo y dependencias, no fechas ni duraciones comprometidas.

La planificación mantiene **41 paquetes originales y cinco paquetes de integración editorial**, un total de 46 identificadores de primer nivel. El [catálogo de paquetes](TGCV_WEB_WORK_PACKAGES.md) desarrolla alcance y puertas de aceptación; los subdesgloses internos no modifican por sí mismos ese total.

### 7.1. Gestión integrada del proyecto con Work y Codex

Dirección coordina directamente a Codex Cloud y utiliza ChatGPT Work como instrumento auxiliar de organización, planificación, seguimiento y control. GitHub es la fuente de verdad. No se realizará una PoC, piloto ni integración programática Work–Codex; una futura capacidad nativa documentada podrá reconsiderarse mediante decisión expresa. Codex ejecuta paquetes completos con autonomía técnica dentro de su autorización; Dirección decide alcance, arquitectura relevante, riesgos, permisos y aceptación. Evitar microgestión, controles duplicados y esperas innecesarias; consolidar retornos por hitos y detener solo líneas afectadas.

![Modelo integrado Work y Codex](figures/gestion-work-codex.svg)

El alcance incluye F1 (web principal), F2 (contenidos y aprendizaje en Starlight), F3 (evidencias), F4 (experiencias en dos etapas) y F5 (integración y aceptación). F2 comienza cuando dispone de infraestructura común, sin esperar al cierre de F1; los exploradores de F4 etapa 2 esperan la Parte I integrada y aceptada.

| Entregable de planificación | Contenido |
|---|---|
| Análisis y alcance | Objetivos, activos, exclusiones, restricciones y resultados |
| WBS | 46 paquetes canónicos, desgloses PT1.1 y SP4-LR diferenciados, actuaciones preparatorias e hitos |
| Matriz de dependencias | Predecesores, sucesores, interfaces, condiciones de integración y aceptación |
| Responsabilidades y concurrencia | Dirección, Work, Codex, Actions; ramas, propietarios de archivos y entregables |
| Estimaciones | Esfuerzo humano, tiempo de agente, duración de calendario, incertidumbre y costes separados |
| Cronograma | Gantt, fechas tempranas/tardías, holguras y ruta crítica |
| Seguimiento | Avance real, riesgos, bloqueos, desviaciones, cambios y replanificación |
| Protocolo Work–Codex | Encargo, autorización, ejecución, recepción, validación y aceptación |
| Control de gestión | Avance, desviaciones, capacidad y carga administrativa proporcional |

![Cronograma conceptual concurrente](figures/cronograma-work.svg)

El cronograma inicial expresa dependencias, no fechas comprometidas. Se estimarán esfuerzos por actividad ejecutable sin sumar dos veces los paquetes padre y sus hijos. Las relaciones se modelarán por entregable y no solo por fase; las dependencias propuestas se distinguirán de las aprobadas. Se calculará la ruta crítica mediante una red acíclica, con calendario y capacidad explícitos; las restricciones de recursos pueden cambiarla. Se actualizarán estimaciones con tiempos reales y se conservará el histórico de revisiones.

#### Libro Excel de gestión

| Hoja | Función |
|---|---|
| Dashboard | Avance, hitos, bloqueos y desviaciones por subproyecto |
| WBS | ID, padre, alcance, entregable, responsable, estado, fuente y aceptación |
| Dependencias | ID predecesor/sucesor, tipo, desfase, condición y estado |
| Estimaciones | Horas humanas, agente, duración, rangos, real y restante |
| Cronograma | Gantt calculado y calendario |
| Ruta crítica | Inicio/fin temprano y tardío, holgura y camino crítico |
| Recursos y costes | Capacidad, tarifas editables, consumo y sumas por subproyecto |
| Ramas y concurrencia | SHA base, rama, archivos reservados, interfaces y responsable |
| Riesgos | Probabilidad, impacto, mitigación y seguimiento |
| Aceptación | Entregables, pruebas, evidencias y aprobaciones |
| Histórico | Cambios de alcance, estimaciones y decisiones |

El libro será exportable a XLSX y las matrices a CSV. Las fórmulas agregarán horas y costes sin duplicidades y señalarán dependencias críticas; los valores desconocidos no se sustituirán por cero. La planificación no otorga permisos de ejecución.

Cada encargo de Codex delimitará SHA base, rama, archivos y entregables exclusivos, interfaces compartidas, pruebas, condiciones de integración, autorización y coste. Se evitarán escrituras simultáneas sobre el mismo activo; los cambios comunes se asignarán a un responsable y se integrarán antes de consumirlos. Las tareas independientes podrán ejecutarse concurrentemente; las automatizaciones se usarán solo cuando estén acreditadas y autorizadas. Dirección supervisará dependencias críticas y cuellos de botella.

PT0-TRANS-06 acreditó instrumentos de planificación y simulación local. Sus resultados se conservan como antecedentes; la integración automática no forma parte del modelo vigente.

#### Distribución de responsabilidades

| Función | Dirección | Work | Codex |
|---|---|---|---|
| Estrategia, alcance y aceptación | Decide | Apoya | Asesora |
| Organización, WBS y cronograma | Dirige y aprueba | Elabora y actualiza | Estima |
| Dependencias y encargos | Coordina y autoriza | Analiza y prepara | Ejecuta |
| Ingeniería y correcciones | Supervisa | — | Responsable |
| Seguimiento y control | Dirige | Facilita | Reporta |

GitHub Actions realiza la validación hospedada autorizada; la revisión humana interpreta sus resultados.

#### Ciclo operativo y control de concurrencia

Dirección prepara y autoriza el encargo, con apoyo de Work cuando resulte útil, y lo entrega directamente a Codex. Codex comprueba admisión, ejecuta y devuelve candidato y evidencias. QA valida cuando está autorizado; Dirección acepta y actualiza la planificación, con apoyo auxiliar de Work. El responsable autorizado consolida y verifica el commit remoto.

![Ciclo operativo Work–Codex](figures/ciclo-operativo-work-codex.svg)

Cada encargo tiene archivos exclusivos, custodio e interfaces versionadas. Un cambio de base o interfaz bloquea solo consumidores afectados. Configuración, lockfile, layouts, estilos, rutas y suites comunes se coordinan por custodio. El acuse no equivale a aceptación. Los sucesores se liberan únicamente con las aceptaciones exigidas.

El [Work Workflow](TGCV_WEB_WORK_WORKFLOW.md) desarrolla planificación y seguimiento; Codex Workflow desarrolla ingeniería. Ambos aplican el [contrato operativo Work–Codex](technical/TGCV_WEB_WORK_CODEX_CONTRACT.md), única especificación de los contratos de encargo y retorno. El Excel y CSV son instrumentos versionados, no autorizaciones. Cambios de topología exigen comprobar aciclicidad y regenerar nivelación; registrar previsión anterior, motivo y decisión.

El escenario de tres líneas supone 6 h humanas y 12 h activas de agente al día; dos líneas, 4 y 8. Son hipótesis, no disponibilidad acreditada. CPM 41 días; nivelación 151/80/57 días con Learning provisional y 135/72/52 sin él. La nivelación es heurística, sin festivos ni esperas de aprobación calibradas. Tarifas desconocidas no son cero.

La planificación de referencia adopta tres líneas concurrentes, dos como alternativa. La estimación histórica PT0 incluye Learning provisional (57 días nivelados, CPM 41). EXEC-001 v0.2, adoptado provisionalmente por DEC-WEB-EXEC-002, conserva 51 días nivelados y CPM 35, pendientes de calibración. [Acta de aceptación INIT-001](work-packages/TGCV-WEB-INIT-001-ACTA-DE-ACEPTACION.md). Véase [Decisión de Dirección PT0-TRANS-06](work-packages/PT0/PT0-TRANS-06-DIRECTION-DECISION.md).

## 8. Gobernanza, seguridad y continuidad

Cada trabajo comienza con una ficha que fija objetivo, fuentes, referencia Git, alcance, exclusiones, entregables, pruebas y aceptación. El inicio de un paquete no autoriza por sí solo escrituras remotas, cambios en main, despliegues ni gastos.

El repositorio TGCV es público. Por ello, se comprueba la clasificación del material antes de escribir en él; las evidencias restringidas y los intercambios temporales utilizan sus destinos privados autorizados. Las operaciones de Git deben preservar los cambios ajenos, utilizar ramas delimitadas y verificar el estado remoto al terminar.

Las consultas administrativas de webhooks y Apps pueden estar limitadas por permisos de lectura. En ese caso se aplica el [protocolo específico de continuidad](technical/TGCV_WEB_GIT_CONTINUITY_PROTOCOL.md), que distingue falta de visibilidad de fallos sustantivos y exige comprobaciones antes y después de cada escritura autorizada. Esa excepción no reduce el aislamiento ni concede permisos nuevos.

Las instrucciones ejecutables se distribuyen entre [AGENTS.md raíz](../../AGENTS.md), [web/AGENTS.md](../../web/AGENTS.md), [Codex Workflow](TGCV_WEB_CODEX_WORKFLOW.md) y el paquete autorizado. El [Initial Prompt](TGCV_WEB_CODEX_INITIAL_PROMPT.md) se limita al diagnóstico inicial de solo lectura y solo se utiliza después de aceptar PT0 y autorizar expresamente el diagnóstico, antes de PT1.1, PT3.1 y PT4.1.

### 8.1. Backup completo y línea base LB0

Antes de iniciar la implementación concurrente se conservará una línea base recuperable del repositorio TGCV. PT0-TRANS-07 está cerrado por Dirección tras consolidar PT0-TRANS-06. [Acta de cierre PT0-TRANS-07](work-packages/PT0/PT0-TRANS-07-ACTA-DE-CIERRE.md).

![Backup y restauración de LB0](figures/backup-linea-base.svg)

| Alcance | Tratamiento |
|---|---|
| Main, todas las ramas, tags y objetos Git alcanzables | Clonación mirror completa, inventario de referencias y SHA |
| Backup portable | Git bundle y mirror comprimido, manifiesto SHA-256 |
| Git LFS | Inventariar y recuperar objetos si existen; verificar disponibilidad |
| Submódulos | Inventariar y respaldar repositorios necesarios si existen y están autorizados |
| Releases y adjuntos, issues y pull requests | Exportación complementaria según acceso |
| Configuración, protecciones y permisos | Inventario complementario; declarar consultas inaccesibles |
| Secretos y credenciales | Excluidos; no conservar tokens ni credenciales en archivos o configuración |
| Evidencias privadas | Referencias a custodia independiente; no copiar sin autorización específica |

Codex realizará una clonación mirror sin modificar el origen, contrastará las referencias remotas antes y después y registrará cualquier cambio concurrente. Se comprobarán integridad Git, hashes, inventario de ramas y etiquetas y restauración en un destino aislado. La prueba de restauración deberá reproducir todas las referencias respaldadas y permitir recuperar los commits y archivos. Los metadatos de GitHub no forman parte del bundle: sus exportaciones y carencias se registrarán por separado.

El destino permanente, acceso, retención y transferencia del backup se fijarán antes del depósito; no se publicará el archivo ni se asumirá permiso para copiar repositorios privados. LB0 se identificará mediante manifiesto, fecha, referencias exactas y resultado de restauración. El cierre exige custodia verificable y recuperabilidad, no solo creación de un ZIP. No se modificarán ramas de origen, main ni configuraciones administrativas, ni se despacharán workflows para esta actuación.

### 8.2. Cuadro de mando de Dirección

El cuadro permite consultar qué se ha decidido para cada paquete, qué queda pendiente y qué revisión respalda los indicadores. GitHub conserva las decisiones. Dirección autoriza y acepta, Codex prepara los cambios autorizados y Work apoya el seguimiento. El visor es de solo lectura.

[TRACK-001 y TRACK-002](work-packages/TRACK-002/DEC-WEB-TRACK-006.md) están aceptados y operativos. El [protocolo permanente](work-packages/TRACK-002/DEC-WEB-TRACK-007.md) integra el seguimiento en cada actuación administrativa que afecte a un paquete.

```mermaid
flowchart TD
    A["Actas y decisiones de Dirección en GitHub"] -->|Lote por paquete y SHA de respaldo| B["track.py · validar y aplicar"]
    B --> H["WP-HISTORY.csv · historial acumulativo"]
    H -->|Reconstruir el estado por paquete| C["WP-STATUS.csv · 46 paquetes"]
    H --> X["Excel TRACK-001 · indicadores e histórico"]
    H --> J["TRACK-VIEW.json · datos filtrados y huellas"]
    C --> J
    X --> J
    G["API de GitHub · revisión de la ruta en la rama del plan"] -->|SHA exacto| V["Visor TRACK-002 · solo lectura"]
    J -->|Validar antes de mostrar| V
    X -->|Descarga del mismo SHA con huella verificada| V
    V --> D["Dirección · consulta y revisión"]
    D -->|Nueva decisión documentada| A
```

#### Registro y comprobación

Quien tramita la actuación contrasta el hecho y su SHA, aplica el lote y verifica juntos los cuatro productos según el [manual de seguimiento](tracking/README.md). La comprobación remota y la del visor forman parte del retorno. Si falla la conciliación, se comunica la incidencia y se conserva la decisión. La actualización automática comienza cuando el cambio queda registrado en el JSON. El visor no interpreta por sí mismo las actas.

#### Consulta y difusión

El [visor público](https://jcarmonabastida-pixel.github.io/TGCV-Tracking/) ofrece Dashboard, Seguimiento WP e Histórico. Sus nueve indicadores y dos gráficos resumen 46 paquetes, excluidas cinco subtareas. La aceptación se calcula por recuento. El cierre, la integración y las reservas se consultan por separado.

Con la pestaña visible se consulta GitHub cada 180 segundos. La consulta se suspende en segundo plano y respeta las pausas de cuota y error. El objetivo habitual es inferior a cuatro minutos. Ante fallos se conserva la última revisión válida disponible. Al cambiar la revisión, el visor valida el JSON y mantiene el contexto compatible. La descarga verifica la huella SHA-256 del Excel del mismo corte.

El visor está alojado por separado en TGCV-Tracking mediante GitHub Pages. Los datos se actualizan sin redesplegar. Según [DEC-WEB-TRACK-005](work-packages/TRACK-002/DEC-WEB-TRACK-005.md), el maestro original queda en custodia privada. El derivado público y los CSV usan referencias públicas y el visor consume los campos aprobados. Se revisa el texto libre antes de cada publicación.

## 9. Calidad, aceptación y publicación

La compilación correcta es necesaria, pero insuficiente. La aceptación exige pruebas unitarias e integración, comportamiento funcional, E2E en los navegadores aplicables, revisión responsive, accesibilidad, equivalencia ES/EN, coherencia editorial y científica, seguridad y trazabilidad. En F5 se comprueban además SEO, rendimiento, enlaces, contenidos legales y el conjunto de recorridos.

El objetivo de accesibilidad es WCAG 2.2 AA. Las herramientas automáticas detectan parte de los problemas; la revisión humana completa la evaluación de teclado, foco, orden y comprensión. Los controles se ajustan al alcance de cada paquete sin suprimir pruebas fallidas o ausentes.

El cierre de un paquete, la aceptación de un subproyecto, la aceptación de la candidata integrada y la publicación pública son decisiones distintas. El [documento de aceptación](TGCV_WEB_ACCEPTANCE_CRITERIA.md) detalla cada puerta.

## 10. Situación actual y próximos pasos

### DEC-WEB-ID-002 · Identidad corporativa · 2026-12-12

SP1 adopta [L1 refinado](../identity/TGCV-ID-002/v0.1/assets/monograma-color.svg) en sustitución del wordmark como referencia para la cabecera común y los iconos. Mantener la identidad única y los descriptores de [Home ES/EN](../TGCV_WEB_HOME_EXPERIENCE_v0.1.md). Gestionar PT1.1-COR-001 como N1 dentro de PT1.1, sin alterar los 46 paquetes ni la aceptación del candidato PT1.1. Revalidar la compatibilidad antes del cierre de F1. Mantener abierta la revisión jurídica de IGCV y TGGV antes de registro o explotación comercial.


La preparación técnica ha superado su validación integrada. El [run 48833531571](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48833531571/attempts/1) confirmó la identidad del candidato y concluyó con 330 E2E y 51 pruebas de accesibilidad aprobadas, cero fallos y 42 exclusiones previstas en tres motores y tres tamaños de pantalla. Los informes originales y las nueve capturas fueron examinados. La [custodia privada de los originales](work-packages/PT0/PT0-TRANS-05-CUSTODY-RECEIPT.md) está acreditada mediante hashes y referencias Git verificadas.

La revisión detectó una advertencia axe `incomplete / serious` relativa a la semántica del selector de idioma. Es una evaluación pendiente, no una infracción confirmada, y requiere tratamiento explícito. Dirección ha aprobado incluir su corrección como requisito obligatorio de PT1.1, sin reabrir el runner ni el circuito autónomo. El [expediente de aceptación](work-packages/PT0/PT0-TRANS-05-ACCEPTANCE-DOSSIER.md) documenta el estado de cada condición de PT0.

**PT0-TRANS-06 y PT0-TRANS-07 están cerrados; PT0 y F0 están cerrados por aceptación formal de Dirección.** Su aceptación no inicia automáticamente las implementaciones ni concede permisos para nuevos despliegues o pruebas. Conforme a la planificación aprobada, F1, F3 y F4 etapa 1 pueden prepararse en paralelo después de F0, sujetos a sus permisos específicos. F2 arranca al disponer de la infraestructura Starlight y F4 etapa 2 exige la integración aceptada de la Parte I. El [seguimiento operativo](TGCV_WEB_DEVELOPMENT_PROGRESS.md) y el [registro de decisiones](TGCV_WEB_DEVELOPMENT_DECISION_REGISTER.md) conservan los estados y las autorizaciones.

## Anexo · Diagramas de arquitectura

Estos esquemas permiten consultar la estructura sin repetir los procedimientos y matrices técnicas del cuerpo principal.

![Arquitectura documental y agentes](figures/arquitectura-documental-codex.svg)

![Instrucciones de Codex](figures/arquitectura-instrucciones-codex.svg)

![Capacidades técnicas](figures/capacidades-tecnicas.svg)

![Niveles de aceptación](figures/niveles-aceptacion.svg)

![Mapa de autoridad de fuentes](figures/mapa-autoridad-fuentes.svg)

![Ciclo de evidencias](figures/ciclo-evidencias.svg)

La finalidad de los anexos es explicar relaciones. La ficha aprobada, los criterios de aceptación y los contratos técnicos gobiernan cada ejecución.

### Cierre PT0-TRANS-07 · 2026-12-11

Dirección acepta y cierra PT0-TRANS-07. LB0 queda custodiada en TGCV-Evidence (commit `3a3286281a489acf4e7f3371562bc1b353ae3cf3`) y descargada localmente por Dirección. Restauración desde custodia PASS reportado por Codex; recepción independiente confirma cuatro archivos y tamaños. [Acta de cierre PT0-TRANS-07](work-packages/PT0/PT0-TRANS-07-ACTA-DE-CIERRE.md). PT0-TRANS-06 está cerrado; PT0 y F0 están cerrados por aceptación global expresa.

### Aceptación global · 2026-12-11

PT0 y F0: CERRADOS por Dirección con reservas controladas. [Acta de cierre global](work-packages/PT0/PT0-FINAL-CLOSURE.md). No se autoriza todavía la implementación ni nuevos despachos.

### DEC-WEB-ACC-001 · 2026-12-12

Hito de aceptación PT1.1/WEB-01 alcanzado para el candidato exacto; integración y revalidación de compatibilidad del candidato integrado pendientes de autorización. F1 continúa abierto. Referencia funcional de F1 [d82330cd](https://github.com/jcarmonabastida-pixel/TGCV/commit/d82330cd8b396030c664c5fea8a5e271dba83463) con reservas de QA ordinaria según [DEC-WEB-PT1.1-002](TGCV_WEB_DEVELOPMENT_DECISION_REGISTER.md). PT1.2 requiere autorización específica. [Acta inicial](work-packages/EXEC-002/DEC-WEB-ACC-001.md). Sin modificación de main, publicación ni nuevos despachos de Actions.

## DEC-WEB-EXEC-ALT-001 · Aprobada por Dirección · 2026-12-15

Se adopta EXEC-003 v0.1 como escenario operativo prioritario para el 15–21 de diciembre, conservando EXEC-001 v0.2 como referencia, los 46 WP y sus criterios de aceptación. ChatGPT y GitHub lideran los primeros cuatro días; Codex Cloud se reserva prioritariamente para el demostrador los últimos tres, condicionado a cuota disponible. Presupuesto adicional vigente: cero créditos cada 30 días; cualquier excepción requiere autorización expresa previa. Fechas objetivo, no compromiso de cierre. Parte I completa ES/EN incluida; nuevos contenidos de partes II y III excluidos. Primera actuación: PT1.4 Aprende, acreditación de implementación integral Astro directa. No se autoriza implícitamente integración, publicación ni gasto. Los estados reales de TRACK permanecen intactos.

## DEC-WEB-F3-CONC-001 · 2026-12-15

Dirección adopta [DEC-WEB-F3-CONC-001](work-packages/EXEC-002/DEC-WEB-F3-CONC-001.md): PT3.4 sigue abierto con todos los STOP y reservas; la preparación de PT3.5 puede avanzar sobre corte documental admisible sin esperar su cierre total. Catálogo y contraste ST/EV–Starlight, piloto ES/EN, producción selectiva, integración PT3.6 coordinada con PT2.2/PT2.3 y revisión PT3.7. Ejecución, integración y publicación requieren autorización separada. Sin cambios de WBS, estados reales, permisos ni criterios de aceptación.

## DEC-WEB-PT3.5-PREP-001 · 2026-12-15

Dirección aprueba [preparación documental PT3.5](work-packages/EXEC-002/DEC-WEB-PT3.5-PREP-001.md), dos tipos de ficha, CAT-01/02, REL-01, ST/EV v0.2 y [ficha de trabajo](work-packages/EXEC-002/PT3.5.md). NEXT2 piloto previsto. Producción e integración no autorizadas; PT3.4 y sus restricciones intactas. TRACK-007 pendiente de regeneración canónica.

## DEC-WEB-F3-PERM-001 · 2026-12-15
Dirección confirma facultades editoriales sobre producción propia TGCV, incluido NEXT2. Régimen común condicionado a titularidad y alcance acreditados; terceros y recursos restringidos excluidos de autorización automática. Registrar permiso nuevo por recurso y operación, sin alterar registros históricos PT3.4. Descarga y redistribución de originales específicas. Sin autorización de producción, integración ni publicación por esta decisión. TRACK-007 pendiente de regeneración canónica.

## Arquitectura objetivo de mantenimiento y publicación · 2026-12-17

Dirección solicita persistir los principios discutidos para tenerlos presentes en el plan maestro. Referencia transversal para BE-12, SP2-IE.1–IE.5 y F5; no constituye autorización de implementación, creación de repositorios, compra de dominio, migración ni publicación.

### Fuente editorial, integración y producción

- Fuente única de autoridad editorial: rama `strategy/transformational-value-learning` del repositorio TGCV, con manuscritos originales ES/EN (incluidos los seis capítulos de Parte I, síntesis, glosario, bibliografía, ilustraciones, ejercicios y metadatos de aprobación). Cambios conceptuales en origen editorial; cambios de presentación en web. No mantener dos manuscritos canónicos ni escribir inversamente desde web.
- Arquitectura objetivo: una sola aplicación Astro/Starlight. Sincronización editorial unidireccional y reproducible en desarrollo, preferentemente GitHub Actions, desde revisiones editoriales exactas autorizadas hacia ramas de integración web; conservar derivados versionados y manifiesto de procedencia (alternativa B como orientación a concretar en BE-12). Validar integridad, fidelidad ES/EN, referencias, fórmulas, imágenes, glosario, bibliografía, navegación, accesibilidad y regresiones. No incorporar automáticamente borradores ni partes II/III hasta su aprobación.
- Tres espacios diferenciados: TGCV (investigación, edición, desarrollo); repositorio público de distribución de la web (nombre provisional TGCV-Web); dominio público propio. Transferir únicamente una versión integrada y autorizada, de forma selectiva, sin clonar indiscriminadamente el repositorio ni su historial. Producción no sincroniza manuscritos ni consulta ramas editoriales durante compilación: recibe código y derivados publicables suficientes para compilar autónomamente. La transferencia desarrollo–producción es publicación de versiones, no sincronización editorial.
- Manifiesto por versión: revisiones exactas editorial y técnica, selección de contenidos y activos, integridad, licencias/permisos, pruebas, aceptación y procedencia. Verificar identidad y compilación del paquete de producción, pruebas de despliegue y controles de regresión pertinentes; recuperar versiones anteriores sin revertir trabajo editorial. No prescindir de QA de producción por existir QA de desarrollo.
- Excluir documentación interna, evidencias no autorizadas, borradores, secretos, credenciales e historial innecesario. Aplicar DEC-WEB-SCI-001 y permisos específicos; código, contenidos del libro, exploradores, demostrador y documentación pública solo según autorización/licencia. Separar repositorios no cambia visibilidad de materiales ya públicos en TGCV.

### Dominio, titularidad y acceso público

- Dominio propio con DNS y HTTPS, configuración centralizada de URL canónica/base, rutas ES/EN estables independientes de cuenta GitHub, sitemap y metadatos coherentes. Alojamiento y dominio aún por seleccionar; distribuir artefactos compilados (dist para salida estática) al alojamiento, no el repositorio completo. Si futuras funciones requieren servidor, especificar dependencias y portabilidad.
- Mantener por ahora repositorio actual asociado a cuenta personal; considerar organización TGCV para continuidad institucional, permisos por equipos y colaboradores. Migración futura requiere revisión de permisos, secretos, workflows, integraciones y enlaces. Independencia editorial, de alojamiento, dominio y titularidad; no comprometer proveedor concreto.
- Incorporar GitHub como canal institucional previsto en footer común Astro/Starlight, reutilizando SocialLinks.astro conforme a Master Brief: icono monocromático discreto bajo descripción TGCV, nombre accesible, foco/hover, ES/EN, responsive y temas; enlazar al repositorio público de producción, no al de desarrollo. Activar solo cuando destino oficial exista y esté autorizado; sin enlace vacío ni espacio reservado. README público con retorno al dominio oficial, documentación, licencias y contribución según alcance autorizado. No adoptar otros canales por inferencia ni rediseñar footer aprobado.

### Aplicación y puertas

BE-12 concretará contrato de sincronización, manifiesto, transformación reproducible y controles. Reconciliar requisitos aplicables en Master Brief, Information Architecture, Home Experience, Starlight Experience, Book Experience y arquitectura técnica antes de implementación afectada; F5 validará repositorio público, dominio, despliegue y reversibilidad. Mantener WBS, dependencias, TRACK, autorizaciones separadas y presupuesto vigente. No crear servicios ni modificar main por esta anotación.


### Diagramas de arquitectura objetivo

Los siguientes diagramas Mermaid son vistas complementarias de los principios anteriores, no acreditan infraestructura desplegada. TGCV-Web es un nombre provisional.

#### D-ARQ-01 · Arquitectura global y distribución

```mermaid
flowchart TD
  subgraph DEV["TGCV · Desarrollo"]
    E["Rama editorial · fuente canónica ES/EN"]
    W["Ramas web · Astro/Starlight"]
    S["Sincronización reproducible · GitHub Actions"]
    I["Candidato integrado · derivados versionados"]
    Q["QA y aceptación de Dirección"]
    E --> S
    S --> I
    W --> I
    I --> Q
  end
  Q -->|"Transferencia selectiva autorizada"| P
  subgraph PROD["TGCV-Web · Producción"]
    P["Código y contenidos publicables + manifiesto"]
    B["Compilación autónoma y verificación"]
    P --> B
  end
  B -->|"Artefactos de despliegue"| H["Alojamiento web"]
  H --> D["Dominio propio · DNS / HTTPS"]
  D -.->|"Icono GitHub del footer"| P
  classDef tg fill:#EEF4F3,stroke:#176B78,color:#242B31
  classDef cv fill:#FBF5EE,stroke:#9C542F,color:#242B31
  class E,W,S,I,Q tg
  class P,B,H,D cv
```

La compilación de producción no consulta la rama editorial. El enlace institucional apunta al repositorio público, no al de desarrollo.

#### D-ARQ-02 · Ciclo de actualización editorial y publicación

```mermaid
flowchart TD
  A["Cambio en manuscrito canónico"] --> B{"Aprobación editorial"}
  B -->|No| A
  B -->|Sí| C["Fijar revisión editorial y técnica"]
  C --> D["Generar derivados ES/EN en desarrollo"]
  D --> E["Validar fidelidad, enlaces, recursos y regresiones"]
  E --> F{"QA favorable y aceptación"}
  F -->|No| G["Corregir en la fuente responsable"]
  G --> C
  F -->|Sí| H["Versión integrada + manifiesto"]
  H --> I{"Autorización de publicación"}
  I -->|No| J["Conservar candidato sin publicar"]
  I -->|Sí| K["Transferencia selectiva a producción"]
  K --> L["Verificar integridad, compilar y probar"]
  L --> M{"Controles de producción favorables"}
  M -->|No| N["Detener promoción; conservar versión pública anterior"]
  M -->|Sí| O["Desplegar versión autorizada"]
  O --> P["Verificar dominio y conservar versión recuperable"]
  P -->|"Incidencia que requiere reversión"| R["Restaurar versión pública anterior autorizada"]
  classDef tg fill:#EEF4F3,stroke:#176B78,color:#242B31
  classDef cv fill:#FBF5EE,stroke:#9C542F,color:#242B31
  class A,B,C,D,E,F,G,H,I,J tg
  class K,L,M,N,O,P,R cv
```

Los cambios de presentación se corrigen en web; los conceptuales requieren nueva aprobación editorial. No hay edición manual de manuscritos en producción.

#### D-ARQ-03 · Responsabilidades y portabilidad

```mermaid
flowchart LR
  subgraph AUTH["Autoridad y desarrollo"]
    ED["SP2 · Autoridad editorial"]
    TEC["SP1/SP2/SP3/SP4 · Integración técnica según alcance"]
    DIR["Dirección · Aceptación y autorización"]
    ED --> TEC
    TEC --> DIR
  end
  DIR -->|"Versión autorizada"| REP["Repositorio público autónomo"]
  REP -->|"Artefactos"| HOST["Proveedor de alojamiento sustituible"]
  HOST --> DOM["Dominio propio"]
  OWN["Cuenta personal actual / posible organización TGCV"] -.->|"Titularidad y permisos"| REP
  OWN -.->|"Titularidad y permisos"| AUTH
  DOM -.->|"Enlace institucional GitHub"| REP
  classDef tg fill:#EEF4F3,stroke:#176B78,color:#242B31
  classDef cv fill:#FBF5EE,stroke:#9C542F,color:#242B31
  class ED,TEC,DIR tg
  class REP,HOST,DOM,OWN cv
```

La titularidad, el alojamiento y el dominio son decisiones separables. La migración futura exige revisar permisos, secretos, workflows e integraciones; no requiere duplicar la autoridad editorial. F5 concreta y verifica el despliegue. Ningún diagrama autoriza creación de servicios, migración o publicación.


## BE-12 · Modelo detallado de sincronización editorial y mantenimiento · 2026-12-17

Dirección solicita incorporar al Plan Maestro el modelo y arquitectura de sincronización presentados en BE-12. Referencia de diseño para PT2.4 y SP2-IE.1–IE.5, pendiente de aceptación integral de BE-12 y de implementación/QA. Complementa D-ARQ-01–03 sin sustituir sus principios.

### Modelo operativo

Alternativa B: persistir derivados versionados en ramas de integración web, generados de forma determinista desde revisiones editoriales exactas y autorizadas. Una única autoridad editorial, sincronización unidireccional, sin escritura en origen ni edición manual de derivados. No recuperar manuscritos durante la compilación de producción. Separar componentes de presentación y contenidos generados. No utilizar IA para reescribir, traducir, completar o corregir automáticamente el manuscrito; elevar discrepancias a la autoridad responsable.

Base inicial PT2.4-SOURCE-001: rama strategy/transformational-value-learning, commit 5861c6e4f302f49efa07b39ab5acf3c3c5cffc1f; Parte I completa ES/EN, seis capítulos, 56 apartados por idioma, síntesis, 89 parejas de ilustraciones, 43 parejas de términos, 38 registros bibliográficos centrales sujetos a reconciliación BE-10, 572 referencias Markdown inventariadas (incluidas 178 imágenes). No utilizar PoC como fuente editorial. Revalidar admisión, permisos y revisiones exactas al iniciar implementación; no admitir borradores ni partes II/III por inferencia.

### D-ARQ-04 · Arquitectura del motor de sincronización

```mermaid
flowchart TD
  subgraph L1["1 · Fuente editorial canónica"]
    M["Manuscritos ES/EN y síntesis"]
    R["Registro editorial y actas de aprobación"]
    A["Ilustraciones, glosario y bibliografía"]
  end
  M --> S
  R --> S
  A --> S
  subgraph L2["2 · Motor de sincronización en desarrollo"]
    S["Admisión y recuperación de revisión Git exacta"]
    S --> T["Inventario e identidad bilingüe"]
    T --> U["Transformación determinista Markdown/MDX"]
    U --> V["Resolver rutas, anclajes y referencias"]
    V --> W["Adaptar activos y generar índices"]
    W --> X["Manifiesto y grafo de dependencias"]
  end
  subgraph L3["3 · Integración Astro/Starlight"]
    G["Derivados versionados ES/EN"]
    C["Componentes Book Experience BE-01–11"]
    I["Candidato web integrado"]
    G --> I
    C --> I
  end
  X --> G
  X --> Q
  I --> Q
  subgraph L4["4 · Validación y aceptación"]
    Q["Fidelidad, integridad, build, accesibilidad y regresiones"]
    Q --> D{"QA y aceptación favorables"}
    D -->|No| STOP["STOP · Corregir en origen responsable"]
    D -->|Sí| P["Versión integrada aceptada"]
  end
  P --> F["F5 · Autorización separada y transferencia a producción"]
  classDef tg fill:#EEF4F3,stroke:#176B78,color:#242B31
  classDef cv fill:#FBF5EE,stroke:#9C542F,color:#242B31
  class M,R,A,S,T,U,V,W,X tg
  class G,C,I,Q,D,STOP,P,F cv
```

### Contrato de transformación y estructura

Preservar texto, numeración, énfasis, fórmulas, datos tabulares, ejercicios, soluciones, pies, significado gráfico y reservas científicas. Adaptar frontmatter, jerarquía técnica, enlaces y anclajes, componentes didácticos, KaTeX, derivados SVG temáticos, índices y navegación conforme BE-01–11. Agregar glosario aprobado y bibliografía reconciliada sin inventar entradas ni enlaces; conexiones a exploradores únicamente tras aceptación y disponibilidad. Registrar cada transformación y discrepancia.

Estructura orientativa a contrastar con candidato Astro: web/src/content/docs/library/book/ y equivalente EN según configuración i18n efectiva; portada, índice, part-01/index, ch-01–06, synthesis, glossary, references; web/src/components/book/ para componentes; web/public/assets/book/ para activos publicables; web/scripts/book-sync/ para motor; web/manifests/book/ para procedencia y correspondencias. No fijar estructura física incompatible con Starlight; preservar rutas públicas BE-02 y anclajes estables. Derivar partes, capítulos, apartados y activos del registro, sin codificar límite de seis capítulos.

### Manifiesto y actualización

Manifiesto de sincronización: repositorio/rama/commit editorial exacto; commit técnico y versión de reglas; ámbito y autorización; ID editorial/language_pair_id; rutas y anclajes; huellas de originales y derivados; transformaciones; dependencias; permisos/licencias; QA y referencia de aceptación. Separar metadatos variables de ejecución de derivados deterministas. El manifiesto de publicación referencia el de sincronización y no expone datos internos no autorizados.

Sincronización completa siempre disponible; incremental basada en dependencias reales, incluyendo referencias entrantes, índices, glosario, bibliografía, activos, navegación y búsqueda. Detectar altas, modificaciones, renombrados y bajas autorizadas; no dejar derivados obsoletos. Mismas entradas y reglas producen mismos derivados; segunda ejecución sin cambios espurios; incremental equivalente a regeneración completa. No presuponer que cambios de glosario, figuras o bibliografía carecen de efectos sobre capítulos.

### D-ARQ-05 · Ciclo operativo y mantenimiento

```mermaid
flowchart TD
  A["Revisión editorial autorizada"] --> B["Book Sync · Rama aislada"]
  B --> C["Inventario y comparación con manifiesto anterior"]
  C --> D{"Modo de generación"}
  D -->|Completa| E["Regenerar corpus admitido"]
  D -->|Incremental| F["Calcular cierre de dependencias afectadas"]
  E --> G["Derivados y manifiesto"]
  F --> G
  G --> H["Book Validation · Fidelidad y QA integrado"]
  H --> I{"Controles favorables"}
  I -->|No| J["STOP · Informe de diferencias"]
  I -->|Sí| K["Aceptación de Dirección"]
  K --> L["Versión integrada"]
  L --> M{"Autorización de publicación"}
  M -->|No| N["Custodia sin publicar"]
  M -->|Sí| O["Web Release · F5"]
  O --> P["Producción autónoma y dominio"]
  classDef tg fill:#EEF4F3,stroke:#176B78,color:#242B31
  classDef cv fill:#FBF5EE,stroke:#9C542F,color:#242B31
  class A,B,C,D,E,F,G,H,I,J,K,L,M,N tg
  class O,P cv
```

Book Sync, Book Validation y Web Release son responsabilidades lógicas; nombres y separación física de workflows orientativos, reutilizar infraestructura existente cuando sea compatible. GitHub Actions preferente, ejecución local auxiliar. Ningún cambio editorial desencadena publicación automática. F5 controla transferencia selectiva, compilación autónoma, pruebas de producción y restauración.

### Puertas de aceptación y trazabilidad BE-12

Exigir preservación íntegra del corpus autorizado, correspondencia ES/EN completa, inventario trazable de ilustraciones, cero enlaces internos rotos, numeración conservada, reproducibilidad, idempotencia, equivalencia incremental/completa, compilación autónoma, no regresión, accesibilidad según QA vigente, restauración verificable, ausencia de escrituras editoriales y exclusión de contenidos no autorizados. Validar también búsqueda real, temas y navegadores conforme Book Experience/Starlight.

BE-12.1–20: fuente única; alternativa B; unidireccionalidad; revisiones exactas; determinismo sin reescritura IA; separación contenido/componentes; fidelidad íntegra; manifiesto; dependencias; modos completo/incremental; reproducibilidad/idempotencia; extensibilidad; Actions preferente; QA y revisión editorial; aceptación separada de publicación; producción autónoma; restauración; reutilización SP2-IE.1–IE.5; conservación arquitectura objetivo; prohibición de edición manual de derivados. Contrato técnico, esquema de manifiesto, diagramas y matriz de validación se consolidarán en Book Experience al aprobar BE-12. No nuevos WP, cambios TRACK, implementación, publicación, modificación de main ni gasto adicional por esta anotación.
