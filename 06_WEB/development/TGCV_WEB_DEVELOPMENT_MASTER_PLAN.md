# TGCV — Plan maestro de desarrollo e integración web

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

El diseño debe conservar el wordmark TGCV, IBM Plex Sans, la paleta aprobada, las convenciones de navegación y el orden de la Home. Los recorridos y controles deben funcionar mediante teclado y en pantallas de escritorio, tableta y móvil. No se mostrarán enlaces, formularios o demostraciones como funcionales cuando estén pendientes de implementación.

La secuencia de SP1 comienza por la infraestructura compartida y Home ES/EN (PT1.1); después incorpora, página a página, Explora, Investiga, Aprende, Experimenta y Conecta. La aceptación de cada pareja lingüística precede a la siguiente. La revisión global del subproyecto corresponde a PT1.7.

## 3. Contenidos y Learning

SP2 integra los fundamentos TGCV, la investigación en profundidad, las guías y el libro TRANSFORMATIONAL VALUE. La fuente editorial del libro conserva autonomía: la web presenta una **representación derivada de versiones aprobadas**, no un texto paralelo editable.

La base editorial disponible para integrar comprende la **Parte I completa (capítulos 1–6 ES/EN)**, su síntesis y reflexión, el glosario bilingüe y las ilustraciones correspondientes. Las Partes II y III tienen desarrollo editorial propio y se incorporarán conforme a su aprobación. La antigua prueba de concepto de Starlight es una referencia técnica de reutilización, no un límite del contenido disponible. INIT-001 localizó un preparador para capítulos 1–3 ES/EN; el cuarto capítulo de la referencia histórica queda pendiente de contraste.

![Integración editorial del libro](figures/integracion-editorial.svg)

El mecanismo de sincronización identificará las revisiones editoriales autorizadas, recuperará capítulos, ilustraciones y referencias, adaptará únicamente su representación técnica y comprobará la fidelidad ES/EN. Una modificación conceptual deberá aprobarse en la rama editorial antes de llegar a la web.

SP2 incluye cinco capacidades permanentes: contrato editorial, sincronización reproducible, integración de contenidos aprobados, validación de fidelidad y mantenimiento de actualizaciones (SP2-IE.1–IE.5). El libro conserva la redacción y aprobación; la web asume navegación, búsqueda, glosario, fórmulas, accesibilidad y representación responsive.

La guía del demostrador puede prepararse en estructura, pero no cerrarse antes de aceptar el demostrador. La información legal, licencias y privacidad exige aprobación específica antes de publicar.

## 4. Evidencias científicas y publicación selectiva

SP3 organiza las evidencias a partir de la matriz científica vigente. PT3.1 integrado y cerrado con reservas por [DEC-WEB-PT3.1-001](work-packages/EXEC-002/DEC-WEB-PT3.1-001.md). EV-01 v0.1 queda consolidado como inventario documental inicial. PT3.2 pendiente de autorización. PT3.3 conserva los límites de interpretación y PT3.4 verifica los originales. Cada ficha explicará qué cuestión se investiga, qué método se ha utilizado, qué resultados se sostienen, cuáles son sus límites y dónde pueden verificarse los originales.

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

**Estado del diseño.** El [registro TRACK-001](tracking/README.md) está depositado y pendiente de aceptación integrada. [DEC-WEB-TRACK-002](work-packages/TRACK-002/DEC-WEB-TRACK-002.md) autoriza implementar y validar el visor en local. Las flechas continuas describen el registro existente y las discontinuas, el circuito previsto para TRACK-002.

```mermaid
flowchart TD
    A["Actas y decisiones de Dirección en GitHub"] -->|Lote por paquete y SHA de respaldo| B["track.py · validar y aplicar"]
    B --> H["WP-HISTORY.csv · historial acumulativo"]
    H -->|Reconstruir el estado por paquete| C["WP-STATUS.csv · 46 paquetes"]
    H --> X["Excel TRACK-001 · indicadores e histórico"]
    H -.-> J["TRACK-VIEW.json · datos filtrados y huellas"]
    C -.-> J
    X -.-> J
    G["API de GitHub · revisión de la ruta en la rama del plan"] -.->|SHA exacto| V["Visor TRACK-002 · solo lectura"]
    J -.->|Validar antes de mostrar| V
    X -.->|Descarga del mismo SHA con huella verificada| V
    V -.-> D["Dirección · consulta y revisión"]
    D -.->|Nueva decisión documentada| A
```

#### Cómo se actualiza el registro

