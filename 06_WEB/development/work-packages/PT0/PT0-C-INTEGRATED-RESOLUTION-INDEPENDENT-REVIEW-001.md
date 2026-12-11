# PT0-C-INTEGRATED-RESOLUTION-001 — Dictamen independiente de revisión técnica

**Fecha:** 2026-12-11. **Dictamen:** **APTO CONDICIONADO como candidato técnico integrado para preparar acreditación hospedada, sin acreditación positiva de J04 ni autorización de publicación, ejecución o API**. El contrato Git shallow queda corregido en la lógica del candidato y respaldado por pruebas; R03 sigue abierto.

## 1. Fuentes, alcance y trazabilidad

- [Paquete documental exacto](PT0-C-INTEGRATED-RESOLUTION-001/README.md), commit `5c9a9082d47963670253847723ba7b0ca938c70a`: `candidate.patch`, `SHA256SUMS`, `inventory.txt`, `tree.txt`, `tests.txt`, `README.md`. Recuperación directa a través del conector de GitHub.
- Base técnica `web/pt0-c-trust-witness@a17a9baa0bcc896d9135c2ef7a5ca7f62bd06efe`, árbol `8101214c1bbfac6101afde7462d6a2ae10d8b398`. El paquete no representa publicación técnica de la corrección. La rama auxiliar mantiene ese SHA.
- [Diagnóstico sistémico previo](PT0-C-INTEGRATED-BLOCKER-DIAGNOSIS-001.md) y [run W-003, 48796482215](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48796482215): `WITNESS_FIXTURE/SUBPROCESS/128` antes de J04.
- Se revisaron las nueve rutas y todos los hunks del parche, el código existente en la base y el registro de pruebas. **No se ejecutaron Actions ni API ni se alteró código**.

## 2. Integridad independiente: PASS

| Contraste | Resultado |
|---|---|
| Archivos documentales | 6/6 encontrados en el commit exacto |
| SHA-256 `candidate.patch` | `d45380075377f9fca6de62fcea913f0dc65d697847bc09ec40500dd00b12338c`, recalculado: PASS |
| SHA-256 inventario, árbol y pruebas | 3/3 recalculados y coincidentes con `SHA256SUMS`: PASS |
| Inventario / parche | Nueve rutas exactas; siete modificadas y dos nuevas; solo workflow auxiliar y `c_operational`: PASS |
| Blobs originales | 7/7 objetos Git anteriores corresponden a la base técnica exacta: PASS |
| Aplicación de hunks | 9/9 contextos aplicados y 9/9 SHA-1 de blobs posteriores reconstruidos iguales a los declarados: PASS |
| Árbol base reconstruido | `8101214c1bbfac6101afde7462d6a2ae10d8b398`, PASS |
| Árbol candidato reconstruido | `fee503b74f92ccab20a7cc533247e68da4eeda44`, PASS |

Se reconstruyó el árbol raíz con entradas, modos y SHA Git disponibles y los nueve blobs resultantes, **independientemente del informe productor**, sin crear refs ni commits en GitHub. Este control acredita la identidad del contenido del candidato, no que su código haya pasado el kernel o navegador hospedado.

## 3. Verificación independiente de causa y remediación

En `fixtures.py` original se ejecutaba `git fetch <checkout-local> <SHA>` seguido de `git checkout FETCH_HEAD`. El run W-003 usó `actions/checkout --depth=1`; el diagnóstico de W-003 fue `WITNESS_FIXTURE/SUBPROCESS/128`.

Además de la reproducción del productor con Git 2.56.1, esta revisión reprodujo **independientemente** la secuencia con **Git 2.47.3** y un repositorio superficial real:
- Fetch convencional desde el shallow: exit 0 con advertencia de rechazo de raíz shallow; checkout FETCH_HEAD: **rc=128** y HEAD inválido.
- Fetch explícito `--depth=1`, sin tags ni submódulos: exit 0 sin advertencia; checkout: **PASS**, HEAD exacto.

El candidato implementa en **`fixtures.fixture()` compartido** el transporte local `protocol.allow=never` y `protocol.file.allow=always`, `git fetch --depth=1 --no-tags --no-recurse-submodules -- <source> <SHA>`, más comprobaciones de identidad del HEAD fuente, árbol fuente, FETCH_HEAD commit/árbol, checkout, árbol provisional, padre del commit sintético y limpieza. Se inspeccionó que el origen deriva de la ruta revisada del checkout, no de un URL arbitrario; no hay necesidad de red remota.

**Dictamen del defecto:** incompatibilidad shallow **demostrada y corrección congruente, favorable**. La atribución histórica del subcomando exacto de W-003 continúa siendo **muy probable, no demostrada forensemente**, porque el log del runner carece del stderr Git de la operación concreta.

## 4. Inspección integrada de arquitectura y controles

