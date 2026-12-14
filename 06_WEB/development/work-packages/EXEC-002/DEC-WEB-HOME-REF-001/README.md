# Home ES/EN · DEC-WEB-HOME-REF-001

14 de diciembre de 2026 · Candidato para revisión de Dirección

[Antes](https://github.com/jcarmonabastida-pixel/TGCV/commit/6f214b56bc3c4f9b5a8c2be81d53a0082d1269a0) · [Consolidación previa](https://github.com/jcarmonabastida-pixel/TGCV/commit/a08078b6cc76e3730743d90505f23a9718241b0d) · [Después](https://github.com/jcarmonabastida-pixel/TGCV/commit/5114ab4e3dc101b161ed360f9a5b900e1de0e5fe) · [Diferencias](https://github.com/jcarmonabastida-pixel/TGCV/compare/6f214b56...5114ab4e) · [Pruebas por proyecto](QA.csv) · [Huellas](SHA256SUMS)

La rama documental partió de 1d3377fa. La rama visual coincidió con 6f214b56. Comprobados los dos commits de fuentes e implementación por recuperación independiente, comparación de árboles y git fsck. En esta revisión documental se aclaran las referencias históricas y se explicitan los textos conservados por referencia, incluida la descripción inglesa de Investigate de la base visual. Las copias anteriores de la rama de código no rigen la edición.

## Correspondencia

| Decisión | Fuente en strategy/tgcv-web-master | Implementación en web/src | Comprobación |
|---|---|---|---|
| 2–3 · Titular y potencial | Home Copy 2.18 §§2.1–2.2 y 3.1–3.2, Experience 3.64 §5 | lib/home-content.ts, Hero y WhyTGCV, styles/home.css | Galería, dos imágenes decodificadas, dos CTA y orden de lectura |
| 4 y 7 · Fundamentos y participación | Copy §§2.3, 3.3, 2.6, 3.6 y Blueprint 9.8 §20.2 | Concepts y DiscoverTGCV | Cuatro SVG con trazado y cinco invitaciones, comprobación bilingüe |
| 5.1–5.2 · Intervención explícita | Copy §§2.4 y 3.4 y [anexo](../../../../content/Home-Playground-2.18.json), Experience 01 | NewPossibilities, playground/copy.json y view.ts | Guía neutra, deshacer, casos, cambio de idioma, reinicio y foco |
| 5.3–5.4 · Interpretación y proceso | Experience 02–03, IA 8.9 §29.3 | view.ts y style.css | 18 combinaciones libres diferenciadas por idioma y ancho, sin estimaciones. Seis etapas informativas |
| 5.5 · Integridad | Matriz v1.51, catálogo C10-S Direct Z_T | catalog.json, digest.ts, model.ts y model.test.ts idénticos a la base | Nueve perfiles, seis contrastes, 45 magnitudes incluidos límites. Abstención, integridad, reintento y recuperación |
| 6 · Aplicación | Copy §§2.5 y 3.5 y Experience §5.5 | OpportunityAreas y styles/home.css | En 1280 px introducción de 620 a 1200 px, cierre y rejilla ya medían 1200. En 360 px los tres miden 316 px |
| 8–9 · Continuidad | Master Brief 5.29, IA 8.9 y DESIGN-002 | Sin cambios en recursos públicos, rutas, navegación ni pie | Texto del pie idéntico antes y después, sin desbordamiento en galería |
| 10–11 · Control | Decision Register, Acceptance Criteria, Progress y Evidence Artifact Register, entradas del 14-12 | tests/e2e y tests/a11y | QA local, galería y seguimiento PT4.3 |

## Validación reproducible

Con Node 24.22.3 en web, instalar con `npm ci` y ejecutar `npm run validate`. Astro check sin errores, avisos ni sugerencias. ESLint, Prettier, 20 pruebas unitarias y build de cinco páginas correctos. Avisos de compilación sobre colecciones Starlight sin contenido y sitemap sin site. Tras corregir la expectativa del idioma de destino en la prueba de reinicio se repitieron ESLint y Prettier sobre esa prueba.

Comprobación de presencia de 68 fragmentos de Home Copy en cada HTML, normalizando espacios y separadores. Anexo JSON idéntico byte a byte. Huella SHA-256 del catálogo serializado 015060f69e5ac6191f8be1930f158ce494178ee98dcf3d4fdf00ff12be2b7b0d. No se repitieron experimentos.

Playwright local sobre dist por HTTP de bucle local, con dos workers y proyectos del repositorio. Selección de pruebas mediante `-g 'Playground|OBS-01|static fallback|F35|F36|F34|F05|equivalencia y retorno|selector y menú|F40'`. Chromium del sistema con sandbox, Firefox y WebKit de Playwright, con bibliotecas de ejecución temporales fuera del proyecto. Escritorio 1440 × 900, tableta 768 × 1024 y móvil 390 × 844. F34 también recorre 320, 640, 641, 768, 769, 1024 y 1025 px.

150 pruebas superadas y 12 exclusiones programadas de F34, que recorre los límites una vez por motor e idioma. Incluye 36 pruebas axe en Home, menú y Playground. El CSV reúne los resultados finales por proyecto. No se completó toda la batería histórica ni se ejecutaron Actions. Las ejecuciones preliminares se interrumpieron al detectar expectativas antiguas de seis imágenes y controles retirados, un reinicio que activaba el primer caso, una expectativa de idioma anterior y dependencias locales de navegador. Se corrigieron y repitieron los casos afectados. Se valida la misma cobertura de recursos con dos imágenes y cuatro iconos SVG.

## Revisión humana

Arrancar `npm run dev -- --host 127.0.0.1` desde web en la rama web/home-visual-001. Abrir / y /en/ o añadir #playground. Comprobar especialmente que una opción accesible puede dar resultados de distinto signo y que la exploración libre no predice valor. A8 requiere lector real y revisión WCAG, A9 zoom real al 400 % y dispositivos físicos, A10 evaluación con personas y A13 protocolo con cinco participantes por idioma. PT4.3 sigue pendiente de aceptación. No hay despliegue.

## Galería comparativa

Capturas completas en Chromium con altura de ventana de 900 px. Abrir cada imagen para verla a tamaño natural.

### ES · 1280 px

| [Antes](es-1280-antes.png) | [Después](es-1280-despues.png) |
|---|---|
| ![Antes es 1280](es-1280-antes.png) | ![Después es 1280](es-1280-despues.png) |

### ES · 360 px

| [Antes](es-360-antes.png) | [Después](es-360-despues.png) |
|---|---|
| ![Antes es 360](es-360-antes.png) | ![Después es 360](es-360-despues.png) |

### EN · 1280 px

| [Antes](en-1280-antes.png) | [Después](en-1280-despues.png) |
|---|---|
| ![Antes en 1280](en-1280-antes.png) | ![Después en 1280](en-1280-despues.png) |

### EN · 360 px

| [Antes](en-360-antes.png) | [Después](en-360-despues.png) |
|---|---|
| ![Antes en 360](en-360-antes.png) | ![Después en 360](en-360-despues.png) |
