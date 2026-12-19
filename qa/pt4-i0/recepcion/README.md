# Recepción técnica del Demostrador Integrado TGCV

Candidato PT4.7, PT4.9 y PT4.10. Rama `web/pt4-demostrador-integrado-v06`.
SHA de producto sometido a QA `72bc8f497c3c15d992c6c64c53c676d42ba892e2`.
Árbol web `7f169f0cc3d69a808e45dbb2d45149ccee1ddbf7`.
Base `6bf4f7639a2c7d01780dc3b5b54bf7dd232f06ee`. Mandato v0.6 en `b8aef4232a40bc27c0d13649aa9d4350ec44d74b`.

[Diff del producto](https://github.com/jcarmonabastida-pixel/TGCV/compare/6bf4f7639a2c7d01780dc3b5b54bf7dd232f06ee...72bc8f497c3c15d992c6c64c53c676d42ba892e2) · [Run de recepción](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50516583806) · [Admisión I0](../README.md)

## Incrementos

| Incremento | Trabajo incorporado | Commit |
|---|---|---|
| I0 | Fuentes fijadas, manifiesto de 71 archivos, inventarios, ensayo diferencial histórico y decisión de Dirección | `8e004b03` |
| I1 | Motor operativo sin DOM, alcanzabilidad exhaustiva, correspondencias, ranking, trazas, paquetes y adaptadores de replay | `1d6c8d6b`, `fd45f53e`, `cd3303af` |
| I2 | Store y coordinador únicos, 35 operaciones lógicas, revisiones y guardado transaccional local | `fd45f53e`, `cd3303af` |
| I3 | Modelizar, Experimentar y Explorar, con grafos, variantes, cálculos separados y diez etapas Full Chain | `acc35363`, `cd3303af`, `72bc8f49` |
| I4 | Evaluar, Realizar y Valorar, con comparación contextual, simulación y registro separado de realización | `fd45f53e`, `acc35363` |
| I5 | ALIGN, seis fases VALUE, cinco vistas VSM, A1–A8, evidencia transversal, G0–G6 y renovación | `fd45f53e`, `acc35363`, `cd3303af` |
| I6 | Diamond y CLINIC-001 con procedencia fija, y sesión para caso propio o importado | `acc35363` |
| I7 | Isla de carga diferida en Experimenta ES/EN, temas y cabecera L1 compartida en el único Astro | `acc35363`, `cd3303af`, `6dd73372`, `3974b15c` |
| I8 | Pruebas unitarias, oráculos, regresión, capturas, revisión accesible y expediente trazable | `c9551e75`, `cd3303af`, `6dd73372` y este expediente |

Se reutilizaron el motor y los contratos históricos y el sistema visual del Astro existente. La isla utiliza componentes Astro y JavaScript del proyecto. PT4.6 planteaba Svelte como propuesta. Esta elección evitó un framework adicional y conserva la separación entre presentación, aplicación, dominio e infraestructura. La referencia Python se ejecuta en QA y el producto funciona sin backend obligatorio. IndexedDB guarda cada snapshot y su referencia de revisión de forma transaccional. El encabezado compartido conserva los blobs L1 `89d32e1a99f03792a843d0d018265d4f6b202310` y `12dc400e6a0472689983eeac54d74ad89f2eaf43` de la fuente fija `209a48e2abae61c3faabf802959e6291f3acfd86`.

## Recepción y reservas

| WP | Estado técnico de la entrega | Reserva principal |
|---|---|---|
| PT4.7 | Motor y contratos en rama candidata. Concordancia independiente del perfil operativo mediante el fixture temporal y replay demostrado para los fixtures identificados de perfiles 1/2 y formatos navegador v001/v002. | Compatibilidad fuera de las combinaciones probadas y batería histórica íntegra de navegador pendientes. FC10 diferida. |
| PT4.9 | Workspace integrado, seis instrumentos, modos, ciclo VALUE y expedientes versionados. La ejecución computacional genera una traza y la realización efectiva requiere una autorización registrada. | Falta evidencia individual para parte del catálogo de requisitos, cobertura completa de interacciones y revisión humana accesible. |
| PT4.10 | Montaje ES/EN compilado y probado en Experimenta. GitHub Actions ejercitó Chromium, Firefox y WebKit. Identidad compartida verificada por hashes. | Comparación de latencia de navegador contra la base y control jurídico final pendientes. La comparación estática sí está recogida en Q31. |

**PEND-QA.** La matriz conserva los 254 requisitos, las 40 capacidades y Q01–Q32. La evidencia individual da PASS a 26 requisitos, 20 capacidades y 20 grupos QA. Quedan 228 requisitos, 19 capacidades y 12 grupos sin cobertura completa. FC10 figura como diferida. Un grupo verde o un vínculo documental no equivale a evidencia individual para todos sus IDs. El campo NOT RUN conserva las aserciones sin evidencia individual suficiente. La matriz heredada mantiene los vínculos originales y deja explícito el grado de suficiencia de sus asociaciones. El delta de 13 propuestas se incorpora como complemento trazable y sus efectos siguen sujetos a evidencia por ID. Véase [dictamen sobre el delta](delta.md). CAS05 conserva Q24 como vínculo adicional propuesto.

**PEND-ACC.** Q28 incluye ejecución automática y pruebas de teclado reales bajo Playwright. La revisión humana cubre lector de pantalla, orden de foco en tareas completas, contraste en estados límite, reflow con zoom y objetivos táctiles. El aviso `aria-prohibited-attr` observado en la revisión anterior correspondía al contenedor del workspace. Se sustituyó por una región semántica y se añadió una aserción específica. Los seis informes axe de Chromium del SHA final no registraron violaciones ni observaciones incompletas en el área del demostrador. La conformidad integral WCAG queda pendiente.

**PEND-SEM.** El perfil 3 operativo usa la alcanzabilidad exhaustiva exigida por el oráculo, independiente de la enumeración acotada. Los perfiles 1/2 se reservan al replay con adaptadores identificados. El significado de `PASS` en la referencia Python y el estado `COMPLETED` del ciclo de vida están trazados. CLINIC-001 es ficticio, conserva su procedencia y su formalización de referencia sigue pendiente. Los cálculos y las valoraciones no se emplean como prueba de causalidad o valor construido en un sistema real.

El expediente se entrega a Dirección para recepción. PT4.11 conserva guía y aceptación funcional. PT2.7 y PT5.1 permanecen separados. Main, TRACK y Playground se conservaron. La web no se publicó y los WP quedan sin aceptación.

## Matrices y evidencias

- [254 requisitos](requisitos.csv), [141 controles heredados](suficiencia-heredada.csv), [40 capacidades Full Chain](capacidades.csv) y [32 grupos de QA](grupos-qa.csv).
- [Datos del run exacto](evidencias/actions-50516583806.json), [metadatos y huellas de los ZIP](evidencias/artefactos-actions.json), [24 capturas Chromium ES/EN y temas](evidencias/q27-capturas.sha256), [resumen de axe](evidencias/q28-axe-resumen.json) y [mediciones de navegador](evidencias/q31-navegador.json).
- [Comparación estática](evidencias/q31-build.json), [concordancia independiente](evidencias/concordancia.log), [fixtures históricos reproducidos](evidencias/fixtures-browser.log), [controles adicionales](evidencias/qa-adicional.log) y [recuperación remota](evidencias/recuperacion-remota.txt).
- Capturas permanentes de muestra en [español, claro, 1440 px](capturas/pt4-es-light-1440.png) e [inglés, oscuro, 390 px](capturas/pt4-en-dark-390.png). El conjunto completo está en el [artefacto Chromium](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50516583806/artifacts/17320539002).
- [Huellas del expediente](manifest.sha256). Los informes completos, logs y capturas están en el run de GitHub Actions. El manifiesto de artefactos registra su caducidad.

Q31 compara builds ES/EN reproducidos con el mismo lockfile y entorno. Los HTML de Home coinciden byte a byte. El código de arranque de Experimenta es independiente de los activos cargados al abrir el workspace y al requerir un adaptador histórico. El arranque de Experimenta ocupa 667 B comprimidos y el workspace se carga aparte con 40 197 B comprimidos. El navegador registra tiempos y transferencia del candidato como mediciones de laboratorio sin umbrales de aprobación.

## Reproducción

```sh
git fetch --no-tags origin \
  refs/heads/web/integration-current-001:refs/remotes/origin/web/integration-current-001 \
  refs/heads/strategy/tgcv-web-master:refs/remotes/origin/strategy/tgcv-web-master \
  refs/heads/web/pt4-demostrador-integrado-v06:refs/remotes/origin/web/pt4-demostrador-integrado-v06
git worktree add --detach /ruta/de/trabajo/tgcv-pt4 72bc8f497c3c15d992c6c64c53c676d42ba892e2
cd /ruta/de/trabajo/tgcv-pt4
(cd web && npm ci --engine-strict --strict-peer-deps --include=optional && npm run check && npm run test && npm run build)
node qa/pt4-i0/candidate-concordance.mjs
node qa/pt4-i0/browser-fixtures.mjs
```

En el HEAD de la rama de entrega se incluyen los scripts de expediente. Ejecutar `node qa/pt4-i0/additional-qa.mjs`, `PYTHONDONTWRITEBYTECODE=1 python3 qa/pt4-i0/recepcion.py /ruta/escribible/matrices --candidate-sha 72bc8f497c3c15d992c6c64c53c676d42ba892e2 --browser-run 50516583806` y `(cd qa/pt4-i0/recepcion && sha256sum -c manifest.sha256)`.

El workflow autorizado es `TGCV Web Browser Validation`, modo `pt4`, sobre el SHA exacto y la rama candidata. El workflow verifica que el SHA que contiene su definición coincida con el candidato. El commit posterior de expediente conserva el mismo árbol `web/`, el mismo workflow y las pruebas.

La base ya presentaba 140 errores de ESLint en la validación global. Los módulos y pruebas nuevos se verificaron con lint focalizado. Se usaron `astro check`, Vitest, Astro build y GitHub Actions por separado. El candidato registró cero errores de tipos, 54/54 pruebas Vitest, 122/122 pruebas MOI y 74 páginas compiladas. El lint del código de demostrador y de sus pruebas pasó.

## Consumo y continuidad

Dirección confirmó un único paquete adicional de 500 créditos. La sesión no expuso consumo efectivo ni saldo. No hubo compras ni recargas. Tras I0–I2 se recalibró la distribución del esfuerzo hacia compatibilidad, pruebas de navegador y recepción. El motor y el sitio se reutilizaron, desplazando el riesgo de reimplementación hacia el replay legado y las pruebas de caja negra. Los 465 créditos de referencia y el objetivo de planificación de 600 se conservan como estimaciones de origen, sin inferir un saldo ni una tasa de consumo. Dirección elevó el razonamiento a Alto con velocidad estándar durante la revisión focalizada.

La continuación se inicia desde el SHA probado y las filas marcadas NOT RUN, con prioridad para revisión humana Q28, casos adversariales Q23/Q24, regresión histórica Q30, pruebas integradas de cada instrumento y comparación temporal Q31. Las reservas funcionales se conservan para PT4.11.
