# Flujo de trabajo Codex
Estado: decisiones aprobadas y procedimiento de consolidación detallado pendiente PT0.5.8.
Clon independiente local, un paquete por rama, GitHub fuente de verdad. Auditoría primero, alcance y fuentes explícitos, implementación local, pruebas, revisión de diff, commit enfocado y push supervisado; verificar remoto. No main, force push, operaciones destructivas, publicación ni ampliación de alcance sin autorización.
Perfiles locales tgcv-audit (lectura, aprobación never) y tgcv-dev (escritura workspace, on-request); red deshabilitada y credenciales SSH/GH denegadas. No ampliar permisos permanentes para fuentes externas. AGENTS no sustituye sandbox. Consolidación GitHub separada. No Tiny Fish.
Autonomía: leer, implementar, refactorizar preservando comportamiento, probar y corregir dentro de paquete aprobado. Solicitar aprobación para dependencias, arquitectura, ciencia, cambios editoriales canónicos o alcance. Preservar cambios ajenos.
Libro: sincronización unidireccional reproducible desde ref editorial aprobada, registro de procedencia, fidelidad ES/EN, figuras, referencias, glosario, navegación y búsqueda; correcciones upstream; no publicar por sincronizar.
Persistencia incremental: actualizar documentos tras decisiones relevantes y paquetes cerrados, registrar commit y verificar remoto. Informe de cierre: alcance, archivos, pruebas, limitaciones, decisiones, pendientes y estado Git.

## Regla permanente de persistencia incremental — aprobada por el responsable
Cada conversación que produzca avances de análisis, decisiones, ampliaciones, correcciones o resultados de validación debe terminar con su persistencia en GitHub en los documentos afectados, sin diferirla a PT0.7 ni a otro punto de control futuro. Durante CD1, cada bloque de revisión del PDF se registra inmediatamente, incluso si el documento definitivo permanece en reconstrucción. Distinguir extracción comprobada, propuesta, decisión aprobada y pendiente; no declarar completitud por haber guardado un avance. Actualizar los documentos normativos afectados y el registro de decisiones; si la reconciliación aún no es posible, conservar el avance explícitamente como provisional con referencia a las páginas y tareas pendientes. Usar la rama autorizada, commits focalizados, comprobar la referencia remota y recuperar los archivos escritos. Si falla la persistencia, comunicarlo como bloqueo y no avanzar como si estuviera consolidado. No implica autorización de merge a main, despliegue ni publicación de datos privados.

## Bloque B01 — arquitectura y ciclo original (PDF pp. 1–4)
Codex CLI en carpeta clonada; trabajo local y consolidación GitHub. Sincronizar cambios antes de iniciar; ramas limpias por fase/subproyecto o paquete, commits focalizados; nunca cambios masivos directamente en main. Rama de integración strategy/tgcv-web-master. Nombres propuestos, no ramas creadas: web/sp1-navigation, web/sp2-starlight-content, web/sp3-scientific-evidence, web/sp4-interactive-experiences. Ejemplos SP1: web/sp1-shared-layout, web/sp1-explora, web/sp1-investiga, web/sp1-aprende, web/sp1-experimenta, web/sp1-conecta. No crearlas anticipadamente; partir del último estado consolidado y evitar divergencia prolongada.
Ciclo original de nueve pasos: 1 sincronizar base; 2 especificar alcance, fuentes y aceptación; 3 crear rama limpia; 4 implementar con Codex leyendo instrucciones y código; 5 compilar, comprobar y probar; 6 revisar localhost:4321 escritorio y móvil; 7 iterar hasta aceptación; 8 commit, push y revisión de integración; 9 actualizar maestros y verificar GitHub. La regla posterior CD1-PERSIST-001 añade persistencia por conversación, sin esperar al paso 9; no elimina validación ni autorización de integración. AGENTS raíz versionado y reglas web específicas; GitHub limpio y actualizado. No duplicar maestros: capa de gestión que los referencia.

