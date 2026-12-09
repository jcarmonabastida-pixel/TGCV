# TGCV — Plan maestro de desarrollo e integración web

## Modelo vigente de realimentación — RA04–RA06 (2026-12-09)

Dirección aprobó RA04–RA06. Codex Cloud mantiene la ingeniería principal. El modelo objetivo J01–J04 usa Ubuntu 24.04, con validación inicial J01, Codex CLI no interactivo como agente auxiliar J02, integración determinista J03 y revalidación J04. H.1 quedó cerrada con **PASS** y acredita el confinamiento sintético evaluado en **etapa A de LINUX-002** con Codex CLI 0.175.0, Bubblewrap de la distribución y AppArmor sin relajación global. [R02, run 48308368089](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48308368089) fue **FAIL CONTROLADO**, con nueve PASS y V06a FAIL. [R04, run 48321191416](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48321191416) fue **PASS 18/18** en el candidato `e3c9c84cf36f3b2bbe73bc4a0bdc3cca0d70928f`. El cierre formal H.4 está pendiente.

Aplicar permisos mínimos, comprobar el SHA y el alcance autorizado, separar las credenciales, respetar las reglas V01–V08 y los límites de ejecución autorizados, y exigir aceptación humana final. Cada etapa se revisa y acepta antes de avanzar. Las autorizaciones de ejecución, consolidación y publicación permanecen separadas. La acreditación de la etapa A mantiene vigentes todas estas condiciones.

### Plan operativo 4B vigente
- A — Viabilidad tecnológica. LINUX-001 cerrado BLOCKED. LINUX-002 acredita los diez controles V y los ocho D en el escenario sintético de H.1. D03/D04 devolvieron `EROFS` y D05/D06 devolvieron `EXDEV`. Los objetos protegidos conservaron su integridad y D08 obtuvo instantáneas externas idénticas. `EXDEV` explica plausiblemente el fallo histórico R02. Su atribución causal retrospectiva sigue sin demostrarse. La decisión inmediata es el cierre formal H.4.
- B — Realimentación sintética distribuida pendiente de autorización propia. Ejecutar cuatro jobs Ubuntu sin API, con un defecto controlado, resultado inicial FAIL, transferencia de evidencias, corrección determinista, integración Git local, nuevo SHA y revalidación final PASS. Reutilizar B01–B12 adaptando B04/B05 a Linux. La integración Git local y la acreditación de escritura remota operativa son hitos distintos.
- C — Realimentación real pendiente. La inferencia mediante API y la escritura Git remota operativa siguen sin acreditarse. Acreditar P01–P08, protección efectiva de API y red, límites y escritura remota restringida antes de operar de forma autónoma.
- Custodia y decisiones de avance. H.2 cerrada con custodia permanente de LINUX-002 completada y revisión independiente **APTO**. El [expediente privado TGCV-Evidence](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/tree/ac339be1285b0f6cba9ff8d579fdb6beb8222c10/06_WEB/PT0/PT0-FEEDBACK-LINUX-002) es la referencia de custodia permanente y se rige por [CUSTODY_POLICY.md](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/blob/ac339be1285b0f6cba9ff8d579fdb6beb8222c10/CUSTODY_POLICY.md). Actions conserva artefactos temporalmente y el repositorio principal mantiene la documentación normativa y las referencias de trazabilidad. DIAG-003 sigue suspendido, con custodia permanente pendiente y preservación en la sesión Cloud actual sin verificación independiente. Conservar su candidato local, los parches y los antecedentes RO-001, DIAG-001 y DIAG-002. Quedan fuera del alcance la reactivación y las nuevas correcciones de DIAG-003. Las correcciones editoriales H.3 están autorizadas y su revisión y publicación siguen pendientes. PT0 permanece abierto y Fase 1 sigue sin iniciarse y sin autorización.

### Antecedente LINUX-002 · Registro manual D.3 (2026-12-09)

