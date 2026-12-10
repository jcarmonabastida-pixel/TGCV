# PT0-TRANS-04B · B.3.1-R02 — Revisión independiente del candidato
Fecha: 2026-12-10. Dictamen: **APTO CONDICIONADO para preparar el control de publicación técnica y ensayo hospedado**; **STOP para publicación, activación, ejecución y aceptación del confinamiento mientras no exista autorización expresa posterior**. B.3.1, B.3 y B.2 siguen abiertos. R02 hosted: NOT RUN.

## Identidad y custodia independiente
- Autorización en ficha R02: `cb7d37ecd2201794ee54c04eae784dc532c051f7`.
- Fuente de verdad del expediente: repositorio privado `jcarmonabastida-pixel/TGCV-Exchange`, commit inmutable `a347998f5c5c5e56720bd6c22714e93347a08343`, carpeta `PT0/TRANS-04B/B.3.1-R02/`, dos archivos; commit consultado directamente.
- `PT0-TRANS-04B-B.3.1-R02-review.tar.gz`: 35687 bytes, SHA-256 `d425b56d4df10ee7665cd1b70517171a1d9eff19826c51116972f073ca78f622`, verificados independientemente a partir de bytes base64 recuperados por GitHub.
- `TRANSFER_MANIFEST.json`: 1161 bytes UTF-8, SHA-256 `4e5e9cc03979563a87e47abc7c4e6c0e4a4f88eca991bdcae2f920dfb1899c72`, verificados independientemente. Define clasificación privada, destino, padre de transferencia, base, árbol y NOT RUN.
- TAR/GZIP abierto independientemente: 24 entradas, una carpeta y 23 ficheros. `SHA256SUMS`: 23 identificadores; hashes calculados para los miembros y cotejados con la relación. `SHA256SUMS` 2042 bytes, SHA-256 `6cec90392080ccca0b9ce8f1e815318250ce25d94b859a074a159f9d30b25987`. El propio archivo de sumas no se autocita; es la entrada número 24 si se cuenta directorio y fichero de sumas.
- `candidate.patch`: 28324 bytes; SHA-256 independiente `7c50eb3a92cadb2348d46c99e9230ede353244973658ff0e5a24101fde4d47a2`. Candidato `22b5801281d044d950c411e1b7fd43c3cea52500`, derivado de base `2406d8eb3d28f84920f1e79804c076cbfb89586c` / árbol `cd8eaf80d3750c4db15606e137cb0ac80fccd2e1`. Reproducción `git apply --index`, `write-tree` y `cmp` PASS **según logs Cloud**, no ejecutada nuevamente por el revisor.
- Rama técnica remota consultada y aún en la base indicada. Cero publicaciones técnicas reportadas. No se modifican `main`, sus workflows ni los disparadores por esta revisión.
- Antecedentes LINUX-002 R02 run `48308368089`, R04 run `48321191416` muestran perfiles cargados `bwrap (enforce)` y `unpriv_bwrap (enforce)`. Custodia histórica privada en `TGCV-Evidence` commit `ac339be1285b0f6cba9ff8d579fdb6beb8222c10` consultada: dos ZIP, SHA256SUMS y registro. El hash del perfil original `11d39094f044f0cda0febb3ad517b830301da6b2ce929664af09ee9e4dd264f9` y su igualdad con los archivos originales son evidencias descritas por Codex en `logs/policy-provenance.log`; no se ha repetido extracción binaria de ambos ZIP históricos en esta revisión.

## Revisión estática del diff y perímetro
El parche modifica **exactamente**:
1. `.github/workflows/tgcv-web-feedback-linux-002.yml` (base blob `afc7513a7f208dd85218bf05eb8f17d7dd6808f8`).
2. `web/feedback-poc/job.py` (base blob `b02aaaeefd057d10c62c2ff7e8421053afe7327c`).
3. `web/feedback-poc/linux/b_observe.py` (base blob `bd95c08e2e9c0b0ab25af1d79fef34667daf1d70`).
4. `web/feedback-poc/templates/feedback.yml` (base blob `33789a03312bc28f4a4f1d7acd951588064e1048`).
5. `web/feedback-poc/test_r02.py` (nuevo).
Los cuatro blobs base coincidieron con la relectura independiente de GitHub en el commit técnico autorizado. El parche no edita AGENTS, código Astro, dependencias, main ni otros workflows. Las dos recetas de aprovisionamiento muestran el mismo reemplazo focalizado, y `test_r02.py` exige su equivalencia.

