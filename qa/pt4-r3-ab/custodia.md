# Custodia del expediente A+B

El [acta de recepción](README.md) fija el SHA técnico probado. El commit documental que contiene este expediente se verifica por igualdad del árbol web y del workflow con ese SHA. El repositorio conserva las capturas generadas por el runner, el índice reproducible de comparaciones y la huella de cada archivo. Los ZIP originales tienen la retención del workflow.

```bash
candidate=6e2b6b29d2ecbcc67ac9ffa8771d3f0c1fe6b068
branch=web/pt4-demostrador-integrado-r3-ab
git clone --branch "$branch" --single-branch --depth=2 --filter=blob:none --sparse --no-tags \
  https://github.com/jcarmonabastida-pixel/TGCV.git TGCV-R3-AB-custodia
cd TGCV-R3-AB-custodia
git sparse-checkout set qa/pt4-r3-ab
workflow=.github/workflows/tgcv-web-browser-validation.yml
test "$(git rev-parse HEAD:web)" = "$(git rev-parse "$candidate:web")"
test "$(git rev-parse "HEAD:$workflow")" = "$(git rev-parse "$candidate:$workflow")"
(cd qa/pt4-r3-ab && sha256sum --check manifest.sha256)
git ls-remote --heads origin "$branch"
```

La extracción de PNG y métricas se reproduce con `recuperar-evidencia.py ZIP SHA256 DESTINO`. Recuperar el ZIP con el identificador de artefacto del acta y verificar su huella antes de extraerlo.
