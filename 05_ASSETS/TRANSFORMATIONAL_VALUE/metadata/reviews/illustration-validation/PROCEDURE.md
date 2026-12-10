# TV-ILLUSTRATION-VALIDATION-001 — Procedimiento de validación de ilustraciones

Estado: procedimiento aprobado el 2026-12-10; candidato técnico C01–C09 entregado y favorable en revisión local Debian 13 / Ubuntu 24.04 aislado; **integración y pruebas hospedadas pendientes**, así como validación editorial completa y cierre del control 5. Aplicación inicial: capítulo 6 (TV-DIA-013–045, 66 SVG). Reutilizable por capítulo con rango explícito de identificadores.

## Modelo operativo

GitHub es la fuente de verdad. Codex Cloud realiza el ciclo editorial iterativo; GitHub Actions realiza la validación técnica reproducible y custodia de evidencias. No modificar main, activar workflows ni desplegar sin autorización específica.

```mermaid
flowchart TD
 A[GitHub: manuscritos y SVG originales] --> B[Codex Cloud: comprobar entorno y renderizar]
 B --> C[Inspección visual ES/EN y accesibilidad]
 C --> D{Defectos?}
 D -->|Sí| E[Corrección candidata]
 E --> B
 D -->|No| F[Informe y revisión del candidato]
 F --> G[Autorización e integración]
 G --> H[GitHub Actions: validación independiente]
 H --> I[Custodia de evidencias y cierre documentado]
```

## Identidad y preparación del checkout Cloud

Autorizado el 2026-12-10: si no existe selector de rama, iniciar una tarea nueva limpia desde la rama predeterminada y recuperar explícitamente la referencia editorial autorizada. El nombre local no determina la identidad. Comprobar repositorio, integridad Git, índice y árbol limpios (incluidos no rastreados), SHA remoto y HEAD inicial. Si difieren, recuperar únicamente la referencia autorizada, verificar FETCH_HEAD y crear una rama local nueva con git switch --no-track -c, sin seguimiento remoto. Comprobar de nuevo SHA, limpieza y activos requeridos. Si HEAD ya coincide, no cambiar de rama. Los comandos concretos y las condiciones de parada figuran en [el encargo operativo](CODEX_TASK_CH06.md). No modificar refspecs, forzar cambios, limpiar, resetear, crear worktrees ni escribir referencias remotas. Preservar tareas bloqueadas. La preparación quedó acreditada según el informe Cloud del 2026-12-10: HEAD 991f1514e407ea9cc2a9d2c8369d90eb8e096cd5, rama local sin upstream, árbol limpio y 66 SVG presentes.

```mermaid
flowchart TD
 A[Nueva tarea limpia] --> B[Verificar identidad e integridad]
 B --> C{HEAD coincide con SHA autorizado?}
 C -->|Sí| F[Verificar activos y limpieza]
 C -->|No| D[Fetch explícito y verificar FETCH_HEAD]
 D --> E[Crear rama local sin seguimiento]
 E --> F
 F --> G[Validar originales]
 B -->|Fallo| H[BLOCKED]
 D -->|Fallo| H
 E -->|Fallo| H
 F -->|Fallo| H
```

## Preparación del entorno de renderizado

Autorización del propietario (2026-12-10): entorno virtual Python fuera del árbol editorial, CairoSVG 2.8.2, Pillow 11.3.0 y dependencias necesarias; IBM Plex Sans oficial en ámbito de usuario, con procedencia, versión y hashes registrados. Verificar pesos requeridos, resolución efectiva sin sustitución, imports, versiones y prueba PNG antes de validar. No ampliar permisos de red o sistema. Conservar la revisión base acreditada durante la ejecución; los commits posteriores exclusivamente documentales de autorización no obligan a cambiar el checkout. Si falla una condición, BLOCKED. Instalación de dependencias y fuente completada según informe Cloud; renderizado preliminar realizado, pero el control de pesos tipográficos falló. La validación completa sigue pendiente.

## Incidencia tipográfica del renderizador (2026-12-10)

