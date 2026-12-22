# PT4.11 + PT2.7 · Guía integrada del Demostrador TGCV

**Estado:** ejecución autorizada por Dirección el 2026-12-22 («Autorizada»). Borrador, no aceptación final.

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
