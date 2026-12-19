# SP2-IE-REC-003 · Candidato de mecanismo de mantenimiento reproducible y restauración

**Fecha:** 2026-12-19. Dirección solicita continuar tras [SP2-IE-CLOSE-001](SP2-IE-CLOSE-001.md). Alcance ya autorizado en [PT2.4-IMPL-001](../EXEC-003/PT2.4-IMPL-001.md); no nuevo WP ni ampliación de presupuesto. **Estado: candidato implementado, pendiente validación alojada; no aceptación ni integración**.

## Bases y cambios

- Fuente editorial inicial fija: 5861c6e4f302f49efa07b39ab5acf3c3c5cffc1f. Sin escrituras editoriales.
- Base técnica acumulativa aceptada: f9dc540a752c38e58d23e603a5d50d0d6d78eb45. Candidato aislado [9411cc0fc454e60a597cbf3abd3ce16976698d6c](https://github.com/jcarmonabastida-pixel/TGCV/commit/9411cc0fc454e60a597cbf3abd3ce16976698d6c), rama web/sp2-ie-rec-003; comparación independiente: 1 commit delante, 0 detrás, exactamente siete archivos. No se toca web/integration-current-001, main, contenidos científicos, Libro editorial, estilos, componentes, lockfile, legales ni puertas de disponibilidad.
- Cambios: generate.mjs permite productores perezosos y reutilización selectiva; sync.mjs incorpora grafo de referencias resueltas y modo --reuse-from, contrastado siempre con generación completa. maintenance.mjs almacena objetos por SHA-256, manifiesto normalizado de revisión y puntero CURRENT atómico; maintenance-cli.mjs registra overlay, cuatro páginas shell y astro.config.mjs, construye copia exclusivamente web con git archive, y restaura por ID de revisión. Dos suites focalizadas; workflow registrado tgcv-web-browser-validation.yml suma modalidad book-maintenance con un solo job, sin ejecutar matriz global.
- Las fuentes y derivados se validan antes de escribir; rutas, inventario, integridad, symlinks, colisiones y revisión técnica exacta; ante fallo no se mueve CURRENT. Reutilización del estado previo por hash, altas/bajas/renombrados (renombrado exacto solo si correspondencia única), dependencias inversas transitivas de ambos grafos. Fallback a generación completa si reglas/base técnica/autorización cambian, dependencia no cubierta o divergencia con oráculo. Las bajas dejan de formar parte de nuevo inventario, sin eliminar objetos necesarios para restaurar; no tocar archivos ajenos. El índice Pagefind se reconstruye en cada build aislado; no caché de índice obsoleto. El cotejo integral como oráculo implica que aún no se acredita ganancia de rendimiento; se prioriza equivalencia.
- La capacidad de incorporar una nueva revisión editorial sigue dependiente de admisión explícita y adaptación de catálogos/mappings aprobada; no se promete automatismo universal para Partes II/III. Ante cambio de SHA técnico la versión actual aplica fallback completo conservador incluso si solo cambió la lista de admisión. Futuras optimizaciones requieren evidencia específica. La custodia de estado real queda en entorno autorizado/no público; el workflow no sube bytes de derivados ni promueve/publica.

## Evidencias efectivamente ejecutadas

- Local: Node v24.24.0 (no runtime de aceptación); 7/7 pruebas puras maintenance.test.mjs PASS; cambio sintético A→B, altas, bajas, renombrado, cierre inverso transitivo, equivalencia frente a inventario B completo, idempotencia, A→B→A→B por hashes, preservación ajenos, rechazo de colisiones/rutas/symlinks, corrupción y revisión desconocida, selección segura de bytes y fallback. Sintaxis Node de los seis módulos/pruebas modificados y YAML + bash -n de todos los pasos nuevos PASS.
- **No ejecutado localmente:** maintenance-generation.test.mjs (corpus sintético bilingüe con generador real y dependencias bloqueadas), resto de pruebas book-sync, corpus editorial real, build Astro y búsqueda Pagefind. Exigen GH Actions Node 22.23.5 / npm 10.9.9. No declarar PASS ni trasladar QA previa al candidato.
- Validación alojada focalizada prevista: todas las pruebas book-sync una vez; dos generaciones independientes del corpus real (segunda selectiva más oráculo completo), igualdad de manifiestos; estado idéntico tras reaplicación y 0 objetos nuevos; inventario 376 derivados previos + 4 shell + 1 config bajo manifiesto de mantenimiento; materialización autónoma por git archive web, sin .git ni origen editorial materializado, bloqueo de Git por PATH tras instalar dependencias; build a través de Playwright y dos smoke de búsqueda/acceso ES/EN en Chromium escritorio. Sin repetir Firefox/WebKit ni toda suite E2E; resto de reservas IE.4 se conserva. No se afirma aislamiento de red general: se demuestra build sin contexto/consulta Git editorial, no producción autorizada.

## Procedimiento permanente propuesto

[BE-12-update-procedure](../../../book-experience/BE-12-update-procedure.md) complementa el contrato vigente; es candidato operativo pendiente de validación/aceptación. Ningún cambio al significado de BE-12, a la matriz de REC-001 o a los cierres de IE.1 e IE.3.

## Validación GH Actions

```bash
gh workflow run tgcv-web-browser-validation.yml \
  --repo jcarmonabastida-pixel/TGCV \
  --ref web/sp2-ie-rec-003 \
  -f candidate_branch=web/sp2-ie-rec-003 \
  -f candidate_sha=9411cc0fc454e60a597cbf3abd3ce16976698d6c \
  -f mode=book-maintenance
```

Recepción: verificar SHA exacto, logs, 31 pruebas book-sync esperadas si las 23 históricas se conservan (23 + 7 puras + 1 del generador; recuento real manda), 2 smoke, manifiestos, estado, build, índices, reserva de promoción; conservar artefactos de evidencia sin bytes de derivados. No se contabiliza un PASS por el mero lanzamiento. Si la cobertura gráfica no se demuestra, el modo real fallback completo es seguro pero no satisface la prueba de selección y deberá explicarse/corregirse.

**Siguiente:** lanzamiento por Dirección, recibir QA real, subsanar solo carencias. Preparar cierre parcial IE.2/IE.5 tras dictamen y decisión expresa; IE.4 sigue pendiente de cotejo de fidelidad. TRACK no se marcará aceptado por este candidato; registrar inicio y siguiente actuación sin anticipar QA.

## Seguimiento y recepción TRACK · PASS

[Corte atómico dae27df43b7d760acd153cbd504bfa94b47f5060](https://github.com/jcarmonabastida-pixel/TGCV/commit/dae27df43b7d760acd153cbd504bfa94b47f5060), cuatro productos; check (175), apply con huella de partida fijada y check (177); prefijo histórico íntegro, solo SP2-IE.2 e IE.5 pasan de Pendiente a En ejecución, **no En QA ni aceptados**. Recuperación independiente de track.py y cuatro productos, identidad byte a byte, check PASS. 46 WP, 177 registros, 36 cerrados, F2 8/13, 5 pendientes, 2 en ejecución, 3 autorizados, cero en QA. Visor público en revisión exacta dae27df43b7d760acd153cbd504bfa94b47f5060 con ambos estados, 177 resultados históricos, descarga «Huella verificada · dae27df4». No se redepliega el visor. 
- WP-HISTORY.csv: `4fe26589f4c6c2a3ffe94f6d5c14d8eb975a1c9b918d3d733739b48bf5fa1df5`
- WP-STATUS.csv: `585a0e90fe85813227fe9858ab0b399dff084d1baf7ad7757e4fc828b74ea4a2`
- TGCV-WEB-TRACK-001.xlsx: `da55a82bc4aa286915d34c243c21f67ffdcd18fc714ffe79aab7e662246f1bae`
- TRACK-VIEW.json: `846b53de6f520991e4e3d674f93c564d20b8aa842f272c272aefa5b3e33f85b5`

Siguiente actuación: lanzar modalidad book-maintenance sobre SHA indicado y recibir el run. No nuevas aceptaciones; candidato aislado, no promoción ni publicación.
