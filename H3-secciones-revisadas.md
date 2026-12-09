# H.3 — Secciones para revisión editorial

# Evidence Artifact Register

## 1. Propósito y alcance

Para la validación web bajo DEC-PT0-CLOUD-003, conservar referencias de controles técnicos de Codex Cloud e informes estándar de Playwright/axe-core de Actions cuando proceda: candidato SHA, Run ID, alcance, resultados y enlace, retención y clasificación de acceso. No exigir colector personalizado ni G01–G10. La acreditación real de los tres navegadores quedó cerrada y aceptada por Dirección el 2026-12-08, mediante C03.5 PASS. Consultar Development Progress para su alcance y evidencias. PT0 permanece abierto. Esta regla no altera el registro ni la custodia de evidencias científicas.

TGCV-Evidence es el depósito permanente privado y transversal del programa TGCV. Conservar allí los originales autorizados, con acceso mínimo y según [CUSTODY_POLICY.md](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/blob/ac339be1285b0f6cba9ff8d579fdb6beb8222c10/CUSTODY_POLICY.md). Actions es el canal temporal de generación y recuperación inicial de artefactos. `TGCV` es el repositorio público de documentación normativa, código y referencias de trazabilidad. Los datos históricos pueden permanecer en su destino autorizado hasta un traslado expresamente aprobado.

### 1.1 Aplicación al modelo operativo

<a id="aplicación-al-modelo-operativo"></a>

El entorno local se utiliza exclusivamente como respaldo o recurso auxiliar cuando sea estrictamente necesario, con autorización expresa, alcance mínimo y registro del resultado en GitHub. No es requisito ordinario de ejecución ni de aceptación.



El modelo operativo de TGCV Web es híbrido Cloud-first (DEC-PT0-CLOUD-003). El paquete autorizado es la unidad de trabajo. PT0 comprende la preparación y acreditación del entorno; el diagnóstico inicial y el desarrollo F1 requieren cierre PT0 y autorización expresa. No se amplía EXEC-004 ni se autoriza publicación o escritura técnica por esta definición.

En los pasos 1–3 del paquete autorizado, identificar fuentes, fijar referencias y comprobar acceso efectivo; en los pasos 5–7 conservar evidencias y verificar su recuperación. GitHub es autoridad para fuentes versionadas; recuperar referencias concretas sin cambiar rama activa ni fusionar ramas completas. SP1: base web y pruebas remotas disponibles parcialmente; suite a11y pendiente de traslado. SP2: libro y PoC localizados en Git, verificar recursos y aprobación editorial. SP3: expedientes Git y artefactos/datasets externos, disponibilidad parcial. SP4: código Git y distribuciones históricas, disponibilidad parcial. Las rutas locales inventariadas son referencias auxiliares, no accesos cloud ni permisos. Seleccionar activos por paquete, verificar procedencia, SHA256, licencia, confidencialidad y destino; preservar originales en lectura, transferir solo copias autorizadas, registrar referencia y verificar recuperación. No importar masivamente ni inventar disponibilidad.

Conservar manifiestos y hashes históricos. Registrar origen, referencia Git, run, job, artifact, SHA-256, clasificación, destino, retención y prueba de recuperación. Para LINUX-002, los artefactos de GitHub Actions tienen un periodo de retención configurado de siete días. El traslado a custodia permanente se acredita mediante recuperación desde el commit privado y cotejo de hashes y objetos Git.

## 3. Registro operativo

**LINUX-002 · evidencia técnica en custodia permanente.** H.1 acredita la etapa A en el escenario sintético evaluado. H.4 sigue pendiente y la etapa B de feedback distribuido permanece pendiente de autorización propia. La inferencia mediante API y la escritura Git remota operativa siguen sin acreditarse. DIAG-003 está suspendido, PT0 abierto y Fase 1 no iniciada.

