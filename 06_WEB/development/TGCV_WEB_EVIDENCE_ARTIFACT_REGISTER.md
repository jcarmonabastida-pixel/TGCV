# TGCV — Registro de evidencias y artefactos

Candidato de consolidación documental integral · 2026-12-09

![Ciclo de evidencias](figures/ciclo-evidencias.svg)

## Índice

- 1. Propósito y alcance
- 2. Esquema obligatorio de cada registro
- 3. Registro operativo
- 4. Circuito de preparación de cada evidencia
- 5. Reglas permanentes
- 6. Evidencias técnicas y antecedentes

## 1. Propósito y alcance

Distinguir evidencia científica (afirmaciones de la matriz), de desarrollo (criterios de aceptación del producto) y de infraestructura (capacidad del entorno). Ninguna sustituye a otra. El registro documenta resultados y custodia, no concede autorizaciones. Los registros técnicos se vinculan al paquete autorizado y a los pasos 5–7 del modelo operativo; los científicos a su expediente canónico. La evidencia sintética de aislamiento no acredita inferencia real ni escritura remota.

Para la validación web bajo DEC-PT0-CLOUD-004, conservar referencias de controles técnicos de Codex Cloud e informes estándar de Playwright/axe-core de Actions cuando proceda: candidato SHA, Run ID, alcance, resultados y enlace, retención y clasificación de acceso. No exigir colector personalizado ni G01–G10. La acreditación real de los tres navegadores quedó cerrada y aceptada por Dirección el 2026-12-08, mediante C03.5 PASS. Consultar Development Progress para su alcance y evidencias. PT0 permanece abierto. Esta regla no altera el registro ni la custodia de evidencias científicas.

TGCV-Evidence es el depósito permanente privado y transversal del programa TGCV. Conservar allí los originales autorizados, con acceso mínimo y según [CUSTODY_POLICY.md](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/blob/f1691655055b07c99a6c941e249e01b68cf99fa3/CUSTODY_POLICY.md). Actions es el canal temporal de generación y recuperación inicial de artefactos. `TGCV` es el repositorio público de documentación normativa, código y referencias de trazabilidad. Los datos históricos pueden permanecer en su destino autorizado hasta un traslado expresamente aprobado.

### 1.1 Aplicación al modelo operativo

<a id="aplicación-al-modelo-operativo"></a>

El entorno local se utiliza exclusivamente como respaldo o recurso auxiliar cuando sea estrictamente necesario, con autorización expresa, alcance mínimo y registro del resultado en GitHub. No es requisito ordinario de ejecución ni de aceptación.



El modelo operativo de TGCV Web es híbrido Cloud-first con realimentación humana (DEC-PT0-CLOUD-004). El paquete autorizado es la unidad de trabajo. PT0 comprende la preparación y acreditación del entorno; el diagnóstico inicial y el desarrollo F1 requieren cierre PT0 y autorización expresa. No se amplía EXEC-004 ni se autoriza publicación o escritura técnica por esta definición.

En los pasos 1–3 del paquete autorizado, identificar fuentes, fijar referencias y comprobar acceso efectivo; en los pasos 5–7 conservar evidencias y verificar su recuperación. GitHub es autoridad para fuentes versionadas; recuperar referencias concretas sin cambiar rama activa ni fusionar ramas completas. SP1: base web disponible; validación auxiliar de tres navegadores acreditada, aceptación de producto pendiente. SP2: libro y PoC localizados en Git, verificar recursos y aprobación editorial. SP3: expedientes Git y artefactos/datasets externos, disponibilidad parcial. SP4: código Git y distribuciones históricas, disponibilidad parcial; VALUE sin código Value Explorer, Learning con catálogo concreto pendiente. Las rutas locales inventariadas son referencias auxiliares, no accesos cloud ni permisos. Seleccionar activos por paquete, verificar procedencia, SHA256, licencia, confidencialidad y destino; preservar originales en lectura, transferir solo copias autorizadas, registrar referencia y verificar recuperación. No importar masivamente ni inventar disponibilidad.

