# TGCV — Procedimiento de desarrollo con Codex

## Decisión operativa vigente — DEC-PT0-CLOUD-004 (2026-12-11)

[Decisión aprobada por Dirección](work-packages/PT0/DEC-PT0-CLOUD-004.md). Arquitectura B vigente: Codex Cloud ingeniería y corrección; GitHub fuente de verdad; Actions navegador y control independiente; realimentación humana. Circuito autónomo PT0-TRANS-04B/C y PT0-C-MOUNT-CONTRACT-001 congelados, no bloqueantes para F1. Esta decisión prevalece sobre dependencias históricas contradictorias. R03 abierta, C01–C04 STOP, 7/11 despachos consumidos, cuatro reservados, API 0 USD reportado. PT0 pendiente de aceptación mínima por vía B; F1 no iniciada ni autorizada. Sin nuevos despachos ni cambios técnicos. Mantener todos los requisitos de calidad y aceptación.


## 2026-12-11 · Recepción PT0-CLOUD-NATIVE-POC-001 (no equivale a aprobación de Dirección)

**Evidencia comunicada y recepción documental:** [informe P01–P07](work-packages/PT0/PT0-CLOUD-NATIVE-POC-001-RESULT.md), recuperado como declaración del ejecutor; logs temporales no depositados ni revisados independientemente. Codex Cloud: validaciones técnicas PASS, 8/8 unitarias; 0/3 motores Playwright con navegación efectiva y sandbox exigido. Chrome gestionado: fixture funcional/responsive/axe 6/6 PASS, sin integración CDP/Playwright acreditada y sin suite TGCV E2E ejecutada. Arquitectura A **no acreditada**; arquitectura B (Codex Cloud + GitHub Actions navegador + realimentación humana) **recomendada, pendiente de decisión expresa de Dirección**. La automatización avanzada PT0-C/R03 queda no bloqueante si se acepta B, pero R03 abierta y C01–C04 operativos en STOP. 7/11 despachos consumidos, cuatro reservados, ninguno nuevo; API 0 USD. Antes de F1 comprobar workflow navegador, disparadores, suite/a11y, procedimiento de informes y aprobación de puerta. No alterar main ni ejecutar Actions por recepción documental.


Candidato de consolidación documental integral · 2026-12-09

Este documento desarrolla el procedimiento ejecutable del [Development Master Plan](TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md). Se aplica a SP1–SP4, incluidos Playground, Demostrador Integrado TGCV y exploradores conceptuales de Learning. No autoriza por sí mismo ninguna ejecución.

## 1. Entorno y responsabilidades

Codex Cloud es el entorno principal. Reutilizar el checkout autorizado, proyecto web/, sin worktree adicional salvo petición expresa. El equipo local es respaldo excepcional autorizado. GitHub conserva la fuente de verdad; no presumir contexto compartido entre sesiones.

| Responsable | Función |
|---|---|
| Dirección | Autorizar alcance, límites y aceptación |
| ChatGPT | Especificar, revisar y supervisar por hitos |
| Codex Cloud | Ingeniería, pruebas, corrección y documentación |
| GitHub Actions | Validación de navegador y, cuando se acredite y autorice, circuito auxiliar |
| GitHub | Fuentes, candidatos, trazabilidad y consolidación |

Mantener Solo yo, red restringida, dominios de paquetes solo según necesidad autorizada, SSH deshabilitado, sin secretos ni puertos públicos. El repositorio es público: no transferir material restringido sin destino autorizado. Technical Baseline establece controles y versiones; no confundir instrucciones con aislamiento efectivo. Preview privada requiere verificación previa.

## 2. Instrucciones y fuentes

![Arquitectura de instrucciones de Codex](figures/arquitectura-instrucciones-codex.svg)

| Nivel | Persistencia | Función |
| --- | --- | --- |
| AGENTS.md raíz | Permanente | Principios generales TGCV y reglas del repositorio |
| web/AGENTS.md | Permanente | Arquitectura web, diseño y desarrollo Astro |
| Prompt de cada paquete | Temporal | Objetivo, alcance y criterios de aceptación |

