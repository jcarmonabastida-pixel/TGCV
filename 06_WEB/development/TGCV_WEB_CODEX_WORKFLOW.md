# TGCV — Procedimiento de desarrollo con Codex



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

### 6.1 Validación y realimentación humana

Arquitectura B (DEC-PT0-CLOUD-004): Codex Cloud realiza ingeniería y corrección; GitHub es fuente de verdad; GitHub Actions ejecuta las pruebas de navegador autorizadas; la realimentación es humana. Chrome gestionado es apoyo opcional, no sustituye Playwright. Sin API correctiva ni circuito autónomo activo. PT0 pendiente de aceptación; F1 requiere autorización expresa.

1. Fijar paquete, SHA candidato, workflow y alcance autorizados.
2. Codex Cloud ejecuta validación técnica y prepara pruebas; registrar resultados.
3. Dirección autoriza ejecución Actions aplicable; verificar permisos, disparadores y coste.
4. Recuperar run, intento, SHA, informes y artefactos; verificar identidad, integridad, cobertura y exclusiones.
5. Trasladar fallos a Codex Cloud mediante relevo humano; corregir dentro del alcance y solicitar revalidación autorizada.
6. Revisar resultados, aceptar y consolidar en GitHub con relectura remota. No confundir aceptación con publicación.

### 6.2 Navegadores

PoC del 11-12: validación técnica PASS y 8/8 unitarias; 0/3 motores Playwright navegables con controles exigidos; Chrome gestionado 6/6 fixture funcional/responsive/axe, sin integración runner acreditada. Logs temporales no custodiados independientemente. [Informe](work-packages/PT0/PT0-CLOUD-NATIVE-POC-001-RESULT.md). Acreditación histórica Actions: 330 E2E, 51 axe, 0 fallos, 42 exclusiones justificadas; no equivale a cobertura actual.

PT0-TRANS-05: verificar workflow permanente y referencia acreditada, disparadores/permisos, cobertura E2E y axe actual, procedimiento humano, instrucciones y 14 documentos; registrar carencias y resolver o someter a decisión explícita. No exigir J04/R03 ni API para F1. No iniciar F1 automáticamente.

Los contratos, autorizaciones, diagramas y evidencias anteriores se conservan íntegros en la [revisión histórica fijada](https://github.com/jcarmonabastida-pixel/TGCV/tree/5d9a16621051713ff03aea01916eb1546330dd19/06_WEB/development). No son instrucciones vigentes ni autorizaciones nuevas. R03 abierta; C01–C04 STOP; circuito congelado.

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
