# PT2.6-AUDIT-003 · Auditoría dinámica en navegador

Fecha: 2026-12-19. Estado: protocolo preparado, ejecución pendiente. Base: d828da84458d50fe493e7ea980727aba5fe25280. Antecedente: [AUDIT-001](PT2.6-AUDIT-001.md).

## Alcance y criterios
Ejecutar sobre build estático del SHA exacto, con Playwright Chromium y contextos limpios ES/EN. Visitar Home, Explora, Investiga, Aprende, Experimenta, Conecta, Fundamentos, MOI y guía de contribución. Registrar solicitudes externas, errores de red, cookies, localStorage, sessionStorage, IndexedDB, service workers y CacheStorage; registrar Set-Cookie en respuestas sin almacenar valores de cookies. Comprobar interacciones de tema, búsqueda, MOI y Playground (incluido cambio de idioma); comprobar contacto deshabilitado. Separar observaciones iniciales de interacciones. No realizar envíos ni visitar destinos externos deliberadamente. Revisar resultados antes de dictamen. La prueba local no acredita condiciones de alojamiento de producción.

## Ejecución
Usar checkout aislado del SHA aceptado, dependencias fijadas por lockfile, build y preview local. Desactivar telemetría de compilación con ASTRO_TELEMETRY_DISABLED=1. Una ejecución consolidada, sin repetir suites generales. Registrar SHA, versión de navegador, rutas, resultados y errores; conservar informe. No modificar rama integrada, main ni TRACK. Actualizar y verificar expediente canónico al recibir resultados.