**Aprovisionamiento J02**: adopta `set -euo pipefail` y `checked` con etapa, retorno y tiempo; conserva presupuesto `min(44 s, deadline - monotonic - 23 s)` y `sudo -n timeout --kill-after=1s`; exige política global AppArmor antes y después, SHA-256 fijado del perfil distribuido y copia, ausencia de overrides locales (incluidos enlaces simbólicos), carga de ambas definiciones en `enforce` y parada por primer error. El pin fijo puede obligar a recalificar una actualización de Ubuntu; es una decisión fail closed, no un fallo silencioso.

**Observador J02**: en `b_observe.py` exige en fichero y securityfs `bwrap (enforce)` y `unpriv_bwrap (enforce)`, y lee del proceso vivo `/proc/PID/attr/apparmor/current`: lanzador `bwrap (enforce)` e hijo `bwrap//&unpriv_bwrap (enforce)`. Conserva las comprobaciones previas de ejecutable, UID, seccomp, identidad, namespaces, montajes, descriptores y entorno; devuelve al integrador prueba estructurada.

**Integrador J03**: `job.py` introduce `verify_isolation` y compara etiquetas exactas, política fijada, filtros de seccomp (hijo > lanzador), proceso e identidad, namespaces, montajes, canario, D03–D08 y resto de controles. No acepta etiquetas `unconfined`, `complain`, mixtas ni evidencia incompleta en ruta hosted `runUrl != None`. La prueba de integración usa dobles; la semántica y etiqueta efectiva real del hijo deben acreditarse en Ubuntu hospedado antes de aceptación.

## Matriz de validación documental y de logs
| Prueba | Dictamen |
| --- | --- |
| Integridad de los dos archivos Exchange y diff | PASS independiente |
| Estructura y archivos dentro del perímetro | PASS independiente |
| Identidad de cuatro blobs de base | PASS independiente |
| Pruebas focalizadas de contrato | 9/9 PASS registrado en log Cloud, no reejecutado |
| LINUX-002 | 11/11 PASS registrado en log Cloud |
| YAML/actionlint/Bash | PASS en logs Cloud, 17/17 bloques YAML |
| `npm run validate` | PASS en logs Cloud, 8/8 Vitest y build |
| Regresiones `test_feedback test_jobs test_b_guards` | 50/51, B12 ERROR tanto base como R02; no ocultar |
| Diagnósticos auxiliares | 20/23, tres ERROR tanto base como R02, `run_report` sin `expected` |
| Reaplicación y árbol exacto | PASS según log Cloud, no reproducido independientemente |
| AppArmor/Seccomp efectivo Ubuntu hosted; J02→J03 | **NOT RUN**; sin acreditación CF01 ni aceptación |
B12 ya fallaba en base por diferencia del workflow respecto de su referencia de preservación. No modificar umbral histórico ni considerar la suite global verde. Tres errores de diagnósticos son previos y siguen abiertos.

## Condiciones para levantar STOP
Requiere autorización posterior y separada de **publicación controlada del candidato en `web/pt0-feedback-poc`**, previa verificación exacta de base, árbol, diff, ruta, disparadores y ninguna ejecución automática no deseada. Otra autorización para el run focalizado hospedado, límites y vigilancia/abortos. En ese runner comprobar paquete/perfil/hashes y retorno por paso, perfiles cargados, transición efectiva de proceso vivo, seccomp/aislamiento y paso J02→J03; J04 y escenarios B01–B12 permanecen sujetos a su propio plan. Fallo/etiqueta contradictoria/ausencia de evidencia → STOP; nunca relajación automática de AppArmor o aceptación condicional de la evidencia. No cerrar B.3, B.2 ni PT0 por este informe.

## Alcance de independencia
Se inspeccionaron directamente desde GitHub bytes del expediente, estructura, sumas, diff, logs, bases Git y referencias históricas. **No se reejecutaron** pruebas Python/Node, `git apply` ni ensayos de kernel/runners; los PASS de ejecución se atribuyen a Codex Cloud. No se hizo commit técnico, push ni lanzamiento de Actions en la revisión.
