# TGCV Web · PT0 · Resultado de instalación y validación técnica en Codex Cloud

**Fecha:** 2026-12-07  
**Fuente:** informe de Codex Cloud aportado por dirección; sus registros temporales no han sido inspeccionados independientemente desde esta conversación.  
**Referencia ejecutada:** `jcarmonabastida-pixel/TGCV` · `strategy/tgcv-web-master` · `db5d033d0981ab1ec727472ceeaadd999668af09`.  
**Resultado declarado:** **6 PASS · 1 FAIL · 0 BLOCKED**. La aceptación del paquete permanece pendiente de decisión expresa de dirección; PT0 global no cerrado.

## Controles y evidencias comunicadas

| Control | Resultado | Evidencia |
|---|---|---|
| V01 — Inicio explícito | PASS | Checkout inicial limpio `work` (`eb17f404…`); comparación `git ls-remote`/`git fetch`, selección segura con `git switch --no-track -c`, rama y SHA correctos, sin upstream pero con contraste remoto; AGENTS y documentos normativos consultados. Debian 13 x64, Node 24.22.3, npm 11.19.1, Git 2.56.1; 15 directas coherentes en lockfile v3. Única incompatibilidad de engine: dependencia opcional Windows ia32 fuera del entorno. |
| V02 — Instalación reproducible | PASS | `npm ci --engine-strict --strict-peer-deps --include=optional` → exit 0; 560 paquetes instalados (11 s). Caché temporal en `/tmp`, `PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1`. Auditoría npm deshabilitada: **no** se dispone de resultado de vulnerabilidades. |
| V03 — Validación integrada | PASS con incidencia resuelta | Primera ejecución `npm run validate` exit 1 por intento de crear `/home/agent/.config/astro`. Segunda ejecución con `ASTRO_TELEMETRY_DISABLED=1` temporal exit 0: Astro Check 25 archivos / 0 diagnósticos; ESLint PASS; Prettier PASS; Vitest 8/8; build estático genera `index.html`, `404.html` e índice Pagefind. Avisos `docs`, `i18n` y `site` pendiente. No cambios de configuración versionados. |
| V04 — Diagnóstico de navegadores | PASS como inventario, no ejecución | Binarios de Playwright ausentes: Chromium 1255, Firefox 1572, WebKit 2388. Chromium de sistema 156.0.8078.79 ejecutable, `ldd` exit 0. No Firefox/WebKit del sistema. `playwright install --dry-run` exit 0, `playwright install-deps --dry-run` exit 1 y APT 100 en cada motor, dependencias sin candidato/no localizadas. `dpkg-query`: ausencias de xvfb, libdbus-glib-1-2, libgtk-4-1. |
| V05 — Herramientas y suites | PASS como inventario | Playwright 1.65.2, axe-core/@axe-core/playwright 4.14.1 disponibles; `npm ls` e importaciones exit 0; cinco especificaciones E2E versionadas. Suite `web/tests/a11y` ausente en SHA de partida: traslado seguro pendiente. |
| V06 — Integridad y procesos | **FAIL** | HEAD y remoto SHA autorizado, diferencias Git/index 0, `git diff --check` 0, SHA-256 de manifiesto/lockfile intactas, estado limpio. Artefactos ignorados `web/.astro/`, `web/dist/`, `web/node_modules/`. Sin nuevos puertos ni procesos activos del paquete; **`pagefind_extend` PID 1503 estado Z, adoptado por PID 1**, residual zombi terminado. Se conserva FAIL al no satisfacerse el criterio literal de V06. |
| V07 — Informe consolidado | PASS | Informe entregado por Codex; registros temporales declarados en `/tmp/tgcv-pt0.wEPnSfWy/` de esa tarea Cloud, no persistidos en GitHub. |

## Valor acreditado, límites y siguiente decisión

- **Evidencia empírica favorable:** instalación estricta con lockfile; Astro Check, ESLint, Prettier, 8 pruebas Vitest y compilación estática, en Node 24/npm 11 dentro de Codex Cloud.
- **Incidencias separadas:** fallo inicial de permisos de telemetría de Astro, resuelto mediante variable de entorno temporal; fallo V06 por entrada zombi adoptada por PID 1, sin actividad ni puerto, que sigue clasificado FAIL; auditoría de vulnerabilidades npm no ejecutada.
- **No acreditado aún:** ejecución de motores Playwright, E2E, accesibilidad automatizada, compatibilidad de dependencias del sistema y preview privada.
- **Restricciones observadas:** red restringida, sin portales, sin ampliación de permisos, sin navegadores ni paquetes de sistema nuevos, sin cambios de código o lockfile, commits, pushes, PR, publicaciones ni F1.
- **Dictamen propuesto (no aceptación automática):** instalación y validación integrada técnicamente satisfactorias; **paquete global no PASS por V06 FAIL**. Resolver el criterio y riesgo de la entrada zombi sin ampliar alcance ni operar sobre el PID 1 en Cloud. Dirección debe decidir la aceptación parcial y el tratamiento del control V06. PT0 sigue abierto.

**Fuente normativa del paquete:** [PT0_CLOUD_TECHNICAL_VALIDATION.md](PT0_CLOUD_TECHNICAL_VALIDATION.md).
