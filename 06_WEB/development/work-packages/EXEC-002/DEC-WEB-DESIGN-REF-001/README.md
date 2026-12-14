# DEC-WEB-DESIGN-REF-001 · 2026-12-14

[Galería ES/EN](galeria.md) · [Mediciones](mediciones.csv) · [QA](QA.txt) · [Huellas](SHA256SUMS)

Base [accae751](https://github.com/jcarmonabastida-pixel/TGCV/commit/accae751cb364b0d2c511054516da76ba09c2469). Consolidación previa aa59da55. Candidato [ff73b0b120c86f88f8871cf22ca1b75bffbdcda5](https://github.com/jcarmonabastida-pixel/TGCV/commit/ff73b0b120c86f88f8871cf22ca1b75bffbdcda5) en web/design-ref-001. Los archivos técnicos y de decisión se recuperaron desde GitHub y coincidieron byte a byte.

## Ajustes

- AJ-01. Hasta 40rem, el encabezado y la entrada de Práctica quedan centrados. Las fichas, nota y Cuatro conceptos conservan la alineación inicial izquierda en ES/EN.
- AJ-02 y AJ-03. Las consultas de contenedor se limitan a Práctica y Descubre. Desde 75rem útiles, cada columna mide (ancho útil − 72px) / 5. A 1440 y 1280 son 233,6 y 225,6 px. El CSV redondea offsetWidth a enteros. Alturas iguales dentro de cada fila y cuatro divisores interiores en Descubre. A 1279 px se conservan 3+2, a 1024, 768 y 641 se mantienen 2+2+1 y hasta 640 una columna. Se corrigió la prioridad CSS antes de repetir la validación final.
- AJ-04. Hasta 40rem, 22px de margen por lado y 12px interiores para conservar espacio de lectura. Fondo, radio de 20px, texto centrado y tres destinos pendientes sin activar.
- AJ-05. Coincidencia literal de ambos títulos con [Copy 2.1](../../../../TGCV_WEB_EXPLORE_COPY_v2.0.md). Se conserva todo el resto de main normalizado por espacios, enlaces y recursos. Las fuentes de diseño v2.9 son históricas.

## Control sobre el candidato final

36 imágenes de referencia de TYPOGRAPHY-001 y 36 nuevas. Se midieron de nuevo ambas versiones en las nueve ventanas y en 1279×800. En todas las capturas la franja desde el inicio hasta la coordenada exclusiva indicada en el CSV coincide píxel a píxel. Incluye Cuatro conceptos y Playground en Home y los diagramas anteriores a Integración en Explora. Coinciden dimensiones de imágenes y marcas, cuerpo y espaciado de títulos y párrafos. Ningún exceso de ancho de página en las 40 configuraciones finales a escala normal ni con tamaño raíz CSS al 200 %. Sin cortes de términos alfabéticos de cuatro o más letras detectados por rangos DOM a tamaño normal. Se mantiene la extensión intencional de 22px de la imagen de Home hasta el borde.

npm run validate y Playwright focalizado sobre el build del SHA final con servidor estático y Chromium local aislado. Cuatro omisiones de F34 en tablet y móvil porque la secuencia completa se inicia en el perfil de escritorio en ambos idiomas. Las pruebas incluyen axe y regresión interactiva de Playground. Advertencias de Astro por colecciones documentales vacías y sitemap sin site. Pendientes revisión de Dirección, otros motores, dispositivos físicos y criterios humanos A8, A9, A10 y A13. Sin despliegue ni cierre de paquetes.
