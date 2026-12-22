# R2-FID-008 · Acta de aceptación R6 y cierre de Puerta 2

**Fecha:** 2026-12-22 (Europe/Madrid). **Autoridad:** Dirección TGCV Web.

**Decisión expresa:** «Aceptado R6 y autorizada la integración».

## Alcance y dictamen

Aceptación de R6 del Demostrador Integrado TGCV y autorización de integración en `web/integration-current-001`. Puerta 2 cerrada, con validación técnica acumulada y revisión humana favorables. No implica publicación, modificación de main, cierre de todos los WP de F4 ni aceptación de una guía aún no elaborada.

- [Acta R2-FID-007](https://github.com/jcarmonabastida-pixel/TGCV/blob/0955f1ff360b4a6c6877ca4f6e4acee6ec1b11ea/qa/pt4-r6-conformidad/ACTA-FID-007.md) y [matriz de 19 hallazgos](https://github.com/jcarmonabastida-pixel/TGCV/blob/0955f1ff360b4a6c6877ca4f6e4acee6ec1b11ea/qa/pt4-r6-conformidad/MATRIZ-FID-007.md).
- Revisión humana de Dirección: rutas intermedias y candidatas completas, intervención y retorno de foco, traza y resultado sintético, guardado parcial A8, modelo contextual e inspector, Evaluar/A5/A7, indicadores y perspectiva, escritorio/tableta/móvil, persistencia y recuperación de caso propio. Tres refinamientos localizados posteriores, más nombre accesible A→C, incorporados al SHA técnico de entrega `df9bb2a4efaa87e5c884ef22c2654289a1108511`.
- Candidato aceptado e integrado: `3f0bf2b6e4d4dbb86af590b2f61066065fd77522`. Respecto de df9bb2a4, únicamente se modificaron el workflow y se añadieron los dos archivos de QA R2-FID-008; árbol web idéntico.

## Evidencias acumuladas y trazabilidad

| Run | Resultado y alcance |
|---|---|
| [51033398155](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/51033398155) | 39 unitarias y 12 recorridos Chromium focalizados; expediente de 27 pares visuales |
| [51047824871](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/51047824871) | Q28 6/6 Chromium y 6/6 WebKit, comparación R4, Q20 y aislamiento legal; fallo del antiguo oráculo de recuperación (no PASS global) |
| [51047830149](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/51047830149) | Firefox 257 E2E PASS, 3 fallos del oráculo previo de recuperación; Q28 2/6 PASS, 4 Page crashed durante axe; candidato padre dc58c08 |
| [51048859740](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/51048859740) | Recuperación 9/9 PASS en tres motores/tamaños sobre df9bb2a4; 376 salidas del libro ES/EN en PREVIEW_ONLY |
| [51056132193](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/51056132193) | Q28 Firefox 6/6 PASS sobre 3f0bf2b en 33,4 s; identidad exacta y previsualización aislada verificadas; únicamente job firefox-q28 ejecutado |

El resultado Q28 acumulado es 18/18 PASS. No se convierte retroactivamente en PASS global ningún run fallido/cancelado. Los fallos de recuperación y Q28 se resolvieron mediante comprobaciones focalizadas; no se repitieron baterías innecesarias.

R2-FID-008: fallo nativo reproducido en Playwright 1.65.2 / Firefox build 1572 (SIGSEGV, headless y headed); solución local y alojada 6/6 PASS con Playwright 1.66.1 / Firefox build 1589. [Diagnóstico y patch aislado](https://github.com/jcarmonabastida-pixel/TGCV/tree/3f0bf2b6e4d4dbb86af590b2f61066065fd77522/qa/pt4-r6-conformidad/firefox-q28). El workflow mantiene las dependencias comunes y el contrato de Chromium, aplicando el patch de Playwright solo a la copia de prueba Q28 Firefox. [Artefacto alojado](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/51056132193/artifacts/17546068277) conservado por Actions con retención limitada; los seis resultados individuales se verificaron en el log. El informe local de diagnóstico y el patch permanecen en GitHub. No se afirma custodia permanente del ZIP alojado ni recuperación del expediente local no depositado de Codex.

## Integración ejecutada y verificada

- Rama receptora antes: `web/integration-current-001` → `6bf4f7639a2c7d01780dc3b5b54bf7dd232f06ee`.
- Comparación: base antecesora del candidato, 83 commits por delante y 0 por detrás.
- Fast-forward sin force, sin merge adicional, sin cambios de contenido ni borrado de ramas.
- Rama receptora después y rama R6: ambas `3f0bf2b6e4d4dbb86af590b2f61066065fd77522`, verificadas remotamente.
- `main` intacta: `d717c36831c7a203ec7cdc15c79bc23351f36e63` antes y después.

Se mantiene la evidencia técnica del candidato por identidad de commit; no se requiere repetir QA por el fast-forward. La actualización general de Playwright queda fuera de este alcance.

## Siguiente actuación

Elaborar la guía de uso ES/EN, integrarla en Starlight y habilitar los CTA correspondientes. Validar de manera focalizada los cambios de guía y navegación; reconciliar los WP y TRACK al cierre correspondiente. Aplicar DEC-WEB-GOV-004 (validación asíncrona y supervisión por Dirección). No se autoriza publicación a main mediante esta acta.

## Reconciliación de cierre PT4.7 / PT4.9 / PT4.10 · 2026-12-22

Dirección indica, tras la aceptación de R6 y de la guía bilingüe y su integración definitiva: «El demostrador ya está implementado e integrado por lo que habría que aceptarlas y cerrarlas». La petición se aplica a los tres WP de implementación que seguían en Autorizado únicamente por falta de conciliación administrativa.

| WP | Objeto acreditado | Dictamen |
|---|---|---|
| PT4.7 | Motor Full Chain adaptado y pruebas, conforme al alcance R6 y la evidencia acumulada de esta acta | Aceptado y cerrado; integrado |
| PT4.9 | Interfaz unificada Full Chain + VALUE: seis instrumentos, expediente, experiencias y persistencia; revisión humana y correctivos R6 | Aceptado y cerrado; integrado |
| PT4.10 | Demostrador montado en Experimenta ES/EN, integrado por fast-forward; CTA, guía y refinamiento tipográfico posteriores aceptados | Aceptado y cerrado; integrado |

Se mantiene el alcance y las reservas de las actas anteriores: no certificación general WCAG, límites científicos y de simulación, custodia incompleta de determinados artefactos temporales, mejora editorial no bloqueante de notación matemática. No se repiten pruebas ni se afirma PASS de ejecuciones fallidas. El SHA de la rama consolidada es `cc7a619746626fa142627fc7774f57032315dd12`; incluye R6 y las mejoras aprobadas de PT4.11 / PT2.7. [Acta de aceptación posterior](https://github.com/jcarmonabastida-pixel/TGCV/commit/dc60cac8f278354afbfb3bf900ba0dadcf6a8113). `main` y la publicación quedan fuera.

Con esta conciliación no quedan WP de F4 abiertos; se conservan las reservas de sus paquetes previos (incluido Playground). Próximos WP formales: PT2.8 (aceptación integrada SP2), PT5.1 (validación y acta final de candidata). Dirección propone añadir dos o tres lecturas iniciales ES/EN en Aprende antes del cierre final; selección y alcance editorial pendientes de concretar, sin introducir WP adicionales ni atribuir aprobación a textos aún no elaborados.
