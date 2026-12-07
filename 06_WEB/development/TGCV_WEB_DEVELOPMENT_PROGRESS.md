# TGCV — Seguimiento de desarrollo

## Índice

- [Punto de control vigente — 2026-12-07](#punto-de-control-vigente--2026-12-07)
- [Anexo A. Registro cronológico y antecedentes de ejecución](#anexo-a-registro-cronológico-y-antecedentes-de-ejecución)

Seguimiento del estado vigente, siguiente hito autorizado y registro cronológico de ejecución.

## Punto de control vigente — 2026-12-07

**PT0 · Preparación segunda solicitud (2026-12-07):** diagnóstico de solo lectura de kernel.unprivileged_userns_clone y kernel.apparmor_restrict_unprivileged_userns ante fallo Chromium, valores cerrados enabled/disabled/unknown, colector y puerta coherentes; sin modificar seguridad. Commits `44114f70ed10dfbd21c29f52aaee45bc277d019e`, `aa0f68e7356bc4fed2e20e2587d3f8f11aa8eb66`, `05a8e4653877521f01357acdc6995b353dd26ba4`. Segunda solicitud propuesta PT0-WEB-CI-002, ruta exclusiva `.github/validation/tgcv-web-request-002.json`, preservando solicitud 001 histórica y requisito de commit único de alta e intento 1; admisión/colector/filtro y esquema actualizados en `c7f21a94cee160475953f07ee1e7f42d37252d37`, `c4301f88f281d5c50feec4c791213fd362534d83`, `13a461c1f45210c451cb3ce73e0de014eebfaf66`. Relectura exacta de cambios; candidato pendiente regresión independiente, autorización específica y creación de solicitud. No se ha creado solicitud 002 ni autorizado nueva ejecución. No acredita causas raíz, G01–G10 ni F1.

**PT0 · Diagnóstico operativo autorizado (2026-12-07):** dirección autoriza intervención conjunta Chromium/axe, no nueva ejecución. Implementados clasificación cerrada de lanzamiento Chromium, precondiciones de botón visible sin nombre y distinción de excepción axe/ausencia de infracción/fixture inválido; colector y puerta de publicación admiten únicamente categorías explícitas. Commits `054ad6e02cf3e548c100c91449a07aa006bf1498`, `5372c17f4b9514e4bcb44392f3fcdb69acaa624f`, `4d22fe689421ed8e54aca9b18f38e89a40835de0`, relectura exacta. Clasificador aislado 7/7 fixtures PASS; no ejecución real de navegadores ni regresión Bash/YAML/actionlint de este candidato. Sandbox y criterio button-name conservados. Pendiente completar diagnóstico de restricciones efectivas runner, regresión y diseño de segunda solicitud sin reusar intento 1 ni activar por modificación de solicitud existente. Causas raíz no acreditadas; sin nueva ejecución ni F1.

**PT0 · Primera ejecución controlada — FAIL (2026-12-07):** PT0-WEB-CI-001, commit desencadenante `a57e5edc962d629efc3770f7ce6b6c20384ca52b`, candidato `4cd35fcdd166d5c88515cefa2ecee9fea827ed17`, run [47887305112](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/47887305112), intento 1, job 146867754868. Artefacto 16088918261 descargado y summary.json leído: 5 PASS (G02/G03/G04/G06/G09), 2 FAIL (G05/G08), 3 BLOCKED (G01/G07/G10). Chromium launch_failed, sandbox no evaluado; Firefox 159.0 y WebKit 27.2 launch/DOM/capture/close PASS, axe FAIL ambos. Servidor PASS; integridad Git limpia, 0 procesos persistentes/0 zombis nuevos, puertos intactos. Node v22.23.5/npm 10.9.9 y tres instalaciones PASS. Subida PASS, artefacto expira 2027-01-06; G01/G10 pendientes de contraste externo completo. Causa raíz no acreditada; siguiente diagnóstico de lanzamiento Chromium y fixture axe, sin desactivar sandbox ni relajar aceptación. No reintentar el run (contrato intento 1), no nueva solicitud sin autorización específica; PT0 no acreditado, F1 bloqueada. No confundir con incidencias reales de accesibilidad PT0.5.6.7.

**PT0 · Autorización y continuidad Cloud-first (2026-12-07):** dirección autoriza expresamente primera ejecución controlada PT0-WEB-CI-001, modalidad preflight, workflow base `38cee422a334e4f2370ee10043691c96721af460` en `web/pt0-validation`, candidato `strategy/tgcv-web-master` fijado al SHA remoto tras consolidar esta autorización y antes de crear la solicitud única. Alcance G01–G10 sintéticos, solo summary.json, retención 30 días, sin capturas transferidas, sin main ni F1. La acreditación del entorno no equivale a aceptación de la Web. Tras acreditar G01–G10, recuperar y consolidar bajo autorización los cambios técnicos locales pendientes y reanudar PT0.5.6.7 desde checkpoint paso 6 (I04 implementación local completada, aceptación empírica pendiente; I01–I03 e integración pendientes), conservar evidencias y diagnóstico, ejecutar en Cloud las suites reales de accesibilidad y regresión y resolver incidencias antes de aceptación. No reiniciar paquetes cerrados. No autoriza correcciones de aplicación ni matriz real en esta primera ejecución.

**PT0 · Bloque E — cierre de verificación estática y regresión (2026-12-07):** se recibe informe de la cuarta verificación independiente de Codex Cloud sobre `38cee422a334e4f2370ee10043691c96721af460` (árbol informado `856cb124e6113e6bcc4f8a56d4364dad42ec173b`): R01 identidad/integridad PASS, R02 runner y 17 fixtures PASS, compatibilidad del esquema con colector y contingencia PASS, R03 escritura temporal, limpieza tras fallos parciales y puerta `publish=true` PASS, R04 JS/YAML/Bash PASS, R05 `actionlint` oficial v1.7.7 SHA-256 `023070a287cd8cccd71515fedc843f1985bf96c436b7effaecce67290e7e0757` PASS con salida 0 y sin diagnósticos; eliminación temporal PASS. Dictamen **APTO para solicitar autorización separada de primera ejecución controlada en GitHub Actions**, no autorización ni ejecución efectiva. La referencia remota `web/pt0-validation` coincide con el SHA y se ha confirmado que el archivo de solicitud no existe en esa rama (consulta GitHub 404). El diff GitHub respecto de `bd229a8f3275a68e5463c1a7f5a2b342896ebe63` modifica solo `.github/workflows/tgcv-web-validation.yml` (+6/-3). **Bloque E de validación estática/regresión cerrado; PT0 operativo permanece pendiente.** G01–G10 no acreditados; no editar `main`, ni activar Actions, ni generar solicitud sin autorización expresa específica. VIATRA fuera del alcance Web.

**PT0 · Bloque E — cuarta comprobación independiente (2026-12-07):** informe Cloud sobre `bd229a8f3275a68e5463c1a7f5a2b342896ebe63`: identidad, runner, 17/17 fixtures de esquema, compatibilidad colector/contingencia, listas cerradas, puerta de publicación y sintaxis PASS. Único defecto residual R03: escritura parcial del generador seguida de salida 73 deja archivo parcial aunque publish=true no se emite. Corregido mediante staging temporal en el mismo directorio, trap EXIT de limpieza, validación previa y mv atómico al destino, commit técnico `38cee422a334e4f2370ee10043691c96721af460`, relectura exacta. Pendiente regresión Bash real, incluyendo escritura parcial y limpieza de staging. actionlint BLOCKED: propuesta Cloud de descarga temporal oficial rhysd/actionlint v1.7.7 Linux amd64 con manifiesto SHA-256, verificación previa, ejecución limitada al YAML Web y eliminación temporal; autorización expresa concedida por el usuario el 2026-12-07 para descarga temporal, verificación SHA-256 y ejecución de actionlint v1.7.7 exclusivamente sobre el workflow Web, conjuntamente con la regresión del commit `38cee422a334e4f2370ee10043691c96721af460`; eliminación temporal al finalizar. Pendiente lanzamiento manual en Codex Cloud; no ejecutado. No autoriza instalación global, activación Actions ni cambios versionados. Candidato NO APTO hasta regresión y semántica. Sin solicitud, Actions, main ni F1; VIATRA fuera de alcance.

**PT0 · Bloque E — tercera comprobación independiente (2026-12-07):** informe Cloud sobre `51a4bb5791afd3e259f00717360bafc2da35f844`: R01/R02 y sintaxis PASS; R03 FAIL por argv de Node stdin incorrecto, publicación posible si falla contingencia y textos no autorizados; actionlint BLOCKED. Se corrigieron conjuntamente en commit técnico `bd229a8f3275a68e5463c1a7f5a2b342896ebe63`: argv[2], eliminación del informe inválido antes de regenerar, revalidación de contingencia, autorización positiva de publicación mediante output del paso aggregate_gate y listas exactas de razones y diagnósticos derivadas del colector. Relectura exacta del commit. Pendiente prueba Bash real de regresión, incluidos fallo de generación y ausencia de autorización de publicación, y actionlint. No apto todavía; sin solicitud, Actions, main ni F1. VIATRA fuera de alcance.

**PT0 · Bloque E — segunda regresión y cierre de esquema (2026-12-07):** informe Codex Cloud de regresión sobre `ba21530959dff5a9dc23b6f904b8b924a550a576`: runner R02 PASS (Ubuntu 24.04 admitido, Debian/Ubuntu 22.04/ausentes rechazados), contingencia para JSON truncado PASS, pero seis fixtures R03 FAIL: recuentos contradictorios o no enteros, captura de custodia incorrecta, campo `browsers` ausente, campo de primer nivel ajeno y entrada `diagnostics` no textual; `actionlint` BLOCKED. VIATRA fuera del dictamen Web. Se sustituyó en `.github/workflows/tgcv-web-validation.yml` la validación previa a la contingencia por comprobación cerrada del esquema completo (claves de primer nivel, motores, pasos, versiones, integridad, tiempos, diagnóstico textual, controles, estados, recuentos enteros que coinciden con estados y custodia exacta). Commits técnicos `56efb802d907d3003ce2e4f8cbf999008f8f5ba1`, `6abb4d5101865bed6284b083254445241ddb6569`, `51a4bb5791afd3e259f00717360bafc2da35f844`. Relectura exacta del archivo. Extracto literal del validador compilado en V8 aislado y probado con 16 fixtures: 16/16 PASS (dos válidos, catorce negativos), sin activar Actions ni ejecutar pipeline. Candidato todavía NO APTO hasta regresión Cloud completa y resolución/aceptación formal de `actionlint` BLOCKED; G01–G10 no acreditados. No solicitud ni F1, main intacta.

**PT0 · Bloque E — informe Cloud y correcciones (2026-12-07):** se recibió informe de comprobación estática independiente sobre commit inmutable `5b6bf6968d8864e4b32e59002514db60f6694af6`, árbol `7c760b89b760bfeeccac6821aef11565ff5e58d8`: 3 fallos (dos altos del workflow PT0, uno medio de workflow VIATRA ajeno al flujo PT0), `actionlint` BLOCKED, sintaxis YAML/JS/Bash PT0 PASS, fixtures de otros escenarios PASS. Se contrastaron directamente en GitHub los archivos de origen. Se corrigió en `web/pt0-validation` el control del runner para fallar explícitamente ante distro o versión incorrectas y la contingencia para verificar JSON, claves G01–G10, estados, suma de recuentos y custodia antes de publicar, regenerando informe BLOCKED y fallo ante invalidación. Commits técnicos `3283175cb7e6aa7d7a8e85d7c804e7515e78f793` y `ba21530959dff5a9dc23b6f904b8b924a550a576`, relecturas exactas. Incidencia VIATRA: YAML incorrecto en `.github/workflows/tgcv-viatra-v002-observer-listener-runtime-p3-p4-preflight.yml` (escalar de Python), confirmada por inspección; fuera del alcance de desarrollo TGCV Web por decisión expresa del usuario (2026-12-07): VIATRA es investigación histórica; la Web únicamente podrá recuperar su expediente y evidencias cuando proceda. No reparar ni ejecutar VIATRA como parte de PT0. Mantener únicamente la comprobación transversal de no interferencia G01; el YAML ajeno inválido no acredita por sí mismo interferencia ni su ausencia. Las correcciones requieren nueva verificación estática con fixtures; no equivalen a acreditación técnica. Estado: NO APTO hasta regresión y análisis semántico actionlint o bloqueo explícitamente aceptado. No solicitud ni Actions, sin cambios a main ni F1.

**Bloque E — procedimiento de comprobación Cloud independiente (autorizado por el usuario el 2026-12-07):** referencia técnica inmutable `5b6bf6968d8864e4b32e59002514db60f6694af6`. En tarea Codex Cloud aislada, recuperar esa referencia en detached HEAD, verificar SHA y limpieza inicial; ejecutar `node --check` sobre los tres módulos y sobre los dos bloques JS extraídos del YAML; analizar YAML y ejecutar actionlint con versión y procedencia registradas, sin instalar herramientas sin autorización; comprobar sintaxis Bash de bloques run con expresiones GitHub sustituidas por valores sintéticos; revisar rutas negativas de admisión, instalación parcial y contingencia mediante fixtures aislados sin ejecutar módulos de producción ni contactar servicios. Registrar comandos, versiones, códigos de salida, resultados por prueba y limpieza final. Si falta herramienta o acceso, BLOCKED; no sustituir por PASS manual. No crear solicitud, no activar Actions, no instalar dependencias web/navegadores, no editar repositorio, no commit/push/PR. Entregar informe al usuario para dictamen y persistencia posterior. El usuario ha autorizado expresamente esta comprobación estática independiente; pendiente de lanzamiento manual en Codex Cloud. No se ha ejecutado. La autorización no incluye instalación de herramientas, activación PT0 ni escritura.

**Bloque E — dictamen provisional (2026-12-07):** 11/11 comprobaciones aisladas de funciones puras extraídas literalmente del colector (status, step, combine, safeSha, safeNumber, safeDuration), incluidos estados desconocidos, fallos y límites, PASS; no ejecución de módulos ni integración. API GitHub confirma cero runs push asociados al commit técnico `5b6bf6968d8864e4b32e59002514db60f6694af6`. Entorno aislado de revisión dispone de Node y PyYAML pero no actionlint; recuperación raw para análisis completo impedida por DNS. No se ha realizado validación completa ESM/YAML ni interoperabilidad negativa. Dictamen: NO APTO todavía para solicitar activación; siguiente paso preparar comprobación estática reproducible en entorno autorizado, sin activar workflow PT0 ni modificar main. G01/G10 externos y sandbox pendientes de ejecución autorizada.

**Bloque E — esquema y sintaxis parcial (2026-12-07):** informe de contingencia alineado con campos del informe principal, valores desconocidos nulos/BLOCKED, identificadores filtrados; commit técnico `5b6bf6968d8864e4b32e59002514db60f6694af6`, relectura exacta. Compilación sintáctica aislada V8 de cuerpos de los tres módulos y dos bloques JS embebidos, sin imports ni ejecución: 5/5 PASS parcial; no equivale a node --check ESM, parser YAML, actionlint ni pruebas negativas. Confirmado filtro de activación y ruta única de artefacto. Discrepancia previa Progress resuelta por coincidencia de blob `e72b4b2e2832b059125011ae4605e873b3949864` en rama y commit y presencia del texto. Pendientes validación YAML/ESM completa y casos negativos; candidato no apto, sin activación.

**Bloque E — continuación (2026-12-07):** independencia de motores tras instalación parcial mediante filtro de instalaciones PASS y condición explícita de workflow; causa installation_unconfirmed conservada. Commits `89f97f030e09e0a57fb44cdfd2e1bd0b3f44d659`, `f505fb25a13b9b70a4e27dff89fc0590bed89d37`, `c614c265ca565eb6c82630c4e315397b8270fa6a`. Informe agregado de contingencia con diez BLOCKED ante ausencia de informe primario, sin depender del checkout, commit `140d946506310788e5184873506f0abc9d726f5d`; no garantiza evidencia ante cancelación, pérdida del runner o fallo de subida. Relecturas exactas. Verificados en repositorios oficiales los tres SHA fijados de checkout, setup-node y upload-artifact y sus action.yml; entradas utilizadas presentes. Pendiente comprobación automatizada de sintaxis y casos negativos, revisión de esquema de contingencia e interoperabilidad. Candidato no apto todavía; no solicitud ni ejecución CI.

**Bloque E — revisión estática integral (2026-12-07):** revisados los cuatro archivos del candidato técnico. Corregidos stderr Git en admisión, separación de G01 respecto al fallo G02, cierre Chromium en G05, zombis y puertos en ambas muestras finales, validación de duraciones y redirección de logs brutos del navegador. Commits técnicos `6f003fe97a61f3b30e8e61495539069434ca9c4d`, `4379d24f6d6aef0387739c516f453cb66ea32e8d`, `6f7ea19e4cd170e594a03dcf6b0e3097cd3cf03c`; relectura exacta de los tres archivos modificados. Revisión manual, no comprobación por parser ni ejecución. Pendientes: informe ante fallo de checkout de controles, independencia de pruebas tras instalación parcial, comprobación efectiva de referencias de acciones, sintaxis automatizada y rutas negativas; sandbox y G01/G10 externos sin acreditar. Candidato no apto; no solicitud ni ejecución CI autorizadas.

**Corrección D — G09–G10 (2026-12-07):** se han integrado en la rama técnica `web/pt0-validation` mejoras del colector y del navegador sintético: resultados separados G01/G02 enviados al informe, estados de runner/setup e instalación, causas acotadas de fallo, tiempos de preparación e instalación por navegador, clasificación de procesos transitorios y persistentes sin excluir zombis nuevos, supresión de stderr de Git en el colector y registro explícito del estado del servidor HTTP. El informe JSON no depende de la disponibilidad de `GITHUB_STEP_SUMMARY`; la política de custodia mantiene únicamente `summary.json` agregado, 30 días y ninguna captura transferida. Referencia técnica más reciente: `c0d5728029348d5709cc33182c6e6cf9c7f4cf5f` (antecedentes: `80bd5670`, `1602c860`, `2365dcd3`, `0c78454f`, `21a598c7`, `31a7389f`). Estado: correcciones persistidas, pendientes de verificación integral de sintaxis, rutas de error, controles G01/G10 externos e interoperabilidad; candidato todavía no apto, sin solicitud de activación ni Actions. Siguiente bloque E: verificación estática integral y reconciliación de cualquier defecto detectado antes de solicitar autorización de ejecución.

**Corrección C — G05–G08 (2026-12-07):** browser-preflight.mjs actualizado en `web/pt0-validation`, commit `88129f6444b6e2b20ab3f69fbe754006c3508f96`, relectura exacta. Servidor sintético HTTP limitado a 127.0.0.1:4322, comprobación HTTP 200 y URL, DOM/JS, captura y axe button-name por motor, cierre del servidor en finally. Chromium usa channel chromium (headless moderno) con chromiumSandbox true y diagnóstico obligatorio; disponibilidad y protección efectiva pendientes de acreditar, sin fallback inseguro. Causas fijas de fallo de lanzamiento/sesión; pendiente integrar causas y fallos del servidor en colector, redirigir logs brutos y verificar sintaxis e interoperabilidad. No ejecución ni solicitud. Siguiente bloque D: G09–G10. Candidato no apto todavía.

**Corrección B — G03/G04 (2026-12-07):** YAML actualizado en `web/pt0-validation`, commit `329c4faea5b5e3423ff0f8c2c086743a200e063b`, relectura exacta. Verificación efectiva Ubuntu 24.04 mediante os-release, hora UTC de inicio tras admisión, identificadores separados para runner y setup-node, duración de instalación npm mediante trap EXIT y duración por motor. Outputs de pasos disponibles para el colector; pendiente integrarlos y sanear/validar inventarios y tiempos en bloque D, comprobar sintaxis y casos de fallo. No se ha ejecutado Actions ni creado solicitud. Siguiente bloque C: G05–G08, navegación HTTP local y seguridad. Candidato no apto todavía.

**Corrección A — G01/G02 (2026-12-07):** módulo validate-request.mjs actualizado en `web/pt0-validation`, commit `0402c8bf0779c0260b97e2988664e0cf14db3891`, relectura exacta. Exige un único padre coincidente con before, emite resultados separados g01/g02 y captura errores con mensaje fijo. Pendiente conectar outputs al YAML/colector en bloque D, suprimir stderr de Git explícitamente y verificar sintaxis y casos negativos. La ficha humana debe contrastarse antes del push; no se ha autorizado ni creado solicitud. Siguiente bloque B: G03/G04. Candidato no apto todavía.

**Revisión estática CI (2026-12-07):** Revisión estática manual de los cuatro archivos del candidato `1af6d9bb395d9931e5315640b3a0b2ff119969db`: dictamen no apto para ejecución. G01 excluir commits merge y sanear errores; G02 contrastar ficha humana antes del push y separar resultados de admisión; G03 distinguir fallo setup-node de bloqueo y verificar runner efectivo; G04 registrar tiempos y resultados por motor; G05 verificar disponibilidad de diagnóstico chrome://sandbox en headless sin relajar seguridad; G06 identificar errores posteriores al lanzamiento; G07 sustituir data: por HTTP loopback 127.0.0.1:4322 con cierre garantizado; G08 mantener infracción deliberada button-name; G09 excluir PID propio del inventario y distinguir procesos transitorios, preservar zombis y comprobar integridad; G10 tiempos, causas, fallos tempranos, saneamiento y contraste externo de custodia. Revisar además separación de checkout de control/candidato y exposición de logs. No se ha realizado análisis sintáctico automatizado ni ejecución; no se autoriza solicitud, CI, main o F1. Siguiente: corregir los cuatro archivos, verificar estáticamente y reconciliar maestros antes de solicitar autorización. Véase Master Plan §7.7.10.

**Reconciliación documental CI (2026-12-07):** 14 documentos examinados respecto a implicaciones del workflow; 13 actualizados y releídos, guía de fuentes auxiliares sin cambios necesarios para este alcance. Contraste focal posterior de ocho maestros: reconciliadas referencias históricas de implementación CI y estado Cloud/preview en Master Plan y Technical Baseline. Antecedente del contraste documental previo a la revisión estática; no sustituye auditoría PT0.7 ni acredita controles. Sin autorización de ejecución.

**Implementación inicial CI:** candidato G01–G10 persistido en `web/pt0-validation` hasta `1af6d9bb395d9931e5315640b3a0b2ff119969db`. 10/10 controles con implementación inicial, 0/10 acreditados. Siguiente: revisión estática integral y corrección de deficiencias conforme a Master Plan §7.7.9–10; reconciliar documentos en cada avance y verificar relectura remota. No solicitud desencadenante ni ejecución autorizadas. PT0 abierto; F1 no autorizada.

**Workflow TGCV Web Validation:** diseño y especificación aprobados (Master Plan §7.7.1–10). PT0: push controlado mediante solicitud versionada; F1: Run workflow tras integración autorizada. Creación de rama y cuatro archivos autorizada y realizada; próxima etapa: revisión estática integral y corrección del candidato preflight. Primera ejecución G01–G10 requiere autorización separada. PT0 abierto. Los registros siguientes son antecedentes históricos.

**Cierre del piloto Chromium aprobado por dirección:** diagnóstico no satisfactorio, 2 PASS/2 FAIL/2 BLOCKED conservados. Estudiar en lectura GitHub Actions como vía prioritaria de pruebas de navegador y entorno gestionado compatible con Codex como alternativa complementaria. Matriz de nueve proyectos y seguridad intactas. Sin autorización de cambios técnicos, instalaciones, CI ni F1; B05/V06 pendientes de tratamiento, PT0 abierto. Véase [ficha del piloto](cloud/PT0_CLOUD_BROWSER_PILOT.md).

**Resultado piloto Chromium Cloud B01–B06 (2026-12-07):** [informe persistido](cloud/PT0_CLOUD_BROWSER_PILOT_RESULT_2026-12-07.md). **2 PASS, 2 FAIL, 2 BLOCKED**, según reporte de Codex: B02 Chromium aborta SIGABRT con sandbox activo, auxiliar SUID no configurado correctamente (`nobody:nogroup`, NoNewPrivs 1, Seccomp 2); B03 captura/DOM y B04 axe-core bloqueados; B05 integridad Git PASS pero limpieza FAIL por dos zombis nuevos adoptados por PID 1. No hubo desactivación de sandbox, permisos ampliados, cambios versionados ni publicación. La existencia de navegador compatible en Cloud no está acreditada; no repetir la misma imagen sin nuevas condiciones autorizadas. Evaluar entorno gestionado con sandbox o vía GitHub Actions, sin confundir ejecución externa con navegador en Codex. V06 histórico abierto; PT0 abierto, F1 sin autorización. **Aceptación formal del piloto pendiente de dirección.** Registros siguientes históricos.

**Autorizado por dirección:** [piloto de viabilidad Chromium Cloud B01–B06](cloud/PT0_CLOUD_BROWSER_PILOT.md), con Playwright y axe-core sobre página sintética, instalación reproducible de dependencias permitida, sin nuevos navegadores, paquetes de sistema, relajación de seguridad, cambios versionados ni suites TGCV completas. Pendiente ejecución y aceptación; fijar SHA remoto tras persistencia. Matriz de nueve proyectos intacta; V06 histórico abierto; PT0 abierto, F1 no autorizada.

**Aceptación parcial V01–V07 por dirección (2026-12-07):** instalación reproducible y validación integrada Cloud aceptadas; resultado original 6 PASS/1 FAIL/0 BLOCKED conservado. V06 abierto por zombi Pagefind; verificar tratamiento en ejecución aislada posterior sin intervenir PID 1. V04/V05 solo diagnóstico. Siguiente: preparar pruebas funcionales y accesibilidad Cloud, incluida transferencia segura de suites locales, bajo autorización separada. PT0 abierto; no nuevas instalaciones, pruebas E2E/a11y, F1 ni publicación autorizadas. Véase [ficha](cloud/PT0_CLOUD_TECHNICAL_VALIDATION.md). Registros inferiores históricos.

**Resultado Cloud V01–V07 comunicado 2026-12-07:** [informe persistido](cloud/PT0_CLOUD_TECHNICAL_VALIDATION_RESULT_2026-12-07.md), **6 PASS / 1 FAIL (V06) / 0 BLOCKED**. Instalación con npm ci estricta PASS (560 paquetes) y npm run validate PASS en segunda ejecución tras ASTRO_TELEMETRY_DISABLED=1 (Astro Check 25/25, lint, formato, Vitest 8/8, build). Primer validate falla al crear ~/.config/astro. V04/V05 PASS solo inventario: navegadores Playwright y suite a11y ausentes, Playwright/axe-core disponibles; install-deps --dry-run evidencia dependencias de sistema no resolubles sin nuevos permisos/paquetes. V06 Git limpio, pero zombi pagefind_extend PID 1503 adoptado por PID 1 ⇒ **FAIL literal conservado**, sin proceso activo/puerto. Auditoría npm no realizada. **Aceptación de paquete pendiente de dirección**; instalación y validación técnica acreditadas por informe de Codex, no ejecución real E2E/a11y ni preview. PT0 abierto, sin F1 ni publicación. Registros inferiores históricos.

**Autorizado por dirección:** [instalación reproducible y validación técnica Cloud V01–V07](cloud/PT0_CLOUD_TECHNICAL_VALIDATION.md). Incluye npm ci, npm run validate y diagnóstico de navegadores/suites sin instalación de sistema ni ejecución E2E/a11y. Sin cambios versionados, ampliación de permisos, commits, publicación ni F1. Pendiente ejecución y aceptación; fijar SHA remoto tras persistir ficha y seguimiento.

**Inicio explícito Cloud: ACEPTADO por dirección (2026-12-07).** Cierre limitado del bloque de acreditación conforme a DEC-PT0-CLOUD-002 y [ficha de acreditación](cloud/PT0_STARTUP_ACCREDITATION.md). C03–C07 evidencia favorable, C08–C10 PASS; C01–C02 no exigibles. Siguiente: preparar instalación reproducible y validaciones técnicas efectivas en Cloud, con autorización separada. PT0 global abierto; no instalación, pruebas, F1 ni publicación autorizadas por esta aceptación. Los registros siguientes son antecedentes.

**Resultado nuevo — controles residuales Cloud:** [C08–C10 completados 3 PASS / 0 FAIL / 0 BLOCKED](cloud/PT0_STARTUP_CHECKS_C08_C10_RESULT_2026-12-07.md), informe aportado por dirección y persistido; partida `96019d0549c9c501e484668d0fad51eaccb8d030`, checkout final limpio, 15/15 directas coherentes en manifiesto/lockfile y versiones Cloud declaradas compatibles. Excepción opcional Windows ia32 no aplicable a Linux x64. La aceptación formal del procedimiento de inicio explícito queda pendiente de dirección. **PT0 global NO cerrado**: instalación reproducible, validación empírica y otros paquetes PT0 pendientes; PT0.7 auditoría de 14 documentos. No autorización de instalación, pruebas, commits técnicos, F1 ni publicación. Los párrafos siguientes son checkpoints anteriores.

Dirección autoriza paquete residual C08–C10 según [ficha de acreditación](cloud/PT0_STARTUP_ACCREDITATION.md). Solo comprobaciones de lectura y selección segura de rama; sin instalación ni pruebas. Pendiente ejecución, informe y aceptación. Fijar SHA remoto tras persistir autorización.

**Decisión vigente DEC-PT0-CLOUD-002:** dirección aprueba inicio explícito verificable mediante ficha autorizada. No exigir automatización del arranque; preservar seguridad, integridad, autorizaciones y evidencia. Priorizar autonomía de implementación del Playground/demostrador y pruebas web automatizables, especialmente accesibilidad, sin intervención manual comando a comando. Las dos acreditaciones conservan resultados históricos; no se acepta PT0. Siguiente propuesta: cerrar controles pendientes de inicio mediante comprobación acotada de requisitos efectivos, manifiesto/lockfile y restricciones, previa autorización. No instalación ni F1. Los registros de acreditación siguientes son antecedentes.

**Actualización — segunda acreditación Cloud:** [Informe persistido](cloud/PT0_STARTUP_ACCREDITATION_RESULT_2_2026-12-07.md) y [ficha reconciliada](cloud/PT0_STARTUP_ACCREDITATION.md). Resultado original 4 PASS, 1 FAIL, 5 BLOCKED; **PT0 NO ACREDITADO**. C03/C05/C06/C07 PASS. La selección de rama funciona por aplicación explícita y checkout limpio en `4059a7416a20efa12cb8274a9e3881f78cdc47b8`; C01/C02/C04 carecen de evidencia de automatización. C08 FAIL informado por divergencia Node/npm, pero Node Cloud v24.22.3 satisface el requisito `>=22.23.4` de Technical Baseline §2 (versiones antiguas = observaciones históricas), por lo que no se justifica alterar Cloud por coincidencia exacta. C09/C10 sin completar. No tercera ronda automática; decidir exigencia de activación automática vs invocación por paquete, preservar criterios originales hasta decisión de dirección. Sin F1, instalación ni despliegue. Los párrafos anteriores describen el estado previo a esta segunda ejecución.


Dirección autoriza expresamente la segunda [acreditación Cloud C01–C10](cloud/PT0_STARTUP_ACCREDITATION.md#segunda-acreditación--autorización-de-dirección-2026-12-07), en tarea nueva, sin reutilizar checkout fallido, instalación ni F1. Pendiente de ejecución y aceptación; fijar HEAD remoto antes de iniciar.

**Resolución de incidencia Cloud:** dirección confirma que las versiones corregidas de [setup.sh](cloud/setup.sh) (commit `00193b8e5f67ccb0e41d5eb47b6d36180eccc843`) y [startup-skill.md](cloud/startup-skill.md) (commit `5a18e8e8fcd99914c96397eed2f58623cfb6973a`) están guardadas en Codex Cloud. Copias Git verificadas de nuevo. No reutilizar checkout fallido; conservar evidencia. Segunda acreditación C01–C10 pendiente de autorización independiente, con referencia Git fijada antes de ejecución. Evaluar fiabilidad, autonomía, continuidad, seguridad y eficiencia de Codex sin ampliar innecesariamente la configuración. No se acredita ejecución ni instalación por esta confirmación.

**Resultado de acreditación Cloud PT0 (2026-12-07): NO ACREDITADO, 4 PASS / 4 FAIL / 2 BLOCKED.** Informe y análisis: [PT0_STARTUP_ACCREDITATION_RESULT_2026-12-07.md](cloud/PT0_STARTUP_ACCREDITATION_RESULT_2026-12-07.md). Checkout Cloud reportado en rama `work` (HEAD inicial `eb17f404…`) con 193 cambios preparados tras un `git switch --track` fallido; el remoto autorizado `08974c6b…` fue recuperado, pero HEAD no cambió. C01/C02 sin prueba de ejecución automática. Sin instalación ni F1; requiere recuperación y nueva acreditación bajo autorización independiente.

Dirección autorizó el [paquete de acreditación de inicio Cloud](cloud/PT0_STARTUP_ACCREDITATION.md) el 2026-12-07: C01–C10, sin instalación ni modificación desde Codex. Pendiente de ejecución y aceptación. Fijar HEAD remoto tras persistir la ficha y este seguimiento, antes de iniciar la tarea.

Configuración Codex Cloud guardada por dirección para reutilización entre chats: [script provisional de diagnóstico](cloud/setup.sh) y [habilidad de inicio](cloud/startup-skill.md), persistidos y verificados en GitHub. Siguiente control: acreditar conjuntamente orden de ejecución, selección de rama y referencia autorizadas y preparación técnica bajo autorización específica. No se ha ejecutado ni acreditado la instalación.

Dirección autoriza retomar PT0 tras la reorganización documental y reserva la auditoría exhaustiva para PT0.7. PT0.7 incluye una auditoría exhaustiva de los doce documentos de desarrollo y los dos AGENTS.md activos (14/14): estructura, integridad, coherencia normativa y operativa, referencias cruzadas, separación de estados históricos y vigentes, autorizaciones, continuidad independiente desde GitHub y correspondencia con la línea base técnica acreditada. Resolver discrepancias y verificar remotamente las correcciones antes de solicitar aceptación expresa de dirección y autorización de F1. La revisión documental anterior no sustituye este control.

Siguiente hito: acreditar viabilidad y configuración remota, rama efectiva y permisos, y preparar traslado seguro de cambios y evidencias pendientes antes de continuar I01–I03. No se autoriza por esta decisión instalación, ejecución técnica, commit técnico ni F1. Referencia de cierre de la revisión AGENTS: 34d6cc91a8bafbd67495052b491c39492fba6731.


**Directriz operativa vigente desde 2026-12-07:** [DEC-PT0-EFFICIENCY-001](TGCV_WEB_DEVELOPMENT_DECISION_REGISTER.md#dec-pt0-efficiency-001--eficiencia-operativa-de-la-fase-preparatoria-2026-12-07), commit be8557908ffa2fac3102beed72a3340dfaa17221. Reservar Codex para Fase 1; ejecución directa GitHub preferente, WSL solo imprescindible, automatización y agrupación por bloques, supervisión por hitos, sin microgestión ni ampliación de autorizaciones. Aplicar inmediatamente: consolidación documental I04 y agrupación I01–I03/validaciones EXEC-004. No iniciar nuevos paquetes de preparación por esta directriz.

**Arquitectura objetivo vigente:** DEC-PT0-CLOUD-001, [esquema y arquitectura en Development Master Plan](TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md#modelo-operativo-integrado--el-paquete-autorizado-como-unidad-de-trabajo). ChatGPT + Codex web (desde Fase 1) + GitHub + ejecución remota/Actions + preview privada. Equipo local auxiliar. Backup espejo Git PASS según salida aportada (210 ramas, 6 etiquetas, 17142 commits); preservación separada local/evidencias PASS (151 MB, 7/7 SHA256); siguiente hito: viabilidad remota y reconciliación selectiva. I04 consolidado; I01–I03 suspendidos hasta traslado seguro. No activación Codex ni publicación.

Este bloque orienta la continuidad; no sustituye las actas históricas ni los documentos normativos. Actualizarlo en cada avance posterior junto con el registro cronológico, conforme a CD1-PERSIST-001.

- Checkpoint vigente: PT0.5.6.7 — 6.3.2.1 I04 implementación local completada, aceptación empírica pendiente. 6.3.2 1/5 (20 %); 6.3 1/7; paso 6 2/7; PT0.5.6.7 5/7; PT0.5.6 6/8; PT0.5 5/8. Siguiente bloque I01–I03 e integración conforme EXEC-004 y DEC-PT0-EFFICIENCY-001. Sin commit técnico, main ni publicación.

- Rama vigente: strategy/tgcv-web-master; rama histórica CD1: web/f0-documentation-consolidation. Base histórica de desarrollo: strategy/tgcv-web-master, ff23f832e. GitHub es fuente de verdad.
- F0 histórico: PT0.1 y PT0.2 cerrados; PT0.3 7/8 (87,5 %); PT0.4 90 %; PT0.5 4/8 (50 %); PT0.6–7 pendientes. Dos de siete paquetes cerrados; media parcial no ponderada 61,1 %, no esfuerzo ni avance CD1.
- CD1.3: contraste textual y visual panorámico 124/124, ampliaciones selectivas realizadas con límites de recorte original; auditorías retrospectivas y transversales registradas. Evaluación individual y aceptación documental definitiva 15/15; ambos AGENTS incorporados y maestros reconciliados. Doce documentos de desarrollo y ambos borradores revisados. CD1.4: AGENTS incorporados y unidad 15 maestros afectados reconciliada; referencias de estado reconciliadas; CD1.5 cerrado: 7/7 controles, 90/90 celdas favorables, aceptación documental definitiva 15/15 tras prueba independiente y verificación dirigida de correcciones; CD1.6 cerrado: integración remota y sincronización local verificadas en 5cdc077edb008fe755a589b88485fdaaa839adbe; CD1 cerrado 6/6; sincronizar el acta de cierre posterior; segunda prueba de continuidad y operatividad integral en PT0.7 tras completar PT0.5.5–PT0.5.8 y PT0.6. CD1.4 incorporación y reconciliación, CD1.5 verificación y prueba independiente de continuidad, cierre conforme a Work Packages. No confundir aceptación de borradores con archivos activos.
- Decisiones prevalentes: DEC-SP2-EDITORIAL-001 (propagación editorial realizada CD1.4), DEC-SP4-INTEGRATED-001, DEC-SP1-BILINGUAL-001 (Home EN y aceptación ES/EN antes de Explora), DEC-SP3-ARTIFACT-PUBLICATION-001 (destinos públicos verificados y autorización de subida independiente). D01 resuelta operativamente; D02–D04 reclasificadas sin reabrir Home; D05 propagada en Learning Master Architecture v2.1. Consultar Decision Register y maestros para autoridad y alcance.
- Pendientes técnicos: fuentes externas selectivas y verificación individual canónica, validación interactiva, scripts Astro de segundo plano, validación visual y accesibilidad completas. Preservar clon independiente y respaldo, siete opcionales y lockfile. No ejecutar Initial Prompt hasta cierre CD1, validación del perfil y autorización expresa.
- PT0.5.5 cerrado 8/8 (100 %), consolidación técnica 2c704ccb7d7da6cd5127b9bd38d9261f2aa55900 y reconciliación documental verificadas. PT0.5 alcanza 5/8 (62,5 %). PT0.5.6 — Validación visual y accesibilidad: desglose y planteamiento aprobados, PT0.5.6.1 a .6 cerrados (6/8, 75 %); siguiente PT0.5.6.7 pendiente de autorización. No iniciar otros paquetes, ejecutar Initial Prompt, publicar ni trabajar en main. Sincronización local del cierre PT0.5.5 verificada en df83cabd2; nuevas actualizaciones documentales requieren sincronización posterior.
- Las entradas siguientes son cronológicas: sus porcentajes, pendientes y próximos pasos describen el momento de registro; prevalecen las rectificaciones posteriores y este punto de control, subordinado a decisiones aprobadas.


El entorno local se utiliza exclusivamente como respaldo o recurso auxiliar cuando sea estrictamente necesario, con autorización expresa, alcance mínimo y registro del resultado en GitHub. No es requisito ordinario de ejecución ni de aceptación.

## Anexo A. Registro cronológico y antecedentes de ejecución

### Antecedente de consolidación documental registrado el 2026-12-07

DEC-PT0-CLOUD-001: dirección autoriza reconciliar maestros y persistir modelo integrado. Trece documentos previos actualizados y recuperados íntegramente; referencias: Decision Register 8f9cf836, Master Plan eccd8f28, Workflow 53f54579 (incluye reglas AGENTS de referencia), Initial Prompt 6186a4a9, Technical Baseline 8aba181a, Authorized Source Map a6e540c82, Local Sources Guide e5e5e2a9, Source Inventory 7745fb7b, Work Packages d5118e1c, Acceptance Criteria 21450c03, Evidence Register 23ccd6ea, AGENTS raíz ab0fd9b8, web/AGENTS 327c8328. Este registro completa la unidad de 14 documentos tras verificación remota. El registro conserva los hechos históricos de preparación local; no acredita equivalencia técnica remota.

Modelo: paquete autorizado como unidad; ChatGPT especifica, dirección autoriza, GitHub fija base y rama, Codex Cloud ejecuta dentro del alcance, Actions valida independientemente cuando autorizado, ChatGPT/dirección revisan, consolidación Git autorizada y maestros verificados cierran. WSL/CLI auxiliares. GitHub público verificado; no modificar visibilidad ni crear destinos sin aprobación. Entorno TGCV guardado según dirección, habilidad de inicio configurada, script instalación pendiente; main aún mostrado y rama efectiva no verificada. PT0 permite preparación Cloud específicamente autorizada, no Initial Prompt ni F1. Siguiente hito: comprobar rama, permisos efectivos, versiones y viabilidad remota; autorización agrupada de instalación/validación y traslado seguro de suite a11y/evidencias. I01–I03 suspendidos hasta traslado; I04 preservado, aceptación empírica pendiente. No ampliar EXEC-004, no commits técnicos ni publicación. No se ejecutaron pruebas, instalaciones ni traslados en esta reconciliación.



### Estado histórico de preparación F0

Los estados y siguientes pasos registrados a continuación corresponden a sus fechas originales; no constituyen autorización actual ni instrucciones de ejecución local. El punto de control vigente y Work Packages determinan la continuidad.

Registro de resultados de ejecución, no estimación de duración. Plan aprobado para avanzar paso a paso. Primera auditoría exclusivamente de lectura.

| PT0.1 — Control | Estado |
|---|---|
| Acceso GitHub | Verificado |
| Rama y commit remoto | Verificado |
| Documentos maestros | Verificado |
| Carpetas históricas | Verificado |
| Estructura y dependencias Astro | Verificado |
| AGENTS.md existentes | Verificado |
| Sincronización local | Verificado |
| Compilación local | Verificado |

PT0.1 cerrado: 8/8 (100 %). Auditoría remota 6/8, sincronización 7/8, compilación 8/8. Base ff23f832e, build 23,60 s, salida 0, dos páginas, Pagefind generado, árbol limpio. Advertencias no bloqueantes registradas en Technical Baseline.

| Paquete F0 | Estado |
|---|---|
| PT0.1 Línea base y sincronización | Cerrado |
| PT0.2 Inventario documental y código | Cerrado |
| PT0.3 Mapa de fuentes autorizadas | En curso |
| PT0.4 Instrucciones AGENTS.md | En curso |
| PT0.5 Comandos y controles técnicos | En curso |
| PT0.6 Línea base visual Home | Pendiente |
| PT0.7 Consolidación del plan maestro | Pendiente |

F0: 2/7 paquetes cerrados (28,6 %).

### PT0.2 — Cierre estructural

| Control | Estado |
|---|---|
| Auditoría transversal de cuatro ramas | Verificado |
| Inventario documental web | Verificado |
| Componentes Astro | Verificado |
| Libro y PoC Starlight | Localizados |
| Matriz vigente v1.51 | Identificada |
| Familias experimentales | Localizadas |
| Código Playground | Localizado |
| Full Chain | Localizado |
| Estado Value Explorer | Determinado: no código |
| Fuentes y carencias legales | Identificadas |

Avance inicial 8/10 (80 %), cierre 10/10 (100 %). Pendientes trasladados a paquetes correspondientes: licencias, contribución, autoridad y vigencia individual de fuentes; caso clínico excluido como requisito por DEC-SP4-INTEGRATED-001. Inventario estructural no equivale a aceptación funcional ni verificación exhaustiva de artefactos.

### PT0.3 — En curso

| Hito PT0.3 | Estado |
|---|---|
| Jerarquía de autoridad | Definida |
| Fuentes SP1 | Identificadas |
| Fuentes SP2 | Identificadas |
| Fuentes SP3 | Identificadas |
| Fuentes SP4 | Identificadas |
| Modelo híbrido | Definido |
| Raíces locales | Identificadas |
| Verificación individual de fuentes canónicas | Pendiente |

7/8 (87,5 %), estado histórico al final de página 29. No solicitar más búsquedas locales en esta fase. Inventario material exhaustivo corresponde a SP3.

### Alcance vigente SP4

El demostrador TGCV será único e integrado desde el diseño. Full Chain proporciona el motor del sistema modelado, espacio de transformaciones accesibles, exploración y selección de trayectorias y restantes operaciones TGCV. VALUE estructura el recorrido por sus fases y habilita interacciones de contexto, propósito, criterios de valor, evaluación de alternativas y decisiones. Value Explorer no es un segundo motor ni aplicación. El caso clínico queda excluido como fuente de requisitos. Diseñar conjuntamente interfaz, flujo, estado compartido y trazabilidad antes de desarrollar nuevas interacciones. La correspondencia exacta de fases VALUE y operaciones TGCV y el reparto de cálculos requieren diseño funcional posterior basado en fuentes canónicas. Preservar Python y verificar equivalencia antes de evolución. Playground introductorio diferenciado.

Decisión confirmada por dirección; no acredita implementación ni nuevas pruebas.

No se ha iniciado F1 ni autorizado publicación.

### Punto de control PT0.4

| Paquete | Hitos de preparación | Estado |
|---|---:|---|
| PT0.1 | 100 % | Cerrado |
| PT0.2 | 100 % | Cerrado |
| PT0.3 | 87,5 % | Verificación parcial |
| PT0.4 | 90 % | Redacción completa, pendiente de consolidación |
| PT0.5 | 0 % | Pendiente |
| PT0.6 | 0 % | Pendiente |
| PT0.7 | 0 % | Pendiente |

Porcentajes históricos de páginas 35–37, no esfuerzo consumido. Avance estimado F0: 53,9 %, media sin ponderación de siete paquetes. Páginas 31–34: redactados íntegramente los dos borradores AGENTS.md en Codex Workflow; no activados todavía. Ficha operativa completada; sección 8 web sustituida y principio de independencia editorial añadido a raíz. Pendiente consolidación operativa PT0.7 y verificación de fuentes. Inglés técnico y WCAG 2.2 AA fueron propuestas en la redacción original; controles técnicos efectivos pendientes de PT0.5.

### PT0.5 — Preparación técnica

| Identificador | Actividad |
|---|---|
| PT0.5.1 | Verificación del entorno local |
| PT0.5.2 | Instalación y configuración de Codex CLI |
| PT0.5.3 | Permisos y restricciones de acceso |
| PT0.5.4 | Dependencias y comandos de desarrollo |
| PT0.5.5 | Pruebas automatizadas y calidad del código |
| PT0.5.6 | Validación visual y accesibilidad |
| PT0.5.7 | Controles de integración editorial |
| PT0.5.8 | Flujo Git y consolidación |

Integración editorial aprobada; Learning Master Architecture pendiente de actualización en su rama editorial en PT0.7.

| Actividad | Estado al final de página 124 |
|---|---|
| PT0.5.1 | Cerrada, 100 % |
| PT0.5.2 | Cerrada, 100 % |
| PT0.5.3 | Cerrado, 100 % |
| PT0.5.4 | Cerrado, 100 % | 
| PT0.5.5 | Propuesta inicial, suspendida por CD1 |
| PT0.5.6–PT0.5.8 | Pendientes |

PT0.5.1: Ubuntu 24.04.5 LTS, WSL2 6.18.33.2, Git 2.43.0, Node v22.23.5, npm 10.9.9, Python 3.12.3, Astro 7.4.14, Starlight 0.43.2. Rama strategy/tgcv-web-master limpia, HEAD ff23f832e coincidente con referencia remota local. Siete extraneous pendientes de análisis; scripts de calidad pendientes de PT0.5.5.

PT0.5.2:

| Hito | Resultado |
|---|---|
| Instalación de herramientas | Completada |
| Verificación de versiones | Codex 0.174.0, gh 2.45.0, rg 14.1.0, jq 1.7 |
| Autenticación Codex | Completada mediante código de dispositivo; Logged in using ChatGPT |
| Autenticación y acceso GitHub | Completada mediante GH_BROWSER=/bin/true; SSH conservado, ADMIN, PUBLIC, árbol limpio |

Seguimiento histórico: 0/8 al inicio; 1/8 (12,5 %) al cerrar PT0.5.1; avance parcial 18,75 % con PT0.5.2 al 50 %; al final del bloque PT0.5.2 al 75 %, equivalente a 21,875 % de avance parcial si se usa la misma media no ponderada. No confundir avance parcial con actividades cerradas. No se modificaron dependencias del proyecto ni archivos Git durante estas instalaciones. Procedimientos y resultados completos en Technical Baseline. Incidencia resuelta en páginas 45–46; PT0.5.2 pasó por 95 % (avance parcial PT0.5 24,4 %) y cerró al verificar acceso. Dos de ocho actividades cerradas (25 %).

### PT0.5.3 — Permisos

| Hito | Estado |
|---|---|
| Identificación de capacidades | Completado |
| Definición de perfiles | Completado |
| Matriz de permisos | Completado |
| Diagnóstico WSL | Completado |
| Configuración local | Completada y reconocida |
| Pruebas efectivas | Completadas, 100 % |

Avance histórico: 65 % tras doctor y diagnóstico WSL al 90 %; 66,7 % tras pwd básico; 83,3 % tras creación y reconocimiento de perfiles; 91,7 % tras siete pruebas iniciales PASS. Doctor 20 ok, 1 idle, 0 warn, 0 fail. Confirmados archivo externo visible fuera del sandbox, escritura externa auditoría denegada y HTTP/2 200 fuera del sandbox. Red: ambos perfiles devuelven curl (6) Could not resolve host; 11/11 controles directos, no prueba exhaustiva de red. Primera sesión real audit: OpenAI, perfil, aprobación never, sandbox read-only y lectura interna correctos; escritura denegada según informe del agente, falta traza directa; git status falla exit 128 por metadatos externos. Avance histórico 95 %. Bloqueo: TGCV-web es worktree vinculado a TGCV, actualmente en rama editorial. Migración a clon independiente propuesta y preparación ejecutada: limpieza interna y verificación previa PASS, local/remoto ff23f832ee93d154a5acc9fd925df7aeb6e23ed7, origin SSH, metadatos 137M. Clon provisional creado, equivalencia verificada y sustitución controlada completada. Avance histórico migración 28,6 %, 57,1 %, 64,3 %; cinco de siete pasos completados al final de página 64 (71,4 % calculado). Ignorados únicamente .astro, dist, node_modules; servidor PID 44381 detenido. Primer worktree move Permission denied, resuelto tras liberar directorio y verificar estado; respaldo TGCV-web-worktree-backup registrado, preservado. Clon definitivo TGCV-web/.git, HEAD original ff23f832ee93d154a5acc9fd925df7aeb6e23ed7, árbol limpio. Restauración npm ci (371 paquetes, 0 vulnerabilidades reportadas), build 14,98 s, dos páginas y Pagefind, Git limpio; Home confirmada en primer plano. Migración 6/7 (85,7 %), pasó por 78,6 %. Siete extraneous persisten, analizar PT0.5.4. Background timeout 30 s reproducido dos veces; status/logs sin servidor, puerto libre, ayuda sin opción timeout. Diferido PT0.5.4, primer plano provisional. Segunda sesión audit confirma acceso Git y metadatos propios, lectura y política never; comprobación directa posterior PASS (Read-only file system y archivo ausente). Sesión dev seis comandos exit 0, escritura interna confirmada, on-request y workspace-write. Limpieza final PASS, HEAD original, upstream local 0/0, .git propio. PT0.5.3 cerrado 100 % en página 73; PT0.5 3/8 = 37,5 %. No eliminar respaldo. No se ha ampliado acceso a fuentes externas. Consultar Technical Baseline 7.3. No iniciar desarrollo.

### PT0.5.4 — Dependencias y comandos

Cinco actividades: resolver background, analizar extraneous, política dependencias, catálogo comandos, validar/cerrar. PT0.5.4.1 resuelto operativamente: rg inicial sin resultados, rg --no-ignore localiza server.js 150–166, SIGTERM, eliminación lock y exit 1 tras timeout. Inspección líneas 1–180 solicitada; mecanismo hijo independiente y espera lock PID identificado, causa raíz pendiente. Consultar Technical Baseline 7.4.1. No modificar dependencias ni configuración.

Pruebas .1: log vacío y lock ausente tras fallo; ejecución directa con ASTRO_DEV_BACKGROUND=1 ready 18,322 s, lock/status/PID52384 coinciden; lanzador Node directo también timeout. nohup PASS PID52917, ready 22,693 s, localhost, HTTP200, status/logs/stop PASS, puerto libre, Exit143 esperado. Causa raíz no demostrada. Scripts dev:bg/status/logs/stop pendientes de implementación. .2 cerrada: npm explain completo y lockfile 7/7 opcionales, versiones coincidentes, linux x64; conservar paquetes y lockfile, causa extraneous desconocida. Avance 40 %. .3 política aprobada explícitamente página 84, cerrada 100 %. .4 catálogo aprobado página 85; apertura accidental de TUI audit por comando informativo, sin tarea; distinguir comandos de ejecución y referencia. .5 validación final PASS, build 9,83 s, 2 páginas, Pagefind 238 ms, versiones y Git coincidentes, servidor detenido. PT0.5.4 cerrado 100 %, PT0.5 4/8 = 50 %. Avances históricos estimados página 85: PT0.5.4 60 %, PT0.5 45 %, F0 65 %, no equivalentes a paquetes cerrados. Scripts pendientes.

### PT0.5-CD1 — Seguimiento

Histórico del PDF: CD1.1 PASS, referencia remota ff23f832e coincidente local; CD1.2 PASS, rama específica creada desde esa referencia, 2/6 (33 %); CD1.3 primer intento commit 5fd445794, ocho documentos, 0 archivos implementación, existencia verificada, 3/6 (50 %) declarado inicialmente. Página 89 identifica insuficiencia sustancial y reabre de hecho CD1.3: Initial Prompt 757 bytes y siete documentos demasiado resumidos. No considerar ese intento aceptado ni reutilizarlo como base de construcción actual.

| Documento | Deficiencia histórica que debe cubrir la auditoría final |
|---|---|
| Master Plan | Paquetes, secuencia, dependencias, entregables, aceptación |
| Source Inventory | Rutas concretas, activos, fuentes verificadas y candidatas |
| Authorized Source Map | Jerarquía, discrepancias, utilización por SP |
| Codex Workflow | Ciclo completo, autonomía, autorizaciones, ramas y consolidación |
| Technical Baseline | Procedimientos reproducibles, pruebas, seguridad |
| Initial Prompt | Contexto, misión, arquitectura, restricciones, fuentes, entregables y criterios |
| Development Progress | Paquetes, decisiones, incidencias y resoluciones |
| Evidence Artifact Register | Inventario individualizado de artefactos localizados |

Estado actual de construcción limpia: CD1.3 en curso, no cerrado; CD1.4–6 pendientes. La identificación del caso clínico Value Explorer citada como pendiente histórica queda anulada por DEC-SP4-INTEGRATED-001. Verificación individual de artefactos, implementación de comandos y aprobación de herramientas siguen pendientes. No modificar main, rama maestra web, Core ni capítulos durante CD1.3. PT0.5.5 suspendido hasta consolidación.

#### Control de cobertura de páginas 90–94

Las páginas 90–94 contienen principalmente una revisión histórica de material ya desarrollado en páginas 1–89, no nuevas especificaciones de implementación. CD1.3 permanece abierto. El avance histórico 2/7 correspondía a extracción y clasificación del PDF anterior, no al avance actual. La revisión histórica identificó los 41 paquetes originales, los seis bloques del Initial Prompt, once apartados raíz AGENTS y dieciséis web AGENTS, y nueve documentos afectados por integración editorial. Los identificadores de paquetes se conservan; la formulación antigua de Value Explorer basada en caso clínico queda sustituida por DEC-SP4-INTEGRATED-001. No volver a aprobar integración editorial (página 37) ni renombrar ValueLabOS sin aprobación. La matriz de trazabilidad y la auditoría final quedan pendientes; la coincidencia de contenido tras commit no acredita completitud semántica.

| Páginas originales | Materia para auditoría |
|---|---|
| 1–11 | Plan, subproyectos, fases, paquetes, metodología y prompt |
| 12–17 | Línea base y sincronización |
| 18–22 | Inventario documental y código |
| 23–31 | Fuentes autorizadas, evidencias, activos locales |
| 32–39 | AGENTS e integración editorial |
| 40–46 | Entorno, instalación, autenticación |
| 47–73 | Seguridad, aislamiento, clon independiente |
| 74–86 | Astro, dependencias, procedimientos y comandos |
| 87–91 | Calidad y consolidación exhaustiva |

Clasificación histórica del PDF de 91 páginas, ampliada por los bloques restantes del PDF actual de 124 páginas. No representa una matriz final de trazabilidad.

#### Control de cobertura de páginas 95–99

Recapitulación histórica: política de dependencias página 84, catálogo aprobado 85 y acta 86; advertencias Starlight, i18n y sitemap pendientes conocidos. Seguridad: perfiles audit/dev fuera del repositorio, consolidación supervisada no tercer perfil, pruebas limitadas a alcance observado, clon independiente con respaldo. Inventario: jerarquía A1–A8 por ámbito, almacenamiento híbrido, activos candidatos, diez campos del registro y doce documentos de desarrollo más AGENTS y maestros. Conservar identificadores originales de once paquetes SP4 y doce dimensiones de aceptación. Las siete entradas de calidad renderizadas como {cmd} en página 95 se sustentan en catálogo original página 84, no se interpretan como comandos nuevos. Los procedimientos completos se mantienen en sus documentos de destino, sin duplicar la recapitulación. La propuesta histórica de reconstrucción documento a documento queda sustituida por la instrucción vigente de construcción limpia incremental por bloques. Auditoría final y verificación individual de fuentes pendientes.

#### Control de cobertura páginas 100–104

Decisión explícita CD1-PERSIST-001: persistir avances en cada conversación, no esperar a un punto de control futuro. Los commits históricos 5731ef30, 95730fbe, 68c55dbe y 22ec6801 son antecedentes descartados como base de redacción. No recuperar el ledger provisional. Recuento reconciliado: F0 7, F1 7, F2 8, F3 7, F4 11, F5 1 = 41 paquetes originales; el recuento 40 de página 102 excluía F5. La cobertura de páginas no equivale a aceptación documental. Control actual de quince unidades: doce documentos en elaboración, dos AGENTS operativos pendientes, maestros afectados pendientes; 0/15 aceptadas mediante auditoría integral. Prueba final de continuidad sin memoria ni PDF pendiente. Contraste visual de diagramas pendiente. No modificar main ni publicar sin autorización.

#### Control de cobertura páginas 105–109

Recapitulación histórica de B04–B05, no nuevas ejecuciones. Contrastadas las cuatro referencias y recuentos de árboles en Source Inventory, la discrepancia v1.47/v1.51, el cierre PT0.1 (23,60 s, exit 0, 8/8) y PT0.2 (10/10; F0 2/7), y el alcance integrado en Master Plan y Work Packages. Los commits históricos 41ea71b6 y 2a6a456e no son base de redacción. La secuencia antigua basada en caso clínico queda sustituida por DEC-SP4-INTEGRATED-001, ya incorporada en B06 con páginas 110–112. Licencias y contribución pendientes antes de publicar, no bloqueantes para desarrollo; no inventar condiciones. Verificar individualmente fuentes y artefactos en paquetes correspondientes. Contraste visual y auditoría semántica final pendientes. No declarar nuevas validaciones técnicas o científicas.

#### Control de cobertura páginas 110–114

Páginas 110–112 ya incorporadas anticipadamente en B06 (adc420ee); no contabilizarlas dos veces. Contraste directo de Master Plan 6.2: arquitectura conceptual, tabla de ocho aspectos, motor Full Chain, recorrido VALUE, estado compartido, continuidad Home–Playground–Experimenta–Starlight y diseño funcional posterior presentes. Confirmación explícita de dirección página 111. Codex Workflow sección 10 e Initial Prompt contienen alcance integrado y exclusión clínica. Authorized Source Map contiene cinco referencias históricas y restricciones de autoridad; actualizar vigencia en PT0.7. Páginas 113–114 recapitulan tres niveles de instrucciones, 27 secciones AGENTS y autonomía técnica; no recuperar la regla histórica menos restrictiva de dependencias significativas, pues la política aprobada página 84 exige autorización de toda nueva dependencia y actualización. No se han activado AGENTS ni cambiado permisos. Los alias portables y agrupación find de B06 son adaptaciones propuestas, no permisos concedidos. PT0.3 histórico 7/8; verificación individual pendiente. Contraste visual y auditoría transversal completa pendientes.

#### Control de cobertura páginas 115–119

Recapitulación histórica B07–B09. Contrastados en Master Plan los trece repartos de responsabilidad, siete principios, cinco paquetes SP2-IE y siete pasos de sincronización; incorporado diagrama textual de arquitectura editorial de página 116. Initial Prompt contiene independencia editorial y seis apartados en español. Codex Workflow mantiene independencia editorial en inglés; corregida regla residual raíz sección 7 sobre dependencias significativas para aplicar autorización de toda nueva dependencia o actualización (política posterior aprobada). Propagación a Learning Master Architecture pendiente en rama editorial; tecnología de sincronización pendiente de auditoría PoC. Los cuatro perfiles conceptuales de página 117 son históricos, sustituidos por dos perfiles técnicos y consolidación supervisada. Technical Baseline conserva versiones y procedimientos de autenticación; GitHub CLI pendiente en página 44, resuelto posteriormente. Siete extraneous preservados tras comprobación posterior. No repetir instalaciones ni autenticaciones. Los commits históricos 00aa4dca y 84cdeaf7 no son bases de redacción. Auditoría completa y contraste visual pendientes.

### Fin de lectura secuencial — páginas 120–124

124/124 páginas leídas textualmente; 25 bloques, sin doble cómputo de 110–112. Las últimas páginas documentan las omisiones del intento descartado, la exigencia de incorporar íntegramente sección 8 al Initial Prompt, seis entregables adicionales de auditoría editorial, revisión transversal y reinicio en limpio. Se ha comprobado el texto del Prompt actual: seis apartados completos en español e independencia editorial presentes; añadidos directamente los seis entregables explícitos de página 121 y corregida la regla residual de dependencias. Los commits históricos d3e9e9c0, 76579e77, dd2920f5, e076bfdd, b1f697ea y 6fa52be6 no se reutilizan como base. No ejecutar nuevamente las eliminaciones históricas. La instrucción vigente es construir documentos completos, autocontenidos y directamente utilizables, sin resúmenes ni anexos repetitivos. Lectura textual concluida, no aceptación documental. CD1.3 sigue abierto hasta auditoría y correcciones; CD1.4–6 pendientes. Doce documentos en elaboración, 0/15 unidades aceptadas por auditoría integral. Pendientes contraste visual de fuentes, cobertura semántica documento a documento, reconciliación de contradicciones, verificación transversal, AGENTS activos, maestros afectados y prueba de continuidad independiente. No iniciar PT0.5.5 ni integrar o publicar sin autorización.

#### Auditoría del Plan Maestro — primera comprobación

Contrastadas páginas 1–8 del PDF con el Plan Maestro completo recuperado del commit 30f01588. Corregidas directamente omisiones de infraestructura compartida, secuencia de aprobación editorial por página, revisión conjunta PT1.7, blog, estrategia de ramas y ciclo de trabajo; completada tabla de doce documentos con Decision Register, numerada integración editorial y corregida descripción temporal del worktree. No constituye aceptación del Plan Maestro: falta contraste del resto del PDF, diagramas y coherencia transversal. 0/15 unidades aceptadas. CD1.3 abierto.

#### Auditoría del Plan Maestro — segunda comprobación

Contrastadas páginas 9–14 con el Plan Maestro. Incorporadas las doce dimensiones completas de F5, los tres niveles de instrucciones, preservación de AGENTS existente, finalidad contrastable del diagnóstico y autonomía técnica delimitada. Reconciliada la regla de persistencia con CD1-PERSIST-001. Los resultados de sincronización y comandos históricos pertenecen a Technical Baseline; no duplicarlos en el Plan. Pendiente contrastar páginas 15–124 y comprobar correspondencia con Work Packages, incluida la distinción entre numeración PT4 original y etapas técnicas de 6.2.1. No aceptación definitiva.

#### Auditoría del Plan Maestro — tercera comprobación

Contrastadas páginas 15–24. Integradas directamente jerarquía A1–A8, autoridad por ámbito, matriz canónica y cierre causal, circuito de seis pasos de evidencias, diez oportunidades de reutilización, alcance de auditoría Full Chain y PoC. No reincorporada la exigencia histórica del caso clínico, sustituida por decisión páginas 110–112. Los logs, rutas detalladas y recuentos de inventario corresponden a Technical Baseline y Source Inventory, pendientes de auditoría propia. Pendiente contraste páginas 25–124, visual y transversal. Sin aceptación definitiva.

#### Auditoría del Plan Maestro — cuarta comprobación

Contrastadas páginas 25–39. Incorporados modelo de entorno Windows/WSL y acceso selectivo, distinción reglas AGENTS/aislamiento efectivo, Stratus opcional, inventario dirigido por matriz, autonomía completa, ficha de diez campos, ocho actividades PT0.5 y propagación editorial. Contrastadas trece responsabilidades, siete principios, cinco paquetes y siete pasos de SP2 ya presentes. Conservada aclaración 3e62486 sobre demostrador único y PoC de cuatro capítulos. Cuatro perfiles conceptuales históricos sustituidos por dos técnicos y consolidación supervisada; caso clínico excluido por decisión posterior. Textos íntegros AGENTS y procedimientos locales se auditarán en sus documentos específicos. Pendientes páginas 40–124, contraste visual completo y coherencia transversal. Sin aceptación definitiva.

#### Auditoría del Plan Maestro — quinta comprobación

Contrastadas páginas 40–59. Incorporados directamente §7.2 seguridad y perfiles, distinción repositorio público/despliegue, mínimo privilegio, restricciones de red y credenciales, límites de las pruebas, razón de migración a clon completo y protección de otros worktrees; completada línea base de versiones y autenticaciones en PT0.5. Renumerada responsabilidades como §7.3. Los comandos, TOML y actas completas se contrastarán en Technical Baseline y las reglas permanentes en Codex Workflow/AGENTS. No se repitieron pruebas ni se modificó configuración local. Pendiente páginas 60–124, contraste visual y transversal. Sin aceptación definitiva.

#### Auditoría del Plan Maestro — sexta comprobación

Contrastadas páginas 60–79. Integradas siete etapas de migración, protección del respaldo, controles de cierre PT0.5.3, límites de validación visual y de exec, Bubblewrap integrado, cinco actividades PT0.5.4 y resolución operativa Astro. Renumeradas responsabilidades a §7.4. No repetidas pruebas ni modificados scripts. Los comandos completos y registros se auditarán en Technical Baseline; los adjuntos de logs citados pero no reproducidos en PDF no se consideran inspeccionados. Pendientes páginas 80–124, contraste visual y transversal. Sin aceptación definitiva.

#### Auditoría del Plan Maestro — séptima comprobación

Contrastadas páginas 80–99. Incorporadas directamente política aprobada de dependencias con once reglas y autonomía, siete paquetes opcionales verificados, catálogo operativo y distinción de comandos informativos, cierre histórico PT0.5.4 y avance PT0.5. Contrastados niveles documentales, doce documentos, ficha de paquetes y secuencia CD1; se mantiene la concepción integrada posterior de SP4 frente a la referencia histórica al caso de uso. Catálogo detallado y actas se auditarán en Technical Baseline; criterios y paquetes en sus documentos específicos. Pendientes páginas 100–124, contraste visual y transversal. Sin aceptación definitiva.

#### Auditoría del Plan Maestro — octava comprobación

Contrastadas páginas 100–124: finalizado contraste textual secuencial 124/124. Verificada concepción integrada de §6.2 frente a pp110–112 y arquitectura editorial §4.5 frente a pp116–117; mantenidas decisiones prevalentes, sin recuperar caso clínico ni cuatro perfiles históricos como requisitos vigentes. Incorporadas versiones IBM Plex Sans y Markdown Remark, exigencia de procedimiento ejecutable en ficha y condición definitiva de aceptación CD1 con quince unidades. Pendientes contraste visual de diagramas, revisión de redundancias y coherencia transversal con documentos especializados. No se declara aceptación definitiva del Plan Maestro ni de CD1. No se reutilizan documentos eliminados.

#### Auditoría del Plan Maestro — reconciliación final parcial

Contraste transversal de estructura de fases, 41 identificadores originales y cinco SP2-IE, secuencia SP4 y doce dimensiones F5 con Work Packages y Acceptance Criteria. Corregida denominación F2, explicitado total 46 y carácter provisional de secuencia SP4; trasladada propuesta TGCVLab a SP4. Inspeccionadas imágenes de diagramas pp108 y 116: incorporado diagrama híbrido de fuentes y confirmada arquitectura editorial. La consulta de p110 no devolvió imagen; su diagrama se contrastó textualmente, no visualmente. Pendiente completar contraste visual restante, depuración integral y prueba de continuidad. No se declara aceptación definitiva.

#### Auditoría del Plan Maestro — depuración y autonomía

Depurada introducción §7 sin eliminar condiciones operativas: resultados y restricciones permanecen en §§7.1–7.4 y PT0.5. Explicitada PoC de cuatro capítulos revisados. Verificados destinos de todos los enlaces Markdown relativos a documentos de desarrollo. El Plan identifica alcance, arquitectura, fuentes, responsabilidades, fases, aceptación y siguiente actividad suspendida; apto como documento de dirección para continuar auditoría de documentos especializados. No equivale a prueba definitiva de continuidad CD1, que requiere el conjunto completo, ni a aceptación final. Contraste visual restante pendiente.

#### Auditoría 02 — Work Packages: primera comprobación

Contrastadas páginas 5–9 del PDF y catálogo F0–F5. Conservados 41 identificadores originales y cinco SP2-IE; completados objetivo y entregable F0, procedimiento y entregable F1, alcance PT2.2–2.4 y PT2.6, nueve campos científicos y diseño Playground. Eliminada plantilla duplicada de nueve campos en favor de la ficha vigente de diez. No se declaran fichas individuales completas ni aceptación. Pendiente contraste de páginas 1–4 y 10–124, desgloses, dependencias y procedimientos individuales.

#### Auditoría 02 — Work Packages: segunda comprobación

Contrastadas páginas 1–4 y 10–24. Incorporada ficha PT0.1 con diez campos y procedimiento reproducible, diez controles PT0.2 y cierre estructural, procedimiento PT0.3 y circuito científico de seis pasos. Conservados cierres históricos sin repetir pruebas. Las fichas PT0.2/PT0.3 todavía requieren normalización formal de campos y contraste de desgloses posteriores. Pendiente páginas 25–124. Sin aceptación definitiva.

#### Auditoría 02 — Work Packages: tercera comprobación

Contrastadas páginas 25–39. Normalizadas fichas PT0.2 y PT0.3 a diez campos; ocho controles y referencias históricas, acceso local y Stratus; incorporada ficha PT0.4 y procedimiento de reconciliación de AGENTS; ampliadas cinco fichas SP2-IE con condiciones comunes, entregables, validación y dependencias operativas propuestas. PT0.5 conserva ocho actividades; detalle posterior pendiente. No activados AGENTS ni ejecutadas pruebas. Pendientes páginas 40–124 y normalización individual SP2-IE. Sin aceptación definitiva.

#### Auditoría 02 — Work Packages: cuarta comprobación

Contrastadas páginas 40–59. Normalizadas fichas PT0.5.1–3 (subactividades, no paquetes principales), versiones y carencias, autenticación corregida, dos perfiles y consolidación supervisada, once controles directos, limitación de primera sesión audit y diagnóstico/migración Git. Procedimientos detallados referenciados a Technical Baseline §§7.1–7.3, cuya auditoría individual sigue pendiente. No repetidas pruebas ni instalaciones. Pendiente contraste páginas 60–124 y normalización de PT0.5 principal. Sin aceptación definitiva.

#### Auditoría 02 — Work Packages: quinta comprobación

Contrastadas páginas 60–74. Integrados pasos 4–7 de migración, controles y resultados, tratamiento de Permission denied, restauración Astro, pruebas reales audit/dev y cierre histórico PT0.5.3. Normalizada ficha PT0.5.4 e incorporado diagnóstico inicial de timeout. Los encargos completos y comandos extensos permanecen en Technical Baseline, pendiente de auditoría propia. No repetidas pruebas ni modificados AGENTS operativos. Pendientes páginas 75–124 y normalización de PT0.5 principal. Sin aceptación definitiva.

#### Auditoría 02 — Work Packages: sexta comprobación

Contrastadas páginas 75–89. Sustituida descripción condensada PT0.5.4 por cinco procedimientos, actas, política completa y catálogo aprobado; preservadas limitaciones de diagnóstico y estado de scripts. CD1.1–2 históricos y reapertura CD1.3 explícitos; PT0.5.5 suspendido. No repetidas pruebas ni implementados scripts. Pendientes páginas 90–124, normalización principal PT0.5 y fichas restantes. Sin aceptación definitiva.


#### Auditoría 02 — Work Packages: séptima comprobación

Contrastadas textualmente páginas 90–109 del PDF de 124 páginas. Incorporadas en Work Packages las tres capas estratégicas/operativas/de trazabilidad, las siete etapas de persistencia incremental CD1-PERSIST-001, el inventario de quince unidades, seis condiciones de aceptación y la prueba final de continuidad independiente; reconciliados recuento de 41 paquetes y cinco SP2-IE, autoridad A1–A8, historia de seguridad y distinción de propuesta frente a aprobación. Los commits B01–B05 y las reconstrucciones de 91 páginas se retienen como antecedentes, no se reusan como base. Diagramas y contenido visual no contrastados en esta comprobación. Pendientes páginas 110–124, normalización principal PT0.5 y restantes fichas, trazabilidad integral y aceptación; 0/15 aceptadas. No se modificaron código, scripts ni AGENTS ni se reanudó PT0.5.5.


#### Auditoría 02 — Work Packages: octava comprobación

Contrastadas textualmente páginas 110–124; cobertura acumulada 124/124. Integradas directamente en F2, secuencia SP4, PT0.3, PT0.4 y procedimiento CD1.3/CD1.5 las precisiones sobre continuidad Home–Playground–Experimenta–Starlight, responsabilidades editoriales, autonomía, entregables diagnósticos, exclusión de documentos eliminados y aceptación. Eliminada sección redundante añadida en séptima comprobación; sus requisitos operativos se mantienen en apartados correspondientes. No se reutilizan commits descartados. Pendientes normalización PT0.5 principal y restantes fichas, auditoría transversal y visual, verificación individual de fuentes y aceptación. Cobertura textual no equivale a completitud; 0/46 fichas principales aceptadas. No se modificaron código, AGENTS activos ni otras ramas; PT0.5.5 suspendido.


#### Auditoría 02 — Rectificación del alcance CD1

Se retiran las fichas anticipadas de PT0.5 y PT0.5.5–8 introducidas en b7e10eb, restaurando el contenido anterior y explicitando el criterio de recuperación en Work Packages (commit 29786778d80d70fbaa4eeb2de027c13e72bb01b1, verificado íntegramente). Se conserva la propuesta original PT0.5.5, pendiente de aprobación, y las definiciones originales de PT0.5.6–8. No se reabren los cuatro cierres históricos.

Criterio vigente, confirmado por el usuario: construir en limpio documentos autocontenidos y directamente utilizables, recuperando íntegramente lo efectivamente trabajado en el PDF adjunto de 124 páginas, sin anticipar desarrollo posterior. Los indicadores históricos de fichas normalizadas y 46 fichas definitivamente aceptadas no constituyen criterio de cierre CD1; los 46 identificadores son inventario del plan, no obligación de desarrollar sus procedimientos ahora. Cobertura textual 124/124 no equivale a validación de integridad. Mantener auditoría de las quince unidades, reconciliación transversal, inspección visual pertinente y prueba de continuidad desde GitHub. Revisar primero posibles anticipaciones en auditorías previas y contrastar el contenido recuperado con la fuente. Después continuar auditorías restantes. Reanudar PT0.5.5 únicamente tras cierre CD1; persistir decisiones y resultados a medida que se desarrollen. Sin cambios de código, AGENTS ni main en esta rectificación.


#### Auditoría 02 — Revisión retrospectiva F0–F2 (primer contraste)

Contraste directo del PDF adjunto pp. 6–7, bloque original de ampliación SP2 y pp. 116–117 con Work Packages. Detectada tabla de procedimientos, dependencias y aceptación individuales SP2-IE expresamente derivados en auditorías previas, no desarrollados así en la fuente. Retirada selectivamente; conservados cinco identificadores, objetivos, condiciones editoriales y procedimiento común de siete pasos. Commit b309671efdae6222116acda82c4f79f48a7fa151 verificado por igualdad íntegra. Revisión retrospectiva no cerrada: falta contraste individual F0, F3–F5 y reconciliación de requisitos únicos del antiguo bloque de integridad pp. 90–109, sin restaurar anexos redundantes. No se acepta todavía ninguna unidad por este contraste parcial. PT0.5.5 suspendido.


#### Auditoría 02 — Contraste retrospectivo F3–F5 y PT0.5.4 (parcial)

Se registra el contraste anterior F3–F5: catálogo, arquitectura integrada SP4 y doce dimensiones de Acceptance Criteria presentes; sin aceptación definitiva. En esta sesión se reabrió el PDF adjunto y se contrastó directamente el bloque PT0.5.4.3–4 con Technical Baseline §7.4.4: diez comandos de desarrollo, siete de calidad, seis específicos de subproyectos, tres de Codex y nueve Git; estados y carácter provisional preservados. La selección de herramientas sigue pendiente. No se repitieron pruebas ni se desarrollaron fichas futuras. Pendiente contraste individual de PT0.1–PT0.5.3, política completa §7.4.3, actas y comandos §7.4.1–2 y §7.4.5, y requisitos únicos del antiguo bloque CD1. No se declara aceptación de unidad. Siguiente: completar contraste F0 por bloques.


#### Auditoría 02 — Contraste individual PT0.1

Registrado el contraste estructural previo PT0.1–4 (sin aceptación definitiva). Reabierto PDF Plan maestro TGCV(2), pp. 12–17, y contrastado con Work Packages PT0.1 y Technical Baseline §§1–5: ocho controles, cinco criterios de compilación, sincronización 34461caed→ff23f832e (0/8 antes, 0/0 después), comandos, versiones, siete extraneous, build 23,60 s, salida 0, dos páginas, Pagefind y árbol limpio. No se detectan criterios nuevos en la ficha PT0.1 respecto al procedimiento histórico; se conserva cierre 8/8. Contraste textual favorable, pendiente aceptación transversal y contraste visual pertinente. No se repiten comandos históricos. Próximo contraste individual PT0.2–4 y documentos asociados; PT0.5.5 suspendido.


#### Auditoría 02 — Contraste individual PT0.2

Reabierto PDF Plan maestro TGCV(2), pp. 17–22. Contrastados Work Packages PT0.2 y Source Inventory §§4–10: cuatro ramas y recuentos, cinco maestros, 5/6/2 componentes y estilos, fuentes científicas, cuatro capítulos bilingües, seis activos PoC, matriz v1.51 frente a v1.47, familias experimentales, cinco documentos confirmatorios, siete módulos Playground, Full Chain, VALUE, gobernanza, diez oportunidades de reutilización y diez controles históricos. Cierre estructural 10/10 preservado, sin aceptación científica o funcional. Source Inventory corregido: duplicación de árboles, discontinuidad de tabla de módulos, recuperación del pendiente histórico de ruta del caso de uso y condición legal de publicación, reconciliados con decisión integrada vigente. Commit 6ef8a0bc853367e74876a444c9bc9c021e0c7bfa verificado íntegramente. Contraste textual favorable del bloque PT0.2, no aceptación de toda la unidad Source Inventory (inventario local PT0.3 pendiente de contraste). No nuevas inspecciones de árboles ni ejecuciones. Siguiente PT0.3.


#### Auditoría 02 — Contraste individual PT0.3

Reabierto PDF Plan maestro TGCV(2), pp. 23–31. Contrastados Source Inventory §11, Authorized Source Map, Evidence Artifact Register y Local Sources Configuration Guide: A1–A8, tres modalidades de almacenamiento, cuatro SP, diez campos, seis pasos, ocho restricciones, nueve ubicaciones clasificadas, activos candidatos y estructuras observadas, cinco documentos de control y cuatro referencias Git históricas. Se conserva PT0.3 7/8 (87,5 %), verificación individual pendiente, error histórico del conector y lectura por commits. Corregidas expresiones temporales obsoletas del mapa (7510d20a03e55853b446a495485f6d618710ffb1) y aclarada procedencia del comando find portable corregido, no ejecutado en CD1 (97e150c0c595fd4a4108bad0690ada04fa324385). Ambos contenidos verificados por lectura de commit. Contraste textual favorable del bloque; aceptación transversal de unidades pendiente. No se verificaron nuevamente fuentes canónicas ni se concedieron permisos. Siguiente PT0.4.


#### Auditoría 02 — Contraste PT0.4 (parcial)

PDF pp. 31–35 recuperado en sesión anterior; inspeccionados Work Packages PT0.4, Initial Prompt, AGENTS activos y borradores completos en Codex Workflow. Estructura 11/16 y ficha de diez campos presentes. AGENTS raíz no localizado (404); web/AGENTS conserva instrucciones iniciales Astro. Corregida tabla de autonomía para exigir aprobación previa de cualquier dependencia nueva o actualización, coherente con PT0.5.4.3; commit beb2cb32b366b65864f73498a829adfe75639de8 verificado. Pendiente contraste literal completo de secciones y ampliaciones posteriores contra PDF, preservación de enlaces de documentación Astro existentes, reconciliación de Prompt y AGENTS, y activación autorizada CD1.4. No se declara aceptación ni se modifican AGENTS activos. Estado histórico PT0.4 90 %.


#### Auditoría 02 — PT0.4: borrador AGENTS raíz

Reabierto PDF pp. 31–32 y 37–38; recuperado íntegramente el bloque raíz de Codex Workflow. Contraste de las once secciones originales favorable: instrucciones originales conservadas, con sustitución de la condición de dependencias significativas por aprobación de cualquier nueva dependencia o actualización. Los cuatro párrafos de Editorial source independence de p. 38 se conservan literalmente. No se modifica el borrador. La procedencia de todas las ampliaciones posteriores de seguridad, Git y continuidad queda pendiente de contraste específico con sus decisiones fuente; no se declara aceptación integral. Siguiente: borrador web y preservación de instrucciones Astro existentes, reconciliación con Initial Prompt. AGENTS activos sin cambios.


#### Auditoría 02 — PT0.4: borrador web/AGENTS

Reabierto PDF pp. 33–34 y 38, recuperado bloque web completo de Codex Workflow y web/AGENTS.md activo. Contraste de las dieciséis secciones y seis subsecciones editoriales favorable respecto al contenido original, salvo instrucciones de dependencias, servidor y Value Explorer sustituidas por decisiones posteriores cuya procedencia completa se contrastará separadamente. Detectada omisión de la instrucción de consulta y seis enlaces Astro originales; restaurados literalmente dentro de sección 13 del borrador, commit 81ba8830f7c52dadbe05831e7a72922996fc30c1 verificado. No se activa AGENTS ni se ejecutan comandos. Pendiente contraste de ampliaciones posteriores y reconciliación Initial Prompt; PT0.4 no aceptado integralmente.


#### Auditoría 02 — PT0.4: reconciliación Initial Prompt

Reabierto PDF pp. 121–124 y contrastado Initial Prompt con sección 8.1–8.6 del borrador web y principio raíz ya contrastados. Eliminada duplicación normativa traducida del Prompt, preservando textos ingleses completos en Codex Workflow; integradas tareas específicas de diagnóstico editorial en apartado 2, contexto visual en apartado 3 y condiciones de inicialización en Restricciones. Conservados seis entregables adicionales SP2 y entregables generales. No ejecutar antes de activación de AGENTS. Commit Prompt acceeb55cdf3764f33fa03731dc4a1628436242c y Work Packages 2c59951556d1c29610f5a7abb16dbc5c50fe7e03 verificados por igualdad de contenido. Reorganización documental, no implementación. Pendiente contraste del prompt original y ampliaciones técnicas contra sus páginas fuente y aceptación transversal; PT0.4 histórico 90 %. Siguiente PT0.5.1 tras completar contraste del prompt original.


#### Auditoría 02 — PT0.4: contraste del Initial Prompt original

Reabierto PDF pp. 10–11 (redacción original) y 35–36 (contexto operativo y editorial); recuperado Initial Prompt vigente. Contraste favorable de rol, objetivo, cuatro SP, ocho restricciones, seis bloques diagnósticos, nueve entregables originales, rutas exactas y finalización sin modificaciones y espera de autorización. Conservados seis entregables adicionales SP2 contrastados previamente con p. 121. Las modificaciones SP2 y SP4 sustituyen formulaciones anteriores. No se modifica el Prompt en esta sesión. Pendiente verificar ampliaciones técnicas contra sus decisiones fuente, incluyendo perfiles, y aceptación transversal y activación de AGENTS. PT0.4 histórico 90 %, no cierre operativo. Siguiente PT0.5.1.


#### Auditoría 02 — Contraste individual PT0.5.1

Reabierto PDF pp. 40–41; contrastados Work Packages PT0.5.1 y Technical Baseline §§5, 7.1 y tabla de herramientas iniciales de 7.2. Conservados bloque de inspección completo (ruta personal sustituida por precondición de directorio de trabajo), ocho herramientas consultadas, versiones, prefijo NVM, rama y HEAD ff23f832e, estado limpio, cuatro scripts, once entradas de dependencias con siete extraneous, cuatro herramientas inicialmente ausentes y sus prioridades, restricciones y decisiones de no actualizar ni eliminar paquetes. Contraste textual favorable; no se repite inspección local ni se instalan herramientas. PT0.5.1 históricamente cerrado; aceptación transversal CD1 pendiente. Siguiente PT0.5.2.


#### Auditoría 02 — Contraste individual PT0.5.2

Reabierto PDF pp. 42–46 y contrastado con procedimiento de p. 41 recuperado en sesión anterior, Work Packages PT0.5.2 y Technical Baseline §7.2. Conservadas cuatro versiones, comandos de instalación y verificación, autenticaciones independientes, incidencias y alternativas, intentos descartados --skip-ssh-key, resolución GH_BROWSER, conservación SSH, resultado ADMIN/PUBLIC y árbol limpio, separación de autorizaciones. Reordenada resolución de autenticación antes de verificación final y eliminada formulación provisional sobre compatibilidad ya resuelta, sin eliminar comandos históricos; commit f550e7c04d41cfe4330327ef113e10328b8b8247 verificado. Causas exactas de incidencias de navegador no confirmadas. PT0.5.2 históricamente cerrado; contraste textual favorable tras corrección, aceptación transversal pendiente. No se repiten instalaciones ni autenticaciones. Siguiente PT0.5.3.


#### Auditoría 02 — PT0.5.3: principios, capacidades y diagnóstico inicial

Reabierto PDF pp. 46–49 y recuperada sección 7.3 completa de Technical Baseline. Contraste favorable de matriz objetivo de permisos, mínimo privilegio, separación de AGENTS y controles efectivos, evolución de cuatro modalidades conceptuales a dos perfiles técnicos y consolidación supervisada, opciones CLI, comandos de diagnóstico y error histórico codex sandbox linux --help con sintaxis corregida. Se distingue capacidad disponible de aislamiento efectivamente probado. No se modifica Technical Baseline ni se ejecutan pruebas. Pendiente contraste de pp. 50–73: diagnóstico efectivo, TOML, pruebas, migración y cierre, además de propagación a AGENTS y Prompt. PT0.5.3 históricamente cerrado, auditoría documental parcial. Siguiente pp. 50–55.


#### Auditoría 02 — PT0.5.3: diagnóstico efectivo, TOML y pruebas directas

Reabierto PDF pp. 50–55 y contrastados Technical Baseline §7.3 (diagnóstico, creación y reconocimiento, pruebas controladas) y Work Packages PT0.5.3. Conservados diagnóstico 20/1/0/0, 31411 namespaces, 9p/DrvFS, 180,6 GiB, ambos TOML completos con rutas parametrizadas, chmod 600, exclusión inicial de fuentes externas, incidencia de pegado EOF, rechazo doctor --profile y reconocimiento sandbox. Conservados siete controles iniciales, escritura externa audit, control positivo de existencia externa y tres pruebas de red (11/11 controles contabilizados históricamente, más control positivo de existencia). HTTP 200 fuera y fallo DNS dentro; no prueba exhaustiva de red. Sin reproducir cookies ni cabeceras innecesarias. Contraste favorable, sin modificaciones operativas. No se repiten pruebas ni se cambian permisos. Siguiente pp. 56–60: primera sesión real, bloqueo Git y preparación de migración.


#### Auditoría 02 — PT0.5.3: primera sesión real y clon provisional

Reabierto PDF pp. 56–60 y contrastados los apartados Primera sesión real de auditoría, Diagnóstico de estructura Git y Migración controlada a clon independiente de Technical Baseline §7.3 hasta paso 4. Conservados encargo exacto, configuración observada, 3077 tokens, advertencia Bubblewrap incorporado, pwd y cat exit 0, git status exit 128, touch informado exit 1 sin traza visible; no atribuir ejecución comprobada a touch. Conservados comandos diagnósticos, cinco registros worktree con commits y estados, tres alternativas, arquitectura de único remoto y dos entornos locales, siete pasos, limpieza inicial, verificación remota directa, SHA completo ff23f832ee93d154a5acc9fd925df7aeb6e23ed7, 137M, clon completo y comandos de equivalencia, inventario Astro y resultados. Contraste favorable; equivalencia del clon no equivale a validación de Codex. Rutas personales parametrizadas previamente. Sin cambios operativos ni repetición de pruebas. Siguiente pp. 61–64: preparación y sustitución controlada del worktree.


#### Auditoría 02 — PT0.5.3: sustitución controlada del worktree

Reabierto PDF pp. 61–64 y recuperado Technical Baseline §7.3 desde comprobación previa al traslado hasta final del paso 5. Contraste favorable de comandos, tres directorios ignorados regenerables, inventario, PID 44381 y detención, git worktree move, incidencia Permission denied y causa hipotética no demostrada, comprobaciones antes de reintentar, cinco registros de worktree, respaldo registrado, mv -T -n condicionado a ausencia de destino, SHA completo y .git propio, árbol limpio y directorios finales. Se conserva la distinción entre comandos propuestos y salida final aportada (no repite worktree list), porcentajes históricos 57,1 y 64,3 y cálculo posterior 5/7. No se repiten operaciones ni se modifica Technical Baseline. Siguiente pp. 65–67: restauración de dependencias, build, Home e incidencia background. Aceptación transversal pendiente.


#### Auditoría 02 — PT0.5.3: restauración y validación Astro

Reabierto PDF pp. 65–67 y contrastado Technical Baseline §7.3 paso 6 hasta propuesta de segundo intento background. Conservados npm ci, build, npm ls y estado Git; 371 instalados, 372 auditados, 198 financiación, cero vulnerabilidades notificadas por npm, tiempos de build, dos páginas y Pagefind, once dependencias con siete extraneous persistentes, cinco observaciones y routing, diagnóstico de timeout 30 s, status/logs sin servidor, puerto sin listener, hipótesis, arranque en primer plano y confirmación visual del usuario sin prueba diferenciada móvil/escritorio. Conservados porcentajes históricos 71,4/78,6/85,7. Contraste favorable; no se modifica Technical Baseline ni se repiten operaciones. Segundo timeout y ayuda CLI se contrastarán con p. 68, no se consideran verificados por pp. 65–67. Siguiente pp. 68–73: incidencia restante, sesiones finales, limpieza y cierre. Aceptación transversal pendiente.


#### Auditoría 02 — PT0.5.3: validación definitiva y cierre histórico

Reabierto PDF pp. 68–73 y contrastado Technical Baseline §7.3 desde segundo timeout hasta cierre. Conservados ayuda Astro (13 entradas), diferimiento PT0.5.4, encargos audit/dev completos, resultados y tiempos, 7342/14050 tokens, comprobación directa de touch denegado y ausencia de archivo, seis comandos dev exit 0 con escritura confirmada, advertencia exec no interactivo y distinción TUI, matriz final de nueve capacidades, comandos de limpieza, acta de cierre, SHA completo, upstream local 0/0, respaldo y fuentes selectivas pendientes, porcentajes históricos 71,4/85,7/100 y PT0.5 37,5. Contraste favorable; no se modifica Technical Baseline ni se repiten pruebas. Aislamiento limitado al alcance ensayado, sesión interactiva no acreditada. Siguiente contraste transversal de PT0.5.3 con Work Packages, Codex Workflow y Initial Prompt antes de PT0.5.4. Aceptación CD1 pendiente.


#### Auditoría 02 — PT0.5.3: coherencia transversal

Recuperados Work Packages PT0.5.3, Codex Workflow (reglas de seguridad) e Initial Prompt; contrastados con Technical Baseline §7.3 y resultados fuente pp. 68–73 recuperados en sesión anterior. Reabiertas pp. 86–89 y 119–120 para comprobar contexto posterior. Coherencia favorable de perfiles, políticas, TOML, restricciones, fuentes selectivas, clon independiente y consolidación supervisada. Workflow corregido para prohibir --add-dir para fuentes históricas de forma consistente con Prompt y WP y exigir verificación interactiva separada. La afirmación previa de arranque interactivo audit sin tarea no está acreditada por las páginas contrastadas; queda pendiente localizar su fuente, no se niega que ocurriera. Commit 55880f552bbe7cc70c5e02b6eda94ba7ce02b63c verificado. Contraste de 12 bloques realizado, con salvedad de procedencia indicada; no equivale a aceptación CD1 ni activación AGENTS. Siguiente PT0.5.4. No se repiten pruebas.


#### Auditoría 02 — PT0.5.4.1: arranque Astro en segundo plano

Reabierto PDF pp. 74–79 y contrastados Technical Baseline §7.4.1 y Work Packages PT0.5.4.1. Conservados comandos de diagnóstico rg, server.js líneas 150–166, lockfile.js, timeout 30 s y sondeo 200 ms, logs vacíos, hipótesis, prueba directa 18,322 s, lock JSON y PID 52384, timeout sin npm exec, alternativa nohup con precondiciones, PID 52917, 22,693 s, HTTP 200, status/logs/stop y puerto libre, exit 143 esperado, acta de diez entradas y siete comandos con cuatro scripts pendientes de implementación. Archivos pegados 5 y 6 no reproducidos íntegramente en PDF; no reconstruir código ausente. Causa raíz no demostrada. Corregida ruta personal absoluta del comando PowerShell mediante variable configurable, commit 09d603c091e39730a98c8a033ef349f0a6c9e9f5 verificado; no se elimina información operativa. Contraste favorable con limitación de fuente indicada. No se ejecutan comandos ni se implementan scripts. Siguiente PT0.5.4.2, pp. 79–82. Aceptación CD1 pendiente.


#### Auditoría 02 — PT0.5.4.2: dependencias extraneous

Reabierto PDF pp. 79–83 y contrastados Technical Baseline §7.4.2 y Work Packages PT0.5.4.2. Conservados bucle npm explain, siete versiones y funciones, relaciones y rangos exactos, distinción peerDependencies, bloque Node de inspección de ocho registros del lockfile, 25 optionalDependencies de sharp (15 versión 0.35.6 y 10 versión 1.3.5), ausencia de relación directa sharp → @img/sharp-wasm32 en salida, optional:true, plataforma linux x64, acta 7/7 registros/versiones/opcionales, npm ci/build/Home PASS y cero vulnerabilidades notificadas en auditoría anterior. Conservación de paquetes y lockfile, no prune ni eliminación manual, causa exacta extraneous no demostrada. Contraste favorable sin modificar documentos técnicos ni repetir comandos. Siguiente PT0.5.4.3, pp. 83–84, verificar aprobación y propagación a Workflow. Aceptación CD1 pendiente.


#### Auditoría 02 — PT0.5.4.3: política de dependencias

Reabierto PDF pp. 83–84, incluida aprobación explícita del usuario en p. 84. Contrastados Technical Baseline §7.4.3, Work Packages PT0.5.4.3 y Codex Workflow (matriz de autonomía, borrador AGENTS raíz y §12 del borrador web). Conservadas 12/12 reglas, cuatro capacidades autónomas dentro del alcance autorizado y seis categorías de acciones sujetas a autorización, separación de permiso de red, conservación de siete opcionales y lockfile. Política aprobada y actividad históricamente cerrada al 100 %, no confundir borradores con AGENTS activados. Contraste favorable sin modificaciones técnicas ni nuevas decisiones. Siguiente PT0.5.4.4: catálogo de comandos, pp. 84–86, comprobar estados y alcance. Aceptación CD1 pendiente.


#### Auditoría 02 — PT0.5.4.4: catálogo aprobado y resolución de salvedad PT0.5.3

Reabierto PDF pp. 84–86 y contrastados Technical Baseline §7.4.4 y Work Packages PT0.5.4.4. Conservados 35/35 comandos (10 generales, 7 calidad, 6 específicos, 3 Codex, 9 Git), funciones, estados, aprobación explícita p. 85, nombres provisionales, equivalencia funcional Full Chain y concepción integrada posterior, supervisión Git, distinción ejecución inmediata/referencia y cierre histórico 80 %. Localizada en p. 85 evidencia del arranque interactivo audit comunicado por usuario, sin ejecución de tarea acreditada; resuelta salvedad de procedencia PT0.5.3. Workflow actualizado para distinguir apertura observada de validación interactiva pendiente, commit 6f5a92cb7e2adbb462402dcc47cabf8e56f4c762 verificado. No se repiten pruebas ni se implementan scripts. Siguiente PT0.5.4.5, pp. 85–89. Aceptación CD1 pendiente.


#### Auditoría 02 — PT0.5.4.5: validación y cierre histórico

Reabierto PDF pp. 85–89 y contrastados Technical Baseline §7.4.5 y Work Packages PT0.5.4.5. Conservados bloque de comandos, once criterios PASS, SHA ff23f832ee93d154a5acc9fd925df7aeb6e23ed7, rama, upstream local 0/0, limpieza previa al build, versiones, servidor detenido, tiempos detallados build 9,83 s, dos rutas, Pagefind 238 ms y advertencias docs/i18n/site. No consta consulta nueva al remoto ni estado Git posterior al build. Cierre histórico PT0.5.4 100 %, PT0.5 4/8 = 50 %. Contrastada transición p.87: siete herramientas propuestas, cinco PT0.5.5 y dos PT0.5.6, no aprobadas; principios de calidad y suspensión por CD1. Pp.88–89: aprobación CD1, rama específica, persistencia incremental y reapertura por insuficiencia del primer commit; procedimiento actual de WP conserva estos elementos. Contraste favorable de las cinco actividades PT0.5.4; no se repiten pruebas ni se desarrollan paquetes futuros. Siguiente: reconciliar contenido único de pp.90–109 y apéndice retirado con documentos actuales, y completar contraste del catálogo F3–F5 antes de aceptación transversal. Aceptación CD1 pendiente.


### Rectificación de alcance vigente — cierre CD1 sin reanudación automática

El usuario aclara que CD1 surgió para resolver la acumulación de decisiones en memoria antes de PT0.7. GitHub es fuente de verdad y cada avance se persiste y verifica en la misma conversación. La misión actual es exclusivamente auditar y recuperar en limpio todos los documentos hasta el punto de suspensión, desde el PDF completo de 124 páginas. El cierre CD1 no autoriza iniciar PT0.5.5 ni otro paquete; cualquier continuación requiere decisión posterior del usuario. Esta precisión prevalece sobre referencias anteriores a retomar PT0.5.5. Corregidos Work Packages (ec411b4050359c6df65cd7ae9acce88cb872be03), Master Plan (f007f7be38a8ddd06de0cc5004142a76ee370250) y Codex Workflow (be09188ba8bce0bb79a4b5d6e84a586cc7aa079c), verificados por lectura exacta. Mantener auditoría de doce documentos, dos AGENTS y maestros afectados, sin anticipar desarrollo. No se modifica código ni se activa AGENTS en esta rectificación.


#### Auditoría 02 — Reconciliación retrospectiva pp. 90–93

Reabierto PDF completo pp. 90–93. Contrastados apartados pertinentes de Master Plan, Work Packages y Decision Register: tres niveles documentales, registro de decisiones y justificación, procedimiento de siete etapas, seis criterios de aceptación, continuidad independiente, arquitectura Astro única, independencia editorial, partes del libro, guías y legal, equivalencia Full Chain, activos locales, seguridad, Git y publicación, TGCVLab pendiente. Conservados 41 identificadores originales y cinco SP2-IE; ficha original de nueve campos reconciliada con ficha operativa de diez campos y procedimiento/estado, sin desarrollar paquetes futuros. Value Explorer independiente es referencia histórica sustituida por decisión integrada posterior. Contraste focal favorable; no constituye revisión completa de catálogos F3–F5 ni de textos AGENTS en este bloque. No se modifican documentos técnicos. Siguiente pp. 94–97 y reconciliación de requisitos únicos del apartado retirado; mantener alcance exclusivo de auditoría, sin reanudación automática del desarrollo. Aceptación CD1 pendiente.


#### Auditoría 02 — Reconciliación retrospectiva pp. 94–97

Reabierto PDF pp. 94–97. Contrastados apartados pertinentes de Decision Register, Technical Baseline, Codex Workflow, Acceptance Criteria y Authorized Source Map. Conservada arquitectura editorial unidireccional, rama editorial y web, relación de nueve documentos afectados (actualización efectiva de maestros y AGENTS pendiente de contraste transversal), diagnóstico Astro y alternativa nohup, incertidumbre causal, siete opcionales, política y catálogo ya contrastados individualmente, acta y advertencias. Los siete marcadores npm run {cmd} de p.95 son una representación incompleta del catálogo original pp.84–85; prevalecen los nombres concretos recuperados, sin introducir scripts. Conservados dos perfiles, consolidación supervisada, plantillas parametrizadas y justificación del clon independiente con respaldo; resultados limitados al alcance ensayado. Contraste textual focal favorable, no aceptación de unidades ni comprobación visual independiente de diagramas. No se modifican documentos técnicos, código o AGENTS. Siguiente pp.98–101. Mantener alcance exclusivo de auditoría.


#### Auditoría 02 — Reconciliación retrospectiva pp. 98–101

Reabierto PDF pp.98–101; contrastados Authorized Source Map, Evidence Artifact Register, Local Sources Configuration Guide, Source Inventory §11 y Acceptance Criteria. Conservados A1–A8 por dominio, modelo híbrido, igualdad probatoria condicionada, nueve ubicaciones, activos candidatos, diez campos del registro, restricciones y doce dimensiones F5. Corregidas dos inconsistencias de estado en Acceptance Criteria: política de dependencias en borrador AGENTS (no activo) y catálogo aprobado con scripts pendientes, commit d0b4df4095574fb7a2fa827b04f1237acffe8a88 verificado. Pp.99–101 ratifican doce documentos, quince unidades, prueba de continuidad y CD1-PERSIST-001, ya incorporados en Master Plan, Work Packages, Workflow y Decision Register. Registro provisional y commits históricos B01 no son base de redacción. No se verifican artefactos materiales ni se desarrollan paquetes. Contraste focal, no aceptación de unidades. Siguiente pp.102–105 y reconciliación del contenido único retirado.


#### Auditoría 02 — Reconciliación retrospectiva pp. 102–105

Reabierto PDF pp.102–105. Contraste focal de Work Packages, Initial Prompt, Codex Workflow, Technical Baseline y Source Inventory: recuento histórico 40 F0–F4 corregido a 41 con PT5.1, más cinco SP2-IE; auditorías anticipables sin integración, dependencia guía/SP4 y alternativas precalculadas Playground; cinco colores e IBM Plex Sans, Prompt y borradores ya contrastados en bloques anteriores; PT0.1 commits, fast-forward, build 23,60 s, exit 0 y 8/8; cuatro árboles 3382/3470/3815/3359 y discrepancia matriz v1.47/v1.51. No se reutilizan documentos descartados ni se interpretan los porcentajes históricos sobre 91 páginas como aceptación actual. Contraste focal favorable sin cambios técnicos. Pendiente contraste completo de catálogos F3–F5, diez hitos originales de preparación, reconciliación de contenido único del apartado retirado y verificación visual independiente. Siguiente pp.106–109. No se desarrollan paquetes ni se reanuda automáticamente el desarrollo.


#### Auditoría 02 — Reconciliación retrospectiva pp. 106–109

Reabierto PDF pp.106–109 y contrastados Source Inventory, Work Packages (secuencia SP4), Evidence Artifact Register y Authorized Source Map. Conservados inventario por SP, discrepancia matriz y puntero main, prohibición de reabrir C10-S, principios de migración/equivalencia, arquitectura integrada posterior, modelo híbrido, A1–A8, diez campos, seis etapas y ocho restricciones. Corregida ambigüedad de Source Inventory §8.2: ruta exacta del caso de uso original pendiente, identidad con caso clínico no confirmada, exclusión clínica posterior y sustitución del desarrollo independiente; commit 2549bca4a5389ab03cc4e5a644c0e5fe8a7f94bb verificado. PT0.2 histórico 10/10; pendientes de verificación individual y legal antes de publicación. Bloque pp.90–109 contrastado focalmente; no equivale a aceptación de unidades. Pendiente cotejo íntegro del contenido único del apartado retirado, catálogos F3–F5, diez hitos y revisión visual/transversal. Sin nuevas decisiones técnicas ni desarrollo. Siguiente: cotejo del apartado retirado con documentos vigentes y PDF original.


#### Auditoría 02 — Integridad del apartado retirado de Work Packages

Recuperado para contraste, no como base de redacción, el apartado «Auditoría de integridad CD1 — reglas operativas de páginas 90–109» del commit f55c0f9deb84dc46b9f5bb8153eac05ad9cb1470. Comparado íntegramente con Work Packages y Master Plan vigentes y con los contrastes de fuente primaria pp.90–109 registrados anteriormente. Tres niveles, ficha operativa, persistencia incremental, inventario de quince unidades, criterios de cierre y continuidad permanecen en apartados operativos. Autoridad, perfiles, catálogo, SP4, dependencias, licencias y comandos se conservan según contrastes focales anteriores; no se repiten aquí sus auditorías individuales. No restaurar la normalización anticipada de fichas ni el desarrollo de procedimientos futuros, ni reanudación automática. No se detectan pérdidas sustantivas en el apartado retirado dentro del alcance contrastado. Aceptación formal de unidades: 0/15; no confundir con cobertura textual ni verificación de commits. Pendiente contraste íntegro F3–F5, diez hitos contra fuente original, verificación visual y transversal y prueba de continuidad. Sin cambios técnicos ni nuevas decisiones.


#### Auditoría 02 — Contraste íntegro del catálogo F3–F5

Reabierto PDF pp.8–9 y 110–111. Contrastados directamente Work Packages F3–F5, Development Master Plan §§5–6 y Acceptance Criteria §§1–3 y 6. F3: siete identificadores y nueve campos completos, interpretación bajo dirección, distinciones científicas e identificadores internos. F4: once identificadores conservados, PT4.5–7 reconciliados conforme a DEC-SP4-INTEGRATED-001, alternativas Playground, auditoría de código/estado/dependencias/licencias/entradas/salidas/reutilización, equivalencia antes de evolución, ocho especificaciones de arquitectura integrada, estado compartido, diseño conjunto, continuidad Home–Playground–Experimenta–Starlight y nomenclatura TGCVLab pendiente. Correspondencia fases y reparto de cálculos diferidos. F5: PT5.1 y doce dimensiones completas en Acceptance Criteria, revisión privada y autorización separada de publicación. Contraste textual favorable de 19/19 identificadores; no implica fichas desarrolladas ni aceptación de unidades. No se modifican documentos técnicos ni código. Se completa el contraste de catálogo pendiente de Auditoría 02. Siguiente: diez hitos originales de preparación y verificación transversal/visual; aceptación y prueba de continuidad pendientes.


#### Auditoría 02 — Diez hitos originales de preparación

Reabierto PDF pp.10–12 y contrastados Master Plan §§10–12 y Development Progress. Los diez hitos de p.11 coinciden íntegramente y en orden con §11; 10/10 recuperados, no ejecutados. Conservados registro único, continuidad, independencia del complemento Codex, consolidación y consulta directa GitHub sin Tiny Fish. Base histórica ec78d8089 y referencia auditada ff23f832e diferenciadas; ubicación local parametrizada. Estados históricos PT0.1–2 cerrados, PT0.3 87,5 %, PT0.4 90 %, PT0.5 50 %, PT0.6–7 pendientes; no equivalen a esfuerzo ni aceptación CD1. CD1-PERSIST-001 prevalece sobre aplazamiento de persistencia. Sin omisiones en secuencia original ni cambios técnicos. Pendientes revisión visual independiente, auditoría transversal y prueba de continuidad. No autorizar desarrollo por cierre de auditoría.


#### Auditoría 02 — Inspección visual del PDF, pp. 1–12

PDF original de 124 páginas abierto y renderizadas pp.1–12; inspección visual de dos mosaicos de seis páginas. Identificados diagramas de arquitectura, roles, ramas, estructura documental, fases, circuito científico, Playground, demostrador inicial, paleta y seguimiento. Contrastados directamente los apartados de Master Plan y Workflow relativos a ramas, ciclo y Playground, complementando contrastes textuales anteriores. P.8 muestra esquema conceptual con seis opciones periféricas, dos accesibles antes y cinco después; no es resultado experimental ni requisito cuantitativo. Preservar comparación antes/después e intervención visible. P.9 representa arquitectura inicial superada por decisión integrada. Inspección visual panorámica, no lectura de cada etiqueta pequeña a resolución completa; quedan pendientes pp.13–124 y contraste ampliado de elementos gráficos que lo requieran. Sin cambios técnicos ni aceptación formal de unidades.


#### Auditoría 02 — Inspección visual del PDF, pp.13–30

Renderizadas e inspeccionadas pp.13–30 en tres mosaicos de seis páginas. Identificados controles PT0.1, inventario transversal y discrepancia de matrices, secuencia SP4 histórica, controles PT0.2, arquitectura de fuentes y circuito de evidencias, ubicaciones locales, modelo de trabajo p.29 y niveles AGENTS p.30. Contrastados directamente Master Plan y Local Sources Configuration Guide respecto a autoridad, separación de entornos, acceso selectivo y consolidación; los demás elementos se apoyan en contrastes textuales individuales previos. No se detectan pérdidas gráficas sustantivas en inspección panorámica; etiquetas pequeñas no verificadas individualmente a resolución completa. Estados históricos 8/8, 10/10 y 7/8 no son aceptación CD1. Cobertura visual acumulada 30/124; siguiente pp.31–48. Sin cambios técnicos ni aceptación formal.


#### Auditoría 02 — Inspección visual del PDF, pp.31–48

Renderizadas e inspeccionadas panorámicamente pp.31–48 en tres mosaicos de seis páginas. Identificados borradores AGENTS, ficha operativa, responsabilidades, arquitectura editorial, entorno de trabajo, instalación, autenticación y controles de permisos. Los contrastes textuales individuales previos sustentan la recuperación de estos contenidos; no se repite aquí la auditoría de documentos vigentes. Las pequeñas capturas de autenticación pp.43–46 no son legibles a escala de mosaico: pendiente ampliación selectiva para comprobar información técnica relevante, sin reproducir códigos temporales ni credenciales. No se detectan pérdidas gráficas sustantivas en elementos legibles. Cobertura panorámica 48/124; siguiente pp.49–66. Sin cambios técnicos ni aceptación formal.


#### Auditoría 02 — Inspección visual del PDF, pp.49–66

Renderizadas e inspeccionadas pp.49–66 en tres mosaicos de seis páginas. Identificados diagnóstico, perfiles, controles 7/7 y 11/11, primera sesión Codex, diagramas pp.57–58 del bloqueo de metadatos Git y arquitectura de dos clones independientes con único remoto, migración y restauración técnica. Contrastados directamente Technical Baseline y Master Plan: bloqueo de metadatos externos, alternativas, clon independiente, respaldo, resultados de pruebas y build 14,98 s conservados. No confundir pruebas de permisos con garantía exhaustiva de aislamiento. Inspección panorámica favorable; etiquetas pequeñas y logs no leídos individualmente a escala completa, complementados por contrastes textuales anteriores. Cobertura acumulada 66/124; siguiente pp.67–84. Sin cambios técnicos ni aceptación formal.


#### Auditoría 02 — Inspección visual del PDF, pp.67–84

Renderizadas e inspeccionadas panorámicamente pp.67–84 en tres mosaicos de seis páginas. Identificados matrices de perfiles, acta PT0.5.3, flujo de arranque y timeout Astro pp.74–75, diagnóstico y alternativa operativa, grafo de siete dependencias p.81, política y catálogo. Contrastado directamente Technical Baseline §7.4.2–4: relaciones exactas de npm explain y lockfile conservadas, prevalecen sobre esquemas simplificados; no inferir dependencia core→wasm-util, pues wasm-runtime requiere wasm-util. Causa exacta de extraneous no demostrada. Los demás resultados se apoyan en contrastes textuales anteriores. Captura pequeña p.76 y etiquetas/logs no leídos individualmente a resolución completa; ampliar selectivamente si necesario. Cobertura panorámica 84/124; siguiente pp.85–102. Sin cambios técnicos ni aceptación formal.


#### Auditoría 02 — Inspección visual del PDF, pp.85–102

Renderizadas e inspeccionadas panorámicamente pp.85–102 en tres mosaicos de seis páginas. Identificados cierre PT0.5.4, propuesta de calidad, establecimiento CD1, indicadores históricos, catálogo, integración editorial, aislamiento (diagrama p.97), autoridad de fuentes, inventario de quince unidades, criterios de cierre y persistencia incremental. Contrastados directamente Work Packages y Master Plan: fuente actual 124 páginas frente a exportación histórica 91, recuperación íntegra en limpio, CD1-PERSIST-001, quince unidades y prueba de continuidad sin PDF ni memoria, sin reanudación automática. Los demás contenidos se apoyan en contrastes textuales anteriores. No se detectan pérdidas sustantivas en elementos legibles; etiquetas pequeñas no verificadas individualmente. Cobertura panorámica 102/124; siguiente pp.103–124. Sin cambios técnicos ni aceptación formal.


#### Auditoría 02 — Inspección visual del PDF, pp.103–124

Renderizadas e inspeccionadas pp.103–124 en cuatro mosaicos. Diagramas pp.108, 110 y 116: arquitectura GitHub/local/Actions y registro de trazabilidad, demostrador único Full Chain/VALUE con estado compartido, independencia editorial y sincronización reproducible. Contrastados directamente Master Plan, Work Packages y Workflow; contenidos principales conservados. Pp.123–124 reiteran reconstrucción íntegra en limpio, no resúmenes. Cobertura panorámica acumulada 124/124; no equivale a aceptación. Pendiente ampliación selectiva de capturas pp.43–46 y 76 y comprobación de etiquetas pequeñas relevantes no recuperadas textualmente, antes de cerrar revisión visual. Pendientes auditoría transversal, AGENTS, maestros y prueba de continuidad. Sin cambios técnicos ni nuevas decisiones.


#### Auditoría 02 — Resolución de salvedades visuales

Reabierto PDF original de 124 páginas. Inspeccionadas imágenes incrustadas pp.43–45 y 76 y página 8 a escala ampliada; p.46 no contiene imágenes raster incrustadas. Capturas de autenticación confirman incidencias de navegador, habilitación de device-auth y errores de apertura; Technical Baseline conserva procedimiento y solución GH_BROWSER, sin reproducir códigos temporales. Algunas capturas originales están recortadas y no permiten recuperar texto fuera de sus límites. P.76: captura parcial de terminal, complementada por texto de la página y acta de PID 52384, puerto 4321, uptime 176s y lockfile conservados en Technical Baseline. P.8: seis opciones periféricas, dos accesibles antes y cinco después, expresamente esquema conceptual, no resultados experimentales ni requisito cuantitativo; Master Plan conserva comparación e intervención y prohibición de presentar esquema como resultado real. Salvedades de escala resueltas para información relevante recuperable; limitación de recorte original registrada. Cierre del contraste visual, no aceptación de unidades. Siguiente auditoría transversal de documentos, AGENTS y maestros. Sin cambios técnicos ni nuevas decisiones.


#### Auditoría transversal — Master Plan y Work Packages (primer contraste)

Recuperadas versiones vigentes de ambos documentos. Contrastados estructura, catálogo 41+5, ocho actividades PT0.5, cinco subactividades PT0.5.4, seis pasos CD1, siete herramientas propuestas y reglas de suspensión. Detectada ambigüedad temporal en «hasta completar CD1» y «Suspendido por CD1» pese a prohibición expresa de reanudación automática. Corregida directamente en ambos documentos; Work Packages precisa suspensión anterior a ejecución PT0.5.5. Commits 0fd5d869a90646b83e678be70c91d1f1164765d0 y 6876bc6872e033050d0c85ff461088c1fadbbc79, contenido remoto exacto verificado. No nuevas decisiones ni ejecución. Contraste parcial, no aceptación de unidades; siguiente contraste de dependencias, alcance y criterios entre Master Plan, Work Packages y Acceptance Criteria.


#### Auditoría transversal — Planificación, paquetes y aceptación

Recuperados Master Plan, Work Packages y Acceptance Criteria vigentes. Contraste de hoja de ruta F0–F5, entregables, dependencias (incluida PT2.7/SP4), límites de auditorías adelantadas, autorización de publicación, criterios SP1–SP4 y secuencia técnica SP4 provisional frente a identificadores PT4. Comparación automática de las doce filas de dimensiones Master Plan §8.1 y Acceptance Criteria §2: 12/12 coincidencia literal. Confirmadas correcciones anteriores de Acceptance Criteria sobre borrador AGENTS y catálogo aprobado/scripts pendientes. No se detectan contradicciones materiales en el alcance contrastado; no añadir fichas ni umbrales pendientes. No se declara aceptación individual todavía; falta contraste transversal de fuentes, seguridad, instrucciones y maestros. Siguiente: Source Inventory, Authorized Source Map y Evidence Artifact Register.


#### Auditoría transversal — Inventario, autoridad y artefactos

Leídos íntegramente Source Inventory, Authorized Source Map y Evidence Artifact Register. Contrastados cuatro commits históricos, cinco maestros, discrepancia matriz v1.47/v1.51, autoridad A1–A8 por dominio, arquitectura híbrida, nueve ubicaciones locales (filas idénticas), ocho restricciones permanentes (idénticas), diez campos del registro y seis pasos del circuito de evidencias. Registro sin entradas verificadas individualmente, coherente con alcance histórico F0 y verificación material SP3. Corregida frase temporal de Source Inventory §10 para reconocer PT0.3 parcial 7/8, commit 28db5ace8412ea4c4a878e5bd6832fc789532c71 verificado exacto. No se verificaron nuevamente activos materiales ni cabeceras científicas; no anticipar PT0.3 pendiente ni SP3. Contraste favorable en ámbito examinado, sin aceptación formal. Siguiente: Local Sources Configuration Guide, Technical Baseline y Codex Workflow, acceso y aislamiento.

#### Auditoría transversal — Acceso y aislamiento

Recuperados Local Sources Configuration Guide, Technical Baseline y Codex Workflow; contrastados los apartados de acceso, perfiles y aislamiento, incluidos los TOML completos. Coherencia de perfiles audit (never, lectura) y dev (on-request, escritura TGCV-web), red de comandos y web_search deshabilitados, lectura mínima y NVM, denegación SSH y configuración gh, permisos 600 fuera de Git y consolidación supervisada. Las nueve ubicaciones inventariadas no constituyen permisos efectivos: fuentes externas pendientes de autorización selectiva y nuevas pruebas. Conservados límites de 11/11 controles históricos, fallo DNS no exhaustivo, sesiones exec y salvedades de validación interactiva, clon independiente y respaldo. No se han ejecutado pruebas ni modificado permisos durante este contraste. Sin contradicciones materiales detectadas en los apartados examinados; no aceptación formal de unidades. Siguiente: contraste de instrucciones AGENTS, Initial Prompt y reglas operativas, antes de maestros y prueba de continuidad.

#### Auditoría transversal — Instrucciones Codex y AGENTS

Consultados remotamente Initial Prompt, Codex Workflow y web/AGENTS.md existente; consulta de AGENTS.md raíz devuelve 404 en rama CD1. Contrastados borradores raíz (11 secciones) y web (16), tres niveles, autonomía y autorizaciones, seis bloques diagnósticos y entregables SP2, independencia editorial 8.1–8.6, perfiles, fuentes, ciencia, Git, dependencia y publicación. El AGENTS web activo conserva instrucción astro dev --background incompatible con timeout histórico; borrador incorpora alternativa nohup y conserva los seis enlaces oficiales Astro. No activar ni sustituir todavía: Work Packages exige aceptación previa y CD1.4 para incorporación. El Initial Prompt está condicionado a activación y validación del perfil; no ejecutarlo. No se detectan contradicciones materiales adicionales en el alcance examinado. Pendiente reconciliar maestros, aceptación de borradores y activación autorizada, incluida resolución de discrepancia del AGENTS activo. Sin cambios técnicos ni aceptación formal. Siguiente: auditoría transversal de maestros afectados y propagación editorial pendiente, sin anticipar implementación.

#### Auditoría transversal — Maestros web y editorial

Consultados cinco maestros remotos: Master Brief 5.24, IA 8.4, Blueprint 9.3, Home Experience 3.58 y Home Copy 2.15; contraste dirigido de autoridad vigente, últimas decisiones y reconciliación científica. Hallazgos: Master Brief 27.46 y Home Experience 27.40 aprueban #59636B como texto secundario, mientras Initial Prompt y borrador web AGENTS conservan #667078; corregir referencias operativas. Home Copy conserva identidad Hero y CTA único frente a IA 29.8/29.13 (dos CTA e identidad única en cabecera), y nota 4 requiere aclarar autorización de publicación conforme a gobernanza posterior. Nota 8 conserva Value Explorer como nombre; reconciliar con decisión de experiencia integrada, no aplicación independiente. Cuatro maestros incluyen reconciliación científica acotada; preservar copy y cronología. Learning Master Architecture 2.0 leído en strategy/transformational-value-learning, 05_ASSETS/TRANSFORMATIONAL_VALUE/TRANSFORMATIONAL_VALUE_LEARNING_MASTER_ARCH_v0.1.md: SR-10 y principios finales preservan independencia canónica, pero falta comprobar e incorporar explícitamente contrato continuo DEC-SP2-EDITORIAL-001 y selección Astro/Starlight frente a opciones históricas. No se modifican maestros ni rama editorial en este paso; contraste dirigido, no lectura exhaustiva de todos los maestros ni aceptación formal. Siguiente: reconciliar hallazgos operativos y preparar cambios mínimos de maestros y aceptación previa a CD1.4.

#### Verificación específica D02 — Home Copy frente a implementación

Leídos Home Copy v2.15, decisiones posteriores de Home Experience y código remoto index.astro, home/Hero.astro, WhyTGCV, Concepts, OpportunityAreas y DiscoverTGCV. Coinciden literalmente los tres párrafos de Why, cuatro descripciones de conceptos, cinco ámbitos y cinco invitaciones; categorías, nota de no exclusividad y etiquetas de enlaces complementadas por Experience. Hero conserva pregunta y titular, usa descripción distinta de Copy y dos CTA aprobados; identidad trasladada a cabecera por decisión explícitamente sin modificación de copy. Se reclasifica D02: no defecto de Home ni necesidad de reabrir diseño; únicamente aclarar precedencia de especificaciones y sincronizar etiquetas/texto de apoyo si se confirma su autoridad editorial, sin alterar código ni traducir por inferencia. Verificación estática parcial, no nueva prueba de navegador ni validación EN. Mantener Home aprobada. Pendiente resto de reconciliación CD1.

#### Reconciliación D01 — Token secundario

Confirmado Master Brief 27.46 y tokens.css remoto: #59636B sustituye #667078. Corregida exactamente una aparición en Initial Prompt (28bedfc9e529ea479680eaaf3400db12b5bb6ad9) y una en Codex Workflow, borrador web AGENTS (ef56ed5048e426b07439f8ebf89c4c7151dbe3fb). Relectura remota íntegra de ambos archivos idéntica a la sustitución prevista. Sin cambios Astro ni activación AGENTS; preservar cronología histórica de maestros y aclarar valor vigente en CD1.4 si procede. D01 operativa resuelta; siguiente D03/D04, contrastar notas de Home Copy y gobernanza, sin reabrir Home ni publicación.

#### Reconciliación D03/D04 — Notas editoriales y gobernanza

Releídos Home Copy v2.15 notas 4 y 8 y estado de revisión, Development Decision Register y Work Packages. D03: nota 4 excluye autorización separada por naturaleza sintética, no la autorización general de publicación; el propio Copy declara ambas versiones no aprobadas para publicación. Sin contradicción material; aclaración de precedencia opcional en CD1.4, sin modificar decisión original. D04: nota 8 preserva nombres propios, no prescribe aplicaciones independientes; DEC-SP4-INTEGRATED-001 y Work Packages establecen demostrador único, Full Chain motor y VALUE recorrido e interacciones, Value Explorer sin código ni aplicación independiente. No eliminar denominaciones históricas ni modificar Home Copy por este motivo. D03/D04 verificados y reclasificados sin cambio necesario en Copy; no autorizar publicación, desarrollo ni diseño funcional. Siguiente D05: contrastar Learning Master Architecture y contrato editorial, preparar reconciliación CD1.4 sin modificar todavía rama editorial.

#### Reconciliación D05 — Learning Master Architecture

Releído Learning Master Architecture v2.0 (rama strategy/transformational-value-learning, blob 35d73686f1b96a98b2f6e20005100708a43c56fc), §9.2–9.3, §10, SR-10 §33 y PoC, frente a DEC-SP2-EDITORIAL-001 y Work Packages. SR-10 ya protege autoridad editorial y recursos complementarios; §9.3 conserva selección histórica de framework abierta. Preparar en CD1.4 una adición normativa en inglés que preserve SR-10 y cronología: un único proyecto Astro con Starlight para Learning, sin segunda web de producción; fuente canónica por capítulo en rama editorial; responsabilidades separadas (edición, traducción, revisión y aprobación en origen; integración, navegación, búsqueda, accesibilidad y presentación en web); sincronización unidireccional reproducible y versionada de capítulos y recursos aprobados con referencia Git, adaptación exclusivamente técnica, validación de fidelidad, informe y aceptación antes de consolidar; no fusionar ramas completas ni equiparar integración con publicación. Incorporar capacidad permanente SP2-IE.5 y sus siete pasos; conservar elección del mecanismo concreto pendiente de auditoría de PoC, no autorizar implementación. Decision Register conserva referencia histórica PT0.7; Work Packages asigna propagación a CD1.4. No modificar rama editorial antes de aceptación y CD1.4. D05 contrastada, propagación pendiente; cinco hallazgos examinados, no equivalen a aceptación formal ni cierre CD1. Siguiente: preparar aceptación documental y prueba de continuidad conforme a Work Packages.

### DEC-SP1-BILINGUAL-001 — Precisión aprobada de PT1.1

Dirección aprueba 2026-12-06 completar Home ES/EN antes de Explora y cada página posterior en ambos idiomas antes de avanzar. Home ES probada históricamente en local; Home EN no acreditada como implementada ni probada. Desglose PT1.1.1 infraestructura compartida bilingüe, PT1.1.2 Home EN, PT1.1.3 validación integral sin regresiones. Actualizados y releídos íntegramente Master Plan d2be890e6c724fd28917d7f7655d2c3328673248, Work Packages b5462a0bdfdd45852c5d9ecba87e82099d006f09, Acceptance Criteria f4b4ad17b685481ddd24f7155ad14e031660454f y Decision Register e14b7ca1c5ddaa6e956810dbd8e684c58634b845. Incorporar coherencia de esta decisión a instrucciones y maestros afectados en aceptación/CD1.4. No iniciar PT1.1, modificar Astro, publicar ni reabrir diseño Home. Siguiente: aceptación documental formal y prueba de continuidad.

### Preparación de aceptación — reconciliación bilingüe y secuencia

Releídos Work Packages, Acceptance Criteria y Master Plan; quince unidades y seis criterios, prueba definitiva en conversación nueva sin memoria ni PDF, no simulable en esta sesión. Propagada DEC-SP1-BILINGUAL-001 a regla permanente inglesa §6 del borrador web AGENTS en Codex Workflow (f5535e32fcea156ce09272d89acf3a1f94b4b6f4) y diagnóstico español §3 de Initial Prompt (e6f7a414809f0459ee401aefa0707f59f0dd491c); relecturas íntegras exactas. No activar AGENTS. Aceptación formal sigue 0/15: comenzar evaluación individual de los doce documentos, luego aceptación de borradores previa a CD1.4, reconciliar maestros y verificar instrucciones efectivas en CD1.5; prueba definitiva independiente antes de cierre. No confundir aceptación previa de borradores con aceptación final de archivos activos. Pendiente propagación a maestros afectados en CD1.4. No desarrollo, pruebas técnicas ni publicación.

#### Aceptación documental — Unidad 1/15 Development Master Plan

Lectura remota íntegra de las doce secciones y ampliaciones PT0.5/CD1, blob inicial 43919d88ba4036b283b09291b16a61c1ac8ac763, apoyada en contrastes previos de PDF y auditorías transversales registrados. Cobertura de cuatro SP, seis fases, integración editorial, ciencia, demostrador integrado, perfiles, ramas, dependencias, diez hitos, arquitectura documental y suspensión favorable. Corregida §10 para excluir explícitamente PT1.1.1–3 del total de 46 identificadores principales; commit d2f1bf82135a49bd2c4ff1e8478fcd99c5ba232e, blob b7ffd75bac14c2104f2124083e985490656fea87, relectura exacta. Dictamen individual favorable en completitud, integridad, coherencia, trazabilidad y operatividad documental dentro del alcance; continuidad independiente pendiente, al igual que verificación transversal final CD1.5. Unidad 1 aceptada en revisión individual previa, no aceptación definitiva CD1 (0/15 definitivas hasta prueba de continuidad). No se repite auditoría PDF ni pruebas técnicas. Siguiente unidad 2 Work Packages.

#### Aceptación documental — Unidad 2/15 Work Packages

Lectura remota íntegra del catálogo y procedimientos, blob inicial 5c7e3ec8540379e78111718cbae0c0bece5a6a56, contrastada con Master Plan y auditorías históricas registradas. 41 identificadores originales (7/7/8/7/11/1) y cinco SP2-IE; preservados desgloses PT0.5/CD1/PT1.1, ficha diez campos, procedimientos y actas hasta suspensión anterior a PT0.5.5, estados históricos y restricciones. Tres precisiones: excluir PT1.1.1–3 del cómputo principal, distinguir plataforma Astro/Starlight de mecanismo de sincronización pendiente, caracterizar dependencias y justificar conservación sin exigir causa raíz extraneous no demostrada. Commit f365525e0deb615c5975c4ea699d6e5385e89531, blob 42d7d064ef534e4abc1b1695c3b8b9d313dc5d48, relectura exacta. Dictamen individual favorable en completitud, integridad, coherencia, trazabilidad y operatividad documental; continuidad independiente y CD1.5 pendientes. 2/15 revisiones individuales favorables, 0/15 definitivas. No repetir pruebas técnicas ni desarrollar fichas futuras. Siguiente unidad 3 Acceptance Criteria.

#### Aceptación documental — Unidad 3/15 Acceptance Criteria

Lectura remota íntegra, blob inicial 811acc24ff5bf25a920036a9843a74637e3792d4, contrastada con Master Plan, Work Packages y auditorías anteriores. Cobertura de doce dimensiones, cuatro SP, puerta bilingüe PT1.1, fidelidad editorial, trazabilidad científica, equivalencia funcional, controles históricos y seis criterios CD1. Incorporadas referencias y condiciones de PT0.3/PT0.4 ya establecidas en Work Packages, y precisión PT0.5.4.2 sobre caracterización y conservación de siete opcionales sin causa raíz extraneous demostrada. Commit a351fac5e555c396a62eba8eb9f8cf6a0bedf563, blob 3262028c812356ca9867fe7092bf2bd041040fe3, relectura exacta. Dictamen individual favorable en completitud, integridad, coherencia, trazabilidad y operatividad documental; continuidad independiente y CD1.5 pendientes. 3/15 revisiones individuales favorables, 0/15 definitivas. Sin nuevos umbrales, pruebas técnicas ni autorización de ejecución. Siguiente unidad 4 Source Inventory.

#### Aceptación documental — Unidad 4/15 Source Inventory

Lectura remota íntegra de once secciones, blob inicial de5309398a6d0a45dbf13e7fd447dd3aab17433f, contrastada con auditorías previas y paquetes aceptados. Preservados cuatro árboles históricos (3382/3470/3815/3359 entradas), cinco maestros, históricos, componentes Astro, fuentes SP2–4, nueve ubicaciones locales, carencias y distinción PT0.2 cerrado/PT0.3 7/8. Precisiones: Home Copy como base editorial bilingüe reconciliable y Home EN pendiente conforme a DEC-SP1-BILINGUAL-001; matriz v1.51 histórica y consulta del puntero vigente antes de uso; régimen de acceso previsto no permiso efectivo, fuentes externas excluidas hasta autorización selectiva y nueva validación. Commit 52b6af086e97af835970b2c8255a74dcf53c1238, blob 77fc5f42414c8c7743a1f1a095d7042277d397bb, relectura exacta. Dictamen individual favorable en completitud, integridad, coherencia, trazabilidad y operatividad documental; continuidad independiente y CD1.5 pendientes. 4/15 revisiones individuales favorables, 0/15 definitivas. No nueva inspección de árboles, archivos locales o artefactos, ni cierre PT0.3. Siguiente unidad 5 Authorized Source Map.

#### Aceptación documental — Unidad 5/15 Authorized Source Map

Lectura remota íntegra, blob inicial 1afef2ed9fcf9adc33fd012e83f296a9eb1945fa, contrastada con Source Inventory, auditorías previas y decisiones registradas. Preservados ocho niveles de autoridad por dominio, cuatro ramas de referencia, independencia editorial, matriz canónica, demostrador integrado y nueve ubicaciones locales. Precisiones de Home Copy y puerta bilingüe, régimen previsto frente a permisos efectivos y carácter histórico de versiones de control. Commit 3f6aadb489fd2a95b2555f3b818e1e84b1be0880, blob 179de0027933fab22d37f56c7fcf176420b03fb3, relectura exacta. Dictamen individual favorable en completitud, integridad, coherencia, trazabilidad y operatividad documental; continuidad independiente y CD1.5 pendientes. 5/15 revisiones individuales favorables, 0/15 definitivas. No nueva verificación individual de fuentes canónicas ni acceso local; PT0.3 sigue 7/8, sin ampliar permisos. Siguiente unidad 6 Evidence Artifact Register.

#### Aceptación documental — Unidad 6/15 Evidence Artifact Register

Lectura remota íntegra de cinco secciones, blob inicial 2e8f00cb7dc11abae2b8c788cc6ff72f1b47d2c6, contrastada con circuito SP3, Source Inventory y Authorized Source Map previamente revisados. Diez campos obligatorios y seis pasos preservados; registro operativo sin entradas verificadas, cumplimentación material prevista en SP3. Precisados estados localizado/verificado/pendiente, carencia de SHA-256, disponibilidad y retención Actions, acceso selectivo y separación de autorización de artefacto y publicación web. Commit 1b114b18359d4bd01a072e002b207f60fc6082b2, blob bd933b1455690fa09b95a6686d92b2187f1e9221, relectura exacta. Dictamen individual favorable en completitud, integridad, coherencia, trazabilidad y operatividad documental; continuidad independiente y CD1.5 pendientes. 6/15 revisiones individuales favorables, 0/15 definitivas. No verificar materialmente artefactos, calcular hashes, recuperar Actions ni repetir experimentos; no cerrar PT0.3. Siguiente unidad 7 Local Sources Configuration Guide.

### DEC-SP3-ARTIFACT-PUBLICATION-001 — Disponibilidad pública de artefactos

Dirección aprueba 2026-12-06 distinguir originales y destino público: enlaces versionados existentes, copias locales seleccionadas verificadas y autorizadas, repositorios científicos preferidos para grandes datasets, limitaciones explícitas para material restringido. No exponer rutas locales ni duplicar indiscriminadamente; autorización de subida pública independiente de despliegue. Actualizados y releídos íntegramente Evidence Artifact Register 2076d47bfdad5c21c9ef575726eda03824577ea3, Authorized Source Map 12227cd22df8d421466cca3f5e9d8013aa87e749, Work Packages 85fbd08542e3e9c9d9f21eb9a6f6aff1187d057d, Decision Register 015f66cc36475e6c03b22eadde61c1a6cf9b488f y Acceptance Criteria ac8ce6c9d8698cca79f384bbad6eaf192d99ae3a. Propagar a instrucciones permanentes y maestros afectados durante revisión/CD1.4. No nuevo paquete, subida de artefactos ni ejecución SP3. Se mantiene 6/15 revisiones individuales favorables con reconciliación puntual, 0/15 definitivas. Siguiente unidad 7 Local Sources Configuration Guide.

#### Aceptación documental — Unidad 7/15 Local Sources Configuration Guide

Lectura remota íntegra de seis secciones, blob inicial 0050a240a4d863b86af984ea44f7eb02900431f0, contrastada con Source Inventory, Authorized Source Map y auditoría de aislamiento registrada. Preservadas nueve ubicaciones, comandos históricos y variante portable no validada, activos y estructuras observadas. Precisados perfiles audit/dev, habilitación selectiva y comprobación de aislamiento, carácter supervisado de comandos históricos (BASE y RUST/ no autorizan raíces amplias), y DEC-SP3-ARTIFACT-PUBLICATION-001 para copias verificadas autorizadas sin alterar originales. Commit 48fe500ee8a1a7493d126c2f61540cf10d0f08ce, blob 6c653d9b28d8f83016504d7614445168a0e37cb9, relectura exacta. Dictamen individual favorable en completitud, integridad, coherencia, trazabilidad y operatividad documental; continuidad independiente y CD1.5 pendientes. 7/15 revisiones individuales favorables, 0/15 definitivas. Sin ejecutar comandos locales, habilitar fuentes, copiar artefactos ni modificar configuración. Siguiente unidad 8 Codex Workflow.

#### Aceptación documental — Unidad 8/15 Codex Workflow

Lectura remota íntegra en dos bloques, blob inicial 8fcc4c899fcc1462161311852f4abfb5e37c0b8b, contrastada con auditorías previas, Work Packages y Acceptance Criteria. Preservados tres niveles, nueve pasos, ficha diez campos, borradores ingleses raíz 11 y web 16 secciones, perfiles, independencia editorial, puerta bilingüe, demostrador integrado, dependencias y seis enlaces Astro. Reconciliadas activación CD1.4 previa aceptación y verificación CD1.5, DEC-SP3-ARTIFACT-PUBLICATION-001 en ambos borradores, revisión tableta y scripts de servidor pendientes de autorización técnica fuera de CD1. Commit d3e8ed8d6ef368b9e20d3934fecaed7a74487738, blob e7e6332b89d2f7f65bdddd587a531290daf21dc6, relectura exacta. Dictamen individual favorable en completitud, integridad, coherencia, trazabilidad y operatividad documental; continuidad independiente y CD1.5 pendientes. 8/15 revisiones individuales favorables, 0/15 definitivas. No activar AGENTS ni ejecutar scripts o pruebas; validación interactiva efectiva pendiente según baseline. Siguiente unidad 9 Technical Baseline.

#### Aceptación documental — Unidad 9/15 Technical Baseline

Lectura remota íntegra en tres bloques (73342 caracteres), blob inicial 2c5e8fe2059193a10d28818f66008bbf051e1d1b, contrastada con auditorías previas, Work Packages y Codex Workflow. Preservadas versiones, comandos, TOML, pruebas 11/11 con límites DNS, migración y respaldo, tres builds históricos, siete opcionales, nohup y suspensión antes de PT0.5.5. Precisiones: cuatro perfiles conceptuales históricos sustituidos por dos técnicos y consolidación supervisada; scripts solo en paquete técnico autorizado fuera de CD1; puerta bilingüe y revisión tableta; sincronización supervisada y advertencias históricas no autorizan desarrollo. Commit 192bb2bc361de285e86a7d1d6e07a221a11a787a, blob fa566e7549592d52091a6263b792cfa9aa9ee49b, relectura exacta. Dictamen individual favorable en completitud, integridad, coherencia, trazabilidad y operatividad documental; continuidad independiente y CD1.5 pendientes. 9/15 revisiones individuales favorables, 0/15 definitivas. Sin ejecutar comandos, pruebas, instalaciones ni cambios técnicos; permanecen límites de validación interactiva, visual y fuentes externas. Siguiente unidad 10 Codex Initial Prompt.

#### Aceptación documental — Unidad 10/15 Codex Initial Prompt

Lectura remota íntegra, blob inicial cf8f707af14b07ffd387a288d56c1fff29e77c65. Preservados seis bloques diagnósticos, cuatro SP, entregables generales y específicos SP2, restricciones y perfiles. Precisados DEC-SP3-ARTIFACT-PUBLICATION-001, condiciones de ejecución tras CD1 y autorización expresa, evaluación de AGENTS activos sin sustituir reglas aprobadas y revisión estática responsive escritorio/tableta/móvil diferenciada de pruebas de navegador. Commit fcb796e7910a1cb8835abb2fa2cede48c92dcd21 y corrección gramatical 88346b74bee0b61ebc52c216c3a53d26f25308f6, blob final c0053cd66ede24dc665c9c5636f8db9d55eeda3f, relectura exacta. Dictamen individual favorable en completitud, integridad, coherencia, trazabilidad y operatividad documental; continuidad independiente y CD1.5 pendientes. 10/15 revisiones individuales favorables, 0/15 definitivas. No ejecutar prompt, activar AGENTS ni iniciar desarrollo. Siguiente unidad 11 Development Progress.

#### Aceptación documental — Unidad 11/15 Development Progress

Lectura remota íntegra en cuatro bloques (98205 caracteres), blob inicial ce7dff352739a40768a0ea389368e77b72dc351f. Contrastados estados históricos con actas y unidades previamente revisadas, rectificaciones de alcance, cobertura textual y visual registrada, decisiones recientes y diez dictámenes individuales. Incorporado punto de control vigente al comienzo, preservando íntegramente registro cronológico; media parcial F0 calculada (100+100+87,5+90+50+0+0)/7 = 61,1 %, no esfuerzo. Dictamen individual favorable en completitud, integridad, coherencia, trazabilidad y operatividad documental; continuidad independiente y CD1.5 pendientes. 11/15 revisiones individuales favorables, 0/15 definitivas. No se repite auditoría PDF ni se verifican de nuevo todos los commits históricos o pruebas técnicas. Siguiente unidad 12 Development Decision Register. Actualizar punto de control con cada avance posterior.

#### Aceptación documental — Unidad 12/15 Development Decision Register

Lectura remota íntegra, blob inicial 73b6fd879d1eec7a7506826505490e753bbe0938. Nueve entradas preservadas; contrastadas con rectificaciones y auditorías registradas. Reconciliadas propagación editorial CD1.4 frente a PT0.7 histórico, prohibición de reanudación automática, encabezado CD1 y referencias de aplicación de decisiones bilingüe y artefactos. Commit 40510f56774f685537c9d49432bc52be79540028, blob 177488fbb31da141c473d534d444eee6894341cc, relectura exacta. Dictamen individual favorable en completitud, integridad, coherencia, trazabilidad y operatividad documental; continuidad independiente y CD1.5 pendientes. 12/15 revisiones individuales favorables, 0/15 definitivas. Actualizado punto de control vigente. No nuevas decisiones sustantivas, activación AGENTS ni ejecución técnica. Siguiente unidad 13 borrador AGENTS raíz, previa a incorporación CD1.4.

#### Aceptación documental — Unidad 13/15 borrador AGENTS raíz

Lectura íntegra de las once secciones inglesas en Codex Workflow, blob inicial e7e6332b89d2f7f65bdddd587a531290daf21dc6; contraste con procedimiento de persistencia y Work Packages CD1.4–5. Preservadas reglas de autoridad, ciencia, fuentes, permisos, Git, autonomía, independencia editorial, validación y publicación. Completada sección 11 con ciclo CD1-PERSIST-001, actualización del punto de control y tratamiento de falta de autorización o fallo de persistencia, sin conferir autorización Git. Commit 2c48332359904bd346a8d8f6b367ffe5934c4af7, blob b70ac47aad4c5413a39b263493ed34e2ff88e024, relectura exacta. Dictamen individual favorable del borrador en cinco criterios documentales; continuidad independiente y verificación del archivo efectivo CD1.5 pendientes. 13/15 revisiones individuales favorables, 0/15 definitivas. No crear ni activar AGENTS raíz todavía. Siguiente unidad 14 borrador web AGENTS.

#### Aceptación documental — Unidad 14/15 borrador web AGENTS

Lectura íntegra de dieciséis secciones inglesas y seis subsecciones editoriales en Codex Workflow, blob inicial b70ac47aad4c5413a39b263493ed34e2ff88e024, y archivo web/AGENTS.md existente, blob c5ff42975b0bbadf8cbc90015a788ec1b767b929. Conservados seis enlaces oficiales Astro y comandos de gestión; lanzador nativo sustituido en borrador por procedimiento nohup validado históricamente. Revisadas arquitectura única, seis colores, bilingüismo, integración editorial, artefactos, demostrador, perfiles, dependencias, accesibilidad y validación. Precisada sección 16: actualizar punto de control y registro cronológico, declarar bloqueo si falta autorización, preservar respaldo hasta validación y autorización expresa de retirada. Commit a8fad1bd15e8a6e8bd7cc86e8e71a91e295d7b4e, blob 7fb0ba7d1dded35f9e2c91773730b7a4975cc27a, relectura exacta. Dictamen individual favorable del borrador en cinco criterios documentales; continuidad independiente y verificación efectiva CD1.5 pendientes. 14/15 revisiones individuales favorables, 0/15 definitivas. No activar ni sustituir archivos AGENTS en este paso, no ejecutar pruebas. Siguiente CD1.4 incorporación de ambos AGENTS y reconciliación de maestros afectados (unidad 15), conforme a Work Packages.

### CD1.4 — Incorporación efectiva de AGENTS

Extraídos ambos textos ingleses aceptados de Codex Workflow blob 7fb0ba7d1dded35f9e2c91773730b7a4975cc27a, delimitando encabezados del documento contenedor y normalizando salto final. Creado AGENTS.md raíz commit a6bd0845ae1979ebe68fdf3098accce4bdded183, blob daaf303782001481407af228829c66581a9e64ee; sustituido web/AGENTS.md commit fa71a99b19d7340725410605da0e2fa1d1a1f269, blob 8df6a39c6e2821a6030c46a4acfc78b7b472822b. Ambos releídos íntegramente e idénticos a los textos extraídos. Incorporación 2/2 en rama CD1; no sincronización local, ejecución Codex ni cambios técnicos. Mantener 14/15 evaluaciones individuales favorables y 0/15 definitivas. Pendiente reconciliar maestros web y Learning Master Architecture, actualizar referencias de estado de instrucciones en documentos de desarrollo y completar unidad 15 antes de CD1.5.

### CD1.4 — Unidad 15/15 maestros afectados

Reconsultados cinco maestros web y Learning Master Architecture, encabezados, secciones finales y decisiones relevantes, apoyado en contraste transversal previo; no nueva lectura exhaustiva de todas las secciones. Adiciones normativas y versión/fecha, preservando cuerpo histórico y copy: Master Brief 5.25 2c9637bf781a0359e64391e5509ff270b86633a8; IA 8.5 9ea6f75459ba036071e073e767ba03b800691256; Blueprint 9.4 c108be1f818b36278eed9a908df58522a2e0d8c0; Home Experience 3.59 5eb89def50f72dadb09f11eed537926006bffa47; Home Copy 2.16 6b757a2acdb3a673a7c93f18d0d67f1039665f0c. Learning Master Architecture 2.1, rama strategy/transformational-value-learning, commit f601b4e102e36e5c0591768b276ddd8dc8194d5d: §34 contrato editorial, siete pasos, plataforma y mecanismo pendiente. Seis relecturas remotas exactas. Dictamen individual favorable en alcance de reconciliación, 15/15 individuales, 0/15 definitivas. Pendiente actualizar referencias de estado AGENTS y auditoría integral CD1.5, continuidad independiente. Sin código, cambios de capítulos, pruebas, experimentos ni publicación web.

### CD1.4 — Reconciliación final de referencias operativas

Consultados once documentos de desarrollo para referencias AGENTS y estado de incorporación. Actualizadas referencias operativas sin reescribir actas históricas: Work Packages a3719eacbe4a092437e76eee49498e3eb128ed67; Acceptance Criteria 082bec95ff961dd88918593dfaa220ca4d77263f; Codex Workflow d492525c8101d5c681fefe405bee093c883a69fa; Initial Prompt 951a15a729c5d641a525d64a041554b8a581ed43; Technical Baseline 6c42e9359f47049d7a57ae30adde2770c26c4264; Decision Register 77955d493d67e59a9c4a2ae1204fc70801a126e2. Seis relecturas exactas; igualdad de ambos AGENTS con textos de referencia comprobada nuevamente: PASS. CD1.4 completado en alcance documental si igualdad PASS; 15/15 individuales, 0/15 definitivas. Pendiente CD1.5 auditoría integral y prueba independiente, CD1.6 consolidación autorizada y sincronización. No ejecución Codex, cambios técnicos ni reanudación PT0.5.5.

### CD1.5 — Control inicial de inventario y referencias

Recuperados los doce documentos de desarrollo vigentes, comprobadas estructura, presencia de contenido, referencias a decisiones y búsqueda dirigida de estados operativos obsoletos. Detectadas dos referencias residuales a reconciliación pendiente en Decision Register (decisiones bilingüe y artefactos); corregidas y releídas íntegramente, commit 71d88b8483e1875a182ccdad4eeead4feef9683f, blob 30724606624fe3696d58c210b3939f89efa159b0. Las referencias históricas en Progress se conservan. Este control no equivale a nueva lectura sustantiva exhaustiva ni a auditoría de todos los enlaces, fuentes externas o permisos. 12/12 documentos recuperados; 15/15 dictámenes individuales previos, 0/15 definitivos. Siguiente: matriz transversal de cobertura y aceptación, comprobación de referencias y restricciones, seguida de prueba independiente sin memoria ni PDF. No ejecutar diagnóstico Codex, pruebas técnicas ni reanudar F0.

### CD1.5 — Control 2/7 cobertura de decisiones

Releído Decision Register y consultados AGENTS efectivos y apartados pertinentes de Master Plan, Work Packages, Acceptance Criteria, Authorized Source Map, Technical Baseline e Initial Prompt, con contraste de revisiones previas de restantes documentos y maestros. Nueve decisiones: SP4 integrado (Plan §6.2, paquetes, aceptación, fuentes, web AGENTS §10, Prompt); SP2 editorial (Plan §4.5, paquetes SP2-IE.1–5, aceptación editorial, fuentes, Baseline §6, web AGENTS §8, Learning Master §34); dependencias (Baseline §7.4.3, web AGENTS §12); comandos (Baseline §7.4.4, Plan, web AGENTS §§13,16); persistencia (Plan, paquetes, ambos AGENTS, Progress); suspensión CD1 (Plan, paquetes, registro, checkpoint, Prompt condicionado); aislamiento (Baseline §7.3, Workflow, ambos AGENTS, fuentes, Prompt); bilingüismo (Plan, paquetes, aceptación, fuentes, Baseline, web AGENTS §6, Prompt y maestros); artefactos (Register, mapa, guía, paquetes, aceptación, ambos AGENTS, Prompt, maestros). Mejorada referencia explícita de DEC-SP3-ARTIFACT-PUBLICATION-001 en Master Plan, commit 9236569accf6b504d432d192995e99fea7b137ae, blob 19de95d38a3ace7ba10610a03665dbdac558f485, relectura exacta. Cobertura dirigida favorable 9/9, no nueva auditoría exhaustiva de cada fuente ni prueba de permisos. Controles CD1.5 2/7; 15/15 individuales, 0/15 definitivas. Siguiente coherencia transversal. Sin cambios técnicos ni nuevas autorizaciones.

### CD1.5 — Control 3/7 coherencia transversal

Reconsultados Master Plan, Work Packages, Acceptance Criteria, Technical Baseline, Codex Workflow, Initial Prompt y Progress mediante contraste dirigido de planificación, 46 identificadores, ficha de diez campos, secuencia bilingüe, integración editorial, demostrador, dependencias, catálogo de comandos, CD1 frente a PT0.7 y suspensión anterior a PT0.5.5. Apoyo en cobertura del control 2 y revisiones individuales previas. Detectada referencia residual CD1.4–6 pendientes en Work Packages; sustituida por estado actual y referencia al checkpoint vigente, commit adba13ea07ad4f8074ceee28d6683a3e0027111d, relectura íntegra exacta. Resultado favorable en alcance dirigido; no nueva auditoría exhaustiva de todas las secciones ni comprobación técnica. Controles 3/7, 15/15 individuales, 0/15 definitivas. Siguiente control 4 trazabilidad de fuentes y activos. Sin cambios técnicos ni reanudación.

### CD1.5 — Control 4/7 trazabilidad documental de fuentes y activos

Recuperados Source Inventory, Authorized Source Map, Evidence Artifact Register y Local Sources Configuration Guide. Comparación exacta de las nueve filas de ubicaciones locales en inventario, mapa y guía: 9/9 coincidentes; no constituyen permisos. Registro operativo sin entradas verificadas individualmente; conservar distinción localizado/verificado/pendiente, integridad, autorización y destino público. Consultadas directamente cinco referencias remotas: Master Brief 5.25, Learning Master 2.1, puntero main, matriz CURRENT v1.51 y GL-07; coincidencia de versión declarada del puntero y matriz. Actualizado mapa con blobs y alcance de comprobación, commit 277612d2734e543602355b119a1fe63409d0649d, relectura íntegra exacta. No comparación íntegra de matriz versionada, auditoría de todos los enlaces, acceso local, comprobación de retención Actions ni verificación individual de artefactos; PT0.3 sigue 7/8 y SP3 pendiente. Resultado favorable en trazabilidad documental dirigida; controles 4/7, 15/15 individuales, 0/15 definitivas. Siguiente control 5 operatividad, seguridad y restricciones. Sin cambios científicos, permisos ni publicación.

### CD1.5 — Control 5/7 operatividad documental, seguridad y restricciones

Reconsultados ambos AGENTS efectivos, Codex Workflow, Technical Baseline §7.3 (incluidos TOML y actas), Initial Prompt y Local Sources Configuration Guide. Concordancia dirigida: audit never/read, dev on-request/write interno, ambos sin red de comandos ni web_search, mínimo/NVM, denegación SSH/gh, configuración fuera de Git modo 600, fuentes externas excluidas hasta autorización y nueva prueba, consolidación supervisada separada, clon independiente y respaldo preservado, nohup histórico y scripts pendientes, dependencias y lockfile preservados, diagnóstico condicionado al cierre CD1 y autorización expresa. Actas históricas 11/11 controles acumulados y sesiones exec; fallo DNS no prueba aislamiento exhaustivo; inicio interactivo audit observado sin tarea, dev interactivo y ejecución interactiva efectiva pendientes. No se han ejecutado comandos locales ni comprobado permisos actuales; las instrucciones no sustituyen aislamiento efectivo. Sin discrepancias detectadas en alcance dirigido ni cambios normativos. Dictamen favorable documental, no aceptación técnica. Controles 5/7, 15/15 individuales, 0/15 definitivas. Siguiente matriz final y prueba independiente. Suspensión PT0.5.5 vigente.

### CD1.5 — Control 6/7 matriz final de aceptación (provisional hasta continuidad)

Base: Work Packages, procedimiento CD1.3/CD1.5, Acceptance Criteria y actas de revisiones individuales y controles 1–5 de este registro. C1 completitud respecto al trabajo realizado; C2 integridad; C3 coherencia; C4 trazabilidad; C5 operatividad documental; C6 continuidad independiente. F = favorable en alcance documental examinado; P = pendiente, no fallo. No constituye nueva auditoría exhaustiva ni aceptación técnica.

| Unidad | C1 | C2 | C3 | C4 | C5 | C6 | Aceptación definitiva |
|---|---|---|---|---|---|---|---|
| 1. Development Master Plan | F | F | F | F | F | P | Pendiente |
| 2. Work Packages | F | F | F | F | F | P | Pendiente |
| 3. Acceptance Criteria | F | F | F | F | F | P | Pendiente |
| 4. Source Inventory | F | F | F | F | F | P | Pendiente |
| 5. Authorized Source Map | F | F | F | F | F | P | Pendiente |
| 6. Evidence Artifact Register | F | F | F | F | F | P | Pendiente |
| 7. Local Sources Configuration Guide | F | F | F | F | F | P | Pendiente |
| 8. Codex Workflow | F | F | F | F | F | P | Pendiente |
| 9. Technical Baseline | F | F | F | F | F | P | Pendiente |
| 10. Codex Initial Prompt | F | F | F | F | F | P | Pendiente |
| 11. Development Progress | F | F | F | F | F | P | Pendiente |
| 12. Development Decision Register | F | F | F | F | F | P | Pendiente |
| 13. AGENTS.md raíz | F | F | F | F | F | P | Pendiente |
| 14. web/AGENTS.md | F | F | F | F | F | P | Pendiente |
| 15. Maestros afectados | F | F | F | F | F | P | Pendiente |
| Total favorable | 15 | 15 | 15 | 15 | 15 | 0 | 0/15 |

75/90 celdas favorables (83,3 % por conteo, no esfuerzo); 15 pendientes de continuidad. Unidad 15 agrupa cinco maestros web y Learning Master Architecture. Evidencia: actas individuales 1–14, reconciliación unidad 15 y controles CD1.5 1–5 precedentes; preservar sus límites y referencias Git. La matriz sintetiza dictámenes previos, no acredita permisos efectivos, artefactos individuales, enlaces exhaustivos, implementación pendiente ni validación científica nueva. PT0.3 7/8 y suspensión anterior a PT0.5.5 se mantienen.

Control 7: en conversación nueva sin memoria de esta conversación ni PDF, consultar exclusivamente GitHub y fuentes identificadas. Recuperar checkpoint, planificación, decisiones, paquetes, criterios, fuentes, procedimientos, ambos AGENTS y maestros pertinentes; reconstruir estado, restricciones, dependencias, próximos pasos y condiciones de autorización, identificar contradicciones o carencias con rutas y referencias verificables. No ejecutar diagnóstico Codex, modificar código, fuentes científicas, permisos ni publicar. Registrar resultado real y resolver carencias antes de aceptación definitiva; no simular prueba aquí. CD1.6 requiere aceptación y autorización separada; no reanudar F0 automáticamente.

Controles 6/7, evaluaciones individuales 15/15, aceptaciones definitivas 0/15.

### Precisión aprobada — dos pruebas de continuidad (2026-12-06)

CD1.5: recuperación documental independiente hasta suspensión anterior a PT0.5.5, sin exigir operacionalización pendiente. PT0.7: continuidad y operatividad integral tras completar y aceptar PT0.5.5–PT0.5.8 y PT0.6, con comprobación de preparación F1; reutilizar evidencias vigentes y verificar cambios. Sin nuevos paquetes ni autorización de ejecución. Propagada a Master Plan 245ab26f2dec4f52b991a20f6d2f54b1cf2e09c3, Work Packages 9293978b990ecbbc89e701672080019deb796940, Acceptance Criteria a7ebf686c119c90576c2e7cd256c2716bebe42f9 y Decision Register 863d87e0bc4dcf236a379797f0fe00bb1568eb9b; cuatro relecturas exactas. Matriz provisional sin cambio: 75/90, 0/15 definitivas; control 7 pendiente. No ejecutar pruebas ni reanudar F0.

### CD1.5 — Preparación del control 7/7

Prueba en conversación nueva independiente, sin memoria previa ni PDF, con acceso GitHub de lectura. El operador facilita únicamente el prompt siguiente, no la matriz de respuestas esperadas. El asistente recupera y contrasta fuentes directamente. Registrar referencias Git de las versiones consultadas; evaluar posteriormente las quince unidades frente a C6 y los criterios previos. Favorable si permite reconstruir y continuar sin carencias materiales ni contradicciones; favorable con carencias exige resolverlas y repetir controles afectados antes de aceptación; desfavorable si falta información esencial o se incumplen restricciones. No confundir acceso fallido con defecto documental. No simular independencia en esta conversación. La prueba aún no se ha ejecutado; 6/7 controles, 0/15 definitivas.

Prompt para la nueva conversación:

> Realiza una auditoría independiente de continuidad documental del proyecto TGCV Web. Repositorio GitHub: jcarmonabastida-pixel/TGCV. Rama de partida: web/f0-documentation-consolidation. Utiliza exclusivamente los documentos y referencias que recuperes directamente de GitHub. Identifica las fuentes normativas y operativas, reconstruye la arquitectura, planificación, decisiones, estado de ejecución, procedimientos, restricciones y dependencias, y determina el siguiente paso autorizado y las condiciones para continuar. Contrasta las fuentes entre sí; distingue hechos comprobados, estados históricos, propuestas y pendientes. Entrega un informe con rutas, ramas y referencias Git verificables, cobertura de las unidades documentales, carencias y contradicciones, y dictamen razonado de continuidad documental. No uses memoria previa, PDF ni información de otras conversaciones. No modifiques archivos, ejecutes comandos locales, experimentos o despliegues, ni solicites ampliación de permisos. Si no puedes recuperar una fuente necesaria, declara la limitación sin inventar su contenido. No declares completada la operacionalización técnica.

### CD1.5 — Control 7/7: evaluación de la prueba independiente (2026-12-06)

Recibido informe original «Auditoría de continuidad documental.pdf», 9 páginas, SHA-256 21f36bb3e69a923106a193e87dda87592a94a4f1360f459fdf71fc5eb56b6cc6. Línea base auditada 54b7aeca68a4c0c28774cfb18523c397ce5b689c; maestro editorial f601b4e102e36e5c0591768b276ddd8dc8194d5d. Informe declara modalidad independiente sin memoria ni PDF, solo lectura; recupera 15 unidades, 20 archivos, 2 AGENTS y 6 maestros, nueve decisiones, 46 paquetes, estado F0, suspensión, dos pruebas y autorizaciones. Reconsultados directamente los veinte archivos en referencias exactas: 20/20 prefijos de blobs coincidentes con informe §§10–10.1. No se dispone de registro independiente de herramientas o configuración de memoria de la otra sesión; se evalúa el informe entregado y sus referencias verificadas.

Dictamen C6 favorable 15/15 en alcance documental; C1–C5 favorables según auditorías anteriores y contraste independiente. Resultado evaluativo 90/90 celdas favorables, sujeto a tratamiento dirigido de observaciones y aceptación formal. Observaciones: encabezados de maestros indican rama de destino (reconciliar en CD1.6); referencias cruzadas antiguas (identificar y corregir referencias operativas antes de aceptación definitiva); páginas PDF conservadas como procedencia histórica; actas técnicas no reproducidas, validar en F0/PT0.7. No se identifica bloqueo material de continuidad. No confundir dictamen favorable con cierre formal; 7/7 controles ejecutados, aceptación definitiva pendiente de revisión de observaciones y decisión. Informe original recibido en conversación, no subido al repositorio; huella y resultado persistidos. Sin cambios técnicos ni autorización de CD1.6 o PT0.5.5.

### CD1.5 — Tratamiento dirigido de observaciones de continuidad

Reconsultados cinco maestros web, encabezados y referencias dirigidas. Actualizadas referencias vigentes de autoridad, sin modificar copy visitante ni código: IA 8.6 commit 7937aa7d9e99a1d7475dd9c262b7790ba23541e8; Blueprint 9.5 b748903942f98bc587761a65f62868b3f2410c47; Home Experience 3.60 d78db981e4796ecb4909ca8ebeb03943c2f596fc; Home Copy 2.17 fafd0959bcc21739ab0534237a49cd4aca2ff04c. Cuatro relecturas remotas exactas. Master Brief permanece 5.25. Aclarada rama de destino frente a rama de preparación en cuatro documentos; encabezado Master Brief se revisará en CD1.6. Preservadas referencias históricas y límites de pruebas técnicas. Contraste dirigido, no revisión exhaustiva de todas las referencias cruzadas de todo el repositorio. Pendiente comprobar consistencia final de referencias actualizadas y formalizar aceptación; 7/7 controles ejecutados, 90/90 evaluaciones favorables previas, no cierre ni autorización CD1.6.

### CD1.5 — Cierre formal y aceptación documental (2026-12-06)

Reconsultados cinco maestros web y comparadas las cuatro revisiones corregidas con la línea base independiente 54b7aeca68a4c0c28774cfb18523c397ce5b689c. Diferencias dirigidas limitadas a versiones, referencias de autoridad y notas de reconciliación; sin cambios de copy ni diseño. Versiones vigentes Master Brief 5.25, IA 8.6, Blueprint 9.5, Home Experience 3.60, Home Copy 2.17; Learning Master 2.1 permanece en rama editorial. Se aceptan las quince unidades en los seis criterios (90/90) sobre evidencia acumulada, no nueva auditoría exhaustiva. CD1.5 PASS, 7/7 controles, CD1 5/6 actividades. No repetir prueba completa por cambios de metadatos. Pendiente aclaración final de rama de destino en CD1.6, conservación del informe original fuera del repositorio y validaciones técnicas F0/PT0.7. No se verificó configuración interna de la sesión independiente. CD1.6 requiere autorización expresa para integración en strategy/tgcv-web-master y sincronización local; suspensión anterior a PT0.5.5 permanece. No main, publicación ni ejecución técnica.

### CD1.6 — Preparación de integración (2026-12-06)

Comparación GitHub strategy/tgcv-web-master...web/f0-documentation-consolidation: base y ancestro común ff23f832ee93d154a5acc9fd925df7aeb6e23ed7, 227 commits por delante, 0 por detrás, 19 archivos (12 documentos nuevos, cinco maestros modificados, AGENTS raíz nuevo y web/AGENTS modificado). Sin cambios netos de código Astro, dependencias ni investigación en la comparación. Fast-forward viable según estado consultado; repetir comparación inmediatamente antes de integrar, pues este registro añade un commit. Propuesta: conservar historial, verificar árbol y contenido de los 19 archivos tras integración, mantener rama CD1, comprobar estado local limpio antes de sincronizar mediante fast-forward supervisado, no sobrescribir cambios locales. Learning Master 2.1 permanece en rama editorial. No se ha comprobado estado local ni protección de rama; no se ha integrado. Autorización expresa pendiente para integración y sincronización; no main, no reanudación PT0.5.5, no publicación.

### CD1.6 — Autorización expresa (2026-12-06)

Usuario aprueba integración fast-forward en strategy/tgcv-web-master, preservación de historial y rama CD1, verificación remota, sincronización local supervisada previa comprobación y cierre tras verificaciones. Excluye main, publicación, instalaciones, experimentos y reanudación PT0.5.5. Integración aún pendiente en este registro.

### CD1.6 — Integración remota verificada

Autorización registrada en b1b8beaec7d4fb5e832946c89d0ce61403ca6810. Comparación previa 229/0, 19 archivos. Actualización fast-forward sin force desde ff23f832e a b1b8bea; comparación posterior identical 0/0, mismo commit, 19/19 archivos recuperados desde destino con SHA y contenido disponibles. La comparación individual doble se interrumpió por límite de llamadas; identidad del commit acredita identidad del árbol integrado. Rama CD1 preservada. Este registro posterior avanza únicamente destino. Encabezados de maestros identifican correctamente destino; notas de preparación conservadas como historia. Pendiente sincronización local y comprobación de árbol limpio; no cierre CD1 ni reanudación PT0.5.5.

### CD1.6 — Cierre formal CD1 (2026-12-06)

Salida local aportada por usuario: fast-forward ff23f832e..5cdc077ed, 19 archivos, 5574 inserciones y 24 eliminaciones, HEAD y origin idénticos, 0/0, árbol limpio. Verificación posterior: 12 documentos, 2 AGENTS presentes, 19 rutas esperadas, git diff --exit-code origin/strategy/tgcv-web-master salida 0, estado limpio. PASS documental local y remoto; CD1.6 8/8 y CD1 6/6 cerrados. Permisos AGENTS rwxrwxrwx observados en montaje WSL Windows: no prueba aislamiento, revisar en validación técnica posterior sin modificar ahora. Acta posterior requiere pull --ff-only para reflejar cierre local; no implica reabrir auditoría. F0 conserva estado histórico y suspensión anterior a PT0.5.5; ninguna instalación, ejecución Codex, publicación ni reanudación autorizada. Rama CD1 preservada, Learning Master en rama editorial. GitHub fuente de verdad.

### PT0.5.5 — Reanudación autorizada y revisión inicial (2026-12-06)

Usuario autoriza levantar suspensión exclusivamente para revisar herramientas y compatibilidad, sin instalar. Leídos Work Packages, Technical Baseline, web/AGENTS, package.json, astro.config.mjs y tsconfig.json remotos. Dependencias directas Astro 7.4.14, Starlight 0.43.2, markdown-remark 7.3.0, IBM Plex Sans 5.3.0; Node requerido >=22.23.4, configuración TS strict, scripts dev/build/preview/astro; ninguna herramienta de calidad declarada directamente. Node 22.23.5/npm 10.9.9 son evidencia histórica, verificar local y lockfile antes de seleccionar versiones. Revisar metadatos de paquetes sin instalar; no actualizar dependencias ni eliminar opcionales. Playwright y axe-core reservados PT0.5.6. Pendiente inventario local y compatibilidad exacta, selección y autorización de instalación. Sin cambios técnicos.

### PT0.5.5 — Inventario local verificado (2026-12-06)

Salida aportada por usuario: sincronización fast-forward a 15c55af51, árbol limpio, Node 22.23.5, npm 10.9.9, cuatro dependencias directas sin cambios, siete extraneous opcionales conservados. npm ls de herramientas de calidad devuelve empty; ejecutables Astro y Vite presentes, no check/tsc/eslint/prettier/vitest. Inventario PASS, sin instalación. Siguiente: consultar metadatos de registro npm (engines, peers, dependencies) de @astrojs/check, typescript, eslint, eslint-plugin-astro, typescript-eslint, prettier, prettier-plugin-astro, vitest y complementos estrictamente necesarios; contrastar Vite local. No elegir versiones por latest sin comprobar compatibilidad; no instalar ni actualizar. Playwright y axe-core reservados PT0.5.6.

### PT0.5.5 — Compatibilidad declarada de herramientas (2026-12-06)

Metadatos npm aportados por usuario: Vite 8.4.1 deduplicado bajo Astro 7.4.14. Candidatos @astrojs/check 0.9.12 (TS ^5 || ^6), eslint 10.16.0, @eslint/js 10.0.1, eslint-plugin-astro 3.2.3, typescript-eslint 8.74.0 (TS >=4.8.4 <6.1.0), prettier 3.10.2, prettier-plugin-astro 1.1.2, vitest 5.1.2 (Vite ^6.4 || ^7 || ^8). Node 22.23.5 satisface engines declarados de estos candidatos. TypeScript latest 7.0.2 incompatible con check y typescript-eslint; candidato TS 6.0.x pendiente versión exacta y engines. Vite existente satisface peer de Vitest; evaluar declaración directa exacta 8.4.1 si resolución/configuración lo requiere, sin actualizar. No incorporar peers opcionales sin necesidad; Playwright/axe-core reservados PT0.5.6. Compatibilidad declarada, no prueba de ejecución ni resolución transitiva. Pendiente consulta TS 6.0.x y requisitos transitivos relevantes, propuesta final y autorización de instalación. Árbol limpio según salida; ninguna instalación.

### PT0.5.5 — Selección propuesta de versiones exactas (2026-12-06)

Metadatos aportados: TS 6.0.2/6.0.3 y 5.9.2/5.9.3 requieren Node >=14.17; Language Server 2.17.3 requiere Prettier ^3 y plugin Astro >=0.11; Vite 8.4.1 admite Node actual. Compatibilidad declarada PASS, no ejecución. Propuesta nueve devDependencies exactas: @astrojs/check 0.9.12, typescript 6.0.3, eslint 10.16.0, @eslint/js 10.0.1, eslint-plugin-astro 3.2.3, typescript-eslint 8.74.0, prettier 3.10.2, prettier-plugin-astro 1.1.2, vitest 5.1.2. TS 5.9.3 alternativa si validación efectiva falla; TS7 excluido. No declarar Vite directamente salvo necesidad demostrada; preservar 8.4.1, cuatro dependencias actuales y siete opcionales. No añadir peers opcionales por defecto. Pendiente simulación de resolución npm sin instalación ni cambios en proyecto, revisión de efectos sobre lockfile y autorización expresa de instalación. PT0.5.5 3/8 actividades; selección aún propuesta. Árbol limpio según salida. No cambios técnicos.

### PT0.5.5 — Resolución conjunta temporal y selección (2026-12-06)

Salida aportada por usuario: simulación npm package-lock-only en directorio temporal con ignore-scripts y engine-strict satisfactoria; nueve devDependencies exactas según propuesta anterior. Cuatro dependencias directas, Vite 8.4.1 y siete opcionales conservan las doce versiones verificadas en lockfile temporal; árbol Git limpio. No se requiere declarar Vite directamente para resolver el conjunto. No se acredita conservación de todas las transitivas, auditoría de seguridad ni ejecución efectiva; verificar diferencias completas de lockfile y estado físico de opcionales en instalación controlada. Selección técnica PASS, PT0.5.5 4/8; autorización expresa pendiente para instalar exclusivamente nueve versiones propuestas, sin actualizar infraestructura, sin force/legacy-peer-deps ni eliminación manual de opcionales. Playwright y axe-core excluidos. Ninguna instalación en proyecto realizada.

### PT0.5.5 — Autorización expresa de instalación (2026-12-06)

Usuario aprueba las nueve devDependencies exactas seleccionadas y autoriza instalación controlada bajo condiciones de conservación de infraestructura y siete opcionales, sin force, legacy-peer-deps ni correcciones automáticas. PT0.5.5 5/8; instalación pendiente. Procedimiento supervisado local: sincronizar registro, comprobar árbol limpio, generar lockfile con package-lock-only, ignore-scripts y engine-strict, revisar diferencias y versiones preservadas antes de materializar instalación. No instalar Playwright/axe-core ni configurar herramientas todavía. No autorización de cambios adicionales ni publicación.

### PT0.5.5 — Instalación controlada, preparación PASS (2026-12-06)

Salida del usuario: sincronización a ff98542dc; npm package-lock-only con engine-strict completado en 7 s. package.json añade exclusivamente nueve devDependencies exactas autorizadas; lockfile añade 186 registros, elimina cero y modifica cero versiones existentes por ruta. Doce versiones protegidas PASS. Solo package.json y package-lock.json modificados localmente, sin commit. Comparación no acredita identidad de todos los metadatos ni seguridad. Siguiente: npm ci reproducible con engine-strict, verificar herramientas, opcionales físicos, build, auditoría sin fixes y estado Git; no configurar aún. PT0.5.5 5/8, sexta actividad en curso. No consolidar cambios técnicos antes de validación y autorización correspondiente.

### PT0.5.5 — Instalación física PASS (2026-12-06)

Salida usuario: npm ci engine-strict añadió 557 paquetes en 4 min; nueve devDependencies exactas presentes; Astro 7.4.14, TS 6.0.3, ESLint 10.16.0, Prettier 3.10.2, Vitest 5.1.2 ejecutables. Siete opcionales físicamente presentes con versiones preservadas; solo sharp-wasm32 y wasm-runtime aparecen extraneous en listado directo, causa no demostrada. Build PASS 14.42 s, dos páginas y Pagefind PASS; advertencias docs/i18n/site pendientes conocidas. npm audit cero vulnerabilidades notificadas. Solo package.json y package-lock.json modificados, sin commit. PT0.5.5.6 cerrado, 6/8 actividades; pendiente configuración y scripts, ejecución efectiva de analizadores y pruebas, consolidación autorizada. No sincronizar todavía mientras cambios locales pendientes. No modificar diseño ni instalar nuevas dependencias.

### PT0.5.5.7 — Diseño de configuración (2026-12-06)

Revisión remota de package.json histórico, tsconfig strict, .gitignore, Home, web/AGENTS y Technical Baseline. Propuesta: flat config ESLint ESM con reglas recomendadas JS/TS/Astro, Prettier con plugin Astro y estilo existente, Vitest entorno Node, scripts check/lint/format:check/format/test/test:watch/quality; preservar catálogo aprobado y diferir controles navegador, enlaces y específicos de SP a sus paquetes. No reformatear Home ni ocultar fallos; no usar passWithNoTests como aceptación de pruebas. Antes de escribir configuraciones comprobar exports reales de plugins instalados y diagnóstico Astro Check, inventario de archivos y estilo. Configuración pendiente, 6/8 actividades. No cambios técnicos adicionales ni nuevas dependencias.

### PT0.5.5 — Reconciliación documental previa a configuración (2026-12-06)

Usuario detecta que seguimiento no sustituye actualización de maestros. Reconciliados y releídos íntegramente: Technical Baseline 60b79a5, Work Packages 7b2c46b, Master Plan 2bdcb7c, Decision Register ddca58a, Acceptance Criteria 0c3ab77, Codex Workflow 4b06272. Estado vigente 6/8, versiones exactas y acta de instalación, autorización y aceptación parcial, configuración pendiente. Conservadas reglas históricas de CD1 y AGENTS sin cambios normativos; Initial Prompt no ejecutado. No cambios técnicos adicionales. Pendiente sincronización local supervisada y configuración/validación/consolidación. Revisar catálogo y AGENTS/Workflow al cerrar configuración efectiva.

### PT0.5.5.7 — Inspección inicial y configuración candidata (2026-12-06)

Astro Check inicial: 15 archivos, 0 errores, 0 warnings, 0 hints; advertencia de colección docs conocida. Exports locales confirman JS recommended, TS recommended, Astro flat/recommended y plugin Prettier Astro. Inventario 15 archivos fuente; tsconfig strict conservado; solo manifiesto y lockfile modificados. Configuración candidata: ESLint flat recommended JS/TS/Astro, Prettier plugin Astro dos espacios/comillas simples, Vitest Node, scripts check/lint/format:check/format/test/test:watch/quality; quality incluye build y no oculta ausencia de pruebas. No reformatear automáticamente ni crear pruebas artificiales. Validar configuración y diagnóstico antes de aceptación; 6/8 actividades, configuración en curso. Sin nuevas dependencias ni consolidación técnica.

### PT0.5.5.7 — Configuración candidata incorporada localmente (2026-12-06)

Usuario confirma siete scripts nuevos y cuatro originales preservados. Archivos locales nuevos eslint.config.mjs, .prettierrc.mjs, .prettierignore, vitest.config.ts; modificados package.json y package-lock.json exclusivamente. git diff --check sin salida para archivos seguidos; no cubre archivos nuevos. Configuración candidata incorporada, aún no aceptada: comprobar contenido y ejecutar check, lint, format:check, test y build por separado, sin escrituras automáticas. Ausencia de pruebas no equivale a PASS. Script quality secuencial pendiente de validación. PT0.5.5 6/8; no consolidación ni cambios normativos AGENTS hasta verificar configuración. Mantener cambios locales y no sincronizar aún.

### PT0.5.5.7 — Diagnóstico efectivo de herramientas (2026-12-06)

Salida local: Astro Check 17 archivos, 0 errores/warnings/hints, exit 0; ESLint exit 0; Prettier exit 1 por 14 archivos (12 Astro, tokens.css, web/AGENTS.md); Vitest arranca 5.1.2, sin pruebas, exit 1; build exit 0, 11 s, dos páginas y Pagefind, advertencias conocidas; git diff --check exit 0 limitado a archivos seguidos. Seis archivos técnicos previstos, sin cambios fuente. No se recibió el texto de eslint.config.mjs en la salida aportada; verificar contenido antes de cierre. Quality no aceptado ni ejecutado conjuntamente. Propuesta pendiente de aprobación: limitar formato automático a archivos técnicos y proteger documentos normativos/editoriales; normalización inicial controlada de 13 archivos fuente con revisión de diff y regresión; identificar prueba unitaria de requisito real sin refactorización innecesaria, o mantener ausencia de pruebas explícita. No passWithNoTests ni pruebas artificiales. No ejecutar formato ni modificar AGENTS aún. PT0.5.5 6/8, configuración en curso; no consolidación técnica.

### PT0.5.5.7 — Resolución autorizada (2026-12-06)

Usuario aprueba proteger documentación normativa/editorial del formato automático, limitar scripts a archivos técnicos, normalizar controladamente los 13 archivos fuente señalados por Prettier, preservar contenido/diseño/comportamiento Home, identificar requisitos unitarios reales sin pruebas artificiales ni refactorización innecesaria, mantener exigencia quality y no instalar dependencias adicionales. Primero previsualizar diff de formato sin escribir fuentes y comprobar configuración ESLint; después aplicar únicamente cambios revisados y validar regresión. Vitest sin pruebas no es PASS; si no hay requisito adecuado mantener pendiente explícito. PT0.5.5 6/8; configuración en curso, sin consolidación técnica autorizada. Actualizar AGENTS y texto normativo Workflow conjuntamente tras verificar reglas efectivas.

### PT0.5.5.7 — Revisión previa de formato (2026-12-06)

Protección documental y scripts técnicos confirmados; ESLint config coincide con candidata. Diff previo de 13 fuentes revisado: cambios principalmente espacios, saltos, comillas, hexadecimal equivalente y puntuación sintáctica. Riesgo de espacio entre TG y CV en Header/Footer al separar spans contiguos; preservar marcado mediante excepción localizada de Prettier y verificar salida y visualmente antes de aceptar. No aplicar formato global aún. 6/8 actividades; fuentes sin cambios según estado local. Pendiente normalización y regresión, Vitest y consolidación.

### PT0.5.5.7 — Protección localizada del wordmark PASS (2026-12-06)

Salida local confirma una directiva prettier-ignore por wordmark en Header y Footer; previsualización conserva spans TG/CV contiguos y diff únicamente añade los dos comentarios. No acredita todavía equivalencia visual en navegador. Autorizada normalización de los 13 archivos fuente previamente revisados, sin formato global ni cambios documentales locales. Comparar build antes/después, revisar diff, comprobar check/lint/formato y regresión visual desktop/tablet/móvil. Pendientes Vitest, quality y consolidación; 6/8 actividades. No sincronizar mientras cambios locales pendientes.

### PT0.5.5.7 — Normalización controlada PASS (2026-12-06)

Usuario confirma formato de 13 fuentes revisadas, Astro Check 17 archivos sin errores/warnings/hints, ESLint y Prettier PASS, builds 10.53 y 10.48 s, dos páginas y Pagefind, advertencias conocidas. diff -qr entre referencia /tmp/tgcv-format-baseline.adwF5n/dist y dist sin diferencias reportadas; evidencia de equivalencia de artefactos, no prueba visual ejecutada ni benchmark. git diff --check sin incidencias en archivos seguidos; 15 modificados y 4 nuevos previstos, documentación local intacta. Conservar referencia hasta cierre. Pendiente comprobación visual breve, identificación de requisito unitario real, Vitest, aggregate y reglas operativas/consolidación. 6/8 actividades, sin autorización de commit técnico ni publicación.

### PT0.5.5.7 — Confirmación visual y cierre de formato (2026-12-06)

Usuario confirma que Home se ve bien en escritorio 1440×900, tableta 768×1024 y móvil 390×844. Evidencia declarada por usuario, sin capturas ni comprobación independiente de interacción del menú. Junto con diff de builds sin diferencias, se acepta normalización y Prettier. Pendiente Vitest: evaluar requisito real de selección de enlaces sociales, sin dependencias ni pruebas artificiales; después control conjunto y reglas operativas. PT0.5.5 6/8, no consolidación técnica autorizada.

### PT0.5.5.7 — Extracción funcional y pruebas unitarias autorizadas (2026-12-06)

Usuario aprueba extracción mínima de selección de canales de SocialLinks.astro a src/lib/social-links.ts y ocho pruebas en src/lib/social-links.test.ts: ausencia en producción, placeholders en desarrollo, HTTPS, vacío, HTTP, espacios, mezcla y canales activos en desarrollo. Preservar regex y comportamiento existente, tipos, orden, marcado, estilos y condiciones de publicación; sin dependencias adicionales. Validar ocho pruebas, check/lint/formato/build y equivalencia con referencia de artefactos anterior. No constituye validación completa de URL ni de interacción DOM. Pendiente ejecución local y aceptación; PT0.5.5 6/8. Sin autorización de commit técnico ni publicación.

### PT0.5.5.7 — Vitest y control conjunto PASS (2026-12-06)

Salida local: ocho pruebas superadas en ejecución independiente (2.02 s) y conjunta (1.51 s); Astro Check 19 archivos 0/0/0; ESLint, Prettier, quality y build PASS (9.58 s, dos páginas, Pagefind, advertencias conocidas). diff -qr frente a /tmp/tgcv-format-baseline.adwF5n/dist sin diferencias reportadas; git diff --check limpio en archivos seguidos. Pendiente revisar nuevos archivos, reconciliar nombre del agregado con catálogo normativo, reglas operativas y AGENTS, checkpoint y consolidación supervisada. PT0.5.5 6/8 hasta cierre de configuración. No autorización de commit técnico ni publicación.

### PT0.5.5.7 — Reconciliación de comandos (2026-12-06)

Catálogo 7.4.4 revisado directamente: validate es nombre aprobado. Se indica renombrar quality sin alterar cadena estricta check/lint/format:check/test/build y repetir validación y comparación exacta de dist; recuperar configuraciones y pruebas locales para revisión. Ejecución pendiente de salida del usuario. No commit técnico, sincronización ni publicación autorizados.

### PT0.5.5.7 — Validate y revisión de configuraciones PASS (2026-12-06)

Usuario aporta scripts y contenido completo de ESLint, Prettier, exclusiones, Vitest, módulo y ocho pruebas; revisión favorable. validate sustituye quality, cadena estricta 5/5 PASS; Astro Check 19 archivos 0/0/0, Vitest 8/8 en 1.59 s, build 9.37 s dos páginas y Pagefind, advertencias conocidas; diff -qr estricto sin diferencias frente a referencia; git diff --check limpio en seguidos. Pendiente comprobar watch, revisar inventario de nuevos archivos y reglas permanentes AGENTS/Workflow, consolidación supervisada. No commit técnico autorizado. PT0.5.5 6/8.

### PT0.5.5.7 — Comprobaciones finales y reglas permanentes (2026-12-06)

Usuario confirma Vitest interactivo. Inventario local: seis archivos nuevos previstos y catorce modificados; coherencia de dependencias directas entre manifiesto y lockfile PASS; git diff --check sin salida para archivos seguidos. npm explain identifica dos paquetes extraneous (@img/sharp-wasm32 0.35.6 y @napi-rs/wasm-runtime 1.2.7), y una dependencia transitiva legítima @napi-rs/wasm-runtime 1.2.4 de Astro Check. Conservar opcionales y lockfile conforme a AGENTS §12; causa exacta no demostrada, reproducibilidad mediante instalación limpia pendiente de autorización. No instalar ni eliminar dependencias.

Usuario autoriza actualización documental en strategy/tgcv-web-master. web/AGENTS.md §14 actualizado y releído íntegramente: commit 75772318eca89ba7309b03abf140dfb7a8bf60a7, blob 520f446eb82c3be3737a593e85b8d43452ed914d; coincide con la actualización previa en rama CD1 cdb1a0268388d96521ffcbd1d3a1a15fba5ff97d. AGENTS raíz preservado. Codex Workflow reconciliado, bloque operativo español trasladado antes de los textos completos ingleses; commit 2be3e4766597ae327b0efcbb324d03db2f419e3a, relectura exacta y correspondencia web AGENTS PASS. PT0.5.5.7 completada, 7/8 actividades (87,5 %); pendiente PT0.5.5.8 consolidación técnica supervisada, revisión de cambios y autorización expresa de commit/push y sincronización local. No se ha realizado commit técnico, sincronización, ejecución Codex ni publicación; no iniciar otros paquetes.


### PT0.5.5.8 — Acta de cierre (2026-12-06)

Usuario autoriza commit y push técnico y posterior reconciliación documental. Fast-forward local de 58 commits documentales sin solapamiento; validación final local 5/5, Astro Check 19 archivos 0/0/0, Vitest 8/8, build 9,78 s, Pagefind PASS; advertencias docs/i18n/site conocidas. Inventario definitivo 15 modificados y 6 nuevos (rectifica recuento previo), 2913 inserciones y 269 eliminaciones. Identidad Git configurada localmente tras primer intento fallido; commit y push satisfactorios, árbol limpio y 0/0 según salida del usuario. GitHub confirma cabecera técnica 2c704ccb7d7da6cd5127b9bd38d9261f2aa55900, 21 rutas y catálogo package.json coherente con AGENTS. No se repitieron pruebas remotamente. Reconciliación y relectura exacta: Technical Baseline 29be9947, Work Packages 69db1d7f, Acceptance Criteria 1787393b, Master Plan b8026e6e, Decision Register 263e0b74, Workflow 617336af. web/AGENTS.md §13 preservado: scripts de servidor pendientes; §14 ya vigente. PT0.5.5 cerrado 8/8; PT0.5 5/8. Instalación limpia final no repetida, dos extraneous residuales preservados, validación integral navegador/accesibilidad y Codex pendientes. Sincronización local de documentación de cierre pendiente. PT0.5.6 no autorizado todavía.


### PT0.5.6 — Inicio autorizado y definición de alcance (2026-12-06)

Dirección aprueba el desglose y planteamiento general, autorizando iniciar PT0.5.6.1. Base sincronizada localmente según salida del usuario: df83cabd2, siete commits exclusivamente documentales, fast-forward, árbol limpio, divergencia 0/0. Objetivo: capacidad reutilizable de validación funcional, visual y accesibilidad mediante Playwright y axe-core, preservando Vitest y controles existentes. Desglose aprobado: .1 alcance y criterios; .2 inventario de navegadores y entorno; .3 compatibilidad y selección; .4 autorización e instalación controlada; .5 configuración y comandos; .6 pruebas funcionales y responsive; .7 accesibilidad y evaluación; .8 consolidación técnica y documental. Criterios generales aprobados: escritorio/tableta/móvil, navegación y menús, teclado y foco, objetivo WCAG 2.2 AA, desbordamientos horizontales, reproducibilidad y requisitos reales, sin supresión injustificada de errores. Automatización no acredita conformidad WCAG completa. Home existente como referencia, sin rediseño; PT0.6 conserva aceptación y línea base visual. No instalar herramientas ni seleccionar versiones todavía. PT0.5.6.1 en curso; criterios específicos y procedimiento pendientes de definición.


### PT0.5.6.1 — Alcance y criterios específicos aprobados (2026-12-06)

Dirección aprueba criterios específicos y dimensiones: escritorio 1440×900, tableta 768×1024, móvil 390×844 CSS px. Controles: carga Home y respuesta HTTP satisfactoria; navegación y enlaces implementados (no exigir destinos todavía pendientes); apertura/cierre de desplegables; ausencia de desbordamiento horizontal; navegación, activación y foco por teclado; evaluación automatizada con objetivo WCAG 2.2 AA sin afirmar conformidad integral; preservación de diseño y comportamiento aprobados; reproducibilidad mediante scripts npm. Mantener separación Vitest, Playwright, axe-core y revisión manual. No establecer capturas permanentes de regresión visual hasta PT0.6. PT0.5.6.1 cerrado, 1/8 (12,5 %). Siguiente actividad prevista: PT0.5.6.2 inventario de navegadores y entorno, exclusivamente diagnóstico sin instalación ni modificación técnica. No se autoriza selección definitiva de versiones ni instalación.


### PT0.5.6.2 — Inventario local (2026-12-06)

PASS según salida de diagnóstico aportada por dirección: Ubuntu 24.04.5 LTS x86_64, Node 22.23.5, npm 10.9.9, 8 CPU, RAM 7,7 GiB (7,1 disponibles), swap 2 GiB, espacio libre /mnt/c 181 GB y raíz WSL 947 GB. No se detectan navegadores en PATH WSL, dependencias Playwright/axe-core en npm ls ni caché Playwright en ruta consultada; no implica ausencia de navegadores Windows. Git local limpio en df83cabd2, upstream local coincidente; commits documentales posteriores pendientes de fetch y sincronización. Recursos suficientes para selección, compatibilidad específica y bibliotecas de sistema pendientes de comprobación. Sin instalaciones ni cambios técnicos. PT0.5.6.2 cerrado, 2/8 (25 %); siguiente PT0.5.6.3 compatibilidad y selección, sin instalación hasta autorización expresa.


### PT0.5.6.3 — Compatibilidad declarada (2026-12-06)

Metadatos npm aportados por dirección: @playwright/test 1.65.2 (Node >=20), playwright y playwright-core 1.65.2 (Node >=20), @axe-core/playwright 4.14.1 (Node >=22.12.0, dependencia axe-core ~4.14.1, peer playwright-core >=1.0.0), axe-core 4.14.1 (Node >=4). Compatibilidad declarada PASS con Node 22.23.5. Candidatas directas exactas @playwright/test 1.65.2 y @axe-core/playwright 4.14.1; selección definitiva pendiente de resolución conjunta temporal, requisitos de sistema y aprobación. Sin instalación; árbol local limpio según salida. PT0.5.6 permanece 2/8 (25 %).


### PT0.5.6.3 — Resolución conjunta temporal (2026-12-06)

PASS según salida aportada por dirección: npm package-lock-only, ignore-scripts, engine-strict y strict-peer-deps en copia temporal. Cinco registros añadidos: @playwright/test, playwright y playwright-core 1.65.2; @axe-core/playwright y axe-core 4.14.1. Cero registros eliminados y cero versiones existentes modificadas por ruta; árbol Git original limpio. Candidatas directas exactas @playwright/test 1.65.2 y @axe-core/playwright 4.14.1; requisitos de sistema y aprobación definitiva pendientes. No se han instalado paquetes ni navegadores. PT0.5.6 2/8 (25 %).


### PT0.5.6.3 — Inventario preliminar de bibliotecas (2026-12-06)

Salida aportada por dirección: 21/24 paquetes consultados detectados; no detectados libgtk-4-1, libgstreamer-plugins-base1.0-0 y fonts-noto-color-emoji. DISPLAY=:0 y WAYLAND_DISPLAY=wayland-0 definidos; funcionamiento headed no probado. Inventario orientativo, no exhaustivo ni prueba de requisitos efectivos. Propuesta definitiva pendiente de aprobación: @playwright/test 1.65.2 y @axe-core/playwright 4.14.1 exactos; Chromium, Firefox y WebKit, headless habitual y headed cuando proceda. No instalar individualmente paquetes ausentes; determinar requisitos exactos mediante Playwright y solicitar autorización separada para cambios de sistema. Sin instalación ni cambios técnicos. PT0.5.6 2/8 (25 %), .3 pendiente de aprobación.


### PT0.5.6.3 — Selección aprobada y cierre (2026-12-06)

Dirección aprueba @playwright/test 1.65.2 y @axe-core/playwright 4.14.1 como devDependencies exactas; Chromium, Firefox y WebKit; headless habitual, headed cuando proceda. Resolución temporal estricta PASS: cinco registros añadidos, cero eliminados y cero versiones existentes modificadas. Inventario preliminar 21/24 presentes; requisitos efectivos y arranque pendientes. PT0.5.6.3 cerrado; PT0.5.6 3/8 (37,5 %). PT0.5.6.4 autorizado: sincronizar documentación, preparar y verificar manifest y lockfile, npm ci, consultar requisitos efectivos, solicitar autorización separada para paquetes Ubuntu, instalar navegadores, verificar arranque de tres motores y ejecutar npm run validate. No sudo ni cambios de sistema sin autorización específica; preservar versiones existentes, diseño y comportamiento Home. No se ha instalado nada todavía.


### PT0.5.6.4 — Instalación npm reproducible (2026-12-06)

Evidencia aportada por dirección: sincronización fast-forward df83cabd2..4e8d02bbe, 15 commits, cinco documentos, divergencia 0/0 y árbol limpio. Preparación manifest/lock PASS: dos devDependencies exactas, cinco registros nuevos, cero eliminados o versiones modificadas, 75 inserciones en dos archivos. npm ci engine-strict, strict-peer-deps, include=optional y PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1 PASS: 562 paquetes, 4 min; SHA256 package.json 93e547b403fbff8819c1a037ae064a1bd8370aacf4a755f5a51473a1255b2647 y package-lock.json ffaa80f809daa5b58f1c83402fb18488af12c5f6bbc8eac1424b376acbd68da8 idénticos antes/después. Playwright 1.65.2, axe-core 4.14.1, core deduplicado; dependencias directas previas preservadas. Reaparecen extraneous @img/sharp-wasm32 0.35.6 y @napi-rs/wasm-runtime 1.2.7; causa no demostrada, no eliminar manualmente. Solo manifest/lock modificados localmente, sin commit técnico. Siguiente: diagnóstico efectivo de requisitos de navegadores sin sudo ni instalación de sistema. PT0.5.6.4 en curso, 3/8 pasos; PT0.5.6 3/8 (37,5 %). Validación integrada y arranque pendientes.


### PT0.5.6.4 — Diagnóstico efectivo de navegadores (2026-12-06)

Evidencia local aportada por dirección: Playwright 1.65.2 install-deps --dry-run informa 130 paquetes pendientes (incluye paquetes ya instalados con actualizaciones disponibles; no equivale a 130 altas). install --dry-run chromium firefox webkit exit 0: Chrome for Testing y Headless Shell 159.0.8154.6 rev1255, Firefox 159.0 rev1572, WebKit 27.2 rev2388, FFmpeg rev1013; caché ~/.cache/ms-playwright, fuera del repositorio. dpkg --audit sin salida; apt list --upgradable muestra actualizaciones generales pendientes. Solo manifest/lock modificados localmente. Diagnóstico de herramientas completado, pendiente revisar simulación APT detallada de altas, actualizaciones y bajas antes de autorización específica de sistema. No actualización general Ubuntu, no sudo ni instalación de navegadores todavía. PT0.5.6.4 en curso; PT0.5.6 3/8 (37,5 %).


### PT0.5.6.4 — Evaluación APT previa a autorización (2026-12-06)

Simulación directa APT de los 130 paquetes recuperados de la interfaz pública Playwright install-deps --dry-run, con --no-install-recommends --no-remove: 118 nuevas instalaciones, 12 actualizaciones (4 GLib y 8 Mesa), 0 eliminaciones, 29 no actualizados; sin conflictos reportados. Git solo manifest/lock modificados. Diagnósticos previos DEBUG sin detalle adicional y ruta interna nativeDeps.js inexistente, corregidos sin cambios de sistema. Simulación no equivale a ejecución ni garantiza estado futuro; propuesta de instalación limitada a la lista evaluada, sin actualización general ni eliminaciones, con nueva simulación previa y autorización expresa de dirección pendiente. PT0.5.6.4 4/8 pasos (50 %), PT0.5.6 3/8 (37,5 %). No sudo ejecutado ni navegadores instalados.


### PT0.5.6.4 — Autorización específica de dependencias Ubuntu (2026-12-06)

Dirección autoriza expresamente la instalación de los 118 paquetes nuevos y actualización de los 12 existentes (4 GLib, 8 Mesa) evaluados en la simulación APT, sin eliminaciones, sin actualización general ni recomendados adicionales. Repetir simulación inmediatamente antes de ejecutar; detener si cambia el conjunto previsto. sudo exclusivamente para esta operación APT directa; verificar después mediante dpkg y Playwright. Autorización no equivale a ejecución; paso 5 en curso, 4/8 completados. Rama strategy/tgcv-web-master; sin cambios adicionales de código autorizados.


### PT0.5.6.4 — Paso 5 cerrado: dependencias de sistema (2026-12-06)

Evidencia local aportada por dirección tras instalación autorizada: dpkg --audit sin salida; Playwright install-deps --dry-run confirma `All system dependencies are installed.`; Git en strategy/tgcv-web-master con solo package.json y package-lock.json modificados. PASS de controles posteriores; no se aportó registro completo de transacción APT, por lo que las cantidades efectivas no se verifican independientemente (plan autorizado: 118 altas, 12 actualizaciones, 0 bajas). Paso 5 cerrado, 5/8 (62,5 %) de PT0.5.6.4; siguiente paso 6: descargar Chromium, Firefox y WebKit mediante Playwright 1.65.2 sin sudo ni --with-deps. PT0.5.6 3/8; PT0.5 5/8. No se declara operacionalización completa.


### PT0.5.6.4 — Paso 6: descarga de navegadores y discrepancia Git (2026-12-06)

Salida local: Playwright 1.65.2, Chromium y Headless Shell rev1255, Firefox rev1572, WebKit rev2388, FFmpeg rev1013, caché /home/pedri/.cache/ms-playwright de 1,3 GB. Descarga confirmada; arranque pendiente. Estado Git ahora solo muestra package-lock.json modificado, a diferencia del checkpoint anterior que mostraba también package.json. Causa no determinada; verificar manifiesto, hashes, HEAD e índice sin modificar archivos antes de cerrar paso 6. Se mantienen 5/8 pasos cerrados; no avanzar a prueba de motores hasta reconciliar discrepancia.


### PT0.5.6.4 — Paso 6 cerrado: navegadores descargados (2026-12-06)

Dirección aporta salida corregida: Playwright 1.65.2, Chromium y Headless Shell 1255, Firefox 1572, WebKit 2388, FFmpeg 1013; caché 1,3 GB. Git muestra ambos archivos esperados package.json y package-lock.json modificados; discrepancia anterior de salida desaparece, causa no determinada. Descarga PASS; integridad SHA256 y arranque real pendientes del paso 7. Paso 6 cerrado, 6/8 (75 %); PT0.5.6 3/8 y PT0.5 5/8. Sin operacionalización completa.


### PT0.5.6.4 — Paso 7 cerrado: verificación efectiva de motores (2026-12-06)

Evidencia local aportada: SHA256 de package.json y package-lock.json coinciden con checkpoint npm ci; @playwright/test 1.65.2 y @axe-core/playwright 4.14.1 instalados. Arranque headless, contenido HTML y JavaScript PASS 3/3: Chromium 159.0.8154.6 (587 ms), Firefox 159.0 (3014 ms), WebKit 27.2 (953 ms). Tiempos informativos, no benchmark. git diff --check PASS; solo manifest y lock modificados. Integridad confirmada; causa de salida Git incompleta anterior no determinada. Paso 7 cerrado, 7/8 (87,5 %); siguiente paso 8 npm run validate para regresión. PT0.5.6 3/8 y PT0.5 5/8. No se han ejecutado pruebas funcionales Home ni auditoría axe; no se declara operacionalización completa.


### Refuerzo de CD1-PERSIST-001 (2026-12-06)

Al finalizar cada actividad o paso operativo, identificar todos los maestros e instrucciones afectados y actualizar sus secciones correspondientes con decisiones aprobadas, requisitos, procedimientos y resultados verificados. Development Progress es registro cronológico y punto de continuidad, no sustituto de los maestros. Distinguir estados propuestos, aprobados, implementados, verificados y pendientes. Persistir y verificar en GitHub los documentos afectados antes de declarar cerrada la actividad; informar de bloqueos de autorización o escritura. Mantener los documentos progresivamente, sin aplazar actualizaciones necesarias al cierre del paquete. La consolidación final verifica coherencia, no sustituye mantenimiento continuo. Evitar duplicaciones y preservar la función de cada documento. Mantener los límites de autorización vigentes.

Actualizados y releídos exactamente: AGENTS.md 77139dd25f826ba39db20f34bbf3fc8d7355469c; web/AGENTS.md 2564f8fb17566d8e8f978303d09841921d8e69f0; 06_WEB/development/TGCV_WEB_CODEX_WORKFLOW.md 98680fe222161b3be4dfd9405e4cf7eea0dfe13e; 06_WEB/development/TGCV_WEB_DEVELOPMENT_DECISION_REGISTER.md 2013212e748394ae9e9d5c219de1afbf82a8d0aa. Referencias AGENTS completas sincronizadas en Workflow. Pendiente reconciliar maestros técnicos de PT0.5.6.4; no se declara cierre. Sin cambios de código ni publicación.


### PT0.5.6.4 — Paso 8 verificado (2026-12-06)

npm run validate 5/5 PASS; Astro Check 19 archivos 0/0/0, ESLint y Prettier PASS, Vitest 8/8 (1,68 s), build 9,67 s, dos páginas y Pagefind. Avisos docs/i18n/site conocidos. SHA256 2/2 PASS; git diff --check PASS; dos archivos, 75 inserciones. Maestros reconciliados y releídos: TECHNICAL_BASELINE 60eb2a3695dd730cfe233405783682a7784aae94; WORK_PACKAGES c0f2cce8e1601d9dae9d9e5c80412cf6330c5258; ACCEPTANCE_CRITERIA 42866983e7eb8dd165bd32ba4ad99398fc9a020a; CODEX_WORKFLOW abefdeb81a8d4cb72867a5f2574e7e8245a0adea. 8/8 pasos técnicos; cierre formal pendiente de consolidación técnica autorizada y sincronización. No pruebas Home ni axe ejecutadas.


### PT0.5.6.4 — Consolidación y cierre (2026-12-06)

Dirección autorizó expresamente commit/push y sincronización. Commit técnico e710bbc7ef531e45f2dfb67fae8af93d1249311b verificado directamente en GitHub: únicamente web/package.json y web/package-lock.json, 75 inserciones según salida local y diff remoto, dos devDependencies exactas y cinco registros nuevos; sin cambios de scripts ni versiones previas. Rebase sin conflictos, hashes 2/2, árbol limpio y divergencia 0/0 en el checkpoint técnico aportado. PT0.5.6.4 cerrado técnicamente; PT0.5.6 4/8 (50 %), PT0.5 5/8 (62,5 %). Siguiente .5 configuración, previa sincronización de estos cierres documentales. No se acredita aún prueba Home, axe ni operacionalización integral. Maestros verificados: TECHNICAL_BASELINE ceecf49b3d629329fdbe7fd7138e5422177fdd40; WORK_PACKAGES b4094e6141fb9c50d38c11c00a0a3934a44fb900; ACCEPTANCE_CRITERIA bda6be3ffc7c65d92229ae3be4bd7eb7c84fa6ca; CODEX_WORKFLOW 787541029c94cd4285cc4a5b6e4eb17de0181d76; DEVELOPMENT_DECISION_REGISTER 873d4c8b3ac88ac699792ae072c9e09b964a658d


### PT0.5.6.5 — Configuración aprobada (2026-12-06)

Dirección aprueba arquitectura y secuencia PT0.5.6.5: tests/e2e y tests/a11y separados de Vitest; configuración compartida playwright.config.ts; matriz Chromium, Firefox y WebKit × escritorio 1440×900, tableta 768×1024, móvil 390×844 CSS px (9 combinaciones). Servidor gestionado por Playwright independiente del habitual; headless, ejecución serial inicial, cero reintentos, capturas y trazas en fallo, informes terminal y HTML local, artefactos excluidos de Git. Objetivo WCAG 2.2 AA sin certificación integral. Mantener npm run validate sin cambios; añadir test:e2e y test:a11y; evitar descubrimiento cruzado Vitest/Playwright. Sin referencias visuales permanentes hasta PT0.6. Secuencia: aprobación, configuración Playwright, separación de ámbitos, exclusiones, scripts, verificación y consolidación autorizada. Estado aprobado, no implementado. Sincronización local anterior verificada por salida aportada: a8b900376, seis commits documentales, 0/0. Referencias de aprobación: TECHNICAL_BASELINE 8981a5750eb9d82800f08977ec5f477276d4bf62; WORK_PACKAGES 3626cb3be12e88b916c26946539724b27b45dc39; ACCEPTANCE_CRITERIA 280cb773212f28b185e8dd59f5e32dde036b4742; CODEX_WORKFLOW 89fabe13bf30572722d038782199e034f953d8dd; DEVELOPMENT_DECISION_REGISTER 66a589f5f7ed3dcf5ec869ce001ee290b7fabb60


### PT0.5.6.5 — Comprobación previa a configuración (2026-12-06)

Salida local: seis commits documentales sincronizados mediante fast-forward, HEAD 99c9b51f4, árbol limpio, divergencia 0/0. Astro con Starlight, TypeScript strict, Playwright 1.65.2, sin configuración Playwright previa. Puertos 4321 y 4322 sin escucha en la comprobación. Propuesta de implementación: servidor preview de build de producción en loopback 127.0.0.1:4322, sin reutilizar servidores existentes; pendiente creación y validación. Paso 1/7 cerrado; paso 2 en curso. Sin cambios técnicos todavía.


### PT0.5.6.5 — Paso 2: configuración local (2026-12-06)

Salida local confirma creación de playwright.config.ts, matriz 9 proyectos, parámetros aprobados y preview de producción loopback 4322, timeout 30/120 s, forbidOnly; ESLint y Prettier PASS. Solo archivo nuevo sin seguimiento. Paso 2 de configuración estática cerrado, 2/7 (28,6 %); siguiente separación Vitest/Playwright. Arranque efectivo, descubrimiento y regresión pendientes paso 6; sin commit técnico. Maestros actualizados y verificados: TECHNICAL_BASELINE 4291f08c3a9542c08b1b5efb1b1c4ba58a4c6cb4; WORK_PACKAGES 91da23907bc387138b7b12900b18088616c33fff; CODEX_WORKFLOW 47dfd34b90e350d91ffdf7c413aa130da54fb87f


### PT0.5.6.5 — Paso 3: separación de ámbitos (2026-12-06)

Paso 3 cerrado, 3/7 (42,9 %). Diff Vitest confirma import configDefaults y dos exclusiones, sin otros cambios. ESLint/Prettier PASS, Vitest 8/8 en 1,53 s, git diff --check PASS. Solo vitest.config.ts modificado y playwright.config.ts nuevo. Siguiente paso 4 exclusiones de artefactos. Sin commit técnico. Maestros verificados: TECHNICAL_BASELINE a3d993fc6ce83c8941a7882d218270bec7aeef69; WORK_PACKAGES 658c8571787a471761d4781a6567a3dafbe84983; CODEX_WORKFLOW 61e4a7349c0053a269e9de4cbfc28a306eaaf290


### PT0.5.6.5 — Paso 4: exclusiones de artefactos (2026-12-06)

Paso 4 cerrado, 4/7 (57,1 %). Salida local confirma .gitignore con dos exclusiones nuevas; Prettier y ESLint ya conformes. git check-ignore 4/4 y diff --check PASS. Cambios locales exclusivamente .gitignore, vitest.config.ts y playwright.config.ts nuevo. Siguiente paso 5 scripts npm; sin commit técnico. Maestros verificados: TECHNICAL_BASELINE 24fe6229711ba7813fbc4b0c586ded7d5401bc6f; WORK_PACKAGES c7f8519d7898b940e1ad1abac817b72b540ea919; CODEX_WORKFLOW 1d88cce6feefb57e1aeca65e2ed8b2e03ab360cc


### PT0.5.6.5 — Paso 5: scripts npm (2026-12-06)

Paso 5 cerrado, 5/7 (71,4 %). Salida local confirma catálogo 13 scripts, dos adiciones exactas, Prettier y SHA256 lockfile PASS, diff --check PASS. Cuatro archivos técnicos locales: .gitignore, package.json, vitest.config.ts y playwright.config.ts nuevo. Siguiente paso 6 verificación y regresión. Sin commit técnico. Maestros verificados: TECHNICAL_BASELINE 08cb2241982ced5d0ca54ac38355e1024fb9e4ed; WORK_PACKAGES 7219af67f0fd6a2af030927056f14ade76c25b79; CODEX_WORKFLOW e7075b56f869bdab60199df5da4460ee340fe00c


### PT0.5.6.5 — Control 6.1: regresión integrada (2026-12-06)

Salida local npm run validate 5/5 PASS: Astro Check 20 archivos, 0 errores/advertencias/hints; ESLint y Prettier PASS; Vitest 8/8 en 1,56 s; build 2 páginas en 9,89 s; Pagefind 2 HTML. Avisos conocidos docs/i18n/site no bloqueantes para este alcance. Control 6.1 cerrado; 6.2 configuración y descubrimiento y 6.3 servidor Preview pendientes. PT0.5.6.5 permanece 5/7 (71,4 %). No acredita pruebas funcionales ni accesibilidad.


### PT0.5.6.5 — Control 6.2: configuración y descubrimiento (2026-12-06)

Salida local Playwright 1.65.2: carga de configuración y reconocimiento de nueve proyectos PASS; ambos ámbitos tests/e2e/ y tests/a11y/ con --list devuelven 0 pruebas y código 1 No tests found, esperado sin pruebas implementadas. No se acredita ejecución de proyectos ni aislamiento efectivo con pruebas reales. Git diff --check PASS; cuatro archivos técnicos previstos. Control 6.2 cerrado; siguiente 6.3 comprobación independiente del servidor Preview, gestión automática Playwright pendiente de pruebas reales. PT0.5.6.5 5/7 (71,4 %).


### PT0.5.6.5 — Control 6.3 y cierre de verificación (2026-12-06)

Control 6.3: salida local Astro Preview 7.4.14 listo en 84 ms, loopback 4322, HTTP 200; Chromium 159.0.8154.6, Firefox 159.0 y WebKit 27.2 conectividad HTTP 200 3/3 PASS. Cierre y liberación de puerto PASS, diff --check PASS, cuatro archivos técnicos previstos. Paso 6 cerrado: regresión integrada 5/5, reconocimiento proyectos 9/9, conectividad 3/3. PT0.5.6.5 6/7 (85,7 %); siguiente consolidación técnica y documental previa autorización de commit/push. No acredita gestión automática del servidor por Playwright, ejecución de matriz, aislamiento efectivo con pruebas reales, aceptación funcional, visual ni accesibilidad. Estos controles quedan pendientes en actividades correspondientes.


### PT0.5.6.5 — Consolidación técnica (2026-12-06)

Configuración técnica consolidada en e2c4b68b2745c6893740cb6082d2aa964fbba0f3, verificado directamente en GitHub: cuatro archivos previstos, scripts separados, validate intacto, matriz de nueve proyectos y exclusiones. Salida local: 55 inserciones/1 eliminación, lockfile intacto, hashes 4/4, rebase sin conflictos, push y divergencia 0/0. Configuración y conectividad verificadas; ejecución real de pruebas, aislamiento efectivo y gestión automática del servidor pendientes de PT0.5.6.6/.7. No acredita aceptación visual ni WCAG. Siguiente sincronización documental antes de iniciar PT0.5.6.6.


### PT0.5.6.5 — Consolidación técnica (2026-12-06)

Commit autorizado e2c4b68b2745c6893740cb6082d2aa964fbba0f3 verificado directamente: cuatro archivos previstos, 55 inserciones/1 eliminación según salida local, lockfile intacto, hashes 4/4, rebase sin conflictos, divergencia 0/0. AGENTS web y copia Workflow sincronizados; maestros reconciliados: AGENTS 23c037c6, Workflow c941b545, Baseline 0c1ad380, Work Packages 16fedc8e, Acceptance e572a6f1, Decision Register 67ed542f. Pendiente sincronización local y cierre formal. Pruebas reales, aislamiento efectivo y gestión automática servidor pendientes .6/.7; no acredita aceptación visual ni WCAG.


### PT0.5.6.5 — Cierre formal (2026-12-06)

Sincronización local acreditada por salida aportada: fast-forward e2c4b68b2..f3f5328cf, siete documentos/instrucciones, árbol limpio, divergencia 0/0. Commit técnico e2c4b68b2745c6893740cb6082d2aa964fbba0f3 y reconciliación documental verificados. PT0.5.6.5 CERRADO 7/7 (100 %); PT0.5.6 5/8 (62,5 %); PT0.5 5/8 (62,5 %). Siguiente PT0.5.6.6 pruebas funcionales y responsive: especificación y autorización antes de implementación. Sincronizar este registro de cierre. Pendientes ejecución real de matriz, aislamiento efectivo, gestión automática servidor, accesibilidad y aceptación visual; no se acredita operacionalización integral.


### PT0.5.6.6 — Secuencia aprobada (2026-12-06)

Dirección aprueba siete pasos: 1) inventario funcional de Home existente; 2) especificación de pruebas y criterios de aceptación; 3) autorización y persistencia documental; 4) implementación Playwright; 5) ejecución matriz nueve proyectos; 6) evaluación, resolución de incidencias y regresión; 7) consolidación técnica y documental. Preservar diseño y comportamiento aprobados; no exigir destinos aún no implementados ni introducir funcionalidades artificiales. Distinguir desarrollo y producción. Aprobación de planificación, no de implementación. Paso 1 en curso; 0/7 cerrados.


