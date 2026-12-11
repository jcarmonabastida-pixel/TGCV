# TGCV — Guía de recuperación excepcional de fuentes auxiliares

## Índice

- [1. Modelo de trabajo](#1-modelo-de-trabajo)
- [2. Configuración de ubicaciones](#2-configuración-de-ubicaciones)
- [3. Localización preliminar de activos](#3-localización-preliminar-de-activos-referencia-histórica-no-ejecutar-en-bloque)
- [4. Activos identificados](#4-activos-identificados)
- [5. Estructuras observadas](#5-estructuras-observadas-inventario-histórico)
- [6. Inventario y acceso durante ejecución](#6-inventario-y-acceso-durante-ejecución)

Procedimiento de recuperación selectiva de activos que no estén disponibles en fuentes remotas autorizadas. Candidato de consolidación documental integral, 2026-12-09.

![Recuperación excepcional de fuentes auxiliares](figures/recuperacion-fuentes-auxiliares.svg)

## 1. Modelo de trabajo

La arquitectura B no convierte el entorno local en requisito: el relevo de informes se realiza entre GitHub Actions y Codex Cloud mediante revisión humana.

El entorno local se utiliza exclusivamente como respaldo o recurso auxiliar cuando sea estrictamente necesario, con autorización expresa, alcance mínimo y registro del resultado en GitHub. No es requisito ordinario de ejecución ni de aceptación.

GitHub conserva autoridad documental, decisiones, versiones, código y trazabilidad. Codex Cloud utiliza referencias Git y copias remotas seleccionadas y autorizadas por paquete. El equipo local conserva originales y respaldos auxiliares en solo lectura; no es requisito de ejecución. No montar directorios personales ni credenciales. Registrar procedencia, SHA256 cuando aplique, licencia, confidencialidad, destino y recuperación verificada antes de utilizar copias. Consultar Authorized Source Map, Source Inventory y Evidence Artifact Register.

### 1.1 Selección y recuperación por paquete autorizado

En los pasos 1–3 del modelo operativo, identificar el activo necesario y consultar primero las referencias de Authorized Source Map y Source Inventory. Buscar en TGCV y en las publicaciones científicas autorizadas; para evidencias restringidas consultar Evidence Artifact Register y TGCV-Evidence únicamente con acceso autorizado. Los artefactos temporales de Actions requieren identidad de ejecución, productor, SHA e integridad comprobados. Si la fuente remota es adecuada y recuperable, no acceder al equipo local. Si no lo es, documentar la carencia y solicitar autorización específica de recuperación local, con ruta, activo, finalidad y destino. Sin autorización, detener esa recuperación y comunicar el bloqueo.

**DEC-CLOUD-EXCHANGE-002.** TGCV-Exchange es el canal privado auxiliar de intercambio temporal bidireccional, acreditado para texto inocuo; preferir entrega nativa acreditada. TGCV-Evidence exclusivamente custodia permanente autorizada; TGCV autoridad canónica. La ficha delimita archivos, dirección, destino y límites. Confirmar privacidad, acceso mínimo y Actions deshabilitado (confirmación administrativa si API indisponible); detener ante falta de confirmación o integridad. Rutas únicas, origen, tamaño, SHA-256, manifiesto cuando proceda y commit; recuperar por commit y verificar bytes y rutas seguras. Sin secretos, sobrescritura, publicación, ejecución no autorizada ni ampliación de permisos. Clasificar al cierre; no eliminar automáticamente ni asumir borrado histórico. [Política de intercambio](https://github.com/jcarmonabastida-pixel/TGCV-Exchange/blob/f17cae82a5f9a71daf6ea2845d6d2ec8b7f9dda1/EXCHANGE_POLICY.md) y [custodia](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/blob/f1691655055b07c99a6c941e249e01b68cf99fa3/CUSTODY_POLICY.md).

La recuperación local es supervisada por Dirección, no una tarea automática de Codex Cloud ni de J02. Verificar identidad, procedencia, integridad, licencia y confidencialidad de la copia seleccionada. No transferir credenciales, logs personales ni directorios completos. La transferencia a un destino autorizado y la publicación pública son decisiones separadas. Verificar la recuperación remota antes de utilizar la copia en Cloud. No convertir una carencia de fuente en autorización de repetir un experimento.

## 2. Configuración de ubicaciones

Las ubicaciones siguientes son inventario auxiliar histórico, no rutas accesibles desde Cloud ni permisos efectivos. Auditoría remota de solo lectura y desarrollo limitado al paquete. Toda transferencia requiere autorización y comprobación de recuperación.

| Ubicación relativa al perfil local | Destino | Régimen de acceso previsto |
|---|---|---|
| TGCV-web/ | Respaldo auxiliar del proyecto web | Solo uso auxiliar autorizado |
| Downloads/ | SP3 y SP4; datasets, artefactos, distribuciones | Búsqueda selectiva, solo lectura |
| TGCV/ | SP2, SP3 y SP4; repositorio histórico e investigación | Solo lectura |
| RUST/dataset/ | SP3; datasets Rust | Solo lectura |
| SWIM/ | SP3; simulación y código fuente | Solo lectura |
| TGCV-CANVAS-EVAL/ | SP3 y SP4; evaluación candidata | Solo lectura |
| TGCV-FullChain-demo-20261019/ | SP4; copia histórica Full Chain | Solo lectura |
| TGCV-learning-preview-20261201/ | SP2; publicación didáctica | Solo lectura |
| stratus-tgcv-trial/ | SP1 y PT0.5; prueba tecnológica Astro | Consulta opcional, solo lectura |

Mantener rutas absolutas específicas del equipo fuera del control de versiones. Como convención portable propuesta, definir localmente BASE como raíz del perfil Windows accesible desde WSL, y usar rutas relativas de esta tabla. La guía no concede permisos efectivos por sí misma. Resto del perfil personal fuera de alcance; no conceder acceso indiscriminado.

## 3. Localización preliminar de activos (referencia histórica, no ejecutar en bloque)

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
| C10-S Tier A (antecedente) | C10S_TierA_diagnostic_audit_run_46104676103_v2.pdf | Informe diagnóstico histórico; contenido y relación exacta pendientes de comprobar. No es el artefacto confirmatorio Direct Z_T ni requisito para recuperarlo |

La evidencia confirmatoria C10-S Direct Z_T se recupera de la [Release permanente](https://github.com/jcarmonabastida-pixel/TGCV/releases/tag/c10s-direct-zt-confirmatory-evidence), `confirmatory.zip` y `preservation-audit.json`, según Source Inventory §7.3. No solicitar el PDF local para presentar esa evidencia.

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

## 5. Estructuras observadas (inventario histórico)

TGCV/ contiene .github, .publish_sync, .staging_sync, .venv-ti001, 00_GOVERNANCE, 01_CORE, 01_SCIENTIFIC_CORE, 02_EXTERNAL_SCIENCE, 02_LITERATURE, 03_EMPIRICAL_VALIDATION, 03_EXPERIMENTS, 04_IMPACT_TRANSFER, 04_RMA, 05_ASSETS, 05_IMPLEMENTATION, 06_APPLICATIONS, 06_WEB, 07_CODE, 08_DATA_MANIFESTS, VROTAR, prototypes, los directorios TR131 e índices indicados y README.md, STATUS.md, CHANGELOG.md, CITATION.cff, .gitignore, _TI001_RUNTIME_ORIGIN_MAIN.tmp, gcm-diagnose.log y los tres archivos .crate. Los logs y temporales no son fuentes autorizadas por su mera presencia.

RUST/ contiene dataset/. SWIM/ contiene docker, docs, examples, libs, simulations, src, tools, .cproject, .gitignore, .nedexclusions, .nedfolders, .oppbuildspec, .oppfeaturestate, .project, Makefile, README-build-docker-img.md, README-source.md, README.md, license.txt y queueinglib.tgz.

TGCV-CANVAS-EVAL/ y TGCV-FullChain-demo-20261019/ contienen .github, 00_GOVERNANCE, 01_CORE, 01_SCIENTIFIC_CORE, 02_EXTERNAL_SCIENCE, 02_LITERATURE, 03_EMPIRICAL_VALIDATION, 03_EXPERIMENTS, 04_IMPACT_TRANSFER, 04_RMA, 05_ASSETS, 05_IMPLEMENTATION, 06_APPLICATIONS, 07_CODE, 08_DATA_MANIFESTS, prototypes, .gitignore, CHANGELOG.md, CITATION.cff, README.md y STATUS.md. CANVAS contiene además server.log. TGCV-learning-preview-20261201/ contiene esa estructura común más 06_WEB y VROTAR.

stratus-tgcv-trial/ contiene .agents, .astro, .claude, .cloudcannon, .cursor, .github, .vscode, dist, docs, public, scripts, src, tests, .gitattributes, .gitignore, .nvmrc, .prettierignore, .prettierrc, .stylelintrc.json, AGENTS.md, CLAUDE.md, CONTRIBUTING.md, LICENSE, README.md, astro.config.mjs, cloudcannon.config.yml, editor-live-sync.js, eslint.config.js, live-editing.js, package-lock.json, package.json, site-fonts.mjs, siteicon.png, tsconfig.json y vitest.config.ts.

Stratus contiene estructura Astro completa, pruebas, herramientas de validación, configuración editorial y documentación. Puede servir como referencia técnica opcional para PT0.5, especialmente Vitest, ESLint y controles de calidad. No sustituir el Astro existente, no incorporar automáticamente dependencias ni sistema de diseño y no confundir sus LICENSE y CONTRIBUTING.md con las licencias y normas TGCV. No es fuente normativa.

## 6. Inventario y acceso durante ejecución

PT0.3 identifica raíces y ubicaciones. SP3 realiza inventario material dirigido desde matriz vigente: vincular expediente, datos, resultados, artefactos, procedencia, identidad, integridad y permisos en Evidence Artifact Register. No calcular miles de hashes, descomprimir paquetes ni revisar todos los datasets durante F0. No repetir experimentos cerrados para recuperar información existente. No modificar, eliminar, reorganizar ni subir masivamente artefactos históricos. Verificar distribuciones Full Chain contra commits, contratos y pruebas antes de seleccionar referencia funcional. Identificación de ubicaciones concluida; verificación individual canónica pendiente.

Conforme a DEC-SP3-ARTIFACT-PUBLICATION-001, conservar originales locales en solo lectura. Si un artefacto seleccionado carece de destino público, preparar una copia verificada únicamente dentro del espacio autorizado, registrar correspondencia, integridad, permisos y destino conforme a Evidence Artifact Register, y solicitar autorización expresa antes de subirla a GitHub público o repositorio científico adecuado. Preferir repositorios científicos para grandes datasets y paquetes; reutilizar enlaces públicos versionados existentes. Para material restringido presentar resultados autorizados y limitaciones, nunca rutas locales. No ejecutar copias ni subidas durante esta consolidación documental; la autorización de acceso local no implica autorización de publicación. Para custodia restringida utilizar TGCV-Evidence conforme a su política y autorización específica; TGCV es público. La realimentación automática no puede ampliar el alcance ni solicitar acceso a carpetas locales por sí misma.

La comprobación de continuidad de Source Inventory §12.1 localizó ocho rutas experimentales explícitas y confirmó la matriz v1.51. No acredita la identidad de todos los archivos locales desde septiembre. Mantener el inventario como punto de partida y verificar únicamente los activos requeridos por cada paquete SP3. Value Explorer no tiene código implementado; no buscarlo localmente. Para Learning consultar primero la fuente remota ya localizada. Fuente canónica editorial: [TV_INTERACTIVE_RESOURCES_SPECIFICATION.md](https://github.com/jcarmonabastida-pixel/TGCV/blob/f6d7638d675eed11900fb6b4a56f28d9c254bcda/05_ASSETS/TRANSFORMATIONAL_VALUE/learning-resources/interactive/TV_INTERACTIVE_RESOURCES_SPECIFICATION.md), rama strategy/transformational-value-learning, directorio 05_ASSETS/TRANSFORMATIONAL_VALUE/learning-resources/interactive/. Versión 1.0: TV-CE-001, TV-CE-002 y TV-CE-003 identificados y especificados; catálogo global y aprobación integral pendientes, sin código ejecutable recuperado ni implementación acreditada. Fijar revisión autorizada por paquete; SP2 autoridad editorial, SP4 implementación técnica.

[Original histórico íntegro](archive/2026-12-09/development/TGCV_WEB_LOCAL_SOURCES_CONFIGURATION_GUIDE.md). No se han ejecutado comandos locales ni transferencias en esta revisión. Candidato pendiente de auditoría exhaustiva y aceptación integral.

