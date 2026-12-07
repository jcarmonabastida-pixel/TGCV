# TGCV — Guía de configuración de fuentes locales

## Reconciliación operativa cloud-first — 2026-12-07

DEC-PT0-CLOUD-001 — reconciliación operativa aprobada por dirección el 2026-12-07. Esta sección prevalece sobre prescripciones anteriores de ejecución local obligatoria; los resultados históricos y criterios de aceptación permanecen intactos. Cloud-first es arquitectura objetivo, no aceptación técnica. PT0 permite únicamente preparación del entorno Codex Cloud bajo autorización específica; Initial Prompt y desarrollo F1 reservados a Fase 1 autorizada. No amplía EXEC-004 ni autoriza publicación, cambios de producto o commits técnicos.

GitHub es autoridad para fuentes versionadas; recuperar referencias concretas sin cambiar rama activa ni fusionar ramas completas. SP1: base web y pruebas remotas disponibles parcialmente; suite a11y pendiente de traslado. SP2: libro y PoC localizados en Git, verificar recursos y aprobación editorial. SP3: expedientes Git y artefactos/datasets externos, disponibilidad parcial. SP4: código Git y distribuciones históricas, disponibilidad parcial. Las rutas locales inventariadas son referencias auxiliares, no accesos cloud ni permisos. Seleccionar activos por paquete, verificar procedencia, SHA256, licencia, confidencialidad y destino; preservar originales en lectura, transferir solo copias autorizadas, registrar referencia y verificar recuperación. No importar masivamente ni inventar disponibilidad.

La configuración local se conserva fuera de Git como respaldo auxiliar. No montar directorios personales ni credenciales en Cloud. El traslado selectivo requiere autorización y destino adecuado.


## Reconciliación operativa cloud-first — 2026-12-07

DEC-PT0-CLOUD-001 — reconciliación operativa aprobada por dirección el 2026-12-07. Esta sección prevalece sobre prescripciones anteriores de ejecución local obligatoria; los resultados históricos y criterios de aceptación permanecen intactos. Cloud-first es arquitectura objetivo, no aceptación técnica. PT0 permite únicamente preparación del entorno Codex Cloud bajo autorización específica; la ejecución del Initial Prompt y desarrollo F1 siguen reservados a Fase 1 autorizada. No amplía EXEC-004 ni autoriza publicación, cambios de producto o commits técnicos.

GitHub es autoridad para fuentes versionadas; recuperar referencias concretas sin cambiar rama activa ni fusionar ramas completas. SP1: base web y pruebas remotas disponibles parcialmente; suite a11y pendiente de traslado. SP2: libro y PoC localizados en Git, verificar recursos y aprobación editorial. SP3: expedientes Git y artefactos/datasets externos, disponibilidad parcial. SP4: código Git y distribuciones históricas, disponibilidad parcial. Las rutas locales inventariadas son referencias auxiliares, no accesos cloud ni permisos. Seleccionar activos por paquete, verificar procedencia, SHA256, licencia, confidencialidad y destino; preservar originales en lectura, transferir solo copias autorizadas, registrar referencia y verificar recuperación. No importar masivamente ni inventar disponibilidad.

La configuración local se conserva fuera de Git como respaldo auxiliar. No montar directorios personales ni credenciales en Cloud. El traslado selectivo requiere autorización y destino adecuado.


## 1. Modelo de trabajo

GitHub conserva autoridad documental, decisiones, versiones, código y trazabilidad. TGCV-web es el único entorno activo de desarrollo web, con escritura controlada. Datasets, artefactos, repositorios históricos y prototipos locales se consultan en solo lectura. Codex CLI consulta, reconcilia, implementa y valida; GitHub recibe cambios revisados, documentación actualizada y commits verificables. No sincronizar indiscriminadamente los repositorios ni duplicar datos dentro de TGCV-web.

## 2. Configuración de ubicaciones

