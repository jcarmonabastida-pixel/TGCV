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

La base editorial disponible para integrar comprende la **Parte I completa (capítulos 1–6 ES/EN)**, su síntesis y reflexión, el glosario bilingüe y las ilustraciones correspondientes. Las Partes II y III tienen desarrollo editorial propio y se incorporarán conforme a su aprobación. La antigua prueba de concepto de Starlight con cuatro capítulos es una referencia técnica de reutilización, no un límite del contenido disponible.

![Integración editorial del libro](figures/integracion-editorial.svg)

El mecanismo de sincronización identificará las revisiones editoriales autorizadas, recuperará capítulos, ilustraciones y referencias, adaptará únicamente su representación técnica y comprobará la fidelidad ES/EN. Una modificación conceptual deberá aprobarse en la rama editorial antes de llegar a la web.

SP2 incluye cinco capacidades permanentes: contrato editorial, sincronización reproducible, integración de contenidos aprobados, validación de fidelidad y mantenimiento de actualizaciones (SP2-IE.1–IE.5). El libro conserva la redacción y aprobación; la web asume navegación, búsqueda, glosario, fórmulas, accesibilidad y representación responsive.

La guía del demostrador puede prepararse en estructura, pero no cerrarse antes de aceptar el demostrador. La información legal, licencias y privacidad exige aprobación específica antes de publicar.

## 4. Evidencias científicas y publicación selectiva

SP3 organiza las evidencias a partir de la matriz científica vigente. Cada ficha explicará qué cuestión se investiga, qué método se ha utilizado, qué resultados se sostienen, cuáles son sus límites y dónde pueden verificarse los originales.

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

La adopción permanente de Work como oficina técnica queda condicionada a acreditar comunicación automática bidireccional con Codex Cloud y beneficio operativo neto. El relevo humano de D01–D06 es una contingencia inicial, no el modelo objetivo. Si la comunicación es exclusivamente manual, Dirección coordinará Codex directamente y utilizará Work puntualmente para planificación y análisis; si es parcial, decidirá según beneficio neto. El desarrollo autorizado no queda subordinado al piloto.

Codex resuelve implementación, pruebas y correcciones ordinarias dentro del alcance autorizado; Work (cuando opere como coordinador) resuelve secuenciación, dependencias y revisión ordinaria. Dirección conserva alcance, arquitectura relevante, riesgos significativos, autorizaciones y aceptación. No fragmentar encargos ni duplicar controles; consolidar retornos y documentación por hitos, replanificar ante desviaciones relevantes y detener solo líneas afectadas. No ampliar permisos de Git, Actions, gasto, publicación ni acceso a datos.

El Initial Prompt será el primer encargo real, de solo lectura y con autorización expresa, antes de PT1.1, PT3.1 y PT4.1. Intentar desde Work despacho, seguimiento y recepción automática del diagnóstico, con identidad de sesión y evidencia verificable; no simular capacidades ni usar TinyFish o API de pago. Si falla, comunicar el límite y completar el reconocimiento por dirección directa. Dirección acepta el diagnóstico y autoriza su persistencia; cada sesión sucesora verifica su propio preflight. Durante ejecución autorizada acreditar concurrencia efectiva, retorno y correcciones bidireccionales sin relevo manual. Medir horas humanas de coordinación, intervenciones, transferencias, esperas, duplicación, esfuerzo activo y retrabajo evitado; distinguir QA útil de administración. El 10–15 % de sobrecarga administrativa sobre esfuerzo activo total es referencia propuesta, no umbral validado ni aprobado. Dirección decide continuidad según evidencia.

El modelo de gestión separa la coordinación del proyecto de la ejecución técnica. ChatGPT Work se adopta con relevo humano como espacio de planificación, documentación, seguimiento y preparación de encargos; Codex ejecutará los paquetes autorizados que requieran trabajar sobre repositorios, arquitectura o implementación. GitHub seguirá siendo la fuente de verdad. Dirección conserva prioridades, autorizaciones y aceptación; Actions valida los candidatos y la revisión humana realimenta el plan. La transferencia automática entre Work y Codex no se presupone disponible.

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
| Evaluación de viabilidad | Capacidades comprobadas, limitaciones y alternativa humana |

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

La evaluación PT0-TRANS-06 acreditó planificación y simulación de procesos locales concurrentes, bloqueo por dependencias y replanificación. Dirección aprobó D01–D06. La transferencia, persistencia y concurrencia entre sesiones Codex se medirán en el piloto real; no son requisitos de automatización para iniciar el desarrollo.

#### Distribución de responsabilidades entre Work y Codex

| Responsabilidad | Work | Codex |
|---|:---:|:---:|
| Planificación y WBS | ✓ | |
| Cronograma y camino crítico | ✓ | |
| Asignación y concurrencia | ✓ | |
| Seguimiento y replanificación | ✓ | |
| Diagnóstico técnico | | ✓ |
| Diseño e implementación | | ✓ |
| Pruebas técnicas | | ✓ |
| Preparación de candidatos | | ✓ |
| Contrato de intercambio | ✓ | ✓ |
| Trazabilidad y evidencias | ✓ | ✓ |

