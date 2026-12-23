# PT5.1-R404-001 · Mantenimiento posterior al cierre · Selector de idioma en 404

Fecha: 2026-12-23. Dirección solicita resolver ahora la reserva posterior al cierre PT5.1. No se reabre PT5.1 ni el plan TRACK.

La auditoría local del corte aceptado detectó un único enlace sin destino: `/404.html` → `/en/404/`. El header Starlight calculaba pares de ruta por slug, incluso para la página de error. Se adopta una excepción exacta para slug raíz 404 (con/sin extensión .html y con/sin prefijo EN), reutilizando `homeRoutes`: Español → `/`, English → `/en/`. Para las páginas ordinarias no se altera la fórmula previa de correspondencia ES/EN. No se duplica la página de error, no se cambian navegación, contenido, corpus legal, contacto o motor.

- Base integrada: `766f526c17975f13880a4469a75f6b53644145c8`.
- Candidato [1781182c20b6317c3292edf1785756fc92e873e5](https://github.com/jcarmonabastida-pixel/TGCV/commit/1781182c20b6317c3292edf1785756fc92e873e5) en `web/post-pt51-404-001`, diff de un archivo `web/src/components/layout/StarlightHeader.astro`.
- Evaluación aislada de las expresiones exactas extraídas del código: 6/6 formas raíz 404 devuelven Home ES/EN; 10/10 rutas ordinarias (incluidas guías, Libro, investigación, legal y slugs 404 no raíz) idénticas a la fórmula previa. No equivale a comprobar el HTML compilado.
- Validación final focalizada: una compilación del candidato exacto con legal excluido y sin generar el Libro; comprobar `dist/404.html`, selector de idiomas, destino Home existente, no referencia `/en/404/`, y navegación bilingüe ordinaria en ambas guías. No lanzar matrices E2E/QA.
- Pendiente evidencia del HTML compilado y promoción fast-forward a integración. Main, producción y TRACK sin cambios.


**Resolución PT5.1-R404-001 (2026-12-23):** Dirección confirma expresamente el PASS del guion focalizado sobre HTML compilado del candidato `1781182c20b6317c3292edf1785756fc92e873e5`: ausencia del enlace inválido /en/404/, selector English desde 404 hacia /en/ existente y navegación ordinaria de la guía ES/EN conservada. Evidencia por confirmación humana del resultado informado, no ejecución independiente del build por este asistente. Integración fast-forward no forzada en `web/integration-current-001` desde `766f526c17975f13880a4469a75f6b53644145c8`: un commit, un archivo, 0 divergencias; identidad remota verificada 0/0. `main` permanece en `d717c36831c7a203ec7cdc15c79bc23351f36e63` (0/0). **Reserva 404 resuelta y mantenimiento cerrado.** Se conserva el corte histórico de PT5.1 y TRACK (46/46 WP cerrados; la reserva allí citada corresponde al momento de aceptación, queda resuelta por este expediente). No se reabre F5, no se repite matriz acumulativa, no se alteran otras reservas, Libro, contacto, legal ni autorización de publicación.
