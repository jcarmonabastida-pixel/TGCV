# TGCV — Procedimiento de desarrollo con Codex

## 1. Entorno y responsabilidades

Trabajar con Codex CLI desde la copia local del repositorio GitHub TGCV en WSL. El proyecto Astro reside en web/ y la revisión local se realiza en http://localhost:4321.

La dirección del proyecto decide alcance, arquitectura, ciencia, contenidos, diseño y aceptación. ChatGPT prepara especificaciones, instrucciones y revisiones. Codex dispone de autonomía técnica dentro del paquete autorizado, pero no puede alterar por iniciativa propia decisiones conceptuales, científicas, editoriales o arquitectónicas aprobadas. GitHub conserva el estado consolidado; GitHub Actions verifica automáticamente cuando corresponda.

## 2. Instrucciones y fuentes

| Nivel | Persistencia | Función |
| --- | --- | --- |
| AGENTS.md raíz | Permanente | Principios generales TGCV y reglas del repositorio |
| web/AGENTS.md | Permanente | Arquitectura web, diseño y desarrollo Astro |
| Prompt de cada paquete | Temporal | Objetivo, alcance y criterios de aceptación |

No concentrar todo el conocimiento en un único prompt. Utilizar el mapa de fuentes autorizadas para recuperar documentación necesaria por tarea. Las instrucciones generales deben exigir GitHub como fuente de verdad, prohibir trabajo directo sobre main, respetar documentación científica y decisiones aprobadas, identificar fuentes vigentes, no usar históricos como especificaciones normativas y no modificar archivos fuera del alcance autorizado.


Versionar las instrucciones permanentes en AGENTS.md en la raíz del repositorio. Codex debe leerlas junto con las instrucciones específicas de web/, los documentos maestros, el código existente y la especificación del paquete antes de actuar. El prompt inicial establece el contexto y solicita el análisis del repositorio. Las instrucciones particulares de cada paquete delimitan el trabajo autorizado.

### 2.1 Requisitos de AGENTS.md raíz

- GitHub es la fuente de la verdad.
- No trabajar directamente sobre main.
- Respetar la documentación científica y las decisiones aprobadas.
- Identificar las fuentes vigentes antes de modificar contenidos.
- No utilizar documentos históricos como especificaciones normativas.
- No modificar archivos fuera del alcance autorizado.
- No presentar como validadas funcionalidades o conclusiones no verificadas.
- No realizar commits, push, fusiones ni publicaciones sin autorización.
- Informar de discrepancias, bloqueos y decisiones pendientes.
- Mantener la trazabilidad de los cambios.

### 2.2 Requisitos de web/AGENTS.md

| Área | Instrucción |
|---|---|
| Arquitectura | Un único proyecto Astro con Starlight |
| Diseño | Reutilizar tokens, estilos y componentes |
| Tipografía | IBM Plex Sans |
| Identidad TG | #176B78 |
| Identidad CV | #9C542F |
| Fondo | #F7F7F4 |
| Superficies | #E9ECE9 |
| Texto | #242B31 |
| Referencia visual | Home aprobada |
| Idiomas | Español e inglés |
| Redacción | Clara, breve y no innecesariamente académica |
| Accesibilidad | Semántica, teclado, contraste y responsive |
| Compilación | Obligatoria antes de cerrar tareas de implementación |
| Documentación | Actualizar maestros cuando cambie una decisión aprobada |

Revisar el web/AGENTS.md existente antes de sustituirlo e integrar sus instrucciones válidas. Preparar ambos archivos en PT0.4. El diagnóstico inicial debe ser contrastable mediante rutas exactas y resultados comprobables; no basta con pedir a Codex que lea el repositorio.

### 2.3 Lectura transversal de fuentes

Consultar las fuentes por rama, commit, ruta y vigencia conforme al mapa autorizado. La matriz científica debe consultarse mediante su puntero canónico en main, en lectura, aunque el desarrollo se realice sobre una rama derivada de strategy/tgcv-web-master. No utilizar la matriz desactualizada de web como autoridad ni fusionar ramas completas para recuperar información. No reabrir el experimento causal sintético cerrado ni modificar sus conclusiones.

### 2.4 Datos y artefactos científicos

