# PT1.2 · Explora ES/EN · 14 de diciembre de 2026

Candidato para aceptación N3 sobre HOME-VISUAL-001 abf63a4d98577efa05fe5e331b516928638d974b. Dirección actualiza así la base indicada originalmente en DEC-WEB-PT1.2-001. [Fuentes canónicas](https://github.com/jcarmonabastida-pixel/TGCV/tree/b77e45bd34b1b047fa7430ad4a06705d0c5d89f2/06_WEB) — Experience y Copy v2.0, Blueprint P02 §13, Master Brief, GOV-003 y HERO-001.

Desde web/ con Node 24, ejecutar `npm ci`, `npm run validate` y `npm run preview -- --port 4321`. Abrir [Explora](http://localhost:4321/explora/) o [Explore](http://localhost:4321/en/explore/). Las capturas completas [ES escritorio](es1440.png), [ES móvil](es390.png), [EN escritorio](en1440.png) y [EN móvil](en390.png) reflejan el candidato con el paisaje aprobado.

## Alcance visual y custodia

Conservar la realidad reconocible y superponer una intervención gráfica conceptual que indique posibilidades. Una sola imagen por hero, sin texto incrustado ni pretensión de evidencia. Home conserva ambos originales byte a byte. Se precisan los textos alternativos y se consolidan estilos equivalentes. Las huellas de imágenes y capturas se verifican desde la raíz con `sha256sum -c 06_WEB/development/work-packages/PT1.2/SHA256SUMS`.

Dirección aportó el boceto de página completa y [TGCV-HERO-001](../../../assets/TGCV-HERO-001/). Se conserva la familia fuera de la aplicación, con 13 entradas verificadas mediante su manifiesto. SHA-256 del ZIP recibido `1d01d05d83b8e7c45288a99069bba2383b6ca56f4595a4fb0a5c2321d623e469`. El WebP de Explora (1672 × 941) se sirve sin modificación. Su senda y flecha prevalecen sobre las del boceto. El degradado es CSS. Se mantiene la cabecera real de Home y se añaden las precisiones científicas de Copy v2.0. La imagen se muestra completa bajo el texto en móvil.

Los SVG son ilustrativos. A/B solo varía la dependencia. La trayectoria se separa de las cuatro preguntas. El acceso al demostrador está inactivo bajo el diagrama. El cierre conserva los tres destinos como texto hasta su disponibilidad.

## Verificación

Node 24.22.3, validación local correcta con Astro, lint, formato, 14 pruebas unitarias y build. Starlight advierte de la ausencia del directorio de documentación y el sitemap se omite sin site. Inspección Chromium local sin desbordamiento horizontal en ES/EN a 320, 390, 768, 996, 1024, 1280, 1440 y 1920 px. A 390 y 1440 se comprobó Home → Explora por teclado, ancla y foco, cambio de idioma y retorno por identidad. Suites E2E actualizadas, sin ejecución de Actions. Se mantienen las reservas de PT1.1 sobre regresión completa, multimotor, accesibilidad humana y dispositivos físicos. Sin aceptación, integración, despliegue ni avance a PT1.3.
