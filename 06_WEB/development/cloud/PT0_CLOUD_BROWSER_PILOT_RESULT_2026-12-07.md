# TGCV Web · PT0 · Resultado del piloto Chromium de Codex Cloud

**Fecha:** 2026-12-07  
**Origen:** informe de Codex Cloud aportado por dirección; sus registros de ejecución no se inspeccionaron independientemente desde esta conversación.  
**Repositorio:** `jcarmonabastida-pixel/TGCV`  
**Rama y referencia ejecutada:** `strategy/tgcv-web-master`, `bc28ef499382399c8bf312c00b66c41385263471`.  
**Resultado comunicado:** **2 PASS, 2 FAIL, 2 BLOCKED**. Pendiente aceptación expresa de dirección. PT0 abierto, F1 sin iniciar.

## Controles B01–B06

| Control | Resultado | Evidencia aportada |
|---|---|---|
| B01 — Inicio y dependencias | **PASS** | Checkout inicial limpio `work` (`eb17f40493f16f597774ae9dfbb0bdbc0b5a61e5`); clon temporal de la rama autorizada, SHA remoto e integridad verificados y fuentes normativas leídas. Cuatro escuchas preexistentes y cero zombis al inicio; red restringida y sin portales. `npm ci --engine-strict --strict-peer-deps --include=optional` terminó 0, 560 paquetes; caché temporal, `PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1`, `--no-audit`. El uso de un clon temporal se declara como diferencia operativa que no modificó el checkout original; no supone autorización general de nuevos clones. |
| B02 — Chromium del sistema | **FAIL** | Playwright 1.65.2 intentó iniciar `/usr/bin/chromium` 156.0.8078.79 en headless con `chromiumSandbox: true`, sin opciones de desactivación de sandbox. Proceso principal PID 1120 abortó con SIGABRT antes de abrir sesión. |
| B03 — DOM, JS y captura | **BLOCKED** | No pudo abrirse sesión de navegador; sin navegación, DOM, JavaScript o PNG. |
| B04 — axe-core | **BLOCKED** | No pudo iniciarse AxeBuilder ni comprobar detección de infracción deliberada; no existe evidencia de ejecución efectiva de accesibilidad. |
| B05 — Limpieza e integridad | **FAIL** | Perfil temporal limpiado, sin procesos activos atribuibles al piloto ni nuevas escuchas. Dos entradas zombis nuevas adoptadas por PID 1: `chrome_crashpad` 1135 y `chromium` 1138. Git HEAD, índice, árbol y huellas de manifiesto, lockfile y playwright.config.ts intactos; checkout original limpio. |
| B06 — Informe | **PASS** | Diagnóstico, límites y recomendaciones proporcionados por Codex. |

## Causa observada y límites de inferencia

El diagnóstico de Chromium informó `The SUID sandbox helper binary was found, but is not configured correctly`. El ejecutable `/usr/lib/chromium/chrome-sandbox` mostraba modo `4755`, propietario `nobody:nogroup` (65534:65534), cuando Chromium requiere propiedad root para ese mecanismo. La sesión tenía `NoNewPrivs: 1` y `Seccomp: 2`. La evidencia indica incompatibilidad del arranque seguro en esta imagen; **no acredita** que cambiar propietario sea solución suficiente. No alterar permisos privilegiados ni ejecutar Chromium sin sandbox.

El piloto no acredita ni refuta la capacidad de generar capturas o realizar análisis axe-core si existe un navegador compatible. Tampoco acredita los nueve proyectos Playwright, E2E, WCAG ni preview. V06 histórico de Pagefind sigue abierto; B05 es incidencia distinta de procesos zombis nuevos.

## Restricciones y tratamiento recomendado

Sin instalación de navegadores o paquetes de sistema, sin ampliación de permisos, sin intervención sobre PID 1, sin desactivar sandbox, sin validate/build/suites TGCV, sin cambios versionados, commits, pushes, PR, publicaciones ni F1.

**Recomendación:** no repetir el piloto en la misma imagen sin una modificación de condiciones gestionada y aprobada. Estudiar dos vías separadas: (1) entorno o imagen de navegador gestionada y compatible con sandbox, bajo administración autorizada; (2) ejecución de pruebas con navegadores en GitHub Actions en un entorno reproducible y aprobado, con evidencias, manteniendo Codex para desarrollo y análisis de resultados. La segunda no demuestra ejecución de navegadores dentro de Codex Cloud. Solicitar autorización expresa para cualquier instalación, ejecución de CI o configuración nueva.

**Estado:** resultado original conservado; aceptación del piloto aún no formalizada por dirección. PT0 y V06 histórico permanecen abiertos.

[Procedimiento autorizado](PT0_CLOUD_BROWSER_PILOT.md).