Dirección conserva las autorizaciones y la aceptación. Work prepara las asignaciones, sin conceder permisos de ejecución. GitHub continúa siendo la fuente de verdad; GitHub Actions realiza la validación hospedada autorizada y la revisión humana interpreta sus resultados. Las responsabilidades compartidas se ejercen conforme al contrato operativo, sin duplicar la autoridad documental.

#### Ciclo operativo y control de concurrencia

Work mantiene la WBS, previsión y estados por ID. Dirección autoriza cada alcance y permiso por separado. El coordinador humano entrega la ficha versionada y su huella a Codex, registra sesión y acuse; Codex comprueba admisión, ejecuta y devuelve candidato y evidencias. QA valida cuando está autorizado; el revisor interpreta resultados y Dirección acepta. Work actualiza restante, carga, holguras y dependencias; el responsable autorizado consolida y verifica el commit remoto.

![Ciclo operativo Work–Codex](figures/ciclo-operativo-work-codex.svg)

Cada encargo tiene archivos exclusivos, custodio e interfaces versionadas. Un cambio de base o interfaz bloquea solo consumidores afectados. Configuración, lockfile, layouts, estilos, rutas y suites comunes se coordinan por custodio. El acuse no equivale a aceptación. Los sucesores se liberan únicamente con las aceptaciones exigidas.

El [Work Workflow](TGCV_WEB_WORK_WORKFLOW.md) desarrolla planificación y seguimiento; Codex Workflow desarrolla ingeniería. Ambos aplican el [contrato operativo Work–Codex](technical/TGCV_WEB_WORK_CODEX_CONTRACT.md), única especificación de los contratos de encargo y retorno. El Excel y CSV son instrumentos versionados, no autorizaciones. Cambios de topología exigen comprobar aciclicidad y regenerar nivelación; registrar previsión anterior, motivo y decisión.

El escenario de tres líneas supone 6 h humanas y 12 h activas de agente al día; dos líneas, 4 y 8. Son hipótesis, no disponibilidad acreditada. CPM 41 días; nivelación 151/80/57 días con Learning provisional y 135/72/52 sin él. La nivelación es heurística, sin festivos ni esperas de aprobación calibradas. Tarifas desconocidas no son cero.

La planificación de referencia adopta tres líneas concurrentes con relevo humano, dos como alternativa. El escenario integral incluye Learning provisional y estima 57 días hábiles nivelados (CPM 41), sujeto a capacidad real y replanificación. Véase [Decisión de Dirección PT0-TRANS-06](work-packages/PT0/PT0-TRANS-06-DIRECTION-DECISION.md).

## 8. Gobernanza, seguridad y continuidad

Cada trabajo comienza con una ficha que fija objetivo, fuentes, referencia Git, alcance, exclusiones, entregables, pruebas y aceptación. El inicio de un paquete no autoriza por sí solo escrituras remotas, cambios en main, despliegues ni gastos.

El repositorio TGCV es público. Por ello, se comprueba la clasificación del material antes de escribir en él; las evidencias restringidas y los intercambios temporales utilizan sus destinos privados autorizados. Las operaciones de Git deben preservar los cambios ajenos, utilizar ramas delimitadas y verificar el estado remoto al terminar.

Las consultas administrativas de webhooks y Apps pueden estar limitadas por permisos de lectura. En ese caso se aplica el [protocolo específico de continuidad](technical/TGCV_WEB_GIT_CONTINUITY_PROTOCOL.md), que distingue falta de visibilidad de fallos sustantivos y exige comprobaciones antes y después de cada escritura autorizada. Esa excepción no reduce el aislamiento ni concede permisos nuevos.

Las instrucciones ejecutables se distribuyen entre [AGENTS.md raíz](../../AGENTS.md), [web/AGENTS.md](../../web/AGENTS.md), [Codex Workflow](TGCV_WEB_CODEX_WORKFLOW.md) y el paquete autorizado. El [Initial Prompt](TGCV_WEB_CODEX_INITIAL_PROMPT.md) se limita al diagnóstico inicial de solo lectura y solo se utiliza después de aceptar PT0 y autorizar F1.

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

## 9. Calidad, aceptación y publicación

La compilación correcta es necesaria, pero insuficiente. La aceptación exige pruebas unitarias e integración, comportamiento funcional, E2E en los navegadores aplicables, revisión responsive, accesibilidad, equivalencia ES/EN, coherencia editorial y científica, seguridad y trazabilidad. En F5 se comprueban además SEO, rendimiento, enlaces, contenidos legales y el conjunto de recorridos.

El objetivo de accesibilidad es WCAG 2.2 AA. Las herramientas automáticas detectan parte de los problemas; la revisión humana completa la evaluación de teclado, foco, orden y comprensión. Los controles se ajustan al alcance de cada paquete sin suprimir pruebas fallidas o ausentes.

El cierre de un paquete, la aceptación de un subproyecto, la aceptación de la candidata integrada y la publicación pública son decisiones distintas. El [documento de aceptación](TGCV_WEB_ACCEPTANCE_CRITERIA.md) detalla cada puerta.

## 10. Situación actual y próximos pasos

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