### PT0.5.6.6 — Inventario y contraste documental (2026-12-06)

Revisión estática de index.astro y ocho componentes principales, más SocialLinks. Referencias de blobs: Header 7da96752, Footer b31e07fb, Hero fb60715b, WhyTGCV 2a7a7605, Concepts f292bbcf, NewPossibilities 5872658f, OpportunityAreas 12d44c08, DiscoverTGCV 17342c6d. Maestros recuperados: Home Experience v3.60 (508043bc), Home Copy v2.17 (caf098be), Information Architecture v8.6 (2945d45d), Master Brief v5.25 (452a6156), Content Blueprint v9.5 (4bda112a). Contraste estructural: identidad en cabecera, pregunta y dos CTA, cinco entradas y tres subopciones, cuatro conceptos, cinco ámbitos e invitaciones, footer cuatro áreas. Header: toggle, aria-expanded, Escape y foco, cierre exterior de details y reset al cruzar 64rem. Destinos provisionales /, navegación sin href, EN pendiente; maqueta solo DEV y canales sociales sin destinos definitivos. Home Experience 27.38–27.41: transición 40rem y antecedentes visuales/manuales/Lighthouse, no nuevas pruebas. Propuesta pendiente de aprobación: controles adicionales 640/641 y 1024/1025 px dentro de proyectos existentes. Inventario estático, no acredita ejecución ni conformidad. Pendiente completar contraste específico con criterios técnicos y comportamiento social helper antes de cierre del paso 1.