## B02 — Niveles de instrucciones (p.9)
Tres niveles: AGENTS raíz permanente (principios TGCV y reglas repositorio); web/AGENTS permanente (arquitectura web, diseño y Astro); prompt temporal de paquete (objetivo, alcance y aceptación). No concentrar todo en un prompt gigantesco; recuperar fuentes mediante mapa autorizado. Requisitos raíz recuperados: GitHub fuente de verdad; no trabajar directamente en main; respetar documentación científica y decisiones aprobadas; identificar fuentes vigentes antes de editar; históricos no normativos; no modificar fuera de alcance. Continuación de AGENTS en página 10 pendiente. Por página SP1: recuperar histórico, seleccionar información clave, construir propuesta editorial nueva, aprobar, diseñar composición, implementar con Codex; no traslado automático de textos históricos. Codex automatiza inventarios, comprobaciones y preparación de artefactos SP3; interpretación científica bajo control del responsable y revisión coordinada.

## B03 — Requisitos AGENTS y sincronización (pp.10–14)
Completar reglas raíz de B02: no presentar funcionalidades/conclusiones no verificadas como validadas; no commits, push, fusiones ni publicaciones sin autorización; informar discrepancias, bloqueos y decisiones pendientes; mantener trazabilidad. web/AGENTS: único Astro con Starlight; reutilizar tokens, estilos y componentes; IBM Plex Sans; TG #176B78, CV #9C542F, fondo #F7F7F4, superficies #E9ECE9, texto #242B31; Home aprobada referencia; ES/EN; redacción clara, breve, no innecesariamente académica; semántica, teclado, contraste, responsive; compilación obligatoria antes de cerrar implementación; actualizar maestros ante cambios aprobados. Revisar web/AGENTS existente y conservar instrucciones válidas, no sustituir sin revisión. Estas reglas se trasladarán a ambos AGENTS durante su reconstrucción.
Auditoría directa GitHub sin Tiny Fish. Procedimiento histórico PT0.1 (referencia, no ejecutar ahora): desde raíz local autorizada, git status -sb; git branch --show-current; git log -1 --oneline; git fetch origin; git log -1 --oneline origin/strategy/tgcv-web-master; git rev-list --left-right --count HEAD...origin/strategy/tgcv-web-master. Fetch actualiza referencias, no archivos de trabajo ni fusiona. Si limpio, rama correcta, 0 ahead y sin divergencia: git pull --ff-only origin strategy/tgcv-web-master; repetir status/log/rev-list y ls -la 06_WEB/ y 06_WEB/archive/2026-12-04/. No crear rama innecesaria ni tocar main. Resultado histórico verificado en p14: fast-forward 34461caed a ff23f832e, 0/0, limpio. Compilación todavía pendiente en este punto histórico.

## B05 — Reglas permanentes de fuentes (p.24)
Incorporar a AGENTS: acceso solo lectura datos experimentales originales; no modificar, eliminar ni reorganizar artefactos históricos; no carga masiva datos locales a Git; no repetir experimentos sin autorización; no inventar resultados, hashes, referencias ni enlaces descarga; no publicar datos/artefactos sin verificar permisos; registrar discrepancias manuscritos/resultados materiales; separar activos científicos/divulgativos. Licencias y contribución requieren aprobación responsable. Migración Full Chain equivalente antes de evolución, conservar Python, auditar JS existente, no framework adicional injustificado. Value Explorer desarrollo nuevo, caso documentado, no buscar motor inexistente. Acceso controlado por fuentes autorizadas, no fusionar ramas completas.

