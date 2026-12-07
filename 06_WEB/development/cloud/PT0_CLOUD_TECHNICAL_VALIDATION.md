# PT0 — Instalación reproducible y validación técnica Cloud

**Autorizado por dirección: 2026-12-07.** Inicio explícito conforme a DEC-PT0-CLOUD-002.

| Campo | Especificación |
|---|---|
| Objetivo | Acreditar instalación reproducible y validación integrada en Cloud; diagnosticar disponibilidad de navegadores y suites. |
| Alcance | Inicio seguro, npm ci, npm run validate, diagnóstico de herramientas y suites, integridad final e informe. |
| Referencia | strategy/tgcv-web-master; SHA remoto fijado tras consolidar esta ficha y comunicado en el mensaje de ejecución. |
| Fuentes | AGENTS activos, Technical Baseline, Work Packages, Development Progress, manifiesto y lockfile del SHA autorizado. |
| Exclusiones | Cambios de código, manifiesto o lockfile, actualización de versiones, instalación de navegadores o bibliotecas de sistema, ejecución E2E/a11y, ampliación de permisos/red, commits, pushes, PR, publicación, F1. |
| Dependencias | Entorno TGCV privado, acceso autorizado a paquetes, inicio explícito aceptado. |
| Entregable | Informe único con comandos, códigos de salida, versiones, resultados, incidencias y estado final. |
| Validación | Controles V01–V07. |
| Aceptación | Revisión y aceptación expresa de dirección; no cierre global PT0. |
| Consolidación | Persistencia posterior de evidencias y seguimiento en GitHub. |

## Controles

1. V01: verificar repositorio, rama, SHA, árbol limpio, fuentes y requisitos efectivos. Usar checkout existente de tarea nueva; selección segura conforme a procedimiento aceptado.
2. V02: desde /workspace/TGCV/web ejecutar `npm ci --engine-strict --strict-peer-deps --include=optional`. Registrar salida, código y versiones; no cambiar lockfile ni ampliar permisos. Si falla, diagnosticar sin modificar configuración ni dependencias y detener actuaciones dependientes.
3. V03: ejecutar `npm run validate` si V02 PASS. Registrar resultados de Astro Check, ESLint, Prettier, Vitest y build; no corregir código en este paquete.
4. V04: diagnosticar disponibilidad de Chromium, Firefox y WebKit, ejecutables y bibliotecas de sistema mediante comprobaciones no instaladoras; no descargar navegadores ni ejecutar suites E2E.
5. V05: comprobar disponibilidad de Playwright y axe-core y existencia de suites E2E/a11y; distinguir ausencia de suite local pendiente de traslado de fallo del entorno. No ejecutar pruebas E2E/a11y.
6. V06: verificar HEAD, índice y árbol versionado sin cambios, registrar artefactos generados/ignorados y comprobar que no quedan procesos iniciados por la tarea. No borrar archivos ajenos ni usar reset/clean.
7. V07: informe consolidado PASS/FAIL/BLOCKED por control, evidencias y límites; distinguir diagnóstico de disponibilidad de acreditación empírica de navegadores/accesibilidad.

Mantener visibilidad privada, política de red y permisos existentes. No iniciar servidores públicos. Ante bloqueo de seguridad o integridad, detenerse. Los artefactos normales de npm ci y build en el entorno aislado están autorizados; no publicar ni subir evidencias. No declarar PT0 cerrado.

## Resultado recibido — 2026-12-07

[Informe de validación Cloud](PT0_CLOUD_TECHNICAL_VALIDATION_RESULT_2026-12-07.md): **6 PASS, 1 FAIL (V06), 0 BLOCKED**, según informe de Codex aportado por dirección. V02 instalación estricta PASS (560 paquetes); V03 validación integrada PASS tras activar temporalmente ASTRO_TELEMETRY_DISABLED=1, 25 archivos sin diagnóstico, Vitest 8/8 y build. V04 y V05 PASS como inventarios, no ejecución E2E/a11y; faltan navegadores Playwright y suite a11y. V06 conserva **FAIL** por entrada zombi pagefind_extend PID 1503 adoptada por PID 1; índice, árbol, SHA y puertos correctos. La auditoría npm de vulnerabilidades estuvo deshabilitada. Informe persistido sin logs de /tmp y sin examen independiente de la sesión. La aceptación global del paquete permanece pendiente; PT0 abierto, F1 sin iniciar.

## Aceptación parcial de dirección — 2026-12-07

Dirección acepta expresamente la instalación reproducible V02 y la validación integrada V03, junto con los controles favorables en su alcance declarado. Se conserva el resultado original 6 PASS, 1 FAIL, 0 BLOCKED. V06 permanece abierto como incidencia de higiene del entorno por entrada zombi Pagefind, sin intervención sobre PID 1; verificar su tratamiento en una ejecución aislada posterior. V04/V05 acreditan inventario, no ejecución de navegadores ni E2E/a11y. Siguiente: preparar pruebas funcionales y accesibilidad Cloud y traslado seguro de suites locales, con autorización específica separada. No cierre global PT0, nuevas instalaciones, ejecución E2E/a11y, F1 ni publicación autorizadas por esta aceptación.
