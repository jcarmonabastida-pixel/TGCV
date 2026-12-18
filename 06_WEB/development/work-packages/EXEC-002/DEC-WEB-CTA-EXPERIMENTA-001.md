# DEC-WEB-CTA-EXPERIMENTA-001 · Correctivo de invitaciones a Experimenta · Revisión definitiva

**Fecha:** 2026-12-18. **Mandato:** [DEC-WEB-CONTINUITY-001](DEC-WEB-CONTINUITY-001.md). Dirección rechaza una llamada provisional que solo invite a conocer la herramienta, solicita experimentar con ella y exige coherencia verbal de ambos CTA del Hero. Aprueba la propuesta en imperativo y la preparación del candidato y documentación canónica.

**Candidato vigente:** [83e44905f52563cae8ac7c6f92c8417a3479df55](https://github.com/jcarmonabastida-pixel/TGCV/commit/83e44905f52563cae8ac7c6f92c8417a3479df55), rama `web/cta-experimenta-cor-001`. Sustituye el [candidato anterior c0b181a2ff35ce1d785309dfb0c4b03153a8c52e](https://github.com/jcarmonabastida-pixel/TGCV/commit/c0b181a2ff35ce1d785309dfb0c4b03153a8c52e) exclusivamente para actualizar etiquetas y copy de acuerdo con esta decisión. Base acumulativa aceptada: `38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5`, rama `web/integration-current-001`, intacta. No lanzar pruebas del candidato sustituido.

## Decisión editorial y funcional definitiva

| Ubicación | ES | EN |
|---|---|---|
| Hero Home principal | Explora el programa | Explore the programme |
| Hero Home secundario | Prueba el demostrador | Try the demonstrator |
| Descubre TGCV · Experimenta | Experimenta con el demostrador → | Experiment with the demonstrator → |
| Explora · cierre | Experimenta → | Experiment → |
| Investiga · cierre | Experimenta con el demostrador → | Experiment with the demonstrator → |
| Aprende · cierre | Experimenta con el demostrador → | Experiment with the demonstrator → |

Home Hero: CTA principal «Explora el programa» / «Explore the programme» enlaza a Explora; CTA secundario «Prueba el demostrador» / «Try the demonstrator» enlaza a Experimenta. La tarjeta Experimenta dentro de Descubre TGCV utiliza «Experimenta con el demostrador» / «Experiment with the demonstrator» con flecha editorial. Ambos enlaces al Demostrador apuntan a `/experimenta/` o `/en/experiment/`. Copy de tarjeta ES: «Trabaja con modelos de sistemas, explora casos de uso y experimenta con nuevas posibilidades de transformación y construcción de valor.» EN: «Work with system models, explore use cases and experiment with new possibilities for transformation and value construction.». No se duplica ni altera el Playground o MOI de Home; no se promete una implementación ya disponible en esta fase.

Explora: la invitación final «Experimenta →» / «Experiment →» enlaza a `/experimenta/` o `/en/experiment/`. La llamada bajo el diagrama A/B «Experimenta cómo cambian las posibilidades de transformación →» / «Experiment with how transformation possibilities change →» activa el Playground existente de Home, `/#playground` o `/en/#playground`; no se confunde con Experimenta ni se duplica contenido.

En la tarjeta final Experimenta / Experiment se sustituye la etiqueta anterior por «Experimenta con el demostrador →» / «Experiment with the demonstrator →» y se activa el enlace localizado a `/experimenta/` o `/en/experiment/`, conservando el texto descriptivo, composición y estilo. Conecta permanece pendiente.

La llamada responde al propósito funcional final, sin temporalidad editorial. No se afirma que el motor o la guía se hayan implementado antes de sus propios WP. No se añade nueva sección ni se altera la estructura aprobada.

## Control previo

- Comparación remota: dos commits sobre la base acumulativa aceptada; diferencial total 13 archivos de web, 6 de producto y 7 suites E2E. Este segundo commit cambia únicamente 3 ficheros de contenido y 5 suites E2E. No hay cambios en MOI, Starlight, Libro, Playground, Experimenta ni workflow.
- Revisión de etiquetas, copy, destinos y navegación por teclado ES/EN. Las pruebas de Home distinguen CTA de Hero y de tarjeta, y comprueban ambos textos del Hero en los dos idiomas. No se suprimen pruebas.
- Comprobación sintáctica local de TypeScript: PASS para los ocho archivos modificados; la revisión anterior verificó también frontmatter de las tres páginas Astro. No equivale a compilación Astro, pruebas E2E ni accesibilidad.
- QA integral hospedada `tgcv-web-browser-validation.yml`, `mode=full`, sobre rama y SHA exactos, pendiente de ejecución. Validar Chromium, Firefox, WebKit y accesibilidad; comprobar visualmente textos, destinos y responsive ES/EN, incluyendo la longitud de los nuevos CTA. Antes de aceptar e incorporar a la referencia acumulativa, verificar ausencia de regresiones.
- Copy y Experience de Home, Explora, Investiga y Aprende reconciliados. Los textos previos quedan históricos en Git. Sin modificación de TRACK, reservas, promoción del Libro, producción ni main.