Informe Cloud del 2026-12-10: checkout local tv-illustration-validation limpio en 991f1514e407ea9cc2a9d2c8369d90eb8e096cd5; Python 3.12.14, CairoSVG 2.8.2, Pillow 11.3.0, Cairo 1.18.4, imports y pip check PASS. IBM Plex Sans @ibm/plex-sans 2.0.0, SHA-256 del paquete 2d3fe0bd0261a1941562bf9b793436ca66d97e334759ca316178d1b84cd2cf59; fontconfig detecta Regular/Medium/SemiBold/Bold. PNG preliminar ES 6.1 a 1440x885 PASS técnico, pero traza real 400→Medium, 500→Medium, 600→Bold y prueba de glifos idénticos 400=500 y 600=700; BLOCKED por insuficiente fidelidad tipográfica. No se ha ejecutado validación de los 66 originales ni inspección bilingüe. Propuesta SIN AUTORIZAR: prueba aislada librsvg/rsvg-convert (Pango/Fontconfig), verificar 400/500/600 sobre archivos de fuente reales, comparación visual, integración candidata en validador y plantilla solo tras autorización. No aceptar CairoSVG como prueba final ni cerrar control 5.

La aceptación exige selección verificable de los pesos 400/500/600, no solo nombres de familias instaladas ni diferencias arbitrarias entre imágenes; comprobar soporte real del backend y artefactos generados. La prueba focalizada y la preparación candidata han sido autorizadas; la adopción definitiva sigue pendiente.

2026-12-10: owner explicitly authorized a focused rsvg-convert trial and candidate validator adaptation only if typography checks pass. Preserve base 991f1514e407ea9cc2a9d2c8369d90eb8e096cd5 and current isolated environment. Check availability; install only within existing permissions, no privileged installation or network expansion. Record renderer and dependency versions, actual font files and hashes for weights 400/500/600, distinct glyph raster tests, and render figure 6.1 ES/EN at width 1440; inspect dimensions, clipping and layout. If any gate fails, BLOCKED. If PASS, prepare candidate validator adaptation for 66 SVGs, preserving original, no commit/push; report diff and evidence before definitive adoption or GitHub Actions changes. No full validation or closure authorized by this trial.

## Ensayo focalizado librsvg — resultado informado

2026-12-10 Codex Cloud reported focused librsvg PASS: rsvg-convert 2.60.0 selected the official IBM Plex Sans Regular (400), Medium (500), SemiBold (600) TTFs and produced distinct raster glyphs for identical test text. Figure 6.1 rendered ES/EN at 1440 × 885; visual review reported legible labels, aligned connectors, no clipping or overlap. Candidate diff switches renderer to rsvg-convert and records its version in manifest; git apply --check PASS; test run produced ES/EN PNG files identical to direct trial, paired sheet and manifest. User-reported ZIP TV-ILLUSTRATION-VALIDATION-001-rsvg.zip is in Codex Cloud /workspace/shared/downloads/ with report/diff/PNGs/traces/hashes. Current chat cannot directly access this Codex-local ZIP; neither diff nor images have been independently inspected here, and they are not integrated in GitHub. Cloud local checkout clean at 991f1514e407ea9cc2a9d2c8369d90eb8e096cd5. Whole chapter 66/66 rendering, 33 paired inspections, candidate integration and control 5 closure remain pending. A focused PASS does not authorize implementation/integration or GitHub Actions activation.

La revisión independiente del diff y evidencias constituye una puerta de aceptación distinta del PASS informado por Codex. No aceptar la adaptación ni modificar workflows antes de esa revisión y autorización.

## Intercambio Cloud temporal · TV-ILLUSTRATION-TRANSFER-001

2026-12-10 transfer TV-ILLUSTRATION-TRANSFER-001: Codex Cloud BLOCKED before commit because GitHub Actions settings query returned HTTP 403. Existing prior Director administrative confirmation is explicitly recorded in TGCV Web Development Progress (06_WEB/development/TGCV_WEB_DEVELOPMENT_PROGRESS.md, strategy/tgcv-web-master, T03 and T04): TGCV-Exchange Actions disabled, administrative API inaccessible; T04 text bidirectional PASS under this confirmation. ChatGPT reverified TGCV-Exchange private, main, push permission on 2026-12-10; direct current Actions setting remains inaccessible, not reverified. No new administrative decision or permission change required on current evidence; Codex should recover recorded confirmation and use it as policy's alternative, stopping if there is conflicting/new evidence. ZIP reported integrity PASS, 525127 bytes, SHA-256 b63f0ffc5cf23b72ca7c57d2befc40254f70a0b39daf9dd993bdab6dc50851ce; original at /workspace/shared/downloads/TV-ILLUSTRATION-VALIDATION-001-rsvg.zip and editorial HEAD 991f1514e407ea9cc2a9d2c8369d90eb8e096cd5 preserved. Transfer remains NOT EXECUTED, do not claim binary transfer PASS until exact commit readback and independent byte/hash verification.

