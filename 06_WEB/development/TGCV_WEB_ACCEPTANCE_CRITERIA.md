# TGCV — Criterios de aceptación de la web

## 1. Principio de aceptación

La adopción permanente de Work como oficina técnica queda condicionada a acreditar comunicación automática bidireccional con Codex Cloud y beneficio operativo neto. El relevo humano de D01–D06 es una contingencia inicial, no el modelo objetivo. Si la comunicación es exclusivamente manual, Dirección coordinará Codex directamente y utilizará Work puntualmente para planificación y análisis; si es parcial, decidirá según beneficio neto. El desarrollo autorizado no queda subordinado al piloto.

El Initial Prompt será el primer encargo real, de solo lectura y con autorización expresa, antes de PT1.1, PT3.1 y PT4.1. Intentar desde Work despacho, seguimiento y recepción automática del diagnóstico, con identidad de sesión y evidencia verificable; no simular capacidades ni usar TinyFish o API de pago. Si falla, comunicar el límite y completar el reconocimiento por dirección directa. Dirección acepta el diagnóstico y autoriza su persistencia; cada sesión sucesora verifica su propio preflight. Durante ejecución autorizada acreditar concurrencia efectiva, retorno y correcciones bidireccionales sin relevo manual. Medir horas humanas de coordinación, intervenciones, transferencias, esperas, duplicación, esfuerzo activo y retrabajo evitado; distinguir QA útil de administración. El 10–15 % de sobrecarga administrativa sobre esfuerzo activo total es referencia propuesta, no umbral validado ni aprobado. Dirección decide continuidad según evidencia.

La aceptación comprueba que un resultado satisface su función, conserva la fidelidad científica y editorial y puede mantenerse. **Compilar no basta**: cada paquete necesita las pruebas y revisiones adecuadas a su alcance.

La validación técnica se realiza en Codex Cloud. Las pruebas de navegador se ejecutan en GitHub Actions cuando corresponda y estén autorizadas. Un revisor humano examina evidencias y exclusiones y devuelve los fallos a Codex para su corrección.

![Niveles de aceptación](figures/niveles-aceptacion.svg)

| Nivel | Qué se acepta |
|---|---|
| Paquete | Entregables, pruebas, documentación y límites de la ficha |
| Subproyecto | Integración y cumplimiento del propósito global del área |
| Candidata F5 | Recorridos completos y coherencia de la plataforma |
| Publicación | Disponibilidad pública, permisos, destinos y condiciones legales, por decisión separada |

## 2. Calidad transversal

| Dimensión | Evidencia esperada |
|---|---|
| Técnica | Tipos, lint, formato, unitarias y build sin fallos pendientes |
| Funcional | Interacciones, estados, errores y recuperación verificados |
| E2E | Flujos reales en navegadores aplicables, sin omitir fallos |
| Responsive | Escritorio, tableta y móvil, sin pérdida de contenido o control |
| Accesibilidad | axe-core más revisión humana de teclado, foco y lectura; objetivo WCAG 2.2 AA |
| Bilingüismo | ES/EN completos, equivalentes y con navegación correspondiente |
| Editorial | Texto natural y fidelidad a las versiones aprobadas |
| Científica | Conceptos, resultados y límites conformes a fuentes canónicas |
| Seguridad y privacidad | Dependencias, exposición de datos, permisos y rutas evaluados |
| Rendimiento y SEO | Evaluación proporcional al paquete, integral en F5 |
| Trazabilidad | SHA, fuentes, runs, artefactos, exclusiones y aceptación recuperables |

Ninguna prueba no ejecutada cuenta como PASS. La automatización de accesibilidad no certifica por sí sola WCAG. Las capturas, pruebas visuales y revisiones manuales completan las comprobaciones cuando corresponde.

## 3. Aceptación por subproyecto

La aceptación de paquetes concurrentes es independiente y se limita a su alcance. Las interfaces compartidas se verifican al integrar; la aceptación de la estructura de Home no acredita el Playground. Los exploradores requieren la integración aceptada de Parte I en Starlight. La guía del demostrador se cierra tras su aceptación funcional. F5 exige convergencia de todos los entregables requeridos y regresión integrada.

**SP1.** La navegación, Home y páginas principales conservan la identidad y el comportamiento aprobados. Las parejas ES/EN funcionan con componentes compartidos, cambio de idioma, rutas equivalentes, diseño responsive y accesibilidad. La Home ES no se modifica sin decisión de diseño. PT1.1 se acepta antes de comenzar la siguiente página.

**SP2.** Starlight presenta el libro, fundamentos y guías con navegación, búsqueda, glosario, fórmulas y referencias utilizables. Los capítulos y figuras se integran desde una revisión editorial aprobada; se valida la equivalencia ES/EN y que ninguna transformación técnica modifica el contenido. La integración editorial es reproducible y mantiene una sola fuente canónica.

**SP3.** Cada ficha se vincula a una afirmación delimitada de la matriz vigente, identifica métodos, resultados, limitaciones, procedencia y estado de acceso. Se distingue evidencia sintética, empírica y demostración funcional. Los enlaces públicos y artefactos se verifican antes de ofrecerlos.