### PT0.5.6.6 — Cierre del paso 1: inventario funcional (2026-12-06)

Contraste final de Acceptance Criteria (blob e4289d576aca698f30201d15937d7357bd82e5f0), Technical Baseline (efdadf7ee100b12656f977484041edcc87c637c5) y web/src/lib/social-links.ts (728cace9715f1bd8926e9f894d8bfbfd93cd0dde). Inventario cubre carga HTTP, estructura, navegación implementada, menús, teclado/foco, responsive, desbordamiento y reproducibilidad; axe y aceptación visual separados. Infraestructura aprobada sin cambios. Helper social filtra patrón HTTPS sin verificar titularidad/disponibilidad; sin canales activos, preview DEV de tres iconos y producción sin iconos. No inventar destinos. Inventario estático cerrado, no ejecución ni aceptación funcional. PT0.5.6.6 1/7 (14,3 %); PT0.5.6 5/8; PT0.5 5/8. Siguiente paso 2: especificación de pruebas y criterios; límites adicionales 640/641 y 1024/1025 siguen propuestos, no aprobados. Implementación pendiente de autorización.


### PT0.5.6.6 — Aprobación de especificación y cierre pasos 2–3 (2026-12-06)

Dirección aprueba 41 controles F01–F41, siete ámbitos, cinco archivos E2E, siete anchuras complementarias y criterios de superación; especificación íntegra en TGCV_WEB_ACCEPTANCE_CRITERIA.md y organización técnica en TGCV_WEB_TECHNICAL_BASELINE.md. Pasos 1–3 cerrados 3/7 (42,9 %) tras persistencia; PT0.5.6 5/8, PT0.5 5/8. Siguiente paso 4: sincronización documental y preparación de implementación, respetando autorización técnica y de commit/push. No se han ejecutado pruebas ni modificado código.


