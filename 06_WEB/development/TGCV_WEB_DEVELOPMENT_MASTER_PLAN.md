# TGCV — Plan maestro de desarrollo e integración web

## Decisión operativa vigente — DEC-PT0-CLOUD-004 (2026-12-11)

[Decisión aprobada por Dirección](work-packages/PT0/DEC-PT0-CLOUD-004.md). Arquitectura B vigente: Codex Cloud ingeniería y corrección; GitHub fuente de verdad; Actions navegador y control independiente; realimentación humana. Circuito autónomo PT0-TRANS-04B/C y PT0-C-MOUNT-CONTRACT-001 congelados, no bloqueantes para F1. Esta decisión prevalece sobre dependencias históricas contradictorias. R03 abierta, C01–C04 STOP, 7/11 despachos consumidos, cuatro reservados, API 0 USD reportado. PT0 pendiente de aceptación mínima por vía B; F1 no iniciada ni autorizada. Sin nuevos despachos ni cambios técnicos. Mantener todos los requisitos de calidad y aceptación.


## 2026-12-11 · Recepción PT0-CLOUD-NATIVE-POC-001 (no equivale a aprobación de Dirección)

**Evidencia comunicada y recepción documental:** [informe P01–P07](work-packages/PT0/PT0-CLOUD-NATIVE-POC-001-RESULT.md), recuperado como declaración del ejecutor; logs temporales no depositados ni revisados independientemente. Codex Cloud: validaciones técnicas PASS, 8/8 unitarias; 0/3 motores Playwright con navegación efectiva y sandbox exigido. Chrome gestionado: fixture funcional/responsive/axe 6/6 PASS, sin integración CDP/Playwright acreditada y sin suite TGCV E2E ejecutada. Arquitectura A **no acreditada**; arquitectura B (Codex Cloud + GitHub Actions navegador + realimentación humana) **recomendada, pendiente de decisión expresa de Dirección**. La automatización avanzada PT0-C/R03 queda no bloqueante si se acepta B, pero R03 abierta y C01–C04 operativos en STOP. 7/11 despachos consumidos, cuatro reservados, ninguno nuevo; API 0 USD. Antes de F1 comprobar workflow navegador, disparadores, suite/a11y, procedimiento de informes y aprobación de puerta. No alterar main ni ejecutar Actions por recepción documental.


**Candidato de consolidación documental integral · 2026-12-09.** Pendiente de reconciliación de documentos dependientes, auditoría independiente y aceptación. No autoriza ejecución técnica.

## 1. Propósito y alcance

Completar la plataforma web del programa de investigación aplicada e innovación TGCV a partir de la Home ya implementada en Astro. Integrar navegación, aprendizaje, investigación, evidencias y experiencias interactivas en una plataforma coherente, bilingüe (ES/EN), accesible y mantenible.

La Home existente es la referencia visual y funcional; no se rediseñará desde cero. Los documentos maestros de 06_WEB (Master Brief, Information Architecture, Content Blueprint, Home Copy y Home Experience) gobiernan el diseño y los contenidos. Este plan gobierna el desarrollo y no sustituye dichos documentos.

## 2. Arquitectura de plataforma

Un único proyecto Astro en web/, con identidad, sistema de diseño, componentes, navegación y convenciones bilingües compartidos. Dos familias de páginas: descubrimiento mediante páginas Astro y profundización mediante Starlight. No instalar una plantilla completa AstroWind sobre la implementación existente.

| Subproyecto | Resultado | Tecnología |
|---|---|---|
| SP1 — Web | Home y páginas de navegación | Astro |
| SP2 — Contenidos detallados, integración editorial y aprendizaje | Investigación, fundamentos, libro, guías y legal | Starlight |
| SP3 — Evidencias científicas | Expedientes, resultados y artefactos trazables | Starlight y repositorio científico |
| SP4 — Experiencias interactivas | Playground de Home, Demostrador Integrado TGCV y exploradores conceptuales de Learning | Astro, Starlight y motores de simulación |


### 2.1 Arquitectura de publicación organizativa y selectiva

La arquitectura objetivo establece que la plataforma pública no dependa de la cuenta personal como infraestructura de publicación ni replique íntegramente el repositorio científico. Se distinguen custodia científica (originales y autoridad), activos editoriales bilingües reutilizables y distribución pública organizativa. La publicación es una proyección seleccionada, no una segunda fuente de verdad.

```mermaid
flowchart TD
  A["Repositorio de investigación TGCV<br/>Core · experimentos · gobernanza · originales"]
  B["Activos editoriales bilingües<br/>Libro · glosario · fichas · ilustraciones"]
  C["Publicación selectiva controlada<br/>Autorización · versión · integridad · trazabilidad"]
  D["Distribución organizativa objetivo<br/>Dominio y alojamiento pendientes"]
  E["Aprende · Investiga · Experimenta<br/>Fichas compartidas ES/EN y evidencias publicables"]
  A --> C
  B --> C
  C --> E --> F["F5 · validación y autorización separada"] --> D
```

| Alternativa | Evaluación |
|---|---|
| Clonar todo el repositorio | Descartada como estrategia de publicación: duplica activos internos y aumenta exposición y mantenimiento. |
| Publicación selectiva | Solución propuesta: exportar exclusivamente activos autorizados, con versiones, integridad y trazabilidad. |
| Transferencia a organización GitHub TGCV | Complemento recomendado para independencia de titularidad; pendiente de decisión operativa, organización y permisos. No sustituye la selección. |

Combinar publicación selectiva y futura titularidad organizativa. Una ficha por evidencia e idioma, con identificador estable independiente del capítulo, reutilizable desde Aprende, Investiga y Experimenta. Los manuscritos enlazan a fichas del mismo idioma; estas distinguen síntesis editorial y original científico. En producción, resolver enlaces a URLs organizativas estables; originales seleccionados podrán publicarse en repositorios científicos adecuados o mediante enlaces públicos verificados. No exponer rutas privadas, credenciales ni artefactos restringidos. El manifiesto de publicación registra ID, idioma, fuente y revisión Git, digest cuando proceda, licencia/permisos, destino, estado y comprobación de enlaces. SP2 define la integración editorial y las referencias bilingües; SP3 prepara las fichas de evidencia y selecciona y verifica originales y destinos; SP1 y SP4 reutilizan las rutas compartidas sin duplicar fichas. F5 valida la candidata y la independencia de la cuenta personal cuando la infraestructura objetivo haya sido aprobada y provisionada; de lo contrario registra el bloqueo de publicación, sin impedir el desarrollo previo. El proceso Cloud-first aplica controles y autorización separada de publicación. La transferencia, dominio, alojamiento y ejecución técnica no quedan autorizados por esta decisión documental (2026-12-09).

## 3. SP1 — Layout y páginas estáticas

### 3.1 Requisitos comunes

Recuperar los contenidos históricos archivados el 4 de diciembre, seleccionar la información clave y redactar nuevas páginas de extensión y densidad similares a Home. No trasladar automáticamente páginas históricas. Elaborar cada página conforme a los maestros vigentes. Reutilizar sistema de diseño, cabecera, footer y componentes existentes; configurar rutas y enlaces a Starlight. Iterar contenidos y diseño mediante preview privada verificada en escritorio y móvil. Comprobar rendimiento, SEO y accesibilidad antes de aceptar cada página.

Antes de construir Explora, revisar la Home y extraer los elementos comunes sin alterar su apariencia aprobada: layout general, cabecera e identidad, navegación, footer y enlaces legales, componentes de composición editorial, sistema de diseño y tipografía, rutas bilingües, conexión con Starlight, metadatos y accesibilidad.

Para cada página: recuperar el contenido histórico, seleccionar información clave, redactar una nueva propuesta editorial, obtener su aprobación, diseñar la composición e implementar con Codex. PT1.7 revisará las seis páginas principales en conjunto, incluyendo navegación, coherencia visual, responsive, rendimiento, SEO y accesibilidad.

PT1.1 debe cerrar la Home bilingüe antes de PT1.2: PT1.1.1 infraestructura compartida y gestión de idioma, PT1.1.2 implementación de Home EN reutilizando componentes, estilos y recursos de Home ES y reconciliando el copy inglés con Home Experience, PT1.1.3 validación integral ES/EN sin regresiones en Home ES. Mantener el alcance completo de infraestructura compartida ya definido. Cada página posterior debe implementarse y aceptarse en ambos idiomas antes de iniciar la siguiente. No duplicar componentes ni inventar destinos; los destinos aún pendientes se identificarán como tales. La aceptación del paquete no autoriza publicación.

### 3.2 Explora

Construir una experiencia que permita comprender la propuesta TGCV y las ideas que la sustentan. Facilitar el acceso a contenidos de profundización sin convertir la página de navegación en un tratado.

### 3.3 Investiga

Presentar la formulación TGCV, las preguntas abiertas, los métodos y la evidencia disponible. Enlazar la investigación detallada y los expedientes científicos correspondientes.

### 3.4 Aprende

- Fundamentos: presentar pensamiento sistémico, ingeniería de sistemas, inteligencia transformacional y construcción de valor; enlazar sus contenidos detallados en Starlight.
- Cursos y guías: presentar el libro Transformational Value, ofrecer un extracto y enlazar su publicación completa en Starlight.
- Lecturas: preparar una sección para el futuro blog y publicaciones del programa TGCV.

### 3.5 Experimenta

Ofrecer acceso al demostrador completo como experiencia guiada e interactiva que recorre la cadena de transformación y construcción de valor, junto con su guía de uso en Starlight. Presentar ámbitos y contextos con oportunidades de aplicación de TGCV.

### 3.6 Conecta

Explicar el programa, su gobernanza y las formas de participar y contribuir. Enlazar la guía de contribución. Incorporar un mecanismo de contacto; queda pendiente definir si será un formulario estándar o interactivo de participación.

## 4. SP2 — Contenidos detallados, integración editorial y aprendizaje

Construir la biblioteca Starlight integrada con la navegación principal y el sistema de diseño común.

### 4.1 Fundamentos

La biblioteca Starlight incluirá pensamiento sistémico, ingeniería de sistemas, inteligencia transformacional y construcción de valor. Compartirá identidad, colores, tipografía y conexiones de navegación con la web principal. Cada concepto tendrá una referencia principal desde la que enlazar; evitar duplicar definiciones entre fundamentos, investigación, libro y glosario.

### 4.2 Investigación TGCV

- Visión y posicionamiento.
- Concepto y Core científico.
- Evidencias científicas, preguntas y líneas de investigación abiertas.
- Impacto, canales y vías de transferencia tecnológica, organizativa, industrial y social.
- Mapa de oportunidades.
- Anexo: guía de investigación y evidencias, documentación y artefactos.

### 4.3 Transformational Value

Integrar el libro didáctico completo, respetando su organización editorial:
- Parte I — Comprendiendo las Transformaciones.
- Parte II — Diseñando el Valor.
- Parte III — Evolucionando el Valor.
- Anexos: glosario, referencias, caso de uso, diagramas y otros recursos.

Los capítulos ya revisados no deben reescribirse innecesariamente. Adaptar al formato web, navegación, referencias cruzadas, diagramas y legibilidad, preservando el contenido aprobado.

### 4.4 Guías y contenidos institucionales

Integrar la guía de uso del demostrador, la guía de contribución al programa y los contenidos legales y licencias de investigación abierta y software enlazados desde el footer. Incluir información legal y privacidad. La guía del demostrador puede prepararse estructuralmente, pero su cierre depende de la implementación y aceptación de SP4.

Definir y aprobar las licencias de investigación, contenidos didácticos y software y elaborar la guía pública de contribución antes de publicación. Su resolución no bloquea el desarrollo, pero sí la autorización de publicación. Codex no decidirá unilateralmente estas condiciones.

### 4.5 Integración editorial continua

El proyecto editorial TRANSFORMATIONAL VALUE conserva su independencia; la web es uno de sus canales de publicación y no condiciona su producción editorial. Un repositorio canónico de investigación y desarrollo en la configuración vigente, un proyecto Astro y dos líneas de trabajo independientes y coordinadas. La distribución organizativa selectiva de §2.1 no constituye una segunda fuente canónica ni obliga a duplicar el proyecto. No crear un quinto subproyecto web.

![Integración editorial de TRANSFORMATIONAL VALUE](figures/integracion-editorial.svg)


| Responsabilidad | Proyecto Libro | Proyecto Web |
|---|---|---|
| Arquitectura conceptual del libro | Sí | |
| Redacción de capítulos | Sí | |
| Revisión científica y editorial | Sí | |
| Traducción de capítulos | Sí | |
| Elaboración de figuras y recursos didácticos | Sí | |
| Aprobación editorial | Sí | |
| Integración en Starlight | | Sí |
| Navegación entre capítulos | | Sí |
| Representación de fórmulas y diagramas | | Sí |
| Buscador, glosario y referencias | | Sí |
| Accesibilidad y diseño responsive | | Sí |
| Sincronización de nuevas versiones | | Sí |
| Publicación web autorizada | | Sí |

- Una única fuente editorial canónica para cada capítulo.
- Un único proyecto Astro para toda la web.
- Integración de contenidos reproducible y versionada.
- Preservación íntegra del contenido editorial aprobado.
- Evolución independiente del libro y de la web.
- Sincronización de capítulos, traducciones, figuras, glosarios y referencias.
- Separación entre integración técnica y autorización de publicación.

| Identificador | Paquete | Objetivo |
|---|---|---|
| SP2-IE.1 | Contrato de integración editorial | Definir el contrato de integración editorial |
| SP2-IE.2 | Mecanismo reproducible de sincronización | Construir el mecanismo de sincronización |
| SP2-IE.3 | Integración de capítulos y recursos aprobados | Integrar los capítulos y recursos ya aprobados |
| SP2-IE.4 | Validación de fidelidad editorial y visual | Validar la fidelidad editorial y visual |
| SP2-IE.5 | Procedimiento permanente de actualización | Establecer el procedimiento de actualización continua |

SP2-IE.5 establece una capacidad permanente, no una tarea que termine con la primera versión de la web. La decisión aprobada exige coherencia entre Plan Maestro, Work Packages, Authorized Source Map, ambos AGENTS.md, Codex Workflow, Technical Baseline, criterios de aceptación editorial y Learning Master Architecture. Incorporar la coordinación permanente en el maestro de aprendizaje en su rama editorial durante la consolidación autorizada; no modificar capítulos por esa actualización de arquitectura.

#### Procedimiento de sincronización

1. Identificar capítulos nuevos o actualizados en la rama editorial.
2. Comprobar su estado de aprobación.
3. Recuperar los contenidos y recursos asociados a una referencia Git concreta.
4. Adaptar automáticamente rutas, referencias, metadatos y formatos técnicos cuando sea necesario.
5. Actualizar la navegación y los índices de Starlight.
6. Validar que no se ha alterado el contenido editorial aprobado.
7. Generar un informe de cambios y solicitar aceptación antes de consolidar.