No concentrar todo el conocimiento en un único prompt. Utilizar el mapa de fuentes autorizadas para recuperar documentación necesaria por tarea. Las instrucciones generales deben exigir GitHub como fuente de verdad, prohibir trabajo directo sobre main, respetar documentación científica y decisiones aprobadas, identificar fuentes vigentes, no usar históricos como especificaciones normativas y no modificar archivos fuera del alcance autorizado.


Versionar las instrucciones permanentes en AGENTS.md en la raíz del repositorio. Codex debe leerlas junto con las instrucciones específicas de web/, los documentos maestros, el código existente y la especificación del paquete antes de actuar. El prompt inicial establece el contexto y solicita el análisis del repositorio. Las instrucciones particulares de cada paquete delimitan el trabajo autorizado.

Las únicas instrucciones permanentes son [AGENTS raíz](../../AGENTS.md) y [AGENTS web](../../web/AGENTS.md). Leer ambos en la referencia autorizada. El prompt inicial es diagnóstico de solo lectura después del cierre PT0 y autorización F1; la ficha particular autoriza el trabajo posterior. Consultar Authorized Source Map, Source Inventory y Local Sources Configuration Guide. Los históricos no son instrucciones vigentes.

### 2.3 Procedimiento de integración editorial continua

1. Identificar capítulos nuevos o actualizados en la rama editorial.
2. Comprobar su estado de aprobación.
3. Recuperar los contenidos y recursos asociados a una referencia Git concreta.
4. Adaptar automáticamente rutas, referencias, metadatos y formatos técnicos cuando sea necesario.
5. Actualizar la navegación y los índices de Starlight.
6. Validar que no se ha alterado el contenido editorial aprobado.
7. Generar un informe de cambios y solicitar aceptación antes de consolidar.

