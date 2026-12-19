# BE-12 · Procedimiento de mantenimiento permanente

**Estado:** aceptado por Dirección con reservas (2026-12-19), [acta SP2-IE-CLOSE-002](../development/work-packages/SP2/SP2-IE-CLOSE-002.md); mecanismo integrado en web/integration-current-001, SHA 9411cc0fc454e60a597cbf3abd3ce16976698d6c, validado en [REC-003-RESULT](../development/work-packages/SP2/SP2-IE-REC-003-RESULT.md). Restauración ensayada con fixtures, rendimiento no acreditado y fallback conservador; futuras revisiones requieren admisión explícita. IE.4 conserva controles parciales de fidelidad. Complementa [contrato BE-12](BE-12-sync-contract.md), [matriz](BE-12-validation-matrix.csv) y [expediente REC-003](../development/work-packages/SP2/SP2-IE-REC-003.md). Ámbito inicial Parte I ES/EN, **PREVIEW_ONLY**, sin promoción, publicación ni escritura editorial.

## Ciclo

1. **Admitir:** Dirección aprueba la revisión editorial exacta, sus recursos, permisos, referencias, pares y modificaciones; actualizar lista admission.json, SHA/tamaño de blob, acta y mappings de bibliografía/investigación si corresponde. No inferir aprobaciones ni incorporar contenido por mera presencia en árbol. Cambios del manuscrito se efectúan en fuente editorial, nunca en derivados web.
2. **Fijar base:** comprobar rama técnica acumulativa y SHA de candidato, origen editorial disponible en Git en solo lectura y lockfile congelado. Crear una rama aislada de trabajo conforme autorización. Mantener el estado de mantenimiento **fuera del checkout** en directorio dedicado con custodia local controlada o privada expresamente autorizada; no subir al repositorio público los bytes del Libro no promovido. No usar la PoC como insumo.
3. **Generar:** primera vez sync.mjs --stage; posteriores sync.mjs --stage --reuse-from STATE. Validar que el exit code 1 es STOP deliberado: únicamente continuar con JSON status STOP, determinism PASS, validation PASS, staging existente. El manifiesto de salida registra procedencia; el grafo reúne dependencias de referencias hacia fuentes admitidas y relaciones fuente→derivado de colecciones. Cambios de contenido, altas, bajas, renombrados y enlaces se propagan con cierre inverso utilizando ambos grafos. El generador puede reutilizar bytes ya verificados exclusivamente si fuente/dependencias conocidas y no afectadas; comparar con regeneración completa (oráculo). Ante cobertura no demostrada, cambio técnico/autorización o discrepancia, volver a generación completa verificada. No se garantiza ahorro de CPU porque se ejecuta oráculo. Nunca publicar por un PASS.
4. **Registrar:** preview.mjs STAGING crea worktree detached; maintenance-cli.mjs capture STATE SYNC.json PREVIEW.json coteja todos los bytes de ambos, inventaría los derivados, cuatro páginas shell y config, valida SHA técnico y sin otros cambios rastreados. El estado guarda objetos por hash y manifiestos de revisión canónicos; CURRENT se cambia solo al verificar todos los objetos. Segunda aplicación equivalente conserva CURRENT, los objetos y los manifiestos sin diff; conservar registros de transición. Bajas y renombrados se reflejan en inventario nuevo sin borrar versiones previas. Bloqueo exclusivo, STOP si corrupción/colisión/ruta inválida; no editar objetos ni forzar un LOCK, diagnosticar en copia separada.
5. **Materializar y validar:** maintenance-cli.mjs materialize STATE DEST [ID] exige checkout del SHA técnico asociado y destino nuevo externo. Construye un archivo Git exclusivamente de web/, sin .git ni origen editorial, y aplica overlay validado; solo se sustituye astro.config.mjs si su base tiene hash previsto; rechaza colisiones y symlinks. Instalar dependencias bloqueadas y construir en destino, regenerar Pagefind desde todos los contenidos admitidos. QA de fidelidad, rutas/anclas, bilingüismo, matemática/tablas, recursos SVG, accesibilidad y regresión según cambio. No confundir build preview con build ordinario/release.
6. **Restaurar:** identificar ID SHA-256 de revisión anterior y su par editorial/técnico. maintenance-cli.mjs restore STATE ID verifica manifiesto y objetos y conmuta CURRENT sin borrar ajenos; materializar nuevamente en destino nuevo desde SHA exacto y verificar huellas. Si falta estado, recuperar desde custodia autorizada o regenerar de revisiones exactas y verificar contra manifiesto custodiado, sin dar por restaurado si falta evidencia. Ensayar A→B→A con fixtures o revisiones admitidas, nunca mediante modificación simulada de fuente editorial real.
7. **Custodia y cierre:** guardar en GitHub canónico actas, revisión, manifiestos (incluido de mantenimiento), hashes, evidencia QA, decisiones y reservas; guardar objetos/derivados en custodia autorizada compatible con no promoción. No asumir persistencia de runner; los ZIP de evidencias expiran y deben recibirse/custodiarse según procedimiento. Aceptación/transferencia de versión al build ordinario y publicación de producción F5 son decisiones separadas, no automatizadas por este mecanismo. Mantener TRACK por DEC-WEB-TRACK-007.

## Ejecución focalizada

Desde un checkout separado de la rama técnica autorizada, Node 22.23.5/npm 10.9.9, dependencias congeladas. GitHub Actions modalidad book-maintenance preferente. Ejemplo manual auxiliar (fuente editorial exacta obtenida previamente si falta, sin escribirla; comprobar SHA efectivo):

```bash
# En web/, definir un directorio dedicado NO existente fuera del checkout.
STATE="$HOME/TGCV-book-state"
EVIDENCE=$(mktemp -d)
npm ci --engine-strict --strict-peer-deps --include=optional
rc=0
reuse=()
if test -f "$STATE/CURRENT"; then reuse=(--reuse-from "$STATE"); fi
node scripts/book-sync/sync.mjs --stage "${reuse[@]}" > "$EVIDENCE/sync.json" || rc=$?
test "$rc" = 1 || exit 1
stage=$(node --input-type=module - "$EVIDENCE/sync.json" <<'NODE'
import {readFileSync} from 'node:fs';
const r=JSON.parse(readFileSync(process.argv[2],'utf8'));
if(r.status!=='STOP'||r.determinism!=='PASS'||r.validation.status!=='PASS'||!r.staging)throw Error('STOP sin staging válido');
console.log(r.staging);
NODE
) || exit 1
node scripts/book-sync/preview.mjs "$stage" > "$EVIDENCE/preview.json" || exit 1
node scripts/book-sync/maintenance-cli.mjs capture "$STATE" "$EVIDENCE/sync.json" "$EVIDENCE/preview.json" || exit 1
DEST="$EVIDENCE/autonomous"
node scripts/book-sync/maintenance-cli.mjs materialize "$STATE" "$DEST" || exit 1
(cd "$DEST/web" && npm ci --engine-strict --strict-peer-deps --include=optional && npm run build)
```

No ejecutar sobre checkout en uso, no promover resultados. Informar el ID de estado y manifiestos (sin transferir el manuscrito a canales no autorizados). Mantener reserva de publicación y de los recursos aún no admitidos.
