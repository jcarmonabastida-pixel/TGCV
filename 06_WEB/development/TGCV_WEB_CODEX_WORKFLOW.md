# TGCV — Procedimiento de desarrollo con Codex

## Reconciliación operativa cloud-first — 2026-12-07

DEC-PT0-CLOUD-001 — reconciliación operativa aprobada por dirección el 2026-12-07. Esta sección prevalece sobre prescripciones anteriores de ejecución local obligatoria; los resultados históricos y criterios de aceptación permanecen intactos. Cloud-first es arquitectura objetivo, no aceptación técnica. PT0 permite únicamente preparación del entorno Codex Cloud bajo autorización específica; la ejecución del Initial Prompt y desarrollo F1 siguen reservados a Fase 1 autorizada. No amplía EXEC-004 ni autoriza publicación, cambios de producto o commits técnicos.

El paquete autorizado es la unidad de trabajo, independiente de dispositivo y sesión. Ciclo: (1) ChatGPT prepara objetivo, alcance, exclusiones, fuentes con referencias Git, dependencias, entregables y criterios; (2) dirección autoriza el paquete; (3) GitHub proporciona base consolidada y rama específica, nunca main; (4) Codex Cloud implementa, prueba y corrige autónomamente dentro del alcance; (5) GitHub Actions realiza validación independiente reproducible cuando esté autorizada; (6) ChatGPT y dirección revisan resultados técnicos, funcionales, visuales, editoriales y científicos; (7) consolidación Git autorizada, verificación remota, actualización de maestros y cierre. No presumir contexto compartido entre agentes: persistir ficha, decisiones, resultados y referencias. Autorizaciones de implementación, commit/push/integración y publicación son independientes. Supervisar por hitos, no por comandos.

Repositorio público verificado mediante metadatos GitHub: cualquier push puede exponer contenido. Mantener visibilidad existente; entorno Solo yo, red pública general deshabilitada, dominios de paquetes habilitados únicamente según necesidad autorizada, SSH deshabilitado, sin secretos ni puertos públicos. No equiparar instrucciones con controles efectivos. Sustituir perfiles CLI por capacidades remotas verificadas: auditoría de solo lectura y desarrollo limitado al paquete, aislamiento, mínimo privilegio, credenciales gestionadas sin exposición, operaciones Git supervisadas. No ampliar permisos automáticamente. Preview HTTP privada pendiente de verificar antes de uso. Material restringido requiere destino remoto autorizado separado; no crear repositorio ni cambiar visibilidad sin aprobación.

Entorno TGCV guardado según confirmación de dirección; configuración reportada por Codex, no validada independientemente: checkout /workspace/TGCV/web, referencia inspeccionada f895fb96157bc099631be00e564d44fd72e9baef; selector aún mostraba main, habilidad de inicio configurada, script de instalación pendiente. Seleccionar strategy/tgcv-web-master antes de operar, verificar estado/upstream/divergencia, preservar cambios; no resetear ni crear worktree salvo petición expresa. Node 22.23.5, npm 10.9.9, lockfile vigente, npm ci --engine-strict --strict-peer-deps --include=optional y npm run validate tras autorización; comprobar Chromium, Firefox, WebKit y bibliotecas compatibles, E2E puerto 4322, preview privada a verificar. No instalar nuevas dependencias ni cambiar versiones del proyecto. Suite web/tests/a11y ausente en revisión inspeccionada: trasladar de forma segura antes de acreditar accesibilidad. No dejar procesos activos en PT0.

Los procedimientos CLI, perfiles TOML y localhost descritos posteriormente son históricos o auxiliares, no prerrequisitos ordinarios de Cloud. Las referencias completas de AGENTS se mantienen sincronizadas con los archivos activos mediante la sección normativa cloud-first.


## 1. Entorno y responsabilidades

Trabajar con Codex CLI desde un clon completo independiente del repositorio GitHub TGCV en WSL, con metadatos Git propios en TGCV-web. La sustitución desde el worktree vinculado y restauración Astro están verificadas; pruebas finales Codex y limpieza completadas. Background nativo presenta timeout reproducible; alternativa nohup validada en PT0.5.4.1. Consultar Technical Baseline 7.4.1 para comandos ensayados; scripts npm de servidor en segundo plano pendientes; scripts de calidad consolidados en PT0.5.5. Consultar los siete pasos y controles de Technical Baseline 7.3 antes de utilizar el entorno definitivo. El proyecto Astro reside en web/ y la revisión local se realiza en http://localhost:4321.

La dirección del proyecto decide alcance, arquitectura, ciencia, contenidos, diseño y aceptación. ChatGPT prepara especificaciones, instrucciones y revisiones. Codex dispone de autonomía técnica dentro del paquete autorizado, pero no puede alterar por iniciativa propia decisiones conceptuales, científicas, editoriales o arquitectónicas aprobadas. GitHub conserva el estado consolidado; GitHub Actions verifica automáticamente cuando corresponda.


## Estado de consolidación PT0.5.5 — 2026-12-06

