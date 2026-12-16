# DEC-WEB-QA-RECON-001

Fecha: 2026-12-15. Estado: autorizado por Dirección; ejecución pendiente de cierre.

## Base y evidencia
Candidato PT2.2 COR-006: 4749c8dee2b2ddec8eca6c659605b5ccfcde3309. QA específica: run 49544102091, 144/144 PASS. Regresión general: run 49549899344; Chromium y WebKit 191 PASS, 52 FAIL, 15 omitidas cada uno; Firefox E2E agotó 18 minutos. A11y por motor 35 PASS, 6 FAIL, 1 omitida. Los fallos de interacción no equivalen a infracciones axe. Comparación con base cf7b69b042217b769de3c5749df952591246ac80: únicamente StarlightHeader.astro y foundations.spec.ts modificados. Preexistencia de fallos aún no acreditada experimentalmente.

## Mandato autorizado
B1 recuperar decisiones canónicas vigentes de F1; B2 matriz decisión-prueba-fallo; B3 clasificar defectos reales y expectativas obsoletas, producir correctivo integrado; B4 revisar presupuesto temporal; B5 validar E2E y a11y completos, preservar cobertura de Fundamentos y verificar búsqueda; B6 custodiar evidencias, persistir resultados y actualizar TRACK conforme al procedimiento canónico tras aceptación.

No desactivar pruebas ni reglas axe para obtener PASS. No modificar main ni publicar sin autorización. Mantener COR-006 y su evidencia. No exigir aprobaciones intermedias dentro del alcance autorizado. La aceptación definitiva queda reservada a Dirección. No declarar PT2.2 cerrado.

## Salvaguarda del diseño — instrucción de Dirección 2026-12-15
Preservar el diseño de las páginas que haya superado revisiones humanas, incluso cuando existan ajustes aprobados todavía no propagados a la documentación. La ausencia de registro no justifica revertirlos. Congelar el candidato de referencia y contrastar código, evidencia visual, decisiones y pruebas. Si se identifica una laguna documental, reconciliarla con el diseño revisado; distinguir aprobación humana acreditada de comportamiento no revisado. No asumir que cualquier comportamiento renderizado constituye aprobación de accesibilidad o funcionalidad. Ante contradicción material no resoluble, elevar a Dirección. Ejecutar B1–B4 conjuntamente; preferir cambios de pruebas y documentación cuando el diseño esté aprobado; no alterar producto salvo defecto real acreditado. Mantener ES/EN, responsive, identidad y cobertura de teclado y accesibilidad.


## Consolidación de Dirección — 2026-12-15

El diseño resultante de las revisiones humanas sucesivas es referencia a preservar frente a expectativas históricas superadas. Todos los ajustes aprobados deben persistirse en los documentos maestros, experiencias de página, decisiones y pruebas aplicables. Una laguna de persistencia exige reconciliación documental, no reversión del diseño. No equivale a aprobación automática de defectos funcionales o de accesibilidad.

### Matriz de reconciliación

| Evidencia vigente | Expectativa histórica | Tratamiento |
|---|---|---|
| Header plano, DEC-WEB-NAV-002 referenciado en pruebas existentes | Desplegable Aprende | Enlace directo ES/EN, foco, Escape, Tab, estados responsive y axe |
| home-content.ts, candidato COR-006 | Punto final en título posibilidades | Texto exacto vigente ES/EN |
| Home conceptos y Descubre, rutas Aprende | Destino provisional Home | Destino operativo ES/EN |
| Investiga, invitación Aprende activa | Cero enlaces activos | Un enlace exacto, activación por teclado; preservar copy y huellas gráficas |
| Regresión 49549899344, Firefox agotó 18 min | Presupuesto insuficiente observado | E2E 25 min, job 45 min; resto sin cambios |

