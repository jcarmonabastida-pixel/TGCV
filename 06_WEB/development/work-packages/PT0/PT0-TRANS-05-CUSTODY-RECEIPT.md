# PT0-TRANS-05 — Acta de recepción de custodia permanente

**Recepción:** 11 de diciembre de 2026. **Dictamen de custodia:** PASS. **Ámbito:** dos artefactos originales del run 48833531571, intento 1, y un manifiesto de procedencia. No constituye por sí misma aceptación formal de PT0 ni aprobación de conformidad WCAG.

## 1. Resultado

Los originales están depositados en el repositorio privado `jcarmonabastida-pixel/TGCV-Evidence`, rama `custody/pt0-trans-05`, commit inmutable [`cbcf316b9b5c2f0953bca01765eeb1b36b3a81d1`](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/commit/cbcf316b9b5c2f0953bca01765eeb1b36b3a81d1). La revisión independiente del árbol y del diff remoto constata tres archivos nuevos y ningún otro cambio. La rama de custodia apunta al commit y la visibilidad del repositorio sigue siendo privada.

| Archivo | Bytes | SHA-256 del original | Objeto Git verificado |
|---|---:|---|---|
| [E2E](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/blob/cbcf316b9b5c2f0953bca01765eeb1b36b3a81d1/06_WEB/PT0/PT0-TRANS-05/run-48833531571/attempt-1/github-actions-artifact-16551130474.zip) | 376225 | `edf12e9873e4321a55947d9731cf8c57d3a56817ec1eaa11d4bff949ddbd9249` | `6900893bb1b2407766af6c0fdce499de7dbeec6a` |
| [Accesibilidad](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/blob/cbcf316b9b5c2f0953bca01765eeb1b36b3a81d1/06_WEB/PT0/PT0-TRANS-05/run-48833531571/attempt-1/github-actions-artifact-16551710314.zip) | 1234088 | `f673eb724f44f05df4e7388c40f06d32985e13e0f4b3cf1e2d3bf05f583142ee` | `15d9973def54a81bb105c8747fe3d91d0978e458` |

Los bytes de los dos ZIP originales recuperados anteriormente se contrastaron de nuevo: sus tamaños, SHA-256 y comprobación CRC son correctos. Sus identificadores Git de tipo blob calculados localmente coinciden exactamente con los identificadores de los archivos publicados por GitHub en el commit de custodia. Codex informó de recuperación remota y comparación byte a byte; la comprobación independiente de identidad del objeto Git respalda ese dictamen.

El [manifiesto de custodia](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/blob/cbcf316b9b5c2f0953bca01765eeb1b36b3a81d1/06_WEB/PT0/PT0-TRANS-05/run-48833531571/attempt-1/CUSTODY_MANIFEST.json) consigna candidato `8f7ced8950c7d56b567f3ddc253e2acece273ddc`, rama `strategy/tgcv-web-master`, [run 48833531571, intento 1](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48833531571/attempts/1), job `150154039162`, workflow de `main` en `b77a2f8e169aa7adc503778dd464888b600fd81b`, IDs, tamaños, hashes y la observación de accesibilidad.

## 2. Seguridad y límites de la comprobación

GitHub acredita repositorio privado y permisos de escritura del actor autorizado. Se confirmó administrativamente `Disable actions` los días 9 y 10 de diciembre de 2026. La API devolvió HTTP 403 para permisos de Actions y estado de invitaciones pendientes: esos aspectos no se comprobaron de forma independiente vía API. Según el informe de custodia no hubo despachos, cambios administrativos, modificaciones de `main` ni sobrescrituras; los cambios del commit confirman solamente las tres altas autorizadas. Cualquier alteración futura se rige por la política del repositorio.

## 3. Lo que acredita y lo que no acredita

La custodia es definitiva y no depende de la caducidad de los artefactos temporales del run. La suite validó **330 E2E y 51 pruebas de accesibilidad**, con cero fallos y 42 omisiones justificadas, según los informes originales recuperados. Las nueve capturas fueron inspeccionadas. Axe confirmó cero violaciones, pero notificó un `incomplete / serious` para `aria-prohibited-attr` en dos nodos del selector de idioma. Esta observación sigue pendiente de resolución o aceptación expresa como deuda delimitada de PT1.1.

Para la aceptación de PT0 hay que constatar la coherencia de los documentos y contar con la decisión formal de Dirección sobre la puerta y el tratamiento de la observación. El [informe independiente anterior al depósito](PT0-TRANS-05-INDEPENDENT-REVIEW.md) conserva su fecha y su estado histórico sin reescribirlo.
