# PT0-C-BOUNDARY-HOSTED-INDEPENDENT-REVIEW-001 — Dictamen independiente

**Fecha:** 2026-12-11. **Dictamen:** **PASS** del ensayo hospedado de frontera C **en la topología ficticia autorizada**. No constituye acreditación del transporte productivo ni autoriza API real. **C01–C04 STOP; PT0 abierto; Fase 1 no iniciada.**

## Fuentes contrastadas directamente en GitHub

- [Commit técnico `1c44bba19429f5bc369990873a2406016dcee1f5`](https://github.com/jcarmonabastida-pixel/TGCV/commit/1c44bba19429f5bc369990873a2406016dcee1f5) y [diff](https://github.com/jcarmonabastida-pixel/TGCV/compare/fc7e9a939fb3757e4ddf440aa79142f79e9cfd84...1c44bba19429f5bc369990873a2406016dcee1f5): comparación remota **ahead_by=1, behind_by=0**, base exacta `fc7e9a939fb3757e4ddf440aa79142f79e9cfd84`, **nueve rutas**: workflow auxiliar, `b_sandbox.py`, seis módulos `c_boundary` (`broker.py`, `mediator.py`, `protocol.py`, `test_protocol.py`, `verify.py`, `worker.py`) y `linux/b_observe.py`.
- [Run `48692932227`](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48692932227) recuperado mediante GitHub: `workflow_dispatch`, `workflow_id=446927310`, rama `web/pt0-c-boundary-resolution`, head SHA técnico exacto, `run_attempt=1`, `completed/success`, **2026-12-11 01:47:01–01:47:49 UTC (48 s)**.
- [Job `149672710690`](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48692932227/job/149672710690), único job `boundary`, todos los pasos success. Log remoto leído directamente y cotejado con [log documental](PT0-C-BOUNDARY-HOSTED-001-proof.log).
- [Artefacto `16477626859`](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48692932227/artifacts/16477626859), nombre `c-boundary-proof-48692932227-1`, 346 bytes, no caducado al consultar, digest declarado por GitHub `sha256:e24fb68862dc71dd26bd1d463505efd1d5c7122a2b340c289ba20b9414578a00`; coincide con metadatos conservados y log del uploader. **No se repitió una descarga y hashing binario del ZIP** en esta revisión.
- [Informe del productor](PT0-C-BOUNDARY-HOSTED-001-REPORT.md), [metadatos de run](PT0-C-BOUNDARY-HOSTED-001-run.json), [job](PT0-C-BOUNDARY-HOSTED-001-job.json), [artefactos](PT0-C-BOUNDARY-HOSTED-001-artifacts.json), [proof.log](PT0-C-BOUNDARY-HOSTED-001-proof.log) recuperados por commit documental exacto `fac7026075dd9e1e0587f4e14ce57883704e7e39`.

## Matriz de resultados

| Control | Evidencia corroborada | Dictamen |
|---|---|---|
| Identidad y aislamiento del candidato | Un commit técnico sobre base autorizada, nueve rutas, rama auxiliar; workflow manual, checkout sin credencial persistente, job con `contents:read` y sin entorno de secreto según informe y pasos recuperados | PASS en el perímetro publicado |
| Herramienta nativa | `native`: CLI rc=1, una petición ficticia, `confined_worker_result=false` | PASS |
| Argumento fuera de esquema | `invalid-operation`: CLI rc=1, dos peticiones ficticias, `confined_worker_result=false` | PASS |
| SSE truncado | `truncated`: CLI rc=1, una petición ficticia, `confined_worker_result=false` | PASS |
| Frontera conjunta positiva | `positive`: CLI rc=0, tres peticiones ficticias y `confined_worker_result=true`; job y observador validan el resultado antes de finalizar. El informe describe testigos AppArmor enforce, seccomp modo 2, mounts, namespaces, descriptores, red aislada, integridad final. | **PASS de la topología hospedada con proveedor y credencial ficticios** |
| Transporte productivo de OpenAI | No se usó conexión productiva ni credencial real | **NO ACREDITADO** |
| Protección efectiva/credenciales/modelo/margen | Persisten evidencias administrativas faltantes de rama `web/pt0-codex-real`, roles, token, disponibilidad `gpt-5.5` y saldo/uso del proyecto | **PENDIENTE** |
| Consumidor terminal J03/J04 | Protocolo y adaptador preparados, pero workflow operativo C no instalado; falta integración/aceptación | **PENDIENTE** |

La documentación conserva solamente booleanos y conteos de la prueba de frontera, no un registro crudo de todos los campos del observador. El dictamen está fundado en la lógica del candidato técnico, el estado del job y los resultados de la prueba recuperados; **no equivale a repetir el ensayo de forma independiente**.

## Continuidad, límites y decisión

La autorización `DEC-PT0-C-BOUNDARY-HOSTED-001` se consumió: **3 de 7 despachos realizados** (CF03/B10, H01–H06 y frontera C); los **cuatro restantes permanecen reservados** a C01–C04. El informe reporta cero API atribuible al ensayo, coherente con el uso de proveedor simulado; no se consultó facturación privada. Mantener objetivo USD 10 y modalidad Plus-first.

El bloqueo técnico de *confinamiento conjunto de la ruta ficticia* puede marcarse **cerrado en alcance**. No cerrar automáticamente la seguridad de inferencia real: faltan transporte productivo, administración de rama/permisos, acceso al modelo y margen, y conexión terminal efectiva del consumidor J03/J04. No reutilizar uno de los cuatro despachos C como preflight, no modificar `main` ni controles sin autorización.

**Resultado para Dirección:** aceptar el PASS acotado del ensayo y continuar por preparación e inspección documental de las puertas residuales. C01–C04 con API real **STOP**; aceptación final de PT0 y apertura de F1 reservadas a Dirección.