Evaluar la PoC existente antes de seleccionar el mecanismo de sincronización. SP2 conserva autoridad editorial; SP4 implementa los exploradores definidos por las fuentes canónicas de TRANSFORMATIONAL VALUE. Fuente canónica editorial: [TV_INTERACTIVE_RESOURCES_SPECIFICATION.md](https://github.com/jcarmonabastida-pixel/TGCV/blob/f6d7638d675eed11900fb6b4a56f28d9c254bcda/05_ASSETS/TRANSFORMATIONAL_VALUE/learning-resources/interactive/TV_INTERACTIVE_RESOURCES_SPECIFICATION.md), rama strategy/transformational-value-learning, directorio 05_ASSETS/TRANSFORMATIONAL_VALUE/learning-resources/interactive/. Versión 1.0: TV-CE-001, TV-CE-002 y TV-CE-003 identificados y especificados; catálogo global y aprobación integral pendientes, sin código ejecutable recuperado ni implementación acreditada. Fijar revisión autorizada por paquete; SP2 autoridad editorial, SP4 implementación técnica. Consultar web/AGENTS.md.

## 3. Ramas y control de inicio

### 3.1 Control de inicio

La configuración de inicio se conserva en [startup-skill.md](cloud/startup-skill.md) y el script provisional de diagnóstico en [setup.sh](cloud/setup.sh). Son copias versionadas de la configuración guardada por dirección, no evidencia de ejecución.

Aplicar el [procedimiento de inicio del Plan Maestro](TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md#82-inicio-y-selección-efectiva-de-rama). El inicio explícito mediante la ficha autorizada es suficiente; la activación automática de la habilidad y la observación del orden de arranque no son requisitos de aceptación. Antes de instalar o ejecutar, Codex debe verificar repositorio, rama, SHA, integridad, fuentes y alcance; si no puede hacerlo, detenerse. El script provisional no instala dependencias. La autonomía exigida comienza con la recepción del paquete: implementar, probar, diagnosticar, corregir dentro de alcance y entregar evidencias sin supervisión comando a comando. Priorizar código del Playground y demostrador integrado, pruebas funcionales, responsive, visuales, accesibilidad (Playwright/axe-core) y calidad técnica. La aceptación humana y científica y las autorizaciones de consolidación y publicación siguen separadas. No usar `git switch --track` con refspec limitado; verificar SHA y comparar directamente con referencia remota recuperada cuando no exista upstream.

La rama de integración web es strategy/tgcv-web-master. No trabajar sobre main ni integrarla sin decisión expresa.

Líneas de trabajo propuestas:
- web/sp1-navigation
- web/sp2-starlight-content
- web/sp3-scientific-evidence
- web/sp4-interactive-experiences

Cuando el alcance sea grande, crear ramas de paquete de menor duración; por ejemplo web/sp1-shared-layout, web/sp1-explora, web/sp1-investiga, web/sp1-aprende, web/sp1-experimenta y web/sp1-conecta. No crear todas anticipadamente. Cada rama debe partir del último estado consolidado al iniciar el paquete. Evitar ramas divergentes prolongadas y cambios masivos que mezclen trabajos independientes.

### 3.2 Continuidad administrativa y controles compensatorios

**DEC-DEV-ADMIN-CONTINUITY-001 — Continuidad operativa ante limitaciones de visibilidad administrativa (aprobada por Dirección, 2026-12-11).** Para TGCV Web, Dirección acepta permanentemente el riesgo residual de falta de visibilidad administrativa de webhooks y Apps externos en pushes expresamente autorizados a ramas de trabajo y auxiliares delimitadas de TGCV. Un HTTP 403/404 atribuible a lectura administrativa no constituye por sí solo STOP ni prueba de ausencia de integraciones. Reutilizar confirmaciones registradas mientras repositorio, configuración, alcance y política permanezcan sin cambios. Antes de cada push comprobar rama, base, candidato/diff, clasificación pública del contenido, disparadores internos y controles aplicables de permisos, seguridad y coste; registrar comprobaciones inaccesibles y autorización. Tras el push, verificar inmediatamente identidad remota y eventos/runs disponibles; anomalía, cambio efectivo, política contradictoria, fallo de seguridad, imposibilidad de vigilancia compensatoria o ampliación de alcance = STOP y escalado antes de continuar. No reintentar ni eludir escrituras denegadas. No exime aislamiento efectivo, protección de secretos, aplicación de rulesets ni otras puertas sustantivas. No concede por sí misma autorización de commits/pushes, despachos, gasto, API, main, despliegues o cambios administrativos. No extender a otros repositorios ni experimentos científicos; TGCV-Exchange conserva su regla específica.

## 4. Ciclo obligatorio de cada paquete

```mermaid
flowchart TD
 A["1 · Especificación"] --> B["2 · Autorización"]
 B --> C["3 · Identidad Git"] --> D["4 · Ingeniería Cloud"]
 D --> E["5 · Validación según modalidad"]
 E -->|Corrección autorizada| D
 E -->|PASS| F["6 · Revisión y aceptación"]
 E -->|Bloqueo| S["Parada y escalado"]
 F --> G["7 · Consolidación y cierre"]
```

| Paso | Procedimiento y condición de salida |
|---|---|
| 1 | Preparar ficha completa, fuentes Git y criterios verificables. |
| 2 | Obtener autorización expresa y límites. No confundir aprobación documental con ejecución. |
| 3 | Verificar repositorio, rama, SHA, estado, referencias remotas, fuentes y permisos; STOP ante discrepancia no resuelta. |
| 4 | Implementar y probar dentro del alcance; npm ci conforme a Technical Baseline y npm run validate cuando corresponda. No cambiar dependencias sin aprobación. Entregar candidato y evidencias. |
| 5 | Aplicar modalidad autorizada descrita en §6. No declarar PASS de pruebas ausentes o bloqueadas. |
| 6 | Revisar resultados técnicos, funcionales, visuales, editoriales y científicos aplicables; obtener aceptación expresa. |
| 7 | Consolidar bajo autorización independiente, verificar contenido y referencia remotos, actualizar maestros y cerrar. Publicación separada. |

Persistir incrementalmente cada avance (CD1-PERSIST-001). El cierre no autoriza el siguiente paquete.

## 5. Ficha operativa y responsabilidades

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

Añadir referencia exacta de candidato y workflow cuando aplique, modalidad, límites de tiempo, iteraciones, coste, permisos, allowlist, evidencia requerida y destino de custodia. Las sesiones deben ser independientes sin perder contexto esencial.

## 6. Validación y corrección

### 6.1 Selección de modalidades de trabajo y realimentación

| Modalidad de trabajo | Procedimiento |
|---|---|
| Directa | Codex Cloud ejecuta controles técnicos, unitarias y build; corrige dentro del alcance. |
| Auxiliar | Añade Actions para navegador; Codex Cloud recibe informes y corrige. Cada nueva ejecución requiere autorización aplicable. |
| Realimentación automática | Circuito J01–J04 acotado, solo tras acreditación y autorización específica. |

Plus es la modalidad preferente de realimentación; Codex CLI en Actions con API de pago es auxiliar selectiva, acreditada y expresamente autorizada por paquete/caso. Páginas estáticas y detalle Starlight sin dependencia de API de pago; demás activos Plus por defecto. Playground y demostrador integrado son prioridades de eventual inversión, no autorización de gasto. No escalado automático a pago por fallo o cuota agotada. Retorno automático a Cloud no acreditado; distinguir intervención humana. No credenciales personales Plus en CI.

Registrar ambas modalidades, autorización económica, presupuesto, margen, iteraciones y evidencias en la ficha. Sin autorización API, corregir en Cloud y revalidar; escalar si no es viable continuar.

Para retomar una corrección con Plus, el operador recupera el informe autorizado con run ID, intento, SHA, detector y digest, lo adjunta a un encargo Cloud fijado a ese SHA y continúa allí la corrección y revalidación. La reanudación desatendida sigue pendiente de acreditación. [Informe de ejecución](work-packages/PT0/PT0-CLOSURE-INTEGRATED-01-REPORT.md).

### 6.2 Navegadores

Aplicar [Master Plan §9.2 y anexo A.1](TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md#92-validación-de-navegadores). Workflow TGCV Web Browser Validation, Ubuntu 24.04, rama y SHA exactos, e2e/a11y/full, matriz 3×3. Conservar sandbox Chromium, protecciones Firefox/WebKit, permisos mínimos y AppArmor global intacto. Usar informes estándar; no duplicar ordinariamente calidad técnica. Revisar disparadores antes de push; PT0 activación focal autorizada, desde F1 Run workflow manual. No reactivar CI-004.

### 6.3 Realimentación automática

Aplicar [Master Plan §9.3 y anexo A.2](TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md#93-arquitectura-de-realimentación-selectiva).

```mermaid
flowchart TD
 J1["J01 · Validación"] --> R{"Resultado"}
 R -->|PASS| H["Aceptación humana"]
 R -->|FAIL corregible y autorizado| J2["J02 · CLI confinado"]
 R -->|Bloqueo o límite| S["STOP"]
 J2 --> J3["J03 · Control determinista"]
 J3 -->|Parche válido, nuevo SHA| J4["J04 · Revalidación"]
 J3 -->|Rechazo| S
 J4 --> R
```

Todos los jobs Ubuntu 24.04. J01/J04 sin API ni escritura Git. J02 Codex CLI no interactivo con Bubblewrap y perfil AppArmor específico, sin sudo ni credenciales Git de escritura. J03 sin agente ni API; escritura remota únicamente acreditada y autorizada. No presumir reanudación automática de la sesión Cloud original; en modalidad preferente retornar evidencias y continuar en Cloud, identificando intervención humana.

Verificar identidad, procedencia, digest, esquema, tamaño, rutas, alcance, pruebas protegidas y SHA vigente. Tratar informes como datos no confiables. Rechazar parches fuera de alcance, enlaces simbólicos, cambios de modo, secretos, duplicados y referencias obsoletas. Concurrencia uno por paquete; límites fijados en ficha; fallo transitorio solo reintento autorizado. No force push ni ampliación de permisos. El coordinador decide transiciones; el agente propone parches.

### 6.4 Estado y puerta de avance

**PT0-C · Resolución integrada para revisión independiente.** Reproducción del defecto shallow con Git real, corrección en el fixture compartido y verificación del árbol antes de aprovisionar. Diagnóstico seguro por subfase, STOP diferenciado y pruebas locales PASS. R03 hospedada pendiente. C01–C04 STOP, cero nuevos despachos y cero API, 6/10 consumidos y cuatro productores reservados. [Paquete único](work-packages/PT0/PT0-C-INTEGRATED-RESOLUTION-001/README.md).

**PT0-C-TRUST-W-003 · Ensayo hospedado FAIL antes de J04.** Run 48796482215, intento 1, aprovisionamiento exterior y limpieza PASS. Diagnóstico `WITNESS_FIXTURE / SUBPROCESS / 128`; sin evidencia positiva de J04 o Chromium confinado, cero artefactos, reintentos y API. 6/10 consumidos y cuatro productores reservados. C01–C04 y publicación operativa STOP, Plus preferente, USD 10, PT0 abierto y Fase 1 sin iniciar. [Informe consolidado](work-packages/PT0/PT0-C-TRUST-W-003-HOSTED-001.md).

**PT0-C-TRUST-W-003 · Candidato documental para revisión.** Reproducción Git local, diagnóstico de fases sin salida cruda y controles de evidencia J04 reforzados. La causa hospedada exacta de W-002 permanece indeterminada y R03 sigue sin acreditación positiva. Cero nuevos despachos o API. C01–C04 y publicación operativa STOP, 5/9 despachos, Plus preferente, USD 10, PT0 abierto y Fase 1 sin iniciar. [Informe consolidado](work-packages/PT0/PT0-C-TRUST-W-003/README.md).

**PT0-C-TRUST-W-002 · Corrección npm PASS; acreditación J04 pendiente.** El único nuevo W (48789461959, intento 1) superó el aprovisionamiento y falló posteriormente con `CalledProcessError` sin fase interna identificada. Sin artefactos, reintentos ni API. 5/9 consumidos y cuatro productores reservados. C01–C04 y publicación operativa STOP; Plus-first, USD 10, PT0 abierto y Fase 1 sin iniciar. [Informe consolidado](work-packages/PT0/PT0-C-TRUST-W-002.md).

**PT0-C-TRUST-W-001 · W ejecutado, J04 no ejecutado.** Aplicadas DEC-PT0-C-TRUST-W-RESIDUAL-001 y DEC-DEV-ADMIN-CONTINUITY-001. Rama auxiliar y árbol verificados, sin actividad inesperada visible antes del despacho. Run 48786842075, intento 1, FAIL antes de J04 por doble carga de `/dev/null` en la configuración npm. Cero artefactos, cero API y cero reintentos. 4/8 consumidos y cuatro productores reservados. C01–C04 STOP, publicación operativa STOP, Plus-first, USD 10, PT0 abierto y Fase 1 sin iniciar. [Dictamen W](work-packages/PT0/PT0-C-TRUST-W-001.md).

[PT0-C-TRUST-CLOSURE-001](work-packages/PT0/PT0-C-TRUST-CLOSURE-001/README.md) prepara emisión y verificación Ed25519 en USD, consumidor posterior hospedado, testigo J04 y preflight de publicación. La propuesta requiere cinco despachos adicionales sin API (uno de testigo y cuatro consumidores) y aceptación expresa del relevo con revisión independiente. El mandato permanece en siete, tres consumidos y cuatro productores reservados. Pendientes ancla de Dirección, testigo positivo, publicación protegida y verificación productiva. C01–C04 STOP, USD 10 y Plus-first. PT0 abierto; Fase 1 sin iniciar.

Corrección R01–R03 preparada para revisión independiente. Recibo económico firmado y verificado por el mediador, vínculo de caso y nonce con el workflow y consumo terminal, lanzador J04 con namespaces y testigos de egress. Pruebas focales PASS local; quedan fijación de la clave pública de Dirección, acreditación positiva del J04 aislado, R04 y R05. C01–C04 operativos siguen STOP. [Candidato corregido y pruebas](work-packages/PT0/PT0-C-OPERATIONAL-CORRECTION-001-REPORT.md).

Ensayo hospedado de frontera C PASS con credencial ficticia, run 48692932227, intento 1, 48 s. Recorrido conjunto CLI–mediador–MCP–LINUX-002–worker verificado y tres negativos rechazados. El PASS se limita a la arquitectura ensayada. C01–C04 API real siguen STOP por puertas administrativas, transporte productivo y conexión terminal. Tres de siete despachos consumidos, cuatro reservados a C. [Resultado del ensayo conjunto CLI–LINUX-002](work-packages/PT0/PT0-C-BOUNDARY-HOSTED-001-REPORT.md).

El consumidor terminal externo entrega a J03 solo un artefacto con identidad, digest y conclusión de run verificadas. J04 reconstruye el árbol exacto y exige host separado, solo loopback y dependencias offline. La frontera conjunta ya se ensayó con credencial ficticia. El circuito C operativo queda pendiente de acreditación. [Candidato operativo y matriz de puertas](work-packages/PT0/PT0-C-OPERATIONAL-INTEGRATION-001-REPORT.md).

El adaptador preparado de C consume únicamente un run terminal por ID, relee intento y head al descargar y devuelve un árbol provisional para J04. Su conexión al workflow operativo está pendiente de acreditación. [Frontera CLI y conexión terminal](work-packages/PT0/PT0-CLOSURE-C-BOUNDARY-001.md).

El productor hospedado emite una propuesta provisional. En el preflight hospedado el integrador externo solo admitió el artefacto por ID tras conclusión terminal satisfactoria, SHA, intento, digest y vigencia verificados. El workflow de C debe aplicar esta regla y acreditar la frontera obligatoria de sus comandos. [Resultado del preflight hospedado](work-packages/PT0/PT0-C-PREFLIGHT-HOSTED-001-REPORT.md).

Antes de admitir un árbol provisional para entrega posterior, el control terminal coteja run, intento, workflow, rama, SHA, conclusión y artefacto por ID y digest con la fuente GitHub de confianza. El ensayo local de este control está registrado en el informe y su conexión al despliegue hospedado queda pendiente. [Informe del preflight C](work-packages/PT0/PT0-CLOSURE-C-PREFLIGHT-001.md).

C03.5 acredita navegador. B12 y CF03/B10 cuentan con dictámenes independientes en su alcance. Mantener el límite operativo de siete despachos, tres consumidos y cuatro reservados C, 30 min por caso, intento único y cero reintentos, objetivo USD 10. DIAG-003 suspendido y Fase 1 no autorizada.

En C01–C04 registrar modelo, tokens disponibles sin doble cómputo, duración, invocaciones, resultado, coste real o estimación fechada, acumulado y coste por éxito. Comprobar margen antes y después; 429/autenticación detienen sin integración. Solo J02 recibe secreto gestionado; comandos del agente sin acceso a credencial ni red general. Evaluar alternativas soportadas sin nuevos despachos ni consumo.

### 6.4 Preflight sistémico de la cadena terminal C (propuesta pendiente de integración)

**PT0-C-INTEGRATED-BLOCKER-DIAGNOSIS-001 · revisión independiente del bloqueo W-001/002/003 (2026-12-11):** [Diagnóstico sistémico](work-packages/PT0/PT0-C-INTEGRATED-BLOCKER-DIAGNOSIS-001.md). W-003 [run 48796482215](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48796482215) FAIL `WITNESS_FIXTURE/SUBPROCESS/128` antes de J04. En el log de Actions el checkout real empleó `--depth=1`; `fixtures.py` importa ese checkout shallow mediante `git fetch <local> <SHA>` sin profundidad explícita. Experimento independiente con Git 2.47.3 reprodujo fetch con advertencia de raíz shallow rechazada y checkout `FETCH_HEAD` rc128; `git fetch --depth=1`, `--update-shallow` o fuente completa dieron PASS. **Causa histórica probable de W-003, no demostrada sin stderr del Git hospedado**; posible antecedente W-002. Riesgo transversal a W/J01/J02/C04 y terminal. Exigir **una sola corrección integrada y validación de contrato Git shallow/full**, preflight de fixture antes de npm/Chromium, prueba sintética completa de capas, diagnóstico seguro por subcomando y evidencia FAIL separada de prueba positiva J04, sin relajar aislamiento. **No se autoriza otro despacho, código ni publicación**: 6/10 consumidos, 4 productores reservados; C01–C04 y publicación operativa STOP, R03 pendiente, PT0 abierto, Fase 1 no iniciada.

**Criterio previo a futuro mandato:** una sola propuesta de código validada en repositorios Git shallow y completos, pruebas negativas de identidad y árbol, diagnósticos por subcomando confidenciales, revisión independiente y preflight de fuente/fixture **antes** de instalar npm/Chromium; distinguir artefactos de fallo de evidencias de PASS. Ninguna acción automática, API o nuevo despacho queda autorizada por este texto.

## 7. Autonomía y límites

| Actuación | Autonomía |
|---|---|
| Leer fuentes autorizadas | Autónoma |
| Analizar código y documentación | Autónoma |
| Implementar paquete autorizado | Autónoma |
| Ejecutar pruebas técnicas | Autónoma |
| Corregir errores dentro del alcance | Autónoma |
| Cambiar decisiones de diseño aprobadas | Requiere autorización |
| Introducir cualquier dependencia o actualizar su versión | Requiere justificación y aprobación previa, conforme a PT0.5.4.3 |
| Modificar alcance | Requiere autorización |
| Ejecutar experimentos científicos | Requiere autorización |
| Publicar web | Requiere autorización |

Autonomía técnica dentro del alcance, no autonomía estratégica, científica o editorial. Las instrucciones permanentes se mantienen exclusivamente en los dos AGENTS.md canónicos.

Mantener instrucciones permanentes compactas y estables en inglés técnico, planificación en español. No introducir cambios científicos, editoriales, de arquitectura, diseño o alcance sin autorización. CLI local y perfiles TOML solo respaldo excepcional autorizado; consultar Technical Baseline.

## 8. Evidencias y consolidación

Registrar paquete, rama, SHA, controles, resultados individuales, Run ID, informes, limitaciones y aceptación. Conservar informes antes de reejecutar; para descubrimiento Playwright usar --list --reporter=json y salida fuera del repositorio. No versionar playwright-report ni test-results. Retención temporal siete días en workflow auxiliar; custodia permanente restringida en TGCV-Evidence según política autorizada. No publicar secretos ni datos restringidos.

### Intercambio de archivos Cloud

**DEC-CLOUD-EXCHANGE-002.** TGCV-Exchange es el canal privado auxiliar de intercambio temporal bidireccional Codex Cloud–ChatGPT, acreditado para texto inocuo en T04; preferir entrega nativa cuando se acredite. TGCV-Evidence se reserva exclusivamente a custodia permanente autorizada; TGCV conserva autoridad canónica. La ficha delimita archivos, dirección, destino y límites; no concede acceso general ni ejecución. Confirmar privacidad, acceso mínimo y Actions deshabilitado (confirmación administrativa si API indisponible); detener ante falta de confirmación o integridad. Usar rutas únicas, registrar origen, tamaño, SHA-256, manifiesto cuando proceda y commit; recuperar por commit y verificar bytes y rutas seguras. Sin secretos, sobrescritura, publicación, ejecución no autorizada ni ampliación de permisos. Clasificar al cierre: temporal, canónico o evidencia permanente; no eliminar automáticamente ni asumir borrado del historial Git. No usar Base64 manual como canal ordinario. Políticas: [intercambio](https://github.com/jcarmonabastida-pixel/TGCV-Exchange/blob/f17cae82a5f9a71daf6ea2845d6d2ec8b7f9dda1/EXCHANGE_POLICY.md) y [custodia](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/blob/f1691655055b07c99a6c941e249e01b68cf99fa3/CUSTODY_POLICY.md).

En el paso de consolidación, el productor deposita el paquete autorizado y comunica enlace inmutable, tamaño y digest; el receptor recupera y verifica antes de revisar. Registrar el resultado y cualquier bloqueo en Development Progress.

### Mantenimiento documental continuo

Al finalizar cada actividad o paso operativo, identificar todos los maestros e instrucciones afectados y actualizar sus secciones correspondientes con decisiones aprobadas, requisitos, procedimientos y resultados verificados. Development Progress es registro cronológico y punto de continuidad, no sustituto de los maestros. Distinguir estados propuestos, aprobados, implementados, verificados y pendientes. Persistir y verificar en GitHub los documentos afectados antes de declarar cerrada la actividad; informar de bloqueos de autorización o escritura. Mantener los documentos progresivamente, sin aplazar actualizaciones necesarias al cierre del paquete. La consolidación final verifica coherencia, no sustituye mantenimiento continuo. Evitar duplicaciones y preservar la función de cada documento. Mantener los límites de autorización vigentes.


### Publicación selectiva organizativa

En paquetes afectados aplicar Plan Maestro §2.1 y DEC-PUB-ORG-001: especificar selección, fuentes, ID e idioma, manifiesto, destinos y permisos; validar trazabilidad y enlaces sin publicar. Separar autorización de integración, subida pública, transferencia organizativa, dominio/alojamiento y despliegue. F5 registra bloqueos de infraestructura pendiente; no crear servicios ni duplicar repositorios por iniciativa del agente.

## 9. Referencias y antecedentes

[Plan Maestro](TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md) · [Technical Baseline](TGCV_WEB_TECHNICAL_BASELINE.md) · [Work Packages](TGCV_WEB_WORK_PACKAGES.md) · [Acceptance Criteria](TGCV_WEB_ACCEPTANCE_CRITERIA.md) · [Development Progress](TGCV_WEB_DEVELOPMENT_PROGRESS.md) · [Evidence Artifact Register](TGCV_WEB_EVIDENCE_ARTIFACT_REGISTER.md).

[Versión histórica íntegra](archive/2026-12-09/development/TGCV_WEB_CODEX_WORKFLOW.md). Las regresiones, autorizaciones consumidas, perfiles locales y diagnósticos sustituidos se conservan allí. Este candidato requiere revisión cruzada con los restantes maestros y aceptación antes de integración.

**PT0-C-INTEGRATED-HOSTED-001 · Acreditación hospedada FAIL en montajes.** Run 48810972658, intento 1. Gate, fixture/TAR exterior y preparación PASS; worker detuvo en `WORKER_MOUNTS / REJECTED / NA`. Artefacto STOP verificado y vinculado a la admisión. Sin prueba positiva J04, sin reintentos ni API. 7/11 consumidos y cuatro productores reservados. C01–C04 y publicación operativa STOP, R03 abierta, Plus preferente, USD 10, PT0 abierto y Fase 1 sin iniciar. [Informe y evaluación de viabilidad](work-packages/PT0/PT0-C-INTEGRATED-HOSTED-001.md).

**PT0-C · Cautelas de aceptación verificadas localmente.** Candidato único con TAR Git acotado y verificación exterior sin extracción, y STOP ligado al registro y digest de admisión con evidencia positiva J04 explícitamente falsa. 28 pruebas Python y cuatro comprobaciones JavaScript PASS; R03 hospedada pendiente. C01–C04 y publicación operativa STOP, 6/10 despachos consumidos, cuatro productores reservados, cero API, Plus preferente y USD 10. [Paquete consolidado](work-packages/PT0/PT0-C-INTEGRATED-ACCEPTANCE-001/README.md).