PT0.5.5: consolidación técnica verificada en GitHub, commit 2c704ccb7d7da6cd5127b9bd38d9261f2aa55900, rama strategy/tgcv-web-master. 21 archivos (15 modificados, 6 nuevos), 2913 inserciones y 269 eliminaciones. Validación local final aportada por usuario: Astro Check 19 archivos 0/0/0, ESLint y Prettier PASS, Vitest 8/8 (1,51 s), build 9,78 s, dos páginas y Pagefind; advertencias docs/i18n/site conocidas. Push y árbol limpio, divergencia 0/0 según salida local; cabecera, inventario y package.json recuperados directamente de GitHub. Nueve devDependencies exactas, validate secuencial estricto; test:watch confirmado por usuario. Instalación limpia final no repetida; dos extraneous residuales no se eliminan manualmente. No equivale a validación integral de navegador, accesibilidad o Codex. PT0.5.5.8 técnicamente completado; cierre formal en Development Progress tras reconciliación. PT0.5.6 requiere autorización expresa.

### Aplicación operativa de CD1-PERSIST-001

Al finalizar cada actividad o paso operativo, identificar todos los maestros e instrucciones afectados y actualizar sus secciones correspondientes con decisiones aprobadas, requisitos, procedimientos y resultados verificados. Development Progress es registro cronológico y punto de continuidad, no sustituto de los maestros. Distinguir estados propuestos, aprobados, implementados, verificados y pendientes. Persistir y verificar en GitHub los documentos afectados antes de declarar cerrada la actividad; informar de bloqueos de autorización o escritura. Mantener los documentos progresivamente, sin aplazar actualizaciones necesarias al cierre del paquete. La consolidación final verifica coherencia, no sustituye mantenimiento continuo. Evitar duplicaciones y preservar la función de cada documento. Mantener los límites de autorización vigentes.

## 2. Instrucciones y fuentes

| Nivel | Persistencia | Función |
| --- | --- | --- |
| AGENTS.md raíz | Permanente | Principios generales TGCV y reglas del repositorio |
| web/AGENTS.md | Permanente | Arquitectura web, diseño y desarrollo Astro |
| Prompt de cada paquete | Temporal | Objetivo, alcance y criterios de aceptación |

No concentrar todo el conocimiento en un único prompt. Utilizar el mapa de fuentes autorizadas para recuperar documentación necesaria por tarea. Las instrucciones generales deben exigir GitHub como fuente de verdad, prohibir trabajo directo sobre main, respetar documentación científica y decisiones aprobadas, identificar fuentes vigentes, no usar históricos como especificaciones normativas y no modificar archivos fuera del alcance autorizado.


Versionar las instrucciones permanentes en AGENTS.md en la raíz del repositorio. Codex debe leerlas junto con las instrucciones específicas de web/, los documentos maestros, el código existente y la especificación del paquete antes de actuar. El prompt inicial establece el contexto y solicita el análisis del repositorio. Las instrucciones particulares de cada paquete delimitan el trabajo autorizado.

### 2.1 Aplicación de las instrucciones permanentes

Los textos completos en inglés incluidos en este documento son las referencias autocontenidas aceptadas de AGENTS.md raíz y web/AGENTS.md, incorporadas en sus rutas efectivas en la rama CD1 durante CD1.4. CD1.5 y CD1.6 cerrados; integración y sincronización verificadas según Development Progress. PT0.7 conserva el cierre definitivo de F0. El mapa de fuentes autorizadas, el registro de artefactos, la guía de fuentes locales y Technical Baseline conservan los inventarios y procedimientos detallados. El web/AGENTS.md anterior fue revisado y sus instrucciones válidas integradas antes de sustituirlo.

### 2.2 Procedimiento de seguridad y transición entre perfiles

Antes de iniciar una sesión, comprobar que el perfil correspondiente ha superado las pruebas de aislamiento de Technical Baseline 7.3. Usar tgcv-audit para diagnóstico, tgcv-dev para implementación autorizada y consolidación Git supervisada separadamente. Los TOML completos, creación local, permisos 600 y pruebas de lectura, escritura y red están en Technical Baseline. La matriz objetivo de fuentes se encuentra en web/AGENTS.md incorporado en CD1.4, en su texto de referencia en este documento y en el mapa autorizado; los perfiles iniciales no habilitan fuentes externas. Registrar cualquier ampliación aprobada y repetir las pruebas antes de utilizarla. Al estado histórico de página 73, PT0.5.3 cerrado: ambos perfiles validados en sesiones exec, escritura audit denegada directamente, escritura dev confirmada, limpieza y Git 0/0 respecto a upstream local. En exec no interactivo se rechazan solicitudes de aprobación; utilizar TUI para revisión humana de solicitudes excepcionales, sin cambiar política ni activar revisión automática. Mantener respaldo original y configurar fuentes externas selectivamente cuando proceda.

### 2.3 Procedimiento de integración editorial continua

1. Identificar capítulos nuevos o actualizados en la rama editorial.
2. Comprobar su estado de aprobación.
3. Recuperar los contenidos y recursos asociados a una referencia Git concreta.
4. Adaptar automáticamente rutas, referencias, metadatos y formatos técnicos cuando sea necesario.
5. Actualizar la navegación y los índices de Starlight.
6. Validar que no se ha alterado el contenido editorial aprobado.
7. Generar un informe de cambios y solicitar aceptación antes de consolidar.

