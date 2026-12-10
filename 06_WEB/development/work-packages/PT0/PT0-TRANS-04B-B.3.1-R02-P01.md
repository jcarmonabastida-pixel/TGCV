# B.3.1-R02-P01 — Preparación de publicación técnica controlada
**Estado**: preparado documentalmente; **NO AUTORIZADO para commit/push, activación ni Actions**. Dictamen fuente: `PT0-TRANS-04B-B.3.1-R02-INDEPENDENT-REVIEW.md` commit `804b95457b5c9c1a379deb2cf8200da399295c3e`. Revisión estática APTO condicionado; runner hosted NOT RUN.

## Unidad inmutable propuesta
- Repositorio `jcarmonabastida-pixel/TGCV`, rama exclusivamente `web/pt0-feedback-poc`.
- HEAD previo obligatorio `2406d8eb3d28f84920f1e79804c076cbfb89586c`, base tree `cd8eaf80d3750c4db15606e137cb0ac80fccd2e1`; candidato tree objetivo `22b5801281d044d950c411e1b7fd43c3cea52500`.
- Expediente privado: `TGCV-Exchange` commit `a347998f5c5c5e56720bd6c22714e93347a08343`, `PT0/TRANS-04B/B.3.1-R02/PT0-TRANS-04B-B.3.1-R02-review.tar.gz` (35687 B, sha256 `d425b56d4df10ee7665cd1b70517171a1d9eff19826c51116972f073ca78f622`). Parche `candidate.patch` (28324 B, sha256 `7c50eb3a92cadb2348d46c99e9230ede353244973658ff0e5a24101fde4d47a2`).
- Allowlist exacta de cinco rutas: `.github/workflows/tgcv-web-feedback-linux-002.yml`; `web/feedback-poc/job.py`; `web/feedback-poc/linux/b_observe.py`; `web/feedback-poc/templates/feedback.yml`; `web/feedback-poc/test_r02.py`. No AGENTS, main, otros workflows, Astro, dependencias ni F1.

## Puerta prepublicación propuesta (no ejecutada)
1. Confirmar expresamente autorización de Dirección para **un solo commit y push técnico** de las cinco rutas y la gestión vigilada de cualquier efecto del push; no existe aún.
2. Verificar identidad remota antes del checkout, árbol, contenido del expediente y 23/23 hashes. Aplicar parche `git apply --index --check` y `--index` en checkout aislado sin conflictos, verificar `git write-tree` y `git diff --cached --binary ...` idéntico al expediente. STOP si discrepancia.
3. Revisar diffs, disparadores de `push`, `pull_request`, `workflow_run` y `workflow_dispatch` en todos los workflows vigentes, permisos, referencias externas y cambios de rutas; no usar `[skip ci]` como única barrera. Declarar límites de visibilidad de webhooks (HTTP403 previo) sin afirmar inexistencia. No publicar si hay riesgo automático fuera del consentimiento aprobado.
4. Regresiones focalizadas, Bash, actionlint, YAML, 9 tests R02, 11 Linux, npm validate, registrar B12 y 3 errores auxiliares como precedentes; preservar el resto.
5. Únicamente con control PASS y autorización: crear **un** commit técnico hijo del SHA base y realizar **un** push fast-forward exclusivamente a `web/pt0-feedback-poc`, sin tocar `main`. Releer commit/parent/tree, cinco blobs y estado de rama; consultar runs causados por push y registrar/abortar si inesperados, sin nueva ejecución manual. No crear PR ni fusionar.
6. Persistir dictamen con commit real, verificación y limitaciones en ficha y Progress. Si STOP, sin commit ni push; entregar evidencias y no reintentar sin autorización.

## Exclusiones y puerta siguiente
Publicación no significa activar manualmente ni acreditar Ubuntu: `workflow_dispatch`, J01–J04 y CF01 requieren otra autorización con control SHA exacto, límites de tiempo y vigilancia. El modo del hijo `bwrap//&unpriv_bwrap (enforce)` es hipótesis hospedada pendiente. B12 y tres diagnósticos auxiliares permanecen abiertos; no cerrar B.3.1/B.3/B.2 ni iniciar B.3.2/F1. No TinyFish.

## Autorización expresa de Dirección — 2026-12-10
Dirección autoriza la ejecución P01 con el alcance y límites definidos: un único commit y push técnico condicionado a todos los controles previos, exclusivamente en web/pt0-feedback-poc. Sin despacho manual de Actions, main, B.3.2 ni F1. Esta autorización sustituye el estado previo NO AUTORIZADO; los demás límites permanecen vigentes.

## Resultado P01 · STOP sin publicación (2026-12-10)
Codex Cloud informa reconstrucción exacta desde base `2406d8eb3d28f84920f1e79804c076cbfb89586c` y árbol `22b5801281d044d950c411e1b7fd43c3cea52500`. Expediente Exchange, manifiesto, 23 hashes internos y diff de cinco rutas PASS. YAML/actionlint/Bash PASS; focalizadas R02 9/9 PASS, LINUX-002 11/11 PASS, npm validate PASS (8/8 Vitest y build); diagnósticos auxiliares 20/23 con los mismos tres errores de `run_report` sin `expected` en base y candidato.

**Bloqueos:** B12 en los checkouts no llegó a reproducirse por ausencia inicial de referencia de preservación; posteriormente se recuperó y verificó la diferencia histórica directamente, **sin repetir la suite**. `test_safe_stop_on_unsuitable_platform` registró un fallo adicional en base cuyo origen no se aclaró; no apareció en candidato según el informe, sin prueba suficiente para atribuirlo a regresión o aceptarlo como inocuo. Auditoría de 13 disparadores push visibles: ninguna coincidencia para rama/rutas según Codex, sin PR abiertos relacionados ni cadenas workflow_run visibles; LINUX-002 workflow_dispatch únicamente; pero consulta de webhooks HTTP403, por lo que riesgo externo no cerrado. Dictamen **STOP**, no commit, no push, ningún run de push P01. Referencia remota técnica comprobada independientemente en la base indicada; main permanece `b77a2f8e169aa7adc503778dd464888b600fd81b`. La revisión independiente del nuevo informe de Cloud es documental; no existen logs de P01 custodiados para reejecutar o verificar esas pruebas. Confinamiento hospedado NOT RUN. No reutilizar autorización P01 para repetir publicación hasta diagnóstico y resolución de puerta de control.
