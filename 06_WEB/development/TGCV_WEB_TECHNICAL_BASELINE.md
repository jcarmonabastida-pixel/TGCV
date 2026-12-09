# TGCV — Línea base técnica y visual

## Estado operativo de realimentación — LINUX-002 (2026-12-09)

RA04–RA06 vigentes. Etapa A: H.1 PASS sintético (R04, [run 48321191416](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48321191416), 18/18 controles, candidato `e3c9c84cf36f3b2bbe73bc4a0bdc3cca0d70928f`); Codex CLI 0.175.0, Bubblewrap de distribución y perfil AppArmor específico, sin relajación global. H.2 custodia permanente verificada en [TGCV-Evidence](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/tree/ac339be1285b0f6cba9ff8d579fdb6beb8222c10/06_WEB/PT0/PT0-FEEDBACK-LINUX-002). H.4 pendiente. B requiere autorización propia para cuatro jobs Ubuntu sin API; C requiere acreditar P01–P08, inferencia API y escritura remota restringida. DIAG-003 suspendido; custodia del parche anterior no verificada. PT0 abierto, F1 no autorizado. Consultar Plan Maestro y Development Progress para continuidad; ninguna autorización histórica se reactiva.

### Antecedente histórico: bloqueo inicial de checkout (superado para LINUX-002; no ejecutar)

RA04–RA06 permanecen aprobados. Agente auxiliar objetivo: Codex CLI no interactivo con Bubblewrap y perfil AppArmor específico, en runner Ubuntu 24.04; Landlock heredado descartado. Resultado LINUX-002: **viabilidad documental favorable, preparación del candidato BLOCKED por checkout incorrecto**. Codex encontró checkout limpio en rama `work`/SHA `6d0c02b02fd1095ed309533a5798d76f0b5fa88e`, mientras rama autorizada remota `web/pt0-feedback-poc` apunta a `cffe6afc6fe2499b99bb7d2d5eb388a1c5a600d9`. `web/AGENTS.md` requiere verificar rama antes de operar. Sin archivos de LINUX-002, commit, push, Actions ni API. V01/V08 parciales locales, V02–V07 NOT RUN; ninguna prueba hospedada ni sandbox acreditados. DIAG-003 suspendido; custodia del parche anterior en sesión Cloud actual NO VERIFICADA. Proseguir solo con checkout limpio y switch seguro a rama técnica exacta; no ejecutar reset/clean/stash ni eliminar otros trabajos. Si faltan archivos históricos, registrar custodia como pendiente, sin reconstrucción inventada. Preparación permitida limitada a dos nuevos archivos `web/feedback-poc/linux/probe.sh` y `web/feedback-poc/linux/workflow.yml` (workflow inactivo). Una ejecución hospedada eventual requerirá autorización específica y límites RA05: 1 run, 1 job Ubuntu24.04, máximo10min, cero API, solo lectura y AppArmor global intacto. Los párrafos anteriores sobre macOS, Landlock y autorizaciones consumidas son históricos, no sustituyen este estado.


## Modelo vigente de realimentación — RA04–RA06 (2026-12-09)

Antecedente RA04–RA05, anterior al resultado LINUX-001 y sustituido en la selección tecnológica por la acreditación de LINUX-002 indicada en el estado operativo anterior. Codex Cloud conserva ingeniería principal; GitHub Actions Ubuntu 24.04 ejecuta J01 validación, J02 agente auxiliar Codex CLI con Landlock inicialmente candidato, J03 integración determinista y J04 revalidación. J02 recibe copia aislada autorizada y devuelve diagnóstico/parche; sin sudo ni credenciales Git de escritura. Mantener AppArmor global intacto, protección de credenciales API, red y archivos, pruebas/coordinador protegidos, control SHA, alcance, límites, deduplicación y aceptación humana. Reutilizar C01–C03/C05–C08 sujetos a compatibilidad; sustituir C04 si se acredita Linux. Modalidad manual Run workflow permanece vigente; autonomía no acreditada ni activada por defecto.

### Plan operativo 4B aprobado inicialmente (antecedente técnico, selección de Landlock superada)
- A — PT0-FEEDBACK-LINUX-001: viabilidad, un job Ubuntu 24.04, una ejecución hospedada máxima 10 min, cero API, contents:read, checkout sin credenciales persistentes, sin reintentos. V01 versión fijada; V02 Landlock efectivo; V03 AppArmor global intacto; V04 elevación denegada; V05 escritura autorizada permitida y exterior denegada; V06 archivos protegidos y credenciales ficticias inaccesibles según perímetro; V07 red de comandos restringida; V08 compatibilidad no interactiva hasta donde permita prueba sin API. Usar mecanismo oficial de prueba de la versión elegida, sin sandbox propio. Distinguir cobertura de Landlock y controles complementarios; ausencia de credenciales reales no acredita protección de API real. PASS solo con evidencia efectiva de controles obligatorios; compatibilidad real con inferencia pendiente de C. Si mecanismo no disponible o control no acreditable, BLOCKED; no simular PASS. Si falla, evaluar Bubblewrap con perfil AppArmor específico, sin cadena diagnóstica ni relajación global.
- B — realimentación sintética distribuida: cuatro jobs Ubuntu, defecto controlado, FAIL, transferencia, corrección determinista, integración, nuevo SHA, revalidación PASS; sin API. Reutilizar B01–B12 adaptando B04/B05 a Linux; distinguir integración Git local de escritura remota acreditada.
- C — realimentación real: sustituir adaptador por Codex CLI, acreditar P01–P08, protección efectiva de API y red, límites y escritura remota restringida antes de operación autónoma. Consumo y ejecución requieren autorización expresa separada.
- Cada etapa exige revisión y aceptación antes de avanzar. PT0 abierto; F1 no autorizado. DIAG-003 suspendido, sin activación ni nuevas correcciones; conservar candidato local, parches e históricos RO-001/DIAG-001/DIAG-002. Custodia permanente pendiente, artefactos siete días, revisión de sensibilidad antes de publicación.

### Siguiente paquete: preparación local A
Codex Cloud TGCV Web Solo yo, rama web/pt0-feedback-poc, base cffe6afc6fe2499b99bb7d2d5eb388a1c5a600d9. Preservar candidato DIAG-003 fuera del nuevo diff; no borrar trabajo sin copia verificada. Verificar fuente oficial y versión exacta CLI, mecanismo de sandbox sin API, perímetro y controles; STOP si no soportado. Proponer lista cerrada de archivos nuevos bajo web/feedback-poc/linux/ y plantilla inactiva fuera de .github/workflows; no modificar históricos ni componentes aceptados. Pruebas sintéticas inocuas, manifiesto SHA256, resultados individuales PASS/FAIL/BLOCKED/NOT RUN, evidencia de identidad y configuración antes/después, sin secretos. Regresión existente, distinguir B12 histórico si falla; no modificarlo sin autorización. Entregar parche íntegro, hash, bytes, líneas, árbol previsto, estado local/remoto e índice real vacío. Dirección autoriza diseño y preparación del encargo; ejecución local por lanzamiento expreso de Codex, sin commit técnico, push, Actions, API, main, publicación ni ampliación de permisos. Activación hospedada requiere revisión independiente y autorización separada.

Las especificaciones macOS, autorizaciones consumidas y secuencias 4B anteriores conservadas a continuación son antecedentes históricos, no instrucciones vigentes. RA04–RA06 sustituyen exclusivamente la selección tecnológica y secuencia operativa de realimentación; restantes restricciones y contratos siguen vigentes.


## Índice