- Acceso de solo lectura a los datos experimentales originales.
- No modificar, eliminar ni reorganizar artefactos históricos.
- No incorporar masivamente datos locales al repositorio Git.
- No ejecutar nuevamente experimentos sin autorización.
- No inventar resultados, hashes, referencias ni enlaces de descarga.
- No publicar datos o artefactos sin verificar sus permisos.
- Registrar las discrepancias entre manuscritos y resultados materiales.
- Mantener separados los activos científicos y los activos divulgativos.

Consultar registro de artefactos y mapa autorizado. No confundir autoridad científica con ubicación física. La disponibilidad de Actions depende de retención y preservación. Codex no decide licencias ni condiciones de contribución unilateralmente.

### 2.5 Acceso local controlado

| Ubicación relativa al perfil local | Destino | Acceso |
|---|---|---|
| TGCV-web/ | Todos los SP; único entorno activo web | Escritura controlada |
| Downloads/ | SP3 y SP4; datasets, artefactos, distribuciones | Búsqueda selectiva, solo lectura |
| TGCV/ | SP2, SP3 y SP4; repositorio histórico e investigación | Solo lectura |
| RUST/dataset/ | SP3; datasets Rust | Solo lectura |
| SWIM/ | SP3; simulación y código fuente | Solo lectura |
| TGCV-CANVAS-EVAL/ | SP3 y SP4; evaluación candidata | Solo lectura |
| TGCV-FullChain-demo-20261019/ | SP4; copia histórica Full Chain | Solo lectura |
| TGCV-learning-preview-20261201/ | SP2; publicación didáctica | Solo lectura |
| stratus-tgcv-trial/ | SP1 y PT0.5; prueba tecnológica Astro | Consulta opcional, solo lectura |

Consultar activos concretos, no sincronizar indiscriminadamente repositorios. Resto del perfil fuera de alcance; rutas personales no versionadas. PT0.3 identifica ubicaciones y SP3 verifica materialmente. Stratus contiene estructura Astro completa, pruebas, herramientas de validación, configuración editorial y documentación. Puede servir como referencia técnica opcional para PT0.5, especialmente Vitest, ESLint y controles de calidad. No sustituir el Astro existente, no incorporar automáticamente dependencias ni sistema de diseño y no confundir sus LICENSE y CONTRIBUTING.md con las licencias y normas TGCV. No es fuente normativa.

### 2.6 Diseño integrado SP4

El demostrador TGCV será único e integrado desde el diseño. Full Chain proporciona el motor del sistema modelado, espacio de transformaciones accesibles, exploración y selección de trayectorias y restantes operaciones TGCV. VALUE estructura el recorrido por sus fases y habilita interacciones de contexto, propósito, criterios de valor, evaluación de alternativas y decisiones. Value Explorer no es un segundo motor ni aplicación. El caso clínico queda excluido como fuente de requisitos. Diseñar conjuntamente interfaz, flujo, estado compartido y trazabilidad antes de desarrollar nuevas interacciones. La correspondencia exacta de fases VALUE y operaciones TGCV y el reparto de cálculos requieren diseño funcional posterior basado en fuentes canónicas. Preservar Python y verificar equivalencia antes de evolución. Playground introductorio diferenciado.

### 2.7 Integración editorial continua

1. Identificar capítulos nuevos o actualizados en la rama editorial.
2. Comprobar su estado de aprobación.
3. Recuperar los contenidos y recursos asociados a una referencia Git concreta.
4. Adaptar automáticamente rutas, referencias, metadatos y formatos técnicos cuando sea necesario.
5. Actualizar la navegación y los índices de Starlight.
6. Validar que no se ha alterado el contenido editorial aprobado.
7. Generar un informe de cambios y solicitar aceptación antes de consolidar.

Revisar los mecanismos de preparación de contenidos de la PoC Starlight del libro antes de elegir tecnología. No asumir que hay que crear una herramienta nueva. La sincronización es unidireccional desde strategy/transformational-value-learning hacia la representación derivada en Astro; las correcciones editoriales se realizan en la fuente original y se sincronizan después de aprobarse. No fusionar ramas editoriales completas. Integrar no autoriza publicar.

## 3. Ramas

La rama de integración web es strategy/tgcv-web-master. No trabajar sobre main ni integrarla sin decisión expresa.

Líneas de trabajo propuestas:
- web/sp1-navigation
- web/sp2-starlight-content
- web/sp3-scientific-evidence
- web/sp4-interactive-experiences