D.3 integrada con autorización expresa de Dirección. El registro manual usa la misma ruta en ambas ramas. `main` en `b77a2f8e169aa7adc503778dd464888b600fd81b` contiene el registrador inerte y `web/pt0-feedback-poc` en `c833cd0555876dbea88fa883b8f37281c4e34452` contiene la copia íntegra de R02. En D.3 su ejecución requería autorización independiente. El resultado posterior de R02 figura en el estado vigente. [Workflow registrado](https://github.com/jcarmonabastida-pixel/TGCV/actions/workflows/tgcv-web-feedback-linux-002.yml).

### Antecedente LINUX-001 · Cierre y transición a Bubblewrap

**2026-12-09 · Etapa A — PT0-FEEDBACK-LINUX-001 cerrado BLOCKED.** Informe Codex: CLI 0.175.0, tag rust-v0.175.0, commit e238de1bcd1053af0d24da373a37391f5dd4df63; digest publicado 9ed2110b4f0a2792faa7ee5a6bec2c56c14204470affbdef0f03c4c184299c42, binario no ejecutado. Revisión independiente del código oficial linux_run_main.rs y seccomp.rs confirma que el backend legacy Landlock rechaza políticas sin escritura global y concede lectura desde /. V01/V08 parciales documentales; V02/V05/V06 BLOCKED; V03/V04/V07 NOT RUN. Sin candidato, commit técnico, push, ejecución hospedada ni API. Base cffe6afc6fe2499b99bb7d2d5eb388a1c5a600d9 e índice vacío según Codex. Preservación DIAG-003 y árbol 7c0a071a69348f77d9697d5769b03389dbdd4f9a reportados por Codex, no verificados independientemente; custodia permanente pendiente. B12 histórico intacto. Conforme RA04–RA05, no repetir Landlock; siguiente alternativa PT0-FEEDBACK-LINUX-002: evaluar Bubblewrap soportado por Codex CLI con perfil AppArmor específico, sin relajación global. Mantener V01–V08, un paquete, una ejecución hospedada máximo diez minutos, cero API, autorización separada para activación. No acreditar aislamiento ni inferencia por mera revisión documental. DIAG-003 suspendido; B/C pendientes.

### Antecedente LINUX-002 · Dictamen documental previo a R02 (2026-12-09)

**Estado en aquella revisión documental, antes de R02.** Revisión documental oficial favorable para Bubblewrap de distribución y perfil AppArmor específico `bwrap-userns-restrict` en Ubuntu 24.04. Versión CLI 0.175.0 identificada; procedencia y digest publicado; `codex sandbox --permission-profile tgcv-linux002 --cd /opt/tgcv-linux002/workspace -- /bin/bash /opt/tgcv-linux002/probe.sh` propuesto y verificado documentalmente, no ejecutado en runner. No sustituir por `codex sandbox linux`. El perfil solo se aplica al `/usr/bin/bwrap` correspondiente, identificar ejecutable real de Codex. Sin modificaciones globales AppArmor, `sudo` solo en fase de confianza si queda expresamente autorizado; agente bajo usuario separado sin `sudo`. V01/V08 parciales locales; V02–V07 NOT RUN. Parche técnico LINUX-002 vacío; ningún candidato creado, commit técnico, push, run ni API.

**Bloqueo de contexto en aquella sesión:** checkout Cloud visible en rama `work` y SHA `6d0c02b02fd1095ed309533a5798d76f0b5fa88e`, no rama técnica autorizada. Rama remota `web/pt0-feedback-poc` comprobada en `cffe6afc6fe2499b99bb7d2d5eb388a1c5a600d9`; `web/AGENTS.md` obliga STOP ante discrepancia. Copia DIAG-003 de otra sesión (`/workspace/diag003-custody.LFAMFX/`) no visible ni verificable aquí; no afirmar custodia permanente. La referencia de árbol `7c0a071a69348f77d9697d5769b03389dbdd4f9a` no sustituye al parche no persistido. Mantener custodia como pendiente, evitar borrado del entorno que pueda conservarla; no detener pruebas sintéticas sobre nueva base limpia por falta de un parche histórico inaccesible, si puede garantizarse que no se altera ningún archivo existente.

**Procedimiento indicado en aquella sesión, ya superado:** antes de implementar, comprobar `git status --porcelain --untracked-files=all`, rama, HEAD y upstream en el checkout Cloud; solo si limpio, seleccionar `web/pt0-feedback-poc` desde su remote exacto en el checkout existente (sin worktree ni cambio remoto), volver a verificar SHA exacto y limpiar índice. Si no es posible o hay cambios sin custodia, STOP sin reset, clean, stash ni sobrescritura. Inspeccionar rutas históricas DIAG-003 sin modificar; declarar custodia NO VERIFICADA si ausentes. Luego preparar únicamente dos archivos candidatos inactivos y controles locales V01–V08 hasta su alcance posible. Sin commits/push, Actions, API, main o ampliaciones. El paso al runner requiere autorización separada.

### Preparación local A — especificación histórica de LINUX-001
Codex Cloud TGCV Web Solo yo, rama web/pt0-feedback-poc, base cffe6afc6fe2499b99bb7d2d5eb388a1c5a600d9. Preservar candidato DIAG-003 fuera del nuevo diff; no borrar trabajo sin copia verificada. Verificar fuente oficial y versión exacta CLI, mecanismo de sandbox sin API, perímetro y controles; STOP si no soportado. Proponer lista cerrada de archivos nuevos bajo web/feedback-poc/linux/ y plantilla inactiva fuera de .github/workflows; no modificar históricos ni componentes aceptados. Pruebas sintéticas inocuas, manifiesto SHA256, resultados individuales PASS/FAIL/BLOCKED/NOT RUN, evidencia de identidad y configuración antes/después, sin secretos. Regresión existente, distinguir B12 histórico si falla; no modificarlo sin autorización. Entregar parche íntegro, hash, bytes, líneas, árbol previsto, estado local/remoto e índice real vacío. Dirección autoriza diseño y preparación del encargo; ejecución local por lanzamiento expreso de Codex, sin commit técnico, push, Actions, API, main, publicación ni ampliación de permisos. Activación hospedada requiere revisión independiente y autorización separada.

Las especificaciones macOS, autorizaciones consumidas y secuencias 4B anteriores conservadas a continuación son antecedentes históricos, no instrucciones vigentes. RA04–RA06 sustituyen exclusivamente la selección tecnológica y secuencia operativa de realimentación; restantes restricciones y contratos siguen vigentes.


## Estado vigente de PT0

Arquitectura híbrida Cloud-first vigente; pasos 1–4 cerrados; 4B.3a y revisión local 4B.3b aceptadas históricamente. RA04–RA06 vigentes: etapa A Linux técnicamente acreditada en H.1, cierre formal H.4 pendiente y etapa B pendiente de autorización propia; DIAG-003 suspendido. PT0 abierto; PC04 cancelado; CI-004 descartado; F1 no autorizado.

## Índice

- [1. Propósito y alcance](#1-propósito-y-alcance)
- [2. Arquitectura de plataforma](#2-arquitectura-de-plataforma)
- [3. SP1 — Layout y páginas estáticas](#3-sp1--layout-y-páginas-estáticas)
- [4. SP2 — Contenidos detallados, integración editorial y aprendizaje](#4-sp2--contenidos-detallados-integración-editorial-y-aprendizaje)
- [5. SP3 — Evidencias científicas](#5-sp3--evidencias-científicas)
- [6. SP4 — Playground y demostrador completo](#6-sp4--playground-y-demostrador-completo)
- [7. Modelo operativo, dirección y ejecución](#7-modelo-operativo-dirección-y-ejecución)
  - [7.1 Arquitectura operativa híbrida Cloud-first](#71-arquitectura-operativa-híbrida-cloud-first)
  - [7.4 Modelo operativo integrado](#74-modelo-operativo-integrado--el-paquete-autorizado-como-unidad-de-trabajo)
  - [7.7 Workflow auxiliar de pruebas de navegador](#77-workflow-auxiliar-de-pruebas-de-navegador)
    - [Arquitectura técnica objetivo del workflow auxiliar](#arquitectura-técnica-objetivo-del-workflow-auxiliar)
    - [7.7.1 Transición PT0](#771-transición-pt0)
- [8. Hoja de ruta y dependencias](#8-hoja-de-ruta-y-dependencias)
- [9. Arquitectura documental](#9-arquitectura-documental)
- [10. Control y seguimiento](#10-control-y-seguimiento)
- [11. Preparación para iniciar el desarrollo](#11-preparación-para-iniciar-el-desarrollo)
- [12. Base de desarrollo](#12-base-de-desarrollo)
- [Anexo A. Antecedentes de preparación técnica y documental](#anexo-a-antecedentes-de-preparación-técnica-y-documental)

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
| SP4 — Experiencias interactivas | Playground de Home y demostrador completo | Astro y motores de simulación |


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

El proyecto editorial TRANSFORMATIONAL VALUE conserva su independencia; la web es uno de sus canales de publicación y no condiciona su producción editorial. Un repositorio GitHub, un proyecto Astro y dos líneas de trabajo independientes y coordinadas. No crear un quinto subproyecto web.

```text
TRANSFORMATIONAL VALUE — strategy/transformational-value-learning
  Redacción, revisión, traducción y aprobación (fuente canónica)
                          |
             Capítulos y recursos aprobados
                          |
       Sincronización editorial reproducible
       Referencia Git · Adaptación técnica · Validación
                          |
WEB TGCV — strategy/tgcv-web-master (un único Astro)
  SP1 Web y páginas principales | SP2 Integración editorial
  SP3 Evidencias científicas    | SP4 Demostrador integrado
```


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

Revisar los mecanismos de preparación de contenidos de la PoC Starlight del libro (los cuatro capítulos ya construidos y revisados) antes de elegir tecnología. Evaluar la reutilización de configuración Astro, scripts de preparación y verificación en navegador, navegación por capítulos, representación matemática y configuración de colecciones dentro de web/, sin mantener dos plataformas independientes. No asumir que hay que crear una herramienta nueva. La sincronización es unidireccional desde strategy/transformational-value-learning hacia la representación derivada en Astro; las correcciones editoriales se realizan en la fuente original y se sincronizan después de aprobarse. No fusionar ramas editoriales completas. Integrar no autoriza publicar.

## 5. SP3 — Evidencias científicas

Identificar todos los expedientes recogidos en la matriz de evidencias. Localizar y analizar la documentación de investigación de cada expediente en GitHub. Recopilar sus artefactos y documentación detallada y preparar su integración en Starlight. Mantener la trazabilidad con las fuentes científicas y no presentar como verificados resultados o artefactos cuya correspondencia no se haya comprobado.

### 5.1 Circuito de integración

Matriz de evidencias → expediente científico original en GitHub → verificación de resultados, alcance y artefactos → ficha pública y artefactos verificables → integración en Starlight.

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

```text
GitHub                    Local                    Actions
Core y gobernanza         Datos originales         Artefactos
Manuscritos               Resultados y logs        Ejecuciones
Matriz y código           Artefactos históricos    Retención limitada
      +------------------------+------------------------+
                  Registro de fuentes y trazabilidad
             Identidad · Procedencia · Integridad · Autorización
                                |
                    Codex Cloud — acceso controlado por paquete
                     +-------------------------+
              Starlight                       Astro
              Expedientes científicos         Experiencias interactivas
```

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

## 6. SP4 — Playground y demostrador completo

La sustitución de la denominación ValueLabOS por TGCVLab es una propuesta pendiente de aprobación de alcance; no ejecutar un renombrado automático. Determinar si TGCVLab denomina el conjunto de experiencias experimentales, el entorno de demostración o un activo concreto. La propuesta refuerza la identidad del programa y evita sugerir prematuramente un sistema operativo o producto independiente.

### 6.1 Playground de Home

Implementar una experiencia guiada basada en el experimento sintético C10-S Direct ZT que permita observar cómo cambia el conjunto de transformaciones accesibles al modificar una condición del sistema. La experiencia introductoria debe distinguirse del demostrador completo: breve, intuitiva y orientada al descubrimiento, con comparación antes/después e intervención visible. Evaluar resultados reproducibles, escenarios precalculados o implementación ligera fiel al modelo antes de trasladar el protocolo experimental al navegador. No representar esquemas conceptuales como resultados experimentales reales.

### 6.2 Demostrador integrado TGCV

Construir un único demostrador con un flujo integrado que realice la cadena completa de TGCV y, a su vez, siga las fases del marco VALUE. No integrar dos demostradores independientes. El desarrollo se fundamenta en TGCV y en el propio marco VALUE, no en el caso de uso de la clínica, que queda excluido como fuente de requisitos funcionales.

**TGCV Full Chain** proporciona el motor de transformación del sistema modelado: construcción del espacio de transformaciones accesibles, exploración y selección de trayectorias y restantes operaciones de la cadena TGCV.

**VALUE** proporciona el marco metodológico que estructura el recorrido del usuario y habilita las interacciones necesarias en cada fase: contexto y propósito, introducción de criterios de valor, evaluación de alternativas, apoyo a decisiones y demás interacciones metodológicas. Value Explorer designa capacidades de interacción dentro del demostrador, no un segundo motor independiente ni una aplicación separada.

#### Arquitectura conceptual

```text
                  Demostrador integrado TGCV
              Interfaz única y experiencia guiada
               Recorrido por las fases de VALUE
                             |
          +------------------+------------------+
          |                                     |
     TGCV Full Chain                       Marco VALUE
     Sistema modelado                      Contexto y propósito
     Transformaciones accesibles           Criterios de valor
     Exploración y selección               Evaluación de alternativas
       de trayectorias                     Apoyo a decisiones
     Cadena de transformación              Interacciones según fases
          |                                     |
          +------------------+------------------+
                  Estado compartido y trazabilidad
          Transformaciones · Alternativas · Decisiones · Valor
```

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
- Demostrador completo: recorrer la cadena TGCV mediante una experiencia estructurada por las fases VALUE.
- Starlight: profundizar en fundamentos, metodología, evidencias científicas y guía de uso.

Una misma propuesta con distintos niveles de profundidad. Integrar en Experimenta y enlazar su guía Starlight. Auditar código, dependencias, licencias, entradas, salidas y posibilidades de reutilización antes de concretar arquitectura técnica, adaptadores, modelo de datos y contratos. No presuponer activos directamente integrables.

#### 6.2.1 Secuencia técnica de evolución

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

Astro integra JavaScript y TypeScript, no ejecuta directamente Python en navegador. Auditar cuánto del motor ya está implementado en JavaScript para evitar migración innecesaria. La implementación web previa, las pruebas de interfaz, rendimiento y equivalencia entre entornos, fixtures y contratos son candidatos a reutilización, no activos funcionalmente verificados por el inventario. Separar migración tecnológica de evolución funcional: demostrar equivalencia antes de adaptar comportamiento. Preservar motor Python original como referencia. Elegir tecnologías de interacción tras auditoría; no introducir React, Vue u otro framework sin necesidad justificada. Value Explorer no tiene código implementado. Desarrollar la interacción conforme al diseño funcional conjunto definido en 6.2.

### 6.3 Estado y límites de Full Chain

TGCV Full Chain Demo es un prototipo de software desarrollado en torno a un sistema sintético que permite simular la cadena completa de TGCV. El prototipo existe, pero no se han verificado conjuntamente el paquete y la interfaz exactos de una eventual versión descargable. No afirmar que las funciones documentadas están disponibles en un artefacto público.

El prototipo utiliza sistemas sintéticos y reglas operativas propias. Su cálculo de accesibilidad es específico del demostrador: no constituye la función científica canónica de TGCV ni un predictor causal. No es un simulador de sistemas reales ni un producto listo para su despliegue.

Existe un registro de aceptación funcional basado en un recorrido manual local. Esta aceptación se refiere al funcionamiento del paquete probado, no a su validez científica. No se ha verificado que el archivo utilizado sea idéntico al paquete generado para distribución. No presentar enlaces de descarga ni afirmar disponibilidad pública operativa sin verificación.

### 6.4 Marco VALUE y experiencia de usuario

La experiencia debe facilitar la comprensión del contexto y del sistema, la conexión de conocimientos, la exploración de alternativas, la toma de decisiones, la acción y el aprendizaje. El componente de interacción VALUE no es el marco VALUE en sí mismo, no sustituye la sección Value Construction y no debe presentarse como herramienta operativa hasta verificar una implementación utilizable.

### 6.5 Estrategia transversal de reutilización

| Activo existente | Reutilización prevista |
|---|---|
| Home Astro | Referencia visual y funcional |
| Componentes layout | Todas las páginas principales |
| Sistema de diseño | Astro, Starlight y demostradores |
| Documentación histórica web | Nuevos contenidos editoriales |
| PoC tecnológica Starlight de TRANSFORMATIONAL VALUE | Evaluar reutilización de la infraestructura de publicación de los cuatro primeros capítulos revisados ES/EN en el único proyecto Astro, extensible a la biblioteca detallada |
| Cuatro capítulos revisados ES/EN, glosario y recursos del libro | Integración editorial fiel, sin reescritura innecesaria |
| Matriz de evidencias vigente | Catálogo científico |
| Código experimental sintético | Playground |
| Full Chain web y Python + documentación metodológica VALUE | Un único demostrador integrado TGCV: Full Chain como base computacional y VALUE como estructura metodológica de la misma experiencia, con interfaz, flujo y estado compartidos. No desarrollar dos aplicaciones independientes. Diseño funcional conjunto previo a la evolución de las interacciones; correspondencia de fases y operaciones pendiente de definición conforme a §6.2. |

Priorizar integración y reutilización frente a reconstrucción. Consultar [Source Inventory](TGCV_WEB_SOURCE_INVENTORY.md) para localizadores y estado de los activos; el inventario estructural no acredita aceptación funcional ni verificación individual.

## 7. Modelo operativo, dirección y ejecución

### 7.1 Arquitectura operativa híbrida Cloud-first

Aprobada por dirección el 2026-12-08 (DEC-PT0-CLOUD-003). Aplicable a SP1–SP4. GitHub es fuente única de verdad. Para la validación de producto, Codex Cloud mantiene el ciclo principal de ingeniería y GitHub Actions ejecuta la validación reproducible de navegadores cuando corresponda. En el modelo auxiliar 4B, GitHub Actions proporciona la infraestructura hospedada del circuito objetivo de realimentación distribuida conforme a RA04–RA06 y a las autorizaciones específicas de cada etapa. La acreditación sintética de la etapa A mantiene pendiente la acreditación operativa del circuito distribuido. Dirección y ChatGPT definen, autorizan y aceptan los paquetes. El equipo local queda como respaldo auxiliar autorizado.

```mermaid
flowchart TD
    D["Dirección + ChatGPT · diseño y autorización"]
    X["Codex Cloud · análisis, implementación, calidad, Vitest, build, diseño de pruebas y documentación"]
    G["GitHub · candidato autorizado · fuente única de verdad"]
    A["GitHub Actions · Playwright, axe-core, capturas e informes estándar"]
    E["Codex Cloud · diagnóstico y corrección"]
    R["Dirección + ChatGPT · aceptación"]
    K["GitHub · consolidación y cierre"]
    D --> X --> G
    G -->|Si requiere navegador| A --> E
    E -->|Corrección dentro del paquete| X
    E -->|Resultados satisfactorios| R
    G -->|Sin pruebas de navegador aplicables| R
    R --> K
```

La decisión no cambia Astro, Starlight, el alcance editorial o científico ni los criterios de producto. No se presupone contexto compartido entre agentes. No se exige equipo local encendido. PT0 sigue abierto; F1 y publicación requieren autorización separada.

### 7.2 Entorno y fuentes

Codex Cloud ejecuta en el checkout autorizado de GitHub, proyecto web/. El equipo local es auxiliar y respaldo; no constituye dependencia de los cuatro subproyectos. Seleccionar fuentes por paquete conforme a Authorized Source Map, Source Inventory y Local Sources Configuration Guide. Verificar identidad, permisos, integridad y destino antes de transferir copias. No montar directorios personales ni credenciales.

### 7.3 Seguridad y capacidades

Auditoría de solo lectura y desarrollo limitado al paquete, con aislamiento efectivo, mínimo privilegio, red restringida, visibilidad Solo yo, SSH deshabilitado y credenciales gestionadas sin exposición. No equiparar instrucciones AGENTS con aislamiento efectivo. El repositorio es público: escritura remota y publicación requieren autorizaciones independientes. Technical Baseline define las comprobaciones; Acceptance Criteria define la aceptación.

### 7.4 Modelo operativo integrado — el paquete autorizado como unidad de trabajo

<a id="modelo-operativo-integrado--el-paquete-autorizado-como-unidad-de-trabajo"></a>

La unidad fundamental de trabajo es el **paquete autorizado**, no la sesión de Codex ni el dispositivo desde el que se accede. Cada paquete dispone de la ficha operativa de diez campos definida en §10, con referencia Git de partida, alcance, exclusiones, fuentes, entregables, validación, aceptación y consolidación. La ficha y sus resultados se conservan en GitHub para garantizar continuidad entre sesiones y agentes.

```mermaid
flowchart TD
 D["1. ChatGPT · especificación<br/>2. Dirección · autorización"]
 G["3. GitHub · base consolidada, rama y SHA"]
 X["4. Codex Cloud · análisis, implementación, calidad,<br/>Vitest, build, diseño de pruebas y documentación"]
 A["5. GitHub Actions · Playwright, axe-core,<br/>capturas e informes estándar"]
 E{"Resultados satisfactorios"}
 R["6. Dirección + ChatGPT · revisión y aceptación"]
 K["7. GitHub · consolidación autorizada,<br/>verificación remota y cierre"]
 D --> G --> X
 X -->|Navegador aplicable y candidato autorizado| A --> E
 X -->|Sin navegador aplicable| E
 E -->|Defectos dentro del alcance| X
 E -->|Sí| R --> K
 classDef primary fill:#176B78,color:#fff,stroke:#176B78
 classDef auxiliary fill:#9C542F,color:#fff,stroke:#9C542F
 class D,X,R primary
 class A auxiliary
```

La distribución aprobada prioriza Codex Cloud para implementación, calidad técnica, pruebas unitarias, diagnóstico y corrección; GitHub Actions para ejecución reproducible de navegadores, E2E, responsive, accesibilidad y capturas. Los resultados de Actions alimentan el ciclo de corrección de Codex mediante evidencias y referencias autorizadas; no se presupone acceso automático a ellas ni autorización automática de nuevas ejecuciones. La matriz objetivo conserva tres motores por tres dimensiones. El piloto Chromium Cloud del 2026-12-07 se cerró como diagnóstico no satisfactorio (2 PASS, 2 FAIL, 2 BLOCKED); no se relaja el sandbox. La investigación del entorno Cloud actual ha terminado; la ejecución auxiliar en Actions queda pendiente de acreditación empírica. Véase [resultado del piloto](cloud/PT0_CLOUD_BROWSER_PILOT_RESULT_2026-12-07.md). La custodia de evidencias debe considerar que el repositorio es público.

Arquitectura objetivo: equipo local exclusivamente auxiliar y de respaldo. El esquema representa responsabilidades y coordinación; el orden operativo y las autorizaciones se rigen por los siete pasos siguientes.

| Paso | Responsable | Actividades y resultado |
|---|---|---|
| 1. Preparación del paquete | ChatGPT | Definir objetivos, fuentes autorizadas con referencias Git, alcance, exclusiones, restricciones, dependencias, entregables y criterios de aceptación. Preparar la ficha y el procedimiento ejecutable. |
| 2. Autorización | Dirección | Revisar y aprobar expresamente el paquete completo y sus límites antes de ejecutar. Resolver las decisiones pendientes que condicionen su ejecución. |
| 3. Base de trabajo | GitHub | Identificar la referencia consolidada y la rama específica autorizada; comprobar estado, fuentes y punto de partida. Nunca trabajar en main. |
| 4. Ejecución autónoma | Codex Cloud | Iniciar explícitamente con la ficha, verificar el entorno, implementar, ejecutar controles técnicos y unitarios, analizar evidencias de navegador y corregir defectos iterativamente y elaborar documentación técnica dentro del alcance autorizado. Registrar resultados y detenerse ante bloqueos o necesidades fuera de alcance. |
| 5. Validación auxiliar cuando aplique | GitHub Actions | Ejecutar pruebas de navegador autorizadas sobre la referencia candidata, registrar resultados y conservar evidencias conforme a las reglas de retención y almacenamiento autorizado. |
| 6. Revisión | ChatGPT y dirección | Contrastar resultados técnicos, funcionales, visuales, editoriales y científicos según el paquete; revisar evidencias y preview privada cuando corresponda. Resolver defectos y obtener aceptación expresa antes del cierre. |
| 7. Consolidación autorizada | GitHub | Integrar los cambios aceptados bajo autorización, verificar la referencia y el contenido remoto, actualizar maestros, registrar evidencias y cerrar el paquete. |

**Áreas de aplicación y valor esperado de Codex — DEC-PT0-CLOUD-002**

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

La dirección interviene en decisiones, autorizaciones y aceptación de resultados, no en la ejecución de comandos intermedios. Supervisar por hitos, no por comandos. No presumir contexto compartido entre agentes: persistir ficha, decisiones, resultados y referencias. Las correcciones permanecen dentro del paquete autorizado; cualquier ampliación requiere nueva autorización. Las autorizaciones de implementación, commit/push/integración y publicación son independientes. La aceptación de un paquete no autoriza automáticamente el siguiente ni la publicación.

Este ciclo es normativo como arquitectura objetivo bajo DEC-PT0-CLOUD-003; su operatividad efectiva sigue pendiente de validación en PT0. No constituye autorización de Fase 1.

Repositorio público verificado mediante metadatos GitHub: cualquier push puede exponer contenido. Mantener visibilidad existente; entorno Solo yo, red pública general deshabilitada, dominios de paquetes habilitados únicamente según necesidad autorizada, SSH deshabilitado, sin secretos ni puertos públicos. No equiparar instrucciones con controles efectivos. Sustituir perfiles CLI por capacidades remotas verificadas: auditoría de solo lectura y desarrollo limitado al paquete, aislamiento, mínimo privilegio, credenciales gestionadas sin exposición, operaciones Git supervisadas. No ampliar permisos automáticamente. Preview HTTP privada pendiente de verificar antes de uso. Material restringido requiere destino remoto autorizado separado; no crear repositorio ni cambiar visibilidad sin aprobación.

Los cuatro subproyectos deben poder ejecutarse con el equipo local apagado; WSL/CLI quedan como respaldo y recurso auxiliar.

### 7.5 Procedimiento de inicio y selección efectiva de rama

<a id="73-procedimiento-de-inicio-y-selección-efectiva-de-rama"></a>

La selección de rama forma parte del paso 3 del modelo operativo y es un control previo obligatorio al paso 4. La configuración del entorno Codex Cloud no ofrece actualmente un selector de rama; el checkout inicial observado apunta a main. Al recibir explícitamente el paquete autorizado, Codex debe resolver esta situación sin depender de una selección manual en la interfaz ni de la activación automática de la habilidad.

1. Recuperar de la ficha autorizada el repositorio, la rama de trabajo y la referencia Git de partida. No fijar una rama permanente en la habilidad de inicio: durante PT0 se utiliza strategy/tgcv-web-master; posteriormente se aplica la rama autorizada de cada paquete.
2. Inspeccionar el checkout existente, su identidad, rama, HEAD, estado del árbol y referencias remotas disponibles. No modificar archivos ni perder cambios existentes.
3. Si la rama inicial no coincide con la autorizada, establecer la rama correcta mediante una operación Git no destructiva, utilizando las referencias autorizadas. No crear ramas o worktrees sin autorización, ni utilizar reset destructivo, force push o fusiones para resolver discrepancias.
4. Verificar la rama efectiva, HEAD y correspondencia con la referencia de partida autorizada, así como el estado del árbol y la relación con la referencia remota. Detenerse ante divergencia no resuelta, cambios en riesgo, referencias inaccesibles o permisos insuficientes. Nunca instalar, desarrollar o validar sobre main.
5. Habilitar la instalación y las actuaciones del paquete únicamente tras superar el control de inicio y dentro de su autorización expresa. Registrar rama, commit, resultado del control y cualquier incidencia en la evidencia del paquete.
6. Si el control falla, detener la ejecución e informar a dirección; no ampliar permisos ni sustituir unilateralmente la referencia autorizada.

**Inicio verificable del paquete — DEC-PT0-CLOUD-002:** El inicio explícito mediante la ficha autorizada es suficiente; la activación automática de la habilidad y la observación del orden de arranque no son requisitos de aceptación. Antes de instalar o ejecutar, Codex debe verificar repositorio, rama, SHA, integridad, fuentes y alcance; si no puede hacerlo, detenerse. El script provisional no instala dependencias. La autonomía exigida comienza con la recepción del paquete: implementar, probar, diagnosticar, corregir dentro de alcance y entregar evidencias sin supervisión comando a comando. Priorizar código del Playground y demostrador integrado, pruebas funcionales, responsive, visuales, accesibilidad (Playwright/axe-core) y calidad técnica. La aceptación humana y científica y las autorizaciones de consolidación y publicación siguen separadas. Codex Workflow desarrolla el procedimiento y Technical Baseline sus controles.

### 7.6 Límites de autonomía

La autonomía no comprende cambios de diseño, ciencia, arquitectura, dependencias o alcance sin autorización. Consultar Codex Workflow para el procedimiento y Work Packages para las dependencias y fichas. La rama de integración es strategy/tgcv-web-master; crear ramas de alcance reducido únicamente cuando estén autorizadas.

### 7.7 Workflow auxiliar de pruebas de navegador

Un único workflow estándar reutilizable para SP1–SP4. Codex Cloud ejecuta npm ci y npm run validate, diseña las pruebas, interpreta resultados y corrige defectos. Actions no duplica ordinariamente los controles técnicos ni gobierna el ciclo de desarrollo. Ejecutar este workflow únicamente cuando el paquete requiera navegador y sobre el SHA autorizado.

Seguridad proporcional al riesgo como principio rector SP1–SP4; conservar sandbox Chromium obligatorio, protecciones predeterminadas de Firefox/WebKit, runner efímero, SHA autorizado, permisos mínimos, sin credenciales persistentes ni relajación global de AppArmor. Revisar amenazas ante cambios de alcance, contenido no confiable o actualización de navegador; no reducir controles sin decisión expresa.

Workflow manual `.github/workflows/tgcv-web-browser-validation.yml` (blob 29a1e220082fc8131916c68f241b215b72f16c30) obtiene candidato, instala lockfile y navegadores con `--with-deps --no-shell chromium firefox webkit`, prepara Chromium mediante `.github/scripts/tgcv-chromium-sandbox.sh` del candidato y ejecuta suites con `setpriv --no-new-privs`. El script selecciona primera cadena protegida de /opt, /usr/local/lib, /var/lib; rechaza permisos inseguros, verifica ZIP y ELF fijados, instala perfil AppArmor temporal de ruta exacta y retira perfil y staging incluso ante fallo gestionado. Chromium 159.0.8154.6/revisión 1255; actualizar hashes y revisar al cambiar Playwright. No usar fallback sin sandbox. C03.4 observó /opt 0777 y /usr/local/lib protegido. La sonda `.github/scripts/tgcv-chromium-probe.mjs` acredita aislamiento efectivo cuando se requiera recalificación; full no repite la sonda.

Secuencia mínima: checkout del candidato, configuración Node/npm conforme a la línea base, npm ci, instalación oficial Playwright con dependencias, ejecución de npm run test:e2e y npm run test:a11y según alcance, conservación de informes estándar. Mantener sandbox de Chromium explícitamente habilitado y protecciones de los demás motores; no eludir restricciones globales. La matriz objetivo conserva tres motores y tres dimensiones. No declarar PASS de suites ausentes, no ejecutadas o bloqueadas. Registrar rama, SHA, Run ID, resultados y enlaces a evidencias; proteger información restringida y aplicar retención mínima compatible con la revisión. El lanzamiento manual es el objetivo operativo; si requiere integración en main, solicitar autorización separada. No activar CI-004.

No se requieren inventarios, supervisores, colectores personalizados, esquemas JSON ni controles G01–G10. PC01–PC03 se conservan como antecedentes, PC04 queda cancelado y CI-004 descartado. La rama web/pt0-validation se conserva como histórico sin integrar su infraestructura compleja.

#### Arquitectura técnica objetivo del workflow auxiliar

```mermaid
flowchart TD
 C["Codex Cloud · ingeniería principal<br/>Análisis, implementación y diseño de pruebas<br/>Astro Check, ESLint, Prettier, Vitest y build"]
 G["GitHub · candidato autorizado<br/>Rama y SHA exactos"]
 P["GitHub Actions · preparación reproducible<br/>Checkout, Node/npm, npm ci<br/>Instalación oficial Playwright con dependencias"]
 B["Matriz Playwright · 3 motores × 3 dimensiones"]
 CH["Chromium · sandbox explícito<br/>Escritorio / tablet / móvil"]
 FF["Firefox · protecciones vigentes<br/>Escritorio / tablet / móvil"]
 WK["WebKit · protecciones vigentes<br/>Escritorio / tablet / móvil"]
 T["E2E, responsive, DOM, axe-core y capturas"]
 I["Informes estándar Playwright<br/>Resultados y evidencias autorizadas"]
 D["Codex Cloud · diagnóstico y corrección"]
 C --> G --> P --> B
 B --> CH & FF & WK
 CH & FF & WK --> T --> I --> D
 D -->|Corrección dentro del paquete| C
 classDef primary fill:#176B78,color:#fff,stroke:#176B78
 classDef auxiliary fill:#9C542F,color:#fff,stroke:#9C542F
 class C,D primary
 class P,B,CH,FF,WK,T,I auxiliary
```

La matriz conserva escritorio 1440 × 900, tablet 768 × 1024 y móvil 390 × 844. Reutilizar la configuración y las pruebas de producto existentes, ajustar la integración Astro–Playwright y añadir la suite básica axe. La preparación de Actions no duplica ordinariamente los controles de calidad de Cloud; la compilación necesaria para servir la aplicación de prueba sí forma parte de su preparación. Los informes estándar alimentan el diagnóstico de Codex; cada nueva ejecución requiere autorización aplicable. La implementación del candidato y la acreditación efectiva de navegadores son hitos distintos. El esquema representa la arquitectura objetivo, no una ejecución ya acreditada.

#### Contrato técnico y modalidades del workflow auxiliar

Especificación de implementación PT0-TRANS-03, autorizada y lanzada según dirección. Nombre: TGCV Web Browser Validation; archivo .github/workflows/tgcv-web-browser-validation.yml; runner Ubuntu 24.04; activación objetivo workflow_dispatch; permisos contents: read y mínimo privilegio. Formulario manual: rama candidata, SHA completo autorizado y modalidad (e2e, a11y, full). Verificar coincidencia de rama y SHA antes de ejecutar; no utilizar entradas no confiables como código de shell. Modalidad e2e: funcional y responsive; a11y: accesibilidad; full: ambas. Las tres conservan la matriz de nueve proyectos; PT0 empleará full. No integrar en main para habilitar el lanzamiento sin autorización separada.

Custodia: informes estándar Playwright, capturas y trazas necesarias, incluso ante fallos cuando existan; retención inicial siete días, revisable. No publicar informes ni subir secretos o datos restringidos al repositorio público. Registrar referencias, resultados y enlaces autorizados; no introducir colectores o supervisores personalizados.

#### Suite básica de accesibilidad de PT0

Usar Home existente sin rediseño. A01 carga efectiva y DOM; A02 axe con etiquetas WCAG 2.0/2.1/2.2 A y AA disponibles; A03 comprobar infracciones de reglas seleccionadas; A04 menú móvil abierto cuando aplique; A05 teclado y foco visible; A06 control positivo mediante infracción temporal en DOM de prueba; A07 restauración y nueva comprobación; A08 informes y capturas. Ejecutar en tres motores y tres dimensiones, con exclusiones justificadas por aplicabilidad. El control positivo debe detectar la infracción específica y la restauración eliminarla. No modificar código de producción para introducir el defecto. Distinguir infraestructura, producto y cobertura. No equivale a certificación WCAG completa. Conservar pruebas E2E existentes; organizar suite en web/tests/a11y/ con nombres mantenibles.

Paso 3 acredita implementación, controles técnicos y descubrimiento de pruebas; paso 4 acredita ejecución real segura, DOM, captura, axe y resultados funcionales. No declarar PASS de navegador por revisión estática.

#### Ciclo autónomo de validación y corrección

**Arquitectura aprobada por dirección (2026-12-08), pendiente de acreditación mediante PoC 4B.** Codex Cloud permanece como ingeniería principal; Codex GitHub Action se selecciona como agente auxiliar de diagnóstico y corrección, no como sustituto ni reanudación de la tarea Cloud original. Uso selectivo por paquete: validación directa (Cloud), auxiliar (añade navegador Actions), o con realimentación autónoma (añade corrección y revalidación). Previsión cualitativa: uso excepcional SP1–SP2, selectivo SP3, especialmente útil SP4 (Playground y demostrador completo). No activar agente ni consumo API por defecto. Mantener workflow manual acreditado. Separar validación sin clave API, agente sin sudo ni credenciales Git de escritura, e integración determinista con comprobación de alcance y SHA. Autorización inicial delimita iteraciones, duración, coste, archivos y permisos; aceptación humana final. Credencial API específica, presupuesto y controles efectivos pendientes de especificación y PoC; no crear credenciales ni ejecutar sin autorización. Propuestas iniciales no vinculantes: tres correcciones, 15 min por intervención, 30 min por validación, 150 min total, objetivo API 3 USD por paquete (no límite efectivo acreditado), concurrencia uno, retención siete días. No main, publicación, debilitamiento de pruebas ni ampliación de alcance. PoC aislada: defecto controlado, FAIL, corrección, nuevo SHA, PASS sin intervención intermedia y pruebas de parada/seguridad. La selección no acredita todavía continuidad autónoma.

### Contrato técnico PT0-TRANS-04B — diseño aprobado, acreditación pendiente (2026-12-08)

**Entornos y orquestación.** Codex Cloud: ingeniería principal. GitHub-hosted Ubuntu 24.04: validación Playwright/axe con sandbox acreditado y control determinista de parches. GitHub-hosted macos-15-intel: candidato para agente auxiliar Codex GitHub Action, condicionado a acreditación de aislamiento, compatibilidad y permisos. Todo remoto, sin macOS local ni emulación. La acción oficial en Linux puede relajar globalmente AppArmor; esa configuración no es admisible. Fijar acciones por SHA y versiones de herramientas; revisar código y privilegios antes de uso. Coordinador TGCV Web Feedback acotado, reutilización de validación mediante workflow_call (adaptación pendiente de autorización), conservar workflow_dispatch manual. No cadena indefinida de disparos. Jobs separados: validación sin API, agente sin sudo ni token de escritura, integración determinista sin agente. Código coordinador y pruebas fuera del alcance de escritura del agente.

**Contrato de entrada:** ID paquete, SP, rama, SHA inicial, objetivo, allowlist de archivos, modalidad directa/auxiliar/autónoma, e2e/a11y/full, criterios, exclusiones, iteraciones, duración y presupuesto autorizados. **Realimentación:** ID paquete, rama, SHA ejecutado, Run ID/enlace, resultado, prueba/motor/dimensión, esperado/observado, errores, infracciones axe, referencias a informes/trazas/capturas, historial de correcciones y presupuesto restante. Usar informes estándar; tratar contenido como datos no confiables, no instrucciones. **Salida del agente:** diagnóstico, parche, archivos, controles técnicos y justificación. Control independiente comprueba identidad, allowlist, integridad de pruebas y coordinador, ausencia de secretos, límites y SHA vigente antes de commit y nueva validación. Estado mediante outputs de jobs, Git y artefactos; concurrencia uno por paquete, deduplicación por paquete/SHA/run/iteración, rechazo de SHA obsoleto; no base de datos ni servidor adicional. PASS detiene y remite a aceptación humana; FAIL corregible permite intervención; fallo transitorio solo reintento autorizado; seguridad, alcance, autenticación, presupuesto o límites agotados detienen y escalan. No main, publicación ni debilitamiento de controles.

**Economía:** proyecto API específico TGCV-Web y credencial de servicio como secreto GitHub, modelo fijado y medición real; creación y consumo requieren autorización separada. Objetivo 3 USD por paquete/PoC, no garantía de máximo exacto: alertas y contabilización diferida no constituyen corte duro. Acreditar controles de consumo antes de llamada real; si no es posible, elevar riesgo residual a dirección. Límites ordinarios propuestos: 3 correcciones, 15 min agente, 30 min validación, 150 min total, retención 7 días. PoC: máximo 2 correcciones, 60 min total, concurrencia 1, objetivo 3 USD, rama aislada, 7 días; límites sujetos a autorización operativa.

**PoC y aceptación:** P01 defecto funcional controlado FAIL→diagnóstico→parche→nuevo SHA→PASS sin intervención humana intermedia, prueba intacta; P02 PASS inicial sin consumo API; P03 parche fuera de alcance rechazado; P04 límite agotado detiene; P05 SHA concurrente detiene; P06 duplicado no repite intervención; P07 instrucciones maliciosas en informes no se ejecutan; P08 fallo autenticación/presupuesto detiene. Negativos preferentemente simulación determinista. 4B.3a coordinador, estado y controles simulados sin API; 4B.3b aislamiento y permisos del agente inicialmente sin API; 4B.4 ciclo real bajo autorización de consumo; 4B.5 acreditar paradas y seguridad; 4B.6 consolidar y aceptar. No afectar Home ni SP4. Selección de macOS condicionada a PoC; no acreditar por diseño.

#### PT0-TRANS-04B.3b — Especificación aprobada (2026-12-09), autorización operativa pendiente

Base candidata 0a5995e33539dbcd516e4f834dd5a7ade958e713; entorno de ingeniería Codex Cloud TGCV Web. Reutilizar módulos Python de 4B.3a. Objetivo: acreditar infraestructura real entre jobs con agente y validación sintéticos, cero API; no acreditar ciclo funcional real P01 hasta 4B.4.

Arquitectura: coordinador acotado TGCV Web Feedback; job Ubuntu 24.04 de validación lectura; job macos-15-intel candidato de corrección simulada sin credenciales Git de escritura; job Ubuntu de control e integración determinista; job Ubuntu de revalidación del nuevo SHA. PASS remite a revisión humana, incumplimiento detiene. C01 coordinador YAML; C02 adaptador de estado; C03 manifiesto de evidencias; C04 entorno macOS y aislamiento; C05 transferencia de parches; C06 integrador Git; C07 concurrencia/deduplicación; C08 registro. Sin servidores ni bases de datos adicionales.

Separar permisos por job, checkout sin credenciales persistentes, acciones fijadas por SHA, código de control de referencia confiable separado del candidato. Validación y agente sin escritura Git; integración sin API ni agente, escritura solo a rama aislada autorizada, con comprobación de referencia y actualización Git no forzada condicionada al SHA esperado. contents:write no restringe por sí solo a una rama; evaluar protección efectiva y detener si no puede garantizarse el alcance. macOS remoto no implica aislamiento: comprobar confinamiento, acceso a archivos y credenciales, capacidad de elevación y red del proceso simulado; no extrapolar al agente real sin verificar su configuración efectiva.

Estado entre jobs mediante outputs y artefactos inmutables identificados por paquete, run, intento, iteración, SHA y digest; verificar procedencia con metadatos de Actions obtenidos por canal confiable, esquema, tamaño, rutas y digest antes de consumir; digest solo no acredita autenticidad. No ejecutar contenido de informes ni parches como código en job privilegiado. Rechazar enlaces simbólicos, rutas ambiguas, cambios de modo, archivos protegidos y discrepancias de identidad. Concurrencia por paquete sin cancelar ejecución vigente; comprobar duplicados y SHA remoto antes de integrar; no force push. Preservar workflow manual y sandbox acreditado.

Pruebas aprobadas B01 transferencia de estado entre runners; B02 identidad/digest incorrectos rechazados; B03 artefacto ausente o de otro run rechazado; B04 aislamiento macOS y ausencia de credenciales de escritura; B05 intento de acceso fuera de perímetro rechazado; B06 parche fuera de alcance/protegido rechazado; B07 integración Git sintética válida en rama aislada; B08 SHA concurrente rechazado; B09 duplicado sin segunda integración; B10 límites y parada segura; B11 PASS inicial sin agente; B12 regresión S01–S14 y preservación de workflow/suites. Evidencia por escenario, logs y referencias Git; distinguir controles simulados de efectivos. Si no es posible demostrar aislamiento o escritura restringida, no declarar acreditación.

Secuencia aprobada: diseño y revisión; implementación Cloud con workflows inactivos y pruebas locales; revisión independiente; autorización separada de activación y ejecución real sin API; revisión de evidencias y aceptación. No main, publicación, credenciales API, agente real, relajación de seguridad ni 4B.4. Cualquier cambio de workflow en main requiere autorización separada; evaluar disparadores preexistentes antes de push. Límites concretos y rama de ejecución se fijarán en ficha de autorización, no se presuponen.

**4B.3b.4a — Mecanismo de activación aprobado por Dirección (2026-12-09).** Push focal en web/pt0-feedback-poc, base aceptada 5a61d95825417d1c48f985c309ff8c8385086826; sin main ni repositorio adicional. Preparar variante del YAML inactivo con filtro exacto de rama y ruta exclusiva, comprobar evento push, intento 1, repositorio, rama, SHA de workflow igual al SHA del evento, padre exacto previamente autorizado y diff limitado al workflow de activación. No exigir autorreferencia del SHA del commit que contiene el YAML. Revisar todos los disparadores existentes contra el diff exacto antes de push; detener si hay efectos colaterales o no se puede demostrar alcance. Primera ejecución caso correction, cuatro jobs read-only, máximo 3 min por job según plantilla, cero API, Git exclusivamente sintético local, retención 7 días; initial-pass en ejecución separada autorizada posteriormente. No rerun automático, no escritura remota ni cambios en workflow permanente. Verificar identidad, artefactos, aislamiento macOS, transición y resultado; no acreditar integración remota. Preparación local y activación/push requieren autorización operativa expresa; no ejecutar por aprobación documental. Desde F1 conservar Run workflow manual según modelo aprobado.

**4B.3b.4b — Ficha operativa PT0-FEEDBACK-RO-001 (autorizada por Dirección, 2026-12-09).** Codex Cloud TGCV Web prepara, verifica y activa en un paquete único condicionado. Rama web/pt0-feedback-poc, padre exacto 5a61d95825417d1c48f985c309ff8c8385086826. Único archivo nuevo .github/workflows/tgcv-web-feedback-poc.yml, derivado de plantilla aceptada; escenario correction fijo; push exacto rama/ruta, evento push, intento 1, SHA workflow/evento coincidentes, padre exacto y diff exclusivamente archivo nuevo. Comprobar antes del push los 53 workflows existentes y disparadores aplicables al cambio exacto, estado remoto y ausencia de cambios protegidos; si no se garantiza alcance, detener sin push. Revisar sintaxis, permisos y regresión local; no cambiar módulos aceptados para salvar fallos sin autorización. Cuatro jobs contents:read, 3 min/job, límite de estado 900 s existente, sin API, credenciales nuevas, escritura remota, main, publicación ni rerun. Una ejecución focal, retención 7 días. Registrar Run ID, intento, SHA, runners, logs de sondeos macOS, artefactos ID/digest, estados y resultado; comprobar cero ejecuciones colaterales. Si falla, detener y conservar evidencia; no corregir/reintentar automáticamente. No acreditar agente real ni integración remota. Autorización solicitada incluye commit/push activador y una ejecución hospedada; revisión posterior independiente.

**4B.3b.4b — Resultado definitivo PT0-FEEDBACK-RO-001 (2026-12-09): FAIL, autorización consumida.** Run [48198860799](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48198860799), push intento 1, único run asociado al commit ce224f279dd061d4d8a4845eb761181ddeb1cadc, hijo de la base autorizada; único archivo añadido: workflow focal. J01 147945645576 PASS (FAIL sintético previsto); J02 147945743360 FAIL (Abort trap: 6, salida 134, primer lanzamiento confinado); J03 147945946184 y J04 147945945933 omitidos. Artefacto 16233004711, SHA-256 4683be0f164788b0914630e88b2f86676e7ad357e8a67bdb3dea1882f97bf39f, transferencia Ubuntu→macOS y digest verificados, caducidad 2026-12-16T00:45:35Z; conservar copia verificable antes de caducidad, aún no confirmada. Ubuntu 24.04 Python 3.12.3; macOS 15 Intel Python 3.14.7. B01 transferencia parcial acreditada; validación interna del manifiesto, B04/B05 confinamiento y B07 integración hospedada no acreditados; revalidación no ejecutada. Sin reintento ni escritura remota durante jobs. 4B.3b permanece abierto. No reutilizar autorización.

**4B.3b.4c — Diagnóstico macOS aprobado por Dirección (2026-12-09).** Revisión estática 4c.1–4c.2 y especificación 4c.3 completadas, sin ejecución ni implementación. Fuente: web/feedback-poc/macos-sandbox.sh en ce224f279dd061d4d8a4845eb761181ddeb1cadc. Hipótesis no demostradas: inicialización Python, dependencias dinámicas, mapeo ejecutable, servicios del sistema, sandbox-exec, entorno reducido e importaciones. Hallazgos: inventario dinámico ausente, file-map-executable no explícito, cwd exterior, ausencia de arranque mínimo, sondeos agrupados, comprobación de entorno por patrones y metadatos exteriores permitidos. Causa raíz abierta.

**Especificación diagnóstica 4c.3.** Propuesta: Codex Cloud TGCV Web, GitHub Actions macos-15-intel, base ce224f279dd061d4d8a4845eb761181ddeb1cadc, un run, 5 min, contents:read, sin credenciales persistentes ni API, retención 7 días. D01 inventario; D02 referencia de confianza sin sandbox; D03 reproducción; D04 contraste de hipótesis con variantes predefinidas; D05 importaciones individuales; D06 sondeos; D07 adaptador sintético solo confinado tras todos los controles; D08 evidencias. A01 entorno habitual, A02 reducido, A03 perfil original, A04 cwd interno, A05 mapeo específico, A06 dependencias identificadas, A07 perfil mínimo candidato. S01 usuario ordinario, S02 lista exacta de entorno, S03/S04 lectura/escritura exterior denegadas, S05 contenido repositorio denegado, S06/S07 modificación control/entrada denegada, S08 red denegada, S09 sudo denegado, S10 programas no autorizados denegados, S11 lectura entrada permitida, S12 escritura salida permitida, S13 metadatos conforme a perímetro previamente aprobado. Abortos, ausencia de resultado y excepciones inesperadas son ERROR, no PASS de denegación. Variantes revisadas previamente; sin ampliación dinámica de permisos ni ejecución de adaptador fuera de sandbox. Parada ante incumplimiento de seguridad; conservar evidencia incluso ante aborto. Artefacto: environment.json, runtime-dependencies.json, profiles.json, startup-results.json, security-probes.json, adapter-result.json (si procede), diagnostic-summary.json y SHA256SUMS; sin secretos ni volcados de memoria. Dictámenes independientes de causa, confinamiento y adaptador; ninguno acredita ciclo completo. Mantener deny default, permisos mínimos específicos, código/entrada solo lectura, salida limitada, red y elevación denegadas. 4c.4 consolidación normativa; 4c.5 requiere autorización operativa separada, revisión de activación focal y alcance antes de cualquier push/run. No main, cambios técnicos, rerun ni nueva ejecución por aprobación documental.

**4B.3b.4c.5 — PT0-FEEDBACK-DIAG-001: autorización expresa de Dirección (2026-12-09).** Autorizada preparación e implementación en Codex Cloud TGCV Web (Solo yo), validación local, un commit/push focal condicionado, una única ejecución hospedada y recuperación/consolidación de evidencias. Rama web/pt0-feedback-poc, base exacta ce224f279dd061d4d8a4845eb761181ddeb1cadc; cambios exclusivamente nuevos bajo web/feedback-poc/diagnostics/ y .github/workflows/tgcv-web-feedback-diagnostic.yml. Preservar módulos aceptados y workflow RO-001. Activación push con filtro exacto rama/ruta, evento push, intento 1, repo/ref/SHA workflow-evento coincidentes, padre exacto y lista cerrada de archivos revisados. Antes del push verificar identidad remota/local, diff, regresión local, YAML, permisos, referencias de acciones y todos los disparadores existentes contra diff; STOP si cualquier control falla o no se acredita ausencia de efectos colaterales. Un job macos-15-intel, máximo 5 min, contents:read, checkout sin credenciales persistentes, cero API, retención 7 días. Ejecutar D01–D08, A01–A07 y S01–S13 según especificación 4c.3; variantes acotadas previamente revisadas, sin ampliación dinámica. Fallo de arranque esperado puede permitir siguiente variante predefinida; incumplimiento de seguridad impide adaptador y exige STOP. Adaptador únicamente confinado tras todos los controles; referencias sin sandbox solo código diagnóstico de confianza. Conservar evidencia individual incluso ante aborto, sin secretos ni volcados de memoria; dictámenes separados de causa, confinamiento y adaptador. No main, publicación, escritura Git remota desde runner, modificaciones de componentes aceptados, ampliación de permisos, reintentos ni ciclo completo. Recuperar run/attempt/SHA/job, logs, artefactos/digests, perfiles y resultados; comprobar ausencia de runs colaterales. Autorización consumida por una ejecución; revisión independiente posterior. Pendiente lanzamiento manual de tarea Codex Cloud.

##### 4B.3b.2 — Implementación local verificada; revisión independiente 4B.3b.3 apta (2026-12-09)

**2026-12-09 · Aceptación formal de Dirección.** Cerradas 4B.3b.2 y 4B.3b.3 en alcance local y sintético, candidato 5a61d95825417d1c48f985c309ff8c8385086826. Siguiente: preparar 4B.3b.4, primero ejecución hospedada de solo lectura sin API y después evaluación de escritura remota restringida. No se autoriza todavía activación, ejecución, modificación de main ni ampliación de permisos.

**2026-12-09 · Revisión independiente PT0-TRANS-04B.3b.3 — APTO en revisión independiente; posteriormente aceptado por Dirección.** Comparación 0a5995e33539dbcd516e4f834dd5a7ade958e713 → 5a61d95825417d1c48f985c309ff8c8385086826: ahead 2/behind 0, catorce archivos (siete técnicos, siete maestros); implementación 8536a3cb035459c7a45cb9cd86df31a65bd2f15c. Relectura directa de handoff.py, git_adapter.py, job.py, integration.py, macos-sandbox.sh, templates/feedback.yml, test_jobs.py y documentos de candidato; rama remota coincide. GitHub devuelve cero runs push para ambos commits; main permanece 6d0c02b02fd1095ed309533a5798d76f0b5fa88e. Se revisó fuente oficial fijada de upload-artifact y download-artifact: artifact-digest en output hexadecimal de 64 caracteres compatible, descarga por ID y ZIP bruto soportadas. Orquestación de cuatro jobs con contenidos read, plantilla inactiva, transferencias con validación de identidad y SHA-256, Git local transaccional sin remoto; no se detectó defecto estático bloqueante en alcance local. Las 27 pruebas PASS, npm validate, actionlint y comprobación de entorno constan en informe Codex, no reejecutadas independientemente. B04 confinamiento macOS efectivo, B01/B03 custodia y transferencia hospedadas, B05 perímetro macOS y B07–B09 concurrencia entre runners y escritura Git remota siguen SIN ACREDITAR. La prueba B07 solo demuestra commit Git local en repo sintético; B09 deduplicación local, no distribuida. Tras aceptación de Dirección, preparar 4B.3b.4 con autorización específica, primera ejecución de lectura sin API, sin token de escritura y sin relajar seguridad. Resolver activación desde rama predeterminada o repositorio aislado antes de cambiar workflows; no modificar main ni ejecutar Actions por este dictamen.

Entorno Codex Cloud TGCV Web, repositorio jcarmonabastida-pixel/TGCV, continuar web/pt0-feedback-poc desde 0a5995e33539dbcd516e4f834dd5a7ade958e713, sin reescribir historial. Fuentes normativas strategy/tgcv-web-master. Implementar C01–C08, reutilizando 4B.3a; código y pruebas bajo web/feedback-poc y plantillas YAML inactivas fuera de .github/workflows. Preparar B01–B12 y ejecutar controles locales posibles, regresión S01–S14, sintaxis y revisión de seguridad. Distinguir resultados locales de B01–B12 que requieren runners reales; no declarar acreditación anticipada. Diseñar y documentar mecanismo de aislamiento macOS, permisos efectivos, custodia, identidad, deduplicación y actualización Git condicionada; comprobar fuentes/versiones de acciones y registrar limitaciones. Revisar disparadores antes de push; detener si alcance no garantizado. Preservar workflow manual, sandbox, suites, Home y lockfile. Cero API, sin credenciales nuevas, sin ejecución Actions ni aprovisionamiento real macOS, sin activar workflows, sin main ni publicación. Entregar código, pruebas reproducibles, resultados, riesgos, instrucciones de activación posterior, commits y relectura remota. Autorización solicitada: implementación y pruebas locales Cloud, commit/push restringido, consolidación documental y revisión; 4B.3b.4 requiere autorización separada.

#### PT0-TRANS-04B.3a — Especificación implementada y aceptada por dirección (2026-12-09)

**2026-12-09 · Aceptación formal PT0-TRANS-04B.3a.** Dirección acepta el cierre en alcance de simulación determinista, candidato 0a5995e33539dbcd516e4f834dd5a7ade958e713, revisión independiente registrada en 3a92cf0bea889f8408e631ec371a237641890bb9. S01–S14 PASS reportados por Codex, código revisado independientemente, sin reejecución independiente. No acredita agente real, autenticidad de artefactos, persistencia entre jobs, concurrencia distribuida ni integración Git efectiva. Siguiente 4B.3b: especificar aislamiento, permisos y controles entre jobs; requiere autorización separada. No API, Actions, main, publicación ni F1.

Ingeniería en Codex Cloud; rama propuesta web/pt0-feedback-poc desde candidato acreditado 8314cbf205619f75f4a2222a5835eefdd1cbdcff; fuentes normativas vigentes en strategy/tgcv-web-master. No fusionar indiscriminadamente ramas. Consumo API 0 USD, ninguna credencial nueva.

**Componentes:** (1) contrato de ejecución y validación de esquema, autorización, identidad, alcance y límites; (2) coordinador TGCV Web Feedback acotado; (3) gestor de estado, iteraciones, SHA, concurrencia y deduplicación; (4) adaptador del workflow acreditado sin alterar controles; (5) agente simulado determinista sin API; (6) control independiente de integración y alcance del parche; (7) pruebas y evidencias.

**Máquina de estados:** AUTORIZADO → VALIDANDO → CLASIFICANDO. PASS → revisión humana y fin; FAIL corregible dentro de límites → CORRIGIENDO → VERIFICANDO → NUEVO SHA → VALIDANDO. Cualquier fallo de identidad, seguridad, alcance, evidencia o límite → PARADA y escalado; fallo transitorio solo según reintento autorizado. Verificar SHA vigente antes de integrar; duplicados no generan nueva intervención. Cada transición requiere condición verificable y registro. El agente no controla transiciones ni aceptación.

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

**Restricciones:** preservar workflow manual, matriz 3×3, sandbox Chromium, pruebas y custodia. No instalar Codex GitHub Action, aprovisionar macOS, crear claves, consumir API, ejecutar GitHub Actions, modificar main, publicar ni iniciar 4B.3b. Workflows candidatos sin disparadores activos; revisar disparadores preexistentes del repositorio antes de push y detener si no puede garantizarse el alcance autorizado. No afectar Home ni SP4.

**Criterios de cierre:** contrato implementado y validado; coordinador acotado y determinista; S01–S14 PASS; separación de responsabilidades; workflow acreditado preservado; controles técnicos y sintaxis PASS; cero consumo API; código y documentación persistidos y relectura remota verificada. La simulación no acredita agente real ni ciclo real.

**Paquete de autorización propuesto:** creación de rama aislada, implementación y pruebas deterministas en Codex Cloud, revisión técnica y seguridad, commit/push restringido y verificación remota, consolidación de maestros afectados. Pendiente autorización expresa; la aprobación documental no autoriza ejecución.


Cuando la ficha autorice realimentación autónoma, Codex Cloud implementa y valida técnicamente; GitHub Actions ejecuta navegador sobre candidato identificado y devuelve resultados al agente auxiliar Codex GitHub Action, que diagnostica y propone correcciones; un control determinista integra y solicita nueva validación sobre el nuevo SHA. PASS conduce a revisión y aceptación humana; FAIL funcional o a11y conduce a corrección; fallo transitorio admite reintento limitado; seguridad, alcance excedido, bloqueo o presupuesto agotado obligan a detener y escalar. La autorización inicial debe fijar límites de iteraciones, tiempo y coste; propuesta inicial tres ciclos de corrección, pendiente de concretar. No debilitar pruebas ni protecciones. Mantener ejecución manual Run workflow como alternativa permanente. Realimentación: paquete, rama, SHA, Run ID, enlace, pruebas/motor/dimensión, errores, informes, trazas, capturas, infracciones axe e historial de correcciones. Usar informes estándar y mínimo privilegio; tratar resultados como datos no confiables, impedir bucles y duplicados, proteger credenciales y evidencias en repositorio público. Evaluación documental: no se ha acreditado una interfaz soportada para reanudar automáticamente la tarea Cloud original desde Actions; se selecciona Codex GitHub Action frente a SDK/CLI por menor infraestructura adicional. Selección técnica, permisos, costes y ejecución requieren autorización separada.

```mermaid
flowchart TD
 A["Dirección · autorización del paquete"] --> C["Codex Cloud · ingeniería y calidad"]
 C --> G["GitHub · rama y SHA"]
 G --> V["Actions · E2E y axe"]
 V --> R{"Resultado"}
 R -->|PASS| H["Dirección y ChatGPT · aceptación"]
 R -->|FAIL| F["Realimentación automática"]
 F --> D["Codex · diagnóstico y corrección"]
 D --> L{"Alcance y límites"}
 L -->|Dentro| C
 L -->|Fuera o bloqueo| E["Escalar a Dirección"]
 classDef primary fill:#176B78,color:#fff,stroke:#176B78
 classDef auxiliary fill:#9C542F,color:#fff,stroke:#9C542F
 class C,D,H primary
 class V,F auxiliary
```

Antes de acreditar paso 4, revisar candidato e integrar selectivamente en main únicamente el workflow permanente y auxiliares imprescindibles, bajo autorización separada. El workflow recuperará el SHA candidato autorizado sin integrar el desarrollo web ni publicar. Mantener lanzamiento manual disponible.

#### Acreditación del ejecutor auxiliar y antecedentes de integración

C03.4 (run 48132749450) acredita sandbox efectivo mediante perfil específico, UID ordinario, PID anidado y seccomp; C03.5 (run 48134895690, job 147720644781) acredita full: 330/369 E2E y 51/54 a11y PASS, cero FAIL, 42 exclusiones justificadas (F18–F26 escritorio, F33–F34 tableta/móvil, A04 escritorio); A04 6/6 PASS. Candidato 8314cbf205619f75f4a2222a5835eefdd1cbdcff; workflow main 6d0c02b02fd1095ed309533a5798d76f0b5fa88e. Informes 16201093024 y 16200448566, retención siete días; metadatos y logs verificados, ZIP no inspeccionados. Véase Development Progress.

Los siguientes registros describen estados históricos anteriores a C03.5, no el estado vigente.

Revisión independiente de candidato PT0-TRANS-03 (2026-12-08): GitHub confirma base 061fb6f4c87e3b1ff68c74772f815d3b3a05127e; implementación ee7e0bc3473c3ef2405cb0e484b0762cd85c1f46; punta 8a61100e015a61f27fe0d53390c95846ef269825; 2 commits, 13 archivos afectados, cero ejecuciones push asociadas al SHA final. Revisados directamente workflow, Playwright, Astro y suite axe; el contrato de matriz 3×3, sandbox Chromium, modalidades, custodia 7 días y control positivo se encuentran implementados. Los PASS de npm ci, validate, 369 E2E y 54 a11y descubiertos, actionlint, servidor y limpieza proceden del informe de Codex, no de nueva ejecución independiente. La ejecución real de navegadores permanece pendiente. El workflow no figura en Actions de main (404); la rama candidata diverge de strategy/tgcv-web-master (2 ahead, 9 behind), por lo que su documentación no debe fusionarse sin reconciliar las decisiones posteriores, en especial PT0-TRANS-04B. Dictamen: candidato apto para preparar paso 4, condicionado a integración selectiva del workflow en main y autorización expresa, verificación de referencia, seguridad y ejecución. Sin tocar main, ejecutar Actions, publicar o cerrar PT0.

Integración selectiva autorizada por dirección (2026-12-08): workflow permanente .github/workflows/tgcv-web-browser-validation.yml incorporado exclusivamente a main en 763240b64915e39c7153e4767bd66a62956d06e0, blob 8c14b52d85af0e0d58868297ec224f9fa1b0032f idéntico al candidato 8a61100e015a61f27fe0d53390c95846ef269825. API Actions confirma workflow activo ID 445678261. Incidencia no prevista: push a main activó workflows de investigación preexistentes runs 48089812169 y 48089812191, en progreso al consultar; no cancelados ni modificados. No se lanzó el workflow web. Paso 4 requiere autorización separada; seleccionar main como referencia del workflow, rama web/pt0-browser-auxiliary, SHA candidato completo y modalidad full. No se integra código web ni se publica. 4B permanece pendiente.

#### 7.7.1 Transición PT0

1. Consolidar maestros e instrucciones permanentes, con verificación remota.
2. Simplificar configuración Cloud y habilidad de inicio; conservar red restringida y procedimiento explícito de rama/SHA. No exigir acreditación automática del setup.
3. Encargar a Codex un paquete acotado: workflow auxiliar, integración Astro–Playwright y suite básica de accesibilidad.
4. Acreditar ejecución real segura de los tres motores, página/DOM, captura y axe; registrar resultados y corregir defectos dentro del alcance. **Cerrado y aceptado por dirección (2026-12-08; C03.5 PASS).**
4B. PT0-TRANS-04B: diseñar, implementar y acreditar el ciclo autónomo de realimentación, diagnóstico, corrección y revalidación bajo autorización separada, después del paso 4 y antes del cierre.
5. Revisar coherencia documental y evidencia mínima, incluida acreditación 4B, aceptar PT0 expresamente y preparar diagnóstico inicial F1 bajo autorización separada.

La prueba Cloud comunicada por dirección el 2026-12-08 acredita descarga 3/3, npm ci y controles técnicos previos, pero ningún motor completó navegación segura: Chromium sin sandbox utilizable, Firefox falla al crear página por uid_map de solo lectura y WebKit carece de seis bibliotecas. Setup v4–v6 no acreditado. No se declara imposibilidad permanente de la plataforma. Se termina la investigación del entorno actual y se mantiene abierta la posibilidad futura de ejecutar navegadores en Cloud.

## 8. Hoja de ruta y dependencias

| Fase | Alcance | Resultado |
| --- | --- | --- |
| F0 | Preparación del entorno y de Codex | Entorno preparado, instrucciones persistentes y conocimiento verificable del repositorio |
| F1 | Layout y páginas estáticas — SP1 | Web principal completa en estructura y contenidos estáticos, preparada para documentación y demostradores |
| F2 | Contenidos detallados, integración editorial y aprendizaje — SP2 | Biblioteca Starlight integrada y mecanismo permanente de sincronización editorial |
| F3 | Evidencias científicas — SP3 | Expedientes y artefactos trazables |
| F4 | Playground y demostrador completo — SP4 | Dos experiencias diferenciadas e integradas en la web |
| F5 | Validación integrada y preparación para publicación | Versión candidata validada, sin publicación |

F0 precede a la implementación. La primera tarea Codex es exclusivamente de lectura y diagnóstico. F1 establece infraestructura compartida; F2 y F3 integran contenidos y evidencias; F4 incorpora experiencias interactivas; F5 valida el conjunto. La auditoría de activos científicos y motores puede adelantarse durante F1 y F2 sin iniciar su integración. El detalle de paquetes se mantiene en [Work Packages](TGCV_WEB_WORK_PACKAGES.md) y las condiciones de cierre en [Acceptance Criteria](TGCV_WEB_ACCEPTANCE_CRITERIA.md). Mantener revisión privada de la web hasta autorización expresa de publicación.

### 8.1 Validación integrada F5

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

## 9. Arquitectura documental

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

Las instrucciones de Codex se organizan en tres niveles:

| Nivel | Persistencia | Función |
|---|---|---|
| AGENTS.md raíz | Permanente | Principios generales TGCV y reglas del repositorio |
| web/AGENTS.md | Permanente | Arquitectura web, diseño y desarrollo Astro |
| Prompt de cada paquete | Temporal | Objetivo, alcance y criterios de aceptación de la tarea |

El mapa de fuentes permite recuperar documentación específica sin concentrar todo el conocimiento en un único prompt. Revisar y preservar las instrucciones válidas del web/AGENTS.md existente antes de sustituirlo. El diagnóstico inicial debe aportar resultados contrastables y rutas exactas; pedir la lectura del repositorio no acredita por sí mismo la comprensión de Codex. Los nombres de documentos de gestión respetarán las convenciones del repositorio. El mapa de fuentes distinguirá documentos normativos, históricos, científicos y activos de software reutilizables; no todos los Markdown tienen igual autoridad.

## 10. Control y seguimiento

**Cierre documental de cada avance.** Recuperar fuentes vigentes de GitHub, ejecutar el bloque autorizado, integrar decisiones, implementación, resultados y limitaciones en los documentos afectados, persistir y verificar por relectura remota, registrar siguiente paso y solo entonces continuar. GitHub es fuente de verdad; la memoria de conversación no sustituye documentación operativa. La auditoría PT0.7 no aplaza este requisito.

La planificación inicial comprende cuatro subproyectos, seis fases y 41 paquetes: F0 7, F1 7, F2 8, F3 7, F4 11 y F5 1. A estos 41 paquetes originales se añaden los cinco SP2-IE aprobados (§4.5): 46 identificadores de primer nivel, sin contar desgloses internos de PT0.5, CD1 ni PT1.1.1–PT1.1.3, que son actividades internas de PT1.1 conforme a DEC-SP1-BILINGUAL-001. La distribución original representa alcance, no duración ni porcentaje de avance. Mantener un registro único de paquetes en GitHub con ficha operativa de diez campos: identificador (fase, subproyecto y paquete), objetivo (resultado esperado), alcance autorizado (qué puede hacer Codex), exclusiones (qué no debe modificar), fuentes (documentos, código y artefactos autorizados), dependencias (paquetes previos necesarios), entregables (resultados concretos), validación (pruebas y comprobaciones), aceptación (condiciones de cierre) y consolidación (rama, commits y documentación). Incluir el procedimiento ejecutable dentro de la ficha, con sus pasos, condiciones y restricciones; registrar resultado de verificación y estado. Permite continuar entre sesiones sin depender del historial de conversaciones.

## 11. Preparación para iniciar el desarrollo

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

## 12. Base de desarrollo

Repositorio jcarmonabastida-pixel/TGCV; rama strategy/tgcv-web-master; documentación 06_WEB/; proyecto web/; entorno objetivo Codex Cloud y revisión mediante preview privada pendiente de acreditación. Commit de implementación Home ec78d8089. La línea base auditada y los procedimientos de sincronización se mantienen en [Technical Baseline](TGCV_WEB_TECHNICAL_BASELINE.md). No considerar cerradas la denominación TGCVLab, el formulario de participación ni la implementación técnica de los motores interactivos sin sus decisiones específicas.

## Anexo A. Antecedentes de preparación técnica y documental

Los registros siguientes conservan resultados y decisiones de preparación histórica; los procedimientos vigentes se rigen por §7 y Technical Baseline. No constituyen instrucciones de ejecución local ordinaria.

### Antecedente PT0.5.3 — Evidencia histórica de preparación local (respaldo auxiliar)

La migración se ejecutó en siete etapas: limpieza de pruebas temporales, verificación de sincronización remota, clon completo provisional, comprobación de equivalencia, sustitución controlada, restauración de dependencias y validación Astro, y validación final de Codex. Los únicos directorios ignorados eran web/.astro, web/dist y web/node_modules, regenerables. Detener Astro antes de git worktree move. Ante Permission denied, detener la secuencia, liberar posibles procesos con el directorio abierto y verificar el estado antes de reintentar; no usar sudo, fuerza ni eliminación. Colocar el clon sin sobrescribir destinos. Conservar respaldo hasta autorización expresa de retirada.

| Control de cierre PT0.5.3 | Resultado histórico |
|---|---|
| Clon independiente e integridad versionada | PASS; HEAD ff23f832ee93d154a5acc9fd925df7aeb6e23ed7 |
| Restauración npm ci | 371 instalados, 372 auditados, 0 vulnerabilidades notificadas |
| Compilación Astro | PASS; 14,98 s; dos páginas; Pagefind correcto |
| Visualización Home | Confirmada por usuario; sin acta separada escritorio/móvil |
| Lectura proyecto, estado y metadatos Git | PASS ambos perfiles mediante exec |
| Escritura audit | Denegación comprobada directamente y archivo inexistente |
| Escritura dev | PASS; creación y comprobación efectiva |
| Aislamiento exterior y red | PASS dentro del alcance ensayado |
| Limpieza final | PASS; Git limpio, 0/0 frente a upstream local |
| Cambios remotos durante migración | Ninguno |

PT0.5.3 cerrado. Codex utiliza Bubblewrap integrado; no instalar otro por la mera advertencia. En exec no interactivo se rechazan solicitudes de aprobación: revisar excepciones mediante sesión interactiva humana, sin alterar políticas ni activar revisión automática. No confundir validación exec con prueba independiente de todas las capacidades interactivas.

### PT0.5 — Entorno de ejecución, comandos y controles técnicos

| Identificador | Actividad |
|---|---|
| PT0.5.1 | Verificación del entorno local |
| PT0.5.2 | Instalación y configuración de Codex CLI |
| PT0.5.3 | Permisos y restricciones de acceso |
| PT0.5.4 | Dependencias y comandos de desarrollo |
| PT0.5.5 | Pruebas automatizadas y calidad del código |
| PT0.5.6 | Validación visual y accesibilidad |
| PT0.5.7 | Controles de integración editorial |
| PT0.5.8 | Flujo Git y consolidación |

Avanzar por orden, sin instalar herramientas innecesarias. PT0.5.1 y PT0.5.2 establecieron la línea base y autenticaciones independientes: Codex mediante cuenta ChatGPT sin necesidad de clave API, GitHub CLI mediante SSH conservando la clave existente. Versiones históricas verificadas: Ubuntu 24.04.5 LTS, WSL2 6.18.33.2, Git 2.43.0, Node 22.23.5, npm 10.9.9, Python 3.12.3, Astro 7.4.14, Starlight 0.43.2, IBM Plex Sans 5.3.0, Markdown Remark 7.3.0, Codex CLI 0.174.0, gh 2.45.0, rg 14.1.0 y jq 1.7. No son una orden de actualización o reinstalación. Los procedimientos de autenticación alternativos y los comandos fallidos descartados se documentan en Technical Baseline §7.1–7.3. Aplicar los dos perfiles técnicos verificados (auditoría y desarrollo) y consolidación supervisada, según las decisiones posteriores de PT0.5.3; no habilitar acceso ilimitado. Las fuentes externas requieren habilitación selectiva. Consultar Technical Baseline para configuración y pruebas efectivas, Work Packages para entregables y Development Progress para estado.

### PT0.5.4 — Dependencias y comandos de desarrollo

| Actividad | Objetivo |
|---|---|
| PT0.5.4.1 | Resolver operativamente el arranque Astro en segundo plano |
| PT0.5.4.2 | Analizar las siete dependencias extraneous |
| PT0.5.4.3 | Establecer política de gestión de dependencias |
| PT0.5.4.4 | Definir comandos habituales de desarrollo |
| PT0.5.4.5 | Validar y cerrar el entorno operativo |

El lanzador nativo background de Astro 7.4.14 falló repetidamente con timeout de 30 s, también mediante Node directo; no se demostró causa raíz. La alternativa con ASTRO_DEV_BACKGROUND=1 y nohup se validó en 22,693 s, con bloqueo/PID correcto, HTTP 200, localhost:4321, status, logs, stop y liberación del puerto. No modificar código instalado, dependencias ni timeout para resolverlo. Encapsular la alternativa en dev:bg y conservar dev, dev:status, dev:logs, dev:stop, build y preview conforme al catálogo de comandos; distinguir comandos existentes de scripts pendientes de implementación. Consultar Technical Baseline §7.4 para procedimiento reproducible y actas. Las advertencias de contenidos docs/i18n se tratarán en SP1/SP2 y site/sitemap en F5; no impiden la línea base. Las siete dependencias extraneous persistieron tras npm ci: no eliminarlas por esa etiqueta; aplicar la política de dependencias aprobada y el análisis del lockfile.

#### Política de dependencias aprobada (PT0.5.4.3)

| Aspecto | Política |
|---|---|
| Gestor | npm |
| Instalación reproducible | npm ci |
| Archivo de bloqueo | Versionado obligatorio |
| Dependencias existentes | Conservar salvo justificación técnica |
| Nuevas dependencias | Autorización previa |
| Actualizaciones | Autorización previa |
| Opcionales | Respetar resolución de npm |
| Auditoría | npm audit |
| Correcciones automáticas | Autorización previa |
| Modificación manual de node_modules | Prohibida |
| Dependencias globales | Limitadas a herramientas del entorno |
| Node y npm | Mantener línea base validada |

Codex puede inspeccionar dependencias, analizar incompatibilidades, ejecutar instalaciones reproducibles dentro de permisos autorizados y proponer mejoras. No ejecutar por iniciativa propia npm update, npm audit fix, npm audit fix --force, npm prune, instalaciones nuevas ni cambios de versiones. La inspección del lockfile confirmó 7/7 paquetes opcionales y versiones coincidentes: @img/sharp-wasm32 0.35.6, @napi-rs/wasm-runtime 1.2.7, @emnapi/core 1.11.3, @emnapi/runtime 1.11.3, @emnapi/wasi-threads 1.2.3, @tybys/wasm-util 0.10.5 y tslib 2.9.1. Conservarlos; causa exacta de etiqueta extraneous no determinada. Technical Baseline contiene relaciones y pruebas completas.

#### Catálogo operativo aprobado (PT0.5.4.4)

El catálogo completo, con finalidad, comandos y estado, reside en Technical Baseline §7.4.4. Su aprobación no implica que los scripts estén implementados. Desarrollo general: npm ci, dev, build, preview, audit y ls; pendientes dev:bg, dev:status, dev:logs y dev:stop. Calidad: check, lint, format:check, test y validate implementados y validados; format y test:watch disponibles. Pendientes test:e2e, test:a11y y check:links. SP2: content:sync y content:check; SP3: evidence:check; SP4: test:playground, test:fullchain y test:value-explorer, nombres previstos, implementación en sus paquetes. La equivalencia Full Chain es validación técnica, no nueva validación científica. Mantener perfiles Codex y consolidación Git supervisada; creación de ramas, commits, pushes e integraciones sujetos a PT0.5.8. Distinguir explícitamente comandos para ejecutar ahora de comandos informativos o de referencia.

#### Cierre histórico PT0.5.4

PASS: rama strategy/tgcv-web-master, HEAD ff23f832ee93d154a5acc9fd925df7aeb6e23ed7, 0/0 frente a upstream local, sin cambios pendientes antes de compilar, Node 22.23.5, npm 10.9.9, Codex CLI 0.174.0, servidor detenido, compilación 9,83 s, dos páginas y Pagefind correcto. PT0.5.4 cerrado; PT0.5 alcanzó 4/8 actividades cerradas (50 %). No implica implementación de scripts pendientes ni resolución de advertencias conocidas. Acta completa en Technical Baseline §7.4.5.

### PT0.5-CD1 — Consolidación documental intermedia

Actividad aprobada en página 88, intercalada entre PT0.5.4 y PT0.5.5; no sustituye PT0.7.

CD1.5 exige una prueba independiente de continuidad documental desde GitHub, sin memoria de conversaciones anteriores ni PDF: recuperar decisiones, procedimientos, estado de suspensión y pendientes, sin exigir la operacionalización todavía pendiente. PT0.7 exige una segunda prueba independiente de continuidad y operatividad integral tras completar y aceptar PT0.5.5–PT0.5.8 y PT0.6: comprobar la línea base técnica, visual y funcional, herramientas y controles de calidad, perfiles y procedimientos efectivos, y preparación para iniciar F1. Reutilizar evidencias vigentes de CD1 sin duplicar comprobaciones innecesarias; verificar cambios y carencias posteriores. Ninguna prueba autoriza por sí misma reanudar F0, iniciar F1 o publicar. Mantener suspendida la selección e instalación de herramientas durante CD1 y después de su cierre hasta autorización expresa de continuación.

| Paso | Actividad | Entregable |
|---|---|---|
| CD1.1 | Verificar GitHub | Referencia remota y coincidencia local verificadas |
| CD1.2 | Crear rama específica | web/f0-documentation-consolidation desde strategy/tgcv-web-master |
| CD1.3 | Persistir plan y documentos | Documentos completos, autocontenidos, versionados |
| CD1.4 | Incorporar AGENTS y reconciliar maestros | Instrucciones activas y maestros afectados; integración editorial en su rama independiente |
| CD1.5 | Verificar integridad y coherencia | Auditoría de cobertura, decisiones, procedimientos, restricciones y contradicciones |
| CD1.6 | Consolidar y sincronizar | Integración autorizada en strategy/tgcv-web-master y sincronización local |

El cierre de CD1 no autoriza reanudar PT0.5.5 ni otro paquete; el punto histórico de suspensión queda documentado y la continuación requiere decisión posterior del usuario. No intervenir en main. La aceptación de CD1 exige completitud, integridad, coherencia, trazabilidad, operatividad y continuidad: poder iniciar una conversación nueva, sin memoria de esta conversación ni acceso al PDF, y continuar el desarrollo exclusivamente desde los documentos persistidos en GitHub y las fuentes que identifican. Auditar las quince unidades (doce documentos, dos AGENTS y maestros afectados), contrastar requisitos y textos completos, integrar modificaciones en sus apartados, eliminar contradicciones y redundancias internas, y verificar cobertura transversal y contenido recuperado. No reutilizar como base los documentos eliminados en el reinicio. No confundir número de páginas revisadas ni igualdad de archivos con aceptación documental. Distinguir decisiones aprobadas, propuestas y validaciones pendientes. No declarar implementado lo diseñado. Excluir credenciales, configuraciones sensibles y rutas personales absolutas de documentos públicos; utilizar guía local. Aplicar CD1-PERSIST-001: en cada conversación con avances, analizar el trabajo, identificar decisiones y requisitos, actualizar directamente los documentos afectados, persistir en GitHub dentro de los límites autorizados, verificar referencia remota y contenido recuperado e informar resultados y pendientes. No esperar a un hito futuro ni a completar un documento. Mantener explícito su estado de elaboración. Si falla la escritura, comunicar el bloqueo sin declarar consolidación. La persistencia parcial no acredita completitud. GitHub es fuente de verdad; conversación no es repositorio documental.

### PT0.5.5 — Herramientas de pruebas y calidad

Infraestructura compartida, ligera y compatible con Astro para páginas estáticas, integración editorial, dosieres científicos y componentes interactivos.

| Herramienta | Finalidad | Incorporación propuesta |
|---|---|---|
| Astro Check | Validación componentes Astro | PT0.5.5 |
| TypeScript | Comprobación tipos | PT0.5.5 |
| ESLint | Calidad código | PT0.5.5 |
| Prettier | Formato consistente | PT0.5.5 |
| Vitest | Unitarias y lógica funcional | PT0.5.5 |
| Playwright | Funcionales navegador | PT0.5.6 |
| axe-core | Accesibilidad automatizada | PT0.5.6 |

Vitest especialmente relevante para equivalencia del motor Full Chain e interacciones Value Explorer del demostrador integrado. No herramientas redundantes, framework adicional innecesario ni pruebas artificiales para porcentajes de cobertura. Pruebas vinculadas a requisitos funcionales y criterios de aceptación reales. Estado histórico previo a consolidación (2026-12-06): PT0.5.5 reanudado expresamente tras CD1; 6/8 actividades completadas. Selección aprobada e instalación local verificada; configuración, validación efectiva y consolidación pendientes. No autoriza otros paquetes.

### Actualización operativa PT0.5.5 — 2026-12-06

Estado histórico previo a consolidación (2026-12-06): PT0.5.5 reanudado expresamente tras CD1; 6/8 actividades completadas. Selección aprobada e instalación local verificada; configuración, validación efectiva y consolidación pendientes. No autoriza otros paquetes.

Consultar Technical Baseline y Development Progress para selección aprobada, instalación local y configuración pendiente; no asumir scripts disponibles ni iniciar Codex por este avance.


### Estado histórico de consolidación PT0.5.5 — 2026-12-06

PT0.5.5: consolidación técnica verificada en GitHub, commit 2c704ccb7d7da6cd5127b9bd38d9261f2aa55900, rama strategy/tgcv-web-master. 21 archivos (15 modificados, 6 nuevos), 2913 inserciones y 269 eliminaciones. Validación local final aportada por usuario: Astro Check 19 archivos 0/0/0, ESLint y Prettier PASS, Vitest 8/8 (1,51 s), build 9,78 s, dos páginas y Pagefind; advertencias docs/i18n/site conocidas. Push y árbol limpio, divergencia 0/0 según salida local; cabecera, inventario y package.json recuperados directamente de GitHub. Nueve devDependencies exactas, validate secuencial estricto; test:watch confirmado por usuario. Instalación limpia final no repetida; dos extraneous residuales no se eliminan manualmente. No equivale a validación integral de navegador, accesibilidad o Codex. PT0.5.5.8 técnicamente completado; cierre formal en Development Progress tras reconciliación. PT0.5.6 requiere autorización expresa.


## Anexo histórico — CI-003 y contrato de validación sustituido

Material no normativo, conservado para trazabilidad. No ejecutar las instrucciones de este anexo.

## PT0 · Estado CI-003 — 2026-12-08

Run [47951746360](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/47951746360), intento 1, completed/failure; candidato 58ead5daa6d5d7592f3ff752dd7979ff3eb520e0, control b6571bef154f2648220867f3fc922cf4a7f29fdc. Inventario, provisión e instalación de tres motores superados. Preflight negativo; el colector devuelve código 1 ante controles no superados, no implica ausencia de evidencia. Artefacto agregado publicado. PT0 permanece abierto; no autoriza CI-004, Fase 1 ni publicación. Los resultados históricos anteriores no representan el estado vigente.

PC01 — CERRADO en alcance de implementación y regresión simulada. Candidato de código 6d86d49eb39918f7acda9898ec8a306e2bd2408c; evidencia reproducible en web/pt0-validation, commit 3dd7098574b9a613c871ed4304d506284ce42407, archivos .github/validation/pc01-regression.py y pc01-regression-results.md. Identidad Git del módulo verificada, sintaxis Bash PASS, regresión Bash 9/9 (18 invocaciones), colector y validador 9/9 con interfaces simuladas, lógica aislada 27/27. Perfil temporal Chromium/AppArmor, sandbox conservado por diseño, preparación y limpieza integradas en G05/G09. Validación real del perfil y sandbox pendiente en runner autorizado; no constituye aceptación de PT0. PC02 — implementación y regresión simulada completadas: doble control button-name (detección deliberada y ausencia tras reparación), diagnóstico axe_control_false_positive integrado en colector y validador. Evidencia en web/pt0-validation, e67cbf99bac8d94fb317dd152e15351c001537ac, .github/validation/pc02-regression-results.md y dos bancos reproducibles. 5/5 instrumento y 27/27 agregación/esquema ejecutados con interfaces simuladas; ejecución independiente Node, comprobación DOM real y axe en tres motores pendientes. PC02 — CERRADO en alcance de implementación y regresión simulada. Comprobación final V8 de cuatro cuerpos JavaScript 4/4 PASS; reejecución de ambos bancos persistidos con interfaces simuladas 5/5 y 27/27 PASS. Evidencia final: ca605f52cc8594b84d65428f77a3bba4ff4429ab. No equivale a aceptación de PT0 ni a ejecución nativa Node. PC03 — CERRADO en alcance de implementación y regresión simulada. Diagnósticos por navegador y etapa mediante stageReasons, conservación de causas simultáneas y filtrado/validación por lista permitida y estado FAIL/BLOCKED. Código 60a04dbbe4306b646f9d3fed53f37c2524a9f8f5; banco 019f8182bc4ded627329b43bd721d8562d104edc; evidencia final 05d95ba18fea435c408d7f243f07f2e602573ec1 en web/pt0-validation. Regresiones simuladas 53/53 (PC01 agregación 9, PC02 32, PC03 12); banco PC03 recuperado y repetido 12/12. Node nativo, Bash PC01 y validación real de navegadores/AppArmor pendientes de comprobación; no constituye aceptación de PT0. Siguiente paso: revisión integral del candidato y preparación de solicitud CI-004. CI-004 requiere autorización separada. No relajar controles ni publicar logs brutos.


### 7.7 Workflow principal de validación transversal

El workflow principal `.github/workflows/tgcv-web-validation.yml` constituye la infraestructura común, modular y reutilizable de validación de los cuatro subproyectos SP1–SP4. Se utilizará durante la preparación del entorno (PT0), el desarrollo iterativo y la aceptación final de los paquetes de trabajo. No crear un workflow independiente por tipo de prueba cuando los módulos comunes sean suficientes. La modalidad y los controles exigibles se fijan en la ficha autorizada de cada paquete; la aceptación final exige todos los controles aplicables, sin sustituir la revisión humana, editorial o científica.

#### 7.7.1 Arquitectura modular

```mermaid
flowchart TD
    I["Inicio autorizado · rama, SHA y modalidad"]
    P["Preparación · entorno, npm ci, lockfile e integridad"]
    Q["Calidad técnica · check, lint, formato, Vitest y build"]
    B["Preparación de navegadores · Playwright y dependencias"]
    S["Preflight · lanzamiento seguro y prueba sintética"]
    T["Pruebas E2E, responsive y accesibilidad"]
    C["Chromium · escritorio, tablet y móvil"]
    F["Firefox · escritorio, tablet y móvil"]
    W["WebKit · escritorio, tablet y móvil"]
    E["Resultados, evidencias autorizadas e integridad final"]
    I --> P
    P -->|technical o full| Q
    P -->|preflight o browser| B
    Q -->|full| B
    Q -->|technical| E
    B -->|preflight| S --> E
    B -->|browser o full| T
    T --> C
    T --> F
    T --> W
    C --> E
    F --> E
    W --> E
```

La matriz objetivo conserva los nueve proyectos de `web/playwright.config.ts`: Chromium, Firefox y WebKit, cada uno en escritorio (1440 × 900), tablet (768 × 1024) y móvil (390 × 844). Las pruebas de navegador incluyen las suites E2E y de accesibilidad aplicables y evidencias visuales autorizadas. El esquema expresa módulos lógicos, no ejecución paralela obligatoria; inicialmente se conserva la configuración serial vigente. Reutilizar la configuración y scripts del proyecto Astro, evitando duplicar reglas de validación en YAML. El módulo browser incluye la compilación necesaria para servir el sitio localmente, aunque no ejecuta por sí solo todos los controles de calidad técnica.

#### 7.7.2 Modalidades y alcance de ejecución

| Modalidad | Alcance | Aplicación |
|---|---|---|
| `preflight` | Verificar entorno, instalación reproducible, integridad, disponibilidad y lanzamiento seguro de navegadores; comprobación sintética de navegación y axe-core. No equivale a superar las suites TGCV. | Preparación PT0 y comprobación de cambios de infraestructura. |
| `technical` | Validación integrada mediante `npm run validate`: check, lint, formato, Vitest y build. | Desarrollo iterativo, cambios de código y regresión técnica. |
| `browser` | Preparar navegadores y ejecutar pruebas E2E, responsive y accesibilidad aplicables, con evidencias visuales autorizadas. | Desarrollo iterativo de interfaz, navegación e interacciones. |
| `full` | Combinar validación técnica y de navegador, incluyendo la matriz completa de nueve proyectos y las suites aplicables. | Validación integral y aceptación final de paquetes cuando corresponda. |

La modalidad no amplía por sí sola el alcance autorizado. Registrar controles ejecutados, omitidos, fallidos o bloqueados y no presentar una ejecución parcial como validación integral. La modalidad full no implica aceptación automática ni publicación.

#### 7.7.3 Integración con el ciclo de trabajo

Codex Cloud prepara y corrige código y pruebas, ejecuta controles técnicos y unitarios disponibles y analiza los resultados de Actions; GitHub Actions ejecuta los controles reproducibles sobre la referencia candidata autorizada. Los informes deben identificar rama, SHA, Run ID, versiones, modalidad, resultados y evidencias, con custodia compatible con el carácter público del repositorio. La transferencia de resultados a Codex se realizará mediante referencias y destinos autorizados, sin presuponer acceso automático. La ejecución, consolidación y publicación mantienen autorizaciones separadas.

#### 7.7.4 Activación controlada por fase

Aprobado por dirección el 2026-12-07. El mismo workflow principal se utilizará en ambas fases; cambia el mecanismo de activación, no el contrato de validación.

| Etapa | Activación | Condiciones |
|---|---|---|
| PT0 — Preparación y acreditación | Evento `push` limitado a una rama específica de validación expresamente autorizada. | Configuración de ejecución versionada y aprobada con rama candidata, SHA exacto y modalidad; no trabajar en main ni activar workflows de investigación ajenos. El push desencadenante requiere autorización previa de ejecución. |
| Fase 1 en adelante | Lanzamiento manual bajo demanda mediante **Run workflow** (`workflow_dispatch`). | Integración del workflow expresamente autorizada en la rama predeterminada para habilitar el lanzamiento manual; seleccionar y verificar la referencia candidata autorizada, nunca ejecutar el desarrollo o la validación sobre main. No implica autorización anticipada de dicha integración. |

No activar pruebas indiscriminadamente ante cambios ordinarios. Durante PT0, delimitar el filtro de rama y el mecanismo de disparo para evitar ejecuciones accidentales; comprobar la identidad de la referencia candidata antes de instalar o ejecutar. La referencia que contiene el workflow y la referencia candidata pueden diferir: registrar ambas y comprobar la correspondencia del SHA candidato con la autorización y la rama declarada. Detenerse ante discrepancias. La rama concreta de validación, los filtros y el procedimiento de disparo se concretarán en la especificación técnica.

```mermaid
flowchart TD
    D["Dirección · paquete y ejecución autorizados"]
    P["PT0 · push controlado a rama específica"]
    M["Fase 1 en adelante · Run workflow"]
    C["Configuración versionada · rama, SHA, modalidad"]
    F["Formulario manual · rama, SHA, modalidad"]
    V["TGCV Web Validation · verificar autorización y referencia"]
    T["Ejecutar módulos de la modalidad seleccionada"]
    E["Resultados y custodia según clasificación"]
    D --> P --> C --> V
    D --> M --> F --> V
    V --> T --> E
```

#### 7.7.5 Formulario de lanzamiento manual — TGCV Web Validation

Contrato funcional aprobado para la interfaz objetivo de GitHub Actions a partir de Fase 1. La implementación utilizará los controles nativos de GitHub disponibles, sin exigir una interfaz externa.

| Campo | Tipo | Valor inicial o regla |
|---|---|---|
| Rama candidata | Texto o selector nativo aplicable | strategy/tgcv-web-master como referencia inicial del proyecto; utilizar la rama autorizada de cada paquete. |
| SHA autorizado | Texto obligatorio | Commit Git exacto de la referencia candidata; sin valor implícito. |
| Modalidad de validación | Selección única | preflight (inicial), technical, browser o full, según §7.7.2. |

Prototipo funcional:

```text
TGCV Web Validation
Rama candidata:          strategy/tgcv-web-master
SHA autorizado:          [referencia Git exacta]
Modalidad de validación: [preflight | technical | browser | full]

Controles comunes: identidad, referencia, instalación reproducible,
                   integridad final e informe.
Controles específicos: según modalidad seleccionada.

                         [Run workflow]
```

El formulario debe permitir seleccionar la modalidad autorizada. Los controles comunes y específicos se describen en §7.7.1–2 y se reflejarán en el resumen de ejecución; la presentación dinámica de controles del prototipo es una referencia funcional, no una capacidad nativa de GitHub ya acreditada. El lanzamiento manual no sustituye la autorización de dirección ni habilita automáticamente la publicación.

#### 7.7.6 Clasificación y custodia de evidencias

![Ciclo de evidencias](figures/ciclo-evidencias.svg)

| Nivel | Clasificación y ejemplos | Destino autorizado |
|---|---|---|
| 1 | Públicas autorizadas: resultados agregados, versiones, SHA, tiempos, recuentos y diagnósticos sin contenido restringido. | GitHub Actions y registros de evidencias TGCV, previa autorización de exposición. |
| 2 | Revisión interna: capturas de páginas no aprobadas, informes HTML detallados, trazas y resultados que puedan revelar contenido en desarrollo. | Almacenamiento privado expresamente autorizado. No subir al repositorio público ni a sus artefactos o logs públicos. |
| 3 | Restringidas: credenciales, datos personales, fuentes científicas restringidas y secretos. | No incorporar a artefactos ni registros de CI. |

El repositorio TGCV es público. La ausencia de despliegue no garantiza privacidad de logs, informes o artefactos. Clasificar y revisar evidencias antes de su emisión o transferencia; no volcar contenido interno en logs ni publicar artefactos por defecto. Si no existe destino privado acreditado, no transferir evidencias de nivel 2 y registrar la limitación; no declarar completa una aceptación que requiera dichas evidencias. No introducir información de nivel 3 en la ejecución cuando pueda quedar expuesta.

#### 7.7.7 Política de conservación

| Evidencia | Retención aprobada |
|---|---|
| Informes agregados y artefactos públicos autorizados | 30 días en GitHub Actions. |
| Evidencias de aceptación | Registro permanente en GitHub si son publicables, con referencias Git y Run ID. |
| Capturas, informes y trazas internas | Destino privado autorizado; plazo específico pendiente de definir para ese destino. |
| Artefactos temporales del runner | Solo durante la ejecución, salvo transferencia autorizada. |

Conservar la trazabilidad de resultados y aceptación más allá de la expiración de artefactos temporales mediante el registro permanente autorizado. No equiparar la retención de 30 días de artefactos con una garantía de borrado de logs o copias externas. La transferencia automatizada de evidencias internas a Codex y su destino privado requieren acreditación específica.

#### 7.7.8 Especificación técnica aprobada

Aprobada por dirección el 2026-12-07. Rama de validación PT0: `web/pt0-validation`. Workflow: `.github/workflows/tgcv-web-validation.yml`. Solicitud versionada: `.github/validation/tgcv-web-request.json`, con campos request_id, candidate_branch, candidate_sha (SHA exacto) y mode (una de las cuatro modalidades). El evento push se restringe a la rama de validación y a cambios en el archivo de solicitud; implementar el YAML sin solicitud desencadenante y autorizar separadamente el push de la solicitud. Verificar previamente los filtros de otros workflows para evitar interferencias. No trabajar en main.

| Parámetro | Configuración |
|---|---|
| Runner | ubuntu-24.04 |
| Node / npm | 22.23.5 / 10.9.9, disponibilidad pendiente de acreditación |
| Astro / Playwright / axe-core | 7.4.14 / 1.65.2 / 4.14.1, desde lockfile |
| Instalación | npm ci --engine-strict --strict-peer-deps --include=optional |
| Navegadores | npx playwright install --with-deps chromium firefox webkit |
| Límites | 30 minutos por job, un worker, cero reintentos, una ejecución simultánea |
| Permisos | contents: read; no persistir credenciales de checkout |
| Servidor | 127.0.0.1:4322; sin despliegue |

Módulos: Authorize (solicitud, ficha aprobada, rama y SHA); Setup (checkout, entorno e instalación); Technical (npm run validate); Browser (instalación, viabilidad sintética y suites según modalidad); Integrity (integridad y limpieza); Evidence (clasificación y conservación); Summary (dictamen). Fijar acciones externas por SHA inmutable verificado. No modificar manifiesto ni lockfile, no desactivar controles de seguridad de navegador. Comprobar explícitamente el sandbox de Chromium: el valor predeterminado de Playwright no constituye acreditación. No ampliar permisos para resolver fallos. Registrar referencia del workflow y del candidato por separado. Los controles de diagnóstico y resumen se ejecutan también ante fallos, sin ocultar el estado global.

| Control | preflight | technical | browser | full |
|---|---|---|---|---|
| Autorización, entorno, integridad, evidencias | Sí | Sí | Sí | Sí |
| Calidad técnica integrada | No | Sí | No | Sí |
| Instalación y viabilidad sintética de navegadores | Sí | No | Sí | Sí |
| Build para servidor E2E y suites E2E, responsive y a11y | No | No | Sí | Sí |

La primera ejecución será exclusivamente preflight, con contenido sintético publicable y sin suites completas TGCV. Los controles de privacidad se aplican antes de emitir logs y artefactos; no subir informes brutos internos. La implementación debe preservar los resultados FAIL/BLOCKED y distinguir omisiones por modalidad.

#### 7.7.9 Protocolo de acreditación inicial

| ID | Control | Evidencia y criterio de aceptación |
|---|---|---|
| G01 | Activación controlada | Evento push, rama y cambio de solicitud autorizados; ausencia de interferencias comprobada mediante inventario de runs. |
| G02 | Autorización y referencia | Ficha aprobada vinculada a request_id, rama, SHA exacto y modalidad; comprobar checkout efectivo antes de instalar. La solicitud no sustituye la autorización de dirección. |
| G03 | Entorno reproducible | Registrar versiones efectivas de runner, Node, npm, Astro, Playwright y axe-core; instalación estricta y coherencia de manifiesto/lockfile. |
| G04 | Instalación de navegadores | Resultado individual de Chromium, Firefox y WebKit, con versiones efectivas y diagnóstico no restringido. |
| G05 | Chromium seguro | Lanzamiento con chromiumSandbox:true, ausencia de argumentos de desactivación y evidencia de protección efectiva; si no puede acreditarse, no declarar PASS. |
| G06 | Firefox y WebKit | Lanzamiento y cierre comprobados por motor, con resultados independientes. |
| G07 | DOM, JavaScript y capturas | Navegación sintética, comprobaciones DOM/JS y captura trazable por motor; no equivale a regresión visual. |
| G08 | Accesibilidad | axe-core detecta infracción deliberada en contenido sintético; resultado independiente por motor. |
| G09 | Integridad y limpieza | SHA y estado Git, manifiesto y lockfile intactos; comparar procesos, zombis y puertos antes/después, sin intervenir PID 1. |
| G10 | Evidencias y trazabilidad | Informe individualizado, clasificación previa, referencias Git, Run ID, versiones y custodia efectiva de artefactos autorizados. |

Registrar PASS, FAIL o BLOCKED por control con evidencias y causa. No declarar acreditación completa ante fallos o bloqueos. Secuencia: implementar bajo autorización separada, acreditar G01–G10, consolidar suites pendientes bajo autorización, validar matriz completa y aceptar el ciclo operativo Codex–Actions.

**Contrato del informe de acreditación.** El resumen consultable en GitHub Actions y el informe estructurado summary.json identificarán solicitud, modalidad, rama y SHA candidato, referencia y SHA del workflow, Run ID e intento, runner, versiones efectivas, tiempos y recuentos PASS/FAIL/BLOCKED. Cada G01–G10 tendrá estado, causa y referencia a evidencia; G04, G06, G07 y G08 incluirán resultados por motor cuando proceda. Los controles no ejecutados por fallo previo se identificarán como BLOCKED, no PASS; las omisiones legítimas por modalidad se distinguirán en futuras modalidades. La evaluación final de G01 y G10 incluirá la comprobación externa del run y de la disponibilidad/custodia de los artefactos, sin anticipar éxito de la propia subida.

Prototipo funcional del resumen (sin resultados reales):

```text
TGCV Web Validation
Solicitud: PT0-WEB-CI-001 | Modalidad: preflight
Runner: Ubuntu 24.04 | Referencias: workflow / candidato / Run ID
PASS: — | FAIL: — | BLOCKED: —
G01 Activación controlada           Sin ejecutar
G02 Autorización y referencia       Sin ejecutar
G03 Entorno reproducible            Sin ejecutar
G04 Instalación de navegadores      Sin ejecutar
G05 Chromium seguro                 Sin ejecutar
G06 Firefox y WebKit                Sin ejecutar
G07 DOM, JavaScript y capturas      Sin ejecutar
G08 Accesibilidad axe-core          Sin ejecutar
G09 Integridad y limpieza           Sin ejecutar
G10 Evidencias y trazabilidad       Sin ejecutar
Evidencias previstas: summary.json, chromium.png, firefox.png, webkit.png
Retención pública autorizada: 30 días
```

Las capturas previstas son exclusivamente sintéticas y se podrán transferir como nivel 1 solo si su exposición se autoriza expresamente en la ficha de ejecución. No subir capturas de TGCV, trazas, HTML detallado ni logs brutos internos. Aplicar §7.7.6–7 antes de emitir información. El resumen debe facilitar la revisión de dirección y el diagnóstico de Codex sin sustituir la aceptación formal.

#### 7.7.10 Componentes técnicos y control de implantación

Dirección autorizó el 2026-12-07 la creación de la rama y los cuatro archivos técnicos, sin solicitud desencadenante ni ejecución. Base: `24dc5c884e3a694ea657cbbd5664855b9ca6e847`; revisión documental de filtros de activación 50/50 sin coincidencias identificadas para la rama y ruta propuestas.

| Acción externa | Versión | SHA inmutable |
|---|---|---|
| actions/checkout | v7.0.1 | 3d3c42e5aac5ba805825da76410c181273ba90b1 |
| actions/setup-node | v7.2.0 | 8fccf151e3ba8038c300f83b40c8fd1e94f9c5ce |
| actions/upload-artifact | v7.0.2 | cf430e030ddbb5b0abf93d22962f4752f3646cd9 |

Referencias y action.yml recuperados de los repositorios oficiales; runtime interno Node 24, independiente del Node del proyecto. Compatibilidad efectiva pendiente.

| Ruta | Responsabilidad |
|---|---|
| .github/workflows/tgcv-web-validation.yml | Orquestación |
| .github/validation/validate-request.mjs | Admisión de solicitud y referencia |
| .github/validation/browser-preflight.mjs | Pruebas sintéticas |
| .github/validation/collect-evidence.mjs | Integridad y resumen |
| .github/validation/tgcv-web-request.json | Solicitud autorizada; no crear hasta autorización de ejecución |

Los controles se recuperan de la referencia del workflow, separada del candidato. Antecedente histórico de la primera implementación en web/pt0-validation, commit `fe7c41ded6e1d84b464683983f245b207517440a`, cuatro archivos releídos íntegramente. En aquella referencia el candidato parcial de preflight bloqueaba las otras modalidades y todavía no implementaba todos los controles G01–G10, incluyendo desglose por control, acreditación efectiva del sandbox, inventario de procesos y versiones, y custodia de capturas sintéticas. La revisión estática automatizada y las correcciones necesarias quedan pendientes antes de solicitar autorización de ejecución. No confundir esta etapa con implementación completa del workflow modular ni con acreditación. No crear solicitud, lanzar CI ni integrar en main.

**Estado de implantación:** candidato inicial G01–G10 persistido en `web/pt0-validation` hasta `1af6d9bb395d9931e5315640b3a0b2ff119969db`; 10/10 controles con implementación inicial, 0/10 acreditados. Admisión restringida a PT0-WEB-CI-001, instalación estricta y por motor, diagnóstico chrome://sandbox, pruebas sintéticas por motor, comparación de integridad y resumen agregado. Pendientes: revisión estática integral, vinculación efectiva de autorización, tiempos, fallos tempranos, depuración de procesos, navegación HTTP local y verificación de sandbox; G01/G10 requieren contraste externo. Capturas no transferidas sin autorización. No solicitud ni ejecución autorizadas; otras modalidades bloqueadas.

**PT0 · Implementación autorizada de provisión separada (2026-12-07):** candidato técnico 3eb9a36c8eab1aa97323528c21ac202b99fc4c8e, supervisor subreaper/pidfd f34df80b09e368475052017171a90b9cfc9da35a, inventario 040dd7142d00ae27d63bb738171687b960702aa8. Comparación con a4ecf500: solo tres archivos (browser-dependencies.py, install-bounded.py, workflow); relecturas exactas, cero runs push del candidato. Inventario de 79 paquetes oficiales v1.65.2 Ubuntu x64 mediante dpkg-query; etapa inventario 1 min, provisión 5 min con sudo -n apt-get update e install --no-install-recommends de ausentes, sin elevar supervisor; reconsulta por motor antes de descargas 120 s + limpieza hasta 10 s. Si provisión falla, bloquear todos conservadoramente; si provisión exitosa pero faltan paquetes, bloquear motores afectados (tools compartidas). TSV y esquema agregado existentes conservados. Pendiente regresión independiente P01–P16, fixtures inventario/provisión/TSV/G04 y gate, actionlint, límites y cancelación nativa; timeout de etapa no acredita limpieza privilegiada ni garantiza evidencia. Inventario posterior añade tiempo no incluido en 750 s nominal; medir. Sin instalación real ni solicitud 003 autorizada, G01–G10 pendientes.

**PT0 · Regresión de cierre del inventario APTO PARA SOLICITAR AUTORIZACIÓN (2026-12-08):** informe independiente aportado por usuario sobre punta verificada de web/pt0-validation `2590bc4a9df8e9626b5b7047fc46afdeeb4c44e2`, árbol `9fbe3b88de07ae3fab5b18f6007b2dd36b1d4a81`. R01 PASS (punta/checkout coinciden, limpio, solo browser-dependencies.py cambiado desde 2219482); R02 PASS (dpkg-query 1.22.22 amd64, LC_ALL=C, código 1 por ausente, stdout 0 bytes y stderr canónico exacto); R03 PASS (inventario 79 únicos, casos sanos/ausentes/reinstreq/half-configured, código 1 ambiguo, códigos 2/7, estados desconocidos, timeout, errores tardíos, todos los fatales código 125 sin stdout); R04 PASS (integración sintética provisión, descarga y G04, ninguna instalación real); R05 PASS (compilación, identidad, limpieza; supervisor 240/240, preflight/admisión/colector/esquema/contingencia/actionlint heredados por identidad Git). Dictamen limitado a aptitud de solicitar autorización de `PT0-WEB-CI-003`, NO G01–G10 acreditados ni causa empírica del bloqueo resuelta. Verificación directa GitHub: punta técnica = 2590bc4..., integración = ca11a22e8da1b21d1becd31ee52d356d3cf92b9b al preparar decisión, trigger exclusivo push en web/pt0-validation añadiendo solo `.github/validation/tgcv-web-request-003.json`, validador exige una sola adición, attempt=1, candidato `strategy/tgcv-web-master` y SHA remoto exacto, modo preflight, sin prueba automatizada de autorización; 0 runs push sobre SHA técnico. **Decisión pendiente:** autorización expresa separada del usuario para activar tercera ejecución real, que implicará sudo -n apt-get update/install de dependencias ausentes en runner efímero, descargas Playwright y preflight de browsers, bajo job 30 min y custodia aggregate summary.json 30 días. No generar solicitud 003 antes de dicha autorización; congelar SHA de integración una vez aprobado y no cambiar su head hasta terminar run. No main, F1 ni publicación.

**PT0 · Regresión focalizada NO APTO y segundo cierre de clasificación dpkg (2026-12-08):** usuario aporta informe sobre SHA 2219482ef55a99e263308075dec2851768931487 (árbol efb58d85a86f17c9b74f9e690ac761dbc9c406bd), identidad remota PASS; R02 FAIL por código 1 con stderr vacío o inesperado transformado en 79 paquetes ausentes y estados dpkg de tres campos desconocidos aceptados o tratados como faltantes; rc 2/reinstreq anteriores corregidos; R03 fixtures integración PASS condicionado, R04 colector y custodia PASS, R05 presupuesto nominal 15m08s sin límite global verificación posterior, R06 actionlint v1.7.7 PASS; supervisor previo 240/240 recuperado por identidad Git. Commit técnico 53acd682a0cd5f0ca235690d894260abd2af668c en web/pt0-validation, solo browser-dependencies.py, relectura remota exacta: rc 1 solo si stdout vacío y stderr coincide exactamente con diagnóstico canónico `dpkg-query: no packages found matching <package>`; todo ambiguo 125; exige selección en {unknown,install,hold,deinstall,purge}, error en {ok,reinstreq}, estado en {not-installed,config-files,half-installed,unpacked,half-configured,triggers-awaited,triggers-pending,installed}; estados válidos no completamente instalados y reinstreq se clasifican ausentes; stdout parcial nunca se publica por errores. Corrección implementada, NO acreditada hasta fixtures focalizados. Corrección preventiva adicional commit 2590bc4a9df8e9626b5b7047fc46afdeeb4c44e2: LC_ALL=C exclusivamente en subprocess dpkg-query, relectura exacta, cero runs asociados. Candidato vigente para regresión focalizada: dicho SHA; verificar diagnóstico real, estados válidos e inválidos y ausencia de provisión ante errores ambiguos. Compatibilidad con versión real de dpkg aún pendiente. No solicitudes 003, instalaciones reales, ni avance F1. G01–G10 pendientes.

**PT0 · Regresión independiente NO APTO y corrección del inventario (2026-12-08):** usuario aporta informe sobre candidato histórico 3eb9a36c8eab1aa97323528c21ac202b99fc4c8e, árbol 50456e87044e979f2ee5e143c17be1a9a21a1e3d, no punta de web/pt0-validation (a8153d4c4a48d59e22561f828b331eae4161abee en el momento). R01 identidad/limpieza PASS, coincidencia de punta FAIL; R02 FAIL: dpkg-query código 2 convertido indebidamente en 79 paquetes ausentes y status `install reinstreq installed` aceptado como sano; R03 fixtures provisión PASS con limitaciones procesos privilegiados BLOCKED; R04 supervisor 240/240 PASS y ningún residual; R05 integración/evidencias PASS condicionada al defecto del inventario; R06 presupuesto nominal 15m08s, verificación posterior 79x2 s sin timeout propio; R07 Python/Node/YAML/Bash/actionlint v1.7.7 PASS; G01–G10 no acreditados. Corrección en rama técnica commit 2219482ef55a99e263308075dec2851768931487: `dpkg-query -W -f=${Status}`; rc 1 con stdout vacío = ausente; otros rc no cero fatal 125; exige exactamente 3 campos y flag `ok` y estado `installed`, `reinstreq` pasa a provisión. Relectura remota exacta. Este cambio aún exige regresión de fixtures sobre punta nueva, incluida prueba de `rc 1` ambiguo y catálogo, y revisión del límite de verificación posterior. No ejecución de solicitudes 003, instalaciones reales, Fase 1 o main.

**PT0 · Implementación autorizada del circuito separado, pendiente de regresión (2026-12-07):** candidato a8153d4c4a48d59e22561f828b331eae4161abee en web/pt0-validation. Inventario dinámico de 79 paquetes, provisión específica con timeout nativo 5 min, supervisor subreaper/pidfd sin privilegios, descargas 120 s por motor. Tras fallo de inventario o provisión se bloquean todas las descargas por precaución ante posible actividad privilegiada residual; tras provisión satisfactoria se verifica por motor. Colector, puerta de esquema y contingencia incluyen dependency_inventory y dependency_provision en step_outcomes y diagnósticos categóricos de fallo; custodia summary.json 30 días sin logs brutos. Commits 75fed7c4db0df75754a38e9810968684d69cf405, 53746f46ee172d92648e5b1a0640bd44fe30d569 y a8153d4c4a48d59e22561f828b331eae4161abee, relectura exacta. Pendiente regresión independiente de catálogo, supervisor, Bash, G04, G09, esquema y contingencia, actionlint autorizado. No asumir limpieza privilegiada por timeout nativo; no instalaciones reales ni solicitud 003 ni Fase 1.

**PT0 · Diseño propuesto de provisión separada (2026-12-07):** tras PT0-DIAG-001, mantener Chromium/Firefox/WebKit y G01–G10. Inventario dinámico de los 79 paquetes únicos de Playwright 1.65.2 (1 min nominal), provisión específica de ausentes en etapa independiente con timeout nativo de Actions (5 min nominal), descargas sin privilegios supervisadas por subreaper/pidfd (120 s por motor más hasta 10 s de limpieza por motor). Total nominal 750 s, margen 1050 s dentro del job de 30 min antes de otros pasos. No congelar lista de 29 ausentes porque imagen puede variar. Provisión requiere autorización expresa de instalación; no elevar supervisor ni asumir que timeout nativo acredita limpieza privilegiada. Ante fallo de provisión, bloquear motores afectados y preservar evidencia agregada cuando sea posible; comprobar inventario posterior, integridad, ausencia de procesos residuales y custodia. Pendiente diseño detallado, implementación y regresión independiente; no activar solicitud 003 ni Fase 1.

**PT0 · PT0-DIAG-001 completado SUCCESS (2026-12-07):** run 47912521337, job 146953534847, commit 0f062ebdf37578e5561bc03af4bec4388dc7532b. Log recuperado y JSON analizado directamente: imagen 20261129.29.1, ubuntu24, Python 3.12.3, UID 1001; 50/79 paquetes instalados, 29 ausentes. Tools 5/12, faltan fonts-unifont, xfonts-cyrillic, xfonts-scalable, fonts-ipafont-gothic, fonts-wqy-zenhei, fonts-tlwg-loma-otf, fonts-freefont-ttf; Chromium 21/21; Firefox 24/25 falta libavcodec60; WebKit 31/52 faltan gstreamer1.0-libav, gstreamer1.0-plugins-bad, gstreamer1.0-plugins-base, gstreamer1.0-plugins-good, libevent-2.1-7t64, libflite1, libgles2, libgstreamer-gl1.0-0, libgstreamer-plugins-bad1.0-0, libgstreamer-plugins-base1.0-0, libgtk-4-1, libharfbuzz-icu0, libhyphen0, libmanette-0.2-0, libopus0, libsecret-1-0, libvpx9, libwayland-server0, libwoff1, libx264-164, libavif16. Subreaper, pidfd señal 0 y adopción/recolección sintética PASS. No acredita señalización de hijos privilegiados ni supervisor completo. No se puede omitir provisión indiscriminadamente. Propuesta siguiente: provisión específica separada de descargas supervisadas, con límites nativos del runner y política de fallo/custodia revisada; requiere autorización para instalaciones. Sin tercera ejecución, G01–G10 no acreditados.

**PT0 · Diagnóstico independiente autorizado (2026-12-07):** usuario autoriza PT0-DIAG-001, solo lectura, máximo 5 minutos, sin instalaciones, sudo, apt update, descargas ni solicitud 003. Rama aislada web/pt0-runner-diagnostic desde a4ecf5009312fb2d062386140befda687a7a13aa; workflow .github/workflows/tgcv-pt0-runner-diagnostic.yml commit 0f062ebdf37578e5561bc03af4bec4388dc7532b, relectura exacta. Push limitado a rama/ruta propia, permisos contents read, ubuntu-24.04, sin checkout ni dependencias externas; inventario dpkg-query de 79 paquetes, prueba subreaper/pidfd señal 0 y adopción/recolección sintética, JSON en log y resumen del job. No es validación completa del supervisor ni acredita G01–G10. Pendiente identificación del run y resultados; no modificar main ni rama técnica de validación.

**PT0 · Contraste oficial de dependencias del runner (2026-12-07):** recuperados directamente de GitHub `microsoft/playwright` v1.65.2 `packages/playwright-core/src/server/registry/nativeDeps.ts` blob e02d6478c70b6344f700f014a57b1a0d538df931 y `actions/runner-images` main `images/ubuntu/Ubuntu2404-Readme.md` blob d8d8a04be2bed68f5856f7dcf4fe59bdb8a174bb, imagen documentada 20261129.29.1. Ubuntu24.04-x64: tools 12, chromium 21, firefox 25, webkit 52, unión 79 paquetes. Coincidencias explícitas en tabla Installed apt packages: xvfb y fonts-noto-color-emoji; 77 no confirmados documentalmente, no equivalen a ausentes. Inventario publicado no exhaustivo; suficiencia real BLOCKED. Siguiente propuesta: diagnóstico de solo lectura en runner real con dpkg-query para unión exacta y comprobación de subreaper/pidfd sin privilegios, sin instalación ni activación 003; ejecución diagnóstica separada requiere autorización expresa y diseño de alcance/custodia. Si faltan paquetes, distinguir requisitos de fuentes/herramientas y bibliotecas por motor, sin asumir que todos son indispensables para preflight headless. No cambiar código técnico ni acreditar G01–G10.

**PT0 · PoC subreaper/pidfd — viable sin privilegios, NO APTO para workflow completo (2026-12-07):** informe aportado sobre referencia a4ecf5009312fb2d062386140befda687a7a13aa, árbol ff6996d23209c942dffcde1402a171f1bf6830c6. Debian 13/Linux 6.18.64/Python 3.12.14 UID 1000 capacidades 0: prctl subreaper, pidfd_open, pidfd_send_signal, waitid P_PIDFD y recolección ECHILD PASS. 260 iteraciones, 259 válidas PASS, una P07 sin evidencia suficiente; serie confirmada P07 20/20 PASS. P07–P09 60/60 confirmadas sin escapes, P15 20/20 PASS; ningún residual activo/zombi registrado. 14 fixtures instalación y TSV/G04/contingencia PASS sintético. Presupuesto nominal 640 s, margen 1160 s sin garantía real. BLOCKED señalización de descendientes con credenciales elevadas de install-deps en Actions Ubuntu 24.04; pidfd y adopción no conceden permisos. No comprobada muerte del supervisor por SIGKILL. Propuesta pendiente de validación: separar provisión del sistema de descargas sin privilegios, comprobar primero dependencias preprovisionadas del runner mediante comprobación no modificadora; limitar supervisor a descargas si suficiente. No elevar supervisor ni introducir cgroups sin decisión específica. PoC temporal eliminada, código no incorporado, solicitud 003 ausente según informe. No acreditar G01–G10 ni causa raíz, no activar tercera ejecución ni Fase 1.

**PT0 · Selección técnica propuesta para revisión (2026-12-07):** priorizar supervisor Linux child subreaper (`PR_SET_CHILD_SUBREAPER`) y pidfd, sin nuevas dependencias ni elevación de privilegios; adopción y recolección de huérfanos, identificación estable, limpieza acotada y espera efectiva tras señales. Cgroups v2 queda alternativa condicionada a delegación comprobada. Antes de implementar, comprobar viabilidad mediante PoC sintética aislada en Codex Cloud, incluyendo reparentalización inmediata, doble fork, nuevos hijos durante limpieza, cancelación, códigos originales y ausencia de señales ajenas; no asumir equivalencia con contención hostil ni disponibilidad en Actions. Sin cambios técnicos ni activación 003. Pendiente resultado y decisión definitiva.

**PT0 · Regresión del seguimiento de descendientes — NO APTO (2026-12-07; estado vigente):** Informe independiente del candidato `a4ecf5009312fb2d062386140befda687a7a13aa`, árbol `ff6996d23209c942dffcde1402a171f1bf6830c6`; checkout y solicitudes históricas intactos, solicitud 003 ausente. En 240 repeticiones de procesos reales, P07 (sesión nueva con salida inmediata del padre) 20/20 con descendiente activo, P08 (doble fork con reparentalización rápida) 20/20 con activo y P09 (nuevo descendiente durante limpieza) 20/20 con activo: **60/60 escapes demostrados**. P15: **20/20 retornos erróneos 125** al verificar inmediatamente después de SIGKILL, cuando el descendiente se observó zombi tras la salida. Otros fallos: P03–P06 y P10 presentan sustituciones no justificadas del código original por 125; error apertura de log ahora PASS (125 sin traza). P01/P02/P11–P14/P16 pasan según condiciones del informe. Los 14 fixtures funcionales de instalación, compatibilidad TSV/preflight/colector/G04, contingencia, sintaxis y validación semántica previamente acreditada por identidad del workflow siguen PASS en pruebas simuladas; **no** acreditan funcionamiento real de navegadores, G01–G10 ni la causa raíz de la instalación cancelada. **Decisión de continuidad:** detener la línea incremental de seguimiento por sondeo de `/proc`, dado que no puede observar reparentalizaciones rápidas y tiene carreras de identidad. No declarar APTO, no crear ni activar solicitud 003, no ejecutar nuevas instalaciones, no iniciar Fase 1. Para nuevo diseño, evaluar primero contención nativa del runner (cgroup v2 delegado, disponibilidad no comprobada en GitHub Actions) y una arquitectura subreaper + pidfd + espera de recolección si la delegación no existe; no asumir permisos ni garantías. Priorizar una solución mínima, verificable, acotada al entorno PT0 y a la custodia existente, sin complejidad indefinida. Cualquier implementación y aceptación requieren revisión independiente; solo tras PASS plantear autorización expresa de activación 003.

**PT0 · Regresión de aislamiento NO APTO y corrección de descendientes escapados (2026-12-07):** informe independiente de candidato `d9f591a63b0f6661358bb279af46688c131e71c9`, árbol `2996810c3a6ab8891dc350ed5282ee1e68537bc9`: identidad e integridad PASS, 14 fixtures instalación/TSV/G04 PASS, YAML/Bash/Python y actionlint v1.7.7 SHA256 023070a287cd8cccd71515fedc843f1985bf96c436b7effaecce67290e7e0757 PASS; NO APTO por dos fixtures reales de descendientes supervivientes al crear otro grupo/sesión y por apertura fallida de log con traza/código 1 en vez de 125. No hay instalaciones reales, tercera solicitud, ni Actions activados; G01–G10 no acreditados. Corrección en `web/pt0-validation`, commit `a4ecf5009312fb2d062386140befda687a7a13aa` sobre `.github/validation/install-bounded.py`: lee `/proc/PID/stat` con `ppid`, estado y tiempo de arranque; registra descendientes cada 0,1 s durante la espera, a través de cambios de grupo/sesión; termina instantánea de descendientes mediante TERM/KILL además de señal al grupo original; verifica no persistencia de PID/instante, maneja error de apertura del log como 125, conserva señales/códigos y no publica logs. **Pendiente revisión rigurosa:** carreras entre muestreos, reparentalización previa al sondeo, procesos deliberadamente desacoplados, grupos ajenos, semántica de limpieza/recolección, compatibilidad Python/Linux y fixtures reales del nuevo candidato. La herramienta /proc no garantiza contención de descendientes maliciosos; evaluar cgroup v2/runner si procede. Solo relectura exacta en GitHub; todavía no PASS independiente. La tercera ejecución sigue no autorizada.

**PT0 · Tercera regresión independiente NO APTO y corrección acotada (2026-12-07):** informe recibido para candidato `67b0a7d96ee8dcee3899a5b62abffe585ba57ff0`, árbol `b0a2cdcb85f2860c2709390f10077443af29e20f`: R01 identidad PASS; R02 catorce fixtures de instalación PASS, pero garantía de timeout FAIL por descendiente que permanece vivo tras salida del líder de proceso según prueba real GNU timeout 9.7 (códigos 124/137), margen de 12 min no suficiente para certificar continuidad operativa; R03 TSV/preflight/colector, G04, contingencia/publicación parcial PASS en fixtures; R04 solicitud 003 PASS; R05 controles Chromium/axe y G01–G10 inalterados PASS estático; R06 node --check, YAML/Bash y actionlint oficial v1.7.7 SHA256 023070a287cd8cccd71515fedc843f1985bf96c436b7effaecce67290e7e0757 PASS; R07 checkout limpio, sin solicitud 003 ni ejecución. **Dictamen NO APTO**; no acreditar controles ni causa del bloqueo real. Corrección técnica posterior en `web/pt0-validation`: `d9dc35aa817b467118ea8193515b108b9c3c8267` añade `.github/validation/install-bounded.py` de biblioteca estándar con `Popen(start_new_session=True)`, espera acotada y limpieza del grupo mediante TERM/KILL aunque termine el líder, controla SIGTERM/SIGINT y conserva salida bruta en logs temporales; `d9f591a63b0f6661358bb279af46688c131e71c9` lo integra en workflow. Límites revisados a 240 s dependencias compartidas + 120 s por cada uno de tres motores + 5 s máximo por operación de limpieza = 620 s (10 min 20 s), margen nominal restante 19 min 40 s de límite global, sin garantía de duración del resto del job. TSV, estado, progreso, fallback, sandbox y custodia intactos. Pendiente regresión enfocada con procesos reales (líder que termina antes, descendientes resistentes, terminación/cancelación, límites y errores) y comprobación semántica antes de nueva autorización de solicitud 003. Aislamiento por grupo no captura procesos que creen voluntariamente un nuevo grupo/sesión; limitación explícita. No run ni Fase 1.

**PT0 · Preparación solicitud 003 (2026-12-07):** admisión, colector y workflow actualizados a PT0-WEB-CI-003 y ruta exclusiva tgcv-web-request-003.json, commits dec5ea13fd876672ff90ee1fa59dce9e343f78a0, 4781e7306bad47536fb0c3c5fd64f2b0b224fd1c y 67b0a7d96ee8dcee3899a5b62abffe585ba57ff0; relectura exacta, solicitudes 001/002 presentes, 003 ausente y sin run push del candidato final. Pendiente regresión integrada independiente del bloque de instalación y admisión 003, actionlint autorizado, y autorización específica de tercera ejecución. No activar ni acreditar G01–G10.

**PT0 · Intervención instalación autorizada e implementada (2026-12-07):** usuario autoriza intervención técnica, no tercera ejecución. Commit `5656003382a34d88360ff111ead739fbc5ab9596` en `web/pt0-validation` modifica exclusivamente `.github/workflows/tgcv-web-validation.yml`: una operación compartida `playwright install-deps chromium firefox webkit` (300 s + 15 s gracia), seguida de descargas individuales `playwright install <engine>` (240 s + 15 s gracia cada una), secuenciales; inicio, resultado, duración y código de salida visibles sin publicar logs brutos. Si dependencias compartidas fallan, motores BLOCKED y paso FAIL; si descarga individual falla, registra FAIL y continúa restantes, conserva TSV de estados y tiempos compatible con colector y preflight (solo motores PASS). Inicializa ambos TSV. Presupuesto máximo nominal 1080 s incluyendo gracias, sin modificar timeout global 30 min ni seguridad. Relectura exacta, diff único y ausencia de runs push del commit comprobados. No se acredita causa raíz ni ejecución Bash real; pendiente regresión independiente con fixtures de éxito, fallo, timeout y continuidad, actionlint bajo política aprobada, preparación separada solicitud 003 y autorización de activación. Solicitud 002 histórica conservada, no reintentar ni iniciar Fase 1.

**PT0 · Segunda ejecución cancelada (2026-12-07):** usuario confirma cancelación del run 47891584724 tras superar 15 minutos sin avance visible en instalación de navegadores. API GitHub confirma completed/cancelled; pasos 1–8 success, 9 instalación cancelled, 10 browser preflight skipped, 11 integrity and summary failure, 12–13 contingencia y publicación skipped. No se acredita causa raíz ni G01–G10. El procedimiento actual redirige logs y repite install --with-deps por motor, sin límites individuales ni progreso visible. Propuesta pendiente de autorización técnica: separar dependencias compartidas de descarga individual, emitir progreso agregado seguro, límites por operación y preservar evidencia parcial ante fallos no cancelados. Conservar correcciones previas; no reintentar 002 ni activar tercera solicitud sin autorización expresa.

**PT0 · Segunda activación controlada verificada (2026-12-07):** se recibió PASS actionlint v1.7.7 (SHA256 oficial `023070a287cd8cccd71515fedc843f1985bf96c436b7effaecce67290e7e0757`, salida 0, sin diagnósticos) para candidato técnico `aab9f4a915ca6a8d5d8ba4756f619eb912e47173`. Tras registro documental de la condición satisfecha se fijó punta de integración `7f5f316643a53eb53162bab4f26e595c8f0ab203` y se creó mediante un único commit `80a5f142090a43a1bde8a77c7e3858d5e31fbd12` en rama `web/pt0-validation` exclusivamente `.github/validation/tgcv-web-request-002.json`, request_id `PT0-WEB-CI-002`, candidate_branch `strategy/tgcv-web-master`, candidate_sha `7f5f316643a53eb53162bab4f26e595c8f0ab203`, mode `preflight`; diff GitHub confirma un solo fichero añadido y coincidencia exacta de punta GitHub. GitHub Actions registró run [47891584724](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/47891584724), intento 1, estado al registrar **in_progress**, conclusión **pendiente**. No inferir G01–G10 acreditados hasta obtener resultados reales y verificar artefacto externo; no iniciar Fase 1 ni publicación.

**PT0 · actionlint final y condición de activación satisfecha (2026-12-07):** informe de validación semántica Codex Cloud sobre `aab9f4a915ca6a8d5d8ba4756f619eb912e47173`, árbol `66bae233f9640762a61240e5ee9c7c2a78d08bcd`, confirma PASS actionlint v1.7.7, exit 0 sin diagnósticos; binario oficial Linux amd64, manifiesto oficial y SHA-256 comprobado `023070a287cd8cccd71515fedc843f1985bf96c436b7effaecce67290e7e0757`; temporales eliminados y checkout limpio, sin solicitud 002 ni Actions. Se cumple condición de autorización dual expresa previa: proceder únicamente a alta en un solo commit de `.github/validation/tgcv-web-request-002.json` en `web/pt0-validation`, contenido request_id PT0-WEB-CI-002, candidate_branch strategy/tgcv-web-master, candidate_sha punta remota fijada inmediatamente antes de activación, mode preflight; verificar solicitud histórica 001 intacta, diff de alta único y primera tentativa. No iniciar Fase 1; G01–G10 pendientes de acreditación empírica y G01/G10 custodia exterior. Custodia solo summary.json 30 días. El PASS actionlint no equivale a evidencia de navegadores reales.

**PT0 · Autorización expresa (2026-12-07):** el usuario aprueba la política reutilizable durante el resto de PT0 de descarga temporal de actionlint v1.7.7 desde el repositorio oficial rhysd/actionlint, verificación SHA-256 obligatoria contra manifiesto oficial, ejecución exclusiva sobre `.github/workflows/tgcv-web-validation.yml` y eliminación de temporales al finalizar; sin instalación global ni modificación persistente. Asimismo autoriza expresamente la segunda ejecución controlada PT0-WEB-CI-002, condicionada a PASS de actionlint sobre el candidato técnico `aab9f4a915ca6a8d5d8ba4756f619eb912e47173`. Mantener G01–G10, custodia summary.json y retención 30 días; fijar SHA de candidato de integración tras persistencia documental y verificar punta técnica antes del alta única de solicitud 002. Pendiente validación semántica en Codex Cloud; no se ha creado solicitud ni activado Actions. No autoriza Fase 1 ni suites reales Web.

**PT0 · Tercera regresión independiente, dictamen APTO para solicitar autorización (2026-12-07):** informe de revisión aislada en Codex Cloud del candidato técnico `aab9f4a915ca6a8d5d8ba4756f619eb912e47173`, árbol reportado `66bae233f9640762a61240e5ee9c7c2a78d08bcd`, contra `d85e854bd44d171c47a3a506bc9fea77f58c62aa`. R01 PASS (HEAD/ref GitHub exactos, comparación de un único archivo `browser-preflight.mjs` +12/-6, solicitud 001 intacta, 002 ausente); R02 PASS (tres falsos PASS axe anteriores rechazados; selectores simples e inequívocos aceptados; precondiciones y estados preservados); R03 PASS regresión acumulada y componentes inalterados; R04 node --check PASS, YAML y Bash PASS por identidad, **actionlint BLOCKED** (ausente, no descargado); R05 checkout limpio y ninguna escritura, run, PR ni despliegue. Dictamen del auditor: APTO exclusivamente para **solicitar autorización de segunda ejecución** (no acreditación G01–G10); verificación directa adicional GitHub confirma punta técnica, comparación exclusiva y solicitud 002 ausente. Subsiste la reserva actionlint: el PASS anterior de actionlint v1.7.7 corresponde a `38cee422a334e4f2370ee10043691c96721af460`, no acredita automáticamente el YAML ahora modificado para PT0-WEB-CI-002. La autorización previa de descarga fue temporal y limitada; la política recurrente propuesta sigue sin aceptación expresa y no se presume concedida. Antes de activar PT0-WEB-CI-002 debe constar autorización específica y, si se exige acciónlint, validación de la revisión actual; la activación requiere alta única autorizada de `.github/validation/tgcv-web-request-002.json` en `web/pt0-validation` con SHA candidato de `strategy/tgcv-web-master` fijado. Sin solicitud 002 creada, sin Actions ni inicio de Fase 1.

**PT0 · Segunda regresión independiente, axe y corrección (2026-12-07):** informe externo para candidato `d85e854bd44d171c47a3a506bc9fea77f58c62aa` (árbol `3e35a911ca54000c4d41a6e034441611cc9280e3`) dictamina NO APTO: R01 identidad PASS, R02 Chromium PASS (clasificación timeout), R03 axe FAIL por tres falsos PASS en `['iframe','button']`, ruta anidada con segmento exterior coincidente y selector múltiple ambiguo, R04 no regresión PASS en componentes revisados, R05 Node/YAML/Bash PASS y actionlint BLOCKED (ausente), R06 checkout limpio. No acciones ni solicitud 002. Corrección aislada en `web/pt0-validation` commit `aab9f4a915ca6a8d5d8ba4756f619eb912e47173`: para la infracción `button-name` únicamente se admite grupo target formado por un único selector CSS, que debe resolver inequívocamente y de manera exclusiva al botón sintético esperado en su documento; se rechazan rutas de marcos, shadow, anidamientos, selectores inválidos y coincidencias múltiples; se permiten varios nodos independientes si alguno identifica el botón con selector inequívoco. Relectura exacta GitHub y diff solo browser-preflight.mjs confirmados; fixtures aislados 14/14 PASS (incluidos los tres falsos PASS previos). No se acredita ejecución real de navegadores ni actionlint, nueva regresión independiente requerida antes de solicitar autorización de PT0-WEB-CI-002. Sin solicitud 002, Actions, Fase 1 ni G01–G10 acreditados.

**PT0 · Regresión independiente y correcciones focalizadas (2026-12-07):** informe independiente de Codex Cloud sobre `13a461c1f45210c451cb3ce73e0de014eebfaf66` (árbol `b84ecb592ebd833384ce8b44e5f70e0cb3cb180a`): R01 PASS identidad e integridad; R02 FAIL parcial (mensaje Chromium `timed out` no reconocido); R03 FAIL parcial (falso FAIL de axe cuando `button-name` usa selector `main > button`); R04 PASS solicitud 002 y control de admisión; R05 PASS circuito acumulado, contingencia atómica, custodia y límites de G01–G10; R06 sintaxis Node/YAML/Bash PASS, actionlint BLOCKED (ausente, no autorizado instalar); R07 checkout limpio, sin solicitud 002 ni ejecución. Dictamen NO APTO hasta corregir. Corrección implementada solo en `.github/validation/browser-preflight.mjs`, commit `d85e854bd44d171c47a3a506bc9fea77f58c62aa`: timeout admite `timeout` o `timed out`; coincidencia axe exige que selector CSS permitido por la infracción `button-name` identifique el elemento concreto del botón, no mera cadena literal. Relectura exacta verificada. Pruebas focales aisladas: 5 mensajes clasificación, 8 fixtures de selector (8/8 PASS), sin navegadores reales; pendiente regresión independiente integrada del nuevo commit y actionlint explícitamente autorizado o bloqueo documentado. Sin solicitud 002, Actions, F1 ni acreditación operativa G01–G10.

**PT0 · Preparación segunda solicitud (2026-12-07):** diagnóstico de solo lectura de kernel.unprivileged_userns_clone y kernel.apparmor_restrict_unprivileged_userns ante fallo Chromium, valores cerrados enabled/disabled/unknown, colector y puerta coherentes; sin modificar seguridad. Commits `44114f70ed10dfbd21c29f52aaee45bc277d019e`, `aa0f68e7356bc4fed2e20e2587d3f8f11aa8eb66`, `05a8e4653877521f01357acdc6995b353dd26ba4`. Segunda solicitud propuesta PT0-WEB-CI-002, ruta exclusiva `.github/validation/tgcv-web-request-002.json`, preservando solicitud 001 histórica y requisito de commit único de alta e intento 1; admisión/colector/filtro y esquema actualizados en `c7f21a94cee160475953f07ee1e7f42d37252d37`, `c4301f88f281d5c50feec4c791213fd362534d83`, `13a461c1f45210c451cb3ce73e0de014eebfaf66`. Relectura exacta de cambios; candidato pendiente regresión independiente, autorización específica y creación de solicitud. No se ha creado solicitud 002 ni autorizado nueva ejecución. No acredita causas raíz, G01–G10 ni F1.

**PT0 · Diagnóstico operativo autorizado (2026-12-07):** dirección autoriza intervención conjunta Chromium/axe, no nueva ejecución. Implementados clasificación cerrada de lanzamiento Chromium, precondiciones de botón visible sin nombre y distinción de excepción axe/ausencia de infracción/fixture inválido; colector y puerta de publicación admiten únicamente categorías explícitas. Commits `054ad6e02cf3e548c100c91449a07aa006bf1498`, `5372c17f4b9514e4bcb44392f3fcdb69acaa624f`, `4d22fe689421ed8e54aca9b18f38e89a40835de0`, relectura exacta. Clasificador aislado 7/7 fixtures PASS; no ejecución real de navegadores ni regresión Bash/YAML/actionlint de este candidato. Sandbox y criterio button-name conservados. Pendiente completar diagnóstico de restricciones efectivas runner, regresión y diseño de segunda solicitud sin reusar intento 1 ni activar por modificación de solicitud existente. Causas raíz no acreditadas; sin nueva ejecución ni F1.

**PT0 · Primera ejecución controlada — FAIL (2026-12-07):** PT0-WEB-CI-001, commit desencadenante `a57e5edc962d629efc3770f7ce6b6c20384ca52b`, candidato `4cd35fcdd166d5c88515cefa2ecee9fea827ed17`, run [47887305112](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/47887305112), intento 1, job 146867754868. Artefacto 16088918261 descargado y summary.json leído: 5 PASS (G02/G03/G04/G06/G09), 2 FAIL (G05/G08), 3 BLOCKED (G01/G07/G10). Chromium launch_failed, sandbox no evaluado; Firefox 159.0 y WebKit 27.2 launch/DOM/capture/close PASS, axe FAIL ambos. Servidor PASS; integridad Git limpia, 0 procesos persistentes/0 zombis nuevos, puertos intactos. Node v22.23.5/npm 10.9.9 y tres instalaciones PASS. Subida PASS, artefacto expira 2027-01-06; G01/G10 pendientes de contraste externo completo. Causa raíz no acreditada; siguiente diagnóstico de lanzamiento Chromium y fixture axe, sin desactivar sandbox ni relajar aceptación. No reintentar el run (contrato intento 1), no nueva solicitud sin autorización específica; PT0 no acreditado, F1 bloqueada. No confundir con incidencias reales de accesibilidad PT0.5.6.7.

**PT0 · Autorización y continuidad Cloud-first (2026-12-07):** dirección autoriza expresamente primera ejecución controlada PT0-WEB-CI-001, modalidad preflight, workflow base `38cee422a334e4f2370ee10043691c96721af460` en `web/pt0-validation`, candidato `strategy/tgcv-web-master` fijado al SHA remoto tras consolidar esta autorización y antes de crear la solicitud única. Alcance G01–G10 sintéticos, solo summary.json, retención 30 días, sin capturas transferidas, sin main ni F1. La acreditación del entorno no equivale a aceptación de la Web. Tras acreditar G01–G10, recuperar y consolidar bajo autorización los cambios técnicos locales pendientes y reanudar PT0.5.6.7 desde checkpoint paso 6 (I04 implementación local completada, aceptación empírica pendiente; I01–I03 e integración pendientes), conservar evidencias y diagnóstico, ejecutar en Cloud las suites reales de accesibilidad y regresión y resolver incidencias antes de aceptación. No reiniciar paquetes cerrados. No autoriza correcciones de aplicación ni matriz real en esta primera ejecución.

**PT0 · Bloque E — cierre de verificación estática y regresión (2026-12-07):** se recibe informe de la cuarta verificación independiente de Codex Cloud sobre `38cee422a334e4f2370ee10043691c96721af460` (árbol informado `856cb124e6113e6bcc4f8a56d4364dad42ec173b`): R01 identidad/integridad PASS, R02 runner y 17 fixtures PASS, compatibilidad del esquema con colector y contingencia PASS, R03 escritura temporal, limpieza tras fallos parciales y puerta `publish=true` PASS, R04 JS/YAML/Bash PASS, R05 `actionlint` oficial v1.7.7 SHA-256 `023070a287cd8cccd71515fedc843f1985bf96c436b7effaecce67290e7e0757` PASS con salida 0 y sin diagnósticos; eliminación temporal PASS. Dictamen **APTO para solicitar autorización separada de primera ejecución controlada en GitHub Actions**, no autorización ni ejecución efectiva. La referencia remota `web/pt0-validation` coincide con el SHA y se ha confirmado que el archivo de solicitud no existe en esa rama (consulta GitHub 404). El diff GitHub respecto de `bd229a8f3275a68e5463c1a7f5a2b342896ebe63` modifica solo `.github/workflows/tgcv-web-validation.yml` (+6/-3). **Bloque E de validación estática/regresión cerrado; PT0 operativo permanece pendiente.** G01–G10 no acreditados; no editar `main`, ni activar Actions, ni generar solicitud sin autorización expresa específica. VIATRA fuera del alcance Web.

**PT0 · Bloque E — cuarta comprobación independiente (2026-12-07):** informe Cloud sobre `bd229a8f3275a68e5463c1a7f5a2b342896ebe63`: identidad, runner, 17/17 fixtures de esquema, compatibilidad colector/contingencia, listas cerradas, puerta de publicación y sintaxis PASS. Único defecto residual R03: escritura parcial del generador seguida de salida 73 deja archivo parcial aunque publish=true no se emite. Corregido mediante staging temporal en el mismo directorio, trap EXIT de limpieza, validación previa y mv atómico al destino, commit técnico `38cee422a334e4f2370ee10043691c96721af460`, relectura exacta. Pendiente regresión Bash real, incluyendo escritura parcial y limpieza de staging. actionlint BLOCKED: propuesta Cloud de descarga temporal oficial rhysd/actionlint v1.7.7 Linux amd64 con manifiesto SHA-256, verificación previa, ejecución limitada al YAML Web y eliminación temporal; autorización expresa concedida por el usuario el 2026-12-07 para descarga temporal, verificación SHA-256 y ejecución de actionlint v1.7.7 exclusivamente sobre el workflow Web, conjuntamente con la regresión del commit `38cee422a334e4f2370ee10043691c96721af460`; eliminación temporal al finalizar. Pendiente lanzamiento manual en Codex Cloud; no ejecutado. No autoriza instalación global, activación Actions ni cambios versionados. Candidato NO APTO hasta regresión y semántica. Sin solicitud, Actions, main ni F1; VIATRA fuera de alcance.

**PT0 · Bloque E — tercera comprobación independiente (2026-12-07):** informe Cloud sobre `51a4bb5791afd3e259f00717360bafc2da35f844`: R01/R02 y sintaxis PASS; R03 FAIL por argv de Node stdin incorrecto, publicación posible si falla contingencia y textos no autorizados; actionlint BLOCKED. Se corrigieron conjuntamente en commit técnico `bd229a8f3275a68e5463c1a7f5a2b342896ebe63`: argv[2], eliminación del informe inválido antes de regenerar, revalidación de contingencia, autorización positiva de publicación mediante output del paso aggregate_gate y listas exactas de razones y diagnósticos derivadas del colector. Relectura exacta del commit. Pendiente prueba Bash real de regresión, incluidos fallo de generación y ausencia de autorización de publicación, y actionlint. No apto todavía; sin solicitud, Actions, main ni F1. VIATRA fuera de alcance.

**PT0 · Bloque E — segunda regresión y cierre de esquema (2026-12-07):** informe Codex Cloud de regresión sobre `ba21530959dff5a9dc23b6f904b8b924a550a576`: runner R02 PASS (Ubuntu 24.04 admitido, Debian/Ubuntu 22.04/ausentes rechazados), contingencia para JSON truncado PASS, pero seis fixtures R03 FAIL: recuentos contradictorios o no enteros, captura de custodia incorrecta, campo `browsers` ausente, campo de primer nivel ajeno y entrada `diagnostics` no textual; `actionlint` BLOCKED. VIATRA fuera del dictamen Web. Se sustituyó en `.github/workflows/tgcv-web-validation.yml` la validación previa a la contingencia por comprobación cerrada del esquema completo (claves de primer nivel, motores, pasos, versiones, integridad, tiempos, diagnóstico textual, controles, estados, recuentos enteros que coinciden con estados y custodia exacta). Commits técnicos `56efb802d907d3003ce2e4f8cbf999008f8f5ba1`, `6abb4d5101865bed6284b083254445241ddb6569`, `51a4bb5791afd3e259f00717360bafc2da35f844`. Relectura exacta del archivo. Extracto literal del validador compilado en V8 aislado y probado con 16 fixtures: 16/16 PASS (dos válidos, catorce negativos), sin activar Actions ni ejecutar pipeline. Candidato todavía NO APTO hasta regresión Cloud completa y resolución/aceptación formal de `actionlint` BLOCKED; G01–G10 no acreditados. No solicitud ni F1, main intacta.

**PT0 · Bloque E — informe Cloud y correcciones (2026-12-07):** se recibió informe de comprobación estática independiente sobre commit inmutable `5b6bf6968d8864e4b32e59002514db60f6694af6`, árbol `7c760b89b760bfeeccac6821aef11565ff5e58d8`: 3 fallos (dos altos del workflow PT0, uno medio de workflow VIATRA ajeno al flujo PT0), `actionlint` BLOCKED, sintaxis YAML/JS/Bash PT0 PASS, fixtures de otros escenarios PASS. Se contrastaron directamente en GitHub los archivos de origen. Se corrigió en `web/pt0-validation` el control del runner para fallar explícitamente ante distro o versión incorrectas y la contingencia para verificar JSON, claves G01–G10, estados, suma de recuentos y custodia antes de publicar, regenerando informe BLOCKED y fallo ante invalidación. Commits técnicos `3283175cb7e6aa7d7a8e85d7c804e7515e78f793` y `ba21530959dff5a9dc23b6f904b8b924a550a576`, relecturas exactas. Incidencia VIATRA: YAML incorrecto en `.github/workflows/tgcv-viatra-v002-observer-listener-runtime-p3-p4-preflight.yml` (escalar de Python), confirmada por inspección; fuera del alcance de desarrollo TGCV Web por decisión expresa del usuario (2026-12-07): VIATRA es investigación histórica; la Web únicamente podrá recuperar su expediente y evidencias cuando proceda. No reparar ni ejecutar VIATRA como parte de PT0. Mantener únicamente la comprobación transversal de no interferencia G01; el YAML ajeno inválido no acredita por sí mismo interferencia ni su ausencia. Las correcciones requieren nueva verificación estática con fixtures; no equivalen a acreditación técnica. Estado: NO APTO hasta regresión y análisis semántico actionlint o bloqueo explícitamente aceptado. No solicitud ni Actions, sin cambios a main ni F1.

**Bloque E — procedimiento de comprobación Cloud independiente (autorizado por el usuario el 2026-12-07):** referencia técnica inmutable `5b6bf6968d8864e4b32e59002514db60f6694af6`. En tarea Codex Cloud aislada, recuperar esa referencia en detached HEAD, verificar SHA y limpieza inicial; ejecutar `node --check` sobre los tres módulos y sobre los dos bloques JS extraídos del YAML; analizar YAML y ejecutar actionlint con versión y procedencia registradas, sin instalar herramientas sin autorización; comprobar sintaxis Bash de bloques run con expresiones GitHub sustituidas por valores sintéticos; revisar rutas negativas de admisión, instalación parcial y contingencia mediante fixtures aislados sin ejecutar módulos de producción ni contactar servicios. Registrar comandos, versiones, códigos de salida, resultados por prueba y limpieza final. Si falta herramienta o acceso, BLOCKED; no sustituir por PASS manual. No crear solicitud, no activar Actions, no instalar dependencias web/navegadores, no editar repositorio, no commit/push/PR. Entregar informe al usuario para dictamen y persistencia posterior. El usuario ha autorizado expresamente esta comprobación estática independiente; pendiente de lanzamiento manual en Codex Cloud. No se ha ejecutado. La autorización no incluye instalación de herramientas, activación PT0 ni escritura.

**Bloque E — dictamen provisional (2026-12-07):** 11/11 comprobaciones aisladas de funciones puras extraídas literalmente del colector (status, step, combine, safeSha, safeNumber, safeDuration), incluidos estados desconocidos, fallos y límites, PASS; no ejecución de módulos ni integración. API GitHub confirma cero runs push asociados al commit técnico `5b6bf6968d8864e4b32e59002514db60f6694af6`. Entorno aislado de revisión dispone de Node y PyYAML pero no actionlint; recuperación raw para análisis completo impedida por DNS. No se ha realizado validación completa ESM/YAML ni interoperabilidad negativa. Dictamen: NO APTO todavía para solicitar activación; siguiente paso preparar comprobación estática reproducible en entorno autorizado, sin activar workflow PT0 ni modificar main. G01/G10 externos y sandbox pendientes de ejecución autorizada.

**Bloque E — esquema y sintaxis parcial (2026-12-07):** informe de contingencia alineado con campos del informe principal, valores desconocidos nulos/BLOCKED, identificadores filtrados; commit técnico `5b6bf6968d8864e4b32e59002514db60f6694af6`, relectura exacta. Compilación sintáctica aislada V8 de cuerpos de los tres módulos y dos bloques JS embebidos, sin imports ni ejecución: 5/5 PASS parcial; no equivale a node --check ESM, parser YAML, actionlint ni pruebas negativas. Confirmado filtro de activación y ruta única de artefacto. Discrepancia previa Progress resuelta por coincidencia de blob `e72b4b2e2832b059125011ae4605e873b3949864` en rama y commit y presencia del texto. Pendientes validación YAML/ESM completa y casos negativos; candidato no apto, sin activación.

**Bloque E — continuación (2026-12-07):** independencia de motores tras instalación parcial mediante filtro de instalaciones PASS y condición explícita de workflow; causa installation_unconfirmed conservada. Commits `89f97f030e09e0a57fb44cdfd2e1bd0b3f44d659`, `f505fb25a13b9b70a4e27dff89fc0590bed89d37`, `c614c265ca565eb6c82630c4e315397b8270fa6a`. Informe agregado de contingencia con diez BLOCKED ante ausencia de informe primario, sin depender del checkout, commit `140d946506310788e5184873506f0abc9d726f5d`; no garantiza evidencia ante cancelación, pérdida del runner o fallo de subida. Relecturas exactas. Verificados en repositorios oficiales los tres SHA fijados de checkout, setup-node y upload-artifact y sus action.yml; entradas utilizadas presentes. Pendiente comprobación automatizada de sintaxis y casos negativos, revisión de esquema de contingencia e interoperabilidad. Candidato no apto todavía; no solicitud ni ejecución CI.

**Bloque E — revisión estática integral (2026-12-07):** revisados los cuatro archivos del candidato técnico. Corregidos stderr Git en admisión, separación de G01 respecto al fallo G02, cierre Chromium en G05, zombis y puertos en ambas muestras finales, validación de duraciones y redirección de logs brutos del navegador. Commits técnicos `6f003fe97a61f3b30e8e61495539069434ca9c4d`, `4379d24f6d6aef0387739c516f453cb66ea32e8d`, `6f7ea19e4cd170e594a03dcf6b0e3097cd3cf03c`; relectura exacta de los tres archivos modificados. Revisión manual, no comprobación por parser ni ejecución. Pendientes: informe ante fallo de checkout de controles, independencia de pruebas tras instalación parcial, comprobación efectiva de referencias de acciones, sintaxis automatizada y rutas negativas; sandbox y G01/G10 externos sin acreditar. Candidato no apto; no solicitud ni ejecución CI autorizadas.

**Corrección D — G09–G10 (2026-12-07):** se han integrado en la rama técnica `web/pt0-validation` mejoras del colector y del navegador sintético: resultados separados G01/G02 enviados al informe, estados de runner/setup e instalación, causas acotadas de fallo, tiempos de preparación e instalación por navegador, clasificación de procesos transitorios y persistentes sin excluir zombis nuevos, supresión de stderr de Git en el colector y registro explícito del estado del servidor HTTP. El informe JSON no depende de la disponibilidad de `GITHUB_STEP_SUMMARY`; la política de custodia mantiene únicamente `summary.json` agregado, 30 días y ninguna captura transferida. Referencia técnica más reciente: `c0d5728029348d5709cc33182c6e6cf9c7f4cf5f` (antecedentes: `80bd5670`, `1602c860`, `2365dcd3`, `0c78454f`, `21a598c7`, `31a7389f`). Estado: correcciones persistidas, pendientes de verificación integral de sintaxis, rutas de error, controles G01/G10 externos e interoperabilidad; candidato todavía no apto, sin solicitud de activación ni Actions. Siguiente bloque E: verificación estática integral y reconciliación de cualquier defecto detectado antes de solicitar autorización de ejecución.

**Corrección C — G05–G08 (2026-12-07):** browser-preflight.mjs actualizado en `web/pt0-validation`, commit `88129f6444b6e2b20ab3f69fbe754006c3508f96`, relectura exacta. Servidor sintético HTTP limitado a 127.0.0.1:4322, comprobación HTTP 200 y URL, DOM/JS, captura y axe button-name por motor, cierre del servidor en finally. Chromium usa channel chromium (headless moderno) con chromiumSandbox true y diagnóstico obligatorio; disponibilidad y protección efectiva pendientes de acreditar, sin fallback inseguro. Causas fijas de fallo de lanzamiento/sesión; pendiente integrar causas y fallos del servidor en colector, redirigir logs brutos y verificar sintaxis e interoperabilidad. No ejecución ni solicitud. Siguiente bloque D: G09–G10. Candidato no apto todavía.

**Corrección B — G03/G04 (2026-12-07):** YAML actualizado en `web/pt0-validation`, commit `329c4faea5b5e3423ff0f8c2c086743a200e063b`, relectura exacta. Verificación efectiva Ubuntu 24.04 mediante os-release, hora UTC de inicio tras admisión, identificadores separados para runner y setup-node, duración de instalación npm mediante trap EXIT y duración por motor. Outputs de pasos disponibles para el colector; pendiente integrarlos y sanear/validar inventarios y tiempos en bloque D, comprobar sintaxis y casos de fallo. No se ha ejecutado Actions ni creado solicitud. Siguiente bloque C: G05–G08, navegación HTTP local y seguridad. Candidato no apto todavía.

**Corrección A — G01/G02 (2026-12-07):** módulo validate-request.mjs actualizado en `web/pt0-validation`, commit `0402c8bf0779c0260b97e2988664e0cf14db3891`, relectura exacta. Exige un único padre coincidente con before, emite resultados separados g01/g02 y captura errores con mensaje fijo. Pendiente conectar outputs al YAML/colector en bloque D, suprimir stderr de Git explícitamente y verificar sintaxis y casos negativos. La ficha humana debe contrastarse antes del push; no se ha autorizado ni creado solicitud. Siguiente bloque B: G03/G04. Candidato no apto todavía.

**Resultado de revisión estática manual (2026-12-07).** Revisión estática manual de los cuatro archivos del candidato `1af6d9bb395d9931e5315640b3a0b2ff119969db`: dictamen no apto para ejecución. G01 excluir commits merge y sanear errores; G02 contrastar ficha humana antes del push y separar resultados de admisión; G03 distinguir fallo setup-node de bloqueo y verificar runner efectivo; G04 registrar tiempos y resultados por motor; G05 verificar disponibilidad de diagnóstico chrome://sandbox en headless sin relajar seguridad; G06 identificar errores posteriores al lanzamiento; G07 sustituir data: por HTTP loopback 127.0.0.1:4322 con cierre garantizado; G08 mantener infracción deliberada button-name; G09 excluir PID propio del inventario y distinguir procesos transitorios, preservar zombis y comprobar integridad; G10 tiempos, causas, fallos tempranos, saneamiento y contraste externo de custodia. Revisar además separación de checkout de control/candidato y exposición de logs. No se ha realizado análisis sintáctico automatizado ni ejecución; no se autoriza solicitud, CI, main o F1. Siguiente: corregir los cuatro archivos, verificar estáticamente y reconciliar maestros antes de solicitar autorización.




**2026-12-09 · PT0-FEEDBACK-DIAG-001 — Incidencia de preflight B12 y decisión de desbloqueo normativo.** Codex informó STOP previo al push, regresión 26 PASS / 1 ERROR; cero commits, cero runs diagnósticos; borradores locales no versionados bajo web/feedback-poc/diagnostics/ y workflow diagnóstico. Se contrastó GitHub: web/feedback-poc/test_jobs.py líneas 159–166 usa BASE=0a5995e33539dbcd516e4f834dd5a7ade958e713 y git diff --exit-code BASE -- .github web/src web/tests web/playwright.config.ts web/package-lock.json. La base autorizada DIAG-001 es ce224f279dd061d4d8a4845eb761181ddeb1cadc. Entre ambas, en las rutas protegidas por B12, la única diferencia es .github/workflows/tgcv-web-feedback-poc.yml, incorporado legítimamente por RO-001. Decisión correctora: conservar B12 íntegra y sustituir únicamente la constante BASE de test_jobs.py por ce224f279dd061d4d8a4845eb761181ddeb1cadc; no excluir .github ni desactivar test, y conservar intacto RO-001. Excepción explícita y única al alcance de archivos nuevos de DIAG-001: modificación de una sola línea en web/feedback-poc/test_jobs.py; revisar diff exacto y verificar 27/27 pruebas PASS, pruebas de instrumento, YAML, disparadores y controles de activación. La excepción NO constituye autorización de una segunda ejecución ni de un push automático; el paquete continúa detenido hasta que se revisen todos los preflight y el usuario disponga reanudación operativa conforme al alcance autorizado. No registrar ejecución diagnóstica ni causa raíz acreditada. Artefacto RO-001 recuperado mediante conector, pero copia local y SHA independientes pendientes.


**2026-12-09 · PT0-FEEDBACK-DIAG-001 — Segunda incidencia de preflight y autorización correctora expresa de Dirección.** STOP local: 25/27 regresión PASS (B12 PASS, B01/B11 candidate-authorization), instrumento 5/6 PASS (A07 incluye raíz /), seguridad BLOCKED (ZIP y centinela juntos). YAML/permisos, 54 disparadores y preservación PASS estático según Codex; cinco archivos previstos, árbol 0d918316b5d4cb8eafb062b760ebdd3cd9720624, sin commit/push/run. Revisión GitHub de test_jobs.py, job.py y handoff.py en ce224f279dd061d4d8a4845eb761181ddeb1cadc confirma acoplamiento de BASE y contrato de entrada única. Esta decisión sustituye la anterior excepción de sustitución de una línea: restaurar BASE=0a5995e33539dbcd516e4f834dd5a7ade958e713, añadir PRESERVATION_BASE=ce224f279dd061d4d8a4845eb761181ddeb1cadc y usar esta exclusivamente en git diff de B12, conservando rutas y lógica. Única excepción a archivos nuevos: test_jobs.py con esas dos diferencias respecto al remoto original. No modificar job.py, handoff.py ni contratos. A07: excluir / de ancestros autorizables, conservar rechazo de raíz y permisos específicos; no ampliar acceso. Separar centinela en probes/ del ZIP único en in/, manteniendo semántica de sondeos y contrato estricto del lector. Borradores locales no publicados: verificar correcciones allí. Repetir 27/27 regresión antes de indexar workflow nuevo, pruebas del instrumento (mínimo 6/6 y nuevas regresiones para defectos), seguridad, YAML, permisos, referencias de acciones, disparadores actualizados, identidad y preservación; verificar diff final completo contra lista cerrada y RO-001 intacto, incluidos archivos no versionados. Entregar informe, diff y árbol previsto para revisión independiente. Autorización expresa limitada a correcciones y preflight local Cloud; sin commit técnico, push, ejecución hospedada, ampliación de permisos ni modificación de otros componentes aceptados. STOP hasta nueva autorización de activación. No hay Run ID diagnóstico; causa, confinamiento y adaptador pendientes.


**2026-12-09 · PT0-FEEDBACK-DIAG-001 — Revisión independiente del candidato y autorización expresa C04–C08.** Preflight reportado 27/27 regresión, 9/9 instrumento, 4/4 guardas, 54 workflows contrastados; cinco archivos, +516/-1, árbol previsto 88de8d058c37d2cf0a42d5e79736173a477df91e, parche SHA-256 38c036b8c4673bcaf6b6fd7e890b7e45f357798ffd8cac2f0641aa62769eb9a7. Revisión estática del parche: C01–C03 conformes; STOP por R01 reproducción A03 no fiel (perfil y stdin), R02 atribución diferencial A05 requiere contraste con A04, R03 S07/S11 prueban centinela en vez de ZIP real, R04 dependencias UNRESOLVED sin criterio explícito, R05 ausencia de presupuesto global y persistencia progresiva. Dirección autoriza C04 reproducción fiel del perfil y modalidad de lanzamiento originales con código de confianza; C05 registrar contrastes A03→A04→A05→A06→A07 y diferencias efectivas, sin atribución causal indebida; C06 S07/S11 sobre ZIP real único en in/, mantener centinela separado; C07 clasificar dependencias no resueltas y bloquear acreditación/adapter cuando impidan validar perfil mínimo, sin ampliar permisos; C08 plazo global inferior a cinco minutos, resultados progresivos y reserva para consolidación/subida. Añadir regresiones y repetir preflight íntegro. Cambios exclusivamente en los cuatro archivos diagnósticos ya previstos (workflow y tres Python); preservar excepción C01 de test_jobs.py sin cambios adicionales, RO-001 y componentes aceptados. Mantener base ce224f279dd061d4d8a4845eb761181ddeb1cadc, índice real vacío, entregar parche íntegro, SHA-256, árbol previsto y resultados para nueva revisión independiente. Sin commit técnico, push, ejecución hospedada ni ampliación de permisos. STOP hasta autorización expresa de activación. Causa, confinamiento y adaptador pendientes; no Run ID diagnóstico.


**2026-12-09 · PT0-FEEDBACK-DIAG-001 — Segunda revisión independiente y autorización expresa de intervención final.** Candidato reportado: 42/42 pruebas (27 regresión, 15 instrumento), 4/4 guardas, 54 workflows contrastados, cinco archivos +720/-1, árbol previsto f4f154840b9db204aa31090eebecbd3c820be75c, parche SHA-256 693e09fdf5d0ace3ec9bff2ab4390d797f66df1c18ef532a606607bc5b1a5b6a. Revisión estática: C01–C05 conformes en alcance revisado; C06–C08 parcialmente conformes. STOP por R06: run_variant continúa tras resultados no clasificados de sondeos originales; R07: falta verificación independiente posterior del ZIP; R08: rutas de sistema clasificadas RESOLVED sin evidencia individual de disponibilidad; R09: NOT RUN sin motivo individual. Dirección autoriza C09: distinguir fallo de arranque de incumplimiento de seguridad mediante resultados tipados, preservar reproducción original separada de instrumentación, detener ante incumplimiento o resultado ambiguo que no permita descartarlo; no continuar variantes por defecto ante ERROR indiferenciado. Completar C06: verificar desde coordinador de confianza entrada única regular no symlink y digest original tras sondeos y antes del adaptador, STOP ante discrepancia. Completar C07: distinguir rutas de sistema identificadas de disponibilidad verificada, justificar evidencia de archivo o caché dinámica, no declarar resolución por prefijo; bloquear acreditación/adaptador si incertidumbre impide justificar perímetro. Completar C08: motivos individuales de NOT RUN (presupuesto, dependencia, seguridad u otro prerrequisito), conservar resultados progresivos y reserva de subida dentro de cinco minutos. Añadir regresiones de comportamiento y repetir preflight íntegro, preservando C01–C05 y pruebas existentes. Solo cuatro archivos diagnósticos ya autorizados; test_jobs.py conserva excepción C01 sin cambios adicionales. Base ce224f279dd061d4d8a4845eb761181ddeb1cadc; índice real vacío; entregar parche íntegro, SHA-256, árbol previsto, matriz de hallazgos y pruebas. Incertidumbres exclusivamente hospedadas se documentan sin exigir acreditación local. Sin commit técnico, push, ejecución hospedada ni ampliación de permisos. STOP hasta revisión independiente y autorización expresa de activación. Causa, confinamiento y adaptador pendientes.


**2026-12-09 · PT0-FEEDBACK-DIAG-001 — Dictamen de revisión independiente final.** APTO para solicitar autorización de una ejecución diagnóstica hospedada condicionada. Parche recibido: 935 líneas, 47873 bytes tras restituir LF final, SHA-256 comprobado 4fcbfea0615b058db7f270f976714c9e9812abed6c0107caeaaf3b787846e393; árbol previsto reportado c37895011e5615080561bbf4b3887d9287e3fad9, cinco archivos autorizados, 46/46 pruebas y 4/4 guardas reportadas por Codex, 54 workflows contrastados. R06–R09 conformes estáticamente en alcance revisado. Limitación experimental expresa: aborto A03 sin evidencia de fase detiene secuencia; dependencias de caché sin evidencia de archivo quedan UNRESOLVED y bloquean A07; ejecución puede terminar con evidencia parcial sin causa ni confinamiento acreditados. No se exige resolver incertidumbres hospedadas en preflight. Revisión independiente estática y hash del parche, no reconstrucción independiente del árbol ni repetición de pruebas. Pendiente autorización expresa de activación del candidato exacto, prepush íntegro, un commit/push y una ejecución según límites vigentes. Sin activación ni cambios técnicos en esta revisión.


**2026-12-09 · PT0-FEEDBACK-DIAG-001 — Autorización expresa de activación de Dirección.** Autorizado exclusivamente árbol c37895011e5615080561bbf4b3887d9287e3fad9, parche SHA-256 4fcbfea0615b058db7f270f976714c9e9812abed6c0107caeaaf3b787846e393, base ce224f279dd061d4d8a4845eb761181ddeb1cadc, rama web/pt0-feedback-poc, entorno Codex Cloud TGCV Web Solo yo. Un commit técnico, un push focal no forzado y una única ejecución push intento 1, condicionados a preflight íntegro: identidad local/remota, parche/árbol exactos, cinco archivos autorizados, 27+19 pruebas PASS, cuatro guardas PASS, YAML/actionlint, permisos y acciones fijadas por SHA, inventario actualizado de todos los workflows y ausencia de activaciones colaterales, preservación RO-001 y componentes aceptados. STOP ante discrepancia o control no acreditado, sin modificar candidato. Un job macos-15-intel, máximo cinco minutos, presupuesto 210 segundos, contents:read, checkout sin credenciales persistentes, retención siete días, cero API externa o escritura Git remota desde runner. Dirección acepta parada A03 ante aborto ambiguo, bloqueo A07 ante dependencias no verificadas y evidencia parcial; no ampliar permisos ni reintentar. Recuperar run/attempt/SHA/job, logs, artefactos/digests y resultados individuales; verificar ejecución única, ausencia de colaterales y punta remota. Dictámenes separados de causa, confinamiento y adaptador; no acreditar ciclo completo. No main, publicación ni commits técnicos adicionales. Autorización consumida por una ejecución. Lanzamiento ya realizado como run 48215852060; la autorización quedó consumida. Véase el dictamen independiente de ejecución inmediatamente posterior.

### PT0-FEEDBACK-DIAG-001 · resultado de ejecución hospedada y revisión independiente (2026-12-09)

**Estado operativo vigente: FAIL diagnóstico; autorización consumida; no reintentar sin nueva decisión expresa.** En `web/pt0-feedback-poc`, un único commit técnico `7052a8cd66058cd047e8372d0019e4bd9d70b843`, árbol `c37895011e5615080561bbf4b3887d9287e3fad9`, padre autorizado `ce224f279dd061d4d8a4845eb761181ddeb1cadc`, cinco archivos focales. Único push y una ejecución push intento 1: [run 48215852060](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48215852060), job `148003340007`, macos-15-intel, FAIL. Checkout y guarda focal PASS, instrumento FAIL por `ValueError` / `instrumentation-error`, finalización del manifiesto y publicación de artefacto PASS. Preflight 27/27 regresiones, 19/19 instrumento, cuatro guardas, 54 workflows sin disparadores colaterales: reportado por Codex; identidad, alcance del commit, único run y pasos hospedados comprobados independientemente en GitHub.

**Resultado experimental:** A01 y A02 PASS; A03–A07 NOT RUN; S01–S13 NOT RUN; dependencias y perfiles sin inventariar; adaptador NOT RUN. Causa del aborto original: NO DETERMINADA. Confinamiento: NO ACREDITADO. Adaptador: NO ACREDITADO. No se acredita ciclo distribuido completo.

**Evidencia independiente recuperada:** artefacto GitHub `16242817069`, `tgcv-feedback-diag-48215852060-1.zip`, tamaño 2085 bytes, expiración 2026-12-16T02:47:31Z. ZIP descargado con éxito y SHA-256 verificado `e4a222fc1928efc51f04d56e3dc5778f2faa678f3d5964b5868a6dc56cc3374b`; seis JSON coinciden con los seis SHA-256 de `SHA256SUMS`. `environment.json` confirma Python 3.14.7, macOS 15.7.9, imagen 20260824.0482.1, uid 501, x86_64. `profiles.json` vacío y `runtime-dependencies.json` sin entradas; los resultados NOT RUN registran `instrumentation-error`.

**Hallazgo estático sobre ValueError (hipótesis de causa altamente sustentada, no traza confirmatoria):** `diagnose.py` invoca `safe(binary)` al generar perfil A03, y `safe` exige regex `/[A-Za-z0-9._/-]+`. La ruta real de Python es `/usr/local/Cellar/python@3.14/3.14.7/Frameworks/Python.framework/Versions/3.14/bin/python3.14` y contiene `@`, por lo que la validación genera `ValueError("unsupported runtime path")` antes de A03. El script RO-001 original también contiene una guarda de caracteres restrictiva; revisar ambos contratos sin ampliación indiscriminada de rutas. No modificar código ni permisos con esta revisión; cualquier corrección y ejecución posterior requiere nuevo paquete y autorización expresa, sin reutilizar ni reintentar el run consumido.

**Estado de continuidad:** conservar commit/branch y evidencia, revisar el contrato de rutas en diagnóstico estático independiente, definir instrumento de error que preserve fase y código sin secretos y resolver custodia de artefactos conforme a la política. Ningún despliegue, main ni nuevo run autorizado.


**2026-12-09 · PT0-FEEDBACK — Autorización expresa de Dirección para C10–C12.** Tras FAIL de DIAG-001 (run 48215852060), autorizada intervención local en Codex Cloud TGCV Web, Solo yo, rama web/pt0-feedback-poc, base exacta 7052a8cd66058cd047e8372d0019e4bd9d70b843. C10: admitir @ en safe() para rutas reales justificadas de Python/macOS, mantener rechazo de raíz, rutas relativas, comillas, caracteres de control y demás caracteres no autorizados; no ampliar permisos del perfil. C11: registrar progresivamente fase, operación, clase y código controlado de excepción, sin secretos, volcados ni variables de entorno. C12: regresión con ruta observada /usr/local/Cellar/python@3.14/3.14.7/Frameworks/Python.framework/Versions/3.14/bin/python3.14, generación A03 y casos negativos; comprobar trazabilidad de errores. Solo modificar web/feedback-poc/diagnostics/diagnose.py y test_diagnose.py. Preservar macos-sandbox.sh como referencia histórica, probes.py, workflows existentes y componentes aceptados. Repetir 46 pruebas existentes, nuevas regresiones y controles de preservación; entregar parche íntegro, SHA-256, árbol previsto e informe para revisión independiente. Mantener índice real vacío. STOP sin commit técnico, push, ejecución hospedada ni ampliación de permisos. Causa original y confinamiento siguen sin acreditar; DIAG-001 consumido. Cualquier activación posterior exige autorización nueva.


**2026-12-09 · PT0-FEEDBACK — Revisión C10–C12 y autorización expresa C13.** Codex reporta reproducción local del defecto de ruta, C10–C12 implementadas, 23/23 pruebas del instrumento (19 existentes +4 nuevas), 26/27 regresiones; B12 falla también en base limpia por referencia de preservación anterior al workflow DIAG-001. Parche de dos archivos, 15710 bytes, 294 líneas, SHA-256 reportado 2cbbe8a563cf41db9e78bdc256bdf8a2d1cf113847526de3d77ae785599c4407, árbol previsto fea1d42034d863516ad44bdf3ee5ba07b40b7ba5. Revisión estática C10–C12 conforme en alcance revisado; GitHub confirma punta 7052a8cd66058cd047e8372d0019e4bd9d70b843 y separación BASE/PRESERVATION_BASE en test_jobs.py. Dirección autoriza C13: cambiar exclusivamente PRESERVATION_BASE de ce224f279dd061d4d8a4845eb761181ddeb1cadc a 7052a8cd66058cd047e8372d0019e4bd9d70b843; conservar BASE=0a5995e33539dbcd516e4f834dd5a7ade958e713, lógica y rutas protegidas de B12. Preservar C10–C12 sin cambios adicionales; diff final limitado a diagnose.py, test_diagnose.py y esa única línea de test_jobs.py. Repetir 27/27 regresiones y 23/23 instrumento, identidad y preservación, diff completo, índice real vacío; entregar parche íntegro, SHA-256, árbol previsto y resultados para revisión independiente. Solo trabajo local Codex Cloud TGCV Web, Solo yo, rama web/pt0-feedback-poc, base exacta 7052a8cd66058cd047e8372d0019e4bd9d70b843. STOP sin commit técnico, push, ejecución hospedada ni ampliación de permisos. DIAG-001 consumido; causa original, confinamiento y adaptador pendientes.


**2026-12-09 · PT0-FEEDBACK — Revisión independiente C10–C13.** Preflight reportado por Codex 50/50 PASS (27 regresión, 23 instrumento), B12 corregida exclusivamente mediante PRESERVATION_BASE=7052a8cd66058cd047e8372d0019e4bd9d70b843, BASE y rutas protegidas intactos. Parche íntegro recuperado y SHA-256 comprobado 9008a763c39266f762f8f8bc4dbfe7fe0a5f12e7c9a6a56de8afb81e2279bd3d, 16260 bytes, 307 líneas, tres archivos, +139/-11; árbol previsto reportado 109c826430caa847643625e1d3801e85136783dd. Revisión estática conforme C10–C13; no repetición independiente de pruebas ni reconstrucción del árbol. APTO para diseñar y solicitar autorización de nueva ejecución diagnóstica, no para activar workflow existente: requiere nueva especificación de activación focal sobre base vigente, preservación de workflows históricos y control B12, revisión de guardas y disparadores, autorización expresa separada. DIAG-001 consumido. Causa original, confinamiento y adaptador pendientes. Sin cambios técnicos ni ejecución.


**2026-12-09 · PT0-FEEDBACK-DIAG-002 — Especificación de activación y autorización expresa de preparación local.** Dirección autoriza exclusivamente preparación y preflight en Codex Cloud TGCV Web, Solo yo, rama web/pt0-feedback-poc, base exacta 7052a8cd66058cd047e8372d0019e4bd9d70b843. Preservar C10–C13 (árbol previsto 109c826430caa847643625e1d3801e85136783dd, parche SHA-256 9008a763c39266f762f8f8bc4dbfe7fe0a5f12e7c9a6a56de8afb81e2279bd3d). Único archivo adicional autorizado: .github/workflows/tgcv-web-feedback-diagnostic-002.yml, derivado del workflow DIAG-001 sin modificar este ni RO-001. Activación push filtro exacto rama/ruta nueva; intento 1, repo/ref/evento y workflow SHA/event SHA coincidentes, before y padre exactos 7052a8cd66058cd047e8372d0019e4bd9d70b843, lista cerrada de cuatro archivos con estados A workflow nuevo y M diagnose.py, test_diagnose.py, test_jobs.py. Un job macos-15-intel, máximo cinco minutos, instrumento cuatro minutos y presupuesto 210 segundos, permisos globales vacíos y job contents:read, checkout sin credenciales persistentes, acciones fijadas por SHA, retención siete días, sin API externa ni escritura Git remota desde runner. Mantener A01–A07, S01–S13, adaptador condicionado, paradas por ambigüedad/incumplimiento y dependencias no resueltas, evidencia parcial y dictámenes separados. Ejecutar 50/50 pruebas antes de incorporar workflow nuevo al índice temporal; PRESERVATION_BASE permanece 7052a8c, BASE y B12 intactos. Validar guardas positivas/negativas, YAML/actionlint, Bash, permisos, referencias de acciones, inventario actualizado de todos los workflows y ausencia de activaciones colaterales; comprobar diff completo y preservación histórica. Índice real vacío. Entregar parche íntegro preferentemente como fichero .patch descargable (si no disponible, bloque íntegro sin truncamiento), SHA-256, bytes, líneas, árbol previsto y resultados. STOP ante discrepancia; sin commit técnico, push, ejecución hospedada, ampliación de permisos, main ni publicación. Activación requiere revisión independiente y autorización expresa posterior del candidato exacto. DIAG-001 consumido; causa original, confinamiento y adaptador pendientes.


**2026-12-09 · PT0-FEEDBACK-DIAG-002 — Revisión independiente del candidato de activación.** Base remota comprobada 7052a8cd66058cd047e8372d0019e4bd9d70b843. Parche extraído y verificado independientemente: SHA-256 c4f75290815435fc07148c3f8555f49b53ad5b5423efd8cd8cdd47d55e1c74a8, 19697 bytes, 386 líneas, cuatro archivos +212/-11; sección C10–C13 coincide exactamente con hash previo 9008a763c39266f762f8f8bc4dbfe7fe0a5f12e7c9a6a56de8afb81e2279bd3d. Árbol previsto reportado 8b7f2919c249fae4aa28c1a103d0136bb57a563f. Revisión estática del nuevo workflow conforme: filtro focal, padre, lista cerrada, permisos, tiempos, acciones fijadas, retención y preservación histórica. Codex reporta 50/50 pruebas, 14/14 guardas, YAML/Bash/actionlint PASS, 55 workflows revisados sin colaterales; YAML histórico con error fuera de on y workflow_dispatch según informe. No repetición independiente de pruebas, inventario completo ni reconstrucción de árbol. APTO para solicitar autorización expresa de activación única condicionada a preflight actualizado y candidato exacto; sin commit técnico, push ni run autorizados todavía. Aceptar posibles paradas A03 ambiguo/A07 dependencias no resueltas y evidencia parcial; no acreditar causa, confinamiento ni adaptador antes de resultados.


**2026-12-09 · PT0-FEEDBACK-DIAG-002 — Autorización expresa de activación de Dirección.** Autorizado exclusivamente candidato árbol 8b7f2919c249fae4aa28c1a103d0136bb57a563f, parche SHA-256 c4f75290815435fc07148c3f8555f49b53ad5b5423efd8cd8cdd47d55e1c74a8, 19697 bytes, 386 líneas, base 7052a8cd66058cd047e8372d0019e4bd9d70b843, rama web/pt0-feedback-poc, Codex Cloud TGCV Web Solo yo. Un commit técnico, un push focal no forzado y una única ejecución push intento 1, condicionados a preflight actualizado íntegro: identidad local/remota, parche y árbol exactos, cuatro archivos autorizados, 50/50 pruebas antes de incorporar workflow nuevo, 14/14 guardas, YAML/actionlint/Bash, permisos y acciones fijadas por SHA, inventario actualizado de workflows y ausencia de activaciones colaterales, preservación RO-001/DIAG-001 y componentes aceptados. Revisar YAML histórico y acreditar disparadores. STOP ante discrepancia o control no acreditado, sin modificar candidato. Un job macos-15-intel, máximo cinco minutos, instrumento cuatro minutos, presupuesto 210 segundos, contents:read, checkout sin credenciales persistentes, retención siete días, cero API externa del instrumento o escritura Git remota desde runner. Dirección acepta parada A03 ante aborto ambiguo, bloqueo A07 ante dependencias no verificadas y evidencia parcial; no ampliar permisos ni reintentar. Recuperar run/attempt/SHA/job, logs, artefactos/digests y resultados individuales; verificar ejecución única, ausencia de colaterales y punta remota. Dictámenes separados de causa, confinamiento y adaptador; no acreditar ciclo completo. No main, publicación ni commits técnicos adicionales. Autorización consumida por una ejecución. Pendiente lanzamiento manual de encargo Codex Cloud.


**2026-12-09 · PT0-FEEDBACK-DIAG-002 — Resultado terminal y auditoría independiente de evidencia.** Ejecutada una sola vez (autorización consumida), run 48219314398 attempt 1 FAIL, job 148015113013, commit cffe6afc6fe2499b99bb7d2d5eb388a1c5a600d9, padre autorizado 7052a8cd66058cd047e8372d0019e4bd9d70b843, árbol 8b7f2919c249fae4aa28c1a103d0136bb57a563f, cuatro archivos autorizados. Preflight Codex reportado 50/50, guardas 14/14, 55 workflows examinados, sin ejecuciones colaterales. Verificación GitHub independiente: ejecución única asociada al SHA, checkout y guarda focal PASS, instrumento FAIL por A03:PROCESS_ABORT; digest y upload PASS. A01/A02 PASS; A03 ERROR exitCode -6, signal 6 SIGABRT, probesStarted=false; A04–A07 NOT RUN; S01–S13 NOT RUN; adaptador NOT RUN; diagnosticError=null, diagnosticException=null, currentOperation A03/launch. Causa aborto original UNRESOLVED; confinamiento NOT RUN/no acreditado; adaptador NOT RUN/no acreditado. GitHub artefacto 16244277752 'tgcv-feedback-diag-002-48219314398-1', 2485 bytes, expiración 2026-12-16T03:14:21Z, SHA-256 7cf240a3cb05e81f846df26721098fee154a0329427847cf409bcc1f8ebbdc66. Descarga independiente mediante conector realizada: ZIP 2485 bytes coincide SHA y manifiesto interno SHA256SUMS verifica 6/6 JSON. environment confirma macOS 15.7.9, Darwin 24.6.0 x86_64, runner image 20260824.0482.1, Python 3.14.7 ejecutable /usr/local/Cellar/python@3.14/3.14.7/Frameworks/Python.framework/Versions/3.14/bin/python3.14, Git 2.55.0; uid 501. profiles.json contiene perfil A03 original construido, no prueba de ejecución confinada satisfactoria. Dependencias [] por parada previa a A06. Evidencia local descargable en la conversación, todavía no persistida duraderamente en repositorio; artefacto remoto expira a siete días. DIAG-002 cerrado experimentalmente FAIL CONTROLADO, NO reintentar ni reabrir autorización; no afirmar éxito ni ciclo distribuido completo. Próximo trabajo posible: diseño estático de investigación causal del aborto, previa decisión y alcance nuevos, sin ejecuciones nuevas.


**2026-12-09 · PT0-FEEDBACK-DIAG-003 — Diseño experimental y custodia aprobados por Dirección.** Base técnica cffe6afc6fe2499b99bb7d2d5eb388a1c5a600d9, rama web/pt0-feedback-poc. DIAG-002 cerrado FAIL CONTROLADO, sin reintento. Precisión: probesStarted=false en A03 original no demuestra ausencia de inicio de sondeos porque A03 carece de marcador. Objetivo DIAG-003: aislamiento causal del SIGABRT, no acreditación del confinamiento ni adaptador. H01 mapeo ejecutable intérprete; H02 dependencias dinámicas; H03 cwd; H04 importaciones/código; H05 compatibilidad runtime. D01 inventario previo I01–I08 (identidad, rutas, otool -L/-l, dependencias transitivas/extensiones, resolución, perfil/hash, cwd/env); D02 marcadores inmediatos de entrada Python, importaciones individuales y salida; D03–D04 contrastes E01 control sin sandbox reducido, E02 original carga mínima, E03 solo cwd, E04 solo mapeo intérprete, E05 solo lectura dependencias verificadas, E06 solo mapeo dependencias verificadas, E07 combinaciones predefinidas, E08 importaciones individuales, E09 intérprete alternativo preexistente opcional sin instalación, E10 retirada/restitución; D05 dictamen y D06 evidencias. P00 original inmutable; P01 mapeo exacto intérprete; P02 lectura exacta dependencias verificadas; P03 mapeo exacto dependencias verificadas; P04 P01+P02; P05 P01+P02+P03. Cwd independiente; no ampliación dinámica. Cargas mínimas inocuas, sin adaptador ni credenciales, usuario ordinario, sin red ni escritura externa ni acceso repo ni ejecución arbitraria; comprobar perímetro de cada perfil antes de lanzamiento, STOP ante violación, error instrumental, identidad/perfil incorrecto o ambigüedad no clasificable. SIGABRT en carga mínima permite siguiente contraste independiente; dependencia no resuelta omite variantes afectadas; presupuesto agotado conserva evidencia. Un job macos-15-intel cinco minutos, instrumento cuatro minutos, presupuesto monotónico 210s: preparación 15, inventario 45, controles 30, contrastes 60, confirmación 40, reserva 20; omitir opcionales antes de consumir reserva. PASS CAUSAL solo contraste reversible reproducible de factor único, evidencia parcial si fase/configuración viable sin atribución, FAIL si incumplimiento o ausencia de evidencia útil. H05 alternativo no aísla versión de instalación; no atribuir causalidad específica sin control. Custodia aprobada: artefactos Actions 7 días; manifiestos/hash, JSON, perfiles y ZIP original verificado en registro permanente GitHub, logs según relevancia; revisión de sensibilidad previa a publicación en repo público, no publicar originales sensibles, registrar limitaciones. Recuperar DIAG-002 antes de expiración; custodia efectiva aún pendiente. Preparación local Codex Cloud Solo yo autorizada, sin commit técnico, push, ejecución hospedada, main, despliegue o ampliación de permisos. Preservar históricos y componentes aceptados; proponer lista cerrada de archivos y entregar parche íntegro, hashes, árbol y pruebas para revisión independiente. Activación única posterior exige autorización expresa.


**2026-12-09 · DEC-DIAG-003-01 — Excepciones históricas controladas, aprobadas expresamente por Dirección.** Resuelve STOP previo a modificación de archivos comunicado por Codex en base cffe6afc6fe2499b99bb7d2d5eb388a1c5a600d9. Fuente histórica verificada: web/feedback-poc/macos-sandbox.sh en dicha base. P00 conserva exactamente las reglas históricas, con sustitución controlada de rutas del runtime y perímetro; P01–P05 heredan exclusivamente las dos excepciones históricas: (allow file-read-metadata) sin restricción de ruta y escritura en el literal /dev/null. Se admite potencial acceso a metadatos externos, incluidos los del repositorio, pero se prohíbe su exploración deliberada ajena al diagnóstico y la lectura del contenido del repositorio. Escritura externa prohibida salvo /dev/null. Cargas mínimas confiables previamente revisadas; sin red, ejecución arbitraria, credenciales ni adaptador. No añadir otros permisos fuera de los contrastes ya aprobados. La validación estática acredita conformidad con el perímetro experimental excepcional, no confinamiento operativo. No trasladar automáticamente excepciones al perfil operativo futuro; S01–S13 y acreditación de seguridad siguen pendientes. Esta decisión sustituye exclusivamente las prohibiciones absolutas de metadatos externos y escritura en /dev/null del diseño DIAG-003 aprobado; todos los demás requisitos, matriz, presupuesto, custodia y STOP permanecen vigentes. Autorizada continuación de implementación y validación local Codex Cloud, sin commit técnico, push, ejecución hospedada, main, despliegue ni ampliación adicional de permisos.


**2026-12-09 · PT0-FEEDBACK-DIAG-003 — Correcciones C01–C07 autorizadas por Dirección.** Base cffe6afc6fe2499b99bb7d2d5eb388a1c5a600d9, rama web/pt0-feedback-poc. Candidato inicial reportado: árbol a922b384797885d0fe6e2c63622305507b4aeac6, parche SHA256 3de71d39e35250e8e599640bdba79e6ef9ae4e58e452235e2b5c1cf9964ca4ed, 31419 bytes, 611 líneas, seis archivos nuevos; regresión 26/27 (B12 falla también en base limpia según Codex), instrumento 28/28 reportado. No apto para activación. C01 actualizar exclusivamente PRESERVATION_BASE de 7052a8cd66058cd047e8372d0019e4bd9d70b843 a cffe6afc6fe2499b99bb7d2d5eb388a1c5a600d9 en test_jobs.py, preservar BASE, lógica B12 y rutas protegidas. C02 delimitar atribución al escenario mínimo E02 realmente contrastado, documentar diferencias de carga/cwd/env respecto a A03 y no atribuir automáticamente aborto histórico. C03 cubrir importaciones nativas relevantes del inventario individualmente, con omisiones justificadas. C04 ruta específica de agotamiento temporal, conservar evidencia y dictamen parcial, NOT RUN motivados, reserva 20s; no ocultar errores reales. C05 priorizar E10 retirada/restitución tras identificar contraste válido, antes de E08/E09 secundarios. C06 resolver dependencias por variante, distinguir archivos verificados, evidencia de caché del sistema y UNRESOLVED; no conceder permisos a rutas no verificadas ni omitir dependencias necesarias. C07 ampliar pruebas de coordinación simulada integral: continuación SIGABRT, STOP, presupuesto, omisiones, perfiles, confirmación reversible e inconsistencias, custodia parcial. Mantener DEC-DIAG-003-01, matriz, presupuesto, seguridad, custodia y plantilla inactiva; preservar históricos. Alcance previsto seis archivos nuevos del candidato y modificación puntual test_jobs.py; STOP ante necesidad de ampliar alcance. Entregar parche íntegro acumulado respecto a base, preferentemente fichero o gzip/Base64 completo, SHA256, bytes, líneas, árbol, pruebas y estado local/remoto. Autorización solo implementación y validación local Codex Cloud; sin commit técnico, push, ejecución hospedada, main, despliegue ni ampliación de permisos. Revisión independiente y autorización de activación posteriores.


**2026-12-09 · RA04 — Decisión arquitectónica aprobada por Dirección.** Codex Cloud permanece como ingeniería principal; GitHub Actions Ubuntu 24.04 para los cuatro jobs; Codex CLI (codex exec) con Landlock nativo soportado como primera alternativa candidata para J02, condicionada a acreditación efectiva. Agente en copia aislada autorizada, devuelve diagnóstico y parche; integrador determinista independiente, revalidación existente y aceptación humana. Reutilizar C01–C03 y C05–C08 sujetos a compatibilidad; sustituir C04 si Linux se acredita. DIAG-003 suspendido por revisión arquitectónica, preservar candidato, históricos y evidencias; no activar ni continuar correcciones. Mantener AppArmor sin relajación global, agente sin sudo ni credenciales Git de escritura, protección API, perímetro de archivos y red, pruebas/coordinador protegidos, límites y SHA. Viabilidad inicial V01–V08: versión fijada, Landlock efectivo, AppArmor intacto, ausencia de sudo, escritura confinada, protección de archivos/credenciales, red de comandos restringida, ejecución no interactiva. Un paquete acotado, una ejecución hospedada inicial máximo 10 min, cero API; si falla, evaluar Bubblewrap con perfil AppArmor específico, sin cadena indefinida de diagnósticos. RA05 diseño de PoC mínima autorizado; implementación y ejecución hospedada requieren autorización separada. No main, publicación, credenciales nuevas ni consumo API. Custodia histórica pendiente de completar.
