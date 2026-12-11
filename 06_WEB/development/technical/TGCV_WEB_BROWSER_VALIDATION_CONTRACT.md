# TGCV — Contrato de validación de navegadores

## 1. Finalidad

Este contrato define cómo se comprueba la web en navegadores reales mediante GitHub Actions, sin depender de que Playwright funcione dentro de Codex Cloud. La unidad de validación es un candidato Git identificado por SHA, con alcance de pruebas y lanzamiento expresamente autorizados.

La ejecución histórica de diciembre acreditó la capacidad del runner con tres motores. No acredita por anticipado las páginas ni las suites de futuros paquetes. Antes de un nuevo despacho deben verificarse la disponibilidad del workflow, las suites E2E y axe y los permisos aplicables.

## 2. Workflow y modos de prueba

El workflow de referencia es `.github/workflows/tgcv-web-browser-validation.yml`, cuyo blob auditado fue `29a1e220082fc8131916c68f241b215b72f16c30`. Es una referencia histórica, **no una afirmación de que el archivo esté actualmente habilitado en la rama de integración**.

El contrato previsto utiliza Ubuntu 24.04, `workflow_dispatch` y permisos `contents: read`. Recibe la rama candidata, el SHA completo y uno de los modos `e2e`, `a11y` o `full`. Comprueba la correspondencia de rama y SHA, sin introducir entradas externas en comandos de shell.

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