Cuando el alcance sea grande, crear ramas de paquete de menor duración; por ejemplo web/sp1-shared-layout, web/sp1-explora, web/sp1-investiga, web/sp1-aprende, web/sp1-experimenta y web/sp1-conecta. No crear todas anticipadamente. Cada rama debe partir del último estado consolidado al iniciar el paquete. Evitar ramas divergentes prolongadas y cambios masivos que mezclen trabajos independientes.

## 4. Ciclo obligatorio de cada paquete

1. **Sincronización.** Comprobar la rama y el estado local, recuperar el estado vigente de GitHub y actualizar la base sin perder cambios locales.
2. **Especificación.** Definir objetivo, alcance, fuentes, entregables y criterios de aceptación. Resolver discrepancias y obtener autorización antes de implementar.
3. **Rama de trabajo.** Crear una rama limpia desde la base consolidada.
4. **Implementación.** Lanzar Codex dentro del repositorio local. Leer las instrucciones y fuentes aplicables; reutilizar el código y componentes existentes. Limitar los cambios al alcance autorizado.
5. **Validación técnica.** Ejecutar desde web/ `npm run build` y las comprobaciones y pruebas aplicables. Examinar los cambios y resolver errores antes de cerrar.
6. **Validación visual.** Ejecutar el servidor de desarrollo y revisar localhost:4321 en escritorio y móvil. Comprobar contenido, navegación, diseño, comportamiento y accesibilidad.
7. **Iteración.** Corregir los resultados y repetir las validaciones afectadas hasta obtener aceptación.
8. **Consolidación.** Tras aceptación y autorización, crear commits de alcance coherente, subir la rama a GitHub y revisar su integración en strategy/tgcv-web-master. No confundir consolidación con autorización de publicación.
9. **Cierre.** Actualizar los documentos maestros cuando se aprueben cambios que les afecten, registrar el estado real del paquete y verificar que GitHub contiene el código y documentación aceptados.

Este ciclo es común a los cuatro subproyectos. No declarar un paquete cerrado por el mero hecho de que compile: requiere los criterios técnicos, funcionales, editoriales y visuales aplicables y la aceptación correspondiente.

## Ficha operativa y responsabilidades

| Campo | Función |
|---|---|
| Identificador | Fase, subproyecto y paquete |
| Objetivo | Resultado esperado |
| Alcance autorizado | Qué puede hacer Codex |
| Exclusiones | Qué no debe modificar |
| Fuentes | Documentos, código y artefactos autorizados |
| Dependencias | Paquetes previos necesarios |
| Entregables | Resultados concretos |
| Validación | Pruebas y comprobaciones |
| Aceptación | Condiciones de cierre |
| Consolidación | Rama, commits y documentación |

| Responsable | Función |
|---|---|
| Dirección | Decisiones estratégicas, científicas, editoriales y aceptación de resultados |
| ChatGPT | Preparación de paquetes, análisis de decisiones, revisión de resultados y seguimiento del plan maestro |
| Codex CLI | Inspección de fuentes, desarrollo local, pruebas, correcciones y consolidación autorizada |
| GitHub | Documentación, código, decisiones, trazabilidad y continuidad del proyecto |

Las sesiones de Codex deben poder ser independientes sin perder el contexto esencial.

## Arquitectura de instrucciones y autonomía

Nivel 1: AGENTS.md raíz, gobernanza, integridad científica, Git, permisos, fuentes y restricciones generales. Nivel 2: web/AGENTS.md, Astro, Starlight, diseño, idiomas, accesibilidad y validación. Nivel 3: ficha operativa por paquete, objetivos, alcance, fuentes concretas, entregables y aceptación. Mantener instrucciones permanentes relativamente compactas y estables; no introducir todo el plan maestro en AGENTS.md. Inglés técnico para ambos archivos, español para planificación y seguimiento.

| Actuación | Autonomía |
|---|---|
| Leer fuentes autorizadas | Autónoma |
| Analizar código y documentación | Autónoma |
| Implementar paquete autorizado | Autónoma |
| Ejecutar pruebas técnicas | Autónoma |
| Corregir errores dentro del alcance | Autónoma |
| Cambiar decisiones de diseño aprobadas | Requiere autorización |
| Introducir dependencias relevantes | Requiere justificación y aprobación |
| Modificar alcance | Requiere autorización |
| Ejecutar experimentos científicos | Requiere autorización |
| Publicar web | Requiere autorización |

