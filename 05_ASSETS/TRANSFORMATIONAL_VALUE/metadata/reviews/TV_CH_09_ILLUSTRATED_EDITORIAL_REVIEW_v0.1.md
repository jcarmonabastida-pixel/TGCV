# TV-CH-09-ILLUSTRATED-EDITORIAL-REVIEW-001 — Revisión editorial integrada

**Fecha:** 2027-01-02. **Alcance:** integración canónica de ilustraciones expresamente aceptadas. **Control gráfico cerrado y verificado. Capítulo aprobado y cerrado editorialmente por Dirección** (véase §6).

## 1. Aprobaciones y referencias

- Dirección aceptó el texto completo v0.13 en `68fd8dd6119636f9277be9f0d04f7a0a0ad6ae42`; autorización de producción en `f8a86bb23e2a10eef542a4a333d6ad38f06d76c4`; aprobación del candidato ilustrado v0.14 `6d897f75c4088181f5edce38448cea5f7ab6b6c1` en respuesta «Si» a «¿Apruebas las ilustraciones y su integración definitiva en el capítulo 9?».
- [Diseño didáctico](TV_CH_09_DIDACTIC_DESIGN_v0.1.md), [revisión holística textual](TV_CH_09_HOLISTIC_EDITORIAL_REVIEW_v0.1.md), [mapa de fuentes](TV_CH_09_SECTION_SOURCE_MAP_v0.1.md), [registro de transferencias](TV_CH_06_PART_II_TRANSFER_REGISTER_v0.1.md), [procedimiento](illustration-validation/PROCEDURE.md). Se mantiene el alcance conceptual, metodológico y editorial aprobado y la naturaleza ficticia del caso.
- [Informe de producción, revisión y correctivos](https://github.com/jcarmonabastida-pixel/TGCV/blob/6d897f75c4088181f5edce38448cea5f7ab6b6c1/05_ASSETS/TRANSFORMATIONAL_VALUE/metadata/reviews/illustration-validation/CH09-production/INFORME.md), [galería bilingüe](https://github.com/jcarmonabastida-pixel/TGCV/blob/6d897f75c4088181f5edce38448cea5f7ab6b6c1/05_ASSETS/TRANSFORMATIONAL_VALUE/metadata/reviews/illustration-validation/CH09-production/GALERIA.md), [manifiesto original de 30 activos](https://github.com/jcarmonabastida-pixel/TGCV/blob/6d897f75c4088181f5edce38448cea5f7ab6b6c1/05_ASSETS/TRANSFORMATIONAL_VALUE/metadata/reviews/illustration-validation/CH09-production/asset-manifest.json), [manifiesto de integración](illustration-validation/TV_CH_09_ILLUSTRATION_MANIFEST_v0.1.json). Evidencia completa y scripts en el commit exacto de candidato de TGCV, sin duplicar PNG ni láminas en la rama editorial.

## 2. Controles de revisión integrada

| Control | Resultado / evidencia |
|---|---|
| Base y autorización | Rama editorial comprobada idéntica a `f8a86bb23e2a10eef542a4a333d6ad38f06d76c4`; candidato 41 archivos esperados, 38 nuevos y tres modificados, sin modificaciones ajenas al alcance. |
| Originales y evidencia | 30/30 identidades Git recuperadas en candidato, incluidas 12/12 originales referenciados. |
| Reproducción gráfica | 12/12 SVG hash exacto, 12/12 PNG y 6/6 láminas SHA-256 e identidades Git idénticas tras nuevo render. Fuente IBM Plex Sans 400/500/600 verificada por fc-match, metadatos de fuente y SHA; librsvg 2.60.0 mediante API nativa, 1440 px, no CLI rsvg-convert. SVG XML, title/desc, idioma y role=img comprobados. Manifiesto de render reproducido idéntico. |
| Semántica y paridad | Inspección previa de las seis parejas; corrección de 9.2, 9.4 y 9.5, precisión del alt de 9.3/9.4; aceptación expresa de Dirección. No se modifica ningún SVG aceptado. |
| Ubicación | Seis imágenes por lengua, referencias y pies 9.1–9.6 en las secciones previstas. Las dos versiones preservan exactamente el contenido aceptado v0.13 al retirar únicamente los bloques gráficos y restaurar versión. |
| Enlaces | 234/234 ocurrencias (117 por lengua), 68 destinos de archivo distintos: 222 enlaces originales verificados en la revisión textual y conservados literalmente, 12 nuevos destinos SVG comprobados por identidad. No se declara prueba de navegación. |
| Terminología y bibliografía | Sin modificación de las definiciones, 48 parejas de términos registrados, 22 términos y 12 referencias de capítulo. |
| Transferencias | 17/17 obligaciones OPEN, sin cambio de registro ni nuevo destino. |
| Registro | Seis nuevos activos, TV-DIA-106–111, aprobados; 111 identificadores únicos en inventario. Estado del capítulo draft, en espera de aceptación final de Dirección. |

## 3. Inventario definitivo de ilustraciones

| Figura | Apartado | ID | Título ES / EN |
|---|---|---|---|
| 9.1 | 9.2 | TV-DIA-106 | Del propósito del sistema a la pregunta de decisión / From system purpose to the decision question |
| 9.2 | 9.3 | TV-DIA-107 | Dos vías complementarias para identificar partes interesadas / Two complementary ways to identify stakeholders |
| 9.3 | 9.4 | TV-DIA-108 | Del resultado deseado al criterio operable / From desired outcome to an operational criterion |
| 9.4 | 9.4 | TV-DIA-109 | Contar correctamente: solicitudes evaluables, pendientes y desconocidas / Counting correctly: assessable, pending and unknown requests |
| 9.5 | 9.5 | TV-DIA-110 | Tres delimitaciones no equivalentes / Three distinct delimitations |
| 9.6 | 9.8 | TV-DIA-111 | G0: acordar el trabajo, no autorizar la intervención / G0: agreeing the work, not authorising intervention |

Todos los originales son vectoriales y disponen de título, descripción, alt contextual y versión lingüística. Las figuras complementan el contenido autocontenido del capítulo y no sustituyen el desarrollo conceptual. No se reabre el diseño, los criterios, datos, decisiones o modelo metodológico.

## 4. Disposición

Se integra exclusivamente el contenido aprobado (dos manuscritos v0.14, 12 SVG), registro actualizado y documentación editorial consolidada. Sin modificaciones de texto previamente aprobado, fuentes, glosario, otros libros o capítulos, Core, método, transferencias, main, Actions ni publicación. El alcance comprende el manuscrito Markdown y prueba gráfica focalizada; no se ha verificado composición final web/móvil/libro ni realizado revisión independiente. El cierre final del capítulo completo requiere la conformidad explícita de Dirección sobre ambos manuscritos ilustrados ya integrados.

- [Manuscrito ES](../../book/es/part-02-designing-value/ch-09-align-establecer-la-intencion-de-valor.md)
- [Manuscrito EN](../../book/en/part-02-designing-value/ch-09-align-establishing-value-intent.md)


## 5. Verificación remota y cierre del control gráfico

Commit de integración `3b96420c31a6295b084130f87de844d1a759c8e6` en `strategy/transformational-value-learning`. Comparación exacta con la base autorizada `f8a86bb23e2a10eef542a4a333d6ad38f06d76c4`: 18 archivos, 14 añadidos y cuatro modificados, todos dentro del conjunto previsto. Lectura remota a referencia inmutable: 18/18 identidades Git y contenidos documentales concordantes; actualización de rama sin force y comparación posterior idéntica. Los dos manuscritos y 12 SVG recuperados coinciden exactamente con el candidato aceptado. Los 30 activos de evidencia se verificaron en la entrega inmutable y se reprodujeron las sumas SHA-256 de las 12 imágenes y seis láminas en salida nueva. Los 234 enlaces conservan sus destinos: originales nuevos exactos y resto de árbol no modificado fuera de los 18 archivos autorizados. No se modifican fuentes, glosario ni registro de transferencias. **Control 5 (ilustraciones): cerrado con aprobación de Dirección y verificación remota, dentro del alcance del manuscrito Markdown.** La aceptación final del capítulo completo y la composición web/libro/móvil permanecen pendientes.


## 6. Aceptación definitiva y cierre editorial

**APROBADO — CERRADO, 2027-01-02.** Dirección respondió «Si» a la petición expresa de aprobar el cierre editorial del capítulo 9 y continuar con CH10, tras recibir los dos manuscritos ilustrados v0.14 en `ca552635bb1bb5d42cd50516ec6f4cc202f02ba6`. Se aprueba únicamente el capítulo 9 dentro del alcance textual y gráfico ya verificado. Ambos campos status y registro pasan a approved, sin cambio de versión, cuerpo de manuscritos, figuras, glosario ni bibliografía. Permanecen las 17 obligaciones heredadas OPEN y los límites informados de comprobación de formato final de publicación y de CLI. No se autoriza main, workflow, publicación ni cambio de investigación o VALUE. Siguiente paso: revisión documental y de anclajes del capítulo 10, seguida de diseño didáctico para aprobación expresa antes de redactar.