| Evidencia | Candidato | Run y job | Artifact | Resultado | SHA-256 del ZIP original |
|---|---|---|---|---|---|
| R02 | `c833cd0555876dbea88fa883b8f37281c4e34452` | [R02, run 48308368089](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48308368089), job `148318654371` | `16286069875` | FAIL CONTROLADO, 9 PASS y V06a FAIL | `fb3746d87fe86e36e53ba7654e762d441bbf783b9fcc08fb0292364758b27439` |
| R04 | `e3c9c84cf36f3b2bbe73bc4a0bdc3cca0d70928f` | [R04, run 48321191416](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48321191416), job `148363859765` | `16293433840` | 18/18 PASS | `26b5a4b80483211eb0fd8723e02307d3aecabc56b5ff726816d530b61da490ba` |

Ambos runs técnicos corresponden a `web/pt0-feedback-poc` de `jcarmonabastida-pixel/TGCV`. En R04, D03/D04 devolvieron `EROFS` y D05/D06 devolvieron `EXDEV`. Los objetos protegidos conservaron su integridad y D08 obtuvo instantáneas externas idénticas. `EXDEV` explica plausiblemente el fallo histórico R02. Su atribución causal retrospectiva sigue sin demostrarse. El run histórico `48308239409` de `main` concluyó `skipped`, con el único job omitido y cero pasos ejecutados.

**Depósito H.2 y revisión independiente APTO.** El [expediente privado](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/tree/ac339be1285b0f6cba9ff8d579fdb6beb8222c10/06_WEB/PT0/PT0-FEEDBACK-LINUX-002) se recuperó desde el commit `ac339be1285b0f6cba9ff8d579fdb6beb8222c10`, árbol `2c014ed549b31c1b096fd36401de52c1a12ff8ba`. Ocho archivos recuperables. Se recalculó independientemente el SHA-256 de los tres binarios, incluidos ambos ZIP originales y el paquete previo de custodia R02, con coincidencia. Los cinco documentos se contrastaron con sus objetos Git. Los manifiestos internos verifican 18/18 archivos para R02 y 21/21 para R04. Privacidad verificada y cero ejecuciones registradas en TGCV-Evidence. La desactivación de Actions se acredita por confirmación administrativa de Dirección. La consulta de configuración mediante API no estuvo disponible.

| Identificador | Afirmación científica | Manuscrito | Código | Artefacto | Almacenamiento | Localizador | Integridad | Verificación | Publicación |
|---|---|---|---|---|---|---|---|---|---|

Para las evidencias científicas, incorporar registros durante localización y comprobación; no inventar hashes ni localizadores. Las ubicaciones candidatas se detallan en Source Inventory, sección 11, y Local Sources Configuration Guide. PT0.3 acredita ubicación, no identidad, integridad o correspondencia científica. SP3 vinculará cada artefacto con la matriz y expediente; no repetir experimentos ni calcular masivamente hashes en F0.

### Disponibilidad pública de artefactos — DEC-SP3-ARTIFACT-PUBLICATION-001

| Situación | Tratamiento en la web |
|---|---|
| GitHub público | Enlace a versión identificada y verificada |
| Repositorio científico público | Enlace persistente al recurso original, preferentemente DOI o versión fija |
| Solo local, autorizado para publicación | Copia verificada en GitHub o repositorio científico adecuado; enlace público |
| Local restringido o sin autorización | Resultados autorizados y limitación de acceso explícita; sin enlace local |

Preservar originales. Seleccionar informes, código, tablas, figuras y resultados pertinentes; preferir repositorios científicos especializados para datasets voluminosos y paquetes grandes. Registrar destino público, versión, correspondencia con original, integridad, permisos y comprobación del enlace en el registro asociado. No duplicar indiscriminadamente ni exponer rutas personales. `TGCV` es el repositorio público de documentación normativa, código y referencias de trazabilidad. `TGCV-Evidence` es el depósito privado permanente de originales autorizados. La custodia privada de un original no autoriza su publicación. Clasificar y verificar la integridad de cada material antes de transferirlo, limitar el acceso según su clasificación y obtener autorización expresa antes de publicarlo. La autorización de publicación del material y la del despliegue web son independientes. No asumir que Actions ofrece enlaces públicos permanentes. Aplicar durante SP3, no en CD1.

## 5. Reglas permanentes

