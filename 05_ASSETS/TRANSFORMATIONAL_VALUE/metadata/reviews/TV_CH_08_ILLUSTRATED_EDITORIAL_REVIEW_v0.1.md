# TV-CH-08-ILLUSTRATED-EDITORIAL-REVIEW-001 — Revisión editorial integrada

**Fecha:** 2026-12-30. **Alcance:** integración canónica de ilustraciones expresamente aceptadas. **Control gráfico cerrado y verificado. Capítulo aprobado y cerrado editorialmente por Dirección** (véase §6).

## 1. Aprobaciones y referencias

- Dirección aceptó el texto completo v0.14 en `30165d64c6e2851b3c4af47a6a42128ec1397624`; autorización de producción en `c70b56ad327c7a124db6ec8e03d71feb91185f8c` y aprobación del candidato ilustrado v0.15 `bcd4cc02fd9dc89de430936ab2b9910ff6d2010e` en respuesta «Sí» a «¿Apruebas las ilustraciones y su integración definitiva en el capítulo 8?».
- [Diseño didáctico](TV_CH_08_DIDACTIC_DESIGN_v0.1.md), [revisión holística textual](TV_CH_08_HOLISTIC_EDITORIAL_REVIEW_v0.1.md), [mapa de fuentes](TV_CH_08_SECTION_SOURCE_MAP_v0.1.md), [registro de transferencias](TV_CH_06_PART_II_TRANSFER_REGISTER_v0.1.md), [procedimiento](illustration-validation/PROCEDURE.md). Se mantiene independencia de los ámbitos TGCV, VALUE y ValueLabOS y alcance aprobado de todas las afirmaciones.
- [Informe de producción, revisión visual y correctivos](https://github.com/jcarmonabastida-pixel/TGCV/blob/bcd4cc02fd9dc89de430936ab2b9910ff6d2010e/05_ASSETS/TRANSFORMATIONAL_VALUE/metadata/reviews/illustration-validation/CH08-production/INFORME.md), [galería bilingüe](https://github.com/jcarmonabastida-pixel/TGCV/blob/bcd4cc02fd9dc89de430936ab2b9910ff6d2010e/05_ASSETS/TRANSFORMATIONAL_VALUE/metadata/reviews/illustration-validation/CH08-production/GALERIA.md), [manifiesto original de 30 activos](https://github.com/jcarmonabastida-pixel/TGCV/blob/bcd4cc02fd9dc89de430936ab2b9910ff6d2010e/05_ASSETS/TRANSFORMATIONAL_VALUE/metadata/reviews/illustration-validation/CH08-production/asset-manifest.json), [manifiesto de integración](illustration-validation/TV_CH_08_ILLUSTRATION_MANIFEST_v0.1.json). Evidencia completa y scripts permanecen custodiados en el commit candidato exacto en TGCV, sin duplicar PNG ni láminas en la rama editorial.

## 2. Controles de revisión integrada

| Control | Resultado / evidencia |
|---|---|
| Base y autorización | Rama editorial comprobada idéntica a `c70b56ad327c7a124db6ec8e03d71feb91185f8c`; candidato es un único commit hijo, 41 archivos esperados, sin modificaciones ajenas al alcance. |
| Originales y evidencia | 30/30 identidades Git recuperadas en candidato, incluidas 12/12 originales referenciados. |
| Reproducción gráfica | 12/12 SVG hash exacto, 12/12 PNG y 6/6 láminas SHA-256 idénticas tras nuevo render. Fuente IBM Plex Sans verificada 400/500/600, librsvg 2.60.0 mediante API nativa, 1440 px; no se ejecutó CLI rsvg-convert. SVG XML, title/desc, idioma y role=img comprobados. |
| Semántica y paridad | Inspección previa de las seis parejas y corrección de tres parejas; aceptación expresa de Dirección. No se modifica ningún SVG aprobado. |
| Ubicación | Seis imágenes por lengua, referencias y pies 8.1–8.6 en las secciones previstas. Las dos versiones preservan exactamente el contenido aceptado v0.14, retirando únicamente los bloques gráficos y restaurando versión. |
| Enlaces | 158/158 ocurrencias (79 por lengua), 58 archivos destino distintos, 66 ocurrencias de fragmentos explícitos comprobadas. No se declara prueba de navegación del sitio. |
| Terminología y bibliografía | Sin modificación de las definiciones, 47 pares de términos registrados, bibliografía y referencias de v0.14. |
| Transferencias | 17/17 obligaciones OPEN, sin cambio de registro ni nuevo destino primario de CH08. |
| Registro | Seis nuevos activos, TV-DIA-100–105, aprobados; 105 identificadores únicos en inventario. Estado del capítulo draft, en espera de aceptación final de Dirección. |

## 3. Inventario definitivo de ilustraciones

| Figura | Apartado | ID | Título ES / EN |
|---|---|---|---|
| 8.1 | 8.2 | TV-DIA-100 | Arquitectura de VALUE: funciones relacionadas y capacidad objetivo / VALUE architecture: related functions and target capability |
| 8.2 | 8.4 | TV-DIA-101 | El ciclo VCF y sus artefactos / The VCF lifecycle and its artefacts |
| 8.3 | 8.5 | TV-DIA-102 | Revisión selectiva ante nueva evidencia / Selective review in light of new evidence |
| 8.4 | 8.6 | TV-DIA-103 | Separar la elección de una opción de la autorización de actuar / Separating option selection from authorisation to act |
| 8.5 | 8.8 | TV-DIA-104 | Un mismo registro, diferentes soportes y representaciones / One record, different media and representations |
| 8.6 | 8.9 | TV-DIA-105 | Investigación, método y ecosistema: complementariedad y límites / Research, methodology and ecosystem: complementary roles and limits |

Todos los originales son vectoriales y disponen de título, descripción, alt contextual y versión lingüística. Las figuras complementan el contenido autocontenido del capítulo y no sustituyen el desarrollo conceptual. Las ilustraciones y su integración han sido aceptadas, sin reabrir el diseño de VALUE.

## 4. Disposición

Se integra exclusivamente el contenido aprobado (dos manuscritos v0.15, 12 SVG), registro actualizado y documentación editorial consolidada. Sin modificaciones de texto previamente aprobado, fuentes, glosario, otros libros o capítulos, Core, método, transferencias, main, Actions ni publicación. El alcance se limita a revisión del manuscrito Markdown y prueba gráfica focalizada; no se ha verificado composición final web/móvil/libro ni realizado revisión independiente. La decisión final del capítulo requiere la conformidad explícita de Dirección sobre ambos manuscritos ilustrados ya integrados.

- [Manuscrito ES](../../book/es/part-02-designing-value/ch-08-introduccion-a-value.md)
- [Manuscrito EN](../../book/en/part-02-designing-value/ch-08-introducing-value.md)


## 5. Verificación remota y cierre del control gráfico

Commit de integración `83a56e5021814a8f57076a951b79df024e64a6c0` en `strategy/transformational-value-learning`. Comparación exacta con la base autorizada `c70b56ad327c7a124db6ec8e03d71feb91185f8c`: 18 archivos, 14 añadidos y cuatro modificados, todos dentro del conjunto previsto. Lectura remota a referencia inmutable: 18/18 identidades Git y contenidos documentales concordantes; actualización de rama sin force y comparación posterior idéntica. Los dos manuscritos y los 12 SVG recuperados coinciden exactamente con el candidato aceptado. Los 30 activos de evidencia se verificaron en la entrega inmutable y se reprodujeron las sumas SHA-256 de las 12 imágenes y seis láminas en salida nueva. Los 158 enlaces comprobados del candidato conservan sus destinos: originales nuevos exactos y resto de árbol no modificado fuera de los 18 archivos autorizados. No se modifican fuentes, glosario ni registro de transferencias. **Control 5 (ilustraciones): cerrado con aprobación de Dirección y verificación remota, dentro del alcance del manuscrito Markdown.** La aceptación final del capítulo completo y la composición web/libro/móvil permanecen pendientes.


## 6. Aceptación definitiva y cierre editorial

**APROBADO — CERRADO, 2026-12-30.** Dirección respondió «Sí» a la petición expresa de aprobar el cierre editorial del capítulo 8 y continuar con CH09, tras recibir los dos manuscritos ilustrados v0.15 en `812f91d49b39aa681acce5a73473d54f7105944e`. Se aprueba únicamente el capítulo 8 dentro del alcance textual y gráfico ya verificado. Ambos campos status y registro pasan a approved, sin cambio de versión, cuerpo de manuscritos, figuras, glosario ni bibliografía. Permanecen las 17 obligaciones heredadas OPEN (ningún destino primario de CH08) y los límites informados de comprobación de formato final de publicación y de CLI. No se autoriza main, workflow, publicación ni cambio de investigación o VALUE. Siguiente paso: revisión documental y de anclajes del capítulo 9, seguida de diseño didáctico para aprobación expresa antes de redactar.