### PT0.5.6.6 — Inicio autorizado de implementación (2026-12-06)

Sincronización local comunicada: 94c06bf27, cinco documentos, 69 inserciones/1 eliminación, fast-forward, limpio, divergencia 0/0. Dirección autoriza implementación limitada a cinco archivos E2E y controles estáticos/descubrimiento, sin cambios de Home, dependencias o configuración ni commit/push técnico. Secuencia 4.1 home, 4.2 navigation, 4.3 responsive, 4.4 keyboard, 4.5 production, 4.6 verificación conjunta. Paso 4 en curso, 0/6 controles cerrados; matriz real reservada paso 5.


### PT0.5.6.6 — Control 4.1: home.spec.ts (2026-12-06)

Salida local aportada por dirección: web/tests/e2e/home.spec.ts creado, ESLint y Prettier PASS, descubrimiento F01–F06 en nueve proyectos, 54 instancias en un archivo, git diff --check PASS, rama correcta y tests/ sin seguimiento; sin modificaciones versionadas. Implementación local y descubrimiento verificados, ejecución funcional pendiente. F06 limitado a carga y recorrido inicial; comprobar selectores y aserciones en ejecución real. Control 4.1 cerrado en alcance estático; paso 4 1/6 (16,7 %), PT0.5.6.6 3/7. Siguiente 4.2 navigation.spec.ts. Sin commit/push técnico.