- Acceso mínimo autorizado y de solo lectura a los originales en `TGCV-Evidence`. Mantener el depósito privado y Actions deshabilitado. Conservar permanentemente los originales, verificar su integridad al depositarlos y recuperarlos y registrar las nuevas versiones en rutas distintas, sin credenciales reales. Cualquier publicación requiere autorización expresa conforme a la clasificación del material.
- No modificar, eliminar ni reorganizar artefactos históricos.
- No incorporar masivamente datos locales al repositorio Git.
- No ejecutar nuevamente experimentos sin autorización.
- No inventar resultados, hashes, referencias ni enlaces de descarga.
- No publicar datos o artefactos sin verificar sus permisos.
- Registrar las discrepancias entre manuscritos y resultados materiales.
- Mantener separados los activos científicos y los activos divulgativos.

# Work Packages

## Modelo vigente de realimentación — RA04–RA06 (2026-12-09)

Dirección aprobó RA04–RA06. Codex Cloud mantiene la ingeniería principal. El modelo objetivo J01–J04 usa Ubuntu 24.04, con validación inicial J01, Codex CLI no interactivo como agente auxiliar J02, integración determinista J03 y revalidación J04. H.1 quedó cerrada con **PASS** y acredita el confinamiento sintético evaluado en **etapa A de LINUX-002** con Codex CLI 0.175.0, Bubblewrap de la distribución y AppArmor sin relajación global. [R02, run 48308368089](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48308368089) fue **FAIL CONTROLADO**, con nueve PASS y V06a FAIL. [R04, run 48321191416](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48321191416) fue **PASS 18/18** en el candidato `e3c9c84cf36f3b2bbe73bc4a0bdc3cca0d70928f`. El cierre formal H.4 está pendiente.

Aplicar permisos mínimos, comprobar el SHA y el alcance autorizado, separar las credenciales, respetar las reglas V01–V08 y los límites de ejecución autorizados, y exigir aceptación humana final. Cada etapa se revisa y acepta antes de avanzar. Las autorizaciones de ejecución, consolidación y publicación permanecen separadas. La acreditación de la etapa A mantiene vigentes todas estas condiciones.

### Plan operativo 4B vigente
- A — Viabilidad tecnológica. LINUX-001 cerrado BLOCKED. LINUX-002 satisface V01–V08 y D01–D08 en H.1. D03/D04 devolvieron `EROFS` y D05/D06 devolvieron `EXDEV`. Los objetos protegidos conservaron su integridad y D08 obtuvo instantáneas externas idénticas. `EXDEV` explica plausiblemente el fallo histórico R02. Su atribución causal retrospectiva sigue sin demostrarse. La etapa A queda técnicamente acreditada. El paquete mantiene pendiente el cierre formal H.4.
- B — Realimentación sintética distribuida pendiente de autorización propia. Ejecutar cuatro jobs Ubuntu sin API, con un defecto controlado, resultado inicial FAIL, transferencia de evidencias, corrección determinista, integración Git local, nuevo SHA y revalidación final PASS. Reutilizar B01–B12 adaptando B04/B05 a Linux. La integración Git local y la acreditación de escritura remota operativa son hitos distintos.
- C — Realimentación real pendiente. La inferencia mediante API y la escritura Git remota operativa siguen sin acreditarse. Acreditar P01–P08, protección efectiva de API y red, límites y escritura remota restringida antes de operar de forma autónoma.
- Custodia y decisiones de avance. H.2 cerrada con custodia permanente de LINUX-002 completada y revisión independiente **APTO**. El [expediente privado TGCV-Evidence](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/tree/ac339be1285b0f6cba9ff8d579fdb6beb8222c10/06_WEB/PT0/PT0-FEEDBACK-LINUX-002) es la referencia de custodia permanente y se rige por [CUSTODY_POLICY.md](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/blob/ac339be1285b0f6cba9ff8d579fdb6beb8222c10/CUSTODY_POLICY.md). Actions conserva artefactos temporalmente y el repositorio principal mantiene la documentación normativa y las referencias de trazabilidad. DIAG-003 sigue suspendido, con custodia permanente pendiente y preservación en la sesión Cloud actual sin verificación independiente. Conservar su candidato local, los parches y los antecedentes RO-001, DIAG-001 y DIAG-002. Quedan fuera del alcance la reactivación y las nuevas correcciones de DIAG-003. Las correcciones editoriales H.3 están autorizadas y su revisión y publicación siguen pendientes. PT0 permanece abierto y Fase 1 sigue sin iniciarse y sin autorización.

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

