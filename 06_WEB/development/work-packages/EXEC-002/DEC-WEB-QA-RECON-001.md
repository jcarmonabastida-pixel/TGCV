# DEC-WEB-QA-RECON-001

Fecha: 2026-12-15. Estado: autorizado por Dirección; ejecución pendiente de cierre.

## Base y evidencia
Candidato PT2.2 COR-006: 4749c8dee2b2ddec8eca6c659605b5ccfcde3309. QA específica: run 49544102091, 144/144 PASS. Regresión general: run 49549899344; Chromium y WebKit 191 PASS, 52 FAIL, 15 omitidas cada uno; Firefox E2E agotó 18 minutos. A11y por motor 35 PASS, 6 FAIL, 1 omitida. Los fallos de interacción no equivalen a infracciones axe. Comparación con base cf7b69b042217b769de3c5749df952591246ac80: únicamente StarlightHeader.astro y foundations.spec.ts modificados. Preexistencia de fallos aún no acreditada experimentalmente.

## Mandato autorizado
B1 recuperar decisiones canónicas vigentes de F1; B2 matriz decisión-prueba-fallo; B3 clasificar defectos reales y expectativas obsoletas, producir correctivo integrado; B4 revisar presupuesto temporal; B5 validar E2E y a11y completos, preservar cobertura de Fundamentos y verificar búsqueda; B6 custodiar evidencias, persistir resultados y actualizar TRACK conforme al procedimiento canónico tras aceptación.

No desactivar pruebas ni reglas axe para obtener PASS. No modificar main ni publicar sin autorización. Mantener COR-006 y su evidencia. No exigir aprobaciones intermedias dentro del alcance autorizado. La aceptación definitiva queda reservada a Dirección. No declarar PT2.2 cerrado.

## Salvaguarda del diseño — instrucción de Dirección 2026-12-15
Preservar el diseño de las páginas que haya superado revisiones humanas, incluso cuando existan ajustes aprobados todavía no propagados a la documentación. La ausencia de registro no justifica revertirlos. Congelar el candidato de referencia y contrastar código, evidencia visual, decisiones y pruebas. Si se identifica una laguna documental, reconciliarla con el diseño revisado; distinguir aprobación humana acreditada de comportamiento no revisado. No asumir que cualquier comportamiento renderizado constituye aprobación de accesibilidad o funcionalidad. Ante contradicción material no resoluble, elevar a Dirección. Ejecutar B1–B4 conjuntamente; preferir cambios de pruebas y documentación cuando el diseño esté aprobado; no alterar producto salvo defecto real acreditado. Mantener ES/EN, responsive, identidad y cobertura de teclado y accesibilidad.
