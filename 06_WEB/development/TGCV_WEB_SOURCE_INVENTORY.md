# TGCV — Inventario de fuentes y activos

## Índice

- [1. Base web auditada](#1-base-web-auditada)
- [2. Archivo histórico](#2-archivo-histórico)
- [3. Proyecto Astro](#3-proyecto-astro)
- [4. Referencias de la auditoría transversal PT0.2](#4-referencias-de-la-auditoría-transversal-pt02)
- [5. SP1 — Componentes reutilizables](#5-sp1--componentes-reutilizables)
- [6. SP2 — Contenidos detallados](#6-sp2--contenidos-detallados)
- [7. SP3 — Evidencias científicas](#7-sp3--evidencias-científicas)
- [8. SP4 — Experiencias interactivas](#8-sp4--experiencias-interactivas)
- [9. Gobernanza, contribución y licencias](#9-gobernanza-contribución-y-licencias)
- [10. Reutilización prevista](#10-reutilización-prevista)
- [11. Inventario auxiliar de ubicaciones locales](#11-inventario-auxiliar-de-ubicaciones-locales)
- [12. Inventario de infraestructura y custodia](#12-inventario-de-infraestructura-y-custodia)

Identificar los activos existentes, sus referencias y posibilidades de reutilización, sin confundir inventario con autorización. Consultar [Authorized Source Map](TGCV_WEB_AUTHORIZED_SOURCE_MAP.md) para determinar autoridad y permisos.

## Visión de conjunto

![Visión de conjunto de los activos del proyecto](figures/vision-activos-proyecto.svg)

| Subproyecto | Activos de partida | Trabajo pendiente |
|---|---|---|
| SP1 | Home Astro, componentes y maestros web | Home EN y páginas restantes |
| SP2 | Libro, glosario y PoC Starlight | Integración editorial reproducible |
| SP3 | Matriz, expedientes y resultados | Selección y comprobación individual de artefactos |
| SP4 | Playground, Full Chain, especificaciones VALUE y Learning | Diseño integrado, migración y exploradores |

Las referencias de auditoría de este inventario son históricas salvo indicación expresa. Localizado no significa aprobado, íntegro ni funcional.

## 1. Base web auditada

Repositorio jcarmonabastida-pixel/TGCV, rama strategy/tgcv-web-master, commit ff23f832e. Cinco maestros vigentes:
- 06_WEB/TGCV_WEB_MASTER_BRIEF_v0.1.md
- 06_WEB/TGCV_WEB_INFORMATION_ARCHITECTURE_v0.1.md
- 06_WEB/TGCV_WEB_CONTENT_BLUEPRINT_v0.1.md
- 06_WEB/TGCV_WEB_HOME_EXPERIENCE_v0.1.md
- 06_WEB/TGCV_WEB_HOME_COPY_v0.1.md

### 1.1 Aplicación al modelo operativo

Inventario histórico de infraestructura CI (2026-12-07; sustituida por DEC-PT0-CLOUD-003): rama `web/pt0-validation`, referencia `1af6d9bb395d9931e5315640b3a0b2ff119969db`; `.github/workflows/tgcv-web-validation.yml`, `.github/validation/validate-request.mjs`, `.github/validation/browser-preflight.mjs` y `.github/validation/collect-evidence.mjs`. Candidato inicial no acreditado; rama preservada como antecedente, sin integrar ni ejecutar CI-004. El workflow manual de navegadores tgcv-web-browser-validation.yml está acreditado para e2e, a11y y full; consultar Technical Baseline y Work Packages anexo A.1. El circuito auxiliar de realimentación J01–J04 tiene aislamiento Linux acreditado; H.4 cerrado APTO; B y C pendientes. Consultar Development Progress. No confundir existencia de código con autorización de ejecución.

<a id="aplicación-al-modelo-operativo"></a>

El entorno local se utiliza exclusivamente como respaldo o recurso auxiliar cuando sea estrictamente necesario, con autorización expresa, alcance mínimo y registro del resultado en GitHub. No es requisito ordinario de ejecución ni de aceptación.



El modelo operativo de TGCV Web es híbrido Cloud-first con realimentación humana (DEC-PT0-CLOUD-004). El paquete autorizado es la unidad de trabajo. PT0 comprende preparación y acreditación del entorno; diagnóstico inicial y desarrollo F1 requieren cierre PT0 y autorización expresa. No se amplía EXEC-004 ni se autoriza publicación o escritura técnica.

En los pasos 1–3 del paquete autorizado, identificar fuentes, fijar referencias y comprobar acceso efectivo; en los pasos 5–7 conservar evidencias y verificar su recuperación. GitHub es autoridad para fuentes versionadas; recuperar referencias concretas sin cambiar rama activa ni fusionar ramas completas. SP1: base web disponible y validación de tres navegadores acreditada; aceptación del producto pendiente. SP2: libro y PoC localizados en Git, verificar recursos y aprobación editorial. SP3: expedientes Git y artefactos/datasets externos, disponibilidad parcial. SP4: código Git y distribuciones históricas, disponibilidad parcial. Las rutas locales inventariadas son referencias auxiliares, no accesos cloud ni permisos. Seleccionar activos por paquete, verificar procedencia, SHA256, licencia, confidencialidad y destino; preservar originales en lectura, transferir solo copias autorizadas, registrar referencia y verificar recuperación. No importar masivamente ni inventar disponibilidad.

No se declara inventario material exhaustivo ni disponibilidad remota verificada de los activos externos.

## 2. Archivo histórico

06_WEB/archive/2026-12-02_pre-five-menu-architecture/README.md identifica la documentación anterior a la arquitectura de cinco opciones. El archivo 06_WEB/archive/2026-12-04/ contiene README.md y los siguientes documentos identificados en el fast-forward de reconciliación:
- 06_WEB/archive/2026-12-04/TGCV_WEB_ABOUT_COPY_v0.1.md
- 06_WEB/archive/2026-12-04/TGCV_WEB_ABOUT_EXPERIENCE_v0.1.md
- 06_WEB/archive/2026-12-04/TGCV_WEB_EVIDENCE_ACCESSIBILITY_TRAJECTORY_v0.1.md
- 06_WEB/archive/2026-12-04/TGCV_WEB_EVIDENCE_ACCESSIBILITY_VALUE_v0.1.md
- 06_WEB/archive/2026-12-04/TGCV_WEB_EVIDENCE_METHODS_CROSS_DOMAIN_v0.1.md
- 06_WEB/archive/2026-12-04/TGCV_WEB_EVIDENCE_PORTFOLIO_v0.1.md
- 06_WEB/archive/2026-12-04/TGCV_WEB_EVIDENCE_REACH_DISTINCTION_v0.1.md
- 06_WEB/archive/2026-12-04/TGCV_WEB_EVIDENCE_SOFTWARE_ECOSYSTEM_v0.1.md
- 06_WEB/archive/2026-12-04/TGCV_WEB_EXPLORE_COPY_v0.1.md
- 06_WEB/archive/2026-12-04/TGCV_WEB_EXPLORE_EXPERIENCE_v0.1.md
- 06_WEB/archive/2026-12-04/TGCV_WEB_INTEGRATED_EDITORIAL_REVIEW_v0.1.md
- 06_WEB/archive/2026-12-04/TGCV_WEB_LABS_APPLICATIONS_COPY_v0.1.md
- 06_WEB/archive/2026-12-04/TGCV_WEB_LABS_APPLICATIONS_EXPERIENCE_v0.1.md
- 06_WEB/archive/2026-12-04/TGCV_WEB_LEARNING_EXPERIENCE_v0.1.md
- 06_WEB/archive/2026-12-04/TGCV_WEB_LEARNING_PUBLISHING_CONTRACT_v0.1.md
- 06_WEB/archive/2026-12-04/TGCV_WEB_RESEARCH_COPY_v0.1.md
- 06_WEB/archive/2026-12-04/TGCV_WEB_RESEARCH_EXPERIENCE_v0.1.md
- 06_WEB/archive/2026-12-04/TGCV_WEB_SYSTEMS_ENGINEERING_COPY_v0.1.md
- 06_WEB/archive/2026-12-04/TGCV_WEB_SYSTEMS_ENGINEERING_COPY_v0.2.md
- 06_WEB/archive/2026-12-04/TGCV_WEB_SYSTEMS_ENGINEERING_EXPERIENCE_v0.1.md
- 06_WEB/archive/2026-12-04/TGCV_WEB_SYSTEMS_ENGINEERING_EXPERIENCE_v0.2.md
- 06_WEB/archive/2026-12-04/TGCV_WEB_TRANSFORMATIONAL_INTELLIGENCE_COPY_v0.1.md
- 06_WEB/archive/2026-12-04/TGCV_WEB_TRANSFORMATIONAL_INTELLIGENCE_EXPERIENCE_v0.1.md
- 06_WEB/archive/2026-12-04/TGCV_WEB_VALUE_CONSTRUCTION_COPY_v0.1.md
- 06_WEB/archive/2026-12-04/TGCV_WEB_VALUE_CONSTRUCTION_EXPERIENCE_v0.1.md

No utilizar como especificación normativa. La lista corresponde a los archivos identificados en la sincronización, no acredita todavía un inventario exhaustivo de todas las fuentes del repositorio.

## 3. Proyecto Astro

```
web/
  AGENTS.md
  README.md
  astro.config.mjs
  package.json
  package-lock.json
  tsconfig.json
  public/
  src/
    components/
      home/
      layout/
    pages/
    styles/
    content.config.ts
```

Starlight integrado con configuración inicial mínima. AGENTS.md raíz estaba ausente en la base histórica auditada; ambos AGENTS existen en el candidato documental actual. El inventario transversal se desarrolla en los apartados siguientes.

## 4. Referencias de la auditoría transversal PT0.2

| Rama | Commit auditado | Entradas del árbol Git | Dominio |
|---|---|---:|---|
| strategy/tgcv-web-master | ff23f832e | 3382 | Arquitectura, diseño, contenidos web y Astro |
| strategy/transformational-value-learning | fc7e6afbe | 3470 | Libro, glosario, diagramas y PoC Starlight |
| research/c10-s-accessibility-value-prototype | b0919caed | 3815 | Código experimental y activos científicos |
| main | eb17f4049 | 3359 | Documentación científica consolidada y evidencias |

Los cuatro árboles originales se recuperaron sin truncamiento (PDF, p. 17). Los recuentos incluyen archivos, directorios y elementos compartidos entre ramas. Son referencias históricas de la auditoría, no cabezas remotas actuales. Acceder a otras ramas mediante referencias Git, sin cambiar rama activa ni fusionarlas completas.

## 5. SP1 — Componentes reutilizables

| Ruta | Función |
|---|---|
| 06_WEB/TGCV_WEB_MASTER_BRIEF_v0.1.md | Propósito, alcance y dirección general |
| 06_WEB/TGCV_WEB_INFORMATION_ARCHITECTURE_v0.1.md | Navegación, estructura y relaciones entre páginas |
| 06_WEB/TGCV_WEB_CONTENT_BLUEPRINT_v0.1.md | Arquitectura editorial y contenidos |
| 06_WEB/TGCV_WEB_HOME_EXPERIENCE_v0.1.md | Diseño, composición y experiencia |
| 06_WEB/TGCV_WEB_HOME_COPY_v0.1.md | Base editorial bilingüe de Home; reconciliar con decisiones vigentes de Home Experience |

Archivo del 4 de diciembre: fuente editorial complementaria para Explora, Investiga, Aprende, Experimenta y Conecta.

```text
web/src/
  components/layout/
    Container.astro
    Footer.astro
    Header.astro
    Section.astro
    SocialLinks.astro
  components/home/
    Hero.astro
    WhyTGCV.astro
    Concepts.astro
    NewPossibilities.astro
    OpportunityAreas.astro
    DiscoverTGCV.astro
  styles/
    global.css
    tokens.css
  pages/
    index.astro
  content.config.ts
```

Cinco componentes layout, seis Home y dos hojas de estilos. Reutilizar, no reconstruir Home. Home ES implementada y probada históricamente en local; Home EN dispone de base editorial, pero su implementación y aceptación quedan pendientes de PT1.1.1–PT1.1.3 conforme a DEC-SP1-BILINGUAL-001. No equiparar disponibilidad de textos con aceptación bilingüe o autorización de publicación.

## 6. SP2 — Contenidos detallados

### 6.1 Investigación

| Ubicación | Contenido |
|---|---|
| 01_CORE/ | Arquitectura del Core y pruebas |
| 01_SCIENTIFIC_CORE/ | Ontología, modelo formal, metodología y arquitectura de referencia |
| 02_EXTERNAL_SCIENCE/ | Ciencia externa |
| 02_LITERATURE/ | Literatura y fundamentación científica |
| 00_GOVERNANCE/ | Gobernanza, decisiones y estado de evidencias |
| 04_IMPACT_TRANSFER/ | Impacto y transferencia |
| 06_APPLICATIONS/ | Aplicaciones |
| 05_ASSETS/Vision_Paper/ | Visión del programa |
| 05_ASSETS/Research_Prospectus/ | Prospectiva de investigación |
| 05_ASSETS/Research_Notes/ | Notas de investigación |
| 05_ASSETS/Business_Translation/ | Traslación al ámbito aplicado |

Identificar documentos canónicos concretos y versiones autorizadas en PT0.3. Las carpetas contienen históricos, propuestas, resultados intermedios y documentación consolidada; no autorizan uso indiscriminado.

### 6.2 Transformational Value

Rama strategy/transformational-value-learning, fc7e6afbe:

```text
05_ASSETS/TRANSFORMATIONAL_VALUE/
  TRANSFORMATIONAL_VALUE_LEARNING_MASTER_ARCH_v0.1.md
  TRANSFORMATIONAL_VALUE_DETAILED_TOC_v0.1.md
  TRANSFORMATIONAL_VALUE_CONTENT_MODEL_EDITORIAL_WORKFLOW_v0.1.md
  book/                Capítulos ES/EN y referencias
  glossary/            Glosario bilingüe
  assets/              Diagramas e imágenes
  learning-resources/  Recursos complementarios
  PoC/                 Prueba de concepto de publicación
```

En la auditoría histórica se localizaron cuatro capítulos en ambos idiomas: 1. Pensar en sistemas; 2. Transformación como capacidad del sistema; 3. Espacio de transformaciones accesibles; 4. Condiciones, relaciones y restricciones. Localizada también la nota de investigación sobre contribución causal de accesibilidad a construcción de valor. No inventar títulos ingleses ni rutas individuales no mostradas en este punto.

### 6.3 PoC Starlight

Base: 05_ASSETS/TRANSFORMATIONAL_VALUE/PoC/preview/

| Activo identificado | Utilidad |
|---|---|
| astro.config.mjs | Configuración de publicación |
| prepare-content.mjs | Preparación de contenidos |
| verify-browser-preview.mjs | Verificación en navegador |
| ChapterIndexSidebar.astro | Navegación por capítulos |
| katex.css | Representación matemática |
| content.config.ts | Configuración de colecciones |

Evaluar componentes, scripts y decisiones reutilizables en web/. No mantener dos plataformas web independientes. Las rutas internas exactas de cada activo deberán verificarse antes de reutilizar.

### 6.4 Guías, contribución y licencias

prototypes/collective_toy/GUIA_DE_USO.md: fuente inicial de la futura guía Starlight, adaptar a interfaz integrada. Gobernanza localizada. Guía pública de contribución y textos definitivos de licencias de todos los activos aún no identificados inequívocamente. Resolver fuentes sin inventar condiciones de licencia o participación.

## 7. SP3 — Evidencias científicas

### 7.1 Matriz

- 00_GOVERNANCE/EVIDENCE_TO_CLAIM_MATRIX_CURRENT.md
- 00_GOVERNANCE/EVIDENCE_TO_CLAIM_MATRIX_CURRENT_POINTER.md
- 00_GOVERNANCE/EVIDENCE_MATRIX_UPDATE_PROCEDURE_GL-07.md

main: v1.51, 4 diciembre 2026; web: v1.47, 8 octubre 2026; rama investigación con versiones numeradas hasta v1.47. Consultar puntero canónico en main en lectura, no seleccionar por mera presencia en web.

### 7.2 Expedientes

| Familia | Ubicación o activo localizado |
|---|---|
| EMP-1.1 | 03_EXPERIMENTS/EMP-1.1/ |
| EXT-1.0 CollegeMsg | 03_EXPERIMENTS/EXT-1.0_CollegeMsg/ |
| EXT-1.1 Rust | 03_EXPERIMENTS/EXT-1.1_Rust/ |
| C09 | Bundles operativos, auditorías y expedientes de cierre |
| C10-S | 03_EXPERIMENTS/C10-S/ |
| C10C002 | Reproducción independiente |
| MT4 y MT5 | 03_EXPERIMENTS/MT4/ y 03_EXPERIMENTS/MT5/ |
| VSL | 03_EXPERIMENTS/VSL/ |
| VSL Synthetic | 03_EXPERIMENTS/VSL_SYNTHETIC_MIN_V001/ |
| Otras líneas | IUT-A-01, TI-001, TR-131, TR-132-MOD-1, TR-181E y TSTC |

Fuentes complementarias: 03_EMPIRICAL_VALIDATION/, 07_CODE/, 08_DATA_MANIFESTS/. Inventario de ubicaciones, no clasificación científica definitiva; contrastar cada expediente con matriz para determinar resultados publicables y alcance.

### 7.3 Evidencia causal sintética acotada

Documentos localizados en main:

| Ruta | Función |
|---|---|
| 00_GOVERNANCE/SIP/C10_S_DIRECT_ZT_CONFIRMATORY_PROTOCOL_DRAFT_001.md | Protocolo |
| 00_GOVERNANCE/SIP/C10_S_DIRECT_ZT_CONFIRMATORY_RESULTS_001.md | Resultados |
| 00_GOVERNANCE/SIP/C10_S_DIRECT_ZT_CONFIRMATORY_SCIENTIFIC_OPINION_001.md | Dictamen científico |
| 00_GOVERNANCE/SIP/TGCV_C10_S_DIRECT_ZT_PRESERVATION_RECORD_001.md | Registro de conservación |
| 00_GOVERNANCE/decisions/C10_S_DIRECT_ZT_CONFIRMATORY_SCIENTIFIC_ACCEPTANCE.md | Aceptación científica formal |

**Artefacto confirmatorio canónico:** [Release permanente C10-S Direct Z_T](https://github.com/jcarmonabastida-pixel/TGCV/releases/tag/c10s-direct-zt-confirmatory-evidence), archivos `confirmatory.zip` y `preservation-audit.json`. Run científico [47239499158](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/47239499158), artefacto 15815775141, candidato `9c17fcf6b45102764e83d64aa357b1bb43c9c947`. SHA-256 del ZIP: `d5b22c626663190a58c46376cb5d1a699c6908ec203424870c1a0c2f4ca56e2f`. Preservación run 47359640029: 3606 archivos, 1800 identidades primarias únicas, PASS según registro canónico. Aceptación 2026-12-04: apoyo causal sintético acotado para V_CONT; no evidencia empírica ni predictiva. No depender del PDF local Tier A.

Junto con 06_WEB/archive/2026-12-04/TGCV_WEB_EVIDENCE_ACCESSIBILITY_VALUE_v0.1.md, constituyen la referencia de presentación de evidencia causal sintética acotada. No reabrir el experimento ni modificar conclusiones.

## 8. SP4 — Experiencias interactivas

Código experimental localizado en 03_EXPERIMENTS/C10-S/harness/:

| Módulo | Interés para Playground |
|---|---|
| c10s_direct_zt_experiment.py | Lógica experimental |
| c10s_direct_zt_dgp_sources.py | Generación de sistemas sintéticos |
| c10s_direct_zt_scenario_grid.py | Escenarios experimentales |
| c10s_direct_zt_pipeline.py | Encadenamiento de operaciones |
| c10s_direct_zt_value_bridge.py | Conexión con construcción de valor |
| c10s_direct_zt_confirmatory_world_adapter.py | Adaptación del mundo sintético |
| test_c10s_direct_zt_end_to_end.py | Verificación integral |

Verificar utilidad concreta leyendo la implementación. Separar código experimental original de adaptación divulgativa ligera y fiel; no trasladar íntegramente el motor experimental a Astro.

### 8.1 Full Chain

```text
prototypes/collective_toy/
  collective_toy_engine_001.py
  test_collective_toy_engine_001.py
  test_collective_toy_sequentiality_001.py
  test_distribution_package.py
  GUIA_DE_USO.md
  TGCV_FULL_CHAIN_DEMONSTRATOR_CONTRACT_001.md
  FULL_CHAIN_MANUAL_ACCEPTANCE_RECONCILIATION_001.md
  examples/
  fixtures/
  web/
    index.html
    package.json
    browser_performance_benchmark.cjs
    cross_runtime_test.cjs
    ui_contract_test.cjs
```

Motor Python, interfaz web, pruebas de interfaz y equivalencia entre entornos localizados. Estudiar relación entre Python e implementación web para reutilización Astro. La existencia de archivos no acredita funcionamiento ni correspondencia con paquete distribuido.

### 8.2 Marco VALUE y Value Explorer

Base 05_ASSETS/Business_Translation/:

| Documento | Utilidad potencial |
|---|---|
| VALUE_METHODOLOGY_LIFECYCLE_001.md | Ciclo metodológico |
| VALUE_ARTIFACT_MASTER_SPECS_v0.1.md | Especificación de artefactos |
| VALUE_DISCOVERY_SPRINT_v0.1.md | Exploración de oportunidades |
| VALUE_STANDARD_USABILITY_TEST_PROTOCOL_v0.1.md | Protocolo de usabilidad |
| VALUE_FICTIONAL_CASE_CLINIC_001_v1.1.md | Antecedente histórico, excluido como fuente de requisitos |
| TGCV_EXECUTIVE_BUSINESS_BRIDGE_001.md | Conexión empresarial |
| TGCV_VALUE_VALUELABOS_IDENTITY_ARCH_v0.1.md | Arquitectura e identidad |

Confirmación de dirección: Value Explorer tiene caso de uso documentado, no código implementado. Marco VALUE existente; motor de software no implementado; interfaz pendiente de desarrollo; integración con Full Chain pendiente de diseño e implementación. No buscar una implementación inexistente. La ruta exacta del caso de uso original de Value Explorer quedó pendiente de identificación en PT0.2 (PDF, p. 109); no se confirmó que correspondiera al caso clínico. La decisión integrada posterior excluye el caso clínico como fuente de requisitos y sustituye el planteamiento de desarrollo independiente de Value Explorer. No convertir la búsqueda histórica en requisito nuevo del demostrador integrado. El marco VALUE es la fuente metodológica. El demostrador TGCV será único e integrado desde el diseño. Full Chain proporciona el motor del sistema modelado, espacio de transformaciones accesibles, exploración y selección de trayectorias y restantes operaciones TGCV. VALUE estructura el recorrido por sus fases y habilita interacciones de contexto, propósito, criterios de valor, evaluación de alternativas y decisiones. Value Explorer no es un segundo motor ni aplicación. El caso clínico queda excluido como fuente de requisitos. Diseñar conjuntamente interfaz, flujo, estado compartido y trazabilidad antes de desarrollar nuevas interacciones. La correspondencia exacta de fases VALUE y operaciones TGCV y el reparto de cálculos requieren diseño funcional posterior basado en fuentes canónicas. Preservar Python y verificar equivalencia antes de evolución. Playground introductorio diferenciado.

### 8.3 Exploradores conceptuales de Learning

Fuente editorial: rama strategy/transformational-value-learning, [especificación canónica consolidada](https://github.com/jcarmonabastida-pixel/TGCV/blob/f6d7638d675eed11900fb6b4a56f28d9c254bcda/05_ASSETS/TRANSFORMATIONAL_VALUE/learning-resources/interactive/TV_INTERACTIVE_RESOURCES_SPECIFICATION.md), commit f6d7638d675eed11900fb6b4a56f28d9c254bcda. Learning Master Architecture §5.6 y README de learning-resources actualizados y verificados. Tres recursos recuperados del apartado 2.4.5: TV-CE-001 contrafactual (6.5/OA6.4/6.14), TV-CE-002 posibilidades y valor (6.6/OA6.5/6.15–6.18), TV-CE-003 distribución y Pareto (6.7/OA6.6/6.22–6.24). Especificados, prototipos descritos, código ejecutable no recuperado, aprobación integral, implementación y verificación no acreditadas. Catálogo global pendiente; no inferir inexistencia de otros recursos.

Activos editoriales: arquitectura, capítulo y objetivos, figuras de referencia, glosario, notas y PoC Starlight; código candidato: tokens.css, global.css, Container/Section/Header/Footer.astro, content.config.ts, NewPossibilities.astro, Astro/Starlight, Vitest/Playwright/axe-core. Compatibilidad efectiva pendiente. Playground/Full Chain sólo patrones o componentes genéricos previa auditoría; Value Explorer sin código implementado; no dependencia obligatoria de motor científico ni ValueLabOS. Consultar [Plan Maestro §6.3](TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md#63-exploradores-conceptuales-de-learning--integración-del-libro-y-recursos-complementarios) para inventario detallado y GAP-LR-001–010. SP2 autoridad editorial; SP4 desarrollo; LR.1–LR.4 provisionales. Avance parcial LR.1, sin autorización de implementación.

## 9. Gobernanza, contribución y licencias

Fuentes localizadas en main:

| Fuente | Utilidad |
|---|---|
| README.md | Presentación del programa |
| STATUS.md | Estado del programa |
| CITATION.cff | Información de citación |
| 00_GOVERNANCE/README.md | Organización de gobernanza |
| 00_GOVERNANCE/decisions/ | Decisiones formales |
| CHANGELOG.md | Evolución del proyecto |

No se localizaron archivos específicos LICENSE ni CONTRIBUTING en el árbol inspeccionado. Definir y aprobar licencias de investigación, contenidos didácticos y software, y elaborar guía pública de contribución antes de publicación. Codex no decide unilateralmente.

## 10. Reutilización prevista

| Activo | Reutilización |
|---|---|
| Home Astro | Referencia visual y funcional |
| Componentes layout | Todas las páginas principales |
| Sistema de diseño | Astro, Starlight y demostradores |
| Documentación histórica web | Nuevos contenidos editoriales |
| PoC Starlight | Libro y biblioteca detallada |
| Libro y glosario bilingües | Publicación didáctica |
| Matriz v1.51 (referencia histórica auditada; consultar puntero canónico vigente antes de uso) | Catálogo científico |
| Código experimental sintético | Playground |
| Full Chain web y Python | Demostrador completo |
| Documentación VALUE | Experiencia integrada de construcción de valor; sin código Value Explorer |
| Especificaciones Learning | Exploradores conceptuales; tres especificados, catálogo global pendiente |

Priorizar integración y reutilización frente a reconstrucción. PT0.2 cerrado estructuralmente: SP1 fuentes principales localizadas; SP2 fuentes y PoC localizados, licencias y contribución pendientes; SP3 matriz y familias localizadas; SP4 Playground y Full Chain localizados, estado de Value Explorer determinado. No equivale a revisión exhaustiva de contenido, verificación individual de artefactos o aceptación funcional. PT0.3 verificó parcialmente autoridad y vigencia (7/8 controles); la comprobación individual completa permanece pendiente, según Authorized Source Map. En el cierre histórico de PT0.2 (PDF, p. 22) también quedó pendiente localizar la ruta exacta del caso de uso de Value Explorer; esta búsqueda dejó de ser requisito de desarrollo tras DEC-SP4-INTEGRATED-001, que excluye el caso clínico como fuente de requisitos. Las licencias y la guía de contribución no bloquean el desarrollo, pero deben resolverse antes de publicación.

## 11. Inventario auxiliar de ubicaciones locales

Referencias de recuperación excepcional; no constituyen dependencias operativas ni permisos de acceso.

Las nueve ubicaciones siguientes son un inventario histórico y describen el régimen de acceso previsto, no permisos técnicos concedidos. Las fuentes externas al clon web permanecen excluidas de los perfiles iniciales hasta autorización selectiva y nueva validación de restricciones conforme a PT0.5.3 y Local Sources Configuration Guide.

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

| Línea | Ruta relativa a Downloads/ | Hallazgo |
|---|---|---|
| C10C001 | TGCV_C10C001/ | Documentación de código |
| C10C002 | openICPSR/C10C002_113705_V1/ | Carpeta experimental |
| C10C002 | openICPSR/C10C002_113705_V1_PRE_B4_BACKUP_001/ | Copia de seguridad, resultados y cierre |
| C10C003 | C10C003_India_v2/ | Carpeta experimental |
| C10C004 | C10C004_Morocco_V1/ | Carpeta experimental |
| MT4 | MT4-Energy public/ | Dataset comprimido y auditorías |
| MT5 | TGCV_MT5_Paving_Streets_RESTAT_2/ | Manifiesto de congelación y documentación |
| EXT-1.1 Rust | TGCV_Rust_Audit/ | Base de datos experimental |
| EXT-1.1 Rust | rust_repos_2022_09_07.zip | Dataset candidato |
| C10-S Tier A (antecedente) | C10S_TierA_diagnostic_audit_run_46104676103_v2.pdf | Informe diagnóstico histórico; contenido y relación exacta pendientes de comprobar. No es el artefacto confirmatorio Direct Z_T ni requisito de recuperación para su presentación |

| Activo tecnológico local | Referencia identificada |
|---|---|
| Full Chain | tgcv-full-chain-executable/ |
| Full Chain | ZIP 405e635a… |
| Full Chain | ZIP y carpeta 47e169cf… |
| Full Chain | ZIP y carpeta 8476a2d8… |
| Graph Evaluator | tgcv-graph-evaluator-contract-result.zip |
| Raster Detector | tgcv-raster-detector-comparison-provisional.zip |

Contrastar distribuciones con commits, contratos y pruebas; no seleccionar por nombre. Los prefijos no son hashes completos verificados. Manifiestos y copias de seguridad facilitan reconciliación con expedientes GitHub.

| Activo bajo TGCV/ | Posible utilidad |
|---|---|
| TR131_FD_26_6/ | Experimentos TR131 |
| TR131_RAINBOW_SRC/ | Código fuente experimental |
| TR131_VISITALL_INST/ | Instancias experimentales |
| TR131_VISITALL_SRC/ | Código fuente experimental |
| tgcv-index-2018-09-26/ | Datos históricos candidatos |
| tgcv-index-2021-05-05/ | Datos históricos candidatos |
| .venv-ti001/ | Entorno histórico TI-001 |
| libc-0.2.94.crate | Dependencia histórica Rust |
| rand_hc-0.3.0.crate | Dependencia histórica Rust |
| wasi-0.10.2+wasi-snapshot-preview1.crate | Dependencia histórica Rust |
| 08_DATA_MANIFESTS/ | Trazabilidad |
| 03_EXPERIMENTS/ | Expedientes y posibles resultados locales |

Otras carpetas candidatas de prioridad media identificadas por nombre: tgcv_cargo_probe/, tgcv_cargo_probe_c2/, tgcv_cargo_probe_c3/ (pruebas Rust/Cargo), tgcv_test/ (sin clasificar). No conceder acceso automáticamente.

Stratus contiene estructura Astro completa, pruebas, herramientas de validación, configuración editorial y documentación. Puede servir como referencia técnica opcional para PT0.5, especialmente Vitest, ESLint y controles de calidad. No sustituir el Astro existente, no incorporar automáticamente dependencias ni sistema de diseño y no confundir sus LICENSE y CONTRIBUTING.md con las licencias y normas TGCV. No es fuente normativa.

PT0.3 identifica ubicaciones; SP3 realiza inventario material dirigido por matriz. No calcular masivamente hashes, descomprimir paquetes ni repetir experimentos en esta fase. Consultar guía local para comandos y política de acceso.


## 12. Inventario de infraestructura y custodia

| Activo | Referencia y tratamiento |
|---|---|
| Workflow manual de navegadores | `.github/workflows/tgcv-web-browser-validation.yml` en main; referencia acreditada en Work Packages A.1. Lectura, no modificación ni ejecución implícita |
| Configuración de pruebas | `web/package.json`, `web/playwright.config.ts`, `web/vitest.config.ts`; consultar Technical Baseline para referencia auditada |
| Instrucciones | `AGENTS.md`, `web/AGENTS.md` y Codex Initial Prompt del candidato documental |
| Realimentación Linux | Candidato y controles R04 referenciados en Plan Maestro anexo A; etapa A técnicamente acreditada, cierre formal pendiente |
| Evidencias temporales | GitHub Actions; recuperar solo artefactos autorizados y verificar identidad e integridad |
| Custodia permanente restringida | TGCV-Evidence, expediente LINUX-002 en commit `ac339be1285b0f6cba9ff8d579fdb6beb8222c10`; consultar Evidence Artifact Register y política de custodia |
| Intercambio temporal | TGCV-Exchange privado; no fuente canónica ni custodia; T04 acreditado para texto |
| DIAG-003 | Suspendido; preservar candidato y antecedentes, custodia pendiente |

No trasladar evidencias restringidas al repositorio público. Esta actualización no acredita acceso individual a cada activo, ni cierra PT0.3. Conservar [inventario histórico íntegro](archive/2026-12-09/development/TGCV_WEB_SOURCE_INVENTORY.md). Candidato pendiente de auditoría exhaustiva y aceptación integral.


### 12.1 Contraste de continuidad científica (2026-12-09)

Referencia main: `b77a2f8e169aa7adc503778dd464888b600fd81b`. Puntero vigente v1.51 (2026-12-04); alias y versión numerada idénticos. La matriz es acumulativa: desde v1.47 incorpora y reconcilia C10-S; no presupone que toda la evidencia anterior a diciembre permanezca sin cambios desde septiembre. Mantener inventario histórico como punto de partida y contrastar con los registros materiales vigentes por paquete SP3. C09 conserva apoyo causal empírico acotado (KGFS D5-A); C10 apoyo causal sintético acotado (Direct Z_T); no generalizar ni reabrir experimentos.

Comprobación de rutas experimentales explícitas en el árbol main (existencia, no integridad de contenidos):

| Ruta | Estado |
|---|---|
| `03_EXPERIMENTS/EMP-1.1/` | Localizada |
| `03_EXPERIMENTS/EXT-1.0_CollegeMsg/` | Localizada |
| `03_EXPERIMENTS/EXT-1.1_Rust/` | Localizada |
| `03_EXPERIMENTS/C10-S/` | Localizada |
| `03_EXPERIMENTS/MT4/` | Localizada |
| `03_EXPERIMENTS/MT5/` | Localizada |
| `03_EXPERIMENTS/VSL/` | Localizada |
| `03_EXPERIMENTS/VSL_SYNTHETIC_MIN_V001/` | Localizada |

Release confirmatoria localizada con ambos activos; no se descargaron ni recalcularon sus hashes en esta revisión. Las carpetas locales, expedientes sin ruta exacta y artefactos individuales restantes no se verificaron materialmente. No cerrar PT0.3 ni sustituir el inventario material SP3.


## Actualización de la base editorial de Learning — 2026-12-11

Base editorial vigente (2026-12-11): Parte I completa de TRANSFORMATIONAL VALUE, capítulos 1–6 ES/EN, síntesis y reflexión (12 preguntas), 89 parejas de ilustraciones y 43 conceptos bilingües del glosario, con cierre editorial interno aprobado. Fuente canónica: strategy/transformational-value-learning, commit b3ee04d82a155049cd319d3228cb78df942509c7, 05_ASSETS/TRANSFORMATIONAL_VALUE/metadata/reviews/TV_PART_I_INTEGRATED_EDITORIAL_REVIEW_v0.1.md. PT2.4 y SP2-IE.1–IE.5 deben contemplar esta base completa, con verificación individual de fuentes y fidelidad; no implica integración web realizada, aprobación de exploradores, publicación ni ampliación de paquetes. Las 17 obligaciones de transferencia a Parte II permanecen abiertas. La PoC histórica de cuatro capítulos sigue siendo referencia técnica, no límite editorial.
