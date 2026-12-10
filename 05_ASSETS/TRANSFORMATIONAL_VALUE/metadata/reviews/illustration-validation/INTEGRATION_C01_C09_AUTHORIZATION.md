# C01–C09 — Autorización de revisión final e integración controlada

**Fecha:** 2026-12-10  
**Decisión de Dirección:** SÍ, autoriza la revisión final del candidato C01–C09 y, únicamente si supera esa revisión, su integración técnica controlada en `strategy/transformational-value-learning`.  
**Separación de autorizaciones:** esta decisión NO autoriza activar, instalar ni ejecutar workflows en GitHub Actions; NO autoriza modificar `main`, realizar el renderizado completo de 66 SVG / 33 parejas, cerrar el control 5 ni efectuar custodia permanente.

## Identidad y evidencia de partida
- Repositorio canónico: `jcarmonabastida-pixel/TGCV`; rama editorial verificada inicialmente en `d5278c8173ec5150062c0666ddbc24ce477eb7e5`.
- Candidato en Exchange: commit `df98bc4fc22b3f808ab3d33e7deed622acb60169`, `BOOK/CH06/TV-ILLUSTRATION-CONSOLIDATION-001/TV-ILLUSTRATION-CONSOLIDATION-001.zip`.
- Manifest de transferencia: ZIP 1.501.143 bytes, SHA-256 `d8d6e11b519ffddcc958e3393ab4936feffb9f45b1aa37043d76543e2c4f4186`; base técnica original del productor `991f1514e407ea9cc2a9d2c8369d90eb8e096cd5`.
- Informe independiente: `CONSOLIDATION_001_INDEPENDENT_REVIEW.md`. Acredita recepción, 39 hashes internos y evidencia reportada de 25 regresiones por plataforma, pero declara explícitamente pendiente la revisión exhaustiva línea a línea de código y diffs.

## Puerta de integración: BLOCKED (revisión técnica incompleta)
Esta sesión ha comprobado directamente la rama, el informe y el manifiesto desde el conector GitHub. El ZIP binario no está disponible para lectura completa a través de ese conector (el endpoint de blobs binarios rechaza la recuperación como UTF-8); tampoco ha podido recuperarse por el entorno de ejecución aislado. Por ello **no se ha hecho revisión final del diff, no se ha aplicado ni integrado el candidato y no se afirma que haya superado esta puerta**. La autorización del usuario permanece vigente y no debe volver a solicitarse para este mismo alcance.

## Reanudación autorizada
1. Recuperar en un entorno con acceso al artefacto exacto el ZIP por commit inmutable; comprobar tamaño, SHA-256, CRC y hashes internos.
2. Inspeccionar **íntegramente** los diffs y ficheros `candidate/` frente a la base técnica `991f1514...`; reconciliar sin descartar los cambios documentales posteriores de la rama editorial actual.
3. Revisar fallos cerrados, identidad de SVG originales, provisión de backend y pesos tipográficos, versiones, residuos, manifiestos, rango y conteos, paridad ES/EN, composición sobre blanco, tests y plantilla inactiva. No introducir el workflow en `.github/workflows`.
4. Si el dictamen técnico es favorable, integrar de forma controlada SOLO en la rama editorial, registrar SHA, rutas y diff efectivo, releer el commit remoto y actualizar el procedimiento y registros coherentemente. Si surge discrepancia, dejar BLOCKED sin integración parcial.
5. Conservar como puerta futura **independiente** la autorización para cualquier ejecución o activación GitHub Actions, incluida toda necesidad de tocar `main`.

**Resultado de esta sesión:** autorización persistida; integración técnica pendiente por acceso al binario y falta de revisión exhaustiva. No se ejecutó GitHub Actions.
