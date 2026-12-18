# TGCV — Contrato de validación de navegadores

## 1. Finalidad

Este contrato define cómo se comprueba la web en navegadores reales mediante GitHub Actions, sin depender de que Playwright funcione dentro de Codex Cloud. La unidad de validación es un candidato Git identificado por SHA, con alcance de pruebas y lanzamiento expresamente autorizados.

La ejecución histórica de diciembre acreditó la capacidad del runner con tres motores. No acredita por anticipado las páginas ni las suites de futuros paquetes. Antes de un nuevo despacho deben verificarse la disponibilidad del workflow, las suites E2E y axe y los permisos aplicables.

## 2. Workflow y modos de prueba

El workflow de referencia es `.github/workflows/tgcv-web-browser-validation.yml`, cuyo blob auditado fue `29a1e220082fc8131916c68f241b215b72f16c30`. Es una referencia histórica, **no una afirmación de que el archivo esté actualmente habilitado en la rama de integración**.

El contrato operativo utiliza Ubuntu 24.04, `workflow_dispatch` y permisos `contents: read`. Recibe la rama candidata, el SHA completo y una modalidad autorizada. En la [referencia vigente](https://github.com/jcarmonabastida-pixel/TGCV/blob/e7c7c3337795b68ace61e879ecf942b4b6499bc7/.github/workflows/tgcv-web-browser-validation.yml) están disponibles `e2e`, `a11y`, `full`, `foundations`, `moi`, `book`, `cta`, `conecta` y `conecta-limites`. Comprueba rama/SHA y no introduce entradas externas en comandos de shell; en `book`, `cta`, `conecta` y `conecta-limites` exige también que el SHA del workflow coincida con el candidato.

La modalidad `book` ejecuta la regresión integrada con Libro ES/EN generado de forma determinista en preview aislada. `cta` prepara esa misma web integrada, limita E2E a navegación, copy, destinos, teclado, alineación y tipografía de Home, Explora, Investiga y Aprende, y axe a esas cuatro páginas; no ejecuta la batería general ni las unitarias de `full`/`book`. La decisión [DEC-WEB-CTA-EXPERIMENTA-001](../work-packages/EXEC-002/DEC-WEB-CTA-EXPERIMENTA-001.md) acredita la modalidad focalizada, no una dispensa de regresión integral para futuros cambios de mayor alcance.

Para PT1.6, el [workflow candidato](https://github.com/jcarmonabastida-pixel/TGCV/blob/0ea1d0c0fc186d77f92b2ed9725d222ba45e028b/.github/workflows/tgcv-web-browser-validation.yml) añadió `conecta` en `web/pt1-6-conecta-001`, incorporado a integración al cierre PT1.6. Exige coincidencia del SHA de workflow y candidato, prepara la misma preview aislada del Libro, ejecuta el contrato unitario de destinos una vez y las suites focalizadas de Conecta, rutas, teclado, footer y accesibilidad de superficies compartidas; conserva la matriz y sandbox. Véase [PT1.6-QA-001](../work-packages/EXEC-002/PT1.6.md). Su preparación no autoriza el despacho, no sustituye la regresión integral y no modifica otros modos.

La corrección [PT1.6-QA-COR-001](../work-packages/EXEC-002/PT1.6.md) incorpora en el [candidato](https://github.com/jcarmonabastida-pixel/TGCV/blob/e7c7c3337795b68ace61e879ecf942b4b6499bc7/.github/workflows/tgcv-web-browser-validation.yml) el modo `conecta-limites`. Conserva preview, SHA, matriz e informes de `conecta`, pero selecciona solo los 18 escenarios previamente fallidos de copy/Hero/iconografía/límites ES/EN. No repite las auditorías ni las pruebas favorables del run 50374253147 por identidad comprobada de la implementación y resto de pruebas. Esta excepción focalizada se ejecutó y reconcilió al [cerrar PT1.6](../work-packages/EXEC-002/PT1.6-CLOSE-001.md) (18 PASS en el run 50412233496); no es una dispensa de QA de otros cambios. Nuevos despachos requieren autorización.

La ejecución instala las dependencias con el lockfile, configura Playwright con Chromium, Firefox y WebKit, y ejecuta `npm run test:e2e` y/o `npm run test:a11y` conforme al modo y la cobertura presente. La matriz objetivo combina los tres motores con escritorio (1440×900), tableta (768×1024) y móvil (390×844) cuando sea aplicable. Las exclusiones deben documentarse.

## 3. Aislamiento y preparación

La seguridad del navegador forma parte de la aceptación. Chromium debe funcionar con sandbox efectivo; está prohibido utilizar `--no-sandbox` o degradar las protecciones para obtener un resultado favorable.

En el candidato histórico, `.github/scripts/tgcv-chromium-sandbox.sh` comprobaba permisos de los directorios permitidos, hashes y binarios, preparaba el perfil temporal de AppArmor asociado a la ruta exacta y limpiaba perfil y staging al terminar. La sonda `.github/scripts/tgcv-chromium-probe.mjs` verificaba aislamiento cuando se requería recalificación.

Estas rutas y controles deben comprobarse en el candidato nuevo antes de reutilizarlos. Si cambia Playwright, se revisan versión, revisiones de navegador e integridad antes de declarar la equivalencia del entorno.

## 4. Pruebas y accesibilidad

La suite funcional verifica navegación, interacciones, cambios de idioma, estados y ausencia de errores en las vistas correspondientes. La accesibilidad combina axe-core con inspección de nombres accesibles, teclado, foco visible, contraste y lectura comprensible.

La suite de referencia incluía comprobación de DOM, menú móvil, control positivo de infracción accesible y restauración del DOM. El control de defecto se realiza en un fixture, **nunca modificando producción para introducir un error**.

El objetivo es WCAG 2.2 AA. Los resultados automáticos no certifican por sí solos la conformidad; las revisiones manuales siguen siendo necesarias. No se declaran superadas las pruebas que faltan, se omiten o se bloquean.

## 5. Informes y realimentación

El revisor recupera run, intento, SHA, alcance, errores, exclusiones, capturas, trazas e informes de la ejecución. Los resultados se clasifican como PASS, FAIL, BLOCKED o NOT RUN. Los artefactos se preservan conforme a la política de retención y custodia, sin exponer datos restringidos.

Los fallos se trasladan a Codex Cloud mediante revisión humana. Codex corrige dentro del paquete autorizado y solicita revalidación; el permiso de una ejecución no se extiende automáticamente a sus reintentos.

El circuito de corrección autónoma está congelado. Este documento no autoriza la creación o activación de workflows, gastos, secretos, cambios en `main` ni despachos de Actions.