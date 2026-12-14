# PT1.3 · Investiga / Investigate

Candidato N3 para revisión independiente. DEC-WEB-EXEC-PT1.3-001 v0.2. PT1.3 continúa abierto. Sin integración, Actions, despliegue ni cambio de main. A8, A9, A10 y A13 siguen abiertas. AJ-01 a AJ-05 conservan su aceptación en la referencia protegida.

## Identidad y fuentes

| Referencia | Commit | Árbol |
|---|---|---|
| web/design-ref-001 | 159b177f9438c742e297cf45b60be25d7cc4191a | 2e55c26bb8cfd3ea685823aa401b0edf76a25138 |
| web/pt1-3-investiga · Investiga antes del complemento | 56541e1febe90e69b81c8db949a4464ab82ca24c | 3d032e659a4c1bd9c1cc0ddab3aca1b913af5518 |
| Código y pruebas con Footer transversal | d404545c1e438dfd4f200132e614c7171b31b68a | ad62a69f479f3d16407de22f1bf44438a904564c |
| Documentación de consulta | bc965d2d462ad026c670209ee95b032746bf9675 | 3556af0f9c4941b6b2af8aa43018601f929429e9 |

El commit posterior a d404545c consolida los documentos y el expediente. [Inventario técnico](inventario.tsv). Para el inventario total y la identidad de entrega ejecutar desde la raíz de la rama:

```sh
git show -s --format='%H %T %P'
git diff --name-status 159b177f9438c742e297cf45b60be25d7cc4191a HEAD
sha256sum -c 06_WEB/development/work-packages/PT1.3/SHA256SUMS
```

La consulta separada de bc965d2 comprende Master Brief 5.34, Home Experience 3.71, Explore Experience 2.5, Content Blueprint 9.11, IA 8.12 §29.5, Technical Baseline, Authorized Source Map, Acceptance Criteria, Decision Register, Progress, Evidence Artifact Register y Work Packages. Se aplican REF-001, COR-001 y GOV-003. No se detectó una corrección posterior incompatible en las referencias consultadas. Se registra aquí el avance y la evidencia del paquete sin reemplazar los maestros de la base por versiones posteriores.

## Correspondencia editorial y científica

Boceto v2, SHA-256 3d808b5c86734941f0e53a20caa9617aefd7039474870eee4adb9e32aaa88efc. Mandato recibido, SHA-256 0870def4f37744f03854075fbb16098dd308f73ccafeb63c2f93924e288e6075.

| Bloque | Representación en Astro ES/EN |
|---|---|
| 1 · Pregunta | Hero con imagen íntegra y ancla al objeto de investigación |
| 2 · Cambio | S conserva T1, pierde T2 y gana T3 y T4. Trazo y relleno redundantes, con explicación textual. Ejemplo conceptual |
| 3 · Mecanismos | Cinco preguntas sobre identificación, evolución, trayectorias, patrones y valor |
| 4 · Método | Lista ordenada de cuatro etapas y retorno de la evaluación a los fundamentos |
| 5 · Evidencia | Cuatro ámbitos y un resultado acotado de Rust |
| 6 · Horizonte | Dinámicas, inteligencia transformacional y valor |
| 7 · Continuidad | IA §29.5 prevalece sobre las tres invitaciones del boceto. Investigación detallada y contribución se presentan por separado |

La guía, los expedientes Starlight y el canal de propuestas carecen de destino verificable en la base. El cierre informa de su indisponibilidad y explica las condiciones de una réplica. Se omiten las invitaciones intermedias sin destino. Activación pendiente de disponibilidad y verificación de ambas rutas ES/EN y del proceso de revisión. No se han creado páginas de otros paquetes.

F3 se contrastó con la ontología de 01_SCIENTIFIC_CORE, la matriz v1.51 indicada por el puntero de main en d717c36831c7a203ec7cdc15c79bc23351f36e63 (C01–C04) y [la revisión primaria de Rust](../../../../03_EXPERIMENTS/EXT-1.1_Rust/execution/RUST-DYN-2_EXEC-1A_PRIMARY_TECHNICAL_REVIEW_v01.md). C04, E1, ND-1 documenta pares con cambio del conjunto accesible y alcance potencial a un paso invariable. Queda abierta la réplica independiente. No se infiere causalidad general, superioridad predictiva ni valor positivo.