Evaluar la PoC existente antes de seleccionar el mecanismo de sincronización. Las reglas permanentes completas están en web/AGENTS.md, sección 8.

## 3. Ramas

La rama de integración web es strategy/tgcv-web-master. No trabajar sobre main ni integrarla sin decisión expresa.

Líneas de trabajo propuestas:
- web/sp1-navigation
- web/sp2-starlight-content
- web/sp3-scientific-evidence
- web/sp4-interactive-experiences

Cuando el alcance sea grande, crear ramas de paquete de menor duración; por ejemplo web/sp1-shared-layout, web/sp1-explora, web/sp1-investiga, web/sp1-aprende, web/sp1-experimenta y web/sp1-conecta. No crear todas anticipadamente. Cada rama debe partir del último estado consolidado al iniciar el paquete. Evitar ramas divergentes prolongadas y cambios masivos que mezclen trabajos independientes.

## 4. Ciclo obligatorio de cada paquete

Distinguir explícitamente comandos para ejecutar ahora de comandos informativos o de referencia. No solicitar ejecución de ejemplos de catálogo. Si se abre Codex audit accidentalmente sin tarea, salir con /exit o Ctrl+C dos veces.

Cada conversación con avances debe completar el ciclo: analizar el bloque o trabajo, identificar decisiones y requisitos, actualizar directamente los documentos afectados, persistir en GitHub, verificar referencia remota y contenido recuperado, e informar resultados y pendientes. No esperar a un hito futuro ni a completar un documento. Mantener explícito su estado de elaboración. Si falla la escritura, comunicar el bloqueo y no declarar consolidado el avance. La persistencia parcial no equivale a completitud. Aplicar durante CD1 y los cuatro subproyectos. Aplicar CD1 según Work Packages exclusivamente para recuperar y verificar el trabajo realizado. Su cierre no autoriza reanudar PT0.5.5 ni otro paquete; la continuación requiere decisión posterior del usuario. PT0.7 sigue siendo cierre definitivo de F0.

1. **Sincronización.** Comprobar la rama y el estado local, recuperar el estado vigente de GitHub y actualizar la base sin perder cambios locales.
2. **Especificación.** Definir objetivo, alcance, fuentes, entregables y criterios de aceptación. Resolver discrepancias y obtener autorización antes de implementar.
3. **Rama de trabajo.** Crear una rama limpia desde la base consolidada.
4. **Implementación.** Lanzar Codex dentro del repositorio local. Leer las instrucciones y fuentes aplicables; reutilizar el código y componentes existentes. Limitar los cambios al alcance autorizado.
5. **Validación técnica.** Ejecutar desde web/ `npm run build` y las comprobaciones y pruebas aplicables. Examinar los cambios y resolver errores antes de cerrar.
6. **Validación visual.** Ejecutar el servidor de desarrollo y revisar localhost:4321 en escritorio, tableta y móvil. Comprobar contenido, navegación, diseño, comportamiento y accesibilidad.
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
| Introducir cualquier dependencia o actualizar su versión | Requiere justificación y aprobación previa, conforme a PT0.5.4.3 |
| Modificar alcance | Requiere autorización |
| Ejecutar experimentos científicos | Requiere autorización |
| Publicar web | Requiere autorización |

Autonomía técnica dentro del alcance, no autonomía estratégica, científica o editorial. Las instrucciones completas siguientes son los textos de referencia aceptados e incorporados en CD1.4; se preservaron las instrucciones válidas del web/AGENTS.md anterior.

### Actualización operativa PT0.5.5 — 2026-12-06

Estado vigente: validación integrada `npm run validate` 5/5, ocho pruebas unitarias, modo interactivo confirmado por el usuario, regresión de artefactos sin diferencias y revisión de configuraciones e inventario favorables. Reglas permanentes de validación actualizadas en web/AGENTS.md (commit 75772318). Pendiente consolidación técnica supervisada; no autoriza otros paquetes ni ejecución del Initial Prompt. Consultar Technical Baseline y Development Progress para los controles y restricciones vigentes.

## Texto completo para AGENTS.md raíz

# TGCV — Repository Agent Instructions

## Current cloud-first operating rules for TGCV Web — DEC-PT0-CLOUD-001

These rules supersede earlier mandatory local execution, CLI profile and local network prescriptions for web work only. Historical controls remain evidence, not proof of cloud equivalence. WSL and CLI are optional auxiliary resources. During PT0 only explicitly authorized environment preparation is permitted; the Initial Prompt and Phase 1 development remain gated. Never expand EXEC-004.

Use the authorized work package as the unit of execution: ChatGPT prepares the specification; direction authorizes; GitHub supplies the consolidated base and dedicated branch; Codex Cloud implements and validates within scope; GitHub Actions provides authorized independent validation; ChatGPT and direction review; authorized Git consolidation and verified master updates close the package. Do not assume shared conversational context. Never develop on main. Separate implementation, commit/push/integration and publication approvals.

Verify effective remote isolation, read-only audit versus scoped development, least privilege and restricted network before real work. Instructions alone are not enforcement. Use private environment visibility, managed credentials without exposure, and verified private previews only. No automatic permission expansion, public previews or deployments. The repository is public; every push may expose content. Restricted material requires separately authorized remote storage. Local source paths are auxiliary inventory, not cloud access grants. Transfer only selected authorized verified copies; preserve originals and provenance. Do not create repositories or change visibility without approval.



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

