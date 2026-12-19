# SP2-IE-REC-003-RESULT · Recepción y dictamen de QA

**Fecha:** 2026-12-19. **Dictamen técnico favorable en alcance preview, pendiente de aceptación expresa de Dirección de SP2-IE.2 y SP2-IE.5.** Sin integración ni promoción. [Candidato y alcance](SP2-IE-REC-003.md) · [inicio QA](SP2-IE-REC-003-QA.md).

## Identidad y custodia

[Run 50497534109](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50497534109), intento 1, job book-maintenance 155813412131, workflow_dispatch, rama web/sp2-ie-rec-003. SHA técnico exacto `9411cc0fc454e60a597cbf3abd3ce16976698d6c`, editorial fijo `5861c6e4f302f49efa07b39ab5acf3c3c5cffc1f`. Conclusión API success; browser y audit omitidos por modalidad focalizada. Artefacto 17312644583, [ZIP original íntegro](evidence/SP2-IE-REC-003-50497534109.zip), 394553 bytes, SHA-256 `3a79e3c61c128c7d4b1d2aff2e855aa6d27226c2da19c7fe751114f7d064c9e7`, blob Git `1aa10f95cbb2e70c7e2f407b332069ab32c0c9d6`. [Informe verificable de recepción](evidence/SP2-IE-REC-003-reception.json), incluye huellas de todos los miembros y cotejos. No contiene bytes de los derivados editoriales ni almacén CAS de producción.

## Comprobaciones recibidas

- 31/31 pruebas book-sync PASS, 0 FAIL, incluidas las 7 puras y una prueba de generador real con corpus sintético bilingüe modificado. A→B→A→B, altas, bajas, renombrados, cierre inverso transitivo de grafo previo y nuevo, equivalencia selectivo/completo, preservación de ajenos y STOP por corrupción, rutas, colisiones, symlinks, revisión desconocida o dependencia incompleta.
- Dos generaciones sobre corpus admitido real: 280 fuentes, 426 aristas de referencias resueltas; 604 referencias resueltas, 20 narrativas preservadas y 36 externas; 472 relaciones, 376 derivados. Manifiestos idénticos SHA-256 `46f0ce413ef1f1c5302b721146977070490376c1c6e23604aff1c1746062a7ae`. Cotejo independiente de las 376 entradas y huellas con el manifiesto Chromium custodiado del run 50330858546 sobre 38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5: coincidencia exacta. La segunda generación reutiliza 376/376, regenera 0, compara siempre con oráculo completo.
- 381 salidas gestionadas (376 derivados, cuatro páginas shell y config Astro); ID manifiesto mantenimiento `24831932ab7d05e44ce26801eac7441f0d1b45f3d5c357fbca6442169d8e7e5f`; 381 objetos iniciales, 0 nuevos en segundo apply, no-op; inventarios de estado idénticos SHA-256 `8b4b38f7c1f9bc2d7aac815a0a3fcc04c797b74c316234e9c35c95c1a90978c7`. Materialización PREVIEW_ONLY por ID exacto.
- Build autónomo de archivo exclusivamente web, sin repositorio editorial y con git bloqueado por PATH, 24 rutas (12 ES + 12 EN); 2/2 smoke Chromium escritorio: acceso real desde Aprende, índice, búsqueda Pagefind y cambio de idioma. No se repite matriz integral ni se certifica egress de red.

## Matriz y reservas

[BE-12-validation-matrix.csv](../../../book-experience/BE-12-validation-matrix.csv): actualizar solo estados 08, 09, 11, 14 a acreditado_preview; quedan 10 acreditados, 4 parciales (02/03/05/06) y 1 reservado_F5. Se conserva el dictamen histórico REC-001 y se añade este corte; la definición de acreditado_preview sigue acotada a alcance probado, no aceptación ni producción.

| Control | Alcance comprobado |
|---|---|
| 08 | Reaplicación real sin diff de huellas ni objetos; no-op; fixtures preservan ajenos. |
| 09 | Reutilización real sin cambios y generación selectiva con modificaciones de fixtures bilingües; altas/bajas/renombrado, cierre inverso, oráculo completo y fallback. |
| 11 | Materialización y build autónomo de revisión real; 24 rutas y búsqueda ES/EN. |
| 14 | Restauración por ID con fixtures A→B→A→B, hashes, STOP y preservación de ajenos; no se modificó ni se revirtió una revisión editorial real. |

IE.2: mecanismo de sincronización, manifiesto gestionado, idempotencia y equivalencia; IE.5: mantenimiento BE-12 y recuperación por revisión, en alcance preview. No ganancia de rendimiento demostrada (se ejecuta oráculo completo), fallback conservador también al cambiar SHA técnico, futura revisión editorial requiere admisión específica; custodia del CAS real en entorno autorizado, no público. Restauración con fixtures conforme mandato, no ensayo de recuperación de producción. IE.4 conserva cotejo de fidelidad editorial/visual, correspondencias ES/EN y semántica matemática/tablas; QA histórico no equivale a certificar todo el SHA posterior. Partes II/III, SP4, PT2.7/PT2.8 y F5 mantienen dependencias y puertas separadas. No se autoriza publicación, integración a build ordinario, web/integration-current-001, main ni nuevo gasto.

## TRACK y decisión solicitada

Corte QA previo [4e345fc1eb24a74968e00ba442b8f4c3eb7f866a](https://github.com/jcarmonabastida-pixel/TGCV/commit/4e345fc1eb24a74968e00ba442b8f4c3eb7f866a), 46 WP / 179 registros, 36 cerrados, F2 8/13. Registrar solo IE.2 e IE.5 de En QA a Pendiente de aceptación mediante DEC-WEB-TRACK-007, 181 registros esperados; respaldo de este dictamen, sin aceptación anticipada. Dirección decidirá explícitamente aceptación/cierre con reservas e integración selectiva del mecanismo aislado (sin promoción del Libro). Después, REC-004 para IE.4. No cerrar SP2-IE global ni F2 antes de esta decisión y del cotejo pendiente.
