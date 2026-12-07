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