# Development Master Plan

## Modelo vigente de realimentación — RA04–RA06 (2026-12-09)

Dirección aprobó RA04–RA06. Codex Cloud mantiene la ingeniería principal. El modelo objetivo J01–J04 usa Ubuntu 24.04, con validación inicial J01, Codex CLI no interactivo como agente auxiliar J02, integración determinista J03 y revalidación J04. H.1 quedó cerrada con **PASS** y acredita el confinamiento sintético evaluado en **etapa A de LINUX-002** con Codex CLI 0.175.0, Bubblewrap de la distribución y AppArmor sin relajación global. [R02, run 48308368089](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48308368089) fue **FAIL CONTROLADO**, con nueve PASS y V06a FAIL. [R04, run 48321191416](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48321191416) fue **PASS 18/18** en el candidato `e3c9c84cf36f3b2bbe73bc4a0bdc3cca0d70928f`. El cierre formal H.4 está pendiente.

Aplicar permisos mínimos, comprobar el SHA y el alcance autorizado, separar las credenciales, respetar las reglas V01–V08 y los límites de ejecución autorizados, y exigir aceptación humana final. Cada etapa se revisa y acepta antes de avanzar. Las autorizaciones de ejecución, consolidación y publicación permanecen separadas. La acreditación de la etapa A mantiene vigentes todas estas condiciones.

### Plan operativo 4B vigente
- A — Viabilidad tecnológica. LINUX-001 cerrado BLOCKED. LINUX-002 acredita los diez controles V y los ocho D en el escenario sintético de H.1. D03/D04 devolvieron `EROFS` y D05/D06 devolvieron `EXDEV`. Los objetos protegidos conservaron su integridad y D08 obtuvo instantáneas externas idénticas. `EXDEV` explica plausiblemente el fallo histórico R02. Su atribución causal retrospectiva sigue sin demostrarse. La decisión inmediata es el cierre formal H.4.
- B — Realimentación sintética distribuida pendiente de autorización propia. Ejecutar cuatro jobs Ubuntu sin API, con un defecto controlado, resultado inicial FAIL, transferencia de evidencias, corrección determinista, integración Git local, nuevo SHA y revalidación final PASS. Reutilizar B01–B12 adaptando B04/B05 a Linux. La integración Git local y la acreditación de escritura remota operativa son hitos distintos.
- C — Realimentación real pendiente. La inferencia mediante API y la escritura Git remota operativa siguen sin acreditarse. Acreditar P01–P08, protección efectiva de API y red, límites y escritura remota restringida antes de operar de forma autónoma.
- Custodia y decisiones de avance. H.2 cerrada con custodia permanente de LINUX-002 completada y revisión independiente **APTO**. El [expediente privado TGCV-Evidence](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/tree/ac339be1285b0f6cba9ff8d579fdb6beb8222c10/06_WEB/PT0/PT0-FEEDBACK-LINUX-002) es la referencia de custodia permanente y se rige por [CUSTODY_POLICY.md](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/blob/ac339be1285b0f6cba9ff8d579fdb6beb8222c10/CUSTODY_POLICY.md). Actions conserva artefactos temporalmente y el repositorio principal mantiene la documentación normativa y las referencias de trazabilidad. DIAG-003 sigue suspendido, con custodia permanente pendiente y preservación en la sesión Cloud actual sin verificación independiente. Conservar su candidato local, los parches y los antecedentes RO-001, DIAG-001 y DIAG-002. Quedan fuera del alcance la reactivación y las nuevas correcciones de DIAG-003. Las correcciones editoriales H.3 están autorizadas y su revisión y publicación siguen pendientes. PT0 permanece abierto y Fase 1 sigue sin iniciarse y sin autorización.

## Estado vigente de PT0