### PT0.5.6.6 — Control 4.2: navigation.spec.ts (2026-12-06)

Salida local aportada por dirección: navigation.spec.ts creado, ESLint y Prettier PASS, descubrimiento F01–F26 en nueve proyectos, 234 instancias en dos archivos (54 Home, 180 navegación); 207 aplicables previstas y 27 exclusiones justificadas de menú compacto en escritorio, pendientes de verificación real. Git diff --check PASS, rama correcta, tests/ sin seguimiento. Control 4.2 cerrado en alcance estático; paso 4 2/6 (33,3 %), controles definidos 26/41, PT0.5.6.6 3/7. Siguiente 4.3 responsive.spec.ts. Sin ejecución funcional ni commit/push técnico.


### PT0.5.6.6 — Control 4.3: responsive.spec.ts (2026-12-06)

Salida local aportada por dirección: ESLint y Prettier PASS; F27–F34 descubiertos en nueve proyectos, 72 instancias nuevas, 306 acumuladas en tres archivos; 267 aplicables previstas y 39 exclusiones justificadas pendientes de ejecución. F33–F34 una vez por motor en escritorio; F34 recorre 320/640/641/768/769/1024/1025 CSS px, timeout 90 s; tolerancias geométricas 2 px por fila y 1 px de overflow. Contraste previo con Home Experience §27.38 y CSS de seis componentes. No sustituye aceptación visual. Git diff --check PASS, rama correcta, tests/ sin seguimiento. Control 4.3 cerrado en alcance estático; paso 4 3/6 (50 %), controles definidos 34/41, PT0.5.6.6 3/7. Siguiente 4.4 keyboard.spec.ts. Sin ejecución funcional ni commit/push técnico.