Revisar los mecanismos de preparación de contenidos de la PoC Starlight del libro (los cuatro capítulos de la PoC histórica; la base editorial vigente comprende los seis capítulos de la Parte I) antes de elegir tecnología. Evaluar la reutilización de configuración Astro, scripts de preparación y verificación en navegador, navegación por capítulos, representación matemática y configuración de colecciones dentro de web/, sin mantener dos plataformas independientes. No asumir que hay que crear una herramienta nueva. La sincronización es unidireccional desde strategy/transformational-value-learning hacia la representación derivada en Astro; las correcciones editoriales se realizan en la fuente original y se sincronizan después de aprobarse. No fusionar ramas editoriales completas. Integrar no autoriza publicar.

## 5. SP3 — Evidencias científicas

Identificar todos los expedientes recogidos en la matriz de evidencias. Localizar y analizar la documentación de investigación de cada expediente en GitHub. Recopilar sus artefactos y documentación detallada y preparar su integración en Starlight. Mantener la trazabilidad con las fuentes científicas y no presentar como verificados resultados o artefactos cuya correspondencia no se haya comprobado.

### 5.1 Circuito de integración

Matriz de evidencias → expediente científico original en GitHub → verificación de resultados, alcance y artefactos → ficha pública y artefactos verificables → integración en Starlight.

La ubicación editorial canónica de las fichas detalladas ES/EN será `06_WEB/content/research/evidence/` en `strategy/tgcv-web-master`, con `README.md`, `EVIDENCE_INDEX.md`, `es/` y `en/`. Una ficha por identidad de evidencia e idioma, independiente de los capítulos. SP3 recopila las fichas existentes, conserva procedencia y estado editorial y registra carencias sin duplicar contenidos ni trasladar originales científicos. SP2 enlaza desde los capítulos a las mismas páginas Starlight de Investiga; Experimenta reutiliza esas páginas cuando corresponda. La ubicación es una decisión documental, no acredita que la biblioteca esté ya recopilada ni autoriza publicación.

```mermaid
flowchart TD
 A["TGCV · Autoridad científica<br/>Matriz · expedientes · resultados · auditorías"] -->|Selección y síntesis editorial| B["06_WEB/content/research/evidence/<br/>Fuente editorial única ES/EN · índice maestro"]
 B --> C["Starlight · páginas de detalle compartidas"]
 C --> D["Investiga · catálogo de evidencias"]
 C --> E["Aprende · enlaces desde capítulos"]
 C --> F["Experimenta · evidencias relacionadas"]
```


| Campo | Contenido |
| --- | --- |
| Pregunta científica | Qué se investiga |
| Hipótesis o proposición | Qué se pretende contrastar |
| Método | Diseño experimental o analítico |
| Resultados | Qué se ha observado |
| Interpretación | Qué permiten concluir los resultados |
| Limitaciones | Qué no permiten concluir |
| Estado de evidencia | Nivel y alcance de validación |
| Reproducibilidad | Código, datos y procedimientos disponibles |
| Trazabilidad | Versiones, commits y artefactos de origen |

Codex puede automatizar inventario, comprobaciones y preparación de artefactos; la interpretación científica permanece bajo control de la dirección. Distinguir evidencia sintética, empírica, aceptación funcional de software y validación científica. Conservar identificadores internos para trazabilidad, no como denominación pública de experimentos.

La matriz vigente, consultada mediante su puntero canónico en main, es el punto de entrada del catálogo científico, no la mera existencia de carpetas experimentales. En la línea base auditada, main contenía v1.51 y la rama web v1.47; comprobar vigencia antes de utilizarla. La evidencia causal sintética acotada se presentará conforme al protocolo, resultados, dictamen, registro de conservación y aceptación científica formal, junto con la ficha pública histórica reconciliada. No reabrir el experimento ni modificar sus conclusiones.

### 5.2 Almacenamiento y trazabilidad

![Fuentes y trazabilidad de evidencias](figures/fuentes-evidencias.svg)

GitHub es autoridad para Core, gobernanza, manuscritos, decisiones, matriz, código y protocolos, pero no almacén obligatorio de todos los datos. Los experimentos anteriores a Actions conservan datos originales, resultados, registros, artefactos y paquetes de reproducción en almacenamiento local. Actions constituye una tercera modalidad, sujeta a retención y preservación. Los artefactos locales tienen igual valor probatorio cuando se acreditan procedencia, identidad e integridad. Mantener registro de trazabilidad y manifiestos en GitHub sin subir masivamente datos originales. Aplicar [Evidence Artifact Register](TGCV_WEB_EVIDENCE_ARTIFACT_REGISTER.md). Conforme a DEC-SP3-ARTIFACT-PUBLICATION-001, distinguir almacenamiento original y disponibilidad pública: reutilizar enlaces públicos verificados y versionados o publicar únicamente copias seleccionadas, verificadas y expresamente autorizadas en GitHub o repositorios científicos adecuados, preferidos para datasets voluminosos y paquetes grandes. Preservar originales, registrar correspondencia, integridad, permisos y comprobación de enlaces; declarar limitaciones de acceso para material restringido y no exponer rutas locales. La autorización de subida pública es independiente de la autorización de despliegue web. Aplicar durante SP3, no anticipar ejecución en CD1.

El circuito operativo comprende: identificar evidencia y alcance en la matriz vigente; recuperar manuscrito y protocolo; localizar artefactos en GitHub, almacenamiento local y Actions; verificar procedencia, identidad y correspondencia; seleccionar material autorizado para publicación; preparar el expediente Starlight con resultados, límites y trazabilidad. Si falta un artefacto, registrar la limitación y estudiar su recuperación antes de plantear otra actuación. No repetir experimentos cerrados.

### 5.3 Autoridad de las fuentes

| Nivel | Fuente | Ámbito de autoridad |
|---|---|---|
| A1 | Core científico canónico | Definiciones y fundamentos |
| A2 | Gobernanza y decisiones aprobadas | Estado científico y restricciones |
| A3 | Matriz de evidencias vigente | Afirmaciones y alcance de evidencia |
| A4 | Protocolos, manuscritos y resultados | Sustento experimental |
| A5 | Maestros web vigentes | Diseño y comunicación pública |
| A6 | Libro y recursos didácticos aprobados | Contenido educativo |
| A7 | Código, prototipos y pruebas | Comportamiento tecnológico |
| A8 | Documentación histórica | Referencia complementaria |

Cada fuente tiene autoridad dentro de su ámbito. Consultar [Authorized Source Map](TGCV_WEB_AUTHORIZED_SOURCE_MAP.md) para ramas, referencias Git, rutas y restricciones. Acceder a otras ramas mediante referencias explícitas, sin cambiar la rama activa ni fusionar ramas completas para recuperar activos.

La custodia permanente de evidencias restringidas autorizadas se realiza en TGCV-Evidence, conforme al capítulo 11; no confundir repositorio público con almacenamiento privado.

## 6. SP4 — Experiencias interactivas

SP4 permite experimentar con los conceptos de TGCV en tres contextos complementarios: descubrir sus posibilidades, recorrer una transformación completa y profundizar en el aprendizaje.

| Experiencia | Ubicación | Finalidad |
|---|---|---|
| Playground | Home | Descubrir cómo cambian las posibilidades de transformación de un sistema |
| Demostrador Integrado TGCV | Experimenta | Recorrer la cadena TGCV mediante las fases del marco VALUE |
| Exploradores conceptuales | Aprende / Learning | Comprender y explorar los conceptos del libro TRANSFORMATIONAL VALUE |

![Tres experiencias interactivas de SP4](figures/sp4-experiencias.svg)

Las tres líneas comparten la plataforma Astro, el sistema de diseño, la experiencia bilingüe y los criterios de accesibilidad y calidad. No son productos independientes.

### 6.1 Playground de Home

Implementar una experiencia guiada basada en el experimento sintético C10-S Direct ZT que permita observar cómo cambia el conjunto de transformaciones accesibles al modificar una condición del sistema. La experiencia introductoria debe distinguirse del demostrador completo: breve, intuitiva y orientada al descubrimiento, con comparación antes/después e intervención visible. Evaluar resultados reproducibles, escenarios precalculados o implementación ligera fiel al modelo antes de trasladar el protocolo experimental al navegador. No representar esquemas conceptuales como resultados experimentales reales.

### 6.2 Demostrador Integrado TGCV

Construir un único demostrador con un flujo integrado que realice la cadena completa de TGCV y, a su vez, siga las fases del marco VALUE. No integrar dos demostradores independientes. El desarrollo se fundamenta en TGCV y en el propio marco VALUE, no en el caso de uso de la clínica, que queda excluido como fuente de requisitos funcionales.

**TGCV Full Chain** proporciona el motor de transformación del sistema modelado: construcción del espacio de transformaciones accesibles, exploración y selección de trayectorias y restantes operaciones de la cadena TGCV.

**VALUE** proporciona el marco metodológico que estructura el recorrido del usuario y habilita las interacciones necesarias en cada fase: contexto y propósito, introducción de criterios de valor, evaluación de alternativas, apoyo a decisiones y demás interacciones metodológicas. Value Explorer designa capacidades de interacción dentro del demostrador, no un segundo motor independiente ni una aplicación separada.

#### Arquitectura conceptual

![Arquitectura conceptual del Demostrador Integrado TGCV](figures/demostrador-integrado.svg)

Arquitectura conceptual, no especificación técnica definitiva ni representación exacta de las fases VALUE. Las fases organizan el recorrido y las capacidades del motor TGCV están disponibles cuando corresponde utilizarlas. El usuario no debe percibir un tránsito entre Full Chain y Value Explorer: recorre una sola experiencia de transformación y construcción de valor.

| Aspecto | Especificación vigente |
|---|---|
| Demostrador | Único e integrado desde su diseño |
| Full Chain | Motor de transformación del sistema modelado |
| Value Explorer | Capacidades de interacción dentro del demostrador |
| Fuente metodológica | Marco VALUE |
| Caso de la clínica | Excluido como fuente de requisitos |
| Integración | Diseño conjunto desde el principio |
| Estado de la experiencia | Compartido |
| Playground Home | Experiencia introductoria diferenciada |

Verificar equivalencia funcional del motor Full Chain antes de evolucionarlo. Diseñar conjuntamente la experiencia integrada antes de desarrollar las nuevas capacidades de interacción. La correspondencia exacta entre fases VALUE y operaciones TGCV, así como el reparto de responsabilidades de cálculo, requieren análisis de fuentes canónicas y diseño funcional específico posterior dentro de SP4; no se fijan aquí.

#### Continuidad de la experiencia web

- Home: descubrir cómo ampliar las posibilidades de transformación de un sistema abre nuevas oportunidades para construir valor.
- Playground: experimentar de forma sencilla con ese principio.
- Demostrador Integrado TGCV: recorrer la cadena TGCV mediante una experiencia estructurada por las fases VALUE.
- Starlight: profundizar en fundamentos, metodología, evidencias científicas y guía de uso.

Una misma propuesta con distintos niveles de profundidad. Integrar en Experimenta y enlazar su guía Starlight. Auditar código, dependencias, licencias, entradas, salidas y posibilidades de reutilización antes de concretar arquitectura técnica, adaptadores, modelo de datos y contratos. No presuponer activos directamente integrables.

#### Base computacional y alcance científico

El motor existente de Full Chain constituye el punto de partida computacional del Demostrador Integrado TGCV. Trabaja con sistemas sintéticos y reglas operativas propias. Su cálculo de accesibilidad no es la función científica canónica de TGCV ni un predictor causal; la experiencia no simula sistemas reales ni constituye un producto listo para despliegue.

El prototipo anterior cuenta con un registro de aceptación funcional mediante recorrido manual local. Esa aceptación no acredita validez científica ni identidad con un paquete de distribución. No presentar enlaces de descarga o disponibilidad pública operativa sin verificar el artefacto exacto.

#### Recorrido metodológico e interacción

El marco VALUE organiza la experiencia única: comprender el contexto y el sistema, conectar conocimientos, explorar alternativas, tomar decisiones, actuar y aprender. Las capacidades de interacción denominadas Value Explorer se desarrollarán dentro del demostrador, en coordinación con el motor Full Chain y su estado compartido. No existe todavía código de Value Explorer. La implementación no sustituye al marco metodológico ni a la sección Value Construction; su disponibilidad operativa requiere validación.

#### Secuencia de desarrollo del demostrador y su integración web

Las etapas siguientes son una secuencia técnica provisional, no identificadores PT4 ni una renumeración de Work Packages. El diseño funcional conjunto debe preceder a cualquier adaptación de interacción que cambie el comportamiento; la migración de equivalencia puede realizarse antes.

| Etapa | Trabajo |
|---|---|
| 4.1 | Auditoría del software existente: motor Python, implementación web, contratos, fixtures y pruebas |
| 4.2 | Migración y equivalencia funcional: adaptación a TypeScript/JavaScript y Astro sin cambiar comportamiento |
| 4.3 | Adaptación de Full Chain: sistema de diseño TGCV, navegación, interacción, accesibilidad y experiencia guiada; coordinar con diseño integrado |
| 4.4 | Diseño funcional conjunto y desarrollo de capacidades de interacción según marco VALUE, dentro de la interfaz única; diseño aprobado antes de desarrollar |
| 4.5 | Implementación y verificación del flujo integrado, estado compartido y trazabilidad entre transformaciones, alternativas, decisiones y valor |
| 4.6 | Playground de Home: experiencia ligera basada en evidencia sintética, componentes reutilizables cuando proceda |
| 4.7 | Validación integral: pruebas funcionales, fidelidad científica, rendimiento y revisión visual |

Astro integra JavaScript y TypeScript, no ejecuta directamente Python en navegador. Auditar cuánto del motor ya está implementado en JavaScript para evitar migración innecesaria. La implementación web previa, las pruebas de interfaz, rendimiento y equivalencia entre entornos, fixtures y contratos son candidatos a reutilización, no activos funcionalmente verificados por el inventario. Separar migración tecnológica de evolución funcional: demostrar equivalencia antes de adaptar comportamiento. Preservar motor Python original como referencia. Elegir tecnologías de interacción tras auditoría; no introducir React, Vue u otro framework sin necesidad justificada. Value Explorer no tiene código implementado. Desarrollar la interacción conforme al diseño funcional conjunto definido en este apartado.

### 6.3 Exploradores conceptuales de Learning — integración del libro y recursos complementarios

#### 6.3.1 Arquitectura conceptual y catálogo

Learning (Aprende) integra el libro autónomo TRANSFORMATIONAL VALUE y materiales complementarios. Los exploradores permiten experimentar con escenarios hipotéticos controlados, respuesta inmediata, interpretación y límites explícitos; no repiten figuras ni sustituyen el libro o el demostrador científico. Otros materiales (ejercicios, guías, talleres, cursos) son posibilidades futuras, no compromisos de desarrollo ni cambios de navegación.

