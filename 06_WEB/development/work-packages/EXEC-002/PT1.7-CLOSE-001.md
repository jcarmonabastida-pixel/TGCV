# PT1.7-CLOSE-001 · Aceptación de SP1 y cierre de F1 con reservas

**Fecha:** 2026-12-19. Dirección declara: «Confirmo las cinco comprobaciones humanas. Acepto PT1.7 y autorizo el cierre de F1 con las reservas delimitadas y la sincronización de TRACK.» Alcance: [PT1.7-REVIEW-001](PT1.7-REVIEW-001.md), [catálogo de WP](../../TGCV_WEB_WORK_PACKAGES.md) y [criterios de aceptación](../../TGCV_WEB_ACCEPTANCE_CRITERIA.md). No equivale a aprobación de producción, autorización jurídica, activación de contacto ni autorización de nuevos paquetes.

## Base técnica e integración

Candidato final [f9dc540a752c38e58d23e603a5d50d0d6d78eb45](https://github.com/jcarmonabastida-pixel/TGCV/commit/f9dc540a752c38e58d23e603a5d50d0d6d78eb45) (web/pt1-7-review-001). Integración vigente anterior 897bb8db81cfeef6b519501a90b525fb77009fa9; API GitHub confirma candidato 10 commits por delante, cero por detrás, exactamente siete archivos: workflow, componente ParticipationEcosystem, página Explora, test Home E2E, test Conecta axe y dos tests F1 (E2E y axe). Se ejecutó fast-forward con SHA esperado y sin forzar a web/integration-current-001: comparación posterior idéntica (SHA final f9dc540a752c38e58d23e603a5d50d0d6d78eb45). No se modifica main; consulta de Actions por push en ese SHA sin ejecuciones. No se repiten suites ni se alteran dependencias, lockfile, contenidos científicos, Libro/MOI ni puertas de disponibilidad.

## Evidencias y límites

| Evidencia | Resultado | Alcance / reserva |
|---|---|---|
| Run [50446520063](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50446520063), SHA 3f5dea7c093fe54f120d36309087bfd46497a61c | 1.049 PASS; 37 FAIL; 48 SKIP previstos | 18 contraste real Explora, 18 aserción desactualizada Home footer, 1 cancelación Firefox en el observador de navegación. Resultado histórico preservado. |
| COR-001 [50448096904](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50448096904), SHA 9977fccecfb4f0b35b4ec016628c33de3c71d5a2 | 180/180 PASS | 108 transversales, 36 axe Explora/Explore, 18 Home, 18 PT1.2. Recupera los 37 fallos anteriores y comprueba ausencia de regresiones en su ámbito. [Evidencia analítica](PT1.7-COR-001-EVIDENCE.json). |
| COR-002 [50449297504](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50449297504), SHA final | 36/36 PASS | Conecta ES/EN y ambos temas, tres motores/tres tamaños. 36 snapshots muestran strong: TG CV; cero violations y cero incomplete aria-prohibited-attr, 36 incomplete color-contrast por símbolos no textuales. [Evidencia](PT1.7-COR-002-EVIDENCE.json). |
| SEO/rendimiento de laboratorio | 108 observaciones, 12 rutas/9 proyectos; títulos, H1, descripción y alternates ES/EN verificados | Load 37–222 ms, máximos de transferencia inicial 672.628 bytes en bucle local; sin umbrales de aprobación, sin CWV de campo; canonical absoluto, dominio e indexación pendientes de F5. |
| Revisión humana final | Dirección confirma H1–H5 (cinco comprobaciones) | Coherencia visual/navegación, equivalencia ES/EN, temas y legibilidad, responsive/teclado, límites funcionales y de publicación. La preview editorial con dev permite Libro y legal; la compilación ordinaria permite Pagefind y excluye legal. Dirección confirmó las cinco tras explicitar esa separación. No se reclama contraste instrumental completo ni certificación WCAG. |

No sumar ejecuciones solapadas ni atribuir pruebas previas al SHA posterior. Las 48 omisiones son las previstas del run inicial, no casos fallidos ni superados. Conservación de QA anterior por WP y de las reservas correspondientes.

## Dictamen

| WP F1 | Aceptación | Integración |
|---|---|---|
| PT1.1 | Aceptado y cerrado, con reservas anteriores | Integrada en rama vigente |
| PT1.2 | Aceptación definitiva conservada | Integrada en rama vigente |
| PT1.3 | Aceptación definitiva conservada | Integrada en rama vigente |
| PT1.4 | Aceptación definitiva conservada | Integrada en rama vigente |
| PT1.5 | Aceptación definitiva del contenedor, no del demostrador | Integrada en rama vigente |
| PT1.6 | Aceptado y cerrado, contacto inactivo | Integrada en rama vigente |
| PT1.7 | Aceptado y cerrado con reservas, cierre WP/SP1 | Integrada en rama vigente |

F1/SP1: **7/7 WP aceptados y cerrados**, no reapertura de aceptaciones parciales. Reconciliar en TRACK la dimensión integración de PT1.1–PT1.5 (históricamente rama aislada), actualizar la próxima actuación de PT1.6 (guía PT2.5 y corpus PT2.6 ya cerrados, contacto inactivo) y registrar transición PT1.7 En QA → Aceptado y cerrado con reservas, WP, Integrada. No crear un WP de fase ni inventar fechas u horas. La integración acreditada se refiere solo a web/integration-current-001 y no a main o despliegue. Mantener sin cambios los estados ajenos a F1.

## Reservas trasladadas y dependencias

- Accesibilidad: mantener incompletos de contraste que no determinó axe (símbolos, solapamientos, imágenes y diagramas), verificación instrumental/manual de contrastes no acreditados, lector real, revisión WCAG, zoom 400 % y dispositivos físicos; A8/A9/A10/A13 de PT4.3 (comprensión humana y cinco participantes por idioma), reservas de QA previas. La confirmación humana de F1 no sustituye pruebas con tecnologías asistivas o participantes ni certifica WCAG.
- SEO/rendimiento: origen oficial, canonical/hreflang absolutos, sitemap, indexación, medidas de producción y presupuestos de rendimiento/CWV en F5. La observación local no fija umbrales ni predice rendimiento real.
- PT2.4: Libro Parte I preview-only, fuente editorial fijada, promoción y publicación independientes; Partes II/III fuera del alcance.
- F3: reservas científicas y de derechos previas, no se reabren. PT2.6: R02–R09 permanecen; legal ES/EN draft/dev-only, excluido del build ordinario y del índice de búsqueda de producción, enlace jurídico y revisión independiente; contacto permanece inactivo. No se altera el gate de publicación.
- F4: Experimenta es contenedor; no se declara Demostrador Integrado operativo ni guía definitiva aceptada. Implementación/aceptación PT4.7/4.9/4.10/4.11, con admisión y prerrequisitos propios; PT2.7 depende de demostrador operativo aceptado, PT2.8 informe integrado SP2 en su hito. F5 reserva la candidata privada y cierre integrado; producción exige previamente el demostrador operativo y resolución de reservas jurídicas y técnicas.
- No se asignan horas o gasto no acreditados ni se consumen créditos adicionales Codex Cloud. Cierre SP1 no autoriza nuevos despachos, main, contacto, despliegue o publicación.

Siguiente: priorizar admisión de la implementación F4 conforme a autorización y reservas existentes, sin nuevo lanzamiento por este cierre; PT2.7 y PT2.8 se mantienen pendientes hasta sus dependencias. Sincronizar TRACK conforme a DEC-WEB-TRACK-007 (cuatro productos atómicos y comprobación remota), registrar corte al terminar.

## Sincronización canónica TRACK y comprobación en línea

[Commit atómico 597d7209b229c79a3acc245751c57c013b6c52e8](https://github.com/jcarmonabastida-pixel/TGCV/commit/597d7209b229c79a3acc245751c57c013b6c52e8), exactamente los cuatro productos, conforme a DEC-WEB-TRACK-007. Base 46 WP / 166 registros, 7 nuevos eventos (PT1.1–5 integración; PT1.6 actuación actualizada; PT1.7 aceptación y cierre); resultado 46 WP / 173 registros. Se ejecutó track.py check antes y después de apply en reproducción limpia del mismo SHA remoto (blobs íntegros por Git hash-object), con huella de histórico fijada; prefijo íntegro, sólo PT1.1–PT1.7 modificados en estado, sin cambios de otros WP. Publicación de los cuatro productos en un único commit Git por API con SHA esperado y fast-forward, sin forzar; recuperación independiente de los cinco archivos (track.py más cuatro productos) del nuevo SHA, check PASS y comparación exacta byte a byte con los productos locales.

| Producto | SHA-256 |
|---|---|
| WP-HISTORY.csv | 0544e178a0273b3880823bbb65b3e2a3cb687c5ab250a2682c32f0156628a21f |
| WP-STATUS.csv | 66bb3497d5b8f3f27ea53a00a3da5c73a0321b842abd9d3cc829f0e3dc02ef6e |
| TGCV-WEB-TRACK-001.xlsx | e523c518240d14a094661e26d579989ea125603e858b3598d410167830e7b8bb |
| TRACK-VIEW.json | 7d10300c13848f481c6017244282750bf5f2d80b6e718778e8aef4aa94e64cf7 |

Visor público [TGCV-Tracking](https://jcarmonabastida-pixel.github.io/TGCV-Tracking/) comprobado en navegador: «Sincronizado» con revisión exacta 597d7209b229c79a3acc245751c57c013b6c52e8; 34/46 aceptados (73,9 %), 9 pendientes, 3 autorizados, cero en QA/ejecución/pendiente de aceptación/bloqueados. F0 7/7, F1 7/7, F2 6/13, F3 7/7, F4 7/11, F5 0/1. Ficha PT1.7: estado anterior En QA, Aceptado y cerrado, Con reservas, cierre WP, Integrada, 2026-12-19, asunto pendiente Sí. Histórico 173 resultados y las siete últimas entradas F1 comprobadas. Botón de descarga muestra «Huella verificada · 597d7209», además de verificación independiente del XLSX vía API. No se modificó ni redesplegó el visor, no se reescribió el histórico; sincronización completada. Cierre PT1.7/SP1/F1 acreditado con reservas; siguiente actuación conforme a dependencias, sin nueva autorización.
