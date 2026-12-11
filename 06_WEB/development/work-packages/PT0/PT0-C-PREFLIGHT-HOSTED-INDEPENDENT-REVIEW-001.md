# PT0-C-PREFLIGHT-HOSTED-INDEPENDENT-REVIEW-001 — Dictamen independiente

**Fecha:** 2026-12-11. **Resultado:** PASS en el perímetro de preflight hospedado H02, H05 y H06; H01, H03 y H04 PARCIALES. **C01–C04 con API real: STOP. PT0 abierto; F1 no iniciada.**

## Identidad contrastada directamente en GitHub

- Commit candidato `b6c1e1ecc5ca10b011db1dd197d4616ec334c930` en `web/pt0-c-preflight-hosted`, un commit sobre la base exacta `fc7e9a939fb3757e4ddf440aa79142f79e9cfd84`, `ahead_by=1`, `behind_by=0`. La comparación remota devuelve **siete archivos**: workflow `.github/workflows/tgcv-web-feedback-linux-002.yml`; `web/feedback-poc/c-hosted-C03.patch`, `c-hosted-delivery.patch`, `c_hosted_cli.py`, `c_hosted_isolation.py`, `c_hosted_proposal.py`, y `web/tests/a11y/pt0-c03-hosted.spec.ts`.
- [Run 48688579260](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48688579260): evento `workflow_dispatch`, workflow registrado `446927310`, rama y SHA exactos, `status=completed`, `conclusion=success`, `run_attempt=1`, 2026-12-11 01:15:09–01:16:12 UTC, **63 segundos**.
- Cuatro jobs `confinement`, `cli`, `browser`, `proposal`: todos `conclusion=success`, pasos completados. Tres artefactos asociados, no caducados al consultarlos: aislamiento `16475082715` (sha256 `4acdd3b1394cf437106e2930a954f8f3975d97e4f0f48f175fadfd4b1e4f059b`), propuesta `16475746066` (sha256 `17f1c3b54778e1991f35621fe2bb724ad7e314da2a78e16eca8202aaa7ee9249`), C03/axe `16475833101` (sha256 `dcb0832c5df6ee2be1ea68cc649ecf8691cc6b11e2f07bc3fc2fba86dcc7d907`). Los digests corresponden a metadatos GitHub y al informe del productor; no se realizó una nueva descarga binaria de ZIP.
- [Informe del productor](PT0-C-PREFLIGHT-HOSTED-001-REPORT.md), [JSON aislamiento](PT0-C-PREFLIGHT-HOSTED-001-isolation.json), [JSON C03](PT0-C-PREFLIGHT-HOSTED-001-c03.json), [replay de entrega](PT0-C-PREFLIGHT-HOSTED-001-delivery.txt), [metadatos de run](PT0-C-PREFLIGHT-HOSTED-001-run.json). Relectura independiente de estos archivos y logs de jobs CLI/confinamiento.

## Matriz de dictámenes

| Bloque | Dictamen independiente | Evidencia y límite |
|---|---|---|
| H01 Rama/permisos | **PARCIAL** | El entorno restringe la rama prevista, pero no existen pruebas suficientes de protección efectiva de escritura ni de permisos administrados del token/secreto. La rama real C está ausente; lecturas de protección y secreto devolvieron 403 (visibilidad, no fallo de configuración acreditado). |
| H02 CLI | **PASS acotado** | Log confirma SHA del tarball y binario, `codex-cli 0.172.0-alpha.2`, catálogo empaquetado con `gpt-5.5`, y HTTP 429 ficticio con **una petición**, `rc=1`, reintentos configurados a cero. No acredita disponibilidad del modelo para el proyecto TGCV-Web, ni margen económico ni topología definitiva. |
| H03 Credencial | **PARCIAL** | JSON acredita confinamiento de una **sonda sintética** LINUX-002 (AppArmor enforce, seccomp 2, red aislada, montajes y entorno restringidos) y ausencia del canario. No verifica todas las órdenes emitidas por Codex CLI ni inaccesibilidad efectiva del secreto real frente a ellas. |
| H04 Transporte | **PARCIAL** | El CLI confiable contactó endpoint loopback ficticio y la sonda separada no alcanzó el host. Falta demostrar ambas propiedades en **una misma ejecución** y forzar un lanzador obligatorio para los subprocessos del CLI. |
| H05 Entrega terminal | **PASS acotado** | El productor hospedado generó un artefacto provisional; el verificador del productor declara consumo terminal con identidad/digest y escritura de árbol Git provisional `6b798ef8cf70ba4e6486b017b0084f3a32c685fc`, con seis rechazos controlados en replay. El código y replay están persistidos, pero el consumidor terminal no está incorporado al workflow operativo C; las negativas fueron simuladas, sin cancelación externa real. |
| H06 C03 | **PASS** | JSON recuperado muestra base limpia para `chromium-tablet` y `chromium-mobile`; mutantes con regla `button-name` detectada en ambas configuraciones. Job `browser` success con sandbox conservado y cleanup. |

## Restricciones y continuación

La autorización DEC-PT0-C-PREFLIGHT-HOSTED-001 se consumió: **dos despachos de seis** (CF03/B10 y preflight H), **cuatro reservados a C01–C04**, sin reutilizar ninguno como preflight. El productor informa cero consumo de API en el ensayo, coherente con el uso de endpoint ficticio; no se consultó facturación privada.

**STOP de API real** hasta: (i) acreditación administrativa de protección de escritura y privilegios mínimos de `web/pt0-codex-real`; (ii) vinculación obligatoria de todos los comandos del CLI a Bubblewrap/AppArmor/seccomp sin acceso a secreto/transporte, con prueba unitaria de extremo a extremo usando credencial ficticia; (iii) conexión del consumidor terminal al circuito C; (iv) verificación de disponibilidad real del modelo y margen antes del uso de API. Sin degradación de seguridad, cambios de `main`, permisos, secretos, runners o cancelaciones externas experimentales.

**Decisión:** APTA para cerrar la acreditación de los controles ensayados y preparar un plan puntual de resolución de las puertas abiertas, no para activar C ni aceptar el cierre de PT0.