## Activos

[HERO-001](../../../assets/TGCV-HERO-001/README.md) documenta la generación con ChatGPT ImageGen y la aprobación para implementación. Original PNG y derivado WebP verificados contra SHA256SUMS. Se sirve el WebP de 1774 × 887 sin cambios y con alternativa vacía por su función evocadora. La aprobación cubre este candidato. No consta licencia independiente de redistribución pública.

SiteLayout conserva L1, IBM Plex Sans, tokens, cabecera, selector y pie. Icon.astro aporta search, links, layers, target, bars y brain. Los cinco trazados locales de trayectoria, libro, matraz, pregunta y ciclo se adaptan de los motivos del boceto autorizado. Los dos diagramas son composiciones propias. Sin bibliotecas visuales nuevas.

## Matriz de comprobaciones

| Regla | Aplicación y evidencia WebKit |
|---|---|
| P1 · Adaptación | Hero lateral por encima de 48 rem, centrado al apilar. Grupos de cinco y cuatro con cortes de 40 y 64 rem. Sin excepciones de Home |
| P2 · Composición | Idioma documentado, títulos balanceados, prosa natural sin cortes manuales ni guionado automático |
| P3 · Ancho útil | Contenedor común y reserva lateral. Última fila centrada, proporción 2 a 1 y ancho del documento comprobados en [medidas](medidas.txt) |
| P4 · Lectura | Prosa de desarrollo izquierda, contraste con axe, foco de ancla y ampliación de raíz al 200 %. Pendientes zoom nativo, lector de pantalla y comprensión humana |
| P5 · Preservación | [Comparación de píxeles previa al complemento](regresion.txt) en 12 pares. Home idéntica. Explora cambia el subrayado de Investiga, 78 píxeles ES y 94 EN. Alturas conservadas |

Las medidas indican ruta, ancho CSS, porcentaje de fuente raíz, exceso horizontal, doble desviación del centro de la última fila en píxeles redondeados, ancho de imagen menos dos alturas y disposición. Cada idioma incluye 17 anchos de 320 a 1440 y dos tamaños de texto. En la comparación se usó ImageMagick compare -metric AE sobre capturas completas con movimiento reducido, base 4334 y candidato 4333. La única habilitación en Home es el destino de la invitación existente más el enlace compartido de cabecera. Explora activa también la invitación del cierre.

| Idioma | Escritorio | Tableta | Móvil |
|---|---|---|---|
| Español | [1440](es1440.png) | [768](es768.png) | [390](es390.png) |
| English | [1440](en1440.png) | [768](en768.png) | [390](en390.png) |

## Reproducción

Con Node 24.22.3 y npm 11.19.1, desde web, ejecutar en orden. Para navegador se necesita un host compatible con las dependencias de Playwright y el sandbox de Chromium.

```sh
npm ci --no-audit --no-fund
npm run validate
npx playwright install chromium firefox webkit
npx playwright test 'investigate|explore|home-bilingual|keyboard|navigation|footer'
npm run preview -- --port 4321
```

Comprobar /investiga/ y /en/investigate/ desde /, /en/, /explora/ y /en/explore/. Recorrer con Tab, activar con Enter, cambiar de idioma y volver mediante L1. En revisión independiente, pedir al lector que identifique qué transformación se pierde, cuáles se ganan y qué paso se revisa tras evaluar una hipótesis.

## Resultado local previo al complemento y límites