Arquitectura híbrida Cloud-first vigente; pasos 1–4 cerrados; 4B.3a y revisión local 4B.3b aceptadas históricamente. RA04–RA06 vigentes: etapa A Linux técnicamente acreditada en H.1, cierre formal H.4 pendiente y etapa B pendiente de autorización propia; DIAG-003 suspendido. PT0 abierto; PC04 cancelado; CI-004 descartado; F1 no autorizado.

### 7.1 Arquitectura operativa híbrida Cloud-first

Aprobada por dirección el 2026-12-08 (DEC-PT0-CLOUD-003). Aplicable a SP1–SP4. GitHub es fuente única de verdad. Para la validación de producto, Codex Cloud mantiene el ciclo principal de ingeniería y GitHub Actions ejecuta la validación reproducible de navegadores cuando corresponda. En el modelo auxiliar 4B, GitHub Actions proporciona la infraestructura hospedada del circuito objetivo de realimentación distribuida conforme a RA04–RA06 y a las autorizaciones específicas de cada etapa. La acreditación sintética de la etapa A mantiene pendiente la acreditación operativa del circuito distribuido. Dirección y ChatGPT definen, autorizan y aceptan los paquetes. El equipo local queda como respaldo auxiliar autorizado.

```mermaid
flowchart TD
    D["Dirección + ChatGPT · diseño y autorización"]
    X["Codex Cloud · análisis, implementación, calidad, Vitest, build, diseño de pruebas y documentación"]
    G["GitHub · candidato autorizado · fuente única de verdad"]
    A["GitHub Actions · Playwright, axe-core, capturas e informes estándar"]
    E["Codex Cloud · diagnóstico y corrección"]
    R["Dirección + ChatGPT · aceptación"]
    K["GitHub · consolidación y cierre"]
    D --> X --> G
    G -->|Si requiere navegador| A --> E
    E -->|Corrección dentro del paquete| X
    E -->|Resultados satisfactorios| R
    G -->|Sin pruebas de navegador aplicables| R
    R --> K
```

La decisión no cambia Astro, Starlight, el alcance editorial o científico ni los criterios de producto. No se presupone contexto compartido entre agentes. No se exige equipo local encendido. PT0 sigue abierto; F1 y publicación requieren autorización separada.

### 7.7 Workflow auxiliar de pruebas de navegador

Un único workflow estándar reutilizable para SP1–SP4. Codex Cloud ejecuta npm ci y npm run validate, diseña las pruebas, interpreta resultados y corrige defectos. Actions no duplica ordinariamente los controles técnicos ni gobierna el ciclo de desarrollo. Ejecutar este workflow únicamente cuando el paquete requiera navegador y sobre el SHA autorizado.

Seguridad proporcional al riesgo como principio rector SP1–SP4; conservar sandbox Chromium obligatorio, protecciones predeterminadas de Firefox/WebKit, runner efímero, SHA autorizado, permisos mínimos, sin credenciales persistentes ni relajación global de AppArmor. Revisar amenazas ante cambios de alcance, contenido no confiable o actualización de navegador; no reducir controles sin decisión expresa.

Workflow manual `.github/workflows/tgcv-web-browser-validation.yml` (blob 29a1e220082fc8131916c68f241b215b72f16c30) obtiene candidato, instala lockfile y navegadores con `--with-deps --no-shell chromium firefox webkit`, prepara Chromium mediante `.github/scripts/tgcv-chromium-sandbox.sh` del candidato y ejecuta suites con `setpriv --no-new-privs`. El script selecciona primera cadena protegida de /opt, /usr/local/lib, /var/lib; rechaza permisos inseguros, verifica ZIP y ELF fijados, instala perfil AppArmor temporal de ruta exacta y retira perfil y staging incluso ante fallo gestionado. Chromium 159.0.8154.6/revisión 1255; actualizar hashes y revisar al cambiar Playwright. No usar fallback sin sandbox. C03.4 observó /opt 0777 y /usr/local/lib protegido. La sonda `.github/scripts/tgcv-chromium-probe.mjs` acredita aislamiento efectivo cuando se requiera recalificación; full no repite la sonda.