**SP4.** El Playground debe explicar una intervención y sus posibilidades sin inventar resultados. El Demostrador Integrado combina Full Chain y VALUE en una experiencia coherente y verificable; requiere equivalencia funcional y trazabilidad. Los exploradores didácticos deben satisfacer los invariantes, pruebas y objetivos del [contrato de Learning](technical/TGCV_WEB_LEARNING_EXPLORERS_CONTRACT.md), además de accesibilidad y ES/EN.

## 4. Aceptación del entorno y de PT0

La validación técnica del candidato `8f7ced8950c7d56b567f3ddc253e2acece273ddc` terminó con 330 E2E y 51 pruebas de accesibilidad aprobadas, cero fallos y 42 exclusiones justificadas en el [run 48833531571](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48833531571/attempts/1). La [custodia permanente de ambos originales](work-packages/PT0/PT0-TRANS-05-CUSTODY-RECEIPT.md) ha sido verificada en TGCV-Evidence y el procedimiento de revisión humana se ha utilizado sobre los informes y nueve capturas.

La evaluación de axe contiene una observación `incomplete / serious` en el selector de idioma, pese a no registrar violaciones confirmadas. Dirección ha aprobado tratarla como requisito pendiente, acotado y obligatorio de PT1.1; deberá corregirse y verificarse antes de aceptar ese paquete. No se certifica conformidad WCAG 2.2 AA por el mero PASS de axe.

El [expediente de aceptación](work-packages/PT0/PT0-TRANS-05-ACCEPTANCE-DOSSIER.md) reúne el contraste de la documentación, Initial Prompt, ambos AGENTS.md, workflow, cobertura, evidencias y límites. El corrector autónomo continúa congelado, sin bloquear la arquitectura humana. Además, PT0 exige completar el paquete de planificación y evaluación de Work (PT0-TRANS-06) y la línea base LB0 con custodia y restauración verificadas (PT0-TRANS-07), conforme al Plan Maestro. **PT0 ha sido aceptado formalmente por Dirección**, y su cierre no autoriza automáticamente iniciar F1, F3 o F4 ni despachar nuevos workflows.

## 5. Aceptación de la candidata y publicación

F5 reúne las comprobaciones técnicas y funcionales con el examen de editorial, investigación, enlaces, disponibilidad, privacidad, licencias, rendimiento, SEO y coherencia visual. La aceptación de la candidata no despliega la web.

La publicación selectiva requiere un manifiesto de evidencias y recursos con ID estable, idioma, revisión de origen, integridad cuando proceda, licencia, permisos, destino y enlaces comprobados. Los destinos organizativos y las transferencias se aprueban por separado.

## 6. Evidencias y excepciones

Cada informe debe especificar qué se ejecutó y con qué referencia; distinguir resultados, exclusiones justificadas y pruebas bloqueadas. Un error no se suprime para conseguir un PASS aparente. El [registro de evidencias](TGCV_WEB_EVIDENCE_ARTIFACT_REGISTER.md) indica dónde conservar originales e informes.

Las protecciones del navegador y del ejecutor no se relajan para salvar una prueba. La revalidación se solicita según su autorización específica; el procedimiento técnico se desarrolla en el [contrato de navegadores](technical/TGCV_WEB_BROWSER_VALIDATION_CONTRACT.md).


### Decisión PT0-TRANS-06 · 2026-12-11

D01–D06 aprobadas por Dirección. [Decisión de Dirección PT0-TRANS-06](work-packages/PT0/PT0-TRANS-06-DIRECTION-DECISION.md). PT0-TRANS-06 está cerrado con reservas operativas conforme a su acta; aplicar [Work Workflow](TGCV_WEB_WORK_WORKFLOW.md) y [contrato operativo Work–Codex](technical/TGCV_WEB_WORK_CODEX_CONTRACT.md). Las capacidades automáticas no acreditadas se evalúan durante el piloto, sin reducir puertas de autorización; PT0 y F0 están cerrados.


### Reconciliación posterior · 2026-12-11

PT0-TRANS-06 cerrado con reservas operativas conforme al [acta de Dirección](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/00_GOVERNANCE/decisions/PT0-TRANS-06_ACTA_DE_CIERRE.md); PT0-TRANS-07 cerrado conforme a su acta en `06_WEB/development/work-packages/PT0/PT0-TRANS-07-ACTA-DE-CIERRE.md`. Las condiciones históricas de cierre de ambos paquetes han sido satisfechas a efectos de recepción. Reservas de planificación: actualizar D01–D06 en versión operativa derivada, descontar esfuerzo completado y calibrar capacidades, festivos y esperas antes de fijar fechas. La observación ARIA se traslada obligatoriamente a PT1.1 por decisión ya aprobada. PT0 y F0 están cerrados por aceptación global expresa; no se autoriza implementación ni nuevos despachos.


### Aceptación global · 2026-12-11

PT0 y F0: CERRADOS por Dirección con reservas controladas. [Acta de cierre global](work-packages/PT0/PT0-FINAL-CLOSURE.md). No se autoriza todavía la implementación ni nuevos despachos.
