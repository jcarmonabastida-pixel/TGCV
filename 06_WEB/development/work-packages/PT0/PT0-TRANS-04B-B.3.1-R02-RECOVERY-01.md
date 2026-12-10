# B.3.1-R02-RECOVERY-01 — Recuperación integrada del circuito hospedado

**Estado: PROPUESTO. Pendiente autorización de ejecución técnica y nuevos despachos.** Reemplaza el ciclo de diagnósticos fragmentados por **un único paquete de trabajo** con reparación, pruebas, publicación controlada y acreditación hospedada condicionada. H01 FAIL run https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48592418709. Base técnica autorizada por publicación previa `1c05cc9ac2b652119d93e65b57804535aa20d22e`; main no modificar. No prometer éxito sin ejecución efectiva.

## Causa conocida y causa aún desconocida

- Comprobado independientemente: J01 success (job real `149315707495`), J02 fail `149316624553`, J03/J04 skipped. J02 pasó aprovisionamiento AppArmor (origen SHA256, carga, etiquetas disponibles, política global Y/1); falló en menos de un segundo en la observación externa, sin propuesta.
- Defecto de observabilidad confirmado en código: `web/feedback-poc/b_sandbox.py:130–142` retiene stderr de `linux/b_observe.py` y lanza `j02-external-observation` por rc !=0 antes de leerlo. `linux/b_observe.py:135–147` emite causas específicas a stderr. El error real **no está identificado**. Una etiqueta de perfil cargado **no** prueba confinamiento efectivo.
- `test_r02.py` utiliza fixtures y mocks para etiquetas y provisión; `test_b_guards.py` prueba seccomp fuera de Bubblewrap/AppArmor. Ambas son evidencia valiosa pero no sustituyen observación del proceso real hospedado.
- Custodia fuente privada ya realizada: `jcarmonabastida-pixel/TGCV-Evidence` commit `30531e3812b65494a2bf21c51c7dfad98f926051`, directorio `06_WEB/PT0/PT0-FEEDBACK-LINUX-002/R02-H01-48592418709/`, ZIP original J01 y logs completos J01/J02. TAR original temporal Codex no recuperado.

## Programa unificado y límites propuestos

Duración máxima propuesta 90 minutos de implementación/validación Cloud en hasta dos ciclos de corrección; **máximo dos despachos hospedados** (el segundo solo si está justificado por causa acreditada y reparación validada), cada uno 30 minutos máximo con vigilancia/cancelación; cero despachos automáticos, cero reintentos de jobs, sin main, F1, B.3.2, TinyFish, credenciales reales, relajar AppArmor global, modo enforce, seccomp, D03–D08, permisos Git o límites temporales/Git. Controles de disparadores y publicaciones con lectura de SHA y fast-forward; commit técnico(s) solo si se autorizan explícitamente con este paquete. Cualquier incertidumbre causal tras el primer hosted no habilita automáticamente un segundo lanzamiento.

### Fase 1 · Diagnóstico que no pierde evidencias

1. Cambiar únicamente los módulos y pruebas **mínimos**, fundamentados por diff y revisión. En `b_sandbox.observe`, antes de rechazar por retorno no cero, capturar stdout/stderr acotados, retorno, elapsed y clase de error segura; usar lista cerrada de motivos de `b_observe` o código opaco de fallo, no volcar secretos ni rutas sensibles. El observador debe continuar ejecutándose como raíz externamente, con su timeout, RLIMIT, proceso supervisado, no heredar descriptores prohibidos, sin credenciales y fail-closed. No sustituir la observación real por mocks.
2. Emitir causa fiable incluso con observador sin stdout, stdout malformado/mayor de 4096, stderr excesivo, timeout, señal o error previo al Python. No elevar a PASS al detectar problema de diagnóstico.
3. Añadir tests unitarios/focales de retorno no cero, truncamiento/mensaje permitido, stdout inválido/vacío, causa desconocida, agotamiento, supervisión y ninguna propuesta al fallo; contraste de perfiles, política y negaciones. Proteger los tests históricos y B12. No hacer cambios de permisos para obtener PASS.
4. Si el diagnóstico revela un defecto de criterio (etiqueta, /proc, mountinfo, seccomp, límites), corregir **solo** el criterio erróneo con prueba positiva y negativa que demuestre que conserva o refuerza el aislamiento real. Ante exigencia de relajación no justificada, STOP.

### Fase 2 · Regresión y publicación controladas

Antes de push: revalidar base exacta y árbol candidato, diff y allowlist, YAML/actionlint/Bash, pruebas focales, LINUX-002, 50/51 B12 histórico ERROR bajo alcance E01 **solo en árbol previo**, 20/23 TypeError auxiliares históricos, `npm run validate` con 8/8 Vitest/build. Cualquier cambio en workflow protegido requiere **nueva aceptación explícita de excepción B12 para el árbol nuevo**; no extender E01 del árbol R02 automáticamente. Aplicar checks Git y trigger antes de cada push; no afirmar cobertura de webhooks/Apps HTTP403. Para cada commit verificación de padre, árbol, rutas, blobs y Actions/PRs; vigilancia controlada. Sin publicación si controles de seguridad no están claros.

### Fase 3 · Prueba hospedada decisiva