Conservar manifiestos y hashes históricos. Registrar origen, referencia Git, run, job, artifact, SHA-256, clasificación, destino, retención y prueba de recuperación. Para LINUX-002, los artefactos de GitHub Actions tienen un periodo de retención configurado de siete días. El traslado a custodia permanente se acredita mediante recuperación desde el commit privado y cotejo de hashes y objetos Git.

Los artefactos Actions son temporales; no presuponer privacidad en repositorios públicos ni conservación permanente. La preservación local registrada no equivale a traslado remoto. No transferir originales sin autorización específica.

## 2. Esquema obligatorio de cada registro

| Campo | Descripción |
|---|---|
| Identificador | Evidencia, tipo (científica, desarrollo o infraestructura), paquete y experimento si aplica |
| Ejecución | Candidato SHA, workflow, run, intento, job, productor y alcance, cuando aplique |
| Resultado | Controles, resultados, exclusiones, limitaciones y dictamen humano separado |
| Custodia | Clasificación, retención, destino, autorización y comprobación de recuperación |
| Afirmación científica | Relación con matriz vigente, solo para evidencia científica |
| Manuscrito | Ruta y versión Git |
| Código | Rama, commit y ruta |
| Artefacto | Nombre del archivo o paquete |
| Almacenamiento | Actions temporal, custodia privada permanente, GitHub normativo o fuente histórica autorizada |
| Localizador | Ruta relativa o identificador |
| Integridad | SHA-256 cuando disponible |
| Verificación | Localizado, verificado o pendiente |
| Publicación | Autorizado, restringido o pendiente |

Interpretar los estados sin confundir localización con verificación: localizado acredita una ubicación candidata; verificado exige comprobar procedencia, identidad, integridad y correspondencia con el expediente; pendiente identifica comprobaciones o carencias no resueltas. Si SHA-256 no está disponible, registrar explícitamente la carencia y las comprobaciones realizadas, sin inventar valores ni dar por acreditada la integridad. La autorización de publicación del artefacto no sustituye la autorización general de publicación de la web.

## 3. Registro operativo

PoC del 11-12: validación técnica PASS y 8/8 unitarias; 0/3 motores Playwright navegables con controles exigidos; Chrome gestionado 6/6 fixture funcional/responsive/axe, sin integración runner acreditada. Logs temporales no custodiados independientemente. [Informe](work-packages/PT0/PT0-CLOUD-NATIVE-POC-001-RESULT.md). Acreditación histórica Actions: 330 E2E, 51 axe, 0 fallos, 42 exclusiones justificadas; no equivale a cobertura actual.

Registrar informes del relevo humano con SHA, run, intento, integridad, cobertura y custodia. Circuito autónomo congelado; sus evidencias conservan valor histórico, no acreditan operación productiva.

### 3.1 Evidencia científica confirmatoria preservada

