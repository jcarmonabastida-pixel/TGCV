# DEC-WEB-IDENTITY-003 · Identidad compartida

Dirección aprobó Home y VIS-01 a VIS-05 en [65779dba](https://github.com/jcarmonabastida-pixel/TGCV/commit/65779dba). Tras [consolidar los maestros](https://github.com/jcarmonabastida-pixel/TGCV/commit/75c45d95), el [candidato 776a1d12](https://github.com/jcarmonabastida-pixel/TGCV/commit/776a1d12) sustituye solo el bloque de marca del pie. Brand enlaza al inicio local y conserva el separador, el descriptor y el SVG L1, idéntico byte a byte al maestro TGCV-ID-002. Hasta 24 rem de columna el símbolo mide 48 px. En columnas amplias de escritorio mide 64 px. Se mantienen los grupos, descripción, redes y derechos.

## Home · comparación visual

| Idioma y ancho | Cabecera | Pie |
|---|---|---|
| ES 1280 | ![Cabecera ES](es-1280-header.png) | ![Pie ES](es-1280-footer.png) |
| EN 1280 | ![Cabecera EN](en-1280-header.png) | ![Pie EN](en-1280-footer.png) |
| ES 360 | ![Cabecera móvil ES](es-360-header.png) | ![Pie móvil ES](es-360-footer.png) |
| EN 360 | ![Cabecera móvil EN](en-360-header.png) | ![Pie móvil EN](en-360-footer.png) |

## Validación local · 14 de diciembre de 2026

- npm run validate correcto con 20 pruebas unitarias, tipos, lint, formato y compilación. Avisos de colecciones vacías de Starlight y sitemap sin site.
- Chromium 156 con sandbox activo. Home y Explora ES/EN a 320, 360, 641, 768, 1025 y 1280 px. En 24 vistas, dos líneas y sin desbordamiento horizontal. Misma estructura DOM de Brand en ambos extremos de cada ruta.
- A 360 y 1280 px, 8 inspecciones de Footer con axe-core (etiquetas WCAG A/AA hasta 2.2), sin infracciones ni resultados incompletos. Nombre accesible TGCV seguido del descriptor, destino / o /en/. Una primera navegación al redimensionar sin recargar no recuperó el foco en Home EN. Con carga independiente, Mayús+Tab y Tab devuelven el foco visible de 3 px en las ocho vistas.
- Contraste WCAG sobre #E9ECE9. Descriptor 12,04:1, texto secundario 5,16:1, TG y foco 5,17:1, CV 4,74:1.
- [Mediciones](QA.txt) por ancho en píxeles. Cada fila indica ancho del símbolo, enlace y columna, líneas de cada tramo y ancho desplazable del documento. Siguen foco y listas de infracciones e incompletos. [Huellas](SHA256SUMS).
- Sin cambios en Playground ni main, sin despliegue ni Actions. Esta revisión local no certifica WCAG ni sustituye las pruebas en varios motores. A8, A9, A10 y A13 abiertos. PT4.3 pendiente de aceptación.