Autonomía técnica dentro del alcance, no autonomía estratégica, científica o editorial. Las instrucciones completas siguientes son borradores operativos de PT0.4, pendientes de completar con decisiones posteriores antes de instalar en sus rutas definitivas. Preservar instrucciones válidas del web/AGENTS.md existente.

## Texto completo para AGENTS.md raíz

# TGCV — Repository Agent Instructions

## 1. Scope and authority

These instructions govern agent-assisted work in the TGCV repository.

GitHub is the authoritative source for scientific governance, canonical documentation, approved decisions and versioned implementation.

Consult the authorized source map and the current work package before making changes.

Historical documents, local repositories and experimental artifacts are complementary sources. They must not silently override canonical sources.

## 2. Scientific integrity

- Preserve the TGCV scientific Core and approved scientific decisions.
- Consult the current Evidence-to-Claim Matrix before preparing scientific content.
- Preserve the scope, limitations and evidentiary status of every scientific claim.
- Distinguish theoretical propositions, hypotheses, empirical evidence, synthetic evidence, methodological qualifications and illustrative examples.
- Do not reopen closed scientific investigations.
- Do not execute scientific experiments without explicit authorization.
- Never fabricate results, citations, datasets, hashes, provenance or validation outcomes.
- Do not present software prototypes as scientifically validated implementations unless explicitly supported by canonical evidence.

## 3. Authorized sources

Use the source map maintained under 06_WEB/development/ for web-related work.

Record source paths, branches, commits and document versions when relevant.

When sources conflict:

1. Identify the discrepancy.
2. Determine the applicable authority and approved decision.
3. Preserve the existing canonical material.
4. Escalate unresolved discrepancies before changing affected content.

Do not merge entire scientific or historical branches merely to retrieve individual assets.

## 4. Local experimental assets

Experimental datasets, results and artifacts may exist outside GitHub.

Use only explicitly authorized local locations.

- Treat historical repositories, datasets and experimental artifacts as read-only.
- Do not modify, relocate, delete or overwrite original experimental assets.
- Do not access unrelated personal directories.
- Do not commit machine-specific absolute paths, credentials or private configuration.
- Do not upload experimental datasets without authorization.
- Record provenance and integrity information when available.
- Distinguish located artifacts from verified artifacts.
- Report missing or inaccessible material without inventing substitutes.

Local source configuration must remain outside version control.

## 5. Git and branch discipline

- Never develop directly on main.
- Never merge into main without explicit authorization.
- Use the approved integration branch for the relevant project.
- Create dedicated working branches according to the approved development workflow.
- Inspect repository status before making changes.
- Preserve unrelated modifications.
- Do not use destructive Git operations or force pushes without explicit authorization.
- Do not merge unrelated branches.
- Keep commits focused, traceable and associated with the relevant work package.
- Verify remote state after authorized pushes.

## 6. Work package discipline

Before implementation:

- Read the applicable AGENTS.md files.
- Read the approved work package.
- Identify authorized sources and acceptance criteria.
- Inspect the existing implementation.
- Identify dependencies, risks and unresolved decisions.

Implement only the authorized scope.

Do not expand the work package or change approved strategic, scientific, editorial or architectural decisions without authorization.

## 7. Technical autonomy

Within an authorized work package, agents may:

- Inspect relevant files and code.
- Implement approved functionality.
- Refactor code when necessary and behavior is preserved.
- Execute authorized technical validation.
- Correct implementation defects.
- Improve maintainability without changing approved behavior.

New architectural commitments, significant dependencies, scientific changes and scope expansions require approval.

## 8. Documentation consistency

Approved changes must be reflected in the relevant master documents.

Do not unnecessarily rewrite previously reviewed or approved material.

Maintain consistency between implementation, documentation, source references and acceptance criteria.

Record decisions, unresolved issues and deviations from the approved plan.

### Editorial source independence

Independent editorial projects retain authority over their canonical content.

Website integration must preserve approved editorial material and maintain explicit source provenance.

Do not create competing editable versions of canonical documents.

Editorial corrections must be made in the authoritative editorial source and subsequently integrated through the approved synchronization workflow.

## 9. Validation and consolidation

Before requesting closure:

- Review the complete change set.
- Execute applicable validation checks.
- Report results and limitations.
- Confirm that no unrelated changes were introduced.
- Update the work package progress record.

Do not claim successful validation when checks have not been executed.

