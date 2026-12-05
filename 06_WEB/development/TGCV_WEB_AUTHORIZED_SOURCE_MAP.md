# TGCV — Mapa de fuentes autorizadas

## 1. Regla de autoridad

GitHub es la fuente de verdad. Identificar vigencia y autoridad antes de utilizar documentos. No tratar todos los Markdown como igualmente vigentes ni usar documentos históricos como especificaciones normativas. Este mapa se completará mediante inventario y verificación de fuentes en F0.

| Clase | Uso autorizado |
| --- | --- |
| Maestros vigentes de 06_WEB | Master Brief, Information Architecture, Content Blueprint, Home Experience y Home Copy: diseño, arquitectura y contenidos web |
| Archivo histórico 04-12-2026 | Recuperación y selección de información para propuestas editoriales; no traslado automático ni autoridad normativa |
| Fuentes científicas | Core, matriz de evidencias, expedientes originales, resultados y artefactos verificados; interpretación bajo control de dirección |
| Activos de software | Home Astro, componentes, estilos, configuración Starlight, prototipo Full Chain y activos de interacción disponibles: reutilización previa auditoría funcional, dependencias y licencias |
| Fuentes editoriales | Libro Transformational Value y guías: preservar capítulos aprobados y verificar fuentes vigentes antes de integrar |

## 2. Aplicación por subproyecto

SP1: maestros web, Home y archivo histórico. SP2: fuentes de fundamentos, investigación, libro, guías y legal, con referencia principal por concepto. SP3: matriz → expediente original → resultados y artefactos verificados. SP4: experimento sintético de referencia, motor Full Chain y marco VALUE; auditar disponibilidad y alcance de cada activo. No presuponer implementaciones verificadas.

Las rutas, versiones, commits y autoridad específica se completarán en PT0.2 y PT0.3. No autorizar cambios fuera del alcance de cada paquete.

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

Para SP2, preservar capítulos ES/EN y evaluar PoC Starlight de la rama de aprendizaje para reutilización en web/. Para guía del demostrador usar prototypes/collective_toy/GUIA_DE_USO.md como punto de partida, no como contrato de interfaz final. Guía pública de contribución y licencias definitivas pendientes de identificación. La autoridad de documentos concretos de carpetas científicas se resolverá en PT0.3.
