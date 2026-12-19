# SP2-IE-CLOSE-002 · Aceptación y cierre de SP2-IE.2 y SP2-IE.5

**Fecha:** 2026-12-19. Dirección responde «Sí» a la propuesta explícita de aceptar y cerrar IE.2 e IE.5 con reservas, integrar selectivamente el mecanismo y sincronizar TRACK antes de abordar IE.4. [Dictamen favorable REC-003-RESULT](SP2-IE-REC-003-RESULT.md) custodiado en [e13ba83698659663d4566b9a18c453a08ae05cec](https://github.com/jcarmonabastida-pixel/TGCV/commit/e13ba83698659663d4566b9a18c453a08ae05cec). No equivale al cierre global SP2-IE ni F2.

| WP | Aceptación y cierre | Integración y alcance |
|---|---|---|
| SP2-IE.2 | Aceptado y cerrado, Con reservas, cierre WP | Mecanismo unidireccional de sincronización, manifiesto gestionado, idempotencia, equivalencia selectiva con oráculo y build autónomo. Código integrado en rama acumulativa; resultados editoriales PREVIEW_ONLY. |
| SP2-IE.5 | Aceptado y cerrado, Con reservas, cierre WP | Procedimiento permanente BE-12 aceptado e integrado documentalmente; implementación de mantenimiento y restauración en rama acumulativa, limitada al ámbito preview. Convergencia posterior PT2.8 sin extender aceptación. |

## Integración verificada

Base técnica previa `f9dc540a752c38e58d23e603a5d50d0d6d78eb45`; candidato validado `9411cc0fc454e60a597cbf3abd3ce16976698d6c` (web/sp2-ie-rec-003). Comparación independiente 1 commit delante, 0 detrás, exactamente siete archivos: workflow tgcv-web-browser-validation.yml; generate.mjs, sync.mjs, maintenance-cli.mjs, maintenance.mjs, maintenance.test.mjs y maintenance-generation.test.mjs de web/scripts/book-sync. Fast-forward no forzado con comprobación del SHA de partida de web/integration-current-001 y lectura remota posterior: rama acumulativa en [9411cc0fc454e60a597cbf3abd3ce16976698d6c](https://github.com/jcarmonabastida-pixel/TGCV/commit/9411cc0fc454e60a597cbf3abd3ce16976698d6c), exactamente el SHA validado. Sin merge adicional, cherry-pick, cambios de contenido, estilo, config Astro, lockfile, legales ni puerta de disponibilidad. No se repiten pruebas sobre árbol idéntico ni se lanza otro workflow.

## Evidencias y reservas explícitas

- [Run 50497534109](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50497534109) intento 1, book-maintenance, PASS: 31/31 book-sync y 2/2 smoke Chromium bilingüe, build autónomo 24 rutas, 376/376 derivados idénticos al manifiesto histórico aceptado, 381 salidas gestionadas, no-op al reaplicar. [ZIP original](evidence/SP2-IE-REC-003-50497534109.zip) SHA-256 `3a79e3c61c128c7d4b1d2aff2e855aa6d27226c2da19c7fe751114f7d064c9e7`. Se acepta exclusivamente lo que acredita la modalidad focalizada; no se atribuye nueva matriz completa de navegadores/accesibilidad.
- Restauración entre revisiones modificadas probada mediante fixtures bilingües/sintéticos A→B→A→B, no con ediciones de manuscrito real ni recuperación de producción.
- No se acredita ganancia de rendimiento: la selección se contrasta siempre con regeneración completa, fallback conservador por dependencia incompleta o cambio técnico/admisión. Una revisión editorial futura requiere admisión específica y validación de mappings. Custodia del CAS real únicamente en entorno autorizado no público.
- Parte I se mantiene en previsualización aislada, **sin promoción al build ordinario ni publicación**. F5 conserva autorización independiente, Partes II/III y SP4 fuera de corte. No se altera fuente editorial, main, contacto, ni contenido legal. No se autoriza nuevo gasto.
- [Procedimiento BE-12](../../../book-experience/BE-12-update-procedure.md) pasa de candidato a vigente en alcance aceptado. [Matriz](../../../book-experience/BE-12-validation-matrix.csv): 10 acreditados_preview, 4 parciales (02/03/05/06), 1 reservado_F5; no se eleva acreditación de fidelidad por este cierre. IE.1 e IE.3 conservan cierre y reservas; **IE.4** pendiente del cotejo editorial/visual y QA focalizado REC-004. No se reabre PT2.4 ni estados aceptados previos.

## TRACK

Aplicar DEC-WEB-TRACK-007 exclusivamente a IE.2 e IE.5 desde Pendiente de aceptación a Aceptado y cerrado, Con reservas, WP. Corte de partida [9526bb1662cf9b72b9008b12511f74f6e0a84ff3](https://github.com/jcarmonabastida-pixel/TGCV/commit/9526bb1662cf9b72b9008b12511f74f6e0a84ff3), 46 WP / 181 registros / 36 cerrados. Corte esperado tras sincronización 46 WP / 183 registros / 38 cerrados, F2 10/13, 5 pendientes, 3 autorizados, cero en QA o pendiente de aceptación. Verificar los cuatro productos, prefijo histórico, lectura remota y visor; registrar resultado solo tras comprobación.

**Siguiente:** REC-004, IE.4, cotejo integral de fidelidad editorial y visual según controles 02/03/05/06 y QA proporcional, a partir de la nueva rama acumulativa. No cerrar SP2-IE completo aún.

## Recepción y sincronización TRACK · PASS

[Corte atómico fc9f4a7fc22f5383d197da75be7f25f97f5921bf](https://github.com/jcarmonabastida-pixel/TGCV/commit/fc9f4a7fc22f5383d197da75be7f25f97f5921bf), exclusivamente cuatro productos. check (181), apply con SHA-256 de partida fijado y check (183); prefijo histórico idéntico, únicamente IE.2 e IE.5 pasan de Pendiente de aceptación a Aceptado y cerrado, Con reservas, WP. Recuperación independiente por SHA de track.py y cuatro productos, coincidencia byte a byte, check PASS. **46 WP, 183 registros, 38 cerrados (82,6 %), F2 10/13 (76,9 %), 5 pendientes, 3 autorizados, cero en ejecución, QA y pendiente de aceptación.** [Visor público](https://jcarmonabastida-pixel.github.io/TGCV-Tracking/) comprobado sincronizado en revisión exacta fc9f4a7fc22f5383d197da75be7f25f97f5921bf; ambos WP aceptados y cerrados, histórico 183 resultados y ambas transiciones; descarga «Huella verificada · fc9f4a7f». Sin redepliegue del visor. Huellas:

- WP-HISTORY.csv: `9d4800dfa8e4e5ea038e03775706186337100a570415adbe9ac1c80dc62c0f35`
- WP-STATUS.csv: `4444bbb65fcbba5fa86348f9d8fcc45cc3a10905fc1abed76fb08f1c305d2f72`
- TGCV-WEB-TRACK-001.xlsx: `53eab749b965ea9ccdf415257fc2dfc9990c66f3fabc0227af5f01b3b2880ee0`
- TRACK-VIEW.json: `cea82ad7f2660cfe6c99e9964f1345eb6cf4c12c3774f057b620e36da5a37a22`

La revisión del visor corresponde al commit de TRACK-VIEW.json, no al presente registro documental. Cierre parcial completado; IE.4 pendiente. Sin promoción, publicación ni nuevo gasto.
