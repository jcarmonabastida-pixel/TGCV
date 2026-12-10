# TGCV — Seguimiento de desarrollo

## 1. Punto único de continuidad operativa · 2026-12-09

**PT0 abierto. Fase 1 no iniciada ni autorizada.** Arquitectura híbrida Cloud-first (DEC-PT0-CLOUD-003, RA04–RA06). Codex Cloud realiza ingeniería; GitHub Actions ejecuta validaciones independientes y aloja el circuito auxiliar objetivo. GitHub es fuente de verdad; entorno local exclusivamente auxiliar autorizado. El paquete autorizado es la unidad de trabajo. Consultar [Plan Maestro](TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md), [Work Packages](TGCV_WEB_WORK_PACKAGES.md), [Decision Register](TGCV_WEB_DEVELOPMENT_DECISION_REGISTER.md) y [Acceptance Criteria](TGCV_WEB_ACCEPTANCE_CRITERIA.md) antes de operar.

| Hito | Estado y evidencia |
|---|---|
| PT0-TRANS pasos 1–2 | Cerrados documentalmente: modelo y configuración Cloud simplificada; configuración de interfaz confirmada por Dirección, no inspeccionada directamente. |
| PT0-TRANS-03 | Implementación auxiliar realizada y revisada. |
| PT0-TRANS-04 | Cerrado y aceptado en alcance de tres navegadores: C03.4 y C03.5. |
| PT0-TRANS-04B | 4B.3a y revisión local 4B.3b aceptadas históricamente; etapa A Linux acreditada sintéticamente, H.4 cerrado APTO (2026-12-09). |
| PT0-TRANS-05 | Pendiente: aceptación PT0 y preparación F1. |
| CDI · consolidación integral actual | Catorce maestros recuperados y reconciliados en [5fe7317](https://github.com/jcarmonabastida-pixel/TGCV/commit/5fe7317228bef17e2924eaa62ff801dc57a6720b). A01.6d: 132 referencias internas examinadas, cero anclajes defectuosos entre maestros, 14 SVG disponibles y referenciados, 14 originales archivados coincidentes con manifiesto. A01.6e: 21 referencias externas únicas recuperadas (6 Astro, 15 GitHub), incluidas las añadidas durante A01.6d; R04 confirma diez comprobaciones V y ocho D. Plan Maestro y Acceptance Criteria precisados en c12eac8 y fe7dbf6. A01 cerrado en alcance de integridad y reconciliación; revisión visual, cobertura, coherencia, operatividad, continuidad independiente y aceptación pendientes. No confundir con CD1 histórico ni cierre PT0. |

### 1.1 Estado de realimentación

- B.3 permanece en revisión humana. B.3.1 correction y B.3.2 initial-pass (B11) acreditados con custodia histórica. B.3-CLOSURE-01 preparado bajo la autorización 4e500e48: B12 PASS en el árbol local A, CF03/B10 residual hospedado NOT RUN y en STOP, salvedades B.3.2 pendientes de decisión. [Ficha y propuesta para Dirección](work-packages/PT0/PT0-TRANS-04B-B.3-CLOSURE-01.md).
- LINUX-001 (Landlock): cerrado BLOCKED; alternativa sustituida.
- LINUX-002 (Codex CLI 0.175.0, Bubblewrap de distribución y perfil AppArmor específico): H.1 PASS sintético, H.2 custodia permanente y revisión APTO. H.3.5 integrada con autorización expresa en [52e7b8a](https://github.com/jcarmonabastida-pixel/TGCV/commit/52e7b8acd8145ac35f8b642aa8118d0a8d5db2cc). H.4 cerrado APTO (2026-12-09).
- R02 [48308368089](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48308368089): FAIL CONTROLADO. R04 [48321191416](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48321191416): 18/18 PASS, candidato e3c9c84cf36f3b2bbe73bc4a0bdc3cca0d70928f. Custodia [TGCV-Evidence](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/tree/ac339be1285b0f6cba9ff8d579fdb6beb8222c10/06_WEB/PT0/PT0-FEEDBACK-LINUX-002).
- B: recorridos sintéticos de cuatro jobs e initial-pass acreditados en su alcance, sin API, con verificación residual registrada arriba. C: inferencia real, protección de credenciales/red y escritura Git remota restringida pendientes de acreditación y autorización. La reconciliación local de B12 permanece pendiente de autorización de publicación.
- DIAG-003 suspendido; custodia permanente pendiente. PC04 cancelado; CI-004 descartado. No reactivar autorizaciones consumidas.

### 1.2 Pendientes adicionales para aceptación PT0

- PT0.3: verificación individual de autoridad y vigencia pendiente, 7/8 controles según [Authorized Source Map](TGCV_WEB_AUTHORIZED_SOURCE_MAP.md), §9 y anexo A. No confundir localización con vigencia.
- Preview privada: acreditar privacidad efectiva antes de uso, según [Technical Baseline](TGCV_WEB_TECHNICAL_BASELINE.md). No iniciar nuevas pruebas sin autorización.
- PT0.7: aplicar los controles restantes y la aceptación expresa de los 14 maestros y de PT0 conforme a [Acceptance Criteria](TGCV_WEB_ACCEPTANCE_CRITERIA.md), §4.1 y anexo A. CDI no equivale al cierre integral PT0. DIAG-003 conserva su estado suspendido y custodia pendiente; no reactivar por este registro.

### 1.3 Estado del producto y fuentes

DEC-PUB-ORG-001: arquitectura objetivo de distribución selectiva organizativa (§2.1 Plan Maestro), fichas ES/EN reutilizables y manifiesto. Organización, dominio, alojamiento y ejecución pendientes de decisión/autorización; condicionan publicación, no desarrollo previo. Reconciliación transversal de instrucciones y paquetes realizada antes de H.4; no altera su alcance ni autoriza ejecución.

| Subproyecto | Base disponible y pendiente |
|---|---|
| SP1 | Home ES y componentes existentes; Home EN y aceptación bilingüe antes de Explora. C03.5 acredita 330 E2E y 51 a11y PASS, 42 exclusiones justificadas, cero fallos; no conformidad WCAG integral. |
| SP2 | Libro y PoC Starlight como fuentes; integración editorial reproducible y aprobación de contenidos por paquete. |
| SP3 | Expedientes científicos y activos autorizados; C10-S Direct Z confirmatorio preservado, distinto del PDF Tier A; disponibilidad material de otros activos por comprobar según paquete. |
| SP4 | Tres familias de experiencias: Playground introductorio de Home; exploradores conceptuales asociados a Learning, destinados a experimentar con los conceptos del libro y coordinados con SP2; demostrador único Full Chain + VALUE. Desarrollo e integración pendientes según cada paquete; Value Explorer sin código implementado. La cobertura de exploradores conceptuales se ha recuperado en Plan Maestro, Work Packages, fuentes e instrucciones; no se presupone implementación ni catálogo cerrado. |

Consultar Source Inventory y Authorized Source Map para referencias concretas; Evidence Artifact Register para custodia y alcance probatorio. No extrapolar PASS técnico a aceptación científica, editorial o de producto.

## 2. Secuencia de continuidad

```mermaid
flowchart TD
    A["CDI · 14 documentos · cerrada"] --> V["A01–A07 · aceptadas"]
    V --> D{"Aceptación documental"}
    D --> H["H.4 · cerrado APTO"]
    H --> B["B · autorización y validación sintética distribuida"]
    B --> C["C · autorización y acreditación real"]
    C --> P["Controles restantes PT0.3 / preview / PT0.7 y aceptación PT0"]
    P --> F["F1 · autorización expresa"]
```

La secuencia muestra dependencias, no autorizaciones. A02 cerrado PASS conforme al alcance revisado por Dirección. A03 y A04 revisadas conjuntamente, con resultado favorable en cobertura funcional y coherencia de las decisiones principales. A05 cerrada en alcance de operatividad documental; A06 completada APTO CON SALVEDADES, con ajuste del punto único de continuidad; A07 aceptada expresamente por Dirección; CDI cerrada. H.4 cerrado APTO por Dirección; siguiente preparar ficha B y solicitar autorización propia; no ejecutar B, C ni F1 por este registro. Mantener separación entre escritura documental, implementación, ejecución, integración y publicación.

### 2.1 A02 — revisión gráfica

A02.1–2: siete SVG corregidos y tres maestros ajustados; referencia `02fb8cef76d29eb8ad06bfaa236e26a04e53d3d6`. Dirección autorizó A02.3 en Codex Cloud, solo lectura, sin instalación, escritura Git ni Actions. Resultado comunicado por Dirección: 42 renderizados Chromium; original y 800 px 14/14 PASS cada uno; 360 px 14/14 FAIL por texto mínimo de 4,9–6,8 px CSS, sin defectos geométricos observados. Expediente temporal `/tmp/tgcv-a023.xzJanGFm/A02.3-validacion-grafica.tar.gz`, SHA-256 comunicado `392571e72ea81b42c42fce431b189d1b92b88574d7e621a0c69ce9ff47d9f72e`; contiene informe, matriz, 42 PNG, 10 láminas, galería y manifiesto. Binario no recuperado ni hash verificado independientemente; custodia permanente pendiente. Dirección revisa el alcance: los maestros son documentos de trabajo interno, no entregables de la web pública. Basta la legibilidad efectiva a tamaño normal; 360 px no es requisito de aceptación. A02 cerrado PASS conforme al alcance revisado, conservando el FAIL original a 360 px como observación histórica. No procede adaptación vertical, nuevas variantes, revalidación ni exigir custodia del paquete temporal como gate de cierre. Esta decisión no modifica requisitos responsive o de accesibilidad del producto web ni la visibilidad efectiva del repositorio. A03 siguiente.

### 2.2 A03–A04 — cobertura y coherencia

Revisión proporcionada de los 14 maestros en `c320a2a9c22b6d3790aa481385b97f2d12abf9d2`: estructura y responsabilidades de todos los documentos; contraste de Cloud-first, siete pasos, instrucciones AGENTS, fases y dependencias, Home bilingüe, independencia editorial, SP4 integrado y Learning, inexistencia de código Value Explorer, autoridad y custodia, estado H.4/B/C y bloqueo F1. Resultado favorable en ese alcance, sin necesidad de nuevos maestros ni cambios normativos identificados. No constituye comparación exhaustiva línea a línea de antecedentes ni prueba de operatividad técnica. Pendientes ya declarados (catálogo Learning, activos por paquete, acreditación y autorizaciones) se mantienen. A05 completada según §2.3.

### 2.3 A05 — operatividad documental

En referencia `9b2228ac9c5aeb054a7629d1240419e24e7d4326` se reconstruyó como ejercicio documental la ficha del siguiente gate H.4 de LINUX-002: objetivo, antecedentes H.1–H.3, candidato R04, evidencia y custodia referenciadas, exclusiones, aceptación humana y consolidación. Work Packages y Codex Workflow coinciden en los diez campos y condiciones adicionales aplicables. PASS de operatividad documental en este escenario; no se ejecutó H.4 ni se verificaron nuevamente los binarios o controles técnicos. La ficha real requerirá referencia vigente y autorización expresa tras la aceptación CDI. A06 debe comprobar continuidad independiente desde GitHub y declarar cobertura y limitaciones conforme a Acceptance Criteria §4.1; no confundir esta revisión proporcionada con la aceptación integral PT0.7. F1 sigue no autorizada.

### 2.4 A06 — continuidad independiente

Informe independiente aportado por Dirección sobre `0f5effdd9ecde14d69b750ec813e801136d9b857`: APTO CON SALVEDADES. Declara recuperación directa de 14 maestros, correspondencia de 14 originales archivados con manifiesto, 14 SVG presentes y referenciados, contraste de metadatos de runs y expediente Git de custodia, reconstrucción del producto, modelo, autorizaciones y siguiente gate H.4. Excluye inspección binaria, recálculo de huellas, revisión visual y comprobación exhaustiva PT0.7. Salvedad: punto único no explicitaba PT0.3 (7/8), preview privada ni controles restantes PT0.7. Se incorporan en §1.2 y secuencia de continuidad; contrastados con Source Map, Technical Baseline y Acceptance Criteria. Se conserva dictamen original; no se declara nueva auditoría independiente ni cierre PT0. A07 aceptada expresamente por Dirección el 2026-12-09; H.4 posterior con autorización propia.

### 2.5 A07 — aceptación integral CDI

Dirección aprueba expresamente el cierre de la consolidación de los 14 maestros sobre `0bffbe2c0abb44fc9140fb4865df06420a4d4d70`. A01–A07 cerradas en su alcance documental; se preserva el dictamen independiente A06 y sus limitaciones. Siguiente actuación: preparar ficha H.4 de LINUX-002 y obtener autorización expresa. PT0 permanece abierto, incluidos PT0.3, preview privada, B/C y controles restantes PT0.7; F1 no autorizada. No repetir auditoría CDI sin causa material.

### H.4 — cierre etapa A

Dirección aprueba expresamente H.4 el 2026-12-09 sobre base documental `b1d52cfbf01e061f5baff7a04d7d39804f75142d`, candidato `e3c9c84cf36f3b2bbe73bc4a0bdc3cca0d70928f`, R04 18/18 PASS y custodia H.2, H.3 integrada. Dictamen APTO: etapa A cerrada exclusivamente en alcance sintético Linux, sin nuevas pruebas ni API. R02 permanece FAIL CONTROLADO; EXDEV explicación plausible no demostrada retrospectivamente. B y C requieren autorización propia; PT0 abierto y F1 no autorizada.

Siguiente: especificar B (cuatro jobs sintéticos, Git local, cero API), sin ejecución hasta autorización expresa.

### Etapa B — preparación documental

Arquitectura J01–J04, C01–C08, B01–B12 y plan B.1–B.4 persistidos por solicitud expresa de Dirección. B.1: recuperación y revisión estática realizadas sobre candidato Linux `e3c9c84cf36f3b2bbe73bc4a0bdc3cca0d70928f` y antecedente `5a61d95825417d1c48f985c309ff8c8385086826`; diez de once archivos históricos idénticos, test_jobs.py modificado. Dictamen APTO para preparar ficha. Diagrama J02 y requisitos de adaptación integrados en Plan Maestro; entregables E01–E07 en Work Packages. Git bundle y plantilla inactiva son propuestas pendientes de aprobación técnica. Ficha [PT0-TRANS-04B-B.1](PT0-TRANS-04B-B.1.md) aprobada expresamente el 2026-12-10 (60 minutos, 3 ciclos, Git bundle y plantilla inactiva); sin push remoto ni Actions. Siguiente: entregar encargo a Codex Cloud y ejecutar B.1 dentro de alcance. Autorización no consumida; no se han ejecutado pruebas ni modificado código. Sin implementación, ejecución, API ni push del circuito autorizados.

#### Incidencia de arranque B.1 — 2026-12-10

Codex informa BLOCKED antes de editar: checkout limpio work en b77a2f8e169aa7adc503778dd464888b600fd81b, divergencia reportada 205/1564 respecto a base autorizada e3c9c84cf36f3b2bbe73bc4a0bdc3cca0d70928f. Fuentes recuperadas, revisión de maestros incompleta; E01–E07 y pruebas sin ejecutar, sin candidato ni diff, cero API/Actions/escrituras remotas según informe. Preservar work; propuesta de recuperación mediante fetch focal y cambio de checkout a base exacta sin reset, merge, rebase ni worktree. Autorización complementaria concedida. Dirección autoriza expresamente la recuperación del checkout Cloud preservando la rama work y la reanudación de PT0-TRANS-04B-B.1 con los límites originales (60 minutos, 3 ciclos de corrección técnica, máximo una corrección por escenario, cero API del circuito, cero Actions, cero push remoto del candidato). Recuperar referencia focal, verificar SHA exacto e3c9c84cf36f3b2bbe73bc4a0bdc3cca0d70928f, seleccionar checkout sin modificar work, sin reset, merge, rebase ni nuevo worktree. Completar preflight y reanudar E01–E07 si todos los controles pasan; detener ante divergencia o impedimento. No amplía ni reinicia implícitamente presupuesto consumido. Fecha: 2026-12-10. Recuperación aún no ejecutada; siguiente entregar prompt de reanudación a Codex Cloud.

#### Resultado comunicado B.1 — 2026-12-10

Codex informa APTO para revisión independiente B.2; no equivale a aceptación independiente. Recuperación base e3c9c84cf36f3b2bbe73bc4a0bdc3cca0d70928f y preservación work b77a2f8e169aa7adc503778dd464888b600fd81b. Reporta 34 pruebas PASS incluidas S01–S14, seis archivos en allowlist, diff protegido vacío, J03 bundle y J04 importación de mismos bytes en otro repositorio sintético, integridad/alcance/estado obsoleto/concurrencia local PASS. J02 sin capacidades AppArmor y Bubblewrap namespace fallido, parada sin propuesta; J03 usó propuesta de control. Transferencia hospedada y J02 efectivo pendientes; Astro BLOCKED por ejecutable ausente. Un ciclo técnico, ventana observada ~17 min incluida espera, cero API del circuito, Actions, nuevas dependencias y escrituras remotas según informe. Candidato sin commit en /workspace/TGCV; INFORME.md, candidate.patch y evidence/ en /workspace/scratch/PT0-TRANS-04B-B.1/. No se han inspeccionado independientemente estos archivos. Autorización B.1 utilizada; no reanudar implementación ni iniciar B.3. Dirección aprueba recuperación B.2.1 de solo lectura: exportar informe, diff completo (incluidos archivos nuevos), evidencias, identidad Git, inventario y manifiesto SHA-256 a paquete temporal privado; preservar candidato sin commit, sin push, sin Actions ni nuevas pruebas. Verificación independiente pendiente de recepción; no declarar cierre formal ni autorizar push.

#### B.2.1 — cierre técnico y continuidad (2026-12-10)

Transferencia e integridad APTO: [custodia](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/blob/52ed766a8066ef562e416703ffa6530bafffd946/PT0/TRANS-04B/B.2.1/PT0-TRANS-04B-B1-review.tar.gz), 30091 bytes, SHA-256 `fdc8af59017474bb4509aece885e9961ad5682d87550d66cf553dde994041bbb`, 62/62 hashes, 63 archivos. Actions deshabilitado por confirmación administrativa; API no disponible. Dirección establece DEC-CLOUD-EXCHANGE-001. Siguiente B.2.2, revisión independiente E01–E07; sin activación, ejecución ni modificación del candidato. PT0 abierto; F1 no autorizada.

#### B.2.2–B.2.4 — revisión independiente estática (2026-12-10)

B.2.2: cobertura material E01–E07, 7/7; seis archivos dentro del perímetro; aplicación independiente del parche y revisión funcional exhaustiva pendientes. B.2.3: APTO CON OBSERVACIONES; J04 importa objetos Git de J03, sin reaplicar corrección; ARQ-01 enlaces de runs sintéticos, ARQ-02 etiquetas de navegador sintéticas, ARQ-03 límites específicos de PoC (6 objetos, 8 KiB). B.2.4: APTO CON RESERVAS; SEG-01 identidad y modo exactos de AppArmor, SEG-02 denegación efectiva de red, SEG-03 evidencias externas de credenciales y protección, SEG-04 presupuesto total J02. Arquitectura y diagrama integrados en [Master Plan](https://github.com/jcarmonabastida-pixel/TGCV/blob/321d778272456e736306902d2bb3cf1ba9cf425c/06_WEB/development/TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md#confinamiento-efectivo-de-j02--arquitectura-de-seguridad-de-b). Comparación exhaustiva LINUX-002 pendiente; pruebas locales comunicadas, no repetidas; B04/B05 hospedadas no acreditadas. Siguiente B.2.5, después B.2.6 consolida reservas y condiciones previas a B.3. Sin autorización de ejecución hospedada ni cambios técnicos.

#### B.2.5 — pruebas, regresión y protección (2026-12-10)

APTO CON RESERVAS para consolidar B.2.6, no para activar B.3. Revisión independiente del informe, unit-tests.log, web-validate.log y parche test_jobs.py del expediente privado B.2.1, contrastado con test_jobs.py y test_feedback.py de la base e3c9c84cf36f3b2bbe73bc4a0bdc3cca0d70928f. Log: 34/34 OK en 2.038 s (12 B, 7 negativas nuevas, 15 históricas S01–S14 y control adicional); no repetidas independientemente. B01 usa vector de control J02, B04 solo sintaxis en suite y parada separada reportada, B05 negativas ZIP; B08/B09 locales. REG-01: restaurar prueba automatizada de parada segura J02 ante plataforma no apta y exigir causa de rechazo específica en negativas nuevas, no solo retorno no cero. REG-02: B12 amplía rutas protegidas pero cambia referencia histórica 7052a8cd66058cd047e8372d0019e4bd9d70b843 a base técnica; verificar continuidad histórica y aplicar parche independientemente sobre base exacta antes de dictamen final. REG-03: npm run validate sin resultado (astro not found, 127); no declarar PASS ni instalar sin autorización. B04/B05 y matriz hospedada pendientes; no ejecutar candidato ni Actions. Siguiente B.2.6: consolidar ARQ, SEG y REG, determinar correcciones y gates; B.3 no autorizada.

#### PT0-CLOUD-TRANSFER-001 — T01/T02 (2026-12-10)

T01 BLOCKED según dos informes de Codex: generación en /workspace/shared/downloads/ PASS, descarga al usuario no acreditada; no se recibió archivo. Dirección aprueba expresamente T02: tres repositorios, TGCV canónico, TGCV-Evidence exclusivamente custodia permanente, TGCV-Exchange privado para intercambio temporal, sustituible por entrega nativa acreditada. Suspender intercambio temporal en Evidence. T03 creación/configuración pendiente, T04 acreditación bidireccional, T05 reconciliación integrada, T06 cierre; B.2.6 en espera. No borrar expedientes existentes ni activar Actions.

#### PT0-CLOUD-TRANSFER-001 — T03 (2026-12-10)

Dirección confirma configuración administrativa de TGCV-Exchange. Repositorio privado ID 1490636400, rama main, acceso ChatGPT lectura/escritura comprobado; inicialmente solo README. Actions deshabilitado por confirmación administrativa, API de permisos no accesible. Política [EXCHANGE_POLICY.md](https://github.com/jcarmonabastida-pixel/TGCV-Exchange/blob/f17cae82a5f9a71daf6ea2845d6d2ec8b7f9dda1/EXCHANGE_POLICY.md) persistida y relectura exacta, cero runs push. T03 completado en alcance administrativo y documental; acceso efectivo Codex y transferencia bidireccional pendientes T04. Plazo máximo y cadencia de renovación pendientes de Dirección; no borrado automático. T05 reconciliación y T06 cierre pendientes; B.2.6 en espera.

#### PT0-CLOUD-TRANSFER-001 — T04 cierre técnico (2026-12-10)

T04.1 PASS según informe Codex Cloud, desafío commit d9f553ec69783551e4ac1d807afc99dd83ad797f, 84 bytes, SHA-256 25385a1e9cf541cf18457f96acc2e351b06696b0c5e0e869940a1e28cbd7b6d2. T04.2 PASS independiente ChatGPT: TGCV-Exchange privado, main=7dcdf1a1fa74bfc1b447d058d825170162fd43ee, response.txt único archivo de commit, recuperado en dicho commit, 103 bytes, SHA-256 e79d81ead1ab5f6484ec0ff95bddb117d79146ae53ad5bf578ad9b9e062006a1, contenido exacto, 0 Actions push. Transferencia bidireccional de texto inocuo acreditada, no binarios voluminosos, automatización ni limpieza; Actions deshabilitado según confirmación administrativa. Siguiente T05 reconciliación documental integrada, T06 comprobación cierre y posterior B.2.6. Sin modificar candidato ni iniciar Actions.

#### PT0-CLOUD-TRANSFER-001 — T05 integración (2026-12-10)

Arquitectura DEC-CLOUD-EXCHANGE-002 integrada en los 14 maestros, incluidos ambos AGENTS, Plan Maestro con Mermaid, Workflow, Initial Prompt, Work Packages, fuentes, evidencias, línea base, aceptación y registro de decisiones. Custody Policy actualizada en f1691655055b07c99a6c941e249e01b68cf99fa3. T06 pendiente: auditoría cruzada, verificación de política y runs, revisión de referencias y estado vigente. B.2.6 no iniciado.

#### PT0-CLOUD-TRANSFER-001 — T06 cierre documental (2026-12-10)

APTO en alcance documental y transferencia de texto inocuo. Auditoría 14/14 maestros, regla anterior solo como antecedente sustituido; referencias operativas de custodia actualizadas, ambas políticas coinciden por commit y main (Evidence blob 9db7069c202e1bb39f57a69a77e56dca00373980; Exchange blob 42758df9569c88db4365ff546baa666a572f23a2). Comparación 6bed03f6f0fa327b8a64b9918d09763d54533a13..39e69ad7edaf83fe5dbc74e8ac521c927cb28395 limitada a 14 maestros; 17 commits con cero runs push. Mermaid revisado en fuente, renderizado no acreditado. T01 BLOCKED no generalizable; T04 texto PASS, binarios grandes, renovación y borrado histórico no acreditados; Actions por confirmación administrativa. No eliminar expedientes ni pruebas. Siguiente B.2.6 revisión integrada ARQ01–03 SEG01–04 REG01–03, sin autorización B.3 ni F1.

## 3. Consolidación y mantenimiento

Los catorce documentos son Development Master Plan, Codex Workflow, Codex Initial Prompt, AGENTS.md raíz, web/AGENTS.md, Work Packages, Acceptance Criteria, Technical Baseline, Authorized Source Map, Source Inventory, Local Sources Configuration Guide, Evidence Artifact Register, Development Decision Register y Development Progress. Referencias recientes: [Evidence Artifact Register 6fc67f3](https://github.com/jcarmonabastida-pixel/TGCV/commit/6fc67f3972054af1d1fe07941a1214e2cea2172f), [Decision Register e00a536](https://github.com/jcarmonabastida-pixel/TGCV/commit/e00a5363dc39d5438f393b77a99132c7ee609dc9). La auditoría final debe fijar una referencia común, verificar cobertura histórica y vigencia, anclajes, diagramas, fuentes, permisos, gates y recuperación independiente.

En cada avance registrar paquete, base y candidato SHA, autorización y consumo, actividad, resultados y procedencia (observación directa o informe), evidencias y custodia, limitaciones, dictamen, maestros afectados, commit verificado y siguiente paso. Actualizar el punto único de continuidad y los maestros normativos correspondientes. No acumular instrucciones contradictorias ni depender del chat.

## 4. Registro cronológico íntegro anterior

Archivo histórico de los catorce maestros: [manifiesto](archive/2026-12-09/GIT_BLOB_MANIFEST.tsv). Recuperación de 30 activos originales en `d4b9f4cd5a2cc87b1af40425a849e93ccc42ada7`; reconciliación de doce maestros en `5fe7317228bef17e2924eaa62ff801dc57a6720b`. Ambas escrituras verificadas, cero ejecuciones Actions. Divergencia respecto de `6fc67f3972054af1d1fe07941a1214e2cea2172f` resuelta selectivamente en contenido, sin fusión ni reescritura del historial; A01 cerrado tras comprobar referencias externas y precisar los controles R04; auditoría integral y aceptación pendientes.

El registro completo anterior se conserva **sin modificaciones** en [la versión Git fijada e00a536](https://github.com/jcarmonabastida-pixel/TGCV/blob/e00a5363dc39d5438f393b77a99132c7ee609dc9/06_WEB/development/TGCV_WEB_DEVELOPMENT_PROGRESS.md), blob `854f66389f2c9d5f0862dd8c952bc194d927c678`. Incluye los antecedentes PT0, CD1, autorizaciones, incidentes, pruebas, hashes, runs, decisiones y cierres. Esta referencia permanente evita duplicar casi 380.000 caracteres en el documento operativo. Las instrucciones y próximos pasos de aquel registro son históricos cuando contradicen el punto de continuidad actual. Las autorizaciones consumidas no se renuevan. Para nuevas entradas cronológicas, añadirlas en este apartado con fecha y referencia, actualizando simultáneamente el punto de continuidad.



### PT0-TRANS-04B · B.2.6 — autorización (2026-12-10)
Dirección autoriza expresamente paquete integrado C01–C04 (ARQ01–03, SEG01–04, REG01–03), 60 minutos, tres ciclos técnicos, npm ci con dependencias declaradas, encargo Codex Cloud y persistencia documental. Ficha normativa del encargo [B.2.6](https://github.com/jcarmonabastida-pixel/TGCV/blob/08124a70f3f4c9a4dba2a1b9c06d25cedeaafb21/06_WEB/development/PT0-TRANS-04B-B.2.6.md), relectura exacta PASS. Siguiente: ejecución del encargo en Codex Cloud y revisión independiente; ejecución aún no acreditada. Sin commit/push del candidato, Actions, main, B.3 ni F1. Pendientes hospedados separados; transferencia binaria Exchange no acreditada.


### B.2.6 — resultado comunicado y autorización de transferencia (2026-12-10)
Codex comunica APTO PARA REVISIÓN INDEPENDIENTE local: recuperación B.1 sobre base exacta, 40 pruebas Python PASS (34 anteriores incluidas), J02 parada j02-platform, J04 importa 551 bytes J03, protección/sintaxis PASS, npm ci y npm run validate PASS (8 unitarias, build), manifiestos intactos. ARQ01–03 y SEG01–04 pendientes hospedados; SEG02 abierto: aislamiento namespace y denegación conexión no acreditan filtro seccomp apertura sockets IPv4/IPv6 de LINUX-002. Expediente /workspace/scratch/TGCV-B2-correcciones.yeOhlc/PT0-TRANS-04B-B2-correcciones-review.tar.gz, 25271 bytes, SHA-256 7c1510d1d9d0a283c381dc9fed39d7f564efdf0392e2cb3417127bacf34c2656. Transferencia inicialmente BLOCKED por prohibición de commits. Dirección autoriza expresamente excepción: un commit y push exclusivamente del expediente existente a TGCV-Exchange, ruta PT0/TRANS-04B/B.2.6/, verificación remota y recuperación independiente, persistencia documental. Sin modificar candidato, repetir pruebas, Actions, custodia permanente ni B.3/F1. Recepción y revisión pendientes; resultados aún comunicados, no verificados independientemente.


### B.2.6 — recepción independiente del expediente (2026-12-10)
TGCV-Exchange privado, commit fb8b774668b993ea1c022d813b1f2760ee665a4f, único archivo PT0/TRANS-04B/B.2.6/PT0-TRANS-04B-B2-correcciones-review.tar.gz. ChatGPT recuperó contenido GitHub base64, decodificó y calculó SHA-256 independientemente: 25271 bytes; 7c1510d1d9d0a283c381dc9fed39d7f564efdf0392e2cb3417127bacf34c2656, ambos PASS. Consulta de runs push del commit: 0. Recepción e integridad PASS; inspección interna tar.gz, manifiesto, diff y revisión técnica E01–E07 aún pendientes. SEG02 permanece abierto por diferencia seccomp IPv4/IPv6 frente a aislamiento namespace. No B.3/F1, Actions, custodia permanente, ni candidato publicado.


### B.2.6 · R01 — extracción e inventario (2026-12-10)
PASS independiente: expediente Exchange fb8b774668b993ea1c022d813b1f2760ee665a4f recuperado y descomprimido en memoria; 25271 bytes comprimidos, SHA-256 7c1510d1d9d0a283c381dc9fed39d7f564efdf0392e2cb3417127bacf34c2656; TAR 102400 bytes, 18 entradas (2 directorios, 16 archivos), 15/15 hashes SHA256SUMS coincidentes, cero archivos no listados salvo manifiesto, cero duplicados/rutas inseguras/tipos no permitidos/cabeceras inválidas. Inventario 10 archivos (5 modificados, 5 nuevos); candidate.patch 62462 bytes SHA-256 175ad3897e9aff7d48d751fbd57f4a4d51b28c499da722bfb66c2cfc3602365e. R01 cerrado; R02 aplicación independiente, alcance y cotejo de hashes del candidato pendientes. Sin ejecución de pruebas del candidato ni modificación técnica. SEG02 abierto; B.3/F1 no autorizadas.


### B.2.6 · R02 — identidad, alcance y continuidad (2026-12-10)
PASS revisión estática independiente: base e3c9c84cf36f3b2bbe73bc4a0bdc3cca0d70928f, cinco originales recuperados y cinco nuevos ausentes en base; 28 hunks reconstruidos en memoria sin conflicto, 68585 bytes, 10/10 tamaños y SHA-256 coincidentes con inventario; 10/10 rutas autorizadas, ninguna externa. Comparación Git 7052a8cd66058cd047e8372d0019e4bd9d70b843...e3c9c84: cuatro commits posteriores, cero divergencia. B12 conserva 15 pruebas históricas, amplía diff protegido respecto a base técnica y exige exactamente dos altas de workflows en rutas históricas, coincidentes con comparación remota. REG02 conforme en revisión estática; B12 PASS reportado en log 40 pruebas/2.351s, no repetido independientemente. R02 cerrado PASS estático; R03 siguiente, R04 seguridad (SEG02 abierto), R05 regresión/validación pendientes. Sin ejecución de código candidato ni publicación técnica; B.3/F1 no autorizadas.


### B.2.6 · R03 — revisión de diez observaciones (2026-12-10)
R03 completado APTO CON RESERVAS exclusivamente para continuar R04. ARQ01, ARQ02, SEG01, REG01, REG02, REG03 favorables en revisión estática/documental; ARQ03 reserva contraste exhaustivo límites de recursos git_adapter.py; SEG03 reserva cobertura y eficacia observador externo; SEG04 reserva presupuesto integral y terminación; SEG02 abierta por ausencia de filtro específico seccomp y falta de equivalencia con denegación de apertura de sockets IPv4/IPv6 LINUX-002. Siete observaciones ARQ01–03 y SEG01–04 pendientes de acreditación hospedada. Evidencias recuperadas del expediente Exchange fb8b774668b993ea1c022d813b1f2760ee665a4f: 40/40 Python, 8/8 Vitest, npm validate exit 0, manifiestos intactos, no repetición independiente. R04 siguiente: comparación exhaustiva LINUX-002, resolver diferencia de garantías y reservas de seguridad; R05 regresión/validación y dictamen final pendientes. No aceptación del candidato ni autorización B.3/F1, sin ejecución de código ni activación de workflows.


### B.2.6 · R04 — equivalencia de seguridad (2026-12-10)
Revisión estática R04 completada: NO APTO para aceptación del candidato actual; APTO para preparar intervención focalizada, aún no autorizada. Referencia LINUX-002 recuperada de e3c9c84cf36f3b2bbe73bc4a0bdc3cca0d70928f (linux/workflow.yml, probe.sh, protection.py). V07 exige seccomp activo, namespace separado y denegación apertura sockets IPv4/IPv6; candidato no incorpora filtro específico. D03–D06 cobertura parcial; observación externa y terminación efectiva pendientes. J02 timeout global 180s, apt 45s por operación, corrector 20s; git_adapter.py prlimit AS 512 MiB, fsize 8 MiB, CPU 8s, timeout 12s por operación acotada; cobertura acumulada pendiente. Propuesta CF01 recuperar seccomp conservando Bubblewrap directo; CF02 protección D03–D08 y observación externa; CF03 presupuesto y terminación sin residuos; CF04 cobertura integral recursos Git. Preservar arquitectura y regresión existente. Sin ejecución independiente ni recuperación de artefactos históricos hospedados en R04. R05 siguiente para dictamen integrado y preparación de paquete sujeto a autorización. B.3/F1 no autorizadas. No publicación técnica ni activación workflows.


### B.2.6 · R05 — dictamen final independiente (2026-12-10)
Revisión R01–R05 concluida: NO APTO para aceptación del candidato actual, APTO para preparar corrección focalizada CF01–CF04. R01/R02 PASS; R03 reservas; R04 equivalencia insuficiente. Referencia inmutable Exchange fb8b774668b993ea1c022d813b1f2760ee665a4f, SHA256 7c1510d1d9d0a283c381dc9fed39d7f564efdf0392e2cb3417127bacf34c2656. Regresión de referencia 40 Python y 8 Vitest, validate exit 0 según evidencia recuperada, no repetición independiente. Propuesta B.2.7: CF01 seccomp V07; CF02 protección D03–D08 y observación externa; CF03 presupuesto y terminación; CF04 límites Git individuales y acumulados. Preservar arquitectura, alcance autorizado anterior y controles favorables; cualquier ampliación requiere autorización. Propuesta pendiente de Dirección, no ejecución autorizada. B.2 permanece abierto, B.3/F1 no autorizadas. Acreditación hospedada pendiente. Sin ejecución técnica ni activación de workflows.


### B.2.7 — autorización de Dirección (2026-12-10)
Dirección autoriza CF01–CF04, 60 minutos, tres ciclos, npm ci si necesario, encargo Codex Cloud y persistencia/verificación documental. Ficha normativa [B.2.7](https://github.com/jcarmonabastida-pixel/TGCV/blob/55c777d32973902095025bd3dde7e0066c670b3b/06_WEB/development/PT0-TRANS-04B-B.2.7.md), relectura exacta PASS. Siguiente: ejecutar encargo Cloud; ejecución aún no acreditada. Transferencia Exchange requiere autorización específica; sin commit/push candidato, Actions, main, B.3/F1.


### B.2.7 — resultado Cloud BLOCKED (2026-12-10)
Resultado reportado por Codex Cloud, pendiente de verificación independiente: Bubblewrap falla uid_map por filesystem solo lectura e interfaces AppArmor ausentes; parada j02-platform. CF01–CF04 pendientes, sin candidato B.2.7. Reconstrucción B.2.6 exacta, 15/15 hashes manifiesto, 10/10 archivos, 40 Python regresión, 11 LINUX-002, validate y 8 Vitest PASS reportados; manifiestos dependencias intactos. Expediente preservado /workspace/work/PT0-TRANS-04B-B.2.7-BLOCKED.tar.gz, 124130 bytes, SHA256 cec3584d7f86671f7fe45763690f175f524267ab3726f31dee536c87b36be646. Sin transferencia, commits/push candidato ni Actions según informe. Siguiente: autorización específica de transferencia Exchange, recepción independiente y revisión de dependencia entre implementación CF01–CF04 y acreditación hospedada; no repetir ejecución idéntica. B.2 abierto, B.3/F1 no autorizadas.


### B.2.7 BLOCKED — autorización de intercambio (2026-12-10)
Dirección autoriza exclusivamente un commit y push del expediente existente /workspace/work/PT0-TRANS-04B-B.2.7-BLOCKED.tar.gz (124130 bytes, SHA256 cec3584d7f86671f7fe45763690f175f524267ab3726f31dee536c87b36be646) a TGCV-Exchange privado, main, PT0/TRANS-04B/B.2.7/PT0-TRANS-04B-B.2.7-BLOCKED.tar.gz, conforme DEC-CLOUD-EXCHANGE-002. Verificar privacidad, política Actions deshabilitadas, único archivo, identidad remota y hash; preservar original hasta recepción independiente. Autorizadas recepción, revisión independiente documental y persistencia/verificación. No nuevas ejecuciones técnicas, cambios candidato, escrituras TGCV-Evidence, Actions, B.3/F1. Transferencia aún pendiente.


### B.2.7 BLOCKED — transferencia fallida por pérdida de acceso intersesión (2026-12-10)
Codex Cloud reporta que el expediente original de 124130 bytes /workspace/work/PT0-TRANS-04B-B.2.7-BLOCKED.tar.gz no existe en el nuevo entorno y búsqueda por nombre/tamaño negativa. Sin commit ni push, sin recuperación remota, sin comparación SHA256 del original, sin expediente recibido; transferencia BLOCKED, no declarar evidencia perdida definitivamente ni inventar un reemplazo idéntico. GitHub get_repo confirma TGCV-Exchange privado, main predeterminada y permiso admin de conexión; consulta actions/runs total_count=0; comprobación de Actions deshabilitadas NO acreditada: endpoint de configuración no accesible por herramienta (rechazo de URL), Codex informó HTTP 403. Siguiente autorizado: explorar recuperación en sesión original/artefactos ya custodiados y verificar configuración administrativamente; no regenerar y atribuir identidad al archivo ausente. No reejecución técnica, candidato, Actions, B.3/F1. Autorización de transferencia original permanece sin consumir, condicionada a localizar y verificar bytes idénticos.


### B.2.7 — confirmación administrativa y referencia de tarea (2026-12-10)
Dirección confirma expresamente Actions Disabled en TGCV-Exchange. Confirmación administrativa, no lectura API. Dirección facilita enlace de tarea original https://chatgpt.com/local/6b1a0ad5-cd3c-83eb-9d3b-9d3bf4c7907d; acceso a filesystem original no acreditado. Pendiente único de transferencia: localizar original y verificar tamaño 124130 y SHA256 cec3584d7f86671f7fe45763690f175f524267ab3726f31dee536c87b36be646. Autorización previa vigente; no regeneración ni ejecución técnica autorizada.


### B.2.7 — recepción independiente del expediente y regla de intercambio (2026-12-10)
Transferencia TGCV-Exchange `main` confirmada por commit dc855f336ea9ba4787599238fb733fd949185507: único archivo `PT0/TRANS-04B/B.2.7/PT0-TRANS-04B-B.2.7-BLOCKED.tar.gz`, commit examinado. Recepción independiente desde commit exacto: 124130 bytes, SHA256 cec3584d7f86671f7fe45763690f175f524267ab3726f31dee536c87b36be646 PASS; identidad con hash reportado, igualdad byte-a-byte con original acreditada por Codex, no independiente desde Cloud original. GitHub get_repo Exchange private/main; runs asociados commit push [] y confirmación administrativa de Dirección 'Actions Disabled' ya registrada. AGENTS.md actualizado commit 97c0e2ecac67600fcfb46afa28d7306e50e42647 y web/AGENTS.md commit 712084cb99d408912a873190f274094931c828c0: reutilizar confirmación administrativa vigente; HTTP403 no es bloqueo automático; exigir siempre autorización específica de cada push, integridad, privacidad y ausencia de evidencia contradictoria. Ambas relecturas exactas PASS, resto intacto. Anteriores estados BLOCKED de transferencia históricos, superados por commit recibido; B.2.7 sigue BLOCKED para CF01–CF04, B.2/B.3/F1 sin cierre o inicio. Revisión interna del TAR pendiente; no aceptar CF01–CF04 ni acreditar entorno hospedado.


### B.2.7 — reorganización operativa acordada (2026-12-10)
Dirección acepta desacoplar implementación CF01–CF04 de acreditación efectiva hospedada. Recepción expediente BLOCKED completada: 15 archivos, 14/14 hashes internos verificados, parche B.2.6 SHA256 175ad3897e9aff7d48d751fbd57f4a4d51b28c499da722bfb66c2cfc3602365e. Propuesta de ejecución: B.2.7-A desarrollo Cloud, análisis estático, pruebas unitarias/negativas y regresión; incapacidad de plataforma bloquea solo pruebas dependientes, nunca habilita corrector real sin confinamiento. B.2.7-B revisión independiente del candidato y evidencias; B.3 acreditación efectiva en runner compatible previa autorización expresa. Mantener CF01–CF04, perímetro, garantías, fail closed, límites y separación de autorizaciones. No se autoriza todavía nueva ejecución técnica ni B.3/F1; preparar ficha revisada y solicitar autorización. Incorporar transferencia del expediente en misma sesión si específicamente autorizada, conforme AGENTS vigentes; no presumir persistencia intersesión.


### B.2.7-A — autorización expresa (2026-12-10)
Dirección autoriza implementación CF01–CF04 desacoplada de acreditación hospedada, límites originales, npm ci si necesario, encargo Cloud, transferencia en misma sesión y persistencia documental. Ficha normativa 06_WEB/development/PT0-TRANS-04B-B.2.7-A.md fijada en 26629de52987008c8244f1090ded2be346b55f48, relectura exacta PASS. Excepción única commit/push expediente Exchange privado main en ruta especificada, no candidato. Siguiente ejecución Cloud y revisión independiente B.2.7-B; ejecución aún no acreditada. B.3, Actions y F1 no autorizadas.


### Reconciliación de especificaciones Learning (2026-12-10)
Fuente canónica verificada en strategy/transformational-value-learning:05_ASSETS/TRANSFORMATIONAL_VALUE/learning-resources/interactive/TV_INTERACTIVE_RESOURCES_SPECIFICATION.md, v1.0, blob d18ee0c0656384b95037763bc2868bbdbcba603f. TV-CE-001–003 especificados; catálogo global, aprobación integral e implementación pendientes. Reconciliados ambos AGENTS, Master Plan, Authorized Source Map, Initial Prompt, Workflow, Acceptance Criteria, Technical Baseline y Local Sources Configuration Guide; Source Inventory y Work Packages ya contienen referencia y estado parcial; Evidence Artifact Register sin impacto directo. SP2 autoridad editorial, SP4 implementación; fijar revisión autorizada por paquete. Sin cambios editoriales, técnicos ni autorización de implementación o publicación. B.2.7-A no alterado.


### B.2.7-A recibido / B.2.7-B revisado independientemente (2026-12-10)
Codex Cloud reporta CF01–CF04 implementados en parche no integrado sobre base exacta `e3c9c84cf36f3b2bbe73bc4a0bdc3cca0d70928f`. Expediente E01–E07 transferido a TGCV-Exchange `main`, [commit `02e57da1137cef32e868df194978e2bda52680d5`](https://github.com/jcarmonabastida-pixel/TGCV-Exchange/commit/02e57da1137cef32e868df194978e2bda52680d5), ruta `PT0/TRANS-04B/B.2.7-A/PT0-TRANS-04B-B2.7-A-review.tar.gz`. Recepción binaria independiente PASS: 37262 bytes, SHA-256 `06b2b0d2c5acaf40a7e9fbfeadf30d36304536aa4bf5f7be035745459c84c75e`, 20 miembros y 19/19 sumas internas verificadas; commit único archivo, Exchange privado, cero runs push asociados. Cabeza remota técnica sigue en base exacta. Revisión estática del parche de 13 rutas, E02/E03/E05 y logs E04/E06: sin contradicción estática identificada; evidencia local Codex 40/40 Python, 11/11 CF, 11/11 LINUX-002, 8/8 Vitest y build completo (no reejecutada independientemente). Primera validación Astro falló por telemetría y repetición pasó deshabilitándola. **Dictamen B.2.7-B: APTO CONDICIONADO PARA PREPARAR B.3**, solo documental/integridad/estática; no demuestra seguridad efectiva hospedada ni funcionamiento del circuito. Revisión persistida en [work-packages/PT0/PT0-TRANS-04B-B.2.7-B-INDEPENDENT-REVIEW.md](work-packages/PT0/PT0-TRANS-04B-B.2.7-B-INDEPENDENT-REVIEW.md). **B.2 ABIERTO; B.3, Actions y F1 NO AUTORIZADOS.** Próxima decisión: definir y solicitar autorización de B.3 con alcance y límites concretos, sin activar plantilla antes.


### B.3-P01 — autorización expresa (2026-12-10)
Dirección autoriza reconstrucción exacta en Codex Cloud, 30 minutos, un ciclo, npm ci si necesario y persistencia documental de resultados, conforme a ficha [B.3-P01](work-packages/PT0/PT0-TRANS-04B-B.3-P01.md), commit e702f63fe3d9e0d854fecee75d519b8ec2d22e61. Sin commit/push candidato, Actions, activación de workflow ni F1. Ejecución pendiente; transferencia nueva requiere autorización específica.


### B.3-P01 — resultado de reconstrucción comunicado y P02 preparada (2026-12-10)
Codex Cloud reporta **APTO para revisión de reconstrucción exacta**: rama técnica sin commit/push en base `e3c9c84cf36f3b2bbe73bc4a0bdc3cca0d70928f` (cabeza remota verificada independientemente), árbol de candidato `509374cd09987647f1310f229cc21c78944b508b` y SHA-256 de E01.diff `07e63907f510b70cd8912dac053f311e80f204a2c02534b918dba3111666936b`, **identidades reportadas por ejecutor, no repetidas aquí**. Parche de 13 rutas, inventario, sintaxis y perímetro PASS reportados. Python: primera ejecución 39/40 por checkout superficial incompleto (B12); descarga exacta del histórico `7052a8cd66058cd047e8372d0019e4bd9d70b843`, repetición focalizada B12 PASS; 11/11 CF, 11/11 LINUX-002, npm ci, validate 8/8 Vitest y build PASS reportados. Manifiestos intactos, cero candidato publicado. Expediente original Exchange `02e57da1137cef32e868df194978e2bda52680d5` custodiado. Resultado registrado en [ficha P01](work-packages/PT0/PT0-TRANS-04B-B.3-P01.md).
Comprobación independiente GitHub: `main` aún `b77a2f8e169aa7adc503778dd464888b600fd81b`; registro manual `.github/workflows/tgcv-web-feedback-linux-002.yml` inerte en main, blob `709b25d9aedc79526586e6cea9e5262bdfce5ca3`, estado API `active` como registro; la rama técnica tiene el workflow histórico en la misma ruta, blob `6a1c7058d2c4bbcd89815e86e3f39ff9f28ec22a`. La compatibilidad de inputs `reviewed_control_sha` en main frente a `case` en plantilla nueva exige revisión; no presumir dispatch correcto. Preparación **DOCUMENTAL** de [B.3-P02](work-packages/PT0/PT0-TRANS-04B-B.3-P02-PREPARATION.md): comparar los tres archivos y diseñar sustitución única en la rama técnica, revisión de controles, solicitar autorización separada de preparación efectiva, commit y ejecuciones. **B.2 ABIERTO. P02 implementación, Actions y F1 NO AUTORIZADOS.**


### B.3-P02 — autorización de preparación aislada (2026-12-10)
Dirección autoriza exclusivamente preflight técnico y preparación aislada conforme a [ficha P02](work-packages/PT0/PT0-TRANS-04B-B.3-P02-PREPARATION.md), commit 4c48aeff62983184edf70aac60db6551894d47c3. Sin instalación de plantilla activa, commit técnico, push, modificación de main ni Actions. Resolver compatibilidad de inputs y presentar delta e identidad verificables antes de solicitar autorización de activación. B.2 abierto; ejecución pendiente.


### B.3-P02 resultado / B.3-P03 propuesta (2026-12-10)
P02 reportado APTO condicionado: árbol activado cd8eaf80d3750c4db15606e137cb0ac80fccd2e1, delta único workflow, SHA256 133360f2a814cbc9589449e9fe54d43a1b0ce762424084d3cf4c4b2c3a729742, input único SHA:case, 13/13 casos locales reportados; diff no recibido independientemente. Resultado en ficha P02 commit fc7433e22559b56a2410cd62f526c6b9f6515270. [P03 propuesta](work-packages/PT0/PT0-TRANS-04B-B.3-P03.md) commit a22d50c7730dc3ef91d600059f7fe994d72dd9e7: reconstrucción, verificación material, control de disparadores y publicación de un commit técnico previa autorización expresa; sin main ni despacho Actions. B.2 abierto; P03 ejecución no autorizada.


### B.3-P03 — autorización expresa (2026-12-10)
Dirección autoriza ejecución de [P03](work-packages/PT0/PT0-TRANS-04B-B.3-P03.md), commit 41a2f45c8523185f547e4bb3363ebba73b28b040, Codex Cloud 30 minutos, un ciclo, reconstrucción y verificación exactas, único commit y push fast-forward a web/pt0-feedback-poc, activación manual sin despacho, STOP ante discrepancia o riesgo de ejecución automática, persistencia documental de resultados. Sin main, despacho Actions, F1 ni nueva transferencia Exchange. Ejecución pendiente; B.2 abierto.


### B.3-P03 — STOP sin publicación y corrección documental (2026-12-10)
Codex Cloud reportó STOP antes del commit: E01 exacto (13/13 rutas; árbol 509374cd09987647f1310f229cc21c78944b508b; 19/19 sumas), pero delta P02 sin reproducción material porque su script no estaba en la ficha operativa, y consulta administrativa webhooks HTTP 403; 56/57 YAML históricos analizables, 13 push filtrados, no workflow_run detectado, VIATRA histórico con encabezado workflow_dispatch. Sin commit, push ni despacho; cabezas remotas verificadas independientemente: técnica e3c9c84cf36f3b2bbe73bc4a0bdc3cca0d70928f y main b77a2f8e169aa7adc503778dd464888b600fd81b. Se integró en [P03](work-packages/PT0/PT0-TRANS-04B-B.3-P03.md) la receta completa de reproducción del delta (commit documental 837069d7b17f4d627b3721ec667a139b1cc89808) y el criterio de evaluación de HTTP403 como NOT ACCESSIBLE, nunca PASS de ausencia. Pendientes: preflight material P02, análisis residual triggers y decisión sobre eventual publicación bajo perímetro original. No se reautoriza ni amplía automáticamente el alcance; cualquier nuevo ciclo operativo se someterá a la ficha vigente y su límite. B.2 abierto; B.3.1, B.3.2, F1 sin autorización.


### B.3-P03 — segundo ciclo autorizado (2026-12-10)
Dirección autoriza reanudación de P03, máximo 30 minutos, conforme a ficha commit 978f458b47e271492b39f50dd778cce3239b5a84. Mismo perímetro; verificar reconstrucción, delta, controles pendientes y riesgo residual HTTP403; publicar únicamente si todos los controles se satisfacen. Sin ampliación de permisos, main, despacho Actions, F1 ni transferencia nueva. Pendiente ejecución.


### B.3-P03 — APTO · publicado y verificado independientemente (2026-12-10)
Segundo ciclo completado: Codex reporta delta P02 SHA256 133360f2a814cbc9589449e9fe54d43a1b0ce762424084d3cf4c4b2c3a729742, 13 casos SHA:case, actionlint, YAML, 17 bloques Bash, permisos y diff PASS (no reejecutados por ChatGPT). Comprobación GitHub independiente: [commit 2406d8eb3d28f84920f1e79804c076cbfb89586c](https://github.com/jcarmonabastida-pixel/TGCV/commit/2406d8eb3d28f84920f1e79804c076cbfb89586c), padre e3c9c84cf36f3b2bbe73bc4a0bdc3cca0d70928f, árbol cd8eaf80d3750c4db15606e137cb0ac80fccd2e1, 14 rutas, blob workflow afc7513a7f208dd85218bf05eb8f17d7dd6808f8; cabeza técnica coincide y main continúa b77a2f8e169aa7adc503778dd464888b600fd81b. GitHub Actions asociadas al commit: cero (consultas por SHA y push). Workflow solo workflow_dispatch; API webhooks HTTP403 NOT ACCESSIBLE; no certificar ausencia de hooks externos. [Dictamen P03](work-packages/PT0/PT0-TRANS-04B-B.3-P03.md), commit 899c8c2370f29c2246a06df66eebadb2889b6e7a. **Publicación acreditada, ejecución hospedada pendiente. B.2 abierto, B.3.1/B.3.2 sin autorización, B.4/F1 pendientes.**


### B.3.1 — autorización expresa (2026-12-10)
Dirección autoriza un despacho correction, SHA 2406d8eb3d28f84920f1e79804c076cbfb89586c, vigilancia/cancelación a 30 minutos y recuperación de evidencias, conforme a ficha d3ff691fcacea636faf8ac6672c523ca2c4e8. Preflight obligatorio; conector ChatGPT sin operación de despacho/cancelación disponible, no se ha lanzado. Sin reintentos, main, B.3.2 ni F1.


### B.3.1 — FAIL hospedado y custodia parcial (2026-12-10)
[Run 48560369884](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48560369884), workflow_dispatch, único intento, 13:48:24–13:50:18 UTC, SHA 2406d8eb3d28f84920f1e79804c076cbfb89586c. J01 validate PASS (FAIL sintético esperado en Chromium/Firefox/WebKit); J02 correct FAIL paso «Prepare the LINUX-002 distribution profile» tras dpkg-query -S y exit 1 sin localizar comando concreto; corrector NO EJECUTADO. J03/J04 NOT RUN. B01/B02 PASS limitado transporte/digest J01→J02; B10 PASS parcial vigilancia/parada; CF01 FAIL preparación perfil; demás controles NOT RUN; ninguna corrección o SHA candidato. Artefacto ID 16412892477 (851 B), sha256 eb89045341959c5a258b6d0eb34013972fc1767f9418a6362fada8310a583874; Codex conservó expediente en Cloud, custodia durable aún pendiente. [Ficha y dictamen B.3.1](work-packages/PT0/PT0-TRANS-04B-B.3.1.md), commit 6d7677a125350e37d09953deac7a34ba0ba6c61e. Autorización de una ejecución consumida; no repetir, no lanzar B.3.2. Próximo diagnóstico focalizado sin Actions, autorización independiente antes de activación. B.2/B.3 abiertos y F1 pendiente.


### B.3.1-R01 — autorizado (2026-12-10)
Dirección autoriza un ciclo Cloud de 30 minutos de diagnóstico focalizado J02 y preparación de corrección mínima, ficha dd394d64b920fdb155aa283dd4624f31dc656ae8. Sin commit/push técnico, Actions, main, F1 ni nueva transferencia Exchange. Pendiente ejecución y revisión independiente.


### B.3.1-R01 — candidatura diagnóstica recibida, revisión parcial (2026-12-10)
Codex reporta APTO para revisión, STOP activación: expediente Cloud PT0-TRANS-04B-B.3.1-R01-review.tar.gz SHA256 declarado 35079dd28bc86b286c1da06adf25f0fb385c6fce74b603fb039a52c988e737e3, árbol d9fa67ec465474cfdce77050f9b259b55d012373; contenido y diffs aún no recibidos/verificados independientemente. Verificación independiente de logs LINUX-002 R02 (48308368089) y R04 (48321191416): `bwrap (enforce)`; workflow B.3.1 y observador exigen `bwrap (unconfined)`. Hipótesis principal de incompatibilidad apoyada, comando concreto de exit 1 indeterminado. Publicación/Actions bloqueadas; revisar también observador/integrador. GitHub artefacto B.3.1 ID 16412892477 caduca 2026-12-17T13:49:48Z; custodia durable aún pendiente. [Ficha R01 con revisión parcial](work-packages/PT0/PT0-TRANS-04B-B.3.1-R01.md), commit b7a094ba4f815d04b6985dc8037e34cd6e598d19. No se altera rama técnica ni main.


### B.3.1-R01 — STOP transferencia (2026-12-10)
Expediente original no localizado en Cloud; destino Exchange HTTP404, sin escritura según Codex. ZIP J01 preservado en Exchange commit 3b486c713e8a98cf2d5f78dc88829cf5980263df. R01 no verificable íntegramente; dependencias comprobadas en fuente publicada. Ficha 4ce2320ec94d9cd8f2b0bcf338abe2fd56ff8860. Propuesta R02 nuevo candidato con alcance ampliado y transferencia en misma sesión, pendiente autorización. Sin activación ni Actions.


### B.3.1-R02 — autorizado (2026-12-10)
Dirección autoriza alcance integrado workflow, plantilla, observador, integrador y pruebas focalizadas; 60 minutos máximo dos ciclos, transferencia obligatoria en misma sesión a Exchange privado incluso STOP. Ficha cb7d37ecd2201794ee54c04eae784dc532c051f7. Sin publicación técnica, Actions, main TGCV, B.3.2 ni F1. Pendiente ejecución Cloud y revisión independiente.


### B.3.1-R02 — transferido, revisado independientemente y condicionado (2026-12-10)
Expediente R02 custodiado en TGCV-Exchange commit `a347998f5c5c5e56720bd6c22714e93347a08343` (35687 bytes, SHA256 `d425b56d4df10ee7665cd1b70517171a1d9eff19826c51116972f073ca78f622`); manifiesto (1161 bytes, SHA256 `4e5e9cc03979563a87e47abc7c4e6c0e4a4f88eca991bdcae2f920dfb1899c72`), diff cinco rutas (28324 bytes, SHA256 `7c50eb3a92cadb2348d46c99e9230ede353244973658ff0e5a24101fde4d47a2`), árbol candidato `22b5801281d044d950c411e1b7fd43c3cea52500`. Dictamen independiente: **APTO CONDICIONADO para preparar publicación y validación hospedada; STOP activación/aceptación**; revisión `804b95457b5c9c1a379deb2cf8200da399295c3e`, ficha R02 `bdda82b71774e48134ec2e91ab2ab891c9b1cc67`. Cloud PASS focalizadas 9/9, Linux 11/11 y npm validate (8/8 Vitest/build). B12 ERROR 50/51 y diagnósticos 20/23 errores previos tanto base como candidato, sin alterar. J02→J03 Ubuntu/CF01 NOT RUN. Rama técnica sin nuevo commit/push en base `2406d8eb3d28f84920f1e79804c076cbfb89586c`. Publicación y ejecución requieren dos autorizaciones separadas; B.3/B.2/F1 no cerrados.


### B.3.1-R02-P01 — autorizado (2026-12-10)
Dirección autoriza un único commit y push técnico condicionado a controles previos, exclusivamente web/pt0-feedback-poc, ficha 38fad1108b1b3d0ce7b93bff8232a078a42f2554. Sin despacho manual Actions, main, B.3.2 ni F1. Pendiente ejecución Cloud y verificación independiente.


### B.3.1-R02-P01 — STOP prepublicación (2026-12-10)
Codex completó reconstrucción e identidad R02 y validaciones focalizadas; no publicó. B12 no repetido tras recuperar referencia de preservación; `test_safe_stop_on_unsuitable_platform` falla en base sin diagnóstico; 13 triggers push visibles excluidos, webhooks HTTP403 e integraciones externas sin verificar. No commit/push y rama técnica leída independientemente en `2406d8eb3d28f84920f1e79804c076cbfb89586c`; main inalterado. Confinamiento hosted NOT RUN. Ficha P01 actualizada commit `0885ea7095cc8eaae9796b0f133f4bd32f9304c3`. Sigue STOP publicación/activación; proponer diagnóstico focalizado sin publicación, pendiente autorización operativa distinta.

### P01-R01 autorizado (2026-12-10)
Dirección autoriza diagnóstico focalizado de regresiones y webhooks, 30 minutos, un ciclo, sin publicación ni Actions. Limitaciones administrativas no deben bloquear indefinidamente: evaluar controles alternativos y documentar riesgo residual.

### P01-R01 — dictamen condicionado (2026-12-10)
Ficha dc6ab52c3998d1eb6c1dd2ba5326c68ccc655a7b. Comparativa Cloud sin nuevas regresiones observadas: B12 ERROR 50/51, Linux 11/11, diagnósticos 20/23. Plataforma falla en worktree enlazado por .git/HEAD, pasa en checkout independiente; fuente comprobada independientemente, pruebas no reejecutadas. Auditoría Cloud 0/13 push aplicables, cobertura externa parcial HTTP403/404. Pendiente aceptación expresa de excepción B12 limitada al workflow y árbol R02 y riesgo externo residual con vigilancia. Sin publicación ni Actions; hosted NOT RUN.

### P01-R02 autorizado (2026-12-10)
Dirección aprueba E01 B12 ERROR limitado al workflow Linux y árbol exacto R02, E02 riesgo administrativo residual limitado a único push con vigilancia inmediata/+5/+15/+30 min. Autoriza publicación condicionada según ficha 0bd4cde245676b420eeaa229773abfd3b8e4eb2f. Sin main ni despacho manual Actions; hosted NOT RUN. Pendiente ejecución Cloud.

### P01-R02 — publicación técnica completada (2026-12-10)
Commit técnico 1c05cc9ac2b652119d93e65b57804535aa20d22e, padre 2406d8eb3d28f84920f1e79804c076cbfb89586c, árbol 22b5801281d044d950c411e1b7fd43c3cea52500, cinco rutas/blobs verificados independientemente, main inalterado. Codex completó cuatro puntos vigilancia inicial/+5/+15/+30 sin incidencias visibles; verificación independiente push runs0, checks0. Excepción E01 B12 ERROR y tres auxiliares históricos abiertos, E02 incertidumbre externa residual documentada. Ficha de resultado commit fb7a8df8f0c4a6045bf858fc2f182518837b2a15. P01-R02 APTO publicación; hosted NOT RUN, no cierre B.3.1/B.3.


## B.3.1-R02-H01 — autorización expresa (2026-12-10)
Dirección autoriza un único despacho correction sobre 1c05cc9ac2b652119d93e65b57804535aa20d22e, según ficha H01, Ubuntu 24.04, máximo integral 30 minutos, vigilancia y capacidad de cancelación obligatorias, sin reintentos, cambios técnicos, main, B.3.2 ni F1. Sustituye estado previo propuesto de H01. Pendiente ejecución y revisión independiente.

### H01 — FAIL observado en J02 (2026-12-10)
Run 48592418709 J01 success, J02 failure j02-external-observation, J03/J04 skipped. AppArmor profile provenance/load global PASS; confinement efectivo y seccomp/D03–D08 NOT ACCREDITED. Revisión independiente del código revela supresión de stderr del observador por require del supervisor, sin causa material determinada. Evidencia del ZIP original J01 y logs J01/J02 custodiados en TGCV-Evidence commit 30531e3812b65494a2bf21c51c7dfad98f926051; TAR temporal Codex no recuperado. Ficha H01 resultado 89d01577196d302e925027b20d7613f937f8bd57. No más lanzamientos integrales sin captura causal y comprobaciones previas específicas; B.3 abierto.

### Recuperación integrada posterior a H01 (2026-12-10)
Propuesta B.3.1-R02-RECOVERY-01, ficha commit 14b06aee06754bb08dde2721250568e452f636fa: eliminar fallos opacos del observador, pruebas positivas/negativas y diagnóstico causal, corrección sin rebajar aislamiento, una publicación y hasta dos hosted controlados solo con nueva autorización expresa. Prioridad: funcionamiento end-to-end y evidencias duraderas; no fragmentar en sucesivos diagnósticos sin trazas. Estado propuesta, aún no autorizada. H01 FAIL y B.3 abierto.


### RECOVERY-01 — autorización expresa (2026-12-10)
Dirección aprueba el paquete integrado: implementación y validación Cloud hasta 90 minutos y dos ciclos, publicación técnica condicionada y hasta dos despachos hospedados de máximo 30 minutos cada uno, segundo únicamente tras causa acreditada y reparación validada. Mantener todos los controles, vigilancia, custodia y límites de la ficha. No main, B.3.2, F1 ni TinyFish. E01/E02 anteriores no se amplían automáticamente; nuevas excepciones de seguridad o preservación fuera del alcance requieren decisión expresa. Estado AUTORIZADO, pendiente ejecución. No fragmentar en autorizaciones menores dentro del perímetro.

### RECOVERY-01 — rectificación de STOP y alcance E01-R/E02-R (2026-12-10)
Dirección aclaró que la elección STOP fue accidental. Sigue autorizado RECOVERY-01. Candidato Cloud no publicado árbol 0b7174e9cee5d7ac8c66c65119ecf89bb537cbd5, tres rutas; B12 ERROR histórico bajo excepción limitada si árbol y workflow iguales a H01. Aceptación administrativa residual limitada a un push vigilado; TGCV-Evidence privado, workflows0, runs0 observados, Actions deshabilitado **NO VERIFICABLE** (HTTP403/configuración no accesible), no afirmar lo contrario. Confirmar controles antes de publicar, STOP solo ante automatismo concreto incompatible. Ficha resolución 4ec5a9f0552dc1f667f4ad602abc705fe6ee2f14; no commit técnico ni hosted en este paso.

### RECOVERY-01 — publicación verificada y FAIL hospedado (2026-12-10)

Fast-forward técnico a `3f8ccb18defb0b73f57328f42f8c64e54cc290ff`, árbol autorizado `0b7174e9cee5d7ac8c66c65119ecf89bb537cbd5`. Único despacho correction `48601114580`. J01 validó y transfirió su ZIP. J02 falló con `environment/credential-environment`. J03 y J04 omitidos. El ZIP y los logs están custodiados y verificados en TGCV-Evidence `f5424a1e4a024c1d0cfeda45d5d4d6e3678cbacb`. La revisión local de la lista de entorno pasó 16/16 focales, con B12 histórico abierto y nuevo árbol fuera de E01-R/E02-R. No se repitió el despacho. Ver [resultado integrado](work-packages/PT0/PT0-TRANS-04B-B.3.1-R02-RECOVERY-01.md).

### RECOVERY-01: revisión independiente de 48601114580 (2026-12-10)
Run GitHub completed/failure: J01 success, J02 fail credential-environment (114ms, rc1), J03/J04 omitidos. Publicado árbol 0b7174e9cee5d7ac8c66c65119ecf89bb537cbd5 con tres rutas, main intacto. Inspeccionado parche custodiado de nuevo árbol 1028bf252dd89456dfa97ed5a155826dc8078ebb: valores exactos LC_ALL=C, PATH=/usr/bin:/bin, PWD=/, rechazos negativos, nuevo contrato job; suite focal 16/16 según log. Causa PWD es plausible sin env real capturado. Segundo despacho aún STOP por falta de E01-R2/E02-R2 explícitas para este árbol; primer despacho consumido. Ficha independiente 4c67f3746affa2165de0fb77ad076128323484d8.


### Autorización expresa E01-R2 y E02-R2 — 2026-12-10
Dirección aprueba ambas excepciones exclusivamente para el árbol `1028bf252dd89456dfa97ed5a155826dc8078ebb`, base técnica `3f8ccb18defb0b73f57328f42f8c64e54cc290ff`. E01-R2 conserva B12 ERROR histórico condicionado a workflow idéntico a H01. E02-R2 acepta visibilidad administrativa residual exclusivamente para un push fast-forward vigilado, sin automatismo concreto incompatible. Autorizada continuación RECOVERY-01 bajo límites existentes: reconstrucción exacta desde custodia, comprobaciones previas, publicación condicionada y segundo y último despacho correction de máximo 30 minutos, vigilancia, custodia durable y dictamen causal. Sin tercer despacho, nuevos ciclos fuera del presupuesto, cambios main, B.3.2, F1 ni relajación de seguridad. Estado AUTORIZADO, pendiente ejecución.

### RECOVERY-01 — PASS del segundo y último despacho (2026-12-10)

Publicado y releído `fc7e9a939fb3757e4ddf440aa79142f79e9cfd84`, árbol autorizado `1028bf252dd89456dfa97ed5a155826dc8078ebb`. Run `48603795806`, J01–J04 success, confinamiento efectivo de J02, integración acotada y revalidación real de los tres motores. Custodia completa verificada. B12 sigue ERROR histórico y B.3 queda en revisión humana. Ver [resultado integrado](work-packages/PT0/PT0-TRANS-04B-B.3.1-R02-RECOVERY-01.md).

### RECOVERY-01 · recepción independiente de PASS hospedado (2026-12-10)
Verificados por consulta directa commit fc7e9a939fb3757e4ddf440aa79142f79e9cfd84 árbol 1028bf252dd89456dfa97ed5a155826dc8078ebb, tres rutas, workflow idéntico, main sin cambios; run 48603795806 completed/success, J01–J04 success y logs con validate/correct/integrate/revalidate PASS. Cuatro artefactos y SHA256 comparados con índice de custodia privada a97c016ecfde5875dd75317d005c3923890ed32b. Dictamen PASS recorrido hospedado; B12 ERROR histórico bajo E01-R2, 3 TypeError auxiliares y pruebas forzadas/negativas hospedadas sin completar; diario REVISIÓN HUMANA, B.3 no cerrado. Ficha independiente commit 59a1b6d022a48f45f48612ad4222f4726b833f6c.

### B.3 — plan de cierre aprobado y B.3.2 autorizado (2026-12-10)
Dirección aprueba plan B.3.1 acreditado → B.3.2 initial-pass (un despacho, 30 min, SHA fc7e9a939fb3757e4ddf440aa79142f79e9cfd84, sin cambios técnicos) → B.3.3 revisión residual CF03, B12/S01–S14 y tres errores auxiliares → B.4 aceptación formal. Ficha autorizada 522e06c40df9cf48593eeb46b833a2dbec4fc528. B.3.3 planificación aprobada, ejecución adicional requiere autorización específica. B.3.2 pendiente de ejecución.

### B.3.2 — ejecución initial-pass y revisión humana (2026-12-10)

Único despacho consumido, intento 1, cero reintentos. Run 48607741068, 64 s incluida cola. J01 PASS en los tres motores y J02–J04 omitidos. B11 PASS y B02/B04/B10 limitados al alcance indicado en la [ficha](work-packages/PT0/PT0-TRANS-04B-B.3.2.md). Sin propuesta ni integración. J01 inicializó su fixture Git desechable local. Evidencia de J01 recuperada e íntegra en Cloud. ZIP agregado de logs inaccesible por HTTP 403 y custodia permanente pendiente. B12 sigue ERROR histórico. CF03 sin ejercicio. B.3.3, B.4 y F1 sin iniciar.

### B.3.2 · revisión independiente del run 48607741068 (2026-12-10)
GitHub completed/success en 64s, J01 success (initial-pass) J02–J04 skipped, artefacto 16432489826 896B SHA256 ffd23ed06a65d7b2ed5a28df2896daa8da49354fef3a76dc054d9ddfe4f54e69, caduca 2026-12-17T17:45:01Z. B11 PASS corroborado; B02 limitado, B04/B10 parciales, CF03 y B12 no ejercitados. Dos salvedades: Git local desechable de fixture (interpretación del cero Git aún sin decisión) y POST cancelación histórica 48603795806 rechazada HTTP 409, fuera del perímetro y sin efecto, no acredita cancelación real. Custodia permanente no realizada ni autorizada. Acción prioritaria: autorización delimitada o custodia alternativa, conservar evidencia, sin dar por acreditado Actions deshabilitado en Evidence. Referencia ficha 59ea7a48c3e6e8abb1c4e4d9ff79ca6202e282f0. B.3 revisión humana.


### Autorización expresa de Dirección — 2026-12-10
Autorizada custodia delimitada B.3.2 conforme a ficha 0c20a641f7fe2b44f46f5fe070a518eff0a6f3f7, manteniendo condiciones de seguridad y sin nuevos despachos. Depósito condicionado a verificación de política de destino; Actions NO VERIFICADA no equivale a deshabilitada. Sin cambios de permisos, código o main. Vencimiento artefacto 16432489826: 2026-12-17T17:45:01Z. Estado AUTORIZADO CONDICIONAL, pendiente depósito y relectura.


### Confirmación administrativa de Dirección — 2026-12-10
Dirección confirma expresamente haber comprobado en TGCV-Evidence > Settings > Actions > General que está seleccionada la opción Disable actions. Se satisface la condición administrativa de custodia mediante confirmación humana; no equivale a verificación independiente API, que sigue limitada. Puede continuar el encargo de custodia ya autorizado, sujeto al resto de controles de la ficha. Sin nuevos despachos ni cambios de permisos. Depósito pendiente de ejecución y relectura.

### Custodia B.3.2 · verificación parcial y depósito detenido — 2026-12-10

Dirección confirmó Actions deshabilitado en TGCV-Evidence. La autorización del depósito sigue sin consumir. Coinciden los SHA-256 del log J01 y de los tres JSON de origen. La descarga del ZIP original quedó bloqueada por HTTP 403 y la verificación de webhooks y reglas efectivas sigue limitada. Depósito y relectura pendientes. B.3 continúa en revisión humana. [Ficha de custodia](work-packages/PT0/PT0-TRANS-04B-B.3.2-EVIDENCE-CUSTODY.md).


### B.3.2 · Custodia permanente efectuada y comprobada independientemente (2026-12-10)
**PASS de custodia, sin nuevo despacho.** Se resolvió el HTTP 403 del canal usado por Codex mediante la operación específica de descarga de artefactos del conector de GitHub, que materializó el ZIP original `16432489826`. Comprobación local real del ZIP: 896 bytes, SHA256 `ffd23ed06a65d7b2ed5a28df2896daa8da49354fef3a76dc054d9ddfe4f54e69` contra Actions, CRC ZIP PASS, exactamente un miembro `manifest.json` de 2238 bytes, SHA256 `b51630fe78119386a0e7508842e5dd411eb7ada090ddf3633b1079f5205a7be7`, JSON válido. Contenido confirma `initial-pass`, Chromium/Firefox/WebKit PASS y `REVISIÓN HUMANA`.
Depósito atómico autorizado en privado `jcarmonabastida-pixel/TGCV-Evidence`, rama `custody/pt0-recovery-01`, commit `bfbc834241fb0cab7d7e52dc216b76e4acf3d74c`, padre exacto `a97c016ecfde5875dd75317d005c3923890ed32b`, ruta `06_WEB/PT0/PT0-FEEDBACK-LINUX-002/B.3.2/run-48607741068/`. Siete entradas: ZIP original (incluye manifiesto dentro), log único job ejecutado J01, run.json, jobs.json, artifacts.json, SHA256SUMS, OBSERVACION.md. Relectura remota independiente 7/7 blobs SHA Git correctos, incluidos ZIP binario recuperado como base64; no se realizó segundo push, se modificó ningún workflow ni se lanzó Actions. Recuento de workflows en repositorio 0, runs 0 en observación posterior. No declarar que se ha comprobado el ZIP agregado de logs (anterior HTTP 403); el log individual de J01 sí quedó custodiado.
Seguridad administrativa: Dirección confirmó `Disable actions` en UI de TGCV-Evidence. La consulta de reglas por API devolvió HTTP 403 con mensaje `Upgrade to GitHub Pro or make this repository public to enable this feature`, indicador de indisponibilidad de la funcionalidad en repositorio privado, **no** prueba de reglas configuradas. Consulta de webhooks no soportada por el conector; la visibilidad de automatismos externos sigue incompleta, sin señal positiva de automatismo incompatible. Sin permisos ampliados, sin cambios de visibilidad, rama técnica ni main. El expediente privado protege los bytes originales frente a caducidad de Actions (2026-12-17T17:45:01Z). El cierre general de B.3 continúa en revisión humana por B.3.3/CF03, B12 y cuestiones históricas.
[Repositorio privado de evidencias](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/tree/bfbc834241fb0cab7d7e52dc216b76e4acf3d74c/06_WEB/PT0/PT0-FEEDBACK-LINUX-002/B.3.2/run-48607741068)


### Autorización expresa de Dirección — 2026-12-10
Autorizada ejecución integrada B.3.3 conforme a ficha 3f1330c7dc85a1698c3d2fbfd4a4a5aac699d94a. Un ciclo Cloud máximo 60 minutos, base fc7e9a939fb3757e4ddf440aa79142f79e9cfd84, checkout independiente, pruebas existentes y harness temporal fuera del árbol versionado, cero cambios técnicos, push técnico, despachos hospedados o API corrector. Sin main, TinyFish, B.4 ni F1. Informe integrado y persistencia documental con relectura. Estado AUTORIZADO pendiente ejecución; cualquier ensayo hospedado o modificación técnica requiere autorización específica.


### B.3.3 · Verificación residual ejecutada (2026-12-10)

Base técnica `fc7e9a939fb3757e4ddf440aa79142f79e9cfd84`, árbol `1028bf252dd89456dfa97ed5a155826dc8078ebb` limpio antes y después. Evidencia reutilizada de los runs 48603795806 y 48607741068, con cinco ZIP verificados en custodia. CF03/B10 PASS local con simulaciones y procesos reales inocuos, acreditación hospedada parcial. S01–S14 PASS por separado y B12 ERROR de preservación por un único workflow. Diagnóstico auxiliar 20 PASS y tres ERROR por el argumento `expected` ausente. J01 de B.3.2 escribió el fixture Git local; el POST fuera de alcance al run histórico recibió HTTP 409. [Informe integrado y propuesta única](work-packages/PT0/PT0-TRANS-04B-B.3.3.md). B.3 en revisión humana. Sin cambios técnicos, despachos ni API del corrector. B.4 y F1 sin iniciar.

### B.3.3 · Revisión y propuesta única B.3-CLOSURE-01 (2026-12-10)
Releída directamente la ficha B.3.3 en commit a4db9278e321b2870d24be94c8f1118a989657e2. Candidato técnico fc7e9a939fb3757e4ddf440aa79142f79e9cfd84 y main b77a2f8e169aa7adc503778dd464888b600fd81b intactos. CF03/B10 hospedado incompleto y B12 ERROR histórico requieren acreditación/comprobación adicional; S01–S14+guarda 15/15 PASS por separado, sin indicio de regresión dentro de su cobertura; tres TypeError auxiliares clasificados mantenimiento diferido. Se formuló propuesta unificada B.3-CLOSURE-01 commit 2c85a7da053c68c127e3f34e3769b59311566398: puerta A B12 estricto, puerta B diseño y máximo dos ensayos hospedados de cancelación/vencimiento sujetos a observabilidad y autorizaciones, puerta C resolución documental de salvedades B.3.2. ESTADO PROPUESTO / PENDIENTE DE AUTORIZACIÓN, no habilita ejecución, push ni despacho. B.3 continúa abierto; B.4/F1 sin iniciar.


### Autorización expresa de Dirección — 2026-12-10
Aprobada la preparación técnica integrada de B.3-CLOSURE-01 conforme a ficha 2c85a7da053c68c127e3f34e3769b59311566398, sin autorizar todavía publicaciones técnicas ni nuevos despachos de GitHub Actions. Se permite preparar y validar localmente en Cloud el ajuste estricto B12 y el diseño/harness aislado CF03/B10, preservando candidato funcional y workflow acreditado. Entregar diff, hashes, pruebas positivas y negativas, viabilidad de observación y custodia, propuesta de resolución documental de salvedades (sin ratificación implícita) y preflight de publicación y ensayos. Cero push técnico, despacho, API corrector, cambios de main o permisos; sin TinyFish, B.4 ni F1. Persistencia documental de resultados y relectura. Estado AUTORIZADO PARA PREPARACIÓN; publicación y despacho pendientes de decisión expresa.


### B.3-CLOSURE-01 · Resultado de preparación (2026-12-10)

Puerta A: B12 PASS 1/1, regresión 67/67, guardas históricas 15/15, focales 16/16, LINUX-002 11/11 y ocho negativas rechazadas. Árbol A 987a8a4306f0416c607a17e77f139eb33f136842, una modificación de test_jobs.py. Puerta B: tres casos locales de interrupción con procesos inocuos y análisis estático del workflow auxiliar PASS. STOP hospedado hasta resolver registro de workflow en rama por defecto y observador independiente con custodia posterior a cancelación. Puerta C: salvedades documentadas sin ratificación retroactiva. DIAG-002 separado. Cero publicaciones técnicas, despachos, cancelaciones o API del corrector. Referencia técnica protegida fc7e9a93 y scope de E01-R2 preservados. B.4 y F1 sin iniciar. [Resultados, hashes, criterios y decisión propuesta](work-packages/PT0/PT0-TRANS-04B-B.3-CLOSURE-01.md).

### B.3-CLOSURE-01 · revisión independiente del candidato de preparación (2026-12-10)
La revisión de documentación y código original confirma estructura del problema B12. Los objetos Git candidatos A 987a8a4306f0416c607a17e77f139eb33f136842 y B 769f2f832d6176794137df451a28755ad6fc09c6 no están publicados ni su diff/TAR transferido; los resultados Cloud son reporte, no verificación independiente del parche. Se requiere recepción acotada del parche A antes de autorizar su publicación. B permanece STOP por observabilidad de cancelación del runner efímero. C pendiente resolución expresa, DIAG-002 separado. Ref ficha 49b27fe12be169d4b4ba57803b970736dcb33991. Sin autorización de push técnico ni Actions, B.3 abierto.


### B.3-CLOSURE-01 · Transferencia B12 autorizada (2026-12-10)
Dirección autoriza una única transferencia delimitada del candidato B12 y evidencias a TGCV-Exchange para revisión independiente, conforme a ficha 3758979ce172128795fafcc4c952aa0ab27ade5c. Sin publicación técnica ni despachos de Actions. Pendiente depósito desde workspace original, verificación de precondiciones y relectura. Puerta B STOP; B.3 abierto.


### Autorización operativa expresa de Dirección — 2026-12-11
Dirección aprueba PT0-CLOSURE-INTEGRATED-01 conforme al mandato de referencia dba8a71a4f464ca9ec4eb16947ae6b30463e0c0b y al encargo consolidado presentado. Autoriza recuperar B12 o reproducirlo una vez, validar y publicar un único commit limitado a web/feedback-poc/test_jobs.py en web/pt0-closure-b12 desde la base exacta, previa comprobación de alcance, disparadores y clasificación, con relectura y revisión independiente antes de aceptación. Autoriza una prueba hospedada focalizada CF03/B10 mediante workflow manual registrado y compatible; sin cancelación externa experimental. Autoriza prospectivamente Git local imprescindible en fixtures desechables sin remotos ni credenciales y con limpieza; POST 409 histórico registrado sin ratificación retroactiva; DIAG-002 separado. Autoriza preparar candidato C en web/pt0-codex-real y, condicionadamente a aceptación expresa del criterio de cancelación externa, evidencia hospedada requerida, aceptación B12 y preflight de seguridad, ejecutar C01 compilación/tipado, C02 funcional, C03 accesibilidad y C04 parada segura. Máximo cinco despachos manuales totales (1 CF03/B10 y 4 C), 30 min por ejecución, intento único por caso, una invocación correctora por caso, cero reintentos automáticos del circuito, controlar reintentos internos CLI. Presupuesto objetivo API total 10 USD, sin recarga automática, comprobar margen entre casos; no techo absoluto. Solo J02 recibe secreto del entorno tgcv-codex-feedback, aislamiento efectivo de credencial y red obligatorio; preservar Bubblewrap/AppArmor, sin ampliación de permisos. J03 integración determinista local/artefacto verificable, sin escritura remota automática salvo autorización adicional si imprescindible. No main, cambios de permisos, nuevos secretos, infraestructura permanente, TinyFish, despliegue ni F1. Si no existe workflow compatible, elevar cambio mínimo sin modificar main. Detener actuación afectada ante incumplimiento de seguridad, alcance, presupuesto o aceptación; continuar independientes autorizadas. Persistir resultados clasificados y reconciliar maestros; aceptación final PT0 por Dirección. STOP de C permanece hasta satisfacer puertas expresas; no equivale a PASS de controles no observados.