## DEC-SP4-INTEGRATED-001 — Corrección expresa del responsable, posterior a B05
Vigente y prevalente sobre formulaciones anteriores y sobre cualquier recuperación posterior del PDF que las reproduzca. Un único demostrador con flujo integrado que recorre la cadena completa TGCV y simultáneamente las fases del marco VALUE. Full Chain aporta el motor del sistema modelado: construcción de transformaciones accesibles, selección de trayectorias y operaciones de la cadena. VALUE estructura el recorrido metodológico y las interacciones de usuario, por ejemplo introducción de criterios de valor y evaluación de alternativas. Value Explorer designa la capacidad de interacción a desarrollar desde el marco VALUE, no una aplicación ni un segundo motor independiente que se conectará después. El caso documentado de la clínica no es fuente de requisitos ni base de desarrollo. No exigir localizar su ruta como condición de SP4. Mantener el inventario histórico como antecedente, no como autoridad funcional. Auditar el motor existente, preservar Python y verificar equivalencia antes de evolución. Diseñar conjuntamente flujo, estado, contratos e interfaz; correspondencia exacta entre fases VALUE y operaciones TGCV, reparto de cálculos, criterios y arquitectura técnica pendientes de análisis de fuentes canónicas y aprobación. No inventar fases ni afirmar equivalencia científica. Playground Home sigue siendo experiencia breve diferenciada, no segundo demostrador completo.

Codex debe analizar marco VALUE y Full Chain conjuntamente, no diseñar dos aplicaciones ni derivar requisitos del caso clínico. Incorporar esta regla a AGENTS e Initial Prompt definitivos.

## B06 — Acceso local y referencia técnica (pp.25–29)
Único entorno activo TGCV-web; consulta selectiva solo lectura demás raíces autorizadas; resto perfil excluido. Configuración rutas no versionada; instrucciones en Local Sources Configuration Guide. Inventario material dirigido SP3, no búsqueda masiva ni descompresión/hash indiscriminado PT0.3. Stratus referencia opcional Vitest/ESLint/calidad, no sustitución proyecto, importación automática dependencias/diseño ni atribución licencias. No confundir política documental con permisos efectivos, verificar en PT0.5.

## B07 — Borradores completos AGENTS (pp.30–34)
Tres niveles: raíz permanente gobernanza/Git/fuentes; web permanente arquitectura/diseño/validación; ficha temporal por paquete (objetivo, alcance, fuentes, entregables, aceptación). No volcar plan completo en AGENTS. Inglés técnico para instrucciones, español planificación. Autonomía dentro del paquete: lectura autorizada, análisis, implementación, pruebas y corrección; cambios diseño, dependencias significativas, alcance, experimentos y publicación requieren aprobación. Texto original recuperado abajo, normalizado Markdown; no activar todavía. Sección web 10 corregida por DEC-SP4-INTEGRATED-001; original marcado histórico. Revisar servidor y aprendizaje con bloques posteriores.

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

---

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
## 8. Learning and Starlight
Preserve reviewed Transformational Value chapters.
Adapt presentation, navigation, references and technical formatting without unnecessary editorial changes.
Support progressive reading, contextual navigation, search, glossary access and cross-references.
Maintain the distinction between TGCV, Transformational Value, VALUE and the proposed software ecosystem.
Do not create a second independent production website for learning content.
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
### Value Explorer — superseded original wording, retained for provenance only
Treat Value Explorer as new software development based on the authorized use case and VALUE methodological documentation.
Do not assume an existing implementation.
Maintain methodological traceability and explicit assumptions.
Design integration with Full Chain without conflating transformation analysis and value assessment.
### Replacement under DEC-SP4-INTEGRATED-001 — governing draft
Design a single integrated TGCV demonstrator covering the complete TGCV chain and following the phases of the VALUE framework. Full Chain supplies the transformation engine for the modeled system, including accessible transformations and trajectory selection. Develop VALUE-guided user interactions, including value criteria and alternative assessment, within the same experience. Do not design a separate Value Explorer application or independent engine to connect later. Do not derive requirements from the clinic case. Preserve methodological traceability, explicit assumptions and distinctions between transformation analysis and value assessment. Design the shared flow and state jointly. The exact correspondence between VALUE phases and TGCV operations requires a later approved functional design. Do not assume an existing Value Explorer implementation.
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
`astro dev --background`
Manage the background server with:
`astro dev status`
`astro dev logs`
`astro dev stop`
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

