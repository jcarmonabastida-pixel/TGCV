# DEC-WEB-CTA-EXPERIMENTA-001 · Correctivo de invitaciones a Experimenta

**Fecha:** 2026-12-18. **Mandato:** [DEC-WEB-CONTINUITY-001](DEC-WEB-CONTINUITY-001.md), Dirección confirma «Conforme con una puntualización, cambiaría el nombre de los CTA "Ver experiencias" de Investiga y Aprende».

**Candidato:** [c0b181a2ff35ce1d785309dfb0c4b03153a8c52e](https://github.com/jcarmonabastida-pixel/TGCV/commit/c0b181a2ff35ce1d785309dfb0c4b03153a8c52e), rama `web/cta-experimenta-cor-001`. Padre exacto: `38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5`, última integración validada. La rama `web/integration-current-001` se conserva intacta hasta validación y aceptación del correctivo.

## Decisión editorial y funcional

Se utiliza la misma invitación directa «Conoce el demostrador» / «Get to know the demonstrator» para los CTA de Home, Investiga y Aprende, con flecha editorial cuando corresponda. Se informa del demostrador sin prometer una ejecución funcional antes de PT4.10. Explora conserva sus dos etiquetas contextuales.


Home conserva el CTA secundario del Hero y la tarjeta Experimenta dentro de Descubre TGCV, ambos con enlace localizado a `/experimenta/` o `/en/experiment/`. Etiqueta de ambos: «Conoce el demostrador» / «Get to know the demonstrator». Copy de tarjeta ES: «Descubre cómo explorar transformaciones y evaluar alternativas con el Demostrador Integrado TGCV.» EN: «Discover how to explore transformations and assess alternatives with the TGCV Integrated Demonstrator.» Se elimina la alusión a laboratorios y aplicaciones (estas últimas se ordenan a través del MOI). No se altera el Playground de Home.


Explora: la invitación final «Experimenta →» / «Experiment →» enlaza a `/experimenta/` o `/en/experiment/`. La llamada bajo el diagrama A/B «Experimenta cómo cambian las posibilidades de transformación →» / «Experiment with how transformation possibilities change →» activa el Playground existente de Home, `/#playground` o `/en/#playground`; no se confunde con Experimenta ni se duplica contenido.


En la tarjeta final Experimenta / Experiment se sustituye «Ver experiencias →» / «View experiences →» por «Conoce el demostrador →» / «Get to know the demonstrator →» y se activa el enlace localizado a `/experimenta/` o `/en/experiment/`, conservando el texto descriptivo, composición y estilo. Conecta permanece pendiente.

## Control previo

- Comparación remota: 13 archivos de web, 6 de producto y 7 suites E2E; un commit directo sobre base validada, sin cambios en MOI, Starlight, Libro, Playground, Experimenta ni workflow.
- Inspección estática de las suites E2E, a11y y utilidades del candidato; reconciliación de textos, recuentos de enlaces y localizadores de CTA repetidos de Home, comprobaciones de destinos y navegación con teclado; no se suprimen pruebas.
- Comprobación sintáctica local de TypeScript y frontmatter Astro: PASS. No equivale a compilación Astro, E2E ni accesibilidad.
- QA integral hospedada `tgcv-web-browser-validation.yml`, `mode=full`, sobre rama y SHA exactos, pendiente de ejecución. Revisar Chromium, Firefox, WebKit y accesibilidad; comprobar visualmente títulos y destinos ES/EN y verificar ausencia de regresiones antes de aceptar e incorporar a la referencia acumulativa.
- Sin cambio de estados TRACK, aceptación de WP adicionales, promoción del Libro ni publicación.