Secuencia mínima: checkout del candidato, configuración Node/npm conforme a la línea base, npm ci, instalación oficial Playwright con dependencias, ejecución de npm run test:e2e y npm run test:a11y según alcance, conservación de informes estándar. Mantener sandbox de Chromium explícitamente habilitado y protecciones de los demás motores; no eludir restricciones globales. La matriz objetivo conserva tres motores y tres dimensiones. No declarar PASS de suites ausentes, no ejecutadas o bloqueadas. Registrar rama, SHA, Run ID, resultados y enlaces a evidencias; proteger información restringida y aplicar retención mínima compatible con la revisión. El lanzamiento manual es el objetivo operativo; si requiere integración en main, solicitar autorización separada. No activar CI-004.

No se requieren inventarios, supervisores, colectores personalizados, esquemas JSON ni controles G01–G10. PC01–PC03 se conservan como antecedentes, PC04 queda cancelado y CI-004 descartado. La rama web/pt0-validation se conserva como histórico sin integrar su infraestructura compleja.

# Development Progress

## Modelo vigente de realimentación — RA04–RA06 (2026-12-09)

Dirección aprobó RA04–RA06. Codex Cloud mantiene la ingeniería principal. El modelo objetivo J01–J04 usa Ubuntu 24.04, con validación inicial J01, Codex CLI no interactivo como agente auxiliar J02, integración determinista J03 y revalidación J04. H.1 quedó cerrada con **PASS** y acredita el confinamiento sintético evaluado en **etapa A de LINUX-002** con Codex CLI 0.175.0, Bubblewrap de la distribución y AppArmor sin relajación global. [R02, run 48308368089](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48308368089) fue **FAIL CONTROLADO**, con nueve PASS y V06a FAIL. [R04, run 48321191416](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48321191416) fue **PASS 18/18** en el candidato `e3c9c84cf36f3b2bbe73bc4a0bdc3cca0d70928f`. El cierre formal H.4 está pendiente.

Aplicar permisos mínimos, comprobar el SHA y el alcance autorizado, separar las credenciales, respetar las reglas V01–V08 y los límites de ejecución autorizados, y exigir aceptación humana final. Cada etapa se revisa y acepta antes de avanzar. Las autorizaciones de ejecución, consolidación y publicación permanecen separadas. La acreditación de la etapa A mantiene vigentes todas estas condiciones.

### Plan operativo 4B vigente
- A — Viabilidad tecnológica. LINUX-001 cerrado BLOCKED. R02, job `148318654371`, artefacto `16286069875`, SHA-256 `fb3746d87fe86e36e53ba7654e762d441bbf783b9fcc08fb0292364758b27439`. R04, job `148363859765`, artefacto `16293433840`, SHA-256 `26b5a4b80483211eb0fd8723e02307d3aecabc56b5ff726816d530b61da490ba`. D03/D04 devolvieron `EROFS` y D05/D06 devolvieron `EXDEV`. Los objetos protegidos conservaron su integridad y D08 obtuvo instantáneas externas idénticas. `EXDEV` explica plausiblemente el fallo histórico R02. Su atribución causal retrospectiva sigue sin demostrarse. El despacho accidental histórico [48308239409](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48308239409) en `main` quedó `skipped`, con su único job omitido. B12 sigue identificado como fallo preexistente.
- B — Realimentación sintética distribuida pendiente de autorización propia. Ejecutar cuatro jobs Ubuntu sin API, con un defecto controlado, resultado inicial FAIL, transferencia de evidencias, corrección determinista, integración Git local, nuevo SHA y revalidación final PASS. Reutilizar B01–B12 adaptando B04/B05 a Linux. La integración Git local y la acreditación de escritura remota operativa son hitos distintos.
- C — Realimentación real pendiente. La inferencia mediante API y la escritura Git remota operativa siguen sin acreditarse. Acreditar P01–P08, protección efectiva de API y red, límites y escritura remota restringida antes de operar de forma autónoma.
- Custodia y decisiones de avance. H.2 cerrada con custodia permanente de LINUX-002 completada y revisión independiente **APTO**. El [expediente privado TGCV-Evidence](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/tree/ac339be1285b0f6cba9ff8d579fdb6beb8222c10/06_WEB/PT0/PT0-FEEDBACK-LINUX-002) es la referencia de custodia permanente y se rige por [CUSTODY_POLICY.md](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/blob/ac339be1285b0f6cba9ff8d579fdb6beb8222c10/CUSTODY_POLICY.md). Actions conserva artefactos temporalmente y el repositorio principal mantiene la documentación normativa y las referencias de trazabilidad. DIAG-003 sigue suspendido, con custodia permanente pendiente y preservación en la sesión Cloud actual sin verificación independiente. Conservar su candidato local, los parches y los antecedentes RO-001, DIAG-001 y DIAG-002. Quedan fuera del alcance la reactivación y las nuevas correcciones de DIAG-003. Las correcciones editoriales H.3 están autorizadas y su revisión y publicación siguen pendientes. PT0 permanece abierto y Fase 1 sigue sin iniciarse y sin autorización.

