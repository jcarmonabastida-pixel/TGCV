# TGCV-WEB-INIT-001 — Diagnóstico técnico inicial

**Estado: reconocimiento completado. Pendiente de revisión y aceptación de Dirección.**

| Control | Resultado |
|---|---|
| Autorización | DEC-WEB-EXEC-001 |
| Repositorio | `jcarmonabastida-pixel/TGCV` |
| Rama autorizada | `strategy/tgcv-web-master` |
| SHA admitido | `2351bc8ce427b4de3b2c31fc46aed1037e5e0533` |
| Fecha | 12 de diciembre de 2026 |
| Modalidad | Exclusivamente lectura |
| Intento | 1 |
| SHA candidato | Sin candidato |
| Cambios realizados | Ninguno |
| Aceptación | Reservada a Dirección |

## 1. Dictamen ejecutivo

**TGCV Web dispone de una base técnica suficiente para preparar el desarrollo concurrente de F1, F3 y F4 etapa 1**, sujeto a la aceptación de este diagnóstico, la actualización de las fichas operativas y las autorizaciones específicas correspondientes.

La arquitectura aprobada es coherente con los activos existentes. Se dispone de una aplicación Astro, una Home española implementada, infraestructura inicial Starlight, fuentes editoriales bilingües, gobernanza científica versionada, software reutilizable y una capacidad de validación mediante GitHub Actions acreditada históricamente.

El reconocimiento identifica seis cuestiones que deben incorporarse a la planificación operativa.

| ID | Hallazgo | Repercusión |
|---|---|---|
| H01 | El checkout local corresponde a una revisión diferente de la autorizada para la web. | Preparar correctamente los entornos sucesores. |
| H02 | EXEC-001 conserva una base Git y un modelo de coordinación anteriores a las últimas decisiones. | Adecuar fichas antes de su ejecución. |
| H03 | La matriz científica contiene **16 afirmaciones**, mientras PT3.1 menciona 15. | Corregir el universo del inventario. |
| H04 | La PoC editorial prepara tres capítulos ES/EN, aunque el inventario web menciona cuatro. | Revisar el alcance de reutilización de SP2. |
| H05 | El workflow de navegador está activo en `main`, pero ausente de la rama web autorizada. | Resolver la topología de validación antes del próximo despacho. |
| H06 | El experimento de referencia del Playground carece de una asignación inequívoca de expediente y revisión. | Limitar inicialmente PT4.1 a localización documental. |

Ninguno de estos hallazgos exige reabrir F0 o PT0.

---

## 2. Admisión, gobernanza y línea base

### 2.1. Condiciones de inicio