For web scientific work, read the current Evidence-to-Claim Matrix through its canonical pointer on main: 00_GOVERNANCE/EVIDENCE_TO_CLAIM_MATRIX_CURRENT_POINTER.md and EVIDENCE_TO_CLAIM_MATRIX_CURRENT.md, following EVIDENCE_MATRIX_UPDATE_PROCEDURE_GL-07.md. Use Git references without switching the active development branch. Do not use the outdated web-branch matrix as authority. Preserve the closed bounded synthetic causal evidence and its approved conclusions. Consult current master decision locks rather than superseded historical material.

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
- Do not bulk-import local experimental data into Git.
- Do not publish data or artifacts without verifying permissions and availability.
- Never invent download links.
- Separate original artifact storage from public availability. Reuse verified versioned public links or publish only selected verified copies with explicit authorization; prefer suitable scientific repositories for large datasets and reproduction packages. Preserve originals, record provenance, integrity, correspondence and permissions, and disclose access limitations for restricted artifacts. Never expose local paths. Authorization to upload public artifacts is separate from website deployment authorization.
- Record discrepancies between manuscripts and material results.
- Keep scientific assets distinct from public explanatory assets.
- Treat Actions artifacts as subject to retention and preservation; do not assume availability.
- Do not decide licenses or contribution terms unilaterally.

Local source configuration must remain outside version control.

### Access control and least privilege

Use only verified, explicitly authorized technical permission profiles. Instructions do not replace sandbox enforcement. Do not use danger-full-access, automatically expand permissions, or use --add-dir to grant access to historical sources. Deny agent access to SSH credentials and GitHub CLI configuration. Keep personal directories outside authorized scope. Command network access must remain disabled in the web audit and development profiles; this does not disable Codex service connectivity. Do not use automatic approval of exceptional permissions. Require human authorization for exceptions and revalidate effective read, write and network restrictions after permission changes. Do not use unverified profiles for real work. Keep profile configuration outside Git with file mode 600. Remote Git operations requiring credentials must be performed separately under supervision.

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
- Obtain explicit authorization before committing, pushing or merging; development approval alone is insufficient.
- Start each package from the latest consolidated integration state; synchronize safely without losing local changes.
- Avoid long-lived divergent package branches and mixed-scope changes.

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

New architectural commitments, any new dependency or dependency update, scientific changes, changes to approved design or editorial decisions, and scope expansions require approval. Reading authorized sources, analyzing code and documentation, implementing approved work, running applicable technical checks and correcting defects within scope are autonomous only within verified permissions. Scientific experiments and publication always require explicit authorization.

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

Commit and push only according to the authorized workflow. Obtain applicable technical, functional, visual, editorial and scientific acceptance before closure; compilation alone is insufficient. Verify the accepted code and documentation in GitHub after authorized consolidation.

## 10. Publication and external actions

Development, pushing to GitHub and deployment require separate authorization. The TGCV repository was verified as public; pushing to any public branch exposes its contents even without website deployment. Keep SSH and GitHub credentials outside agent access. Perform remote Git operations under supervised authorization. Do not use unrestricted sandbox access or grant access to historical sources through --add-dir.

Development authorization does not imply publication authorization.

Do not deploy publicly, publish releases, expose private artifacts, change repository visibility or initiate external services without explicit authorization.

Do not transmit confidential information or local experimental data to unauthorized services.

## 11. Continuity

Maintain sufficient complete, self-contained documentation to allow a new Codex session to continue from GitHub without conversation memory. Record relevant decisions with rationale, approval status, scope and affected documents. Preserve full operational procedures, restrictions and acceptance criteria; do not replace them with summaries. Apply the latest approved decisions, identify superseded ones, and report any unavailable original information explicitly. Verify actual document content, not merely file existence.

Apply CD1-PERSIST-001 to web-related work: in each conversation that produces progress, identify decisions and requirements, update affected documents, persist changes in GitHub through the authorized supervised workflow, retrieve and verify remote content and references, and report results and outstanding issues. Do not defer persistence until package closure. If authorization is missing or persistence fails, report the blocker and do not claim consolidation. Partial persistence does not establish completeness. Maintain the current progress checkpoint together with the chronological record. This rule does not authorize commits, pushes or merges without explicit approval.

At the end of each activity or operational step, identify all affected master documents and operational instructions and update their relevant sections with approved decisions, requirements, procedures and verified results. Development Progress is the chronological record and continuity checkpoint, not a substitute for maintaining authoritative documents. Distinguish proposed, approved, implemented, verified and pending states. Persist and verify the affected documents in GitHub before declaring the activity closed; report any missing authorization or failed persistence as a blocker. Maintain documents progressively rather than deferring necessary updates to package closure. Final consolidation verifies coherence; it does not replace continuous maintenance. Avoid unnecessary duplication and preserve each document's purpose. Existing authorization boundaries remain in force.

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

## Current cloud-first operating rules for TGCV Web — DEC-PT0-CLOUD-001

These rules supersede earlier mandatory local execution, CLI profile and local network prescriptions for web work only. Historical controls remain evidence, not proof of cloud equivalence. WSL and CLI are optional auxiliary resources. During PT0 only explicitly authorized environment preparation is permitted; the Initial Prompt and Phase 1 development remain gated. Never expand EXEC-004.