La confirmación previa es evidencia administrativa documentada, no verificación directa actual de configuración. Respetar condiciones de parada ante evidencia contradictoria. La transferencia y revisión independiente se han acreditado posteriormente (véase la sección de recepción). La custodia permanente sigue pendiente.

## Recepción y revisión independiente del paquete binario

2026-12-10: TV-ILLUSTRATION-TRANSFER-001 independent reception PASS. TGCV-Exchange exact delivery commit c2cb1bf28e601a16ef4cf713cf4c71aedc143b52; ZIP 525127 bytes, SHA-256 b63f0ffc5cf23b72ca7c57d2befc40254f70a0b39daf9dd993bdab6dc50851ce; exact commit adds ZIP + transfer manifest only; 0 push workflow runs. Archive contents opened and candidate diff reviewed independently; bilingual figure 6.1 (2910x935 sheet, two original PNGs 1440x885 each) visually favorable. Original SVG Git blob IDs verified against editorial base. Report: metadata/reviews/illustration-validation/TRANSFER_001_INDEPENDENT_REVIEW.md. Full 66 SVG inspection, render backend/font reproducibility, candidate integration and control 5 remain open. Direct Actions settings unavailable; Director's prior disabled confirmation recorded in Web T03/T04 governs.

[Informe de recepción y revisión técnica](TRANSFER_001_INDEPENDENT_REVIEW.md). La transferencia binaria queda acreditada en este alcance focalizado; el ZIP en Exchange sigue siendo temporal y no sustituye la custodia permanente autorizada. El diff no se ha integrado. Reproducibilidad en runner y fidelidad de fuentes siguen condicionando su adopción.

## Arquitectura del validador reutilizable

```mermaid
flowchart TD
 A[Entradas: capítulo, rango, revisión Git] --> B[Control de originales: Git, XML, inventario]
 A --> C[Control del entorno: librsvg, IBM Plex Sans, pesos]
 B --> D[Motor rsvg-convert: resolución controlada]
 C --> D
 D --> E[PNG individuales]
 D --> F[Láminas ES/EN]
 D --> G[Manifiesto: hashes y metadatos]
 E --> H[Codex Cloud: inspección y corrección editorial]
 F --> H
 G --> H
 E --> I[GitHub Actions: validación técnica independiente]
 F --> I
 G --> I
 H --> J[Dictamen de aceptación y custodia]
 I --> J
 J --> K[TGCV: resultados canónicos]
 J --> L[TGCV-Evidence: evidencias seleccionadas y autorizadas]
 H -. Entrega temporal autorizada .-> X[TGCV-Exchange]
 X --> R[Revisión independiente ChatGPT]
 R --> J
```

Las entradas parametrizadas delimitan capítulo, rango e identidad Git. Los controles de originales y entorno son puertas previas obligatorias: inventario exacto, identidad de blobs, XML seguro, versiones y procedencia verificable de librsvg y fuentes oficiales IBM Plex Sans, selección efectiva de pesos 400/500/600. El motor produce PNG individuales a resolución controlada, láminas bilingües sobre blanco y manifiesto con hashes, dimensiones, procedencia y estado de revisión. Codex Cloud realiza inspección y corrección editorial iterativa; GitHub Actions realiza validación técnica independiente únicamente tras autorización. El éxito técnico no equivale a aprobación visual. TGCV-Exchange es canal privado temporal de entrega y revisión conforme a DEC-CLOUD-EXCHANGE-002; TGCV conserva autoridad canónica y TGCV-Evidence solo custodia permanente seleccionada y autorizada. No limpiar ni activar workflows automáticamente.

