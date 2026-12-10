# PT0-TRANS-04B · B.3.1-R02-P01-R01 — Diagnóstico focalizado previo a la publicación

**Estado: PROPUESTO. Ejecución no autorizada; sin publicación técnica ni activación.** Preparación documental tras STOP de P01. Ficha antecedente `PT0-TRANS-04B-B.3.1-R02-P01.md`, último dictamen commit `0885ea7095cc8eaae9796b0f133f4bd32f9304c3`. Autoridad de la publicación P01 anterior no autoriza reintentos, commits ni push en este paso.

## Objetivo y límites
Despejar solo los dos bloqueos residuales para una futura autorización P01-R02 de publicación: regresiones no comparadas limpiamente (B12 y `test_safe_stop_on_unsuitable_platform`), y riesgo de disparadores externos con visibilidad de webhooks HTTP403. No modificar código ni controles para hacer pasar las pruebas.

**Perímetro propuesto:** Codex Cloud, 30 min, un ciclo focal, checkout aislado de `web/pt0-feedback-poc` en la base exacta `2406d8eb3d28f84920f1e79804c076cbfb89586c` y candidato R02 reconstruido únicamente en worktree no publicado desde Exchange commit `a347998f5c5c5e56720bd6c22714e93347a08343`, árbol esperado `22b5801281d044d950c411e1b7fd43c3cea52500`. Sin instalaciones ni nuevas dependencias, salvo npm ci si falta y ya existe lock. No modificar repositorios ni persistir artefactos en Exchange en esta fase, salvo autorización separada.

## R01 · B12 comparativa
Antes de ejecutar, obtener y comprobar el objeto histórico de preservación `7052a8cd66058cd047e8372d0019e4bd9d70b843`, la base previa `e3c9c84cf36f3b2bbe73bc4a0bdc3cca0d70928f` y las referencias adicionales usadas por la suite; verificar localmente que `git cat-file -e` y `git diff` funcionan antes de declarar los checkouts listos. Ejecutar misma suite de regresión, mismos comandos y mismas variables en (a) base limpia y (b) candidato, recoger salida completa, exit, casos y trazas. Registrar si B12 produce el mismo error histórico o diferencias legítimas; nunca reinterpretar error como PASS.

## R02 · Fallo de plataforma
Ejecutar `test_safe_stop_on_unsuitable_platform` aislado y dentro de su suite en ambos estados, mismo entorno, varias repeticiones suficientes para detectar intermitencia dentro del presupuesto. Documentar dependencias del caso (variables de entorno, PATH, selector de plataforma, permisos, proceso/limpieza, mock, fixture y estado mutable), traza y condición causal. Rechazar explicaciones hipotéticas sin reproducción. No tocar `test_feedback.py` ni los tests históricos y no modificar el código del candidato. Si el fallo sigue incierto, STOP y dictamen sobre residual.

## R03 · Disparadores y webhooks
Reauditar TODOS los workflows activos pertinentes y triggers `push`, `pull_request`, `workflow_run`, `repository_dispatch` y `workflow_dispatch` visibles con filtros por rama y ruta; incluir posibles consumidores de `workflow_call` y estado de workflows antiguos. Reconfirmar PRs y reglas de rama accesibles de solo lectura y señales de apps integradas cuando permisos lo permitan. Un 403 de `/hooks` significa **no visibilidad administrativa**, no demuestra que existan ni que no existan webhooks. Diferenciar automatismos nativos demostrados ausentes para el cambio de riesgos externos desconocidos; evaluar si queda una vía razonablemente verificable con permisos disponibles o si la falta de cobertura exige una verificación de administrador previa al push. No intentar alterar webhooks, permisos, integraciones o políticas.

## Entregables y puerta siguiente
Informe de reproducción comparada base-candidato, referencias Git efectivamente usadas, trazas de caso de plataforma, matriz de triggers y limitaciones de webhooks, riesgo residual, dictamen `APTO PARA SOLICITAR NUEVA AUTORIZACIÓN P01-R02` o `STOP`. Nunca declarar seguro un push exclusivamente por ausencia de runs anteriores, ni convertir 403 en bloqueo administrativo universal sin examen de controles alternativos. Preparar instrucciones verificables de publicación por separado; **ningún commit técnico, push, despacho Actions, PR, cambio en main, B.3.2, F1 ni aceptación de confinamiento**. Cualquier ejecución requiere autorización expresa del usuario.

## Autorización expresa — 2026-12-10
Dirección autoriza el diagnóstico focalizado definido, 30 minutos y un ciclo, sin publicación ni Actions. Establece que limitaciones administrativas no deben bloquear indefinidamente el proyecto: distinguir riesgo residual, controles alternativos y decisión explícita, sin presumir ausencia de riesgo. No autoriza push ni cambios de permisos.