### PT0.5.6.6 — Control 4.4: keyboard.spec.ts (2026-12-06)

Salida local aportada por dirección: ESLint y Prettier PASS; F35–F38 descubiertos en nueve proyectos, 36 instancias nuevas, 342 acumuladas en cuatro archivos; 303 aplicables previstas y 39 exclusiones justificadas pendientes de ejecución. Tab/Shift+Tab, foco visible (contorno sólido 3 px #176B78 y offset 3 px), exclusión de contenido oculto y activación Enter de nueve enlaces; F38 timeout específico 90 s. Contraste previo con estilos globales, tokens y Acceptance Criteria. CSS de foco no certifica percepción, contraste ni ausencia de ocultación. Git diff --check PASS, rama correcta, tests/ sin seguimiento. Control 4.4 cerrado en alcance estático; paso 4 4/6 (66,7 %), controles definidos 38/41, PT0.5.6.6 3/7. Siguiente 4.5 production.spec.ts. Sin ejecución funcional ni commit/push técnico.


### PT0.5.6.6 — Control 4.5: production.spec.ts (2026-12-06)

Salida local aportada por dirección: ESLint y Prettier PASS; F39–F41 descubiertos en nueve proyectos, 27 instancias nuevas, 369 acumuladas en cinco archivos; 330 aplicables previstas y 39 exclusiones justificadas pendientes de ejecución. F39/F41 comprueban ausencia DOM, F40 introducción visible y texto íntegro. F41 ausencia total de canales responde a configuración actual y deberá adaptarse al incorporar canales definitivos autorizados. Contraste previo con NewPossibilities, SocialLinks, social-links.ts, index.astro y configuración Playwright. Git diff --check PASS sobre archivos versionados; rama correcta, tests/ sin seguimiento. Control 4.5 cerrado en alcance estático; paso 4 5/6 (83,3 %), controles definidos 41/41, PT0.5.6.6 3/7. Siguiente 4.6 verificación conjunta. Sin ejecución funcional ni commit/push técnico.


### PT0.5.6.6 — Control 4.6 y cierre del paso 4 (2026-12-06)

Salida local aportada por dirección: inventario exacto 5 archivos, F01–F41 únicos y asignados correctamente, patrones prohibidos comprobados sin coincidencias, dos condiciones skip coherentes con especificación; Astro check 25 archivos, 0 errores/warnings/hints (aviso de loader Starlight por directorio docs ausente, no bloqueante); ESLint y Prettier PASS. Descubrimiento JSON 9/9 proyectos, 41 instancias por proyecto, 369 total, 330 aplicables previstas, 39 exclusiones previstas (32/39/39 aplicables por motor). Git diff --check PASS, ningún archivo versionado modificado, exactamente cinco archivos nuevos sin seguimiento. Huellas SHA-256 locales antes de ejecución:

- home.spec.ts: e761a5071d1d1d6a0096735c017b1d135dc200749ea7375e8d2b7fc89e5db406
- keyboard.spec.ts: 09ba52a8c9f8c038cb3fb93e475e8e59c8a667b22d778d65063c35fe0320f50b
- navigation.spec.ts: fbdf355bdbb9597b10eaf043a02cef34bc1bb1392d56a097f8c6785c0e1aca1e
- production.spec.ts: 3fd085b5882d2a953fcc54342bda0a4fdcb8522d850017ef36cdb336a3fcbea0
- responsive.spec.ts: 83787d86dfdaf13d5ab6a891f7cc641f3f3c18dae3adbeb8df758d7b547f6913

Control 4.6 cerrado en alcance estático; paso 4 6/6 (100 %), PT0.5.6.6 4/7 (57,1 %). Siguiente paso 5: ejecución funcional, gestión automática servidor, aislamiento efectivo Vitest y validate 5/5. El descubrimiento y los patrones estáticos no acreditan corrección semántica ni PASS funcional; exclusiones reales pendientes. Sin commit/push técnico ni aceptación visual o WCAG.


### PT0.5.6.6 — Control 5.1: preflight (2026-12-06)

Salida local aportada por dirección: P01–P07 PASS, cinco SHA-256 coincidentes con 4.6, rama correcta, archivos versionados intactos; Node 22.23.5, npm 10.9.9, Astro 7.4.14, Playwright 1.65.2, axe 4.14.1, Vitest 5.1.2, TypeScript 6.0.3. Arranque/cierre headless Chromium 159.0.8154.6, Firefox 159.0 y WebKit 27.2 PASS. Puerto loopback 4322 libre, tres blobs de configuración coincidentes con GitHub y artefactos ignorados. P08 evaluado PASS: WSL2 Linux 6.18.33.2, 8 CPU, 7.7 GiB RAM total/7.0 disponibles, swap 2 GiB libre, almacenamiento Windows 174 GB y Linux 946 GB disponibles; recursos razonablemente suficientes para un trabajador, sin garantía de consumo durante ejecución. Preflight 8/8; control 5.1 cerrado, paso 5 1/5 (20 %), PT0.5.6.6 4/7. Siguiente 5.2 ejecución completa Playwright con configuración aprobada, 369 descubiertas/330 aplicables/39 exclusiones previstas, cero reintentos. Ciclo automático servidor, aislamiento efectivo Vitest y validate pendientes. Sin ejecución funcional ni commit/push técnico.


### PT0.5.6.6 — Control 5.2: primera ejecución funcional (2026-12-06)

Salida local aportada por dirección: npm run test:e2e, 369 instancias, un trabajador, 327 PASS/3 FAIL/39 skip justificados, 99,09 % de 330 aplicables; Chromium 110/110, Firefox 107/110, WebKit 110/110; 6/9 proyectos íntegramente superados. F38 falla en Firefox desktop/tablet/mobile, keyboard.spec.ts línea 196, esperado HTTP 200 recibido 304. Hipótesis pendiente de confirmar: aserción demasiado restrictiva ante revalidación de caché, no defecto Home demostrado; comprobaciones posteriores URL/main no alcanzadas. Inicio 16:56:07, fin 17:07:30 +01:00, duración medida 678 s, exit 1; informe HTML 822K, playwright-report 6.1M, test-results 3.9M, tres capturas/trazas/contextos conservados localmente. Puerto 4322 liberado, cinco SHA-256 intactos, archivos versionados sin cambios. Control 5.2 ejecución completada con resultado FAIL de aceptación; paso 5 2/5 actividades realizadas, PT0.5.6.6 4/7. Siguiente 5.3 diagnóstico y corrección justificada de F38, preservar evidencias antes de nueva ejecución, verificar navegación efectiva sin debilitar criterio; no modificar Home sin autorización. Pendientes matriz íntegra PASS, aislamiento Vitest y validate. Sin commit/push técnico.


### PT0.5.6.6 — 5.3.1: preservación y diagnóstico F38 (2026-12-06)

Salida local aportada por dirección: evidencias originales (informes, resultados, tres trazas y cinco pruebas) preservadas fuera del repositorio en ~/TGCV-evidence/PT0.5.6.6/run-01-20261206, 10 MB, manifiesto SHA-256 verificado. Cinco huellas originales intactas, archivos versionados sin cambios. Inspección de las tres trazas Firefox: GET documento raíz 200/304/304 en cada proyecto; respuesta inicial ETag presente y Cache-Control no-cache. Cabeceras condicionales no visibles en trazas; revalidación fuertemente respaldada, intercambio completo no acreditado. F38 línea 196 exige exclusivamente 200, aserción excesivamente restrictiva para navegación con caché. No hay defecto Home demostrado; URL/main posteriores y nueve activaciones completas pendientes de verificar. 5.3.1 cerrado en alcance diagnóstico, 1/7 del control 5.3; siguiente 5.3.2 definición de corrección limitada a F38, sin excepciones por motor ni cambios Home. Sin ejecución adicional ni commit/push técnico.


### PT0.5.6.6 — 5.3.2: corrección F38 aprobada (2026-12-06)

Dirección autoriza explícitamente la corrección exclusiva de F38 en web/tests/e2e/keyboard.spec.ts: registrar espera framenavigated del marco principal antes de Enter, esperar conjuntamente respuesta de navegación y evento, admitir explícitamente HTTP 200/304, esperar load y mantener URL raíz y main visible. Preservar recorrido Tab, foco, href, nueve enlaces y nueve proyectos. Sin excepciones por motor, desactivación caché, cambios Home, otros controles, configuración o dependencias. Acceptance Criteria blob fab095f9322e8160bae9deab07705c11fed7a93d contrastado; requisito F38 no cambia, F01 mantiene 200. Validación estática, F38 9/9 y matriz completa 330 PASS/39 skip/0 FAIL pendientes. 5.3.2 cerrado, 2/7 del control 5.3; siguiente 5.3.3 implementación local controlada. Sin autorización de commit/push técnico.


### PT0.5.6.6 — 5.3.3: implementación controlada F38 (2026-12-06)

Salida local aportada por dirección: SHA-256 original y cmp con copia preservada PASS; diff único en F38 incorpora framenavigated del marco principal, Promise.all con respuesta, HTTP 200/304 y espera load, preservando URL/main. Prettier compacta Promise.all sin cambio semántico. F35–F37 intactos, otros cuatro SHA-256 coincidentes, rama correcta, cinco archivos nuevos sin seguimiento y ningún archivo versionado modificado. Nueva SHA-256 keyboard.spec.ts: a628f9c7e570d1908fb61dac22b9014640b05749b6e708713e1620f44cb4d638. Control 5.3.3 cerrado en alcance de implementación, 3/7 del control 5.3 (42,9 %). Siguiente 5.3.4 verificación estática de corrección, después F38 9/9 y matriz completa. Sin ejecución funcional adicional ni commit/push técnico; eficacia pendiente.


### PT0.5.6.6 — 5.3.4: aislamiento de artefactos Playwright autorizado (2026-12-06)

Verificación estática comunicada: V01–V08 completados, Astro Check 33 archivos, 0 errores, 0 warnings, 183 hints; ESLint y Prettier PASS; F38 descubierto 9/9, matriz 369 (330 aplicables previstas, 39 exclusiones), manifiesto original verificado. Muestra diagnóstica confirma análisis de playwright-report/trace/sw.bundle.js y uiMode.DuLwZHRf.js; atribución de los 183 hints aún pendiente de comprobación completa. Dirección autoriza modificar exclusivamente web/tsconfig.json además de F38: añadir playwright-report y test-results a exclude, preservando dist, include y strict. No suprimir diagnósticos fuente ni borrar evidencias. Validar con informes presentes, comprobar integridad y descubrimiento. 5.3.4 permanece abierto hasta verificar resultado; 5.3 sigue 3/7. Sin autorización de commit/push técnico.


### PT0.5.6.6 — 5.3.4: verificación estática completada (2026-12-06)

Resultados locales aportados por dirección: V01–V08 PASS tras resolución de incidencias. Los 183 hints procedían de cuatro JS generados en playwright-report (91+66+14+12). tsconfig.json excluye dist, playwright-report y test-results, preservando strict e include; diff único autorizado, blob local abreviado e055b492a. Astro Check con artefactos presentes: 25 archivos, 0 errores/warnings/hints. ESLint/Prettier PASS, cinco huellas intactas, F38 descubierto 9/9 y matriz 369 (330 aplicables previstas, 39 exclusiones). Descubrimiento --list con reporter HTML configurado regeneró informe temporal (27 archivos ausentes y una huella distinta); copia histórica externa verificada íntegra mediante SHA256SUMS, 6.1 MB informe, 3.9 MB resultados, 40 KB pruebas, tres trazas Firefox. Git diff --check PASS, único archivo versionado modificado web/tsconfig.json y cinco pruebas nuevas. Procedimiento preventivo: para descubrimiento usar --list --reporter=json explícito, guardar salida fuera del repositorio; preservar informes/resultados antes de nuevas ejecuciones y verificar manifiestos. No restaurar informe temporal innecesariamente. 5.3.4 cerrado, 4/7 del control 5.3; siguiente 5.3.5 ejecución específica F38 9/9. Eficacia funcional pendiente, sin commit/push técnico autorizado.


### PT0.5.6.6 — 5.3.5: ejecución específica F38 PASS (2026-12-06)

Salida local aportada por dirección: preflight PASS; F38 9/9 PASS, un worker, sin fallos, exclusiones ni reintentos, exit 0, duración total 216 s (runner 3.5 min). Chromium desktop/tablet/mobile 6.5/6.1/5.3 s; Firefox 8.5/9.0/8.9 s; WebKit 11.9/13.1/8.9 s. 81 activaciones verificadas por inferencia del código de prueba y nueve ejecuciones exitosas, no contador independiente. Puerto 4322 liberado; seis huellas técnicas intactas, diff check PASS, rama correcta, único archivo versionado modificado tsconfig.json y cinco pruebas nuevas. Evidencias externas ~/TGCV-evidence/PT0.5.6.6/F38-20261206-203535 (564 KB), manifiesto SHA256SUMS PASS, .last-run.json passed sin failedTests; informe y resultados dirigidos fuera del repositorio. Copia histórica verificada en preflight. Corrección F38 eficaz en nueve proyectos, sin acreditar todavía ausencia de regresiones en matriz completa. 5.3.5 cerrado, control 5.3 5/7; siguiente 5.3.6 matriz completa 369 instancias, 330 aplicables y 39 exclusiones justificadas previstas. Sin commit/push técnico autorizado.


### PT0.5.6.6 — 5.3.6: matriz funcional completa PASS (2026-12-06)

Salida local aportada por dirección: segunda matriz 369 instancias, 330 passed, 39 skipped previstas, 0 fallos, exit 0, runner 9.4 min, total 571 s; frente a primera matriz 327 passed, 3 failed, 39 skipped, 678 s. F38 corregido sin regresiones detectadas. Puerto 4322 liberado, seis huellas técnicas intactas, diff check PASS, rama strategy/tgcv-web-master, único archivo versionado modificado web/tsconfig.json y cinco pruebas nuevas. Evidencias externas ~/TGCV-evidence/PT0.5.6.6/run-02-20261206-204111 (908 KB), manifiesto SHA256SUMS PASS, .last-run.json passed y failedTests vacío. Referencias históricas: run-01-20261206 (10 MB, 327/330), F38-20261206-203535 (564 KB, 9/9), ambas verificadas en preflight según procedimiento ejecutado. Resultados locales comunicados, no inspección directa de archivos externos; distribución 9/9 y exclusiones justificadas inferidas de matriz aprobada y totales, pendiente contraste detallado en 5.3.7. 5.3.6 cerrado, control 5.3 6/7; siguiente 5.3.7 persistencia y cierre de incidencias. Pendientes 5.4 ciclo servidor y aislamiento Vitest, 5.5 validate y cierre; no commit/push técnico autorizado ni aceptación de accesibilidad/visual.


### PT0.5.6.6 — 5.3.7: acta de cierre (2026-12-06)

Auditoría A01–A04 aportada por dirección: 369 pares únicos proyecto/control, F01–F41 completos; cada motor escritorio 32 PASS/9 SKIP, tablet y móvil 39 PASS/2 SKIP cada uno; F18–F26 6 PASS/3 SKIP cada uno, F33–F34 3 PASS/6 SKIP cada uno, restantes 9 PASS. 39 exclusiones coinciden exactamente con conjunto autorizado. Tres manifiestos e informes HTML verificados, seis huellas técnicas intactas, diff check y rama PASS. A05: F38 corregido (200/304 con navegación efectiva), 183 hints aislados mediante tsconfig strict, regeneración de informe mitigada con reporter explícito y almacenamiento externo. A06: cierre 5.3.7 y 5.3 7/7, paso 5 actividades 3/5; siguiente 5.4 ciclo servidor y aislamiento Vitest, después 5.5 validate. PT0.5.6.6 4/7, PT0.5.6 y PT0.5 5/8. Sin autorización commit/push técnico; no aceptación visual ni accesibilidad. Evidencias locales comunicadas, no acceso directo.


### PT0.5.6.6 — 5.4: ciclo servidor y aislamiento Vitest

PT0.5.6.6 — 5.4 cerrado (2026-12-06): V01–V06 PASS en alcance actual. Ciclo automático Playwright respaldado por ejecuciones anteriores con puerto libre antes/después; Vitest 5.1.2 descubre exclusivamente src/lib/social-links.test.ts, 8/8 PASS en 1.63 s, ningún E2E descubierto, puerto 4322 libre tras Vitest. Exclusión a11y configurada, comprobación empírica pendiente de implementación. Nueve huellas técnicas intactas, diff check PASS, rama correcta, único cambio versionado tsconfig.json y cinco pruebas nuevas. Evidencias externas ~/TGCV-evidence/PT0.5.6.6/5.4-20261206-205605, manifiesto SHA256SUMS PASS. Salida aportada desde V04, V01–V03 respaldados por configuración previamente verificada, ejecuciones anteriores y finalización del bloque set -e; no inspección directa de archivos locales. Paso 5: 4/5 (80 %); siguiente 5.5 validación integrada y cierre. PT0.5.6.6 4/7; PT0.5.6 y PT0.5 5/8. Sin autorización commit/push técnico.

### PT0.5.6.6 — 5.5: validación integrada y cierre del paso 5 (2026-12-06)

PT0.5.6.6 — 5.5 cerrado (2026-12-06): V01–V08 PASS en alcance comprobado. Salida local aportada por dirección, HEAD 94c06bf270dec1ed196cea38004a69dc278ac219, Node 22.23.5, npm 10.9.9. npm run validate: check 25 archivos 0/0/0, ESLint y Prettier PASS, Vitest 8/8 en 1,61 s, build 10,57 s, dos páginas y Pagefind. Advertencias conocidas docs/i18n/site no bloqueantes. Puerto 4322 libre antes/después; estado Git y diffs staged/unstaged idénticos, tsconfig.json modificado y tests/ sin seguimiento; no se verifica individualmente contenido no versionado. Evidencias ~/TGCV-evidence/PT0.5.6.6/5.5-20261206-205850, siete huellas SHA256 PASS según salida, sin acceso directo local. Matriz funcional previa 330 PASS/39 exclusiones autorizadas/0 FAIL. Paso 5 cerrado 5/5; PT0.5.6.6 5/7 (71,4 %); PT0.5.6 y PT0.5 5/8 (62,5 %). Siguiente paso 6, sujeto a procedimiento vigente. Sin autorización commit/push técnico, sin aceptación visual ni accesibilidad; aislamiento a11y empírico pendiente.

### PT0.5.6.6 — Paso 6: evaluación y aceptación funcional (2026-12-06)

PT0.5.6.6 — Paso 6 cerrado (2026-12-06): PASS — aceptación funcional acotada de Home. 6.1 cobertura F01–F41, 9 proyectos, 330 PASS/39 exclusiones autorizadas/0 FAIL; 6.2 F38 resuelto, aislamiento de artefactos y preservación de informes mitigados; 6.3 sin regresiones detectadas, validate 5/5; 6.4 auditoría local aportada por dirección a las 21:07:19+01:00, HEAD 94c06bf270dec1ed196cea38004a69dc278ac219, inventario exacto seis archivos, puerto libre, cinco manifiestos actuales 61/61 entradas (43/4/4/3/7). Cinco SHA256 de pruebas coinciden con referencias históricas; tsconfig conforme por diff, JSON y blob abreviado e055b492a, no por SHA256 histórico. Los manifiestos consultados no contenían las huellas técnicas; contraste documental alternativo. 6.5 dictamen PASS funcional, no visual/WCAG ni publicación. Paso 6 5/5; PT0.5.6.6 6/7 (85,7 %); PT0.5.6 y PT0.5 5/8 (62,5 %). Siguiente paso 7 consolidación técnica y documental, pendiente autorización técnica y sincronización. Sin acceso directo a evidencias locales ni nuevas ejecuciones; aislamiento a11y empírico pendiente.

Huellas SHA-256 actuales aportadas en A03 (rutas relativas a web/):

- tsconfig.json: 65fe0728eac0a902b13a41cae18e1063938b3e1a8c86cde72a41d9a06cbea49a
- tests/e2e/home.spec.ts: e761a5071d1d1d6a0096735c017b1d135dc200749ea7375e8d2b7fc89e5db406
- tests/e2e/navigation.spec.ts: fbdf355bdbb9597b10eaf043a02cef34bc1bb1392d56a097f8c6785c0e1aca1e
- tests/e2e/responsive.spec.ts: 83787d86dfdaf13d5ab6a891f7cc641f3f3c18dae3adbeb8df758d7b547f6913
- tests/e2e/keyboard.spec.ts: a628f9c7e570d1908fb61dac22b9014640b05749b6e708713e1620f44cb4d638
- tests/e2e/production.spec.ts: 3fd085b5882d2a953fcc54342bda0a4fdcb8522d850017ef36cdb336a3fcbea0

### PT0.5.6.6 — Paso 7: consolidación técnica y acta documental (2026-12-06)

PT0.5.6.6 — Consolidación técnica y cierre documental (2026-12-06): PASS funcional acotado Home; pasos 1–6 cerrados, 7.1–7.6 PASS; 7.7 persistencia documental en curso, sincronización local final pendiente. Commit técnico a4c4f76f85352c74696b981a133e9591d073ce27, rama strategy/tgcv-web-master, base 22a5de14be6f4a65fa4d8000e2c2af3bfa0115a3. 41 controles, 330 PASS/39 exclusiones autorizadas/0 FAIL, 9 proyectos, validate 5/5, tres incidencias resueltas o mitigadas. 7.1–7.2: 66 commits incorporados por fast-forward, diferencia neta seis documentos, 402 inserciones/2 eliminaciones, huellas técnicas intactas. 7.3: cinco manifiestos 61/61, selector corregido a SHA256SUMS; sin anclaje externo. 7.4: staging 8/8, cinco altas y una modificación, SHA256 6/6. Dirección aprobó expresamente secuencia y commit/push; 7.5: 8/8, push ordinario, 896 inserciones/1 eliminación, árbol limpio y divergencia 0/0 según salida local. 7.6: comparación directa GitHub un commit y seis archivos, igualdad rama/commit y SHA256 recalculado 6/6. Sin nuevas pruebas, merge a main ni despliegue. Tras sincronización final conforme: PT0.5.6.6 7/7 (100 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). Siguiente actividad prevista: accesibilidad automatizada (.7), previa confirmación de planificación y autorización; aislamiento a11y empírico pendiente. No conformidad WCAG ni aceptación visual.

### PT0.5.6.6 — Acta de cierre definitivo (2026-12-06)

PT0.5.6.6 — CERRADO 7/7 (100 %) — 2026-12-06. Dirección aporta salida D01–D06 PASS a las 21:21:17+01:00: fast-forward a4c4f76f85352c74696b981a133e9591d073ce27..204c8158dbdf12431b18a7bdebc523e0e54aad3d, cinco commits y cinco documentos exclusivamente, 25 inserciones/5 eliminaciones, SHA256 técnicos 6/6, divergencia 0/0, árbol limpio, puerto 4322 libre. Paso 7 cerrado 7/7; PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). PASS funcional acotado Home; 330 PASS/39 exclusiones autorizadas/0 FAIL, 9 proyectos, validate 5/5, manifiestos 61/61, verificación independiente GitHub 6/6. Siguiente PT0.5.6.7 — accesibilidad y evaluación, confirmado en Work Packages y Acceptance Criteria, pendiente especificación y autorización de ejecución. No conformidad WCAG, aceptación visual, publicación ni operacionalización completa. La sincronización acreditada precede a esta acta final; incorporar esta actualización en el preflight siguiente.