Use the authorized work package as the unit of execution: ChatGPT prepares the specification; direction authorizes; GitHub supplies the consolidated base and dedicated branch; Codex Cloud implements and validates within scope; GitHub Actions provides authorized independent validation; ChatGPT and direction review; authorized Git consolidation and verified master updates close the package. Do not assume shared conversational context. Never develop on main. Separate implementation, commit/push/integration and publication approvals.

Verify effective remote isolation, read-only audit versus scoped development, least privilege and restricted network before real work. Instructions alone are not enforcement. Use private environment visibility, managed credentials without exposure, and verified private previews only. No automatic permission expansion, public previews or deployments. The repository is public; every push may expose content. Restricted material requires separately authorized remote storage. Local source paths are auxiliary inventory, not cloud access grants. Transfer only selected authorized verified copies; preserve originals and provenance. Do not create repositories or change visibility without approval.

For web work use the authorized checkout and integration reference strategy/tgcv-web-master; verify branch, status and upstream before operating, preserve unrelated changes and use a dedicated package branch for development. Do not create worktrees unless explicitly requested. Use Node 22.23.5 and npm 10.9.9, the existing lockfile and approved validation commands. Verify compatible browsers, server lifecycle, evidence recovery and private preview before acceptance. Missing accessibility tests are not a pass. Do not install or update project dependencies without authorization. No active processes at PT0 completion. See Technical Baseline and Codex Workflow for current gates.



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

Consult the development plan and authorized source map before starting each work package. Use the current canonical scientific matrix from main in read-only mode as specified in the repository instructions. Consult the current master decision locks. Do not automatically transfer historical page content: recover, select, propose editorial content, obtain approval, design and implement.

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

### Authorized local sources

The following is the target authorization matrix, not a grant of effective filesystem permissions. Use the local source configuration guide and authorized source map to locate specific assets; never synchronize entire historical repositories indiscriminately.

| Relative location | Audit | Development | Purpose |
|---|---|---|---|
| TGCV-web/ | Read | Read/write | Active web project |
| TGCV/ | Read | Read | Historical repository and research |
| Downloads/ | Selective read | Selective read | SP3/SP4 datasets, artifacts and distributions |
| RUST/dataset/ | Read | Read | SP3 Rust datasets |
| SWIM/ | Read | Read | SP3 simulation and source code |
| TGCV-CANVAS-EVAL/ | Read | Read | SP3/SP4 candidate evaluation |
| TGCV-FullChain-demo-20261019/ | Read | Read | Historical Full Chain |
| TGCV-learning-preview-20261201/ | Read | Read | SP2 learning preview |
| stratus-tgcv-trial/ | Optional read | Optional read | SP1/PT0.5 technical reference |
| SSH and GitHub credentials | Denied | Denied | Outside agent access |
| Other personal directories | Denied | Denied | Out of scope |

Initial profiles authorize only the web project, minimal system reads and NVM, not external sources. Add external sources selectively in read-only mode only after authorization and renewed isolation checks. Never write to historical repositories, datasets or canonical editorial sources. Stratus is an optional technical reference for Astro structure, Vitest, ESLint, validation, editorial configuration and documentation, not a normative source. Do not import its template, dependencies, design system, LICENSE or CONTRIBUTING.md automatically or treat them as TGCV governance.

## 4. Design system

Preserve the approved TGCV identity and existing Home implementation.

Use the shared design tokens and components.

Maintain:

- TG identity color: #176B78.
- CV identity color: #9C542F.
- IBM Plex Sans typography.
- Default background: #F7F7F4.
- Neutral surface: #E9ECE9.
- Primary text: #242B31.
- Secondary text: #59636B.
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
- Write clearly and concisely, without unnecessarily academic language.
- Maintain equivalent meaning and scientific scope.
- Preserve terminology consistently.
- Maintain equivalent navigation and page relationships.
- Set appropriate language metadata.
- Complete and obtain acceptance of PT1.1.1 shared bilingual infrastructure, PT1.1.2 English Home and PT1.1.3 integrated ES/EN validation before starting PT1.2. Preserve the approved Spanish Home, reuse components and styles, reconcile English copy with current Home Experience, and verify both language routes, language switching, responsive layout, accessibility and absence of regressions. Implement and obtain acceptance of each subsequent page in both languages before starting the next. Do not invent unavailable destinations or treat local acceptance as publication authorization.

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
- Update Starlight navigation, indexes and cross-references.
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

Validate each integration, generate a change report and request acceptance before consolidation into the web integration branch.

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

Apply DEC-SP3-ARTIFACT-PUBLICATION-001 and the Evidence Artifact Register: verify existing public links and versions, propose a public destination for selected local-only artifacts, preserve originals, and obtain explicit authorization before any public upload. Prefer scientific repositories for large datasets and packages. Record correspondence, integrity, permissions and link verification; disclose access limitations for restricted material. Do not expose local paths or assume Actions links are permanently public.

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