## Paquete autorizado V01–V10 (2026-12-10)

| Unidad | Alcance y aceptación |
|---|---|
| V01 | Sustituir CairoSVG por rsvg-convert; reproducir prueba focalizada 6.1 ES/EN. |
| V02 | Provisión reproducible de backend y fuentes oficiales, versiones, hashes, dependencias y configuración aislada; no ampliar permisos. |
| V03 | Acreditar selección real Regular/Medium/SemiBold y rasterizaciones distintas 400/500/600; detener ante sustitución. |
| V04 | Validar inventario, identidad Git, XML seguro y originales ausentes/alterados/inválidos; distinguir base rastreada y candidato editorial sin relajar identidad. |
| V05 | Directorio de salida nuevo, sin residuos; comprobar conteos exactos y fallo explícito. |
| V06 | Componer transparencias sobre blanco en láminas. |
| V07 | Manifiesto con procedencia, versiones, hashes, dimensiones, parejas y estado visual por figura; no inferir aprobación visual. |
| V08 | Adaptar plantilla inactiva GitHub Actions con provisión reproducible y controles equivalentes; no activar. |
| V09 | Regresión positiva y negativa, condiciones de parada, parametrización por capítulo; acreditar resultados reales y distinguir comprobaciones pendientes en runner hospedado. |
| V10 | Entregar diff, informe, pruebas y manifiesto por TGCV-Exchange, ruta única BOOK/CH06/TV-ILLUSTRATION-VALIDATOR-V01-V10/; verificar privacidad, permisos, confirmación administrativa Actions deshabilitado T03/T04, tamaño, SHA-256, commit exacto y lectura posterior; no secretos ni sobrescritura. |

Dirección aprueba expresamente arquitectura y preparación/validación del candidato V01–V10 y entrega temporal. Mantener checkout editorial base acreditado 991f1514e407ea9cc2a9d2c8369d90eb8e096cd5; recuperar documentación vigente en solo lectura y comprobar que las entradas técnicas no han divergido. Conservar originales, preparar diff candidato sin commit/push en TGCV; únicamente se autoriza commit/push del paquete de entrega en Exchange. No modificar SVG editoriales, Core, main de TGCV, ni activar workflows, ejecutar validación completa de 66 SVG, integrar candidato, custodiar permanentemente o cerrar control 5. Si un control falla, informar BLOCKED. Entregar evidencia y revisión independiente antes de nueva autorización.

## V01–V10 · Recepción y revisión independiente (2026-12-10)