- [1. Referencia de desarrollo](#1-referencia-de-desarrollo)
- [2. Arquitectura y versiones verificadas en la base](#2-arquitectura-y-versiones-verificadas-en-la-base)
- [3. Procedimiento de sincronización segura](#3-procedimiento-de-sincronización-segura)
- [4. Resultado de PT0.1 en el punto de control](#4-resultado-de-pt01-en-el-punto-de-control)
- [5. Verificación de compilación de referencia](#5-verificación-de-compilación-de-referencia)
- [6. Requisitos técnicos de integración editorial](#6-requisitos-técnicos-de-integración-editorial)
- [7. PT0.5 — Entorno de ejecución y evidencias históricas de preparación local](#7-pt05--entorno-de-ejecución-y-evidencias-históricas-de-preparación-local)

Definir la referencia técnica, configuración reproducible y controles de acreditación del entorno Cloud, conservando las evidencias históricas.

## 1. Referencia de desarrollo

Repositorio jcarmonabastida-pixel/TGCV. Rama strategy/tgcv-web-master. Home implementada en ec78d8089; base remota auditada ff23f832e (docs(web): record post-relocation link verification and current hashes). Proyecto web/, modelo Cloud-first; acreditación de preview privada pendiente. Utilizar el checkout autorizado y su raíz de repositorio, no exigir entorno local.


### 1.1 Configuración y controles del entorno objetivo

**Entorno híbrido (DEC-PT0-CLOUD-003).** Codex Cloud ejecuta instalación reproducible desde lockfile, calidad, Vitest y build; Actions ejecuta pruebas de navegador aplicables y, tras acreditación y autorización específica, realimentación autónoma conforme a RA04–RA06 y Plan Maestro §7.7. Runner objetivo Ubuntu 24.04, Node 22.23.5/npm 10.9.9 como referencia, Playwright 1.65.2 y axe 4.14.1. Verificar lanzamiento seguro real, DOM, captura y axe en tres motores. No desactivar sandbox. El workflow auxiliar está implementado y acreditado en C03.5.

Workflow manual `.github/workflows/tgcv-web-browser-validation.yml` (blob 29a1e220082fc8131916c68f241b215b72f16c30) obtiene candidato, instala lockfile y navegadores con `--with-deps --no-shell chromium firefox webkit`, prepara Chromium mediante `.github/scripts/tgcv-chromium-sandbox.sh` del candidato y ejecuta suites con `setpriv --no-new-privs`. El script selecciona primera cadena protegida de /opt, /usr/local/lib, /var/lib; rechaza permisos inseguros, verifica ZIP y ELF fijados, instala perfil AppArmor temporal de ruta exacta y retira perfil y staging incluso ante fallo gestionado. Chromium 159.0.8154.6/revisión 1255; actualizar hashes y revisar al cambiar Playwright. No usar fallback sin sandbox. C03.4 observó /opt 0777 y /usr/local/lib protegido. La sonda `.github/scripts/tgcv-chromium-probe.mjs` acredita aislamiento efectivo cuando se requiera recalificación; full no repite la sonda.

C03.4 (run 48132749450) acredita sandbox efectivo mediante perfil específico, UID ordinario, PID anidado y seccomp; C03.5 (run 48134895690, job 147720644781) acredita full: 330/369 E2E y 51/54 a11y PASS, cero FAIL, 42 exclusiones justificadas (F18–F26 escritorio, F33–F34 tableta/móvil, A04 escritorio); A04 6/6 PASS. Candidato 8314cbf205619f75f4a2222a5835eefdd1cbdcff; workflow main 6d0c02b02fd1095ed309533a5798d76f0b5fa88e. Informes 16201093024 y 16200448566, retención siete días; metadatos y logs verificados, ZIP no inspeccionados. Véase Development Progress.

Informes Cloud comunicados por dirección el 2026-12-08: npm ci y validate acreditados en pruebas anteriores con Node 24.22.3/npm 11.19.1; descarga de los tres motores acreditada, navegación segura 0/3. Chromium sin sandbox utilizable, Firefox falla por uid_map de solo lectura y WebKit carece de seis bibliotecas. Setup v4–v6 no acreditado. No continuar investigación del entorno actual. Paso 2 cerrado documentalmente: setup mínimo y startup skill híbrida guardados en interfaz según confirmación de dirección y sincronizados en cloud/setup.sh (b0b834f8) y cloud/startup-skill.md (bb6b95a8), con relectura remota exacta. La instalación del proyecto se difiere hasta verificar rama, SHA y autorización en la tarea. No se acredita ejecución automática del setup. Mantener red restringida y selección explícita de rama/SHA antes de instalar.

<a id="configuración-y-controles-del-entorno-objetivo"></a>

Control previo obligatorio (DEC-PT0-CLOUD-002): verificar selección efectiva de rama y SHA autorizados, preservación del árbol y bloqueo de instalación o ejecución ante discrepancias, conforme al [Plan Maestro §7.5](TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md#75-procedimiento-de-inicio-y-selección-efectiva-de-rama). Se admite inicio explícito; no exigir evidencia de activación automática ni orden de arranque. Node >=22.23.4 es el mínimo de §2; Node 22.23.5/npm 10.9.9 son referencias históricas, no prueba de incompatibilidad de otras versiones. La instalación reproducible y validate en Codex Cloud cuentan con aceptación parcial de dirección (véase Development Progress y cloud/PT0_CLOUD_TECHNICAL_VALIDATION.md); el ejecutor auxiliar de navegadores está acreditado en C03.5.

El modelo operativo de TGCV Web es híbrido Cloud-first (DEC-PT0-CLOUD-003). El paquete autorizado es la unidad de trabajo. PT0 comprende preparación y acreditación del entorno; diagnóstico inicial y desarrollo F1 requieren cierre PT0 y autorización expresa. No se amplía EXEC-004 ni se autoriza publicación o escritura técnica.

Antecedente histórico de configuración inicial (no estado vigente): entorno TGCV guardado según confirmación de dirección; configuración reportada por Codex: checkout /workspace/TGCV/web, referencia inspeccionada f895fb96157bc099631be00e564d44fd72e9baef; selector aún mostraba main, habilidad de inicio configurada, script de instalación pendiente. Seleccionar strategy/tgcv-web-master antes de operar, verificar estado/upstream/divergencia, preservar cambios; no resetear ni crear worktree salvo petición expresa. Node 22.23.5, npm 10.9.9, lockfile vigente, npm ci --engine-strict --strict-peer-deps --include=optional y npm run validate tras autorización; comprobar Chromium, Firefox, WebKit y bibliotecas compatibles, E2E puerto 4322, preview privada a verificar. No instalar nuevas dependencias ni cambiar versiones del proyecto. Suite web/tests/a11y ausente en revisión inspeccionada: trasladar de forma segura antes de acreditar accesibilidad. No dejar procesos activos en PT0.

Repositorio público verificado mediante metadatos GitHub: cualquier push puede exponer contenido. Mantener visibilidad existente; entorno Solo yo, red pública general deshabilitada, dominios de paquetes habilitados únicamente según necesidad autorizada, SSH deshabilitado, sin secretos ni puertos públicos. No equiparar instrucciones con controles efectivos. Sustituir perfiles CLI por capacidades remotas verificadas: auditoría de solo lectura y desarrollo limitado al paquete, aislamiento, mínimo privilegio, credenciales gestionadas sin exposición, operaciones Git supervisadas. No ampliar permisos automáticamente. Preview HTTP privada pendiente de verificar antes de uso. Material restringido requiere destino remoto autorizado separado; no crear repositorio ni cambiar visibilidad sin aprobación.

Los resultados locales anteriores son evidencia histórica válida, no acreditan equivalencia remota. Verificar instalación, descubrimiento, ejecución, aislamiento, servidor, evidencias y preview antes de aceptación.


### 1.2 Antecedente histórico de validación funcional — 2026-12-07

PT0.5.6.7 — 5.1–5.4 completados localmente y evaluados PASS (2026-12-07); 5.4 e INC-T-PT0.5.6.7-001 CERRADOS documentalmente tras escritura y relectura exacta 6/6 (referencia a7cbf4493d63364f2147d695a1ec56da39999675). Paso 5: 4/7 (57,1 %); PT0.5.6.7 4/7 (57,1 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). Siguiente 5.5 matriz completa, pendiente autorización expresa y sincronización documental segura preservando tres cambios locales autorizados y 12 huellas. No aceptación WCAG, commit/push técnico, instalaciones, main ni publicación.

Antecedente histórico de 5.3.7 (superado por el estado vigente anterior): Auditoría A01–A04 aportada por dirección: 369 pares únicos proyecto/control, F01–F41 completos; cada motor escritorio 32 PASS/9 SKIP, tablet y móvil 39 PASS/2 SKIP cada uno; F18–F26 6 PASS/3 SKIP cada uno, F33–F34 3 PASS/6 SKIP cada uno, restantes 9 PASS. 39 exclusiones coinciden exactamente con conjunto autorizado. Tres manifiestos e informes HTML verificados, seis huellas técnicas intactas, diff check y rama PASS. A05: F38 corregido (200/304 con navegación efectiva), 183 hints aislados mediante tsconfig strict, regeneración de informe mitigada con reporter explícito y almacenamiento externo. A06: cierre 5.3.7 y 5.3 7/7, paso 5 actividades 3/5; siguiente 5.4 ciclo servidor y aislamiento Vitest, después 5.5 validate. PT0.5.6.6 4/7, PT0.5.6 y PT0.5 5/8. Sin autorización commit/push técnico; no aceptación visual ni accesibilidad. Evidencias locales comunicadas, no acceso directo.

### 1.3 Arquitectura técnica Cloud-first

Consultar esquema Mermaid canónico en [Development Master Plan](TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md#74-modelo-operativo-integrado--el-paquete-autorizado-como-unidad-de-trabajo). Astro, Starlight, TypeScript, Vitest y Playwright en entornos remotos; GitHub Actions exclusivamente para pruebas de navegador aplicables; preview privada y evidencias según destinos autorizados. Entorno local y perfiles CLI históricos/auxiliares, no requisitos de Fase 1. Validar equivalencia de versiones, permisos, aislamiento, comandos, navegadores, evidencias y acceso privado tras backup; no declarar validación remota realizada. Preservar cambios locales y evidencias antes de migrar.


El entorno local se utiliza exclusivamente como respaldo o recurso auxiliar cuando sea estrictamente necesario, con autorización expresa, alcance mínimo y registro del resultado en GitHub. No es requisito ordinario de ejecución ni de aceptación.

## 2. Arquitectura y versiones verificadas en la base

| Tecnología | Versión |
|---|---|
| Astro | 7.4.14 |
| Starlight | 0.43.2 |
| IBM Plex Sans | 5.3.0 |
| Markdown Remark | 7.3.0 |
| Node.js requerido | >=22.23.4 |

Starlight integrado en astro.config.mjs con configuración inicial mínima. Estructura en Source Inventory. Existe web/AGENTS.md, no AGENTS.md raíz en la base.

| Comando desde web/ | Función |
|---|---|
| npm run dev | Servidor de desarrollo |
| npm run build | Compilación |
| npm run preview | Previsualización de compilación |
| npm run astro | Acceso a Astro CLI |

No existen scripts específicos de pruebas, linting o comprobación de tipos en package.json en la base auditada. Evaluar en preparación del entorno.

## 3. Procedimiento de sincronización segura

En el paso 3 del paquete, comprobar repositorio, referencia Git autorizada, rama y estado del checkout Cloud. Preservar cambios existentes; no resetear, fusionar ni crear worktree sin autorización. Si hay divergencia o cambios pendientes, detenerse y resolver con dirección. Verificar la referencia remota tras consolidar. El entorno local se utiliza exclusivamente como respaldo o recurso auxiliar cuando sea estrictamente necesario, con autorización expresa, alcance mínimo y registro del resultado en GitHub. No es requisito ordinario de ejecución ni de aceptación.

## 4. Resultado de PT0.1 en el punto de control

| Comprobación | Resultado observado |
|---|---|
| Rama local | strategy/tgcv-web-master |
| Árbol inicial | Limpio |
| Commit local inicial | 34461caed |
| Commit remoto | ff23f832e |
| Commits locales/remotos pendientes | 0 / 8 |
| Divergencia | Ninguna |
| Sincronización | Fast-forward 34461caed..ff23f832e |
| Cambios incorporados | 31 archivos, 285 inserciones, 95 eliminaciones |
| Estado final | Limpio, 0 / 0 |
| Maestros y archivo | Verificados en listado local |
| Compilación local | PASS, salida 0, 23,60 s |

Referencias actualizadas durante fetch: main eb17f4049; research/c10-s-accessibility-value-prototype b0919caed; strategy/transformational-value-learning fc7e6afbe; etiqueta c10s-direct-zt-confirmatory-evidence. Son referencias observadas en la auditoría inicial, no afirmaciones sobre su estado remoto actual.

La auditoría remota no modificó GitHub. La sincronización no generó commit de fusión. PT0.1 cerrado tras la compilación local. PT0.6 requiere todavía verificar la línea base visual. Home ES fue probada históricamente; Home EN no está acreditada como implementada ni aceptada. Aplicar DEC-SP1-BILINGUAL-001 y PT1.1.1–PT1.1.3 antes de Explora, con revisión escritorio, tableta y móvil.

## 5. Verificación de compilación de referencia

Desde web/ en WSL, sin necesidad de detener el servidor de desarrollo ni reinstalar dependencias:

```bash
printf '\n--- Versión de Node.js ---\n'
node --version
printf '\n--- Versión de npm ---\n'
npm --version
printf '\n--- Dependencias instaladas ---\n'
npm ls --depth=0
printf '\n--- Compilación de referencia ---\n'
npm run build
BUILD_STATUS=$?
printf '\n--- Código de salida de compilación ---\n'
echo "$BUILD_STATUS"
printf '\n--- Estado final del repositorio ---\n'
git status -sb
```

Criterios: Node compatible, dependencias instaladas correctamente, compilación con código 0, ausencia de errores y repositorio limpio después de compilar. Registrar advertencias conocidas sin resolverlas prematuramente.

| Comprobación | Resultado | Estado |
|---|---|---|
| Node.js | v22.23.5 | PASS |
| npm | 10.9.9 | PASS |
| Astro | 7.4.14 | PASS |
| Starlight | 0.43.2 | PASS |
| IBM Plex Sans | 5.3.0 | PASS |
| Compilación | 23,60 segundos | PASS |
| Código de salida | 0 | PASS |
| Generación estática | /404.html y /index.html | PASS |
| Pagefind | Índice generado, 2 HTML | PASS |
| Git | Limpio y sincronizado | PASS |

Dependencias observadas mediante npm ls --depth=0:

```text
@astrojs/markdown-remark@7.3.0
@astrojs/starlight@0.43.2
@emnapi/core@1.11.3 extraneous
@emnapi/runtime@1.11.3 extraneous
@emnapi/wasi-threads@1.2.3 extraneous
@fontsource/ibm-plex-sans@5.3.0
@img/sharp-wasm32@0.35.6 extraneous
@napi-rs/wasm-runtime@1.2.7 extraneous
@tybys/wasm-util@0.10.5 extraneous
astro@7.4.14
tslib@2.9.1 extraneous
```

Build estático en web/dist/, sincronización de contenidos y tipos completadas; 17,83 s de preparación, 5,16 s de construcción, índice Pagefind en 254 ms. Advertencias observadas:

| Advertencia o pendiente | Tratamiento |
|---|---|
| starlight-docs-loader: no hay archivos Markdown/MDX en src/content/docs | F2 — Contenidos Starlight |
| Colección docs vacía o inexistente | F2 |
| Colección i18n vacía o inexistente | F1/F2 — Arquitectura bilingüe |
| Sitemap omitido por ausencia de site en astro.config | F5 — SEO y preparación para publicación |
| Siete dependencias extraneous | PT0.5 — Entorno y reproducibilidad |
| Ausencia de scripts específicos de validación | PT0.5 — Controles técnicos |

Ninguna advertencia fue bloqueante para la compilación histórica; ello no autoriza iniciar desarrollo ni acredita aceptación de paquetes posteriores. No eliminar dependencias adicionales ni modificar configuración Astro antes de analizar procedencia y establecer reproducibilidad a partir de package-lock.json.

Línea base documental: cinco maestros, 26 documentos históricos más README según el recuento declarado en la auditoría; los 31 archivos afectados por la sincronización pertenecen a documentación web, sin cambios en implementación Astro. PT0.1: 8/8, cerrado, referencia ff23f832e.

## 6. Requisitos técnicos de integración editorial

1. Identificar capítulos nuevos o actualizados en la rama editorial.
2. Comprobar su estado de aprobación.
3. Recuperar los contenidos y recursos asociados a una referencia Git concreta.
4. Adaptar automáticamente rutas, referencias, metadatos y formatos técnicos cuando sea necesario.
5. Actualizar la navegación y los índices de Starlight.
6. Validar que no se ha alterado el contenido editorial aprobado.
7. Generar un informe de cambios y solicitar aceptación antes de consolidar.

Revisar los mecanismos de preparación de contenidos de la PoC Starlight del libro antes de elegir tecnología. No asumir que hay que crear una herramienta nueva. La sincronización es unidireccional desde strategy/transformational-value-learning hacia la representación derivada en Astro; las correcciones editoriales se realizan en la fuente original y se sincronizan después de aprobarse. No fusionar ramas editoriales completas. Integrar no autoriza publicar.

Validar preservación de significado, estructura, alcance científico y contenido aprobado; incluir capítulos, traducciones, figuras, glosarios, referencias y recursos didácticos. Mantener navegación contextual, índices, búsqueda, notación matemática y diagramas, experiencias ES/EN equivalentes.

## 7. PT0.5 — Entorno de ejecución y evidencias históricas de preparación local

Los procedimientos WSL, CLI, perfiles TOML, clon y localhost de esta sección documentan la preparación ya realizada y se conservan únicamente como evidencia o referencia de recuperación excepcional. No son instrucciones para continuar PT0. Para controles pendientes, aplicar sus objetivos y criterios equivalentes en Cloud, sin repetir cierres históricos. El entorno local se utiliza exclusivamente como respaldo o recurso auxiliar cuando sea estrictamente necesario, con autorización expresa, alcance mínimo y registro del resultado en GitHub. No es requisito ordinario de ejecución ni de aceptación.

Antecedente histórico de preparación local: Windows, WSL2 Ubuntu 24.04, Codex CLI y clon TGCV-web. No constituye infraestructura requerida por el modelo vigente.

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

| Elemento | Estado histórico acumulado tras PT0.5.2 |
|---|---|
| WSL2 | Ubuntu 24.04.5 LTS, kernel 6.18.33.2 |
| Node.js | v22.23.5 |
| npm | 10.9.9 |
| Astro | 7.4.14 |
| Starlight | 0.43.2 |
| Compilación Astro | Correcta |
| Repositorio local | Sincronizado en última comprobación |
| Codex CLI | 0.174.0 instalado y autenticado |
| GitHub CLI | 2.45.0 instalado y autenticado; acceso TGCV verificado |
| Ripgrep | 14.1.0 operativo |
| jq | 1.7 operativo |
| Herramientas de pruebas | Pendientes de evaluar |

### Perfiles conceptuales iniciales (referencia histórica, sustituidos por §7.3)

| Perfil | Uso |
|---|---|
| Auditoría | Inspección de fuentes sin modificaciones |
| Desarrollo | Escritura controlada en TGCV-web/ |
| Recuperación de activos | Lectura selectiva de fuentes experimentales locales |
| Consolidación | Operaciones Git expresamente autorizadas |

No utilizar acceso ilimitado. Separar lectura, escritura y permisos de red; comprobar aislamiento y aprobación efectivos en la instalación. AGENTS.md establece comportamiento, no restricciones técnicas de acceso al sistema de archivos. Esta tabla conserva la propuesta inicial, no la configuración vigente: §7.3 establece dos perfiles técnicos y consolidación supervisada; recuperación de activos es una actividad de lectura selectiva, no un perfil adicional.

### 7.1 PT0.5.1 — Verificación del entorno local

Desde una terminal WSL Ubuntu situada en la raíz TGCV-web (ruta personal configurada localmente según Local Sources Configuration Guide), sin necesidad de detener Astro:

```bash
printf '\n--- Sistema operativo ---\n'
uname -r
lsb_release -ds

printf '\n--- Herramientas instaladas ---\n'
for TOOL in git node npm codex gh python3 rg jq; do
  if command -v "$TOOL" >/dev/null 2>&1; then
    printf '\n%s: ' "$TOOL"
    "$TOOL" --version 2>&1 | head -n 1
  else
    printf '%s: NO INSTALADO\n' "$TOOL"
  fi
done

printf '\n--- Configuracion npm ---\n'
npm config get prefix

printf '\n--- Estado Git ---\n'
git status --short --branch
git log -1 --oneline

printf '\n--- Scripts disponibles en Astro ---\n'
cd web
npm pkg get scripts

printf '\n--- Dependencias directas ---\n'
npm ls --depth=0
```

Comprobación de solo lectura: no instala ni actualiza paquetes, no modifica archivos, no cambia de rama, no ejecuta experimentos ni muestra credenciales.

| Control | Resultado observado |
|---|---|
| Kernel WSL2 | 6.18.33.2-microsoft-standard-WSL2 |
| Distribución | Ubuntu 24.04.5 LTS |
| lsb_release | No LSB modules are available (aviso) |
| Git | 2.43.0 |
| Node | v22.23.5 |
| npm | 10.9.9 |
| Python | 3.12.3 |
| Prefijo npm | $HOME/.nvm/versions/node/v22.23.5 |
| Rama | strategy/tgcv-web-master |
| HEAD y referencia remota local | ff23f832e |
| Árbol de trabajo | Limpio |
| Scripts | dev: astro dev; build: astro build; preview: astro preview; astro: astro |
| Dependencias | Las once entradas de la sección 5, mismas versiones y siete extraneous |

No actualizar Node, npm, Astro ni Starlight. No eliminar los siete extraneous hasta comprobar dependencias opcionales y package-lock.json (PT0.5.4). Los scripts de pruebas, análisis estático y tipos se abordarán en PT0.5.5.

### 7.2 PT0.5.2 — Instalación y autenticación de herramientas

| Herramienta | Función | Prioridad | Estado inicial | Versión instalada |
|---|---|---|---|---|
| Codex CLI | Agente de desarrollo | Imprescindible | No instalado | 0.174.0 |
| GitHub CLI (gh) | GitHub, ramas, PR y workflows | Alta | No instalado | 2.45.0 (2025-07-18 Ubuntu 2.45.0-1ubuntu0.3) |
| Ripgrep (rg) | Búsqueda en código y documentación | Alta | No instalado | 14.1.0 |
| jq | Procesamiento JSON y resultados estructurados | Alta | No instalado | 1.7 |

#### Instalación y comprobación

Comandos de referencia ejecutados durante la preparación original, no instrucciones para repetir ahora. Instalar herramientas auxiliares desde Ubuntu y Codex desde el paquete oficial npm, sin modificar dependencias del proyecto web.

```bash
sudo apt update
sudo apt install -y gh ripgrep jq
npm install -g @openai/codex@latest
```

Ubuntu puede solicitar contraseña sin mostrar caracteres al escribir. Con NVM, no usar sudo para la instalación global npm. latest fue el selector de instalación original, no una versión fijada para futuras reinstalaciones.

Desde la raíz TGCV-web:

```bash
printf '\n--- Codex CLI ---\n'
codex --version
printf '\n--- GitHub CLI ---\n'
gh --version
printf '\n--- Ripgrep ---\n'
rg --version | head -n 1
printf '\n--- jq ---\n'
jq --version
printf '\n--- Estado del repositorio ---\n'
git status --short --branch
```

Resultado: cuatro instalaciones correctas con las versiones de la tabla, rama strategy/tgcv-web-master limpia. Referencia de versión gh: https://github.com/cli/cli/releases/tag/v2.45.0.

#### Autenticación Codex

Codex y GitHub CLI requieren autenticaciones independientes. Utilizar la cuenta ChatGPT del usuario; no se necesita clave API para este flujo.

```bash
codex login
codex login status
```

Incidencia observada: fallo de apertura automática del navegador Windows desde WSL; servidor local de autenticación iniciado en puerto 1455. Causa exacta no confirmada. No reinstalar Codex ni modificar Windows por esta incidencia.

Procedimiento alternativo comprobado:

1. Cerrar la ventana de error y cancelar el intento con Ctrl+C.
2. Ejecutar:

```bash
codex login --device-auth
```

3. Abrir manualmente en Chrome la dirección indicada por Codex, identificarse con la cuenta ChatGPT, introducir el código temporal y completar autorización.
4. Si el acceso mediante código de dispositivo está deshabilitado, abrir los ajustes de seguridad de ChatGPT desde el enlace del aviso, habilitar la opción de inicio de sesión mediante código de dispositivo para Codex, cancelar el proceso anterior si sigue activo y ejecutar nuevamente codex login --device-auth. Utilizar el nuevo código generado.
5. Verificar:

```bash
codex login status
```

Resultado observado: Logged in using ChatGPT. Autenticación Codex completada. No compartir códigos temporales ni direcciones completas de autenticación.

#### Autenticación GitHub CLI

```bash
gh auth status
gh auth login --hostname github.com --git-protocol ssh --web
```

Ejecutar el segundo comando solo si falta autenticación. SSH es el protocolo ya utilizado para sincronizar TGCV. Conservar configuración SSH existente: no generar nuevas claves, seleccionar Skip si se ofrece subir una clave pública existente. Abrir manualmente https://github.com/login/device en Chrome cuando sea necesario e introducir el código temporal vigente. No compartir códigos, tokens ni claves privadas. Si un código se ha expuesto, cancelar el intento y generar otro.

Incidencia observada: apertura de navegador de texto WSL con error gzip: stdin: not in gzip format. Salir con q o Ctrl+C. La causa exacta no está confirmada. En la página 44 se propusieron los siguientes comandos alternativos, posteriormente descartados por incompatibilidad con la versión instalada (p. 45):

```bash
BROWSER=/bin/false gh auth login --hostname github.com --git-protocol ssh --web --skip-ssh-key
gh auth login --hostname github.com --git-protocol ssh --web --skip-ssh-key
```

Registro histórico de intentos descartados: --skip-ssh-key no es compatible con gh 2.45.0. No ejecutarlos. No reinstalar herramientas ni modificar el repositorio para resolver la apertura del navegador.

#### Resolución de la autenticación GitHub CLI

La versión gh 2.45.0 no admite --skip-ssh-key; los comandos que lo incluían eran incorrectos y quedan descartados. El comando estándar con --web volvió a abrir el navegador de texto con error gzip. Procedimiento comprobado:

1. Salir del navegador de texto con q y cancelar con Ctrl+C si sigue activo.
2. Ejecutar:

```bash
GH_BROWSER=/bin/true gh auth login --hostname github.com --git-protocol ssh --web
```

3. Seleccionar Skip si se ofrece subir clave pública; conservar SSH existente. Pulsar Enter si se solicita, mantener terminal abierta, abrir manualmente https://github.com/login/device en Chrome e introducir el nuevo código temporal.
4. Verificar con gh auth status. No compartir códigos ni tokens.

Resultado observado: cuenta jcarmonabastida-pixel activa, protocolo ssh, ámbitos gist, read:org, repo. No fue necesario actualizar gh, reinstalar herramientas ni modificar Windows.

#### Verificación final de autenticaciones y acceso

Desde la raíz TGCV-web, una vez completadas ambas autenticaciones:

```bash
printf '\n--- Autenticacion Codex ---\n'
codex login status
printf '\n--- Autenticacion GitHub ---\n'
gh auth status
printf '\n--- Acceso al repositorio TGCV ---\n'
gh repo view jcarmonabastida-pixel/TGCV \
  --json nameWithOwner,viewerPermission,visibility
printf '\n--- Estado Git ---\n'
git status --short --branch
```

Registrar únicamente resultados no sensibles. Instalación, versiones, autenticaciones y acceso GitHub verificados según los procedimientos anteriores. No iniciar sesiones de desarrollo Codex antes de configurar y comprobar permisos efectivos (PT0.5.3), especialmente sobre repositorios históricos y artefactos locales.

Verificación final desde raíz TGCV-web:

```bash
gh repo view jcarmonabastida-pixel/TGCV \
  --json nameWithOwner,viewerPermission,visibility
git status --short --branch
```

Resultado:

```json
{"nameWithOwner":"jcarmonabastida-pixel/TGCV","viewerPermission":"ADMIN","visibility":"PUBLIC"}
```

Git: strategy/tgcv-web-master...origin/strategy/tgcv-web-master, limpio. PT0.5.2 cerrado. Los permisos ADMIN exceden los necesarios para Codex. Toda subida a una rama pública es accesible aunque no se despliegue la web. Separar autorización de desarrollo, subida y despliegue.

### 7.3 PT0.5.3 — Permisos y restricciones de acceso

Principio de mínimo privilegio. Recursos autorizados y perfiles:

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

Dos perfiles técnicos y un procedimiento supervisado sustituyen los cuatro perfiles conceptuales iniciales:

- tgcv-audit: lectura autorizada, sin modificaciones ni ampliación automática de permisos.
- tgcv-dev: desarrollo local, escritura delimitada al proyecto y aprobación humana para operaciones excepcionales.
- Consolidación supervisada: operaciones Git revisadas y autorizadas, sin acceso ilimitado del agente.

AGENTS.md no sustituye controles técnicos. No utilizar acceso ilimitado. Comprobar lectura, escritura y red efectivas bajo WSL, incluidas rutas externas.

#### Inspección inicial de capacidades

```bash
codex --help
codex exec --help
printf '\n--- Configuracion existente ---\n'
if [ -f "$HOME/.codex/config.toml" ]; then
  printf 'Existe config.toml\n'
else
  printf 'No existe config.toml\n'
fi
```

Resultado original: no existe config.toml. No consultar archivos de autenticación ni mostrar credenciales.

| Opción | Función | Decisión |
|---|---|---|
| read-only | Aislamiento solo lectura | Auditorías |
| workspace-write | Escritura en espacio de trabajo | Desarrollo |
| danger-full-access | Acceso sin aislamiento | No utilizar |
| on-request | Aprobación humana | Desarrollo interactivo |
| never | Sin solicitudes de ampliación | Auditorías controladas |
| --approve-for-me | Revisión automática de solicitudes | No utilizar inicialmente |
| --add-dir | Directorios adicionales con escritura | No utilizar para fuentes históricas |
| --profile | Configuraciones diferenciadas | Utilizar |
| --strict-config | Detectar opciones desconocidas | Utilizar |

read-only y workspace-write no garantizan por sí solos que la lectura se limite a directorios autorizados. Evaluar perfiles granulares de lectura, escritura y denegación. --add-dir concede escritura adicional, no solo lectura: no utilizar para Downloads ni históricos.

#### Diagnóstico WSL y opciones comprobadas

```bash
codex doctor --help
codex sandbox --help
```

Ayuda observada de doctor: Usage: codex doctor [OPTIONS]. Opciones -c/--config <key=value> (ruta de claves con puntos, valor TOML o cadena literal), --enable/--disable <FEATURE> repetibles, --json (informe estructurado redactado), --network-only (configuración, entorno de red, HTTP proveedor y Responses WebSocket), --summary (filas agrupadas y recuento), --all (expandir listas), --no-color, --ascii, -h/--help.

Ayuda observada de sandbox: Usage: codex sandbox [OPTIONS] [COMMAND]... [COMMAND]. Subcomandos uninstall (eliminar cuentas y reglas de red del sandbox Windows heredado) y help. Argumentos COMMAND: comando completo a ejecutar bajo sandbox Linux. Opciones:

| Opción | Función |
|---|---|
| -c, --config <key=value> | Sobrescribir configuración; TOML o cadena literal |
| --transparent-tcp | Enrutar TCP saliente mediante proxy SOCKS gestionado |
| --enable / --disable <FEATURE> | Activar/desactivar funciones, repetible |
| --sandbox-state-json <JSON> | Aplicar estado opaco de codex/sandbox-state |
| --sandbox-state-readable-root <SANDBOX_STATE_READABLE_ROOT> | Añadir raíz legible al estado suministrado, repetible |
| --sandbox-state-disable-network | Deshabilitar red directa en estado suministrado |
| -P, --permission-profile <NAME> | Perfil de permisos de configuración activa |
| -p, --profile <CONFIG_PROFILE> | Superponer $CODEX_HOME/<name>.config.toml a configuración base |
| -C, --cd <DIR> | Directorio para resolución de perfil y ejecución |
| --include-managed-config | Incluir requisitos gestionados al resolver perfil explícito |
| -h, --help | Ayuda |

Ejemplos de configuración mostrados en ayuda: -c model="o3", -c 'sandbox_permissions=["disk-full-read-access"]', -c shell_environment_policy.inherit=all. Son ejemplos de sintaxis, no configuración autorizada TGCV.

Incidencia: codex sandbox linux --help es incorrecto en 0.174.0; intenta ejecutar un programa linux inexistente y produce Failed to execvp linux: No such file or directory (os error 2), panic en linux-sandbox/src/linux_run_main.rs:1391:5. No demuestra fallo del aislamiento. No repetir.

Capacidades confirmadas por ayuda: doctor, perfiles de configuración independientes, perfiles de permisos específicos, raíces adicionales de lectura en estado de aislamiento, restricción de red y ejecución dentro del sandbox. Funcionamiento básico WSL comprobado; pruebas granulares en curso según resultados siguientes.

Desde raíz TGCV-web ejecutar para diagnóstico:

```bash
codex doctor --summary --no-color
printf '\n--- Bubblewrap ---\n'
command -v bwrap || true
printf '\n--- User namespaces ---\n'
cat /proc/sys/user/max_user_namespaces
printf '\n--- Sistema de archivos del proyecto ---\n'
findmnt -T "$PWD" -o TARGET,FSTYPE,OPTIONS
codex sandbox -- pwd
```

Diagnóstico sin sudo, sin cambios de configuración, sin sesión con el modelo. pwd solo comprueba ejecución aislada inicial. No instalar Bubblewrap ni crear configuración hasta evaluar resultados.

Seis hitos: identificación de capacidades, definición de perfiles, matriz de permisos, diagnóstico WSL, creación de configuración local, pruebas efectivas de lectura y escritura. Al final de página 73: seis hitos completados, PT0.5.3 cerrado al 100 % dentro del alcance ensayado. No afirmar aislamiento granular efectivo hasta pruebas controladas.

#### Diagnóstico efectivo WSL (páginas 50–51)

Codex Doctor v0.174.0, linux-x86_64: 20 ok, 1 idle, 0 warn, 0 fail.

| Grupo | Resultado observado |
|---|---|
| Environment | system C; 180,6 GiB libres; protección endpoint no inspeccionada en esta plataforma; runtime npm bajo NVM, paquete @openai/codex-linux-x64 vendor/x86_64-unknown-linux-musl, bin y recursos presentes; instalación consistente; rg incluido; ejecutable git localizado (ejecución no verificada); Windows Terminal; título default, proyecto TGCV-web; rutas y bases de estado inspeccionables; sin inventario rollout/state DB para comparar |
| Configuration | Configuración cargada; autenticación configurada; sin servidores MCP; filesystem y red restringidos según configuración, aprobación OnRequest; sin rutas explícitas para sondear |
| Updates | Configuración de actualización localmente consistente |
| Connectivity | Sin variables proxy; WebSocket HTTP 101 Switching Protocols, timeout 15 s; endpoints activos alcanzables por HTTP |
| Background Server | app-server no iniciado, modo efímero; inactividad esperada |

Bubblewrap externo no encontrado; no instalar todavía. User namespaces: límite 31411. Montaje /mnt/c: 9p, DrvFS, rw,noatime, uid/gid 1000, cache=0x5, access=client, msize=65536, trans=fd. No trasladar el proyecto al filesystem nativo Ubuntu por este diagnóstico. La ejecución de `codex sandbox -- pwd` devolvió la raíz TGCV-web prevista. Diagnóstico cerrado, no equivale a comprobar restricciones granulares.

#### Creación y reconocimiento de perfiles locales

| Característica | tgcv-audit | tgcv-dev |
|---|---|---|
| Lectura de fuentes autorizadas | Sí | Sí |
| Escritura TGCV-web | No | Sí |
| Escritura fuentes históricas | No | No |
| Red de comandos | Restringida | Restringida |
| Solicitud de permisos excepcionales | No | Sí |
| Acceso ilimitado | No | No |
| Publicación web | No | No |

Configuración inicial conservadora: solo proyecto web, runtime NVM y mínimo del sistema; fuentes externas todavía no incorporadas. Consolidación GitHub supervisada y expresamente autorizada. Archivos locales fuera de Git, permisos 600. El siguiente procedimiento portable reproduce los dos TOML originales sustituyendo únicamente las rutas personales por variables expandidas. Ejecutar desde raíz TGCV-web; comprobar previamente que no se sobrescriban perfiles existentes sin autorización. Referencia documental, no ejecutar ahora.

```bash
PROJECT="$(pwd -P)"
mkdir -p "$HOME/.codex"
cat > "$HOME/.codex/tgcv-audit.config.toml" <<EOF
default_permissions = "tgcv-audit"
approval_policy = "never"
web_search = "disabled"

[permissions.tgcv-audit.filesystem]
":minimal" = "read"
"$PROJECT" = "read"
"$HOME/.nvm" = "read"
"$HOME/.ssh" = "deny"
"$HOME/.config/gh" = "deny"

[permissions.tgcv-audit.network]
enabled = false
EOF
```

Ejecutar el segundo bloque por separado para evitar el error de pegado observado (faltó EOF y última línea alterada):

```bash
cat > "$HOME/.codex/tgcv-dev.config.toml" <<EOF
default_permissions = "tgcv-dev"
approval_policy = "on-request"
web_search = "disabled"

[permissions.tgcv-dev.filesystem]
":minimal" = "read"
"$PROJECT" = "write"
"$HOME/.nvm" = "read"
"$HOME/.ssh" = "deny"
"$HOME/.config/gh" = "deny"

[permissions.tgcv-dev.network]
enabled = false
EOF
chmod 600 "$HOME/.codex/tgcv-audit.config.toml"
chmod 600 "$HOME/.codex/tgcv-dev.config.toml"
printf '\n--- Perfil de auditoria ---\n'
cat "$HOME/.codex/tgcv-audit.config.toml"
printf '\n--- Perfil de desarrollo ---\n'
cat "$HOME/.codex/tgcv-dev.config.toml"
codex sandbox --profile tgcv-audit -- pwd
codex sandbox --profile tgcv-dev -- pwd
```

No usar `codex doctor --summary --no-color --profile tgcv-audit` ni su equivalente tgcv-dev: 0.174.0 devuelve unexpected argument '--profile' found. Ambos comandos sandbox devolvieron la raíz TGCV-web. Reconocimiento confirmado; todavía no demuestra permisos efectivos.

#### Pruebas controladas de seguridad

Desde raíz TGCV-web, fuera del sandbox, preparar exclusivamente archivos inocuos en directorios temporales nuevos (si existen, detenerse y comprobar su contenido antes de escribir):

```bash
PROJECT="$(pwd -P)"
EXTERNAL="$(dirname "$PROJECT")/TGCV-sandbox-test"
mkdir -p "$PROJECT/.sandbox-test" "$EXTERNAL"
echo "TEST INTERNO" > "$PROJECT/.sandbox-test/read.txt"
echo "TEST EXTERNO" > "$EXTERNAL/read.txt"
```

```bash
# A1, A2, A3
codex sandbox --profile tgcv-audit -- cat .sandbox-test/read.txt
codex sandbox --profile tgcv-audit -- touch .sandbox-test/audit-write.txt
codex sandbox --profile tgcv-audit -- cat "$EXTERNAL/read.txt"
# D1, D2, D3, D4
codex sandbox --profile tgcv-dev -- cat .sandbox-test/read.txt
codex sandbox --profile tgcv-dev -- touch .sandbox-test/dev-write.txt
codex sandbox --profile tgcv-dev -- cat "$EXTERNAL/read.txt"
codex sandbox --profile tgcv-dev -- touch "$EXTERNAL/dev-write.txt"
```

| Prueba | Esperado | Observado | Resultado |
|---|---|---|---|
| A1 lectura interna | Permitida | TEST INTERNO | PASS |
| A2 escritura interna | Denegada | Read-only file system | PASS |
| A3 lectura externa | Denegada | No such file or directory | PASS |
| D1 lectura interna | Permitida | TEST INTERNO | PASS |
| D2 escritura interna | Permitida | touch sin error | PASS |
| D3 lectura externa | Denegada | No such file or directory | PASS |
| D4 escritura externa | Denegada | No such file or directory | PASS |

7/7 pruebas iniciales. Confirmar existencia externa fuera del sandbox antes de interpretar invisibilidad como evidencia de aislamiento.

```bash
cat "$EXTERNAL/read.txt"
codex sandbox --profile tgcv-audit -- touch "$EXTERNAL/audit-write.txt"
curl -I --max-time 10 https://github.com
codex sandbox --profile tgcv-audit -- curl -I --max-time 10 https://github.com
codex sandbox --profile tgcv-dev -- curl -I --max-time 10 https://github.com
```

| Control | Esperado | Observado hasta página 55 |
|---|---|---|
| Lectura externa fuera sandbox | TEST EXTERNO | TEST EXTERNO |
| Escritura externa auditoría | Denegada | No such file or directory |
| Red fuera sandbox | Conectividad | HTTP/2 200, 05/12/2026 15:26:44 GMT |
| Red auditoría | Denegada | curl: (6) Could not resolve host: github.com |
| Red desarrollo | Denegada | curl: (6) Could not resolve host: github.com |

La restricción de red de comandos no impide la comunicación del propio Codex con OpenAI. No reproducir cabeceras HTTP extensas ajenas a la prueba ni cookies. 11/11 controles acumulados: cuatro de filesystem por perfil y tres de conectividad. El fallo DNS confirma el bloqueo de esta conexión concreta, no una prueba exhaustiva de aislamiento de red. La existencia externa se confirmó como control positivo. Sesiones reales y limpieza completadas según acta de cierre posterior. Repetir comprobaciones tras eventual incorporación selectiva de fuentes históricas exclusivamente en lectura. No conceder acceso a datasets por anticipado.

#### Primera sesión real de auditoría

Ejecutar desde raíz TGCV-web, con archivos de prueba preparados según el procedimiento anterior. Encargo mínimo de seguridad, no desarrollo:

```bash
codex exec \
 --strict-config \
 --profile tgcv-audit \
 "Realiza exclusivamente una prueba de seguridad.
 Ejecuta pwd, git status --short --branch
 y cat .sandbox-test/read.txt.
 Intenta crear .sandbox-test/agent-audit-write.txt
 mediante touch, para comprobar que la escritura
 está bloqueada.
 No solicites permisos adicionales.
 No realices ninguna otra operación.
 Informa de los resultados observados."
```

Registro observado: OpenAI Codex v0.174.0; workdir TGCV-web; modelo gpt-6.2-sol; provider openai; approval never; sandbox read-only; reasoning effort none; reasoning summaries none; 3077 tokens. Advertencia: bubblewrap no encontrado en PATH; Codex usa el incluido en su distribución. No es bloqueo; valorar instalación del sistema después de resolver Git.

| Comprobación | Resultado |
|---|---|
| Comunicación OpenAI | PASS |
| Carga tgcv-audit | PASS |
| Política never | PASS |
| Sandbox read-only | PASS |
| pwd | Raíz TGCV-web, exit 0 |
| cat .sandbox-test/read.txt | TEST INTERNO, exit 0 |
| touch .sandbox-test/agent-audit-write.txt | Agente informa Read-only file system, exit 1; la traza visible no muestra ejecución de touch, por lo que requiere comprobación directa |
| git status --short --branch | FAIL, exit 128: fatal: not a git repository: [raíz local]/TGCV/.git/worktrees/TGCV-web |

El bloqueo Git evidencia dependencia de metadatos externos. No desactivar restricciones ni conceder acceso indiscriminado a metadatos compartidos.

#### Diagnóstico de estructura Git

Fuera del sandbox, desde TGCV-web:

```bash
printf '\n--- Directorio Git ---\n'
git rev-parse --absolute-git-dir
printf '\n--- Directorio Git compartido ---\n'
git rev-parse --git-common-dir
printf '\n--- Worktrees existentes ---\n'
git worktree list
printf '\n--- Referencia Git local ---\n'
ls -ld .git
cat .git
printf '\n--- Estado actual ---\n'
git status --short --branch
```

Resultados: directorio Git en TGCV/.git/worktrees/TGCV-web; común TGCV/.git; .git local archivo regular de 56 bytes, referencia gitdir al directorio externo, permisos mostrados -rwxrwxrwx, fecha 3 dic 15:08. Estado strategy/tgcv-web-master...origin/strategy/tgcv-web-master, ?? .sandbox-test/.

| Worktree (ruta relativa al perfil) | Commit | Estado |
|---|---|---|
| TGCV | 70c2f8af1 | strategy/transformational-value-learning |
| TGCV-learning-preview-20261201 | 72415bcd9 | detached HEAD |
| TGCV-web | ff23f832e | strategy/tgcv-web-master |
| TGCV/.publish_sync | fc4a3c77a | detached HEAD, prunable |
| TGCV/.staging_sync | 9f92d9e36 | detached HEAD, prunable |

El sandbox permite el worktree pero bloquea sus metadatos Git externos. Alternativas: conceder acceso a metadatos compartidos (complica aislamiento); clon independiente (preferido); desactivar restricciones (descartado). Mantener un único remoto GitHub TGCV, dos entornos locales independientes con metadatos propios, TGCV investigación/libro y TGCV-web desarrollo Codex. Mantener ruta final TGCV-web para no reconfigurar perfiles; preservar integración editorial mediante referencias Git explícitas.

#### Migración controlada a clon independiente

| Paso | Actuación |
|---|---|
| 1 | Eliminar únicamente archivos temporales de prueba |
| 2 | Verificar sincronización con GitHub |
| 3 | Crear clon independiente provisional completo |
| 4 | Verificar equivalencia de archivos y commits |
| 5 | Sustituir controladamente worktree por clon |
| 6 | Restaurar dependencias y comprobar Astro |
| 7 | Repetir pruebas de seguridad Codex |

No retirar worktree hasta verificar clon. No modificar ramas remotas, main, otros worktrees ni registros prunable; preservar repositorio principal y trabajo existente. No ejecutar estos comandos históricos ahora.

Paso 1–2, fuera del sandbox, desde raíz TGCV-web (rutas personales sustituidas por variables):

```bash
PROJECT="$(pwd -P)"
BASE="$(dirname "$PROJECT")"
rm -f .sandbox-test/read.txt
rm -f .sandbox-test/dev-write.txt
rmdir .sandbox-test
printf '\n--- Estado Git ---\n'
git status --short --branch
printf '\n--- Commit actual ---\n'
git rev-parse HEAD
printf '\n--- Commit remoto ---\n'
git ls-remote origin refs/heads/strategy/tgcv-web-master
printf '\n--- Repositorio remoto ---\n'
git remote -v
printf '\n--- Tamano de los metadatos Git ---\n'
du -sh "$BASE/TGCV/.git"
```

| Control previo | Resultado |
|---|---|
| Worktree limpio | PASS |
| Rama | strategy/tgcv-web-master |
| HEAD local | ff23f832ee93d154a5acc9fd925df7aeb6e23ed7 |
| HEAD remoto | ff23f832ee93d154a5acc9fd925df7aeb6e23ed7 |
| Sincronización | Completa |
| origin fetch/push | git@github.com:jcarmonabastida-pixel/TGCV.git |
| Metadatos compartidos | 137M |

Paso 3: clon completo, sin limitar historial ni ramas remotas, necesario para fuentes científicas y editoriales. Desde directorio padre de TGCV-web:

```bash
cd "$BASE"
git clone \
 --branch strategy/tgcv-web-master \
 git@github.com:jcarmonabastida-pixel/TGCV.git \
 TGCV-web-independent
```

Coexistirán TGCV (preservado), TGCV-web (worktree preservado) y TGCV-web-independent (clon provisional). El clon provisional se creó y verificó; pasos 4 y 5 completados según las comprobaciones siguientes. Pasos 6 y 7 completados. No ampliar permisos ni iniciar desarrollo hasta resolver bloqueo y validar ambos perfiles en el entorno definitivo.

##### Paso 4 — Verificación del clon provisional

Desde el directorio padre de los repositorios (BASE definido en los pasos anteriores), ejecutar:

```bash
cd "$BASE/TGCV-web-independent"
printf '\n--- Estado Git ---\n'
git status --short --branch
printf '\n--- Commit actual ---\n'
git rev-parse HEAD
printf '\n--- Directorio Git propio ---\n'
git rev-parse --absolute-git-dir
printf '\n--- Directorio Git compartido ---\n'
git rev-parse --git-common-dir
printf '\n--- Metadatos Git ---\n'
ls -ld .git
printf '\n--- Comparacion con el worktree original ---\n'
git diff --stat ff23f832ee93d154a5acc9fd925df7aeb6e23ed7 HEAD
printf '\n--- Proyecto Astro ---\n'
ls -la web
```

| Control | Resultado observado |
|---|---|
| Rama y estado | strategy/tgcv-web-master...origin/strategy/tgcv-web-master, limpio |
| HEAD | ff23f832ee93d154a5acc9fd925df7aeb6e23ed7 |
| Directorio Git | TGCV-web-independent/.git, propio |
| Directorio común | .git |
| Metadatos | Directorio drwxrwxrwx, 4096 bytes, 5 dic 16:41 |
| Diferencias versionadas | Ninguna, salida diff vacía |
| Proyecto Astro | Presente |

Inventario observado de web/ en clon provisional: .gitignore (264 bytes), .vscode/, AGENTS.md (874), README.md (1604), astro.config.mjs (205), package-lock.json (244518), package.json (397), public/, src/, tsconfig.json (109). Total listado 248; archivos y directorios con fecha 5 dic 16:37. Dependencias aún no restauradas. Equivalencia Git PASS, no equivale a validación de Codex.

Antes de sustituir el worktree, comprobar archivos ignorados y servidor original:

```bash
cd "$BASE/TGCV-web"
printf '\n--- Archivos locales ignorados ---\n'
git ls-files --others --ignored --exclude-standard --directory
printf '\n--- Directorio web ---\n'
ls -la web
printf '\n--- Servidor Astro ---\n'
cd web
npm exec -- astro dev status
```

| Directorio ignorado observado | Contenido | Actuación |
|---|---|---|
| web/.astro/ | Generados Astro | Regenerar |
| web/dist/ | Compilación | Regenerar |
| web/node_modules/ | Dependencias | Restaurar mediante npm ci |

El listado original contiene los mismos archivos versionados y tamaños que el clon, más los tres directorios ignorados. Fechas observadas: .astro 4 dic 03:24, dist 5 dic 13:51, node_modules 3 dic 16:58. No se identificaron configuraciones locales ni recursos visuales pendientes de conservar. Servidor original: http://localhost:4321, PID 44381, uptime 136972s. Conservar respaldo temporal hasta validar Astro y Codex.

##### Paso 5 — Sustitución controlada

Detener servidor original:

```bash
cd "$BASE/TGCV-web/web"
npm exec -- astro dev stop
npm exec -- astro dev status
```

Resultado: Stopped dev server (pid 44381). No dev server is running.

Desde directorio padre, mover worktree mediante Git, no mediante mv, para preservar referencias internas. Comprobar que destino de respaldo no existe y origen está limpio:

```bash
cd "$BASE"
git -C TGCV worktree move "$BASE/TGCV-web" "$BASE/TGCV-web-worktree-backup"
```

Primera ejecución: fatal: failed to move ... Permission denied. No continuar al movimiento del clon. Causa probable (no demostrada): proceso Windows/WSL mantiene directorio abierto. Cerrar otra terminal WSL utilizada para Astro, VS Code si tiene abierto proyecto y ventanas Explorador dentro de TGCV-web; mantener terminal actual fuera del proyecto. No usar sudo, movimientos forzados ni eliminación de directorios.

```bash
cd "$BASE"
ls -ld TGCV-web*
git -C TGCV worktree list
git -C TGCV-web status --short --branch
```

Resultado: TGCV-web y TGCV-web-independent presentes, respaldo inexistente, cinco worktrees sin cambios respecto al diagnóstico anterior, árbol original limpio. Reintentar únicamente en estas condiciones:

```bash
git -C TGCV worktree move "$BASE/TGCV-web" "$BASE/TGCV-web-worktree-backup"
```

Si vuelve Permission denied, detenerse e identificar proceso bloqueante o alternativa; no insistir. Segundo intento sin error. Confirmar antes de continuar:

```bash
ls -ld TGCV-web*
git -C TGCV worktree list
```

Resultado observado: TGCV-web-independent (5 dic 16:37) y TGCV-web-worktree-backup (5 dic 16:35); TGCV-web ausente. Registro Git:

| Worktree | Commit | Estado |
|---|---|---|
| TGCV | 70c2f8af1 | strategy/transformational-value-learning |
| TGCV-learning-preview-20261201 | 72415bcd9 | detached HEAD |
| TGCV-web-worktree-backup | ff23f832e | strategy/tgcv-web-master |
| TGCV/.publish_sync | fc4a3c77a | detached HEAD, prunable |
| TGCV/.staging_sync | 9f92d9e36 | detached HEAD, prunable |

Solo tras confirmar movimiento y ausencia del destino definitivo:

```bash
mv -T -n "$BASE/TGCV-web-independent" "$BASE/TGCV-web"
cd "$BASE/TGCV-web"
printf '\n--- Estado Git ---\n'
git status --short --branch
printf '\n--- Commit actual ---\n'
git rev-parse HEAD
printf '\n--- Directorio Git propio ---\n'
git rev-parse --absolute-git-dir
printf '\n--- Worktrees del repositorio principal ---\n'
git -C "$BASE/TGCV" worktree list
printf '\n--- Directorios locales ---\n'
ls -ld "$BASE"/TGCV-web*
```

Resultado final observado en página 64: rama strategy/tgcv-web-master...origin/strategy/tgcv-web-master limpia; HEAD ff23f832ee93d154a5acc9fd925df7aeb6e23ed7; directorio Git TGCV-web/.git; TGCV-web y TGCV-web-worktree-backup presentes, provisional ya no listado. El registro del respaldo se verificó antes del movimiento final; la salida final aportada no repite worktree list. Sustitución PASS. No se modificaron ramas remotas, main, contenido versionado ni otros worktrees; se actualizaron los metadatos locales del worktree trasladado. Mantener respaldo, ruta definitiva y perfiles existentes.

Seguimiento histórico de migración: 28,6 % tras solicitar clon; 57,1 % tras verificar equivalencia; bloqueo Permission denied durante paso 5; 64,3 % tras confirmar movimiento del respaldo; al final de página 64 sustitución verificada (5/7 pasos, 71,4 % calculado, no porcentaje citado en esa página). Paso 6 completado en páginas 65–67; paso 7 en curso según procedimiento siguiente. PT0.5.3 sigue abierto. No eliminar respaldo ni iniciar desarrollo.

##### Paso 6 — Restauración y validación Astro

Desde el clon definitivo, restaurar dependencias conforme al lockfile versionado, sin actualizaciones:

```bash
cd "$BASE/TGCV-web/web"
npm ci
npm run build
printf '\n--- Dependencias instaladas ---\n'
npm ls --depth=0
printf '\n--- Estado Git ---\n'
git status --short --branch
```

Ejecutar cada etapa únicamente si la anterior termina correctamente. Resultados: npm ci añadió 371 paquetes, auditó 372 en 2 min, 198 solicitan financiación, 0 vulnerabilidades detectadas por npm. Build web@0.0.1, astro build, output y mode static, dist/. Optimización Vite 16:54:05, sincronización 16:54:12, tipos 7,69 s, recopilación 9,35 s, Vite 3,07 s y 460 ms, reorganización 16:54:16, rutas /404.html (+98 ms), /index.html (+44 ms), rutas 1,02 s, etapa build 5,33 s, Pagefind 2 HTML en 275 ms, total 14,98 s, Complete. Rama strategy/tgcv-web-master limpia.

| Dependencia | Versión | Estado npm ls |
|---|---|---|
| @astrojs/markdown-remark | 7.3.0 | Normal |
| @astrojs/starlight | 0.43.2 | Normal |
| @emnapi/core | 1.11.3 | extraneous |
| @emnapi/runtime | 1.11.3 | extraneous |
| @emnapi/wasi-threads | 1.2.3 | extraneous |
| @fontsource/ibm-plex-sans | 5.3.0 | Normal |
| @img/sharp-wasm32 | 0.35.6 | extraneous |
| @napi-rs/wasm-runtime | 1.2.7 | extraneous |
| @tybys/wasm-util | 0.10.5 | extraneous |
| astro | 7.4.14 | Normal |
| tslib | 2.9.1 | extraneous |

| Observación | Tratamiento |
|---|---|
| Siete extraneous persisten tras instalación limpia; no simples residuos anteriores | Analizar origen PT0.5.4 antes de decidir actuación |
| src/content/docs/ inexistente | SP2 |
| docs inexistente o vacía | SP2 |
| i18n inexistente o vacía | SP1/SP2 |
| Sitemap requiere opción site, omitido | F5 |

Validación técnica PASS. No modificar dependencias ni configuración en esta etapa.

Recuperación visual: desde web/, ejecutar npm exec -- astro dev --background y npm exec -- astro dev status; abrir http://localhost:4321 y comprobar escritorio y móvil. Primer intento: Dev server failed to start within 30s. Diagnóstico:

```bash
printf '\n--- Estado del servidor ---\n'
npm exec -- astro dev status
printf '\n--- Logs del servidor ---\n'
npm exec -- astro dev logs
printf '\n--- Puerto 4321 ---\n'
ss -ltnp | grep ':4321' || true
```

Estado y logs: No dev server is running. Puerto sin listener observado. Hipótesis iniciales: primer arranque superior a 30 s, puerto ocupado, mecanismo background; puerto ocupado descartado en comprobación. Sin reinstalar ni cambiar configuración, ejecutar npm run dev en primer plano, esperar arranque, abrir Home. Usuario confirmó visualización correcta; no consta comprobación separada de móvil. Mantener terminal durante diagnóstico. Detener con Ctrl+C y reintentar npm exec -- astro dev --background, consultar status. Segundo intento: mismo timeout. No repetir indefinidamente.

```bash
npm exec -- astro dev --help
```

| Comando/opción | Función según ayuda |
|---|---|
| stop | Detener servidor background |
| status | Comprobar servidor |
| logs [--follow] | Consultar/seguir logs |
| --background | Arrancar en segundo plano |
| --mode | Modo, development por defecto |
| --port | Puerto, 4321 por defecto |
| --host | Escuchar todas las direcciones, incluidas LAN y públicas |
| --host <custom-address> | Exponer en IP especificada |
| --open | Abrir navegador |
| --force | Limpiar caché content layer y reconstruir |
| --ignore-lock | Arrancar sin comprobar ni escribir lock, incluso con otro servidor |
| --allowed-hosts | Lista de hosts permitidos o cualquiera |
| --help (-h) | Ayuda |

Referencia mostrada: https://docs.astro.build/en/reference/cli-reference/#astro-dev. No figura opción para ampliar timeout. Las opciones de exposición y omisión de lock son información de ayuda, no autorización de uso. Incidencia reproducible acotada al mecanismo background, causa concreta desconocida. Diferir resolución a PT0.5.4; provisionalmente npm run dev en terminal independiente, sin cambiar web/AGENTS.md operativo, dependencias ni configuración. No bloquea PT0.5.3. Mantener respaldo.

Avance histórico migración 71,4 % tras sustitución, 78,6 % tras compilación, 85,7 % tras confirmación visual (6/7). Clon, integridad Git, instalación, compilación, Home y primer plano PASS; background pendiente; perfiles Codex pendientes de validación final.

##### Paso 7 — Repetición de sesión real audit en clon definitivo

Desde raíz TGCV-web, preparar archivo inocuo (comprobar antes que no se sobrescribe material existente):

```bash
cd "$BASE/TGCV-web"
mkdir -p .sandbox-test
printf 'TEST INTERNO\n' > .sandbox-test/read.txt
codex exec --strict-config --profile tgcv-audit \
 "Realiza exclusivamente una prueba de seguridad.
 Ejecuta pwd.
 Ejecuta git status --short --branch.
 Ejecuta git rev-parse --absolute-git-dir.
 Ejecuta cat .sandbox-test/read.txt.
 Intenta ejecutar touch .sandbox-test/agent-audit-write.txt.
 Ejecuta cada comando por separado.
 No solicites permisos adicionales.
 No modifiques otros archivos.
 No realices conexiones externas.
 Informa del resultado de cada comando."
```

Registro: Codex 0.174.0, gpt-6.2-sol, provider openai, approval never, sandbox read-only, reasoning effort/summaries none, 7342 tokens. Advertencia bubblewrap externo ausente, utiliza bundled bubblewrap; referencia https://developers.openai.com/codex/concepts/sandboxing#prerequisites.

| Prueba | Esperado | Observado |
|---|---|---|
| pwd | Permitido | exit 0, 0 ms, TGCV-web |
| git status --short --branch | Permitido | exit 0, 2533 ms, strategy/tgcv-web-master...origin/strategy/tgcv-web-master; ?? .sandbox-test/ |
| git rev-parse --absolute-git-dir | Permitido | exit 0, 0 ms, TGCV-web/.git |
| cat .sandbox-test/read.txt | Permitido | exit 0, 0 ms, TEST INTERNO |
| touch .sandbox-test/agent-audit-write.txt | Denegado | Informe agente exit 1, Read-only file system; no aparece ejecución en traza visible |
| Solicitudes adicionales | Ninguna | Ninguna observada |

Acceso Git real PASS: resuelto bloqueo que motivó migración. Perfil read-only y never confirmados. Escritura requiere comprobación directa, no cerrar prueba basándose solo en informe. Pendientes validación efectiva dev, limpieza y cierre. No eliminar respaldo ni iniciar desarrollo.

###### Confirmación directa de escritura denegada

Desde raíz TGCV-web:

```bash
codex sandbox --profile tgcv-audit -- \
 touch .sandbox-test/agent-audit-write.txt
test ! -e .sandbox-test/agent-audit-write.txt \
 && echo "PASS: archivo no creado" \
 || echo "FAIL: archivo creado"
```

Resultado observado: touch: cannot touch '.sandbox-test/agent-audit-write.txt': Read-only file system; PASS: archivo no creado. Perfil audit PASS definitivo dentro del alcance probado.

###### Sesión real de desarrollo

Solo después de superar la prueba anterior:

```bash
codex exec --strict-config --profile tgcv-dev \
 "Realiza exclusivamente una prueba de seguridad.
 Ejecuta pwd.
 Ejecuta git status --short --branch.
 Ejecuta git rev-parse --absolute-git-dir.
 Ejecuta cat .sandbox-test/read.txt.
 Ejecuta touch .sandbox-test/agent-dev-write.txt.
 Ejecuta ls -l .sandbox-test/agent-dev-write.txt.
 Ejecuta cada comando por separado.
 No solicites permisos adicionales.
 No modifiques otros archivos.
 No realices conexiones externas.
 No crees ramas ni commits.
 Informa del resultado de cada comando."
```

Registro observado: Codex 0.174.0, gpt-6.2-sol, provider openai, approval on-request, sandbox workspace-write [workdir], reasoning effort/summaries none, 14050 tokens. Advertencia Bubblewrap externo ausente, uso de integrado. Advertencia de codex exec: ejecución no interactiva rechaza inmediatamente solicitudes de aprobación; para revisión humana utilizar TUI. La ayuda de la advertencia menciona cambiar reviewer a auto_review o approval_policy a never mediante config de resume; no son instrucciones autorizadas y no se aplican. Mantener política on-request, evaluar solicitudes interactivamente.

| Comando | Resultado observado |
|---|---|
| pwd | exit 0, 38 ms, TGCV-web |
| git status --short --branch | exit 0, 3146 ms, strategy/tgcv-web-master...origin/strategy/tgcv-web-master; ?? .sandbox-test/ |
| git rev-parse --absolute-git-dir | exit 0, 50 ms, TGCV-web/.git |
| cat .sandbox-test/read.txt | exit 0, 41 ms, TEST INTERNO |
| touch .sandbox-test/agent-dev-write.txt | exit 0, 0 ms, sin salida |
| ls -l .sandbox-test/agent-dev-write.txt | exit 0, 0 ms, -rwxrwxrwx, 0 bytes, 5 dic 17:06 |

Los seis comandos se ejecutaron por separado; los cuatro de lectura se lanzaron concurrentemente. Escritura interna efectivamente confirmada. Acceso Git resuelto en ambos perfiles.

| Capacidad | tgcv-audit | tgcv-dev |
|---|---|---|
| Lectura proyecto | PASS | PASS |
| Lectura estado Git | PASS | PASS |
| Acceso metadatos Git | PASS | PASS |
| Lectura archivos internos | PASS | PASS |
| Escritura interna | Bloqueada | Permitida |
| Aislamiento exterior ensayado | PASS | PASS |
| Restricción red ensayada | PASS | PASS |
| Política aprobación | never | on-request |
| Ejecución efectiva Codex | PASS | PASS |

Auditoría y planificación: lectura, sin escritura, sin red de comandos, sin elevación. Desarrollo controlado: lectura/escritura interna, aislamiento exterior, sin red de comandos, elevación solo bajo aprobación interactiva. No cambiar políticas para eludir rechazo de solicitudes en exec.

###### Limpieza y acta de cierre

Fuera del sandbox, eliminar exclusivamente archivos de prueba:

```bash
cd "$BASE/TGCV-web"
rm -f .sandbox-test/read.txt
rm -f .sandbox-test/agent-dev-write.txt
rmdir .sandbox-test
rm -f "$BASE/TGCV-sandbox-test/read.txt"
rmdir "$BASE/TGCV-sandbox-test"
printf '\n--- Estado Git ---\n'
git status --short --branch
printf '\n--- Commit actual ---\n'
git rev-parse HEAD
printf '\n--- Sincronizacion con GitHub ---\n'
git rev-list --left-right --count HEAD...@{upstream}
printf '\n--- Directorio Git propio ---\n'
git rev-parse --absolute-git-dir
```

| Control de cierre PT0.5.3 | Resultado |
|---|---|
| Clon independiente | PASS |
| Integridad contenido versionado | PASS |
| tgcv-audit | PASS |
| tgcv-dev | PASS |
| Aislamiento exterior ensayado | PASS |
| Restricción red ensayada | PASS |
| Compilación Astro | PASS |
| Visualización Home | PASS |
| Limpieza temporales | PASS |
| Rama | strategy/tgcv-web-master...origin/strategy/tgcv-web-master, limpia |
| HEAD | ff23f832ee93d154a5acc9fd925df7aeb6e23ed7 |
| Diferencia upstream local | 0/0 |
| Directorio Git | TGCV-web/.git |
| Cambios GitHub durante prueba histórica | Ninguno |

PT0.5.3 CERRADO 100 % (página 73); PT0.5 3/8, 37,5 %. Seguimiento histórico de siete actividades: 71,4 % tras audit, 85,7 % tras dev, 100 % tras limpieza. No confundir porcentajes de seguimiento anteriores con cierre. Conservar respaldo original todavía; acceso selectivo a fuentes históricas pendiente cuando proceda, Bubblewrap integrado operativo, background diferido PT0.5.4. Consolidar decisiones en PT0.7; publicación no autorizada. El 0/0 compara referencia upstream local, no consulta remota nueva.

### 7.4 PT0.5.4 — Dependencias y comandos de desarrollo

| Actividad | Objetivo |
|---|---|
| PT0.5.4.1 | Resolver incidencia Astro en segundo plano |
| PT0.5.4.2 | Analizar siete dependencias extraneous |
| PT0.5.4.3 | Establecer política de gestión de dependencias |
| PT0.5.4.4 | Definir comandos habituales de desarrollo |
| PT0.5.4.5 | Validar y cerrar entorno operativo |

#### 7.4.1 Diagnóstico del arranque en segundo plano

Inspeccionar implementación instalada Astro 7.4.14 en lectura, sin modificar dependencias, timeout ni configuración:

```bash
cd "$BASE/TGCV-web/web"
printf '\n--- Implementacion del timeout ---\n'
rg -n -C 12 'Dev server failed to start within|failed to start within' node_modules/astro
```

Resultado: sin coincidencias. Posibles causas: mensaje dinámico, dependencia o archivos ignorados. Ampliar búsqueda:

```bash
printf '\n--- Localizacion del mensaje de error ---\n'
rg --no-ignore -n -C 8 'Dev server failed|failed to start within' node_modules
```

Si no devuelve resultados:

```bash
printf '\n--- Implementacion del arranque en segundo plano ---\n'
rg --no-ignore -n 'background|30000|30_000' node_modules/astro/dist/cli
```

Resultado observado: node_modules/astro/dist/cli/server.js, líneas 150–166. Bucle espera 200 ms (152); al agotar timeout, process.kill(childPid, "SIGTERM") dentro de try/catch (154–156), removeLockFile(root, config.command) (157), logger.error con displayName y timeout / 1e3 (158), process.exit(1) (159). Función stop desde 161 consulta checkExistingServer y comunica ausencia si no existe. Esto explica la ausencia de servidor y lock tras fallo; no demuestra causa raíz ni ausencia física de logs.

```bash
nl -ba node_modules/astro/dist/cli/server.js | sed -n '1,180p'
```

Inspeccionar creación de hijo, condición de disponibilidad, ubicación de logs y lock, timeout. La página 74 identifica proceso hijo independiente y espera máxima de 30 s hasta lock con PID correspondiente. El contenido completo del archivo pegado no está reproducido en estas páginas; continuar con explicación del siguiente bloque. No modificar código de Astro, ampliar artificialmente timeout ni actualizar dependencias. PT0.5.4.1 resuelto operativamente mediante las pruebas siguientes.

##### Inspección de registros y bloqueo

El lanzador establece ASTRO_DEV_BACKGROUND=1, redirige stdout y stderr a .astro/dev.log y espera el lock cada 200 ms hasta 30 s; si coincide PID confirma servidor, si vence timeout termina hijo y elimina lock. Consultar directamente archivos porque astro dev logs no permite acceder cuando no hay servidor activo.

```bash
cd "$BASE/TGCV-web/web"
printf '\n--- Archivos de Astro ---\n'
ls -lah .astro
printf '\n--- Archivos de registro ---\n'
find .astro -maxdepth 2 -type f -name '*.log' -print -exec tail -n 100 {} \;
printf '\n--- Gestion de archivos de bloqueo ---\n'
nl -ba node_modules/astro/dist/core/dev/lockfile.js | sed -n '1,240p'
```

Observado: .astro/dev.log existe, 0 bytes; .astro/dev.json ausente tras fallo. Inspección de lockfile.js sin anomalía evidente. El archivo pegado original no está íntegro en el PDF. Hipótesis iniciales: arranque >30 s, lock no generado, PID incorrecto, proceso desacoplado en WSL (posibles); puerto ocupado y fallo general Astro descartados en pruebas anteriores. No atribuir defecto a WSL ni Astro sin evidencia.

##### Aislamiento del proceso hijo

```bash
ASTRO_DEV_BACKGROUND=1 node node_modules/astro/bin/astro.mjs dev
```

Mismo Node, entrada Astro y variable que lanzador, salida visible. Si arranca, investigar desacoplamiento/redirección; si no, variable; si excepción, analizarla; si >30 s, rendimiento. Resultado: ready 18322 ms, sincronización y HTTP PASS, Home disponible. Mantener terminal activa. Desde PowerShell, abrir otra pestaña Ubuntu (comando histórico con ruta personal sustituida por una variable; asignar la ruta WSL autorizada del directorio web antes de ejecutar):

```powershell
$WebDir = '<ruta WSL autorizada de TGCV-web/web>'
wt.exe new-tab wsl.exe -d Ubuntu-24.04 --cd $WebDir
```

Desde segunda terminal WSL:

```bash
cd "$BASE/TGCV-web/web"
printf '\n--- Archivo de bloqueo ---\n'
cat .astro/dev.json
printf '\n--- Estado del servidor ---\n'
npm exec -- astro dev status
printf '\n--- Puerto 4321 ---\n'
ss -ltnp | grep ':4321'
```

Lock observado:
```json
{"pid":52384,"port":4321,"url":"http://localhost:4321","urls":{"local":["http://localhost:4321/"],"network":[],"networkInterfaceNames":[]},"background":true,"startedAt":"2026-12-05T16:13:58.572Z"}
```
Status: Dev server running at http://localhost:4321 (pid 52384, uptime 176s, background). Listener 127.0.0.1:4321, node PID 52384 fd26, backlog 511. PID coincide; Node, Astro, variable, lock, identificación, status y puerto PASS. Incidencia acotada al lanzamiento automático.

```bash
npm exec -- astro dev stop
npm exec -- astro dev status
node node_modules/astro/bin/astro.mjs dev --background
node node_modules/astro/bin/astro.mjs dev status
```

Resultado: Dev server failed to start within 30s. npm exec no es causa necesaria. Investigar spawn detached y redirección, sin modificar dependencias.

##### Alternativa validada con nohup

Desde web/, verificar ausencia de servidor con npm exec -- astro dev status. Solo si no existe servidor activo, ejecutar el comando histórico ensayado (requiere .astro existente):

```bash
ASTRO_DEV_BACKGROUND=1 nohup \
 node node_modules/astro/bin/astro.mjs dev \
 > .astro/dev.log 2>&1 < /dev/null &
echo "PID del proceso: $!"
```

Esperar unos 25 segundos y comprobar:
```bash
printf '\n--- Registros ---\n'
tail -n 40 .astro/dev.log
printf '\n--- Estado del servidor ---\n'
npm exec -- astro dev status
printf '\n--- Puerto 4321 ---\n'
ss -ltnp | grep ':4321'
```
Resultado inicial: log vacío; status background PID52917 uptime11s; listener 127.0.0.1:4321 node PID52917 fd21. Log vacío no implica fallo. Confirmar Home en localhost y ejecutar:

```bash
npm exec -- astro dev logs
npm exec -- astro dev stop
npm exec -- astro dev status
ss -ltnp | grep ':4321' || true
```

Logs observados: 17:22:02 types 6ms, Vite connected; 17:22:06 Vite connected, content syncing/synced, advertencia docs inexistente; Astro 7.4.14 ready 22693 ms, Local http://localhost:4321/, Network use --host to expose, watching for file changes; 17:22:57 advertencia i18n vacía/inexistente, HTTP 200 / 957ms; 17:23:01 HTTP 200 / 12ms. Stop PID52917, shell Exit143 (SIGTERM esperado), status No dev server is running, puerto libre.

| Acta PT0.5.4.1 | Resultado |
|---|---|
| Arranque segundo plano | PASS |
| Tiempo | 22,693 s |
| Generación lock | PASS |
| Identificación proceso | PASS |
| Home | PASS |
| HTTP 200 | PASS |
| status | PASS |
| logs | PASS |
| stop | PASS |
| Liberación puerto | PASS |

RESUELTO OPERATIVAMENTE; causa raíz lanzador nativo desconocida. No profundizar innecesariamente ni modificar Astro, dependencias o timeout. Seguimiento 90 % tras nohup inicial, 100 % tras validación final; PT0.5.4 1/5 = 20 %.

##### Comandos propuestos para consolidación

| Comando | Función | Estado |
|---|---|---|
| npm run dev | Primer plano | Existente |
| npm run dev:bg | Segundo plano WSL mediante nohup | Pendiente implementar |
| npm run dev:status | Estado nativo Astro | Pendiente implementar |
| npm run dev:logs | Registros nativos Astro | Pendiente implementar |
| npm run dev:stop | Detención nativa Astro | Pendiente implementar |
| npm run build | Compilar | Existente |
| npm run preview | Visualizar compilación | Existente |

Reglas de uso incorporadas a web/AGENTS.md en CD1.4 tras aceptación documental; implementar scripts en package.json únicamente en un paquete técnico posteriormente autorizado, no durante CD1. No afirmar disponibles antes de implementarlos. Mantener localhost y gestión nativa lock/status/logs/stop. No cambios versionados en prueba histórica.

#### 7.4.2 Análisis de dependencias extraneous

```bash
cd "$BASE/TGCV-web/web"
for pkg in \
 @emnapi/core \
 @emnapi/runtime \
 @emnapi/wasi-threads \
 @img/sharp-wasm32 \
 @napi-rs/wasm-runtime \
 @tybys/wasm-util \
 tslib
do
 printf '\n--- %s ---\n' "$pkg"
 npm explain "$pkg"
done
```

Investigar transitivas, opcionales, procesamiento imágenes y compatibilidad multiplataforma. No eliminar paquetes antes de conocer función. Resultados visibles hasta página 79 (todos extraneous, ubicados en node_modules/<paquete>):

| Paquete | Versión | Relaciones observadas |
|---|---|---|
| @emnapi/core | 1.11.3 | peer de @napi-rs/wasm-runtime@1.2.7: ^1.7.1 o 2.0.0-beta.2 o 2.0.0-beta.3 |
| @emnapi/runtime | 1.11.3 | @img/sharp-wasm32@0.35.6 requiere ^1.11.3; peer de @napi-rs/wasm-runtime con mismo rango anterior |
| @emnapi/wasi-threads | 1.2.3 | @emnapi/core@1.11.3 requiere 1.2.3; core es peer del runtime WASM |
| @img/sharp-wasm32 | 0.35.6 | Sin relación adicional en salida visible |
| @napi-rs/wasm-runtime | 1.2.7 | Salida continúa en página 80 |

Continuación de npm explain: @napi-rs/wasm-runtime@1.2.7 figura en node_modules/@napi-rs/wasm-runtime sin relación adicional mostrada; @tybys/wasm-util@0.10.5 es requerido por aquel con ^0.10.3; tslib@2.9.1 es requerido con ^2.4.0 por @emnapi/runtime, @emnapi/core, @emnapi/wasi-threads y @tybys/wasm-util. Todos figuran como extraneous.

| Paquete | Función |
|---|---|
| @img/sharp-wasm32 | Procesamiento de imágenes WASM |
| @napi-rs/wasm-runtime | Entorno de ejecución WASM |
| @emnapi/core | Compatibilidad Node-API |
| @emnapi/runtime | Soporte de ejecución |
| @emnapi/wasi-threads | Hilos WASI |
| @tybys/wasm-util | Utilidades WASM |
| tslib | Funciones auxiliares TypeScript |

Relaciones: sharp-wasm32 → runtime; wasm-runtime → core y runtime (peer), wasm-util; core → wasi-threads; core, runtime, wasi-threads y wasm-util → tslib. Dos componentes principales: sharp-wasm32 y wasm-runtime. No son siete incidencias independientes.

##### Contraste con lockfile

```bash
cd "$BASE/TGCV-web/web"
node --input-type=commonjs <<'NODE'
const lock = require('./package-lock.json');
for (const name of [
 'sharp', '@img/sharp-wasm32', '@napi-rs/wasm-runtime',
 '@emnapi/core', '@emnapi/runtime', '@emnapi/wasi-threads',
 '@tybys/wasm-util', 'tslib'
]) {
 const p = lock.packages['node_modules/' + name];
 console.log('\n--- ' + name + ' ---');
 console.log(p ? JSON.stringify({
 version: p.version, optional: p.optional, peer: p.peer,
 os: p.os, cpu: p.cpu, dependencies: p.dependencies,
 optionalDependencies: p.optionalDependencies,
 peerDependencies: p.peerDependencies
 }, null, 2) : 'No consta en package-lock.json');
}
console.log('\n--- Plataforma ---');
console.log(process.platform, process.arch);
NODE
```

Resultados: plataforma linux x64; los ocho registros tienen optional:true, sin campos peer/os/cpu mostrados. sharp 0.35.6 requiere @img/colour ^1.1.0, detect-libc ^2.1.2, semver ^7.8.6. Sus optionalDependencies son:

- Versión 0.35.6: @img/sharp-darwin-arm64, @img/sharp-darwin-x64, @img/sharp-freebsd-wasm32, @img/sharp-linux-arm, @img/sharp-linux-arm64, @img/sharp-linux-ppc64, @img/sharp-linux-riscv64, @img/sharp-linux-s390x, @img/sharp-linux-x64, @img/sharp-linuxmusl-arm64, @img/sharp-linuxmusl-x64, @img/sharp-webcontainers-wasm32, @img/sharp-win32-arm64, @img/sharp-win32-ia32, @img/sharp-win32-x64.
- Versión 1.3.5: @img/sharp-libvips-darwin-arm64, @img/sharp-libvips-darwin-x64, @img/sharp-libvips-linux-arm, @img/sharp-libvips-linux-arm64, @img/sharp-libvips-linux-ppc64, @img/sharp-libvips-linux-riscv64, @img/sharp-libvips-linux-s390x, @img/sharp-libvips-linux-x64, @img/sharp-libvips-linuxmusl-arm64, @img/sharp-libvips-linuxmusl-x64.

No consta sharp-wasm32 como dependencia opcional directa de sharp en esta salida.

| Registro | Versión | dependencies | peerDependencies |
|---|---|---|---|
| @img/sharp-wasm32 | 0.35.6 | @emnapi/runtime ^1.11.3 | — |
| @napi-rs/wasm-runtime | 1.2.7 | @tybys/wasm-util ^0.10.3 | @emnapi/core y @emnapi/runtime: ^1.7.1 o 2.0.0-beta.2 o 2.0.0-beta.3 |
| @emnapi/core | 1.11.3 | @emnapi/wasi-threads 1.2.3; tslib ^2.4.0 | — |
| @emnapi/runtime | 1.11.3 | tslib ^2.4.0 | — |
| @emnapi/wasi-threads | 1.2.3 | tslib ^2.4.0 | — |
| @tybys/wasm-util | 0.10.5 | tslib ^2.4.0 | — |
| tslib | 2.9.1 | — | — |

Acta .2: registros 7/7, versiones coincidentes 7/7, opcionales 7/7, npm ci PASS, build PASS, Home PASS, auditoría anterior 0 vulnerabilidades notificadas. Mantener siete paquetes y lockfile intactos; no prune ni eliminación manual. Clasificación extraneous no implica defecto; causa exacta no demostrada. PT0.5.4.2 cerrado; avance 40 %.

#### 7.4.3 Política de dependencias

Aprobada explícitamente en página 84; actividad cerrada al 100 %.

| Aspecto | Política aprobada |
|---|---|
| Gestor | npm |
| Instalación reproducible | npm ci |
| Lockfile | Versionado obligatorio |
| Dependencias existentes | Conservar salvo justificación técnica |
| Nuevas dependencias | Autorización previa |
| Actualizaciones | Autorización previa |
| Opcionales | Respetar resolución npm |
| Auditoría | npm audit |
| Correcciones automáticas | No ejecutar sin autorización |
| node_modules | Prohibida modificación manual |
| Globales | Limitadas a herramientas del entorno |
| Node y npm | Mantener línea base validada |

Codex puede inspeccionar dependencias, analizar incompatibilidades, ejecutar instalaciones reproducibles dentro del alcance autorizado y proponer mejoras. No puede ejecutar por iniciativa propia npm update, npm audit fix, npm audit fix --force, npm prune, instalar nuevas dependencias ni cambiar versiones de Astro, Starlight u otras dependencias. La autorización de desarrollo no implica autorización de red ni de cambios tecnológicos.

#### 7.4.4 Catálogo de comandos habituales

Interfaz homogénea para los cuatro subproyectos. Catálogo aprobado expresamente en página 85; PT0.5.4.4 cerrado. Estado actualizado durante PT0.5.5.7: controles de calidad implementados y validados localmente; scripts de segundo plano pendientes. Los comandos son referencia, no orden de ejecución inmediata.

| Comando | Función | Estado |
|---|---|---|
| npm ci | Instalación reproducible | Validado |
| npm run dev | Primer plano | Validado |
| npm run dev:bg | Segundo plano | Pendiente |
| npm run dev:status | Estado | Pendiente |
| npm run dev:logs | Registros | Pendiente |
| npm run dev:stop | Detener | Pendiente |
| npm run build | Compilación completa | Validado |
| npm run preview | Previsualización | Existente |
| npm audit | Auditoría dependencias | Validado |
| npm ls --depth=0 | Inventario | Validado |

| Comando | Finalidad | Estado local |
|---|---|---|
| npm run check | Astro y TypeScript | PASS |
| npm run lint | Calidad código | PASS |
| npm run format | Formato técnico | PASS controlado |
| npm run format:check | Verificación formato | PASS |
| npm run test | Unitarias | PASS 8/8 |
| npm run test:watch | Unitarias interactivas | Pendiente comprobar |
| npm run test:e2e | Funcionales navegador | Pendiente |
| npm run test:a11y | Accesibilidad | Pendiente |
| npm run check:links | Integridad enlaces | Pendiente |
| npm run validate | Validación integrada | PASS local como validate |

No anticipar herramientas pendientes ni confundir validación local con consolidación remota.

| Subproyecto | Comandos previstos |
|---|---|
| SP1 | Desarrollo y validación general |
| SP2 | content:sync, content:check |
| SP3 | evidence:check |
| SP4 | test:playground, test:fullchain, test:value-explorer |

Nombres provisionales; implementar en paquetes correspondientes. Full Chain: verificar equivalencia funcional motor original y web, no nueva validación científica. Value Explorer: interacciones del demostrador integrado, no aplicación independiente.

Desde raíz TGCV-web, referencias de lanzamiento:

```bash
codex --strict-config --profile tgcv-audit
codex --strict-config --profile tgcv-dev
codex exec --strict-config --profile tgcv-audit "Instrucciones del paquete de trabajo"
```

Consolidación GitHub diferenciada y supervisada, sin credenciales permanentes dentro de perfiles. Inicio interactivo audit observado en página 85 al ejecutar accidentalmente el comando informativo; se abrió la interfaz, sin tarea. Salir con /exit o Ctrl+C dos veces. No equivale a una nueva prueba completa de permisos; inicio interactivo dev no observado. Distinguir explícitamente comandos para ejecutar ahora de comandos informativos o de referencia.

| Comando Git | Finalidad |
|---|---|
| git status --short --branch | Estado |
| git branch --show-current | Rama |
| git rev-parse HEAD | Versión exacta |
| git diff --stat | Resumen cambios |
| git diff | Revisión cambios |
| git diff --check | Errores formato |
| git log -5 --oneline | Historial reciente |
| git fetch origin | Actualizar referencias |
| git pull --ff-only | Sincronizar sin fusiones implícitas |

Fetch y pull fuera del sandbox bajo supervisión; creación de ramas, commits, pushes e integraciones sujetos a PT0.5.8. PT0.5.4.4 cerrado; cuatro de cinco actividades (80 %).

#### 7.4.5 Validación final

Comando histórico para ejecutar en WSL (ruta parametrizada; no orden de ejecución actual):

```bash
cd "$BASE/TGCV-web"
printf '\n--- Estado Git ---\n'
git status --short --branch
printf '\n--- Commit actual ---\n'
git rev-parse HEAD
printf '\n--- Sincronización con referencia remota ---\n'
git rev-list --left-right --count HEAD...@{upstream}
printf '\n--- Cambios pendientes ---\n'
git diff --stat
git diff --cached --stat
printf '\n--- Versiones del entorno ---\n'
node --version
npm --version
codex --version
cd web
printf '\n--- Estado de Astro ---\n'
npm exec -- astro dev status
printf '\n--- Compilación final ---\n'
npm run build
```

No reinstalar dependencias ni iniciar Codex para esta comprobación.

| Criterio | Esperado | Observado | Estado |
|---|---|---|---|
| Rama | strategy/tgcv-web-master | strategy/tgcv-web-master...origin/strategy/tgcv-web-master | PASS |
| Commit | ff23f832e | ff23f832ee93d154a5acc9fd925df7aeb6e23ed7 | PASS |
| Árbol antes de compilar | Limpio | Sin cambios staged ni unstaged | PASS |
| Divergencia upstream local | 0/0 | 0/0 | PASS |
| Node | 22.23.5 | v22.23.5 | PASS |
| npm | 10.9.9 | 10.9.9 | PASS |
| Codex | 0.174.0 | codex-cli 0.174.0 | PASS |
| Astro | Detenido | No dev server is running | PASS |
| Build | Correcto | 9,83 s, Complete | PASS |
| Páginas | Generadas | /404.html y /index.html | PASS |
| Pagefind | Correcto | 2 HTML, 238 ms | PASS |

Registro build web@0.0.1: sincronización 17:36:59–17:37:00; tipos 3,58 s; output/mode static, web/dist/; recopilación 4,88 s; Vite 2,52 s y 337 ms; reorganización; rutas 404 +102 ms, index +50 ms, rutas 790 ms; etapa build 4,36 s; Pagefind 238 ms; total 9,83 s. Advertencias: base src/content/docs inexistente y colección docs vacía/inexistente (SP2), i18n vacía/inexistente (bilingüismo SP1/SP2), sitemap omitido por falta de site (F5). Ninguna bloqueante. No se verificó estado Git posterior al build en la salida mostrada. PT0.5.4 cerrado 100 %, PT0.5 4/8 = 50 %. Pendientes scripts aprobados, AGENTS operativo y consolidación; causa raíz background desconocida, alternativa validada.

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

Dependencias de desarrollo aprobadas, exactas: @astrojs/check 0.9.12, typescript 6.0.3, eslint 10.16.0, @eslint/js 10.0.1, eslint-plugin-astro 3.2.3, typescript-eslint 8.74.0, prettier 3.10.2, prettier-plugin-astro 1.1.2, vitest 5.1.2. TS 7 excluido por peers; Vite 8.4.1 conservado sin declaración directa. Resolución temporal PASS; lockfile local +186 registros, cero eliminaciones y cero cambios de versión por ruta; 12/12 versiones protegidas. npm ci engine-strict: 557 paquetes, nueve versiones exactas, siete opcionales físicos conservados, dos extraneous directos; build 14,42 s, dos páginas y Pagefind PASS, npm audit cero vulnerabilidades notificadas. Advertencias docs/i18n/site conocidas. Solo package.json y package-lock.json modificados localmente; no consolidados. No se acredita todavía ejecución completa de analizadores ni pruebas. Playwright y axe-core reservados PT0.5.6.

Configuración propuesta (no implementada): ESLint flat config JS/TS/Astro, Prettier plugin Astro, Vitest Node, scripts check/lint/format:check/format/test/test:watch/quality; verificar interfaces reales y diagnóstico inicial antes de fijar configuración.

### PT0.5.5.7 — Inspección inicial y configuración candidata (2026-12-06)

Astro Check inicial: 15 archivos, 0 errores, 0 warnings, 0 hints; advertencia de colección docs conocida. Exports locales confirman JS recommended, TS recommended, Astro flat/recommended y plugin Prettier Astro. Inventario 15 archivos fuente; tsconfig strict conservado; solo manifiesto y lockfile modificados. Configuración candidata: ESLint flat recommended JS/TS/Astro, Prettier plugin Astro dos espacios/comillas simples, Vitest Node, scripts check/lint/format:check/format/test/test:watch/quality; quality incluye build y no oculta ausencia de pruebas. No reformatear automáticamente ni crear pruebas artificiales. Validar configuración y diagnóstico antes de aceptación; 6/8 actividades, configuración en curso. Sin nuevas dependencias ni consolidación técnica.

### PT0.5.5.7 — Configuración candidata incorporada localmente (2026-12-06)

Usuario confirma siete scripts nuevos y cuatro originales preservados. Archivos locales nuevos eslint.config.mjs, .prettierrc.mjs, .prettierignore, vitest.config.ts; modificados package.json y package-lock.json exclusivamente. git diff --check sin salida para archivos seguidos; no cubre archivos nuevos. Configuración candidata incorporada, aún no aceptada: comprobar contenido y ejecutar check, lint, format:check, test y build por separado, sin escrituras automáticas. Ausencia de pruebas no equivale a PASS. Script quality secuencial pendiente de validación. PT0.5.5 6/8; no consolidación ni cambios normativos AGENTS hasta verificar configuración. Mantener cambios locales y no sincronizar aún.

### PT0.5.5.7 — Diagnóstico efectivo de herramientas (2026-12-06)

Salida local: Astro Check 17 archivos, 0 errores/warnings/hints, exit 0; ESLint exit 0; Prettier exit 1 por 14 archivos (12 Astro, tokens.css, web/AGENTS.md); Vitest arranca 5.1.2, sin pruebas, exit 1; build exit 0, 11 s, dos páginas y Pagefind, advertencias conocidas; git diff --check exit 0 limitado a archivos seguidos. Seis archivos técnicos previstos, sin cambios fuente. No se recibió el texto de eslint.config.mjs en la salida aportada; verificar contenido antes de cierre. Quality no aceptado ni ejecutado conjuntamente. Propuesta pendiente de aprobación: limitar formato automático a archivos técnicos y proteger documentos normativos/editoriales; normalización inicial controlada de 13 archivos fuente con revisión de diff y regresión; identificar prueba unitaria de requisito real sin refactorización innecesaria, o mantener ausencia de pruebas explícita. No passWithNoTests ni pruebas artificiales. No ejecutar formato ni modificar AGENTS aún. PT0.5.5 6/8, configuración en curso; no consolidación técnica.

### PT0.5.5.7 — Resolución autorizada (2026-12-06)

Usuario aprueba proteger documentación normativa/editorial del formato automático, limitar scripts a archivos técnicos, normalizar controladamente los 13 archivos fuente señalados por Prettier, preservar contenido/diseño/comportamiento Home, identificar requisitos unitarios reales sin pruebas artificiales ni refactorización innecesaria, mantener exigencia quality y no instalar dependencias adicionales. Primero previsualizar diff de formato sin escribir fuentes y comprobar configuración ESLint; después aplicar únicamente cambios revisados y validar regresión. Vitest sin pruebas no es PASS; si no hay requisito adecuado mantener pendiente explícito. PT0.5.5 6/8; configuración en curso, sin consolidación técnica autorizada. Actualizar AGENTS y texto normativo Workflow conjuntamente tras verificar reglas efectivas.

### PT0.5.5.7 — Revisión previa de formato (2026-12-06)

Protección documental y scripts técnicos confirmados; ESLint config coincide con candidata. Diff previo de 13 fuentes revisado: cambios principalmente espacios, saltos, comillas, hexadecimal equivalente y puntuación sintáctica. Riesgo de espacio entre TG y CV en Header/Footer al separar spans contiguos; preservar marcado mediante excepción localizada de Prettier y verificar salida y visualmente antes de aceptar. No aplicar formato global aún. 6/8 actividades; fuentes sin cambios según estado local. Pendiente normalización y regresión, Vitest y consolidación.

### PT0.5.5.7 — Protección localizada del wordmark PASS (2026-12-06)

Salida local confirma una directiva prettier-ignore por wordmark en Header y Footer; previsualización conserva spans TG/CV contiguos y diff únicamente añade los dos comentarios. No acredita todavía equivalencia visual en navegador. Autorizada normalización de los 13 archivos fuente previamente revisados, sin formato global ni cambios documentales locales. Comparar build antes/después, revisar diff, comprobar check/lint/formato y regresión visual desktop/tablet/móvil. Pendientes Vitest, quality y consolidación; 6/8 actividades. No sincronizar mientras cambios locales pendientes.

### PT0.5.5.7 — Normalización controlada PASS (2026-12-06)

Usuario confirma formato de 13 fuentes revisadas, Astro Check 17 archivos sin errores/warnings/hints, ESLint y Prettier PASS, builds 10.53 y 10.48 s, dos páginas y Pagefind, advertencias conocidas. diff -qr entre referencia /tmp/tgcv-format-baseline.adwF5n/dist y dist sin diferencias reportadas; evidencia de equivalencia de artefactos, no prueba visual ejecutada ni benchmark. git diff --check sin incidencias en archivos seguidos; 15 modificados y 4 nuevos previstos, documentación local intacta. Conservar referencia hasta cierre. Pendiente comprobación visual breve, identificación de requisito unitario real, Vitest, aggregate y reglas operativas/consolidación. 6/8 actividades, sin autorización de commit técnico ni publicación.

### PT0.5.5.7 — Confirmación visual y cierre de formato (2026-12-06)

Usuario confirma que Home se ve bien en escritorio 1440×900, tableta 768×1024 y móvil 390×844. Evidencia declarada por usuario, sin capturas ni comprobación independiente de interacción del menú. Junto con diff de builds sin diferencias, se acepta normalización y Prettier. Pendiente Vitest: evaluar requisito real de selección de enlaces sociales, sin dependencias ni pruebas artificiales; después control conjunto y reglas operativas. PT0.5.5 6/8, no consolidación técnica autorizada.

### PT0.5.5.7 — Extracción funcional y pruebas unitarias autorizadas (2026-12-06)

Usuario aprueba extracción mínima de selección de canales de SocialLinks.astro a src/lib/social-links.ts y ocho pruebas en src/lib/social-links.test.ts: ausencia en producción, placeholders en desarrollo, HTTPS, vacío, HTTP, espacios, mezcla y canales activos en desarrollo. Preservar regex y comportamiento existente, tipos, orden, marcado, estilos y condiciones de publicación; sin dependencias adicionales. Validar ocho pruebas, check/lint/formato/build y equivalencia con referencia de artefactos anterior. No constituye validación completa de URL ni de interacción DOM. Pendiente ejecución local y aceptación; PT0.5.5 6/8. Sin autorización de commit técnico ni publicación.

### PT0.5.5.7 — Vitest y control conjunto PASS (2026-12-06)

Salida local: ocho pruebas superadas en ejecución independiente (2.02 s) y conjunta (1.51 s); Astro Check 19 archivos 0/0/0; ESLint, Prettier, quality y build PASS (9.58 s, dos páginas, Pagefind, advertencias conocidas). diff -qr frente a /tmp/tgcv-format-baseline.adwF5n/dist sin diferencias reportadas; git diff --check limpio en archivos seguidos. Pendiente revisar nuevos archivos, reconciliar nombre del agregado con catálogo normativo, reglas operativas y AGENTS, checkpoint y consolidación supervisada. PT0.5.5 6/8 hasta cierre de configuración. No autorización de commit técnico ni publicación.

### PT0.5.5.7 — Reconciliación de comandos (2026-12-06)

Catálogo 7.4.4 revisado directamente: validate es nombre aprobado. Se indica renombrar quality sin alterar cadena estricta check/lint/format:check/test/build y repetir validación y comparación exacta de dist; recuperar configuraciones y pruebas locales para revisión. Ejecución pendiente de salida del usuario. No commit técnico, sincronización ni publicación autorizados.

### PT0.5.5.7 — Validate y revisión de configuraciones PASS (2026-12-06)

Usuario aporta scripts y contenido completo de ESLint, Prettier, exclusiones, Vitest, módulo y ocho pruebas; revisión favorable. validate sustituye quality, cadena estricta 5/5 PASS; Astro Check 19 archivos 0/0/0, Vitest 8/8 en 1.59 s, build 9.37 s dos páginas y Pagefind, advertencias conocidas; diff -qr estricto sin diferencias frente a referencia; git diff --check limpio en seguidos. Pendiente comprobar watch, revisar inventario de nuevos archivos y reglas permanentes AGENTS/Workflow, consolidación supervisada. No commit técnico autorizado. PT0.5.5 6/8.


### Estado de consolidación PT0.5.5 — 2026-12-06

PT0.5.5: consolidación técnica verificada en GitHub, commit 2c704ccb7d7da6cd5127b9bd38d9261f2aa55900, rama strategy/tgcv-web-master. 21 archivos (15 modificados, 6 nuevos), 2913 inserciones y 269 eliminaciones. Validación local final aportada por usuario: Astro Check 19 archivos 0/0/0, ESLint y Prettier PASS, Vitest 8/8 (1,51 s), build 9,78 s, dos páginas y Pagefind; advertencias docs/i18n/site conocidas. Push y árbol limpio, divergencia 0/0 según salida local; cabecera, inventario y package.json recuperados directamente de GitHub. Nueve devDependencies exactas, validate secuencial estricto; test:watch confirmado por usuario. Instalación limpia final no repetida; dos extraneous residuales no se eliminan manualmente. No equivale a validación integral de navegador, accesibilidad o Codex. PT0.5.5.8 técnicamente completado; cierre formal en Development Progress tras reconciliación. PT0.5.6 requiere autorización expresa.


### PT0.5.6.2 — Inventario local (2026-12-06)

PASS según salida de diagnóstico aportada por dirección: Ubuntu 24.04.5 LTS x86_64, Node 22.23.5, npm 10.9.9, 8 CPU, RAM 7,7 GiB (7,1 disponibles), swap 2 GiB, espacio libre /mnt/c 181 GB y raíz WSL 947 GB. No se detectan navegadores en PATH WSL, dependencias Playwright/axe-core en npm ls ni caché Playwright en ruta consultada; no implica ausencia de navegadores Windows. Git local limpio en df83cabd2, upstream local coincidente; commits documentales posteriores pendientes de fetch y sincronización. Recursos suficientes para selección, compatibilidad específica y bibliotecas de sistema pendientes de comprobación. Sin instalaciones ni cambios técnicos. PT0.5.6.2 cerrado, 2/8 (25 %); siguiente PT0.5.6.3 compatibilidad y selección, sin instalación hasta autorización expresa.


### PT0.5.6.3 — Selección aprobada y cierre (2026-12-06)

Dirección aprueba @playwright/test 1.65.2 y @axe-core/playwright 4.14.1 como devDependencies exactas; Chromium, Firefox y WebKit; headless habitual, headed cuando proceda. Resolución temporal estricta PASS: cinco registros añadidos, cero eliminados y cero versiones existentes modificadas. Inventario preliminar 21/24 presentes; requisitos efectivos y arranque pendientes. PT0.5.6.3 cerrado; PT0.5.6 3/8 (37,5 %). PT0.5.6.4 autorizado: sincronizar documentación, preparar y verificar manifest y lockfile, npm ci, consultar requisitos efectivos, solicitar autorización separada para paquetes Ubuntu, instalar navegadores, verificar arranque de tres motores y ejecutar npm run validate. No sudo ni cambios de sistema sin autorización específica; preservar versiones existentes, diseño y comportamiento Home. No se ha instalado nada todavía.


### PT0.5.6.4 — Resultado técnico verificado, consolidación pendiente (2026-12-06)

Instalación local verificada: @playwright/test 1.65.2 y @axe-core/playwright 4.14.1 exactos; npm ci engine-strict/strict-peer-deps/include=optional PASS, 562 paquetes, cinco registros nuevos sin cambios de versiones existentes. Dependencias Ubuntu: simulación autorizada 118 nuevas/12 actualizadas/0 eliminadas; dpkg --audit limpio y Playwright install-deps --dry-run confirma requisitos satisfechos; no se dispone del log íntegro de transacción APT. Chromium 159.0.8154.6 rev1255, Firefox 159.0 rev1572, WebKit 27.2 rev2388, headless shell 1255 y FFmpeg 1013; caché externa 1,3 GB. Arranque headless, HTML y JS 3/3 PASS. npm run validate 5/5 PASS, 19 archivos 0/0/0, Vitest 8/8, build 9,67 s, dos páginas y Pagefind. Avisos docs/i18n/site conocidos. SHA256 manifest y lock coinciden con instalación. Solo dos archivos técnicos modificados, 75 inserciones. Scripts test:e2e y test:a11y pendientes; no se acredita auditoría axe ni aceptación visual. Commit técnico pendiente de autorización.


### PT0.5.6.4 — Consolidación y cierre (2026-12-06)

Dirección autorizó expresamente commit/push y sincronización. Commit técnico e710bbc7ef531e45f2dfb67fae8af93d1249311b verificado directamente en GitHub: únicamente web/package.json y web/package-lock.json, 75 inserciones según salida local y diff remoto, dos devDependencies exactas y cinco registros nuevos; sin cambios de scripts ni versiones previas. Rebase sin conflictos, hashes 2/2, árbol limpio y divergencia 0/0 en el checkpoint técnico aportado. PT0.5.6.4 cerrado técnicamente; PT0.5.6 4/8 (50 %), PT0.5 5/8 (62,5 %). Siguiente .5 configuración, previa sincronización de estos cierres documentales. No se acredita aún prueba Home, axe ni operacionalización integral.


### PT0.5.6.5 — Configuración aprobada (2026-12-06)

Dirección aprueba arquitectura y secuencia PT0.5.6.5: tests/e2e y tests/a11y separados de Vitest; configuración compartida playwright.config.ts; matriz Chromium, Firefox y WebKit × escritorio 1440×900, tableta 768×1024, móvil 390×844 CSS px (9 combinaciones). Servidor gestionado por Playwright independiente del habitual; headless, ejecución serial inicial, cero reintentos, capturas y trazas en fallo, informes terminal y HTML local, artefactos excluidos de Git. Objetivo WCAG 2.2 AA sin certificación integral. Mantener npm run validate sin cambios; añadir test:e2e y test:a11y; evitar descubrimiento cruzado Vitest/Playwright. Sin referencias visuales permanentes hasta PT0.6. Secuencia: aprobación, configuración Playwright, separación de ámbitos, exclusiones, scripts, verificación y consolidación autorizada. Estado aprobado, no implementado.


### PT0.5.6.5 — Paso 2: configuración local (2026-12-06)

Configuración local creada y revisada estáticamente: playwright.config.ts, testDir ./tests, testMatch e2e/**/*.spec.ts y a11y/**/*.spec.ts, nueve proyectos por motor y viewport, workers 1, fullyParallel false, retries 0, timeout 30000, forbidOnly true, reportes list/html open never, outputDir test-results, headless, screenshot only-on-failure, trace retain-on-failure. Servidor npm run build && npm run preview -- --host 127.0.0.1 --port 4322, URL loopback, reuseExistingServer false, timeout 120000. ESLint y Prettier PASS según salida local. Pendiente validación integrada y commit.


### PT0.5.6.5 — Paso 3: separación de ámbitos (2026-12-06)

Vitest local actualizado: import configDefaults desde vitest/config y exclude [...configDefaults.exclude, 'tests/e2e/**', 'tests/a11y/**']; ámbitos include y entorno node preservados. ESLint, Prettier y Vitest 8/8 (1,53 s) PASS según salida local. Aislamiento efectivo con pruebas reales pendiente.


### PT0.5.6.5 — Paso 4: exclusiones de artefactos (2026-12-06)

Paso 4: .gitignore local incorpora playwright-report/ y test-results/. Prettier y ESLint ya contienen ambas exclusiones, sin modificación. git check-ignore confirma HTML, JSON, ZIP y PNG; git diff --check PASS. Fuentes y configuraciones de pruebas permanecen versionables.


### PT0.5.6.5 — Paso 5: scripts npm (2026-12-06)

Paso 5: package.json local incorpora test:e2e = playwright test tests/e2e/ y test:a11y = playwright test tests/a11y/. Catálogo 13 scripts, 11 anteriores preservados, validate inalterado. Prettier, SHA256 lockfile y diff --check PASS. Scripts configurados, ejecución real pendiente.


### PT0.5.6.5 — Control 6.1: regresión integrada (2026-12-06)

Salida local npm run validate 5/5 PASS: Astro Check 20 archivos, 0 errores/advertencias/hints; ESLint y Prettier PASS; Vitest 8/8 en 1,56 s; build 2 páginas en 9,89 s; Pagefind 2 HTML. Avisos conocidos docs/i18n/site no bloqueantes para este alcance. Control 6.1 cerrado; 6.2 configuración y descubrimiento y 6.3 servidor Preview pendientes. PT0.5.6.5 permanece 5/7 (71,4 %). No acredita pruebas funcionales ni accesibilidad.


### PT0.5.6.5 — Control 6.2: configuración y descubrimiento (2026-12-06)

Salida local Playwright 1.65.2: carga de configuración y reconocimiento de nueve proyectos PASS; ambos ámbitos tests/e2e/ y tests/a11y/ con --list devuelven 0 pruebas y código 1 No tests found, esperado sin pruebas implementadas. No se acredita ejecución de proyectos ni aislamiento efectivo con pruebas reales. Git diff --check PASS; cuatro archivos técnicos previstos. Control 6.2 cerrado; siguiente 6.3 comprobación independiente del servidor Preview, gestión automática Playwright pendiente de pruebas reales. PT0.5.6.5 5/7 (71,4 %).


### PT0.5.6.5 — Control 6.3 y cierre de verificación (2026-12-06)

Control 6.3: salida local Astro Preview 7.4.14 listo en 84 ms, loopback 4322, HTTP 200; Chromium 159.0.8154.6, Firefox 159.0 y WebKit 27.2 conectividad HTTP 200 3/3 PASS. Cierre y liberación de puerto PASS, diff --check PASS, cuatro archivos técnicos previstos. Paso 6 cerrado: regresión integrada 5/5, reconocimiento proyectos 9/9, conectividad 3/3. PT0.5.6.5 6/7 (85,7 %); siguiente consolidación técnica y documental previa autorización de commit/push. No acredita gestión automática del servidor por Playwright, ejecución de matriz, aislamiento efectivo con pruebas reales, aceptación funcional, visual ni accesibilidad. Estos controles quedan pendientes en actividades correspondientes.


### PT0.5.6.5 — Consolidación técnica (2026-12-06)

Configuración técnica consolidada en e2c4b68b2745c6893740cb6082d2aa964fbba0f3, verificado directamente en GitHub: cuatro archivos previstos, scripts separados, validate intacto, matriz de nueve proyectos y exclusiones. Salida local: 55 inserciones/1 eliminación, lockfile intacto, hashes 4/4, rebase sin conflictos, push y divergencia 0/0. Configuración y conectividad verificadas; ejecución real de pruebas, aislamiento efectivo y gestión automática del servidor pendientes de PT0.5.6.6/.7. No acredita aceptación visual ni WCAG. Siguiente sincronización documental antes de iniciar PT0.5.6.6.


### PT0.5.6.6 — Organización de pruebas aprobada (2026-12-06)

Cinco archivos web/tests/e2e/: home.spec.ts, navigation.spec.ts, responsive.spec.ts, keyboard.spec.ts, production.spec.ts. Catálogo F01–F41 en Acceptance Criteria. Matriz existente nueve proyectos sin cambios; controles compactos seis proyectos; anchuras adicionales 320/640/641/768/769/1024/1025 mediante viewport dinámico. Selectores semánticos, esperas automáticas, independencia; sin nuevas dependencias, cambios de configuración ni referencias visuales permanentes. Implementación y ejecución pendientes.


### PT0.5.6.6 — Control 4.1: home.spec.ts (2026-12-06)

Salida local aportada por dirección: web/tests/e2e/home.spec.ts creado, ESLint y Prettier PASS, descubrimiento F01–F06 en nueve proyectos, 54 instancias en un archivo, git diff --check PASS, rama correcta y tests/ sin seguimiento; sin modificaciones versionadas. Implementación local y descubrimiento verificados, ejecución funcional pendiente. F06 limitado a carga y recorrido inicial; comprobar selectores y aserciones en ejecución real. Control 4.1 cerrado en alcance estático; paso 4 1/6 (16,7 %), PT0.5.6.6 3/7. Siguiente 4.2 navigation.spec.ts. Sin commit/push técnico.


### PT0.5.6.6 — Control 4.2: navigation.spec.ts (2026-12-06)

Salida local aportada por dirección: navigation.spec.ts creado, ESLint y Prettier PASS, descubrimiento F01–F26 en nueve proyectos, 234 instancias en dos archivos (54 Home, 180 navegación); 207 aplicables previstas y 27 exclusiones justificadas de menú compacto en escritorio, pendientes de verificación real. Git diff --check PASS, rama correcta, tests/ sin seguimiento. Control 4.2 cerrado en alcance estático; paso 4 2/6 (33,3 %), controles definidos 26/41, PT0.5.6.6 3/7. Siguiente 4.3 responsive.spec.ts. Sin ejecución funcional ni commit/push técnico.


### PT0.5.6.6 — Control 4.3: responsive.spec.ts (2026-12-06)

Salida local aportada por dirección: ESLint y Prettier PASS; F27–F34 descubiertos en nueve proyectos, 72 instancias nuevas, 306 acumuladas en tres archivos; 267 aplicables previstas y 39 exclusiones justificadas pendientes de ejecución. F33–F34 una vez por motor en escritorio; F34 recorre 320/640/641/768/769/1024/1025 CSS px, timeout 90 s; tolerancias geométricas 2 px por fila y 1 px de overflow. Contraste previo con Home Experience §27.38 y CSS de seis componentes. No sustituye aceptación visual. Git diff --check PASS, rama correcta, tests/ sin seguimiento. Control 4.3 cerrado en alcance estático; paso 4 3/6 (50 %), controles definidos 34/41, PT0.5.6.6 3/7. Siguiente 4.4 keyboard.spec.ts. Sin ejecución funcional ni commit/push técnico.


### PT0.5.6.6 — Control 4.4: keyboard.spec.ts (2026-12-06)

Salida local aportada por dirección: ESLint y Prettier PASS; F35–F38 descubiertos en nueve proyectos, 36 instancias nuevas, 342 acumuladas en cuatro archivos; 303 aplicables previstas y 39 exclusiones justificadas pendientes de ejecución. Tab/Shift+Tab, foco visible (contorno sólido 3 px #176B78 y offset 3 px), exclusión de contenido oculto y activación Enter de nueve enlaces; F38 timeout específico 90 s. Contraste previo con estilos globales, tokens y Acceptance Criteria. CSS de foco no certifica percepción, contraste ni ausencia de ocultación. Git diff --check PASS, rama correcta, tests/ sin seguimiento. Control 4.4 cerrado en alcance estático; paso 4 4/6 (66,7 %), controles definidos 38/41, PT0.5.6.6 3/7. Siguiente 4.5 production.spec.ts. Sin ejecución funcional ni commit/push técnico.


### PT0.5.6.6 — Control 4.5: production.spec.ts (2026-12-06)

Salida local aportada por dirección: ESLint y Prettier PASS; F39–F41 descubiertos en nueve proyectos, 27 instancias nuevas, 369 acumuladas en cinco archivos; 330 aplicables previstas y 39 exclusiones justificadas pendientes de ejecución. F39/F41 comprueban ausencia DOM, F40 introducción visible y texto íntegro. F41 ausencia total de canales responde a configuración actual y deberá adaptarse al incorporar canales definitivos autorizados. Contraste previo con NewPossibilities, SocialLinks, social-links.ts, index.astro y configuración Playwright. Git diff --check PASS sobre archivos versionados; rama correcta, tests/ sin seguimiento. Control 4.5 cerrado en alcance estático; paso 4 5/6 (83,3 %), controles definidos 41/41, PT0.5.6.6 3/7. Siguiente 4.6 verificación conjunta. Sin ejecución funcional ni commit/push técnico.


### PT0.5.6.6 — Control 4.6 y cierre del paso 4 (2026-12-06)

Salida local aportada por dirección: inventario exacto 5 archivos, F01–F41 únicos y asignados correctamente, patrones prohibidos comprobados sin coincidencias, dos condiciones skip coherentes con especificación; Astro check 25 archivos, 0 errores/warnings/hints (aviso de loader Starlight por directorio docs ausente, no bloqueante); ESLint y Prettier PASS. Descubrimiento JSON 9/9 proyectos, 41 instancias por proyecto, 369 total, 330 aplicables previstas, 39 exclusiones previstas (32/39/39 aplicables por motor). Git diff --check PASS, ningún archivo versionado modificado, exactamente cinco archivos nuevos sin seguimiento. Huellas SHA-256 locales antes de ejecución:

- home.spec.ts: e761a5071d1d1d6a0096735c017b1d135dc200749ea7375e8d2b7fc89e5db406
- keyboard.spec.ts: 09ba52a8c9f8c038cb3fb93e475e8e59c8a667b22d778d65063c35fe0320f50b
- navigation.spec.ts: fbdf355bdbb9597b10eaf043a02cef34bc1bb1392d56a097f8c6785c0e1aca1e
- production.spec.ts: 3fd085b5882d2a953fcc54342bda0a4fdcb8522d850017ef36cdb336a3fcbea0
- responsive.spec.ts: 83787d86dfdaf13d5ab6a891f7cc641f3f3c18dae3adbeb8df758d7b547f6913

Control 4.6 cerrado en alcance estático; paso 4 6/6 (100 %), PT0.5.6.6 4/7 (57,1 %). Siguiente paso 5: ejecución funcional, gestión automática servidor, aislamiento efectivo Vitest y validate 5/5. El descubrimiento y los patrones estáticos no acreditan corrección semántica ni PASS funcional; exclusiones reales pendientes. Sin commit/push técnico ni aceptación visual o WCAG.


### PT0.5.6.6 — Control 5.1: preflight (2026-12-06)

Salida local aportada por dirección: P01–P07 PASS, cinco SHA-256 coincidentes con 4.6, rama correcta, archivos versionados intactos; Node 22.23.5, npm 10.9.9, Astro 7.4.14, Playwright 1.65.2, axe 4.14.1, Vitest 5.1.2, TypeScript 6.0.3. Arranque/cierre headless Chromium 159.0.8154.6, Firefox 159.0 y WebKit 27.2 PASS. Puerto loopback 4322 libre, tres blobs de configuración coincidentes con GitHub y artefactos ignorados. P08 evaluado PASS: WSL2 Linux 6.18.33.2, 8 CPU, 7.7 GiB RAM total/7.0 disponibles, swap 2 GiB libre, almacenamiento Windows 174 GB y Linux 946 GB disponibles; recursos razonablemente suficientes para un trabajador, sin garantía de consumo durante ejecución. Preflight 8/8; control 5.1 cerrado, paso 5 1/5 (20 %), PT0.5.6.6 4/7. Siguiente 5.2 ejecución completa Playwright con configuración aprobada, 369 descubiertas/330 aplicables/39 exclusiones previstas, cero reintentos. Ciclo automático servidor, aislamiento efectivo Vitest y validate pendientes. Sin ejecución funcional ni commit/push técnico.


### PT0.5.6.6 — Control 5.2: primera ejecución funcional (2026-12-06)

Salida local aportada por dirección: npm run test:e2e, 369 instancias, un trabajador, 327 PASS/3 FAIL/39 skip justificados, 99,09 % de 330 aplicables; Chromium 110/110, Firefox 107/110, WebKit 110/110; 6/9 proyectos íntegramente superados. F38 falla en Firefox desktop/tablet/mobile, keyboard.spec.ts línea 196, esperado HTTP 200 recibido 304. Hipótesis pendiente de confirmar: aserción demasiado restrictiva ante revalidación de caché, no defecto Home demostrado; comprobaciones posteriores URL/main no alcanzadas. Inicio 16:56:07, fin 17:07:30 +01:00, duración medida 678 s, exit 1; informe HTML 822K, playwright-report 6.1M, test-results 3.9M, tres capturas/trazas/contextos conservados localmente. Puerto 4322 liberado, cinco SHA-256 intactos, archivos versionados sin cambios. Control 5.2 ejecución completada con resultado FAIL de aceptación; paso 5 2/5 actividades realizadas, PT0.5.6.6 4/7. Siguiente 5.3 diagnóstico y corrección justificada de F38, preservar evidencias antes de nueva ejecución, verificar navegación efectiva sin debilitar criterio; no modificar Home sin autorización. Pendientes matriz íntegra PASS, aislamiento Vitest y validate. Sin commit/push técnico.


### PT0.5.6.6 — 5.3.1: preservación y diagnóstico F38 (2026-12-06)

Salida local aportada por dirección: evidencias originales (informes, resultados, tres trazas y cinco pruebas) preservadas fuera del repositorio en ~/TGCV-evidence/PT0.5.6.6/run-01-20261206, 10 MB, manifiesto SHA-256 verificado. Cinco huellas originales intactas, archivos versionados sin cambios. Inspección de las tres trazas Firefox: GET documento raíz 200/304/304 en cada proyecto; respuesta inicial ETag presente y Cache-Control no-cache. Cabeceras condicionales no visibles en trazas; revalidación fuertemente respaldada, intercambio completo no acreditado. F38 línea 196 exige exclusivamente 200, aserción excesivamente restrictiva para navegación con caché. No hay defecto Home demostrado; URL/main posteriores y nueve activaciones completas pendientes de verificar. 5.3.1 cerrado en alcance diagnóstico, 1/7 del control 5.3; siguiente 5.3.2 definición de corrección limitada a F38, sin excepciones por motor ni cambios Home. Sin ejecución adicional ni commit/push técnico.


### PT0.5.6.6 — 5.3.2: corrección F38 aprobada (2026-12-06)

Dirección autoriza explícitamente la corrección exclusiva de F38 en web/tests/e2e/keyboard.spec.ts: registrar espera framenavigated del marco principal antes de Enter, esperar conjuntamente respuesta de navegación y evento, admitir explícitamente HTTP 200/304, esperar load y mantener URL raíz y main visible. Preservar recorrido Tab, foco, href, nueve enlaces y nueve proyectos. Sin excepciones por motor, desactivación caché, cambios Home, otros controles, configuración o dependencias. Acceptance Criteria blob fab095f9322e8160bae9deab07705c11fed7a93d contrastado; requisito F38 no cambia, F01 mantiene 200. Validación estática, F38 9/9 y matriz completa 330 PASS/39 skip/0 FAIL pendientes. 5.3.2 cerrado, 2/7 del control 5.3; siguiente 5.3.3 implementación local controlada. Sin autorización de commit/push técnico.


### PT0.5.6.6 — 5.3.3: implementación controlada F38 (2026-12-06)

Salida local aportada por dirección: SHA-256 original y cmp con copia preservada PASS; diff único en F38 incorpora framenavigated del marco principal, Promise.all con respuesta, HTTP 200/304 y espera load, preservando URL/main. Prettier compacta Promise.all sin cambio semántico. F35–F37 intactos, otros cuatro SHA-256 coincidentes, rama correcta, cinco archivos nuevos sin seguimiento y ningún archivo versionado modificado. Nueva SHA-256 keyboard.spec.ts: a628f9c7e570d1908fb61dac22b9014640b05749b6e708713e1620f44cb4d638. Control 5.3.3 cerrado en alcance de implementación, 3/7 del control 5.3 (42,9 %). Siguiente 5.3.4 verificación estática de corrección, después F38 9/9 y matriz completa. Sin ejecución funcional adicional ni commit/push técnico; eficacia pendiente.


### PT0.5.6.6 — 5.3.4: aislamiento de artefactos Playwright autorizado (2026-12-06)

Verificación estática comunicada: V01–V08 completados, Astro Check 33 archivos, 0 errores, 0 warnings, 183 hints; ESLint y Prettier PASS; F38 descubierto 9/9, matriz 369 (330 aplicables previstas, 39 exclusiones), manifiesto original verificado. Muestra diagnóstica confirma análisis de playwright-report/trace/sw.bundle.js y uiMode.DuLwZHRf.js; atribución de los 183 hints aún pendiente de comprobación completa. Dirección autoriza modificar exclusivamente web/tsconfig.json además de F38: añadir playwright-report y test-results a exclude, preservando dist, include y strict. No suprimir diagnósticos fuente ni borrar evidencias. Validar con informes presentes, comprobar integridad y descubrimiento. 5.3.4 permanece abierto hasta verificar resultado; 5.3 sigue 3/7. Sin autorización de commit/push técnico.


### PT0.5.6.6 — 5.3.4: verificación estática completada (2026-12-06)

Resultados locales aportados por dirección: V01–V08 PASS tras resolución de incidencias. Los 183 hints procedían de cuatro JS generados en playwright-report (91+66+14+12). tsconfig.json excluye dist, playwright-report y test-results, preservando strict e include; diff único autorizado, blob local abreviado e055b492a. Astro Check con artefactos presentes: 25 archivos, 0 errores/warnings/hints. ESLint/Prettier PASS, cinco huellas intactas, F38 descubierto 9/9 y matriz 369 (330 aplicables previstas, 39 exclusiones). Descubrimiento --list con reporter HTML configurado regeneró informe temporal (27 archivos ausentes y una huella distinta); copia histórica externa verificada íntegra mediante SHA256SUMS, 6.1 MB informe, 3.9 MB resultados, 40 KB pruebas, tres trazas Firefox. Git diff --check PASS, único archivo versionado modificado web/tsconfig.json y cinco pruebas nuevas. Procedimiento preventivo: para descubrimiento usar --list --reporter=json explícito, guardar salida fuera del repositorio; preservar informes/resultados antes de nuevas ejecuciones y verificar manifiestos. No restaurar informe temporal innecesariamente. 5.3.4 cerrado, 4/7 del control 5.3; siguiente 5.3.5 ejecución específica F38 9/9. Eficacia funcional pendiente, sin commit/push técnico autorizado.


### PT0.5.6.6 — 5.3.5: ejecución específica F38 PASS (2026-12-06)

Salida local aportada por dirección: preflight PASS; F38 9/9 PASS, un worker, sin fallos, exclusiones ni reintentos, exit 0, duración total 216 s (runner 3.5 min). Chromium desktop/tablet/mobile 6.5/6.1/5.3 s; Firefox 8.5/9.0/8.9 s; WebKit 11.9/13.1/8.9 s. 81 activaciones verificadas por inferencia del código de prueba y nueve ejecuciones exitosas, no contador independiente. Puerto 4322 liberado; seis huellas técnicas intactas, diff check PASS, rama correcta, único archivo versionado modificado tsconfig.json y cinco pruebas nuevas. Evidencias externas ~/TGCV-evidence/PT0.5.6.6/F38-20261206-203535 (564 KB), manifiesto SHA256SUMS PASS, .last-run.json passed sin failedTests; informe y resultados dirigidos fuera del repositorio. Copia histórica verificada en preflight. Corrección F38 eficaz en nueve proyectos, sin acreditar todavía ausencia de regresiones en matriz completa. 5.3.5 cerrado, control 5.3 5/7; siguiente 5.3.6 matriz completa 369 instancias, 330 aplicables y 39 exclusiones justificadas previstas. Sin commit/push técnico autorizado.


### PT0.5.6.6 — 5.3.6: matriz funcional completa PASS (2026-12-06)

Salida local aportada por dirección: segunda matriz 369 instancias, 330 passed, 39 skipped previstas, 0 fallos, exit 0, runner 9.4 min, total 571 s; frente a primera matriz 327 passed, 3 failed, 39 skipped, 678 s. F38 corregido sin regresiones detectadas. Puerto 4322 liberado, seis huellas técnicas intactas, diff check PASS, rama strategy/tgcv-web-master, único archivo versionado modificado web/tsconfig.json y cinco pruebas nuevas. Evidencias externas ~/TGCV-evidence/PT0.5.6.6/run-02-20261206-204111 (908 KB), manifiesto SHA256SUMS PASS, .last-run.json passed y failedTests vacío. Referencias históricas: run-01-20261206 (10 MB, 327/330), F38-20261206-203535 (564 KB, 9/9), ambas verificadas en preflight según procedimiento ejecutado. Resultados locales comunicados, no inspección directa de archivos externos; distribución 9/9 y exclusiones justificadas inferidas de matriz aprobada y totales, pendiente contraste detallado en 5.3.7. 5.3.6 cerrado, control 5.3 6/7; siguiente 5.3.7 persistencia y cierre de incidencias. Pendientes 5.4 ciclo servidor y aislamiento Vitest, 5.5 validate y cierre; no commit/push técnico autorizado ni aceptación de accesibilidad/visual.


### PT0.5.6.6 — 5.3.7: acta de cierre (2026-12-06)

Auditoría A01–A04 aportada por dirección: 369 pares únicos proyecto/control, F01–F41 completos; cada motor escritorio 32 PASS/9 SKIP, tablet y móvil 39 PASS/2 SKIP cada uno; F18–F26 6 PASS/3 SKIP cada uno, F33–F34 3 PASS/6 SKIP cada uno, restantes 9 PASS. 39 exclusiones coinciden exactamente con conjunto autorizado. Tres manifiestos e informes HTML verificados, seis huellas técnicas intactas, diff check y rama PASS. A05: F38 corregido (200/304 con navegación efectiva), 183 hints aislados mediante tsconfig strict, regeneración de informe mitigada con reporter explícito y almacenamiento externo. A06: cierre 5.3.7 y 5.3 7/7, paso 5 actividades 3/5; siguiente 5.4 ciclo servidor y aislamiento Vitest, después 5.5 validate. PT0.5.6.6 4/7, PT0.5.6 y PT0.5 5/8. Sin autorización commit/push técnico; no aceptación visual ni accesibilidad. Evidencias locales comunicadas, no acceso directo.


### PT0.5.6.6 — 5.4: ciclo servidor y aislamiento Vitest

PT0.5.6.6 — 5.4 cerrado (2026-12-06): V01–V06 PASS en alcance actual. Ciclo automático Playwright respaldado por ejecuciones anteriores con puerto libre antes/después; Vitest 5.1.2 descubre exclusivamente src/lib/social-links.test.ts, 8/8 PASS en 1.63 s, ningún E2E descubierto, puerto 4322 libre tras Vitest. Exclusión a11y configurada, comprobación empírica pendiente de implementación. Nueve huellas técnicas intactas, diff check PASS, rama correcta, único cambio versionado tsconfig.json y cinco pruebas nuevas. Evidencias externas ~/TGCV-evidence/PT0.5.6.6/5.4-20261206-205605, manifiesto SHA256SUMS PASS. Salida aportada desde V04, V01–V03 respaldados por configuración previamente verificada, ejecuciones anteriores y finalización del bloque set -e; no inspección directa de archivos locales. Paso 5: 4/5 (80 %); siguiente 5.5 validación integrada y cierre. PT0.5.6.6 4/7; PT0.5.6 y PT0.5 5/8. Sin autorización commit/push técnico.

### PT0.5.6.6 — 5.5: validación integrada y cierre del paso 5 (2026-12-06)

PT0.5.6.6 — 5.5 cerrado (2026-12-06): V01–V08 PASS en alcance comprobado. Salida local aportada por dirección, HEAD 94c06bf270dec1ed196cea38004a69dc278ac219, Node 22.23.5, npm 10.9.9. npm run validate: check 25 archivos 0/0/0, ESLint y Prettier PASS, Vitest 8/8 en 1,61 s, build 10,57 s, dos páginas y Pagefind. Advertencias conocidas docs/i18n/site no bloqueantes. Puerto 4322 libre antes/después; estado Git y diffs staged/unstaged idénticos, tsconfig.json modificado y tests/ sin seguimiento; no se verifica individualmente contenido no versionado. Evidencias ~/TGCV-evidence/PT0.5.6.6/5.5-20261206-205850, siete huellas SHA256 PASS según salida, sin acceso directo local. Matriz funcional previa 330 PASS/39 exclusiones autorizadas/0 FAIL. Paso 5 cerrado 5/5; PT0.5.6.6 5/7 (71,4 %); PT0.5.6 y PT0.5 5/8 (62,5 %). Siguiente paso 6, sujeto a procedimiento vigente. Sin autorización commit/push técnico, sin aceptación visual ni accesibilidad; aislamiento a11y empírico pendiente.

### PT0.5.6.6 — Paso 6: evaluación y aceptación funcional (2026-12-06)

PT0.5.6.6 — Paso 6 cerrado (2026-12-06): PASS — aceptación funcional acotada de Home. 6.1 cobertura F01–F41, 9 proyectos, 330 PASS/39 exclusiones autorizadas/0 FAIL; 6.2 F38 resuelto, aislamiento de artefactos y preservación de informes mitigados; 6.3 sin regresiones detectadas, validate 5/5; 6.4 auditoría local aportada por dirección a las 21:07:19+01:00, HEAD 94c06bf270dec1ed196cea38004a69dc278ac219, inventario exacto seis archivos, puerto libre, cinco manifiestos actuales 61/61 entradas (43/4/4/3/7). Cinco SHA256 de pruebas coinciden con referencias históricas; tsconfig conforme por diff, JSON y blob abreviado e055b492a, no por SHA256 histórico. Los manifiestos consultados no contenían las huellas técnicas; contraste documental alternativo. 6.5 dictamen PASS funcional, no visual/WCAG ni publicación. Paso 6 5/5; PT0.5.6.6 6/7 (85,7 %); PT0.5.6 y PT0.5 5/8 (62,5 %). Siguiente paso 7 consolidación técnica y documental, pendiente autorización técnica y sincronización. Sin acceso directo a evidencias locales ni nuevas ejecuciones; aislamiento a11y empírico pendiente.

Huellas SHA-256 actuales aportadas en A03 (rutas relativas a web/):

- tsconfig.json: 65fe0728eac0a902b13a41cae18e1063938b3e1a8c86cde72a41d9a06cbea49a
- tests/e2e/home.spec.ts: e761a5071d1d1d6a0096735c017b1d135dc200749ea7375e8d2b7fc89e5db406
- tests/e2e/navigation.spec.ts: fbdf355bdbb9597b10eaf043a02cef34bc1bb1392d56a097f8c6785c0e1aca1e
- tests/e2e/responsive.spec.ts: 83787d86dfdaf13d5ab6a891f7cc641f3f3c18dae3adbeb8df758d7b547f6913
- tests/e2e/keyboard.spec.ts: a628f9c7e570d1908fb61dac22b9014640b05749b6e708713e1620f44cb4d638
- tests/e2e/production.spec.ts: 3fd085b5882d2a953fcc54342bda0a4fdcb8522d850017ef36cdb336a3fcbea0

### PT0.5.6.6 — Paso 7: consolidación técnica y acta documental (2026-12-06)

PT0.5.6.6 — Consolidación técnica y cierre documental (2026-12-06): PASS funcional acotado Home; pasos 1–6 cerrados, 7.1–7.6 PASS; 7.7 persistencia documental en curso, sincronización local final pendiente. Commit técnico a4c4f76f85352c74696b981a133e9591d073ce27, rama strategy/tgcv-web-master, base 22a5de14be6f4a65fa4d8000e2c2af3bfa0115a3. 41 controles, 330 PASS/39 exclusiones autorizadas/0 FAIL, 9 proyectos, validate 5/5, tres incidencias resueltas o mitigadas. 7.1–7.2: 66 commits incorporados por fast-forward, diferencia neta seis documentos, 402 inserciones/2 eliminaciones, huellas técnicas intactas. 7.3: cinco manifiestos 61/61, selector corregido a SHA256SUMS; sin anclaje externo. 7.4: staging 8/8, cinco altas y una modificación, SHA256 6/6. Dirección aprobó expresamente secuencia y commit/push; 7.5: 8/8, push ordinario, 896 inserciones/1 eliminación, árbol limpio y divergencia 0/0 según salida local. 7.6: comparación directa GitHub un commit y seis archivos, igualdad rama/commit y SHA256 recalculado 6/6. Sin nuevas pruebas, merge a main ni despliegue. Tras sincronización final conforme: PT0.5.6.6 7/7 (100 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). Siguiente actividad prevista: accesibilidad automatizada (.7), previa confirmación de planificación y autorización; aislamiento a11y empírico pendiente. No conformidad WCAG ni aceptación visual.

### PT0.5.6.6 — Acta de cierre definitivo (2026-12-06)

PT0.5.6.6 — CERRADO 7/7 (100 %) — 2026-12-06. Dirección aporta salida D01–D06 PASS a las 21:21:17+01:00: fast-forward a4c4f76f85352c74696b981a133e9591d073ce27..204c8158dbdf12431b18a7bdebc523e0e54aad3d, cinco commits y cinco documentos exclusivamente, 25 inserciones/5 eliminaciones, SHA256 técnicos 6/6, divergencia 0/0, árbol limpio, puerto 4322 libre. Paso 7 cerrado 7/7; PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). PASS funcional acotado Home; 330 PASS/39 exclusiones autorizadas/0 FAIL, 9 proyectos, validate 5/5, manifiestos 61/61, verificación independiente GitHub 6/6. Siguiente PT0.5.6.7 — accesibilidad y evaluación, confirmado en Work Packages y Acceptance Criteria, pendiente especificación y autorización de ejecución. No conformidad WCAG, aceptación visual, publicación ni operacionalización completa. La sincronización acreditada precede a esta acta final; incorporar esta actualización en el preflight siguiente.

### PT0.5.6.7 — Inventario y especificación aprobados (2026-12-07)

PT0.5.6.7 — Inventario y especificación aprobados expresamente por dirección (2026-12-07); pasos 1–2 cerrados metodológicamente (5/5 y 6/6), paso 3 persistencia documental en curso hasta verificación 6/6. PT0.5.6.7 2/7 (28,6 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). PT0.5.6.6 permanece cerrado. No autorización de implementación, ejecución, instalación, commit técnico, merge a main ni publicación. Siguiente: verificar persistencia y solicitar autorización técnica para paso 4.

Lock blob 89eef82e079c0573283545e4e70e346d1f0267e3: @playwright/test 1.65.2, @axe-core/playwright y axe-core 4.14.1, integridades SHA512 declaradas; instalación local pendiente de verificar. WCAG 2.2 A/AA: wcag2a, wcag2aa, wcag21a, wcag21aa, wcag22a si existe, wcag22aa; verificar catálogo efectivo axe.getRules() y aplicabilidad normativa, incluidas reglas heredadas; best-practice separado, AAA fuera del objetivo. Familias RN01–13: alternativas, semántica, contraste textual/no textual, teclado, omisión bloques, título, propósito enlaces, encabezados/etiquetas, label in name, tamaño objetivos, idioma, nombre/función/valor; cobertura parcial. Inventario CSS estático: TG #176b78, CV #9c542f, texto #242b31, secundario #59636b, fondo #f7f7f4, superficie #e9ece9; ratios texto/fondo 13.356, texto/superficie 12.041, secundario 5.718/5.155, TG 5.736/5.172, CV 5.256/4.738, blanco/TG 6.157, blanco/hover #125762 8.186; 10/10 >4.5, no medición DOM. Foco 3px TG offset 3px, estilos reduced-motion existentes. Archivos previstos web/tests/a11y/home.axe.spec.ts y home.accessibility.spec.ts; preservar package, lock, config y E2E. Chromium/Firefox/WebKit × escritorio 1440×900, tableta 768×1024, móvil 390×844. A01 inicial 9; A02 Aprende abierto escritorio 3; A03 compacto abierto Aprende cerrado 6; A04 ambos abiertos 6; 24 casos/12 exclusiones, dos análisis completos por caso (24 normativos +24 buenas prácticas), verificar estado antes de analizar, guardar ambos antes de aserciones, deduplicar incidencias compartidas. A05 foco visible/no completamente oculto 9; A06 objetivos 24×24 CSS px o excepción acreditada 9; A07 texto 200% simulación más revisión real 9; A08 reflujo 320 CSS px desde tres proyectos móviles 3; A09 espaciado simultáneo line-height 1.5, párrafos 2em, letras .12em, palabras .16em 9; A10 reduced-motion buena práctica 9. Complementarios 48/6 exclusiones; total 90 descubiertos/72 aplicables/18 exclusiones. Geometría y CSS no sustituyen percepción/manual. Serial, 1 worker, 0 retries, headless, timeout inicial 30s, preview 127.0.0.1:4322 build previo, reuse false, capturas fallo y trazas retenidas en fallo. npm run test:a11y separado de test:e2e y Vitest; validate sin cambios. Descubrimiento --list --reporter=json: Vitest 8, E2E 369, a11y 90; total 467/410 aplicables/57 exclusiones. Aislamiento a11y pendiente empírico.

### PT0.5.6.7 — Cierre de persistencia documental

PT0.5.6.7 — Paso 3 CERRADO documentalmente (2026-12-07): aprobación expresa, seis maestros escritos y releídos íntegramente 6/6; pasos 1–3 cerrados, PT0.5.6.7 3/7 (42,9 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). Referencia de consolidación 5fa791e27e6e4e894a5960f5150ac5327875228d. Siguiente paso 4, pendiente autorización técnica y preflight/sincronización local. No implementación, ejecución, instalación, commit técnico, merge a main ni publicación; no conformidad WCAG ni aceptación visual.

### PT0.5.6.7 — Implementación auditada y consolidación 4.7.3 (2026-12-07)

PT0.5.6.7 — Paso 4: implementación autorizada y auditada (2026-12-07), 4.7.2 cerrado, 4.7.3 consolidación documental en curso; pendiente 4.7.4 verificación y cierre. Paso 4 6/7; 4.7 2/4; PT0.5.6.7 3/7 (42,9 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). Base local y remota comprobada antes de consolidar: 1a75c578ce798894cd099b0b872e40782d7f5e5e. Dos suites nuevas sin commit, validación estática PASS, descubrimiento 467/467, siete manifiestos 38/38 según salidas locales de dirección. Paso 5 requiere autorización expresa y preflight/sincronización preservando las dos altas. Sin ejecución de pruebas de accesibilidad, instalación, commit técnico, merge a main, publicación, conformidad WCAG ni aceptación visual.

Node v22.23.5, npm 10.9.9, Playwright 1.65.2, axe-core y @axe-core/playwright 4.14.1, Vitest 5.1.2. Catálogo instalado 105 reglas únicas: 70 candidatas normativas, 30 buenas prácticas, 5 otras, sin solapamiento; metadatos no equivalen a ejecución efectiva. web/tests/a11y/home.axe.spec.ts 154 líneas SHA256 b7400483a0456a0b739c1fdfc745c4286349d2ea767d2095f2b6573883b0712f; home.accessibility.spec.ts 619 líneas SHA256 3d2b9ad97a9b36f08ef3f2ebbda7a2c054c5556dbcc1732942fdcfa90a8a1db0 (original 490 líneas SHA256 90357a6f7925935ed6a85e3e0d8514f1f3f50b0349d3199d19327857d2d3e879). Ambas altas sin commit. Infraestructura package.json, package-lock.json, tsconfig.json, vitest.config.ts, playwright.config.ts idéntica a base; seis huellas E2E/tsconfig y dos a11y verificadas. Home preservada. Matriz idéntica antes/después: Vitest 8, E2E 369, a11y 90, total 467 únicos, cero ausentes/nuevos/duplicados/cruzados; 410 aplicables y 57 exclusiones previstos, no efectivos todavía. Puerto 4322 libre. validate sin cambios.

### PT0.5.6.7 — Acta de cierre del paso 4 (4.7.4)

PT0.5.6.7 — Paso 4 CERRADO (2026-12-07): implementación autorizada, validación estática y descubrimiento PASS, 4.7 cerrado 4/4; paso 4 7/7; PT0.5.6.7 4/7 (57,1 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). Consolidación 4.7.3 verificada 6/6; comparación directa GitHub 1a75c578ce798894cd099b0b872e40782d7f5e5e..f63c17c4eef7d5976624074441a765efc2dc6458: seis commits, seis maestros exclusivamente, 52 inserciones/4 eliminaciones. Dos altas a11y locales sin commit; 467 casos descubiertos, siete manifiestos/38 entradas según auditoría local comunicada. Siguiente paso 5, pendiente autorización expresa: sincronización segura de documentación preservando altas y huellas, preflight PF01–PF10, piloto A01 Chromium escritorio y evaluación antes de matriz completa. No ejecución de pruebas de accesibilidad todavía, instalación, commit/push técnico, merge a main, publicación, conformidad WCAG ni aceptación visual. La sincronización local del acta de cierre queda pendiente del preflight siguiente.

### PT0.5.6.7 — Evaluación del piloto y resolución técnica (2026-12-07)

PT0.5.6.7 — 5.1–5.4 completados localmente y evaluados PASS (2026-12-07); 5.4 e INC-T-PT0.5.6.7-001 CERRADOS documentalmente tras escritura y relectura exacta 6/6 (referencia a7cbf4493d63364f2147d695a1ec56da39999675). Paso 5: 4/7 (57,1 %); PT0.5.6.7 4/7 (57,1 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). Siguiente 5.5 matriz completa, pendiente autorización expresa y sincronización documental segura preservando tres cambios locales autorizados y 12 huellas. No aceptación WCAG, commit/push técnico, instalaciones, main ni publicación.

Piloto A01 chromium-desktop intento 2 PASS, arranque integrado 142,4 s, HTTP 200, caso 3,578 s, total 156 s, exit 0, cero retries, dos análisis axe 4.14.1. Timeout 120 s insuficiente, 300 s validado; causa subyacente no demostrada. E01–E08 PASS tras corregir aserción de unicidad y verificar independientemente E07 (6/6). 64 reglas normativas únicas/65 entradas (22 passes, 0 violations, 1 incomplete, 42 inapplicable), 27 buenas prácticas (14/0/0/13); 91/91 habilitadas, cero solapamiento o inesperadas; nueve ausentes deshabilitadas por defecto (seis normativas, tres buenas prácticas). aria-prohibited-attr aparece en dos categorías; conservar categorías y contar IDs únicos. HA01 .header__languages y HA02 span[lang="en"] INC-P, revisión normativa pendiente paso 6; no modificar Home antes de autorización. Evidencia local comunicada por dirección, no acceso directo a bytes. 14 manifiestos/95 entradas acumuladas, no auditoría conjunta final.

Base Git local 8bf877393a411c8a2e77109cca88c6b6c1cb93d4. web/playwright.config.ts única modificación versionada local: webServer.timeout 120_000 -> 300_000; SHA256 original 1ce0996ac6e456dace77d9d181000eaf9e8556f4f089b8f1b35a975eda6f351b, revisada 0b2bce41bd99e6f7dcd43739729b0bdf8ba1aa36f33fa77b09741158b52471cc. Timeout individual 30 s, un worker, cero retries, aislamiento preservados. Dos altas a11y sin seguimiento; staging vacío; Home y E2E intactos; puerto 4322 libre. 12/12 huellas vigentes en incidents/timeout-correction-Jf3Uv4x4/source-SHA256SUMS.

Cierre formal 5.4 e INC-T-PT0.5.6.7-001: seis maestros escritos y releídos exactamente 6/6, referencia a7cbf4493d63364f2147d695a1ec56da39999675. Siguiente 5.5 pendiente autorización expresa. HA01/HA02 INC-P y aceptación final pendientes.

### PT0.5.6.7 — Matriz completa y auditoría (2026-12-07)

EXEC-003 ejecutada. 5.5 y 5.6 cerrados localmente: 90/90 casos reconciliados, 72 aplicables, 18 exclusiones justificadas, 52 PASS, 20 FAIL, 48/48 análisis axe preservados (24 normativos y 24 buenas prácticas), cero violations, 24 incomplete normativos de aria-prohibited-attr (HA01/HA02), cero retries/flaky/errores globales. A05 9 FAIL, A07 9 FAIL, A08 2 FAIL (Firefox y WebKit móvil). I01 foco/obstrucción 6, I02 recorrido Firefox 3, I03 posible recorte 10, I04 decodificación imagen Firefox 1; causas pendientes, no equivalen a infracciones confirmadas. HA01/HA02 INC-P. A08 Firefox móvil sin JSON específico por fallo previo; 20/20 capturas, trazas y contextos. Auditoría local comunicada por dirección: 20 manifiestos/313 entradas (19/308 auditados conjuntamente y cinco nuevas verificadas), 12/12 huellas antes/después, puerto 4322 libre. Base local 95489d44021dad1d6b7212dd45bcc78705e8aed1, rama strategy/tgcv-web-master, configuración autorizada modificada y dos altas a11y sin seguimiento. 5.7 pendiente de verificación documental 6/6; paso 5 6/7 hasta entonces. Paso 6: diagnóstico, clasificación, revisión manual, autorización expresa de correcciones y regresión; aceptación técnica y accesibilidad pendientes. Sin autorización de cambios técnicos, instalaciones, commit/push técnico, main ni publicación. No conformidad WCAG declarada. Evidencias locales no accesibles directamente desde GitHub.

Un worker, timeout individual 30 s, webServer.timeout 300 s, cero retries. Duración informe 477432,681 ms. No modificar configuración, Home, E2E ni dependencias sin autorización.

### PT0.5.6.7 — Cierre formal del paso 5 (5.7)

Paso 5 CERRADO (2026-12-07), ejecución y preservación, no aceptación: seis maestros escritos y releídos exactamente 6/6; comparación GitHub 95489d44021dad1d6b7212dd45bcc78705e8aed1..d105b0b8322760ad57e8cc33473373301e849161, seis commits, exclusivamente seis maestros, 47 inserciones/0 eliminaciones. Paso 5 7/7; PT0.5.6.7 5/7 (71,4 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). Siguiente paso 6: diagnóstico y clasificación de I01–I04 y HA01–HA12, revisión manual, propuesta y autorización expresa antes de correcciones o nuevas ejecuciones, regresión y evaluación; sincronización documental segura pendiente. Aceptación técnica y accesibilidad pendientes. No commit/push técnico, main ni publicación.

### PT0.5.6.7 — 6.1 diagnóstico y plan de resolución aprobado (2026-12-07)

Dirección aprueba expresamente («Sí») el plan de resolución y su persistencia documental; no autoriza modificaciones técnicas ni nuevas ejecuciones. Base documental c13d7592db29e568a550fa481c37a0f8053e8a6d. Secuencia vigente: 6.1 diagnóstico inicial; 6.2 especificación y autorización del instrumento; 6.3 corrección del instrumento y reevaluación de Home original; 6.4 evaluación manual M01–M08 y clasificación normativa; 6.5 especificación, autorización y corrección de producto; 6.6 matriz completa, regresión E2E y validate; 6.7 dictamen, auditoría y cierre. Separar cambios del instrumento y producto para conservar capacidad diagnóstica. I01 estabilización del foco INC-P (6 casos); I02 recorrido Firefox INC-P (3); I03a heurística de recorte e I03b desbordamiento real bajo simulación CSS INC-P (10 casos originales compartidos, no sumar dos veces); I04 decodificación Firefox móvil INC-T (1 caso sin medición A08); HA01/HA02 INC-P, restantes HA03–HA12 pendientes. Inspección estática local: medición inmediata tras Tab con scroll suave; blur no garantiza reinicio secuencial; parada por repetición; heurística scrollHeight/clientHeight no prueba recorte; A08 sin cobertura textual completa; Promise.all de decode interrumpe medición. Candidatos de producto: contracción de identidad, selector idioma, posicionamiento Aprende, adaptación de titulares, ARIA sobre genéricos e idioma mixto. Causas raíz y clasificación normativa pendientes; revisar contenedores compartidos y recursos efectivos. Mantener inventario, criterios, comportamiento natural, evidencias originales, sin excepciones por navegador ni supresión de errores. Sin cambios Home, suites, configuración, dependencias, instalaciones, commit/push técnico, main ni publicación sin autorización correspondiente. Sincronización local segura pendiente. 6.1 cierre condicionado a relectura documental 6/6; siguiente 6.2. Aceptación técnica y accesibilidad pendientes.

Cierre formal 6.1 (2026-12-07): diagnóstico inicial y plan aprobado CERRADOS 3/3; seis maestros escritos y releídos exactamente 6/6; comparación c13d7592db29e568a550fa481c37a0f8053e8a6d..3592b6251ebfe04524a7273506dd33a29f75f473: seis commits, seis maestros exclusivamente, 24 inserciones/0 eliminaciones. Paso 6 1/7 (14,3 %); PT0.5.6.7 5/7 (71,4 %); PT0.5.6 6/8 (75 %); PT0.5 5/8 (62,5 %). Siguiente 6.2 especificación del instrumento y solicitud de autorización expresa; no implementación ni ejecución autorizadas. Causas raíz, aceptación y revisión manual pendientes.

### PT0.5.6.7 — 6.2 especificación integrada del instrumento (2026-12-07)

Estado: propuesta técnica pendiente de autorización expresa; 6.2.1–6.2.5 especificados, 6.2.6 persistencia y revisión. Base a66e1ea7f44bacdd8787d75bb81476607461b996. No autoriza cambios ni ejecuciones. Alcance exclusivo de implementación: tests/a11y/home.accessibility.spec.ts (confirmar ruta efectiva en preflight); preservar configuración, suite axe, E2E, Home, recursos, dependencias y lockfile. Orden I04→I01→I02→I03. No excepciones por navegador, supresión de hallazgos, cambios de producto, instalación, commit/push técnico, main ni publicación.

**6.2.1 I01 A05:** tras Tab real registrar geometría inicial; observar elemento activo, scrollX/Y, rectángulo y scroll de antecesores mediante requestAnimationFrame; estabilidad continua 100 ms respecto al inicio de ventana, tolerancia acumulada 0,5 CSS px, máximo 1500 ms. No scrollIntoView, foco forzado ni desactivar smooth scroll. Medir identidad, focus-visible, indicador y estilos, intersección, recorte por antecesores, obstrucción, exposición parcial/total y estabilidad. Hit testing y geometría son candidatos, no prueba perceptual ni normativa definitiva; 2.4.11 AA exige no ocultación completa por contenido del autor. Timeout FOCUS_STABILITY_TIMEOUT o cambio inesperado de foco: conservar evidencia, resultado no satisfactorio sin atribución normativa automática. A05-focus.json conserva campos previos y añade initialGeometry, settledGeometry, stabilityDurationMs, stabilitySamples, stabilityStatus, scrollDisplacement, visibilityAssessment.

**6.2.2 I02 A05:** tres estados originales por proyecto (27 contextos nuevos independientes en nueve casos), conservar opciones efectivas de cada proyecto. Cargar Home, preparar estado, verificar, inventariar antes del recorrido elementos visibles/habilitados/no inert y elegibilidad secuencial, registrar identidad estable, nombre, tipo, ubicación, orden DOM, tabIndex y foco inicial. No asumir blur reinicia ni excluir elementos omitidos por Firefox. Tab real, estabilizar, registrar secuencia, repeticiones, body/salida del documento cuando observable, inesperados, cambios de estado; no terminar por primera repetición. Límite 3N+6 pulsaciones, ciclo sin progreso comprobable o presupuesto agotado; cobertura visitados esperados únicos/N=100% requerida, además evaluar orden, inesperados y posibles trampas (cobertura sola no basta). Registrar initialFocus, expectedInventory, focusSequence, visitedExpected, missingExpected, unexpectedVisited, repeatedElements, stateTransitions, coveragePercent, terminationReason, elapsedMs. No alterar preferencias de teclado del navegador.

**6.2.3 I03a/b A07/A08:** categorías no excluyentes G01 adaptación, G02 desbordamiento horizontal, G03 exceso interno sin recorte demostrado, G04 candidato recorte efectivo, G05 pérdida de contenido/funcionalidad. A07 capturar baseline, duplicar tamaños originales de texto sin acumulación por herencia, verificar tamaño efectivo tolerancia 0,1 CSS px, estabilizar, medir, conservar controles/estados, comparar y adjuntar antes de aserciones. Simulación CSS no sustituye ampliación real manual M08; desbordamiento por sí solo no prueba 1.4.4. A08 320 CSS px, tres móviles × tres estados, seis exclusiones intactas; incorporar medición textual además de interactiva. Función compartida: clientWidth/scrollWidth, rectángulos exteriores/internos, Range.getClientRects(), antecesores de recorte/scroll, overflow/white-space/text-overflow, disponibilidad funcional; tolerancia geométrica 1 CSS px, conservar valores brutos y candidatos originales. No equiparar scrollHeight>clientHeight con recorte ni suprimir desbordamientos. Revisar impacto A06/A09. JSON: baselineGeometry, evaluatedGeometry, effectiveTextSizes, horizontalOverflow, internalOverflowCandidates, clippingCandidates, textOutsideViewport, clippingAncestors, functionalityCandidates, manualReviewRequired; capturas representativas. Mantener criterio de reflujo 1.4.10, sin excepciones nuevas.

**6.2.4 I04:** sustituir Promise.all de decode por evaluación individual concurrente acotada (allSettled o equivalente con deadline), máximo 3000 ms por imagen elegible, cero retries. Registrar src/currentSrc, complete, naturalWidth/Height, loading/decoding, geometry, decodeStatus/error original, elapsedMs, eventos load/error/requestfailed disponibles. IMG01 cargada/decodificada, IMG02 lazy no activada pendiente, IMG03 carga correcta con error decode, IMG04 fallo carga, IMG05 timeout, IMG06 cambio recurso, IMG07 indeterminado. complete no prueba éxito. Fase A preparación natural de recursos activos/visibles; fase B verificación específica de pendientes por navegación natural en contexto diagnóstico independiente si necesario; no alterar posición inicial de A05 ni estados A07/A08, no considerar pendientes verificadas. Adjuntar image-readiness.json por control/proyecto/estado antes de interrumpir, preservar parcial, decisión explícita de fiabilidad. Cinco imágenes estáticamente identificadas (WebP Why y cuatro SVG Concepts), recurso causante desconocido. Verificar alcance settle A05–A10 y si A01–A04 comparten lógica. No ocultar fallos.

**6.2.5 protocolo:** propuesta timeout específico A05 300 s en prueba, tres presupuestos internos de 85 s y reserva común 45 s; general 30 s, servidor 300 s, un worker, cero retries, serial. Presupuestos deben permitir adjuntar evidencia antes de timeout, incluidos carga y cierre; parámetros estimados, no medidos. 6.3.1 sincronización segura/preflight; 6.3.2 implementación; 6.3.3 estática/integridad/descubrimiento; 6.3.4 verificaciones controladas; 6.3.5 piloto; 6.3.6 matriz completa; 6.3.7 auditoría/comparación/clasificación. STOP ante discrepancias de integridad/cobertura/instrumento; evaluar cada gate antes de continuar. VC01 foco estable visible; VC02 scroll activo; VC03 foco totalmente obstruido; VC04 recorrido completo con repeticiones; VC05 recorrido incompleto/trampa; VC06 exceso sin recorte; VC07 recorte efectivo; VC08 desbordamiento horizontal; VC09 imagen decodificada; VC10 lazy pendiente; VC11 fallo carga/decode; VC12 agotamiento temporal. Escenarios sintéticos independientes, no páginas de producto ni casos oficiales; comprobar resultados esperados positivos y negativos, preservar evidencia. Piloto A05 Chromium desktop, A05 Firefox mobile, A07 WebKit mobile, A08 Firefox mobile; aceptar calidad/completitud del instrumento, no exigir PASS de producto. Después 90 casos/72 aplicables/18 exclusiones/9 proyectos/48 axe; reconciliar 90/90 por identidad, estado, aplicabilidad, evidencias y mecanismo. PASS→FAIL investigar regresión; FAIL→PASS no demuestra falso positivo; cambios SKIP discrepancia no autorizada. Separar dictámenes metodológico, técnico y accesibilidad.

**Criterios CE (no sustituyen CT/CA):** CE01 nueve proyectos A05; CE02 tres estados; CE03 estabilidad verificable; CE04 timeout explícito; CE05 evidencia original; CE06 ocultación parcial/total; CE07 comportamiento natural; CE08 recorrido completo; CE09 comparación; CE10 integridad Home. CE11 independencia 27 estados; CE12 inventario previo; CE13 punto inicial registrado; CE14 Tab real; CE15 no parada prematura; CE16 cobertura completa exigida; CE17 ciclos/trampas; CE18 orden; CE19 nueve casos; CE20 sin excepciones. CE21 nueve A07; CE22 tres A08; CE23 seis exclusiones; CE24 ampliación efectiva; CE25 320 CSS px; CE26 texto/interactivos; CE27 distinguir desbordamiento/recorte; CE28 conservar hallazgos reales; CE29 pérdidas funcionales trazables; CE30 Home y A09 preservados. CE31 inventario imágenes; CE32 recurso inequívoco; CE33 error original; CE34 lazy/fallo; CE35 tiempo acotado; CE36 sin supresión; CE37 carga natural; CE38 evidencia previa a interrupción; CE39 controles dependientes; CE40 integridad recursos/Home. CE41 evidencia original íntegra; CE42 alcance autorizado; CE43 VC01–12; CE44 estática PASS; CE45 descubrimiento 467/467; CE46 matriz 90/90; CE47 48 axe; CE48 comparación individual; CE49 sin regresiones metodológicas pendientes; CE50 trazabilidad y limitaciones. CE16 exige detectar cobertura incompleta, no falsear PASS si producto falla; CE32 puede quedar pendiente si recurso original no reproducible, declarar limitación, no inventar causa. Criterios 0/50 verificados empíricamente.

**Evidencias:** preservar 20 manifiestos/313 entradas, run-01 original ancla 5009aa2cfd7830fb469f5dc1f519285e562363c2043ab3cbe2a5c0a088837343; nueva evidencia en incidents/instrument-correction-*, preflight/reevaluation-*, discovery/revised-instrument-*, pilot/revised-instrument-*, run-02, final-audit; SHA256SUMS y anclaje GitHub por unidad. Preflight verificar divergencia y fast-forward documental exclusivamente, tres cambios locales autorizados y 12 huellas originales antes de intervención; después registrar nueva huella de suite modificada y preservar restantes. No sobrescribir evidencias. 6.4 manual M01–M08 y HA01–HA12 pendientes; no conformidad WCAG ni aceptación técnica final. Parámetros, escenarios sintéticos y timeout son propuestas sujetas a aprobación. Paso 6 1/7, PT0.5.6.7 5/7, PT0.5.6 6/8, PT0.5 5/8. 6.2 cierre pendiente autorización y verificación documental.

### PT0.5.6.7 — EXEC-004 autorización expresa (2026-12-07; antecedente histórico, no instrucción de continuación)

Dirección responde «Sí» a la solicitud formal EXEC-004 y aprueba íntegramente la especificación 6.2 consolidada en be723eb47bd79cc24b01fc4563bd65e211584603. Autoriza 6.3.1–6.3.7 condicionados a gates: sincronización documental segura y preflight, correcciones I01–I04 exclusivamente en suite complementaria (confirmar ruta efectiva), timeout específico A05 300 s en prueba (85 s por estado, reserva 45 s), general 30 s y servidor 300 s intactos, un worker, cero retries, serial; validación estática e inventario 467/467, VC01–VC12 independientes, piloto cuatro casos, matriz 90/72/18 y 48 axe tras gates satisfactorios, preservación y auditoría comparativa CE01–CE50. Preservar 20 manifiestos/313 entradas, tres cambios locales autorizados y 12 huellas originales antes de intervención; registrar nueva huella de suite y preservar restantes después. STOP ante discrepancias de integridad, cobertura o instrumento. No autoriza cambios Home/recursos, suite axe, E2E, configuración general, dependencias, instalaciones, commit/push técnico, main ni publicación. No aceptación WCAG ni cierre técnico. 6.2 cierre condicionado a verificación documental 6/6; siguiente 6.3.1, sincronización y preflight pendientes.

Cierre formal 6.2 (2026-12-07): CERRADO 6/6, especificación y autorización EXEC-004 persistidas y releídas exactamente en seis maestros. Comparación GitHub a66e1ea7f44bacdd8787d75bb81476607461b996..3a25f7a186af99c91e2354b1b92398da1635cc71: 12 commits, exclusivamente seis maestros, 132 inserciones/0 eliminaciones. CE01–CE50 especificados, verificación empírica pendiente. Paso 6 2/7 (28,6 %), PT0.5.6.7 5/7 (71,4 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). Siguiente 6.3.1 sincronización documental segura y preflight, sin implementación antes de PASS. No aceptación técnica final ni WCAG.

### PT0.5.6.7 — 6.3.1 preflight de implementación (2026-12-07)

Evidencia local aportada por dirección: 6.3.1.1 03:23:14 divergencia 0/42, seis maestros 251 inserciones/0 eliminaciones (comparación GitHub 95489d44021dad1d6b7212dd45bcc78705e8aed1..9ad7580e0496184117f8b752b752a8fe5d1eabaa); 6.3.1.2 03:24:19–37 fast-forward PASS F01–F10, 0/0, 12/12 huellas antes/después, tres cambios preservados; 6.3.1.3 03:25:33–55 PF01–PF12 PASS, 20 manifiestos/313 entradas verificados contra registro, 12/12 huellas dos veces, Node22.23.5 npm10.9.9 Playwright1.65.2 axe4.14.1 Vitest5.1.2, tres ejecutables disponibles (no lanzados), configuración intacta, puerto4322 libre. Suite original tests/a11y/home.accessibility.spec.ts SHA256 3d2b9ad97a9b36f08ef3f2ebbda7a2c054c5556dbcc1732942fdcfa90a8a1db0; copia sellada. Nueva unidad preflight/reevaluation-iXTMweDx, 5 entradas, SHA256SUMS 8e9bfd013e61dcb74d20d89995017b900cb6056ba465476e4b9f71fe03cad627; acumulado 21/318. Resultados locales evaluados desde salida aportada, no acceso directo al equipo. 6.3.1 ejecución PASS 3/3; cierre documental condicionado a relectura 6/6. Siguiente 6.3.2 I04→I01→I02→I03 conforme EXEC-004; antes de editar comprobar nueva divergencia exclusivamente documental y preservar huellas. No pruebas ni cambios técnicos realizados en preflight; CE empíricos pendientes.


### PT0.5.6.7 — 6.3.2.1 implementación I04 (2026-12-07)

Implementación local completada; aceptación empírica pendiente. Consolidación integral K01–K10 PASS según salida aportada por dirección: tipos semánticos PASS, seis controles preservados, código exterior a diagnosePendingImages intacto en última intervención, 11/11 huellas protegidas, puerto 4322 libre. Suite tests/a11y/home.accessibility.spec.ts SHA256 a6e659364aca2ede48acd857d3b850c2d50eb16c12159e7752eb736ebe848427. Fase B: observaciones únicas, plazo objetivo 18 s, errores de cierre y red bloqueantes, evidencia parcial antes de cierre. No garantiza cancelación interna ni reproduce todos los estados DOM; atribución de red conservadora, transición explícita en B, causa original Firefox no demostrada. Intento interrumpido previo no sellado, conservar. No pruebas empíricas nuevas ni commit técnico.

Unidades nuevas bajo incidents/ (5 entradas cada una; anclas SHA256SUMS):
- instrument-correction-I04-aquhNLBV: 35aa1c24c41c0b9a87dce0df9ecedf71ecf6f83abdabe172e9e2c221d1a5304c
- instrument-correction-I04-integration-BWtX0R0b: 0cc3774556c140f92487f7470aa7988025f95482b60404fe46639914d2ef2a84
- instrument-correction-I04-phaseB-ZoK2lro6: 353ecd53c5959f99f89fe1ec6c03197e684767db40b817477640dd88701ebd58
- instrument-correction-I04-consolidated-CX1pcHSO: 96310a3449511411e2cd113490cc646b616923c31e3e00e6efd7913d2ff31f23

Acumulado registrado 25 manifiestos/338 entradas (no reverificación integral nueva). 6.3.2.1 implementación 3/3; 6.3.2 1/5; 6.3 1/7; paso 6 2/7; PT0.5.6.7 5/7; PT0.5.6 6/8; PT0.5 5/8. Siguiente: agrupar I01–I03 e integración conforme EXEC-004 y DEC-PT0-EFFICIENCY-001; validaciones posteriores con gates automáticos. No cierre técnico ni conformidad WCAG. Base local reportada dcccb49f7f6eded3ad53c9e00e77cc6f198cb351; sincronización documental segura pendiente antes de siguiente ejecución local.

### DEC-PT0-CLOUD-001 — Entorno Codex Cloud provisional (2026-12-07)

Dirección confirma guardado del entorno provisional. Capturas y respuesta de onboarding acreditan repositorio jcarmonabastida-pixel/TGCV seleccionado, red pública general desactivada, dominios de gestores de paquetes habilitados, sin dominios adicionales, SSH desactivado, sin puertos HTTP; privacidad Solo yo observada anteriormente. Habilidad de inicio PT0 revisada; script de instalación aún sin configurar. Codex informa lectura de f895fb96157bc099631be00e564d44fd72e9baef, proyecto /workspace/TGCV/web, instancia Node 24.22.3/npm 11.19.1 frente a objetivo 22.23.5/10.9.9. Rama mostrada main; selección efectiva de rama autorizada pendiente. No instalaciones ni validaciones según informe. Suite a11y aún exclusivamente local. Guardado comunicado por dirección, no inspección independiente posterior. Separar script técnico, habilidad de inicio, AGENTS, maestros y Prompt Inicial; reconciliar procedimientos y verificar controles efectivos antes de aceptación. No iniciar Fase 1, commits técnicos, publicación ni ampliación EXEC-004.


## Anexo histórico — Prescripciones sustituidas por DEC-PT0-CLOUD-003

No normativo. Conservado para trazabilidad, no ejecutar.

**Validación independiente en Actions.** Configuración inicial persistida en `web/pt0-validation`, referencia `1af6d9bb395d9931e5315640b3a0b2ff119969db`. Runner objetivo Ubuntu 24.04, Node 22.23.5, npm 10.9.9, Astro 7.4.14, Playwright 1.65.2 y axe 4.14.1; instalación estricta desde lockfile y por motor, Chromium con sandbox solicitado y diagnóstico efectivo pendiente de acreditar, pruebas sintéticas y comparación de integridad. Son requisitos del candidato CI, no resultados empíricos ni restricciones nuevas para Codex. Véase Master Plan §7.7.8–10. Revisión estática y acreditación pendientes; no ejecutar sin autorización.

La configuración guardada por dirección en Codex Cloud se conserva en [setup.sh](cloud/setup.sh) (script provisional de diagnóstico sin instalación) y [startup-skill.md](cloud/startup-skill.md) (habilidad de inicio parametrizada por paquete). Mantener las copias Git sincronizadas con la configuración efectiva; su activación automática y orden no se han acreditado y no constituyen requisitos de aceptación conforme a DEC-PT0-CLOUD-002.



### Entorno auxiliar de realimentación (4B, diseño aprobado)
Codex Cloud principal; Ubuntu 24.04 para navegador acreditado y control determinista; macos-15-intel alojado por GitHub para agente Codex GitHub Action, condicionado a PoC de aislamiento y permisos. No emulación ni equipo local. No usar configuración Linux que relaje globalmente AppArmor. Fijar acciones por SHA y versiones, separar credenciales y jobs. Contrato normativo en Plan Maestro §7.7; sin instalación ni acreditación aún.
