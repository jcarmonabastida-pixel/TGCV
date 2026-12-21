# Compilar y abrir la web integrada en WSL

Usar WSL 2 con Git, Node.js 22.23.5 y npm 10.9.9. Ejecutar desde el sistema de archivos de Linux, por ejemplo en `~/src`. El repositorio candidato es público. El SHA técnico se fija en [el acta de recepción](README.md). La Parte I del libro ES/EN se materializa en un worktree temporal y conserva el régimen PREVIEW_ONLY.

```bash
set -e
candidate=2b087510ea0113abca070fb0b7728579aaf06312
branch=web/pt4-demostrador-integrado-r5-interactive
git clone --branch "$branch" --single-branch https://github.com/jcarmonabastida-pixel/TGCV.git TGCV-R5
cd TGCV-R5
git switch --detach "$candidate"
test "$(git rev-parse HEAD)" = "$candidate"
cd web
test "$(node --version)" = v22.23.5
test "$(npm --version)" = 10.9.9
export ASTRO_TELEMETRY_DISABLED=1
npm ci --engine-strict --strict-peer-deps --include=optional
npm run check
npm run test
npm run test:moi
node --test scripts/book-sync/*.test.mjs
```

Generar el libro en la misma revisión y en la misma terminal. El código de salida 1, con `STOP` y ambas validaciones `PASS`, es el resultado esperado del paso de staging.

```bash
editorial=$(node -p "require('./scripts/book-sync/admission.json').editorial_commit")
git cat-file -e "$editorial^{commit}" || git fetch --no-tags --depth=1 origin "$editorial"
report=$(mktemp -d)
rc=0
node scripts/book-sync/sync.mjs --stage > "$report/sync.json" || rc=$?
test "$rc" = 1
stage=$(node --input-type=module - "$report/sync.json" <<'NODE'
import { readFileSync } from 'node:fs';
const r = JSON.parse(readFileSync(process.argv[2], 'utf8'));
if (r.status !== 'STOP' || r.determinism !== 'PASS' || r.validation.status !== 'PASS' || !r.staging) throw new Error('Rejected staging');
console.log(r.staging);
NODE
)
node scripts/book-sync/preview.mjs "$stage" > "$report/preview.json"
root=$(node --input-type=module - "$report/preview.json" "$candidate" <<'NODE'
import { readFileSync } from 'node:fs';
const r = JSON.parse(readFileSync(process.argv[2], 'utf8'));
if (r.status !== 'PREVIEW_ONLY' || r.head !== process.argv[3] || r.source !== process.argv[3] || !r.root) throw new Error('Rejected preview');
console.log(r.root);
NODE
)
test "$(git -C "$root" rev-parse HEAD)" = "$candidate"
cd "$root/web"
npm ci --engine-strict --strict-peer-deps --include=optional
TGCV_BOOK_PREVIEW=1 npm run build
TGCV_BOOK_PREVIEW=1 npm run preview -- --host 127.0.0.1 --port 4322
```

Desde Windows o WSL, abrir [Inicio ES](http://127.0.0.1:4322/), [Home EN](http://127.0.0.1:4322/en/), [Experimenta ES](http://127.0.0.1:4322/experimenta/), [Experiment EN](http://127.0.0.1:4322/en/experiment/), [Libro ES](http://127.0.0.1:4322/library/book/) y [Book EN](http://127.0.0.1:4322/en/library/book/). Desde las páginas de documentación, abrir el buscador y probar un término de cada idioma. En Experimenta, seguir el acceso a MOI y al Playground. Consulta también el pie legal de Inicio. El preview sirve el `dist` de la web completa en loopback. La generación del libro queda en el worktree temporal y el informe `preview.json` confirma `PREVIEW_ONLY`. Parar el proceso con Ctrl+C al terminar.

Experimenta muestra siempre la entrada con las tres opciones. Para retomar una sesión, elige Recuperar caso o paquete y confirma Abrir caso guardado.

Las versiones del bloque reproducen la configuración de Actions. La comprobación complementaria en Cloud registró Node 24.22.3, npm 11.19.1 y Python 3.12.14. Los resultados de aceptación se atribuyen al SHA técnico y al entorno indicado en el expediente.