Paquete entregado por Codex en TGCV-Exchange, commit exacto [`bcbfa00410cd56541bd4117e21fd409fdc895713`](https://github.com/jcarmonabastida-pixel/TGCV-Exchange/commit/bcbfa00410cd56541bd4117e21fd409fdc895713): ZIP **547392 bytes**, SHA-256 `e1ce29af361c33ecc78356cd4d4c00fb1be0f639554b56872c7a28735d99cb9a`. Recepción independiente: tamaño/hash ZIP PASS; 22 entradas CRC PASS; 21 sumas SHA-256 declaradas PASS; 0 runs por push. Log de 18 pruebas locales PASS, no reejecutadas independientemente. Revisión estática de candidato y comparación preliminar del vocabulario SVG de 66 originales sin etiquetas ni atributos no permitidos, pero sin renderizado general.

**Dictamen:** entrega e integridad PASS; candidato favorable en revisión estática, **pendiente de corregir O1 y acreditar O2 antes de la adopción global**. O1: `generate` reinicia numeración de figuras desde 1 al validar subconjuntos, alterando identidad editorial. O2: ejecutable librsvg Debian 13 y dependencias dinámicas locales no han demostrado compatibilidad real en el runner Ubuntu 24.04 de la plantilla. Estado: NO integrado, 66 SVG y 33 parejas no ejecutados en esta validación, control 5 abierto. Informe canónico [`V01_V10_INDEPENDENT_REVIEW.md`](V01_V10_INDEPENDENT_REVIEW.md). Cualquier prueba hospedada o integración requiere autorización separada; no `main`, no workflow activado.

## Consolidación técnica C01–C09 — autorizada por Dirección, 2026-12-10

Solución reutilizable para todos los capítulos del libro. La prueba focalizada de librsvg 2.60.0 y la recepción independiente TV-ILLUSTRATION-TRANSFER-001 son favorables; no equivalen a validación completa ni a integración definitiva.

```mermaid
flowchart TD
 A[GitHub: SVG canónicos, validador y configuración] --> B[Entorno reproducible: librsvg, IBM Plex Sans TTF, Fontconfig, Pillow]
 B --> C[Codex Cloud: renderizado, inspección y corrección iterativa]
 B --> D[GitHub Actions: validación técnica independiente del candidato aprobado]
 C --> E[PNG individuales, parejas ES/EN, manifiesto e informe]
 D --> E
 E --> F[TGCV-Exchange: intercambio temporal verificado]
 F --> G[Revisión y aceptación editorial]
 G --> H[TGCV: resultados canónicos aprobados]
 G --> I[TGCV-Evidence: custodia permanente expresamente autorizada]
```

| Unidad | Alcance autorizado |
|---|---|
| C01 | Incorporar rsvg-convert al validador candidato. |
| C02 | Fijar procedencia, versiones y SHA-256 de los TTF oficiales Regular/Medium/SemiBold. |
| C03 | Configuración reproducible Cloud y GitHub Actions; documentar diferencias de plataforma y versiones. |
| C04 | Fallar ante sustitución tipográfica, errores de renderizado, salidas residuales o inventario incompleto. |
| C05 | Composición sobre blanco y dimensiones correctas. |
| C06 | Manifiesto con versiones, fuentes, hashes, revisión base y estado real de revisión visual. |
| C07 | Regresión positiva y negativa, incluida ausencia de fuente/backend, salidas residuales y fallo de renderizado. |
| C08 | Adaptar plantilla GitHub Actions inactiva; no activar ni ejecutar workflows. |
| C09 | Documentar instalación, ejecución, aceptación, intercambio y límites. |

Preparar las nueve unidades como paquete candidato único en la tarea Cloud existente, conservando el checkout acreditado 991f1514e407ea9cc2a9d2c8369d90eb8e096cd5 y las evidencias previas. Usar permisos existentes; detenerse si se requiere ampliación. No modificar SVG originales ni manuscritos, no integrar en TGCV ni modificar su main. Entregar diff, pruebas, versiones, trazas, manifiesto e informe mediante TGCV-Exchange, operación TV-ILLUSTRATION-CONSOLIDATION-001, ruta única BOOK/CH06/TV-ILLUSTRATION-CONSOLIDATION-001/; commit y lectura exacta con tamaño y SHA-256 conforme a EXCHANGE_POLICY.md. No limpiar entregas anteriores ni escribir en TGCV-Evidence. La autorización cubre preparación y pruebas de regresión focalizadas, no ejecución completa de 66 SVG, adopción definitiva, activación de Actions ni cierre del control 5. La reproducibilidad efectiva en runner hospedado queda pendiente de acreditación.

## Resultado acreditado de consolidación C01–C09 (2026-12-10)

[Informe independiente](CONSOLIDATION_001_INDEPENDENT_REVIEW.md). TGCV-Exchange entregó el candidato en el commit `df98bc4fc22b3f808ab3d33e7deed622acb60169`, ZIP de 1.501.143 bytes, SHA-256 `d8d6e11b519ffddcc958e3393ab4936feffb9f45b1aa37043d76543e2c4f4186`. Recepción verificada independientemente: 40/40 CRC, 39/39 SHA-256 internos, rutas seguras y 0 runs por push.

El productor informa **25/25 regresiones PASS en Debian 13 y 25/25 en Ubuntu 24.04 aislado**, con pesos 400/500/600 correctos y PNG de figura 6.1 idénticos entre plataformas. Los registros y la guía de instalación se han leído y contrastado con el alcance autorizado, **sin reejecución independiente**. Se considera resuelta localmente la compatibilidad O2 en el entorno aislado documentado, **no acreditada aún en el runner hospedado de GitHub Actions**. La plantilla sigue inactiva y el código no está integrado en TGCV.

Quedan explícitamente separados: (i) la decisión de integrar el candidato en rama editorial sin modificar `main`; (ii) la activación y ejecución hospedada manual —con las exigencias propias del workflow en rama predeterminada—; (iii) el renderizado e inspección de **66 SVG y 33 parejas**; (iv) la custodia permanente autorizada y cierre del control 5. No ejecutar esas fases por inferencia de este PASS local.

## Validación técnica

Ejecutar desde la raíz del repositorio:
```bash
python 05_ASSETS/TRANSFORMATIONAL_VALUE/metadata/reviews/illustration-validation/validate.py --chapter 6 --first-id 13 --last-id 45
```

Comprobar revisión Git, inventario, identidad de blobs, XML, renderizado, dimensiones de parejas y títulos/descripciones. Registrar versiones y fuente tipográfica efectiva. Inspeccionar cada PNG y pareja; comprobar recortes, solapamientos, contraste, conectores, exactitud matemática, equivalencia lingüística, ubicación, pies y textos alternativos. No inferir éxito visual del XML. Corregir únicamente defectos editoriales autorizados y repetir validación. Registrar hashes antes/después.

```mermaid
flowchart TD
 A[66 SVG originales] --> B[Identidad Git y XML]
 B --> C[Renderizado PNG]
 C --> D[66 PNG individuales]
 C --> E[33 láminas ES/EN]
 B --> F[Manifiesto SHA-256 y revisión]
 D --> G[Inspección editorial]
 E --> G
 F --> H[Control técnico y custodia]
 G --> I[Dictamen]
 H --> I
```

## Ejecución y custodia

Runner Ubuntu 24.04, máximo 10 minutos, permisos de contenido de solo lectura, checkout sin persistir credenciales. Plantilla manual inactiva; resolución provisional 1440 px, retención provisional 14 días. La activación manual puede exigir presencia del workflow en la rama predeterminada: no modificar main sin autorización. Acreditar recuperación efectiva de evidencias y tipografía IBM Plex Sans antes del cierre. La conservación duradera del informe y manifiesto debe quedar vinculada a la revisión Git; la retención temporal no equivale a custodia permanente.

## Secuencia y aceptación

1. Registrar autorización.
2. Preparar script.
3. Parametrizar capítulo y rango.
4. Preparar plantilla inactiva.
5. Revisar candidato y entorno.
6. Ejecutar Codex Cloud, revisar informe y autorizar integración; ejecutar GitHub Actions solo con autorización específica.
7. Recuperar y verificar evidencias.
8. Cerrar control 5 únicamente tras inspección efectiva, correcciones verificadas y dictamen técnico/editorial.

Etapas 1–5: preparación y revisión técnica del candidato realizadas en el alcance local; C01–C09 transferido y su integridad revisada independientemente. Las pruebas en runner hospedado, la integración del candidato, la inspección de 66 SVG/33 parejas y la custodia/cierre continúan pendientes.

## Activos operativos

- [Script](validate.py)
- [Plantilla GitHub Actions](workflow.template.yml)
- [Encargo Codex Cloud capítulo 6](CODEX_TASK_CH06.md)
- [Registro de contenidos](../../content-registry.yml)

## Autorización de la iteración O1–O2

2026-12-10: Dirección autoriza expresamente la iteración O1–O2: corregir numeración editorial de subconjuntos mediante mapeo autorizado o parámetro de inicio verificado, añadir regresiones de subconjunto no inicial y otros capítulos; comprobar compatibilidad efectiva de librsvg y fuentes 400/500/600 en Ubuntu 24.04 aislado, con prueba focalizada y procedencia de dependencias. Si no existe entorno Ubuntu 24.04 autorizado, declarar O2 BLOCKED; no sustituir por Debian ni activar Actions. Entregar candidato, diff, pruebas y manifiesto por TGCV-Exchange en ruta nueva BOOK/CH06/TV-ILLUSTRATION-VALIDATOR-O1-O2/. Mantener base editorial 991f1514e407ea9cc2a9d2c8369d90eb8e096cd5 y candidato V01–V10 de Exchange bcbfa00410cd56541bd4117e21fd409fdc895713. No integración, main, ejecución completa de capítulo, ampliación de permisos ni cierre del control 5 autorizados.
