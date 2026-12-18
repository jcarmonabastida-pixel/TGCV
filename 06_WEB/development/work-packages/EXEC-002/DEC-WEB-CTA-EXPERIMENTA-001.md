# DEC-WEB-CTA-EXPERIMENTA-001 · Correctivo de invitaciones a Experimenta · Revisión definitiva

**Fecha:** 2026-12-18. **Mandato:** [DEC-WEB-CONTINUITY-001](DEC-WEB-CONTINUITY-001.md). Dirección rechaza una llamada provisional que solo invite a conocer la herramienta, solicita experimentar con ella y exige coherencia verbal de ambos CTA del Hero. Aprueba la propuesta en imperativo y la preparación del candidato y documentación canónica.

**Candidato vigente:** [b8a49667d122b25b86dad4b24c0e1908d6173f23](https://github.com/jcarmonabastida-pixel/TGCV/commit/b8a49667d122b25b86dad4b24c0e1908d6173f23), rama `web/cta-experimenta-cor-001`. Sustituye el candidato `4e515ea85009120fad329a0f76306b7bb33058a0` mediante un ajuste de tamaño tipográfico en el cierre de Aprende. El correctivo conserva la armonización de copy y alineación previa. Base acumulativa aceptada: `38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5`, rama `web/integration-current-001`, run [50330858546](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50330858546) (1.512 PASS, 0 FAIL, 48 omisiones previstas), intacta. El run [50349209489](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50349209489) pertenece al SHA sustituido y no acredita esta revisión.

## Decisión editorial y funcional definitiva

| Ubicación | ES | EN |
|---|---|---|
| Hero Home principal | Explora el programa | Explore the programme |
| Hero Home secundario | Prueba el demostrador | Try the demonstrator |
| Descubre TGCV · Experimenta | Prueba el demostrador → | Try the demonstrator → |
| Explora · cierre | Experimenta → | Experiment → |
| Investiga · cierre | Prueba el demostrador → | Try the demonstrator → |
| Aprende · cierre | Prueba el demostrador → | Try the demonstrator → |

Home Hero: CTA principal «Explora el programa» / «Explore the programme» enlaza a Explora; CTA secundario «Prueba el demostrador» / «Try the demonstrator» enlaza a Experimenta. La tarjeta Experimenta dentro de Descubre TGCV utiliza «Prueba el demostrador» / «Try the demonstrator» con flecha editorial. Ambos enlaces al Demostrador apuntan a `/experimenta/` o `/en/experiment/`. Copy de tarjeta ES: «Trabaja con modelos de sistemas y explora casos de uso.» EN: «Work with system models and explore use cases.». No se duplica ni altera el Playground o MOI de Home; no se promete una implementación ya disponible en esta fase.

Explora: la invitación final «Experimenta →» / «Experiment →» enlaza a `/experimenta/` o `/en/experiment/`. La llamada bajo el diagrama A/B «Experimenta cómo cambian las posibilidades de transformación →» / «Experiment with how transformation possibilities change →» activa el Playground existente de Home, `/#playground` o `/en/#playground`; no se confunde con Experimenta ni se duplica contenido.

En la tarjeta final Experimenta / Experiment se sustituye la etiqueta anterior por «Prueba el demostrador →» / «Try the demonstrator →» y se activa el enlace localizado a `/experimenta/` o `/en/experiment/`, conservando el texto descriptivo, composición y estilo. Conecta permanece pendiente.

Los cierres de Home, Explora, Investiga y Aprende emplean imperativo en segunda persona del singular en ES y equivalente directo en EN. Home: Descubre la propuesta, Conoce la investigación, Explora los contenidos, Prueba el demostrador y Conoce cómo participar. Explora conserva Investiga, Aprende y Experimenta. Investiga: Accede al conocimiento, Prueba el demostrador y Participa. Aprende: Explora la investigación, Prueba el demostrador y Participa. Los CTA finales conservan la flecha editorial y los destinos previos; no anticipar la activación funcional de Conecta. La descripción de Experimenta en Home se abrevia en ambos idiomas. En Home se conserva el anclaje flexible de los CTA; en Investiga y Aprende los artículos del cierre se disponen como columnas flexibles para alinear los CTA por fila sin imponer alturas fijas ni alterar las descripciones. Explora no requiere cambios técnicos. Tras la revisión humana, los CTA del cierre de Aprende se fijan en 1rem (16 px al tamaño raíz habitual), en lugar de los 1,0625rem heredados, igualando Investiga y Explora. No se modifican los demás CTA ni tamaños de Home.

La llamada responde al propósito funcional final, sin temporalidad editorial. No se afirma que el motor o la guía se hayan implementado antes de sus propios WP. No se añade nueva sección ni se altera la estructura aprobada.

## Control de alcance y validación

- Dirección autoriza expresamente la persistencia del candidato y la documentación en las dos ramas indicadas, sin despacho de Actions, cierre, promoción, publicación ni modificación de main.
- Ajuste tipográfico posterior: dos archivos respecto a `4e515ea85009120fad329a0f76306b7bb33058a0`, la página Aprende y su prueba E2E; comprobación sintáctica TypeScript PASS y renderizado pendiente. Se comprueba tamaño de fuente de 16 px en los tres CTA de cierre ES/EN, sin retirar aserciones anteriores.
- Diferencial de la revisión de armonización precedente: 10 archivos respecto al SHA `83e44905f52563cae8ac7c6f92c8417a3479df55` (3 de contenido, 2 páginas Astro, 5 suites E2E); sin cambios en Libro, MOI, Playground, Starlight, Experimenta, Explora, dependencias o workflow. Revisión sintáctica de los 8 TypeScript modificados mediante análisis local de sintaxis: PASS. No acredita ejecución de pruebas o compilación.
- Las pruebas de Home distinguen CTA de Hero y de tarjeta por contenedor, a pesar de compartir texto. Las suites de Investiga y Aprende comprueban alineación por fila y las etiquetas/destinos, preservando pruebas existentes. Ejecución: NOT RUN.
- Revisión visual local pendiente sobre el candidato exacto con Libro ES/EN generado mediante `scripts/book-sync/sync.mjs --stage` y `preview.mjs`, compilando el árbol aislado. No usar el build ordinario como evidencia de la web completa. Si se autoriza regresión integrada, aplicar `mode=book` conforme a la baseline vigente; se priorizan comprobaciones focalizadas para esta corrección.
- Ocho maestros Copy/Experience reconciliados. Sin modificación de TRACK ni de la referencia acumulativa aceptada. No se declaran aceptación técnica o humana, cierre ni publicación.
