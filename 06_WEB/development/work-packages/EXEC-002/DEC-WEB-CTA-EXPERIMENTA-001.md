# DEC-WEB-CTA-EXPERIMENTA-001 · Correctivo de invitaciones a Experimenta · Aceptado y cerrado

**Fecha:** 2026-12-18. **Mandato:** [DEC-WEB-CONTINUITY-001](DEC-WEB-CONTINUITY-001.md). Dirección rechaza una llamada provisional que solo invite a conocer la herramienta, solicita experimentar con ella y exige coherencia verbal de ambos CTA del Hero. Aprueba la propuesta en imperativo y la preparación del candidato y documentación canónica.

**Candidato aceptado e integrado:** [1b1b848eaf6f4e06351708eec7837afca5ce30df](https://github.com/jcarmonabastida-pixel/TGCV/commit/1b1b848eaf6f4e06351708eec7837afca5ce30df) (`web/cta-experimenta-cor-001` y `web/integration-current-001`). El SHA `b8a49667d122b25b86dad4b24c0e1908d6173f23` corresponde a la revisión visual conforme; el commit posterior añade únicamente la modalidad `cta` del workflow y conserva idéntico el árbol `web/`. Base acumulativa precedente: `38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5`, con el run [50330858546](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50330858546) (1.512 PASS, 0 FAIL, 48 omisiones previstas). El run [50349209489](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50349209489) pertenece a una revisión anterior.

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

Dirección autorizó la persistencia del correctivo, la modalidad focalizada `cta` y su ejecución; confirmó visualmente «Visto, están bien los CTA» y el resultado PASS. El 2026-12-18 autorizó expresamente el cierre, la reconciliación documental y la actualización por fast-forward de la rama de integración, sin modificar main ni publicar la web.

- Diferencial de alcance frente a la base: cinco commits, 14 archivos, cero divergencia; tres módulos de copy, tres páginas Astro, siete suites E2E y un workflow. No se modifican las fuentes del Libro, MOI, Playground, Starlight, Experimenta ni dependencias/lockfile.
- La revisión visual se efectuó sobre la web completa con el Libro ES/EN generado en preview aislada; el único cambio entre ese SHA y el aceptado es el workflow. Se preserva la corrección tipográfica de Aprende y la alineación por fila de los CTA.
- [Run 50363986805](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50363986805), intento 1, modo `cta`, candidato y workflow en el SHA aceptado. Verificación de entradas y SHA, instalación con lockfile, staging/preview del Libro ES/EN, build, sandbox, informes y limpieza: PASS en los tres motores.

| Motor | E2E | Accesibilidad | Fallos | Omisiones |
|---|---:|---:|---:|---:|
| Chromium | 51 | 30 | 0 | 0 |
| Firefox | 51 | 30 | 0 | 0 |
| WebKit | 51 | 30 | 0 | 0 |
| Total | 153 | 90 | 0 | 0 |

Alcance: 17 casos E2E y 10 de accesibilidad por resolución en los tres motores y tres tamaños canónicos (1440×900, 768×1024, 390×844): 243 ejecuciones PASS, 0 FAIL, 0 omisiones de la selección. Los nueve artefactos de generación del Libro e informes E2E/axe están referenciados en el run; su retención operativa es de siete días. El paso general de unitarias/contratos se omite deliberadamente en modo `cta`; no se repite la batería completa de 1.512 ni se certifica conformidad WCAG global por esta ejecución. Su evidencia heredada permanece asociada al SHA precedente.

## Cierre y continuidad

**Aceptado y cerrado.** Los ocho maestros Copy/Experience, la baseline, el contrato de navegadores y los registros de dirección/progreso quedan reconciliados. `web/integration-current-001` adopta exactamente el candidato validado por fast-forward (sin merge de contenido, sin modificar main). No se promueve el Libro fuera de su preview aislada, no se reabren WP ni cambian los estados TRACK ni las reservas anteriores. No se publica la web. El siguiente WP de la secuencia es PT1.6 Conecta ES/EN, sujeto a su propia admisión y autorización.