Base congelada: 4749c8dee2b2ddec8eca6c659605b5ccfcde3309 (Fundamentos 144/144 PASS, run 49544102091).
Candidato QA: qa/web-recon-001, 1c49898e9f53220176a8808c9fa3761b66a95532.
Workflow: qa/web-recon-workflow-001, 5500e11954d2489f4d2f1deaecdbf1822f3415d0.
Comparación previa 49884b84623127d1fc45d49c07de1f0c9ee51436: cambios restringidos a nueve archivos de pruebas, sin cambios de producto; último correctivo restringido a home-bilingual.spec.ts.
No se han desactivado reglas axe ni eliminado casos deliberadamente. Revisión estática parcial, no compilación ni ejecución acreditada. La trazabilidad individual de las decisiones originales y su propagación a todos los documentos maestros sigue pendiente de contraste; esta acta consolida el criterio y las diferencias observadas, no certifica retroactivamente toda la documentación.
Puerta siguiente: regresión full, tres motores, custodia, revisión visual/funcional y aceptación expresa. No integrar main ni actualizar TRACK como aceptado antes de superar las puertas.

## Consolidación de lectura normativa aprobada por Dirección · 2026-12-15

Se acredita que DEC-WEB-NAV-002, AJ-13 y AJ-14 ya estaban persistidas antes de esta consolidación. La divergencia observada corresponde principalmente a expectativas históricas de QA. Se incorpora una nota de prevalencia al inicio de nueve documentos, preservando el texto histórico y sin introducir nuevas decisiones de diseño. Versiones internas anteriores conservadas; commits identifican la revisión documental.

| Documento | Commit de consolidación |
|---|---|
| Master Brief | 56570c3dc0ec1309046d180e0b4f56263d1bcd57 |
| Information Architecture | 4f533c60d8bd89afbee17c1683461b6634546649 |
| Content Blueprint | de22486c51908556615e3bf6688187c4a7a7f6cf |
| Home Experience | d531c33a31eb2068c4c34de676b93d60c9941fb2 |
| Explora Experience | 59f2ca1750b4f188b27ef161a26eff8cfe0d8d0b |
| Investiga Experience | 4897ffff9aeb31c0dc5e31fc247e7b17ebb98bdc |
| Starlight Experience | ad7a49a6ebcaf564c4ec517da708a415f43c74d9 |
| Acceptance Criteria | 222d58e9323ae3cc6e277f9508128587206372e7 |
| Development Decision Register | 6a3296cf8314efc8b7ba46c4401fd3b7cb4be89a |

Recuperación exacta de los nueve documentos verificada. Alcance: aclaración normativa de las divergencias identificadas, no auditoría exhaustiva de todas las decisiones históricas ni cierre de QA. Queda revisión estática integral y regresión full.

## B5 · Regresión general PASS · 2026-12-15

Run [49569394942](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/49569394942). Candidato c38b2c7e74a8e4e4323e39555ee3affbc0bcc989; workflow 5500e11954d2489f4d2f1deaecdbf1822f3415d0. Logs y jobs consultados directamente: Chromium, Firefox y WebKit, cada uno 243 E2E PASS, 15 omitidas, 41 A11y PASS, 1 omitida, cero fallos. Total 852 PASS, 48 omitidas, cero fallos. Fundamentos 48 PASS por motor, 144 total incluidos en E2E. Seis artefactos generados: E2E Chromium 16895282552, Firefox 16894968360, WebKit 16895278202; A11y Chromium 16893728171, Firefox 16895742169, WebKit 16895114249. Caducidad 2026-12-22. Custodia permanente y verificación binaria pendientes. No implica aceptación humana, integración, publicación ni cierre de WP. B6 pendiente.

## B6.1 · Custodia permanente PASS · 2026-12-15

Repositorio privado TGCV-Evidence, rama custody/web-qa-recon-001, commit [c9925df8eca64a763bcbc8d084b1499b0ce0720e](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/commit/c9925df8eca64a763bcbc8d084b1499b0ce0720e). Ruta 06_WEB/DEC-WEB-QA-RECON-001/TGCV-QA-RECON-001-evidencias.zip. SHA-256 fda7a7ffdedcdbaf1510516122d46e004d351611ba4b641270cdda345b6bf961. Commit y SHA256SUMS recuperados mediante conector; Dirección acredita mediante retorno de WSL un clon independiente, checkout exacto y sha256sum -c SHA256SUMS: OK. Custodia cerrada; aceptación visual y humana, integración y TRACK pendientes. No se modifica main.

