# Custodia del expediente

Repositorio `jcarmonabastida-pixel/TGCV` y rama `web/pt4-demostrador-integrado-r4-cd`. SHA técnico `080883f98846063b5338d477dd2a4cc9bde5dc2f`, árbol web `31a23aa67160d1f6fba8e6a0a2fddbad59416a66` y blob del workflow `febeb9bae40deca0602565ea4a2e4a6457ecd354`. El commit de entrega añade el expediente con los mismos objetos de web y workflow.

Los archivos de evidencia derivados de Actions se custodian con huellas SHA-256. El índice de capturas relaciona cada imagen con su SHA, configuración y tarea. Los ZIP oficiales y sus huellas se identifican en [artefactos](evidencias/E/artefactos.json). Las capturas son de los fixtures autorizados y de expedientes sintéticos QA. La evidencia editorial custodia el manifiesto y metadatos de staging del libro.

La custodia de Firefox utiliza el ZIP del segundo intento. El ZIP del primero excede el límite de recuperación local de Cloud Runtime. Su inventario y huella facilitada por GitHub, los registros comparables de ambos intentos y las conclusiones de Actions quedan en el expediente. [Inventario remoto](evidencias/E/artefactos-remotos.json) · [Primer intento](evidencias/E/firefox-intento-1.json) · [Repetición](evidencias/E/firefox-intento-2.json)

Reproducción desde un clon independiente:

```bash
git clone --filter=blob:none --single-branch --no-tags --sparse \
  --branch web/pt4-demostrador-integrado-r4-cd \
  https://github.com/jcarmonabastida-pixel/TGCV.git TGCV-R4-CD-auditoria
cd TGCV-R4-CD-auditoria
git sparse-checkout set qa/pt4-r4-cd
git rev-parse HEAD
test "$(git rev-parse HEAD:web)" = 31a23aa67160d1f6fba8e6a0a2fddbad59416a66
test "$(git rev-parse HEAD:.github/workflows/tgcv-web-browser-validation.yml)" = febeb9bae40deca0602565ea4a2e4a6457ecd354
cd qa/pt4-r4-cd
sha256sum --quiet -c manifest.sha256
```

El workflow exigió coincidencia entre la revisión de Actions y el HEAD candidato antes de ejecutar la web. El expediente enlaza al [run acumulativo](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50764001009). Staging y verificación de WSL se describen en su [guía](WSL.md).
