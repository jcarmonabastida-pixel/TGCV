# PT0-C-TRUST-W-003 · Revisión independiente del candidato

**Fecha:** 2026-12-11. **Dictamen:** **APTO para continuar la revisión técnica y preparar una futura prueba hospedada, NO acreditación positiva de J04 ni autorización de publicación/ejecución.** Sin nuevos despachos, consumo API ni cambios técnicos. W-002 sigue con causa histórica exacta no demostrada.

## 1. Fuentes exactas y base

- [Paquete documental W-003, commit `099730cfac692c6b7579f1bb051c7760ced31733`](https://github.com/jcarmonabastida-pixel/TGCV/tree/099730cfac692c6b7579f1bb051c7760ced31733/06_WEB/development/work-packages/PT0/PT0-C-TRUST-W-003): README.md, candidate.patch, inventory.txt, tree.txt, tests.txt y SHA256SUMS. Se releyeron sus contenidos y el diff completo con el conector GitHub.
- Base técnica `web/pt0-c-trust-witness@9b9901e95e2a0e174cb3f4517fab1120fbf95f32`, árbol Git `2be00f4287d65a41436d4ec75d3b79cbfa2b3fc4`; HEAD de rama técnica comprobado sin variación. Rama documental a `099730cf`. La rama operativa `web/pt0-codex-real` sigue ausente.
- Referencias anteriores conservadas: [run W-002 48789461959](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48789461959), [dictamen independiente de W-002](../PT0-C-TRUST-W-002-INDEPENDENT-REVIEW-001.md).

## 2. Integridad independiente: PASS

| Contraste | Resultado |
|---|---|
| Archivos del paquete documental | 6/6 visibles en commit exacto, con SHA de objeto Git |
| SHA-256 del parche | `247283ad6af55e501d26317862e0d7f567f48ea4a0c0332eeb8f3a59f46eacf8`, recalculado desde los bytes UTF-8 recuperados: PASS |
| SHA-256 de inventario, árbol y pruebas | 3/3 recalculados y coincidentes con SHA256SUMS: PASS |
| Rutas del parche/inventario | 11/11; 9 modificaciones y 2 nuevos archivos; todos bajo workflow Linux-002 y `web/feedback-poc/c_operational/`: PASS |
| Objetos base | 9/9 blobs anteriores del parche coinciden con la base técnica consultada en GitHub: PASS |
| Aplicación independiente de hunks | 11/11 sin diferencias de contexto; reconstrucción del contenido y cálculo Git SHA-1 de cada blob posterior coinciden 11/11 con el `index` del parche: PASS |
| Árbol raíz base | Reconstruido desde entradas y modos de GitHub: `2be00f4287d65a41436d4ec75d3b79cbfa2b3fc4`, PASS |
| Árbol raíz candidato | Reconstruido desde los 11 blobs corregidos, demás entradas originales y modos Git: `8101214c1bbfac6101afde7462d6a2ae10d8b398`, PASS |

No se creó ningún objeto, commit ni referencia técnica en GitHub durante esta reconstrucción. Las pruebas Python/Node del productor NO se volvieron a ejecutar en esta revisión; solo se contrastaron sus fuentes y el registro de resultados.

## 3. Inspección técnica de controles

### A. Diagnóstico de supervisor, lanzador y worker: favorable con limitaciones explícitas

- `j04_diagnostics.py` introduce fases `Phase` y categorías de error de enumeración cerrada, con registro fijo `PT0-J04 phase=… error=… rc=…`. El uso de `stage` oculta los mensajes y argumentos de las excepciones capturadas. `run_cli` imprime únicamente ese registro para fallos clasificados.
- `child_failure` admite el mensaje del hijo **solo** cuando el stderr entero coincide con el patrón, fase del subconjunto autorizado y categoría enumerada; texto previo/posterior, stderr libre o excesivo retrocede a fallo local `SUBPROCESS`, sin retransmitir salida cruda. Revisado el caso de `CalledProcessError` histórico: la nueva fase distingue Git, exportación, lanzamiento y verificación de evidencia.
- `hosted_terminal.py` crea el proceso `launch_j04.py` con `env` limpio, `close_fds=True`, `stdin=DEVNULL` y stdout/stderr capturados. El lanzador mantiene el rechazo ante fallos de AppArmor, Chromium, Bubblewrap, digest y políticas; no hay fallback al host.
- **Límite:** no es una garantía universal contra cualquier excepción Python ajena al conjunto capturado o fallo ajeno al proceso; el juicio de salida controlada se refiere a los caminos implementados y probados. La transcripción de pruebas `test_allowlisted_child_failure_does_not_relay_stderr` confirma una regresión local reportada, no reejecutada aquí.

### B. Identidad de testigo/nonce: PASS de contrato estático

- El workflow incorpora `PT0_WITNESS_NONCE: ${{ inputs.dispatch_nonce }}`. El supervisor exige un nonce hexadecimal de longitud 32 y lo incorpora al recibo del testigo, sustituyendo el literal de 32 ceros de W-002. Se conservan las comprobaciones del Gate, referencias, SHA, identidad y límites temporales.
- Esto corrige un defecto de vinculación de identidad del testigo, pero no acredita todavía tránsito real hasta el worker.

### C. Prueba de aislamiento y Chromium: defensa reforzada; positivo hospedado pendiente

- El worker conserva verificaciones positivas de namespaces net/pid/mnt distintos; etiqueta AppArmor exacta; CapEff=0; NoNewPrivs=1; ausencia de rutas del host y descriptores heredados; montajes revisados readonly; loopback propio y denegación del host; denegación de ruta IPv4/IPv6. Para C03 añade comprobación de montaje readonly del paquete Chromium.
- `isolation_evidence(chromium)` construye la forma esperada **solo después de que `witness()` efectúe los controles**; el supervisor ahora exige igualdad canónica del bloque completo y booleano estricto `chromium_renderer_sandbox is True` para C03; falta de evidencia, valores parciales y enteros que sustituyan booleanos son rechazados por las condiciones del código.
- `chromium_witness.cjs` conserva `chromiumSandbox: true`, rechazo de flags de bypass, estado `Seccomp=2` y `NoNewPrivs=1`; exige además `Seccomp_filters` de cada renderer estrictamente superior al del proceso browser. Es una señal adicional conservadora de instalación de filtros, no prueba causal por sí sola de qué componente los instaló. Una incompatibilidad de la observabilidad del PID/browser produce rechazo, no bypass.
- Las pruebas del productor `test_proof_requires_positive_chromium_and_isolation_evidence` y cuatro comprobaciones JS constan PASS en `tests.txt`. **No constituyen evidencia positiva de kernels, mounts, AppArmor o Chromium hospedados.**

### D. Reproducibilidad y alcance de pruebas

`tests.txt` recoge 16/16 Python (8,057 segundos), 4/4 comprobaciones JS y comprobaciones declaradas de YAML, sintaxis, Git y Cloud. El examen independiente corrobora la presencia y lógica de las pruebas, pero **no las ha ejecutado de nuevo en el runner hospedado ni en entorno Linux equivalente**. La prueba Cloud informa un rechazo esperado `phase=LAUNCH_APPARMOR error=REJECTED` y un fallo de uid_map de namespace; confirma parada segura local, no explica el subproceso exacto de W-002.

## 4. Observaciones y condición de continuidad

1. **No se ha demostrado la causa original exacta de W-002**. La instrumentación de W-003 está destinada a localizarla, no a reinterpretar el pasado. No cambiar las garantías de aislamiento en función de esa causa aún desconocida.
2. Mantener el rechazo estricto de pruebas incompletas; no simplificar el bloque de aislamiento ni convertir la señal incremental de filtros seccomp en excepción permisiva.
3. Antes de una ejecución hospedada, repetir control de diff/árbol exacto, validación de inputs de workflow y costes, y exigir autorización independiente de nueva publicación técnica y despacho. Un PASS de este candidato no constituye por sí mismo autorización de Actions.
4. Si un nuevo testigo falla, conservar su fase/categoría/código y la ausencia de material sensible; cualquier modificación posterior debe seguir los límites de Dirección.

## 5. Matriz de puertas

| Puerta | Dictamen |
|---|---|
| R01 | STOP productivo: ancla pública inerte, custodia cifrada/huella pendiente. |
| R02 | Contrato de nonce y entrega reforzado localmente; consumidor real y automatización integral pendientes. |
| R03 | **APTO como candidato técnico verificable**, sin evidencia positiva hospedada de J04/Chromium. |
| R04 | Paquete documental íntegro, rama técnica W-002 sin publicar W-003, rama operativa ausente; publicación operativa STOP. |
| R05 | API productiva STOP; sin inferencia ni gasto nuevo. |

**Dictamen final: APTO CONDICIONADO PARA REVISIÓN/PLANIFICACIÓN DE ENSAYO HOSPEDADO.** No habilita ejecución, despliegue, rama operativa ni consumidores/productores.

**Continuidad exacta:** 5/9 despachos consumidos, cuatro productores C reservados, ningún W adicional autorizado, coste API reportado USD 0 y límite USD 10, Plus-first; PT0 abierto, Fase 1 no iniciada, C01–C04 y publicación operativa en STOP. Sin modificación de `main`, permisos, secretos, rulesets ni ramas técnicas.
