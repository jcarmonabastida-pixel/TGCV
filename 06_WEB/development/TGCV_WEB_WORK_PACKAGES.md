# TGCV — Paquetes de trabajo

## Decisión operativa vigente — DEC-PT0-CLOUD-004 (2026-12-11)

[Decisión aprobada por Dirección](work-packages/PT0/DEC-PT0-CLOUD-004.md). Arquitectura B vigente: Codex Cloud ingeniería y corrección; GitHub fuente de verdad; Actions navegador y control independiente; realimentación humana. Circuito autónomo PT0-TRANS-04B/C y PT0-C-MOUNT-CONTRACT-001 congelados, no bloqueantes para F1. Esta decisión prevalece sobre dependencias históricas contradictorias. R03 abierta, C01–C04 STOP, 7/11 despachos consumidos, cuatro reservados, API 0 USD reportado. PT0 pendiente de aceptación mínima por vía B; F1 no iniciada ni autorizada. Sin nuevos despachos ni cambios técnicos. Mantener todos los requisitos de calidad y aceptación.


## 2026-12-11 · Recepción PT0-CLOUD-NATIVE-POC-001 (no equivale a aprobación de Dirección)

**Evidencia comunicada y recepción documental:** [informe P01–P07](work-packages/PT0/PT0-CLOUD-NATIVE-POC-001-RESULT.md), recuperado como declaración del ejecutor; logs temporales no depositados ni revisados independientemente. Codex Cloud: validaciones técnicas PASS, 8/8 unitarias; 0/3 motores Playwright con navegación efectiva y sandbox exigido. Chrome gestionado: fixture funcional/responsive/axe 6/6 PASS, sin integración CDP/Playwright acreditada y sin suite TGCV E2E ejecutada. Arquitectura A **no acreditada**; arquitectura B (Codex Cloud + GitHub Actions navegador + realimentación humana) **recomendada, pendiente de decisión expresa de Dirección**. La automatización avanzada PT0-C/R03 queda no bloqueante si se acepta B, pero R03 abierta y C01–C04 operativos en STOP. 7/11 despachos consumidos, cuatro reservados, ninguno nuevo; API 0 USD. Antes de F1 comprobar workflow navegador, disparadores, suite/a11y, procedimiento de informes y aprobación de puerta. No alterar main ni ejecutar Actions por recepción documental.


Candidato de consolidación documental integral · 2026-12-09

Este documento organiza alcance, dependencias, entregables y puertas de aceptación. El [Plan Maestro](TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md) establece la arquitectura; [Codex Workflow](TGCV_WEB_CODEX_WORKFLOW.md) establece el procedimiento; Development Progress registra el estado efectivo. Ninguna ficha histórica ni esta planificación constituye una autorización nueva.


**Actualización administrativa vigente (2026-12-11).** [Recepción y dictamen](work-packages/PT0/PT0-C-ADMINISTRATIVE-EVIDENCE-001.md): ruleset activo con cuatro reglas y excepción administrador, rama todavía inexistente; entorno y cuenta de servicio acreditados visualmente; gpt-5.5 permitido; proyecto 0/10 USD con límite estricto. Permisos visibles de clave coherentes, inventario completo pendiente. C01–C04 STOP hasta protección efectiva, permisos efectivos, transporte productivo y conexión terminal J03/J04. 6/10 despachos consumidos, cuatro productores C reservados; W-001/002/003 ejecutados, J04 pendiente y ningún W adicional autorizado; Plus-first. Sin autorización de API real ni publicación operativa. PT0 abierto, F1 no iniciada.

## Visión de conjunto

| Fase | Resultado | Puerta de avance |
|---|---|---|
| F0 | Entorno Cloud-first acreditado y documentación operativa | PT0.7 y aceptación expresa |
| F1 / SP1 | Web principal bilingüe | Diagnóstico inicial autorizado y aceptación por página |
| F2 / SP2 | Contenidos, libro y sincronización editorial | Fidelidad editorial y técnica |
| F3 / SP3 | Expedientes científicos trazables | Aprobación científica y permisos por artefacto |
| F4 / SP4 | Playground, Demostrador Integrado TGCV y exploradores de Learning | Diseño aprobado y aceptación de cada experiencia |
| F5 | Validación integrada | Aceptación de candidato; publicación separada |

![Planificación general del desarrollo](figures/planificacion-general.svg)

Se mantienen 41 paquetes de primer nivel y cinco SP2-IE aprobados. El desglose de Learning es provisional. El número de paquetes no mide duración ni avance.

### Selección operativa por paquete

**DEC-PT0-C-INTEGRATED-HOSTED-001 — Dirección, 2026-12-11.** Autorizada publicación auxiliar de las 11 rutas del candidato exacto (base a17a9baa0bcc896d9135c2ef7a5ca7f62bd06efe, árbol 43ed7475d54c1fce6621784ae1de7368ad380bc6, paquete b2b572bd69b03eac986032849e0d11203ae6065e) exclusivamente en `web/pt0-c-trust-witness`, y un único despacho witness C03 Ubuntu 24.04, condicionado a preflight de seguridad, identidad, triggers y coste. Intento 1, cero reintentos, máximo 30 minutos, API USD 0, coste runner previsto USD 0 sujeto a verificación. Aplicar DEC-DEV-ADMIN-CONTINUITY-001. Techo ampliado de 10 a 11: 6 consumidos, 1 W autorizado condicionado, 4 productores reservados. Sin cambios adicionales de código, main, rama operativa, permisos, secretos, rulesets ni ejecución C01–C04. Si falla, evaluar viabilidad y alternativas de arquitectura, sin nuevo ciclo automático de parches/despachos. Si PASS, revisión independiente de R03 sin cierre automático de PT0. PT0 abierto, F1 sin iniciar.