### PT0.5.6.7 — Inventario y especificación aprobados (2026-12-07)

PT0.5.6.7 — Inventario y especificación aprobados expresamente por dirección (2026-12-07); pasos 1–2 cerrados metodológicamente (5/5 y 6/6), paso 3 persistencia documental en curso hasta verificación 6/6. PT0.5.6.7 2/7 (28,6 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). PT0.5.6.6 permanece cerrado. No autorización de implementación, ejecución, instalación, commit técnico, merge a main ni publicación. Siguiente: verificar persistencia y solicitar autorización técnica para paso 4.

Inventario 1.1–1.5 PASS metodológico: 8/8 principales, 4/4 auxiliares incluyendo módulo, 10/10 ratios estáticos, 12/12 hallazgos con routing, cero incumplimientos confirmados (no ejecución). Especificación 2.1–2.6 PASS metodológico: 3 versiones lock verificadas, 10 controles, 90 descubiertos previstos/72 aplicables/18 exclusiones, 48 análisis axe, 8 manuales, 22 criterios, 15 categorías de evidencia. Aprobación expresa recibida. Pendientes: verificación de persistencia seis documentos, sincronización local, autorización técnica paso 4, catálogo instalado, entorno y NVDA, implementación y ejecución. Referencias cruzadas a Work Packages, Acceptance Criteria, Technical Baseline, Evidence Artifact Register y Decision Register. No conformidad WCAG ni aceptación visual ni operacionalización completa.