## B08 — Responsabilidades y sincronización (pp.35–39)
Responsable: dirección, aprobación estratégica/científica/editorial y aceptación. ChatGPT: planificación, preparación paquetes, análisis, revisión, seguimiento. Codex CLI: inspección, desarrollo local, pruebas, correcciones, consolidación autorizada. GitHub: memoria persistente, documentación, código, decisiones, trazabilidad, continuidad entre sesiones. Ficha operativa diez campos en Work Packages.
Circuito editorial original: 1 identificar capítulos nuevos/actualizados; 2 comprobar aprobación; 3 recuperar contenidos/recursos a referencia Git concreta; 4 adaptar rutas, referencias, metadatos y formatos técnicos; 5 actualizar navegación e índices Starlight; 6 validar contenido aprobado intacto; 7 informe cambios y solicitar aceptación antes consolidar. Auditar/reutilizar PoC. Unidireccional, correcciones upstream. AGENTS no sustituye permisos técnicos.
### Sustitución íntegra sección 8 web/AGENTS.md (p38; prevalece sobre B07)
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
### Adición a sección 8 raíz AGENTS.md (p38)
#### Editorial source independence
Independent editorial projects retain authority over their canonical content.
Website integration must preserve approved editorial material and maintain explicit source provenance.
Do not create competing editable versions of canonical documents.
Editorial corrections must be made in the authoritative editorial source and subsequently integrated through the approved synchronization workflow.

## PT0.5 — perfiles previstos (p39)
Auditoría: inspección sin modificaciones; Desarrollo: escritura controlada TGCV-web; Recuperación activos: lectura selectiva fuentes experimentales; Consolidación: operaciones Git expresamente autorizadas. Separar lectura/escritura/red, no perfil ilimitado. Verificar aislamiento y aprobaciones reales en instalación; AGENTS reglas comportamiento no control técnico. Perfiles conceptuales, no configuración ejecutada.

## B09 — Procedimientos históricos de entorno y autenticación (pp.40–44)
Todos los comandos siguientes son registro histórico, NO instrucciones para ejecutar ahora. Desde raíz WEB: uname -r; lsb_release -ds; for TOOL in git node npm codex gh python3 rg jq; do if command -v "$TOOL" >/dev/null 2>&1; then "$TOOL" --version 2>&1 | head -n 1; else printf '%s: NO INSTALADO\\n' "$TOOL"; fi; done; npm config get prefix; git status --short --branch; git log -1 --oneline. Desde web/: npm pkg get scripts; npm ls --depth=0. Auditoría sin instalación, cambios de archivos/rama, experimentos ni credenciales.
Instalación histórica autorizada: sudo apt update; sudo apt install -y gh ripgrep jq; npm install -g @openai/codex@latest (sin sudo por NVM). Verificar codex --version, gh --version, rg --version | head -n 1, jq --version, git status --short --branch. No repetir automáticamente ni actualizar versiones.
Autenticaciones independientes: Codex con cuenta ChatGPT, no clave API para flujo; GitHub CLI para operaciones GitHub. codex login inicial falló apertura navegador; cancelar Ctrl+C; codex login --device-auth; habilitar inicio dispositivo en seguridad cuenta cuando solicitado, abrir manualmente dirección indicada, introducir código temporal sin compartirlo; codex login status devolvió Logged in using ChatGPT. No reinstalar ni modificar Windows sin diagnóstico. gh auth status; gh auth login --hostname github.com --git-protocol ssh --web; conservar SSH existente, seleccionar Skip si solicita subir clave. Verificación prevista gh repo view jcarmonabastida-pixel/TGCV --json nameWithOwner,viewerPermission,visibility. Navegador texto error gzip; se propuso BROWSER=/bin/false gh auth login --hostname github.com --git-protocol ssh --web --skip-ssh-key y luego mismo comando sin BROWSER; intentos históricos NO validados, no instrucciones vigentes, revisar p45 antes fijar procedimiento. Cancelar intento y regenerar código si expuesto; abrir manualmente https://github.com/login/device. No compartir códigos temporales, tokens, claves privadas ni URL completa de autenticación. No iniciar desarrollo antes comprobar permisos efectivos PT0.5.3.