Se han contrastado el [Prompt Inicial](https://github.com/jcarmonabastida-pixel/TGCV/blob/2351bc8ce427b4de3b2c31fc46aed1037e5e0533/06_WEB/development/TGCV_WEB_CODEX_INITIAL_PROMPT.md), [AGENTS.md raíz](https://github.com/jcarmonabastida-pixel/TGCV/blob/2351bc8ce427b4de3b2c31fc46aed1037e5e0533/AGENTS.md), [web/AGENTS.md](https://github.com/jcarmonabastida-pixel/TGCV/blob/2351bc8ce427b4de3b2c31fc46aed1037e5e0533/web/AGENTS.md) y el contrato Dirección–Codex.

El blob Git del Prompt Inicial es `5220c0cac93a0d834f4cc99e4c8b102ae34751a7`.

| Condición | Resultado |
|---|---|
| PT0-TRANS-06 cerrado | Verificado documentalmente |
| PT0-TRANS-07 cerrado | Verificado documentalmente |
| Aceptación global F0/PT0 | Verificada |
| DEC-WEB-GOV-002 | Vigente |
| DEC-WEB-EXEC-001 | Verificada |
| EXEC-001 v0.1 | Recuperado y contrastado |
| LB0 | Manifiesto y referencias verificados |
| Autorización de implementación | No concedida |

Referencias principales en la [documentación de desarrollo autorizada](https://github.com/jcarmonabastida-pixel/TGCV/tree/2351bc8ce427b4de3b2c31fc46aed1037e5e0533/06_WEB/development):

- `TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md`
- `TGCV_WEB_WORK_PACKAGES.md`
- `TGCV_WEB_CODEX_WORKFLOW.md`
- `TGCV_WEB_TECHNICAL_BASELINE.md`
- `TGCV_WEB_ACCEPTANCE_CRITERIA.md`
- `TGCV_WEB_AUTHORIZED_SOURCE_MAP.md`
- `TGCV_WEB_DEVELOPMENT_DECISION_REGISTER.md`
- `TGCV_WEB_DEVELOPMENT_PROGRESS.md`
- `technical/TGCV_WEB_WORK_CODEX_CONTRACT.md`
- `work-packages/PT0/PT0-FINAL-CLOSURE.md`

Las decisiones vigentes prevalecen sobre las menciones anteriores a un piloto Work–Codex o a una aceptación todavía pendiente de EXEC-001.

**Dirección coordina directamente a Codex Cloud.** Work conserva su función auxiliar. El circuito de corrección autónoma permanece congelado y R03 continúa sin bloquear F1.

### 2.2. Checkout y contraste con LB0

El entorno Cloud presenta una discrepancia relevante.

| Referencia | SHA comprobado |
|---|---|
| Checkout local `work` | `d717c36831c7a203ec7cdc15c79bc23351f36e63` |
| `main` remoto | `d717c36831c7a203ec7cdc15c79bc23351f36e63` |
| Rama web en LB0 | `e403490d6ae92d7bbca31ba69c287a0bd33a15d1` |
| Rama web autorizada actual | `2351bc8ce427b4de3b2c31fc46aed1037e5e0533` |
| Rama editorial actual y LB0 | `5861c6e4f302f49efa07b39ab5acf3c3c5cffc1f` |

El checkout local estaba limpio, pero carecía del objeto Git correspondiente al SHA web autorizado. El reconocimiento se ha realizado sobre los objetos remotos de GitHub fijados por revisión, manteniendo intactas las referencias locales.

La [comparación LB0–revisión autorizada](https://github.com/jcarmonabastida-pixel/TGCV/compare/e403490d6ae92d7bbca31ba69c287a0bd33a15d1...2351bc8ce427b4de3b2c31fc46aed1037e5e0533) muestra **48 commits posteriores y 19 archivos afectados**, correspondientes a gobernanza, documentación, instrucciones y planificación. No se observa una modificación de la implementación de la Home en esa diferencia.

### 2.3. Integridad de LB0

Se recuperaron directamente de la [custodia privada de LB0](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/commit/3a3286281a489acf4e7f3371562bc1b353ae3cf3) el manifiesto y el inventario de referencias.

| Archivo | Bytes | SHA-256 recalculado |
|---|---:|---|
| `LB0-manifiesto.tsv` | 4.221 | `c51fcf72a6ab4f4d24a7e4a258745dad50d781d060d0989c699adf35d44bc1a5` |
| `LB0-referencias.tsv` | 32.354 | `e5a18b162aa61de04154b68d945d6068bdfb10c239c32ab606c36ea329390387` |

Ambas huellas coinciden con el acta de cierre.

La fotografía del 11 de diciembre de 2026, 19:37:35 UTC, conserva documentalmente 392 referencias, 19.045 commits y 104.306 objetos alcanzables.

La restauración histórica permanece acreditada por PT0-TRANS-07. No se ha repetido ninguna restauración ni se han descargado los paquetes completos de respaldo.

**Conclusión de admisión:** la diferencia del checkout queda explicada y delimitada. Es compatible con este diagnóstico remoto de solo lectura. Las sesiones de implementación deberán verificar su propio checkout antes de modificar archivos.

---

## 3. SP1 — Arquitectura, diseño y navegación

### 3.1. Plataforma comprobada

Fuente directa: [árbol `web/` autorizado](https://github.com/jcarmonabastida-pixel/TGCV/tree/2351bc8ce427b4de3b2c31fc46aed1037e5e0533/web).

| Componente | Versión declarada |
|---|---:|
| Node.js | ≥22.23.4 |
| Astro | 7.4.14 |
| Starlight | 0.43.2 |
| Markdown Remark | 7.3.0 |
| IBM Plex Sans | 5.3.0 |
| TypeScript | 6.0.3 |
| Vitest | 5.1.2 |
| Playwright | 1.65.2 |
| axe-core/Playwright | 4.14.1 |
| ESLint | 10.16.0 |
| Prettier | 3.10.2 |

Existe `web/package-lock.json`.

`astro.config.mjs` registra Starlight con título TGCV y configuración específica de puerto para la previsualización Playwright. `src/content.config.ts` declara la colección `docs` mediante `docsLoader()` y `docsSchema()`.

La estructura confirma la decisión de mantener **una aplicación Astro compartida por los cuatro subproyectos**.

La configuración observada todavía no proporciona una arquitectura editorial bilingüe completa, contenidos Starlight integrados ni navegación documental de producción.

### 3.2. Scripts disponibles

| Script npm | Función |
|---|---|
| `dev`, `build`, `preview`, `astro` | Desarrollo, compilación y previsualización |
| `check` | Comprobación Astro |
| `lint` | ESLint |
| `format:check`, `format` | Comprobación y aplicación de formato |
| `test`, `test:watch` | Vitest |
| `test:e2e` | Playwright E2E |
| `test:a11y` | Playwright y axe |
| `validate` | Check, lint, formato, unitarias y build |

`validate` excluye E2E y accesibilidad. La existencia de los scripts queda comprobada. Su ejecución sobre el SHA autorizado permanece **NOT RUN**.

### 3.3. Componentes reutilizables

La Home se construye desde `web/src/pages/index.astro`.

| Área | Componentes existentes |
|---|---|
| Estructura | `Container.astro`, `Section.astro` |
| Identidad y navegación | `Header.astro`, `Footer.astro`, `SocialLinks.astro` |
| Hero | `Hero.astro` |
| Motivación | `WhyTGCV.astro` |
| Conceptos | `Concepts.astro` |
| Interacción futura | `NewPossibilities.astro` |
| Ámbitos | `OpportunityAreas.astro` |
| Descubrimiento | `DiscoverTGCV.astro` |
| Diseño | `styles/tokens.css`, `styles/global.css` |
| Utilidades | `lib/social-links.ts`, `lib/social-links.test.ts` |

La identidad se apoya en IBM Plex Sans y los valores cromáticos aprobados.

- TG `#176B78`
- CV `#9C542F`
- Fondo `#F7F7F4`
- Superficie `#E9ECE9`

La implementación ofrece una base reutilizable para parametrizar contenido, navegación y destinos sin sustituir el diseño existente.

### 3.4. Contraste con los cinco maestros de producto

Se consultaron en la [revisión autorizada de `06_WEB/`](https://github.com/jcarmonabastida-pixel/TGCV/tree/2351bc8ce427b4de3b2c31fc46aed1037e5e0533/06_WEB) los cinco maestros v0.1.

| Maestro | Contraste con la implementación |
|---|---|
| Master Brief | La Home presenta el programa de investigación y sus posibilidades de aplicación. |
| Information Architecture | Se reconoce el menú de cinco áreas. Las rutas correspondientes siguen pendientes. |
| Content Blueprint | Existe la portada inicial. La arquitectura de contenidos detallados todavía debe desplegarse. |
| Home Experience | Se conservan identidad, jerarquía, orden de secciones y dos CTA. |
| Home Copy | Existe copy español implementado y material bilingüe de referencia. El inglés requiere reconciliación editorial. |

La secuencia comprobada es Hero → motivación → conceptos → nuevas posibilidades → ámbitos → descubrimiento.

Los CTA actuales son «Explorar el programa» y «Ver el demostrador».

### 3.5. Navegación, idiomas y accesibilidad

La única página Astro encontrada en `src/pages/` es `index.astro`, con `lang="es"`.

El menú representa Explora, Investiga, Aprende, Experimenta y Conecta. La implementación contempla enlaces opcionales, menú compacto y opciones desplegables de Aprende.

Persisten las siguientes limitaciones:

- Los dos CTA del Hero apuntan a `/`.
- Conceptos y las cinco invitaciones de Descubre TGCV también reciben `/`.
- No existe Home EN operativa.
- El selector presenta ES como idioma actual y EN como indisponible.
- El diseño preliminar del demostrador depende de `import.meta.env.DEV`.
- Los destinos editoriales, científicos y legales necesitan resolución efectiva.

En `Header.astro` se localiza el contenedor genérico `.header__languages` con `aria-label="Idioma"` y elementos `span` utilizados por el selector.

Esta estructura es consistente con la observación histórica `aria-prohibited-attr`, clasificada como `incomplete / serious`.

**PT1.1 debe resolver obligatoriamente la semántica del selector y revalidarla en los nueve perfiles de navegador y tamaño.** El reconocimiento no ha aplicado ninguna corrección.

### Valoración SP1

**Preparación alta para PT1.1.** Existen componentes suficientes y un diseño de referencia estable. Los principales riesgos se concentran en la parametrización bilingüe, los destinos provisionales, la accesibilidad y la protección frente a regresiones visuales.

---

## 4. SP2 — Libro y Learning

### 4.1. Fuente editorial canónica

Rama `strategy/transformational-value-learning`.

SHA comprobado `5861c6e4f302f49efa07b39ab5acf3c3c5cffc1f`.

[Árbol editorial verificado](https://github.com/jcarmonabastida-pixel/TGCV/tree/5861c6e4f302f49efa07b39ab5acf3c3c5cffc1f/05_ASSETS/TRANSFORMATIONAL_VALUE).

Directorio raíz `05_ASSETS/TRANSFORMATIONAL_VALUE/`.

Se han localizado los manuscritos, registros editoriales, glosarios, ilustraciones, referencias, recursos de aprendizaje y PoC.

### 4.2. Parte I

El registro `metadata/content-registry.yml` identifica los seis capítulos con estado `approved` para ambos idiomas. Las rutas correspondientes existen en el árbol editorial.

| ID | Capítulo | ES | EN |
|---|---|---|---|
| TV-CH-01 | Pensar en sistemas | Aprobado | Aprobado |
| TV-CH-02 | La transformación como capacidad del sistema | Aprobado | Aprobado |
| TV-CH-03 | El espacio de transformaciones accesibles | Aprobado | Aprobado |
| TV-CH-04 | Condiciones, relaciones y restricciones | Aprobado | Aprobado |
| TV-CH-05 | De las posibilidades accesibles a las trayectorias | Aprobado | Aprobado |
| TV-CH-06 | Transformación y valor, las distinciones necesarias | Aprobado | Aprobado |

También se han localizado las correspondientes páginas `synthesis-and-reflection.md`, los directorios bilingües de glosario y los recursos bibliográficos y gráficos.

La aprobación de los capítulos no acredita automáticamente la totalidad de los recursos complementarios ni su publicación web.

### 4.3. PoC Starlight

Activos comprobados bajo `PoC/preview/`:

- `astro.config.mjs`
- `package.json`
- `src/content.config.ts`
- `scripts/prepare-content.mjs`
- `scripts/verify-browser-preview.mjs`

El preparador contiene mecanismos reutilizables de transformación de Markdown, tratamiento de enlaces, generación de diagramas, inserción mediante anclajes y navegación entre capítulos.

**Discrepancia H04.** `TGCV_WEB_SOURCE_INVENTORY.md` describe una PoC de cuatro capítulos. El script canónico inspeccionado declara seis páginas correspondientes a los capítulos 1–3 ES/EN.

El alcance técnico acreditado por ese preparador es, por tanto, de tres capítulos bilingües.

Queda pendiente comprobar la existencia de otra revisión o preparación que explique el cuarto capítulo documental.

### 4.4. Infraestructura necesaria para F2

El diseño técnico recomendado, pendiente de autorización, comprende:

1. Interfaz compartida de layout, identidad, idiomas, navegación y metadatos procedente de PT1.1.1.
2. Arquitectura Starlight y colección documental bilingüe mediante PT2.1.
3. Sincronización reproducible y unidireccional desde revisiones editoriales autorizadas.
4. Preservación de identificadores, enlaces, referencias, diagramas y expresiones matemáticas.
5. Control de cambios editoriales y validación de equivalencia ES/EN.
6. Incorporación y aceptación de Parte I mediante PT2.4 y SP2-IE.

El proyecto editorial mantiene su independencia. La integración web debe preservar las fuentes originales.

### Valoración SP2

**Base editorial suficiente y preparación técnica parcial.** F2 puede comenzar cuando esté disponible la infraestructura compartida requerida, sin esperar al cierre completo de F1.

---

## 5. SP3 — Investigación y evidencias

### 5.1. Autoridad científica

Se consultó el [puntero científico vigente de `main`](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/00_GOVERNANCE/EVIDENCE_TO_CLAIM_MATRIX_CURRENT_POINTER.md).

| Elemento | Resultado |
|---|---|
| Revisión de `main` | `d717c36831c7a203ec7cdc15c79bc23351f36e63` |
| Matriz vigente | v1.51 |
| Fecha de establecimiento | 4 de diciembre de 2026 |
| Alias | `00_GOVERNANCE/EVIDENCE_TO_CLAIM_MATRIX_CURRENT.md` |
| Artefacto | `00_GOVERNANCE/EVIDENCE_TO_CLAIM_MATRIX_v1.51.md` |
| Blob de ambos archivos | `a81b1486378f55b83731665808d87ea9aef7b465` |

La identidad entre el alias y el artefacto versionado queda comprobada directamente.

### 5.2. Discrepancia en el número de afirmaciones

La [tabla vigente de afirmaciones, líneas 20–39](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/00_GOVERNANCE/EVIDENCE_TO_CLAIM_MATRIX_CURRENT.md#L20-L39) contiene **C01–C16**.

La ficha PT3.1 v0.1 de EXEC-001 identifica 15 IDs.

C16 pertenece a la misma tabla y presenta un espaciado Markdown diferente. Esto podría explicar una omisión durante una extracción automatizada, aunque su causa exacta no ha sido acreditada.

La preparación de PT3.1 debe contemplar las 16 afirmaciones y comprobar su enumeración mediante lectura estructural robusta.

Este hallazgo afecta al inventario. No cambia ninguna conclusión científica.

### 5.3. Expedientes y artefactos

Se han identificado las siguientes áreas de referencia:

| Fuente | Función |
|---|---|
| `00_GOVERNANCE/` | Matriz, decisiones, autoridad y límites |
| `01_CORE/`, `01_SCIENTIFIC_CORE/` | Fundamentos científicos |
| `03_EXPERIMENTS/` | Protocolos y expedientes experimentales |
| `03_EMPIRICAL_VALIDATION/` | Material de validación empírica |
| `08_DATA_MANIFESTS/` | Manifiestos y referencias de datos |
| `06_WEB/development/TGCV_WEB_EVIDENCE_ARTIFACT_REGISTER.md` | Registro de evidencias y custodia web |

Como contraste específico, se localizaron el expediente `03_EXPERIMENTS/TI-001/` y la decisión `00_GOVERNANCE/decisions/TI001_NEXT4_CANONICAL_CHAIN_AND_LEGACY_ARTIFACTS_001.md`, que identifica la necesidad de distinguir cadenas científicas vigentes de materiales históricos.

La matriz también contiene secciones diferenciadas de evidencia metodológica y experimental, entre ellas VIATRA y TI-001.

La auditoría exhaustiva de expedientes, resultados, originales y permisos corresponde a los paquetes posteriores de SP3.

### 5.4. Modelo de integración

La cadena de procedencia debe permitir reconstruir cada relación:

```text
Afirmación científica
        ↓
Matriz vigente y límites
        ↓
Expediente y protocolo
        ↓
Resultado y artefacto original
        ↓
Verificación de identidad, acceso y permisos
        ↓
Ficha web ES/EN con identificador estable
```

Conviene distinguir explícitamente los estados de evidencia citada, localizada, verificada y pendiente.

### Valoración SP3

**Preparación alta para PT3.1**, condicionada a corregir el recuento de afirmaciones y fijar las fuentes en la ficha sucesora. Puede avanzar independientemente del desarrollo visual de F1.

---

## 6. SP4 — Experiencias interactivas

### 6.1. Inventario técnico

| Experiencia | Estado comprobado | Pendiente |
|---|---|---|
| Playground Home | Finalidad definida y espacio preliminar de diseño | Identificar experimento, revisión, entradas y resultados |
| TGCV Full Chain | Código Python, interfaz web, ejemplos, pruebas y documentación | Auditoría de equivalencia y portabilidad |
| VALUE | Arquitectura metodológica y especificaciones | Traducción funcional a la interfaz integrada |
| Value Explorer | Sin implementación independiente acreditada | Diseño dentro del demostrador |
| Exploradores Learning | Especificación editorial de tres recursos | Aprobación integral, diseño, implementación e integración |

### 6.2. Playground

La experiencia aprobada debe permitir comprender cómo una intervención sobre una condición del sistema modifica las transformaciones accesibles.

La Home actual contiene `NewPossibilities.astro` y una previsualización condicionada al entorno de desarrollo.

No se ha encontrado una relación inequívoca entre esa experiencia y un expediente científico concreto, identificado por revisión, protocolo y conjuntos de resultados.

La ficha PT4.1 coincide con este diagnóstico.

La secuencia aplicable es:

1. Localización documental de la referencia.
2. Confirmación por Dirección del expediente, revisión y acceso.
3. Auditoría científica y técnica dentro del alcance autorizado.
4. Entrega PG-01 para PT4.2.
5. Selección posterior de representación mediante escenarios precalculados, resultados reproducibles o modelo ligero fiel.

No procede atribuir resultados a una maqueta ni seleccionar anticipadamente un experimento por similitud temática.

### 6.3. TGCV Full Chain

Se ha comprobado la presencia del [prototipo `collective_toy`](https://github.com/jcarmonabastida-pixel/TGCV/tree/d717c36831c7a203ec7cdc15c79bc23351f36e63/prototypes/collective_toy) en `main`.

Activos relevantes:

- `collective_toy_engine_001.py`
- `web/index.html`
- `web/cross_runtime_test.cjs`
- `web/ui_contract_test.cjs`
- `web/browser_performance_benchmark.cjs`
- `test_collective_toy_engine_001.py`
- `test_collective_toy_sequentiality_001.py`
- `TGCV_FULL_CHAIN_DEMONSTRATOR_CONTRACT_001.md`
- `FULL_CHAIN_DOWNLOADED_PACKAGE_ACCEPTANCE_001.md`
- `examples/`, `fixtures/` y `GUIA_DE_USO.md`

La interfaz contiene lógica de flujo guiado, ejecución, escenarios de trayectoria y evaluación de paquetes importados.

Existe, por tanto, una base real de software para la futura auditoría PT4.4.

La lectura estática no acredita equivalencia actual entre implementaciones, rendimiento, compatibilidad de todos los paquetes ni comportamiento después de una migración.

### 6.4. VALUE y demostrador integrado

Fuente localizada en `05_ASSETS/Business_Translation/`.

`VALUE_METHODOLOGY_LIFECYCLE_001.md` identifica la arquitectura `VALUE-STANDARD-ARCH-001`, versión 0.4, como estándar metodológico de referencia en evolución.

También se ha localizado `VALUE_ARTIFACT_MASTER_SPECS_v0.1.md` y documentación de coherencia y revisión de artefactos.

El demostrador integrado deberá conectar Full Chain con el recorrido metodológico VALUE mediante estado coherente, trazabilidad y una experiencia compartida.

**Value Explorer carece de una implementación previa que pueda darse por auditada.** Su funcionalidad necesita diseño específico.

### 6.5. Exploradores Learning

Se ha localizado la [especificación editorial canónica](https://github.com/jcarmonabastida-pixel/TGCV/blob/5861c6e4f302f49efa07b39ab5acf3c3c5cffc1f/05_ASSETS/TRANSFORMATIONAL_VALUE/learning-resources/interactive/TV_INTERACTIVE_RESOURCES_SPECIFICATION.md), versión 1.0, de 10 de diciembre de 2026, y el contrato técnico `TGCV_WEB_LEARNING_EXPLORERS_CONTRACT.md`.

| ID | Recurso | Referencia editorial | Objetivo |
|---|---|---|---|
| TV-CE-001 | Explorador contrafactual | §6.5, OA6.4, figura 6.14 | Diferenciar cambio observado y efecto causal hipotético |
| TV-CE-002 | Posibilidades y valor | §6.6, OA6.5, figuras 6.15–6.18 | Separar cambio estructural y consecuencias económicas |
| TV-CE-003 | Distribución y mejora de Pareto | §6.7, OA6.6, figuras 6.22–6.24 | Distinguir mejora agregada, individual y de Pareto |

La especificación reconoce que la aprobación editorial integral permanece pendiente. El árbol de recursos interactivos contiene la especificación documental, sin un motor ejecutable integrado acreditado.

La arquitectura prevista debe separar contenido editorial, lógica de cálculo, presentación e integración, con una lógica común para ES y EN.

**F4 etapa 2 permanece condicionada a la integración aceptada de Parte I en Starlight y a las aprobaciones específicas de Learning.**

---

## 7. Validación técnica, E2E y accesibilidad

### 7.1. Workflow disponible

Se ha comprobado directamente que [`.github/workflows/tgcv-web-browser-validation.yml`](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/.github/workflows/tgcv-web-browser-validation.yml) está presente en `main` y figura activo en GitHub Actions.

Blob verificado `29a1e220082fc8131916c68f241b215b72f16c30`.

Coincide con la referencia del contrato de navegadores.

| Propiedad | Estado |
|---|---|
| Activación | `workflow_dispatch` |
| Runner | Ubuntu 24.04 |
| Permiso | `contents: read` |
| Entradas | `candidate_branch`, `candidate_sha`, `mode` |
| Modalidades | `e2e`, `a11y`, `full` |
| Presencia en `main` | Sí |
| Presencia en SHA web autorizado | No |

La ausencia del YAML en la rama web no elimina por sí misma la posibilidad de validar un candidato mediante el workflow de `main`, puesto que este recibe una rama y un SHA.

Antes del siguiente despacho deberá comprobarse la referencia desde la que se ejecuta el workflow, la identidad del candidato, los permisos y la autorización concreta.

### 7.2. Suites existentes

| Archivo | Cobertura reconocida |
|---|---|
| `tests/e2e/home.spec.ts` | F01–F06, HTTP, estructura, orden, identidad, recursos y excepciones |
| `tests/e2e/navigation.spec.ts` | F07–F26, navegación, CTA, idioma y comportamiento del menú |
| `tests/e2e/responsive.spec.ts` | F27–F34, distribución, anchuras y adaptación |
| `tests/e2e/keyboard.spec.ts` | F35–F38, Tab, foco y activación |
| `tests/e2e/production.spec.ts` | F39–F41, exclusión de elementos provisionales |
| `tests/a11y/home.accessibility.spec.ts` | axe, semántica, menú compacto, teclado y pruebas de detección |

La configuración Playwright declara los siguientes nueve perfiles.

| Tamaño | Resolución | Motores |
|---|---:|---|
| Escritorio | 1440 × 900 | Chromium, Firefox, WebKit |
| Tableta | 768 × 1024 | Chromium, Firefox, WebKit |
| Móvil | 390 × 844 | Chromium, Firefox, WebKit |

La suite axe incluye etiquetas WCAG 2.0, 2.1 y 2.2, niveles A y AA.

### 7.3. Resultados históricos

Se ha comprobado la existencia y conclusión satisfactoria del [run 48833531571, intento 1](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48833531571/attempts/1).

El expediente PT0 acredita los siguientes resultados:

| Indicador | Resultado histórico |
|---|---:|
| E2E superadas | 330 |
| Accesibilidad superadas | 51 |
| Fallos | 0 |
| Omisiones justificadas | 42 |
| Total superadas | **381** |

Candidato documentado `8f7ced8950c7d56b567f3ddc253e2acece273ddc`.

La metadata del run devuelve `b77a2f8e169aa7adc503778dd464888b600fd81b` como `head_sha` del workflow. El contrato permite distinguir la revisión del workflow de la revisión candidata recibida como entrada.

Los resultados detallados se atribuyen al expediente histórico de PT0. No se han vuelto a procesar sus ZIP ni se ha ejecutado validación nueva.

### 7.4. Carencias de cobertura

Las pruebas existentes reflejan esencialmente la Home española actual.

PT1.1 deberá contemplar:

- Navegación bidireccional ES/EN.
- Correspondencia entre destinos y disponibilidad efectiva.
- `lang`, `hreflang` y metadatos.
- Selector de idioma corregido.
- Regresión visual y funcional de Home ES.
- Contenido equivalente de Home EN.
- Revisión humana de teclado, foco, semántica y experiencia responsive.

Los paquetes posteriores ampliarán la cobertura a Starlight, fichas científicas, Playground, demostrador y exploradores.

El objetivo continúa siendo WCAG 2.2 AA. Las pruebas automáticas por sí solas no constituyen una certificación.

### 7.5. Realimentación operativa

Se mantiene el circuito aprobado:

```text
Codex Cloud
  Desarrollo y validación técnica autorizados
                    ↓
GitHub
  Candidato identificado por SHA
                    ↓
GitHub Actions
  E2E, responsive y accesibilidad autorizados
                    ↓
Revisión humana
  Evidencias y defectos reproducibles
                    ↓
Codex Cloud
  Correcciones dentro del alcance
                    ↓
Dirección
  Aceptación
```

No procede reactivar el corrector autónomo, J02–J04 ni los mecanismos congelados de realimentación automática.

---

## 8. Publicación y custodia

El modelo de distribución es selectivo.

| Destino | Función |
|---|---|
| TGCV | Código, documentación y fuentes versionadas de autoridad |
| TGCV-Evidence | Custodia privada permanente autorizada |
| TGCV-Exchange | Transferencia privada temporal autorizada |
| GitHub Actions | Artefactos operativos sujetos a caducidad |
| Web pública | Fichas y activos expresamente seleccionados y autorizados |

La futura publicación científica requiere identificar procedencia, versión, ubicación, integridad, licencia, confidencialidad, permisos y destino.

Permanecen pendientes:

- Dominio definitivo.
- Alojamiento público de producción.
- Titularidad y eventual transferencia institucional.
- Condiciones legales y de privacidad.
- Licencias y autorización de distribución de activos concretos.

Estas dependencias afectan a la publicación. No impiden por sí mismas el desarrollo privado autorizado ni la validación técnica.

---

## 9. Contraste de EXEC-001 v0.1

### 9.1. Recuperación e integridad

Se ha localizado la [custodia de EXEC-001](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/commit/bc4ee0adcd14892918ca4f428134835a9dcafa54) en `TGCV-Evidence`, rama `custody/exec-001`.

| Control | Resultado |
|---|---|
| Commit de custodia | `bc4ee0adcd14892918ca4f428134835a9dcafa54` |
| Archivo | `06_WEB/EXEC-001/v0.1/TGCV-WEB-EXEC-001.zip` |
| Tamaño | 143.550 bytes |
| SHA-256 | `cbc09a56398f99824bce1dd19f590e1d09b90d0011135d16e6b78a28b0d5092e` |
| Comprobaciones internas | **26/26 coincidentes** |

Se inspeccionó el paquete en memoria sin extraer archivos al sistema de trabajo.

Se consultaron las fichas y matrices disponibles de WBS, dependencias, cronograma, estimaciones, ramas, recursos y control de fichas.

La existencia de esta custodia es posterior al estado reflejado en `TGCV_WEB_DEVELOPMENT_PROGRESS.md`, que todavía indica materialización pendiente.

No se ha realizado una auditoría de fórmulas o interacción del libro Excel.

### 9.2. Referencias de las tres fichas

| Ficha | Revisión | SHA-256 registrado |
|---|---|---|
| PT1.1 | v0.1 | `ba7a6a9de0ed5046ebea9a12c0087d94ff07938d927018e89d40b139cfdeef37` |
| PT3.1 | v0.1 | `f4a3acffcfb018c3b69ce88a70d4fc06d7e8a1e653b06d14d75d5c116a99cf11` |
| PT4.1 | v0.1 | `5f0847ef94f3136d599144a86dc3558149654ea6c6071c6c7eb3b53b86dc08d6` |

Las tres conservan autorización pendiente.

### 9.3. Discrepancias operativas

| Elemento | EXEC-001 original | Situación vigente |
|---|---|---|
| Coordinación | Work interviene como coordinador | Dirección–Codex directa |
| Base operativa | `b8bc446bc6ccf52a63c014631745bb0d22184aa6` | La revisión de reconocimiento es `2351bc8…` |
| Diagnóstico inicial | Algunas instrucciones permiten tratarlo como comprobación inicial | Aceptación y referencia persistida exigidas antes de los tres paquetes |
| PT3.1 | 15 IDs | 16 afirmaciones en la matriz |
| Directorios PT3/PT4 | Rutas propuestas para derivados | Los directorios preparados en GitHub son SP3/SP4 |
| Custodia | Pendiente en documentación web | Paquete original localizado y verificado |

Conviene conservar intacto el original de EXEC-001 y preparar, mediante encargo separado, una revisión derivada adaptada a la gobernanza vigente.

### 9.4. Estimaciones generales

| Indicador | Referencia histórica PT0 | EXEC-001 v0.1 |
|---|---:|---:|
| Horas humanas | 170 | 161 |
| Horas agente | 430 | 415 |
| Camino crítico | 41 días | 35 días |
| Una línea | 151 días | 145 días |
| Dos líneas | 80 días | 74 días |
| Tres líneas | 57 días | 51 días |

La planificación contempla 46 paquetes canónicos y distingue actividades internas, hitos y actuaciones preparatorias.

La capacidad de referencia es hipotética, con dos horas humanas y cuatro horas activas de agente por línea y día. Las estimaciones requieren calibración con datos reales. Learning permanece provisional.

Los 51 días nivelados representan un escenario de planificación y no una fecha comprometida de finalización.

---

## 10. Planificación concurrente recomendada

### 10.1. Dependencias

```mermaid
flowchart TD
    A["F0 y PT0 cerrados"] --> B["INIT-001 aceptado y persistido"]
    B --> C["Autorizaciones específicas"]

    C --> D["F1 · PT1.1.1 Infraestructura"]
    C --> E["F3 · PT3.1 Inventario"]
    C --> F["F4 · PT4.1 Localización"]

    D --> G["PT1.1.2 Home EN"]
    G --> H["PT1.1.3 Validación y ARIA"]
    H --> I["PT1.1 aceptado"]
    I --> J["PT1.2 y siguientes"]

    D --> K["F2 · PT2.1 Starlight"]
    K --> L["PT2.4 y SP2-IE"]
    L --> M["Parte I aceptada"]
    M --> N["F4 etapa 2 · Exploradores"]

    E --> O["PT3.2 Expedientes"]
    O --> P["Evidencias verificadas"]

    F --> Q["Dirección confirma referencia"]
    Q --> R["Auditoría y PT4.2"]
    R --> S["PT4.3-AUTO"]
    S --> T["PT4.3 Integración"]
    I --> T

    C --> U["PT4.4 Full Chain con autorización propia"]
    U --> V["Demostrador integrado"]
    V --> W["PT4.11 Aceptación"]
    W --> X["Cierre PT2.7"]

    J --> Y["F5 Integración y aceptación"]
    P --> Y
    T --> Y
    N --> Y
    X --> Y
```

### 10.2. Asignación de las tres líneas

El escenario de tres líneas recuperado de `matrices/Cronograma.csv` presenta este arranque.

| Línea | Actividad | Inicio relativo | Fin exclusivo |
|---|---|---:|---:|
| L1 | PT1.1.1 | Día 0 | Día 4 |
| L2 | PT3.1 | Día 0 | Día 3 |
| L3 | PT4.1 | Día 0 | Día 4 |
| L2 | PT4.4 | Día 3 | Día 7 |
| L1 | PT1.1.2 | Día 4 | Día 7 |
| L1 | PT1.1.3 | Día 7 | Día 9 |
| L2 | PT2.1 | Día 7 | Día 11 |

La dependencia funcional de PT2.1 es PT1.1.1. Su comienzo en el día 7 responde a la nivelación de recursos del escenario, dada la asignación previa de PT4.4 a L2.

PT4.4 conserva su propia autorización. No queda automáticamente habilitado por la finalización de PT3.1.

El posible retraso de PT4.1 por falta de referencia científica puede aislarse del resto del programa.

### 10.3. Tabla reutilizable por Dirección

Los esfuerzos se expresan como días hábiles base, horas humanas y horas activas de agente. Las cifras proceden de EXEC-001 salvo indicación contraria.

| ID | Predecesores | Entregable | Archivos o componentes | Riesgos | Estimación | Referencia y aceptación |
|---|---|---|---|---|---|---|
| **PT1.1** | F0, INIT aceptado y autorización | Infraestructura y Home bilingüe | Layout, Home, estilos, configuración y suites asignadas | Regresión ES, ARIA, destinos | **9 d / 10 h / 25 h** | Ficha v0.1, WEB-01, aceptación visual, editorial y técnica |
| PT1.1.1 | Admisión PT1.1 | Infraestructura compartida | Header, Footer, rutas, idioma, metadatos | Conflicto con SP2 | 4 d | Interfaz WEB-01 verificable |
| PT1.1.2 | PT1.1.1 | Home EN equivalente | Componentes Home y contenido bilingüe | Divergencia editorial | 3 d | Copy y equivalencia ES/EN aceptados |
| PT1.1.3 | PT1.1.2 | Validación integral | E2E, axe y evidencias | Cobertura ARIA y regresiones | 2 d | Nueve perfiles, revisión humana y cierre de ARIA |
| **PT3.1** | F0, INIT aceptado y autorización | Inventario, vínculos y brechas | Derivados exclusivos SP3 por confirmar | Omisión C16, procedencia | **3 d / 4 h / 9 h** | Ficha v0.1 corregida, EV-01 y 16 IDs conciliados |
| PT3.2 | PT3.1 | Auditoría de expedientes | Inventario y referencias originales | Accesos restringidos | Por recalibrar | Expedientes trazables y brechas explícitas |
| **PT4.1** | F0, INIT aceptado y autorización | Localización y posterior auditoría | Informe e inventario experimental SP4 | Referencia sin confirmar | **4 d / 4 h / 12 h** | Ficha v0.1, PG-01 y confirmación de Dirección |
| PT4.2 | PT4.1 aceptado | Diseño funcional Playground | Contrato de interacción | Representación científica incorrecta | Por recalibrar | Fidelidad a resultados y límites |
| PT4.4 | F0 y autorización propia | Auditoría de Full Chain | Prototipo, contratos y fixtures | Equivalencia y portabilidad | 4 d base | Dictamen de reutilización |
| PT2.1 | PT1.1.1 e interfaz disponible | Arquitectura Starlight | Configuración, contenidos y navegación | Colisiones con L1 | 4 d base | Infraestructura documental bilingüe |
| PT2.4 / SP2-IE | Infraestructura editorial | Parte I integrada | Capítulos, figuras, glosario y referencias | Pérdida de significado | Por recalibrar | Aceptación editorial y técnica ES/EN |
| SP4-LR | Parte I aceptada y aprobación específica | Exploradores Learning | Recursos TV-CE-001–003 | Alcance provisional | Desconocida | Equivalencia didáctica, funcional y accesible |

Los tiempos de las actividades hijas de PT1.1 están incluidos en el paquete padre. No deben sumarse dos veces.

Los tres paquetes iniciales representan conjuntamente **18 horas humanas y 46 horas activas de agente** en las estimaciones originales, con nueve días de trabajo base en la línea más larga, antes de considerar esperas y dependencias externas.

---

## 11. Interfaces y prevención de conflictos

### 11.1. Interfaces iniciales

| Interfaz propuesta | Productor | Consumidor | Condición de entrega |
|---|---|---|---|
| WEB-01 v0.1 | PT1.1.1 | SP2, SP3 y SP4 | Layout, rutas, idiomas, componentes y comportamiento verificable |
| EV-01 v0.1 | PT3.1 | PT3.2 y fases posteriores | Identificadores, procedencia, límites y brechas conciliados |
| PG-01 v0.1 | PT4.1 | PT4.2 | Protocolo, entradas, estados, comparación, resultados y trazabilidad |
| Integración editorial | SP2 | SP4 Learning | Parte I aceptada, objetivos y recursos versionados |

### 11.2. Archivos compartidos

Los siguientes activos requieren custodia explícita.

| Activo | Riesgo | Tratamiento recomendado |
|---|---|---|
| `web/astro.config.mjs` | Coincidencia entre F1 y F2 | Custodio único y entrega versionada |
| `web/src/content.config.ts` | Esquemas incompatibles | Contrato documental SP2 |
| `web/src/components/layout/` | Cambios concurrentes de navegación | Custodia inicial L1 |
| `web/src/styles/` | Regresiones transversales | Tokens compartidos y revisión integrada |
| `web/src/pages/index.astro` | Coincidencia Home–Playground | Montaje posterior coordinado |
| `web/package.json` y lockfile | Cambios de dependencias | Autorización específica |
| `web/playwright.config.ts` y Actions | Alteración del contrato de validación | Control independiente |
| Maestros y registros | Colisiones documentales | Consolidación coordinada por Dirección |

PT3.1 y la localización inicial de PT4.1 pueden trabajar sobre derivados documentales independientes, sin intervenir en los componentes de la Home.

La infraestructura común y las interfaces deben entregarse con revisión identificada antes de que los consumidores dependan de ellas.

---

## 12. Riesgos y preparación de los primeros paquetes

| Riesgo | Prioridad | Tratamiento |
|---|---|---|
| Checkout distinto del autorizado | Alta | Admisión independiente de cada sesión |
| Fichas con base y coordinación anteriores | Alta | Revisión derivada de EXEC-001 |
| Omisión de C16 | Alta | Conciliación de las 16 afirmaciones |
| Experimento Playground sin identificar | Alta | Localización y confirmación previa |
| `aria-prohibited-attr` | Alta | Corrección obligatoria en PT1.1 |
| Colisión de configuración Astro/Starlight | Alta | Custodio e interfaz compartida |
| Cobertura incompleta de la PoC editorial | Media | Contrastar preparación de capítulos 4–6 |
| Workflow fuera de la rama web | Media | Verificar despacho y candidato |
| Capacidad y duración provisionales | Media | Calibrar con retornos reales |
| Publicación institucional pendiente | Alta para publicación | Mantener decisión separada |

### Dictamen por paquete

| Paquete | Preparación técnica | Recomendación |
|---|---|---|
| **PT1.1** | Alta | Admisible tras aceptación del diagnóstico, actualización de ficha y autorización |
| **PT3.1** | Alta con discrepancia identificada | Admisible incorporando C16 y conciliando el alcance |
| **PT4.1** | Parcial | Admisible inicialmente para localización documental. Auditoría condicionada |
| **PT2.1** | Condicionada | Preparar su entrada cuando WEB-01 esté disponible |
| **F4 etapa 2** | Pendiente de predecesores | Mantener dependencia de Parte I aceptada |

---

## 13. Retorno contractual y cierre del reconocimiento

| Campo | Resultado |
|---|---|
| ID | TGCV-WEB-INIT-001 |
| Revisión del encargo | Prompt Inicial, blob `5220c0cac93a0d834f4cc99e4c8b102ae34751a7` |
| SHA base admitido | `2351bc8ce427b4de3b2c31fc46aed1037e5e0533` |
| SHA candidato | Sin candidato |
| Sesión | Codex Cloud, identificador estable de sesión no acreditado |
| Acuse | Encargo recibido y procesado |
| Intento | 1 |
| Diff | Ninguno |
| Escrituras y cambios Git | Ninguno |
| Instalaciones, builds y tests | NOT RUN |
| GitHub Actions | No despachadas |
| Publicación | Ninguna |
| Verificación documental y estática | Realizada |
| Integridad de EXEC-001 | 26/26 comprobaciones coincidentes |
| Integridad documental de LB0 | Manifiesto y referencias coincidentes |
| Horas humanas y agente reales | No medidas |
| Coste real | Desconocido |
| Trabajo técnico restante de INIT | Ninguno identificado dentro del alcance de lectura |
| Pendiente | Revisión, aceptación y persistencia autorizada por Dirección |

### Limitaciones del dictamen

El reconocimiento acredita estructura, configuración, referencias, integridad de los documentos comprobados y disponibilidad de activos. No acredita mediante ejecución el comportamiento del SHA web actual, la equivalencia del motor Full Chain, la totalidad de los expedientes científicos ni la futura integración editorial.

La revisión de planificación se ha realizado sobre las fichas y matrices del paquete original. No constituye una auditoría completa de las fórmulas del Excel.

El diagnóstico permanece en esta conversación. Su persistencia en GitHub requiere autorización independiente, conforme al mandato de solo lectura.

## Decisión propuesta a Dirección

**Aceptar TGCV-WEB-INIT-001 como diagnóstico técnico inicial de referencia**, incorporando H01–H06 como condiciones de preparación de los paquetes sucesores.

Mantener EXEC-001 v0.1 como instrumento provisional de planificación, conservar su original custodiado y adecuar las fichas operativas a las decisiones vigentes antes de su despacho.

La arquitectura de tres líneas concurrentes resulta técnicamente viable con las dependencias y reservas identificadas.

**F0 y PT0 permanecen cerrados. PT1.1, PT3.1 y PT4.1 permanecen sin iniciar.**

Fin del encargo de reconocimiento. Pendiente de aceptación de Dirección.