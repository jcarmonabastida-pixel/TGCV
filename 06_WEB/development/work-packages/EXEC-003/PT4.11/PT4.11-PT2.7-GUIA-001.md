# PT4.11 + PT2.7 · Guía integrada del Demostrador TGCV

**Estado:** PT4.11 y PT2.7 aceptados por Dirección e integrados el 2026-12-22.

Base integrada y aceptada R6: `3f0bf2b6e4d4dbb86af590b2f61066065fd77522`; [acta R6](https://github.com/jcarmonabastida-pixel/TGCV/blob/4862c8a4ff8303aae22cd3d2b03fff8cf74a53fd/06_WEB/development/work-packages/EXEC-003/PT4.8/R2-FID-008-ACTA-ACEPTACION-R6.md).

Una sola guía bilingüe en Starlight satisface las dimensiones funcional y editorial de ambos WP, sin duplicación ni ampliación de WBS. PT2.7 cierre tras aceptación PT4.11. Tres recorridos: Diamond (posibilidades), CLINIC-001 (valor contextual ficticio), caso propio. Primeros pasos, seis instrumentos, expediente, recuperación, interpretación y límites. No obligar a pasar por la guía para experimentar. Mantener separación entre rutas intermedias, candidatas y trazas, entre hipótesis, decisión, propuesta, ejecución, resultado y valoración. CLINIC-001 no formalizado computacionalmente; no causalidad ni evidencia empírica.

Candidato `web/pt4-guide-001`; borrador de texto y navegación `20e4af6043317b8ffcb4d3203cdfc62855735655`:
- ES `web/src/content/docs/library/guides/demonstrator.md`
- EN `web/src/content/docs/en/library/guides/demonstrator.md`
- Starlight Guías/Guides y CTA en la entrada de Experimenta; retorno a Experimenta, fundamentos y Explora.
- Guion de captura `qa/pt4-guide-001/capture.mjs`: 7 estados por idioma, a 1440×900, del árbol web R6 aceptado. No se repiten recorridos de QA para obtenerlas. Pendiente generar y revisar capturas, incorporar imágenes con texto alternativo y verificar los nombres exactos en ambas lenguas.
- Validación final focalizada: build integrado incluyendo libro en PREVIEW_ONLY, rutas ES/EN, paridad de contenido, presencia/carga de capturas, enlaces CTA y retorno, navegación/teclado/accesibilidad de páginas nuevas. Mantener contrato de Chromium y correctivo Q28 Firefox; no ejecutar acumulativa del demostrador.
- Aceptación editorial humana de la guía y técnica de integración; integración en `web/integration-current-001` solo tras aceptación expresa. Actualizar TRACK al cierre, sin publicar en main.

Aplicar DEC-WEB-GOV-004: acciones autónomas, seguimiento de runs por Dirección, sin ciclos de prueba innecesarios.

## Revisión de Dirección · 2026-12-22

- Run [51061873011](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/51061873011) PASS en los cuatro perfiles de guía ES/EN escritorio/móvil, SHA `8da21780a6d4a31931d85bacc1663a2b763e679a`, incluyendo axe del contenido y tablas accesibles por teclado.
- Dirección considera favorable la guía («La guía está bien») y solicita un CTA coherente con los demás de la web: verde TG y flecha editorial, arriba a la derecha de la entrada del demostrador cuando el ancho lo permite; reflujo bajo el encabezado en pantallas estrechas.
- Correctivo visual aislado en `62d012fa395fb9797c491306de280cfc7aa6ec0d`: solo IntegratedDemonstrator.astro; sin cambios de texto, destino, guía, motor ni expediente. Pendiente comprobar visualmente el CTA y autorización de integración. No repetir acumulativa de R6.
- Dirección confirma la guía («La guía ya está») y observa cortes tipográficos en la lista «Etapas de cálculo». Ajuste CSS localizado en `cc7a619746626fa142627fc7774f57032315dd12`: tamaños y rellenos de lista auxiliar, reflujo y separación silábica según idioma; títulos, numeración, destinos y motor intactos. Pendiente cotejo visual ES/EN escritorio/tableta/móvil y aprobación de integración. El PASS automatizado de la guía corresponde al SHA anterior al correctivo visual.

## Acta de aceptación e integración · 2026-12-22

Dirección confirma expresamente el correctivo tipográfico, acepta PT4.11 y PT2.7 y autoriza la integración definitiva en `web/integration-current-001`, sin más ciclos de pruebas.

- Guía bilingüe, 14 capturas auténticas R6, navegación Starlight, entrada y retorno: conformes.
- Evidencia automatizada: [run 51061873011](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/51061873011), SHA `8da21780a6d4a31931d85bacc1663a2b763e679a`, PASS 4 perfiles ES/EN escritorio y móvil. Los correctivos visuales posteriores (CTA y tipografía) se aceptan mediante revisión humana, no se atribuye el PASS automatizado al SHA posterior.
- Candidato final: `cc7a619746626fa142627fc7774f57032315dd12`. Integración por fast-forward desde `3f0bf2b6e4d4dbb86af590b2f61066065fd77522` (11 commits por delante, 0 por detrás); verificación remota posterior: rama consolidada idéntica al candidato exacto.
- `main` permanece en `d717c36831c7a203ec7cdc15c79bc23351f36e63`. No publicación.
- Reserva no bloqueante: representación matemática de las transformaciones accesibles (p. ej. notación tau con subíndice a partir de correspondencia formal verificada), preservando ID técnico, trazabilidad y distinción entre transformación y transición. No se abre otro correctivo en esta fase.
- Actualizar TRACK con ambos cierres mediante su procedimiento canónico. No implica cierre automático de toda F4.
