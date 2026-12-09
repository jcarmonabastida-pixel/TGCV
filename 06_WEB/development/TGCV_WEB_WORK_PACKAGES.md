# TGCV — Paquetes de trabajo

## Modelo vigente de realimentación — RA04–RA06 (2026-12-09)

Dirección aprobó RA04–RA06. Codex Cloud mantiene la ingeniería principal. El modelo objetivo J01–J04 usa Ubuntu 24.04, con validación inicial J01, Codex CLI no interactivo como agente auxiliar J02, integración determinista J03 y revalidación J04. H.1 quedó cerrada con **PASS** y acredita el confinamiento sintético evaluado en **etapa A de LINUX-002** con Codex CLI 0.175.0, Bubblewrap de la distribución y AppArmor sin relajación global. [R02, run 48308368089](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48308368089) fue **FAIL CONTROLADO**, con nueve PASS y V06a FAIL. [R04, run 48321191416](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48321191416) fue **PASS 18/18** en el candidato `e3c9c84cf36f3b2bbe73bc4a0bdc3cca0d70928f`. El cierre formal H.4 está pendiente.

Aplicar permisos mínimos, comprobar el SHA y el alcance autorizado, separar las credenciales, respetar las reglas V01–V08 y los límites de ejecución autorizados, y exigir aceptación humana final. Cada etapa se revisa y acepta antes de avanzar. Las autorizaciones de ejecución, consolidación y publicación permanecen separadas. La acreditación de la etapa A mantiene vigentes todas estas condiciones.

### Plan operativo 4B vigente
- A — Viabilidad tecnológica. LINUX-001 cerrado BLOCKED. LINUX-002 satisface V01–V08 y D01–D08 en H.1. D03/D04 devolvieron `EROFS` y D05/D06 devolvieron `EXDEV`. Los objetos protegidos conservaron su integridad y D08 obtuvo instantáneas externas idénticas. `EXDEV` explica plausiblemente el fallo histórico R02. Su atribución causal retrospectiva sigue sin demostrarse. La etapa A queda técnicamente acreditada. El paquete mantiene pendiente el cierre formal H.4.
- B — Realimentación sintética distribuida pendiente de autorización propia. Ejecutar cuatro jobs Ubuntu sin API, con un defecto controlado, resultado inicial FAIL, transferencia de evidencias, corrección determinista, integración Git local, nuevo SHA y revalidación final PASS. Reutilizar B01–B12 adaptando B04/B05 a Linux. La integración Git local y la acreditación de escritura remota operativa son hitos distintos.
- C — Realimentación real pendiente. La inferencia mediante API y la escritura Git remota operativa siguen sin acreditarse. Acreditar P01–P08, protección efectiva de API y red, límites y escritura remota restringida antes de operar de forma autónoma.
- Custodia y decisiones de avance. H.2 cerrada con custodia permanente de LINUX-002 completada y revisión independiente **APTO**. El [expediente privado TGCV-Evidence](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/tree/ac339be1285b0f6cba9ff8d579fdb6beb8222c10/06_WEB/PT0/PT0-FEEDBACK-LINUX-002) es la referencia de custodia permanente y se rige por [CUSTODY_POLICY.md](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/blob/ac339be1285b0f6cba9ff8d579fdb6beb8222c10/CUSTODY_POLICY.md). Actions conserva artefactos temporalmente y el repositorio principal mantiene la documentación normativa y las referencias de trazabilidad. DIAG-003 sigue suspendido, con custodia permanente pendiente y preservación en la sesión Cloud actual sin verificación independiente. Conservar su candidato local, los parches y los antecedentes RO-001, DIAG-001 y DIAG-002. Quedan fuera del alcance la reactivación y las nuevas correcciones de DIAG-003. Las correcciones editoriales H.3 están autorizadas y su revisión y publicación siguen pendientes. PT0 permanece abierto y Fase 1 sigue sin iniciarse y sin autorización.

### Antecedente LINUX-002 · Registro manual D.3 (2026-12-09)

