# PT0-C-BOUNDARY-HOSTED-001 — Resultado del ensayo conjunto

**11 de diciembre de 2026. PASS de la frontera integrada CLI–LINUX-002 con proveedor y credencial ficticios. C01–C04 con API real siguen STOP.** Referencia aprobada [44b55727](https://github.com/jcarmonabastida-pixel/TGCV/commit/44b55727fc95ebaed9ad73c4ccb280b59e49f142). Se reutilizaron los dictámenes B12, CF03/B10 y H01–H06 y el [dictamen independiente de este candidato](PT0-C-BOUNDARY-RESOLUTION-INDEPENDENT-REVIEW-001.md). No se repitieron sus ensayos.

## Publicación y preflight

Se recuperó el [parche autorizado](PT0-C-BOUNDARY-RESOLUTION-001.patch) desde [1bed7c69](https://github.com/jcarmonabastida-pixel/TGCV/commit/1bed7c699f72bf708275d58a8195e98ce21e3ada) por Git y por descarga de contenido GitHub. Coincidieron los bytes y el SHA-256 `d4b3c7481e3514347fd80e843e20d5bb3ad73cf27e354d3d09273fb28773e4d1`. Desde `fc7e9a939fb3757e4ddf440aa79142f79e9cfd84` se reconstruyó el árbol `4167606321d56eff79a846c3a3460ea52d70896a`, exactamente las nueve rutas autorizadas. Se verificaron whitespace, estructura YAML, sintaxis Bash, disparadores visibles, workflow registrado 446927310 activo y disparo exclusivamente manual. El job único fijó Ubuntu 24.04, límite interno de 10 minutos, permisos contents:read, sin entorno de secretos, checkout con persistencia desactivada y acciones fijadas por SHA. Se verificaron guardas de repositorio, rama, SHA, evento e intento.

Se publicó el [commit 1c44bba](https://github.com/jcarmonabastida-pixel/TGCV/commit/1c44bba19429f5bc369990873a2406016dcee1f5) exclusivamente en `web/pt0-c-boundary-resolution`. Relectura PASS de ref, commit, padre, árbol, [diff](https://github.com/jcarmonabastida-pixel/TGCV/compare/fc7e9a939fb3757e4ddf440aa79142f79e9cfd84...1c44bba19429f5bc369990873a2406016dcee1f5) y blobs de las nueve rutas. No había runs previos para el SHA ni ejecuciones en cola/en curso del workflow registrado al despachar.

## Resultado y alcance

[Run 48692932227](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48692932227), [job 149672710690](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48692932227/job/149672710690). Un único POST manual, HTTP 204, intento 1, cero reintentos, conclusión success. Desde creación a conclusión, 01:47:01–01:47:49 UTC, **48 s**. El job y cada paso concluyeron con éxito. Logs del job cotejados con el artefacto. Los hashes del tarball y binario coincidieron con los fijados. La prueba usó exclusivamente el proveedor loopback y credencial ficticia.

| Caso | Salida del CLI | Peticiones ficticias | Resultado confinado |
|---|---:|---:|---|
| Herramienta nativa | 1 | 1 | Rechazo antes de obtener resultado del worker |
| Argumento fuera de esquema | 1 | 2 | Rechazo antes de obtener resultado del worker |
| SSE truncado | 1 | 1 | Rechazo durante validación de la conclusión |
| Positivo | 0 | 3 | Fragmento esperado del fixture recibido del worker confinado |

El positivo recorrió CLI fijado → mediador → broker MCP → lanzador LINUX-002 → worker → mediador → resultado final del CLI. El broker solo envía la operación tras la observación de identidad y política del hijo, e incluye testigo de AppArmor enforce, seccomp modo 2 con digest de la política sellada, namespaces aislados, montajes autorizados de solo lectura y solo descriptores 0/1/2. El worker exige entorno acotado y ausencia del canario y del entorno del proceso mediador. La prueba comprueba denegación de conexiones IPv4 e IPv6 al transporte, salida del proceso, preservación de la política global y hashes y metadatos de los recursos protegidos. El mediador exige ese testigo y el desplazamiento esperado antes de reenviar el fragmento; la simulación solo concluye con el contenido esperado y el CLI con salida cero. El artefacto guarda el resultado booleano de la cadena y las cuentas de peticiones, no un volcado crudo de todos los campos del observador. El detalle de las aserciones está en el [broker](https://github.com/jcarmonabastida-pixel/TGCV/blob/1c44bba19429f5bc369990873a2406016dcee1f5/web/feedback-poc/c_boundary/broker.py) y el [mediador](https://github.com/jcarmonabastida-pixel/TGCV/blob/1c44bba19429f5bc369990873a2406016dcee1f5/web/feedback-poc/c_boundary/mediator.py).

Se descargó el [artefacto 16477626859](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48692932227/artifacts/16477626859), se cotejaron identidad, vigencia y SHA-256 del ZIP `e24fb68862dc71dd26bd1d463505efd1d5c7122a2b340c289ba20b9414578a00`, el único miembro y los cuatro registros. Se conserva el [log original sin credenciales](PT0-C-BOUNDARY-HOSTED-001-proof.log), SHA-256 `90908548505b17a933065b79ef0a24166f515cc0ec11250928451df8206b80e8`, y los [metadatos del run](PT0-C-BOUNDARY-HOSTED-001-run.json). El enlace de Actions está sujeto a retención.

## Puertas de continuidad

La arquitectura del apartado 9.9 queda acreditada en la topología hospedada ensayada con credencial ficticia. Siguen pendientes la configuración productiva con el transporte de OpenAI, la protección efectiva de escritura de `web/pt0-codex-real`, los permisos de la cuenta y el entorno, el acceso efectivo a `gpt-5.5` y el margen real de TGCV-Web, y la conexión y validación del consumidor terminal J03/J04 en el circuito operativo C. La documentación de la [resolución de frontera](PT0-C-BOUNDARY-RESOLUTION-001-REPORT.md) recoge las pantallas administrativas y la evidencia a aportar. El ensayo no invocó la API real ni instaló el workflow C.

**Estado.** Tres de siete despachos consumidos, cuatro C reservados, ninguna repetición autorizada de este ensayo. USD 0 atribuible al ensayo, objetivo USD 10 y Plus-first. Main, permisos, secretos y reglas sin cambios en esta actuación. PT0 abierto y Fase 1 no iniciada.