Commit and push only according to the authorized workflow.

## 10. Publication and external actions

Development, pushing to GitHub and deployment require separate authorization. The TGCV repository was verified as public; pushing to any public branch exposes its contents even without website deployment. Keep SSH and GitHub credentials outside agent access. Perform remote Git operations under supervised authorization. Do not use unrestricted sandbox access or grant write access to historical sources through --add-dir.

Development authorization does not imply publication authorization.

Do not deploy publicly, publish releases, expose private artifacts, change repository visibility or initiate external services without explicit authorization.

Do not transmit confidential information or local experimental data to unauthorized services.

## 11. Continuity

Maintain sufficient documentation for another agent or human contributor to resume work.

At the end of each work package, report:

- Completed work.
- Modified files.
- Sources consulted.
- Validation results.
- Decisions and deviations.
- Outstanding issues.
- Git branch and commit state.
- Recommended next work package.


## Texto completo para web/AGENTS.md

# TGCV Web — Development Agent Instructions

## 1. Project scope

Develop the TGCV website as a single Astro project with a shared design system.

The website combines public-facing research communication, structured learning content, scientific evidence dossiers and interactive demonstrators.

Repository-level AGENTS.md instructions also apply.

## 2. Authoritative web documentation

Consult the current master documents under 06_WEB/:

- TGCV_WEB_MASTER_BRIEF_v0.1.md
- TGCV_WEB_INFORMATION_ARCHITECTURE_v0.1.md
- TGCV_WEB_CONTENT_BLUEPRINT_v0.1.md
- TGCV_WEB_HOME_EXPERIENCE_v0.1.md
- TGCV_WEB_HOME_COPY_v0.1.md

Follow approved decision locks and current editorial authority.

Historical documents are reference material, not automatic implementation instructions.

Consult the development plan and authorized source map before starting each work package.

## 3. Architecture

Maintain one Astro project.

- Use Astro components and shared layouts for primary website pages.
- Use Starlight for structured learning, scientific documentation and evidence dossiers.
- Share identity, design tokens and navigation conventions.
- Maintain coherent bilingual routing.
- Prefer static generation where appropriate.
- Introduce client-side interactivity only where required.
- Avoid unnecessary frameworks and architectural duplication.

Do not replace the existing project with a new template.

## 4. Design system

Preserve the approved TGCV identity and existing Home implementation.

Use the shared design tokens and components.

Maintain:

- TG identity color: #176B78.
- CV identity color: #9C542F.
- IBM Plex Sans typography.
- Approved neutral surfaces and text colors.
- Consistent spacing and typography scales.
- Responsive layouts and accessible interactions.

Preserve the approved wordmark and descriptor composition.

Do not introduce decorative elements, illustrations, icons or animations without an identified design purpose and consistency with approved master documents.

## 5. Navigation and user experience

Follow the approved primary navigation:

- Explora.
- Investiga.
- Aprende.
- Experimenta.
- Conecta.

Maintain the approved Home section order.

Preserve the approved two-button Hero call to action.

Use text links for other calls to action unless an approved design specifies otherwise.

Do not introduce carousels or unnecessary interaction complexity.

Ensure navigation works on desktop and mobile, including dropdown menus and keyboard interaction.

## 6. Bilingual content

Support Spanish and English.

- Use natural editorial language in each language.
- Avoid literal translations and unnecessary anglicisms.
- Maintain equivalent meaning and scientific scope.
- Preserve terminology consistently.
- Maintain equivalent navigation and page relationships.
- Set appropriate language metadata.

Do not expose internal research identifiers unnecessarily in public-facing content.

## 7. Scientific communication

Use canonical scientific sources and the current Evidence-to-Claim Matrix.

Distinguish scientific evidence from educational illustrations and software demonstrations.

Preserve limitations and uncertainty.

Do not imply external validation, standard adoption, universal applicability or causal prediction without supporting evidence.

## 8. Learning, Starlight and continuous editorial integration

### 8.1. Independent editorial project

TRANSFORMATIONAL VALUE remains an independent editorial project, coordinated with the TGCV web development project.

The editorial project is responsible for:

- Book architecture and conceptual development.
- Chapter writing, translation and editorial review.
- Scientific review and content approval.
- Development of figures, references and educational resources.

The web project is responsible for technical integration, presentation, navigation, accessibility and authorized publication.

### 8.2. Single canonical editorial source

