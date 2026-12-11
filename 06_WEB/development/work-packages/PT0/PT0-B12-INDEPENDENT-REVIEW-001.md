# PT0-B12-INDEPENDENT-REVIEW-001 — Revisión independiente del cambio publicado

**Fecha:** 2026-12-11. **Dictamen:** APTO en el alcance de revisión independiente de código y trazabilidad B12. No acredita por sí mismo la ejecución independiente de las pruebas ni cierra B.3 o PT0.

## Identidad y objeto revisados

- Repositorio: `jcarmonabastida-pixel/TGCV`.
- Base exacta: `fc7e9a939fb3757e4ddf440aa79142f79e9cfd84`.
- Commit técnico: `917e73c0145d14b7d8db9eec05cba5cd667b8c48`, padre directo igual a la base, rama `web/pt0-closure-b12`.
- Árbol recuperado de GitHub: `818a4c10952f8534167bf7f0dd14ac73171abb95`, sin truncamiento en respuesta de árbol.
- Diff remoto respecto de la base: exclusivamente `web/feedback-poc/test_jobs.py`, 34 adiciones y 7 supresiones; blob `e188c8ceddb58e8904cc3b89f5c214e3665fbfce`, modo `100644`.
- [Diff de referencia](https://github.com/jcarmonabastida-pixel/TGCV/compare/fc7e9a939fb3757e4ddf440aa79142f79e9cfd84...917e73c0145d14b7d8db9eec05cba5cd667b8c48).

## Examen independiente del control `test_B12`

Se inspeccionó el código desde el commit remoto exacto y el árbol Git. Conservaron las 15 pruebas históricas en la invocación interna `test_feedback`. El control compara el blob técnico original del workflow `6a1c7058d2c4bbcd89815e86e3f39ff9f28ec22a` contra `TECHNICAL_BASE=e3c9c84cf36f3b2bbe73bc4a0bdc3cca0d70928f`; se recuperó ese blob independientemente. Verifica después la transición exacta autorizada al blob `9b9a3ed81a6b55031c1d29a3f0d53f9fefe42940`, presente sin cambios tanto en la base funcional como en el árbol candidato.

La excepción se restringe a `.github/workflows/tgcv-web-feedback-linux-002.yml`; el control confirma archivo ordinario sin enlace simbólico, sin bits ejecutables, SHA del índice y SHA de los bytes de la copia de trabajo. Para las demás rutas protegidas contrasta el índice contra la base mediante `git diff --cached`, la copia de trabajo mediante `git diff` con `core.fileMode=true`, y entradas no seguidas mediante `git ls-files --others --exclude-standard`. Las alteraciones permitidas históricamente se contrastan por nombre y estado. No se ha identificado debilitamiento deliberado de la protección en el diff examinado.

**Evidencia de ejecución reutilizada, no repetida independientemente:** el productor documenta 67/67 regresiones, 11/11 pruebas Linux y ocho mutaciones negativas rechazadas con restauración posterior del fixture; [informe de ejecución](PT0-CLOSURE-INTEGRATED-01-REPORT.md) y [continuación](PT0-CLOSURE-RESIDUAL-01-REPORT.md). La revisión remota corrobora que ese control está implementado, pero no sustituye una repetición independiente de los ensayos. `git ls-files --others --exclude-standard` no inspecciona archivos ignorados; su alcance corresponde a archivos no seguidos no ignorados y no se extrapola a protección absoluta frente a cualquier archivo ignorado.

## Decisión y límites

**Revisión independiente B12: APTO.** Se considera satisfecha la puerta de revisión del diff y la identidad de publicación del candidato B12 para avanzar a la siguiente puerta PT0, sustentada en inspección remota independiente y evidencias de ejecución aportadas por Codex Cloud. La aceptación no atribuye ejecución de pruebas propia de ChatGPT, ni acredita comportamiento hospedado CF03/B10, cancelación externa o Codex CLI real.

**Continúan:** CF03/B10 hospedado NOT RUN; contención ante cancelación externa verificada solo sintéticamente; C01–C04 NOT RUN y en STOP hasta pruebas y preflight de seguridad. La variante CF03/B10 preparada altera cuatro rutas respecto de la base funcional, una de ellas el workflow existente, y requiere autorización concreta de publicación en rama auxiliar antes de despachar. No habilitar main, nuevas credenciales, permisos o ejecución automática.
