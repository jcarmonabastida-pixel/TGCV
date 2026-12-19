# TGCV — Registro de evidencias y artefactos

## DEC-WEB-PT1.3-COR-002 · Aceptación del correctivo y preparación de QA

La revisión de 9a198097 reúne 18 capturas WebKit verificadas contra el manifiesto técnico y una hoja de evaluación humana. Se reserva la identificación por workflow, SHA, árbol, run e intento para los dos informes futuros. No hay resultados hospedados de esta validación ni transferencia externa de evidencias. [Expediente único](work-packages/PT1.3-QA-FINAL-001/README.md).

## Referencia vigente · 2026-12-14

[Aceptación de Dirección](TGCV_WEB_DEVELOPMENT_DECISION_REGISTER.md#aj-01-a-aj-05) sobre 159b177f. Se verificaron los manifiestos de [REF-001](work-packages/EXEC-002/DEC-WEB-DESIGN-REF-001/SHA256SUMS) y [COR-001](work-packages/EXEC-002/DEC-WEB-DESIGN-REF-001-COR-001/SHA256SUMS), con 42 y 112 archivos respectivamente. Entre ff73b0b1 y 159b177f solo cambian home.css y la prueba responsive de Home. Las evidencias de Explora mantienen su validez. Se conservan las reservas documentadas, incluido el exceso interno del pie con raíz al 200 % a 1025px.

## [DEC-WEB-DESIGN-REF-001-COR-001](work-packages/EXEC-002/DEC-WEB-DESIGN-REF-001-COR-001/README.md) · 2026-12-14

COR-001 · Barrido de 256 anchos útiles, 104 capturas comparativas y 208 mediciones por versión, idioma, sección y ventana en total. Build y QA local sobre 159b177f. Manifiesto SHA-256 en el dossier.

## [DEC-WEB-DESIGN-REF-001](work-packages/EXEC-002/DEC-WEB-DESIGN-REF-001/README.md) · 2026-12-14

REF-001 · Galería de 36 pares, 80 filas de medición incluyendo el punto adicional a 1279px, registros de QA sobre ff73b0b1 y SHA-256. Base de comparación accae751.

## [DEC-WEB-TYPOGRAPHY-001](work-packages/EXEC-002/DEC-WEB-TYPOGRAPHY-001/README.md) · 2026-12-14

TYPE-001 · 36 referencias de RESPONSIVE-001 reutilizadas, 36 PNG nuevos, mediciones de 72 vistas, reflujo, QA y huellas SHA-256. El alcance se limita a Home y Explora.

## [DEC-WEB-RESPONSIVE-001](work-packages/EXEC-002/DEC-WEB-RESPONSIVE-001/README.md) · 2026-12-14

RESP-001 · 72 PNG completos, comparación de texto, imágenes, destinos y filas, ocho cotejos de píxeles de escritorio, QA local y SHA-256. Sin certificación WCAG. Fuentes web/home-visual-001 y web/design-003. Candidato 64f932df.

## [DEC-WEB-IDENTITY-003](work-packages/EXEC-002/DEC-WEB-IDENTITY-003/README.md) · 2026-12-14

Ocho capturas de Header y Footer ES/EN, mediciones de cuatro rutas y huellas SHA-256. Candidato 776a1d12 verificado en web/home-visual-001. Validación local favorable. Aceptación humana pendiente.

## [DEC-WEB-HOME-REF-002](work-packages/EXEC-002/DEC-WEB-HOME-REF-002/README.md) · 2026-12-14

Candidato 65779dba. Doce capturas ES/EN del Playground en tres anchos, mediciones en cuatro anchos, resultados de 30 pruebas locales y huellas SHA-256. El alcance es visual y no acredita aceptación humana.

## [DEC-WEB-HOME-REF-001](work-packages/EXEC-002/DEC-WEB-HOME-REF-001/README.md) · 2026-12-14

Candidato 5114ab4e. Ocho capturas ES/EN, huellas, matriz de correspondencia y 150 comprobaciones locales de navegador superadas con 12 exclusiones previstas. La galería documenta la interfaz y no constituye una aceptación humana ni un experimento nuevo.

## 1. Función

Este registro permite localizar y contrastar las evidencias que respaldan afirmaciones científicas, aceptación de software o capacidades de infraestructura. Ninguna de esas categorías sustituye a otra. Un PASS de un fixture no valida el producto ni una conclusión científica.

![Ciclo de evidencias](figures/ciclo-evidencias.svg)

## 2. Identidad mínima y custodia

Cada entrada registra cuestión o criterio, fuente, revisión Git, ejecución e intento cuando existan, resultados, integridad, estado de revisión, restricciones de acceso y destino de custodia. La ubicación no demuestra por sí sola autenticidad; la integridad no autoriza publicar.

Los expedientes científicos aprobados conservan su fuente original. TGCV-Evidence se reserva para custodia privada autorizada; TGCV-Exchange para intercambios temporales autorizados; los artefactos de Actions pueden caducar. Las copias públicas requieren selección, licencias y permisos verificados.

## 3. Evidencia científica preservada

PT3.1 integrado y cerrado con reservas por [DEC-WEB-PT3.1-001](work-packages/EXEC-002/DEC-WEB-PT3.1-001.md). EV-01 v0.1 queda consolidado como inventario documental inicial. PT3.2 queda integrado y cerrado con reservas documentales según [DEC-WEB-PT3.2-001](work-packages/EXEC-002/DEC-WEB-PT3.2-001.md). Las huellas de los derivados constan en el acta de cierre. PT3.3 v0.1 integrado y cerrado con reservas por [DEC-WEB-PT3.3-001](work-packages/EXEC-002/DEC-WEB-PT3.3-001.md). La aceptación cubre la plantilla y ejemplos ES/EN y el contrato conceptual [ST/EV v0.1](work-packages/PT3/pt3.3-contrato-st-ev.md). F3 sigue abierta. [PT3.4 v0.1](work-packages/EXEC-002/PT3.4.md) pendiente de aceptación. [DEC-WEB-PT3.4-RS-001](work-packages/EXEC-002/DEC-WEB-PT3.4-RS-001.md) · [PT3.4-CORR-001 v0.1](work-packages/EXEC-002/PT3.4-CORR-001.md) con primera fase documental revisada según [DEC-WEB-PT3.4-CORR-RC-001](work-packages/EXEC-002/DEC-WEB-PT3.4-CORR-RC-001.md) y segunda fase sin autorización. La recepción confirmó el inventario y cuatro discrepancias materiales. Siguen abiertos tres patrones inválidos y las reservas científicas.

**C10-S Direct Z_T.** Se conserva como evidencia causal sintética acotada para V_CONT; no demuestra validez empírica ni capacidad predictiva.

El [release confirmatorio](https://github.com/jcarmonabastida-pixel/TGCV/releases/tag/c10s-direct-zt-confirmatory-evidence) contiene `confirmatory.zip` y `preservation-audit.json`. La revisión canónica corresponde al candidato `9c17fcf6b45102764e83d64aa357b1bb43c9c947`. La auditoría de preservación reporta 3606 archivos y 1800 identidades primarias únicas; [run de ciencia 47239499158](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/47239499158). El SHA-256 del ZIP es `d5b22c626663190a58c46376cb5d1a699c6908ec203424870c1a0c2f4ca56e2f`.

Registro de preservación: [fuente canónica](https://github.com/jcarmonabastida-pixel/TGCV/blob/main/00_GOVERNANCE/SIP/TGCV_C10_S_DIRECT_ZT_PRESERVATION_RECORD_001.md). Metadatos y huella declarada contrastados en Source Inventory §12.1; no se recalculó el ZIP en esta consolidación. El PDF local Tier A no es el artefacto confirmatorio. Las ocho rutas experimentales anteriores están localizadas; su comprobación material se realizará por paquete SP3.

La matriz científica vigente y el procedimiento de actualización gobiernan la interpretación de cualquier resultado. Las evidencias sintéticas acotadas no se presentan como generalización empírica.

## 4. Acreditación de ingeniería y navegadores

La referencia actual de validación técnica es el candidato `8f7ced8950c7d56b567f3ddc253e2acece273ddc`. En el [run 48833531571](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48833531571/attempts/1), intento 1, GitHub Actions comprobó su identidad y superó 330 E2E y 51 pruebas de accesibilidad, con cero fallos y 42 omisiones justificadas. Abarcó Chromium, Firefox y WebKit en escritorio, tableta y móvil, incluida la preparación y limpieza del sandbox.

| Evidencia | ID GitHub | Tamaño | SHA-256 medido |
|---|---:|---:|---|
| ZIP E2E | 16551130474 | 376225 bytes | `edf12e9873e4321a55947d9731cf8c57d3a56817ec1eaa11d4bff949ddbd9249` |
| ZIP accesibilidad | 16551710314 | 1234088 bytes | `f673eb724f44f05df4e7388c40f06d32985e13e0f4b3cf1e2d3bf05f583142ee` |

Los ZIP originales pasaron verificación independiente de SHA-256 y estructura CRC; se extrajeron los informes Playwright y se examinaron nueve capturas. Las quince auditorías axe contienen cero violaciones confirmadas, pero una observación `incomplete / serious` de `aria-prohibited-attr` en dos elementos del selector de idioma. La revisión técnica de esta advertencia sigue abierta. **La custodia permanente es PASS.** Ambos originales y el manifiesto están en el repositorio privado TGCV-Evidence, commit `cbcf316b9b5c2f0953bca01765eeb1b36b3a81d1`, rama `custody/pt0-trans-05`. Su identidad con los archivos originales se comprobó mediante SHA-256, CRC y objetos Git coincidentes. La [acta de custodia](work-packages/PT0/PT0-TRANS-05-CUSTODY-RECEIPT.md) ofrece rutas, controles, límites y enlaces inmutables. La caducidad de los artefactos temporales del origen deja de ser un riesgo para estos originales.

El [informe independiente de PT0-TRANS-05](work-packages/PT0/PT0-TRANS-05-INDEPENDENT-REVIEW.md) documenta detalles y límites. Como antecedentes se conservan la [PoC Cloud](work-packages/PT0/PT0-CLOUD-NATIVE-POC-001-RESULT.md), donde Playwright directo no pudo navegar los tres motores pero Chrome gestionado pasó un fixture 6/6, y la validación histórica C03.5. El circuito autónomo permanece congelado y no reemplaza estas evidencias.

PT0-TRANS-06: entrega de planificación y ensayo local recibida; D01–D06 aprobadas. Custodia definitiva pendiente; no atribuir al ensayo concurrencia real de sesiones Codex. Véase [Work Workflow](TGCV_WEB_WORK_WORKFLOW.md) y el acta de Dirección.

## 5. De un resultado a una ficha pública

SP3 identifica la afirmación y el expediente, contrasta originales y permisos y prepara una ficha ES/EN con ID estable. El manifiesto de publicación consigna fuente, idioma, revisión, digest cuando proceda, licencia, destino y comprobación de enlaces. La aceptación editorial y científica no constituye autorización de subir datos ni de desplegar.

Los originales no se modifican; las copias autorizadas se verifican antes y después de su transferencia. Las rutas locales y enlaces temporales de Actions no se ofrecen como destinos públicos permanentes.

## 6. Antecedentes

Los manifiestos, huellas, runs, informes de etapa B/C y procedimientos anteriores permanecen en los expedientes individuales y en el [Expediente histórico fijado](https://github.com/jcarmonabastida-pixel/TGCV/tree/7f95a7258652a67a48e35283284f59938e04cdfd/06_WEB/development). El registro actual muestra la evidencia necesaria para decidir el desarrollo web, no una reproducción cronológica de cada intento.

### DEC-WEB-ACC-001 · 2026-12-12

PT1.1-QA-002: run 48918074368, intento 1, job 150450012473; artefactos originales 16592382784 y 16592286509; custodia reportada en TGCV-Evidence b954e230cabb4b525b27ad1546b1ec62efc8e1ee; transferencia de revisión TGCV-Exchange 06ed38a9a145688aafd26207365f40b448918b74. La confirmación humana es declaración expresa de Dirección, no ejecución independiente del asistente. Candidato `f8373034baff83ec0c7c5e08d9e7a20a36ab940b`. [Acta de aceptación](work-packages/EXEC-002/DEC-WEB-ACC-001.md). Sin modificación de main, publicación ni nuevos despachos de Actions.


### PT4.1-REV-001

Recepción del expediente privado con SHA-256 exterior y ocho huellas internas recalculadas y coincidentes. Contraste estructural, aritmético y contractual H3 favorable con límites. [Dictamen y trazabilidad](work-packages/EXEC-002/DEC-WEB-PT4.1-001.md).

### PT1.1-COR-QA-INFRA-001 · 2026-12-13

Preflight con STOP de publicación. Expediente privado recuperado por commit en repositorio aislado. Igualdad binaria de 22 archivos y verificación de 21 huellas. Bundle incremental y diff reconstruyen el mismo árbol local. Sin run hospedado nuevo. SHA-256 del fichero de sumas f8f1821a42f24a6933a5eaa31a8b761bc40632f1c98f2d13cbaeed25edaaddb3.

### PT1.1-COR-QA-ISO-001 · 2026-12-13

Aislamiento y lectura de la referencia auxiliar. Custodia privada recuperada por commit en repositorio independiente con 26 archivos idénticos y 25 huellas verificadas. SHA-256 del fichero de sumas afd4c06c0c8adc0a1f420d8fa51292e9e684a9e31a24844f214d8795eee8dc33. Sin artefactos de ejecución nuevos.


### DEC-WEB-PT4.2-001 · 2026-12-13

Expediente privado PT4.2-REV-001 v1.1: ocho huellas recalculadas coincidentes, revisión documental, estática y visual favorable. Pruebas de navegador reportadas, no reproducidas independientemente. [Acta](work-packages/EXEC-002/DEC-WEB-PT4.2-001.md).

### PT1.1-COR-QA-ISO-001 · Confirmación de capacidad · 2026-12-13

Anexo administrativo privado verificado por recuperación independiente desde commit exacto. Nueve archivos coincidentes y ocho huellas verificadas. SHA-256 del fichero de sumas a336711af25305de1577b44e94ea6177772d8f685a887019a3ff7bcc06c1ec13. Inventario, estimación y concurrencia histórica. Sin artefactos nuevos de ejecución.

### PT1.1-COR-QA-EXEC-001 · 2026-12-13 · BLOCKED

Corte documental 6652cf219baa2b8c46cb27899900c9e0d0ab0a5f. git cat-file no encuentra 522d3af1e8c9125b08ddc3c313da104468210265 y upload-pack responde «not our ref». Rama técnica ausente. Padre disponible f8373034baff83ec0c7c5e08d9e7a20a36ab940b, árbol esperado 75e1191778dbb99468c06eae18aa4ee7ef29bbb9 sin verificar. main d717c36831c7a203ec7cdc15c79bc23351f36e63. Coordinador conforme a la decisión, workflow SHA-256 1ccb48bb59fd80d4c82b6c4cd9d58c949a058832b3703a39ae3fd230d90dbf3f y manifiesto de 818d340c SHA-256 509729119d1bbeacd4aa3cdd0063049140428427b6a536d5536e7168140e77ec.

Sin run del coordinador, intento, tiempos, ZIP ni custodia de ejecución. browser e identity NOT RUN. De 531 históricos, 477 sin ejecutar y 54 exclusiones previstas. De 234 complementarios, ninguno ejecutado. Total 0/711 ejecutables de 765. Axe L1 0/108 y visuales 0/36. Sin PASS ni FAIL acreditados ni contraste con QA-002. Pendientes Starlight ES con ruta real, zoom nativo al 200 %, Apple Touch Icon físico, selección y fallback de favicons, lectores de pantalla y revisión humana WCAG 2.2 AA, editorial y visual.

### PT1.1 · DEC-WEB-COR-SIMP-001 · 2026-12-13

Entrega de intercambio 63cf10b2 verificada (42 archivos). Candidato 3d01e076c88f41bd04dba501c799f5c60f6f05ec. [Capturas y registros privados](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/tree/76b41305b7550fd31850cb31358ef04380abbae3/06_WEB/F1/PT1.1/L1-3d01e076) recuperados con seis sumas conformes. npm run validate correcto, ocho pruebas, tres páginas y cinco recursos cotejados. Chrome administrado muestra una marca legible con nombre localizado por Home a 320, 375, 390 y 1440 px. Starlight EN (404) claro y oscuro y retorno con Enter comprobados en 9ef2a28c antes del ajuste exclusivo de Home. Firefox local falló al abrir página y WebKit carecía de bibliotecas. Pendientes regresión multimotor, axe, zoom nativo, lectores, dispositivos, fallback de iconos, Starlight ES y revisión humana. Despacho extraordinario cancelado sin consumo.

### PT1.1 · Continuidad sobre L1 aceptado · 2026-12-13

Rama web/pt1-1-continuidad, d82330cd8b396030c664c5fea8a5e271dba83463 recuperado independientemente. Solo cambian Header.astro y home-bilingual.spec.ts. npm run validate superado con ocho pruebas unitarias, tipos, lint, formato y tres páginas compiladas. Ambas Home con un H1, cinco H2 principales y alternas ES/EN. Chrome Cloud en escritorio confirmó en ambos idiomas Enter sobre Aprende/Learn, Tab al selector con cierre, Tab a la primera acción y Escape sin pérdida de foco. Simulación DOM de escritorio y menú compacto en ambos idiomas reprodujo el defecto anterior y verificó la corrección. Sin ejecución hospedada.

Próximo hito ordinario de QA sobre el SHA vigente: 549 casos enumerados en ocho archivos, incluidos 18 nuevos de foco. Separar exclusiones y contrastar con QA-002 (477 superados, 54 exclusiones y 51 informes axe del candidato anterior). Incorporar la matriz L1 de 234 escenarios, 108 auditorías y 36 comparaciones tras actualizar las referencias de ejecución al candidato vigente. Revisar teclado móvil real, tres motores, selector, temas, geometría, zoom nativo, iconos en dispositivo, lectores y WCAG manual. Starlight ES al existir ruta. Ningún resultado histórico se imputa al nuevo SHA.

### DEC-WEB-PT1.1-002 · 2026-12-13

Aceptación funcional de d82330cd con las reservas del registro de continuidad precedente. En el próximo hito ordinario identificar el SHA probado, ejecutar la regresión integral y multimotor, documentar accesibilidad humana y dispositivos físicos y separar exclusiones y pendientes. Conservar QA-002 sobre f8373034 como antecedente. Sin nuevo run ni atribución de resultados por la aceptación.

### PT4.3-COR-001 y PT4.3-QA-001 · 2026-12-13 UTC

Ensayos del productor sobre 412b1810be43c91d1d34dab1d7b900c5414b9862. 14 pruebas unitarias y de contrato, 162 regresiones focalizadas, 60 secuencias de fallo y recuperación, 108 capturas y cuatro series A11. ZIP temporal de 21 723 378 bytes, 190 entradas, SHA-256 e7c7d5e174aeb5728c55cccb583d25148aa90abcc6f7efe737a85ee3ef560e57. Manifiesto SHA-256 261575a6c02ecb8cdc9b14418062cda095b5ea1a84685f13d3e9064fb5e8ff22. Recuperación verificada. [Admisión hospedada](work-packages/EXEC-002/PT4.3-QA-001.md) detenida antes de publicación. No existen run ni artefactos hospedados de esta operación.

## DEC-WEB-PT3.4-CORR-RC-001 · 2026-12-14

Dirección aprueba el dictamen independiente RC01–RC06 de la primera fase documental. **FAVORABLE CON RESERVA MENOR**. Recepción independiente completada e integridad del ZIP y manifiestos acreditada. Se reconciliaron estructuralmente 703 referencias y se vincularon 150 objetos. Hay 178 actuaciones preparadas y ninguna cursada. Persisten cuatro FAIL materiales y tres bloqueos de formato. PT3.4 pendiente de aceptación, F3 abierta y segunda fase correctiva sin autorización.

| Control | Dictamen |
|---|---|
| RC01 | PASS |
| RC02 | Favorable con reservas |
| RC03 | PASS documental |
| RC04 | Favorable con reservas |
| RC05 | Favorable con observación aritmética |
| RC06 | PASS de preparación |

**RC05.** Q1, Q2 e I5 suman 3 × 1 h. Q3, C4, Q6, E7, E8, E9 y Q10 suman 7 × 0,5 h. Total reconciliado de **6,5 horas humanas estimadas** frente a 6 h en el resumen original. Cada grupo se cuenta una vez. La conciliación conserva el candidato y no imputa horas reales ni cambia la línea base.

[DEC-WEB-PT3.4-CORR-RC-001](work-packages/EXEC-002/DEC-WEB-PT3.4-CORR-RC-001.md) · [Matriz de 16 actuaciones pendientes](work-packages/EXEC-002/PT3.4-CORR-RC-001/matriz.csv). Sin solicitudes cursadas ni cambios de custodia.

### [PT3.4-Q1Q2-001 · admisión](work-packages/EXEC-002/DEC-WEB-PT3.4-Q1Q2-001.md)

La admisión documental del 14 de diciembre de 2026 concluye con siete STOP individuales. Cero envíos, justificantes, respuestas recibidas o respuestas en espera. La autorización identifica alcance e ID, pero los custodios propuestos carecen de destinatario competente y canal acreditados para estas consultas. Dirección debe concretar la designación y el circuito de custodia antes de reexaminar cada envío. PT3.4 sigue pendiente de aceptación, F3 abierta y segunda fase sin autorización.

## DEC-WEB-PT3.4-CUST-001 · 2026-12-14

Dirección TGCV aprueba el [circuito administrativo Q1/Q2](work-packages/EXEC-002/DEC-WEB-PT3.4-CUST-001.md) hasta el retorno operativo por el proyecto ChatGPT. Dirección centraliza coordinación, autorización e incidencias. Codex presta apoyo documental y seguimiento. GitHub conserva el registro canónico. TGCV-Evidence requiere autorización específica previa para cualquier depósito privado.

Las autoridades científicas y emisoras siguen sin acreditar. Se mantienen los siete STOP de la [admisión anterior](work-packages/EXEC-002/DEC-WEB-PT3.4-Q1Q2-001.md), siete consultas preparadas y ninguna cursada, cuatro FAIL materiales y tres bloqueos de formato. PT3.4 pendiente de aceptación y F3 abierta. Q3, C4 y segunda fase sin autorización.

## INC-WEB-INTEGRATION-001 · Aceptación y cierre (2026-12-18)

[Acta y matriz de resultados](work-packages/EXEC-002/INC-WEB-INTEGRATION-001/README.md); [candidato exacto](https://github.com/jcarmonabastida-pixel/TGCV/commit/38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5); [run 50330858546, intento 1](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50330858546) SUCCESS: 1.089 E2E, 249 Axe, 29 Vitest, 122 contratos MOI, 23 book-sync, 0 FAIL y 48 omisiones previstas. Jobs 155257856731, 155257856653 y 155257855869; revisión humana 7/7 comunicada. Artefactos temporales de generación (17242805634, 17242675889, 17240249562), E2E (17242297321, 17244025931, 17243331675) y a11y (17241869266, 17242592295, 17243961300) identificados en Actions. No se declara custodia binaria independiente ni publicación; se conserva el resultado y trazabilidad en GitHub.

## PT1.5 / PT2.4 / PT4.3 · Cierre formal

Dirección autoriza el cierre formal de [PT1.5-CLOSE-001](work-packages/EXEC-002/PT1.5-CLOSE-001.md), [PT2.4-CLOSE-001](work-packages/EXEC-002/PT2.4-CLOSE-001.md) y [PT4.3-CLOSE-001](work-packages/EXEC-002/PT4.3-CLOSE-001.md) (2026-12-18), sobre [38d5dbdbe0b5](https://github.com/jcarmonabastida-pixel/TGCV/commit/38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5) y [run 50330858546](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50330858546). PT1.5 aceptación definitiva de Experimenta contenedora; PT2.4 aceptación y cierre de Parte I en previsualización aislada, sin promoción ni publicación, Partes II/III fuera del corte; PT4.3 aceptación y cierre con reservas A8, A9, A10 y A13 no acreditadas específicamente. Se preservan las puertas independientes de publicación y de futuros WP. No se modifica código ni se autoriza main. Los estados de aceptación pendientes en registros anteriores quedan superados únicamente en este alcance.

Pruebas específicas contenidas en run 50330858546: Experimenta 18 E2E y 18 accesibilidad; Libro 90 y 36; Playground 54 y 18. Total específico 234; no adicional a las 1.512 PASS. Evidencias PT4.3 históricas vinculadas en su acta, sin trasladar resultados específicos a un SHA distinto. No se declara acreditación de A8/A9/A10/A13 ni nuevas custodias binarias.

## SP2-IE-REC-003 · Recepción y cierre (2026-12-19)

[Dictamen y recepción](work-packages/SP2/SP2-IE-REC-003-RESULT.md), [acta aceptada](work-packages/SP2/SP2-IE-CLOSE-002.md), [run 50497534109](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50497534109) intento 1, SHA 9411cc0fc454e60a597cbf3abd3ce16976698d6c, job 155813412131 book-maintenance: 31/31 tests + 2/2 smoke Chromium ES/EN, 24 rutas, 376 derivados idénticos y 381 salidas gestionadas, no-op. [Artefacto original](work-packages/SP2/evidence/SP2-IE-REC-003-50497534109.zip) ID 17312644583, 394553 bytes, SHA-256 3a79e3c61c128c7d4b1d2aff2e855aa6d27226c2da19c7fe751114f7d064c9e7; [informe de recepción](work-packages/SP2/evidence/SP2-IE-REC-003-reception.json). Custodia verificada de ZIP original, no de bytes del CAS/editoriales. Sin QA integral nueva ni producción. IE.2/IE.5 cerrados con reservas, IE.4 pendiente.
