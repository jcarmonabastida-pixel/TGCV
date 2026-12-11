# PT0-C-BOUNDARY-RESOLUTION-INDEPENDENT-REVIEW-001 — Dictamen independiente de candidato

**Fecha:** 2026-12-11. **Conclusión:** **APTO para examen técnico y un único ensayo hospedado condicionado a autorización expresa; NO APTO para activar C01–C04 con API real.** No se ejecutó ninguna prueba, workflow ni operación de API durante esta revisión.

## Identidad y documentación contrastadas

Se recuperaron directamente en GitHub desde [commit `1bed7c699f72bf708275d58a8195e98ce21e3ada`](https://github.com/jcarmonabastida-pixel/TGCV/commit/1bed7c699f72bf708275d58a8195e98ce21e3ada) el [informe](PT0-C-BOUNDARY-RESOLUTION-001-REPORT.md), el [parche](PT0-C-BOUNDARY-RESOLUTION-001.patch) y las [evidencias locales](PT0-C-BOUNDARY-RESOLUTION-001-evidence.txt). El commit modificó nueve archivos: seis documentos maestros, informe, evidencia y parche; no incorporó todavía el código del parche a la rama técnica ni instaló el workflow C. El productor atribuye al parche SHA-256 `d4b3c7481e3514347fd80e843e20d5bb3ad73cf27e354d3d09273fb28773e4d1`; se comprobó su contenido textual pero no se calculó aquí una segunda suma SHA-256 binaria.

La inspección del parche confirma nueve rutas propuestas: `.github/workflows/tgcv-web-feedback-linux-002.yml`; `web/feedback-poc/b_sandbox.py`; `web/feedback-poc/c_boundary/broker.py`, `mediator.py`, `protocol.py`, `test_protocol.py`, `verify.py`, `worker.py`; `web/feedback-poc/linux/b_observe.py`. El workflow del parche sustituye en la rama candidata el circuito histórico por un único job manual de acreditación; **no** es el workflow operativo J01–J04 y requiere comprobación de compatibilidad del registro existente antes de publicarse y despacharse.

## Dictamen técnico por puerta

| Elemento | Resultado de revisión | Fundamento y límites |
|---|---|---|
| Protocolo | **PASS local comunicado; inspección estática favorable** | `test_protocol.py` contiene tres pruebas de rechazo de nativas/historial, JSON duplicado y testigo. El fichero de evidencia reporta 3/3 PASS. No se repitieron independientemente. |
| Tres negativos integrados | **PASS comunicado con CLI fijado** | `verify.py` incluye modos `native`, `invalid-operation` y `truncated`; la evidencia registra salidas no cero, sin resultado del worker y 1/2/1 peticiones respectivamente. No equivale a garantía de seguridad frente a todos los flujos SSE/modelos posibles. |
| Mediación | **Diseño implementado en candidato, sin acreditación productiva** | El mediador valida la solicitud, reconstituye inventario de herramientas, exige tipo y argumentos MCP y bufferiza/resintetiza los eventos SSE; tiene límites de tamaño y tiempos. La ruta HTTPS de producción es explícita pero no fue ejercitada. |
| Broker y confinamiento | **PARCIAL** | Solo `read_fixture` tipado y fragmentos acotados, sin ruta enviada por modelo ni shell. La operación usa LINUX-002 con observador, AppArmor, seccomp, identidad de montajes y comprobaciones de integridad. El ensayo positivo llegó al broker, pero **se detuvo en `linux-002-policy-unavailable` antes de iniciar el worker**. No existe aún testigo de una misma llamada completa. |
| Frontera credencial/transporte | **PARCIAL** | Se utiliza clave y proveedor ficticios. El secreto real y la ruta de transporte productiva no se probaron; verificar el aislamiento efectivo en el proceso confinado es requisito previo a API. |
| Consumidor terminal | **Diseño documentado; conexión aún pendiente** | Se conserva separación J02 provisional → consumidor posterior al estado terminal → J03 índice desechable → J04 revalidación; el workflow operativo C no está instalado. |
| Gobierno administrativo | **PENDIENTE** | No hay evidencia suficiente de protección efectiva de escritura de la rama ni permisos de cuenta de servicio/token; catálogo empaquetado no acredita acceso real a `gpt-5.5` ni margen del proyecto. HTTP 403 indica falta de visibilidad, no configuración defectuosa demostrada. |

## Criterios de validación hospedada y autorización

El informe propone una única variante manual, rama `web/pt0-c-boundary-resolution`, sobre base técnica `fc7e9a939fb3757e4ddf440aa79142f79e9cfd84`, empleando workflow ya registrado `446927310`, Ubuntu 24.04, máximo global de 30 minutos y límite interno de 10 minutos, intento 1, cero reintentos, cero API y credencial ficticia. **No está autorizado todavía** ni la publicación técnica y despacho de esta variante fuera del perímetro vigente ni un séptimo despacho.

Antes de publicar: verificar padre, árbol, diff de nueve rutas, rama, registro y trigger manual, identities exactas `GITHUB_SHA`/`github.workflow_sha`, acciones fijadas por SHA, permisos `contents:read`, checkout sin credenciales persistidas y ninguna referencia a entorno de secretos. No publicar en `main`.

Acreditación positiva exigida en **una misma invocación**: CLI real → mediador con credencial sintética → MCP/broker → worker confinado por LINUX-002 → testigo de observador/aislamiento y salida del fixture → resultado final del CLI; AppArmor enforce, seccomp, descriptores, namespaces, montajes, inaccesibilidad de canario/proceso mediador/transporte, ausencia de mutación protegida y limpieza. Negativos: herramienta nativa, argumento no autorizado y SSE truncado deben cerrar sin worker ni testigo. Persistir logs y observación, sin secretos; fallo de aprovisionamiento o testigo implica STOP, no reintento.

Con la autorización adicional propuesta el máximo sería **siete despachos globales: CF03/B10 y H consumidos; uno adicional de frontera; cuatro C reservados**. Sin autorización permanece **seis totales, dos consumidos y cuatro reservados**. API de pago sigue STOP y el presupuesto objetivo 10 USD intacto. Acreditación administrativa y conexión terminal siguen siendo puertas autónomas; un PASS del ensayo de frontera no las cierra automáticamente.

**Dictamen final:** favor técnico condicionado para que Dirección decida sobre **un único ensayo adicional sin API**, tras la revisión de la publicación técnica y sin ampliar permisos ni relajar confinamiento. PT0 abierto; Fase 1 no iniciada.
