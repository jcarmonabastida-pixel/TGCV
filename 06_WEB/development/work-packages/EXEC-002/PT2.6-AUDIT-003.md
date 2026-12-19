# PT2.6-AUDIT-003 · Auditoría dinámica en navegador

Fecha: 2026-12-19. Estado: protocolo preparado, ejecución pendiente. Base: d828da84458d50fe493e7ea980727aba5fe25280. Antecedente: [AUDIT-001](PT2.6-AUDIT-001.md).

## Alcance y criterios
Ejecutar sobre build estático del SHA exacto, con Playwright Chromium y contextos limpios ES/EN. Visitar Home, Explora, Investiga, Aprende, Experimenta, Conecta, Fundamentos, MOI y guía de contribución. Registrar solicitudes externas, errores de red, cookies, localStorage, sessionStorage, IndexedDB, service workers y CacheStorage; registrar Set-Cookie en respuestas sin almacenar valores de cookies. Comprobar interacciones de tema, búsqueda, MOI y Playground (incluido cambio de idioma); comprobar contacto deshabilitado. Separar observaciones iniciales de interacciones. No realizar envíos ni visitar destinos externos deliberadamente. Revisar resultados antes de dictamen. La prueba local no acredita condiciones de alojamiento de producción.

## Ejecución
Usar checkout aislado del SHA aceptado, dependencias fijadas por lockfile, build y preview local. Desactivar telemetría de compilación con ASTRO_TELEMETRY_DISABLED=1. Una ejecución consolidada, sin repetir suites generales. Registrar SHA, versión de navegador, rutas, resultados y errores; conservar informe. No modificar rama integrada, main ni TRACK. Actualizar y verificar expediente canónico al recibir resultados.

## Ejecución y control de vigencia · 2026-12-19

Dirección comunica ejecución local sobre d828da84458d50fe493e7ea980727aba5fe25280: 18 rutas HTTP 200, 0 solicitudes externas, 0 páginas con cookies, 0 páginas con Set-Cookie, 0 errores del contador general. SHA256 comunicado del JSON: ea686837a84448fdde0d1ba759ca4f0645eae35b6c9be565c94c03cf68d1216d. Dos fallos iniciales curl durante arranque, posteriores respuestas correctas. Informe JSON íntegro pendiente de recepción; no se han verificado contadores internos ni huella directamente.
Comparación remota GitHub del SHA auditado con web/integration-current-001 y web/pt2-5-contribution-001: identical, ahead=0, behind=0, files=0. web/moi-prototype-001: behind=23; web/pt2-4-f2-f3-integrated: behind=72. Se acredita vigencia de rama integrada, no incorporación exhaustiva de cada correctivo histórico. Pendiente revisar JSON y completar interacciones específicas. No repetir auditoría general sin cambio de base o incidencia justificada.

## Ampliación de alcance por Dirección · 2026-12-19

La rama web/integration-current-001 debe contener todo el desarrollo web aceptado hasta la fecha. La igualdad de SHA no sustituye la comprobación de integridad acumulativa: contrastar TRACK, expedientes de aceptación, ramas y correctivos F1/F2/F3/MOI/Playground; distinguir integración por merge, cherry-pick o equivalencia funcional. Resolver discrepancias antes del dictamen definitivo. Incorporar asimismo la especificación de diseño aprobada del Demostrador Integrado TGCV (F4), aunque no esté implementado, como fuente de requisitos de licenciamiento. Separar licencias efectivas, decisiones prospectivas y dependencias futuras; revisar arquitectura, código propio, modelos, datos, resultados, recursos de terceros, atribución, distribución y servicios según especificación real. No atribuir licencias ni tratamientos no aprobados. Recuperar expedientes canónicos F4 y elaborar matriz trazable antes de redactar corpus legal. Mantener contacto inactivo. Sin cambios de implementación, TRACK ni main.
