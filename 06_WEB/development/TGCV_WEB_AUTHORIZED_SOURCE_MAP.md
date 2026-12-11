# TGCV — Mapa de fuentes autorizadas

## Índice

- [1. Regla de autoridad](#1-regla-de-autoridad)
- [2. Aplicación por subproyecto](#2-aplicación-por-subproyecto)
- [3. Fuentes web identificadas en la línea base ff23f832e](#3-fuentes-web-identificadas-en-la-línea-base-ff23f832e)
- [4. Autoridad transversal por dominio](#4-autoridad-transversal-por-dominio)
- [5. Arquitectura de almacenamiento y autoridad](#5-arquitectura-de-almacenamiento-y-autoridad)
- [6. Fuentes por subproyecto](#6-fuentes-por-subproyecto)
- [7. Restricciones de acceso y uso](#7-restricciones-de-acceso-y-uso)
- [8. Inventario auxiliar de fuentes locales por ámbito](#8-inventario-auxiliar-de-fuentes-locales-por-ámbito)
- [9. Verificación de documentos de control](#9-verificación-de-documentos-de-control)

Determinar la autoridad, disponibilidad y restricciones de las fuentes utilizadas por cada paquete.

![Mapa de autoridad de fuentes](figures/mapa-autoridad-fuentes.svg)

Cada subproyecto utiliza las fuentes de su ámbito. Los documentos normativos establecen qué debe hacerse; el código y los resultados muestran qué existe o qué se ha comprobado. Los registros de evidencia permiten verificarlo, pero no autorizan nuevas actuaciones.

## 1. Regla de autoridad

Para pruebas auxiliares de navegador en Actions, distinguir la referencia Git del workflow de la referencia candidata autorizada. El Plan Maestro capítulos 9 y 11 define el contrato de ejecución y custodia; Technical Baseline, Work Packages y Development Progress fijan requisitos y estado vigente. Los informes Actions son evidencia de ejecución, no autoridad normativa ni autorización de nuevas ejecuciones. Recuperar únicamente artefactos autorizados y verificar Run ID, SHA, alcance de pruebas y procedencia. Los controles técnicos se generan en Codex Cloud o GitHub Actions según la modalidad autorizada. En realimentación automática, distinguir los resultados J01–J04 y verificar su procedencia e integridad conforme a Codex Workflow y Acceptance Criteria A.2.

GitHub es la fuente de verdad. Identificar vigencia y autoridad antes de utilizar documentos. No tratar todos los Markdown como igualmente vigentes ni usar documentos históricos como especificaciones normativas. El mapa recoge el inventario y la verificación parcial realizados en F0; la verificación individual completa permanece pendiente.

| Clase | Uso autorizado |
| --- | --- |
| Maestros vigentes de 06_WEB | Master Brief, Information Architecture, Content Blueprint, Home Experience y Home Copy: diseño, arquitectura y contenidos web |
| Archivo histórico 04-12-2026 | Recuperación y selección de información para propuestas editoriales; no traslado automático ni autoridad normativa |
| Fuentes científicas | Core, matriz de evidencias, expedientes originales, resultados y artefactos verificados; interpretación bajo control de dirección |
| Activos de software | Home Astro, componentes, estilos, configuración Starlight, prototipo Full Chain y activos de interacción disponibles: reutilización previa auditoría funcional, dependencias y licencias |
| Fuentes editoriales | Libro Transformational Value y guías: preservar capítulos aprobados y verificar fuentes vigentes antes de integrar |

### 1.1 Aplicación al modelo operativo

<a id="aplicación-al-modelo-operativo"></a>

El entorno local se utiliza exclusivamente como respaldo o recurso auxiliar cuando sea estrictamente necesario, con autorización expresa, alcance mínimo y registro del resultado en GitHub. No es requisito ordinario de ejecución ni de aceptación.



El modelo operativo de TGCV Web es híbrido Cloud-first con realimentación humana (DEC-PT0-CLOUD-004). El paquete autorizado es la unidad de trabajo. PT0 comprende la preparación y acreditación del entorno; el diagnóstico inicial y el desarrollo F1 requieren cierre PT0 y autorización expresa. No se amplía EXEC-004 ni se autoriza publicación o escritura técnica por esta definición.

En los pasos 1–3 del paquete autorizado, identificar fuentes, fijar referencias y comprobar acceso efectivo; en los pasos 5–7 conservar evidencias y verificar su recuperación. GitHub es autoridad para fuentes versionadas; recuperar referencias concretas sin cambiar rama activa ni fusionar ramas completas. SP1: base web disponible; validación auxiliar de los tres navegadores acreditada, sin que ello implique aceptación del producto. SP2: libro y PoC localizados en Git, verificar recursos y aprobación editorial. SP3: expedientes Git y artefactos/datasets externos, disponibilidad parcial. SP4: código Git y distribuciones históricas, disponibilidad parcial. Las rutas locales inventariadas son referencias auxiliares, no accesos cloud ni permisos. Seleccionar activos por paquete, verificar procedencia, SHA256, licencia, confidencialidad y destino; preservar originales en lectura, transferir solo copias autorizadas, registrar referencia y verificar recuperación. No importar masivamente ni inventar disponibilidad.

## 2. Aplicación por subproyecto

SP1: maestros web, Home y archivo histórico. SP2: fuentes de fundamentos, investigación, libro, guías y legal, con referencia principal por concepto. SP3: matriz → expediente original → resultados y artefactos verificados. SP4: experimento sintético de referencia, motor Full Chain, marco VALUE y especificaciones didácticas de Learning. Auditar activos existentes; Value Explorer no tiene código implementado. No presuponer implementaciones verificadas.

Las referencias recuperadas de PT0.2 y PT0.3 figuran en los apartados siguientes; no equivalen a verificación individual completa. No autorizar cambios fuera del alcance de cada paquete.

## 3. Fuentes web identificadas en la línea base ff23f832e

Maestros vigentes:
- 06_WEB/TGCV_WEB_MASTER_BRIEF_v0.1.md
- 06_WEB/TGCV_WEB_INFORMATION_ARCHITECTURE_v0.1.md
- 06_WEB/TGCV_WEB_CONTENT_BLUEPRINT_v0.1.md
- 06_WEB/TGCV_WEB_HOME_EXPERIENCE_v0.1.md
- 06_WEB/TGCV_WEB_HOME_COPY_v0.1.md

Archivos históricos:
- 06_WEB/archive/2026-12-02_pre-five-menu-architecture/ — documentación anterior a la arquitectura de cinco opciones.
- 06_WEB/archive/2026-12-04/ — documentación trasladada en la reconciliación del 4 de diciembre, fuente para nuevas propuestas de páginas estáticas.

Ambas carpetas son históricas, no normativas. El inventario de archivos trasladados se mantiene en [Source Inventory](TGCV_WEB_SOURCE_INVENTORY.md).

## 4. Autoridad transversal por dominio

| Dominio | Rama de referencia auditada | Commit |
|---|---|---|
| Arquitectura, diseño, contenidos web y Astro | strategy/tgcv-web-master | ff23f832e |
| Libro, glosario, diagramas y PoC Starlight | strategy/transformational-value-learning | fc7e6afbe |
| Código experimental y activos científicos | research/c10-s-accessibility-value-prototype | b0919caed |
| Documentación científica consolidada y evidencias | main | eb17f4049 |

Usar rama + commit + ruta + estado de vigencia. Acceder mediante referencias Git sin cambiar rama activa ni fusionar ramas completas. Para matriz científica, consultar en main 00_GOVERNANCE/EVIDENCE_TO_CLAIM_MATRIX_CURRENT_POINTER.md y EVIDENCE_TO_CLAIM_MATRIX_CURRENT.md, siguiendo EVIDENCE_MATRIX_UPDATE_PROCEDURE_GL-07.md. Discrepancia auditada: main v1.51 (04-12-2026), web v1.47 (08-10-2026); v1.51 incorpora evidencia causal sintética acotada y reconciliaciones posteriores. main es fuente de lectura científica, no rama de desarrollo. No reabrir C10-S ni modificar conclusiones. Consultar inventario para rutas de expedientes y documentos de cierre.

Para SP2, preservar capítulos ES/EN y evaluar PoC Starlight de la rama de aprendizaje para reutilización en web/. Para guía del demostrador usar prototypes/collective_toy/GUIA_DE_USO.md como punto de partida, no como contrato de interfaz final. Guía pública de contribución y licencias definitivas pendientes de identificación. La verificación individual de autoridad y vigencia de los documentos concretos de carpetas científicas sigue pendiente en PT0.3.

## 5. Arquitectura de almacenamiento y autoridad

GitHub: Core, gobernanza, manuscritos, matriz, código, protocolos y artefactos versionados. Almacenamiento local: datos experimentales, resultados originales, registros de ejecución, artefactos históricos y paquetes de reproducción. GitHub Actions: artefactos temporales de ejecución sujetos a retención y preservación. TGCV-Evidence: repositorio privado para custodia permanente autorizada de evidencias restringidas; consultar su política de custodia y Evidence Artifact Register. TGCV es público: no trasladar material restringido a él. Registro común: identidad, ubicación, procedencia, integridad y autorización. Codex Cloud accede a fuentes remotas autorizadas; Codex CLI local es recurso auxiliar excepcional; Starlight presenta expedientes y Astro experiencias interactivas. Los artefactos locales tienen igual valor probatorio si se acredita procedencia, identidad e integridad.

| Nivel | Fuente | Autoridad |
|---|---|---|
| A1 | Core científico canónico | Definiciones y fundamentos |
| A2 | Gobernanza y decisiones aprobadas | Estado científico y restricciones |
| A3 | Matriz de evidencias vigente | Afirmaciones y alcance |
| A4 | Protocolos, manuscritos y resultados | Sustento experimental |
| A5 | Maestros web vigentes | Diseño y comunicación pública |
| A6 | Libro y recursos didácticos aprobados | Contenido educativo |
| A7 | Código, prototipos y pruebas | Comportamiento tecnológico |
| A8 | Documentación histórica | Referencia complementaria |

Autoridad limitada al dominio de cada fuente; el Core no determina diseño visual.

**DEC-CLOUD-EXCHANGE-002.** TGCV-Exchange es el canal privado auxiliar de intercambio temporal bidireccional Codex Cloud–ChatGPT, acreditado para texto inocuo en T04; preferir entrega nativa cuando se acredite. TGCV-Evidence se reserva exclusivamente a custodia permanente autorizada; TGCV conserva autoridad canónica. La ficha delimita archivos, dirección, destino y límites; no concede acceso general ni ejecución. Confirmar privacidad, acceso mínimo y Actions deshabilitado (confirmación administrativa si API indisponible); detener ante falta de confirmación o integridad. Usar rutas únicas, registrar origen, tamaño, SHA-256, manifiesto cuando proceda y commit; recuperar por commit y verificar bytes y rutas seguras. Sin secretos, sobrescritura, publicación, ejecución no autorizada ni ampliación de permisos. Clasificar al cierre: temporal, canónico o evidencia permanente; no eliminar automáticamente ni asumir borrado del historial Git. No usar Base64 manual como canal ordinario. Políticas: [intercambio](https://github.com/jcarmonabastida-pixel/TGCV-Exchange/blob/f17cae82a5f9a71daf6ea2845d6d2ec8b7f9dda1/EXCHANGE_POLICY.md) y [custodia](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/blob/f1691655055b07c99a6c941e249e01b68cf99fa3/CUSTODY_POLICY.md).

### Publicación y autoridad

La distribución organizativa es una proyección selectiva, no fuente científica normativa. Las fichas ES/EN remiten a originales identificados por revisión y ruta; los enlaces de producción se resuelven a destinos públicos autorizados, sin dependencia obligatoria de la cuenta personal. Consultar [Plan Maestro §2.1](TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md#21-arquitectura-de-publicación-organizativa-y-selectiva).

## 6. Fuentes por subproyecto

### SP1 — strategy/tgcv-web-master, ff23f832e

| Fuente | Tratamiento |
|---|---|
| 06_WEB/TGCV_WEB_MASTER_BRIEF_v0.1.md | Normativo |
| 06_WEB/TGCV_WEB_INFORMATION_ARCHITECTURE_v0.1.md | Normativo |
| 06_WEB/TGCV_WEB_CONTENT_BLUEPRINT_v0.1.md | Normativo |
| 06_WEB/TGCV_WEB_HOME_EXPERIENCE_v0.1.md | Normativo |
| 06_WEB/TGCV_WEB_HOME_COPY_v0.1.md | Base editorial bilingüe; reconciliar con decisiones vigentes de Home Experience |
| web/src/ | Implementación de referencia |
| 06_WEB/archive/2026-12-04/ | Recuperación editorial selectiva |
| Archivos históricos anteriores | Consulta complementaria |

Preservar Home ES aprobada como referencia visual y funcional y actualizar maestros cuando se aprueben decisiones de diseño o contenido. Home EN dispone de base editorial; implementación y aceptación pendientes de PT1.1.1–PT1.1.3 conforme a DEC-SP1-BILINGUAL-001. No equiparar disponibilidad de textos con aprobación de publicación.

### SP2

| Fuente | Rama autorizada |
|---|---|
| Core científico | main |
| Activos científicos 05_ASSETS/ | main |
| Literatura y referencias externas | main |
| Libro Transformational Value | strategy/transformational-value-learning |
| Glosario y recursos didácticos | strategy/transformational-value-learning |
| PoC Starlight | strategy/transformational-value-learning |
| Guía Full Chain | main, referencia inicial |
| Gobernanza y citación | main |

Preservar capítulos aprobados; adaptación principalmente técnica y de presentación.

### Autoridad editorial de SP2

- Una única fuente editorial canónica para cada capítulo.
- Un único proyecto Astro para toda la web.
- Integración de contenidos reproducible y versionada.
- Preservación íntegra del contenido editorial aprobado.
- Evolución independiente del libro y de la web.
- Sincronización de capítulos, traducciones, figuras, glosarios y referencias.
- Separación entre integración técnica y autorización de publicación.

La rama strategy/transformational-value-learning conserva autoridad editorial exclusiva sobre capítulos y recursos asociados. La rama web contiene representaciones derivadas; registrar referencia Git explícita, versión, procedencia y aprobación. Corregir errores editoriales en origen y volver a sincronizar. No importar borradores ni fusionar ramas completas. La PoC es referencia técnica, no fuente editorial alternativa.

### SP3

| Activo | Fuente autorizada |
|---|---|
| Matriz | main, v1.51 en auditoría |
| Decisiones científicas | main |
| Manuscritos y protocolos | GitHub, versión aprobada |
| Código experimental | Rama y commit correspondientes |
| Datos originales | GitHub o local |
| Resultados | GitHub o local |
| Artefactos de ejecución | Local, GitHub o Actions |
| Manifiestos y hashes | Registros de procedencia |
| Fichas públicas anteriores | Archivo web, previa reconciliación |

La matriz es punto de entrada, no la mera existencia de carpetas. Aplicar registro de artefactos. Conforme a DEC-SP3-ARTIFACT-PUBLICATION-001, distinguir ubicación original y destino público: reutilizar enlaces públicos verificados y versionados de GitHub o repositorios científicos; para originales exclusivamente locales, publicar solo copias seleccionadas, verificadas y expresamente autorizadas en GitHub o repositorio científico adecuado. Preferir este último para datasets voluminosos. Si el material es restringido, explicar limitación y presentar únicamente resultados autorizados. No exponer rutas locales ni conceder permisos adicionales; toda subida pública requiere autorización previa.

### SP4

| Activo | Fuente | Tratamiento |
|---|---|---|
| Playground | Rama investigación y cierre científico main | Adaptación divulgativa |
| Full Chain Python | prototypes/collective_toy/ | Referencia funcional |
| Full Chain web | prototypes/collective_toy/web/ | Auditoría y migración |
| Pruebas y fixtures | prototypes/collective_toy/ | Equivalencia |
| Value Explorer | Marco VALUE; inexistencia de código confirmada por Dirección | Recuperar especificaciones, no auditar implementación |
| Marco VALUE | 05_ASSETS/Business_Translation/ | Referencia metodológica |
| Exploradores conceptuales Learning | [TV_INTERACTIVE_RESOURCES_SPECIFICATION.md](https://github.com/jcarmonabastida-pixel/TGCV/blob/f6d7638d675eed11900fb6b4a56f28d9c254bcda/05_ASSETS/TRANSFORMATIONAL_VALUE/learning-resources/interactive/TV_INTERACTIVE_RESOURCES_SPECIFICATION.md), strategy/transformational-value-learning, 05_ASSETS/TRANSFORMATIONAL_VALUE/learning-resources/interactive/; objetivos editoriales | SP2 autoridad editorial; SP4 implementación técnica. Catálogo concreto pendiente de recuperar y verificar |
| Identidad visual | Maestros web | Aplicación transversal |

### Arquitectura vigente SP4

El demostrador TGCV será único e integrado desde el diseño. Full Chain proporciona el motor del sistema modelado, espacio de transformaciones accesibles, exploración y selección de trayectorias y restantes operaciones TGCV. VALUE estructura el recorrido por sus fases y habilita interacciones de contexto, propósito, criterios de valor, evaluación de alternativas y decisiones. Value Explorer no es un segundo motor ni aplicación. El caso clínico queda excluido como fuente de requisitos. Diseñar conjuntamente interfaz, flujo, estado compartido y trazabilidad antes de desarrollar nuevas interacciones. La correspondencia exacta de fases VALUE y operaciones TGCV y el reparto de cálculos requieren diseño funcional posterior basado en fuentes canónicas. Preservar Python y verificar equivalencia antes de evolución. Playground introductorio diferenciado. La tercera línea de SP4 comprende los exploradores conceptuales de Learning, vinculados a capítulos y objetivos didácticos. No inventar recursos ni dar por aprobados los cuatro paquetes provisionales SP4-LR.1–LR.4.

## 7. Restricciones de acceso y uso

- Acceso de solo lectura a los datos experimentales originales.
- No modificar, eliminar ni reorganizar artefactos históricos.
- No incorporar masivamente datos locales al repositorio Git.
- No ejecutar nuevamente experimentos sin autorización.
- No inventar resultados, hashes, referencias ni enlaces de descarga.
- No publicar datos o artefactos sin verificar sus permisos.
- Registrar las discrepancias entre manuscritos y resultados materiales.
- Mantener separados los activos científicos y los activos divulgativos.

## 8. Inventario auxiliar de fuentes locales por ámbito

Estas ubicaciones no son fuentes accesibles automáticamente desde Cloud. Solo recuperar copias seleccionadas cuando no exista fuente remota adecuada y previa autorización.

El ámbito documental autorizado no concede permisos técnicos efectivos. Las fuentes externas al clon web permanecen excluidas de los perfiles iniciales hasta autorización selectiva y nueva validación de aislamiento.

| Ubicación relativa al perfil local | Destino | Régimen de acceso previsto |
|---|---|---|
| TGCV-web/ | Respaldo auxiliar del proyecto web | Uso excepcional autorizado |
| Downloads/ | SP3 y SP4; datasets, artefactos, distribuciones | Búsqueda selectiva, solo lectura |
| TGCV/ | SP2, SP3 y SP4; repositorio histórico e investigación | Solo lectura |
| RUST/dataset/ | SP3; datasets Rust | Solo lectura |
| SWIM/ | SP3; simulación y código fuente | Solo lectura |
| TGCV-CANVAS-EVAL/ | SP3 y SP4; evaluación candidata | Solo lectura |
| TGCV-FullChain-demo-20261019/ | SP4; copia histórica Full Chain | Solo lectura |
| TGCV-learning-preview-20261201/ | SP2; publicación didáctica | Solo lectura |
| stratus-tgcv-trial/ | SP1 y PT0.5; prueba tecnológica Astro | Consulta opcional, solo lectura |

Resto del perfil personal fuera de alcance. Las rutas absolutas se mantienen en configuración local no versionada. La política no concede permisos efectivos. Consultar Local Sources Configuration Guide. Identificación de ubicaciones cerrada; verificación individual de fuentes canónicas pendiente. Stratus contiene estructura Astro completa, pruebas, herramientas de validación, configuración editorial y documentación. Puede servir como referencia técnica opcional para PT0.5, especialmente Vitest, ESLint y controles de calidad. No sustituir el Astro existente, no incorporar automáticamente dependencias ni sistema de diseño y no confundir sus LICENSE y CONTRIBUTING.md con las licencias y normas TGCV. No es fuente normativa.

## 9. Verificación de documentos de control

<a id="verificación-de-documentos-de-control"></a>

Las versiones siguientes corresponden a referencias históricas inspeccionadas; comprobar vigencia y autoridad antes de su uso, sin sustituir el puntero científico canónico por una versión histórica fija.

| Documento | Versión comprobada | Estado |
|---|---|---|
| Web Master Brief | 5.24 — 04/12/2026 | Maestro estratégico vigente en referencia inspeccionada |
| Evidence-to-Claim Matrix | 1.51 — 04/12/2026 | Puntero de control vigente |
| Transformational Value Learning Master Architecture | 2.0 — 01/12/2026 | Arquitectura estratégica de trabajo |
| Full Chain Demonstrator Contract | 001 | Contrato funcional de desarrollo |
| VALUE Fictional Case Clinic | 1.1 | Caso ficticio consolidado, antecedente histórico excluido de requisitos por DEC-SP4-INTEGRATED-001 |

Master Brief contiene material histórico y decisiones editoriales aprobadas: priorizar secciones de decisiones vigentes. Matriz v1.51 incorpora evidencia causal sintética acotada; no reabrir experimento. Preservar distinción TGCV, Transformational Value, Learning, VALUE y ValueLabOS establecida por arquitectura del libro. Full Chain es aproximación operativa sintética, no implementación validada de función científica canónica; separar accesibilidad, alcanzabilidad, trayectorias, ejecución, resultados y valoración. El caso clínico no es fuente de requisitos; utilizar marco VALUE canónico.

Referencias históricas verificadas: web ff23f832e, ciencia y gobernanza main eb17f4049, aprendizaje fc7e6afbe, investigación b0919caed. La lectura directa de ramas con barras devolvió error del conector en la auditoría original; se utilizaron commits identificados. Antes de PT0.7 comprobar nuevamente cabeceras y documentos pendientes. En CD1.5, 2026-12-06, se recuperaron las cabeceras vigentes de Master Brief 5.25 (rama CD1, blob 452a61564e2f42798542f62688afe5c2f0019448), Learning Master Architecture 2.1 (rama editorial, blob 342fb2cd38909156c64bd50fb69de080e447c169), puntero main (blob 116f889c3f10ad603a3e54350af3ac826d421b61), matriz CURRENT v1.51 (blob a81b1486378f55b83731665808d87ea9aef7b465) y GL-07 (blob b64e783be2e7df9ba2e62b253682b5a649b988f9). Coinciden puntero y versión declarada; no se acredita comparación íntegra con artefacto versionado ni revisión científica nueva. Las demás referencias históricas conservan su estado; verificar individualmente antes de uso. No confundir localización con vigencia. PT0.3 permanece en verificación parcial (7/8).

La habilitación de fuentes externas se realiza selectivamente, en lectura, mediante la configuración local autorizada de perfiles y nueva comprobación de aislamiento. La consolidación supervisada no constituye un tercer perfil permanente. Consultar Technical Baseline capítulos 3 y 7 y anexo A y Local Sources Configuration Guide. Los artefactos locales pueden sustentar evidencia en igualdad de condiciones con los de GitHub si se acredita identidad, procedencia e integridad; su publicación requiere autorización independiente. No repetir experimentos ni calcular indiscriminadamente hashes durante F0; verificación individual en SP3.


## Anexo A. Custodia y comprobación de fuentes

| Fuente | Régimen |
|---|---|
| TGCV | Autoridad versionada por dominio; repositorio público |
| TGCV-Evidence | [Política de custodia](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/blob/f1691655055b07c99a6c941e249e01b68cf99fa3/CUSTODY_POLICY.md); acceso restringido, custodia autorizada |
| Actions | Evidencia temporal; identificar workflow, candidato, run, intento, productor y artefacto |
| Fuentes locales | Acceso selectivo de solo lectura, excepcional y autorizado |

Registrar rama, SHA, ruta, autoridad, aprobación, acceso efectivo y, cuando proceda, digest y licencia. No confundir localización, vigencia, integridad y permiso de publicación. La etapa A LINUX-002 tiene custodia permanente acreditada; DIAG-003 permanece suspendido con custodia pendiente. H.4 cerrado APTO; B y C pendientes. Consultar Plan Maestro capítulo 11 y Evidence Artifact Register. La verificación individual PT0.3 sigue pendiente (7/8 en el registro histórico); esta revisión documental no la cierra.

[Versión histórica íntegra](archive/2026-12-09/development/TGCV_WEB_AUTHORIZED_SOURCE_MAP.md). Candidato pendiente de auditoría exhaustiva y aceptación integral.


## Actualización de la base editorial de Learning — 2026-12-11

Base editorial vigente (2026-12-11): Parte I completa de TRANSFORMATIONAL VALUE, capítulos 1–6 ES/EN, síntesis y reflexión (12 preguntas), 89 parejas de ilustraciones y 43 conceptos bilingües del glosario, con cierre editorial interno aprobado. Fuente canónica: strategy/transformational-value-learning, commit b3ee04d82a155049cd319d3228cb78df942509c7, 05_ASSETS/TRANSFORMATIONAL_VALUE/metadata/reviews/TV_PART_I_INTEGRATED_EDITORIAL_REVIEW_v0.1.md. PT2.4 y SP2-IE.1–IE.5 deben contemplar esta base completa, con verificación individual de fuentes y fidelidad; no implica integración web realizada, aprobación de exploradores, publicación ni ampliación de paquetes. Las 17 obligaciones de transferencia a Parte II permanecen abiertas. La PoC histórica de cuatro capítulos sigue siendo referencia técnica, no límite editorial.
