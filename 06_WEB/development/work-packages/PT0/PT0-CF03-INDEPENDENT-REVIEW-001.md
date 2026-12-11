# PT0-CF03-INDEPENDENT-REVIEW-001 — Revisión independiente del ensayo hospedado CF03/B10

**Fecha:** 2026-12-11. **Dictamen:** APTO / PASS independiente del **vencimiento interno y limpieza observada**. No constituye acreditación de cancelación externa ni autoriza ejecutar C01–C04 sin preflight de seguridad.

## Fuentes independientes

- [Commit técnico](https://github.com/jcarmonabastida-pixel/TGCV/commit/12d7efb378f0c50a7e5d945cf45c5734156c376e), rama `web/pt0-cf03-timeout`, padre `fc7e9a939fb3757e4ddf440aa79142f79e9cfd84`.
- [Run hospedado](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48685796796), workflow registrado `446927310`, activación `workflow_dispatch`, intento 1, `status=completed`, `conclusion=success`, SHA de ejecución exacto.
- [Job cf03](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48685796796/job/149648090600) y logs recuperados por el conector GitHub.
- [Artefacto original](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48685796796/artifacts/16474576545), identificado como `cf03-evidence-48685796796-1`, único artefacto listado (761 bytes ZIP), digest declarado `sha256:8dae201c28e35bd30c3a533f62237161e77cd38a57c95598441cf0d3c7176c15`; [JSON preservado](PT0-CLOSURE-CF03-48685796796.json), leído directamente desde el commit documental `e2b8822d7c227d64bdc66c2ccbda286a706cb288`.
- [Informe del productor](PT0-CLOSURE-CF03-48685796796.md).

## Comprobaciones

1. **Identidad:** comparación GitHub del candidato contra la base: `ahead_by=1`, `behind_by=0`, cuatro rutas y solo las cuatro autorizadas: workflow, `b_sandbox.py`, `linux/b_probe.py`, `cf03_trial.py`. No se modificó main en este commit.
2. **Despacho:** `created_at=2026-12-11T00:55:24Z`, `updated_at=2026-12-11T00:56:08Z` (44 s); workflow manual e intento 1. Un job `cf03`, todos sus pasos completados con éxito, incluido `Retain observation evidence`.
3. **Confinamiento reportado por la evidencia:** ejecutable de distribución `/usr/bin/bwrap`, perfiles `bwrap (enforce)` y `unpriv_bwrap (enforce)`, `seccompMode=2`, `networkNamespaceIsolated=true`, montajes de solo lectura y solo descriptores heredados 0/1/2. Los logs acreditan aprovisionamiento y carga del perfil `rc=0`; el JSON confirma identidades PID/start ticks y entorno limitado a `LC_ALL, PATH, PWD`.
4. **Vencimiento y limpieza:** JSON vinculado a run, intento y SHA, con `deadlineObserved=true`, `observedProcessesExited=true`, `finalIntegrity=true`, `passed=true`. Proceso observado PID 3007/startTicks 8783 e hijo PID 3011/startTicks 8811. Conforme al código instrumentado, acredita observación del vencimiento monotónico y salida de **esos dos procesos** con preservación de la integridad final. No demuestra qué señal produjo su terminación ni cobertura sobre procesos no observados.
5. **Artefactos e integración:** un único JSON de observación; el workflow de la variante carece de jobs de integración. El productor declara que el ZIP descargado contiene un único JSON y SHA-256 verificado. Esta revisión independiente inspeccionó metadatos de artefacto y el JSON persistido, sin descargar el ZIP para un segundo hash binario. No hubo API de inferencia en este ensayo.

## Limitaciones y continuación

- **PASS CF03/B10** solo en el escenario hospedado de *vencimiento interno* y limpieza observada. La prueba no realizó cancelación externa.
- La contención de efecto ante cancelación externa sigue **PARCIAL**: predicado probado con metadatos reales y cancelación simulada, no conectado ni acreditado en la ruta efectiva de entrega/integración.
- La terminación de procesos tras cancelación externa no ha sido observada y permanece como riesgo residual aceptado conceptualmente, no declarado PASS.
- **Etapa C: STOP** hasta acreditar la contención en la ruta efectiva, la protección de rama, el binario/modelo fijados, el transporte y aislamiento real de la credencial y los límites de reintento. Los casos C01–C04 siguen NOT RUN.
- Mantener máximo cuatro despachos C disponibles, presupuesto objetivo global 10 USD, sin recargas automáticas; PT0 abierto, F1 sin autorización.

**Dictamen independiente:** APTO para avanzar a la fase de acreditación de seguridad de C, *no* para consumir API o ejecutar C inmediatamente. Aceptación final PT0 reservada a Dirección.
