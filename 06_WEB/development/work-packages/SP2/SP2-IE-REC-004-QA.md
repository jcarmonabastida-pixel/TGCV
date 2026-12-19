# SP2-IE-REC-004-QA · Inicio de validación alojada

**Fecha:** 2026-12-19. Dirección confirma «lanzado». [Run 50503372111](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50503372111), intento 1, workflow_dispatch, rama web/sp2-ie-rec-004, SHA exacto [9a504e758a04a8bfa13287ce2cad165267ded381](https://github.com/jcarmonabastida-pixel/TGCV/commit/9a504e758a04a8bfa13287ce2cad165267ded381); modalidad book-fidelity, job 155831409947. Jobs browser, audit y book-maintenance omitidos por diseño. [Candidato y alcance](SP2-IE-REC-004.md).

Primera consulta: comprobación de entradas, SHA y dependencias y suite de contratos de sincronización completadas con success según API; generación y cotejo editorial en curso. No atribuir PASS completo, recuentos ni acreditar controles 02/03/05/06 por el mero lanzamiento. Recibir resultado y artefacto íntegro; diagnosticar fallos focalizados sin editar fuentes o promover.

**TRACK:** IE.4 de En ejecución a En QA, sin alterar los demás WP ni las reservas. Sin integración, promoción, publicación, nuevo gasto ni aceptación anticipada.

## Recepción y sincronización TRACK · PASS

[Corte atómico 408623fba4864ec345d4e74887014a46c76d6cdb](https://github.com/jcarmonabastida-pixel/TGCV/commit/408623fba4864ec345d4e74887014a46c76d6cdb), exclusivamente cuatro productos. check (184), apply con huella inicial fijada y check (185); prefijo histórico idéntico, únicamente IE.4 de En ejecución a En QA. Recuperación independiente por SHA de track.py y cuatro productos, coincidencia byte a byte, check PASS. **46 WP, 185 registros, 38 cerrados, F2 10/13, 4 pendientes, 1 en QA y 3 autorizados.** [Visor público](https://jcarmonabastida-pixel.github.io/TGCV-Tracking/) comprobado sincronizado en revisión exacta 408623fba4864ec345d4e74887014a46c76d6cdb; IE.4 en QA, histórico 185 resultados y transición confirmada, descarga «Huella verificada · 408623fb». Sin redepliegue del visor. Huellas:

- WP-HISTORY.csv: `b8d0dcdd44ca531d3f84dd7f6b629b263087459b3300b05fcb62970b401140cf`
- WP-STATUS.csv: `b938a1824efe9319376dd7e0fd09838019adf5aa1d03bf0bb3b2abb0d8c5e17d`
- TGCV-WEB-TRACK-001.xlsx: `50f8a763a154d5668c3fec937273f40e3a7469c4a245b32fb71c3bc316609ce6`
- TRACK-VIEW.json: `b56205c949b6a6434d2db773faf10a02c9d839637e6e68383861a0e6791dfcbb`

La revisión del visor corresponde al commit de TRACK-VIEW.json, no al presente registro documental. Segunda consulta del job: cotejo de staging, instalación preview y sandbox con success; build/navegador en curso. Siguiente: recepción y verificación de resultados, sin aceptación anticipada.

**Recepción:** resultado failure por comparación HTML; [dictamen parcial, artefacto y diagnóstico](SP2-IE-REC-004-RESULT.md). IE.4 conserva En QA.
