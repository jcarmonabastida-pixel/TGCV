# Custodia reproducible

El corte técnico verificado es `38128d4bfae2da6c894e62321a277dba56e1af81`. El commit documental de recepción contiene este archivo, el manifiesto y las capturas. Su árbol web y el blob del workflow coinciden con el SHA técnico.

```bash
candidate=38128d4bfae2da6c894e62321a277dba56e1af81
branch=web/pt4-demostrador-integrado-r2-fid
git clone --single-branch --branch "$branch" --depth=2 --filter=blob:none --sparse \
  https://github.com/jcarmonabastida-pixel/TGCV.git TGCV-R2-custodia
cd TGCV-R2-custodia
git sparse-checkout set qa/pt4-r2
test "$(git rev-parse HEAD:web)" = "$(git rev-parse "$candidate:web")"
workflow=.github/workflows/tgcv-web-browser-validation.yml
test "$(git rev-parse "HEAD:$workflow")" = "$(git rev-parse "$candidate:$workflow")"
(cd qa/pt4-r2 && sha256sum --check manifest.sha256)
git ls-remote --heads origin "$branch"
```

El SHA-256 de cada ZIP corresponde a los metadatos de Actions. Las 24 capturas se preservan con los bytes recuperados del ZIP Chromium. Los artefactos completos de Actions tienen la retención del workflow y las evidencias del expediente se mantienen en el commit documental.