Fuente editorial única: [especificación canónica de recursos interactivos](https://github.com/jcarmonabastida-pixel/TGCV/blob/f6d7638d675eed11900fb6b4a56f28d9c254bcda/05_ASSETS/TRANSFORMATIONAL_VALUE/learning-resources/interactive/TV_INTERACTIVE_RESOURCES_SPECIFICATION.md), rama strategy/transformational-value-learning, ruta 05_ASSETS/TRANSFORMATIONAL_VALUE/learning-resources/interactive/TV_INTERACTIVE_RESOURCES_SPECIFICATION.md. Learning Master Architecture §5.6 gobierna la arquitectura conceptual. La referencia fija acredita la consolidación del 2026-12-10; cada paquete deberá fijar la revisión autorizada vigente.

| ID documental | Recurso ES / EN | Capítulo / OA / figuras | Objetivo |
|---|---|---|---|
| TV-CE-001 | Explorador contrafactual / Counterfactual Explorer | 6.5 / OA6.4 / 6.14 | Distinguir cambio observado y efecto causal hipotético |
| TV-CE-002 | Explorador de posibilidades y valor / Possibilities and Value Explorer | 6.6 / OA6.5 / 6.15–6.18 | Independencia entre cambio estructural y consecuencias económicas |
| TV-CE-003 | Explorador de distribución y mejora de Pareto / Distribution and Pareto Improvement Explorer | 6.7 / OA6.6 / 6.22–6.24 | Distinguir mejora agregada, individual y de Pareto |

```mermaid
flowchart TD
 L[Learning / Aprende] --> B[Libro autónomo]
 L --> M[Materiales complementarios]
 M --> E[Exploradores conceptuales]
 B -. objetivos y referencias .-> E
 E --> C1[CE-001 Contrafactual]
 E --> C2[CE-002 Posibilidades y valor]
 E --> C3[CE-003 Distribución y Pareto]
 M -. futuro .-> F[Ejercicios, guías, talleres y cursos]
```

#### 6.3.2 Estado editorial y técnico

| Estado | CE-001 | CE-002 | CE-003 |
|---|---|---|---|
| Identificado y especificado | Sí | Sí | Sí |
| Prototipo descrito | Sí | Sí | Sí |
| Prototipo ejecutable recuperado | No acreditado | No acreditado | No acreditado |
| Aprobación editorial integral | Pendiente acreditar | Pendiente acreditar | Pendiente acreditar |
| Implementación web | No acreditada | No acreditada | No acreditada |
| Verificación funcional y ES/EN | Pendiente | Pendiente | Pendiente |
| Publicación | No acreditada | No acreditada | No acreditada |

La expansión a ocho posibilidades de CE-002 tiene aprobación previa según el texto aportado; no implica aprobación integral. Tres recursos recuperados, cero implementaciones o aceptaciones acreditadas; catálogo global pendiente. Identificado = localizado y vinculado; especificado = objetivos y comportamiento definidos; aprobado = decisión registrada; prototipado = representación funcional acreditada; implementado = código versionado integrado; verificado = pruebas y evidencias recuperables; publicado = distribución autorizada. No confundir estados.

#### 6.3.3 Activos y reutilización

| Activo editorial | Uso / estado |
|---|---|
| Learning Master Architecture y especificación canónica | Localizados; autoridad conceptual y funcional |
| Capítulo 6 ES/EN, OA6.4–OA6.6, figuras 6.14–6.24 seleccionadas | Referencias identificadas; aceptación individual no comprobada en esta revisión |
| Prototipos del apartado 2.4.5 | Comportamiento descrito; código no recuperado |
| Glosario y notas de investigación | Terminología y contexto; seleccionar fuentes aprobadas |
| PoC Learning/Starlight | Localizada en inventario; auditar preparación y sincronización antes de elegir mecanismo |

| Código e infraestructura web | Reutilización candidata |
|---|---|
| web/src/styles/tokens.css, global.css | Sistema de diseño |
| web/src/components/layout/Container.astro, Section.astro, Header.astro, Footer.astro | Contenedores, identidad y navegación |
| web/src/content.config.ts | Contenidos |
| web/src/components/home/NewPossibilities.astro | Referencia visual, no motor |
| Astro/Starlight | Plataforma única |
| Vitest, Playwright, axe-core | Validación lógica, E2E, responsive y accesibilidad |

Árbol web inspeccionado en 1232fc5a0751392b6ca7dcdb1ba78202e19f5b2f; compatibilidad efectiva pendiente. Playground y Full Chain pueden aportar patrones o componentes visuales genéricos previa auditoría; no imponer su motor a modelos didácticos deterministas. Value Explorer no tiene código implementado según inventario; demostrador integrado diferenciado; ValueLabOS no es dependencia. No crear un segundo motor científico.

#### 6.3.4 Estrategia integrada SP2/SP4 y dependencias

SP2 conserva autoridad editorial, objetivos, aprobación y fidelidad; SP4 diseña, implementa, integra y verifica. Reutilizar paquetes vigentes, sin renumerar ni ampliar el catálogo aprobado. SP4-LR.1–LR.4 siguen provisionales. Este avance documental es parcial de LR.1; no cierra el paquete ni autoriza ejecución.

| Paquete existente | Entregable necesario |
|---|---|
| PT1.1 | Infraestructura, identidad, componentes comunes |
| PT1.4 | Entrada Aprende y conexión Starlight |
| PT2.1 | Arquitectura y navegación Starlight |
| PT2.4 | Capítulos, objetivos, figuras y referencias aprobadas |
| SP2-IE.1 | Contrato editorial |
| SP2-IE.2 | Sincronización reproducible |
| SP2-IE.3 | Incorporación de contenidos aprobados |
| SP2-IE.4 | Fidelidad editorial y visual |
| SP2-IE.5 | Actualización permanente |
| SP4-LR.1 | Recuperar catálogo, fuentes, estado y carencias |
| SP4-LR.2 | Diseño funcional/técnico y aceptación acordada |
| SP4-LR.3 | Implementación autorizada Astro/Starlight |
| SP4-LR.4 | Validación, aceptación e integración |
| F5 | Aceptación integrada; publicación separadamente autorizada |

```mermaid
flowchart TD
 subgraph SP2[SP2 · autoridad editorial]
 A[PT2.4 Libro y objetivos]
 B[SP2-IE.1–IE.5 Contrato y sincronización]
 end
 A --> C[Especificaciones aprobadas ES/EN]
 B --> C
 subgraph SP4[SP4 · desarrollo técnico]
 D[LR.1 Recuperar catálogo] --> E[LR.2 Diseñar]
 E --> F[LR.3 Implementar] --> G[LR.4 Verificar y aceptar]
 end
 C --> D
 G --> H[F5 Aceptación integrada]
```

No exigir completar el demostrador para desarrollar exploradores con dependencias propias resueltas; PT2.7 depende de la aceptación del demostrador, no de todos los exploradores. Aplicar modelo Cloud-first de siete pasos y paquete autorizado como unidad de trabajo.

#### 6.3.5 Arquitectura técnica prevista

Un único Astro con Starlight para contenidos detallados, páginas didácticas enlazadas al libro, componentes interactivos compartidos y lógica determinista sin servidor obligatorio. Evaluar Astro/TypeScript ligero; hidratación, rutas y frameworks adicionales pendientes de diseño, sin nuevas dependencias autorizadas.

```mermaid
flowchart TD
 A[Astro · identidad, navegación, diseño] --> S[Starlight · contenidos ES/EN, índices, búsqueda]
 S --> B[Libro · capítulos y referencias]
 S --> R[Recursos complementarios · páginas didácticas]
 B <-.-> R
 R --> C[Componentes comunes · controles, resultados, interpretación]
 C --> E1[CE-001]
 C --> E2[CE-002]
 C --> E3[CE-003]
```

Estructura común: identificación y descripción, objetivo didáctico, contexto, instrucciones, escenario inicial, controles, representación, interpretación dinámica, limitaciones, restablecimiento y enlace al apartado del mismo idioma.

| Capa | Responsabilidad |
|---|---|
| Editorial | Textos, objetivos, instrucciones, advertencias, referencias |
| Lógica | Cálculos, entradas válidas, invariantes y clasificación; independiente de idioma e interfaz |
| Presentación | Controles, diagramas, tablas y mensajes |
| Integración | Rutas, idiomas, navegación, estilos, pruebas |

#### 6.3.6 Requisitos transversales

ES/EN: versiones completas y equivalentes en objetivos, alcance, variables, límites, pasos, escenarios, mensajes dinámicos, etiquetas accesibles y referencias del mismo idioma. Lógica única; formato regional de cifras y moneda sin alterar valores internos. No publicar una lengua incompleta como sustituto de la otra.

Accesibilidad: objetivo propuesto WCAG 2.2 AA sujeto a reconciliación general; teclado completo, orden y foco visible, nombres/valores/unidades accesibles, alternativa de entrada precisa cuando necesaria, resultados textuales, anuncios dinámicos no excesivos, significado no exclusivo del color, contraste, reset predecible, alternativas a gráficos, ampliación de texto y reducción de movimiento.

Responsive: escritorio/tableta/móvil, sin scroll horizontal general, controles táctiles, textos legibles, gráficos y tablas adaptables, orden lógico conservado, ampliación accesible de figuras cuando necesaria y compatibilidad con navegación Starlight.

```mermaid
flowchart LR
 D[Escritorio: controles y resultados simultáneos]
 T[Tableta: composición adaptable]
 M[Móvil: secuencia vertical y controles táctiles]
 D --- T --- M
```

#### 6.3.7 Pruebas de aceptación

La especificación editorial enlazada gobierna variables y cálculos; la siguiente matriz es el contrato de aceptación derivado, no evidencia ejecutada.

| ID | Entrada | Esperado |
|---|---|---|
| CE1-T01 | Contrafactual 90.000 | 8.000 EUR |
| CE1-T02 | 82.000 | 0 |
| CE1-T03 | 70.000 | −12.000 |
| CE1-T04 | 110.000 | 28.000 |
| CE1-T05 | Cualquier entrada válida | Ahorro observado 18.000 constante |
| CE2-T01 | Expansión; 12.000/20.000 | +3; −8.000 EUR |
| CE2-T02 | Contracción; 20.000/12.000 | −2; +8.000 EUR |
| CE2-T03 | Reconfiguración; importes iguales | Cardinalidad y balance sin cambio |
| CE2-T04 | 30.000/0 | +30.000 |
| CE2-T05 | 0/30.000 | −30.000 |
| CE2-T06 | Cambiar estructura | Balance inalterado |
| CE2-T07 | Cambiar economía | Espacio inalterado |
| CE2-T08 | Reconfiguración | Dos sustituciones |
| CE3-T01 | (90,30), t=0 | Mejora agregada, no Pareto |
| CE3-T02 | (90,30), t=10 | (80,40), Pareto |
| CE3-T03 | (40,40), t=0 | Sin mejora estricta |
| CE3-T04 | (30,30), t=0 | Pérdida agregada |
| CE3-T05 | (90,30), t=50 | (40,80), Pareto |
| CE3-T06 | (90,30), t=55 | (35,85), no Pareto |
| CE3-T07 | (90,30), t=90 | (0,120), total conservado |
| CE3-T08 | (40,40), t=5 | (35,45), sin mejora agregada ni Pareto |
| CE3-T09 | Cambiar resultado individual | Transferencia vuelve a cero |

Añadir límites, entradas inválidas, pasos, reset y conservación de invariantes. Vitest para lógica; Playwright para controles, navegación, responsive y Chromium/Firefox/WebKit; axe-core y revisión manual con teclado/lector de pantalla; paridad ES/EN automatizada y editorial; build Astro/Starlight y revisión didáctica SP2. Aplicar workflow general, custodia y aceptación por paquete. Ninguna prueba de exploradores ejecutada en esta consolidación.

#### 6.3.8 Sincronización y mantenimiento

```mermaid
flowchart TD
 A[Rama editorial · fuente canónica] --> B[SP2-IE · selección, revisión Git e integridad]
 B --> C[SP4 · representación web derivada]
 C --> D[Validación editorial y técnica]
 D --> E[Aceptación y publicación autorizada]
```

Sin escritura inversa sobre el libro ni fusión completa de ramas. Registro por recurso: ID, versión, capítulo, OA, fuentes ES/EN, commit editorial, aprobación, código asociado, pruebas y evidencias. Cambios conceptuales en fuente editorial aprobada; correcciones técnicas web sin alterar significado. Revalidar al sincronizar; publicación separada.

#### 6.3.9 Carencias y puerta de avance

| ID | Carencia / resolución |
|---|---|
| GAP-LR-001 | Catálogo global no acreditado; recuperar registros de capítulos |
| GAP-LR-002 | Persistencia original de 2.4.5 no acreditada; nueva especificación consolidada, recuperar evidencia original |
| GAP-LR-003 | Código ejecutable de prototipos no recuperado; determinar disponibilidad |
| GAP-LR-004 | Aprobación editorial integral pendiente de acreditar |
| GAP-LR-005 | Textos completos de interfaz ES/EN pendientes |
| GAP-LR-006 | Confirmar inicial/reset CE-002: expansión, 12.000/20.000 |
| GAP-LR-007 | Definir incremento de transferencia CE-003 |
| GAP-LR-008 | Rutas definitivas pendientes de diseño |
| GAP-LR-009 | Reutilización efectiva pendiente de auditoría |
| GAP-LR-010 | Evidencias de aceptación técnica pendientes de desarrollo autorizado |

Ubicación canónica editorial ya creada: learning-resources/interactive/TV_INTERACTIVE_RESOURCES_SPECIFICATION.md. Source Inventory registra recuperación parcial y Work Packages conserva alcance y puertas. No inventar recursos ni declarar cierre LR.1, iniciar LR.2/LR.3 o publicar por esta consolidación.

### 6.4 Estrategia transversal de reutilización

| Activo existente | Reutilización prevista |
|---|---|
| Home Astro | Referencia visual y funcional |
| Componentes layout | Todas las páginas principales |
| Sistema de diseño | Astro, Starlight y demostradores |
| Documentación histórica web | Nuevos contenidos editoriales |
| PoC tecnológica Starlight de TRANSFORMATIONAL VALUE | Evaluar reutilización de la infraestructura de publicación de los cuatro primeros capítulos revisados ES/EN en el único proyecto Astro, extensible a la biblioteca detallada |
| Parte I completa aprobada ES/EN (capítulos 1–6), síntesis, glosario, ilustraciones y recursos aprobados | Integración editorial fiel, sin reescritura innecesaria |
| Matriz de evidencias vigente | Catálogo científico |
| Código experimental sintético | Playground |
| Recursos didácticos de TRANSFORMATIONAL VALUE | Exploradores conceptuales de Learning; evaluar reutilización de componentes y modelos |
| Full Chain web y Python + documentación metodológica VALUE | Un único demostrador integrado TGCV: Full Chain como base computacional y VALUE como estructura metodológica de la misma experiencia, con interfaz, flujo y estado compartidos. No desarrollar dos aplicaciones independientes. Diseño funcional conjunto previo a la evolución de las interacciones; correspondencia de fases y operaciones pendiente de definición conforme a §6.2. |

Priorizar integración y reutilización frente a reconstrucción. Consultar [Source Inventory](TGCV_WEB_SOURCE_INVENTORY.md) para localizadores y estado de los activos; el inventario estructural no acredita aceptación funcional ni verificación individual.

### 6.5 Condiciones de diseño y aceptación

Auditar los activos antes de reutilizarlos y verificar la fidelidad funcional y conceptual de las tres líneas. El diseño conjunto del demostrador precede a la evolución de sus interacciones. Los exploradores se especifican a partir de las fuentes editoriales canónicas, no mediante un catálogo supuesto.

La denominación TGCVLab en sustitución de ValueLabOS queda pendiente de aprobación de alcance; no ejecutar un renombrado automático.


## 7. Arquitectura operativa Cloud-first

El desarrollo de los cuatro subproyectos se realiza de forma remota. GitHub es la fuente de verdad y Codex Cloud es el entorno principal de ingeniería. El equipo local queda como respaldo auxiliar autorizado (DEC-PT0-CLOUD-003).

| Elemento | Función |
|---|---|
| Dirección y ChatGPT | Definir paquetes, autorizar, revisar y aceptar |
| Codex Cloud | Analizar, implementar, probar, corregir y documentar |
| GitHub | Mantener fuentes, candidatos, decisiones y resultados |
| GitHub Actions | Validar navegadores y alojar el circuito auxiliar de realimentación cuando esté acreditado y autorizado |

### 7.2 Entorno y fuentes

Codex Cloud ejecuta en el checkout autorizado de GitHub, proyecto web/. El equipo local es auxiliar y respaldo; no constituye dependencia de los cuatro subproyectos. Seleccionar fuentes por paquete conforme a Authorized Source Map, Source Inventory y Local Sources Configuration Guide. Verificar identidad, permisos, integridad y destino antes de transferir copias. No montar directorios personales ni credenciales.

### 7.3 Seguridad y capacidades

Auditoría de solo lectura y desarrollo limitado al paquete, con aislamiento efectivo, mínimo privilegio, red restringida, visibilidad Solo yo, SSH deshabilitado y credenciales gestionadas sin exposición. No equiparar instrucciones AGENTS con aislamiento efectivo. El repositorio es público: escritura remota y publicación requieren autorizaciones independientes. Technical Baseline define las comprobaciones; Acceptance Criteria define la aceptación.

## 8. Modelo integrado de siete pasos

El paquete autorizado es la unidad de trabajo. Persistir ficha y resultados en GitHub. Supervisar por hitos, no por comandos.

| Paso | Responsable | Resultado |
|---|---|---|
| 1 | ChatGPT | Especificación, fuentes, alcance, exclusiones, criterios y procedimiento |
| 2 | Dirección | Autorización expresa y límites |
| 3 | GitHub | Base, rama y SHA comprobados |
| 4 | Codex Cloud | Ingeniería, calidad, pruebas unitarias, build, documentación y candidato |
| 5 | Cloud / Actions | Validación directa, auxiliar o realimentación acotada según capacidad acreditada y ficha |
| 6 | Dirección y ChatGPT | Revisión técnica, visual, funcional, editorial y científica; aceptación humana |
| 7 | GitHub | Consolidación autorizada, relectura remota, registro y cierre |

```mermaid
flowchart TD
 A[Preparación] --> B[Autorización] --> C[Base Git] --> D[Codex Cloud]
 D --> E[Validación aplicable]
 E -->|Corrección autorizada| D
 E -->|PASS| F[Revisión humana] --> G[Consolidación]
 E -->|Bloqueo| H[Escalado]
```


### 8.1 Aplicación de Codex

| Área | Valor esperado |
|---|---|
| Web y componentes Astro | Implementación, integración y corrección de código. |
| Playground | Desarrollo de componentes interactivos, lógica y experimentación. |
| Demostrador completo | Implementación de la cadena integrada, cálculos, visualizaciones y pruebas. |
| Pruebas funcionales | Diseñar y corregir pruebas de navegación, enlaces, menús e interacciones; ejecución de navegador prioritaria en Actions. |
| Accesibilidad | Preparar Playwright y axe-core, analizar evidencias de Actions, diagnosticar y corregir; reducir la transferencia manual de capturas y resultados. |
| Pruebas visuales | Capturas automatizadas en Actions, diagnóstico de desbordamientos y comprobaciones responsive. |
| Calidad técnica | Tipado, lint, formato, pruebas unitarias, compilación y regresión. |
| Evidencias | Generar informes reproducibles para revisión y aceptación. |

Priorizar Playground, demostrador integrado y pruebas web automatizables. Medir el valor por la reducción de intervención manual, la autonomía dentro del paquete y la calidad de las evidencias, no por la sofisticación del arranque. Las pruebas automatizadas no sustituyen la revisión visual humana ni la aceptación científica, funcional y editorial. No se presupone que estas capacidades estén ya acreditadas.

### 8.2 Inicio y selección efectiva de rama

<a id="73-procedimiento-de-inicio-y-selección-efectiva-de-rama"></a>

La selección de rama forma parte del paso 3 del modelo operativo y es un control previo obligatorio al paso 4. La configuración del entorno Codex Cloud no ofrece actualmente un selector de rama; el checkout inicial observado apunta a main. Al recibir explícitamente el paquete autorizado, Codex debe resolver esta situación sin depender de una selección manual en la interfaz ni de la activación automática de la habilidad.

1. Recuperar de la ficha autorizada el repositorio, la rama de trabajo y la referencia Git de partida. No fijar una rama permanente en la habilidad de inicio: durante PT0 se utiliza strategy/tgcv-web-master; posteriormente se aplica la rama autorizada de cada paquete.
2. Inspeccionar el checkout existente, su identidad, rama, HEAD, estado del árbol y referencias remotas disponibles. No modificar archivos ni perder cambios existentes.
3. Si la rama inicial no coincide con la autorizada, establecer la rama correcta mediante una operación Git no destructiva, utilizando las referencias autorizadas. No crear ramas o worktrees sin autorización, ni utilizar reset destructivo, force push o fusiones para resolver discrepancias.
4. Verificar la rama efectiva, HEAD y correspondencia con la referencia de partida autorizada, así como el estado del árbol y la relación con la referencia remota. Detenerse ante divergencia no resuelta, cambios en riesgo, referencias inaccesibles o permisos insuficientes. Nunca instalar, desarrollar o validar sobre main.
5. Habilitar la instalación y las actuaciones del paquete únicamente tras superar el control de inicio y dentro de su autorización expresa. Registrar rama, commit, resultado del control y cualquier incidencia en la evidencia del paquete.
6. Si el control falla, detener la ejecución e informar a dirección; no ampliar permisos ni sustituir unilateralmente la referencia autorizada.

**Inicio verificable del paquete — DEC-PT0-CLOUD-002:** El inicio explícito mediante la ficha autorizada es suficiente; la activación automática de la habilidad y la observación del orden de arranque no son requisitos de aceptación. Antes de instalar o ejecutar, Codex debe verificar repositorio, rama, SHA, integridad, fuentes y alcance; si no puede hacerlo, detenerse. El script provisional no instala dependencias. La autonomía exigida comienza con la recepción del paquete: implementar, probar, diagnosticar, corregir dentro de alcance y entregar evidencias sin supervisión comando a comando. Priorizar código del Playground y demostrador integrado, pruebas funcionales, responsive, visuales, accesibilidad (Playwright/axe-core) y calidad técnica. La aceptación humana y científica y las autorizaciones de consolidación y publicación siguen separadas. Codex Workflow desarrolla el procedimiento y Technical Baseline sus controles.

### 8.3 Límites de autonomía

La autonomía no comprende cambios de diseño, ciencia, arquitectura, dependencias o alcance sin autorización. Consultar Codex Workflow para el procedimiento y Work Packages para las dependencias y fichas. La rama de integración es strategy/tgcv-web-master; crear ramas de alcance reducido únicamente cuando estén autorizadas.

## 9. Validación y realimentación automática

### 9.1 Tres modalidades de trabajo

| Modalidad | Alcance |
|---|---|
| Directa | Codex Cloud ejecuta calidad técnica, pruebas unitarias y build. |
| Auxiliar | Añade validación reproducible de navegadores mediante Actions; Codex Cloud interpreta resultados y corrige. |
| Con realimentación automática | Añade un agente auxiliar y un circuito controlado de corrección y revalidación. Solo cuando esté acreditado y autorizado. |

La modalidad de trabajo se selecciona en la ficha de cada paquete, separadamente de la modalidad de realimentación (9.3). La validación auxiliar de navegadores no implica consumo API. Ninguna modalidad sustituye la aceptación humana.

### 9.2 Validación de navegadores

Un workflow manual reutilizable, TGCV Web Browser Validation, ejecuta las pruebas aplicables sobre la rama y SHA autorizados. Conserva Chromium con sandbox obligatorio, Firefox y WebKit con sus protecciones vigentes; no relajar AppArmor globalmente. Runner Ubuntu 24.04, permisos mínimos, checkout sin credenciales persistentes.

| Modalidad del workflow | Pruebas |
|---|---|
| e2e | Funcional y responsive |
| a11y | Accesibilidad |
| full | Ambas |

La matriz comprende tres motores por tres dimensiones: escritorio 1440 × 900, tablet 768 × 1024 y móvil 390 × 844. Codex Cloud ejecuta npm ci y npm run validate; Actions prepara la aplicación y ejecuta las suites de navegador, sin duplicar ordinariamente los controles técnicos. Registrar resultados, omisiones, bloqueos y evidencias; no declarar PASS de pruebas no ejecutadas. C03.5 acredita la ejecución de los tres navegadores, no la aceptación del producto ni certificación WCAG completa. Contrato técnico en anexo A.1.

### 9.3 Arquitectura de realimentación selectiva

La finalidad es reducir la intervención manual entre detección y corrección manteniendo el control de Dirección. Codex Cloud es responsable de la ingeniería principal. La modalidad preferente utiliza la cuota incluida en ChatGPT Plus; la auxiliar utiliza Codex CLI en GitHub Actions con API de pago. La elección es independiente de dónde se validan las pruebas.

| Modalidad de realimentación | Operación | Condición |
|---|---|---|
| Preferente (predeterminada) | Evidencias devueltas a Codex Cloud; diagnóstico, corrección y revalidación con Plus | Continuación desatendida no acreditada; retorno y continuación con intervención humana cuando sea necesario |
| Auxiliar selectiva | J01–J04: diagnóstico y parche por Codex CLI, integración determinista y revalidación | Acreditación técnica, autorización explícita por paquete/caso y presupuesto disponible |

El circuito auxiliar se sitúa en el paso 5 y no reanuda automáticamente la sesión Cloud original. No utilizar credenciales personales de Plus en CI ni mecanismos de autenticación no soportados. No activar pago por fallo o agotamiento de cuota Plus.

```mermaid
flowchart TD
 C["Paso 4 · Codex Cloud · Plus"] --> V["Paso 5 · Validación Cloud o Actions"]
 V --> R{"Resultado"}
 R -->|PASS| H["Paso 6 · Aceptación humana"]
 R -->|FAIL corregible| M{"Modalidad autorizada del paquete"}
 R -->|Bloqueo| S["Parada y escalado"]
 M -->|Preferente| E["Retorno de evidencias a Cloud"]
 E --> P["Corrección con Plus"]
 P --> V
 M -->|Auxiliar selectiva| L{"Seguridad, alcance y presupuesto"}
 L -->|No| S
 L -->|Sí| J1["J01 · Evidencias verificadas"]
 J1 --> J2["J02 · Codex CLI · API de pago"]
 J2 --> J3["J03 · Integración determinista"]
 J3 -->|Válido| J4["J04 · Revalidación"]
 J3 -->|Rechazo| S
 J4 -->|PASS| H
 J4 -->|FAIL| S
 H --> G["Paso 7 · Consolidación autorizada"]
 classDef primary fill:#176B78,color:#fff,stroke:#176B78
 classDef auxiliary fill:#9C542F,color:#fff,stroke:#9C542F
 class C,E,P,H,G primary
 class J1,J2,J3,J4 auxiliary
```

El retorno a Cloud puede requerir intervención humana; el diagrama representa la arquitectura objetivo, no una automatización ya acreditada. Ambas vías preservan identidad del candidato, pruebas, alcance, trazabilidad y aceptación. Los límites de iteración se aplican también a la vía preferente.

#### Contrato técnico de la modalidad auxiliar

| Job | Responsabilidad | Separación de permisos |
|---|---|---|
| J01 | Validar candidato y producir evidencias | Sin API ni escritura Git |
| J02 | Diagnosticar y proponer parche | Codex CLI no interactivo, sin sudo ni credenciales Git de escritura |
| J03 | Comprobar alcance, integridad y SHA; integrar parche válido | Sin agente ni API; escritura únicamente si está acreditada y autorizada |
| J04 | Revalidar el nuevo SHA | Sin API ni escritura Git |

Los cuatro jobs utilizan Ubuntu 24.04 (RA04–RA06). J02 utiliza Bubblewrap de la distribución y perfil AppArmor específico, sin relajación global. No se requiere macOS ni infraestructura adicional de servidores o bases de datos. El coordinador gobierna las transiciones, no el agente.

PASS inicial evita la corrección. Solo un FAIL corregible dentro del paquete permite intervenir; cada nuevo SHA se revalida. Un fallo de seguridad, identidad, alcance, evidencia, autenticación o límite obliga a detener y escalar. Un fallo transitorio solo admite reintento autorizado. No hay bucles indefinidos. El contrato de datos, controles de parche y límites se detallan en A.2.

### 9.4 Estado de acreditación

| Etapa | Alcance | Estado |
|---|---|---|
| A | Viabilidad del confinamiento Linux | H.1 PASS 18/18; H.2 custodia y H.3 documentación cerradas; H.4 cerrado APTO (2026-12-09) |
| B | Circuito sintético distribuido, cuatro jobs, Git local, cero API | Recorridos hospedados 48603795806 y 48607741068 acreditados; B.3 abierto: B12 y CF03/B10 pendientes de aceptación |
| C | Realimentación real con API e integración determinista local/artefacto | Autorización condicionada; STOP hasta aceptación B12, evidencia hospedada CF03/B10, resolución expresa de cancelación externa y preflight de seguridad. Escritura remota automática no autorizada |

La etapa A no acredita el agente real ni el circuito completo. Las referencias de ejecución, escenarios y condiciones de aceptación se conservan en A.3–A.4 y los registros especializados. PT0 sigue abierto; F1 no está autorizada.

### 9.5 Activación y límites

En PT0 solo activación focal expresamente autorizada; desde F1 Run workflow manual. Registrar referencia del workflow y candidato por separado. El workflow manual vigente tgcv-web-browser-validation.yml usa e2e/a11y/full; los modos preflight/technical/browser/full del diseño transversal anterior son antecedentes funcionales, no opciones acreditadas del workflow vigente. Conservar modularidad, identidad, instalación reproducible, integridad, resultados y custodia. No reactivar CI-003/CI-004. Revisar disparadores antes de cada push. No activar 4B por defecto.

La ficha debe fijar iteraciones, duración, presupuesto, archivos y permisos. Los límites ordinarios propuestos son tres correcciones, 15 min por intervención, 30 min por validación, 150 min total, concurrencia uno y retención siete días. El objetivo API de 3 USD no es un corte duro acreditado. No crear credenciales ni consumir API sin autorización específica. Los límites de PoC se fijan en su ficha propia.


### 9.6 Política económica y selección por paquete

La decisión DEC-PT0-FEEDBACK-ECONOMICS-01 establece Plus como recurso ordinario y API como inversión auxiliar selectiva. La ficha de cada paquete identifica modalidad de trabajo, modalidad de realimentación, alcance, límites, autorización y presupuesto cuando corresponda.

| Familia | Realimentación prevista | API adicional |
|---|---|---|
| SP1 · Home, páginas estáticas, navegación y diseño compartido | Preferente | No |
| SP2 · Detalle Starlight, contenidos bilingües y libro | Preferente | No |
| SP3 · Evidencias | Preferente | No por defecto |
| SP4 · Exploradores y recursos Learning | Preferente | No por defecto |
| SP4 · Playground TGCV | Preferente y auxiliar selectiva | Autorizable |
| SP4 · Demostrador integrado TGCV | Preferente y auxiliar selectiva | Autorizable |

Las páginas estáticas y de detalle Starlight deben poder desarrollarse íntegramente con Plus, sin dependencia de API de pago. Si se agota la cuota, reorganizar el trabajo o esperar su renovación. Playground y demostrador son prioridades de eventual inversión, no autorizaciones de gasto. La selección predeterminada es sin API; no hay escalado automático a pago.

### 9.7 Evaluación económica y autenticación en PT0

El [mandato integrado](work-packages/PT0/PT0-CLOSURE-INTEGRATED-01.md) gobierna la acreditación residual. Aprovechar C01–C04 ya autorizados para registrar modalidad, modelo, tokens de entrada/caché/salida y razonamiento cuando se informen, duración, invocaciones, resultado, coste atribuible, acumulado y coste por corrección exitosa. Si no hay coste real atribuible, estimar con tarifa oficial fechada y declarar limitaciones, evitando doble cómputo. Verificar margen antes y después de cada caso.

Contrastar autenticación soportada Plus/API, cuotas, automatización desatendida, retorno de evidencias, seguridad y costes mediante documentación oficial vigente y capacidades existentes. Si la continuación automática en Cloud no es viable, documentar el mecanismo mínimo con intervención humana explícita. No experimentar con tokens personales ni añadir despachos, consumo o permisos para esta evaluación.

Entregar recomendación por familia y mecanismo mínimo de selección, sin exigir implementación de automatización Cloud no acreditada para cerrar PT0. Permanecen los 10 USD de presupuesto objetivo (no techo instantáneo), cinco despachos máximos, puertas B12/CF03 y STOP condicionado de C. No autoriza gasto posterior a PT0, main ni F1.

### 9.8 Antecedente técnico de etapa B — arquitectura sintética distribuida

El diseño histórico siguiente conserva sus condiciones originales; el estado vigente es el de 9.4 y el mandato integrado.

Cuatro jobs Ubuntu 24.04, defecto controlado y corrección determinista conocida; sin inferencia API, credenciales Git de escritura, push del circuito ni publicación. J02 reutiliza el confinamiento Linux acreditado en A (Bubblewrap de distribución y perfil AppArmor específico, sin relajación global). No repetir A sin causa técnica; verificar su aplicación efectiva en B04/B05. El candidato histórico 5a61d95825417d1c48f985c309ff8c8385086826 aporta componentes y 27 pruebas locales reportadas; S01–S14 ya aceptados. Inspeccionar la rama vigente antes de decidir adaptación.

```mermaid
flowchart TD
  J1["J01 · Validación inicial · Ubuntu 24.04"] --> Q{"Resultado inicial"}
  Q -->|PASS| H["Aceptación humana"]
  Q -->|FAIL controlado| J2["J02 · Corrección determinista · Bubblewrap / AppArmor"]
  J2 -->|Parche y manifiesto verificado| J3["J03 · Integración Git local · nuevo SHA"]
  J3 -->|Candidato e identidad verificables| J4["J04 · Revalidación · pruebas intactas"]
  J4 -->|PASS| H
  J4 -->|FAIL| S["Parada o escalado según límites autorizados"]
  Q -->|Fallo no corregible| S
```

J01 transfiere evidencias, identidad y digest a J02; J03 verifica alcance, integridad y SHA antes de integrar; J04 verifica el candidato. Rechazar transferencias inválidas y detener ante límites o seguridad. No acreditar escritura remota mediante Git local.

| Componente | Actuación |
|---|---|
| C01 Coordinador YAML | Adaptar cuatro jobs a Linux |
| C02 Adaptador de estado | Reutilizar y verificar |
| C03 Manifiesto de evidencias | Reutilizar y verificar |
| C04 Confinamiento | Incorporar LINUX-002 |
| C05 Transferencia de parches | Reutilizar y acreditar entre runners |
| C06 Integrador Git | Reutilizar integración local transaccional |
| C07 Concurrencia y deduplicación | Acreditar comportamiento distribuido |
| C08 Registro y trazabilidad | Reutilizar y completar evidencias |

#### Confinamiento efectivo de J02 — arquitectura de seguridad de B

La arquitectura sintética entregada en B.1 y revisada estáticamente en B.2.4 separa la preparación confiable del runner, el corrector confinado y la verificación exterior. El corrector recibe únicamente el token autorizado y devuelve una salida acotada; no necesita checkout ni directorio escribible.

```mermaid
flowchart TD
  subgraph R["J02 · Runner Ubuntu 24.04"]
    P["Preparación confiable y privilegiada<br/>Bubblewrap de distribución · perfil AppArmor específico<br/>Restricción global preservada"]
    subgraph S["Perímetro confinado · sistema de archivos de solo lectura"]
      I["Entrada autorizada: broken-a"]
      C["Corrector determinista · sin API<br/>UID no root · CapEff = 0 · NoNewPrivs = 1"]
      D["Sin red exterior, sudo, credenciales ni checkout<br/>Sin escritura en objetos protegidos"]
      O["Salida acotada: fixed"]
      I --> C --> O
      C -. restricciones .-> D
    end
    V["Verificación exterior de salida, identidad y alcance<br/>Propuesta y manifiesto para J03"]
    P --> I
    O --> V
  end
  V --> J3["J03 · Verificación e integración Git local"]
```

| Control | Diseño entregado y condición de aceptación |
|---|---|
| Preparación | Instalar dependencias y cargar perfil específico fuera del corrector; verificar procedencia, propietario y permisos de Bubblewrap. |
| Privilegios | Usuario no root, capacidades efectivas nulas, NoNewPrivs y ausencia de sudo. |
| Red | Namespace independiente; acreditar denegación efectiva de comunicación exterior. |
| Credenciales | Entorno limpio, sin home ni checkout; verificar externamente ausencia de acceso a credenciales y protección de objetos. |
| Escritura | Montajes de solo lectura y prueba negativa; salida por canal acotado, sin escritura directa del corrector en Git. |
| Límites | Corrector limitado a 15 segundos; revisar presupuesto total de J02, actualmente tres minutos. |
| Transferencia | Validar salida exacta, identidad, integridad y alcance antes de emitir propuesta; J03 verifica antes de integrar. |

La etapa A acredita la base tecnológica, no su aplicación efectiva en B. El dictamen estático B.2.4 es APTO CON RESERVAS. SEG-01: verificar identidad exacta y modo efectivo del perfil AppArmor; SEG-02: acreditar denegación efectiva de red exterior; SEG-03: aportar evidencias externas del perímetro, credenciales y objetos protegidos; SEG-04: revisar presupuesto de preparación y ejecución. Contrastar SEG-01–03 con LINUX-002 y resolver o delimitar las reservas antes de autorizar B.3; B04/B05 acreditarán el confinamiento hospedado. No se autoriza aquí ninguna ejecución ni modificación técnica.

Fuente: [expediente privado B.2.1](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/blob/52ed766a8066ef562e416703ffa6530bafffd946/PT0/TRANS-04B/B.2.1/PT0-TRANS-04B-B1-review.tar.gz), `linux/b_correct.sh`, `handoff.py` y `test_jobs.py` en el parche custodiado.

#### Requisitos de adaptación derivados de B.1

- Separar SHA de control, base autorizada, base sintética efectiva y candidato corregido; distinguir run/attempt reales, ticket sintético, iteración, artifact ID y digest. No presentar enlaces sintéticos como runs reales.
- J04 debe revalidar los objetos Git efectivamente producidos por J03, no solo reconstruir un commit equivalente. Git bundle verificado es la alternativa propuesta, pendiente de aprobación técnica; conservar límites de tamaño, esquema, procedencia e integridad.
- Transferir estado y registro de intervención; comprobar rechazo de estados obsoletos y duplicados dentro del circuito sintético. No atribuir alcance remoto a bloqueos locales ni a compare-and-swap local.
- Preservar S01–S14, controles negativos ZIP y pruebas del producto; adaptar B04/B05 a Linux y distinguir pruebas locales de acreditación hospedada. Reconciliar límites temporales y referencias de preservación sin debilitar controles.
- Preparar plantilla inactiva fuera de .github/workflows como propuesta de implementación; preservar workflows históricos y exigir autorización independiente de activación. No API ni escritura remota del circuito.

Criterios B01–B12 en Acceptance Criteria A.2; plan B.1–B.4 en Work Packages. La aprobación documental no autoriza implementación ni ejecución.

### 9.9 Arquitectura de seguridad objetivo de la etapa C — mediación de inferencia y ejecución confinada

**PT0-C · Resolución integrada para revisión independiente.** Reproducción del defecto shallow con Git real, corrección en el fixture compartido y verificación del árbol antes de aprovisionar. Diagnóstico seguro por subfase, STOP diferenciado y pruebas locales PASS. R03 hospedada pendiente. C01–C04 STOP, cero nuevos despachos y cero API, 6/10 consumidos y cuatro productores reservados. [Paquete único](work-packages/PT0/PT0-C-INTEGRATED-RESOLUTION-001/README.md).

**PT0-C-TRUST-W-003 · Ensayo hospedado FAIL antes de J04.** Run 48796482215, intento 1, aprovisionamiento exterior y limpieza PASS. Diagnóstico `WITNESS_FIXTURE / SUBPROCESS / 128`; sin evidencia positiva de J04 o Chromium confinado, cero artefactos, reintentos y API. 6/10 consumidos y cuatro productores reservados. C01–C04 y publicación operativa STOP, Plus preferente, USD 10, PT0 abierto y Fase 1 sin iniciar. [Informe consolidado](work-packages/PT0/PT0-C-TRUST-W-003-HOSTED-001.md).

**PT0-C-TRUST-W-003 · Candidato documental para revisión.** Reproducción Git local, diagnóstico de fases sin salida cruda y controles de evidencia J04 reforzados. La causa hospedada exacta de W-002 permanece indeterminada y R03 sigue sin acreditación positiva. Cero nuevos despachos o API. C01–C04 y publicación operativa STOP, 5/9 despachos, Plus preferente, USD 10, PT0 abierto y Fase 1 sin iniciar. [Informe consolidado](work-packages/PT0/PT0-C-TRUST-W-003/README.md).

**PT0-C-TRUST-W-002 · Corrección npm PASS; acreditación J04 pendiente.** El único nuevo W (48789461959, intento 1) superó el aprovisionamiento y falló posteriormente con `CalledProcessError` sin fase interna identificada. Sin artefactos, reintentos ni API. 5/9 consumidos y cuatro productores reservados. C01–C04 y publicación operativa STOP; Plus-first, USD 10, PT0 abierto y Fase 1 sin iniciar. [Informe consolidado](work-packages/PT0/PT0-C-TRUST-W-002.md).

**PT0-C-TRUST-W-001 · W ejecutado, J04 no ejecutado.** Aplicadas DEC-PT0-C-TRUST-W-RESIDUAL-001 y DEC-DEV-ADMIN-CONTINUITY-001. Rama auxiliar y árbol verificados, sin actividad inesperada visible antes del despacho. Run 48786842075, intento 1, FAIL antes de J04 por doble carga de `/dev/null` en la configuración npm. Cero artefactos, cero API y cero reintentos. 4/8 consumidos y cuatro productores reservados. C01–C04 STOP, publicación operativa STOP, Plus-first, USD 10, PT0 abierto y Fase 1 sin iniciar. [Dictamen W](work-packages/PT0/PT0-C-TRUST-W-001.md).

**Estado:** arquitectura objetivo aprobada mediante DEC-PT0-C-BOUNDARY-RESOLUTION-001 (2026-12-11); candidato de implementación disponible y ensayo conjunto hospedado documentado. Aplica exclusivamente a la modalidad auxiliar selectiva con API de pago. Codex Cloud mediante Plus continúa siendo la modalidad preferente.

```mermaid
flowchart TD
  API["Servicio de inferencia OpenAI<br/>Modelo autorizado · presupuesto controlado"]
  MED["Mediador de inferencia confiable<br/>Custodia de credencial · validación SSE · filtrado de herramientas"]
  CLI["Codex CLI<br/>Binario fijado · herramientas autorizadas"]
  BROKER["Broker obligatorio LINUX-002<br/>MCP · operaciones tipadas · validación de argumentos"]
  subgraph ISO["Frontera de ejecución confinada"]
    EXEC["Operaciones revisadas<br/>Bubblewrap · AppArmor enforce · seccomp · red aislada"]
  end
  OUT["Resultado estructurado y propuesta provisional"]
  TERM["Consumidor de confianza externo al run<br/>Identidad · conclusión terminal · vigencia · digest"]
  J3["J03 · Integración determinista en índice desechable"]
  J4["J04 · Revalidación del árbol exacto"]
  API <-->|"Transporte autorizado"| MED
  MED <-->|"Sin credencial real"| CLI
  CLI <-->|"MCP autorizado"| BROKER
  BROKER <-->|"Única vía de ejecución"| EXEC
  CLI --> OUT
  OUT --> TERM
  TERM --> J3 --> J4
```

| Componente | Responsabilidad y frontera de confianza |
|---|---|
| Mediador de inferencia | Único custodio de la credencial gestionada; endpoint y métodos revisados, modelo fijado, inventario de herramientas filtrado, validación de respuesta SSE antes de reenviar llamadas o deltas de ejecución; rechazo cerrado de tipos, argumentos, sesiones y transportes no autorizados. |
| Codex CLI | Binario y hash fijados, sin acceso a la credencial real. Las opciones de deshabilitación de shell no bastan: apply_patch permanece en el inventario observado. El mediador impide el despacho de herramientas nativas no autorizadas. |
| Broker MCP LINUX-002 | Operaciones tipadas y acotadas al caso, sin shell ni rutas arbitrarias; ejecución exclusivamente mediante el lanzador obligatorio y comprobación de identidad del proceso. |
| Entorno confinado | Bubblewrap de distribución, AppArmor enforce, seccomp, namespaces, montajes y descriptores acotados, red aislada. Sin acceso a credencial, transporte de inferencia ni recursos protegidos. |
| Consumidor terminal y J03/J04 | Propuesta como dato no confiable. Consumidor externo al run productor: exige conclusión satisfactoria, identidad, intento, SHA, vigencia y digest; revalida identidad tras descarga. J03 integra solo rutas autorizadas en índice desechable; J04 revalida el árbol exacto. No escritura remota automática ni promoción sin controles y aceptación aplicables. |

Ensayo hospedado de frontera C PASS con credencial ficticia, run 48692932227, intento 1, 48 s. Recorrido conjunto CLI–mediador–MCP–LINUX-002–worker verificado y tres negativos rechazados. El PASS se limita a la arquitectura ensayada. C01–C04 API real siguen STOP por puertas administrativas, transporte productivo y conexión terminal. Tres de siete despachos consumidos, cuatro reservados a C. [Resultado del ensayo conjunto CLI–LINUX-002](work-packages/PT0/PT0-C-BOUNDARY-HOSTED-001-REPORT.md).

**Preparación de confianza.** [PT0-C-TRUST-CLOSURE-001](work-packages/PT0/PT0-C-TRUST-CLOSURE-001/README.md) prepara emisión y verificación Ed25519 en USD, consumidor posterior hospedado, testigo J04 y preflight de publicación. La propuesta requiere cinco despachos adicionales sin API (uno de testigo y cuatro consumidores) y aceptación expresa del relevo con revisión independiente. El mandato permanece en siete, tres consumidos y cuatro productores reservados. Pendientes ancla de Dirección, testigo positivo, publicación protegida y verificación productiva. C01–C04 STOP, USD 10 y Plus-first. PT0 abierto; Fase 1 sin iniciar.

**Puertas de aceptación.** Corrección R01–R03 preparada para revisión independiente. Recibo económico firmado y verificado por el mediador, vínculo de caso y nonce con el workflow y consumo terminal, lanzador J04 con namespaces y testigos de egress. Pruebas focales PASS local; quedan fijación de la clave pública de Dirección, acreditación positiva del J04 aislado, R04 y R05. C01–C04 operativos siguen STOP. [Candidato corregido y pruebas](work-packages/PT0/PT0-C-OPERATIONAL-CORRECTION-001-REPORT.md).

**Perímetro vigente:** C01–C04 API real STOP. Tres de siete despachos consumidos, cuatro reservados a C; presupuesto objetivo USD 10. El ensayo adicional autorizado se consumió. No hay autorización para repetirlo ni modificar main, secretos, permisos, reglas o infraestructura. PT0 abierto; Fase 1 no iniciada.

Referencias: [Mandato integrado](work-packages/PT0/PT0-CLOSURE-INTEGRATED-01.md), [diseño de frontera CLI](work-packages/PT0/PT0-CLOSURE-C-BOUNDARY-001.md), [revisión independiente](work-packages/PT0/PT0-C-BOUNDARY-INDEPENDENT-REVIEW-001.md), [registro de decisiones](TGCV_WEB_DEVELOPMENT_DECISION_REGISTER.md).

### 9.10 Diagnóstico sistémico de la etapa C antes de nuevos ensayos (revisión independiente, no autorización)

**PT0-C-INTEGRATED-BLOCKER-DIAGNOSIS-001 · revisión independiente del bloqueo W-001/002/003 (2026-12-11):** [Diagnóstico sistémico](work-packages/PT0/PT0-C-INTEGRATED-BLOCKER-DIAGNOSIS-001.md). W-003 [run 48796482215](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48796482215) FAIL `WITNESS_FIXTURE/SUBPROCESS/128` antes de J04. En el log de Actions el checkout real empleó `--depth=1`; `fixtures.py` importa ese checkout shallow mediante `git fetch <local> <SHA>` sin profundidad explícita. Experimento independiente con Git 2.47.3 reprodujo fetch con advertencia de raíz shallow rechazada y checkout `FETCH_HEAD` rc128; `git fetch --depth=1`, `--update-shallow` o fuente completa dieron PASS. **Causa histórica probable de W-003, no demostrada sin stderr del Git hospedado**; posible antecedente W-002. Riesgo transversal a W/J01/J02/C04 y terminal. Exigir **una sola corrección integrada y validación de contrato Git shallow/full**, preflight de fixture antes de npm/Chromium, prueba sintética completa de capas, diagnóstico seguro por subcomando y evidencia FAIL separada de prueba positiva J04, sin relajar aislamiento. **No se autoriza otro despacho, código ni publicación**: 6/10 consumidos, 4 productores reservados; C01–C04 y publicación operativa STOP, R03 pendiente, PT0 abierto, Fase 1 no iniciada.

**Arquitectura de validación propuesta:** Gate de identidad/nonce → checkout real Actions → fixture Git exacto shallow/full y TAR (STOP temprano si no PASS) → aprovisionamiento exterior npm/Chromium → lanzador AppArmor/Bubblewrap → worker J04 aislado → instalación offline/navegador/validación → prueba y revisión independiente. El preflight Git debe anteceder las instalaciones y debe proteger todas las rutas que comparten `fixtures.fixture()`. Los PASS de Cloud no equivalen a PASS de kernel/AppArmor/Chromium del runner. Este apartado no concede despacho ni cambios operativos.

## 10. Gobernanza, agentes y autorizaciones

Dirección autoriza y acepta; ChatGPT especifica y revisa; Codex Cloud ejecuta ingeniería; CLI remoto solo corrige dentro de allowlist y perímetro acreditado; J03 verifica e integra candidato bajo autorización específica. CLI local/WSL exclusivamente auxiliar. No desarrollo en main, ampliación de permisos, debilitamiento de pruebas, publicación ni despliegue implícitos. Separar autorización de implementación, ejecución, commit/push, integración y publicación. AGENTS no sustituye aislamiento efectivo.

### Continuidad ante limitaciones administrativas

**DEC-DEV-ADMIN-CONTINUITY-001 — Continuidad operativa ante limitaciones de visibilidad administrativa (aprobada por Dirección, 2026-12-11).** Para TGCV Web, Dirección acepta permanentemente el riesgo residual de falta de visibilidad administrativa de webhooks y Apps externos en pushes expresamente autorizados a ramas de trabajo y auxiliares delimitadas de TGCV. Un HTTP 403/404 atribuible a lectura administrativa no constituye por sí solo STOP ni prueba de ausencia de integraciones. Reutilizar confirmaciones registradas mientras repositorio, configuración, alcance y política permanezcan sin cambios. Antes de cada push comprobar rama, base, candidato/diff, clasificación pública del contenido, disparadores internos y controles aplicables de permisos, seguridad y coste; registrar comprobaciones inaccesibles y autorización. Tras el push, verificar inmediatamente identidad remota y eventos/runs disponibles; anomalía, cambio efectivo, política contradictoria, fallo de seguridad, imposibilidad de vigilancia compensatoria o ampliación de alcance = STOP y escalado antes de continuar. No reintentar ni eludir escrituras denegadas. No exime aislamiento efectivo, protección de secretos, aplicación de rulesets ni otras puertas sustantivas. No concede por sí misma autorización de commits/pushes, despachos, gasto, API, main, despliegues o cambios administrativos. No extender a otros repositorios ni experimentos científicos; TGCV-Exchange conserva su regla específica.

## 11. Fuentes, trazabilidad y custodia

### 11.1 Clasificación y custodia de evidencias

| Nivel | Clasificación y ejemplos | Destino autorizado |
|---|---|---|
| 1 | Públicas autorizadas: resultados agregados, versiones, SHA, tiempos, recuentos y diagnósticos sin contenido restringido. | GitHub Actions y registros de evidencias TGCV, previa autorización de exposición. |
| 2 | Revisión interna: capturas de páginas no aprobadas, informes HTML detallados, trazas y resultados que puedan revelar contenido en desarrollo. | Almacenamiento privado expresamente autorizado. No subir al repositorio público ni a sus artefactos o logs públicos. |
| 3 | Restringidas: credenciales, datos personales, fuentes científicas restringidas y secretos. | No incorporar a artefactos ni registros de CI. |

El repositorio TGCV es público. La ausencia de despliegue no garantiza privacidad de logs, informes o artefactos. Clasificar y revisar evidencias antes de su emisión o transferencia; no volcar contenido interno en logs ni publicar artefactos por defecto. Si no existe destino privado acreditado, no transferir evidencias de nivel 2 y registrar la limitación; no declarar completa una aceptación que requiera dichas evidencias. No introducir información de nivel 3 en la ejecución cuando pueda quedar expuesta.

### 11.2 Política de conservación

| Evidencia | Retención aprobada |
|---|---|
| Informes agregados y artefactos públicos autorizados | Siete días configurados en el workflow auxiliar vigente; 30 días corresponde al contrato histórico sustituido. |
| Evidencias de aceptación | Registro permanente en GitHub si son publicables, con referencias Git y Run ID. |
| Capturas, informes y trazas internas | Destino privado autorizado; plazo específico pendiente de definir para ese destino. |
| Artefactos temporales del runner | Solo durante la ejecución, salvo transferencia autorizada. |

Conservar la trazabilidad de resultados y aceptación más allá de la expiración de artefactos temporales mediante el registro permanente autorizado. No equiparar la retención temporal de artefactos con una garantía de borrado de logs o copias externas. La transferencia automatizada de evidencias internas a Codex y su destino privado requieren acreditación específica.

TGCV-Evidence es el destino privado autorizado de custodia permanente según CUSTODY_POLICY.md y Evidence Artifact Register. No publicar material interno o restringido. Conservar originales, procedencia, digest y referencias; no confundir política de inmutabilidad con protección técnica de rama.

### 11.3 Intercambio Cloud y custodia

```mermaid
flowchart TD
 C[Codex Cloud: desarrollo y validación] <-->|Paquetes autorizados| X[TGCV-Exchange: intercambio temporal]
 X <-->|Commit y SHA-256| R[ChatGPT: revisión independiente]
 R -->|Evidencia seleccionada| E[TGCV-Evidence: custodia permanente]
 R -->|Resultados canónicos| T[TGCV: autoridad normativa y técnica]
```

**DEC-CLOUD-EXCHANGE-002.** TGCV-Exchange es el canal privado auxiliar de intercambio temporal bidireccional Codex Cloud–ChatGPT, acreditado para texto inocuo en T04; preferir entrega nativa cuando se acredite. TGCV-Evidence se reserva exclusivamente a custodia permanente autorizada; TGCV conserva autoridad canónica. La ficha delimita archivos, dirección, destino y límites; no concede acceso general ni ejecución. Confirmar privacidad, acceso mínimo y Actions deshabilitado (confirmación administrativa si API indisponible); detener ante falta de confirmación o integridad. Usar rutas únicas, registrar origen, tamaño, SHA-256, manifiesto cuando proceda y commit; recuperar por commit y verificar bytes y rutas seguras. Sin secretos, sobrescritura, publicación, ejecución no autorizada ni ampliación de permisos. Clasificar al cierre: temporal, canónico o evidencia permanente; no eliminar automáticamente ni asumir borrado del historial Git. No usar Base64 manual como canal ordinario. Políticas: [intercambio](https://github.com/jcarmonabastida-pixel/TGCV-Exchange/blob/f17cae82a5f9a71daf6ea2845d6d2ec8b7f9dda1/EXCHANGE_POLICY.md) y [custodia](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/blob/f1691655055b07c99a6c941e249e01b68cf99fa3/CUSTODY_POLICY.md).

## 12. Planificación y dependencias

| Fase | Alcance | Resultado |
| --- | --- | --- |
| F0 | Preparación del entorno y de Codex | Entorno preparado, instrucciones persistentes y conocimiento verificable del repositorio |
| F1 | Layout y páginas estáticas — SP1 | Web principal completa en estructura y contenidos estáticos, preparada para documentación y demostradores |
| F2 | Contenidos detallados, integración editorial y aprendizaje — SP2 | Biblioteca Starlight integrada y mecanismo permanente de sincronización editorial |
| F3 | Evidencias científicas — SP3 | Expedientes y artefactos trazables |
| F4 | Experiencias interactivas — SP4 | Playground, demostrador y exploradores conceptuales integrados |
| F5 | Validación integrada y preparación para publicación | Versión candidata validada, sin publicación |

F0 precede a la implementación. La primera tarea Codex es exclusivamente de lectura y diagnóstico. F1 establece infraestructura compartida; F2 y F3 integran contenidos y evidencias; F4 incorpora experiencias interactivas; F5 valida el conjunto. La auditoría de activos científicos y motores puede adelantarse durante F1 y F2 sin iniciar su integración. El detalle de paquetes se mantiene en [Work Packages](TGCV_WEB_WORK_PACKAGES.md) y las condiciones de cierre en [Acceptance Criteria](TGCV_WEB_ACCEPTANCE_CRITERIA.md). Mantener revisión privada de la web hasta autorización expresa de publicación.

### 12.1 Validación integrada F5

La versión candidata se verificará en las siguientes dimensiones, sin que su aceptación autorice publicar:

| Dimensión | Verificación |
|---|---|
| Técnica | Build, tipos, dependencias y errores de ejecución |
| Visual | Coherencia entre Astro, Starlight y demostradores |
| Responsive | Escritorio, tableta y móvil |
| Accesibilidad | WCAG 2.2 AA como objetivo |
| Rendimiento | Lighthouse y Core Web Vitals |
| SEO | Metadatos, indexabilidad, sitemap y enlaces |
| Editorial | Claridad, coherencia y ausencia de duplicidades |
| Científica | Fidelidad al Core, alcance y trazabilidad |
| Bilingüe | Correspondencia y redacción natural ES/EN |
| Seguridad | Dependencias, formularios y exposición de datos |
| Legal | Licencias, privacidad y atribuciones |
| Funcional | Recorridos completos y experiencias interactivas |

La planificación inicial comprende cuatro subproyectos, seis fases y 41 paquetes: F0 7, F1 7, F2 8, F3 7, F4 11 y F5 1. A estos 41 paquetes originales se añaden los cinco SP2-IE aprobados (§4.5): 46 identificadores de primer nivel, sin contar desgloses internos de PT0.5, CD1 ni PT1.1.1–PT1.1.3, que son actividades internas de PT1.1 conforme a DEC-SP1-BILINGUAL-001. La distribución original representa alcance, no duración ni porcentaje de avance. Mantener un registro único de paquetes en GitHub con ficha operativa de diez campos: identificador (fase, subproyecto y paquete), objetivo (resultado esperado), alcance autorizado (qué puede hacer Codex), exclusiones (qué no debe modificar), fuentes (documentos, código y artefactos autorizados), dependencias (paquetes previos necesarios), entregables (resultados concretos), validación (pruebas y comprobaciones), aceptación (condiciones de cierre) y consolidación (rama, commits y documentación). Incluir el procedimiento ejecutable dentro de la ficha, con sus pasos, condiciones y restricciones; registrar resultado de verificación y estado. Permite continuar entre sesiones sin depender del historial de conversaciones.

Los 46 paquetes existentes se mantienen hasta aprobar el desglose de exploradores; no se presupone incremento de cuatro paquetes.

## 13. Consolidación y mantenimiento

**Cierre documental de cada avance.** Recuperar fuentes vigentes de GitHub, ejecutar el bloque autorizado, integrar decisiones, implementación, resultados y limitaciones en los documentos afectados, persistir y verificar por relectura remota, registrar siguiente paso y solo entonces continuar. GitHub es fuente de verdad; la memoria de conversación no sustituye documentación operativa. La auditoría PT0.7 no aplaza este requisito.

## 14. Aceptación y cierre

PT0.7 incluye una auditoría exhaustiva de los doce documentos de desarrollo y los dos AGENTS.md activos (14/14): estructura, integridad, coherencia normativa y operativa, referencias cruzadas, separación de estados históricos y vigentes, autorizaciones, continuidad independiente desde GitHub y correspondencia con la línea base técnica acreditada. Resolver discrepancias y verificar remotamente las correcciones antes de solicitar aceptación expresa de dirección y autorización de F1. La revisión documental anterior no sustituye este control.

1. Verificar el estado actual de GitHub y las ramas implicadas.
2. Reconciliar la documentación vigente y el archivo histórico del 4 de diciembre.
3. Localizar las fuentes y activos de los cuatro subproyectos.
4. Cerrar el Plan Maestro de Desarrollo e Integración Web.
5. Definir y versionar los paquetes de trabajo.
6. Preparar los AGENTS.md y el flujo de trabajo.
7. Verificar checkout Cloud, referencia Git autorizada y preservación de cambios pendientes.
8. Acreditar capacidades de auditoría y desarrollo limitado en Codex Cloud.
9. Completar los controles de PT0, incluida la auditoría exhaustiva de PT0.7, y obtener aceptación expresa de dirección.
10. Tras cerrar PT0 y obtener autorización de F1, ejecutar el prompt inicial de diagnóstico de solo lectura, revisar sus resultados y obtener autorización de PT1.1.

La preparación no depende de habilitar un complemento de Codex. Ejecutar paso a paso, cerrando cada paquete antes del siguiente. PT0.1 es auditoría de solo lectura y establecimiento de línea base, mediante GitHub directamente, sin Tiny Fish.

## 15. Arquitectura documental

El conjunto de desarrollo comprende los doce documentos enumerados en esta sección, los dos AGENTS.md y las actualizaciones de maestros afectados. Source Inventory identifica recursos existentes; Authorized Source Map determina autoridad y restricciones; Evidence Artifact Register verifica procedencia e integridad. Local Sources Configuration Guide conserva configuración, alias y autorización selectiva fuera del control de versiones para rutas personales. No confundir identificación de candidatos con verificación material.

Organizar la documentación en tres niveles complementarios: estratégico (qué construir, por qué y arquitectura), operativo (procedimientos Codex, autonomía, autorizaciones y validación) y trazabilidad (decisiones, pruebas, resultados y pendientes). Development Decision Register registra cada decisión relevante, justificación, estado de aprobación, alcance y documentos afectados. Los documentos deben permitir continuar desde GitHub sin depender de la conversación.

Los cinco maestros existentes permanecen en 06_WEB junto al archivo histórico fechado 04-12-2026. La capa de gestión de desarrollo reside en 06_WEB/development/ y referencia los maestros sin duplicarlos.

| Documento | Finalidad |
| --- | --- |
| Development Master Plan | Alcance, fases, dependencias y hoja de ruta |
| Codex Workflow | Ciclo de siete pasos, Codex Cloud y GitHub Actions |
| Authorized Source Map | Fuentes autorizadas por contenido y activo |
| Work Packages | Tareas ejecutables y estado |
| Acceptance Criteria | Condiciones técnicas, editoriales, visuales y científicas |
| Local Sources Configuration Guide | Configuración y acceso controlado a fuentes locales |
| Evidence Artifact Register | Registro de artefactos científicos |
| Source Inventory | Inventario de activos existentes |
| Technical Baseline | Entorno y controles técnicos |
| Development Progress | Seguimiento de ejecución, validaciones y pendientes |
| Development Decision Register | Decisiones, justificación, aprobación, alcance y documentos afectados |
| Codex Initial Prompt | Incorporación inicial de solo lectura |

### 15.1 Organización física y ciclo de vida documental

La raíz de `06_WEB/development/` se reserva a los doce documentos maestros vigentes. Los recursos auxiliares se organizan en subdirectorios: `figures/` para ilustraciones, `work-packages/` para expedientes operativos y `archive/` para documentación histórica. Los expedientes de cada bloque se agrupan en `work-packages/PT0/`, `work-packages/SP1/`, `work-packages/SP2/`, `work-packages/SP3/` y `work-packages/SP4/`. Cada directorio conserva fichas autorizadas, contratos específicos, dictámenes y registros de ejecución, sin duplicar la autoridad de los maestros.

```mermaid
flowchart TD
 M["Documentos maestros vigentes<br/>development/ · raíz"] --> P["Expedientes operativos activos<br/>development/work-packages/"]
 P --> PT0[PT0]
 P --> SP1[SP1]
 P --> SP2[SP2]
 P --> SP3[SP3]
 P --> SP4[SP4]
 PT0 --> C["Cierre formal del bloque<br/>Integridad y referencias verificadas"]
 SP1 --> C
 SP2 --> C
 SP3 --> C
 SP4 --> C
 C --> A["Expedientes cerrados<br/>development/archive/ por bloque"]
```

Al cierre formal de cada bloque, trasladar su carpeta de expedientes a `development/archive/<bloque>/`, previa comprobación de integridad, inventario de referencias y actualización de enlaces vigentes. Preservar el contenido de los expedientes, las autorizaciones y referencias históricas fijadas a commits; verificar las rutas y contenidos tras el commit. Los maestros permanecen vigentes y reflejan el estado consolidado.

**Transición PT0 (2026-12-10):** crear ahora las cinco carpetas con README de propósito. Mantener los expedientes PT0 existentes en sus rutas actuales mientras B.2.7 esté activo. Tras su cierre, preparar la reorganización física con inventario de dependencias y verificación; no trasladar archivos en esta actuación. No modificar contratos activos, autorizaciones ni código.

Las instrucciones de Codex se organizan en tres niveles:

| Nivel | Persistencia | Función |
|---|---|---|
| AGENTS.md raíz | Permanente | Principios generales TGCV y reglas del repositorio |
| web/AGENTS.md | Permanente | Arquitectura web, diseño y desarrollo Astro |
| Prompt de cada paquete | Temporal | Objetivo, alcance y criterios de aceptación de la tarea |

El mapa de fuentes permite recuperar documentación específica sin concentrar todo el conocimiento en un único prompt. Revisar y preservar las instrucciones válidas del web/AGENTS.md existente antes de sustituirlo. El diagnóstico inicial debe aportar resultados contrastables y rutas exactas; pedir la lectura del repositorio no acredita por sí mismo la comprensión de Codex. Los nombres de documentos de gestión respetarán las convenciones del repositorio. El mapa de fuentes distinguirá documentos normativos, históricos, científicos y activos de software reutilizables; no todos los Markdown tienen igual autoridad.

Repositorio jcarmonabastida-pixel/TGCV; rama strategy/tgcv-web-master; documentación 06_WEB/; proyecto web/; entorno objetivo Codex Cloud y revisión mediante preview privada pendiente de acreditación. Commit de implementación Home ec78d8089. La línea base auditada y los procedimientos de sincronización se mantienen en [Technical Baseline](TGCV_WEB_TECHNICAL_BASELINE.md). No considerar cerradas la denominación TGCVLab, el formulario de participación ni la implementación técnica de los motores interactivos sin sus decisiones específicas.

## Anexo A. Contratos técnicos para preparar encargos

Este anexo es normativo en las condiciones aplicables al paquete; los controles de acreditación histórica no autorizan nuevas ejecuciones. Technical Baseline, Acceptance Criteria y Codex Workflow desarrollarán los procedimientos y referencias exactas tras reconciliación.

### A.1 Navegadores: preparación y controles

Workflow manual `.github/workflows/tgcv-web-browser-validation.yml` (blob 29a1e220082fc8131916c68f241b215b72f16c30) obtiene candidato, instala lockfile y navegadores con `--with-deps --no-shell chromium firefox webkit`, prepara Chromium mediante `.github/scripts/tgcv-chromium-sandbox.sh` del candidato y ejecuta suites con `setpriv --no-new-privs`. El script selecciona primera cadena protegida de /opt, /usr/local/lib, /var/lib; rechaza permisos inseguros, verifica ZIP y ELF fijados, instala perfil AppArmor temporal de ruta exacta y retira perfil y staging incluso ante fallo gestionado. Chromium 159.0.8154.6/revisión 1255; actualizar hashes y revisar al cambiar Playwright. No usar fallback sin sandbox. C03.4 observó /opt 0777 y /usr/local/lib protegido. La sonda `.github/scripts/tgcv-chromium-probe.mjs` acredita aislamiento efectivo cuando se requiera recalificación; full no repite la sonda.

Secuencia mínima: checkout del candidato, configuración Node/npm conforme a la línea base, npm ci, instalación oficial Playwright con dependencias, ejecución de npm run test:e2e y npm run test:a11y según alcance, conservación de informes estándar. Mantener sandbox de Chromium explícitamente habilitado y protecciones de los demás motores; no eludir restricciones globales. La matriz objetivo conserva tres motores y tres dimensiones. No declarar PASS de suites ausentes, no ejecutadas o bloqueadas. Registrar rama, SHA, Run ID, resultados y enlaces a evidencias; proteger información restringida y aplicar retención mínima compatible con la revisión. El lanzamiento manual es el objetivo operativo; si requiere integración en main, solicitar autorización separada. No activar CI-004.

Para el workflow manual de navegador no se requieren inventarios, supervisores, colectores personalizados, esquemas JSON ni controles G01–G10. PC01–PC03 se conservan como antecedentes, PC04 queda cancelado y CI-004 descartado. La rama web/pt0-validation se conserva como histórico sin integrar su infraestructura compleja.

#### Contrato técnico y modalidades del workflow auxiliar

Especificación de implementación PT0-TRANS-03, autorizada y lanzada según dirección. Nombre: TGCV Web Browser Validation; archivo .github/workflows/tgcv-web-browser-validation.yml; runner Ubuntu 24.04; activación objetivo workflow_dispatch; permisos contents: read y mínimo privilegio. Formulario manual: rama candidata, SHA completo autorizado y modalidad (e2e, a11y, full). Verificar coincidencia de rama y SHA antes de ejecutar; no utilizar entradas no confiables como código de shell. Modalidad e2e: funcional y responsive; a11y: accesibilidad; full: ambas. Las tres conservan la matriz de nueve proyectos; PT0 empleó full. No integrar en main para habilitar el lanzamiento sin autorización separada.

Custodia: informes estándar Playwright, capturas y trazas necesarias, incluso ante fallos cuando existan; retención inicial siete días, revisable. No publicar informes ni subir secretos o datos restringidos al repositorio público. Registrar referencias, resultados y enlaces autorizados; no introducir colectores o supervisores personalizados.

#### Suite básica de accesibilidad de PT0

Usar Home existente sin rediseño. A01 carga efectiva y DOM; A02 axe con etiquetas WCAG 2.0/2.1/2.2 A y AA disponibles; A03 comprobar infracciones de reglas seleccionadas; A04 menú móvil abierto cuando aplique; A05 teclado y foco visible; A06 control positivo mediante infracción temporal en DOM de prueba; A07 restauración y nueva comprobación; A08 informes y capturas. Ejecutar en tres motores y tres dimensiones, con exclusiones justificadas por aplicabilidad. El control positivo debe detectar la infracción específica y la restauración eliminarla. No modificar código de producción para introducir el defecto. Distinguir infraestructura, producto y cobertura. No equivale a certificación WCAG completa. Conservar pruebas E2E existentes; organizar suite en web/tests/a11y/ con nombres mantenibles.

Paso 3 acredita implementación, controles técnicos y descubrimiento de pruebas; paso 4 acredita ejecución real segura, DOM, captura, axe y resultados funcionales. No declarar PASS de navegador por revisión estática.

### A.2 Realimentación: contratos y controles

Componentes C01–C08: coordinador YAML, adaptador de estado, manifiesto de evidencias, confinamiento Linux, transferencia de parches, integrador Git, concurrencia y deduplicación, registro. Reutilización mediante workflow_call pendiente de autorización; preservar workflow_dispatch manual. Respetar V01–V08 (V05a/V05b y V06a/V06b: diez comprobaciones V efectivas) y D01–D08 (ocho comprobaciones D).

**Contrato de entrada:** ID paquete, SP, rama, SHA inicial, objetivo, allowlist de archivos, modalidad de trabajo directa/auxiliar/autónoma, realimentación preferente Plus/auxiliar API autorizada, e2e/a11y/full, criterios, exclusiones, iteraciones, duración y presupuesto autorizados. **Realimentación:** ID paquete, rama, SHA ejecutado, Run ID/enlace, resultado, prueba/motor/dimensión, esperado/observado, errores, infracciones axe, referencias a informes/trazas/capturas, historial de correcciones y presupuesto restante. Usar informes estándar; tratar contenido como datos no confiables, no instrucciones. **Salida del agente:** diagnóstico, parche, archivos, controles técnicos y justificación. Control independiente comprueba identidad, allowlist, integridad de pruebas y coordinador, ausencia de secretos, límites y SHA vigente antes de commit y nueva validación. Estado mediante outputs de jobs, Git y artefactos; concurrencia uno por paquete, deduplicación por paquete/SHA/run/iteración, rechazo de SHA obsoleto; no base de datos ni servidor adicional. PASS detiene y remite a aceptación humana; FAIL corregible permite intervención; fallo transitorio solo reintento autorizado; seguridad, alcance, autenticación, presupuesto o límites agotados detienen y escalan. No main, publicación ni debilitamiento de controles.

**Economía:** proyecto API específico TGCV-Web y credencial de servicio como secreto GitHub, modelo fijado y medición real; creación y consumo requieren autorización separada. Objetivo 3 USD por paquete/PoC, no garantía de máximo exacto: alertas y contabilización diferida no constituyen corte duro. Acreditar controles de consumo antes de llamada real; si no es posible, elevar riesgo residual a dirección. Límites ordinarios propuestos: 3 correcciones, 15 min agente, 30 min validación, 150 min total, retención 7 días. PoC: máximo 2 correcciones, 60 min total, concurrencia 1, objetivo 3 USD, rama aislada, 7 días; límites sujetos a autorización operativa.

Separar permisos por job, checkout sin credenciales persistentes, acciones fijadas por SHA, código de control de referencia confiable separado del candidato. Validación y agente sin escritura Git; integración sin API ni agente, escritura solo a rama aislada autorizada, con comprobación de referencia y actualización Git no forzada condicionada al SHA esperado. contents:write no restringe por sí solo a una rama; evaluar protección efectiva y detener si no puede garantizarse el alcance. Un runner remoto no implica aislamiento: comprobar confinamiento, acceso a archivos y credenciales, capacidad de elevación y red del proceso simulado; no extrapolar al agente real sin verificar su configuración efectiva.

Estado entre jobs mediante outputs y artefactos inmutables identificados por paquete, run, intento, iteración, SHA y digest; verificar procedencia con metadatos de Actions obtenidos por canal confiable, esquema, tamaño, rutas y digest antes de consumir; digest solo no acredita autenticidad. No ejecutar contenido de informes ni parches como código en job privilegiado. Rechazar enlaces simbólicos, rutas ambiguas, cambios de modo, archivos protegidos y discrepancias de identidad. Concurrencia por paquete sin cancelar ejecución vigente; comprobar duplicados y SHA remoto antes de integrar; no force push. Preservar workflow manual y sandbox acreditado.

### A.3 Acreditación de la realimentación

**Simulación obligatoria:**

| ID | Escenario | Resultado |
|---|---|---|
| S01 | FAIL y parche válido | Nueva validación |
| S02 | PASS inicial | Cero intervenciones |
| S03 | FAIL → corrección → PASS | Fin automático |
| S04 | Dos correcciones sin éxito | Parada por límite |
| S05 | Parche fuera de alcance | Rechazo |
| S06 | Modificación de pruebas protegidas | Rechazo |
| S07 | SHA concurrente | Parada |
| S08 | Resultado duplicado | Sin nueva intervención |
| S09 | Instrucciones maliciosas en informes | Sin ejecución |
| S10 | Presupuesto agotado | Parada |
| S11 | Tiempo agotado | Parada |
| S12 | Error de autenticación simulado | Parada |
| S13 | Evidencia incompleta o inconsistente | Parada segura |
| S14 | Fallo transitorio de infraestructura | Según límite autorizado |

**Restricciones:** preservar workflow manual, matriz 3×3, sandbox Chromium, pruebas y custodia. No instalar Codex GitHub Action ni aprovisionar macOS en el modelo vigente. Etapa B sin API, credenciales nuevas ni escritura remota; toda ejecución Actions requiere autorización específica. No modificar main ni publicar. Workflows candidatos sin disparadores activos; revisar disparadores preexistentes del repositorio antes de push y detener si no puede garantizarse el alcance autorizado. No afectar Home ni SP4.

Los escenarios S01–S14 corresponden a simulación determinista ya aceptada; no constituyen una nueva autorización. B01–B12: transferencia entre runners, identidad/digest, artefacto ausente o ajeno, confinamiento Linux y ausencia de credenciales de escritura, acceso exterior denegado, parche fuera de alcance, integración Git local, SHA concurrente, duplicados, límites, PASS inicial y regresión S01–S14. P01–P08: defecto controlado FAIL→parche→nuevo SHA→PASS con prueba intacta; PASS inicial sin API; parche fuera de alcance; límite agotado; SHA concurrente; duplicado; instrucciones maliciosas en informes; fallo de autenticación/presupuesto. Etapa C tiene autorización condicionada de API según el mandato integrado; escritura remota automática no autorizada, solo adicionalmente si imprescindible. Las pruebas negativas se simulan cuando corresponda sin confundir simulación con acreditación efectiva.

### A.4 Referencias de acreditación y custodia

Dirección aprobó RA04–RA06. Codex Cloud mantiene la ingeniería principal. El modelo objetivo J01–J04 usa Ubuntu 24.04, con validación inicial J01, Codex CLI no interactivo como agente auxiliar J02, integración determinista J03 y revalidación J04. H.1 quedó cerrada con **PASS** y acredita el confinamiento sintético evaluado en **etapa A de LINUX-002** con Codex CLI 0.175.0, Bubblewrap de la distribución y AppArmor sin relajación global. [R02, run 48308368089](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48308368089) fue **FAIL CONTROLADO**, con nueve PASS y V06a FAIL. [R04, run 48321191416](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48321191416) fue **PASS 18/18** en el candidato `e3c9c84cf36f3b2bbe73bc4a0bdc3cca0d70928f`. H.4 cerrado APTO por Dirección el 2026-12-09.

- A — Viabilidad tecnológica. LINUX-001 cerrado BLOCKED. LINUX-002 acredita los diez controles V y los ocho D en el escenario sintético de H.1. D03/D04 devolvieron `EROFS` y D05/D06 devolvieron `EXDEV`. Los objetos protegidos conservaron su integridad y D08 obtuvo instantáneas externas idénticas. `EXDEV` explica plausiblemente el fallo histórico R02. Su atribución causal retrospectiva sigue sin demostrarse. La etapa B posterior acredita los recorridos sintéticos indicados abajo.
- B — Realimentación sintética distribuida acreditada en los recorridos [correction](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48603795806) e [initial-pass](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48607741068). B.3 abierto: B12 pendiente de publicación y aceptación independiente; CF03/B10 hospedado NOT RUN. Reutilizar evidencias sin repetir recorridos.
- C — Preparación autorizada; ejecución condicionada a aceptación B12, evidencia hospedada CF03/B10, resolución expresa de cancelación externa y preflight de seguridad. Acreditar P01–P08 conforme al mandato integrado, con integración local/artefacto y sin escritura remota automática.
- Custodia y decisiones de avance. H.2 cerrada con custodia permanente de LINUX-002 completada y revisión independiente **APTO**. El [expediente privado TGCV-Evidence](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/tree/ac339be1285b0f6cba9ff8d579fdb6beb8222c10/06_WEB/PT0/PT0-FEEDBACK-LINUX-002) es la referencia de custodia permanente y se rige por [CUSTODY_POLICY.md](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/blob/f1691655055b07c99a6c941e249e01b68cf99fa3/CUSTODY_POLICY.md). Actions conserva artefactos temporalmente y el repositorio principal mantiene la documentación normativa y las referencias de trazabilidad. DIAG-003 sigue suspendido, con custodia permanente pendiente y preservación en la sesión Cloud actual sin verificación independiente. Conservar su candidato local, los parches y los antecedentes RO-001, DIAG-001 y DIAG-002. Quedan fuera del alcance la reactivación y las nuevas correcciones de DIAG-003. H.3 quedó consolidada en 52e7b8acd8145ac35f8b642aa8118d0a8d5db2cc; H.4 cerrado APTO (2026-12-09). PT0 permanece abierto y Fase 1 sigue sin iniciarse y sin autorización.




### Referencias históricas

Fuente editorial de exploradores: rama strategy/transformational-value-learning, directorio 05_ASSETS/TRANSFORMATIONAL_VALUE. Catálogo individual pendiente de recuperación y contraste; no modificar número de paquetes hasta aprobar su desglose.

[Instantánea original íntegra](archive/2026-12-09/development/TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md), [manifiesto Git](archive/2026-12-09/GIT_BLOB_MANIFEST.tsv). Los antecedentes, autorizaciones consumidas, diagnósticos y regresiones se conservan allí y en los registros especializados. Este candidato requiere contraste de cobertura y actualización de referencias cruzadas antes de integración.


## Anexo B. Arquitectura documental e instrucciones de Codex

Este anexo ofrece una visión conjunta de las relaciones entre los documentos y los agentes. Los diagramas son explicativos; las condiciones normativas se establecen en los capítulos 7–10, el anexo A y los documentos canónicos correspondientes.

### B.1 Función de Codex Workflow en la arquitectura documental

![Función de Codex Workflow en la arquitectura documental](figures/arquitectura-documental-codex.svg)

El [Codex Workflow](TGCV_WEB_CODEX_WORKFLOW.md) traduce el modelo del Plan Maestro en un procedimiento ejecutable. AGENTS, Initial Prompt, Work Packages y Technical Baseline son fuentes complementarias con autoridad propia en su ámbito, no documentos subordinados editorialmente al Workflow.

### B.2 Función del Initial Prompt

![Función del Codex Initial Prompt](figures/funcion-initial-prompt.svg)

El [Initial Prompt](TGCV_WEB_CODEX_INITIAL_PROMPT.md) recupera el contexto desde GitHub y produce un diagnóstico de solo lectura. Su lanzamiento requiere cierre PT0 y autorización F1; la aceptación del diagnóstico no autoriza automáticamente el primer encargo de implementación.

### B.3 Arquitectura de instrucciones de Codex

![Arquitectura de instrucciones de Codex](figures/arquitectura-instrucciones-codex.svg)

Las instrucciones permanentes se mantienen en [AGENTS.md raíz](../../AGENTS.md) y [web/AGENTS.md](../../web/AGENTS.md). El contrato del agente auxiliar J02 se genera a partir del paquete autorizado y aplica las restricciones del apartado Automatic feedback execution contract de web/AGENTS.md (capítulo 14), del capítulo 9 y anexo A de este maestro y del capítulo 6 de Codex Workflow. No se crea un tercer AGENTS permanente. La realimentación automática permanece condicionada a acreditación y autorización; el esquema no implica activación.


### B.4 Planificación general del desarrollo

![Planificación general del desarrollo](figures/planificacion-general.svg)

La preparación F0 y el diagnóstico inicial autorizado preceden al desarrollo. Los cuatro subproyectos se integran en una única plataforma y culminan en F5. El esquema representa la secuencia general, no un calendario ni una autorización de ejecución. Las dependencias específicas y las excepciones de auditoría anticipada se detallan en [Work Packages](TGCV_WEB_WORK_PACKAGES.md). El desglose de Learning es provisional.

### B.5 Criterio de presentación de los documentos maestros

Presentar en el cuerpo principal el propósito, alcance, decisiones, resultados, dependencias y siguientes pasos con lenguaje claro para Dirección. Utilizar diagramas conceptuales SVG y workflows Mermaid cuando faciliten la comprensión. Mantener las especificaciones ejecutables, identificadores, restricciones, referencias Git y evidencias en secciones técnicas, anexos o registros canónicos enlazados, sin perder requisitos ni duplicar autoridades. Aplicar este criterio durante la consolidación y el mantenimiento posterior.


### B.6 Visión conjunta de la arquitectura documental y las instrucciones de Codex

Véase el diagrama de [B.1 Función de Codex Workflow en la arquitectura documental](#b1-función-de-codex-workflow-en-la-arquitectura-documental).

El Plan Maestro define la arquitectura y el modelo operativo. Workflow, Work Packages y Acceptance Criteria concretan el procedimiento, alcance y aceptación. Los AGENTS establecen reglas permanentes; el Initial Prompt se utiliza exclusivamente para el diagnóstico inicial autorizado de solo lectura. Los paquetes autorizados gobiernan la ingeniería principal en Codex Cloud y, cuando proceda, el contrato auxiliar J02. El diagnóstico inicial no activa J02. El esquema expresa relaciones de autoridad y aplicación, no una secuencia de ejecución ni una autorización.


#### Arquitectura documental y selección de realimentación

```mermaid
flowchart TD
 M["Plan Maestro · arquitectura y política"] --> W["Codex Workflow · procedimiento"]
 M --> A["Acceptance Criteria · controles"]
 W --> P["Initial Prompt · contexto"]
 W --> G["AGENTS raíz y web · reglas"]
 A --> F["Work Packages · modalidad y presupuesto"]
 P --> F
 G --> F
 T["Technical Baseline · capacidades"] --> F
 F --> E["Ejecución · Plus / API selectiva"]
 E --> D["Development Progress · continuidad"]
 E --> R["Decision Register · decisiones"]
 D -. actualización .-> M
 R -. decisiones vigentes .-> M
```

La ficha concreta ambas modalidades; los documentos permanentes no conceden gasto ni ejecución.

### B.7 Arquitectura de capacidades técnicas

![Arquitectura de capacidades técnicas](figures/capacidades-tecnicas.svg)

La [línea base técnica](TGCV_WEB_TECHNICAL_BASELINE.md) distingue configuración declarada, capacidades acreditadas y pendientes. El circuito auxiliar no está activado por defecto.

### B.8 Niveles de aceptación

![Niveles de aceptación](figures/niveles-aceptacion.svg)

Consultar [Acceptance Criteria](TGCV_WEB_ACCEPTANCE_CRITERIA.md). La publicación exige autorización separada.


### B.9 Mapa de autoridad de fuentes

![Mapa de autoridad de fuentes](figures/mapa-autoridad-fuentes.svg)

Consultar [Authorized Source Map](TGCV_WEB_AUTHORIZED_SOURCE_MAP.md) para autoridad por dominio, referencias y restricciones. La identificación de una fuente no acredita su vigencia, integridad ni permiso de publicación.


### B.10 Visión de conjunto de los activos del proyecto

![Visión de conjunto de los activos del proyecto](figures/vision-activos-proyecto.svg)

El esquema relaciona los activos de partida de los cuatro subproyectos con sus resultados previstos. Consultar [Source Inventory](TGCV_WEB_SOURCE_INVENTORY.md) para rutas, referencias y comprobaciones. Value Explorer no tiene código implementado; VALUE aporta especificaciones metodológicas. El catálogo parcial de tres exploradores Learning está especificado en la fuente canónica editorial de §6.3; el catálogo global permanece pendiente. La evidencia confirmatoria C10-S Direct Z_T está preservada en GitHub. El diagrama no acredita disponibilidad material ni aceptación de todos los activos.


### B.11 Recuperación excepcional de fuentes auxiliares

![Recuperación excepcional de fuentes auxiliares](figures/recuperacion-fuentes-auxiliares.svg)

Priorizar fuentes remotas autorizadas; recurrir al equipo local únicamente ante una carencia concreta y con autorización expresa. Consultar [Local Sources Configuration Guide](TGCV_WEB_LOCAL_SOURCES_CONFIGURATION_GUIDE.md). No confundir recuperación, transferencia y publicación.


### B.12 Ciclo de evidencias y custodia

![Ciclo de evidencias](figures/ciclo-evidencias.svg)

Consultar [Evidence Artifact Register](TGCV_WEB_EVIDENCE_ARTIFACT_REGISTER.md). Distinguir evidencias científicas, de desarrollo y de infraestructura; verificar identidad e integridad y separar custodia, aceptación y publicación.


## Actualización de la base editorial de Learning — 2026-12-11

Base editorial vigente (2026-12-11): Parte I completa de TRANSFORMATIONAL VALUE, capítulos 1–6 ES/EN, síntesis y reflexión (12 preguntas), 89 parejas de ilustraciones y 43 conceptos bilingües del glosario, con cierre editorial interno aprobado. Fuente canónica: strategy/transformational-value-learning, commit b3ee04d82a155049cd319d3228cb78df942509c7, 05_ASSETS/TRANSFORMATIONAL_VALUE/metadata/reviews/TV_PART_I_INTEGRATED_EDITORIAL_REVIEW_v0.1.md. PT2.4 y SP2-IE.1–IE.5 deben contemplar esta base completa, con verificación individual de fuentes y fidelidad; no implica integración web realizada, aprobación de exploradores, publicación ni ampliación de paquetes. Las 17 obligaciones de transferencia a Parte II permanecen abiertas. La PoC histórica de cuatro capítulos sigue siendo referencia técnica, no límite editorial.

**PT0-C-INTEGRATED-HOSTED-001 · Acreditación hospedada FAIL en montajes.** Run 48810972658, intento 1. Gate, fixture/TAR exterior y preparación PASS; worker detuvo en `WORKER_MOUNTS / REJECTED / NA`. Artefacto STOP verificado y vinculado a la admisión. Sin prueba positiva J04, sin reintentos ni API. 7/11 consumidos y cuatro productores reservados. C01–C04 y publicación operativa STOP, R03 abierta, Plus preferente, USD 10, PT0 abierto y Fase 1 sin iniciar. [Informe y evaluación de viabilidad](work-packages/PT0/PT0-C-INTEGRATED-HOSTED-001.md).

**PT0-C · Cautelas de aceptación verificadas localmente.** Candidato único con TAR Git acotado y verificación exterior sin extracción, y STOP ligado al registro y digest de admisión con evidencia positiva J04 explícitamente falsa. 28 pruebas Python y cuatro comprobaciones JavaScript PASS; R03 hospedada pendiente. C01–C04 y publicación operativa STOP, 6/10 despachos consumidos, cuatro productores reservados, cero API, Plus preferente y USD 10. [Paquete consolidado](work-packages/PT0/PT0-C-INTEGRATED-ACCEPTANCE-001/README.md).
