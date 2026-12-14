# PT1.2 · Explora ES/EN · 14 de diciembre de 2026

Candidato parcial N3 sobre HOME-VISUAL-001 abf63a4d98577efa05fe5e331b516928638d974b. Dirección actualiza así la base indicada originalmente en DEC-WEB-PT1.2-001. [Fuentes canónicas](https://github.com/jcarmonabastida-pixel/TGCV/tree/b77e45bd34b1b047fa7430ad4a06705d0c5d89f2/06_WEB) — Experience y Copy v2.0, Blueprint P02 §13, Master Brief, GOV-003 y HERO-001.

Desde web/ con Node 24, ejecutar `npm ci`, `npm run validate` y `npm run preview -- --port 4321`. Abrir [Explora](http://localhost:4321/explora/) o [Explore](http://localhost:4321/en/explore/). Las capturas completas [ES escritorio](es1440.png), [ES móvil](es390.png), [EN escritorio](en1440.png) y [EN móvil](en390.png) reflejan el estado provisional.

## Alcance visual y custodia

Conservar la realidad reconocible y superponer una intervención gráfica conceptual que indique posibilidades. Una sola imagen por hero, sin texto incrustado ni pretensión de evidencia. Home conserva ambos originales byte a byte. Se precisan los textos alternativos y se consolidan estilos equivalentes. Las huellas de imágenes y capturas se verifican desde la raíz con `sha256sum -c 06_WEB/development/work-packages/PT1.2/SHA256SUMS`.

Faltan el pack TGCV-HERO-001 y el boceto 5f32ba06-4e7a-4e65-a491-97433e18eb81 citado en Experience. El hero usa de momento solo texto. Al recibir los originales, verificar procedencia, licencia y huella, custodiar los ficheros sin regeneración, incorporar el paisaje con camino prolongado a la derecha y debajo en móvil, contrastar toda la composición y repetir capturas antes de solicitar aceptación visual.

Los SVG son ilustrativos. A/B solo varía la dependencia. La trayectoria se separa de las cuatro preguntas. El acceso al demostrador está inactivo bajo el diagrama. El cierre conserva los tres destinos como texto hasta su disponibilidad.

## Verificación

Node 24.22.3, validación local correcta con Astro, lint, formato, 14 pruebas unitarias y build. Starlight advierte de la ausencia del directorio de documentación y el sitemap se omite sin site. Inspección Chromium local sin desbordamiento horizontal en ES/EN a 320, 390, 768, 1024 y 1440 px. A 390 y 1440 se comprobó Home → Explora por teclado, ancla y foco, cambio de idioma y retorno por identidad. Suites E2E actualizadas, sin ejecución de Actions. Se mantienen las reservas de PT1.1 sobre regresión completa, multimotor, accesibilidad humana y dispositivos físicos. Sin aceptación, integración, despliegue ni avance a PT1.3.
