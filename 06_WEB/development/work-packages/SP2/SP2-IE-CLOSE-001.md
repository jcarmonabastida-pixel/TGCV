# SP2-IE-CLOSE-001 · Aceptación y cierre de SP2-IE.1 y SP2-IE.3

**Fecha:** 2026-12-19. Dirección responde «Sí» a la solicitud expresa de aceptación y cierre de SP2-IE.1 y SP2-IE.3 con las reservas indicadas y sincronización de TRACK. Se acepta el dictamen [SP2-IE-REC-002](SP2-IE-REC-002.md) persistido en [3ca043f24cd52a54be343d42b2e55956b556d49c](https://github.com/jcarmonabastida-pixel/TGCV/commit/3ca043f24cd52a54be343d42b2e55956b556d49c). No equivale al cierre global SP2-IE ni F2.

| WP | Dictamen | Alcance e integración |
|---|---|---|
| SP2-IE.1 | Aceptado y cerrado, con reservas; cierre WP | Contrato editorial y manifiesto de entrada de la Parte I inicial, documental integrada. Admisión posterior requiere decisión y revisión propias. |
| SP2-IE.3 | Aceptado y cerrado, con reservas; cierre WP | Parte I completa derivada ES/EN, previsualización aislada validada; sin promoción al build ordinario ni publicación. |

## Evidencias y reservas

Admisión: 278/278 entradas únicas comparadas independientemente por ruta, tipo, blob Git y tamaño con la revisión editorial aprobada 5861c6e4f302f49efa07b39ab5acf3c3c5cffc1f; 2 fuentes bibliográficas adicionales autorizadas. Contrato, manifestación y trazabilidad conforme REC-002. Run [50330858546](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50330858546) sobre 38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5, tres artefactos originales custodiados y verificados: mismos bytes de manifest.json, 376 derivados, 472 relaciones, 178/178 SVG originales con hash preservado, cero referencias pendientes. El alcance es el de [PT2.4-CLOSE-001](../EXEC-002/PT2.4-CLOSE-001.md) y acta [INC-WEB-INTEGRATION-001](../EXEC-002/INC-WEB-INTEGRATION-001/README.md); no se ejecutan pruebas nuevas ni se trasladan cifras de QA a un SHA posterior. Candidato de continuidad web/integration-current-001: f9dc540a752c38e58d23e603a5d50d0d6d78eb45.

- IE.2, IE.4 e IE.5 permanecen abiertos; no se acredita aún actualización incremental, idempotencia sobre destino existente, autonomía del derivado, restauración ni cotejo exhaustivo editorial/visual. Matriz de REC-001 conserva estados y alcance probado; las cuatro páginas shell/configuración preview todavía fuera del manifiesto del generador corresponden a IE.2.
- Partes II/III, 17 obligaciones transferidas, futuros recursos SP4 y publicación quedan fuera de esta aceptación. No se altera Libro editorial ni fuente autorizada. Promoción del Libro y publicación F5 son puertas expresas e independientes, no se habilitan automáticamente.
- No se reabre PT2.4 ni estados aceptados previos; no se modifica main, código web, documentación editorial, horas ni presupuesto. No se autorizan nuevos WP, ejecución de producción ni gasto Codex adicional.

## TRACK

Registrar exclusivamente dos transiciones de Pendiente a Aceptado y cerrado, Con reservas, cierre WP, según alcance anterior. Aplicar DEC-WEB-TRACK-007 a partir de este respaldo público, cuatro productos atómicos, verificación remota y visor. Estado previsto tras sincronización: 46 WP / 175 registros, 36 cerrados (F2 8/13), 7 pendientes, 3 autorizados. No afirmar recepción hasta completar comprobaciones y registrar el corte.

**Siguiente:** REC-003, completar selectivamente IE.2 e IE.5 mediante fixtures y entorno aislado desde base vigente, sin promover; IE.4 conserva su cotejo y QA focalizado.

## Recepción y sincronización TRACK · PASS

[Corte atómico 98b02d4868948e1764a138d6e771c4c63edba693](https://github.com/jcarmonabastida-pixel/TGCV/commit/98b02d4868948e1764a138d6e771c4c63edba693), cuatro productos exclusivamente; ejecutados track.py check (173), apply con huella de partida fijada y check (175), preservando íntegro el prefijo histórico y cambiando solo SP2-IE.1 y SP2-IE.3. Recuperación independiente de track.py y los cuatro archivos del nuevo SHA y comparación byte a byte; check PASS y huellas idénticas. Resultados: **46 WP, 175 registros, 36 cerrados (78,3 %), 7 pendientes, 3 autorizados, cero en ejecución, QA, pendiente de aceptación o bloqueados. F2 8/13 (61,5 %)**.

| Producto | SHA-256 |
|---|---|
| WP-HISTORY.csv | `653315972042bca322cfdb534999c08353b2b5e08fa458c97d8eb392ac46bb3e` |
| WP-STATUS.csv | `71ba99ce8d049f888cbbd96dda070341a21df2581a0fe2d6fe44a6c521412e14` |
| TGCV-WEB-TRACK-001.xlsx | `ca7361f96674dd25b9e1021edffc0f30f0ca42dbe51e3b95ad405a7003f50fef` |
| TRACK-VIEW.json | `8ab45fc3cfc279b79345ef1c71f952d36d5c97fedd34f5ada24cefa289cd6b19` |

Visor público [TGCV-Tracking](https://jcarmonabastida-pixel.github.io/TGCV-Tracking/) comprobado: «Sincronizado» en revisión exacta 98b02d4868948e1764a138d6e771c4c63edba693, ambos WP aceptados y cerrados, Con reservas, cierre WP, anterior Pendiente, registro 2026-12-19, asunto pendiente Sí. IE.1 Documental integrada; IE.3 conserva en CSV/Excel «Previsualización aislada validada; sin promoción», y el visor presenta «Sin detalle público» por el vocabulario de saneamiento, **no** integración ordinaria ni publicación. Histórico 175 resultados y dos últimas entradas comprobadas. Descarga Excel mostró «Huella verificada · 98b02d48». No se modificó ni redesplegó el visor; no se alteraron otros WP. Acta y sincronización completadas; siguiente REC-003. El SHA del visor corresponde al último commit del JSON, no a este posterior registro documental.