The canonical source of the book is maintained in the strategy/transformational-value-learning branch.

Each chapter and associated editorial resource must have a single canonical editorial source.

Content integrated into the Astro website is a derived representation, not an independent editable editorial version.

Do not modify canonical book content from the web development branch.

If editorial corrections are required, report them to the editorial project and integrate the corrected version after approval.

### 8.3. Continuous editorial integration

SP2 includes the development and maintenance of a reproducible editorial integration mechanism.

The integration mechanism must:

- Identify new and updated editorial content.
- Verify its approval status before integration.
- Retrieve content from an explicit Git reference.
- Preserve source provenance and version traceability.
- Integrate approved chapters, translations, figures, glossaries, references and educational resources.
- Apply only necessary technical transformations.
- Update Starlight navigation and cross-references.
- Detect editorial changes and integration discrepancies.
- Generate a validation and integration report.

Review and reuse the existing learning preview PoC and content preparation mechanisms where appropriate.

Do not introduce a new synchronization architecture without evaluating existing capabilities.

### 8.4. Editorial integrity

Preserve reviewed and approved Transformational Value chapters.

Adapt presentation, navigation, references and technical formatting without unnecessary editorial changes.

Validate that technical transformations preserve the meaning, structure, scientific scope and integrity of the approved source material.

Do not automatically integrate unapproved drafts or overwrite canonical editorial sources.

### 8.5. Learning experience

Support:

- Progressive reading.
- Hierarchical and contextual navigation.
- Chapter indexes.
- Search.
- Glossary access.
- Bibliographic references.
- Cross-references.
- Mathematical notation.
- Diagrams and educational resources.
- Equivalent Spanish and English learning experiences.

Maintain the distinction between TGCV, Transformational Value, VALUE and the proposed software ecosystem.

Do not create a second independent production website for learning content.

### 8.6. Integration and publication controls

Editorial synchronization must be unidirectional, from the canonical editorial source to the web representation.

Do not merge entire editorial branches merely to retrieve approved content.

Validate each integration before consolidation into the web integration branch.

Content integration does not constitute authorization for public publication.

Maintain the ability to integrate future approved chapters and resources independently of the initial website development cycle.

## 9. Scientific evidence dossiers

Build evidence dossiers from the approved evidence matrix.

For each dossier:

- Identify the supported claim.
- Identify canonical protocols, manuscripts and decisions.
- Locate relevant datasets and artifacts.
- Verify provenance and integrity where possible.
- Preserve the scientific interpretation and limitations.
- Distinguish public assets from restricted or unverified assets.

Do not publish original datasets or provide download links without verified availability and authorization.

Do not rerun closed experiments to populate website content.

## 10. Interactive demonstrators

### Full Chain

Audit the existing Python engine, browser implementation, contracts, fixtures and tests before migration.

Preserve the original implementation as a behavioral reference.

Establish functional equivalence before introducing functional extensions.

Keep accessible transformations, reachability, possible trajectories, concrete execution, outcomes and observer-contextual value assessment distinct.

Do not present the prototype as a validated implementation of the canonical scientific function or as a causal prediction engine.

### Integrated TGCV demonstrator and VALUE interaction

Build one integrated demonstrator, not two independent applications. Full Chain provides the transformation engine for the modeled system, construction of the accessible transformation space, exploration and selection of trajectories, and the remaining TGCV chain operations.

Structure the single guided user journey according to the phases of the VALUE methodological framework. Provide the interactions required by those phases, including context and purpose, value criteria, evaluation of alternatives and decision support. Value Explorer denotes interaction capabilities within this demonstrator, not a second engine or application. Do not assume an existing implementation.

Use canonical TGCV and VALUE sources. Exclude the fictional clinic case as a source of functional requirements.

Design the integrated experience jointly before developing new interaction capabilities. Maintain shared state and traceability across transformations, alternatives, decisions and value. Maintain methodological traceability and explicit assumptions. Do not conflate transformation analysis and value assessment.

The exact mapping between VALUE phases and TGCV operations and allocation of calculation responsibilities require a subsequent approved functional design based on canonical sources. Do not invent these mappings or treat the conceptual architecture as a final technical specification.

### Home Playground

Develop a lightweight interactive experience grounded in the accepted bounded synthetic evidence.

Preserve the distinction between scientific results and illustrative interaction.

Avoid implying that the Playground reproduces or extends the scientific experiment unless verified.

