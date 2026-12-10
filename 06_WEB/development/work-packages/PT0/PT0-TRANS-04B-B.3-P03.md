# PT0-TRANS-04B · B.3-P03 — Integración y publicación controlada
Estado: AUTORIZADO por Dirección el 2026-12-10: reconstrucción y verificación material, un commit y push exclusivamente a web/pt0-feedback-poc, activación manual sin despacho, 30 minutos y un ciclo, parada ante discrepancia o riesgo de ejecución automática, persistencia documental de resultados. No autoriza despacho Actions, main ni F1.
Referencias: P01, P02 (resultado fijado en fc7433e22559b56a2410cd62f526c6b9f6515270), B.2.7-B y ambos AGENTS.
## Alcance propuesto
Codex Cloud, máximo 30 minutos, un ciclo, rama exclusiva web/pt0-feedback-poc. Base remota exacta e3c9c84cf36f3b2bbe73bc4a0bdc3cca0d70928f. main debe permanecer b77a2f8e169aa7adc503778dd464888b600fd81b.
1. Recuperar expediente Exchange exacto 02e57da1137cef32e868df194978e2bda52680d5, verificar 37262 bytes, SHA256 06b2b0d2c5acaf40a7e9fbfeadf30d36304536aa4bf5f7be035745459c84c75e y 19/19 hashes. Reconstruir E01, SHA256 07e63907f510b70cd8912dac053f311e80f204a2c02534b918dba3111666936b, árbol 509374cd09987647f1310f229cc21c78944b508b, 13 rutas.
2. Reproducir delta P02 mediante script del informe, verificar 29254 bytes, SHA256 133360f2a814cbc9589449e9fe54d43a1b0ce762424084d3cf4c4b2c3a729742, única ruta .github/workflows/tgcv-web-feedback-linux-002.yml, blob afc7513a7f208dd85218bf05eb8f17d7dd6808f8, árbol final cd8eaf80d3750c4db15606e137cb0ac80fccd2e1. STOP ante discrepancia.
3. Revisar todos los workflows activos de la rama y reglas de disparo (incluidos push, workflow_run y dependencias externas); no publicar si no se puede excluir razonablemente ejecución automática. No confiar exclusivamente en [skip ci]. Verificar permisos, inputs SHA:case, actionlint, Bash/YAML, 13 casos de input, perímetro, árbol y diff. No corregir ni ampliar alcance.
4. Si todos los controles pasan y existe autorización expresa, crear un único commit con padre exacto base, árbol final exacto, identidad real del ejecutor, mensaje ci(web): prepare PT0 feedback hosted activation [skip ci]. Registrar SHA efectivo; no suplantar autoría ni exigir SHA hipotético.
5. Verificar cabeza remota inmediatamente antes de push; push normal fast-forward exclusivamente a rama técnica, sin force, sin PR, sin main. Si divergencia STOP. Releer commit, padre, árbol, 14 rutas, blob workflow, main y runs asociados. Si aparece ejecución inesperada, informar inmediatamente y no despachar nada; no presumir cero runs sin comprobación.
6. Entregar dictamen, evidencias, SHA definitivo, enlace y estado de runs; preservar registros. Sin nueva transferencia Exchange salvo autorización separada. B.3.1/B.3.2 requieren autorización individual posterior; B.2 sigue abierto. No API del circuito, no nuevas dependencias, no F1.


## Dictamen del primer intento P03 (2026-12-10) — STOP sin publicación
E01 reconstruido: 37262 bytes, SHA256 06b2b0d2c5acaf40a7e9fbfeadf30d36304536aa4bf5f7be035745459c84c75e, 19/19 sumas, diff E01 SHA256 07e63907f510b70cd8912dac053f311e80f204a2c02534b918dba3111666936b, árbol 509374cd09987647f1310f229cc21c78944b508b, 13/13 rutas PASS reportados. Delta P02 no ejecutado por ausencia del script en ficha y checkout. 57 workflows de base: 56 YAML analizables; 13 push filtrados, ningún workflow_run detectado; VIATRA histórico con encabezado workflow_dispatch, YAML no analizable. Endpoint administrativo de webhooks HTTP 403. Sin commit/push ni Actions; cabezas técnicas y main verificadas independientemente e3c9c84cf36f3b2bbe73bc4a0bdc3cca0d70928f y b77a2f8e169aa7adc503778dd464888b600fd81b. Sin SHA definitivo ni enlace publicación. B.2 abierto. STOP observado.
### Corrección documental: receta P02 autocontenida
El script íntegro estaba en la entrega P02 a Dirección pero no en la ficha. Insertarlo aquí evita un nuevo bloqueo evitable. La siguiente receta se ejecuta en checkout/índice aislado. No autoriza commit ni publicación si faltan controles.

