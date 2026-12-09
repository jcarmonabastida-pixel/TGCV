# TGCV — Registro de artefactos científicos


## PT0 · Evidencia histórica CI-003 — 2026-12-08

Run [47951746360](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/47951746360), intento 1, completed/failure; candidato 58ead5daa6d5d7592f3ff752dd7979ff3eb520e0, control b6571bef154f2648220867f3fc922cf4a7f29fdc. Inventario, provisión e instalación de tres motores superados. Preflight negativo; el colector devuelve código 1 ante controles no superados, no implica ausencia de evidencia. Artefacto agregado publicado. PT0 permanece abierto; no autoriza CI-004, Fase 1 ni publicación. Los resultados históricos anteriores no representan el estado vigente.

Artefacto [16119213648](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/47951746360/artifacts/16119213648), tgcv-preflight-47951746360-1, 1368 bytes, SHA-256 registrado por GitHub 030529fdec475effb223e80903d820bddceebb393b59ad9783aa67d494424681; expiración 2027-01-07. Subida confirmada. La acreditación externa requiere inspección efectiva del contenido y contraste de huella; no confundir publicación de resumen agregado con publicación web.


## Índice

- [Antecedente histórico de validación funcional — 2026-12-07](#antecedente-histórico-de-validación-funcional--2026-12-07)
- [1. Propósito y alcance](#1-propósito-y-alcance)
- [2. Esquema obligatorio de cada registro](#2-esquema-obligatorio-de-cada-registro)
- [3. Registro operativo](#3-registro-operativo)
- [4. Circuito de preparación de cada evidencia](#4-circuito-de-preparación-de-cada-evidencia)
- [5. Reglas permanentes](#5-reglas-permanentes)
- [6. Registro de evidencias técnicas de preparación](#6-registro-de-evidencias-técnicas-de-preparación)

Registrar la procedencia, integridad, disponibilidad y condiciones de uso de las evidencias científicas y técnicas.

## Antecedente histórico de validación funcional — 2026-12-07

PT0.5.6.7 — 5.1–5.4 completados localmente y evaluados PASS (2026-12-07); 5.4 e INC-T-PT0.5.6.7-001 CERRADOS documentalmente tras escritura y relectura exacta 6/6 (referencia a7cbf4493d63364f2147d695a1ec56da39999675). Paso 5: 4/7 (57,1 %); PT0.5.6.7 4/7 (57,1 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). Siguiente 5.5 matriz completa, pendiente autorización expresa y sincronización documental segura preservando tres cambios locales autorizados y 12 huellas. No aceptación WCAG, commit/push técnico, instalaciones, main ni publicación.

Antecedente histórico de 5.3.7 (superado por el estado vigente anterior): Auditoría A01–A04 aportada por dirección: 369 pares únicos proyecto/control, F01–F41 completos; cada motor escritorio 32 PASS/9 SKIP, tablet y móvil 39 PASS/2 SKIP cada uno; F18–F26 6 PASS/3 SKIP cada uno, F33–F34 3 PASS/6 SKIP cada uno, restantes 9 PASS. 39 exclusiones coinciden exactamente con conjunto autorizado. Tres manifiestos e informes HTML verificados, seis huellas técnicas intactas, diff check y rama PASS. A05: F38 corregido (200/304 con navegación efectiva), 183 hints aislados mediante tsconfig strict, regeneración de informe mitigada con reporter explícito y almacenamiento externo. A06: cierre 5.3.7 y 5.3 7/7, paso 5 actividades 3/5; siguiente 5.4 ciclo servidor y aislamiento Vitest, después 5.5 validate. PT0.5.6.6 4/7, PT0.5.6 y PT0.5 5/8. Sin autorización commit/push técnico; no aceptación visual ni accesibilidad. Evidencias locales comunicadas, no acceso directo. Este registro técnico es independiente de los expedientes científicos y no acredita evidencia científica.

## 1. Propósito y alcance

Para la validación web bajo DEC-PT0-CLOUD-003, conservar referencias de controles técnicos de Codex Cloud e informes estándar de Playwright/axe-core de Actions cuando proceda: candidato SHA, Run ID, alcance, resultados y enlace, retención y clasificación de acceso. No exigir colector personalizado ni G01–G10. La acreditación real de los tres navegadores quedó cerrada y aceptada por Dirección el 2026-12-08, mediante C03.5 PASS. Consultar Development Progress para su alcance y evidencias. PT0 permanece abierto. Esta regla no altera el registro ni la custodia de evidencias científicas.

TGCV-Evidence es el depósito permanente privado y transversal del programa TGCV. Conservar allí los originales autorizados, con acceso mínimo y según [CUSTODY_POLICY.md](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/blob/ac339be1285b0f6cba9ff8d579fdb6beb8222c10/CUSTODY_POLICY.md). Actions es el canal temporal de generación y recuperación inicial de artefactos. `TGCV` es el repositorio público de documentación normativa, código y referencias de trazabilidad. Los datos históricos pueden permanecer en su destino autorizado hasta un traslado expresamente aprobado.

### 1.1 Aplicación al modelo operativo

<a id="aplicación-al-modelo-operativo"></a>

El entorno local se utiliza exclusivamente como respaldo o recurso auxiliar cuando sea estrictamente necesario, con autorización expresa, alcance mínimo y registro del resultado en GitHub. No es requisito ordinario de ejecución ni de aceptación.



El modelo operativo de TGCV Web es híbrido Cloud-first (DEC-PT0-CLOUD-003). El paquete autorizado es la unidad de trabajo. PT0 comprende la preparación y acreditación del entorno; el diagnóstico inicial y el desarrollo F1 requieren cierre PT0 y autorización expresa. No se amplía EXEC-004 ni se autoriza publicación o escritura técnica por esta definición.

En los pasos 1–3 del paquete autorizado, identificar fuentes, fijar referencias y comprobar acceso efectivo; en los pasos 5–7 conservar evidencias y verificar su recuperación. GitHub es autoridad para fuentes versionadas; recuperar referencias concretas sin cambiar rama activa ni fusionar ramas completas. SP1: base web y pruebas remotas disponibles parcialmente; suite a11y pendiente de traslado. SP2: libro y PoC localizados en Git, verificar recursos y aprobación editorial. SP3: expedientes Git y artefactos/datasets externos, disponibilidad parcial. SP4: código Git y distribuciones históricas, disponibilidad parcial. Las rutas locales inventariadas son referencias auxiliares, no accesos cloud ni permisos. Seleccionar activos por paquete, verificar procedencia, SHA256, licencia, confidencialidad y destino; preservar originales en lectura, transferir solo copias autorizadas, registrar referencia y verificar recuperación. No importar masivamente ni inventar disponibilidad.

Conservar manifiestos y hashes históricos. Los artefactos Actions son temporales; no presuponer privacidad en repositorios públicos ni conservación permanente. La preservación local registrada no equivale a traslado remoto. No transferir originales sin autorización específica. Registrar origen, referencia Git, run, job, artifact, SHA-256, clasificación, destino, retención y prueba de recuperación. Para LINUX-002, los artefactos de GitHub Actions tienen un periodo de retención configurado de siete días. El traslado a custodia permanente se acredita mediante recuperación desde el commit privado y cotejo de hashes y objetos Git.

## 2. Esquema obligatorio de cada registro

| Campo | Descripción |
|---|---|
| Identificador | Evidencia y experimento asociados |
| Afirmación científica | Relación con matriz vigente |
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

## 4. Circuito de preparación de cada evidencia

![Ciclo de evidencias](figures/ciclo-evidencias.svg)

Priorizar recuperación desde referencias remotas autorizadas. Solo si no existe una fuente remota adecuada, solicitar recuperación auxiliar selectiva y registrar procedencia, integridad, destino y autorización.

1. Matriz vigente: identificar evidencia y alcance científico.
2. Manuscrito y protocolo: recuperar descripción y condiciones experimentales.
3. Localización: consultar primero la referencia de custodia privada cuando exista, luego el artefacto temporal de Actions o una fuente histórica autorizada.
4. Integridad: comprobar procedencia, identidad y correspondencia. Para un depósito autorizado, preservar el original en el repositorio privado, fijar el enlace por commit y verificar los bytes y manifiestos al recuperarlo.
5. Selección pública: determinar qué resultados y archivos pueden publicarse.
6. Expediente Starlight: presentar resultados, límites y trazabilidad.

No repetir experimentos cerrados. Si falta un artefacto, registrar limitación y estudiar recuperación antes de otra actuación. Comprobar disponibilidad y retención de artefactos Actions antes de afirmar que son recuperables. Consultar únicamente fuentes habilitadas conforme a Authorized Source Map y Local Sources Configuration Guide; la localización histórica no concede permisos efectivos. Los artefactos locales tienen igual valor probatorio cuando se acreditan procedencia, identidad e integridad.

### Disponibilidad pública de artefactos — DEC-SP3-ARTIFACT-PUBLICATION-001

| Situación | Tratamiento en la web |
|---|---|
| GitHub público | Enlace a versión identificada y verificada |
| Repositorio científico público | Enlace persistente al recurso original, preferentemente DOI o versión fija |
| Solo local, autorizado para publicación | Copia verificada en GitHub o repositorio científico adecuado; enlace público |
| Local restringido o sin autorización | Resultados autorizados y limitación de acceso explícita; sin enlace local |

Preservar originales. Seleccionar informes, código, tablas, figuras y resultados pertinentes; preferir repositorios científicos especializados para datasets voluminosos y paquetes grandes. Registrar destino público, versión, correspondencia con original, integridad, permisos y comprobación del enlace en el registro asociado. No duplicar indiscriminadamente ni exponer rutas personales. `TGCV` es el repositorio público de documentación normativa, código y referencias de trazabilidad. `TGCV-Evidence` es el depósito privado permanente de originales autorizados. La custodia privada de un original no autoriza su publicación. Clasificar y verificar la integridad de cada material antes de transferirlo, limitar el acceso según su clasificación y obtener autorización expresa antes de publicarlo. La autorización de publicación del material y la del despliegue web son independientes. No asumir que Actions ofrece enlaces públicos permanentes. Aplicar durante SP3, no en CD1.

## 5. Reglas permanentes

- Acceso mínimo autorizado y de solo lectura a todos los datos experimentales originales, cualquiera que sea su ubicación, incluidos los originales en `TGCV-Evidence`. Mantener el depósito privado y Actions deshabilitado. Conservar permanentemente los originales, verificar su integridad al depositarlos y recuperarlos y registrar las nuevas versiones en rutas distintas, sin credenciales reales. Cualquier publicación requiere autorización expresa conforme a la clasificación del material.
- No modificar, eliminar ni reorganizar artefactos históricos.
- No incorporar masivamente datos locales al repositorio Git.
- No ejecutar nuevamente experimentos sin autorización.
- No inventar resultados, hashes, referencias ni enlaces de descarga.
- No publicar datos o artefactos sin verificar sus permisos.
- Registrar las discrepancias entre manuscritos y resultados materiales.
- Mantener separados los activos científicos y los activos divulgativos.


## 6. Registro de evidencias técnicas de preparación

**Registro histórico previsto — TGCV Web Validation, PT0 (contrato sustituido, no ejecutar).** Candidato `web/pt0-validation` en `1af6d9bb395d9931e5315640b3a0b2ff119969db`; no constituye evidencia de ejecución. summary.json y resumen nativo: solicitud, referencias Git, Run ID/intento, versiones, resultados por motor y G01–G10, recuentos e integridad; tiempos pendientes. Artefacto agregado público solo tras autorización, retención 30 días; capturas sintéticas no transferidas sin autorización, logs brutos e inventarios temporales, evidencias internas únicamente en destino privado autorizado. G01/G10 requieren contraste externo. Run ID y evidencia empírica pendientes. Contrato histórico conservado en anexo del Master Plan.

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

Procedimiento E01 preflight, E02 catálogo efectivo, E03 aislamiento/descubrimiento, E04 piloto A01 Chromium escritorio (no sustituye matriz), E05 matriz completa, E06 preservación inmediata incluso fallo, E07 manual/incomplete, E08 incidencias autorizadas, E09 regresión/validate, E10 auditoría. PF01 rama strategy/tgcv-web-master; PF02 divergencia 0/0 tras sync autorizada; PF03 limpio antes de implementar/inventario autorizado antes de ejecutar; PF04 Node/npm compatibles; PF05 lock; PF06 tres motores; PF07 puerto libre; PF08 huellas protegidas; PF09 evidencias previas; PF10 autorización. STOP discrepancias. Directorio externo PT0.5.6.7/ con preflight/, rule-catalog/, discovery/, pilot/, run-01/ (siguientes run-02 etc.), manual-review/, incidents/, regression/, final-audit/; ruta física pendiente. EV01 entorno/versiones; EV02 Git; EV03 SHA256 técnicos incluidos código sin commit; EV04 catálogo JSON (id, descripción, ayuda, tags, URL, clasificación); EV05 discovery JSON; EV06 log; EV07 Playwright JSON; EV08 HTML; EV09 axe normativo JSON; EV10 buenas prácticas JSON; EV11 capturas/trazas si procede; EV12 manual; EV13 incidencias; EV14 regresión/validate; EV15 SHA256SUMS. Preservar passes/violations/incomplete/inapplicable, resultados antes de aserciones, informes externos independientes sin sobrescritura, manifiestos verificados inmediatamente y al cierre, anclar huellas finales de manifiestos en GitHub. Incidencia: ID, criterio, elemento, motor, dimensión, estado, evidencia, causa, decisión, modificación y resultado posterior. Manual: entorno, procedimiento, resultado, evidencia, limitaciones. No evidencia de ejecución todavía.

### PT0.5.6.7 — Cierre de persistencia documental

PT0.5.6.7 — Paso 3 CERRADO documentalmente (2026-12-07): aprobación expresa, seis maestros escritos y releídos íntegramente 6/6; pasos 1–3 cerrados, PT0.5.6.7 3/7 (42,9 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). Referencia de consolidación 5fa791e27e6e4e894a5960f5150ac5327875228d. Siguiente paso 4, pendiente autorización técnica y preflight/sincronización local. No implementación, ejecución, instalación, commit técnico, merge a main ni publicación; no conformidad WCAG ni aceptación visual.

### PT0.5.6.7 — Implementación auditada y consolidación 4.7.3 (2026-12-07)

PT0.5.6.7 — Paso 4: implementación autorizada y auditada (2026-12-07), 4.7.2 cerrado, 4.7.3 consolidación documental en curso; pendiente 4.7.4 verificación y cierre. Paso 4 6/7; 4.7 2/4; PT0.5.6.7 3/7 (42,9 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). Base local y remota comprobada antes de consolidar: 1a75c578ce798894cd099b0b872e40782d7f5e5e. Dos suites nuevas sin commit, validación estática PASS, descubrimiento 467/467, siete manifiestos 38/38 según salidas locales de dirección. Paso 5 requiere autorización expresa y preflight/sincronización preservando las dos altas. Sin ejecución de pruebas de accesibilidad, instalación, commit técnico, merge a main, publicación, conformidad WCAG ni aceptación visual.

Raíz externa /home/pedri/TGCV-evidence/PT0.5.6.7. Evidencias técnicas locales comunicadas por dirección, no acceso directo a bytes. Manifiestos SHA256SUMS (ruta relativa | entradas | SHA256):

| Ruta | Entradas | SHA256 |
| --- | ---: | --- |
| rule-catalog/catalog-uhOyggAG | 6 | 03e19ab7aaf71f8d8298ec8cc66499672fb68724b4ebc216a77b679a74dee684 |
| discovery/discovery-GUjTvRWe | 3 | d53659f2fd531933fcc2ae5153f6437bdc41b1f3d2765bf0d871ecd8061cc001 |
| discovery/isolation-j3WilWlV | 7 | 2923bd6b79d4b96baafcf0c8b87e2daaaa237ae74b2dc31aadd48f980efe635c |
| final-audit/implementation-gWDiuprC | 3 | 280bffd2aaeb6388eeb84483f95df2e360ebc7c904f39cdc2f9c2abac0ea1a11 |
| incidents/methodological-review-rDUxfheq | 6 | 5ea33cb4eb00cca5c8471a8d1652ba2ab4d0f7eaa6756618bb6c4adb40ee77e3 |
| discovery/revalidation-fJ3REsUx | 9 | 1f229876591a5123f6881016635035e775c31753b93d0213d0fc85819b850570 |
| final-audit/revised-implementation-2rZHY6Mo | 4 | 78702dbad571146d82e9049d30a2e46fa67e0923dd3b8f6111e6772b5b42b8bf |

Auditoría U04 verificó conjuntamente seis anclajes y 34 entradas; U08 añadió cuatro entradas verificadas. Acta vigente revised-implementation-audit.json, log, source-SHA256SUMS y manifest-audit.json. Total 7 manifiestos/38 entradas. Auditoría original histórica, no sobrescribir. No evidencia de ejecución de matriz.

### PT0.5.6.7 — Acta de cierre del paso 4 (4.7.4)

PT0.5.6.7 — Paso 4 CERRADO (2026-12-07): implementación autorizada, validación estática y descubrimiento PASS, 4.7 cerrado 4/4; paso 4 7/7; PT0.5.6.7 4/7 (57,1 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). Consolidación 4.7.3 verificada 6/6; comparación directa GitHub 1a75c578ce798894cd099b0b872e40782d7f5e5e..f63c17c4eef7d5976624074441a765efc2dc6458: seis commits, seis maestros exclusivamente, 52 inserciones/4 eliminaciones. Dos altas a11y locales sin commit; 467 casos descubiertos, siete manifiestos/38 entradas según auditoría local comunicada. Siguiente paso 5, pendiente autorización expresa: sincronización segura de documentación preservando altas y huellas, preflight PF01–PF10, piloto A01 Chromium escritorio y evaluación antes de matriz completa. No ejecución de pruebas de accesibilidad todavía, instalación, commit/push técnico, merge a main, publicación, conformidad WCAG ni aceptación visual. La sincronización local del acta de cierre queda pendiente del preflight siguiente.

### PT0.5.6.7 — Evaluación del piloto y resolución técnica (2026-12-07)

PT0.5.6.7 — 5.1–5.4 completados localmente y evaluados PASS (2026-12-07); 5.4 e INC-T-PT0.5.6.7-001 CERRADOS documentalmente tras escritura y relectura exacta 6/6 (referencia a7cbf4493d63364f2147d695a1ec56da39999675). Paso 5: 4/7 (57,1 %); PT0.5.6.7 4/7 (57,1 %), PT0.5.6 6/8 (75 %), PT0.5 5/8 (62,5 %). Siguiente 5.5 matriz completa, pendiente autorización expresa y sincronización documental segura preservando tres cambios locales autorizados y 12 huellas. No aceptación WCAG, commit/push técnico, instalaciones, main ni publicación.

Piloto A01 chromium-desktop intento 2 PASS, arranque integrado 142,4 s, HTTP 200, caso 3,578 s, total 156 s, exit 0, cero retries, dos análisis axe 4.14.1. Timeout 120 s insuficiente, 300 s validado; causa subyacente no demostrada. E01–E08 PASS tras corregir aserción de unicidad y verificar independientemente E07 (6/6). 64 reglas normativas únicas/65 entradas (22 passes, 0 violations, 1 incomplete, 42 inapplicable), 27 buenas prácticas (14/0/0/13); 91/91 habilitadas, cero solapamiento o inesperadas; nueve ausentes deshabilitadas por defecto (seis normativas, tres buenas prácticas). aria-prohibited-attr aparece en dos categorías; conservar categorías y contar IDs únicos. HA01 .header__languages y HA02 span[lang="en"] INC-P, revisión normativa pendiente paso 6; no modificar Home antes de autorización. Evidencia local comunicada por dirección, no acceso directo a bytes. 14 manifiestos/95 entradas acumuladas, no auditoría conjunta final.

Raíz /home/pedri/TGCV-evidence/PT0.5.6.7. Nuevos manifiestos (ruta | entradas | SHA256):

| Ruta | Entradas | SHA256 |
| --- | ---: | --- |
| preflight/execution-DmUfoP2y | 4 | 06ae47ec222bbdb1fee2dc0143b80042d8cae032c7c269ed208475d6caa8b37d |
| pilot/A01-chromium-desktop-YmfupJW0 | 11 | 50f8cd5d41f7a14c27b0d1c8a0a3a548dca3f263ebd359a6a4de03b18cc69986 |
| incidents/webserver-timeout-cyPoP5YD | 6 | 587dbe188a5ea46a136d2d7dbcdbe3be408fa3be926d299ff78c701317d98c8a |
| incidents/preview-latency-5UWz6LBX | 6 | ffe6650187b662ff1ca22f31acc734416dc8b285fff4daed9386a52117e71b77 |
| incidents/timeout-correction-Jf3Uv4x4 | 8 | 3ab411beb77478613dc64da5316a478b198086f26c2e6ed082415a3ddb8f695b |
| pilot/A01-chromium-desktop-02-ko0xYkjQ | 14 | 5cf2cec43960faaf5e2dddfcddc5e93b3493a641cc2012608d4b8a265ac048b4 |
| pilot/evaluation-IAeZxi0U | 8 | bba908f70a1156286cd65aae4965397f6e8cdc9b2ef54d9798edb7418d7236b9 |

Acta evaluation-summary.json 02:27:22 +01:00, logs de evaluación original interrumpida y recuperación, inventario, contraste, incompletos y huellas. Preservar piloto fallido y diagnóstico.

Cierre formal 5.4 e INC-T-PT0.5.6.7-001: seis maestros escritos y releídos exactamente 6/6, referencia a7cbf4493d63364f2147d695a1ec56da39999675. Siguiente 5.5 pendiente autorización expresa. HA01/HA02 INC-P y aceptación final pendientes.

### PT0.5.6.7 — Matriz completa y auditoría (2026-12-07)

EXEC-003 ejecutada. 5.5 y 5.6 cerrados localmente: 90/90 casos reconciliados, 72 aplicables, 18 exclusiones justificadas, 52 PASS, 20 FAIL, 48/48 análisis axe preservados (24 normativos y 24 buenas prácticas), cero violations, 24 incomplete normativos de aria-prohibited-attr (HA01/HA02), cero retries/flaky/errores globales. A05 9 FAIL, A07 9 FAIL, A08 2 FAIL (Firefox y WebKit móvil). I01 foco/obstrucción 6, I02 recorrido Firefox 3, I03 posible recorte 10, I04 decodificación imagen Firefox 1; causas pendientes, no equivalen a infracciones confirmadas. HA01/HA02 INC-P. A08 Firefox móvil sin JSON específico por fallo previo; 20/20 capturas, trazas y contextos. Auditoría local comunicada por dirección: 20 manifiestos/313 entradas (19/308 auditados conjuntamente y cinco nuevas verificadas), 12/12 huellas antes/después, puerto 4322 libre. Base local 95489d44021dad1d6b7212dd45bcc78705e8aed1, rama strategy/tgcv-web-master, configuración autorizada modificada y dos altas a11y sin seguimiento. 5.7 pendiente de verificación documental 6/6; paso 5 6/7 hasta entonces. Paso 6: diagnóstico, clasificación, revisión manual, autorización expresa de correcciones y regresión; aceptación técnica y accesibilidad pendientes. Sin autorización de cambios técnicos, instalaciones, commit/push técnico, main ni publicación. No conformidad WCAG declarada. Evidencias locales no accesibles directamente desde GitHub.

Raíz /home/pedri/TGCV-evidence/PT0.5.6.7. Nuevos manifiestos (ruta | entradas | SHA256):

| Ruta | Entradas | SHA256 |
| --- | ---: | --- |
| preflight/matrix-sync-YWv61rJG | 4 | e5a3956422a38aa94f915f1f6db746f0265b711e637aefc2ef757f80d0e2ff6b |
| preflight/matrix-execution-jqwgPTBJ | 4 | f9886fae6a227426ae32f120f2e1ad9928854e3da713ed38f0d11da8fd1c0050 |
| discovery/matrix-ZMkPWZpm | 7 | 0a1a228b74b4f2b1e123eb67bcc68ada680c21745e8d2d6f63aa5d3a434d907d |
| run-01/matrix-USYHuyea | 148 | 5009aa2cfd7830fb469f5dc1f519285e562363c2043ab3cbe2a5c0a088837343 |
| final-audit/axe-preservation-Fq5hqGSU | 50 | b8c86c97171c9cdd53bdb579f67b029905777e0db60845aeac26d9c8fa793b8e |
| final-audit/matrix-consolidation-zishh3nd | 5 | 4e558c434544935fec533c4e6730c2a32ff28adcc3a01b046754bdbdd3911da5 |

Acta matrix-consolidation-summary.json, matrix-reconciliation.json, failed-cases.json, attachment-inventory.json, manifest-inventory.json. Informe original SHA256 608f6fd26761bd251135d6e0c06ceb145152f0d7a2c7d1961bd042081c2da804. Normativo 540/0/24/996 y buenas prácticas 336/0/0/312 (passes/violations/incomplete/inapplicable). Preservación binaria 48/48.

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

### PT0.5.6.7 — EXEC-004 autorización expresa (2026-12-07; antecedente histórico, no instrucción de continuación)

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

### DEC-PT0-CLOUD-001 — Respaldo Git remoto (2026-12-07)

Backup espejo local reportado PASS por dirección: C:\Users\pedri\TGCV-backups\TGCV-20261207-040919\TGCV.git; 210 ramas, 6 etiquetas, 17142 commits alcanzables, 91617 objetos, 30 MB. git fsck --full completado sin errores reportados; diff de referencias heads/tags sin diferencias. Evidencia: salida de terminal aportada por dirección, no inspección directa del disco. Cobertura Git remoto en el instante del respaldo, anterior a esta acta; no acredita metadatos GitHub, artefactos Actions, objetos LFS externos ni cambios locales. Siguiente: preservar separadamente trabajo local no publicado y evidencias antes de transición. Codex reservado Fase 1; sin migración ni ampliación EXEC-004.

### DEC-PT0-CLOUD-001 — Preservación local (2026-12-07)

PASS según salida de terminal aportada por dirección: TGCV-20261207-040919/local-preservation-20261207-041142, 151 MB; bundle 219 referencias, historial completo según git bundle verify; HEAD dcccb49f7f6eded3ad53c9e00e77cc6f198cb351; estado M web/playwright.config.ts y ?? web/tests/a11y/. Worktree y evidencias archivados y comparados sin errores reportados; evidencias 113 MB; SHA256SUMS 7/7 OK, ancla 5969d1e8d7822cb54bd12f765c675324311289ada28903080224c805d41e78a1. Respaldo remoto y local completados; no restauración de prueba ni inspección directa del disco, no imagen WSL ni archivos ignorados del worktree. No implica traslado remoto del código/evidencias ni aceptación empírica I04. Siguiente hito: viabilidad remota, sin activar Codex antes de Fase 1 ni ampliar EXEC-004; reconciliación selectiva posterior.
