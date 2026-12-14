# PT1.3-COR-001 · Investiga ES/EN

**Candidato para revisión independiente de Dirección. PT1.3 abierto.** [Decisión aprobada](../../TGCV_WEB_DEVELOPMENT_DECISION_REGISTER.md#dec-web-pt13-cor-001--reconciliación-integral). Permanecen aprobados AJ-01 a AJ-05 y abiertas A8, A9, A10 y A13. No se integra ni despliega.

| Referencia | Commit | Árbol |
|---|---|---|
| [PT1.3-DOC-001 y matriz original](https://github.com/jcarmonabastida-pixel/TGCV/tree/d122286f0bbda34a65517da5a5ad3d7c6f05ab84/06_WEB/design/investiga-v2) | d122286f0bbda34a65517da5a5ad3d7c6f05ab84 | 4173d68a50b55acee1e1cecdea6d5f0e88540043 |
| [Base técnica](../PT1.3/README.md) | 8d5bacc713b8fa7097f48da3e82d1a112663291a | 7febc52586f588406274ee68e0566f848ff61c8c |
| [Cambio técnico](https://github.com/jcarmonabastida-pixel/TGCV/compare/8d5bacc713b8fa7097f48da3e82d1a112663291a...1a2b9c82baa6504a82ac2c02e29c18f9b4afae15) | 1a2b9c82baa6504a82ac2c02e29c18f9b4afae15 | 69c2363830d09adff9efa3de85bc89103de87298 |

El commit siguiente en web/pt1-3-investiga incorpora solo registro y evidencias. [Inventario técnico](diff.tsv) en formato numstat. Se verificaron los tres originales documentales y las 40 entradas de la referencia técnica. No se modificaron las fuentes aprobadas ni el dictamen F3.

## Matriz de reconciliación actualizada

[Cotejo literal en el DOM](COTEJO.md). Se compararon 54 unidades por idioma y 11 textos gráficos y de navegación por idioma con [Copy v1.0](https://github.com/jcarmonabastida-pixel/TGCV/blob/d122286f0bbda34a65517da5a5ad3d7c6f05ab84/06_WEB/TGCV_WEB_INVESTIGATE_COPY_v1.0.md). Las pruebas automatizadas fijan las huellas de ambas secuencias. Se conservan las 67 coincidencias iniciales, se restituyen las 19 reformulaciones EN y las 11 omisiones por idioma.

| Área | Tratamiento ES/EN | Comprobación |
|---|---|---|
| 1 · Hero | Recuperado el párrafo EN. Se mantiene la hoja, la etiqueta y el CTA | Anclas #objeto y #focus con foco en la segunda sección |
| 2 · Objeto | Recuperados EN 2.3 y 2.4 y conjuntos accesibles de A y B con leyenda literal | SVG sin cambio geométrico. Los rótulos son accesibles y el dibujo redundante queda oculto a tecnología asistiva |
| 3 · Mecanismos | Recuperados EN 3.2 y las cinco descripciones | Títulos, iconos y retícula de cinco conservados |
| 4 · Métodos | Recuperados los dos párrafos EN, la invitación en ambos idiomas y el pie del ciclo | Se mantienen cuatro etapas, flechas y retorno |
| 5 · Evidencia | Recuperados EN 5.2, 5.9 y 5.11 y la invitación bilingüe. Retirado el párrafo de Rust | Dos párrafos, cuatro ámbitos y ninguna atribución experimental añadida |
| 6 · Programa | Recuperados los cinco textos EN y el patrón de tres | Una fila de tres sobre 64rem, 2 + 1 centrado entre 40rem excluido y 64rem incluido, una columna hasta 40rem |
| 7 · Continuidad | Restituidos los nueve textos de cada idioma. Retirados la réplica, sus condiciones y avisos temporales | Aprende, Experimenta y Conecta con el mismo patrón de tres y superficie suave |
| IA 8.13 | Métodos y evidencia expresan profundización. Conecta expresa participación | No hay destinos bilingües verificados para estas cinco invitaciones. Se conserva el texto literal con flecha en párrafos sin estilo de enlace, clic, rol de enlace ni parada de teclado. No se usa Home como sustituto |
| Sistema común | Se añade el salto al contenido en SiteLayout antes de Header. El foco pasa al main y Tab continúa en el primer enlace del contenido | 18 recorridos en las seis rutas. Se mantienen selector, navegación, contenedor de Investiga, Header, Footer, identidad, tipografía y activos |

## Comparación visual

| Idioma | 1440 × 900 | 768 × 1024 | 390 × 844 |
|---|---|---|---|
| ES | [Antes](antes/es1440.png) · [Después](despues/es1440.png) | [Antes](antes/es768.png) · [Después](despues/es768.png) | [Antes](antes/es390.png) · [Después](despues/es390.png) |
| EN | [Antes](antes/en1440.png) · [Después](despues/en1440.png) | [Antes](antes/en768.png) · [Después](despues/en768.png) | [Antes](antes/en390.png) · [Después](despues/en390.png) |

[Comparación de 18 pares](visual.txt). Cada fila contiene el nombre, igualdad de página completa, cabecera, pie aislado y geometría relativa del pie, seguidas de SHA-256 de página anterior, página posterior y pie posterior. Las 12 capturas completas de Home y Explora son idénticas. Las seis de Investiga cambian con el manuscrito y la composición autorizada. Las 18 cabeceras y los 18 pies coinciden. Para el pie se midió primero la página intacta. Después se aisló a origen vertical común para evitar artefactos de rasterización.

Las capturas de Investiga se reprodujeron dos veces con idénticos resultados. La captura histórica ES de 1440 en 8d5bacc7 tiene una línea menos en la descripción del pie que la recompilación de ese mismo commit. La diferencia se localizó en 3722 píxeles de esa descripción. La base recompilada y el correctivo muestran la misma distribución en el pie. Se conserva el original histórico para revisión.

[Reflujo](reflujo.txt). Las 80 mediciones combinan 20 anchos de 320 a 1440 px, dos idiomas y fuente raíz al 100 % y al 200 %. Se registran ruta, ancho solicitado, porcentaje, ancho efectivo, exceso horizontal, desviación de la proporción 2 a 1 del Hero, disposición, filas de los cuatro grupos y centrado de últimas filas. Se midió tras estabilizar el viewport y cargar las fuentes. No se observó desbordamiento de página. Se comprobaron ambos lados de 384, 640, 768, 850 y 1024 px.

[Zoom equivalente](zoom.txt) sobre 1280 × 960 con viewport CSS de 640 × 480 a escala 2 y 320 × 240 a escala 4. El salto se ve al enfocar, conduce a main y Tab llega al CTA. [Foco ES](es-skip-4.png) y [foco EN](en-skip-4.png). Esta simulación requiere contraste humano con zoom nativo.

## Validación y límites

- PASS · Node 24.22.3, dependencias fijadas sin cambios. npm run validate terminó con tipado sin errores, avisos ni sugerencias, ESLint y Prettier conformes, 20 pruebas unitarias superadas y siete páginas generadas. Persisten los avisos de colecciones Starlight ausentes y sitemap sin site. Una segunda compilación produjo el mismo dist.
- WebKit 27.2 · [Resultados por caso](webkit.txt). 267 casos distintos, 249 aplicables con último resultado favorable y 18 exclusiones preexistentes por viewport. Primera pasada de 261 casos con 241 favorables, 18 omitidos y dos fallos A05 de escritorio y tableta. La expectativa antigua situaba el monograma en la primera tabulación. Se comprueba ahora el salto primero y se mantienen las comprobaciones del monograma en la segunda. A05 repetida satisfactoriamente en los tres tamaños. Se añadieron y ejecutaron aparte seis pruebas de literalidad. El total consolidado incluye esas repeticiones y pruebas adicionales. No se repitió la suite completa en una sola pasada.
- Chromium 159 · BLOQUEADO antes de crear la página. El arranque con chromiumSandbox activo informa «No usable sandbox!».
- Firefox 159 · BLOQUEADO en browser.newPage con «Target crashed» y errores de escritura EROFS en /proc/self/uid_map. Se mantienen las protecciones. No se contabilizan casos aprobados en estos dos motores.
- Pendiente de revisión independiente por Dirección. Comparar jerarquía, reflujo, cierre, lectura de leyendas, comprensión de invitaciones no interactivas y equivalencia ES/EN. Revisar el salto y los diagramas con lector de pantalla, contraste, teclado y zoom nativo. Completar Chromium y Firefox en un host compatible. Los resultados automáticos no certifican WCAG ni implican aceptación.
- Sin ejecución de Actions, integración, despliegue o modificación de main. Clasificación de entrega para la rama técnica de GitHub limitada a fuentes web, pruebas, documentos y capturas sin credenciales ni datos de usuarios. La lectura administrativa de webhooks devolvió 403. Se aplica el protocolo de continuidad con revisión de permisos, reglas, disparadores y actividad de la rama.

## Reproducción

Verificar desde la raíz con `sha256sum -c 06_WEB/development/work-packages/PT1.3-COR-001/SHA256SUMS`. Consultar `git show -s --format='%H %T %P'` y `git diff --stat 8d5bacc713b8fa7097f48da3e82d1a112663291a HEAD`.

En un entorno compatible con las dependencias de navegador, desde web:

```sh
npm ci --no-audit --no-fund
npm run validate
npx playwright install chromium firefox webkit
npx playwright test --project='webkit-*'
npx playwright test --project='chromium-*'
npx playwright test --project='firefox-*'
```

La validación local usó el WebKit de Playwright con bibliotecas Debian en el espacio de trabajo y servidor estático de dist. Para comparar, construir por separado la base y el candidato, servirlos en bucle local y visitar /, /en/, /explora/, /en/explore/, /investiga/ y /en/investigate/. Capturar página completa a escala 1 con movimiento reducido, fuentes e imágenes cargadas, en las tres ventanas indicadas. Comparar hashes de PNG y revisar las diferencias visibles. Las pruebas de navegación y accesibilidad están en web/tests.