**PT0-C-INTEGRATED-ACCEPTANCE-001 · revisión independiente (2026-12-11):** [dictamen final](work-packages/PT0/PT0-C-INTEGRATED-ACCEPTANCE-INDEPENDENT-REVIEW-001.md). Paquete [b2b572bd](https://github.com/jcarmonabastida-pixel/TGCV/tree/b2b572bd69b03eac986032849e0d11203ae6065e/06_WEB/development/work-packages/PT0/PT0-C-INTEGRATED-ACCEPTANCE-001) comprobado: cuatro SHA-256 PASS, inventario 11/11, objetos base 7/7, reconstrucción independiente de 11/11 blobs posteriores y árbol `43ed7475d54c1fce6621784ae1de7368ad380bc6` PASS. Las cautelas TAR exterior y semántica STOP se consideran resueltas **en diseño y pruebas locales**, no equivalen a ejecución positiva hospedada: parser USTAR/PAX con límites 128 MiB / 8192 cabeceras / 112 MiB payload / 32 MiB fichero, preflight sin extracción/ejecución y nueva verificación dentro de J04; Gate → registro canónico de admisión con digest/contexto → STOP `terminal_diagnostic` con `j04_positive_evidence=false` y evidencia de éxito separada. 28 Python y 4 JS PASS **reportadas por productor, no reejecutadas en revisión independiente**; Cloud bloquea correctamente `LAUNCH_APPARMOR`. **APTO condicionado para solicitar acreditación hospedada delimitada, NO autorización de publicación ni despacho; J04, Chromium, R03 siguen pendientes.** 6/10 despachos consumidos, 4 productores C reservados, 0 API real reportada, C01–C04 y publicación operativa STOP, PT0 abierto y F1 sin iniciar.

**PT0-C-INTEGRATED-HOSTED-001 · Acreditación hospedada FAIL en montajes.** Run 48810972658, intento 1. Gate, fixture/TAR exterior y preparación PASS; worker detuvo en `WORKER_MOUNTS / REJECTED / NA`. Artefacto STOP verificado y vinculado a la admisión. Sin prueba positiva J04, sin reintentos ni API. 7/11 consumidos y cuatro productores reservados. C01–C04 y publicación operativa STOP, R03 abierta, Plus preferente, USD 10, PT0 abierto y Fase 1 sin iniciar. [Informe y evaluación de viabilidad](work-packages/PT0/PT0-C-INTEGRATED-HOSTED-001.md).

**PT0-C · Cautelas de aceptación verificadas localmente.** Candidato único con TAR Git acotado y verificación exterior sin extracción, y STOP ligado al registro y digest de admisión con evidencia positiva J04 explícitamente falsa. 28 pruebas Python y cuatro comprobaciones JavaScript PASS; R03 hospedada pendiente. C01–C04 y publicación operativa STOP, 6/10 despachos consumidos, cuatro productores reservados, cero API, Plus preferente y USD 10. [Paquete consolidado](work-packages/PT0/PT0-C-INTEGRATED-ACCEPTANCE-001/README.md).

**PT0-C-INTEGRATED-RESOLUTION-001 · revisión independiente (2026-12-11):** [dictamen](work-packages/PT0/PT0-C-INTEGRATED-RESOLUTION-INDEPENDENT-REVIEW-001.md). Integridad 4/4 SHA-256, 9/9 blobs Git tras aplicación independiente del parche y árbol `fee503b74f92ccab20a7cc533247e68da4eeda44` reconstruido: PASS. Se reproduce de forma independiente con Git 2.47.3 la incompatibilidad shallow anterior (fetch rc0, checkout rc128) y el PASS de `--depth=1`; productor declara reproducción Git 2.56.1 y 23/23 pruebas Python + 4/4 JS PASS (no reejecutadas por revisor). Contrato común `fixtures.py`, preflight previo a npm/Chromium, handoff con digest y STOP JSON separado inspeccionados favorablemente. **Candidato técnico APTO CONDICIONADO**, sin acreditación positiva hospedada J04/Chromium. Cautelas: controlar tamaño/entradas, enlaces y procedencia del TAR ahora analizado en runner confiable; `identity_verified` del STOP presupone admisión previa, no la reemplaza. Sin autorización nueva de código, publicación, despacho o API. **6/10 consumidos**, cuatro productores reservados, ningún W adicional autorizado; PT0 abierto, Fase 1 no iniciada, C01–C04 y publicación operativa STOP.

**PT0-C-INTEGRATED-BLOCKER-DIAGNOSIS-001 · revisión independiente del bloqueo W-001/002/003 (2026-12-11):** [Diagnóstico sistémico](work-packages/PT0/PT0-C-INTEGRATED-BLOCKER-DIAGNOSIS-001.md). W-003 [run 48796482215](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48796482215) FAIL `WITNESS_FIXTURE/SUBPROCESS/128` antes de J04. En el log de Actions el checkout real empleó `--depth=1`; `fixtures.py` importa ese checkout shallow mediante `git fetch <local> <SHA>` sin profundidad explícita. Experimento independiente con Git 2.47.3 reprodujo fetch con advertencia de raíz shallow rechazada y checkout `FETCH_HEAD` rc128; `git fetch --depth=1`, `--update-shallow` o fuente completa dieron PASS. **Causa histórica probable de W-003, no demostrada sin stderr del Git hospedado**; posible antecedente W-002. Riesgo transversal a W/J01/J02/C04 y terminal. Exigir **una sola corrección integrada y validación de contrato Git shallow/full**, preflight de fixture antes de npm/Chromium, prueba sintética completa de capas, diagnóstico seguro por subcomando y evidencia FAIL separada de prueba positiva J04, sin relajar aislamiento. **No se autoriza otro despacho, código ni publicación**: 6/10 consumidos, 4 productores reservados; C01–C04 y publicación operativa STOP, R03 pendiente, PT0 abierto, Fase 1 no iniciada.

**DEC-PT0-C-TRUST-W-003 — Dirección, 2026-12-11.** Autorizada publicación auxiliar exclusivamente del candidato W-003 revisado (base 9b9901e95e2a0e174cb3f4517fab1120fbf95f32, árbol 8101214c1bbfac6101afde7462d6a2ae10d8b398, 11 rutas) en web/pt0-c-trust-witness y un único despacho hospedado witness C03 Ubuntu 24.04, condicionado a preflight de seguridad, identidad, compatibilidad de inputs y coste, intento 1, cero reintentos, máximo 30 minutos, cero API, coste incremental previsto USD 0 sujeto a verificación. Aplicar DEC-DEV-ADMIN-CONTINUITY-001 y vigilancia compensatoria tras push. Sin modificaciones adicionales del candidato, main, rama operativa, permisos, secretos, rulesets, productores ni consumidores C. Máximo 10 despachos: 5 consumidos, 1 W condicionado y 4 productores reservados. J04 pendiente, C01–C04 y publicación operativa STOP, PT0 abierto, F1 sin iniciar.

**PT0-C-TRUST-W-003 · revisión independiente (2026-12-11):** [dictamen y evidencias](work-packages/PT0/PT0-C-TRUST-W-003-INDEPENDENT-REVIEW-001.md). Integridad PASS: SHA-256 4/4; parche de 11 rutas aplicado independientemente contra base W-002 con blobs Git 11/11 y árbol reconstruido `8101214c1bbfac6101afde7462d6a2ae10d8b398` coincidentes. Contrato de nonce vinculado a despacho, diagnósticos de fases con esquema cerrado, rechazo de evidencias incompletas de aislamiento/Chromium y comprobación incremental de seccomp evaluados favorablemente por inspección estática. 16 pruebas Python y 4 JS reportadas PASS por productor, **no reejecutadas** por revisor. La causa histórica exacta del fallo hospedado W-002 no está demostrada; Cloud falla de forma segura en AppArmor. **APTO condicionado como candidato técnico**, no PASS positivo de J04 ni autorización de publicación/ensayo. 5/9 despachos consumidos, cuatro productores reservados, ningún W adicional autorizado. C01–C04 y publicación operativa STOP, API real USD 0 reportados; PT0 abierto, Fase 1 no iniciada.

**Revisión independiente W-002 (2026-12-11):** [run 48789461959](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48789461959), intento 1, 54 s: npm/cache y Chromium PASS; `Verify the terminal handoff and run J04` FAIL con `CalledProcessError` sin fase/código de subproceso, limpieza PASS, cero artefactos, J01/J02/C04_negative SKIPPED. El código de `hosted_terminal.py` puede ocultar un error Git del fixture o la llamada a `launch_j04.py`; no se ha determinado cuál, por lo que J04 no está acreditado ni hay prueba de vulneración de frontera. Diagnóstico focal propuesto: fase y returncode sanitizados en supervisor confiable, reproducción del fixture Git y pruebas negativas sin despacho; no se autoriza publicación técnica ni otro ensayo. **5/9 despachos consumidos, cuatro productores C reservados; ningún W adicional autorizado**, API real USD 0 reportados; C01–C04 y publicación operativa STOP, PT0 abierto, Fase 1 no iniciada. [Dictamen](work-packages/PT0/PT0-C-TRUST-W-002-INDEPENDENT-REVIEW-001.md).

**DEC-PT0-C-TRUST-W-002 — Dirección, 2026-12-11.** Aprobada actuación correctiva integrada: corregir configuración npm duplicada en hosted_prepare.sh mediante dos archivos vacíos distintos y privados; verificar con npm 10.9.9 sin despacho y revisar preventivamente el aprovisionamiento restante. Solo tras PASS de controles, publicar nuevo commit delimitado en web/pt0-c-trust-witness y efectuar un único nuevo despacho W sin API, intento 1, cero reintentos, máximo 30 minutos, coste verificado. Aplicar DEC-DEV-ADMIN-CONTINUITY-001. No ampliar diff sin autorización, no modificar main, secretos, permisos, rulesets ni rama operativa; no ejecutar productores C ni consumidores. Máximo 9 despachos: 4 consumidos, 4 productores reservados, 1 nuevo W condicionado. C01–C04 STOP, PT0 abierto, F1 sin iniciar, API 0/10 USD.

**Dictamen independiente W fallido (2026-12-11):** [run 48786842075](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48786842075), intento 1, 35 s, `terminal` FAIL en `hosted_prepare.sh` por npm 10.9.9 (`--userconfig /dev/null --globalconfig /dev/null`, doble carga); GitHub confirma Gate/checkout/setup-node PASS, J04 y artefacto SKIPPED, J01/J02/C04_negative SKIPPED. Corrección focalizada propuesta: dos ficheros npmrc vacíos, distintos y privados, manteniendo `env -i` y controles de seguridad; aún no publicada ni validada en runner. **W consumido, 4/8 despachos; ningún nuevo W autorizado**, cuatro productores reservados. C01–C04 y publicación operativa STOP, API real 0/10 USD; PT0 abierto y F1 sin iniciar. [Postmortem independiente](work-packages/PT0/PT0-C-TRUST-W-POSTMORTEM-INDEPENDENT-001.md).

**DEC-PT0-C-TRUST-W-RESIDUAL-001 — Dirección, 2026-12-11.** Aceptación expresa del riesgo residual de disparadores externos no inventariados exclusivamente para un único push de creación de `web/pt0-c-trust-witness`, candidato W árbol `bb9d1ef30fe4d533c28eb6a3145e3d9fad5c09b1`. No acredita ausencia de webhooks/Apps. Mantener todos los demás controles de preflight, verificar inmediatamente eventos/runs tras push; anomalía = STOP antes del despacho. Un único W sin API, intento 1, cero reintentos, máximo 30 minutos, coste verificado. Sin main, rama operativa, productores C, consumidores, cambios de permisos/secretos/rulesets. 3/8 consumidos, W pendiente. Dirección plantea una regla permanente AGENTS para evitar recurrencia; su alcance general queda pendiente de aprobación expresa.

**Dictamen independiente del bloqueo W (2026-12-11):** informe productor `1d413ed8` constata reconstrucción del candidato y STOP antes de publicar/ejecutar; el revisor comprobó workflow 446927310 activo y repo público, sin acceso administrativo suficiente para acreditar webhooks/Apps disparadores externos. **STOP de push auxiliar y despacho W** hasta constatación autenticada de Dirección o aceptación expresa, limitada a un único push de rama `web/pt0-c-trust-witness`, del riesgo residual de disparadores externos desconocidos. La aceptación no elimina las demás condiciones de preflight ni autoriza C. Sin run W ni gasto API; 3/8 despachos consumidos, cuatro productores C reservados, uno W pendiente. [Revisión independiente](work-packages/PT0/PT0-C-TRUST-W-PREFLIGHT-INDEPENDENT-REVIEW-001.md).

**PT0-C · Resolución integrada para revisión independiente.** Reproducción del defecto shallow con Git real, corrección en el fixture compartido y verificación del árbol antes de aprovisionar. Diagnóstico seguro por subfase, STOP diferenciado y pruebas locales PASS. R03 hospedada pendiente. C01–C04 STOP, cero nuevos despachos y cero API, 6/10 consumidos y cuatro productores reservados. [Paquete único](work-packages/PT0/PT0-C-INTEGRATED-RESOLUTION-001/README.md).

**PT0-C-TRUST-W-003 · Ensayo hospedado FAIL antes de J04.** Run 48796482215, intento 1, aprovisionamiento exterior y limpieza PASS. Diagnóstico `WITNESS_FIXTURE / SUBPROCESS / 128`; sin evidencia positiva de J04 o Chromium confinado, cero artefactos, reintentos y API. 6/10 consumidos y cuatro productores reservados. C01–C04 y publicación operativa STOP, Plus preferente, USD 10, PT0 abierto y Fase 1 sin iniciar. [Informe consolidado](work-packages/PT0/PT0-C-TRUST-W-003-HOSTED-001.md).

**PT0-C-TRUST-W-003 · Candidato documental para revisión.** Reproducción Git local, diagnóstico de fases sin salida cruda y controles de evidencia J04 reforzados. La causa hospedada exacta de W-002 permanece indeterminada y R03 sigue sin acreditación positiva. Cero nuevos despachos o API. C01–C04 y publicación operativa STOP, 5/9 despachos, Plus preferente, USD 10, PT0 abierto y Fase 1 sin iniciar. [Informe consolidado](work-packages/PT0/PT0-C-TRUST-W-003/README.md).

**PT0-C-TRUST-W-002 · Corrección npm PASS; acreditación J04 pendiente.** El único nuevo W (48789461959, intento 1) superó el aprovisionamiento y falló posteriormente con `CalledProcessError` sin fase interna identificada. Sin artefactos, reintentos ni API. 5/9 consumidos y cuatro productores reservados. C01–C04 y publicación operativa STOP; Plus-first, USD 10, PT0 abierto y Fase 1 sin iniciar. [Informe consolidado](work-packages/PT0/PT0-C-TRUST-W-002.md).

**PT0-C-TRUST-W-001 · W ejecutado, J04 no ejecutado.** Aplicadas DEC-PT0-C-TRUST-W-RESIDUAL-001 y DEC-DEV-ADMIN-CONTINUITY-001. Rama auxiliar y árbol verificados, sin actividad inesperada visible antes del despacho. Run 48786842075, intento 1, FAIL antes de J04 por doble carga de `/dev/null` en la configuración npm. Cero artefactos, cero API y cero reintentos. 4/8 consumidos y cuatro productores reservados. C01–C04 STOP, publicación operativa STOP, Plus-first, USD 10, PT0 abierto y Fase 1 sin iniciar. [Dictamen W](work-packages/PT0/PT0-C-TRUST-W-001.md).

**DEC-PT0-C-TRUST-W-001 — Dirección, 2026-12-11.** Custodia Ed25519 privada y cifrada aceptada, sujeta a implantación y cotejo independiente de huella; relevo humano supervisado aceptado excepcionalmente solo para PT0, sin equivalencia con automatización end-to-end. Autorizada exclusivamente publicación auxiliar delimitada del candidato W en `web/pt0-c-trust-witness` y un único despacho `witness` sin API, intento 1, cero reintentos, ventana máxima 30 minutos, condicionados a preflight de seguridad, identidad, disparadores, registro e inputs del workflow y coste de runner. Conservar ancla inerte, sin entorno de pago ni secreto real. Cuatro consumidores adicionales NO autorizados. C01–C04 y publicación operativa STOP; sin cambios en main, secretos, permisos ni rulesets. Máximo 8 despachos: 3 consumidos, 4 productores reservados, 1 W autorizado condicionado. USD 10 API, Plus-first; PT0 abierto y F1 no iniciada.

**Dictamen independiente TRUST-CLOSURE (2026-12-11):** integridad de `PT0-C-TRUST-CLOSURE-001` verificada: 3 SHA-256 de archivos recalculados y coincidentes, 23 rutas de parche cotejadas; árbol reconstruido por productor, no repetido; cuatro pruebas locales PASS del productor, no repetidas. **R01** ancla Ed25519 productiva sin fijar y custodia interactiva sin acreditar; **R02** relevo humano entre runs como excepción de PT0 pendiente de aceptación, consumidor hospedado aún no probado; **R03** testigo J04 con Chromium/caché/aislamiento aún no ejecutado; R04 y R05 STOP. Propuesta de 5 despachos extra no autorizada; se recomienda decisión escalonada (primero un único testigo sin API en rama auxiliar; 4 consumidores solo tras su PASS y puertas restantes). No equiparar relevo humano con automatización end-to-end. Mandato vigente 3/7 consumidos y 4 productores reservados, API objetivo 10 USD, Plus-first; C01–C04 STOP. [Dictamen independiente](work-packages/PT0/PT0-C-TRUST-CLOSURE-INDEPENDENT-REVIEW-001.md).

**Dictamen independiente R01–R03 (2026-12-11):** candidato corregido `fa05f833`, parche de 18 rutas con SHA-256 recalculado y coincidente; ocho pruebas locales PASS comunicadas, no repetidas; árbol Git reconstruido por productor, no repetido por revisor. **R01** firma Ed25519 PASS con clave de prueba, pero ancla pública productiva sigue siendo marcador inerte; **R02** vinculación caso/run/workflow/nonce y rechazos PASS locales, falta orquestación hospedada confiable J03/J04; **R03** lanzador J04 PASS de construcción/rechazo, sin ejecución positiva confinada. **R04** rama protegida ausente y **R05** transporte API productivo sin acreditar. **C01–C04 API real STOP**, 3/7 despachos consumidos y cuatro C reservados, 10 USD objetivo, Plus-first. [Dictamen independiente](work-packages/PT0/PT0-C-OPERATIONAL-CORRECTION-INDEPENDENT-REVIEW-001.md).

**Dictamen independiente C-OPERATIONAL (2026-12-11):** parche documental de 13 rutas, SHA-256 recalculado y coincidente; 5/5 pruebas locales comunicadas, no repetidas; árbol anunciado no reconstruido independientemente. Workflow J01/J02 manual y consumidor terminal J03/J04 revisados estáticamente, C04 sin inferencia. **APTO para corrección focalizada, STOP publicación en web/pt0-codex-real y C01–C04 API real** hasta resolver: recibo económico con origen confiable, vínculo caso/run/workflow en consumidor, aislamiento J04 realmente acreditado (red/credenciales/offline/navegador), preflight de árbol/branches y transporte productivo. 3/7 despachos consumidos y 4 C reservados; Plus-first, objetivo USD 10. [Revisión independiente](work-packages/PT0/PT0-C-OPERATIONAL-INDEPENDENT-REVIEW-001.md).

**Revisión independiente del ensayo hospedado C (2026-12-11):** run 48692932227, commit técnico 1c44bba, 48 s, intento 1, job success y artefacto con digest cotejado. Tres negativos PASS y positivo CLI→mediador→broker→LINUX-002→worker PASS **en topología ficticia**. El confinamiento conjunto sintético queda acreditado dentro de este alcance; transporte OpenAI productivo, protección efectiva de rama/permisos, disponibilidad del modelo y margen, y conexión terminal J03/J04 continúan pendientes. **C01–C04 API real STOP; 3/7 despachos consumidos, 4 reservados para C; Plus-first y USD 10 objetivo.** [Dictamen independiente](work-packages/PT0/PT0-C-BOUNDARY-HOSTED-INDEPENDENT-REVIEW-001.md).

**DEC-PT0-C-BOUNDARY-HOSTED-001 — Resultado operativo.** Ensayo hospedado de frontera C PASS con credencial ficticia, run 48692932227, intento 1, 48 s. Recorrido conjunto CLI–mediador–MCP–LINUX-002–worker verificado y tres negativos rechazados. El PASS se limita a la arquitectura ensayada. C01–C04 API real siguen STOP por puertas administrativas, transporte productivo y conexión terminal. Tres de siete despachos consumidos, cuatro reservados a C. [Resultado del ensayo conjunto CLI–LINUX-002](work-packages/PT0/PT0-C-BOUNDARY-HOSTED-001-REPORT.md).

[PT0-C-TRUST-CLOSURE-001](work-packages/PT0/PT0-C-TRUST-CLOSURE-001/README.md) prepara emisión y verificación Ed25519 en USD, consumidor posterior hospedado, testigo J04 y preflight de publicación. La propuesta requiere cinco despachos adicionales sin API (uno de testigo y cuatro consumidores) y aceptación expresa del relevo con revisión independiente. El mandato permanece en siete, tres consumidos y cuatro productores reservados. Pendientes ancla de Dirección, testigo positivo, publicación protegida y verificación productiva. C01–C04 STOP, USD 10 y Plus-first. PT0 abierto; Fase 1 sin iniciar.

Corrección R01–R03 preparada para revisión independiente. Recibo económico firmado y verificado por el mediador, vínculo de caso y nonce con el workflow y consumo terminal, lanzador J04 con namespaces y testigos de egress. Pruebas focales PASS local; quedan fijación de la clave pública de Dirección, acreditación positiva del J04 aislado, R04 y R05. C01–C04 operativos siguen STOP. [Candidato corregido y pruebas](work-packages/PT0/PT0-C-OPERATIONAL-CORRECTION-001-REPORT.md).

**C · Revisión independiente del mediador (2026-12-11):** candidato revisable de nueve rutas publicado únicamente como parche; tres negativos integrados PASS comunicados, positivo detenido en precheck por AppArmor ausente. Dictamen **APTO condicionado para decidir un ensayo hospedado adicional**; no autoriza publicación ni despacho. Consumidor terminal aún fuera del workflow C, puertas administrativas pendientes. C01–C04 con API real STOP; 2/6 consumidos y cuatro C reservados. [Informe](work-packages/PT0/PT0-C-BOUNDARY-RESOLUTION-001-REPORT.md) · [revisión independiente](work-packages/PT0/PT0-C-BOUNDARY-RESOLUTION-INDEPENDENT-REVIEW-001.md).

**Revisión independiente de frontera CLI y consumidor terminal (2026-12-11):** examen estático del informe y código en commit 031992e4. La prueba MCP con CLI real y credencial ficticia identifica que apply_patch permanece en el inventario; un filtro mock rechaza una llamada nativa y la ruta positiva alcanza un broker canario sin heredar marcador. No constituye mediador SSE completo ni vinculación obligatoria LINUX-002. Adaptador terminal inspeccionado, 5/5 pruebas comunicadas por productor; sigue sin conectarse a C. **C01–C04 API real STOP**, protección de rama/permisos/modelo/margen y aislamiento integrado pendientes. Propuesta única de implementación y evidencia administrativa pendiente de autorización expresa de Dirección; no incluye despacho adicional, nuevo permiso o gasto. [Dictamen independiente](work-packages/PT0/PT0-C-BOUNDARY-INDEPENDENT-REVIEW-001.md).

**Dictamen independiente H01–H06 (2026-12-11):** run hospedado 48688579260, 63 s, primer intento, 4/4 jobs success, tres artefactos recuperables, siete archivos en commit técnico. H02 y H06 PASS en su alcance; H05 PASS acotado con consumo terminal fuera de la ruta definitiva; H01, H03 y H04 PARCIAL. C01–C04 API real STOP: falta protección efectiva de rama/permisos, frontera obligatoria de todos los comandos del CLI y transporte/credencial, incorporación del control terminal al circuito C y comprobación de modelo/margen. **2/6 despachos consumidos, 4 reservados para C; API atribuida al ensayo: 0 USD comunicados.** [Revisión independiente](work-packages/PT0/PT0-C-PREFLIGHT-HOSTED-INDEPENDENT-REVIEW-001.md).

**Revisión independiente del preflight C (2026-12-11):** APTO para continuar preparación sin API, no para ejecutar C01–C04. Código remoto de control terminal y pruebas reproducibles inspeccionado, 17/17 atribuibles al productor, integración hospedada no acreditada; CLI y credencial simulados, C03 navegador bloqueado. Persisten STOP de seguridad, permisos, rama y conexión real. [Dictamen independiente](work-packages/PT0/PT0-C-PREFLIGHT-INDEPENDENT-REVIEW-001.md).

**CF03/B10 — revisión independiente (2026-12-11):** PASS/APTO restringido al vencimiento interno hospedado y limpieza de los dos procesos observados; run 48685796796, intento 1, 44 segundos, único artefacto JSON. [Dictamen independiente](work-packages/PT0/PT0-CF03-INDEPENDENT-REVIEW-001.md). Cancelación externa: contención PARCIAL (control de solo lectura y cancelación simulada, no ruta efectiva). C01–C04 NOT RUN y en STOP hasta completar aislamiento de credenciales/transporte, protección de rama, modelo/CLI y contención efectiva. PT0 abierto; sin gasto API de este ensayo.

Plus es la modalidad preferente de realimentación; Codex CLI en Actions con API de pago es auxiliar selectiva, acreditada y expresamente autorizada por paquete/caso. Páginas estáticas y detalle Starlight sin dependencia de API de pago; demás activos Plus por defecto. Playground y demostrador integrado son prioridades de eventual inversión, no autorización de gasto. No escalado automático a pago por fallo o cuota agotada. Retorno automático a Cloud no acreditado; distinguir intervención humana. No credenciales personales Plus en CI.

Cada ficha incluye modalidad de trabajo, modalidad de realimentación, autorización económica, presupuesto (cero API por defecto), límites y evidencias. No constituye un paquete adicional.

## F0 — Preparación del entorno y de Codex

PT0.7 incluye una auditoría exhaustiva de los doce documentos de desarrollo y los dos AGENTS.md activos (14/14): estructura, integridad, coherencia normativa y operativa, referencias cruzadas, separación de estados históricos y vigentes, autorizaciones, continuidad independiente desde GitHub y correspondencia con la línea base técnica acreditada. Resolver discrepancias y verificar remotamente las correcciones antes de solicitar aceptación expresa de dirección y autorización de F1. La revisión documental anterior no sustituye este control.

Objetivo: preparar y acreditar el entorno Cloud-first, las fuentes y las instrucciones antes de F1. El diagnóstico inicial de Codex es un paquete de solo lectura reservado a F1 tras cierre PT0 y autorización expresa. Entregable de fase: entorno preparado, instrucciones persistentes y conocimiento verificable del repositorio.

| Paquete | Alcance |
| --- | --- |
| PT0.1 | Verificar repositorio, rama y referencia autorizada (respaldo local histórico) |
| PT0.2 | Inventariar documentación y código |
| PT0.3 | Construir el mapa de fuentes autorizadas |
| PT0.4 | Preparar AGENTS.md raíz y específico de web |
| PT0.5 | Identificar comandos de desarrollo y validación |
| PT0.6 | Establecer la línea base técnica y visual de la Home |
| PT0.7 | Consolidar el plan maestro y las instrucciones |


### Modelo de ejecución de F0

PT0 se completa mediante los cinco pasos y la actividad intermedia 4B aprobados en DEC-PT0-CLOUD-003 y Plan Maestro capítulos 7–9 y anexo A, sin crear otra fase ni repetir evidencias válidas.

| Paso | Entregable | Estado |
|---|---|---|
| 1 | Maestros e instrucciones coherentes, esquema operativo y relectura remota | Cerrado en su momento; reconciliación integral en curso |
| 2 | Configuración Cloud mínima y habilidad de inicio sincronizadas | Cerrado documentalmente |
| 3 | Paquete Codex: workflow auxiliar estándar, integración Astro–Playwright y suite básica axe | Implementado y revisado; navegador acreditado en paso 4 |
| 4 | Ejecución real segura de tres motores, DOM, captura y axe, con informes estándar | Cerrado y aceptado por dirección (2026-12-08; C03.5 PASS) |
| 4B | PT0-TRANS-04B: acreditación del ciclo autónomo | B: recorridos hospedados 48603795806 y 48607741068 acreditados; B.3 abierto; B12 publicado y con dictamen independiente APTO; CF03/B10 hospedado pendiente. C: preparación autorizada, ejecución STOP hasta aceptación B12, evidencia hospedada CF03/B10, resolución expresa de cancelación externa y preflight de seguridad. Integración local/artefacto; escritura remota automática no autorizada. Mandato PT0-CLOSURE-INTEGRATED-01: cinco despachos máximos, 30 min, un intento y una invocación correctora por caso, cero reintentos del circuito, presupuesto objetivo 10 USD; no gasto posterior ni F1. |
| 5 | Revisión documental, aceptación expresa PT0 y preparación del diagnóstico F1 | Pendiente |

B12 publicado y releído en 917e73c, con dictamen independiente APTO. CF03/B10 PASS hospedado en el vencimiento interno del run 48685796796, intento 1, 44 s, evidencia 16474576545 verificada. Contención ante cancelación externa acreditada parcialmente. C01–C04 NOT RUN y C sigue STOP. [Ejecución hospedada CF03/B10](work-packages/PT0/PT0-CLOSURE-CF03-48685796796.md).

PC01–PC03 históricos, PC04 cancelado, CI-004 descartado. No exigir G01–G10 ni integrar infraestructura compleja anterior. Mantener alcance y criterios de producto SP1–SP4. Para la validación de producto, Codex Cloud mantiene el ciclo principal de ingeniería y GitHub Actions ejecuta la validación reproducible de navegadores cuando corresponda. En el modelo auxiliar 4B, GitHub Actions proporciona la infraestructura hospedada del circuito objetivo de realimentación distribuida conforme a RA04–RA06 y a las autorizaciones específicas de cada etapa. La acreditación distribuida sintética no acredita inferencia real; aplicar el mandato integrado. Las autorizaciones de ejecución, consolidación y publicación permanecen separadas.

### PT0-TRANS-04 — Resultado vigente

La validación de navegadores se completó y fue aceptada el 8 de diciembre. Se comprobó que Chromium puede funcionar con su aislamiento de seguridad activo y que los tres motores de navegador pueden ejecutar las pruebas previstas.

| Comprobación | Resultado |
|---|---|
| Funcionamiento de la web (E2E) | 330 pruebas superadas |
| Accesibilidad automatizada | 51 pruebas superadas |
| Pruebas fallidas | 0 |
| Exclusiones justificadas | 42 |

Las exclusiones corresponden a combinaciones de pruebas y dispositivos que no eran aplicables. No equivalen a pruebas superadas. Se verificaron los metadatos y registros de ejecución, pero no el contenido de los archivos ZIP de informes. Esta acreditación corresponde al entorno de validación, no a la aceptación de la web completa.

Consultar el [anexo técnico A.1](#a1-referencias-de-validación-de-navegadores) para las referencias exactas y [Development Progress](TGCV_WEB_DEVELOPMENT_PROGRESS.md) para el seguimiento.

C03 cerrado técnicamente. No repetir diagnóstico ni full sin nueva autorización. Los registros de candidato y C01 se conservan en el archivo histórico. Paso 4B requiere aceptación del paso 4 y autorización propia.



### PT0-TRANS-04B — Realimentación automática

Preflight hospedado sin API completado en el run 48688579260, intento 1, 63 s. H02 PASS en binario/configuración ensayados; H05 PASS de entrega e integración provisional, H06 PASS Playwright/axe en Chromium tablet y móvil. H01, H03 y H04 parciales. C01–C04 con API real siguen STOP. Despachos consumidos 2/6. [Resultado del preflight hospedado](work-packages/PT0/PT0-C-PREFLIGHT-HOSTED-001-REPORT.md).

Ensayo hospedado de frontera C PASS con credencial ficticia, run 48692932227, intento 1, 48 s. Recorrido conjunto CLI–mediador–MCP–LINUX-002–worker verificado y tres negativos rechazados. El PASS se limita a la arquitectura ensayada. C01–C04 API real siguen STOP por puertas administrativas, transporte productivo y conexión terminal. Tres de siete despachos consumidos, cuatro reservados a C. [Resultado del ensayo conjunto CLI–LINUX-002](work-packages/PT0/PT0-C-BOUNDARY-HOSTED-001-REPORT.md).

| Hito | Alcance | Estado y condición de avance |
|---|---|---|
| 4B.3a | Simulación S01–S14 | Aceptada; preservar regresión |
| A / LINUX-002 | Confinamiento sintético Linux | H.1 PASS 18/18, H.2 custodia y H.3 documentación cerradas; H.4 cerrado APTO (2026-12-09) |
| B | Cuatro jobs Ubuntu, transferencia, defecto controlado, Git local y cero API | Autorización propia tras cierre A; B01–B12 adaptados a Linux |
| C | Circuito real, API y escritura remota restringida | Acreditar P01–P08 y obtener autorizaciones específicas |

El modelo definitivo utiliza Linux en los cuatro jobs. Se ha comprobado el aislamiento del agente auxiliar mediante pruebas sintéticas; todavía falta acreditar la coordinación entre jobs y, posteriormente, el uso real de API y la escritura remota restringida. Las condiciones técnicas y referencias se recogen en el anexo A.2 de este documento.

#### Plan operativo de etapa B

| Actuación | Alcance y salida |
|---|---|
| B.1 Recuperación y adaptación | Inspeccionar candidato histórico 5a61d95825417d1c48f985c309ff8c8385086826 y rama web/pt0-feedback-poc; recuperar componentes, adaptar Linux y preparar candidato Cloud tras autorización de implementación. Primera actuación: inspección de solo lectura. |
| B.2 Validación previa y revisión independiente | Unitarias, regresión S01–S14, seguridad, YAML, permisos, contratos y disparadores; dictamen de aptitud para ejecución hospedada. |
| B.3 Ejecución controlada | GitHub Actions, escenarios B01–B12, previa autorización expresa del candidato, disparadores, límites y alcance. |
| B.4 Evidencias y aceptación | Revisar resultados, preservar evidencias, consolidar maestros y solicitar aceptación formal. |

Entregables previstos de B.1 (sujetos a ficha y autorización de implementación): E01 plantilla inactiva de cuatro jobs Linux; E02 lanzador confinado J02; E03 contrato de identidades y estados; E04 transferencia efectiva de objetos Git y manifiestos (Git bundle propuesto); E05 controles de concurrencia, deduplicación y parada; E06 pruebas B01–B12 y regresión S01–S14; E07 informe técnico, inventario de cambios y evidencias previas. Aplicar los requisitos de adaptación y diagrama de confinamiento del Plan Maestro.

Aplicar arquitectura del Plan Maestro capítulo 9 y criterios B01–B12 de Acceptance Criteria A.2. Sin API, push del circuito ni cambios en main. Cada actuación técnica requiere autorización conforme a ficha; no reactivar macOS ni DIAG-003.

### PT0.7 — Consolidación y aceptación

La consolidación integral de 14 documentos está cerrada y aceptada por Dirección (A07). Mantener actualización incremental y verificación remota. No iniciar F1 ni lanzar Initial Prompt antes del cierre PT0 y autorización F1. H.4 cerrado APTO; siguiente especificar B y obtener autorización expresa antes de ejecutar.

## F1 — Layout y páginas estáticas — SP1

| Paquete | Alcance |
| --- | --- |
| PT1.1 | Infraestructura compartida: layout general, cabecera, identidad, navegación, footer, enlaces legales, componentes editoriales, sistema de diseño, tipografía, rutas bilingües, conexión Starlight, metadatos y accesibilidad. Extraer elementos comunes de Home sin alterar su apariencia aprobada. |
| PT1.2 | Explora: comprender propuesta, propósito y conceptos TGCV; priorizar comprensión conceptual y descubrimiento. |
| PT1.3 | Investiga: formulación, preguntas científicas, métodos y evidencia; conexión con investigación detallada y expedientes. |
| PT1.4 | Aprende: fundamentos, cursos y guías, lecturas; entrada al libro Transformational Value y futura sección editorial; conexión principal con Starlight. |
| PT1.5 | Experimenta: presentar experiencias interactivas y ámbitos de aplicación; preparar integración del Demostrador Integrado TGCV. |
| PT1.6 | Conecta: programa, gobernanza, participación, contribución y contacto; formulario pendiente de definición funcional. |
| PT1.7 | Verificar las seis páginas principales, navegación, coherencia visual, responsive, rendimiento, SEO y accesibilidad. |

### Desglose de PT1.1 — Infraestructura compartida y Home bilingüe

| Actividad | Alcance y entregable |
| --- | --- |
| PT1.1.1 | Infraestructura compartida completa del paquete padre; rutas y gestión de idioma, selector ES/EN funcional entre páginas equivalentes disponibles, navegación, cabecera, footer, metadatos y componentes reutilizables. |
| PT1.1.2 | Home EN implementada con los mismos componentes, estilos, ilustraciones e iconos que Home ES; parametrizar textos y destinos por idioma, reconciliar copy inglés con decisiones vigentes de Home Experience y obtener aceptación editorial. |
| PT1.1.3 | Validación integral Cloud-first de Home ES/EN: escritorio, tableta, móvil, accesibilidad, navegación, cambio de idioma, metadatos, compilación y ausencia de regresiones en Home ES. Registrar destinos futuros pendientes sin simular funcionalidad ni anticipar SP4. |

Cerrar y aceptar PT1.1 antes de iniciar PT1.2. Para PT1.2–PT1.6 implementar y validar cada página en ambos idiomas antes de iniciar la siguiente. No alterar diseño aprobado ni autorizar publicación.

Entregable F1: web principal completa en estructura y contenidos estáticos, preparada para recibir documentación y demostradores. Para PT1.2–PT1.6 aplicar el procedimiento común: recuperar históricos autorizados, seleccionar información clave, redactar propuesta de densidad y claridad comparables a Home, obtener aprobación editorial, diseñar composición, implementar con Codex y verificar conforme a Acceptance Criteria. No trasladar automáticamente textos históricos ni modificar Home aprobada.

## F2 — Contenidos detallados, integración editorial y aprendizaje — SP2

| Paquete | Alcance |
| --- | --- |
| PT2.1 | Arquitectura, identidad y navegación Starlight |
| PT2.2 | Fundamentos: pensamiento sistémico, ingeniería de sistemas, inteligencia transformacional y construcción de valor; referencia principal por concepto, sin duplicar definiciones. |
| PT2.3 | Investigación: visión y posicionamiento, concepto y Core, evidencias y preguntas abiertas, impacto y transferencia, mapa de oportunidades, guía de investigación y evidencias. |
| PT2.4 | Libro Transformational Value: partes I Comprendiendo las transformaciones, II Diseñando el valor, III Evolucionando el valor, anexos, glosario y referencias; base inicial: Parte I completa aprobada (capítulos 1–6 ES/EN, síntesis, glosario e ilustraciones); preservar contenido aprobado, adaptar navegación, referencias cruzadas, diagramas y legibilidad; aplicar SP2-IE. |
| PT2.5 | Guía de contribución |
| PT2.6 | Información legal, privacidad, licencias de investigación abierta y software; enlazar desde footer y obtener aprobación de condiciones antes de publicación. |
| PT2.7 | Guía del demostrador: estructura anticipable; cierre dependiente de implementación y aceptación SP4 |
| PT2.8 | Revisión editorial y técnica integrada |

| Identificador | Paquete | Objetivo |
|---|---|---|
| SP2-IE.1 | Contrato de integración editorial | Definir el contrato de integración editorial |
| SP2-IE.2 | Mecanismo reproducible de sincronización | Construir el mecanismo de sincronización |
| SP2-IE.3 | Integración de capítulos y recursos aprobados | Integrar los capítulos y recursos ya aprobados |
| SP2-IE.4 | Validación de fidelidad editorial y visual | Validar la fidelidad editorial y visual |
| SP2-IE.5 | Procedimiento permanente de actualización | Establecer el procedimiento de actualización continua |

SP2-IE.5 establece una capacidad permanente, no una tarea que termine con la primera versión de la web.

Condiciones comunes de integración editorial F2/SP2: fuentes canónicas de strategy/transformational-value-learning, capítulos y recursos aprobados, PoC histórica de los cuatro capítulos (referencia técnica, no límite de la base editorial), maestros web y reglas completas de web/AGENTS.md §8, incorporadas en CD1.4 y conservadas como referencia en Codex Workflow. Excluir escritura editorial desde web, borradores no aprobados, segunda web de producción, fusión completa de rama editorial y publicación no autorizada. Consolidar en rama de trabajo derivada de la integración web, con referencias Git, informe de cambios, pruebas y aprobación; correcciones editoriales en rama del libro. La plataforma es Astro + Starlight; el mecanismo técnico de sincronización editorial se decide tras auditar la PoC, no se presupone.

1. Identificar capítulos nuevos o actualizados en la rama editorial.
2. Comprobar su estado de aprobación.
3. Recuperar los contenidos y recursos asociados a una referencia Git concreta.
4. Adaptar automáticamente rutas, referencias, metadatos y formatos técnicos cuando sea necesario.
5. Actualizar la navegación y los índices de Starlight.
6. Validar que no se ha alterado el contenido editorial aprobado.
7. Generar un informe de cambios y solicitar aceptación antes de consolidar.

Revisar los mecanismos de preparación de contenidos de la PoC Starlight del libro antes de elegir tecnología. No asumir que hay que crear una herramienta nueva. La sincronización es unidireccional desde strategy/transformational-value-learning hacia la representación derivada en Astro; las correcciones editoriales se realizan en la fuente original y se sincronizan después de aprobarse. No fusionar ramas editoriales completas. Integrar no autoriza publicar. El proyecto editorial conserva arquitectura conceptual, redacción, revisión científica/editorial, traducción, figuras, recursos y aprobación; SP2 asume integración Starlight, navegación, fórmulas y diagramas, búsqueda, glosario, referencias, accesibilidad, responsive y sincronización. Verificar la propagación de DEC-SP2-EDITORIAL-001 a la arquitectura editorial canónica; cualquier modificación de la rama editorial requiere autorización separada. SP2 identifica los recursos interactivos aprobados y sus objetivos didácticos; SP4 implementa los exploradores.

## F3 — Evidencias científicas — SP3

| Paquete | Alcance |
| --- | --- |
| PT3.1 | Inventario completo de la matriz de evidencias |
| PT3.2 | Localización y auditoría de expedientes |
| PT3.3 | Diseño de plantilla pública de evidencia por ID estable e idioma, compartida entre Aprende, Investiga y Experimenta |
| PT3.4 | Recopilación y verificación de artefactos |
| PT3.5 | Elaboración de fichas ES/EN, síntesis editorial diferenciada del original y manifiesto de publicación |
| PT3.6 | Integración en Starlight, referencias del mismo idioma y rutas reutilizables |
| PT3.7 | Revisión de coherencia científica y trazabilidad |

Cada expediente debe contener pregunta científica, hipótesis o proposición, método, resultados, interpretación, limitaciones, estado de evidencia, reproducibilidad y trazabilidad, conforme a Acceptance Criteria §3. La interpretación científica requiere aprobación de la dirección; distinguir evidencia sintética, empírica, aceptación funcional y validación científica. Identificadores internos solo para trazabilidad, no denominación pública.

### Contrato transversal SP2/SP3 de publicación selectiva

Aplicar la arquitectura del [Plan Maestro §2.1](TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md#21-arquitectura-de-publicación-organizativa-y-selectiva). SP2 prepara fichas científicas reutilizables ES/EN y referencias por ID; SP3 verifica originales, permisos, selección y manifiesto de publicación. F5 comprueba resolución de URLs organizativas, paridad lingüística, ausencia de material restringido y trazabilidad. No clonar el repositorio completo ni ejecutar transferencia o publicación sin autorización específica.

## F4 — Experiencias interactivas — SP4

| Paquete | Alcance |
| --- | --- |
| PT4.1 | Auditoría del experimento de referencia |
| PT4.2 | Diseño funcional del Playground: comparación antes/después, intervención guiada sobre condición del sistema, observación de transformaciones accesibles; evaluar escenarios precalculados, resultados reproducibles o modelo ligero fiel antes de elegir implementación. No presentar esquemas como resultados reales. |
| PT4.3 | Implementación e integración en Home |
| PT4.4 | Auditoría de TGCV Full Chain |
| PT4.5 | Auditoría de fuentes metodológicas VALUE y diseño de capacidades de interacción; no existe código Value Explorer |
| PT4.6 | Arquitectura conjunta del demostrador único: motor Full Chain, recorrido VALUE, estado compartido y trazabilidad |
| PT4.7 | Adaptación y pruebas del motor Full Chain y componentes de interacción |
| PT4.8 | Diseño de la experiencia guiada completa |
| PT4.9 | Implementación de la interfaz interactiva |
| PT4.10 | Integración en Experimenta |
| PT4.11 | Guía de uso y aceptación funcional del Demostrador Integrado TGCV |

### Exploradores conceptuales de Learning — propuesta de desglose

| Identificador provisional | Alcance y entregable |
|---|---|
| SP4-LR.1 | Recuperar catálogo canónico de TRANSFORMATIONAL VALUE, objetivos, capítulos, estado editorial y activos reutilizables; registrar carencias. |
| SP4-LR.2 | Diseñar los exploradores y su integración con SP2, aprobar interacción, fidelidad conceptual y criterios de aceptación. |
| SP4-LR.3 | Implementar recursos aprobados en Astro/Starlight, con ES/EN, accesibilidad y responsive. |
| SP4-LR.4 | Validar funcionamiento, fidelidad didáctica, navegación y sincronización; obtener aceptación e integrar. |

Los identificadores LR son provisionales y no incrementan todavía el catálogo aprobado de 46 paquetes. Recuperación parcial acreditada el 2026-12-10: tres recursos del capítulo 6 especificados, catálogo global y aprobación integral pendientes. Consultar [Plan Maestro §6.3](TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md#63-exploradores-conceptuales-de-learning--integración-del-libro-y-recursos-complementarios) para arquitectura, dependencias, requisitos, pruebas y carencias, y la [fuente editorial](https://github.com/jcarmonabastida-pixel/TGCV/blob/f6d7638d675eed11900fb6b4a56f28d9c254bcda/05_ASSETS/TRANSFORMATIONAL_VALUE/learning-resources/interactive/TV_INTERACTIVE_RESOURCES_SPECIFICATION.md). No inventar recursos ni autorizar implementación antes de cerrar las especificaciones y obtener autorización. SP2 conserva autoridad editorial; SP4 asume desarrollo técnico. PT2.4 y SP2-IE aportan fuentes y contrato de sincronización; PT2.7 depende de la aceptación del demostrador, no de todos los exploradores.

## F5 — Validación integrada y preparación para publicación

| Paquete | Alcance |
| --- | --- |
| PT5.1 | Validación integrada de la candidata, manifiesto, enlaces, paridad ES/EN e independencia organizativa conforme a §2.1 del Plan Maestro; infraestructura pendiente bloquea publicación, no desarrollo previo; sin autorización implícita de publicación |



## Dependencias y reglas de ejecución

```mermaid
flowchart TD
 F0["F0 · Preparación y aceptación"] --> D["Diagnóstico inicial autorizado"]
 D --> F1["F1 · SP1 Web principal"]
 F1 --> F2["F2 · SP2 Editorial"]
 F1 --> F3["F3 · SP3 Evidencias"]
 F1 --> P["SP4 · Playground"]
 F1 --> I["SP4 · Demostrador integrado"]
 F2 --> L["SP4 · Exploradores Learning"]
 P --> F5["F5 · Validación integrada"]
 I --> F5
 L --> F5
 F2 --> F5
 F3 --> F5
```

El esquema muestra dependencias de integración, no autorización de ejecución paralela. Mantener secuencia aprobada de fases; auditorías científicas y de motores pueden adelantarse solo con autorización y sin integración. PT2.7 puede prepararse antes, pero su cierre depende de SP4. Aplicar los siete pasos y seleccionar modalidad de validación por paquete. No repetir evidencias válidas ni reabrir experimentos cerrados.

### Secuencia técnica SP4

| Etapa | Trabajo |
|---|---|
| 4.1 | Auditoría del software existente: motor Python, implementación web, contratos, fixtures y pruebas |
| 4.2 | Migración y equivalencia funcional: adaptación a TypeScript/JavaScript y Astro sin cambiar comportamiento |
| 4.3 | Adaptación de Full Chain: sistema de diseño TGCV, navegación, interacción, accesibilidad y experiencia guiada; coordinar con diseño integrado |
| 4.4 | Diseño funcional conjunto y desarrollo de capacidades de interacción según marco VALUE, dentro de la interfaz única; diseño aprobado antes de desarrollar |
| 4.5 | Implementación y verificación del flujo integrado, estado compartido y trazabilidad entre transformaciones, alternativas, decisiones y valor |
| 4.6 | Playground de Home: experiencia ligera basada en evidencia sintética, componentes reutilizables cuando proceda |
| 4.7 | Validación integral: pruebas funcionales, fidelidad científica, rendimiento y revisión visual |

Esta secuencia de ejecución no renumera todavía los identificadores PT4 originales. Aplicar DEC-SP4-INTEGRATED-001 al alcance y dependencias antes de implementar. El demostrador TGCV será único e integrado desde el diseño. Full Chain proporciona el motor del sistema modelado, espacio de transformaciones accesibles, exploración y selección de trayectorias y restantes operaciones TGCV. VALUE estructura el recorrido por sus fases y habilita interacciones de contexto, propósito, criterios de valor, evaluación de alternativas y decisiones. Value Explorer no es un segundo motor ni aplicación. El caso clínico queda excluido como fuente de requisitos. Diseñar conjuntamente interfaz, flujo, estado compartido y trazabilidad antes de desarrollar nuevas interacciones. La correspondencia exacta de fases VALUE y operaciones TGCV y el reparto de cálculos requieren diseño funcional posterior basado en fuentes canónicas. Preservar Python como referencia, verificar equivalencia antes de cambios funcionales, auditar JavaScript existente y justificar cualquier framework adicional. Playground introductorio diferenciado. Mantener continuidad Home (descubrimiento de posibilidades) → Playground (experimentación sencilla) → demostrador completo en Experimenta (cadena TGCV y fases VALUE) → Starlight (fundamentos, metodología, evidencias y guía). El usuario no debe percibir transición entre dos aplicaciones; preservar las distinciones científicas entre transformación y valoración.

### Procedimiento SP3

Procedimiento común PT3.1–PT3.7: partir de matriz vigente y alcance; recuperar manuscrito y protocolo; localizar artefactos en GitHub, local y Actions; comprobar procedencia, identidad e integridad; seleccionar material público autorizado; construir expediente Starlight con resultados, límites y trazabilidad. Registrar los diez campos de Evidence Artifact Register. No repetir experimentos cerrados; ante ausencia registrar limitación y estudiar recuperación, sin inventar hashes, resultados o descargas. Preservar originales y separar activos científicos de divulgativos.

Conforme a DEC-SP3-ARTIFACT-PUBLICATION-001, PT3.4 verifica originales y propone destino público y permisos por artefacto; PT3.5 incorpora referencias públicas versionadas o limitaciones de acceso; PT3.6 integra enlaces y copias seleccionadas solo tras autorización expresa de subida pública; PT3.7 comprueba enlaces, versión, correspondencia, integridad y permisos. Reutilizar enlaces públicos existentes de GitHub o repositorios científicos; para artefactos solo locales, seleccionar copias verificadas autorizadas, preferir repositorios científicos para grandes datasets y paquetes. No exponer rutas locales ni duplicar todos los originales. Aplicar Evidence Artifact Register §4; no autorizar ejecución ni publicación en CD1.

## Ficha de ejecución y seguimiento

Tres niveles: AGENTS.md raíz, web/AGENTS.md y ficha por paquete. Redactar archivos permanentes en inglés técnico, preservar instrucciones válidas existentes, mantener planificación y seguimiento en español. Aplicar autonomía técnica dentro del alcance autorizado, según tabla y textos completos de Codex Workflow. Codex puede leer fuentes autorizadas, analizar código y documentación, implementar paquetes autorizados, ejecutar pruebas autorizadas y corregir errores dentro de alcance. Requiere autorización para modificar diseño aprobado, alcance, ejecutar experimentos o publicar; cualquier nueva dependencia o actualización requiere aprobación previa conforme a PT0.5.4.3. Los cuatro modos conceptuales de trabajo (auditoría, desarrollo, recuperación de activos y consolidación) no equivalen a cuatro perfiles técnicos: solo audit/dev y consolidación supervisada, conforme a PT0.5.3. La ficha operativa completa es:

| Campo | Función |
|---|---|
| Identificador | Fase, subproyecto y paquete |
| Objetivo | Resultado esperado |
| Alcance autorizado | Qué puede hacer Codex |
| Exclusiones | Qué no debe modificar |
| Fuentes | Documentos, código y artefactos autorizados |
| Dependencias | Paquetes previos necesarios |
| Entregables | Resultados concretos |
| Validación | Pruebas y comprobaciones |
| Aceptación | Condiciones de cierre |
| Consolidación | Rama, commits y documentación |

Incluir procedimiento ejecutable, referencia Git exacta, modalidad, permisos, allowlist, límites de tiempo, iteraciones y presupuesto, evidencia y destino de custodia. Registrar autorización, estado y resultado en Development Progress; persistir avances y verificar relectura remota. No crear una plantilla incompatible.

**DEC-CLOUD-EXCHANGE-002.** TGCV-Exchange es el canal privado auxiliar de intercambio temporal bidireccional Codex Cloud–ChatGPT, acreditado para texto inocuo en T04; preferir entrega nativa cuando se acredite. TGCV-Evidence se reserva exclusivamente a custodia permanente autorizada; TGCV conserva autoridad canónica. La ficha delimita archivos, dirección, destino y límites; no concede acceso general ni ejecución. Confirmar privacidad, acceso mínimo y Actions deshabilitado (confirmación administrativa si API indisponible); detener ante falta de confirmación o integridad. Usar rutas únicas, registrar origen, tamaño, SHA-256, manifiesto cuando proceda y commit; recuperar por commit y verificar bytes y rutas seguras. Sin secretos, sobrescritura, publicación, ejecución no autorizada ni ampliación de permisos. Clasificar al cierre: temporal, canónico o evidencia permanente; no eliminar automáticamente ni asumir borrado del historial Git. No usar Base64 manual como canal ordinario. Políticas: [intercambio](https://github.com/jcarmonabastida-pixel/TGCV-Exchange/blob/f17cae82a5f9a71daf6ea2845d6d2ec8b7f9dda1/EXCHANGE_POLICY.md) y [custodia](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/blob/f1691655055b07c99a6c941e249e01b68cf99fa3/CUSTODY_POLICY.md). Incluir explícitamente el alcance de intercambio en la ficha.

## Referencias de paquetes preparatorios

Los procedimientos detallados PT0.1–PT0.7, PT0.5.6 y las regresiones de transición se conservan íntegros en la [instantánea histórica de Work Packages](archive/2026-12-09/development/TGCV_WEB_WORK_PACKAGES.md). Recuperar únicamente procedimientos compatibles con el modelo vigente y con autorización propia. Consultar Technical Baseline para comandos y capacidades acreditadas, Development Progress para cierres y Evidence Artifact Register para custodia. No convertir instrucciones históricas en encargos activos.

Candidato pendiente de auditoría exhaustiva de cobertura y aceptación integral.


## Anexo A. Referencias y condiciones técnicas

### A.1 Referencias de validación de navegadores

| Elemento | Referencia o resultado |
|---|---|
| C03.4 | [Run 48132749450](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48132749450): perfil específico, UID ordinario, PID anidado y seccomp |
| C03.5 | [Run 48134895690](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48134895690), job 147720644781 |
| E2E | 330/369 PASS |
| Accesibilidad | 51/54 PASS; A04 6/6 PASS |
| Exclusiones | F18–F26 escritorio, F33–F34 tableta/móvil, A04 escritorio; 42 en total |
| Candidato | `8314cbf205619f75f4a2222a5835eefdd1cbdcff` |
| Workflow main | `6d0c02b02fd1095ed309533a5798d76f0b5fa88e` |
| Informes | 16201093024 y 16200448566; retención siete días |
| Verificación | Metadatos y logs verificados; ZIP no inspeccionados |

### A.2 Realimentación automática

RA04–RA06 sustituyen macOS y Landlock. Aplicar J01–J04, C01–C08, V01–V08 y D01–D08 conforme al capítulo 9 y anexo A del Plan Maestro. Separar permisos, credenciales, identidad Git, evidencia y límites. No reactivar DIAG-003: conservar candidato y antecedentes, custodia pendiente. R02 y R04 están referenciados en el maestro y Evidence Artifact Register. H.3 consolidada en `52e7b8acd8145ac35f8b642aa8118d0a8d5db2cc`. La etapa A no acredita inferencia real ni escritura remota.

### A.3 Referencia histórica de PT0.2

| Campo | Especificación |
|---|---|
| Entregables | Source Inventory con rutas, referencias y carencias |
| Validación | Diez controles siguientes |
| Aceptación | Diez controles resueltos; carencias explícitamente asignadas |
| Consolidación | Source Inventory y Development Progress; cierre histórico 10/10 |

 Procedimiento y validación mediante diez controles: (1) árboles de las cuatro ramas sin truncamiento, (2) maestros e históricos web, (3) componentes Astro, (4) libro y PoC, (5) matriz vigente mediante puntero canónico de main, (6) familias experimentales, (7) código Playground, (8) Full Chain Python/web, contratos y pruebas, (9) estado de Value Explorer sin código implementado, (10) gobernanza y carencias legales. Registrar ramas, commits, rutas y limitaciones en Source Inventory; aceptar cierre estructural cuando los diez controles estén resueltos, incluso si se identifican carencias que se trasladan a paquetes posteriores. Resultado histórico 10/10; cerrado. Licencias y contribución pendientes de definición y aprobación antes de publicación, no bloquean desarrollo. No exigir localizar el caso clínico, excluido posteriormente.


## Actualización de la base editorial de Learning — 2026-12-11

Base editorial vigente (2026-12-11): Parte I completa de TRANSFORMATIONAL VALUE, capítulos 1–6 ES/EN, síntesis y reflexión (12 preguntas), 89 parejas de ilustraciones y 43 conceptos bilingües del glosario, con cierre editorial interno aprobado. Fuente canónica: strategy/transformational-value-learning, commit b3ee04d82a155049cd319d3228cb78df942509c7, 05_ASSETS/TRANSFORMATIONAL_VALUE/metadata/reviews/TV_PART_I_INTEGRATED_EDITORIAL_REVIEW_v0.1.md. PT2.4 y SP2-IE.1–IE.5 deben contemplar esta base completa, con verificación individual de fuentes y fidelidad; no implica integración web realizada, aprobación de exploradores, publicación ni ampliación de paquetes. Las 17 obligaciones de transferencia a Parte II permanecen abiertas. La PoC histórica de cuatro capítulos sigue siendo referencia técnica, no límite editorial.
