# Playground · DEC-WEB-HOME-REF-002

14 de diciembre de 2026 · Revisión visual ES/EN pendiente de Dirección

[Base](https://github.com/jcarmonabastida-pixel/TGCV/commit/5114ab4e3dc101b161ed360f9a5b900e1de0e5fe) · [Consolidación previa](https://github.com/jcarmonabastida-pixel/TGCV/commit/7fb672942333d3f648e50440377f212b537915f6) · [Candidato](https://github.com/jcarmonabastida-pixel/TGCV/commit/65779dba3197eeee6b95323a3438c7abeb9d71d1) · [QA focalizada](QA.txt) · [Huellas](SHA256SUMS)

Las ramas remotas coincidían con 5114ab4e y a5d9c3cd. Home Experience 3.65 y Home Copy 2.19 mantienen la narrativa de 2.18. El registro de decisiones y los criterios de aceptación incorporan VIS-01 a VIS-05. Blueprint 9.8, Brief 5.29 e IA 8.9 conservan su alcance sin cambios en contenidos, secciones o rutas.

| Decisión | Evidencia medida en Chromium, en ambos idiomas |
|---|---|
| VIS-01 | Párrafo y ámbitos miden 1200, 724, 316 y 276 px en ventanas de 1280, 768, 360 y 320 px. Antes el párrafo se limitaba a 620 px. |
| VIS-02 | Título, introducción, etiqueta sintética, contexto, título de 01, descripción y controles en ese orden. Contexto y etiqueta en Astro. |
| VIS-03 | La leyenda recortada visualmente conserva el nombre accesible Explorar / Explore del grupo de tres botones. |
| VIS-04 | Botón secundario con icono decorativo y texto a la derecha, en fila propia a 360 y 320 px. Altura 47,5 px. Tab desde la tercera modalidad, foco visible, Intro restablece y devuelve el foco a la primera situación. |
| VIS-05 | Separaciones medidas 12, 32, 12 y 24 px. Los títulos 01–03 quedan a 12 px de sus descripciones. Sin desbordamiento horizontal en las ocho combinaciones. |

## Validación

Desde web, npm run validate completó tipado sin diagnósticos, ESLint, Prettier, 20 pruebas unitarias y compilación de cinco páginas. Avisos preexistentes sobre colecciones de Starlight y sitemap sin site. Playwright local sobre dist con Chromium aislado, dos workers y proyectos escritorio, tableta y móvil. Filtro de pruebas Playground, OBS-01, static fallback, F35 y F36. Pasaron 30 pruebas, incluidas seis de axe. Se verificaron las 45 magnitudes de nueve perfiles y seis contrastes, la exploración libre, recuperación, cambio de idioma y reinicio.

Análisis del diff limitado a Playground.astro, view.ts, style.css y la regla de la introducción en home.css. Sin cambios en eventos, modelo, catálogo, digest, anexo, pruebas ni recursos. Se compararon las palabras del Playground y el contenido y dimensiones de las demás secciones antes y después. No se repitieron experimentos ni se despacharon Actions. No hay publicación. PT4.3, A8, A9, A10 y A13 permanecen abiertos.

En web/home-visual-001, ejecutar `npm ci` y `npm run dev` desde web. Revisar /#playground y /en/#playground.

## Galería comparativa

Capturas del componente completo en estado inicial, con altura de ventana de 900 px. Cada enlace abre la imagen a tamaño natural.

### ES · 1280 px

| [Antes](es-1280-antes.png) | [Después](es-1280-despues.png) |
|---|---|
| ![Antes es 1280](es-1280-antes.png) | ![Después es 1280](es-1280-despues.png) |

### ES · 768 px

| [Antes](es-768-antes.png) | [Después](es-768-despues.png) |
|---|---|
| ![Antes es 768](es-768-antes.png) | ![Después es 768](es-768-despues.png) |

### ES · 360 px

| [Antes](es-360-antes.png) | [Después](es-360-despues.png) |
|---|---|
| ![Antes es 360](es-360-antes.png) | ![Después es 360](es-360-despues.png) |

### EN · 1280 px

| [Antes](en-1280-antes.png) | [Después](en-1280-despues.png) |
|---|---|
| ![Antes en 1280](en-1280-antes.png) | ![Después en 1280](en-1280-despues.png) |

### EN · 768 px

| [Antes](en-768-antes.png) | [Después](en-768-despues.png) |
|---|---|
| ![Antes en 768](en-768-antes.png) | ![Después en 768](en-768-despues.png) |

### EN · 360 px

| [Antes](en-360-antes.png) | [Después](en-360-despues.png) |
|---|---|
| ![Antes en 360](en-360-antes.png) | ![Después en 360](en-360-despues.png) |
