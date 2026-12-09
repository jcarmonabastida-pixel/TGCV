# TGCV — Procedimiento de desarrollo con Codex

## Estado operativo de realimentación — LINUX-002 (2026-12-09)

RA04–RA06 vigentes. Etapa A: H.1 PASS sintético (R04, [run 48321191416](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48321191416), 18/18 controles, candidato `e3c9c84cf36f3b2bbe73bc4a0bdc3cca0d70928f`); Codex CLI 0.175.0, Bubblewrap de distribución y perfil AppArmor específico, sin relajación global. H.2 custodia permanente verificada en [TGCV-Evidence](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/tree/ac339be1285b0f6cba9ff8d579fdb6beb8222c10/06_WEB/PT0/PT0-FEEDBACK-LINUX-002). H.4 pendiente. B requiere autorización propia para cuatro jobs Ubuntu sin API; C requiere acreditar P01–P08, inferencia API y escritura remota restringida. DIAG-003 suspendido; custodia del parche anterior no verificada. PT0 abierto, F1 no autorizado. Consultar Plan Maestro y Development Progress para continuidad; ninguna autorización histórica se reactiva.

### Antecedente histórico: bloqueo inicial de checkout (superado para LINUX-002; no ejecutar)

RA04–RA06 permanecen aprobados. Agente auxiliar objetivo: Codex CLI no interactivo con Bubblewrap y perfil AppArmor específico, en runner Ubuntu 24.04; Landlock heredado descartado. Resultado LINUX-002: **viabilidad documental favorable, preparación del candidato BLOCKED por checkout incorrecto**. Codex encontró checkout limpio en rama `work`/SHA `6d0c02b02fd1095ed309533a5798d76f0b5fa88e`, mientras rama autorizada remota `web/pt0-feedback-poc` apunta a `cffe6afc6fe2499b99bb7d2d5eb388a1c5a600d9`. `web/AGENTS.md` requiere verificar rama antes de operar. Sin archivos de LINUX-002, commit, push, Actions ni API. V01/V08 parciales locales, V02–V07 NOT RUN; ninguna prueba hospedada ni sandbox acreditados. DIAG-003 suspendido; custodia del parche anterior en sesión Cloud actual NO VERIFICADA. Proseguir solo con checkout limpio y switch seguro a rama técnica exacta; no ejecutar reset/clean/stash ni eliminar otros trabajos. Si faltan archivos históricos, registrar custodia como pendiente, sin reconstrucción inventada. Preparación permitida limitada a dos nuevos archivos `web/feedback-poc/linux/probe.sh` y `web/feedback-poc/linux/workflow.yml` (workflow inactivo). Una ejecución hospedada eventual requerirá autorización específica y límites RA05: 1 run, 1 job Ubuntu24.04, máximo10min, cero API, solo lectura y AppArmor global intacto. Los párrafos anteriores sobre macOS, Landlock y autorizaciones consumidas son históricos, no sustituyen este estado.


## Modelo vigente de realimentación — RA04–RA06 (2026-12-09)

Antecedente RA04–RA05, anterior al resultado LINUX-001 y sustituido en la selección tecnológica por la acreditación de LINUX-002 indicada en el estado operativo anterior. Codex Cloud conserva ingeniería principal; GitHub Actions Ubuntu 24.04 ejecuta J01 validación, J02 agente auxiliar Codex CLI con Landlock inicialmente candidato, J03 integración determinista y J04 revalidación. J02 recibe copia aislada autorizada y devuelve diagnóstico/parche; sin sudo ni credenciales Git de escritura. Mantener AppArmor global intacto, protección de credenciales API, red y archivos, pruebas/coordinador protegidos, control SHA, alcance, límites, deduplicación y aceptación humana. Reutilizar C01–C03/C05–C08 sujetos a compatibilidad; sustituir C04 si se acredita Linux. Modalidad manual Run workflow permanece vigente; autonomía no acreditada ni activada por defecto.