- PASS · npm ci con caché escribible tras fallar la caché predeterminada. Validación final con 0 errores, avisos o indicaciones de tipado, ESLint y formato conformes, 20 pruebas unitarias superadas y siete páginas generadas. Persisten los avisos de directorio Starlight ausente y sitemap sin site.
- WebKit 27.2 · Ejecución auxiliar local de Playwright sobre dist estático, con bibliotecas Debian locales y tres trabajadores. [Registro por caso](webkit.txt). 109 superadas inicialmente, nueve exclusiones previstas del menú compacto en escritorio y dos fallos. F35 conservaba el recuento anterior de escritorio. Se actualizó de 20 a 21 por Investiga y pasó al repetir. F09 en tableta recibió un listado de directorio mientras se regeneraba dist y pasó con la compilación estable. Los 111 casos aplicables tienen un resultado favorable contando las repeticiones. No se repitió la suite completa en una única ejecución posterior.
- Las seis comprobaciones axe de Investiga no detectaron infracciones en las reglas WCAG seleccionadas. La lectura de los diagramas se verificó contra sus leyendas, la secuencia y el boceto. Pendientes revisión editorial bilingüe y contraste con lectores. No equivale a certificación de accesibilidad.
- BLOCKED · Chromium 159 no encontró sandbox utilizable. Firefox 159 falló al crear páginas con errores EROFS de uid_map y cierre del proceso. Se detuvo el intento tras 20 fallos de infraestructura, un caso interrumpido y 99 sin ejecutar. No se desactivaron protecciones. Falta la validación en estos dos motores en un host compatible. Sin ejecución de GitHub Actions.

## Footer transversal

El complemento de Dirección adopta el pie de Home de 159b177f como estándar del sitio. [Línea base](../../TGCV_WEB_TECHNICAL_BASELINE.md#footer-transversal). Se trasladan a Footer.astro los estilos de home.css y las medidas que el pie heredaba del contenedor de Home. Los tokens del pie son locales. No se toca el Header, el cuerpo de las páginas, L1 ni los textos en esta corrección. No se reabren AJ-01 a AJ-05. Las adiciones a los maestros se limitan al estándar y a la trazabilidad del paquete sobre la base fijada, sin importar la rama documental.

[Comparación de 14 anchos](footer/anchos.txt) desde 320 hasta 1440 px, incluidos 639–641, 849–851 y 1023–1025. Las tres columnas son Home, Explora e Investiga frente a la Home original en cada idioma. Los 84 contrastes de texto, coordenadas relativas, tamaños, tipografía, colores, rellenos, separaciones y márgenes coinciden.

[Geometría en página](footer/geometria.txt) y [capturas](footer/). El sufijo 0 identifica Home de referencia, 1 Home actual, 2 Explora y 3 Investiga. Las seis pruebas de recorte directo iniciales fallaron por el distinto origen vertical fraccionario del pie. Se comprobó primero la geometría dentro de cada página intacta y después se aisló el pie en la prueba ocultando cabecera y cuerpo para situarlo en y=0. Los cuatro PNG de cada combinación de idioma y tamaño tienen SHA-256 idéntico. Las seis capturas completas de Investiga en este expediente corresponden a d404545c.

[Control exterior](footer/exterior.txt) compara el RGB desde el origen de la página hasta la última fila completa anterior al pie, entre 990c3b9b y d404545c. La segunda columna indica la altura comparada. Las 18 comparaciones son idénticas.

Validación final con npm run validate favorable, 20 pruebas unitarias y siete páginas generadas. [WebKit final](footer/webkit.txt) cubre el pie, las rutas y el responsive de Investiga y las verificaciones axe ES/EN de las tres páginas. Se mantiene la limitación de Chromium y Firefox. Para reproducir esta selección tras compilar, ejecutar desde web:

```sh
npx playwright test 'footer|a11y/(investigate|explore|home-bilingual)|e2e/investigate' --project='webkit-*'
```

La entrega se limita a web/pt1-3-investiga. Los cambios contienen código, textos, activos aprobados y evidencias visuales de las páginas, sin datos de usuarios, secretos ni expedientes científicos privados. Las consultas de webhooks devolvieron 403. Se aplicó la revisión de disparadores y permisos del protocolo de continuidad. La aceptación independiente sigue pendiente.