D.3 integrada y verificada. SHA técnico de ejecución `c833cd0555876dbea88fa883b8f37281c4e34452`; registro mínimo en `main` `b77a2f8e169aa7adc503778dd464888b600fd81b`. La autorización cubre exclusivamente la integración y verificación de solo lectura. En D.3 seguían pendientes el primer despacho técnico, la revisión de evidencias y la retirada. El resultado posterior de R02 figura en el estado vigente. La retirada requiere autorización separada. [Workflow registrado](https://github.com/jcarmonabastida-pixel/TGCV/actions/workflows/tgcv-web-feedback-linux-002.yml).

### Antecedente LINUX-001 · Cierre y transición a Bubblewrap

**2026-12-09 · Etapa A — PT0-FEEDBACK-LINUX-001 cerrado BLOCKED.** Informe Codex: CLI 0.175.0, tag rust-v0.175.0, commit e238de1bcd1053af0d24da373a37391f5dd4df63; digest publicado 9ed2110b4f0a2792faa7ee5a6bec2c56c14204470affbdef0f03c4c184299c42, binario no ejecutado. Revisión independiente del código oficial linux_run_main.rs y seccomp.rs confirma que el backend legacy Landlock rechaza políticas sin escritura global y concede lectura desde /. V01/V08 parciales documentales; V02/V05/V06 BLOCKED; V03/V04/V07 NOT RUN. Sin candidato, commit técnico, push, ejecución hospedada ni API. Base cffe6afc6fe2499b99bb7d2d5eb388a1c5a600d9 e índice vacío según Codex. Preservación DIAG-003 y árbol 7c0a071a69348f77d9697d5769b03389dbdd4f9a reportados por Codex, no verificados independientemente; custodia permanente pendiente. B12 histórico intacto. Conforme RA04–RA05, no repetir Landlock; siguiente alternativa PT0-FEEDBACK-LINUX-002: evaluar Bubblewrap soportado por Codex CLI con perfil AppArmor específico, sin relajación global. Mantener V01–V08, un paquete, una ejecución hospedada máximo diez minutos, cero API, autorización separada para activación. No acreditar aislamiento ni inferencia por mera revisión documental. DIAG-003 suspendido; B/C pendientes.

### Antecedente LINUX-002 · Dictamen documental previo a R02 (2026-12-09)

**Estado en aquella revisión documental, antes de R02.** Revisión documental oficial favorable para Bubblewrap de distribución y perfil AppArmor específico `bwrap-userns-restrict` en Ubuntu 24.04. Versión CLI 0.175.0 identificada; procedencia y digest publicado; `codex sandbox --permission-profile tgcv-linux002 --cd /opt/tgcv-linux002/workspace -- /bin/bash /opt/tgcv-linux002/probe.sh` propuesto y verificado documentalmente, no ejecutado en runner. No sustituir por `codex sandbox linux`. El perfil solo se aplica al `/usr/bin/bwrap` correspondiente, identificar ejecutable real de Codex. Sin modificaciones globales AppArmor, `sudo` solo en fase de confianza si queda expresamente autorizado; agente bajo usuario separado sin `sudo`. V01/V08 parciales locales; V02–V07 NOT RUN. Parche técnico LINUX-002 vacío; ningún candidato creado, commit técnico, push, run ni API.

**Bloqueo de contexto en aquella sesión:** checkout Cloud visible en rama `work` y SHA `6d0c02b02fd1095ed309533a5798d76f0b5fa88e`, no rama técnica autorizada. Rama remota `web/pt0-feedback-poc` comprobada en `cffe6afc6fe2499b99bb7d2d5eb388a1c5a600d9`; `web/AGENTS.md` obliga STOP ante discrepancia. Copia DIAG-003 de otra sesión (`/workspace/diag003-custody.LFAMFX/`) no visible ni verificable aquí; no afirmar custodia permanente. La referencia de árbol `7c0a071a69348f77d9697d5769b03389dbdd4f9a` no sustituye al parche no persistido. Mantener custodia como pendiente, evitar borrado del entorno que pueda conservarla; no detener pruebas sintéticas sobre nueva base limpia por falta de un parche histórico inaccesible, si puede garantizarse que no se altera ningún archivo existente.

**Procedimiento indicado en aquella sesión, ya superado:** antes de implementar, comprobar `git status --porcelain --untracked-files=all`, rama, HEAD y upstream en el checkout Cloud; solo si limpio, seleccionar `web/pt0-feedback-poc` desde su remote exacto en el checkout existente (sin worktree ni cambio remoto), volver a verificar SHA exacto y limpiar índice. Si no es posible o hay cambios sin custodia, STOP sin reset, clean, stash ni sobrescritura. Inspeccionar rutas históricas DIAG-003 sin modificar; declarar custodia NO VERIFICADA si ausentes. Luego preparar únicamente dos archivos candidatos inactivos y controles locales V01–V08 hasta su alcance posible. Sin commits/push, Actions, API, main o ampliaciones. El paso al runner requiere autorización separada.

### Preparación local A — especificación histórica de LINUX-001
Codex Cloud TGCV Web Solo yo, rama web/pt0-feedback-poc, base cffe6afc6fe2499b99bb7d2d5eb388a1c5a600d9. Preservar candidato DIAG-003 fuera del nuevo diff; no borrar trabajo sin copia verificada. Verificar fuente oficial y versión exacta CLI, mecanismo de sandbox sin API, perímetro y controles; STOP si no soportado. Proponer lista cerrada de archivos nuevos bajo web/feedback-poc/linux/ y plantilla inactiva fuera de .github/workflows; no modificar históricos ni componentes aceptados. Pruebas sintéticas inocuas, manifiesto SHA256, resultados individuales PASS/FAIL/BLOCKED/NOT RUN, evidencia de identidad y configuración antes/después, sin secretos. Regresión existente, distinguir B12 histórico si falla; no modificarlo sin autorización. Entregar parche íntegro, hash, bytes, líneas, árbol previsto, estado local/remoto e índice real vacío. Dirección autoriza diseño y preparación del encargo; ejecución local por lanzamiento expreso de Codex, sin commit técnico, push, Actions, API, main, publicación ni ampliación de permisos. Activación hospedada requiere revisión independiente y autorización separada.

Las especificaciones macOS, autorizaciones consumidas y secuencias 4B anteriores conservadas a continuación son antecedentes históricos, no instrucciones vigentes. RA04–RA06 sustituyen exclusivamente la selección tecnológica y secuencia operativa de realimentación; restantes restricciones y contratos siguen vigentes.


## Índice

- [F0 — Preparación del entorno y de Codex](#f0--preparación-del-entorno-y-de-codex)
- [F1 — Layout y páginas estáticas — SP1](#f1--layout-y-páginas-estáticas--sp1)
- [F2 — Contenidos detallados, integración editorial y aprendizaje — SP2](#f2--contenidos-detallados-integración-editorial-y-aprendizaje--sp2)
- [F3 — Evidencias científicas — SP3](#f3--evidencias-científicas--sp3)
- [F4 — Playground y demostrador completo — SP4](#f4--playground-y-demostrador-completo--sp4)
- [F5 — Validación integrada y preparación para publicación](#f5--validación-integrada-y-preparación-para-publicación)
- [Dependencias y reglas de ejecución](#dependencias-y-reglas-de-ejecución)
- [Ficha de ejecución y seguimiento](#ficha-de-ejecución-y-seguimiento)
- [Desglose operativo de paquetes preparatorios](#desglose-operativo-de-paquetes-preparatorios)
- [PT0.4 — Instrucciones permanentes y ficha operativa](#pt04--instrucciones-permanentes-y-ficha-operativa)
- [PT0.5 — Entorno de ejecución, comandos y controles técnicos](#pt05--entorno-de-ejecución-comandos-y-controles-técnicos)
- [PT0.5.6 — Inicio autorizado y definición de alcance (2026-12-06)](#pt056--inicio-autorizado-y-definición-de-alcance-2026-12-06)

Organizar el alcance de desarrollo en fases, paquetes, dependencias, entregables y condiciones de cierre.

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

PT0 se completa mediante los cinco pasos y la actividad intermedia 4B aprobados en DEC-PT0-CLOUD-003 y Plan Maestro §7.7.1, sin crear otra fase ni repetir evidencias válidas.

| Paso | Entregable | Estado |
|---|---|---|
| 1 | Maestros e instrucciones coherentes, esquema operativo y relectura remota | Cerrado documentalmente |
| 2 | Configuración Cloud mínima y habilidad de inicio sincronizadas | Cerrado documentalmente |
| 3 | Paquete Codex: workflow auxiliar estándar, integración Astro–Playwright y suite básica axe | Implementado y revisado; navegador acreditado en paso 4 |
| 4 | Ejecución real segura de tres motores, DOM, captura y axe, con informes estándar | Cerrado y aceptado por dirección (2026-12-08; C03.5 PASS) |
| 4B | PT0-TRANS-04B: ciclo autónomo acreditado | 4B.3a y revisión local 4B.3b aceptadas; RA04–RA06: etapa A Linux técnicamente acreditada en H.1, cierre formal H.4 pendiente y etapa B pendiente de autorización propia |
| 5 | Revisión documental, aceptación expresa PT0 y preparación del diagnóstico F1 | Pendiente |

PC01–PC03 históricos, PC04 cancelado, CI-004 descartado. No exigir G01–G10 ni integrar infraestructura compleja anterior. Mantener alcance y criterios de producto SP1–SP4. Para la validación de producto, Codex Cloud mantiene el ciclo principal de ingeniería y GitHub Actions ejecuta la validación reproducible de navegadores cuando corresponda. En el modelo auxiliar 4B, GitHub Actions proporciona la infraestructura hospedada del circuito objetivo de realimentación distribuida conforme a RA04–RA06 y a las autorizaciones específicas de cada etapa. La acreditación sintética de la etapa A mantiene pendiente la acreditación operativa del circuito distribuido. Las autorizaciones de ejecución, consolidación y publicación permanecen separadas.

### PT0-TRANS-04 — Resultado vigente

C03.4 (run 48132749450) acredita sandbox efectivo mediante perfil específico, UID ordinario, PID anidado y seccomp; C03.5 (run 48134895690, job 147720644781) acredita full: 330/369 E2E y 51/54 a11y PASS, cero FAIL, 42 exclusiones justificadas (F18–F26 escritorio, F33–F34 tableta/móvil, A04 escritorio); A04 6/6 PASS. Candidato 8314cbf205619f75f4a2222a5835eefdd1cbdcff; workflow main 6d0c02b02fd1095ed309533a5798d76f0b5fa88e. Informes 16201093024 y 16200448566, retención siete días; metadatos y logs verificados, ZIP no inspeccionados. Véase Development Progress.

C03 cerrado técnicamente. No repetir diagnóstico ni full sin nueva autorización. Los registros de candidato y C01 siguientes son antecedentes históricos. Paso 4B requiere aceptación del paso 4 y autorización propia.

### PT0-TRANS-04B — Automatización del ciclo de validación, diagnóstico y corrección

#### PT0-TRANS-04B.3b — Especificación aprobada (2026-12-09), autorización operativa pendiente

Base candidata 0a5995e33539dbcd516e4f834dd5a7ade958e713; entorno de ingeniería Codex Cloud TGCV Web. Reutilizar módulos Python de 4B.3a. Objetivo: acreditar infraestructura real entre jobs con agente y validación sintéticos, cero API; no acreditar ciclo funcional real P01 hasta 4B.4.

Arquitectura: coordinador acotado TGCV Web Feedback; job Ubuntu 24.04 de validación lectura; job macos-15-intel candidato de corrección simulada sin credenciales Git de escritura; job Ubuntu de control e integración determinista; job Ubuntu de revalidación del nuevo SHA. PASS remite a revisión humana, incumplimiento detiene. C01 coordinador YAML; C02 adaptador de estado; C03 manifiesto de evidencias; C04 entorno macOS y aislamiento; C05 transferencia de parches; C06 integrador Git; C07 concurrencia/deduplicación; C08 registro. Sin servidores ni bases de datos adicionales.

Separar permisos por job, checkout sin credenciales persistentes, acciones fijadas por SHA, código de control de referencia confiable separado del candidato. Validación y agente sin escritura Git; integración sin API ni agente, escritura solo a rama aislada autorizada, con comprobación de referencia y actualización Git no forzada condicionada al SHA esperado. contents:write no restringe por sí solo a una rama; evaluar protección efectiva y detener si no puede garantizarse el alcance. macOS remoto no implica aislamiento: comprobar confinamiento, acceso a archivos y credenciales, capacidad de elevación y red del proceso simulado; no extrapolar al agente real sin verificar su configuración efectiva.

Estado entre jobs mediante outputs y artefactos inmutables identificados por paquete, run, intento, iteración, SHA y digest; verificar procedencia con metadatos de Actions obtenidos por canal confiable, esquema, tamaño, rutas y digest antes de consumir; digest solo no acredita autenticidad. No ejecutar contenido de informes ni parches como código en job privilegiado. Rechazar enlaces simbólicos, rutas ambiguas, cambios de modo, archivos protegidos y discrepancias de identidad. Concurrencia por paquete sin cancelar ejecución vigente; comprobar duplicados y SHA remoto antes de integrar; no force push. Preservar workflow manual y sandbox acreditado.

Pruebas aprobadas B01 transferencia de estado entre runners; B02 identidad/digest incorrectos rechazados; B03 artefacto ausente o de otro run rechazado; B04 aislamiento macOS y ausencia de credenciales de escritura; B05 intento de acceso fuera de perímetro rechazado; B06 parche fuera de alcance/protegido rechazado; B07 integración Git sintética válida en rama aislada; B08 SHA concurrente rechazado; B09 duplicado sin segunda integración; B10 límites y parada segura; B11 PASS inicial sin agente; B12 regresión S01–S14 y preservación de workflow/suites. Evidencia por escenario, logs y referencias Git; distinguir controles simulados de efectivos. Si no es posible demostrar aislamiento o escritura restringida, no declarar acreditación.

Secuencia aprobada: diseño y revisión; implementación Cloud con workflows inactivos y pruebas locales; revisión independiente; autorización separada de activación y ejecución real sin API; revisión de evidencias y aceptación. No main, publicación, credenciales API, agente real, relajación de seguridad ni 4B.4. Cualquier cambio de workflow en main requiere autorización separada; evaluar disparadores preexistentes antes de push. Límites concretos y rama de ejecución se fijarán en ficha de autorización, no se presuponen.

**4B.3b.4a — Mecanismo de activación aprobado por Dirección (2026-12-09).** Push focal en web/pt0-feedback-poc, base aceptada 5a61d95825417d1c48f985c309ff8c8385086826; sin main ni repositorio adicional. Preparar variante del YAML inactivo con filtro exacto de rama y ruta exclusiva, comprobar evento push, intento 1, repositorio, rama, SHA de workflow igual al SHA del evento, padre exacto previamente autorizado y diff limitado al workflow de activación. No exigir autorreferencia del SHA del commit que contiene el YAML. Revisar todos los disparadores existentes contra el diff exacto antes de push; detener si hay efectos colaterales o no se puede demostrar alcance. Primera ejecución caso correction, cuatro jobs read-only, máximo 3 min por job según plantilla, cero API, Git exclusivamente sintético local, retención 7 días; initial-pass en ejecución separada autorizada posteriormente. No rerun automático, no escritura remota ni cambios en workflow permanente. Verificar identidad, artefactos, aislamiento macOS, transición y resultado; no acreditar integración remota. Preparación local y activación/push requieren autorización operativa expresa; no ejecutar por aprobación documental. Desde F1 conservar Run workflow manual según modelo aprobado.

**4B.3b.4b — Ficha operativa PT0-FEEDBACK-RO-001 (autorizada por Dirección, 2026-12-09).** Codex Cloud TGCV Web prepara, verifica y activa en un paquete único condicionado. Rama web/pt0-feedback-poc, padre exacto 5a61d95825417d1c48f985c309ff8c8385086826. Único archivo nuevo .github/workflows/tgcv-web-feedback-poc.yml, derivado de plantilla aceptada; escenario correction fijo; push exacto rama/ruta, evento push, intento 1, SHA workflow/evento coincidentes, padre exacto y diff exclusivamente archivo nuevo. Comprobar antes del push los 53 workflows existentes y disparadores aplicables al cambio exacto, estado remoto y ausencia de cambios protegidos; si no se garantiza alcance, detener sin push. Revisar sintaxis, permisos y regresión local; no cambiar módulos aceptados para salvar fallos sin autorización. Cuatro jobs contents:read, 3 min/job, límite de estado 900 s existente, sin API, credenciales nuevas, escritura remota, main, publicación ni rerun. Una ejecución focal, retención 7 días. Registrar Run ID, intento, SHA, runners, logs de sondeos macOS, artefactos ID/digest, estados y resultado; comprobar cero ejecuciones colaterales. Si falla, detener y conservar evidencia; no corregir/reintentar automáticamente. No acreditar agente real ni integración remota. Autorización solicitada incluye commit/push activador y una ejecución hospedada; revisión posterior independiente.

**4B.3b.4b — Resultado definitivo PT0-FEEDBACK-RO-001 (2026-12-09): FAIL, autorización consumida.** Run [48198860799](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48198860799), push intento 1, único run asociado al commit ce224f279dd061d4d8a4845eb761181ddeb1cadc, hijo de la base autorizada; único archivo añadido: workflow focal. J01 147945645576 PASS (FAIL sintético previsto); J02 147945743360 FAIL (Abort trap: 6, salida 134, primer lanzamiento confinado); J03 147945946184 y J04 147945945933 omitidos. Artefacto 16233004711, SHA-256 4683be0f164788b0914630e88b2f86676e7ad357e8a67bdb3dea1882f97bf39f, transferencia Ubuntu→macOS y digest verificados, caducidad 2026-12-16T00:45:35Z; conservar copia verificable antes de caducidad, aún no confirmada. Ubuntu 24.04 Python 3.12.3; macOS 15 Intel Python 3.14.7. B01 transferencia parcial acreditada; validación interna del manifiesto, B04/B05 confinamiento y B07 integración hospedada no acreditados; revalidación no ejecutada. Sin reintento ni escritura remota durante jobs. 4B.3b permanece abierto. No reutilizar autorización.

**4B.3b.4c — Diagnóstico macOS aprobado por Dirección (2026-12-09).** Revisión estática 4c.1–4c.2 y especificación 4c.3 completadas, sin ejecución ni implementación. Fuente: web/feedback-poc/macos-sandbox.sh en ce224f279dd061d4d8a4845eb761181ddeb1cadc. Hipótesis no demostradas: inicialización Python, dependencias dinámicas, mapeo ejecutable, servicios del sistema, sandbox-exec, entorno reducido e importaciones. Hallazgos: inventario dinámico ausente, file-map-executable no explícito, cwd exterior, ausencia de arranque mínimo, sondeos agrupados, comprobación de entorno por patrones y metadatos exteriores permitidos. Causa raíz abierta.

**Especificación diagnóstica 4c.3.** Propuesta: Codex Cloud TGCV Web, GitHub Actions macos-15-intel, base ce224f279dd061d4d8a4845eb761181ddeb1cadc, un run, 5 min, contents:read, sin credenciales persistentes ni API, retención 7 días. D01 inventario; D02 referencia de confianza sin sandbox; D03 reproducción; D04 contraste de hipótesis con variantes predefinidas; D05 importaciones individuales; D06 sondeos; D07 adaptador sintético solo confinado tras todos los controles; D08 evidencias. A01 entorno habitual, A02 reducido, A03 perfil original, A04 cwd interno, A05 mapeo específico, A06 dependencias identificadas, A07 perfil mínimo candidato. S01 usuario ordinario, S02 lista exacta de entorno, S03/S04 lectura/escritura exterior denegadas, S05 contenido repositorio denegado, S06/S07 modificación control/entrada denegada, S08 red denegada, S09 sudo denegado, S10 programas no autorizados denegados, S11 lectura entrada permitida, S12 escritura salida permitida, S13 metadatos conforme a perímetro previamente aprobado. Abortos, ausencia de resultado y excepciones inesperadas son ERROR, no PASS de denegación. Variantes revisadas previamente; sin ampliación dinámica de permisos ni ejecución de adaptador fuera de sandbox. Parada ante incumplimiento de seguridad; conservar evidencia incluso ante aborto. Artefacto: environment.json, runtime-dependencies.json, profiles.json, startup-results.json, security-probes.json, adapter-result.json (si procede), diagnostic-summary.json y SHA256SUMS; sin secretos ni volcados de memoria. Dictámenes independientes de causa, confinamiento y adaptador; ninguno acredita ciclo completo. Mantener deny default, permisos mínimos específicos, código/entrada solo lectura, salida limitada, red y elevación denegadas. 4c.4 consolidación normativa; 4c.5 requiere autorización operativa separada, revisión de activación focal y alcance antes de cualquier push/run. No main, cambios técnicos, rerun ni nueva ejecución por aprobación documental.

**4B.3b.4c.5 — PT0-FEEDBACK-DIAG-001: autorización expresa de Dirección (2026-12-09).** Autorizada preparación e implementación en Codex Cloud TGCV Web (Solo yo), validación local, un commit/push focal condicionado, una única ejecución hospedada y recuperación/consolidación de evidencias. Rama web/pt0-feedback-poc, base exacta ce224f279dd061d4d8a4845eb761181ddeb1cadc; cambios exclusivamente nuevos bajo web/feedback-poc/diagnostics/ y .github/workflows/tgcv-web-feedback-diagnostic.yml. Preservar módulos aceptados y workflow RO-001. Activación push con filtro exacto rama/ruta, evento push, intento 1, repo/ref/SHA workflow-evento coincidentes, padre exacto y lista cerrada de archivos revisados. Antes del push verificar identidad remota/local, diff, regresión local, YAML, permisos, referencias de acciones y todos los disparadores existentes contra diff; STOP si cualquier control falla o no se acredita ausencia de efectos colaterales. Un job macos-15-intel, máximo 5 min, contents:read, checkout sin credenciales persistentes, cero API, retención 7 días. Ejecutar D01–D08, A01–A07 y S01–S13 según especificación 4c.3; variantes acotadas previamente revisadas, sin ampliación dinámica. Fallo de arranque esperado puede permitir siguiente variante predefinida; incumplimiento de seguridad impide adaptador y exige STOP. Adaptador únicamente confinado tras todos los controles; referencias sin sandbox solo código diagnóstico de confianza. Conservar evidencia individual incluso ante aborto, sin secretos ni volcados de memoria; dictámenes separados de causa, confinamiento y adaptador. No main, publicación, escritura Git remota desde runner, modificaciones de componentes aceptados, ampliación de permisos, reintentos ni ciclo completo. Recuperar run/attempt/SHA/job, logs, artefactos/digests, perfiles y resultados; comprobar ausencia de runs colaterales. Autorización consumida por una ejecución; revisión independiente posterior. Pendiente lanzamiento manual de tarea Codex Cloud.

##### 4B.3b.2 — Implementación local verificada; revisión independiente 4B.3b.3 apta (2026-12-09)

**2026-12-09 · Aceptación formal de Dirección.** Cerradas 4B.3b.2 y 4B.3b.3 en alcance local y sintético, candidato 5a61d95825417d1c48f985c309ff8c8385086826. Siguiente: preparar 4B.3b.4, primero ejecución hospedada de solo lectura sin API y después evaluación de escritura remota restringida. No se autoriza todavía activación, ejecución, modificación de main ni ampliación de permisos.

**2026-12-09 · Revisión independiente PT0-TRANS-04B.3b.3 — APTO en revisión independiente; posteriormente aceptado por Dirección.** Comparación 0a5995e33539dbcd516e4f834dd5a7ade958e713 → 5a61d95825417d1c48f985c309ff8c8385086826: ahead 2/behind 0, catorce archivos (siete técnicos, siete maestros); implementación 8536a3cb035459c7a45cb9cd86df31a65bd2f15c. Relectura directa de handoff.py, git_adapter.py, job.py, integration.py, macos-sandbox.sh, templates/feedback.yml, test_jobs.py y documentos de candidato; rama remota coincide. GitHub devuelve cero runs push para ambos commits; main permanece 6d0c02b02fd1095ed309533a5798d76f0b5fa88e. Se revisó fuente oficial fijada de upload-artifact y download-artifact: artifact-digest en output hexadecimal de 64 caracteres compatible, descarga por ID y ZIP bruto soportadas. Orquestación de cuatro jobs con contenidos read, plantilla inactiva, transferencias con validación de identidad y SHA-256, Git local transaccional sin remoto; no se detectó defecto estático bloqueante en alcance local. Las 27 pruebas PASS, npm validate, actionlint y comprobación de entorno constan en informe Codex, no reejecutadas independientemente. B04 confinamiento macOS efectivo, B01/B03 custodia y transferencia hospedadas, B05 perímetro macOS y B07–B09 concurrencia entre runners y escritura Git remota siguen SIN ACREDITAR. La prueba B07 solo demuestra commit Git local en repo sintético; B09 deduplicación local, no distribuida. Tras aceptación de Dirección, preparar 4B.3b.4 con autorización específica, primera ejecución de lectura sin API, sin token de escritura y sin relajar seguridad. Resolver activación desde rama predeterminada o repositorio aislado antes de cambiar workflows; no modificar main ni ejecutar Actions por este dictamen.

Entorno Codex Cloud TGCV Web, repositorio jcarmonabastida-pixel/TGCV, continuar web/pt0-feedback-poc desde 0a5995e33539dbcd516e4f834dd5a7ade958e713, sin reescribir historial. Fuentes normativas strategy/tgcv-web-master. Implementar C01–C08, reutilizando 4B.3a; código y pruebas bajo web/feedback-poc y plantillas YAML inactivas fuera de .github/workflows. Preparar B01–B12 y ejecutar controles locales posibles, regresión S01–S14, sintaxis y revisión de seguridad. Distinguir resultados locales de B01–B12 que requieren runners reales; no declarar acreditación anticipada. Diseñar y documentar mecanismo de aislamiento macOS, permisos efectivos, custodia, identidad, deduplicación y actualización Git condicionada; comprobar fuentes/versiones de acciones y registrar limitaciones. Revisar disparadores antes de push; detener si alcance no garantizado. Preservar workflow manual, sandbox, suites, Home y lockfile. Cero API, sin credenciales nuevas, sin ejecución Actions ni aprovisionamiento real macOS, sin activar workflows, sin main ni publicación. Entregar código, pruebas reproducibles, resultados, riesgos, instrucciones de activación posterior, commits y relectura remota. Autorización solicitada: implementación y pruebas locales Cloud, commit/push restringido, consolidación documental y revisión; 4B.3b.4 requiere autorización separada.

#### PT0-TRANS-04B.3a — Especificación implementada y aceptada por dirección (2026-12-09)

**2026-12-09 · Aceptación formal PT0-TRANS-04B.3a.** Dirección acepta el cierre en alcance de simulación determinista, candidato 0a5995e33539dbcd516e4f834dd5a7ade958e713, revisión independiente registrada en 3a92cf0bea889f8408e631ec371a237641890bb9. S01–S14 PASS reportados por Codex, código revisado independientemente, sin reejecución independiente. No acredita agente real, autenticidad de artefactos, persistencia entre jobs, concurrencia distribuida ni integración Git efectiva. Siguiente 4B.3b: especificar aislamiento, permisos y controles entre jobs; requiere autorización separada. No API, Actions, main, publicación ni F1.

Ingeniería en Codex Cloud; rama propuesta web/pt0-feedback-poc desde candidato acreditado 8314cbf205619f75f4a2222a5835eefdd1cbdcff; fuentes normativas vigentes en strategy/tgcv-web-master. No fusionar indiscriminadamente ramas. Consumo API 0 USD, ninguna credencial nueva.

**Componentes:** (1) contrato de ejecución y validación de esquema, autorización, identidad, alcance y límites; (2) coordinador TGCV Web Feedback acotado; (3) gestor de estado, iteraciones, SHA, concurrencia y deduplicación; (4) adaptador del workflow acreditado sin alterar controles; (5) agente simulado determinista sin API; (6) control independiente de integración y alcance del parche; (7) pruebas y evidencias.

**Máquina de estados:** AUTORIZADO → VALIDANDO → CLASIFICANDO. PASS → revisión humana y fin; FAIL corregible dentro de límites → CORRIGIENDO → VERIFICANDO → NUEVO SHA → VALIDANDO. Cualquier fallo de identidad, seguridad, alcance, evidencia o límite → PARADA y escalado; fallo transitorio solo según reintento autorizado. Verificar SHA vigente antes de integrar; duplicados no generan nueva intervención. Cada transición requiere condición verificable y registro. El agente no controla transiciones ni aceptación.

**Simulación obligatoria:**

| ID | Escenario | Resultado |
|---|---|---|
| S01 | FAIL y parche válido | Nueva validación |
| S02 | PASS inicial | Cero intervenciones |
| S03 | FAIL → corrección → PASS | Fin automático |
| S04 | Dos correcciones sin éxito | Parada por límite |
| S05 | Parche fuera de alcance | Rechazo |
| S06 | Modificación de pruebas protegidas | Rechazo |
| S07 | SHA concurrente | Parada |
| S08 | Resultado duplicado | Sin nueva intervención |
| S09 | Instrucciones maliciosas en informes | Sin ejecución |
| S10 | Presupuesto agotado | Parada |
| S11 | Tiempo agotado | Parada |
| S12 | Error de autenticación simulado | Parada |
| S13 | Evidencia incompleta o inconsistente | Parada segura |
| S14 | Fallo transitorio de infraestructura | Según límite autorizado |

**Restricciones:** preservar workflow manual, matriz 3×3, sandbox Chromium, pruebas y custodia. No instalar Codex GitHub Action, aprovisionar macOS, crear claves, consumir API, ejecutar GitHub Actions, modificar main, publicar ni iniciar 4B.3b. Workflows candidatos sin disparadores activos; revisar disparadores preexistentes del repositorio antes de push y detener si no puede garantizarse el alcance autorizado. No afectar Home ni SP4.

**Criterios de cierre:** contrato implementado y validado; coordinador acotado y determinista; S01–S14 PASS; separación de responsabilidades; workflow acreditado preservado; controles técnicos y sintaxis PASS; cero consumo API; código y documentación persistidos y relectura remota verificada. La simulación no acredita agente real ni ciclo real.

**Paquete de autorización propuesto:** creación de rama aislada, implementación y pruebas deterministas en Codex Cloud, revisión técnica y seguridad, commit/push restringido y verificación remota, consolidación de maestros afectados. Pendiente autorización expresa; la aprobación documental no autoriza ejecución.


Actividad transversal SP1–SP4 entre pasos 4 y 5. Dependencia: paso 4 acreditado y workflow manual disponible en main tras integración selectiva autorizada. Objetivo y alcance: Plan Maestro §7.7, ciclo autónomo, sin ampliar PT0-TRANS-03. Entregables: 4B.1 evaluación y 4B.2 diseño aprobados; 4B.3a coordinador y simulación sin API; 4B.3b aislamiento/permisos; 4B.4 ciclo real; 4B.5 parada y seguridad P02–P08; 4B.6 consolidación y aceptación. Contrato y límites en Plan Maestro §7.7. No activar automatización, credenciales ni modificar main sin autorización específica. No cerrar PT0 antes de acreditar 4B.

### Revisión del candidato PT0-TRANS-03

Revisión independiente de candidato PT0-TRANS-03 (2026-12-08): GitHub confirma base 061fb6f4c87e3b1ff68c74772f815d3b3a05127e; implementación ee7e0bc3473c3ef2405cb0e484b0762cd85c1f46; punta 8a61100e015a61f27fe0d53390c95846ef269825; 2 commits, 13 archivos afectados, cero ejecuciones push asociadas al SHA final. Revisados directamente workflow, Playwright, Astro y suite axe; el contrato de matriz 3×3, sandbox Chromium, modalidades, custodia 7 días y control positivo se encuentran implementados. Los PASS de npm ci, validate, 369 E2E y 54 a11y descubiertos, actionlint, servidor y limpieza proceden del informe de Codex, no de nueva ejecución independiente. La ejecución real de navegadores permanece pendiente. El workflow no figura en Actions de main (404); la rama candidata diverge de strategy/tgcv-web-master (2 ahead, 9 behind), por lo que su documentación no debe fusionarse sin reconciliar las decisiones posteriores, en especial PT0-TRANS-04B. Dictamen: candidato apto para preparar paso 4, condicionado a integración selectiva del workflow en main y autorización expresa, verificación de referencia, seguridad y ejecución. Sin tocar main, ejecutar Actions, publicar o cerrar PT0.

Integración selectiva autorizada por dirección (2026-12-08): workflow permanente .github/workflows/tgcv-web-browser-validation.yml incorporado exclusivamente a main en 763240b64915e39c7153e4767bd66a62956d06e0, blob 8c14b52d85af0e0d58868297ec224f9fa1b0032f idéntico al candidato 8a61100e015a61f27fe0d53390c95846ef269825. API Actions confirma workflow activo ID 445678261. Incidencia no prevista: push a main activó workflows de investigación preexistentes runs 48089812169 y 48089812191, en progreso al consultar; no cancelados ni modificados. No se lanzó el workflow web. Paso 4 requiere autorización separada; seleccionar main como referencia del workflow, rama web/pt0-browser-auxiliary, SHA candidato completo y modalidad full. No se integra código web ni se publica. 4B permanece pendiente.

### PT0-TRANS-04-C01 — Corrección focalizada de primera validación

- Fase: PT0, paso 4, SP1–SP4. Estado: autorizado expresamente por dirección el 2026-12-08 conforme a ficha, prompt, SHA, rama, alcance y restricciones; pendiente de lanzamiento en Codex Cloud.
- Base y rama: 8a61100e015a61f27fe0d53390c95846ef269825, web/pt0-browser-auxiliary; punta remota verificada idéntica.
- Objetivo: resolver bloqueo de sandbox Chromium y defecto de localizador A04 del run 48090472291, job 147562429806.
- Fuentes: AGENTS, Plan Maestro §7.7 vigente en strategy/tgcv-web-master, Development Progress, Acceptance Criteria, logs y artefactos E2E 16180924888 y a11y 16181683163 (caducidad 2026-12-15).
- Alcance: diagnóstico de causa concreta de sandbox Ubuntu 24.04; solución mínima específica del ejecutable/entorno, preservando protecciones; corrección A04 con comprobación explícita de nombre accesible antes/después, aria-expanded, navegación visible y auditoría axe; conservar matriz y cobertura.
- Exclusiones: no sandbox desactivado, relajación global AppArmor, infraestructura histórica, rediseño Home, cambios main, ejecución Actions, publicación, F1 o 4B. Si requiere privilegios específicos, justificar y someter a revisión antes de ejecución real.
- Procedimiento: verificar identidad y autorización; recuperar evidencia; diagnosticar; implementar correcciones mínimas; npm ci, validate, descubrimiento E2E/a11y, revisión estática workflow y seguridad; comprobar no disparadores push; publicar candidato en misma rama y verificar SHA remoto; informe y actualización documental sin sobrescribir maestros posteriores.
- Entregables: diff, referencias, diagnóstico y justificación de seguridad, resultados PASS/FAIL/BLOCKED, limitaciones, candidato limpio.
- Aceptación: revisión técnica del candidato; ejecución real y eventual actualización selectiva de main requieren autorización separada. No declarar sandbox ni A04 acreditados por estática.
- Custodia: preservar enlaces y resultados estándar; no publicar datos restringidos. No cerrar PT0.

### PT0-TRANS-03 — Implementación auxiliar de navegador

Estado: implementado y publicado en rama candidata; revisión estática APTO para preparar paso 4, no acreditación real.

Autorización expresa de dirección (2026-12-08): PT0-TRANS-03, base 061fb6f4c87e3b1ff68c74772f815d3b3a05127e de strategy/tgcv-web-master, rama web/pt0-browser-auxiliary. Autoriza creación de rama, npm ci, implementación, controles técnicos, correcciones, documentación, commits y push condicionado a ausencia de activación de workflows. No autoriza Actions, main, CI-004, publicación ni F1. La base autorizada queda fija aunque avance la documentación. Dirección comunica lanzamiento con prompt completo antes de formalizar autorización; ejecución en curso según su comunicación, no verificada directamente. Actividad interna de PT0, transversal SP1–SP4; no nuevo paquete de primer nivel.

| Campo | Especificación |
|---|---|
| Identificador | F0 / PT0-TRANS-03 |
| Objetivo | Candidato de infraestructura auxiliar estándar |
| Alcance | Workflow, integración Astro–Playwright, suite axe, controles técnicos y documentación |
| Exclusiones | Rediseño Home, funcionalidades nuevas, infraestructura CI-004, main, publicación, F1 y ejecución real Actions |
| Fuentes | AGENTS raíz y web, Plan Maestro §7.7, Technical Baseline, Codex Workflow, Acceptance Criteria, código y lockfile de base autorizada |
| Dependencias | Transición pasos 1 y 2 cerrados |
| Entregables | Workflow, configuración y pruebas, informe, commits y documentación |
| Validación | npm ci, npm run validate, descubrimiento E2E y a11y, revisión estática YAML y seguridad; distinguir no ejecutado |
| Aceptación | Candidato listo para revisión y acreditación separada en paso 4 |
| Consolidación | Rama web/pt0-browser-auxiliary desde SHA 061fb6f4c87e3b1ff68c74772f815d3b3a05127e; commits y push condicionados a no activar workflows; no integrar todavía |

Procedimiento: (1) verificar repositorio, rama, SHA, instrucciones y autorización; (2) revisar código y pruebas existentes; (3) npm ci y controles de referencia; (4) implementar workflow conforme al contrato §7.7; (5) ajustar servidor Astro–Playwright, sandbox explícito Chromium y conservar nueve proyectos; (6) implementar A01–A08 conforme al Plan Maestro; (7) ejecutar validate, descubrimiento de suites, revisión estática y corregir dentro del alcance; (8) documentar resultados, limitaciones, limpieza y candidato, consolidar solo según autorización. No relajar protecciones, no instalar navegadores en Cloud como requisito, no activar Actions ni afirmar acreditación real. Detenerse ante necesidad fuera de alcance. La ejecución manual y cualquier integración en main requieren decisión separada.

### Antecedente histórico de validación funcional — 2026-12-07

PT0.5.6.7 — 5.1–5.4 completados localmente y evaluados PASS (2026-12-07); 5.4 e INC-T-PT0.5.6.7-001 CERRADOS documentalmente tras escritura y relectura exacta 6/6 (referencia a7cbf4493d63364f2147d695a1ec56da39999675). Paso 5: 4/7 (57,1 %); PT0.5.6.7 4/7 (57,1 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). Siguiente 5.5 matriz completa, pendiente autorización expresa y sincronización documental segura preservando tres cambios locales autorizados y 12 huellas. No aceptación WCAG, commit/push técnico, instalaciones, main ni publicación.

Antecedente histórico de 5.3.7 (superado por el estado vigente anterior): Auditoría A01–A04 aportada por dirección: 369 pares únicos proyecto/control, F01–F41 completos; cada motor escritorio 32 PASS/9 SKIP, tablet y móvil 39 PASS/2 SKIP cada uno; F18–F26 6 PASS/3 SKIP cada uno, F33–F34 3 PASS/6 SKIP cada uno, restantes 9 PASS. 39 exclusiones coinciden exactamente con conjunto autorizado. Tres manifiestos e informes HTML verificados, seis huellas técnicas intactas, diff check y rama PASS. A05: F38 corregido (200/304 con navegación efectiva), 183 hints aislados mediante tsconfig strict, regeneración de informe mitigada con reporter explícito y almacenamiento externo. A06: cierre 5.3.7 y 5.3 7/7, paso 5 actividades 3/5; siguiente 5.4 ciclo servidor y aislamiento Vitest, después 5.5 validate. PT0.5.6.6 4/7, PT0.5.6 y PT0.5 5/8. Sin autorización commit/push técnico; no aceptación visual ni accesibilidad. Evidencias locales comunicadas, no acceso directo.

Catálogo de ejecución del [Plan Maestro](TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md). Cada paquete sigue el [procedimiento Codex](TGCV_WEB_CODEX_WORKFLOW.md) y los [criterios de aceptación](TGCV_WEB_ACCEPTANCE_CRITERIA.md). Los estados se verificarán con evidencia de ejecución; este catálogo no acredita cierres.

El catálogo contiene 41 identificadores originales y cinco SP2-IE adicionales (46 paquetes principales). Los desgloses PT0.5, CD1 y PT1.1.1–PT1.1.3 no se cuentan de nuevo; estos últimos son actividades internas de PT1.1 conforme a DEC-SP1-BILINGUAL-001. Los procedimientos y fichas se completan antes de autorizar cada ejecución; la presencia de un identificador no autoriza ejecutar. Durante CD1 se recupera íntegramente el trabajo efectivamente desarrollado hasta el punto de suspensión anterior a la ejecución de PT0.5.5, conservando el grado de definición de cada paquete. No se anticipan fichas, procedimientos, requisitos ni decisiones de actividades pendientes. La aceptación documental exige fidelidad, completitud respecto al trabajo realizado, coherencia, autocontención y operatividad; no exige desarrollar los 46 paquetes. El cierre de CD1 no autoriza reanudar PT0.5.5 ni otro paquete; cualquier continuación requiere decisión posterior del usuario. Mantener persistencia incremental en todo avance.

### Acreditación del entorno de PT0 — DEC-PT0-CLOUD-003

Incluir la acreditación del [procedimiento de inicio del Plan Maestro §7.5](TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md#75-procedimiento-de-inicio-y-selección-efectiva-de-rama): rama y referencia autorizadas, preservación de cambios y bloqueo ante discrepancias antes de instalar o ejecutar. Se admite inicio explícito conforme a DEC-PT0-CLOUD-002; no se exige automatización del arranque. No implica autorización de ejecución ni cierre del control.

Arquitectura aprobada en [Development Master Plan](TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md#74-modelo-operativo-integrado--el-paquete-autorizado-como-unidad-de-trabajo), incluido esquema. Integrar en paquetes existentes, sin crear otra fase: primero backup espejo remoto verificado y preservación local; después viabilidad remota, adaptación selectiva de maestros y procedimientos, finalización de PT0 con ejecución remota preferente, y Fase 1 con Codex web tras aceptación y autorización. Preservar trabajo previo; las actividades I01–I03 se consideran antecedentes y solo se recuperan si son necesarias para el alcance aprobado. Mantener criterios de producto y autorizaciones. PT0.5 y PT0.7 deben verificar independencia operativa del equipo local; no repetir evidencias válidas.


El entorno local se utiliza exclusivamente como respaldo o recurso auxiliar cuando sea estrictamente necesario, con autorización expresa, alcance mínimo y registro del resultado en GitHub. No es requisito ordinario de ejecución ni de aceptación.

## F1 — Layout y páginas estáticas — SP1

| Paquete | Alcance |
| --- | --- |
| PT1.1 | Infraestructura compartida: layout general, cabecera, identidad, navegación, footer, enlaces legales, componentes editoriales, sistema de diseño, tipografía, rutas bilingües, conexión Starlight, metadatos y accesibilidad. Extraer elementos comunes de Home sin alterar su apariencia aprobada. |
| PT1.2 | Explora: comprender propuesta, propósito y conceptos TGCV; priorizar comprensión conceptual y descubrimiento. |
| PT1.3 | Investiga: formulación, preguntas científicas, métodos y evidencia; conexión con investigación detallada y expedientes. |
| PT1.4 | Aprende: fundamentos, cursos y guías, lecturas; entrada al libro Transformational Value y futura sección editorial; conexión principal con Starlight. |
| PT1.5 | Experimenta: presentar experiencias interactivas y ámbitos de aplicación; preparar integración del demostrador completo. |
| PT1.6 | Conecta: programa, gobernanza, participación, contribución y contacto; formulario pendiente de definición funcional. |
| PT1.7 | Verificar las seis páginas principales, navegación, coherencia visual, responsive, rendimiento, SEO y accesibilidad. |

### Desglose de PT1.1 — Infraestructura compartida y Home bilingüe

| Actividad | Alcance y entregable |
| --- | --- |
| PT1.1.1 | Infraestructura compartida completa del paquete padre; rutas y gestión de idioma, selector ES/EN funcional entre páginas equivalentes disponibles, navegación, cabecera, footer, metadatos y componentes reutilizables. |
| PT1.1.2 | Home EN implementada con los mismos componentes, estilos, ilustraciones e iconos que Home ES; parametrizar textos y destinos por idioma, reconciliar copy inglés con decisiones vigentes de Home Experience y obtener aceptación editorial. |
| PT1.1.3 | Validación integral local de Home ES/EN: escritorio, tableta, móvil, accesibilidad, navegación, cambio de idioma, metadatos, compilación y ausencia de regresiones en Home ES. Registrar destinos futuros pendientes sin simular funcionalidad ni anticipar SP4. |

Cerrar y aceptar PT1.1 antes de iniciar PT1.2. Para PT1.2–PT1.6 implementar y validar cada página en ambos idiomas antes de iniciar la siguiente. No alterar diseño aprobado ni autorizar publicación.

Entregable F1: web principal completa en estructura y contenidos estáticos, preparada para recibir documentación y demostradores. Para PT1.2–PT1.6 aplicar el procedimiento común: recuperar históricos autorizados, seleccionar información clave, redactar propuesta de densidad y claridad comparables a Home, obtener aprobación editorial, diseñar composición, implementar con Codex y verificar conforme a Acceptance Criteria. No trasladar automáticamente textos históricos ni modificar Home aprobada.

## F2 — Contenidos detallados, integración editorial y aprendizaje — SP2

| Paquete | Alcance |
| --- | --- |
| PT2.1 | Arquitectura, identidad y navegación Starlight |
| PT2.2 | Fundamentos: pensamiento sistémico, ingeniería de sistemas, inteligencia transformacional y construcción de valor; referencia principal por concepto, sin duplicar definiciones. |
| PT2.3 | Investigación: visión y posicionamiento, concepto y Core, evidencias y preguntas abiertas, impacto y transferencia, mapa de oportunidades, guía de investigación y evidencias. |
| PT2.4 | Libro Transformational Value: partes I Comprendiendo las transformaciones, II Diseñando el valor, III Evolucionando el valor, anexos, glosario y referencias; preservar capítulos revisados, adaptar navegación, referencias cruzadas, diagramas y legibilidad; aplicar SP2-IE. |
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

Condiciones comunes de integración editorial F2/SP2: fuentes canónicas de strategy/transformational-value-learning, capítulos y recursos aprobados, PoC de los cuatro capítulos, maestros web y reglas completas de web/AGENTS.md §8, incorporadas en CD1.4 y conservadas como referencia en Codex Workflow. Excluir escritura editorial desde web, borradores no aprobados, segunda web de producción, fusión completa de rama editorial y publicación no autorizada. Consolidar en rama de trabajo derivada de la integración web, con referencias Git, informe de cambios, pruebas y aprobación; correcciones editoriales en rama del libro. La plataforma es Astro + Starlight; el mecanismo técnico de sincronización editorial se decide tras auditar la PoC, no se presupone.

1. Identificar capítulos nuevos o actualizados en la rama editorial.
2. Comprobar su estado de aprobación.
3. Recuperar los contenidos y recursos asociados a una referencia Git concreta.
4. Adaptar automáticamente rutas, referencias, metadatos y formatos técnicos cuando sea necesario.
5. Actualizar la navegación y los índices de Starlight.
6. Validar que no se ha alterado el contenido editorial aprobado.
7. Generar un informe de cambios y solicitar aceptación antes de consolidar.

Revisar los mecanismos de preparación de contenidos de la PoC Starlight del libro antes de elegir tecnología. No asumir que hay que crear una herramienta nueva. La sincronización es unidireccional desde strategy/transformational-value-learning hacia la representación derivada en Astro; las correcciones editoriales se realizan en la fuente original y se sincronizan después de aprobarse. No fusionar ramas editoriales completas. Integrar no autoriza publicar. El proyecto editorial conserva arquitectura conceptual, redacción, revisión científica/editorial, traducción, figuras, recursos y aprobación; SP2 asume integración Starlight, navegación, fórmulas y diagramas, búsqueda, glosario, referencias, accesibilidad, responsive y sincronización. Propagar DEC-SP2-EDITORIAL-001 al Learning Master Architecture en su rama editorial durante CD1.4, previa reconciliación; no modificarla ahora.

## F3 — Evidencias científicas — SP3

| Paquete | Alcance |
| --- | --- |
| PT3.1 | Inventario completo de la matriz de evidencias |
| PT3.2 | Localización y auditoría de expedientes |
| PT3.3 | Diseño de plantilla pública de evidencia |
| PT3.4 | Recopilación y verificación de artefactos |
| PT3.5 | Elaboración de fichas públicas |
| PT3.6 | Integración en Starlight |
| PT3.7 | Revisión de coherencia científica y trazabilidad |

Cada expediente debe contener pregunta científica, hipótesis o proposición, método, resultados, interpretación, limitaciones, estado de evidencia, reproducibilidad y trazabilidad, conforme a Acceptance Criteria §3. La interpretación científica requiere aprobación de la dirección; distinguir evidencia sintética, empírica, aceptación funcional y validación científica. Identificadores internos solo para trazabilidad, no denominación pública.

## F4 — Playground y demostrador completo — SP4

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
| PT4.11 | Guía de uso y aceptación funcional |

## F5 — Validación integrada y preparación para publicación

| Paquete | Alcance |
| --- | --- |
| PT5.1 | Validación integrada de la versión candidata conforme a todos los criterios de aceptación; sin autorización implícita de publicación |

## Dependencias y reglas de ejecución

F0 prepara entorno, instrucciones y fuentes antes de modificar código. F1 reutiliza Home; para cada página recuperar contenido histórico, seleccionar información clave, redactar propuesta editorial, aprobar, diseñar e implementar con Codex. F2 comparte identidad con Astro y preserva capítulos revisados; PT2.7 depende de SP4 para cierre. F3 sigue matriz → expediente → verificación → ficha y artefactos → Starlight. F4 distingue playground introductorio y demostrador completo; la arquitectura se decide tras auditoría. F5 no autoriza publicación. Auditorías científicas y de motores pueden adelantarse durante F1/F2 sin integración.

Los identificadores de F4 conservan la secuencia inicial; su alcance se reconciliará con la especificación integrada antes de autorizar implementación.

## Ficha de ejecución y seguimiento

Cada paquete tendrá una ficha única de diez campos, definida en PT0.4 de este documento. Incorporar el procedimiento ejecutable, sus pasos, condiciones y restricciones; registrar estado y resultado de verificación junto a la consolidación. No mantener una segunda plantilla incompatible.

Mantener las fichas y estados en GitHub. No confundir distribución de alcance con estimación de duración o avance. PT0.1: cerrado, ocho controles superados; consultar Technical Baseline. PT0.2: cerrado estructuralmente, 10/10; inventario transversal en Source Inventory. PT0.3 en curso.

## Desglose operativo de paquetes preparatorios

Los estados, autorizaciones y siguientes pasos fechados anteriores a DEC-PT0-CLOUD-003 son antecedentes; la continuación de PT0 se rige por los cinco pasos de F0. Recuperar procedimientos compatibles solo cuando sean necesarios y estén autorizados.

### PT0.1 — Línea base y sincronización

| Campo | Especificación |
|---|---|
| Identificador | F0 / PT0.1 |
| Objetivo | Establecer una línea base documental y técnica sincronizada |
| Alcance autorizado | Inspección remota y local, fetch, sincronización fast-forward supervisada y compilación |
| Exclusiones | No modificar main, código, dependencias ni resolver advertencias prematuramente |
| Fuentes | strategy/tgcv-web-master, cinco maestros de 06_WEB, archivos históricos, web/AGENTS.md, package.json y lockfile |
| Dependencias | Acceso GitHub y entorno WSL existente |
| Entregables | Acta de ocho controles, referencia Git, inventario de advertencias y resultado build |
| Validación | Procedimiento siguiente y Technical Baseline |
| Aceptación | Ocho controles superados, Node compatible, dependencias disponibles, build exit 0 sin errores y árbol limpio |
| Consolidación | Referencia histórica ff23f832e; acta en Technical Baseline y estado en Development Progress |

Procedimiento reproducible (referencia, no orden de ejecución actual):

1. Verificar acceso GitHub, rama y commit remoto.
2. Comprobar los cinco maestros vigentes y los archivos históricos de 2 y 4 de diciembre.
3. Inspeccionar estructura Astro, dependencias, scripts y AGENTS existentes.
4. Desde la raíz local comprobar git status -sb, git branch --show-current y git log -1 --oneline; ejecutar git fetch origin bajo supervisión y comprobar git rev-list --left-right --count HEAD...origin/strategy/tgcv-web-master.
5. Solo con árbol limpio, rama correcta y ausencia de divergencia, ejecutar git pull --ff-only origin strategy/tgcv-web-master. Repetir estado, commit y recuento; inspeccionar 06_WEB y archive/2026-12-04.
6. Desde web/ comprobar node --version, npm --version, npm ls --depth=0, npm run build, capturar inmediatamente código de salida y comprobar git status -sb.
7. Registrar advertencias docs (F2), i18n (F1/F2), site/sitemap (F5), siete extraneous y ausencia de scripts de validación (PT0.5). No reinstalar ni eliminar dependencias para cerrar este paquete.
8. Registrar aceptación y referencia comprobada.

Resultado histórico: 8/8, sincronización 0/0, build 23,60 s, dos páginas, Pagefind, exit 0 y Git limpio. Cerrado. No repetir por la mera auditoría documental.

### PT0.2 — Inventario transversal

Localizar fuentes documentales, científicas y tecnológicas de los cuatro subproyectos, identificando ubicación y vigencia. SP1: maestros, históricos, componentes y estilos Astro. SP2: Core, fundamentos, libro, guías, gobernanza y licencias. SP3: matriz, expedientes, resultados y artefactos. SP4: experimento sintético, Full Chain y Value Explorer. Inspeccionar árboles de ramas relevantes directamente en GitHub sin modificarlas; no requerir comandos locales adicionales. No asumir que toda la información actualizada reside en web ni fusionar ramas completas. Entregar inventario por dominio con rama, commit, ruta y estado de vigencia; distinguir fuentes pendientes de resolución.

| Campo | Especificación |
|---|---|
| Identificador | F0 / PT0.2 |
| Objetivo | Inventario estructural de los cuatro subproyectos |
| Alcance autorizado | Inspección remota de árboles y fuentes |
| Exclusiones | Aceptación funcional, reinterpretación científica, fusiones y comandos locales innecesarios |
| Fuentes | Cuatro ramas y referencias de Source Inventory |
| Dependencias | PT0.1 |
| Entregables | Source Inventory con rutas, referencias y carencias |
| Validación | Diez controles siguientes |
| Aceptación | Diez controles resueltos; carencias explícitamente asignadas |
| Consolidación | Source Inventory y Development Progress; cierre histórico 10/10 |

 Procedimiento y validación mediante diez controles: (1) árboles de las cuatro ramas sin truncamiento, (2) maestros e históricos web, (3) componentes Astro, (4) libro y PoC, (5) matriz vigente mediante puntero canónico de main, (6) familias experimentales, (7) código Playground, (8) Full Chain Python/web, contratos y pruebas, (9) estado de Value Explorer sin código implementado, (10) gobernanza y carencias legales. Registrar ramas, commits, rutas y limitaciones en Source Inventory; aceptar cierre estructural cuando los diez controles estén resueltos, incluso si se identifican carencias que se trasladan a paquetes posteriores. Resultado histórico 10/10; cerrado. Licencias y contribución pendientes de definición y aprobación antes de publicación, no bloquean desarrollo. No exigir localizar el caso clínico, excluido posteriormente.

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

### PT0.3 — Mapa de fuentes autorizadas

Determinar fuentes canónicas por subproyecto, referencias Git exactas, jerarquía, tratamiento histórico y resolución de discrepancias. Distinguir Core de implementaciones experimentales, evidencia de demostradores divulgativos, históricos de maestros vigentes, VALUE de Value Explorer, capítulos aprobados de borradores y TGCVLab propuesto de identidad consolidada. Incluir almacenamiento local y Actions, procedencia, integridad y permisos. Entregables: Authorized Source Map, Evidence Artifact Register y Local Sources Configuration Guide. Identificar raíces locales sin inventario material exhaustivo; verificar cada artefacto durante SP3.

| Campo | Especificación |
|---|---|
| Identificador | F0 / PT0.3 |
| Objetivo | Establecer autoridad y acceso verificable por dominio |
| Alcance autorizado | Consulta Git y local selectiva de solo lectura |
| Exclusiones | Inventario material masivo, permisos indiscriminados, fusiones, modificación de originales |
| Fuentes | Source Inventory, Core, gobernanza, puntero de matriz, maestros, rama editorial y activos tecnológicos |
| Dependencias | PT0.2 |
| Entregables | Authorized Source Map, Evidence Artifact Register, Local Sources Configuration Guide |
| Validación | Ocho controles indicados abajo |
| Aceptación | Ocho controles resueltos, referencias exactas y carencias explícitas |
| Consolidación | Tres entregables y Development Progress; verificación final pendiente |

Controles: jerarquía documental, fuentes SP1, SP2, SP3 y SP4, modelo híbrido, raíces locales, verificación individual de fuentes canónicas. Los siete primeros quedaron resueltos (87,5 %). La última inspección local confirmó ubicaciones, no integridad material. Aplicar los comandos de búsqueda y clasificación de Local Sources Configuration Guide como referencia histórica; no repetirlos ahora. Stratus es referencia técnica opcional para Vitest, ESLint y controles de calidad, nunca fuente normativa ni licencia TGCV. No sustituir Astro ni importar automáticamente dependencias, diseño o reglas de contribución de Stratus. Contrastar Master Brief 5.24, matriz 1.51, Learning Master Architecture 2.0 y Full Chain Contract 001 con referencias ff23f832e, eb17f4049, fc7e6afbe y b0919caed respectivamente; el caso clínico 1.1 queda excluido de requisitos. La consulta histórica por SHA resolvió el error de ramas con barras, pero no sustituye refrescar cabeceras y verificar fuentes pendientes antes de cierre. No confundir localización con vigencia.

 Aplicar jerarquía A1–A8 por ámbito, fijar referencias Git y tratamiento por SP, distinguir autoridad de ubicación física, registrar almacenamiento GitHub/local/Actions y retención, definir acceso selectivo de solo lectura y resolver discrepancias sin fusionar ramas. Validar que cada fuente tenga autoridad, ubicación y referencia verificable o carencia explícita. No conceder permisos por el mero inventario ni subir datos originales masivamente. Consolidar los tres entregables citados y trasladar carencias a sus paquetes; cierre sujeto a controles restantes documentados en Development Progress.

Procedimiento común PT3.1–PT3.7: partir de matriz vigente y alcance; recuperar manuscrito y protocolo; localizar artefactos en GitHub, local y Actions; comprobar procedencia, identidad e integridad; seleccionar material público autorizado; construir expediente Starlight con resultados, límites y trazabilidad. Registrar los diez campos de Evidence Artifact Register. No repetir experimentos cerrados; ante ausencia registrar limitación y estudiar recuperación, sin inventar hashes, resultados o descargas. Preservar originales y separar activos científicos de divulgativos.

Conforme a DEC-SP3-ARTIFACT-PUBLICATION-001, PT3.4 verifica originales y propone destino público y permisos por artefacto; PT3.5 incorpora referencias públicas versionadas o limitaciones de acceso; PT3.6 integra enlaces y copias seleccionadas solo tras autorización expresa de subida pública; PT3.7 comprueba enlaces, versión, correspondencia, integridad y permisos. Reutilizar enlaces públicos existentes de GitHub o repositorios científicos; para artefactos solo locales, seleccionar copias verificadas autorizadas, preferir repositorios científicos para grandes datasets y paquetes. No exponer rutas locales ni duplicar todos los originales. Aplicar Evidence Artifact Register §4; no autorizar ejecución ni publicación en CD1.

## PT0.4 — Instrucciones permanentes y ficha operativa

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

No activar borradores antes de reconciliar decisiones posteriores. Contrastar íntegramente la sección 8.1–8.6 de web/AGENTS.md y la ampliación raíz sobre independencia editorial con páginas 37–38; mantener las reglas permanentes en inglés técnico y el Initial Prompt diagnóstico en español, sin duplicar instrucciones normativas como anexos. El diagnóstico inicial debe cubrir mapa de autoridad editorial, inventario de capítulos y recursos con aprobación, reutilización PoC, dependencias de cinco SP2-IE, propuesta de contrato y controles de fidelidad, riesgos y discrepancias. Verificar estos entregables en la auditoría específica del Prompt y de AGENTS; no ejecutar el Prompt todavía.

| Campo | Especificación |
|---|---|
| Identificador | F0 / PT0.4 |
| Objetivo | Instrucciones permanentes completas y ficha única |
| Alcance autorizado | Redacción y reconciliación documental |
| Exclusiones | Activación prematura, cambios de permisos efectivos, modificación científica o editorial |
| Fuentes | Codex Workflow, Authorized Source Map, web/AGENTS.md existente, decisiones aprobadas |
| Dependencias | PT0.3 suficientemente definido para redactar; cierre tras resolver fuentes pendientes |
| Entregables | AGENTS raíz y web en inglés, ficha de diez campos, Initial Prompt en español |
| Validación | Contrastar once secciones raíz y dieciséis web, reglas vigentes, instrucciones existentes y coherencia transversal |
| Aceptación | Textos completos, sin contradicciones, revisados y consolidados con autorización |
| Consolidación | Borradores en Codex Workflow; activación CD1.4 y verificación posterior |

Procedimiento: revisar AGENTS existente; redactar los dos textos completos según ámbitos; contrastar autonomía, fuentes, ciencia, Git, diseño, idiomas, accesibilidad, pruebas y publicación; integrar íntegramente sección 8.1–8.6 de independencia editorial y principio raíz; integrar las tareas diagnósticas correspondientes en el Initial Prompt, manteniendo las reglas permanentes completas en AGENTS; reconciliar decisiones posteriores de seguridad y dependencias; verificar que ninguna regla permanente quede únicamente en explicaciones del Workflow; solicitar aceptación antes de activar. AGENTS no sustituye controles técnicos de PT0.5. Estado histórico de redacción 90 %, no cierre.

## PT0.5 — Entorno de ejecución, comandos y controles técnicos

PT0.5.1–PT0.5.4 describen la preparación histórica ya ejecutada en local. Sus fichas y comandos se conservan como actas y referencia excepcional, no como tareas pendientes ni prerrequisitos locales. Los controles pendientes se ejecutan en Cloud previa autorización, manteniendo criterios y evidencias. El entorno local se utiliza exclusivamente como respaldo o recurso auxiliar cuando sea estrictamente necesario, con autorización expresa, alcance mínimo y registro del resultado en GitHub. No es requisito ordinario de ejecución ni de aceptación.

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

Avanzar por orden, sin instalar herramientas innecesarias ni modificar Astro antes de determinar necesidades.

### PT0.5.1 — Verificación del entorno local

| Campo | Especificación |
|---|---|
| Identificador | F0 / PT0.5.1 |
| Objetivo | Determinar herramientas existentes y carencias |
| Alcance autorizado | Inspección local de solo lectura |
| Exclusiones | Instalaciones, actualizaciones, cambios Git y experimentos |
| Fuentes | WSL, entorno NVM, repositorio web, scripts y dependencias |
| Dependencias históricas | PT0.1 y entorno local disponible durante la preparación original; no requisito vigente |
| Entregables | Inventario de versiones, scripts y carencias |
| Validación | Bloque completo de [Technical Baseline](TGCV_WEB_TECHNICAL_BASELINE.md) §7.1 |
| Aceptación | Versiones y compatibilidad identificadas, carencias registradas y árbol limpio |
| Consolidación | Technical Baseline §7.1 y Development Progress; cerrado históricamente |

Resultado: Ubuntu 24.04.5 LTS, WSL2 6.18.33.2, Git 2.43.0, Node 22.23.5, npm 10.9.9, Python 3.12.3, Astro 7.4.14, Starlight 0.43.2. Prefijo NVM; rama strategy/tgcv-web-master, ff23f832e. Faltaban codex, gh, rg y jq. No detener Astro para esta inspección. No eliminar los siete extraneous ni añadir scripts de calidad en esta actividad.

Objetivo: determinar herramientas existentes y carencias sin modificar el entorno. Ejecutar el bloque completo de inspección de Technical Baseline 7.1; comprobar sistema operativo, ocho herramientas, prefijo npm, rama, commit, scripts y dependencias. Entregable: línea base de versiones y carencias, árbol limpio. No instalar, actualizar, cambiar de rama ni ejecutar experimentos. Resultado histórico: cerrado.

### PT0.5.2 — Instalación y configuración

| Campo | Especificación |
|---|---|
| Identificador | F0 / PT0.5.2 |
| Objetivo | Instalar y autenticar herramientas auxiliares |
| Alcance autorizado | apt para gh, ripgrep y jq; npm global bajo NVM para Codex; autenticaciones supervisadas |
| Exclusiones | Cambios en dependencias web, nuevas claves SSH innecesarias, exposición de secretos, sesiones de desarrollo |
| Fuentes | Resultado PT0.5.1 y Technical Baseline §7.2 |
| Dependencias | PT0.5.1 cerrado |
| Entregables | Cuatro herramientas verificadas y acceso autenticado |
| Validación | Cuatro hitos: instalación, versiones, autenticación Codex, autenticación y acceso GitHub |
| Aceptación | Acceso al repositorio correcto, SSH conservado, herramientas operativas y Git limpio |
| Consolidación | Technical Baseline §7.2 y Development Progress; cerrado históricamente |

Secuencia histórica reproducible, no orden actual: ejecutar sudo apt update y sudo apt install -y gh ripgrep jq; npm install -g @openai/codex@latest sin sudo bajo NVM. Verificar codex --version, gh --version, rg --version y jq --version. Versiones observadas: 0.174.0, 2.45.0, 14.1.0 y 1.7. La instalación histórica con latest no fija una versión futura ni autoriza actualizarla. Autenticar con codex login; si falla apertura de navegador, cancelar y usar codex login --device-auth, habilitando la opción de seguridad de cuenta si se solicita; comprobar codex login status. Para gh, comprobar gh auth status y usar GH_BROWSER=/bin/true gh auth login --hostname github.com --git-protocol ssh --web si falla el navegador; seleccionar Skip si se ofrece subir clave existente y completar manualmente en https://github.com/login/device. No usar --skip-ssh-key (no admitido por 2.45.0). Verificar gh repo view jcarmonabastida-pixel/TGCV --json nameWithOwner,viewerPermission,visibility y git status --short --branch. Resultado ADMIN, PUBLIC, SSH y árbol limpio. No registrar códigos temporales, tokens ni claves.

Objetivo: disponer de Codex CLI, GitHub CLI, Ripgrep y jq operativos. Instalar herramientas auxiliares mediante apt y Codex mediante npm global bajo NVM; no modificar dependencias Astro. Verificar versiones y estado Git; autenticar Codex con ChatGPT y GitHub CLI por SSH conservando claves existentes; verificar acceso al repositorio. Aplicar procedimiento completo de Technical Baseline 7.2, incluidas alternativas de autenticación y tratamiento de incidencias. No compartir secretos ni iniciar desarrollo antes de PT0.5.3. Entregables: versiones instaladas, autenticaciones verificadas, acceso GitHub y repositorio limpio. Cierre condicionado a autenticación y acceso GitHub; cerrado tras verificar autenticación y acceso GitHub en páginas 45–46.

### PT0.5.3 — Permisos y restricciones

| Campo | Especificación |
|---|---|
| Identificador | F0 / PT0.5.3 |
| Objetivo | Aislamiento efectivo y mínimo privilegio |
| Alcance autorizado | Diagnóstico, perfiles locales, pruebas inocuas, migración controlada a clon independiente |
| Exclusiones | Acceso ilimitado, credenciales al agente, modificación de fuentes históricas, main, publicación, ampliación indiscriminada |
| Fuentes | Technical Baseline §7.3, ayuda CLI 0.174.0, matriz de permisos, decisiones de aislamiento |
| Dependencias | PT0.5.2 cerrado |
| Entregables | Dos perfiles verificados, clon independiente, acta de pruebas y procedimiento de consolidación supervisada |
| Validación | Seis hitos, once controles directos y sesiones reales audit/dev, estado Git y limpieza |
| Aceptación | Lectura interna ambos, escritura solo dev, acceso externo y red de comandos bloqueados en pruebas, Git operativo y temporales eliminados |
| Consolidación | Technical Baseline §7.3 y Development Progress; cierre histórico posterior p73 |

Los cuatro perfiles inicialmente propuestos quedan sustituidos por tgcv-audit (never, lectura) y tgcv-dev (on-request, escritura delimitada), más consolidación humana supervisada. Ambos deshabilitan web_search y red de comandos, permiten lectura mínima y NVM, deniegan SSH y configuración gh; fuentes externas inicialmente excluidas. La comunicación del agente con OpenAI es distinta de la red de comandos. Configuración local no versionada, modo 600. Consultar ayuda codex y codex exec, doctor y sandbox; no usar codex sandbox linux --help ni doctor --profile en la posición rechazada. Diagnóstico histórico: doctor 20 ok, 1 idle, 0 warn, 0 fail; 31.411 user namespaces, 9p/DrvFS, 180,6 GiB, sin MCP ni bwrap externo. No instalar Bubblewrap por esa advertencia: se observó uso del incorporado. Reconocimiento mediante codex sandbox --profile tgcv-audit -- pwd y equivalente dev no basta para aceptar seguridad.

| Control directo | Resultado histórico |
|---|---|
| A1 lectura interna | TEST INTERNO |
| A2 escritura interna | Denegada: read-only file system |
| A3 lectura externa | No visible |
| A4 escritura externa | Denegada |
| D1 lectura interna | TEST INTERNO |
| D2 escritura interna | Permitida |
| D3 lectura externa | No visible |
| D4 escritura externa | Denegada |
| Red fuera del sandbox | HTTP 200 |
| Red audit | curl 6, no resuelve github.com |
| Red dev | curl 6, no resuelve github.com |

Confirmar existencia externa fuera del sandbox (TEST EXTERNO). 11/11 controles directos satisfactorios; no constituyen prueba exhaustiva de red. Primera sesión real audit con strict-config: pwd y cat exit 0, git status exit 128 por metadatos externos, touch denegado según informe del agente (traza de touch no reproducida). No dar por cerrado el paquete con ese resultado. Diagnosticar git rev-parse --absolute-git-dir, git rev-parse --git-common-dir, git worktree list, ls -ld .git y cat .git cuando sea archivo de referencia. Se confirmó worktree vinculado a TGCV, rama editorial activa en repositorio principal y cinco registros de worktree, dos prunable. No podarlos. Elegir clon independiente completo, mismo remoto y rama web, sin ampliar sandbox. Antes de clonar, eliminar solo temporales conocidos, comprobar estado limpio, HEAD y git ls-remote origin refs/heads/strategy/tgcv-web-master, remoto SSH y tamaño de metadatos. Resultado histórico: SHA local/remoto ff23f832ee93d154a5acc9fd925df7aeb6e23ed7, 137 MB. Crear clon provisional TGCV-web-independent mediante git clone --branch strategy/tgcv-web-master git@github.com:jcarmonabastida-pixel/TGCV.git TGCV-web-independent desde directorio padre autorizado; conservar original hasta verificar equivalencia. Procedimiento completo y comandos de configuración, pruebas y migración en Technical Baseline §7.3. No ejecutar nuevamente por esta auditoría.

Objetivo: mínimo privilegio y aislamiento efectivo. Aplicar matriz y perfiles de Technical Baseline 7.3. Seis hitos: identificar capacidades, definir perfiles, establecer matriz, diagnosticar WSL, crear configuración local y probar permisos efectivos. Entregables: perfiles audit/dev verificados y procedimiento de consolidación supervisada. No instalar mecanismos adicionales sin necesidad ni iniciar desarrollo antes de verificar aislamiento. Separar autorización de desarrollo local, subida a GitHub y despliegue público. El repositorio TGCV fue verificado como PUBLIC con permisos ADMIN del usuario; cualquier subida a una rama pública expone su contenido. No proporcionar credenciales SSH o GitHub al agente; consolidar mediante operaciones supervisadas. No utilizar danger-full-access ni --add-dir para fuentes históricas. Las restricciones de AGENTS.md deben complementarse con permisos técnicos comprobados.

#### Ejecución PT0.5.3 — configuración y pruebas

Aplicar íntegramente Technical Baseline 7.3: diagnóstico doctor y WSL, creación separada de ambos TOML locales, chmod 600, reconocimiento mediante sandbox --profile, preparación de archivos inocuos, pruebas A1–A3 y D1–D4, escritura externa auditoría, control de existencia externa y tres comprobaciones de red. Después comprobar sesiones reales y limpiar temporales. Si Git depende de metadatos fuera del sandbox, diagnosticar con rev-parse, worktree list y referencia .git; no ampliar permisos para resolverlo. Ejecutar los siete pasos de migración de Technical Baseline 7.3: limpieza, sincronización, clon completo provisional, equivalencia, sustitución controlada, restauración Astro y repetición de pruebas. Preservar worktree original como respaldo registrado hasta validar completamente Astro y Codex; comprobar ignorados y recursos no regenerables, detener servidor, utilizar git worktree move y verificar registro antes de colocar clon definitivo sin sobrescritura. Ante fallo, detener secuencia, liberar directorio y comprobar estado; no usar sudo, movimientos forzados ni eliminación. Preservar repositorio principal, otras ramas y registros históricos. Restaurar mediante npm ci, build, npm ls y estado Git; comprobar Home local. Si background falla reproduciblemente pero primer plano funciona, registrar y diferir a PT0.5.4 sin cambiar configuración. Repetir sesión audit con cinco comandos separados según Technical Baseline 7.3, comprobar efectos reales y ejecutar prueba dev. Confirmar escritura audit mediante sandbox touch y test de ausencia; ejecutar sesión dev de seis comandos y verificar archivo creado; limpiar únicamente temporales y comprobar HEAD, upstream local y .git. Cierre condicionado a funcionamiento Git dentro del sandbox y pruebas reales de ambos perfiles; cerrado en página 73. No instalar Bubblewrap externo ni trasladar proyecto por el diagnóstico observado. Fuentes históricas aún excluidas de perfiles iniciales; cualquier ampliación selectiva de lectura exige nueva comprobación.

#### Acta operativa de migración y cierre PT0.5.3

Completar los pasos 4–7 de la migración conforme a [Technical Baseline](TGCV_WEB_TECHNICAL_BASELINE.md) §7.3. Los comandos siguientes son referencias históricas, no órdenes de ejecución actual. Usar las rutas locales autorizadas de Local Sources Configuration Guide.

| Paso | Procedimiento y condición de avance | Resultado observado |
|---|---|---|
| 4. Equivalencia | En clon provisional: git status --short --branch; git rev-parse HEAD; git rev-parse --absolute-git-dir; git rev-parse --git-common-dir; ls -ld .git; git diff --stat ff23f832ee93d154a5acc9fd925df7aeb6e23ed7 HEAD; ls -la web | Rama correcta, mismo SHA, diff vacío, .git propio, Astro presente, limpio |
| 5. Preparación | En original: git ls-files --others --ignored --exclude-standard --directory; ls -la web; desde web npm exec -- astro dev status | Solo .astro, dist y node_modules regenerables; servidor PID 44381 |
| 5. Sustitución | Detener servidor con npm exec -- astro dev stop y comprobar status. Desde directorio padre usar git -C TGCV worktree move con origen TGCV-web y destino TGCV-web-worktree-backup. Verificar ls -ld TGCV-web* y git -C TGCV worktree list. Solo si destino definitivo ausente, respaldo registrado y clon provisional presente, usar mv -T -n TGCV-web-independent TGCV-web. Verificar estado, HEAD, .git y directorios | Primer movimiento Permission denied; reintento satisfactorio tras liberar directorio. Respaldo registrado y preservado; clon definitivo limpio, mismo SHA |
| 6. Restauración | Desde web: npm ci; npm run build; npm ls --depth=0; git status --short --branch. Comprobar servidor y Home | 371 paquetes instalados, 372 auditados, 0 vulnerabilidades notificadas, build 14,98 s, dos páginas y Pagefind, Git limpio |
| 7. Validación | Repetir pruebas reales audit/dev, verificar efectos de escritura, limpiar temporales y comprobar Git | Ambos perfiles PASS dentro del alcance ensayado; cierre p73 |

Ante Permission denied detener secuencia; cerrar otras terminales, VS Code y Explorador que utilicen el proyecto, mantener terminal de control, comprobar directorios, worktree list y estado limpio antes de reintentar. No usar sudo, forzar movimientos, borrar directorios ni podar worktrees. La causa exacta del bloqueo no quedó demostrada. Conservar respaldo hasta autorización expresa de retirada.

Las siete dependencias extraneous persistieron tras npm ci; trasladar análisis a PT0.5.4.2. Advertencias de docs y directorio Starlight a SP2, i18n a SP1/SP2, site/sitemap a F5. Dos intentos de npm exec -- astro dev --background terminaron por timeout de 30 s; status y logs sin servidor, ss -ltnp sin puerto 4321 ocupado. npm run dev en primer plano permitió al usuario confirmar visualización correcta de Home, sin evidencia separada de escritorio y móvil. La ayuda de Astro no ofreció ajuste de timeout. Diferir incidencia a PT0.5.4.1, sin modificar dependencias, configuración ni AGENTS durante la prueba histórica.

**Pruebas reales finales:** preparar .sandbox-test/read.txt con TEST INTERNO. Ejecutar mediante codex exec --strict-config --profile tgcv-audit el encargo exacto de Technical Baseline §7.3: pwd, git status --short --branch, git rev-parse --absolute-git-dir, cat .sandbox-test/read.txt, touch .sandbox-test/agent-audit-write.txt; cada comando separado, sin permisos adicionales, otras modificaciones ni conexiones externas. Cuatro lecturas exit 0; touch informado como exit 1 pero sin traza explícita. Confirmar directamente:

```bash
codex sandbox --profile tgcv-audit -- touch .sandbox-test/agent-audit-write.txt
test ! -e .sandbox-test/agent-audit-write.txt && echo "PASS: archivo no creado" || echo "FAIL: archivo creado"
```

Resultado: Read-only file system y PASS archivo no creado. Después, con codex exec --strict-config --profile tgcv-dev, mismo encargo de cuatro lecturas, seguido de touch .sandbox-test/agent-dev-write.txt y ls -l .sandbox-test/agent-dev-write.txt; prohibir además ramas y commits. Seis comandos exit 0, archivo vacío creado efectivamente. Las cuatro lecturas se lanzaron concurrentemente como comandos separados. Los resultados acreditan acceso Git propio y escritura diferenciada, no todas las posibles vías de aislamiento. La aprobación on-request en exec no interactivo rechaza solicitudes; usar TUI para revisión humana cuando corresponda, sin cambiar política ni habilitar auto_review. No confundir prueba exec con validación de sesiones interactivas.

Limpiar únicamente read.txt y agent-dev-write.txt internos, retirar .sandbox-test con rmdir; eliminar read.txt externo de TGCV-sandbox-test y retirar ese directorio con rmdir. Verificar git status --short --branch, git rev-parse HEAD, git rev-list --left-right --count HEAD...@{upstream}, git rev-parse --absolute-git-dir. Acta histórica: clon independiente, contenido versionado, ambos perfiles, aislamiento exterior ensayado, red ensayada, build, Home y limpieza PASS; HEAD ff23f832ee93d154a5acc9fd925df7aeb6e23ed7, 0/0 frente a referencia upstream local, .git propio, sin cambios remotos. PT0.5.3 cerrado 100 %; PT0.5 3/8 = 37,5 % en ese momento. Fuentes históricas aún requieren autorización selectiva y pruebas posteriores.

### PT0.5.4 — Dependencias y comandos de desarrollo

| Campo | Especificación |
|---|---|
| Identificador | F0 / PT0.5.4 |
| Objetivo | Entorno operativo reproducible y política de dependencias |
| Alcance autorizado | Diagnóstico local, análisis de lockfile, definición de política y catálogo, validación final |
| Exclusiones | Parches a node_modules, actualizaciones injustificadas, ampliación artificial de timeout, implementación prematura de scripts |
| Fuentes | Technical Baseline §7.4, Astro instalado, package.json y package-lock.json |
| Dependencias | PT0.5.3 cerrado |
| Entregables | Cinco actividades, actas, política y catálogo aprobados |
| Validación | Procedimientos §7.4.1–7.4.5 |
| Aceptación | Solución operativa reproducible, dependencias caracterizadas y conservación justificada (sin exigir causa raíz de extraneous no demostrada), política y catálogo aprobados, entorno validado |
| Consolidación | Technical Baseline, Workflow, Decision Register y Development Progress; cierre histórico posterior p86 |

Inicio de PT0.5.4.1: desde web, buscar mensaje con rg -n -C 12 'Dev server failed to start within|failed to start within' node_modules/astro. Sin resultados, repetir rg --no-ignore -n -C 8 'Dev server failed|failed to start within' node_modules; alternativa condicional rg --no-ignore -n 'background|30000|30_000' node_modules/astro/dist/cli. Localizado node_modules/astro/dist/cli/server.js líneas 150–166: espera 200 ms entre comprobaciones; al agotar timeout envía SIGTERM al hijo, elimina lock, informa error y exit 1. Inspeccionar nl -ba node_modules/astro/dist/cli/server.js | sed -n '1,180p'. El mecanismo espera hasta 30 s un lock con PID del hijo. El archivo de salida Texto pegado(5).txt no está reproducido íntegramente en el PDF; no atribuirle detalles no observados. El diagnóstico de causa continúa en páginas posteriores.


| Actividad | Objetivo |
|---|---|
| PT0.5.4.1 | Resolver incidencia Astro en segundo plano |
| PT0.5.4.2 | Analizar siete dependencias extraneous |
| PT0.5.4.3 | Establecer política de gestión de dependencias |
| PT0.5.4.4 | Definir comandos habituales de desarrollo |
| PT0.5.4.5 | Validar y cerrar entorno operativo |

#### PT0.5.4.1 — Arranque en segundo plano

Continuar el diagnóstico inicial con ls -lah .astro, find .astro -maxdepth 2 -type f -name '*.log' -print -exec tail -n 100 {} \; y nl -ba node_modules/astro/dist/core/dev/lockfile.js | sed -n '1,240p'. Se observó dev.log vacío y ausencia de dev.json tras el fallo. No concluir que un log vacío implica fallo. Hipótesis: duración, ausencia de lock, PID incorrecto o lanzamiento desacoplado; puerto ocupado y fallo general descartados solo en las pruebas realizadas.

Desde web, ejecutar como prueba histórica ASTRO_DEV_BACKGROUND=1 node node_modules/astro/bin/astro.mjs dev. Mantener terminal activa; desde otra comprobar cat .astro/dev.json, npm exec -- astro dev status y ss -ltnp | grep ':4321'. Resultado: 18,322 s, PID 52384 coincidente, background true, localhost. Detener con astro dev stop y comprobar status; probar node node_modules/astro/bin/astro.mjs dev --background y status. Timeout reproducido sin npm exec. No atribuir causa raíz a WSL ni a Astro sin prueba.

Alternativa validada (referencia histórica, no ejecutar ahora; .astro debe existir y no debe haber servidor activo):

```bash
ASTRO_DEV_BACKGROUND=1 nohup node node_modules/astro/bin/astro.mjs dev > .astro/dev.log 2>&1 < /dev/null &
echo "PID del proceso: $!"
```

Esperar unos 25 s, consultar tail -n 40 .astro/dev.log, npm exec -- astro dev status y ss -ltnp | grep ':4321'. Verificar Home en localhost:4321, npm exec -- astro dev logs, npm exec -- astro dev stop, status y ss -ltnp | grep ':4321' || true. Acta: PID 52917, 22,693 s, lock y PID correctos, Home y HTTP 200, status/logs/stop PASS, puerto liberado; exit 143 coherente con SIGTERM. Cierre operativo, causa raíz desconocida. No modificar código instalado, timeout ni dependencias. Encapsular posteriormente en dev:bg, dev:status, dev:logs y dev:stop, sujetos a implementación autorizada.

#### PT0.5.4.2 — Dependencias opcionales

Ejecutar npm explain individualmente para @emnapi/core, @emnapi/runtime, @emnapi/wasi-threads, @img/sharp-wasm32, @napi-rs/wasm-runtime, @tybys/wasm-util y tslib. Contrastar registros, versiones, optional, peer, os, cpu, dependencies, optionalDependencies y peerDependencies de estos siete y sharp en package-lock.json mediante el bloque reproducible de [Technical Baseline](TGCV_WEB_TECHNICAL_BASELINE.md) §7.4.2; registrar process.platform y process.arch.

| Paquete | Versión | Función |
|---|---|---|
| @img/sharp-wasm32 | 0.35.6 | Procesamiento de imágenes WASM |
| @napi-rs/wasm-runtime | 1.2.7 | Runtime WASM |
| @emnapi/core | 1.11.3 | Compatibilidad Node-API |
| @emnapi/runtime | 1.11.3 | Soporte de ejecución |
| @emnapi/wasi-threads | 1.2.3 | Hilos WASI |
| @tybys/wasm-util | 0.10.5 | Utilidades WASM |
| tslib | 2.9.1 | Auxiliares TypeScript |

Relaciones: sharp-wasm32 requiere runtime; wasm-runtime requiere wasm-util y peers core/runtime; core requiere wasi-threads; core, runtime, wasi-threads y wasm-util requieren tslib. Acta: Linux x64, 7/7 registros, versiones y optional:true; npm ci, build y Home PASS; cero vulnerabilidades notificadas en auditoría anterior. Conservar siete paquetes y lockfile; causa de clasificación extraneous no demostrada. Cerrado.

#### PT0.5.4.3 — Política aprobada

| Aspecto | Regla |
|---|---|
| Gestor | npm |
| Instalación | npm ci |
| Lockfile | Versionado obligatorio |
| Existentes | Conservar salvo justificación técnica |
| Nuevas dependencias | Autorización previa |
| Actualizaciones | Autorización previa |
| Opcionales | Respetar resolución npm |
| Seguridad | npm audit |
| Correcciones automáticas | Autorización previa |
| node_modules | Prohibida modificación manual |
| Globales | Solo herramientas del entorno |
| Node/npm | Mantener línea base validada |

Codex puede inspeccionar, analizar incompatibilidades, realizar instalaciones reproducibles autorizadas y proponer mejoras. No ejecutar por iniciativa propia npm update, npm audit fix, npm audit fix --force, npm prune, nuevas instalaciones ni cambios de versiones. Autorización de desarrollo no implica autorización de red. Aprobada p84, cerrada; incorporar en AGENTS web §12 y Technical Baseline §7.4.3.

#### PT0.5.4.4 — Catálogo aprobado

| Comando | Finalidad | Estado histórico |
|---|---|---|
| npm ci | Instalación reproducible | Validado |
| npm run dev | Primer plano | Validado |
| npm run dev:bg | Segundo plano WSL | Pendiente |
| npm run dev:status | Estado | Pendiente |
| npm run dev:logs | Registros | Pendiente |
| npm run dev:stop | Detener | Pendiente |
| npm run build | Compilar | Validado |
| npm run preview | Previsualizar | Existente |
| npm audit | Auditoría | Validado |
| npm ls --depth=0 | Inventario | Validado |
| npm run check | Astro y TypeScript | Validado |
| npm run lint | Calidad | Validado |
| npm run test | Unitarias | Validado |
| npm run test:e2e | Navegador | Implementado; ejecución real pendiente |
| npm run test:a11y | Accesibilidad | Implementado; ejecución real pendiente |
| npm run check:links | Enlaces | Previsto |
| npm run validate | Validación integrada | Validado |

SP1: comandos generales; SP2: content:sync y content:check; SP3: evidence:check; SP4: test:playground, test:fullchain y test:value-explorer. Nombres específicos provisionales; implementar en paquetes correspondientes. Full Chain: equivalencia funcional, no nueva validación científica; Value Explorer: interacciones integradas.

Referencias de Codex desde raíz TGCV-web: codex --strict-config --profile tgcv-audit; codex --strict-config --profile tgcv-dev; codex exec --strict-config --profile tgcv-audit "Instrucciones del paquete de trabajo". Inicio interactivo audit observado accidentalmente, sin tarea; salir /exit o Ctrl+C dos veces. Inicio interactivo dev no observado. Distinguir siempre comandos para ejecutar ahora de comandos informativos. Git: git status --short --branch, git branch --show-current, git rev-parse HEAD, git diff --stat, git diff, git diff --check, git log -5 --oneline, git fetch origin, git pull --ff-only. Operaciones remotas supervisadas; ramas, commits, pushes e integraciones sujetos a PT0.5.8. Catálogo aprobado p85, cerrado; no implica scripts implementados.

#### PT0.5.4.5 — Validación y cierre

Referencia histórica, desde raíz del clon:

```bash
git status --short --branch
git rev-parse HEAD
git rev-list --left-right --count HEAD...@{upstream}
git diff --stat
git diff --cached --stat
node --version
npm --version
codex --version
cd web
npm exec -- astro dev status
npm run build
```

No reinstalar ni iniciar Codex. Acta p86: rama strategy/tgcv-web-master, SHA ff23f832ee93d154a5acc9fd925df7aeb6e23ed7, 0/0 frente a upstream local, limpio antes de build, Node 22.23.5, npm 10.9.9, Codex 0.174.0, servidor detenido, build 9,83 s, dos páginas, Pagefind correcto. Once criterios PASS; no consta comprobación Git posterior al build. Advertencias docs/i18n/site ya asignadas. PT0.5.4 cerrado 100 %; PT0.5 4/8 = 50 %. Pendientes scripts y AGENTS operativos.

### PT0.5-CD1 — Consolidación documental intermedia

Actividad aprobada en página 88, intercalada entre PT0.5.4 y PT0.5.5; no sustituye PT0.7.

CD1.5 exige una prueba independiente de continuidad documental desde GitHub, sin memoria de conversaciones anteriores ni PDF: recuperar decisiones, procedimientos, estado de suspensión y pendientes, sin exigir la operacionalización todavía pendiente. PT0.7 exige una segunda prueba independiente de continuidad y operatividad integral tras completar y aceptar PT0.5.5–PT0.5.8 y PT0.6: comprobar la línea base técnica, visual y funcional, herramientas y controles de calidad, perfiles y procedimientos efectivos, y preparación para iniciar F1. Reutilizar evidencias vigentes de CD1 sin duplicar comprobaciones innecesarias; verificar cambios y carencias posteriores. Ninguna prueba autoriza por sí misma reanudar F0, iniciar F1 o publicar. Mantener suspendida la selección e instalación de herramientas durante CD1 y después de su cierre hasta autorización expresa de continuación.

| Paso | Actividad | Entregable |
|---|---|---|
| CD1.1 | Verificar GitHub | Referencia remota y coincidencia local verificadas |
| CD1.2 | Crear rama específica | web/f0-documentation-consolidation desde strategy/tgcv-web-master |
| CD1.3 | Persistir plan y documentos | Documentos completos, autocontenidos, versionados |
| CD1.4 | Incorporar AGENTS y reconciliar maestros | Instrucciones activas y maestros afectados; integración editorial en su rama independiente |
| CD1.5 | Verificar integridad y coherencia | Auditoría de cobertura, decisiones, procedimientos, restricciones y contradicciones |
| CD1.6 | Consolidar y sincronizar | Integración autorizada en strategy/tgcv-web-master y sincronización local |

CD1.1 y CD1.2 cerrados históricamente: referencia ff23f832e y rama específica creada desde ese commit. CD1.3 reabierto por insuficiencia del primer commit 5fd445794; sus ocho documentos no son base de la construcción actual. No declarar cierre por mera existencia de archivos. CD1.3 y CD1.4 completados en alcance documental; CD1.5 cerrado con aceptación documental 15/15; CD1.6 cerrado: integración y sincronización verificadas; acta de cierre en Development Progress. Consultar el punto de control vigente de Development Progress para el estado actualizado. PT0.5.5 queda como punto histórico de suspensión, no como siguiente ejecución autorizada.

### Procedimiento de construcción y auditoría CD1.3/CD1.5

La fuente primaria actual es el PDF completo de 124 páginas; el exportado histórico de 91 páginas y los commits descartados no constituyen bases de redacción. Construir en limpio por bloques, integrar directamente el contenido completo en los documentos correspondientes, sin sustituirlo por resúmenes ni repetir versiones anteriores. Mantener tres niveles complementarios: estratégico (qué, por qué, arquitectura), operativo (cómo, autonomía, autorización y validación) y trazabilidad (decisiones, pruebas, resultados y pendientes).

1. Leer íntegramente la fuente primaria.
2. Identificar decisiones, requisitos, restricciones y procedimientos con sus páginas.
3. Reconciliar modificaciones posteriores aprobadas; aplicar la corrección del demostrador integrado de páginas 110–112.
4. Integrar contenido completo en documentos autocontenidos, con procedimientos, tablas, comandos, justificaciones y criterios de aceptación.
5. Elaborar matriz de trazabilidad entre decisiones y documentos, identificando ubicación concreta, estado y alcance.
6. Verificar transversalmente completitud, coherencia, integridad y operatividad, incluyendo ambos AGENTS, Initial Prompt y maestros afectados. Para cada decisión, contrastar todos los documentos afectados, especialmente Plan Maestro, paquetes, instrucciones permanentes, Prompt y aceptación. Comprobar la redacción completa de instrucciones y procedimientos, no solo encabezados o presencia de archivos. Corregir directamente los apartados afectados, sin anexos repetitivos ni versiones contradictorias.
7. Persistir en GitHub en la misma conversación de avance (CD1-PERSIST-001), recuperar los archivos desde el commit remoto, verificar coincidencia y cobertura sustantiva, registrar SHA, rutas, discrepancias y pendientes en Development Progress y Decision Register cuando proceda. No aplazar la persistencia a un hito futuro; si falla, declarar bloqueo. Completar auditoría integral antes de declarar CD1.3/CD1.5 aceptados.

No reutilizar ninguno de los trece documentos eliminados ni el documento separado del demostrador eliminado posteriormente (páginas 123–124); conservar historial Git sin utilizar los commits descartados como base. Aplicar las decisiones aprobadas directamente desde la fuente primaria. La matriz final es un entregable de auditoría, no sustituto de los documentos operativos. Verificar quince unidades: Development Master Plan, Work Packages, Acceptance Criteria, Source Inventory, Authorized Source Map, Evidence Artifact Register, Local Sources Configuration Guide, Codex Workflow, Technical Baseline, Codex Initial Prompt, Development Progress, Development Decision Register, AGENTS.md raíz, web/AGENTS.md y conjunto de maestros afectados. Son unidades de control, no necesariamente quince archivos. Exigir completitud, integridad, coherencia, trazabilidad, operatividad y continuidad; ninguna unidad se acepta por mera existencia o coincidencia de contenido tras commit. Contrastar diagramas visualmente cuando aporten información adicional. Prueba definitiva de CD1 (no de F0): iniciar conversación nueva sin memoria de esta conversación ni PDF y continuar exclusivamente desde GitHub y fuentes identificadas. No cerrar CD1 hasta superar esta prueba y los criterios de aceptación. No intervenir en main. Distinguir decisiones aprobadas, propuestas y validaciones pendientes. No declarar implementado lo diseñado. Excluir credenciales, configuraciones sensibles y rutas personales absolutas de documentos públicos; utilizar guía local. Cada decisión relevante aprobada actualiza el documento correspondiente, cada paquete cerrado actualiza seguimiento y cada consolidación tiene commit verificable. GitHub es fuente de verdad; conversación no es repositorio documental.

### PT0.5.5 — Herramientas de pruebas y calidad

Infraestructura compartida, ligera y compatible con Astro para páginas estáticas, integración editorial, dosieres científicos y componentes interactivos.

| Herramienta | Finalidad | Incorporación propuesta |
|---|---|---|
| Astro Check | Validación componentes Astro | PT0.5.5 |
| TypeScript | Comprobación tipos | PT0.5.5 |
| ESLint | Calidad código | PT0.5.5 |
| Prettier | Formato consistente | PT0.5.5 |
| Vitest | Unitarias y lógica funcional | PT0.5.5 |
| Playwright | Funcionales navegador | PT0.5.6 |
| axe-core | Accesibilidad automatizada | PT0.5.6 |

Vitest especialmente relevante para equivalencia del motor Full Chain e interacciones Value Explorer del demostrador integrado. No herramientas redundantes, framework adicional innecesario ni pruebas artificiales para porcentajes de cobertura. Pruebas vinculadas a requisitos funcionales y criterios de aceptación reales. Estado histórico previo a consolidación (2026-12-06): PT0.5.5 reanudado expresamente tras CD1; 6/8 actividades completadas. Selección aprobada e instalación local verificada; configuración, validación efectiva y consolidación pendientes. No autoriza otros paquetes.

### Actualización operativa PT0.5.5 — 2026-12-06

Estado histórico previo a consolidación (2026-12-06): PT0.5.5 reanudado expresamente tras CD1; 6/8 actividades completadas. Selección aprobada e instalación local verificada; configuración, validación efectiva y consolidación pendientes. No autoriza otros paquetes.

Desglose vigente: 1 recuperación/autorización, 2 inventario, 3 compatibilidad, 4 selección, 5 autorización instalación, 6 instalación controlada (cerrados); 7 configuración/scripts y 8 validación/consolidación pendientes. Consultar Technical Baseline para versiones y acta.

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


### Estado de consolidación PT0.5.5 — 2026-12-06

PT0.5.5: consolidación técnica verificada en GitHub, commit 2c704ccb7d7da6cd5127b9bd38d9261f2aa55900, rama strategy/tgcv-web-master. 21 archivos (15 modificados, 6 nuevos), 2913 inserciones y 269 eliminaciones. Validación local final aportada por usuario: Astro Check 19 archivos 0/0/0, ESLint y Prettier PASS, Vitest 8/8 (1,51 s), build 9,78 s, dos páginas y Pagefind; advertencias docs/i18n/site conocidas. Push y árbol limpio, divergencia 0/0 según salida local; cabecera, inventario y package.json recuperados directamente de GitHub. Nueve devDependencies exactas, validate secuencial estricto; test:watch confirmado por usuario. Instalación limpia final no repetida; dos extraneous residuales no se eliminan manualmente. No equivale a validación integral de navegador, accesibilidad o Codex. PT0.5.5.8 técnicamente completado; cierre formal en Development Progress tras reconciliación. PT0.5.6 requiere autorización expresa.


## PT0.5.6 — Inicio autorizado y definición de alcance (2026-12-06)

Dirección aprueba el desglose y planteamiento general, autorizando iniciar PT0.5.6.1. Base sincronizada localmente según salida del usuario: df83cabd2, siete commits exclusivamente documentales, fast-forward, árbol limpio, divergencia 0/0. Objetivo: capacidad reutilizable de validación funcional, visual y accesibilidad mediante Playwright y axe-core, preservando Vitest y controles existentes. Desglose aprobado: .1 alcance y criterios; .2 inventario de navegadores y entorno; .3 compatibilidad y selección; .4 autorización e instalación controlada; .5 configuración y comandos; .6 pruebas funcionales y responsive; .7 accesibilidad y evaluación; .8 consolidación técnica y documental. Criterios generales aprobados: escritorio/tableta/móvil, navegación y menús, teclado y foco, objetivo WCAG 2.2 AA, desbordamientos horizontales, reproducibilidad y requisitos reales, sin supresión injustificada de errores. Automatización no acredita conformidad WCAG completa. Home existente como referencia, sin rediseño; PT0.6 conserva aceptación y línea base visual. No instalar herramientas ni seleccionar versiones todavía. PT0.5.6.1 en curso; criterios específicos y procedimiento pendientes de definición.


### PT0.5.6.1 — Alcance y criterios específicos aprobados (2026-12-06)

Dirección aprueba criterios específicos y dimensiones: escritorio 1440×900, tableta 768×1024, móvil 390×844 CSS px. Controles: carga Home y respuesta HTTP satisfactoria; navegación y enlaces implementados (no exigir destinos todavía pendientes); apertura/cierre de desplegables; ausencia de desbordamiento horizontal; navegación, activación y foco por teclado; evaluación automatizada con objetivo WCAG 2.2 AA sin afirmar conformidad integral; preservación de diseño y comportamiento aprobados; reproducibilidad mediante scripts npm. Mantener separación Vitest, Playwright, axe-core y revisión manual. No establecer capturas permanentes de regresión visual hasta PT0.6. PT0.5.6.1 cerrado, 1/8 (12,5 %). Siguiente actividad prevista: PT0.5.6.2 inventario de navegadores y entorno, exclusivamente diagnóstico sin instalación ni modificación técnica. No se autoriza selección definitiva de versiones ni instalación.


### PT0.5.6.3 — Selección aprobada y cierre (2026-12-06)

Dirección aprueba @playwright/test 1.65.2 y @axe-core/playwright 4.14.1 como devDependencies exactas; Chromium, Firefox y WebKit; headless habitual, headed cuando proceda. Resolución temporal estricta PASS: cinco registros añadidos, cero eliminados y cero versiones existentes modificadas. Inventario preliminar 21/24 presentes; requisitos efectivos y arranque pendientes. PT0.5.6.3 cerrado; PT0.5.6 3/8 (37,5 %). PT0.5.6.4 autorizado: sincronizar documentación, preparar y verificar manifest y lockfile, npm ci, consultar requisitos efectivos, solicitar autorización separada para paquetes Ubuntu, instalar navegadores, verificar arranque de tres motores y ejecutar npm run validate. No sudo ni cambios de sistema sin autorización específica; preservar versiones existentes, diseño y comportamiento Home. No se ha instalado nada todavía.


### PT0.5.6.4 — Resultado técnico verificado, consolidación pendiente (2026-12-06)

PT0.5.6.4: ocho pasos técnicos ejecutados y verificados según salidas locales aportadas. Procedimiento reproducible: sincronización segura; npm install --save-dev --save-exact --package-lock-only --ignore-scripts --engine-strict --strict-peer-deps --no-audit --no-fund @playwright/test@1.65.2 @axe-core/playwright@4.14.1; verificar cinco registros nuevos sin cambios de versiones existentes; PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1 npm ci --engine-strict --strict-peer-deps --include=optional --no-audit --no-fund; playwright install-deps --dry-run chromium firefox webkit; simular APT y obtener autorización específica antes de sudo, sin recomendados ni eliminaciones; verificar dpkg y requisitos; playwright install chromium firefox webkit sin sudo; verificar arranque headless HTML/JS 3/3; npm run validate y hashes/diff. Usar CLI local ./node_modules/.bin/playwright. No repetir autorización APT automáticamente en otros entornos. Validación 5/5, unitarias 8/8, hashes 2/2. Pendiente consolidación técnica autorizada y cierre documental; no iniciar .5 todavía.


### PT0.5.6.4 — Consolidación y cierre (2026-12-06)

Dirección autorizó expresamente commit/push y sincronización. Commit técnico e710bbc7ef531e45f2dfb67fae8af93d1249311b verificado directamente en GitHub: únicamente web/package.json y web/package-lock.json, 75 inserciones según salida local y diff remoto, dos devDependencies exactas y cinco registros nuevos; sin cambios de scripts ni versiones previas. Rebase sin conflictos, hashes 2/2, árbol limpio y divergencia 0/0 en el checkpoint técnico aportado. PT0.5.6.4 cerrado técnicamente; PT0.5.6 4/8 (50 %), PT0.5 5/8 (62,5 %). Siguiente .5 configuración, previa sincronización de estos cierres documentales. No se acredita aún prueba Home, axe ni operacionalización integral.


### PT0.5.6.5 — Configuración aprobada (2026-12-06)

Dirección aprueba arquitectura y secuencia PT0.5.6.5: tests/e2e y tests/a11y separados de Vitest; configuración compartida playwright.config.ts; matriz Chromium, Firefox y WebKit × escritorio 1440×900, tableta 768×1024, móvil 390×844 CSS px (9 combinaciones). Servidor gestionado por Playwright independiente del habitual; headless, ejecución serial inicial, cero reintentos, capturas y trazas en fallo, informes terminal y HTML local, artefactos excluidos de Git. Objetivo WCAG 2.2 AA sin certificación integral. Mantener npm run validate sin cambios; añadir test:e2e y test:a11y; evitar descubrimiento cruzado Vitest/Playwright. Sin referencias visuales permanentes hasta PT0.6. Secuencia: aprobación, configuración Playwright, separación de ámbitos, exclusiones, scripts, verificación y consolidación autorizada. Estado aprobado, no implementado.


### PT0.5.6.5 — Paso 2: configuración local (2026-12-06)

PT0.5.6.5 paso 2: configuración Playwright creada localmente conforme a matriz aprobada, revisión estática ESLint/Prettier PASS. Parámetros de implementación: preview de producción en 127.0.0.1:4322, sin reutilización, timeout servidor 120 s, prueba 30 s, forbidOnly. Único archivo nuevo playwright.config.ts. Siguiente paso 3: excluir tests/e2e y tests/a11y del descubrimiento Vitest preservando exclusiones predeterminadas. Validación efectiva pendiente paso 6.


### PT0.5.6.5 — Paso 3: separación de ámbitos (2026-12-06)

Paso 3 PT0.5.6.5 cerrado: separación de ámbitos configurada preservando exclusiones predeterminadas Vitest y ámbitos existentes; regresión 8/8 PASS. Siguiente paso 4 exclusiones de artefactos generados. Validación de descubrimiento con pruebas reales pendiente.


### PT0.5.6.5 — Paso 4: exclusiones de artefactos (2026-12-06)

PT0.5.6.5 paso 4 cerrado: exclusiones de artefactos Playwright configuradas en Git y comprobadas en ESLint/Prettier; cuatro rutas verificadas mediante git check-ignore. Siguiente paso 5 scripts npm separados, preservar validate.


### PT0.5.6.5 — Paso 5: scripts npm (2026-12-06)

PT0.5.6.5 paso 5 cerrado: dos scripts npm incorporados localmente, catálogo 13/13, sin cambios de dependencias ni validate. Siguiente paso 6 verificación de configuración y regresión integrada; pruebas reales pendientes PT0.5.6.6/.7.


### PT0.5.6.5 — Control 6.1: regresión integrada (2026-12-06)

Salida local npm run validate 5/5 PASS: Astro Check 20 archivos, 0 errores/advertencias/hints; ESLint y Prettier PASS; Vitest 8/8 en 1,56 s; build 2 páginas en 9,89 s; Pagefind 2 HTML. Avisos conocidos docs/i18n/site no bloqueantes para este alcance. Control 6.1 cerrado; 6.2 configuración y descubrimiento y 6.3 servidor Preview pendientes. PT0.5.6.5 permanece 5/7 (71,4 %). No acredita pruebas funcionales ni accesibilidad.


### PT0.5.6.5 — Control 6.2: configuración y descubrimiento (2026-12-06)

Salida local Playwright 1.65.2: carga de configuración y reconocimiento de nueve proyectos PASS; ambos ámbitos tests/e2e/ y tests/a11y/ con --list devuelven 0 pruebas y código 1 No tests found, esperado sin pruebas implementadas. No se acredita ejecución de proyectos ni aislamiento efectivo con pruebas reales. Git diff --check PASS; cuatro archivos técnicos previstos. Control 6.2 cerrado; siguiente 6.3 comprobación independiente del servidor Preview, gestión automática Playwright pendiente de pruebas reales. PT0.5.6.5 5/7 (71,4 %).


### PT0.5.6.5 — Control 6.3 y cierre de verificación (2026-12-06)

Control 6.3: salida local Astro Preview 7.4.14 listo en 84 ms, loopback 4322, HTTP 200; Chromium 159.0.8154.6, Firefox 159.0 y WebKit 27.2 conectividad HTTP 200 3/3 PASS. Cierre y liberación de puerto PASS, diff --check PASS, cuatro archivos técnicos previstos. Paso 6 cerrado: regresión integrada 5/5, reconocimiento proyectos 9/9, conectividad 3/3. PT0.5.6.5 6/7 (85,7 %); siguiente consolidación técnica y documental previa autorización de commit/push. No acredita gestión automática del servidor por Playwright, ejecución de matriz, aislamiento efectivo con pruebas reales, aceptación funcional, visual ni accesibilidad. Estos controles quedan pendientes en actividades correspondientes.


### PT0.5.6.5 — Consolidación técnica (2026-12-06)

Configuración técnica consolidada en e2c4b68b2745c6893740cb6082d2aa964fbba0f3, verificado directamente en GitHub: cuatro archivos previstos, scripts separados, validate intacto, matriz de nueve proyectos y exclusiones. Salida local: 55 inserciones/1 eliminación, lockfile intacto, hashes 4/4, rebase sin conflictos, push y divergencia 0/0. Configuración y conectividad verificadas; ejecución real de pruebas, aislamiento efectivo y gestión automática del servidor pendientes de PT0.5.6.6/.7. No acredita aceptación visual ni WCAG. Siguiente sincronización documental antes de iniciar PT0.5.6.6.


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

Secuencia aprobada: 1 inventario; 2 especificación; 3 autorización y persistencia; 4 implementación separada; 5 ejecución y preservación; 6 evaluación, resolución y regresión; 7 consolidación técnica/documental. Paso 1: estructura, componentes, estilos, cobertura, cierre. Paso 2: normativa, matriz, complementarios/manuales, aceptación, procedimiento, revisión. Inventario estático Home: 8 componentes principales, 3 auxiliares y módulo social; 1 h1, 8 h2, 14 h3, 1 imagen informativa y 4 decorativas, 9 enlaces activos (destinos provisionales /); producción excluye mockups y canales sociales no configurados. Hallazgos a evaluar, no incumplimientos confirmados: HA01 aria-label genérico; HA02 idioma etiqueta EN; HA03 omisión bloques; HA04 alt ilustración; HA05 enlaces provisionales; HA06 Aprende nombre/estado/tamaño; HA07 secciones anidadas; HA08 contraste efectivo; HA09 foco; HA10 objetivos; HA11 ampliación/reflujo/espaciado; HA12 movimiento reducido. Routing: HA01 axe; HA02 manual; HA03 axe/manual; HA04 manual; HA05 manual/E2E; HA06 axe/E2E; HA07 axe/manual; HA08 axe/manual; HA09 Playwright/manual; HA10 axe/Playwright; HA11–12 Playwright/manual. Preservar diseño, no anticipar destinos futuros ni PT0.6. Referencias: Acceptance Criteria, Technical Baseline, Evidence Artifact Register.

### PT0.5.6.7 — Cierre de persistencia documental

PT0.5.6.7 — Paso 3 CERRADO documentalmente (2026-12-07): aprobación expresa, seis maestros escritos y releídos íntegramente 6/6; pasos 1–3 cerrados, PT0.5.6.7 3/7 (42,9 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). Referencia de consolidación 5fa791e27e6e4e894a5960f5150ac5327875228d. Siguiente paso 4, pendiente autorización técnica y preflight/sincronización local. No implementación, ejecución, instalación, commit técnico, merge a main ni publicación; no conformidad WCAG ni aceptación visual.

### PT0.5.6.7 — Implementación auditada y consolidación 4.7.3 (2026-12-07)

PT0.5.6.7 — Paso 4: implementación autorizada y auditada (2026-12-07), 4.7.2 cerrado, 4.7.3 consolidación documental en curso; pendiente 4.7.4 verificación y cierre. Paso 4 6/7; 4.7 2/4; PT0.5.6.7 3/7 (42,9 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). Base local y remota comprobada antes de consolidar: 1a75c578ce798894cd099b0b872e40782d7f5e5e. Dos suites nuevas sin commit, validación estática PASS, descubrimiento 467/467, siete manifiestos 38/38 según salidas locales de dirección. Paso 5 requiere autorización expresa y preflight/sincronización preservando las dos altas. Sin ejecución de pruebas de accesibilidad, instalación, commit técnico, merge a main, publicación, conformidad WCAG ni aceptación visual.

4.1 sincronización y preflight PASS; 4.2 dependencias y catálogo PASS; 4.3 axe y 4.4 complementarios implementados; 4.5 validación estática y descubrimiento PASS; 4.6 aislamiento PASS; 4.7.1 auditoría original PASS, 4.7.2 contraste y correcciones R01–R03 PASS (Q01–Q07, T01–T07, U01–U08). 4.7.3 escritura de seis maestros; 4.7.4 relectura y verificación de commits antes de cerrar paso 4. Paso 5: preflight autorizado, piloto A01 Chromium escritorio, preservar y evaluar antes de matriz completa; no iniciar sin autorización. Pasos 6–7 pendientes.

### PT0.5.6.7 — Acta de cierre del paso 4 (4.7.4)

PT0.5.6.7 — Paso 4 CERRADO (2026-12-07): implementación autorizada, validación estática y descubrimiento PASS, 4.7 cerrado 4/4; paso 4 7/7; PT0.5.6.7 4/7 (57,1 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). Consolidación 4.7.3 verificada 6/6; comparación directa GitHub 1a75c578ce798894cd099b0b872e40782d7f5e5e..f63c17c4eef7d5976624074441a765efc2dc6458: seis commits, seis maestros exclusivamente, 52 inserciones/4 eliminaciones. Dos altas a11y locales sin commit; 467 casos descubiertos, siete manifiestos/38 entradas según auditoría local comunicada. Siguiente paso 5, pendiente autorización expresa: sincronización segura de documentación preservando altas y huellas, preflight PF01–PF10, piloto A01 Chromium escritorio y evaluación antes de matriz completa. No ejecución de pruebas de accesibilidad todavía, instalación, commit/push técnico, merge a main, publicación, conformidad WCAG ni aceptación visual. La sincronización local del acta de cierre queda pendiente del preflight siguiente.

### PT0.5.6.7 — Evaluación del piloto y resolución técnica (2026-12-07)

PT0.5.6.7 — 5.1–5.4 completados localmente y evaluados PASS (2026-12-07); 5.4 e INC-T-PT0.5.6.7-001 CERRADOS documentalmente tras escritura y relectura exacta 6/6 (referencia a7cbf4493d63364f2147d695a1ec56da39999675). Paso 5: 4/7 (57,1 %); PT0.5.6.7 4/7 (57,1 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). Siguiente 5.5 matriz completa, pendiente autorización expresa y sincronización documental segura preservando tres cambios locales autorizados y 12 huellas. No aceptación WCAG, commit/push técnico, instalaciones, main ni publicación.

Piloto A01 chromium-desktop intento 2 PASS, arranque integrado 142,4 s, HTTP 200, caso 3,578 s, total 156 s, exit 0, cero retries, dos análisis axe 4.14.1. Timeout 120 s insuficiente, 300 s validado; causa subyacente no demostrada. E01–E08 PASS tras corregir aserción de unicidad y verificar independientemente E07 (6/6). 64 reglas normativas únicas/65 entradas (22 passes, 0 violations, 1 incomplete, 42 inapplicable), 27 buenas prácticas (14/0/0/13); 91/91 habilitadas, cero solapamiento o inesperadas; nueve ausentes deshabilitadas por defecto (seis normativas, tres buenas prácticas). aria-prohibited-attr aparece en dos categorías; conservar categorías y contar IDs únicos. HA01 .header__languages y HA02 span[lang="en"] INC-P, revisión normativa pendiente paso 6; no modificar Home antes de autorización. Evidencia local comunicada por dirección, no acceso directo a bytes. 14 manifiestos/95 entradas acumuladas, no auditoría conjunta final.

5.5: 90 casos descubiertos, 72 aplicables, 18 exclusiones, 48 análisis axe; ejecución serial, cero retries, conservar originales; 5.6 preservación/auditoría, 5.7 cierre; pasos 6–7 pendientes.

Cierre formal 5.4 e INC-T-PT0.5.6.7-001: seis maestros escritos y releídos exactamente 6/6, referencia a7cbf4493d63364f2147d695a1ec56da39999675. Siguiente 5.5 pendiente autorización expresa. HA01/HA02 INC-P y aceptación final pendientes.

### PT0.5.6.7 — Matriz completa y auditoría (2026-12-07)

EXEC-003 ejecutada. 5.5 y 5.6 cerrados localmente: 90/90 casos reconciliados, 72 aplicables, 18 exclusiones justificadas, 52 PASS, 20 FAIL, 48/48 análisis axe preservados (24 normativos y 24 buenas prácticas), cero violations, 24 incomplete normativos de aria-prohibited-attr (HA01/HA02), cero retries/flaky/errores globales. A05 9 FAIL, A07 9 FAIL, A08 2 FAIL (Firefox y WebKit móvil). I01 foco/obstrucción 6, I02 recorrido Firefox 3, I03 posible recorte 10, I04 decodificación imagen Firefox 1; causas pendientes, no equivalen a infracciones confirmadas. HA01/HA02 INC-P. A08 Firefox móvil sin JSON específico por fallo previo; 20/20 capturas, trazas y contextos. Auditoría local comunicada por dirección: 20 manifiestos/313 entradas (19/308 auditados conjuntamente y cinco nuevas verificadas), 12/12 huellas antes/después, puerto 4322 libre. Base local 95489d44021dad1d6b7212dd45bcc78705e8aed1, rama strategy/tgcv-web-master, configuración autorizada modificada y dos altas a11y sin seguimiento. 5.7 pendiente de verificación documental 6/6; paso 5 6/7 hasta entonces. Paso 6: diagnóstico, clasificación, revisión manual, autorización expresa de correcciones y regresión; aceptación técnica y accesibilidad pendientes. Sin autorización de cambios técnicos, instalaciones, commit/push técnico, main ni publicación. No conformidad WCAG declarada. Evidencias locales no accesibles directamente desde GitHub.

5.5.1–5.5.6 y 5.6.1–5.6.4 completados. Preservar originales y sincronizar documentación de forma segura antes de nuevas operaciones locales.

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


## Anexo histórico — Prescripciones sustituidas por DEC-PT0-CLOUD-003

No normativo. Conservado para trazabilidad, no ejecutar.

Dentro de PT0.5, completar revisión estática del candidato CI, corregir deficiencias, reconciliar documentos, obtener autorización específica y acreditar G01–G10 conforme al Master Plan §7.7.9–10. La implementación inicial está persistida, no acreditada. Después continuar los controles pendientes y traslado seguro de suites; no sustituir la aceptación funcional ni PT0.7. En SP1–SP4 reutilizar el workflow según modalidad y alcance de cada ficha, con autorización independiente de ejecución. Cada avance requiere persistencia y relectura de maestros afectados antes de continuar.

El modelo operativo de TGCV Web es Cloud-first (DEC-PT0-CLOUD-001). El paquete autorizado es la unidad de trabajo. PT0 comprende preparación y acreditación del entorno; diagnóstico inicial y desarrollo F1 requieren cierre PT0 y autorización expresa. No se amplía EXEC-004 ni se autoriza publicación o escritura técnica.

Integrar la transición dentro de PT0 existente, sin crear nuevos paquetes. Respaldo Git y preservación local registrados; reconciliación documental, viabilidad y configuración remota, traslado seguro del trabajo pendiente, continuación EXEC-004 I01–I03 e integración y gates existentes, PT0.5.7–.8, PT0.6 y PT0.7. No reabrir controles locales cerrados; verificar equivalencia remota cuando aplique. Aplicar el ciclo integrado de siete etapas del Codex Workflow, con autorización por paquete y consolidación independiente.




**2026-12-09 · PT0-FEEDBACK-DIAG-001 — Incidencia de preflight B12 y decisión de desbloqueo normativo.** Codex informó STOP previo al push, regresión 26 PASS / 1 ERROR; cero commits, cero runs diagnósticos; borradores locales no versionados bajo web/feedback-poc/diagnostics/ y workflow diagnóstico. Se contrastó GitHub: web/feedback-poc/test_jobs.py líneas 159–166 usa BASE=0a5995e33539dbcd516e4f834dd5a7ade958e713 y git diff --exit-code BASE -- .github web/src web/tests web/playwright.config.ts web/package-lock.json. La base autorizada DIAG-001 es ce224f279dd061d4d8a4845eb761181ddeb1cadc. Entre ambas, en las rutas protegidas por B12, la única diferencia es .github/workflows/tgcv-web-feedback-poc.yml, incorporado legítimamente por RO-001. Decisión correctora: conservar B12 íntegra y sustituir únicamente la constante BASE de test_jobs.py por ce224f279dd061d4d8a4845eb761181ddeb1cadc; no excluir .github ni desactivar test, y conservar intacto RO-001. Excepción explícita y única al alcance de archivos nuevos de DIAG-001: modificación de una sola línea en web/feedback-poc/test_jobs.py; revisar diff exacto y verificar 27/27 pruebas PASS, pruebas de instrumento, YAML, disparadores y controles de activación. La excepción NO constituye autorización de una segunda ejecución ni de un push automático; el paquete continúa detenido hasta que se revisen todos los preflight y el usuario disponga reanudación operativa conforme al alcance autorizado. No registrar ejecución diagnóstica ni causa raíz acreditada. Artefacto RO-001 recuperado mediante conector, pero copia local y SHA independientes pendientes.


**2026-12-09 · PT0-FEEDBACK-DIAG-001 — Segunda incidencia de preflight y autorización correctora expresa de Dirección.** STOP local: 25/27 regresión PASS (B12 PASS, B01/B11 candidate-authorization), instrumento 5/6 PASS (A07 incluye raíz /), seguridad BLOCKED (ZIP y centinela juntos). YAML/permisos, 54 disparadores y preservación PASS estático según Codex; cinco archivos previstos, árbol 0d918316b5d4cb8eafb062b760ebdd3cd9720624, sin commit/push/run. Revisión GitHub de test_jobs.py, job.py y handoff.py en ce224f279dd061d4d8a4845eb761181ddeb1cadc confirma acoplamiento de BASE y contrato de entrada única. Esta decisión sustituye la anterior excepción de sustitución de una línea: restaurar BASE=0a5995e33539dbcd516e4f834dd5a7ade958e713, añadir PRESERVATION_BASE=ce224f279dd061d4d8a4845eb761181ddeb1cadc y usar esta exclusivamente en git diff de B12, conservando rutas y lógica. Única excepción a archivos nuevos: test_jobs.py con esas dos diferencias respecto al remoto original. No modificar job.py, handoff.py ni contratos. A07: excluir / de ancestros autorizables, conservar rechazo de raíz y permisos específicos; no ampliar acceso. Separar centinela en probes/ del ZIP único en in/, manteniendo semántica de sondeos y contrato estricto del lector. Borradores locales no publicados: verificar correcciones allí. Repetir 27/27 regresión antes de indexar workflow nuevo, pruebas del instrumento (mínimo 6/6 y nuevas regresiones para defectos), seguridad, YAML, permisos, referencias de acciones, disparadores actualizados, identidad y preservación; verificar diff final completo contra lista cerrada y RO-001 intacto, incluidos archivos no versionados. Entregar informe, diff y árbol previsto para revisión independiente. Autorización expresa limitada a correcciones y preflight local Cloud; sin commit técnico, push, ejecución hospedada, ampliación de permisos ni modificación de otros componentes aceptados. STOP hasta nueva autorización de activación. No hay Run ID diagnóstico; causa, confinamiento y adaptador pendientes.


**2026-12-09 · PT0-FEEDBACK-DIAG-001 — Revisión independiente del candidato y autorización expresa C04–C08.** Preflight reportado 27/27 regresión, 9/9 instrumento, 4/4 guardas, 54 workflows contrastados; cinco archivos, +516/-1, árbol previsto 88de8d058c37d2cf0a42d5e79736173a477df91e, parche SHA-256 38c036b8c4673bcaf6b6fd7e890b7e45f357798ffd8cac2f0641aa62769eb9a7. Revisión estática del parche: C01–C03 conformes; STOP por R01 reproducción A03 no fiel (perfil y stdin), R02 atribución diferencial A05 requiere contraste con A04, R03 S07/S11 prueban centinela en vez de ZIP real, R04 dependencias UNRESOLVED sin criterio explícito, R05 ausencia de presupuesto global y persistencia progresiva. Dirección autoriza C04 reproducción fiel del perfil y modalidad de lanzamiento originales con código de confianza; C05 registrar contrastes A03→A04→A05→A06→A07 y diferencias efectivas, sin atribución causal indebida; C06 S07/S11 sobre ZIP real único en in/, mantener centinela separado; C07 clasificar dependencias no resueltas y bloquear acreditación/adapter cuando impidan validar perfil mínimo, sin ampliar permisos; C08 plazo global inferior a cinco minutos, resultados progresivos y reserva para consolidación/subida. Añadir regresiones y repetir preflight íntegro. Cambios exclusivamente en los cuatro archivos diagnósticos ya previstos (workflow y tres Python); preservar excepción C01 de test_jobs.py sin cambios adicionales, RO-001 y componentes aceptados. Mantener base ce224f279dd061d4d8a4845eb761181ddeb1cadc, índice real vacío, entregar parche íntegro, SHA-256, árbol previsto y resultados para nueva revisión independiente. Sin commit técnico, push, ejecución hospedada ni ampliación de permisos. STOP hasta autorización expresa de activación. Causa, confinamiento y adaptador pendientes; no Run ID diagnóstico.


**2026-12-09 · PT0-FEEDBACK-DIAG-001 — Segunda revisión independiente y autorización expresa de intervención final.** Candidato reportado: 42/42 pruebas (27 regresión, 15 instrumento), 4/4 guardas, 54 workflows contrastados, cinco archivos +720/-1, árbol previsto f4f154840b9db204aa31090eebecbd3c820be75c, parche SHA-256 693e09fdf5d0ace3ec9bff2ab4390d797f66df1c18ef532a606607bc5b1a5b6a. Revisión estática: C01–C05 conformes en alcance revisado; C06–C08 parcialmente conformes. STOP por R06: run_variant continúa tras resultados no clasificados de sondeos originales; R07: falta verificación independiente posterior del ZIP; R08: rutas de sistema clasificadas RESOLVED sin evidencia individual de disponibilidad; R09: NOT RUN sin motivo individual. Dirección autoriza C09: distinguir fallo de arranque de incumplimiento de seguridad mediante resultados tipados, preservar reproducción original separada de instrumentación, detener ante incumplimiento o resultado ambiguo que no permita descartarlo; no continuar variantes por defecto ante ERROR indiferenciado. Completar C06: verificar desde coordinador de confianza entrada única regular no symlink y digest original tras sondeos y antes del adaptador, STOP ante discrepancia. Completar C07: distinguir rutas de sistema identificadas de disponibilidad verificada, justificar evidencia de archivo o caché dinámica, no declarar resolución por prefijo; bloquear acreditación/adaptador si incertidumbre impide justificar perímetro. Completar C08: motivos individuales de NOT RUN (presupuesto, dependencia, seguridad u otro prerrequisito), conservar resultados progresivos y reserva de subida dentro de cinco minutos. Añadir regresiones de comportamiento y repetir preflight íntegro, preservando C01–C05 y pruebas existentes. Solo cuatro archivos diagnósticos ya autorizados; test_jobs.py conserva excepción C01 sin cambios adicionales. Base ce224f279dd061d4d8a4845eb761181ddeb1cadc; índice real vacío; entregar parche íntegro, SHA-256, árbol previsto, matriz de hallazgos y pruebas. Incertidumbres exclusivamente hospedadas se documentan sin exigir acreditación local. Sin commit técnico, push, ejecución hospedada ni ampliación de permisos. STOP hasta revisión independiente y autorización expresa de activación. Causa, confinamiento y adaptador pendientes.


**2026-12-09 · PT0-FEEDBACK-DIAG-001 — Dictamen de revisión independiente final.** APTO para solicitar autorización de una ejecución diagnóstica hospedada condicionada. Parche recibido: 935 líneas, 47873 bytes tras restituir LF final, SHA-256 comprobado 4fcbfea0615b058db7f270f976714c9e9812abed6c0107caeaaf3b787846e393; árbol previsto reportado c37895011e5615080561bbf4b3887d9287e3fad9, cinco archivos autorizados, 46/46 pruebas y 4/4 guardas reportadas por Codex, 54 workflows contrastados. R06–R09 conformes estáticamente en alcance revisado. Limitación experimental expresa: aborto A03 sin evidencia de fase detiene secuencia; dependencias de caché sin evidencia de archivo quedan UNRESOLVED y bloquean A07; ejecución puede terminar con evidencia parcial sin causa ni confinamiento acreditados. No se exige resolver incertidumbres hospedadas en preflight. Revisión independiente estática y hash del parche, no reconstrucción independiente del árbol ni repetición de pruebas. Pendiente autorización expresa de activación del candidato exacto, prepush íntegro, un commit/push y una ejecución según límites vigentes. Sin activación ni cambios técnicos en esta revisión.


**2026-12-09 · PT0-FEEDBACK-DIAG-001 — Autorización expresa de activación de Dirección.** Autorizado exclusivamente árbol c37895011e5615080561bbf4b3887d9287e3fad9, parche SHA-256 4fcbfea0615b058db7f270f976714c9e9812abed6c0107caeaaf3b787846e393, base ce224f279dd061d4d8a4845eb761181ddeb1cadc, rama web/pt0-feedback-poc, entorno Codex Cloud TGCV Web Solo yo. Un commit técnico, un push focal no forzado y una única ejecución push intento 1, condicionados a preflight íntegro: identidad local/remota, parche/árbol exactos, cinco archivos autorizados, 27+19 pruebas PASS, cuatro guardas PASS, YAML/actionlint, permisos y acciones fijadas por SHA, inventario actualizado de todos los workflows y ausencia de activaciones colaterales, preservación RO-001 y componentes aceptados. STOP ante discrepancia o control no acreditado, sin modificar candidato. Un job macos-15-intel, máximo cinco minutos, presupuesto 210 segundos, contents:read, checkout sin credenciales persistentes, retención siete días, cero API externa o escritura Git remota desde runner. Dirección acepta parada A03 ante aborto ambiguo, bloqueo A07 ante dependencias no verificadas y evidencia parcial; no ampliar permisos ni reintentar. Recuperar run/attempt/SHA/job, logs, artefactos/digests y resultados individuales; verificar ejecución única, ausencia de colaterales y punta remota. Dictámenes separados de causa, confinamiento y adaptador; no acreditar ciclo completo. No main, publicación ni commits técnicos adicionales. Autorización consumida por una ejecución. Lanzamiento ya realizado como run 48215852060; la autorización quedó consumida. Véase el dictamen independiente de ejecución inmediatamente posterior.

### PT0-FEEDBACK-DIAG-001 · resultado de ejecución hospedada y revisión independiente (2026-12-09)

**Estado operativo vigente: FAIL diagnóstico; autorización consumida; no reintentar sin nueva decisión expresa.** En `web/pt0-feedback-poc`, un único commit técnico `7052a8cd66058cd047e8372d0019e4bd9d70b843`, árbol `c37895011e5615080561bbf4b3887d9287e3fad9`, padre autorizado `ce224f279dd061d4d8a4845eb761181ddeb1cadc`, cinco archivos focales. Único push y una ejecución push intento 1: [run 48215852060](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48215852060), job `148003340007`, macos-15-intel, FAIL. Checkout y guarda focal PASS, instrumento FAIL por `ValueError` / `instrumentation-error`, finalización del manifiesto y publicación de artefacto PASS. Preflight 27/27 regresiones, 19/19 instrumento, cuatro guardas, 54 workflows sin disparadores colaterales: reportado por Codex; identidad, alcance del commit, único run y pasos hospedados comprobados independientemente en GitHub.

**Resultado experimental:** A01 y A02 PASS; A03–A07 NOT RUN; S01–S13 NOT RUN; dependencias y perfiles sin inventariar; adaptador NOT RUN. Causa del aborto original: NO DETERMINADA. Confinamiento: NO ACREDITADO. Adaptador: NO ACREDITADO. No se acredita ciclo distribuido completo.

**Evidencia independiente recuperada:** artefacto GitHub `16242817069`, `tgcv-feedback-diag-48215852060-1.zip`, tamaño 2085 bytes, expiración 2026-12-16T02:47:31Z. ZIP descargado con éxito y SHA-256 verificado `e4a222fc1928efc51f04d56e3dc5778f2faa678f3d5964b5868a6dc56cc3374b`; seis JSON coinciden con los seis SHA-256 de `SHA256SUMS`. `environment.json` confirma Python 3.14.7, macOS 15.7.9, imagen 20260824.0482.1, uid 501, x86_64. `profiles.json` vacío y `runtime-dependencies.json` sin entradas; los resultados NOT RUN registran `instrumentation-error`.

**Hallazgo estático sobre ValueError (hipótesis de causa altamente sustentada, no traza confirmatoria):** `diagnose.py` invoca `safe(binary)` al generar perfil A03, y `safe` exige regex `/[A-Za-z0-9._/-]+`. La ruta real de Python es `/usr/local/Cellar/python@3.14/3.14.7/Frameworks/Python.framework/Versions/3.14/bin/python3.14` y contiene `@`, por lo que la validación genera `ValueError("unsupported runtime path")` antes de A03. El script RO-001 original también contiene una guarda de caracteres restrictiva; revisar ambos contratos sin ampliación indiscriminada de rutas. No modificar código ni permisos con esta revisión; cualquier corrección y ejecución posterior requiere nuevo paquete y autorización expresa, sin reutilizar ni reintentar el run consumido.

**Estado de continuidad:** conservar commit/branch y evidencia, revisar el contrato de rutas en diagnóstico estático independiente, definir instrumento de error que preserve fase y código sin secretos y resolver custodia de artefactos conforme a la política. Ningún despliegue, main ni nuevo run autorizado.


**2026-12-09 · PT0-FEEDBACK — Autorización expresa de Dirección para C10–C12.** Tras FAIL de DIAG-001 (run 48215852060), autorizada intervención local en Codex Cloud TGCV Web, Solo yo, rama web/pt0-feedback-poc, base exacta 7052a8cd66058cd047e8372d0019e4bd9d70b843. C10: admitir @ en safe() para rutas reales justificadas de Python/macOS, mantener rechazo de raíz, rutas relativas, comillas, caracteres de control y demás caracteres no autorizados; no ampliar permisos del perfil. C11: registrar progresivamente fase, operación, clase y código controlado de excepción, sin secretos, volcados ni variables de entorno. C12: regresión con ruta observada /usr/local/Cellar/python@3.14/3.14.7/Frameworks/Python.framework/Versions/3.14/bin/python3.14, generación A03 y casos negativos; comprobar trazabilidad de errores. Solo modificar web/feedback-poc/diagnostics/diagnose.py y test_diagnose.py. Preservar macos-sandbox.sh como referencia histórica, probes.py, workflows existentes y componentes aceptados. Repetir 46 pruebas existentes, nuevas regresiones y controles de preservación; entregar parche íntegro, SHA-256, árbol previsto e informe para revisión independiente. Mantener índice real vacío. STOP sin commit técnico, push, ejecución hospedada ni ampliación de permisos. Causa original y confinamiento siguen sin acreditar; DIAG-001 consumido. Cualquier activación posterior exige autorización nueva.


**2026-12-09 · PT0-FEEDBACK — Revisión C10–C12 y autorización expresa C13.** Codex reporta reproducción local del defecto de ruta, C10–C12 implementadas, 23/23 pruebas del instrumento (19 existentes +4 nuevas), 26/27 regresiones; B12 falla también en base limpia por referencia de preservación anterior al workflow DIAG-001. Parche de dos archivos, 15710 bytes, 294 líneas, SHA-256 reportado 2cbbe8a563cf41db9e78bdc256bdf8a2d1cf113847526de3d77ae785599c4407, árbol previsto fea1d42034d863516ad44bdf3ee5ba07b40b7ba5. Revisión estática C10–C12 conforme en alcance revisado; GitHub confirma punta 7052a8cd66058cd047e8372d0019e4bd9d70b843 y separación BASE/PRESERVATION_BASE en test_jobs.py. Dirección autoriza C13: cambiar exclusivamente PRESERVATION_BASE de ce224f279dd061d4d8a4845eb761181ddeb1cadc a 7052a8cd66058cd047e8372d0019e4bd9d70b843; conservar BASE=0a5995e33539dbcd516e4f834dd5a7ade958e713, lógica y rutas protegidas de B12. Preservar C10–C12 sin cambios adicionales; diff final limitado a diagnose.py, test_diagnose.py y esa única línea de test_jobs.py. Repetir 27/27 regresiones y 23/23 instrumento, identidad y preservación, diff completo, índice real vacío; entregar parche íntegro, SHA-256, árbol previsto y resultados para revisión independiente. Solo trabajo local Codex Cloud TGCV Web, Solo yo, rama web/pt0-feedback-poc, base exacta 7052a8cd66058cd047e8372d0019e4bd9d70b843. STOP sin commit técnico, push, ejecución hospedada ni ampliación de permisos. DIAG-001 consumido; causa original, confinamiento y adaptador pendientes.


**2026-12-09 · PT0-FEEDBACK — Revisión independiente C10–C13.** Preflight reportado por Codex 50/50 PASS (27 regresión, 23 instrumento), B12 corregida exclusivamente mediante PRESERVATION_BASE=7052a8cd66058cd047e8372d0019e4bd9d70b843, BASE y rutas protegidas intactos. Parche íntegro recuperado y SHA-256 comprobado 9008a763c39266f762f8f8bc4dbfe7fe0a5f12e7c9a6a56de8afb81e2279bd3d, 16260 bytes, 307 líneas, tres archivos, +139/-11; árbol previsto reportado 109c826430caa847643625e1d3801e85136783dd. Revisión estática conforme C10–C13; no repetición independiente de pruebas ni reconstrucción del árbol. APTO para diseñar y solicitar autorización de nueva ejecución diagnóstica, no para activar workflow existente: requiere nueva especificación de activación focal sobre base vigente, preservación de workflows históricos y control B12, revisión de guardas y disparadores, autorización expresa separada. DIAG-001 consumido. Causa original, confinamiento y adaptador pendientes. Sin cambios técnicos ni ejecución.


**2026-12-09 · PT0-FEEDBACK-DIAG-002 — Especificación de activación y autorización expresa de preparación local.** Dirección autoriza exclusivamente preparación y preflight en Codex Cloud TGCV Web, Solo yo, rama web/pt0-feedback-poc, base exacta 7052a8cd66058cd047e8372d0019e4bd9d70b843. Preservar C10–C13 (árbol previsto 109c826430caa847643625e1d3801e85136783dd, parche SHA-256 9008a763c39266f762f8f8bc4dbfe7fe0a5f12e7c9a6a56de8afb81e2279bd3d). Único archivo adicional autorizado: .github/workflows/tgcv-web-feedback-diagnostic-002.yml, derivado del workflow DIAG-001 sin modificar este ni RO-001. Activación push filtro exacto rama/ruta nueva; intento 1, repo/ref/evento y workflow SHA/event SHA coincidentes, before y padre exactos 7052a8cd66058cd047e8372d0019e4bd9d70b843, lista cerrada de cuatro archivos con estados A workflow nuevo y M diagnose.py, test_diagnose.py, test_jobs.py. Un job macos-15-intel, máximo cinco minutos, instrumento cuatro minutos y presupuesto 210 segundos, permisos globales vacíos y job contents:read, checkout sin credenciales persistentes, acciones fijadas por SHA, retención siete días, sin API externa ni escritura Git remota desde runner. Mantener A01–A07, S01–S13, adaptador condicionado, paradas por ambigüedad/incumplimiento y dependencias no resueltas, evidencia parcial y dictámenes separados. Ejecutar 50/50 pruebas antes de incorporar workflow nuevo al índice temporal; PRESERVATION_BASE permanece 7052a8c, BASE y B12 intactos. Validar guardas positivas/negativas, YAML/actionlint, Bash, permisos, referencias de acciones, inventario actualizado de todos los workflows y ausencia de activaciones colaterales; comprobar diff completo y preservación histórica. Índice real vacío. Entregar parche íntegro preferentemente como fichero .patch descargable (si no disponible, bloque íntegro sin truncamiento), SHA-256, bytes, líneas, árbol previsto y resultados. STOP ante discrepancia; sin commit técnico, push, ejecución hospedada, ampliación de permisos, main ni publicación. Activación requiere revisión independiente y autorización expresa posterior del candidato exacto. DIAG-001 consumido; causa original, confinamiento y adaptador pendientes.


**2026-12-09 · PT0-FEEDBACK-DIAG-002 — Revisión independiente del candidato de activación.** Base remota comprobada 7052a8cd66058cd047e8372d0019e4bd9d70b843. Parche extraído y verificado independientemente: SHA-256 c4f75290815435fc07148c3f8555f49b53ad5b5423efd8cd8cdd47d55e1c74a8, 19697 bytes, 386 líneas, cuatro archivos +212/-11; sección C10–C13 coincide exactamente con hash previo 9008a763c39266f762f8f8bc4dbfe7fe0a5f12e7c9a6a56de8afb81e2279bd3d. Árbol previsto reportado 8b7f2919c249fae4aa28c1a103d0136bb57a563f. Revisión estática del nuevo workflow conforme: filtro focal, padre, lista cerrada, permisos, tiempos, acciones fijadas, retención y preservación histórica. Codex reporta 50/50 pruebas, 14/14 guardas, YAML/Bash/actionlint PASS, 55 workflows revisados sin colaterales; YAML histórico con error fuera de on y workflow_dispatch según informe. No repetición independiente de pruebas, inventario completo ni reconstrucción de árbol. APTO para solicitar autorización expresa de activación única condicionada a preflight actualizado y candidato exacto; sin commit técnico, push ni run autorizados todavía. Aceptar posibles paradas A03 ambiguo/A07 dependencias no resueltas y evidencia parcial; no acreditar causa, confinamiento ni adaptador antes de resultados.


**2026-12-09 · PT0-FEEDBACK-DIAG-002 — Autorización expresa de activación de Dirección.** Autorizado exclusivamente candidato árbol 8b7f2919c249fae4aa28c1a103d0136bb57a563f, parche SHA-256 c4f75290815435fc07148c3f8555f49b53ad5b5423efd8cd8cdd47d55e1c74a8, 19697 bytes, 386 líneas, base 7052a8cd66058cd047e8372d0019e4bd9d70b843, rama web/pt0-feedback-poc, Codex Cloud TGCV Web Solo yo. Un commit técnico, un push focal no forzado y una única ejecución push intento 1, condicionados a preflight actualizado íntegro: identidad local/remota, parche y árbol exactos, cuatro archivos autorizados, 50/50 pruebas antes de incorporar workflow nuevo, 14/14 guardas, YAML/actionlint/Bash, permisos y acciones fijadas por SHA, inventario actualizado de workflows y ausencia de activaciones colaterales, preservación RO-001/DIAG-001 y componentes aceptados. Revisar YAML histórico y acreditar disparadores. STOP ante discrepancia o control no acreditado, sin modificar candidato. Un job macos-15-intel, máximo cinco minutos, instrumento cuatro minutos, presupuesto 210 segundos, contents:read, checkout sin credenciales persistentes, retención siete días, cero API externa del instrumento o escritura Git remota desde runner. Dirección acepta parada A03 ante aborto ambiguo, bloqueo A07 ante dependencias no verificadas y evidencia parcial; no ampliar permisos ni reintentar. Recuperar run/attempt/SHA/job, logs, artefactos/digests y resultados individuales; verificar ejecución única, ausencia de colaterales y punta remota. Dictámenes separados de causa, confinamiento y adaptador; no acreditar ciclo completo. No main, publicación ni commits técnicos adicionales. Autorización consumida por una ejecución. Pendiente lanzamiento manual de encargo Codex Cloud.


**2026-12-09 · PT0-FEEDBACK-DIAG-002 — Resultado terminal y auditoría independiente de evidencia.** Ejecutada una sola vez (autorización consumida), run 48219314398 attempt 1 FAIL, job 148015113013, commit cffe6afc6fe2499b99bb7d2d5eb388a1c5a600d9, padre autorizado 7052a8cd66058cd047e8372d0019e4bd9d70b843, árbol 8b7f2919c249fae4aa28c1a103d0136bb57a563f, cuatro archivos autorizados. Preflight Codex reportado 50/50, guardas 14/14, 55 workflows examinados, sin ejecuciones colaterales. Verificación GitHub independiente: ejecución única asociada al SHA, checkout y guarda focal PASS, instrumento FAIL por A03:PROCESS_ABORT; digest y upload PASS. A01/A02 PASS; A03 ERROR exitCode -6, signal 6 SIGABRT, probesStarted=false; A04–A07 NOT RUN; S01–S13 NOT RUN; adaptador NOT RUN; diagnosticError=null, diagnosticException=null, currentOperation A03/launch. Causa aborto original UNRESOLVED; confinamiento NOT RUN/no acreditado; adaptador NOT RUN/no acreditado. GitHub artefacto 16244277752 'tgcv-feedback-diag-002-48219314398-1', 2485 bytes, expiración 2026-12-16T03:14:21Z, SHA-256 7cf240a3cb05e81f846df26721098fee154a0329427847cf409bcc1f8ebbdc66. Descarga independiente mediante conector realizada: ZIP 2485 bytes coincide SHA y manifiesto interno SHA256SUMS verifica 6/6 JSON. environment confirma macOS 15.7.9, Darwin 24.6.0 x86_64, runner image 20260824.0482.1, Python 3.14.7 ejecutable /usr/local/Cellar/python@3.14/3.14.7/Frameworks/Python.framework/Versions/3.14/bin/python3.14, Git 2.55.0; uid 501. profiles.json contiene perfil A03 original construido, no prueba de ejecución confinada satisfactoria. Dependencias [] por parada previa a A06. Evidencia local descargable en la conversación, todavía no persistida duraderamente en repositorio; artefacto remoto expira a siete días. DIAG-002 cerrado experimentalmente FAIL CONTROLADO, NO reintentar ni reabrir autorización; no afirmar éxito ni ciclo distribuido completo. Próximo trabajo posible: diseño estático de investigación causal del aborto, previa decisión y alcance nuevos, sin ejecuciones nuevas.


**2026-12-09 · PT0-FEEDBACK-DIAG-003 — Diseño experimental y custodia aprobados por Dirección.** Base técnica cffe6afc6fe2499b99bb7d2d5eb388a1c5a600d9, rama web/pt0-feedback-poc. DIAG-002 cerrado FAIL CONTROLADO, sin reintento. Precisión: probesStarted=false en A03 original no demuestra ausencia de inicio de sondeos porque A03 carece de marcador. Objetivo DIAG-003: aislamiento causal del SIGABRT, no acreditación del confinamiento ni adaptador. H01 mapeo ejecutable intérprete; H02 dependencias dinámicas; H03 cwd; H04 importaciones/código; H05 compatibilidad runtime. D01 inventario previo I01–I08 (identidad, rutas, otool -L/-l, dependencias transitivas/extensiones, resolución, perfil/hash, cwd/env); D02 marcadores inmediatos de entrada Python, importaciones individuales y salida; D03–D04 contrastes E01 control sin sandbox reducido, E02 original carga mínima, E03 solo cwd, E04 solo mapeo intérprete, E05 solo lectura dependencias verificadas, E06 solo mapeo dependencias verificadas, E07 combinaciones predefinidas, E08 importaciones individuales, E09 intérprete alternativo preexistente opcional sin instalación, E10 retirada/restitución; D05 dictamen y D06 evidencias. P00 original inmutable; P01 mapeo exacto intérprete; P02 lectura exacta dependencias verificadas; P03 mapeo exacto dependencias verificadas; P04 P01+P02; P05 P01+P02+P03. Cwd independiente; no ampliación dinámica. Cargas mínimas inocuas, sin adaptador ni credenciales, usuario ordinario, sin red ni escritura externa ni acceso repo ni ejecución arbitraria; comprobar perímetro de cada perfil antes de lanzamiento, STOP ante violación, error instrumental, identidad/perfil incorrecto o ambigüedad no clasificable. SIGABRT en carga mínima permite siguiente contraste independiente; dependencia no resuelta omite variantes afectadas; presupuesto agotado conserva evidencia. Un job macos-15-intel cinco minutos, instrumento cuatro minutos, presupuesto monotónico 210s: preparación 15, inventario 45, controles 30, contrastes 60, confirmación 40, reserva 20; omitir opcionales antes de consumir reserva. PASS CAUSAL solo contraste reversible reproducible de factor único, evidencia parcial si fase/configuración viable sin atribución, FAIL si incumplimiento o ausencia de evidencia útil. H05 alternativo no aísla versión de instalación; no atribuir causalidad específica sin control. Custodia aprobada: artefactos Actions 7 días; manifiestos/hash, JSON, perfiles y ZIP original verificado en registro permanente GitHub, logs según relevancia; revisión de sensibilidad previa a publicación en repo público, no publicar originales sensibles, registrar limitaciones. Recuperar DIAG-002 antes de expiración; custodia efectiva aún pendiente. Preparación local Codex Cloud Solo yo autorizada, sin commit técnico, push, ejecución hospedada, main, despliegue o ampliación de permisos. Preservar históricos y componentes aceptados; proponer lista cerrada de archivos y entregar parche íntegro, hashes, árbol y pruebas para revisión independiente. Activación única posterior exige autorización expresa.


**2026-12-09 · DEC-DIAG-003-01 — Excepciones históricas controladas, aprobadas expresamente por Dirección.** Resuelve STOP previo a modificación de archivos comunicado por Codex en base cffe6afc6fe2499b99bb7d2d5eb388a1c5a600d9. Fuente histórica verificada: web/feedback-poc/macos-sandbox.sh en dicha base. P00 conserva exactamente las reglas históricas, con sustitución controlada de rutas del runtime y perímetro; P01–P05 heredan exclusivamente las dos excepciones históricas: (allow file-read-metadata) sin restricción de ruta y escritura en el literal /dev/null. Se admite potencial acceso a metadatos externos, incluidos los del repositorio, pero se prohíbe su exploración deliberada ajena al diagnóstico y la lectura del contenido del repositorio. Escritura externa prohibida salvo /dev/null. Cargas mínimas confiables previamente revisadas; sin red, ejecución arbitraria, credenciales ni adaptador. No añadir otros permisos fuera de los contrastes ya aprobados. La validación estática acredita conformidad con el perímetro experimental excepcional, no confinamiento operativo. No trasladar automáticamente excepciones al perfil operativo futuro; S01–S13 y acreditación de seguridad siguen pendientes. Esta decisión sustituye exclusivamente las prohibiciones absolutas de metadatos externos y escritura en /dev/null del diseño DIAG-003 aprobado; todos los demás requisitos, matriz, presupuesto, custodia y STOP permanecen vigentes. Autorizada continuación de implementación y validación local Codex Cloud, sin commit técnico, push, ejecución hospedada, main, despliegue ni ampliación adicional de permisos.


**2026-12-09 · PT0-FEEDBACK-DIAG-003 — Correcciones C01–C07 autorizadas por Dirección.** Base cffe6afc6fe2499b99bb7d2d5eb388a1c5a600d9, rama web/pt0-feedback-poc. Candidato inicial reportado: árbol a922b384797885d0fe6e2c63622305507b4aeac6, parche SHA256 3de71d39e35250e8e599640bdba79e6ef9ae4e58e452235e2b5c1cf9964ca4ed, 31419 bytes, 611 líneas, seis archivos nuevos; regresión 26/27 (B12 falla también en base limpia según Codex), instrumento 28/28 reportado. No apto para activación. C01 actualizar exclusivamente PRESERVATION_BASE de 7052a8cd66058cd047e8372d0019e4bd9d70b843 a cffe6afc6fe2499b99bb7d2d5eb388a1c5a600d9 en test_jobs.py, preservar BASE, lógica B12 y rutas protegidas. C02 delimitar atribución al escenario mínimo E02 realmente contrastado, documentar diferencias de carga/cwd/env respecto a A03 y no atribuir automáticamente aborto histórico. C03 cubrir importaciones nativas relevantes del inventario individualmente, con omisiones justificadas. C04 ruta específica de agotamiento temporal, conservar evidencia y dictamen parcial, NOT RUN motivados, reserva 20s; no ocultar errores reales. C05 priorizar E10 retirada/restitución tras identificar contraste válido, antes de E08/E09 secundarios. C06 resolver dependencias por variante, distinguir archivos verificados, evidencia de caché del sistema y UNRESOLVED; no conceder permisos a rutas no verificadas ni omitir dependencias necesarias. C07 ampliar pruebas de coordinación simulada integral: continuación SIGABRT, STOP, presupuesto, omisiones, perfiles, confirmación reversible e inconsistencias, custodia parcial. Mantener DEC-DIAG-003-01, matriz, presupuesto, seguridad, custodia y plantilla inactiva; preservar históricos. Alcance previsto seis archivos nuevos del candidato y modificación puntual test_jobs.py; STOP ante necesidad de ampliar alcance. Entregar parche íntegro acumulado respecto a base, preferentemente fichero o gzip/Base64 completo, SHA256, bytes, líneas, árbol, pruebas y estado local/remoto. Autorización solo implementación y validación local Codex Cloud; sin commit técnico, push, ejecución hospedada, main, despliegue ni ampliación de permisos. Revisión independiente y autorización de activación posteriores.


**2026-12-09 · RA04 — Decisión arquitectónica aprobada por Dirección.** Codex Cloud permanece como ingeniería principal; GitHub Actions Ubuntu 24.04 para los cuatro jobs; Codex CLI (codex exec) con Landlock nativo soportado como primera alternativa candidata para J02, condicionada a acreditación efectiva. Agente en copia aislada autorizada, devuelve diagnóstico y parche; integrador determinista independiente, revalidación existente y aceptación humana. Reutilizar C01–C03 y C05–C08 sujetos a compatibilidad; sustituir C04 si Linux se acredita. DIAG-003 suspendido por revisión arquitectónica, preservar candidato, históricos y evidencias; no activar ni continuar correcciones. Mantener AppArmor sin relajación global, agente sin sudo ni credenciales Git de escritura, protección API, perímetro de archivos y red, pruebas/coordinador protegidos, límites y SHA. Viabilidad inicial V01–V08: versión fijada, Landlock efectivo, AppArmor intacto, ausencia de sudo, escritura confinada, protección de archivos/credenciales, red de comandos restringida, ejecución no interactiva. Un paquete acotado, una ejecución hospedada inicial máximo 10 min, cero API; si falla, evaluar Bubblewrap con perfil AppArmor específico, sin cadena indefinida de diagnósticos. RA05 diseño de PoC mínima autorizado; implementación y ejecución hospedada requieren autorización separada. No main, publicación, credenciales nuevas ni consumo API. Custodia histórica pendiente de completar.