Las ubicaciones describen el régimen previsto, no permisos efectivos. Audit: lectura autorizada, sin escritura; Dev: escritura limitada al clon TGCV-web. Ambos perfiles mantienen red de comandos deshabilitada. Las fuentes externas permanecen excluidas hasta autorización selectiva y nueva validación de aislamiento conforme a Technical Baseline §7.3 y Codex Workflow. Consolidación supervisada, no tercer perfil permanente.

| Ubicación relativa al perfil local | Destino | Régimen de acceso previsto |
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

Mantener rutas absolutas específicas del equipo fuera del control de versiones. Como convención portable propuesta, definir localmente BASE como raíz del perfil Windows accesible desde WSL, y usar rutas relativas de esta tabla. La guía no concede permisos efectivos por sí misma. Resto del perfil personal fuera de alcance; no conceder acceso indiscriminado.

## 3. Localización preliminar de activos

Comandos de referencia para WSL, basados en las búsquedas ejecutadas en la auditoría original; no es necesario repetirlas ahora. El primer bloque presenta una variante portable y corregida, no una transcripción literal de la ejecución histórica. Configurar BASE localmente antes de usarlos.

```bash
: "${BASE:?Configura BASE con la raíz local autorizada}"
find "$BASE/Downloads" -maxdepth 5 \( \
 -iname '*tgcv*' -o \
 -iname '*emp-1*' -o \
 -iname '*collegemsg*' -o \
 -iname '*rust*' -o \
 -iname '*c09*' -o \
 -iname '*c10*' -o \
 -iname '*dataset*' -o \
 -iname '*experiment*' -o \
 -iname '*artifact*' -o \
 -iname '*viatra*' -o \
 -iname '*mt4*' -o \
 -iname '*mt5*' \) 2>/dev/null | sort
find "$BASE" -mindepth 1 -maxdepth 1 -type d -printf '%f\n' | sort
```

En el comando histórico (PDF, p. 25), las alternativas `-iname` estaban unidas mediante `-o` sin paréntesis y se utilizaba la ruta absoluta local. La variante anterior agrupa los predicados para aplicar el límite de profundidad a todas las alternativas y usa BASE para no versionar rutas personales. No se ha ejecutado ni validado esta variante durante CD1. Búsqueda preliminar por nombres, puede omitir denominaciones genéricas. No verifica integridad.

```bash
for DIR in TGCV RUST SWIM TGCV-CANVAS-EVAL \
 TGCV-FullChain-demo-20261019 TGCV-learning-preview-20261201 stratus-tgcv-trial
do
 printf '\n--- %s ---\n' "$DIR"
 find "$BASE/$DIR" -mindepth 1 -maxdepth 1 \
 -not -name '.git' -not -name 'node_modules' \
 -printf '%y %f\n' 2>/dev/null | sort
done
```

Ambos bloques son de solo lectura y no ejecutan experimentos. Son referencias para operaciones supervisadas por el usuario, no instrucciones de ejecución automática por Codex. En particular, el listado de la raíz BASE y la inspección de RUST/ (frente a RUST/dataset/) reproducen el alcance de localización histórica y no autorizan acceso al perfil personal ni a raíces más amplias. Para ejecución futura limitar cada consulta a la ubicación específicamente habilitada; no repetir estos bloques completos ni interpretar BASE como permiso de acceso. La variante portable no ha sido validada durante CD1.

## 4. Activos identificados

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
| C10-S | C10S_TierA_diagnostic_audit_run_46104676103_v2.pdf | Informe de auditoría diagnóstica |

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

Otras carpetas candidatas por nombre: tgcv_cargo_probe/, tgcv_cargo_probe_c2/, tgcv_cargo_probe_c3/, tgcv_test/. Clasificación provisional; no ampliar permisos sin necesidad.

## 5. Estructuras observadas