Structure the single guided user journey according to the phases of the VALUE methodological framework. Make the TGCV engine capabilities available at the appropriate points in that journey; users must not experience a transition between separate Full Chain and Value Explorer applications. Provide the interactions required by those phases, including context and purpose, value criteria, evaluation of alternatives and decision support. Value Explorer denotes interaction capabilities within this demonstrator, not a second engine or application. Do not assume an existing implementation.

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

Use npm as the package manager and npm ci for reproducible installations. Keep package-lock.json under version control. Preserve existing dependencies unless a technical justification supports a change. Obtain prior authorization for every new dependency and version update, including Astro and Starlight. Respect npm's optional dependency resolution. Use npm audit for security assessment; do not apply automatic fixes without authorization. Never manually modify node_modules. Limit global dependencies to environment tools. Maintain the validated Node and npm baseline.

Codex may inspect dependencies, analyze incompatibilities, perform authorized reproducible installations and propose improvements. Do not independently run npm update, npm audit fix, npm audit fix --force, npm prune, install new dependencies or change dependency versions. Local development authorization does not grant network access. Retain the seven optional WASM-related packages documented in Technical Baseline 7.4.2; do not remove them solely because npm reports extraneous. Preserve the lockfile. The exact cause of the classification remains unproven.

Preserve deterministic behavior where required by demonstrator contracts.

Keep implementation, configuration and content appropriately separated.

### Codex security profiles

Use tgcv-audit for read-only inspection and initial diagnosis; approval_policy is never. Use tgcv-dev only for authorized local implementation; approval_policy is on-request, with writes limited to the web project. Both profiles disable web_search and command network access, allow minimal system and NVM reads, and deny SSH and GitHub CLI configuration access. Maintain $HOME/.codex/tgcv-audit.config.toml and $HOME/.codex/tgcv-dev.config.toml outside Git with mode 600. Consult Technical Baseline section 7.3 for complete TOML and validation procedures. Verify effective restrictions, including real Codex sessions, before use. Do not expand permissions automatically. Launch from the project root using the verified profile: `codex --strict-config --profile tgcv-audit` for audit or `codex --strict-config --profile tgcv-dev` for development; both profiles have passed non-interactive real-session tests; interactive audit interface launch was reported by the user (source p. 85), without task execution evidenced; interactive development launch and effective interactive task execution remain to be verified separately before operational use. Non-interactive codex exec rejects approval requests. Use interactive TUI for human review of exceptional requests; do not switch to automatic review or change approval_policy to bypass rejection. Preserve the registered backup until explicitly authorized to remove it. Use supervised Git consolidation separately. Do not grant external source access until authorized and tested.

## 13. Development server

Use the existing Astro project and keep the development server bound to localhost. Use npm run dev for foreground development. The native Astro background launcher reproducibly times out in the tested WSL environment; do not modify Astro internals, dependencies or timeout to work around it. The validated alternative uses ASTRO_DEV_BACKGROUND=1 with nohup, the installed Astro entry point and .astro/dev.log redirection. Check that no server is active before launching; follow Technical Baseline 7.4.1 for the tested command and verify readiness, PID, localhost listener and HTTP response. Use native Astro dev status, logs and stop to manage the process; confirm port release after stopping. Do not expose the server to the network without authorization. Exit 143 after an intentional SIGTERM is expected. The root cause of the native launcher failure remains unproven.

Implement npm run dev:bg, dev:status, dev:logs and dev:stop in package.json only within a subsequently authorized technical work package to encapsulate this procedure. CD1 documentary consolidation does not authorize script implementation. Do not assume these scripts exist until implemented and validated. Preserve npm run dev, build and preview. Apply the dependency policy in section 12.

### Official Astro documentation

Full documentation: https://docs.astro.build

Consult these guides before working on related tasks:

- [Adding pages, dynamic routes, or middleware](https://docs.astro.build/en/guides/routing/)
- [Working with Astro components](https://docs.astro.build/en/basics/astro-components/)
- [Using React, Vue, Svelte, or other framework components](https://docs.astro.build/en/guides/framework-components/)
- [Adding or managing content](https://docs.astro.build/en/guides/content-collections/)
- [Adding styles or using Tailwind](https://docs.astro.build/en/guides/styling/)
- [Supporting multiple languages](https://docs.astro.build/en/guides/internationalization/)

## 14. Validation

Run the applicable checks defined in the Technical Baseline and the approved work package.

Run `npm run validate` from `web/` before requesting closure of an implementation task. The integrated validation command must execute type checking, linting, formatting verification, unit tests and production build in sequence.

Maintain strict validation. Do not suppress failures, bypass checks or silently remove or weaken failing tests.

Protect canonical documentation, editorial content and excluded artifacts from automated formatting. Respect the approved formatting scope and ignore configuration.

Introduce unit tests for actual functional requirements and relevant regression risks. Do not introduce artificial functionality solely to demonstrate testing capabilities.

Preserve approved behavior, content and design during refactoring. Verify regression equivalence where applicable.

Review the complete change set and resolve failures or report them for explicit decision.

Unit tests and successful compilation do not replace browser-based functional validation, accessibility checks or visual acceptance.

Use `npm run test:e2e` for functional browser tests in `tests/e2e/` and `npm run test:a11y` for accessibility tests in `tests/a11y/`. Keep these separate from Vitest and the integrated validate command. Use the shared Playwright configuration: Chromium, Firefox and WebKit across desktop 1440×900, tablet 768×1024 and mobile 390×844 CSS pixels; headless, one worker, zero retries, independent production preview on loopback port 4322, no server reuse. Keep generated reports and failure artifacts out of Git. Do not bypass missing tests or failures. WCAG 2.2 AA is the accessibility objective; automated checks do not certify conformance. Defer permanent visual baselines to PT0.6.

Review desktop, tablet and mobile layouts where applicable.

Do not report unexecuted checks as passed.

## 15. Publication

Use local development and authorized private previews.

Do not deploy or publish the website without explicit authorization. Local development, pushing to the public TGCV repository and deployment require separate authorization; a public branch is not a private preview.

Do not expose restricted research artifacts or personal filesystem paths.

## 16. Work package closure

Explicitly distinguish commands to execute now from informational or reference commands. Do not treat command catalogs as execution requests. Persist progress in GitHub during every conversation that advances the work, not at a future milestone or only when a document is complete. Analyze the work, identify decisions and requirements, update the affected documents directly, persist the changes, verify the remote reference and recovered content, and report results and pending items. Keep draft status explicit. Maintain the current Development Progress checkpoint together with the chronological record. If authorization is missing or writing fails, report the blocker and do not claim consolidation. Partial persistence does not establish completeness. Apply this rule throughout documentary consolidation and all four subprojects, within authorized branch and commit boundaries. GitHub is the source of truth, not conversation memory. Keep approved decisions, proposals and pending validations distinct. Do not claim implementation of designed-only features. Do not publish personal absolute paths, credentials or sensitive local configuration.

At the end of each activity or operational step, identify all affected master documents and operational instructions and update their relevant sections with approved decisions, requirements, procedures and verified results. Development Progress is the chronological record and continuity checkpoint, not a substitute for maintaining authoritative documents. Distinguish proposed, approved, implemented, verified and pending states. Persist and verify the affected documents in GitHub before declaring the activity closed; report any missing authorization or failed persistence as a blocker. Maintain documents progressively rather than deferring necessary updates to package closure. Final consolidation verifies coherence; it does not replace continuous maintenance. Avoid unnecessary duplication and preserve each document's purpose. Existing authorization boundaries remain in force.

Use an independent full local clone with its own Git metadata for TGCV-web, sharing the existing TGCV remote but not the historical repository's local Git metadata. Do not bypass sandbox restrictions to access linked worktree metadata. If Git fails due to external metadata, report the blocker and request supervised migration using Technical Baseline 7.3. Preserve the original worktree as a registered backup until Astro and both Codex profiles have been fully validated and explicit authorization to remove the backup has been obtained. Before moving a worktree, inspect ignored and untracked local assets, preserve non-regenerable resources, stop the development server and use git worktree move rather than a filesystem rename. If a move fails, stop, verify both directories and Git state, and resolve the blocker without sudo, forced moves or directory deletion. Move the verified independent clone to the final path only after confirming the backup is registered and the destination is absent. Do not alter unrelated worktrees, remote branches or historical prunable records. Verify Git operations and both security profiles in the final environment before development.

The web integration branch is strategy/tgcv-web-master. Use approved subproject or short-lived package branches from the latest consolidated state; do not create all branches in advance. Follow the nine-step workflow: synchronize safely, specify and obtain authorization, create a clean working branch, implement within scope, validate technically, review desktop, tablet and mobile locally, iterate, consolidate only after acceptance and explicit authorization, and close by updating affected masters and verifying remote state. Do not modify main.

Report implementation changes, source references, validation results, limitations, master-document updates and Git state.

Request review before closing a package when visual, editorial, scientific or strategic acceptance is required.


### PT0.5.6.4 — Resultado técnico verificado, consolidación pendiente (2026-12-06)

PT0.5.6.4: infraestructura Playwright/axe instalada localmente y verificada; consultar Technical Baseline y Work Packages para procedimiento y restricciones. No ejecutar sudo sin autorización específica ni descargar navegadores con --with-deps sin autorización. Mantener npm run validate estricto; scripts test:e2e y test:a11y aún pendientes. Arranque headless 3/3 y regresión 5/5 acreditados por salida local; no sustituye pruebas funcionales ni accesibilidad. Consolidación técnica pendiente de autorización.


### PT0.5.6.4 — Consolidación y cierre (2026-12-06)

Dirección autorizó expresamente commit/push y sincronización. Commit técnico e710bbc7ef531e45f2dfb67fae8af93d1249311b verificado directamente en GitHub: únicamente web/package.json y web/package-lock.json, 75 inserciones según salida local y diff remoto, dos devDependencies exactas y cinco registros nuevos; sin cambios de scripts ni versiones previas. Rebase sin conflictos, hashes 2/2, árbol limpio y divergencia 0/0 en el checkpoint técnico aportado. PT0.5.6.4 cerrado técnicamente; PT0.5.6 4/8 (50 %), PT0.5 5/8 (62,5 %). Siguiente .5 configuración, previa sincronización de estos cierres documentales. No se acredita aún prueba Home, axe ni operacionalización integral.


### PT0.5.6.5 — Configuración aprobada (2026-12-06)

Dirección aprueba arquitectura y secuencia PT0.5.6.5: tests/e2e y tests/a11y separados de Vitest; configuración compartida playwright.config.ts; matriz Chromium, Firefox y WebKit × escritorio 1440×900, tableta 768×1024, móvil 390×844 CSS px (9 combinaciones). Servidor gestionado por Playwright independiente del habitual; headless, ejecución serial inicial, cero reintentos, capturas y trazas en fallo, informes terminal y HTML local, artefactos excluidos de Git. Objetivo WCAG 2.2 AA sin certificación integral. Mantener npm run validate sin cambios; añadir test:e2e y test:a11y; evitar descubrimiento cruzado Vitest/Playwright. Sin referencias visuales permanentes hasta PT0.6. Secuencia: aprobación, configuración Playwright, separación de ámbitos, exclusiones, scripts, verificación y consolidación autorizada. Estado aprobado, no implementado.


### PT0.5.6.5 — Paso 2: configuración local (2026-12-06)

Configuración local Playwright creada: servidor preview de producción independiente en loopback 4322, build previo, sin reutilización, timeout servidor 120 s y prueba 30 s, forbidOnly. No iniciar servidor habitual para estas pruebas. ESLint/Prettier PASS; ejecución efectiva y consolidación pendientes. Consultar Technical Baseline.


### PT0.5.6.5 — Paso 3: separación de ámbitos (2026-12-06)

Mantener exclusiones predeterminadas Vitest mediante configDefaults.exclude y excluir tests/e2e/** y tests/a11y/**; Playwright reservado a ambos directorios. Configuración local verificada estáticamente y regresión unitaria 8/8; no afirmar aislamiento efectivo hasta pruebas reales.


### PT0.5.6.5 — Paso 4: exclusiones de artefactos (2026-12-06)

No versionar playwright-report/ ni test-results/. Ambos excluidos de Git, ESLint y Prettier; configuración local verificada, pendiente commit. Mantener fuentes de pruebas versionadas.


### PT0.5.6.5 — Paso 5: scripts npm (2026-12-06)

Scripts locales configurados: npm run test:e2e (playwright test tests/e2e/) y npm run test:a11y (playwright test tests/a11y/). Mantener validate existente. No usar pass-with-no-tests ni pruebas artificiales para declarar PASS. Ejecución real pendiente.


### PT0.5.6.5 — Control 6.3 y cierre de verificación (2026-12-06)

Control 6.3: salida local Astro Preview 7.4.14 listo en 84 ms, loopback 4322, HTTP 200; Chromium 159.0.8154.6, Firefox 159.0 y WebKit 27.2 conectividad HTTP 200 3/3 PASS. Cierre y liberación de puerto PASS, diff --check PASS, cuatro archivos técnicos previstos. Paso 6 cerrado: regresión integrada 5/5, reconocimiento proyectos 9/9, conectividad 3/3. PT0.5.6.5 6/7 (85,7 %); siguiente consolidación técnica y documental previa autorización de commit/push. No acredita gestión automática del servidor por Playwright, ejecución de matriz, aislamiento efectivo con pruebas reales, aceptación funcional, visual ni accesibilidad. Estos controles quedan pendientes en actividades correspondientes.


### PT0.5.6.5 — Consolidación técnica

Configuración técnica consolidada en e2c4b68b2745c6893740cb6082d2aa964fbba0f3, verificado directamente en GitHub: cuatro archivos previstos, scripts separados, validate intacto, matriz de nueve proyectos y exclusiones. Salida local: 55 inserciones/1 eliminación, lockfile intacto, hashes 4/4, rebase sin conflictos, push y divergencia 0/0. Configuración y conectividad verificadas; ejecución real de pruebas, aislamiento efectivo y gestión automática del servidor pendientes de PT0.5.6.6/.7. No acredita aceptación visual ni WCAG. Siguiente sincronización documental antes de iniciar PT0.5.6.6.


### PT0.5.6.6 — 5.3.4: verificación estática completada (2026-12-06)

Resultados locales aportados por dirección: V01–V08 PASS tras resolución de incidencias. Los 183 hints procedían de cuatro JS generados en playwright-report (91+66+14+12). tsconfig.json excluye dist, playwright-report y test-results, preservando strict e include; diff único autorizado, blob local abreviado e055b492a. Astro Check con artefactos presentes: 25 archivos, 0 errores/warnings/hints. ESLint/Prettier PASS, cinco huellas intactas, F38 descubierto 9/9 y matriz 369 (330 aplicables previstas, 39 exclusiones). Descubrimiento --list con reporter HTML configurado regeneró informe temporal (27 archivos ausentes y una huella distinta); copia histórica externa verificada íntegra mediante SHA256SUMS, 6.1 MB informe, 3.9 MB resultados, 40 KB pruebas, tres trazas Firefox. Git diff --check PASS, único archivo versionado modificado web/tsconfig.json y cinco pruebas nuevas. Procedimiento preventivo: para descubrimiento usar --list --reporter=json explícito, guardar salida fuera del repositorio; preservar informes/resultados antes de nuevas ejecuciones y verificar manifiestos. No restaurar informe temporal innecesariamente. 5.3.4 cerrado, 4/7 del control 5.3; siguiente 5.3.5 ejecución específica F38 9/9. Eficacia funcional pendiente, sin commit/push técnico autorizado.