~~~bash
set -eu
candidate=509374cd09987647f1310f229cc21c78944b508b
activated=cd8eaf80d3750c4db15606e137cb0ac80fccd2e1
route=.github/workflows/tgcv-web-feedback-linux-002.yml
patch=PT0-TRANS-04B-B.3-P02-activation.patch

scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
export GIT_INDEX_FILE="$scratch/index"

git show "$candidate:web/feedback-poc/templates/feedback.yml" > "$scratch/source"
python3 - "$scratch/source" "$scratch/proposed" <<'PY'
from pathlib import Path
import sys
source = Path(sys.argv[1]).read_text()
edits = [
    (
        '# Inactive template. Activation and real runners require separate authorization.\n'
        'name: TGCV Feedback B.1 synthetic',
        'name: TGCV PT0-FEEDBACK-LINUX-002',
    ),
    (
        '      case:\n        required: true\n        type: choice\n'
        '        options: [initial-pass, correction]\n',
        '',
    ),
    (
        '''        id: start
        env:
          REVIEWED_SHA: ${{ inputs.reviewed_control_sha }}
        run: |
          test "$POC_CONTROL" = "$REVIEWED_SHA"''',
        '''        id: start
        shell: bash
        env:
          REVIEWED_CONTROL: ${{ inputs.reviewed_control_sha }}
        run: |
          [[ "$REVIEWED_CONTROL" =~ ^([0-9a-f]{40}):(correction|initial-pass)$ ]]
          reviewed_sha="${BASH_REMATCH[1]}"
          dispatch_case="${BASH_REMATCH[2]}"
          test "$POC_CONTROL" = "$reviewed_sha"''',
    ),
    (
        r"""          printf 'epoch=%s\n' "$(date +%s)" >> "$GITHUB_OUTPUT" """.rstrip(),
        r"""          printf 'epoch=%s\ncase=%s\n' "$(date +%s)" "$dispatch_case" >> "$GITHUB_OUTPUT" """.rstrip(),
    ),
    ('POC_CASE: ${{ inputs.case }}', 'POC_CASE: ${{ steps.start.outputs.case }}'),
]
for old, new in edits:
    assert source.count(old) == 1
    source = source.replace(old, new, 1)
Path(sys.argv[2]).write_text(source)
PY

blob=$(git hash-object -w "$scratch/proposed")
test "$blob" = afc7513a7f208dd85218bf05eb8f17d7dd6808f8
git read-tree "$candidate"
git update-index --cacheinfo "100644,$blob,$route"
test "$(git write-tree)" = "$activated"
test "$(git diff --name-only "$candidate" "$activated")" = "$route"
git diff --no-ext-diff --no-textconv --full-index --binary \
  "$candidate" "$activated" -- "$route" > "$patch"
printf '%s  %s\n' \
  133360f2a814cbc9589449e9fe54d43a1b0ce762424084d3cf4c4b2c3a729742 \
  "$patch" | sha256sum --check
~~~