| Familia | Comprobación | Dictamen |
|---|---|---|
| Git / cuatro casos | `fixtures.py` común a W, J01, J02, C04 y terminal. Identidad de SHA y árboles con shallow/full; subfases enumeradas `SOURCE_IDENTITY`, `GIT_INIT`, `GIT_FETCH`, `GIT_FETCH_HEAD`, `GIT_CHECKOUT`, `GIT_APPLY`, `GIT_TREE`, `GIT_COMMIT`, `GIT_CLEAN`. | Favorable por inspección; cuatro casos PASS reportados con Git 2.56.1. |
| Orden del workflow | Cuatro checkouts y preflight antes de provisión de npm/Chromium o política costosa; admisión, identidad y condiciones económicas preceden a ejecución. El terminal crea y valida TAR/árbol antes de aprovisionar. | Favorable; errores de fixture terminan tempranamente sin consumir paso de instalación. |
| Handoff | `prepared.json` en staging privado 0700, SHA-256 al output, verificación de digest, case, SHA y nonce antes de J04; para consumidores se revalidan run/artefacto/head; el worker vuelve a comprobar TAR, árbol y recibo después de aislamiento. | Favorable por inspección y negativas reportadas. |
| Aislamiento efectivo | El código mantiene `launch_j04.py`, Bubblewrap sin fallback, AppArmor, CapEff, NoNewPrivs, FDs, montajes readonly, red/egreso, falta de credenciales, instalación offline y Chromium sandbox/seccomp. | Sin regresión evidente en diff; **no existe PASS hospedado** del worker ni del renderer. |
| Observabilidad | `hosted_step.py` filtra salida de subprocesos y produce registro STOP limitado a fase/categoría/rc, SHA/nonce/run/plazo. Artefacto STOP separado y condicionado a admisión; artefacto de éxito no se produce ante fallo. | Favorable con observaciones abajo. |
| Pruebas | `tests.txt` informa **23 Python PASS y 4 comprobaciones JS PASS**, Git 2.56.1, caché npm 10.9.9 offline de 562 paquetes y cierre seguro en `LAUNCH_APPARMOR` Cloud. | Fuentes y casos revisados; **no reejecutados por el revisor** salvo la reproducción Git 2.47.3 descrita arriba. |

### Dos cautelas que deben preservarse durante la acreditación

1. **Nuevo preflight de TAR en runner confiable:** `prepared_tree()` realiza extracción `tarfile.extractall(filter="data")` y operaciones Git de verificación **antes del sandbox**, además de la comprobación original dentro de J04. Es una nueva superficie de procesamiento de contenido. Mantener el requisito de archivo de origen revisado, límites efectivos de tamaño/entradas, rechazo de symlinks/rutas fuera de alcance y ninguna ejecución de scripts/payload en esta fase. Confirmar expresamente los límites del productor/contrato en el preflight final. Si no pueden acreditarse, STOP antes de publicar o despachar.
2. **Semántica de STOP:** `identity_verified: true` de `hosted_step.py` solo se establece tras validar formato SHA/nonce, ID, intento y plazo dentro del supervisor; la identidad completa depende de la **admisión previa de GitHub**, no de ese campo por sí solo. Etiquetar o documentar esta dependencia cuando se interprete la evidencia. La ausencia de STOP JSON en un fallo externo a los pasos instrumentados no significa PASS. No publicar stderr/stdout crudos.

Las cautelas no justifican deshacer las mejoras ni reducir el aislamiento. Requieren comprobaciones de aceptación explícitas en el único preflight integral anterior a cualquier autorización futura.

## 5. Matriz de puertas

| Puerta | Dictamen independiente |
|---|---|
| **R01** | Pendientes custodia cifrada Ed25519, huella y ancla pública real. STOP productivo. |
| **R02** | Handoff de contrato reforzado; faltan productores y consumidores reales en host, recibos y huella. |
| **R03** | **Candidato integrado APTO CONDICIONADO**; Git shallow corregido/reproducido, preflight y FAIL seguro consistentes. Sin J04/Chromium positivos hospedados. |
| **R04** | Paquete documental verificado; rama técnica sin candidato publicado, rama operativa inexistente; publicación operativa STOP. |
| **R05** | API productiva STOP; ninguna inferencia ni consumo real. |

## 6. Recomendación

Conservar este candidato único como **base técnica revisada** para la eventual acreditación W siguiente. No regresar al ciclo de microparches. Antes de plantear un despacho, cerrar las dos cautelas en una verificación técnica sin Actions y registrar autorización expresa de publicación auxiliar y un nuevo despacho, con seguridad, coste, intento 1, cero reintentos, sin API. El PASS futuro de W afectará a R03, no cerrará automáticamente R01/R02/R04/R05.

**Estado inalterado:** 6/10 despachos consumidos, cuatro productores C reservados, ningún W adicional autorizado, coste API real USD 0 reportado; PT0 abierto, Fase 1 no iniciada, C01–C04 y publicación operativa STOP. Sin cambios en `main`, código remoto, permisos, secretos, rulesets ni gasto.
