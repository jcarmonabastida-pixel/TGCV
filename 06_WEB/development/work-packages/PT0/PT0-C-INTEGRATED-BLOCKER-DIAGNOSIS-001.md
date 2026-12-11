# PT0-C-INTEGRATED-BLOCKER-DIAGNOSIS-001 · Diagnóstico sistémico de W-001/W-002/W-003 y plan de superación del STOP

**Fecha:** 2026-12-11. **Naturaleza:** revisión técnica independiente y plan integral de remediación; **NO** es autorización para corregir código, publicar candidatos ni despachar Actions. **Estado:** 6/10 despachos consumidos, cuatro productores C reservados, ninguna nueva ejecución W autorizada; API real USD 0 reportados; PT0 abierto, Fase 1 no iniciada, C01–C04 y publicación operativa STOP.

## 1. Fuentes verificadas y límites

- [W-001, run 48786842075](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48786842075): npm 10.9.9 rechazó reutilizar `/dev/null` para `userconfig` y `globalconfig`; J04 no ejecutado.
- [W-002, run 48789461959](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48789461959): npm y aprovisionamiento Chromium PASS; fallo `CalledProcessError` sin fase; J04 no acreditado.
- [W-003, run 48796482215](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48796482215): commit técnico `a17a9baa0bcc896d9135c2ef7a5ca7f62bd06efe`, árbol `8101214c1bbfac6101afde7462d6a2ae10d8b398`, único intento 50 s, `PT0-J04 phase=WITNESS_FIXTURE error=SUBPROCESS rc=128`. Aprovisionamiento y limpieza PASS; J04 no iniciado. Log del job `150022882274`: `actions/checkout` ejecuta exactamente `git ... fetch --no-tags --prune --no-recurse-submodules --depth=1 origin a17a9baa0bcc896d9135c2ef7a5ca7f62bd06efe`. Cero artefactos, reintentos o API real. [Informe del productor W-003](PT0-C-TRUST-W-003-HOSTED-001.md).
- Código examinado en el SHA técnico exacto: `.github/workflows/tgcv-web-feedback-linux-002.yml`, `web/feedback-poc/c_operational/fixtures.py`, `hosted_terminal.py`, `j04_diagnostics.py`, `terminal.py`, `producer.py`. Las **cuatro** invocaciones de `actions/checkout` (J01, J02, C04_negative, terminal) omiten `fetch-depth`; por defecto la acción obtiene profundidad 1. `fixtures.fixture()` se usa en W, J01/J02 y terminal.
- Referencias externas para contraste: [checkout oficial (profundidad por defecto 1)](https://github.com/actions/checkout/blob/main/README.md) y [manual de git-fetch (raíces shallow)](https://git-scm.com/docs/git-fetch.html).
- No se dispone de stderr bruto del Git que falló en el runner; una causa concreta histórica de W-003/W-002 **no está demostrada**. Las pruebas independientes de Git siguientes se hicieron en un entorno local con **Git 2.47.3**, no en el runner Git 2.56.1, y no sustituyen acreditación hospedada.

## 2. Hallazgo reproducible transversal: checkout superficial y fixture Git

`fixtures.fixture()` verifica HEAD, inicializa otro repositorio y ejecuta:
```text
git init --quiet
git fetch --quiet <checkout-local> <SHA>
git checkout --quiet --detach FETCH_HEAD
... git apply / add / write-tree / commit-tree -p <SHA> / checkout ...
```

La fuente entregada por Actions es un checkout **shallow** (`--depth=1`). Una importación local convencional de ese commit a otro repositorio **puede rechazar el límite shallow**. Como `git fetch` puede reportar éxito aun avisando de la raíz rechazada, el siguiente `checkout FETCH_HEAD` falla con código 128. Ese comportamiento explica plausiblemente la fase `WITNESS_FIXTURE / SUBPROCESS / 128` y, de forma aún no demostrada, el `CalledProcessError` histórico de W-002.

### Experimento independiente, con Git real

Construidos repositorio de dos commits, checkout shallow de profundidad 1 y segundo repositorio vacío; ejecutadas llamadas con `GIT_CONFIG_NOSYSTEM=1`, `GIT_CONFIG_GLOBAL=/dev/null`, PATH, identidad y fechas fijas equivalentes a `fixtures.GIT_ENV`.

| Variante | Fetch | Checkout de FETCH_HEAD | Árbol / commit sintético |
|---|---|---|---|
| Checkout shallow + `git fetch <local> <SHA>` | 0, con advertencia de raíz shallow rechazada | **128**, FETCH_HEAD no válido | No alcanzado |
| Checkout shallow + `git fetch --depth=1 <local> <SHA>` | PASS | PASS | PASS |
| Checkout shallow + `git fetch --update-shallow <local> <SHA>` | PASS | PASS | PASS |
| Checkout completo + fetch convencional | PASS | PASS | PASS |

**Grado de confianza:** alto para el **defecto de compatibilidad reproducible**; causa específica de W-003 todavía inferida, no forense. El defecto es **transversal**: no limitar su corrección a `witness()`; `fixtures.fixture()` es una dependencia compartida por el circuito de productores/consumidores C.

## 3. Diagnóstico de arquitectura: por qué se consumieron tres ensayos sin J04

1. **Preflight no equivalente:** la revisión Cloud produjo fixtures en checkout que sí funcionaba, pero no reprodujo la combinación de source checkout superficial y Git del runner. Se necesitaban pruebas de contrato de los inputs/estado del sistema **en el mismo régimen que Actions** antes de atribuir seguridad.
2. **Orden de validación ineficiente:** la preparación de npm, Chromium y AppArmor se ejecutó **antes** de comprobar la reconstrucción Git del fixture. El trabajo más costoso se repitió para fallar en una dependencia previa.
3. **Observabilidad tardía:** W-002 reducía todos los fallos a `CalledProcessError`. W-003 identifica `WITNESS_FIXTURE`, pero agrupa varios comandos Git. Falta evidencia estructurada por operación confiable, sin divulgar stderr ni datos sensibles.
4. **Pruebas locales insuficientes para la diferencia de plataformas:** se probaron Git, archivos y guards en Cloud; el kernel/AppArmor de Cloud impide ejecutar J04 con el sandbox exacto. Los PASS sintéticos no son pruebas hospedadas.
5. **Ausencia de artefacto diagnóstico para fallos:** al saltarse `upload-artifact` cuando falla el paso terminal, se preserva el rechazo seguro, pero se reduce la capacidad de análisis causal post mortem. Un manifiesto seguro y separado de la prueba de éxito permitiría cerrar la brecha sin publicar stdout/stderr.

## 4. Propuesta de corrección INTEGRADA, todavía no autorizada para código

**Corrección principal:** hacer `fixtures.fixture()` compatible con repositorios fuente superficiales de forma explícita, preferiblemente usando `git fetch --depth=1` del SHA exacto desde el checkout local sin red, seguida de verificaciones estrictas de `FETCH_HEAD == head`, disponibilidad del objeto y árbol esperado. Una alternativa es `fetch-depth: 0` en los cuatro checkouts de Actions, pero exige obtener historia completa y puede elevar tiempo/transferencia; comparar con `--depth=1` antes de seleccionar. No desactivar controles de Git ni usar `safe.directory=*` o una fuente de red arbitraria.

**Cierre de contrato para las cuatro rutas C:** un único módulo de fixture compartido y probado para W, J01, J02, C04_negative y J03/terminal; comprobar que crea la misma base y árbol deterministas, con los mismos valores de `head` y registros, tanto si el source es shallow como completo. Mantener el bloqueo de identidades distintas, parches fuera de allowlist y acceso a repos no aprobados.

**Preflight previo a instalaciones costosas:** situar el test de Git/fixture (al menos caso W y los cuatro casos en seco) **antes** de apt, npm y Chromium en el job hospedado, con identidad y nonce verificados. Si falla, STOP con diagnóstico de operación y sin ejecutar cargas/paquetes.

**Diagnóstico seguro:** instrumentar en el supervisor confiable subfases enumeradas para `SOURCE_IDENTITY`, `GIT_INIT`, `GIT_FETCH`, `GIT_FETCH_HEAD`, `GIT_CHECKOUT`, `GIT_APPLY`, `GIT_TREE`, `GIT_COMMIT` y `GIT_ARCHIVE`; emitir solo fase/categoría/código y un booleano de estado verificado, sin argumentos, rutas, STDERR o salida del candidato. Aceptar diagnósticos hijos únicamente mediante allowlist cerrada; no confundir rechazo con PASS.

**Evidencia independiente de fracaso:** opcionalmente generar un pequeño JSON de control **construido por la capa de confianza** (`run_id`, SHA, nonce de despacho, nombre de fase, categoría, returncode, monotonic deadline y resultado STOP) y subirlo con `if: always()`, integridad/retención controladas, sin credenciales, inputs de pago, salida cruda, claves ni rutas privadas. Evidencia FAIL **no** equivale a prueba aceptada J04.

**Revisión preventiva del tramo posterior:** además del fixture, comprobar offline en el candidato único las interfaces de montaje de Bubblewrap, UID mapping, perfiles AppArmor exactos, caché npm fuera/dentro de J04, Playwright/Chromium, filtro seccomp incremental, no red, ausencia de credenciales, plazos y recepción del resultado. Los positivos de kernel, AppArmor y Chromium siguen pendientes de un host capaz de ejecutarlos.

## 5. Arquitectura de pruebas propuesta

```mermaid
flowchart TD
    A["Mandato específico y preflight de seguridad/coste"] --> B["Identidad exacta: ref / SHA / workflow / nonce"]
    B --> C["Checkout real de Actions: profundidad 1"]
    C --> D{"Preflight Git: fixture y TAR exactos"}
    D -->|FAIL| Z["STOP + diagnóstico seguro; sin npm ni Chromium"]
    D -->|PASS| E["Preparación exterior: npm / caché / Chromium"]
    E --> F{"Lanzador J04: policy / AppArmor / Bubblewrap"}
    F -->|FAIL| Z
    F -->|PASS| G["Worker aislado: mounts / namespaces / egress / FDs"]
    G --> H["Árbol e instalación offline; navegador con sandbox"]
    H --> I{"Prueba completa de J04"}
    I -->|FAIL| Z
    I -->|PASS| J["Recibo y evidencias positivas independientes"]
    J --> K["Revisión externa de R03; R01/R02/R04/R05 separadas"]
```

### Matriz de pruebas obligatoria antes de plantear un despacho

| Familia | Evidencia previa requerida |
|---|---|
| Git shallow/full | Reproducción del fallo anterior y PASS posterior con Git real; mismo tree y commit sintetizado; HEAD distinto, FETCH_HEAD vacío, árbol y TAR alterados se rechazan |
| Identidad y reintentos | Workflow, SHA/ref, nonce, intento 1, fecha límite, sin rutas ni refspecs no aprobados |
| Frontera segura | Sin fallback no aislado; política, AppArmor, mounts, FD, cap, egress y ausencia de credenciales verificados o STOP |
| npm/Chromium | Precarga lockfile, instalación offline, versionado SHA, sandbox habilitado, renderer seccomp adicional; errores negativos rechazados |
| Diagnóstico | Solo enumeraciones y códigos, sin salida libre; casos de error individual y regresiones pasados |
| Workflow | Un único candidato revisado, diff limitado, comprobación de permisos y coste, artefactos seguros de fallo y éxito diferenciados |

**Puerta de salida:** revisión independiente de un **paquete único** de código, pruebas y evidencia con los seis grupos completos. Solo entonces Dirección podría considerar un ensayo hospedado futuro. **No se concede ni consume despacho adicional mediante este documento**.

## 6. Matriz de puertas y continuidad

| Puerta | Dictamen |
|---|---|
| R01 | STOP: huella/custodia privada Ed25519 y ancla pública productiva pendientes |
| R02 | Identidad/nonce de W acreditados en Gate; prueba de recibo terminal y consumidores productivos pendientes |
| R03 | **STOP hospedado**: fallo previo a J04; incompatibilidad Git shallow reproducible; candidato de solución integrada por preparar, revisar y ejecutar en host |
| R04 | Rama auxiliar W-003 publicada; rama operativa inexistente; publicación operativa STOP |
| R05 | API productiva STOP; sin inferencia real |

**No cambiar:** `main`, permisos, secretos, rulesets, firma, entorno de pago, rama operativa, productores ni consumidores. No usar TinyFish. GitHub como fuente de verdad y Cloud-first, con GitHub Actions únicamente para acreditación hospedada autorizada, nunca como depurador a ciegas.

**Próxima actuación recomendable:** encargar a Codex Cloud **una sola integración correctiva y paquete de evidencias sin publicación técnica ni despacho**, comenzando por el contrato de Git shallow; completar revisión independiente antes de pedir autorización adicional. Mantener el techo actual **6/10**, cuatro despachos reservados y límite API USD 10.