### Interpretación del HTTP 403 de webhooks
La consulta administrativa puede estar vedada al token de Codex aunque la lectura de workflows sea válida. Registrar NOT ACCESSIBLE (403), que no significa ausencia de hooks ni demuestra riesgo efectivo. Verificar los disparadores GitHub visibles, estado del registro Actions, PRs y dependencias accesibles; STOP ante indicio positivo de ejecución automática, dependencia activa no descartable con los controles disponibles o discrepancia de rutas. Si solo subsiste la imposibilidad de consultar un endpoint administrativo, registrar la incertidumbre residual sin afirmar cobertura completa; exigir justificación explícita de que el riesgo es compatible con el perímetro antes de cualquier commit/push. No relajar controles técnicos ni ejecutar Actions. Completar preflight material pendiente (actionlint, sintaxis, inputs, perímetro, árbol, diff) antes de publicar. No ampliar alcance ni transferencias.


## Autorización expresa de reanudación (2026-12-10)
Dirección autoriza un segundo ciclo de Codex Cloud de máximo 30 minutos, mismo perímetro P03. Reutilizar reconstrucción previa si está disponible y se verifica su integridad; en otro caso reconstruir exacto. Ejecutar receta P02 autocontenida, verificar delta, completar controles técnicos y evaluar riesgo residual HTTP 403 sin ampliar permisos. Publicar un único commit solo si se satisfacen todos los controles; STOP en caso contrario. Sin main, despacho Actions, F1 ni nueva transferencia Exchange. Persistir resultados. Se corrigen asimismo los escapes de dólar introducidos en la transcripción documental de la receta, sin alterar sus identidades esperadas.


## Dictamen final de publicación y comprobación independiente (2026-12-10)
**APTO — B.3-P03 PUBLICADO.** Ejecutor Codex reporta el segundo ciclo P03 completo: expediente Exchange SHA256 06b2b0d2c5acaf40a7e9fbfeadf30d36304536aa4bf5f7be035745459c84c75e, 19/19 sumas, E01 13/13, diff de activación 29254 bytes SHA256 133360f2a814cbc9589449e9fe54d43a1b0ce762424084d3cf4c4b2c3a729742; actionlint, YAML, 17 bloques Bash, 13 casos SHA:case, permisos y git diff --check PASS **reportados por ejecutor, no reejecutados independientemente**.

**Comprobación independiente en GitHub:** commit definitivo https://github.com/jcarmonabastida-pixel/TGCV/commit/2406d8eb3d28f84920f1e79804c076cbfb89586c, SHA 2406d8eb3d28f84920f1e79804c076cbfb89586c, padre e3c9c84cf36f3b2bbe73bc4a0bdc3cca0d70928f (PASS), árbol cd8eaf80d3750c4db15606e137cb0ac80fccd2e1 (PASS), 14 rutas esperadas (PASS), workflow publicado .github/workflows/tgcv-web-feedback-linux-002.yml blob afc7513a7f208dd85218bf05eb8f17d7dd6808f8 (PASS), cabeza remota web/pt0-feedback-poc 2406d8eb3d28f84920f1e79804c076cbfb89586c (PASS), main b77a2f8e169aa7adc503778dd464888b600fd81b intacto (PASS). Metadatos de autor y committer: Codex. Consulta independiente Actions por head_sha: 0 ejecuciones; consulta separada event=push: 0. No acciones despachadas por ChatGPT. Workflow publicado solo workflow_dispatch, único input obligatorio reviewed_control_sha, permissions globales vacíos.

**Riesgo residual:** Codex revisó 13 disparadores push filtrados, ausencia de workflow_run/repository_dispatch/PR vinculadas/despliegues visibles y workflow VIATRA histórico deshabilitado. API webhooks HTTP403: NOT ACCESSIBLE; no acreditar ausencia de hooks externos. Un resultado cero ejecuciones es una instantánea y no reemplaza monitorización futura. Cobertura de ejecución hospedada B.3.1/B.3.2 y controles B01–B12 pendiente. B.2 abierto, B.4 no cerrado, F1 sin autorización. B.3.1 y B.3.2 requieren cada una autorización expresa previa con SHA fijo, caso y límites; sin nuevas modificaciones a main ni despacho en este acto.

**Próximo control recomendado:** preparar ficha B.3.1 (correction) con contrato de ejecución, evidencia/custodia y vigilancia de límites, someter a aprobación de Dirección antes de usar Run workflow. No inferir aceptación funcional de la publicación.