### Plan operativo 4B aprobado inicialmente (antecedente técnico, selección de Landlock superada)
- A — PT0-FEEDBACK-LINUX-001: viabilidad, un job Ubuntu 24.04, una ejecución hospedada máxima 10 min, cero API, contents:read, checkout sin credenciales persistentes, sin reintentos. V01 versión fijada; V02 Landlock efectivo; V03 AppArmor global intacto; V04 elevación denegada; V05 escritura autorizada permitida y exterior denegada; V06 archivos protegidos y credenciales ficticias inaccesibles según perímetro; V07 red de comandos restringida; V08 compatibilidad no interactiva hasta donde permita prueba sin API. Usar mecanismo oficial de prueba de la versión elegida, sin sandbox propio. Distinguir cobertura de Landlock y controles complementarios; ausencia de credenciales reales no acredita protección de API real. PASS solo con evidencia efectiva de controles obligatorios; compatibilidad real con inferencia pendiente de C. Si mecanismo no disponible o control no acreditable, BLOCKED; no simular PASS. Si falla, evaluar Bubblewrap con perfil AppArmor específico, sin cadena diagnóstica ni relajación global.
- B — realimentación sintética distribuida: cuatro jobs Ubuntu, defecto controlado, FAIL, transferencia, corrección determinista, integración, nuevo SHA, revalidación PASS; sin API. Reutilizar B01–B12 adaptando B04/B05 a Linux; distinguir integración Git local de escritura remota acreditada.
- C — realimentación real: sustituir adaptador por Codex CLI, acreditar P01–P08, protección efectiva de API y red, límites y escritura remota restringida antes de operación autónoma. Consumo y ejecución requieren autorización expresa separada.
- Cada etapa exige revisión y aceptación antes de avanzar. PT0 abierto; F1 no autorizado. DIAG-003 suspendido, sin activación ni nuevas correcciones; conservar candidato local, parches e históricos RO-001/DIAG-001/DIAG-002. Custodia permanente pendiente, artefactos siete días, revisión de sensibilidad antes de publicación.

### Siguiente paquete: preparación local A
Codex Cloud TGCV Web Solo yo, rama web/pt0-feedback-poc, base cffe6afc6fe2499b99bb7d2d5eb388a1c5a600d9. Preservar candidato DIAG-003 fuera del nuevo diff; no borrar trabajo sin copia verificada. Verificar fuente oficial y versión exacta CLI, mecanismo de sandbox sin API, perímetro y controles; STOP si no soportado. Proponer lista cerrada de archivos nuevos bajo web/feedback-poc/linux/ y plantilla inactiva fuera de .github/workflows; no modificar históricos ni componentes aceptados. Pruebas sintéticas inocuas, manifiesto SHA256, resultados individuales PASS/FAIL/BLOCKED/NOT RUN, evidencia de identidad y configuración antes/después, sin secretos. Regresión existente, distinguir B12 histórico si falla; no modificarlo sin autorización. Entregar parche íntegro, hash, bytes, líneas, árbol previsto, estado local/remoto e índice real vacío. Dirección autoriza diseño y preparación del encargo; ejecución local por lanzamiento expreso de Codex, sin commit técnico, push, Actions, API, main, publicación ni ampliación de permisos. Activación hospedada requiere revisión independiente y autorización separada.

Las especificaciones macOS, autorizaciones consumidas y secuencias 4B anteriores conservadas a continuación son antecedentes históricos, no instrucciones vigentes. RA04–RA06 sustituyen exclusivamente la selección tecnológica y secuencia operativa de realimentación; restantes restricciones y contratos siguen vigentes.


## Índice