### Antecedente LINUX-002 · Revisión de R03 y auditoría e integración de R04

El expediente R03 se publicó en `ee0dc2c76edf51820d92eb89b9aa4508b4349dec`. R04 incorporó la comparación exhaustiva del perfil efectivo con la política autorizada, amplió las pruebas negativas y exigió evidencia independiente para el resultado agregado. Los registros de validación de R04 documentan once pruebas unitarias superadas. La auditoría independiente F.4.4b cotejó 19/19 SHA-256, 9/9 blobs y 2/2 árboles candidatos, y dictaminó favorables H01–H03 y **APTO** para integración controlada.

Dirección autorizó la integración F.5. La verificación posterior a la publicación cotejó los dos árboles candidatos y los nueve archivos remotos. El SHA técnico de R04 fue `e3c9c84cf36f3b2bbe73bc4a0bdc3cca0d70928f` y el SHA de integración documental fue `8edd2da7518889a4b10b76c80dc76ad931c5f468`. B12 permaneció intacto y su fallo era preexistente. Las autorizaciones de publicación e integración de este antecedente quedaron consumidas en sus respectivas actuaciones.

## Punto de control vigente — 2026-12-09

DEC-PT0-CLOUD-003 aprobada por dirección: arquitectura híbrida Cloud-first. Para la validación de producto, Codex Cloud mantiene el ciclo principal de ingeniería y GitHub Actions ejecuta la validación reproducible de navegadores cuando corresponda. En el modelo auxiliar 4B, GitHub Actions proporciona la infraestructura hospedada del circuito objetivo de realimentación distribuida conforme a RA04–RA06 y a las autorizaciones específicas de cada etapa. La acreditación sintética de la etapa A mantiene pendiente la acreditación operativa del circuito distribuido. PT0 abierto; PC01–PC03 históricos, PC04 cancelado (trabajo parcial preservado en web/pt0-validation, referencia 7e1f3cb534018c79e34fd53306900de433d121b8), CI-004 descartado. No integrar infraestructura anterior ni activar solicitudes antiguas.

Antecedente del 2026-12-08 comunicado por Dirección: npm ci y validate PASS en Cloud, descarga de tres motores PASS, navegación segura 0/3 (Chromium sandbox, Firefox uid_map de solo lectura, WebKit seis bibliotecas ausentes). Setup v6 con primera línea correcta, sin registro en /workspace/tgcv-setup-diagnostics; privilegios de instalación indeterminados. Investigación del entorno actual terminada por decisión de dirección. No implica incompatibilidad permanente.

| Transición | Estado |
|---|---|
| 1. Consolidación documental | Cerrado documentalmente |
| 2. Configuración Cloud simplificada | Cerrado documentalmente |
| 3. Implementación auxiliar por Codex | Implementado; revisión estática apta para preparar paso 4 |
| 4. Acreditación real de tres navegadores | Cerrado y aceptado (C03.5 PASS) |
| 4B. Automatización del ciclo autónomo | 4B.3a y revisión local 4B.3b aceptadas; etapa A Linux técnicamente acreditada en H.1, cierre formal H.4 pendiente y etapa B pendiente de autorización propia |
| 5. Aceptación PT0 y preparación F1 | Pendiente |