**Artefacto confirmatorio canónico:** [Release permanente C10-S Direct Z_T](https://github.com/jcarmonabastida-pixel/TGCV/releases/tag/c10s-direct-zt-confirmatory-evidence), archivos `confirmatory.zip` y `preservation-audit.json`. Run científico [47239499158](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/47239499158), artefacto 15815775141, candidato `9c17fcf6b45102764e83d64aa357b1bb43c9c947`. SHA-256 del ZIP: `d5b22c626663190a58c46376cb5d1a699c6908ec203424870c1a0c2f4ca56e2f`. Preservación run 47359640029: 3606 archivos, 1800 identidades primarias únicas, PASS según registro canónico. Aceptación 2026-12-04: apoyo causal sintético acotado para V_CONT; no evidencia empírica ni predictiva. No depender del PDF local Tier A.

Registro de preservación: [fuente canónica](https://github.com/jcarmonabastida-pixel/TGCV/blob/main/00_GOVERNANCE/SIP/TGCV_C10_S_DIRECT_ZT_PRESERVATION_RECORD_001.md). Metadatos y huella declarada contrastados en Source Inventory §12.1; no se recalculó el ZIP en esta consolidación. El PDF local Tier A no es el artefacto confirmatorio. Las ocho rutas experimentales anteriores están localizadas; su comprobación material se realizará por paquete SP3.

### 3.2 Evidencia de infraestructura LINUX-002

**LINUX-002 · evidencia técnica en custodia permanente.** H.1 acredita la etapa A en el escenario sintético evaluado. H.4 cerrado APTO por Dirección y la etapa B de feedback distribuido permanece pendiente de autorización propia. La inferencia mediante API y la escritura Git remota operativa siguen sin acreditarse. DIAG-003 está suspendido, PT0 abierto y Fase 1 no iniciada.

| Evidencia | Candidato | Run y job | Artifact | Resultado | SHA-256 del ZIP original |
|---|---|---|---|---|---|
| R02 | `c833cd0555876dbea88fa883b8f37281c4e34452` | [R02, run 48308368089](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48308368089), job `148318654371` | `16286069875` | FAIL CONTROLADO, 9 PASS y V06a FAIL | `fb3746d87fe86e36e53ba7654e762d441bbf783b9fcc08fb0292364758b27439` |
| R04 | `e3c9c84cf36f3b2bbe73bc4a0bdc3cca0d70928f` | [R04, run 48321191416](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48321191416), job `148363859765` | `16293433840` | 18/18 PASS | `26b5a4b80483211eb0fd8723e02307d3aecabc56b5ff726816d530b61da490ba` |

Ambos runs técnicos corresponden a `web/pt0-feedback-poc` de `jcarmonabastida-pixel/TGCV`. En R04, D03/D04 devolvieron `EROFS` y D05/D06 devolvieron `EXDEV`. Los objetos protegidos conservaron su integridad y D08 obtuvo instantáneas externas idénticas. `EXDEV` explica plausiblemente el fallo histórico R02. Su atribución causal retrospectiva sigue sin demostrarse. El run histórico `48308239409` de `main` concluyó `skipped`, con el único job omitido y cero pasos ejecutados.

**Depósito H.2 y revisión independiente APTO.** El [expediente privado](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/tree/ac339be1285b0f6cba9ff8d579fdb6beb8222c10/06_WEB/PT0/PT0-FEEDBACK-LINUX-002) se recuperó desde el commit `ac339be1285b0f6cba9ff8d579fdb6beb8222c10`, árbol `2c014ed549b31c1b096fd36401de52c1a12ff8ba`. Ocho archivos recuperables. Se recalculó independientemente el SHA-256 de los tres binarios, incluidos ambos ZIP originales y el paquete previo de custodia R02, con coincidencia. Los cinco documentos se contrastaron con sus objetos Git. Los manifiestos internos verifican 18/18 archivos para R02 y 21/21 para R04. Privacidad verificada y cero ejecuciones registradas en TGCV-Evidence. La desactivación de Actions se acredita por confirmación administrativa de Dirección. La consulta de configuración mediante API no estuvo disponible.

| Identificador | Afirmación científica | Manuscrito | Código | Artefacto | Almacenamiento | Localizador | Integridad | Verificación | Publicación |
|---|---|---|---|---|---|---|---|---|---|

Para las evidencias científicas, incorporar registros durante localización y comprobación; no inventar hashes ni localizadores. Las ubicaciones candidatas se detallan en Source Inventory, sección 11, y Local Sources Configuration Guide. PT0.3 acredita ubicación, no identidad, integridad o correspondencia científica. SP3 vinculará cada artefacto con la matriz y expediente; no repetir experimentos ni calcular masivamente hashes en F0.

## 4. Circuito de preparación de cada evidencia

Priorizar recuperación desde referencias remotas autorizadas. Solo si no existe una fuente remota adecuada, solicitar recuperación auxiliar selectiva y registrar procedencia, integridad, destino y autorización.

Para evidencia científica:

1. Matriz vigente: identificar evidencia y alcance científico.
2. Manuscrito y protocolo: recuperar descripción y condiciones experimentales.
3. Localización: consultar primero la referencia de custodia privada cuando exista, luego el artefacto temporal de Actions o una fuente histórica autorizada.
4. Integridad: comprobar procedencia, identidad y correspondencia. Para un depósito autorizado, preservar el original en el repositorio privado, fijar el enlace por commit y verificar los bytes y manifiestos al recuperarlo.
5. Selección pública: determinar qué resultados y archivos pueden publicarse.
6. Expediente Starlight: presentar resultados, límites y trazabilidad.

No repetir experimentos cerrados. Si falta un artefacto, registrar limitación y estudiar recuperación antes de otra actuación. Comprobar disponibilidad y retención de artefactos Actions antes de afirmar que son recuperables. Consultar únicamente fuentes habilitadas conforme a Authorized Source Map y Local Sources Configuration Guide; la localización histórica no concede permisos efectivos. Los artefactos locales tienen igual valor probatorio cuando se acreditan procedencia, identidad e integridad.

### 4.1 Evidencia de desarrollo e infraestructura

Identificar paquete y criterio, fijar SHA y modalidad, generar resultados en Cloud o Actions, conservar originales y manifiestos, comprobar identidad e integridad, clasificar acceso y retención, someter a revisión humana y consolidar referencias. Para J01–J04 verificar productor, run, intento, SHA, iteración, esquema, tamaño y digest antes de consumir artefactos; detener ante evidencia incompleta o discrepante. PASS inicial omite corrección; PASS final no sustituye aceptación humana. Los límites y autorizaciones de etapas B y C permanecen independientes. No exigir colectores históricos G01–G10 para el workflow estándar. Consultar Plan Maestro capítulo 9/anexo A y Acceptance Criteria.

### Disponibilidad pública de artefactos — DEC-SP3-ARTIFACT-PUBLICATION-001

| Situación | Tratamiento en la web |
|---|---|
| GitHub público | Enlace a versión identificada y verificada |
| Repositorio científico público | Enlace persistente al recurso original, preferentemente DOI o versión fija |
| Solo local, autorizado para publicación | Copia verificada en GitHub o repositorio científico adecuado; enlace público |
| Local restringido o sin autorización | Resultados autorizados y limitación de acceso explícita; sin enlace local |

Preservar originales. Seleccionar informes, código, tablas, figuras y resultados pertinentes; preferir repositorios científicos especializados para datasets voluminosos y paquetes grandes. Registrar destino público, versión, correspondencia con original, integridad, permisos y comprobación del enlace en el registro asociado. No duplicar indiscriminadamente ni exponer rutas personales. `TGCV` es el repositorio público de documentación normativa, código y referencias de trazabilidad. `TGCV-Evidence` es el depósito privado permanente de originales autorizados. La custodia privada de un original no autoriza su publicación. Clasificar y verificar la integridad de cada material antes de transferirlo, limitar el acceso según su clasificación y obtener autorización expresa antes de publicarlo. La autorización de publicación del material y la del despliegue web son independientes. No asumir que Actions ofrece enlaces públicos permanentes. Aplicar durante SP3, no en CD1.

### Intercambio Cloud y expediente B.2.1

**DEC-CLOUD-EXCHANGE-002.** TGCV-Exchange es el canal privado auxiliar de intercambio temporal bidireccional, acreditado para texto inocuo; preferir entrega nativa acreditada. TGCV-Evidence exclusivamente custodia permanente autorizada; TGCV autoridad canónica. La ficha delimita archivos, dirección, destino y límites. Confirmar privacidad, acceso mínimo y Actions deshabilitado (confirmación administrativa si API indisponible); detener ante falta de confirmación o integridad. Rutas únicas, origen, tamaño, SHA-256, manifiesto cuando proceda y commit; recuperar por commit y verificar bytes y rutas seguras. Sin secretos, sobrescritura, publicación, ejecución no autorizada ni ampliación de permisos. Clasificar al cierre; no eliminar automáticamente ni asumir borrado histórico. [Política de intercambio](https://github.com/jcarmonabastida-pixel/TGCV-Exchange/blob/f17cae82a5f9a71daf6ea2845d6d2ec8b7f9dda1/EXCHANGE_POLICY.md) y [custodia](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/blob/f1691655055b07c99a6c941e249e01b68cf99fa3/CUSTODY_POLICY.md).

B.2.1: [paquete privado](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/blob/52ed766a8066ef562e416703ffa6530bafffd946/PT0/TRANS-04B/B.2.1/PT0-TRANS-04B-B1-review.tar.gz), 30091 bytes, SHA-256 `fdc8af59017474bb4509aece885e9961ad5682d87550d66cf553dde994041bbb`; 63 archivos ordinarios, 62/62 hashes, sin rutas inseguras, duplicados ni extras. Verificación independiente APTO; 34 pruebas locales comunicadas, no repetidas.

## 5. Reglas permanentes

- Acceso mínimo autorizado y de solo lectura a todos los datos experimentales originales, cualquiera que sea su ubicación, incluidos los originales en `TGCV-Evidence`. Mantener el depósito privado y Actions deshabilitado. Conservar permanentemente los originales, verificar su integridad al depositarlos y recuperarlos y registrar las nuevas versiones en rutas distintas, sin credenciales reales. Cualquier publicación requiere autorización expresa conforme a la clasificación del material.
- No modificar, eliminar ni reorganizar artefactos históricos.
- No incorporar masivamente datos locales al repositorio Git.
- No ejecutar nuevamente experimentos sin autorización.
- No inventar resultados, hashes, referencias ni enlaces de descarga.
- No publicar datos o artefactos sin verificar sus permisos.
- Registrar las discrepancias entre manuscritos y resultados materiales.
- Mantener separados los activos científicos y los activos divulgativos.



### Manifiesto de publicación selectiva

Registrar por activo ID estable, idioma, fuente y revisión Git, digest cuando proceda, licencia/permisos, destino organizativo, estado y comprobación de enlaces. Separar ficha editorial bilingüe, original científico y copia pública autorizada. No publicar por defecto originales ni material restringido; aplicar [Plan Maestro §2.1](TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md#21-arquitectura-de-publicación-organizativa-y-selectiva).

## 6. Evidencias técnicas y antecedentes

| Expediente | Estado y referencia |
|---|---|
| C03.5 navegadores | Aceptado 2026-12-08; 330 funcionales y 51 accesibilidad PASS, 42 exclusiones justificadas, cero FAIL; [run 48134895690](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48134895690). Logs y metadatos contrastados; ZIP no inspeccionados. Consultar Work Packages A.1 |
| LINUX-002 | R02/R04 y custodia H.2 en §3.2; H.3 integrado en `52e7b8acd8145ac35f8b642aa8118d0a8d5db2cc`; H.4 cerrado APTO (2026-12-09) |
| DIAG-003 | Suspendido; preservar antecedentes y candidato, custodia pendiente |
| CI-003 y PT0.5.6.6–7 | Antecedentes conservados íntegramente en archivo histórico; no ejecutar instrucciones antiguas ni ampliar EXEC-004 |

La [instantánea histórica íntegra](archive/2026-12-09/development/TGCV_WEB_EVIDENCE_ARTIFACT_REGISTER.md) conserva los registros detallados, manifiestos, huellas, referencias de ejecución, resultados locales comunicados y limitaciones de verificación. No sustituir ni borrar esos registros. Las referencias históricas deben recuperarse cuando sean pertinentes; no confundir resultados comunicados con inspección independiente. Candidato pendiente de auditoría exhaustiva de cobertura y aceptación integral.