## 11. Accessibility and responsive design

Target WCAG 2.2 AA.

Validate:

- Semantic structure and heading hierarchy.
- Keyboard navigation and visible focus.
- Color contrast.
- Accessible names and labels.
- Responsive layouts.
- Reduced-motion preferences where applicable.
- Accessible interactive controls.
- Appropriate alternative text.

Do not rely exclusively on color to communicate meaning.

## 12. Dependencies and implementation quality

Use existing dependencies and shared components where practical.

Avoid introducing unnecessary frameworks or duplicated utilities.

Justify significant new dependencies before adoption.

Preserve deterministic behavior where required by demonstrator contracts.

Keep implementation, configuration and content appropriately separated.

## 13. Development server

When starting the development server, use background mode:

```bash
astro dev --background
```

Manage the background server with:

```bash
astro dev status
astro dev logs
astro dev stop
```

Use the existing project environment and approved development commands.

Avoid starting duplicate development servers.

Consult official Astro documentation when needed:

https://docs.astro.build

## 14. Validation

Run the applicable checks defined in the technical baseline and work package.

Include build validation, automated tests, type checking, accessibility checks and browser review where applicable.

Review desktop and mobile layouts.

Do not report unexecuted checks as passed.

Do not silently remove or weaken failing tests.

## 15. Publication

Use local development and authorized private previews.

Do not deploy or publish the website without explicit authorization.

Do not expose restricted research artifacts or personal filesystem paths.

## 16. Work package closure

Report implementation changes, source references, validation results, limitations, master-document updates and Git state.

Request review before closing a package when visual, editorial, scientific or strategic acceptance is required.

## Seguridad operativa de Codex

Dos perfiles técnicos y un procedimiento supervisado sustituyen los cuatro perfiles conceptuales iniciales:

- tgcv-audit: lectura autorizada, sin modificaciones ni ampliación automática de permisos.
- tgcv-dev: desarrollo local, escritura delimitada al proyecto y aprobación humana para operaciones excepcionales.
- Consolidación supervisada: operaciones Git revisadas y autorizadas, sin acceso ilimitado del agente.

AGENTS.md no sustituye controles técnicos. No utilizar acceso ilimitado. Comprobar lectura, escritura y red efectivas bajo WSL, incluidas rutas externas.

| Ubicación | Auditoría | Desarrollo |
|---|---|---|
| TGCV-web/ | Lectura | Lectura y escritura |
| TGCV/ | Lectura | Lectura |
| Downloads/ | Lectura selectiva | Lectura selectiva |
| RUST/dataset/ | Lectura | Lectura |
| SWIM/ | Lectura | Lectura |
| TGCV-CANVAS-EVAL/ | Lectura | Lectura |
| Full Chain histórico | Lectura | Lectura |
| Learning Preview histórico | Lectura | Lectura |
| Stratus Trial | Lectura | Lectura |
| Credenciales SSH y GitHub | Denegado | Denegado |
| Resto de directorios personales | Denegado | Denegado |

Matriz objetivo, no permisos ya comprobados. Las operaciones Git remotas con credenciales se realizan separadamente bajo supervisión. No modificar main, fuentes históricas, datasets ni fuentes editoriales desde el proyecto web. No autorizar despliegue público.

Separar autorización de desarrollo local, subida a GitHub y despliegue público. El repositorio TGCV fue verificado como PUBLIC con permisos ADMIN del usuario; cualquier subida a una rama pública expone su contenido. No proporcionar credenciales SSH o GitHub al agente; consolidar mediante operaciones supervisadas. No utilizar danger-full-access ni --add-dir para fuentes históricas. Las restricciones de AGENTS.md deben complementarse con permisos técnicos comprobados.

### Configuración local de seguridad

Los perfiles tgcv-audit y tgcv-dev se mantienen en $HOME/.codex/<perfil>.config.toml, fuera de Git y con permisos 600. Ambos deshabilitan web_search y red de comandos; auditoría usa approval_policy never y lectura del proyecto, desarrollo on-request y escritura del proyecto. Ambos permiten lectura mínima y NVM y deniegan SSH y configuración gh. Consultar los TOML completos y procedimiento de pruebas de Technical Baseline 7.3. No incorporar fuentes externas antes de autorización selectiva y comprobación de aislamiento. No utilizar perfiles para trabajo real hasta completar pruebas de sesiones reales.