### PT0.5.6.7 — Cierre de persistencia documental

PT0.5.6.7 — Paso 3 CERRADO documentalmente (2026-12-07): aprobación expresa, seis maestros escritos y releídos íntegramente 6/6; pasos 1–3 cerrados, PT0.5.6.7 3/7 (42,9 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). Referencia de consolidación 5fa791e27e6e4e894a5960f5150ac5327875228d. Siguiente paso 4, pendiente autorización técnica y preflight/sincronización local. No implementación, ejecución, instalación, commit técnico, merge a main ni publicación; no conformidad WCAG ni aceptación visual.

### PT0.5.6.7 — Implementación auditada y consolidación 4.7.3 (2026-12-07)

PT0.5.6.7 — Paso 4: implementación autorizada y auditada (2026-12-07), 4.7.2 cerrado, 4.7.3 consolidación documental en curso; pendiente 4.7.4 verificación y cierre. Paso 4 6/7; 4.7 2/4; PT0.5.6.7 3/7 (42,9 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). Base local y remota comprobada antes de consolidar: 1a75c578ce798894cd099b0b872e40782d7f5e5e. Dos suites nuevas sin commit, validación estática PASS, descubrimiento 467/467, siete manifiestos 38/38 según salidas locales de dirección. Paso 5 requiere autorización expresa y preflight/sincronización preservando las dos altas. Sin ejecución de pruebas de accesibilidad, instalación, commit técnico, merge a main, publicación, conformidad WCAG ni aceptación visual.

Paso 4: 4.1–4.6 cerrados, 4.7.1–4.7.2 cerrados. Q01–Q07 PASS, T01–T07 PASS, U01–U08 PASS (2026-12-07 01:53:51 +01:00 inicio auditoría). 8/8 huellas técnicas, 5/5 infraestructura, 467/467 identidad de casos, 7 manifiestos/38 entradas, 0 diagnósticos estáticos Astro. Dos archivos a11y sin seguimiento; sin cambios versionados. Siguiente 4.7.4 tras escritura 6/6 y relectura; luego autorización paso 5 y sincronización segura de documentación sin perder altas. Referencias: Work Packages, Acceptance Criteria, Technical Baseline, Evidence Artifact Register, Decision Register. No cierre técnico del paquete ni conformidad WCAG.

### PT0.5.6.7 — Acta de cierre del paso 4 (4.7.4)

PT0.5.6.7 — Paso 4 CERRADO (2026-12-07): implementación autorizada, validación estática y descubrimiento PASS, 4.7 cerrado 4/4; paso 4 7/7; PT0.5.6.7 4/7 (57,1 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). Consolidación 4.7.3 verificada 6/6; comparación directa GitHub 1a75c578ce798894cd099b0b872e40782d7f5e5e..f63c17c4eef7d5976624074441a765efc2dc6458: seis commits, seis maestros exclusivamente, 52 inserciones/4 eliminaciones. Dos altas a11y locales sin commit; 467 casos descubiertos, siete manifiestos/38 entradas según auditoría local comunicada. Siguiente paso 5, pendiente autorización expresa: sincronización segura de documentación preservando altas y huellas, preflight PF01–PF10, piloto A01 Chromium escritorio y evaluación antes de matriz completa. No ejecución de pruebas de accesibilidad todavía, instalación, commit/push técnico, merge a main, publicación, conformidad WCAG ni aceptación visual. La sincronización local del acta de cierre queda pendiente del preflight siguiente.

### PT0.5.6.7 — Evaluación del piloto y resolución técnica (2026-12-07)

PT0.5.6.7 — 5.1–5.4 completados localmente y evaluados PASS (2026-12-07); 5.4 e INC-T-PT0.5.6.7-001 CERRADOS documentalmente tras escritura y relectura exacta 6/6 (referencia a7cbf4493d63364f2147d695a1ec56da39999675). Paso 5: 4/7 (57,1 %); PT0.5.6.7 4/7 (57,1 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). Siguiente 5.5 matriz completa, pendiente autorización expresa y sincronización documental segura preservando tres cambios locales autorizados y 12 huellas. No aceptación WCAG, commit/push técnico, instalaciones, main ni publicación.

Piloto A01 chromium-desktop intento 2 PASS, arranque integrado 142,4 s, HTTP 200, caso 3,578 s, total 156 s, exit 0, cero retries, dos análisis axe 4.14.1. Timeout 120 s insuficiente, 300 s validado; causa subyacente no demostrada. E01–E08 PASS tras corregir aserción de unicidad y verificar independientemente E07 (6/6). 64 reglas normativas únicas/65 entradas (22 passes, 0 violations, 1 incomplete, 42 inapplicable), 27 buenas prácticas (14/0/0/13); 91/91 habilitadas, cero solapamiento o inesperadas; nueve ausentes deshabilitadas por defecto (seis normativas, tres buenas prácticas). aria-prohibited-attr aparece en dos categorías; conservar categorías y contar IDs únicos. HA01 .header__languages y HA02 span[lang="en"] INC-P, revisión normativa pendiente paso 6; no modificar Home antes de autorización. Evidencia local comunicada por dirección, no acceso directo a bytes. 14 manifiestos/95 entradas acumuladas, no auditoría conjunta final.

5.1 sincronización PASS; 5.2 PF01–PF10 PASS; 5.3 piloto original fallido preservado y segundo PASS; 5.4 evaluación local E01–E08 PASS, sellada. Siguiente 5.5 tras cierre documental y autorización expresa.

Cierre formal 5.4 e INC-T-PT0.5.6.7-001: seis maestros escritos y releídos exactamente 6/6, referencia a7cbf4493d63364f2147d695a1ec56da39999675. Siguiente 5.5 pendiente autorización expresa. HA01/HA02 INC-P y aceptación final pendientes.

### PT0.5.6.7 — Matriz completa y auditoría (2026-12-07)

EXEC-003 ejecutada. 5.5 y 5.6 cerrados localmente: 90/90 casos reconciliados, 72 aplicables, 18 exclusiones justificadas, 52 PASS, 20 FAIL, 48/48 análisis axe preservados (24 normativos y 24 buenas prácticas), cero violations, 24 incomplete normativos de aria-prohibited-attr (HA01/HA02), cero retries/flaky/errores globales. A05 9 FAIL, A07 9 FAIL, A08 2 FAIL (Firefox y WebKit móvil). I01 foco/obstrucción 6, I02 recorrido Firefox 3, I03 posible recorte 10, I04 decodificación imagen Firefox 1; causas pendientes, no equivalen a infracciones confirmadas. HA01/HA02 INC-P. A08 Firefox móvil sin JSON específico por fallo previo; 20/20 capturas, trazas y contextos. Auditoría local comunicada por dirección: 20 manifiestos/313 entradas (19/308 auditados conjuntamente y cinco nuevas verificadas), 12/12 huellas antes/después, puerto 4322 libre. Base local 95489d44021dad1d6b7212dd45bcc78705e8aed1, rama strategy/tgcv-web-master, configuración autorizada modificada y dos altas a11y sin seguimiento. 5.7 pendiente de verificación documental 6/6; paso 5 6/7 hasta entonces. Paso 6: diagnóstico, clasificación, revisión manual, autorización expresa de correcciones y regresión; aceptación técnica y accesibilidad pendientes. Sin autorización de cambios técnicos, instalaciones, commit/push técnico, main ni publicación. No conformidad WCAG declarada. Evidencias locales no accesibles directamente desde GitHub.

5.5 6/6; 5.6 4/4; paso 5 6/7 (85,7 %); PT0.5.6.7 4/7 (57,1 %); PT0.5.6 6/8 (75 %); PT0.5 5/8 (62,5 %). Siguiente cierre 5.7 tras verificación GitHub; luego paso 6.

### PT0.5.6.7 — Cierre formal del paso 5 (5.7)

Paso 5 CERRADO (2026-12-07), ejecución y preservación, no aceptación: seis maestros escritos y releídos exactamente 6/6; comparación GitHub 95489d44021dad1d6b7212dd45bcc78705e8aed1..d105b0b8322760ad57e8cc33473373301e849161, seis commits, exclusivamente seis maestros, 47 inserciones/0 eliminaciones. Paso 5 7/7; PT0.5.6.7 5/7 (71,4 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). Siguiente paso 6: diagnóstico y clasificación de I01–I04 y HA01–HA12, revisión manual, propuesta y autorización expresa antes de correcciones o nuevas ejecuciones, regresión y evaluación; sincronización documental segura pendiente. Aceptación técnica y accesibilidad pendientes. No commit/push técnico, main ni publicación.

### PT0.5.6.7 — 6.1 diagnóstico y plan de resolución aprobado (2026-12-07)

Dirección aprueba expresamente («Sí») el plan de resolución y su persistencia documental; no autoriza modificaciones técnicas ni nuevas ejecuciones. Base documental c13d7592db29e568a550fa481c37a0f8053e8a6d. Secuencia vigente: 6.1 diagnóstico inicial; 6.2 especificación y autorización del instrumento; 6.3 corrección del instrumento y reevaluación de Home original; 6.4 evaluación manual M01–M08 y clasificación normativa; 6.5 especificación, autorización y corrección de producto; 6.6 matriz completa, regresión E2E y validate; 6.7 dictamen, auditoría y cierre. Separar cambios del instrumento y producto para conservar capacidad diagnóstica. I01 estabilización del foco INC-P (6 casos); I02 recorrido Firefox INC-P (3); I03a heurística de recorte e I03b desbordamiento real bajo simulación CSS INC-P (10 casos originales compartidos, no sumar dos veces); I04 decodificación Firefox móvil INC-T (1 caso sin medición A08); HA01/HA02 INC-P, restantes HA03–HA12 pendientes. Inspección estática local: medición inmediata tras Tab con scroll suave; blur no garantiza reinicio secuencial; parada por repetición; heurística scrollHeight/clientHeight no prueba recorte; A08 sin cobertura textual completa; Promise.all de decode interrumpe medición. Candidatos de producto: contracción de identidad, selector idioma, posicionamiento Aprende, adaptación de titulares, ARIA sobre genéricos e idioma mixto. Causas raíz y clasificación normativa pendientes; revisar contenedores compartidos y recursos efectivos. Mantener inventario, criterios, comportamiento natural, evidencias originales, sin excepciones por navegador ni supresión de errores. Sin cambios Home, suites, configuración, dependencias, instalaciones, commit/push técnico, main ni publicación sin autorización correspondiente. Sincronización local segura pendiente. 6.1 cierre condicionado a relectura documental 6/6; siguiente 6.2. Aceptación técnica y accesibilidad pendientes.

Cierre formal 6.1 (2026-12-07): diagnóstico inicial y plan aprobado CERRADOS 3/3; seis maestros escritos y releídos exactamente 6/6; comparación c13d7592db29e568a550fa481c37a0f8053e8a6d..3592b6251ebfe04524a7273506dd33a29f75f473: seis commits, seis maestros exclusivamente, 24 inserciones/0 eliminaciones. Paso 6 1/7 (14,3 %); PT0.5.6.7 5/7 (71,4 %); PT0.5.6 6/8 (75 %); PT0.5 5/8 (62,5 %). Siguiente 6.2 especificación del instrumento y solicitud de autorización expresa; no implementación ni ejecución autorizadas. Causas raíz, aceptación y revisión manual pendientes.

### PT0.5.6.7 — 6.2 especificación integrada del instrumento (2026-12-07)

Estado: propuesta técnica pendiente de autorización expresa; 6.2.1–6.2.5 especificados, 6.2.6 persistencia y revisión. Base a66e1ea7f44bacdd8787d75bb81476607461b996. No autoriza cambios ni ejecuciones. Alcance exclusivo de implementación: tests/a11y/home.accessibility.spec.ts (confirmar ruta efectiva en preflight); preservar configuración, suite axe, E2E, Home, recursos, dependencias y lockfile. Orden I04→I01→I02→I03. No excepciones por navegador, supresión de hallazgos, cambios de producto, instalación, commit/push técnico, main ni publicación.

**6.2.1 I01 A05:** tras Tab real registrar geometría inicial; observar elemento activo, scrollX/Y, rectángulo y scroll de antecesores mediante requestAnimationFrame; estabilidad continua 100 ms respecto al inicio de ventana, tolerancia acumulada 0,5 CSS px, máximo 1500 ms. No scrollIntoView, foco forzado ni desactivar smooth scroll. Medir identidad, focus-visible, indicador y estilos, intersección, recorte por antecesores, obstrucción, exposición parcial/total y estabilidad. Hit testing y geometría son candidatos, no prueba perceptual ni normativa definitiva; 2.4.11 AA exige no ocultación completa por contenido del autor. Timeout FOCUS_STABILITY_TIMEOUT o cambio inesperado de foco: conservar evidencia, resultado no satisfactorio sin atribución normativa automática. A05-focus.json conserva campos previos y añade initialGeometry, settledGeometry, stabilityDurationMs, stabilitySamples, stabilityStatus, scrollDisplacement, visibilityAssessment.

**6.2.2 I02 A05:** tres estados originales por proyecto (27 contextos nuevos independientes en nueve casos), conservar opciones efectivas de cada proyecto. Cargar Home, preparar estado, verificar, inventariar antes del recorrido elementos visibles/habilitados/no inert y elegibilidad secuencial, registrar identidad estable, nombre, tipo, ubicación, orden DOM, tabIndex y foco inicial. No asumir blur reinicia ni excluir elementos omitidos por Firefox. Tab real, estabilizar, registrar secuencia, repeticiones, body/salida del documento cuando observable, inesperados, cambios de estado; no terminar por primera repetición. Límite 3N+6 pulsaciones, ciclo sin progreso comprobable o presupuesto agotado; cobertura visitados esperados únicos/N=100% requerida, además evaluar orden, inesperados y posibles trampas (cobertura sola no basta). Registrar initialFocus, expectedInventory, focusSequence, visitedExpected, missingExpected, unexpectedVisited, repeatedElements, stateTransitions, coveragePercent, terminationReason, elapsedMs. No alterar preferencias de teclado del navegador.

**6.2.3 I03a/b A07/A08:** categorías no excluyentes G01 adaptación, G02 desbordamiento horizontal, G03 exceso interno sin recorte demostrado, G04 candidato recorte efectivo, G05 pérdida de contenido/funcionalidad. A07 capturar baseline, duplicar tamaños originales de texto sin acumulación por herencia, verificar tamaño efectivo tolerancia 0,1 CSS px, estabilizar, medir, conservar controles/estados, comparar y adjuntar antes de aserciones. Simulación CSS no sustituye ampliación real manual M08; desbordamiento por sí solo no prueba 1.4.4. A08 320 CSS px, tres móviles × tres estados, seis exclusiones intactas; incorporar medición textual además de interactiva. Función compartida: clientWidth/scrollWidth, rectángulos exteriores/internos, Range.getClientRects(), antecesores de recorte/scroll, overflow/white-space/text-overflow, disponibilidad funcional; tolerancia geométrica 1 CSS px, conservar valores brutos y candidatos originales. No equiparar scrollHeight>clientHeight con recorte ni suprimir desbordamientos. Revisar impacto A06/A09. JSON: baselineGeometry, evaluatedGeometry, effectiveTextSizes, horizontalOverflow, internalOverflowCandidates, clippingCandidates, textOutsideViewport, clippingAncestors, functionalityCandidates, manualReviewRequired; capturas representativas. Mantener criterio de reflujo 1.4.10, sin excepciones nuevas.

**6.2.4 I04:** sustituir Promise.all de decode por evaluación individual concurrente acotada (allSettled o equivalente con deadline), máximo 3000 ms por imagen elegible, cero retries. Registrar src/currentSrc, complete, naturalWidth/Height, loading/decoding, geometry, decodeStatus/error original, elapsedMs, eventos load/error/requestfailed disponibles. IMG01 cargada/decodificada, IMG02 lazy no activada pendiente, IMG03 carga correcta con error decode, IMG04 fallo carga, IMG05 timeout, IMG06 cambio recurso, IMG07 indeterminado. complete no prueba éxito. Fase A preparación natural de recursos activos/visibles; fase B verificación específica de pendientes por navegación natural en contexto diagnóstico independiente si necesario; no alterar posición inicial de A05 ni estados A07/A08, no considerar pendientes verificadas. Adjuntar image-readiness.json por control/proyecto/estado antes de interrumpir, preservar parcial, decisión explícita de fiabilidad. Cinco imágenes estáticamente identificadas (WebP Why y cuatro SVG Concepts), recurso causante desconocido. Verificar alcance settle A05–A10 y si A01–A04 comparten lógica. No ocultar fallos.

**6.2.5 protocolo:** propuesta timeout específico A05 300 s en prueba, tres presupuestos internos de 85 s y reserva común 45 s; general 30 s, servidor 300 s, un worker, cero retries, serial. Presupuestos deben permitir adjuntar evidencia antes de timeout, incluidos carga y cierre; parámetros estimados, no medidos. 6.3.1 sincronización segura/preflight; 6.3.2 implementación; 6.3.3 estática/integridad/descubrimiento; 6.3.4 verificaciones controladas; 6.3.5 piloto; 6.3.6 matriz completa; 6.3.7 auditoría/comparación/clasificación. STOP ante discrepancias de integridad/cobertura/instrumento; evaluar cada gate antes de continuar. VC01 foco estable visible; VC02 scroll activo; VC03 foco totalmente obstruido; VC04 recorrido completo con repeticiones; VC05 recorrido incompleto/trampa; VC06 exceso sin recorte; VC07 recorte efectivo; VC08 desbordamiento horizontal; VC09 imagen decodificada; VC10 lazy pendiente; VC11 fallo carga/decode; VC12 agotamiento temporal. Escenarios sintéticos independientes, no páginas de producto ni casos oficiales; comprobar resultados esperados positivos y negativos, preservar evidencia. Piloto A05 Chromium desktop, A05 Firefox mobile, A07 WebKit mobile, A08 Firefox mobile; aceptar calidad/completitud del instrumento, no exigir PASS de producto. Después 90 casos/72 aplicables/18 exclusiones/9 proyectos/48 axe; reconciliar 90/90 por identidad, estado, aplicabilidad, evidencias y mecanismo. PASS→FAIL investigar regresión; FAIL→PASS no demuestra falso positivo; cambios SKIP discrepancia no autorizada. Separar dictámenes metodológico, técnico y accesibilidad.

**Criterios CE (no sustituyen CT/CA):** CE01 nueve proyectos A05; CE02 tres estados; CE03 estabilidad verificable; CE04 timeout explícito; CE05 evidencia original; CE06 ocultación parcial/total; CE07 comportamiento natural; CE08 recorrido completo; CE09 comparación; CE10 integridad Home. CE11 independencia 27 estados; CE12 inventario previo; CE13 punto inicial registrado; CE14 Tab real; CE15 no parada prematura; CE16 cobertura completa exigida; CE17 ciclos/trampas; CE18 orden; CE19 nueve casos; CE20 sin excepciones. CE21 nueve A07; CE22 tres A08; CE23 seis exclusiones; CE24 ampliación efectiva; CE25 320 CSS px; CE26 texto/interactivos; CE27 distinguir desbordamiento/recorte; CE28 conservar hallazgos reales; CE29 pérdidas funcionales trazables; CE30 Home y A09 preservados. CE31 inventario imágenes; CE32 recurso inequívoco; CE33 error original; CE34 lazy/fallo; CE35 tiempo acotado; CE36 sin supresión; CE37 carga natural; CE38 evidencia previa a interrupción; CE39 controles dependientes; CE40 integridad recursos/Home. CE41 evidencia original íntegra; CE42 alcance autorizado; CE43 VC01–12; CE44 estática PASS; CE45 descubrimiento 467/467; CE46 matriz 90/90; CE47 48 axe; CE48 comparación individual; CE49 sin regresiones metodológicas pendientes; CE50 trazabilidad y limitaciones. CE16 exige detectar cobertura incompleta, no falsear PASS si producto falla; CE32 puede quedar pendiente si recurso original no reproducible, declarar limitación, no inventar causa. Criterios 0/50 verificados empíricamente.

**Evidencias:** preservar 20 manifiestos/313 entradas, run-01 original ancla 5009aa2cfd7830fb469f5dc1f519285e562363c2043ab3cbe2a5c0a088837343; nueva evidencia en incidents/instrument-correction-*, preflight/reevaluation-*, discovery/revised-instrument-*, pilot/revised-instrument-*, run-02, final-audit; SHA256SUMS y anclaje GitHub por unidad. Preflight verificar divergencia y fast-forward documental exclusivamente, tres cambios locales autorizados y 12 huellas originales antes de intervención; después registrar nueva huella de suite modificada y preservar restantes. No sobrescribir evidencias. 6.4 manual M01–M08 y HA01–HA12 pendientes; no conformidad WCAG ni aceptación técnica final. Parámetros, escenarios sintéticos y timeout son propuestas sujetas a aprobación. Paso 6 1/7, PT0.5.6.7 5/7, PT0.5.6 6/8, PT0.5 5/8. 6.2 cierre pendiente autorización y verificación documental.

### PT0.5.6.7 — EXEC-004 autorización expresa (2026-12-07)

Dirección responde «Sí» a la solicitud formal EXEC-004 y aprueba íntegramente la especificación 6.2 consolidada en be723eb47bd79cc24b01fc4563bd65e211584603. Autoriza 6.3.1–6.3.7 condicionados a gates: sincronización documental segura y preflight, correcciones I01–I04 exclusivamente en suite complementaria (confirmar ruta efectiva), timeout específico A05 300 s en prueba (85 s por estado, reserva 45 s), general 30 s y servidor 300 s intactos, un worker, cero retries, serial; validación estática e inventario 467/467, VC01–VC12 independientes, piloto cuatro casos, matriz 90/72/18 y 48 axe tras gates satisfactorios, preservación y auditoría comparativa CE01–CE50. Preservar 20 manifiestos/313 entradas, tres cambios locales autorizados y 12 huellas originales antes de intervención; registrar nueva huella de suite y preservar restantes después. STOP ante discrepancias de integridad, cobertura o instrumento. No autoriza cambios Home/recursos, suite axe, E2E, configuración general, dependencias, instalaciones, commit/push técnico, main ni publicación. No aceptación WCAG ni cierre técnico. 6.2 cierre condicionado a verificación documental 6/6; siguiente 6.3.1, sincronización y preflight pendientes.

Cierre formal 6.2 (2026-12-07): CERRADO 6/6, especificación y autorización EXEC-004 persistidas y releídas exactamente en seis maestros. Comparación GitHub a66e1ea7f44bacdd8787d75bb81476607461b996..3a25f7a186af99c91e2354b1b92398da1635cc71: 12 commits, exclusivamente seis maestros, 132 inserciones/0 eliminaciones. CE01–CE50 especificados, verificación empírica pendiente. Paso 6 2/7 (28,6 %), PT0.5.6.7 5/7 (71,4 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). Siguiente 6.3.1 sincronización documental segura y preflight, sin implementación antes de PASS. No aceptación técnica final ni WCAG.

### PT0.5.6.7 — 6.3.1 preflight de implementación (2026-12-07)

Evidencia local aportada por dirección: 6.3.1.1 03:23:14 divergencia 0/42, seis maestros 251 inserciones/0 eliminaciones (comparación GitHub 95489d44021dad1d6b7212dd45bcc78705e8aed1..9ad7580e0496184117f8b752b752a8fe5d1eabaa); 6.3.1.2 03:24:19–37 fast-forward PASS F01–F10, 0/0, 12/12 huellas antes/después, tres cambios preservados; 6.3.1.3 03:25:33–55 PF01–PF12 PASS, 20 manifiestos/313 entradas verificados contra registro, 12/12 huellas dos veces, Node22.23.5 npm10.9.9 Playwright1.65.2 axe4.14.1 Vitest5.1.2, tres ejecutables disponibles (no lanzados), configuración intacta, puerto4322 libre. Suite original tests/a11y/home.accessibility.spec.ts SHA256 3d2b9ad97a9b36f08ef3f2ebbda7a2c054c5556dbcc1732942fdcfa90a8a1db0; copia sellada. Nueva unidad preflight/reevaluation-iXTMweDx, 5 entradas, SHA256SUMS 8e9bfd013e61dcb74d20d89995017b900cb6056ba465476e4b9f71fe03cad627; acumulado 21/318. Resultados locales evaluados desde salida aportada, no acceso directo al equipo. 6.3.1 ejecución PASS 3/3; cierre documental condicionado a relectura 6/6. Siguiente 6.3.2 I04→I01→I02→I03 conforme EXEC-004; antes de editar comprobar nueva divergencia exclusivamente documental y preservar huellas. No pruebas ni cambios técnicos realizados en preflight; CE empíricos pendientes.


### PT0.5.6.7 — 6.3.2.1 implementación I04 (2026-12-07)

Implementación local completada; aceptación empírica pendiente. Consolidación integral K01–K10 PASS según salida aportada por dirección: tipos semánticos PASS, seis controles preservados, código exterior a diagnosePendingImages intacto en última intervención, 11/11 huellas protegidas, puerto 4322 libre. Suite tests/a11y/home.accessibility.spec.ts SHA256 a6e659364aca2ede48acd857d3b850c2d50eb16c12159e7752eb736ebe848427. Fase B: observaciones únicas, plazo objetivo 18 s, errores de cierre y red bloqueantes, evidencia parcial antes de cierre. No garantiza cancelación interna ni reproduce todos los estados DOM; atribución de red conservadora, transición explícita en B, causa original Firefox no demostrada. Intento interrumpido previo no sellado, conservar. No pruebas empíricas nuevas ni commit técnico.

Unidades nuevas bajo incidents/ (5 entradas cada una; anclas SHA256SUMS):
- instrument-correction-I04-aquhNLBV: 35aa1c24c41c0b9a87dce0df9ecedf71ecf6f83abdabe172e9e2c221d1a5304c
- instrument-correction-I04-integration-BWtX0R0b: 0cc3774556c140f92487f7470aa7988025f95482b60404fe46639914d2ef2a84
- instrument-correction-I04-phaseB-ZoK2lro6: 353ecd53c5959f99f89fe1ec6c03197e684767db40b817477640dd88701ebd58
- instrument-correction-I04-consolidated-CX1pcHSO: 96310a3449511411e2cd113490cc646b616923c31e3e00e6efd7913d2ff31f23

Acumulado registrado 25 manifiestos/338 entradas (no reverificación integral nueva). 6.3.2.1 implementación 3/3; 6.3.2 1/5; 6.3 1/7; paso 6 2/7; PT0.5.6.7 5/7; PT0.5.6 6/8; PT0.5 5/8. Siguiente: agrupar I01–I03 e integración conforme EXEC-004 y DEC-PT0-EFFICIENCY-001; validaciones posteriores con gates automáticos. No cierre técnico ni conformidad WCAG. Base local reportada dcccb49f7f6eded3ad53c9e00e77cc6f198cb351; sincronización documental segura pendiente antes de siguiente ejecución local.

### DEC-PT0-CLOUD-001 — Respaldo Git remoto (2026-12-07)

Backup espejo local reportado PASS por dirección: C:\Users\pedri\TGCV-backups\TGCV-20261207-040919\TGCV.git; 210 ramas, 6 etiquetas, 17142 commits alcanzables, 91617 objetos, 30 MB. git fsck --full completado sin errores reportados; diff de referencias heads/tags sin diferencias. Evidencia: salida de terminal aportada por dirección, no inspección directa del disco. Cobertura Git remoto en el instante del respaldo, anterior a esta acta; no acredita metadatos GitHub, artefactos Actions, objetos LFS externos ni cambios locales. Siguiente: preservar separadamente trabajo local no publicado y evidencias antes de transición. Codex reservado Fase 1; sin migración ni ampliación EXEC-004.

### DEC-PT0-CLOUD-001 — Preservación local (2026-12-07)

PASS según salida de terminal aportada por dirección: TGCV-20261207-040919/local-preservation-20261207-041142, 151 MB; bundle 219 referencias, historial completo según git bundle verify; HEAD dcccb49f7f6eded3ad53c9e00e77cc6f198cb351; estado M web/playwright.config.ts y ?? web/tests/a11y/. Worktree y evidencias archivados y comparados sin errores reportados; evidencias 113 MB; SHA256SUMS 7/7 OK, ancla 5969d1e8d7822cb54bd12f765c675324311289ada28903080224c805d41e78a1. Respaldo remoto y local completados; no restauración de prueba ni inspección directa del disco, no imagen WSL ni archivos ignorados del worktree. No implica traslado remoto del código/evidencias ni aceptación empírica I04. Siguiente hito: viabilidad remota, sin activar Codex antes de Fase 1 ni ampliar EXEC-004; reconciliación selectiva posterior.

### DEC-PT0-CLOUD-001 — Entorno Codex Cloud provisional (2026-12-07)

Dirección confirma guardado del entorno provisional. Capturas y respuesta de onboarding acreditan repositorio jcarmonabastida-pixel/TGCV seleccionado, red pública general desactivada, dominios de gestores de paquetes habilitados, sin dominios adicionales, SSH desactivado, sin puertos HTTP; privacidad Solo yo observada anteriormente. Habilidad de inicio PT0 revisada; script de instalación aún sin configurar. Codex informa lectura de f895fb96157bc099631be00e564d44fd72e9baef, proyecto /workspace/TGCV/web, instancia Node 24.22.3/npm 11.19.1 frente a objetivo 22.23.5/10.9.9. Rama mostrada main; selección efectiva de rama autorizada pendiente. No instalaciones ni validaciones según informe. Suite a11y aún exclusivamente local. Guardado comunicado por dirección, no inspección independiente posterior. Separar script técnico, habilidad de inicio, AGENTS, maestros y Prompt Inicial; reconciliar procedimientos y verificar controles efectivos antes de aceptación. No iniciar Fase 1, commits técnicos, publicación ni ampliación EXEC-004.
