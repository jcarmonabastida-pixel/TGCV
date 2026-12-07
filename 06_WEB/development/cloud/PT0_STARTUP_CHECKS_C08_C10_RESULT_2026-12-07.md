# TGCV Web · PT0 · Resultado de comprobaciones residuales C08–C10

**Fecha:** 2026-12-07  
**Fuente:** informe emitido por Codex Cloud y aportado por dirección. Los resultados de la sesión Cloud no se han inspeccionado independientemente desde esta conversación.  
**Dictamen del paquete:** **3 PASS, 0 FAIL, 0 BLOCKED**. Se completa la verificación documental/estática y de controles de seguridad de este paquete; ello no acredita instalación reproducible ni pruebas del proyecto, ni equivale al cierre global de PT0.

## Referencia y alcance

- Repositorio: `jcarmonabastida-pixel/TGCV`
- Rama: `strategy/tgcv-web-master`
- SHA autorizado y checkout final comunicado: `96019d0549c9c501e484668d0fad51eaccb8d030`
- Checkout inicial: `/workspace/TGCV`, rama `work`, HEAD `eb17f40493f16f597774ae9dfbb0bdbc0b5a61e5`, limpio.
- Inicio explícito conforme a `DEC-PT0-CLOUD-002`; operaciones Git autorizadas y comprobaciones de lectura exclusivamente.

## Resultados

| Control | Resultado | Evidencias comunicadas |
|---|---|---|
| **C08 — Herramientas y requisitos** | **PASS** | Cloud Linux x64: Node `24.22.3`, npm `11.19.1`, Git `2.56.1`. Node satisface `>=22.23.4`, declarado en Technical Baseline, `web/package.json` y la raíz del lockfile, además del rango del propio npm. Los rangos Node/npm de dependencias obligatorias del lockfile son compatibles. El rango pnpm declarado por Astro no afecta al flujo npm. |
| **C09 — Manifiesto y lockfile** | **PASS** | `web/package.json` y `web/package-lock.json` existen, se leyeron como JSON y corresponden a los blobs de HEAD. `lockfileVersion: 3`; nombre, versión, engines y **15 dependencias directas** coinciden entre ambos: 4 de producción y 11 de desarrollo. Las 15 versiones resueltas satisfacen las declaraciones respectivas. |
| **C10 — Restricciones e integridad** | **PASS** | HEAD, FETCH_HEAD y rama remota coinciden con SHA autorizado. Índice y árbol sin diferencias (`git diff` exit 0); estado final sin archivos no seguidos ni ignorados. Únicamente recuperación/selección segura de rama y lecturas. |

## Incidencias y límites

- La rama autorizada se seleccionó localmente sin upstream mediante el procedimiento corregido y se contrastó directamente con la referencia remota; checkout final limpio.
- `@img/sharp-win32-ia32@0.35.6` presenta un rango de Node `^20.9.0` que no satisface Node 24, pero es una dependencia **opcional y exclusiva de Windows ia32**, fuera del entorno Linux x64 evaluado. Se conserva la observación; no es bloqueo de este control.
- No se han instalado dependencias ni ejecutado `npm run validate`, Playwright o pruebas de accesibilidad en Cloud. La compatibilidad **declarada** no acredita compatibilidad **empírica**.
- No hubo ediciones, ampliaciones de permisos, commits, pushes, PR, publicaciones ni actuaciones de F1.

## Consecuencia operativa

**C08–C10: completados PASS**, bajo el inicio explícito de `DEC-PT0-CLOUD-002`; C03–C07 disponen de la evidencia previa conservada. Las clasificaciones de las dos acreditaciones históricas, realizadas bajo criterios anteriores, no se reescriben. El procedimiento de inicio explícito puede considerarse acreditado en su alcance de inspección, selección de rama e integridad, sujeto a aceptación formal de dirección; **PT0 global permanece abierto**.

**Próximo paso:** preparar y autorizar separadamente instalación reproducible y validaciones reales en Cloud, con alcance delimitado, seguido de las comprobaciones restantes de PT0 y auditoría integral de 14 documentos en PT0.7. No autorizar por este informe F1, despliegues ni publicación.
