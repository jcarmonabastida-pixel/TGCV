# PT0-C-PREFLIGHT-INDEPENDENT-REVIEW-001 — Revisión independiente del preflight sin API

**Fecha:** 2026-12-11. **Dictamen:** APTO exclusivamente para continuar la preparación y acreditación de las puertas técnicas; **STOP** de ejecución C01–C04 con API real.

## Fuentes contrastadas

- Commit [72df41e52a732b17790f6e08509c7b9070d6fc13](https://github.com/jcarmonabastida-pixel/TGCV/commit/72df41e52a732b17790f6e08509c7b9070d6fc13), ocho archivos: cuatro documentos maestros, informe y tres programas de preflight.
- [Informe del preflight](PT0-CLOSURE-C-PREFLIGHT-001.md).
- Código remoto exacto de `terminal-integration.py`, `test-terminal-integration.py` y `cli-pin-preflight.py`, inspeccionado directamente.

## Alcance verificado

**Control terminal de entrega.** El código `verify_run` exige run, workflow, intento 1, repo de origen, rama, SHA, evento manual y `status=completed/conclusion=success` obtenidos de un proveedor de confianza. `deliver` interrumpe antes de enumerar o descargar artefactos en caso de run inválido. El código compara identidad, vigencia y digest del artefacto con un descriptor esperado, así como SHA y base en un manifiesto con formato fijado; aplica la propuesta a un índice Git temporal, limita el resultado a texto regular `100644` dentro de la allowlist y devuelve árbol provisional sin actualizar ninguna ref. Los 17/17 casos, incluidos 16 negativos, son **resultado comunicado por el productor**, cuyo código de prueba se inspeccionó. No se repitió la ejecución del replay en esta revisión.

**CLI.** `cli-pin-preflight.py` configura proveedor loopback de respuestas, `request_max_retries=0` y `stream_max_retries=0`, y comprueba cuatro códigos HTTP 401/403/429/500 con credencial ficticia, una petición y salida no exitosa. Evidencia local del productor; binario Linux x86_64 `0.172.0-alpha.2`, SHA-256 `b8c20a7af7f4608bd02dea61981fa42de10e49101ae19bfa9bff1ed6bc400ec0`; modelo `gpt-5.5` candidato, no disponibilidad real de API acreditada.

**Fixtures.** C01 y C02 muestran fallos reproducibles de Astro/TypeScript y Vitest, respectivamente, según evidencia del productor. C04 rechaza modificación fuera de allowlist. C03 solo muestra pérdida del nombre accesible en HTML; **Playwright/axe NO ejecutado satisfactoriamente**, y la presencia de defecto HTML no equivale a acreditación del detector de accesibilidad.

## Límites, riesgos y puertas

1. **Conexión hospedada del control terminal:** incorporar un lector de confianza situado fuera del run productor que recupere por ID metadatos definitivos, enumere/pagine artefactos, verifique bytes y digest antes de admitir la entrega; evidenciar funcionamiento real sin provocar cancelación externa experimental.
2. **Protección efectiva de rama y permisos:** `web/pt0-codex-real` sigue inexistente; entorno restringido a esa rama no demuestra protección de escritura; consultar o acreditar administrativamente reglas y privilegios sin modificarlos sin autorización.
3. **Aislamiento de credencial/transporte:** Cloud abortó Bubblewrap al configurar UID map; la prueba loopback no acredita separación entre el proceso de inferencia confiable y comandos del agente. En entorno hospedado, verificar con credencial ficticia sin relajar Bubblewrap, AppArmor, seccomp, mínimo privilegio ni política de red.
4. **CLI/modelo definitivos:** confirmar binario desplegado, compatibilidad del modelo con el proyecto y comportamiento de reintentos por transporte real, sin gastar API antes de completar las puertas.
5. **C03:** realizar detector Playwright/axe en runner de navegador previamente acreditado, manteniendo sandbox Chromium; no deshabilitar controles. Distinguir prueba auxiliar de accesibilidad de uso del corrector y de consumo API.

**Conclusión:** el alcance local del preflight es coherente con el mandato; no constituye prueba de realimentación inteligente ni levanta STOP de C. Se reutilizan B12 y CF03/B10, sin nuevos despachos ni API. PT0 abierto y F1 pendiente de autorización expresa.