TGCV/ contiene .github, .publish_sync, .staging_sync, .venv-ti001, 00_GOVERNANCE, 01_CORE, 01_SCIENTIFIC_CORE, 02_EXTERNAL_SCIENCE, 02_LITERATURE, 03_EMPIRICAL_VALIDATION, 03_EXPERIMENTS, 04_IMPACT_TRANSFER, 04_RMA, 05_ASSETS, 05_IMPLEMENTATION, 06_APPLICATIONS, 06_WEB, 07_CODE, 08_DATA_MANIFESTS, VROTAR, prototypes, los directorios TR131 e índices indicados y README.md, STATUS.md, CHANGELOG.md, CITATION.cff, .gitignore, _TI001_RUNTIME_ORIGIN_MAIN.tmp, gcm-diagnose.log y los tres archivos .crate. Los logs y temporales no son fuentes autorizadas por su mera presencia.

RUST/ contiene dataset/. SWIM/ contiene docker, docs, examples, libs, simulations, src, tools, .cproject, .gitignore, .nedexclusions, .nedfolders, .oppbuildspec, .oppfeaturestate, .project, Makefile, README-build-docker-img.md, README-source.md, README.md, license.txt y queueinglib.tgz.

TGCV-CANVAS-EVAL/ y TGCV-FullChain-demo-20261019/ contienen .github, 00_GOVERNANCE, 01_CORE, 01_SCIENTIFIC_CORE, 02_EXTERNAL_SCIENCE, 02_LITERATURE, 03_EMPIRICAL_VALIDATION, 03_EXPERIMENTS, 04_IMPACT_TRANSFER, 04_RMA, 05_ASSETS, 05_IMPLEMENTATION, 06_APPLICATIONS, 07_CODE, 08_DATA_MANIFESTS, prototypes, .gitignore, CHANGELOG.md, CITATION.cff, README.md y STATUS.md. CANVAS contiene además server.log. TGCV-learning-preview-20261201/ contiene esa estructura común más 06_WEB y VROTAR.

stratus-tgcv-trial/ contiene .agents, .astro, .claude, .cloudcannon, .cursor, .github, .vscode, dist, docs, public, scripts, src, tests, .gitattributes, .gitignore, .nvmrc, .prettierignore, .prettierrc, .stylelintrc.json, AGENTS.md, CLAUDE.md, CONTRIBUTING.md, LICENSE, README.md, astro.config.mjs, cloudcannon.config.yml, editor-live-sync.js, eslint.config.js, live-editing.js, package-lock.json, package.json, site-fonts.mjs, siteicon.png, tsconfig.json y vitest.config.ts.

Stratus contiene estructura Astro completa, pruebas, herramientas de validación, configuración editorial y documentación. Puede servir como referencia técnica opcional para PT0.5, especialmente Vitest, ESLint y controles de calidad. No sustituir el Astro existente, no incorporar automáticamente dependencias ni sistema de diseño y no confundir sus LICENSE y CONTRIBUTING.md con las licencias y normas TGCV. No es fuente normativa.

## 6. Inventario y acceso durante ejecución

PT0.3 identifica raíces y ubicaciones. SP3 realiza inventario material dirigido desde matriz vigente: vincular expediente, datos, resultados, artefactos, procedencia, identidad, integridad y permisos en Evidence Artifact Register. No calcular miles de hashes, descomprimir paquetes ni revisar todos los datasets durante F0. No repetir experimentos cerrados para recuperar información existente. No modificar, eliminar, reorganizar ni subir masivamente artefactos históricos. Verificar distribuciones Full Chain contra commits, contratos y pruebas antes de seleccionar referencia funcional. Identificación de ubicaciones concluida; verificación individual canónica pendiente.

Conforme a DEC-SP3-ARTIFACT-PUBLICATION-001, conservar originales locales en solo lectura. Si un artefacto seleccionado carece de destino público, preparar una copia verificada únicamente dentro del espacio autorizado, registrar correspondencia, integridad, permisos y destino conforme a Evidence Artifact Register, y solicitar autorización expresa antes de subirla a GitHub público o repositorio científico adecuado. Preferir repositorios científicos para grandes datasets y paquetes; reutilizar enlaces públicos versionados existentes. Para material restringido presentar resultados autorizados y limitaciones, nunca rutas locales. No ejecutar copias ni subidas durante CD1; la autorización de acceso local no implica autorización de publicación.