Una vez publicado un candidato validado y autorizado, ejecutar 1 `workflow_dispatch` correction en Ubuntu 24.04 con SHA/control exacto, J01–J04 y límites 30min. Extraer **también en FAIL** stdout y stderr seguros del observador, motivo discriminado, exit, tiempo, identidad efectiva de proceso, políticas cargadas, /proc, todos los jobs, SHA de artefactos, retención y custodia privada. Si J02 pasa, acreditar selectivamente CF01–CF04 y B01–B12 efectivamente observados, J03/J04 con navegador real. Si falla, documentar causa exacta y STOP, excepto si dentro de los dos ciclos autorizados cabe corrección causal validada sin ampliar perímetro: nuevo candidato/publicación controlada y **único** segundo hosted; no hacer rerun sin cambio. Si la causa exige alcance o excepción no aprobados, STOP y elevar una decisión única.

## Condiciones de aceptación

- Captura diagnóstica persiste incluso si J02 aborta. Error explícito compatible con redacción y límites, código no filtra credenciales.
- Ninguna prueba pasa mediante ocultación de aserciones o reducción de defensas. Fuente real y comparativa mock-vs-host separadas.
- CF01: etiquetas **efectivas**, seccomp modo/filtros y denegación IPv4/IPv6 dentro, positivo exterior, perfil hash y AppArmor global intactos.
- CF02: D03–D08 efectivas, montaje, descriptores, credenciales ausentes, snapshots finales.
- CF03: fallo cerrado, cleanup/pids, límites y cancelación conforme evidencia efectiva.
- CF04: cuarentena, CAS, límites de Git, J03→J04, revalidación real Chromium/Firefox/WebKit.
- J01–J04 PASS integrado o FAIL/STOP **causal y reproducible** con evidencia durable. La meta es salida del bucle de fallos opacos; no prometer PASS antes de acreditarlo.

## Entregables e información a Dirección

Un informe único por paquete (no minientregas fragmentadas), trazas, diff, resultados y regresiones, run IDs, artefactos, dictamen, carencias, enlaces permanentes, custodia privada y actualización de ficha/Progress/Decision Register previa relectura. Mantener `main` y el circuito de producción sin modificaciones. **La autorización de H01 ya consumida no se reutiliza para ninguna ejecución nueva.**


### RECOVERY-01 — autorización expresa (2026-12-10)
Dirección aprueba el paquete integrado: implementación y validación Cloud hasta 90 minutos y dos ciclos, publicación técnica condicionada y hasta dos despachos hospedados de máximo 30 minutos cada uno, segundo únicamente tras causa acreditada y reparación validada. Mantener todos los controles, vigilancia, custodia y límites de la ficha. No main, B.3.2, F1 ni TinyFish. E01/E02 anteriores no se amplían automáticamente; nuevas excepciones de seguridad o preservación fuera del alcance requieren decisión expresa. Estado AUTORIZADO, pendiente ejecución. No fragmentar en autorizaciones menores dentro del perímetro.

## Rectificación de selección y resolución de puerta RECOVERY-01 (2026-12-10)
Dirección declara que la elección de «mantener STOP» fue **accidental**; no es una revocación del paquete RECOVERY-01 previamente autorizado. El STOP Cloud fue administrativo/prepublicación y preservó estado; candidato no publicado, sin commit ni despacho. Base técnica leída independientemente en `1c05cc9ac2b652119d93e65b57804535aa20d22e`; main `b77a2f8e169aa7adc503778dd464888b600fd81b`. Candidato Cloud informado, aún no recibido ni revalidado independientemente: árbol `0b7174e9cee5d7ac8c66c65119ecf89bb537cbd5`, diff SHA256 `875b376a576207356171d8723483fd6bbef549e97f54b10868bab3de0f4d630c`, cambia solo `web/feedback-poc/b_sandbox.py`, `web/feedback-poc/linux/b_observe.py`, `web/feedback-poc/test_r02.py`. Codex informa regression 65/66 vs 59/60, B12 ERROR histórico por diferencia workflow previo vs preservación, focales 15/15 vs9/9, Linux11/11, diagnósticos20/23, npm validate PASS. No nueva ejecución hospedada.

**Resolución técnica de Dirección incorporada conforme a autorización de recuperar integralmente y rectificación inequívoca:** queda aceptada **para evaluación de publicación** la excepción E01-R (B12 ERROR) únicamente si el workflow del candidato es idéntico al de H01 y el árbol exacto es `0b7174e9cee5d7ac8c66c65119ecf89bb537cbd5`. No extender a otro árbol; no modificar B12, ni reinterpretar ERROR como PASS. Se mantiene la aceptación condicionada E02-R de incertidumbre administrativa de hooks/Apps exclusivamente para un único push vigilado de ese árbol, previa confirmación de las demás garantías y de que no existe automatismo concreto incompatible. GitHub Evidence: revisión independiente constata repositorio privado, cero `.github/workflows/*` en árbol main y 0 runs visibles; **no acredita** que Actions esté deshabilitado, porque el endpoint de configuración Actions está inaccesible por el conector. No registrar «Actions disabled» como hecho. Depósito privado puede seguir si no hay workflows activos y se acota la vigilancia, dejando configuración no verificable y riesgos externos explícitos; el eventual push técnico y el hospedado deben cumplir los límites ya aprobados del paquete. El revisor no ha recibido ni verificado los bytes del TAR temporal `work/RECOVERY-01-STOP.tar.gz` (438? no, reportado sin inspección), SHA256 comunicado `109b1fc167d3abb9493a843d6c2812debf25e922338a3108cb4e9a8650154c42`; no atribuirlo a custodia duradera. El alcance aquí es documentación/rectificación; publicación y despachos no se han realizado desde este chat.