- [1. Entorno y responsabilidades](#1-entorno-y-responsabilidades)
- [2. Instrucciones y fuentes](#2-instrucciones-y-fuentes)
- [3. Ramas](#3-ramas)
- [4. Ciclo obligatorio de cada paquete](#4-ciclo-obligatorio-de-cada-paquete)
- [5. Ficha operativa y responsabilidades](#5-ficha-operativa-y-responsabilidades)
- [6. Arquitectura de instrucciones y autonomía](#6-arquitectura-de-instrucciones-y-autonomía)
- [7. Instrucciones permanentes de los agentes](#7-instrucciones-permanentes-de-los-agentes)
- [Anexo A. Antecedentes técnicos de preparación](#anexo-a-antecedentes-técnicos-de-preparación)
- [Anexo B. Antecedente de consolidación PT0.5.5](#anexo-b-antecedente-de-consolidación-pt055)

Definir el procedimiento ejecutable de cada paquete autorizado, desde su preparación hasta su cierre, conforme al Plan Maestro.

## 1. Entorno y responsabilidades

Codex Cloud es el entorno principal de ejecución. Reutilizar el checkout autorizado del repositorio, proyecto web/, sin worktree adicional salvo petición expresa. Technical Baseline define los controles de entorno, versiones, instalación y aislamiento. La dirección autoriza y acepta; ChatGPT especifica y supervisa; Codex Cloud ejecuta; GitHub conserva el estado; Actions ejecuta pruebas de navegador cuando sean aplicables y, tras acreditación y autorización específica, realimentación autónoma conforme a RA04–RA06. El equipo local se reserva para respaldo y tareas auxiliares expresamente autorizadas.

### 1.1 Aplicación al modelo operativo

<a id="aplicación-al-modelo-operativo"></a>

El entorno local se utiliza exclusivamente como respaldo o recurso auxiliar cuando sea estrictamente necesario, con autorización expresa, alcance mínimo y registro del resultado en GitHub. No es requisito ordinario de ejecución ni de aceptación.



El modelo operativo de TGCV Web es híbrido Cloud-first (DEC-PT0-CLOUD-003). El paquete autorizado es la unidad de trabajo. PT0 comprende la preparación y acreditación del entorno; el diagnóstico inicial y el desarrollo F1 requieren cierre PT0 y autorización expresa. No se amplía EXEC-004 ni se autoriza publicación o escritura técnica por esta definición.

El paquete autorizado es la unidad de trabajo, independiente de dispositivo y sesión. Ciclo: (1) ChatGPT prepara objetivo, alcance, exclusiones, fuentes con referencias Git, dependencias, entregables y criterios; (2) dirección autoriza el paquete; (3) GitHub proporciona base consolidada y rama específica, nunca main; (4) Codex Cloud implementa, prueba y corrige autónomamente dentro del alcance; (5) GitHub Actions ejecuta Playwright y axe-core sobre el candidato autorizado cuando sean aplicables; (6) ChatGPT y dirección revisan resultados técnicos, funcionales, visuales, editoriales y científicos; (7) consolidación Git autorizada, verificación remota, actualización de maestros y cierre. No presumir contexto compartido entre agentes: persistir ficha, decisiones, resultados y referencias. Cada avance exige actualizar los maestros afectados y verificar su relectura remota antes del siguiente bloque. Para Actions, aplicar el contrato canónico del [Master Plan §7.7](TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md#77-workflow-auxiliar-de-pruebas-de-navegador): ficha y SHA autorizados, alcance de navegador, revisión de resultados y custodia; Codex diagnostica y corrige dentro del alcance, sin autorización automática de reejecución. Autorizaciones de implementación, commit/push/integración y publicación son independientes. Supervisar por hitos, no por comandos.

Repositorio público verificado mediante metadatos GitHub: cualquier push puede exponer contenido. Mantener visibilidad existente; entorno Solo yo, red pública general deshabilitada, dominios de paquetes habilitados únicamente según necesidad autorizada, SSH deshabilitado, sin secretos ni puertos públicos. No equiparar instrucciones con controles efectivos. Sustituir perfiles CLI por capacidades remotas verificadas: auditoría de solo lectura y desarrollo limitado al paquete, aislamiento, mínimo privilegio, credenciales gestionadas sin exposición, operaciones Git supervisadas. No ampliar permisos automáticamente. Preview HTTP privada pendiente de verificar antes de uso. Material restringido requiere destino remoto autorizado separado; no crear repositorio ni cambiar visibilidad sin aprobación.

Entorno TGCV guardado según confirmación de dirección; configuración reportada por Codex, no validada independientemente: checkout /workspace/TGCV/web, referencia inspeccionada f895fb96157bc099631be00e564d44fd72e9baef; selector aún mostraba main, habilidad de inicio configurada, script de instalación pendiente. Seleccionar strategy/tgcv-web-master antes de operar, verificar estado/upstream/divergencia, preservar cambios; no resetear ni crear worktree salvo petición expresa. Node 22.23.5, npm 10.9.9, lockfile vigente, npm ci --engine-strict --strict-peer-deps --include=optional y npm run validate tras autorización; comprobar Chromium, Firefox, WebKit y bibliotecas compatibles, E2E puerto 4322, preview privada a verificar. No instalar nuevas dependencias ni cambiar versiones del proyecto. Suite web/tests/a11y ausente en revisión inspeccionada: trasladar de forma segura antes de acreditar accesibilidad. No dejar procesos activos en PT0.

Seguridad proporcional al riesgo como principio rector SP1–SP4; conservar sandbox Chromium obligatorio, protecciones predeterminadas de Firefox/WebKit, runner efímero, SHA autorizado, permisos mínimos, sin credenciales persistentes ni relajación global de AppArmor. Revisar amenazas ante cambios de alcance, contenido no confiable o actualización de navegador; no reducir controles sin decisión expresa.

Workflow manual `.github/workflows/tgcv-web-browser-validation.yml` (blob 29a1e220082fc8131916c68f241b215b72f16c30) obtiene candidato, instala lockfile y navegadores con `--with-deps --no-shell chromium firefox webkit`, prepara Chromium mediante `.github/scripts/tgcv-chromium-sandbox.sh` del candidato y ejecuta suites con `setpriv --no-new-privs`. El script selecciona primera cadena protegida de /opt, /usr/local/lib, /var/lib; rechaza permisos inseguros, verifica ZIP y ELF fijados, instala perfil AppArmor temporal de ruta exacta y retira perfil y staging incluso ante fallo gestionado. Chromium 159.0.8154.6/revisión 1255; actualizar hashes y revisar al cambiar Playwright. No usar fallback sin sandbox. C03.4 observó /opt 0777 y /usr/local/lib protegido. La sonda `.github/scripts/tgcv-chromium-probe.mjs` acredita aislamiento efectivo cuando se requiera recalificación; full no repite la sonda.

El ejecutor auxiliar de navegador está acreditado; hasta acreditar 4B, realimentación manual y autorización de cada nueva ejecución. El diseño 4B aprobado prevé coordinador acotado TGCV Web Feedback, agente Codex CLI en Ubuntu con Bubblewrap de distribución y perfil AppArmor específico conforme a RA04–RA06; etapa A acreditada, B y C pendientes, jobs separados y control determinista del parche; modalidad autónoma solo por ficha autorizada. Aplicar contrato del Plan Maestro §7.7; conservar Run workflow manual. No activar credenciales ni consumo sin autorización. C03.4 (run 48132749450) acredita sandbox efectivo mediante perfil específico, UID ordinario, PID anidado y seccomp; C03.5 (run 48134895690, job 147720644781) acredita full: 330/369 E2E y 51/54 a11y PASS, cero FAIL, 42 exclusiones justificadas (F18–F26 escritorio, F33–F34 tableta/móvil, A04 escritorio); A04 6/6 PASS. Candidato 8314cbf205619f75f4a2222a5835eefdd1cbdcff; workflow main 6d0c02b02fd1095ed309533a5798d76f0b5fa88e. Informes 16201093024 y 16200448566, retención siete días; metadatos y logs verificados, ZIP no inspeccionados. Véase Development Progress.

Los procedimientos CLI, perfiles TOML y localhost descritos posteriormente son exclusivamente referencias históricas o de recuperación excepcional. El entorno local se utiliza exclusivamente como respaldo o recurso auxiliar cuando sea estrictamente necesario, con autorización expresa, alcance mínimo y registro del resultado en GitHub. No es requisito ordinario de ejecución ni de aceptación. Las referencias completas de AGENTS se mantienen sincronizadas con los archivos activos mediante la sección normativa cloud-first.


## 2. Instrucciones y fuentes

| Nivel | Persistencia | Función |
| --- | --- | --- |
| AGENTS.md raíz | Permanente | Principios generales TGCV y reglas del repositorio |
| web/AGENTS.md | Permanente | Arquitectura web, diseño y desarrollo Astro |
| Prompt de cada paquete | Temporal | Objetivo, alcance y criterios de aceptación |

No concentrar todo el conocimiento en un único prompt. Utilizar el mapa de fuentes autorizadas para recuperar documentación necesaria por tarea. Las instrucciones generales deben exigir GitHub como fuente de verdad, prohibir trabajo directo sobre main, respetar documentación científica y decisiones aprobadas, identificar fuentes vigentes, no usar históricos como especificaciones normativas y no modificar archivos fuera del alcance autorizado.


Versionar las instrucciones permanentes en AGENTS.md en la raíz del repositorio. Codex debe leerlas junto con las instrucciones específicas de web/, los documentos maestros, el código existente y la especificación del paquete antes de actuar. El prompt inicial establece el contexto y solicita el análisis del repositorio. Las instrucciones particulares de cada paquete delimitan el trabajo autorizado.

### 2.1 Aplicación de las instrucciones permanentes

Los textos completos en inglés incluidos en este documento son las referencias autocontenidas aceptadas de AGENTS.md raíz y web/AGENTS.md, incorporadas en sus rutas efectivas en la rama CD1 durante CD1.4. CD1.5 y CD1.6 cerrados; integración y sincronización verificadas según Development Progress. PT0.7 conserva el cierre definitivo de F0. El mapa de fuentes autorizadas, el registro de artefactos, la guía de fuentes locales y Technical Baseline conservan los inventarios y procedimientos detallados. El web/AGENTS.md anterior fue revisado y sus instrucciones válidas integradas antes de sustituirlo.

### 2.2 Procedimiento de seguridad y transición entre perfiles

Antes de iniciar una sesión, comprobar que el perfil correspondiente ha superado las pruebas de aislamiento de Technical Baseline 7.3. Usar tgcv-audit para diagnóstico, tgcv-dev para implementación autorizada y consolidación Git supervisada separadamente. Los TOML completos, creación local, permisos 600 y pruebas de lectura, escritura y red están en Technical Baseline. La matriz objetivo de fuentes se encuentra en web/AGENTS.md incorporado en CD1.4, en su texto de referencia en este documento y en el mapa autorizado; los perfiles iniciales no habilitan fuentes externas. Registrar cualquier ampliación aprobada y repetir las pruebas antes de utilizarla. Al estado histórico de página 73, PT0.5.3 cerrado: ambos perfiles validados en sesiones exec, escritura audit denegada directamente, escritura dev confirmada, limpieza y Git 0/0 respecto a upstream local. En exec no interactivo se rechazan solicitudes de aprobación; utilizar TUI para revisión humana de solicitudes excepcionales, sin cambiar política ni activar revisión automática. Mantener respaldo original y configurar fuentes externas selectivamente cuando proceda.

### 2.3 Procedimiento de integración editorial continua

1. Identificar capítulos nuevos o actualizados en la rama editorial.
2. Comprobar su estado de aprobación.
3. Recuperar los contenidos y recursos asociados a una referencia Git concreta.
4. Adaptar automáticamente rutas, referencias, metadatos y formatos técnicos cuando sea necesario.
5. Actualizar la navegación y los índices de Starlight.
6. Validar que no se ha alterado el contenido editorial aprobado.
7. Generar un informe de cambios y solicitar aceptación antes de consolidar.

Evaluar la PoC existente antes de seleccionar el mecanismo de sincronización. Las reglas permanentes completas están en web/AGENTS.md, sección 8.

## 3. Ramas

### 3.1 Control de inicio

La configuración de inicio se conserva en [startup-skill.md](cloud/startup-skill.md) y el script provisional de diagnóstico en [setup.sh](cloud/setup.sh). Son copias versionadas de la configuración guardada por dirección, no evidencia de ejecución.

Aplicar el [procedimiento de inicio del Plan Maestro](TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md#75-procedimiento-de-inicio-y-selección-efectiva-de-rama). El inicio explícito mediante la ficha autorizada es suficiente; la activación automática de la habilidad y la observación del orden de arranque no son requisitos de aceptación. Antes de instalar o ejecutar, Codex debe verificar repositorio, rama, SHA, integridad, fuentes y alcance; si no puede hacerlo, detenerse. El script provisional no instala dependencias. La autonomía exigida comienza con la recepción del paquete: implementar, probar, diagnosticar, corregir dentro de alcance y entregar evidencias sin supervisión comando a comando. Priorizar código del Playground y demostrador integrado, pruebas funcionales, responsive, visuales, accesibilidad (Playwright/axe-core) y calidad técnica. La aceptación humana y científica y las autorizaciones de consolidación y publicación siguen separadas. No usar `git switch --track` con refspec limitado; verificar SHA y comparar directamente con referencia remota recuperada cuando no exista upstream.

La rama de integración web es strategy/tgcv-web-master. No trabajar sobre main ni integrarla sin decisión expresa.

Líneas de trabajo propuestas:
- web/sp1-navigation
- web/sp2-starlight-content
- web/sp3-scientific-evidence
- web/sp4-interactive-experiences

Cuando el alcance sea grande, crear ramas de paquete de menor duración; por ejemplo web/sp1-shared-layout, web/sp1-explora, web/sp1-investiga, web/sp1-aprende, web/sp1-experimenta y web/sp1-conecta. No crear todas anticipadamente. Cada rama debe partir del último estado consolidado al iniciar el paquete. Evitar ramas divergentes prolongadas y cambios masivos que mezclen trabajos independientes.

## 4. Ciclo obligatorio de cada paquete

1. ChatGPT prepara la ficha del paquete, fuentes Git, dependencias, alcance, exclusiones, entregables y controles.
2. Dirección autoriza expresamente el paquete y sus límites.
3. GitHub fija la base consolidada y la rama autorizada; comprobar checkout y preservar cambios, nunca trabajar en main.
4. Codex Cloud ejecuta, prueba y corrige dentro del alcance; detiene cualquier ampliación no autorizada.
5. Cuando proceda, GitHub Actions ejecuta las pruebas de navegador de la referencia candidata autorizada; conserva informes estándar.
6. ChatGPT y dirección revisan resultados técnicos, funcionales, visuales, editoriales y científicos aplicables, con preview privada verificada cuando proceda; dirección acepta expresamente.
7. Consolidar en GitHub bajo autorización independiente, verificar contenido y referencia remotos, actualizar maestros y cerrar el paquete. Publicación requiere autorización separada.

Persistir incrementalmente las decisiones y resultados, comprobar la escritura remota y no declarar cierre si falta evidencia o aceptación. Las correcciones dentro del alcance regresan a los pasos 4–6. El cierre de un paquete no autoriza el siguiente.

## 5. Ficha operativa y responsabilidades

<a id="ficha-operativa-y-responsabilidades"></a>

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

| Responsable | Función |
|---|---|
| Dirección | Decisiones estratégicas, científicas, editoriales y aceptación de resultados |
| ChatGPT | Preparación de paquetes, análisis de decisiones, revisión de resultados y seguimiento del plan maestro |
| Codex Cloud | Inspección, implementación, pruebas y correcciones dentro del paquete autorizado |
| GitHub Actions | Ejecución auxiliar de Playwright y axe-core sobre la referencia candidata |
| GitHub | Documentación, código, decisiones, trazabilidad y continuidad del proyecto |

Las sesiones de Codex deben poder ser independientes sin perder el contexto esencial.

## 6. Arquitectura de instrucciones y autonomía

<a id="arquitectura-de-instrucciones-y-autonomía"></a>

Nivel 1: AGENTS.md raíz, gobernanza, integridad científica, Git, permisos, fuentes y restricciones generales. Nivel 2: web/AGENTS.md, Astro, Starlight, diseño, idiomas, accesibilidad y validación. Nivel 3: ficha operativa por paquete, objetivos, alcance, fuentes concretas, entregables y aceptación. Mantener instrucciones permanentes relativamente compactas y estables; no introducir todo el plan maestro en AGENTS.md. Inglés técnico para ambos archivos, español para planificación y seguimiento.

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

### Actualización operativa PT0.5.5 — 2026-12-06

Estado vigente: validación integrada `npm run validate` 5/5, ocho pruebas unitarias, modo interactivo confirmado por el usuario, regresión de artefactos sin diferencias y revisión de configuraciones e inventario favorables. Reglas permanentes de validación actualizadas en web/AGENTS.md (commit 75772318). Pendiente consolidación técnica supervisada; no autoriza otros paquetes ni ejecución del Initial Prompt. Consultar Technical Baseline y Development Progress para los controles y restricciones vigentes.

## 7. Instrucciones permanentes de los agentes

<a id="instrucciones-permanentes-de-los-agentes"></a>

Las únicas instrucciones normativas son [AGENTS.md raíz](../../AGENTS.md) y [web/AGENTS.md](../../web/AGENTS.md), en la referencia Git autorizada. Leer ambos antes de trabajar. No mantener copias paralelas: las reglas permanentes se modifican en sus archivos canónicos; las autorizaciones temporales, versiones de entorno y estados se consultan en Work Packages, Technical Baseline y Development Progress. Las versiones anteriores permanecen recuperables mediante el historial Git.

## Anexo A. Antecedentes técnicos de preparación

<a id="anexo--antecedentes-técnicos-de-preparación"></a>

### PT0.5.6.4 — Resultado técnico verificado, consolidación pendiente (2026-12-06)

PT0.5.6.4: infraestructura Playwright/axe instalada localmente y verificada; consultar Technical Baseline y Work Packages para procedimiento y restricciones. No ejecutar sudo sin autorización específica ni descargar navegadores con --with-deps sin autorización. Mantener npm run validate estricto; scripts test:e2e y test:a11y aún pendientes. Arranque headless 3/3 y regresión 5/5 acreditados por salida local; no sustituye pruebas funcionales ni accesibilidad. Consolidación técnica pendiente de autorización.


### PT0.5.6.4 — Consolidación y cierre (2026-12-06)

Dirección autorizó expresamente commit/push y sincronización. Commit técnico e710bbc7ef531e45f2dfb67fae8af93d1249311b verificado directamente en GitHub: únicamente web/package.json y web/package-lock.json, 75 inserciones según salida local y diff remoto, dos devDependencies exactas y cinco registros nuevos; sin cambios de scripts ni versiones previas. Rebase sin conflictos, hashes 2/2, árbol limpio y divergencia 0/0 en el checkpoint técnico aportado. PT0.5.6.4 cerrado técnicamente; PT0.5.6 4/8 (50 %), PT0.5 5/8 (62,5 %). Siguiente .5 configuración, previa sincronización de estos cierres documentales. No se acredita aún prueba Home, axe ni operacionalización integral.


### PT0.5.6.5 — Configuración aprobada (2026-12-06)

Dirección aprueba arquitectura y secuencia PT0.5.6.5: tests/e2e y tests/a11y separados de Vitest; configuración compartida playwright.config.ts; matriz Chromium, Firefox y WebKit × escritorio 1440×900, tableta 768×1024, móvil 390×844 CSS px (9 combinaciones). Servidor gestionado por Playwright independiente del habitual; headless, ejecución serial inicial, cero reintentos, capturas y trazas en fallo, informes terminal y HTML local, artefactos excluidos de Git. Objetivo WCAG 2.2 AA sin certificación integral. Mantener npm run validate sin cambios; añadir test:e2e y test:a11y; evitar descubrimiento cruzado Vitest/Playwright. Sin referencias visuales permanentes hasta PT0.6. Secuencia: aprobación, configuración Playwright, separación de ámbitos, exclusiones, scripts, verificación y consolidación autorizada. Estado aprobado, no implementado.


### PT0.5.6.5 — Paso 2: configuración local (2026-12-06)

Configuración local Playwright creada: servidor preview de producción independiente en loopback 4322, build previo, sin reutilización, timeout servidor 120 s y prueba 30 s, forbidOnly. No iniciar servidor habitual para estas pruebas. ESLint/Prettier PASS; ejecución efectiva y consolidación pendientes. Consultar Technical Baseline.


### PT0.5.6.5 — Paso 3: separación de ámbitos (2026-12-06)

Mantener exclusiones predeterminadas Vitest mediante configDefaults.exclude y excluir tests/e2e/** y tests/a11y/**; Playwright reservado a ambos directorios. Configuración local verificada estáticamente y regresión unitaria 8/8; no afirmar aislamiento efectivo hasta pruebas reales.


### PT0.5.6.5 — Paso 4: exclusiones de artefactos (2026-12-06)

No versionar playwright-report/ ni test-results/. Ambos excluidos de Git, ESLint y Prettier; configuración local verificada, pendiente commit. Mantener fuentes de pruebas versionadas.


### PT0.5.6.5 — Paso 5: scripts npm (2026-12-06)

Scripts locales configurados: npm run test:e2e (playwright test tests/e2e/) y npm run test:a11y (playwright test tests/a11y/). Mantener validate existente. No usar pass-with-no-tests ni pruebas artificiales para declarar PASS. Ejecución real pendiente.


### PT0.5.6.5 — Control 6.3 y cierre de verificación (2026-12-06)

Control 6.3: salida local Astro Preview 7.4.14 listo en 84 ms, loopback 4322, HTTP 200; Chromium 159.0.8154.6, Firefox 159.0 y WebKit 27.2 conectividad HTTP 200 3/3 PASS. Cierre y liberación de puerto PASS, diff --check PASS, cuatro archivos técnicos previstos. Paso 6 cerrado: regresión integrada 5/5, reconocimiento proyectos 9/9, conectividad 3/3. PT0.5.6.5 6/7 (85,7 %); siguiente consolidación técnica y documental previa autorización de commit/push. No acredita gestión automática del servidor por Playwright, ejecución de matriz, aislamiento efectivo con pruebas reales, aceptación funcional, visual ni accesibilidad. Estos controles quedan pendientes en actividades correspondientes.


### PT0.5.6.5 — Consolidación técnica

Configuración técnica consolidada en e2c4b68b2745c6893740cb6082d2aa964fbba0f3, verificado directamente en GitHub: cuatro archivos previstos, scripts separados, validate intacto, matriz de nueve proyectos y exclusiones. Salida local: 55 inserciones/1 eliminación, lockfile intacto, hashes 4/4, rebase sin conflictos, push y divergencia 0/0. Configuración y conectividad verificadas; ejecución real de pruebas, aislamiento efectivo y gestión automática del servidor pendientes de PT0.5.6.6/.7. No acredita aceptación visual ni WCAG. Siguiente sincronización documental antes de iniciar PT0.5.6.6.


### PT0.5.6.6 — 5.3.4: verificación estática completada (2026-12-06)

Resultados locales aportados por dirección: V01–V08 PASS tras resolución de incidencias. Los 183 hints procedían de cuatro JS generados en playwright-report (91+66+14+12). tsconfig.json excluye dist, playwright-report y test-results, preservando strict e include; diff único autorizado, blob local abreviado e055b492a. Astro Check con artefactos presentes: 25 archivos, 0 errores/warnings/hints. ESLint/Prettier PASS, cinco huellas intactas, F38 descubierto 9/9 y matriz 369 (330 aplicables previstas, 39 exclusiones). Descubrimiento --list con reporter HTML configurado regeneró informe temporal (27 archivos ausentes y una huella distinta); copia histórica externa verificada íntegra mediante SHA256SUMS, 6.1 MB informe, 3.9 MB resultados, 40 KB pruebas, tres trazas Firefox. Git diff --check PASS, único archivo versionado modificado web/tsconfig.json y cinco pruebas nuevas. Procedimiento preventivo: para descubrimiento usar --list --reporter=json explícito, guardar salida fuera del repositorio; preservar informes/resultados antes de nuevas ejecuciones y verificar manifiestos. No restaurar informe temporal innecesariamente. 5.3.4 cerrado, 4/7 del control 5.3; siguiente 5.3.5 ejecución específica F38 9/9. Eficacia funcional pendiente, sin commit/push técnico autorizado.

## Anexo B. Antecedente de consolidación PT0.5.5

<a id="anexo--antecedente-de-consolidación-pt055"></a>


PT0.5.5: consolidación técnica verificada en GitHub, commit 2c704ccb7d7da6cd5127b9bd38d9261f2aa55900, rama strategy/tgcv-web-master. 21 archivos (15 modificados, 6 nuevos), 2913 inserciones y 269 eliminaciones. Validación local final aportada por usuario: Astro Check 19 archivos 0/0/0, ESLint y Prettier PASS, Vitest 8/8 (1,51 s), build 9,78 s, dos páginas y Pagefind; advertencias docs/i18n/site conocidas. Push y árbol limpio, divergencia 0/0 según salida local; cabecera, inventario y package.json recuperados directamente de GitHub. Nueve devDependencies exactas, validate secuencial estricto; test:watch confirmado por usuario. Instalación limpia final no repetida; dos extraneous residuales no se eliminan manualmente. No equivale a validación integral de navegador, accesibilidad o Codex. PT0.5.5.8 técnicamente completado; cierre formal en Development Progress tras reconciliación. PT0.5.6 requiere autorización expresa.

### Aplicación operativa de CD1-PERSIST-001

Al finalizar cada actividad o paso operativo, identificar todos los maestros e instrucciones afectados y actualizar sus secciones correspondientes con decisiones aprobadas, requisitos, procedimientos y resultados verificados. Development Progress es registro cronológico y punto de continuidad, no sustituto de los maestros. Distinguir estados propuestos, aprobados, implementados, verificados y pendientes. Persistir y verificar en GitHub los documentos afectados antes de declarar cerrada la actividad; informar de bloqueos de autorización o escritura. Mantener los documentos progresivamente, sin aplazar actualizaciones necesarias al cierre del paquete. La consolidación final verifica coherencia, no sustituye mantenimiento continuo. Evitar duplicaciones y preservar la función de cada documento. Mantener los límites de autorización vigentes.
