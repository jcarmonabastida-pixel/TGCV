# TRACK-RECON-F1-F2-001 · Reconciliación de aceptación · 2026-12-16

Mandato de Dirección: resolver conjuntamente desfase F1/F2 sin reabrir diseños, modificar producto/main ni consumir Codex. Corte TRACK ef1db67af23e2b6dd572f01292b0680c8799ad3d (18/46 cerrados). Candidato validado c23bdea423d8045439df37242de631ab2f09cf0b, run 49621323934: 906 PASS, 48 omisiones justificadas, cero fallos. Integración aislada 42293a00bb89e0652242d5ea16298ebd542c1c37. Custodia f1df7d5a2da3284fbfa8fded856021f2b7907243 en TGCV-Evidence.

| WP | Contraste | Dictamen |
|---|---|---|
| PT1.1 | DEC-WEB-ACC-001, PT1.1-002, revisión visual posterior; suites home, home-bilingual, keyboard, navigation, responsive, footer, a11y | Mantener cerrado; regresión ordinaria multimotor superada en candidato vigente; no declarar lectores de pantalla/dispositivos físicos no acreditados. |
| PT1.2 | DEC-WEB-DESIGN-003; suites explore E2E/a11y, navegación y footer | QA multimotor satisfecha en alcance ejecutado; aceptación visual existente; confirmar aceptación integral y delimitar destinos de paquetes futuros. |
| PT1.3 | DEC-WEB-PT1.3-COR-002; expediente PT1.3-QA-FINAL-001; suites investigate, investigate-copy, keyboard, footer, a11y | Reutilizar QA vigente en vez del despacho histórico NOT RUN; no atribuir resultados al SHA antiguo; confirmar aceptación integral y revisión humana; reservas A8/A9/A10/A13 no eliminadas automáticamente. |
| PT1.4 | DEC-WEB-PT1.4-DESIGN-001, DEC-WEB-NAV-002; navigation.spec.ts prueba enlace Aprende directo ES/EN y menú compacto | No existe suite específica Aprende en candidato; cobertura transversal no acredita literalidad, figuras y composición integral. Revisiones humanas previas a recuperar/confirmar; no afirmar cobertura inexistente. |
| PT2.1 | Starlight Experience, PT2.2-ACC-FINAL; foundations.spec.ts, búsqueda real, foco, cinco tamaños, temas, tres motores; aceptación humana ES/EN | Identidad y navegación aceptadas en alcance Fundamentos; matriz original de tres tipos documentales no acreditada por esta suite. Proponer diferir validación de Investigación/Libro a sus paquetes mediante decisión explícita, sin simular PASS. |
| PT2.2 | Acta a1f9c40b y TRACK ef1db67a | Cerrado, sin nueva transición. |

Fuentes: TGCV_WEB_DEVELOPMENT_DECISION_REGISTER.md, TGCV_WEB_ACCEPTANCE_CRITERIA.md, TGCV_WEB_STARLIGHT_EXPERIENCE_v0.1.md, work-packages/PT1.3-QA-FINAL-001/README.md y suites exactas del candidato. Pendiente resolución agrupada de Dirección sobre alcance de cierre y reservas; no modificar TRACK hasta contar con hechos acreditados. No confundir aceptación de diseño, cierre de WP, integración global y publicación.


## TRACK-RECON-F1-F2-001 · Resolución de Dirección · 2026-12-16
Dirección aprueba expresamente las cinco resoluciones: PT1.1 ratificado cerrado y reservas QA superadas actualizadas; PT1.2 Explora, PT1.3 Investiga, PT1.4 Aprende (revisión humana integral favorable confirmada) y PT2.1 Starlight aceptados y cerrados. PT2.2 permanece cerrado. Evidencia transversal: run 49621323934, 906 PASS, 48 omisiones justificadas, candidato c23bdea423d8045439df37242de631ab2f09cf0b, integración aislada 42293a00bb89e0652242d5ea16298ebd542c1c37. No atribuir suite específica inexistente a Aprende ni cobertura de tres corpus a Fundamentos. Validación específica de Investigación y Libro trasladada a PT2.3 y PT2.4; preservar limitaciones de accesibilidad no acreditadas, dependencias futuras y puertas de publicación. Autorizada sincronización agrupada TRACK; pendiente commit atómico y verificación visor. No modificar producto ni main.


## Verificación remota TRACK · 2026-12-16
PASS: corte c56a4c0be4658c377b28b18367d4c4565e5ad144 coincide con HEAD documental en consulta. Commit modifica exactamente los cuatro productos canónicos. Recuperados WP-STATUS, WP-HISTORY y TRACK-VIEW: cinco eventos correctos, 143 registros, 22/46 cerrados (47,8 %). PT1.1 conserva reservas de lectores de pantalla/dispositivos físicos. Excel presente en commit y digest declarado en visor; no verificación binaria independiente en esta consulta. Representación efectiva en navegador pendiente de confirmación. Sin cambios en main ni producto.


## Recuperación independiente · 2026-12-16
Dirección confirma recuperación del corte c56a4c0be4658c377b28b18367d4c4565e5ad144 mediante git archive y track.py check: OK · 46 WP · 143 registros. SHA-256 Excel b200baeee43e95e756ec57bbeafd03098b8e712e4db4ad9f950597f902ff3f79 coincide con TRACK-VIEW. Integridad independiente PASS. Reconciliación de datos cerrada; representación efectiva del visor aún no confirmada expresamente.