1. **Acreditar el cambio.** Contrastar cada transición con el acta y el commit citado. Preparar un lote ordenado por paquete con el estado anterior, la situación resultante, las reservas y la siguiente actuación. Corregir mediante entradas nuevas y conservar el histórico anterior.
2. **Comprobar el corte.** Ejecutar `track.py check`, aplicar el lote con `track.py apply` y repetir la comprobación. Revisar las diferencias del [histórico](tracking/WP-HISTORY.csv) y del [estado vigente](tracking/WP-STATUS.csv). TRACK-002 añade al diseño la comprobación de cambios sin transición de estado, como una integración, y la validación del JSON frente a los CSV y el libro.
3. **Consolidar con autorización.** Guardar juntos el histórico y sus derivados en una misma revisión de `strategy/tgcv-web-master`. Si se interrumpe la escritura local, recuperar la última revisión coherente y repetir el lote sin truncar el histórico. Si la rama avanza, volver a validar el lote sobre el nuevo corte. Verificar el SHA remoto y las huellas tras la escritura. El primer cambio remoto real de TRACK-001 sigue pendiente de autorización.

#### Cómo se consulta el visor previsto

El [diseño de TRACK-002](work-packages/TRACK-002/Encargo-Codex.md) separa el visor estático de los datos. Así se podrá actualizar el seguimiento sin volver a desplegar la aplicación. Las vistas **Dashboard**, **Seguimiento WP** e **Histórico** permitirán pasar de nueve indicadores y dos gráficos (aceptación por fase y distribución por estado) al detalle de cada decisión. El porcentaje de aceptación cuenta paquetes sobre los 46 canónicos y excluye cinco subtareas. El avance ponderado requeriría pesos. La aceptación de un candidato, el alcance del cierre y su integración se consultan por separado. Los datos desconocidos quedan vacíos.

Con la pestaña visible, el visor consultará cada 180 segundos la última revisión de la ruta de datos en GitHub. En segundo plano podrá suspender la consulta o espaciarla a diez minutos. Al volver o recuperar conexión comprobará la revisión respetando la cuota. El objetivo habitual es reflejar cambios en menos de cuatro minutos, sin garantía de tiempo real.

Ante un cambio, el visor recuperará el JSON por SHA exacto y lo validará antes de sustituir la vista. Mantendrá filtros, búsqueda, orden, pestaña, fichas abiertas, desplazamiento y foco. Si falla la red o la validación, conservará el último corte válido, indicará el estado de sincronización y espaciará los reintentos. Mostrará el SHA, la fecha de los datos y la última comprobación. La descarga del Excel deberá coincidir con ese SHA y superar la verificación SHA-256.

**Límite de publicación.** El visor consultará la API pública sin credenciales ni permisos de escritura y mostrará los campos como texto seguro. El JSON y el visor solo podrán exponer campos aprobados, sin referencias privadas incluso en texto libre. El Excel existente contiene referencias privadas cuya exposición requiere decisión expresa. Quedan pendientes la aprobación de campos, la creación de TGCV-Tracking, la habilitación de GitHub Pages, la prueba remota, la integración y la publicación. El visor se alojaría por separado en TGCV-Tracking mediante GitHub Pages.

## 9. Calidad, aceptación y publicación

La compilación correcta es necesaria, pero insuficiente. La aceptación exige pruebas unitarias e integración, comportamiento funcional, E2E en los navegadores aplicables, revisión responsive, accesibilidad, equivalencia ES/EN, coherencia editorial y científica, seguridad y trazabilidad. En F5 se comprueban además SEO, rendimiento, enlaces, contenidos legales y el conjunto de recorridos.

El objetivo de accesibilidad es WCAG 2.2 AA. Las herramientas automáticas detectan parte de los problemas; la revisión humana completa la evaluación de teclado, foco, orden y comprensión. Los controles se ajustan al alcance de cada paquete sin suprimir pruebas fallidas o ausentes.

El cierre de un paquete, la aceptación de un subproyecto, la aceptación de la candidata integrada y la publicación pública son decisiones distintas. El [documento de aceptación](TGCV_WEB_ACCEPTANCE_CRITERIA.md) detalla cada puerta.

## 10. Situación actual y próximos pasos

### DEC-WEB-ID-002 · Identidad corporativa · 2026-12-12

SP1 adopta [L1 refinado](../identity/TGCV-ID-002/v0.1/assets/monograma-color.svg) en sustitución del wordmark como referencia para la cabecera común y los iconos. Mantener la identidad única y los descriptores de [Home ES/EN](../TGCV_WEB_HOME_EXPERIENCE_v0.1.md). Planificar PT1.1-COR-001 como corrección sujeta a autorización separada, sin alterar los 46 paquetes ni la aceptación del candidato PT1.1. Revalidar la compatibilidad antes del cierre de F1. Mantener abierta la revisión jurídica de IGCV y TGGV antes de registro o explotación comercial.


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

Hito de aceptación PT1.1/WEB-01 alcanzado para el candidato exacto; integración y revalidación de compatibilidad del candidato integrado pendientes de autorización. F1 continúa abierto. Candidato `f8373034baff83ec0c7c5e08d9e7a20a36ab940b`. [Acta de aceptación](work-packages/EXEC-002/DEC-WEB-ACC-001.md). Sin modificación de main, publicación ni nuevos despachos de Actions.