## PT2.2-COR-007 · Autorización y candidato · 2026-12-15

Dirección aprueba AJ-18 (lupa, texto y atajo visualmente agrupados, semántica separada), AJ-19 (legibilidad del índice oscuro), AJ-20 (descriptor dos líneas a 360 px), AJ-21 (Automático completo), RF-03 (búsqueda Pagefind sobre build/preview), RF-04 (Escape y retorno del foco) y DOC-01 (deduplicación normativa). Revisión humana: cinco configuraciones favorables con observaciones; 7/9 controles funcionales PASS, incluidos los tres niveles de navegación móvil, que se preservan. RF-03/04 pendientes, no defectos acreditados. Base c38b2c7e74a8e4e4323e39555ee3affbc0bcc989; candidato [634c02a62a8885aad19fe5ad4ec12eece38a2eac](https://github.com/jcarmonabastida-pixel/TGCV/commit/634c02a62a8885aad19fe5ad4ec12eece38a2eac) rama web/pt2-2-cor-007. Cambios acotados a cabecera Starlight, CSS documental y pruebas foundations. Mantener pruebas originales; añadir búsqueda ES/EN, Escape/foco y capturas claro/oscuro en cinco tamaños. Verificación remota de contenido realizada; build, ejecución, contraste medido y aceptación visual pendientes. Sin modificación de main ni publicación.


## PT2.2-COR-008 · 2026-12-15
Dirección aprueba el correctivo integrado tras revisión real ES en cinco resoluciones. COR-007 QA-002 run 49596342356: 180/180 PASS, Firefox segundo intento. AJ-18: contenedor explícito del buscador, atajo visual fuera del nombre accesible. AJ-22: anchura de cabecera móvil y distribución de controles. Preservar AJ-20, identidad, contenidos y tres niveles de navegación. AJ-19 contraste mínimo 4.5:1 y AJ-21 Automático pendientes de comprobación; revisión EN pendiente. Candidato `web/pt2-2-cor-008` SHA `9fa4fb4c4d5906a832cbdc874095cc0114275bc1`. Mantener 180 pruebas previas y añadir 18 comprobaciones de aceptación. No integrar ni publicar antes de QA y aceptación humana. Custodia permanente pendiente.


### PT2.2-COR-008-QA-001 — PASS
Run 49608032173: 66/66 por motor, 198/198 total, sin fallos ni omisiones. Artefactos Chromium 16912752377, Firefox 16912686669, WebKit 16910614906. Contraste automatizado >=4.5:1 superado según suite; ratios individuales y custodia pendientes de recuperación. Aceptación visual humana y regresión general pendientes. No integración.


### PT2.2-COR-008-A / QA-002 — 2026-12-15
Dirección aprobó el complemento AJ-18 (alineación lupa/texto) y AJ-22 (extensión cromática móvil sin desplazar controles). Candidato `c23bdea423d8045439df37242de631ab2f09cf0b`, run 49611215788: SHA confirmado en los tres motores, 66/66 cada uno, 198/198 PASS. Pruebas reforzadas de separación y cobertura superadas. Pendientes aceptación visual real, regresión general, custodia e integración.


## PT2.2-COR-008-A · Aceptación de diseño por Dirección · 2026-12-15
Dirección acepta AJ-18–22 y congela c23bdea423d8045439df37242de631ab2f09cf0b. Dos filas de cabecera y tercera banda intradocumental en compacto; tres funciones independientes. QA-002 49611215788: 198/198 PASS. Requisitos vigentes detallados en Starlight Experience y Acceptance Criteria, prevalecen sobre antecedentes incompatibles. No reabrir diseño salvo defecto acreditado. Pendientes revisión EN, regresión full, custodia, integración y TRACK; no cierre PT2.2 ni publicación.


## PT2.2-QA-FINAL · Regresión definitiva PASS · 2026-12-15
Run [49621323934](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/49621323934), candidato c23bdea423d8045439df37242de631ab2f09cf0b confirmado en los tres motores; workflow 5500e11954d2489f4d2f1deaecdbf1822f3415d0. Logs verificados: 261 E2E PASS y 15 omitidas, 41 a11y PASS y 1 omitida por motor; total 906 PASS, 48 omitidas, cero fallos. Artefactos E2E Chromium 16919231756, Firefox 16917998717, WebKit 16917244691; a11y Chromium 16919042135, Firefox 16919340949, WebKit 16918394881. Caducidad 22-12-2026. Pendientes comprobación individual de omisiones, recuperación y custodia binaria, revisión humana EN restante, integración autorizada y TRACK. No cierre formal ni publicación.


## PT2.2-QA-FINAL · Verificación independiente · 2026-12-16
Seis ZIP originales recuperados, SHA-256 contrastados con metadatos GitHub y CRC íntegros. Informes Playwright inspeccionados: 906 expected, 48 skipped, 198 Fundamentos expected. Omisiones: 24 secuencia dinámica una vez por motor, 21 control exclusivo tableta/móvil, 3 menú compacto a11y. Expediente PT2.2-QA-FINAL-49621323934.zip, 42373612 bytes, SHA-256 7fe291004765c8295266997f1922cb7b2a96fe53c5a4152603aa54423858ff79, seis ZIP originales y MANIFEST.json, CRC PASS. Preparado para depósito privado TGCV-Evidence en rama aislada custody/pt2-2-qa-final. Depósito y recuperación independiente remota pendientes; no cierre ni integración.


## PT2.2-QA-FINAL · Depósito remoto · 2026-12-16
Depósito confirmado en TGCV-Evidence, commit f1df7d5a2da3284fbfa8fded856021f2b7907243, ruta 06_WEB/PT2/PT2.2-QA-FINAL/. Commit y presencia de ZIP y SHA256SUMS verificados por API; manifiesto recuperado coincide con huella registrada. Pendiente recuperación binaria independiente y cálculo SHA-256 remoto. No cierre formal.


## PT2.2-QA-FINAL · Cierre de custodia · 2026-12-16
Dirección confirma recuperación independiente desde TGCV-Evidence, commit f1df7d5a2da3284fbfa8fded856021f2b7907243, y resultado literal `PT2.2-QA-FINAL-49621323934.zip: OK` mediante sha256sum -c SHA256SUMS. Custodia PASS y cerrada. Pendientes revisión humana EN restante, autorización de integración y sincronización TRACK. No modificación de main ni cierre formal PT2.2.


## PT2.2-ACC-FINAL · Aceptación definitiva · 2026-12-16
Dirección confirma expresamente las seis comprobaciones humanas EN favorables: identidad y descriptor, composición del buscador, selector de tema, tres niveles de navegación, responsive y equivalencia ES/EN. Aceptación definitiva del diseño Starlight, candidato c23bdea423d8045439df37242de631ab2f09cf0b, incluidos AJ-18 a AJ-22. QA específica 198 PASS; regresión 906 PASS, 48 omisiones justificadas, cero fallos; custodia cerrada en TGCV-Evidence f1df7d5a2da3284fbfa8fded856021f2b7907243. No reabrir diseño salvo defecto acreditado. Pendientes integración técnica autorizada, cierre formal del paquete y sincronización TRACK; no autorización implícita de main.


## PT2.2-INTEGRATION-CLOSE-001 · Cierre de paquete · 2026-12-16
Dirección autoriza integración aislada, cierre y TRACK sin modificar main. Candidato aceptado c23bdea423d8045439df37242de631ab2f09cf0b, integrado con workflow idéntico al validado 5500e11954d2489f4d2f1deaecdbf1822f3415d0 en integration/pt2-2-close-001, commit 42293a00bb89e0652242d5ea16298ebd542c1c37. Comparación confirma exclusivamente incorporación del YAML, producto intacto. F4 integration/home-pt4-3-001 es antecesora; F3 web/pt3-5-lot-01-starlight divergente, preservada sin fusión, reconciliación futura en su propio alcance. PT2.2 y DEC-WEB-QA-RECON-001 aceptados y cerrados en alcance de paquete e integración aislada; no publicación ni integración global F3/F4. TRACK pendiente de operación atómica canónica de cuatro productos y verificación visor; conector no permite escritura binaria atómica. No modificar main.
