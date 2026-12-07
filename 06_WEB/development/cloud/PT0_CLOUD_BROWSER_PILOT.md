# PT0 — Piloto de viabilidad de navegador Cloud

**Autorizado por dirección: 2026-12-07.**

| Campo | Especificación |
|---|---|
| Objetivo | Demostrar manejo efectivo del Chromium del sistema mediante Playwright y axe-core. |
| Alcance | Inicio explícito, instalación reproducible ya acreditada, prueba aislada local, diagnóstico e integridad. |
| Referencia | strategy/tgcv-web-master; SHA fijado tras consolidación y comunicado al ejecutar. |
| Fuentes | AGENTS activos, Technical Baseline, Work Packages, Progress, ficha de validación Cloud y playwright.config.ts. |
| Exclusiones | Cambios versionados, nuevos navegadores o paquetes de sistema, ampliación de permisos/red, deshabilitación expresa de controles de seguridad, suites TGCV completas, publicación, commits/push/PR y F1. |
| Dependencias | Entorno TGCV privado, Chromium del sistema, Playwright y axe-core del lockfile. |
| Entregable | Informe PASS/FAIL/BLOCKED por control, versiones, evidencias y diagnóstico. |
| Validación | B01–B06. |
| Aceptación | Revisión expresa de dirección; no acredita matriz completa ni conformidad WCAG. |
| Consolidación | Informe y seguimiento en GitHub tras revisión. |

## Controles

1. B01: inicio explícito conforme a DEC-PT0-CLOUD-002; comprobar SHA, rama, fuentes, integridad y procesos/puertos iniciales. Preparar dependencias con npm ci --engine-strict --strict-peer-deps --include=optional, PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1 y caché temporal si necesario. No repetir validate ni build.
2. B02: identificar ruta y versión reales de Chromium del sistema e intentar lanzamiento headless con Playwright mediante executablePath. Mantener controles de seguridad; no añadir --no-sandbox ni otros argumentos que los deshabiliten; comprobar la configuración efectiva de sandbox (Playwright puede deshabilitarlo por defecto, solicitar chromiumSandbox: true). Si no es viable bajo las restricciones, registrar bloqueo sin relajar seguridad.
3. B03: navegar a página HTML sintética autocontenida sin acceso externo, verificar DOM y JavaScript, obtener captura temporal. No usar la web TGCV ni abrir puertos públicos.
4. B04: ejecutar axe-core sobre la página sintética mediante @axe-core/playwright, comprobar resultado estructurado y detección de una infracción deliberada; no declarar conformidad WCAG.
5. B05: cerrar navegador y contexto en finally; contrastar procesos y puertos con inventario inicial, comprobar HEAD, índice y árbol versionado. Registrar entradas zombi separadamente; no intervenir PID 1 ni borrar archivos ajenos. No cerrar V06 histórico por este piloto, que no reproduce el build Pagefind.
6. B06: informe consolidado, resultados por control, versiones, evidencias, restricciones y recomendación. Si falla lanzamiento, marcar controles dependientes BLOCKED, conservar diagnóstico e integridad final.

Usar únicamente artefactos temporales en entorno aislado. No subir capturas ni logs. Mantener política de red y visibilidad existentes. La matriz objetivo de nueve proyectos permanece intacta; este piloto no sustituye pruebas E2E/a11y ni preview privada.

## Resultado recibido — 2026-12-07

[Informe persistido](PT0_CLOUD_BROWSER_PILOT_RESULT_2026-12-07.md): **2 PASS (B01, B06), 2 FAIL (B02, B05), 2 BLOCKED (B03, B04)**. Chromium 156 de sistema abortó con SIGABRT bajo `chromiumSandbox: true`; auxiliar SUID de sandbox propiedad `nobody:nogroup` y sesión con `NoNewPrivs: 1` y `Seccomp: 2`. No se evaluaron navegación, capturas ni axe-core. Git íntegro, pero dos nuevos zombis adoptados por PID 1; V06 histórico de Pagefind sigue abierto. Resultado aportado por dirección, sin inspección independiente de logs de Cloud. No repetir idéntico piloto ni relajar seguridad. Alternativas a estudiar bajo autorización futura: imagen/entorno gestionado con sandbox o ejecución reproducible de navegadores en GitHub Actions. Ninguna alternativa se ejecutó ni se autorizó por este registro. Aceptación formal del piloto y PT0 global pendientes.

## Cierre aprobado por dirección — 2026-12-07

Dirección acepta el diagnóstico no satisfactorio y cierra el piloto conservando 2 PASS, 2 FAIL y 2 BLOCKED. No repetir en idénticas condiciones ni relajar seguridad. Autoriza estudiar en lectura la viabilidad de GitHub Actions como vía prioritaria de pruebas de navegador y, complementariamente, un entorno gestionado compatible con Codex Cloud. No autoriza instalaciones, cambios técnicos, ejecuciones CI ni F1. B05 y V06 permanecen como incidencias registradas; PT0 abierto.
