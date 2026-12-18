# TGCV — Criterios de aceptación de la web

## INC-WEB-INTEGRATION-001 · Aceptación y cierre (2026-12-18)

Regresión acumulativa aceptada sobre [38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5](https://github.com/jcarmonabastida-pixel/TGCV/commit/38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5) · [acta](work-packages/EXEC-002/INC-WEB-INTEGRATION-001/README.md). No sustituir por conteos indirectos ni reducir la cobertura. Para Libro: 12 rutas ES y 12 EN con navegación real, respuesta HTTP y anclas válidas, 43 conceptos y 35 referencias por idioma consultables y filtrables, sin enlaces al registro interno; preservar términos y citas. Las tablas con desplazamiento horizontal entran en el orden de tabulación; el selector Starlight móvil reserva 26 × 26 px, con prueba estricta de al menos 24 px. Validar contenidos, navegación, MOI, Playground, Experimenta y Starlight en la misma revisión; utilizar `mode=book` (preview aislada) y distinguir PASS automatizado de aceptación humana. Mantener reservas de accesibilidad y de publicación no cubiertas.

## Consolidación vigente · PT2.2-COR-008-A · aceptación de diseño por Dirección · 2026-12-15

Referencia congelada: [c23bdea423d8045439df37242de631ab2f09cf0b](https://github.com/jcarmonabastida-pixel/TGCV/commit/c23bdea423d8045439df37242de631ab2f09cf0b), rama web/pt2-2-cor-008. Dirección da por bueno el diseño y AJ-18–22 tras revisiones sucesivas y comprobación real final ES escritorio y móvil 390×844. No reabrir diseño salvo defecto acreditado. Esta consolidación prevalece sobre estados de diseño pendientes y expectativas incompatibles anteriores, sin eliminar historial ni levantar puertas editoriales, técnicas o de publicación.

- AJ-16/17: identidad única, monograma bicolor en claro y negativo en oscuro; navegación global plana DEC-WEB-NAV-002, idioma equivalente, sin duplicación de identidad ni selector.
- Arquitectura: escritorio con dos filas de cabecera y tres columnas (árbol documental, lectura, índice contextual). Tableta/móvil con dos filas de cabecera y tercera banda visual intradocumental «En esta página»/«On this page» cuando el índice lateral se colapsa. Fila 1 identidad, idioma y navegación global (hamburguesa compacta); fila 2 Biblioteca/Library, apariencia, búsqueda y control del árbol documental cuando corresponda. Tres funciones independientes: navegación global, árbol documental, índice del documento. No confundir tercera banda con tercera fila de cabecera.
- AJ-18: lupa y texto juntos a la izquierda, atajo Ctrl+K a la derecha dentro del marco visual en tamaños amplios; atajo fuera del nombre accesible del botón, no interactivo, oculto en compacto cuando corresponde; conservar búsqueda nativa Pagefind, apertura por teclado, resultados del idioma activo, Escape y retorno del foco (RF-03/04). Separación lupa/texto <=16 CSS px en tamaños amplios según prueba vigente.
- AJ-19: índice oscuro legible, contraste de texto >=4.5:1; conservar estados activo/inactivo y foco. QA específico favorable; valores individuales pendientes de recuperación.
- AJ-20: descriptor en dos líneas a 360 y 390 px, sin recortes ni colisiones; monograma 32 px hasta 1024 px; hasta 352 px descriptor visualmente oculto con acceso semántico. Preservar identidad y tipografía.
- AJ-21: Claro/Oscuro/Automático y equivalentes EN, etiqueta completa, preferencia persistente única, automático sigue sistema, sin duplicación ni interferencia con controles.
- AJ-22: superficie cromática de fila corporativa móvil cubre margen útil derecho, sin desplazar controles ni invadir segunda fila; conservar composición aceptada, sin desbordamiento ni solapamiento.
- No regresión: preservar contenidos, figuras originales y variantes temáticas, jerarquía, títulos sin ordinales en Fundamentos, TG/CV semántico (COR-003), rutas y enlaces autorizados, footer, teclado/foco y navegación independiente RF-08. Mantener pruebas anteriores y añadir controles ante defectos acreditados; no relajar axe ni sustituir inspección humana por geometría.
- Matriz obligatoria: ES/EN, claro/oscuro y automático según control, 1440×900, 1152×900, 900×1152, 390×844, 360×800; Chromium/Firefox/WebKit. Mantener validación de tres tipos documentales prevista en PT2.1. Comprobar geometría real de elementos, cobertura de superficie respecto al viewport útil, ausencia de invasión de filas y reflujo. Build/preview para búsqueda real.

Evidencia: COR-006 144/144; reconciliación general previa 852 PASS/48 omisiones justificadas (run 49569394942, candidato anterior); COR-007 180/180 (49596342356); COR-008 198/198 (49608032173); COR-008-A 198/198, 66 por motor, cero fallos/omisiones, SHA exacto confirmado (run [49611215788](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/49611215788)). Aceptación de diseño no equivale a certificación WCAG, aceptación editorial del corpus ni cierre PT2.2. Pendientes comprobación humana EN final, recuperación de ratios y evidencias, regresión full del SHA congelado, custodia, integración autorizada y TRACK. No modificar main ni publicar por esta decisión.


## Lectura normativa consolidada · DEC-WEB-QA-RECON-001 · 2026-12-15

Dirección aprueba preservar el diseño revisado y distinguir requisitos vigentes de antecedentes. Las enmiendas aprobadas prevalecen únicamente en las materias que modifican; el resto de requisitos permanece aplicable. DEC-WEB-NAV-002 sustituye las disposiciones históricas sobre el desplegable global Aprende/Learn por un enlace directo ES/EN; no afecta a los controles documentales propios de Starlight. AJ-13 sustituye los destinos provisionales de Aprende en Home, Explora e Investiga por /aprende/ y /en/learn/. AJ-14 fija el título Home «De las posibilidades al valor» / «From possibilities to value» sin punto final. AJ-12 conserva foco visible y subrayado al hover/foco. Las referencias anteriores incompatibles se conservan exclusivamente como historial, no como requisitos de implementación o QA. No se modifican las restantes decisiones, composición, identidad, copy, cobertura ni puertas de aceptación. Véase [expediente de reconciliación](work-packages/EXEC-002/DEC-WEB-QA-RECON-001.md).

## DEC-WEB-PT1.3-COR-002 · Aceptación del correctivo y preparación de QA

La aceptación de PT1.3-COR-001 no implica aceptación integral de Investiga. Exigir resultados separados por motor y tamaño, literalidad bilingüe, salto y foco, navegación, reflujo, diagramas, Footer y regresión de las seis rutas. Requiere revisión humana documentada y decisión expresa de Dirección. No resolver automáticamente A8, A9, A10 o A13. [Expediente único](work-packages/PT1.3-QA-FINAL-001/README.md).

## DEC-WEB-PT1.3-DESIGN-001 · Investiga

Exigir originales recuperables con huellas verificadas, cotejo ES/EN con Copy y Experience v1.0, dictamen de Dirección sobre destinos y contraste F3 sin edición sustantiva. Comparar contra 8d5bacc7 a 1440, 768 y 390 px y a ambos lados de los cortes efectivos. Preservar Home, Explora, Header, Footer, activos y diagramas. Comprobar foco, teclado, salto, reflujo, contraste y comprensión humana. La aceptación independiente sigue al mandato de implementación según el [procedimiento transversal](../TGCV_WEB_MASTER_BRIEF_v0.1.md#procedimiento-para-las-páginas-restantes). [Matriz de reconciliación](../design/investiga-v2/README.md).

## Referencia vigente · 2026-12-14

La [aceptación definitiva de los cinco ajustes](TGCV_WEB_DEVELOPMENT_DECISION_REGISTER.md#aj-01-a-aj-05) se limita a su alcance visual y técnico en 159b177f. Las comprobaciones que siguen quedan como criterios de regresión. A8, A9, A10 y A13 siguen abiertas. Se mantienen los estados integrales de los WP.

## DEC-WEB-DESIGN-REF-001 · 2026-12-14

Verificar AJ-01 a AJ-05 en las 36 vistas bilingües frente a accae751. Para COR-001 contrastar ambas secciones ES/EN a 1920, 1536, 1440, 1366, 1280, 1200, 1152, 1146, 1024, 768, 641, 640, 390, 360 y 320px, incluidos ambos lados de cada transición. Medir filas, ancho útil e individual, líneas y desbordamiento frente a ff73b0b1. Conservar, igualdad de fichas, alineación selectiva, margen y enlaces del cierre, literal ES/EN, integridad de recursos, reflujo al 200 %, teclado, axe y Playground en el SHA final. A8, A9, A10 y A13 permanecen abiertos.

## DEC-WEB-TYPOGRAPHY-001

Comparar las 36 vistas de RESPONSIVE-001 antes y después. Registrar ancho efectivo de introducciones, grupos y Playground, cortes 641/640, alineación, fuentes, estilos de ruptura, texto, recursos, enlaces y desbordamiento de página y componentes. Revisar ampliación al 200 %, reflujo, teclado y Playground. A8, A9, A10 y A13 siguen abiertos. [P1–P5](TGCV_WEB_TECHNICAL_BASELINE.md#dec-web-typography-001).

## DEC-WEB-RESPONSIVE-001 · 2026-12-14

Comparar Home y Explora ES/EN antes y después en 1440×900, 1280×800, 1024×768, 768×1024, 641×900, 640×900, 390×844, 360×800 y 320×568. Verificar filas de la línea base, centrado selectivo, recursos, textos, destinos, foco, teclado, reflujo, Brand y regresión del Playground. En escritorio aislar el cambio 3+2 y la identidad del pie. A8, A9, A10 y A13 siguen abiertos.

## DEC-WEB-HOME-REF-002 · 2026-12-14

Verificar VIS-01 a VIS-05 en ES/EN, escritorio, tableta y móvil. Medir ancho frente a ámbitos, orden, separaciones 12/32/12/24 y ritmo de 02–03. Confirmar leyenda accesible sin representación visual, reinicio secundario con texto, icono, foco y teclado, sin desbordamientos. Comparar con 5114ab4e, preservar copia, estados, catálogo y controles de integridad. Mantener abiertos PT4.3, A8, A9, A10 y A13.

## DEC-WEB-HOME-REF-001 · 2026-12-14

Contrastar los siete bloques con Home Copy 2.18 y Experience 3.64 en ambos idiomas y anchos. Verificar neutralidad, cero y desconocido, reversión, teclado, foco, tres modalidades, interpretación libre, esquema informativo y ausencia de códigos. Exigir nueve perfiles, seis contrastes y 45 magnitudes con intervalos, controles de integridad, abstención y recuperación. Conservar A8, A9, A10 y A13 y aceptación humana de PT4.3 abiertos.

Ajustar las pruebas al riesgo y reutilizar evidencias equivalentes. En PT1.1, L1 quedó aceptado en 3d01e076. En el siguiente hito ordinario ejecutar la regresión histórica y complementaria sobre el candidato vigente, separar exclusiones y contrastar con QA-002. Revisar L1 en ambas Home, escritorio y móvil, Starlight EN claro y oscuro, geometría, descriptor, teclado, nombre accesible e iconos. Mantener como pendientes los controles omitidos e incluir la regresión integral en el próximo hito ordinario. La validación focalizada no concede aceptación.

## 1. Principio de aceptación

La aceptación comprueba que un resultado satisface su función, conserva la fidelidad científica y editorial y puede mantenerse. **Compilar no basta**: cada paquete necesita las pruebas y revisiones adecuadas a su alcance.

La validación técnica se realiza en Codex Cloud. Las pruebas de navegador se ejecutan en GitHub Actions cuando corresponda y estén autorizadas. Un revisor humano examina evidencias y exclusiones y devuelve los fallos a Codex para su corrección.

![Niveles de aceptación](figures/niveles-aceptacion.svg)

| Nivel | Qué se acepta |
|---|---|
| Paquete | Entregables, pruebas, documentación y límites de la ficha |
| Subproyecto | Integración y cumplimiento del propósito global del área |
| Candidata F5 | Recorridos completos y coherencia de la plataforma |
| Publicación | Disponibilidad pública, permisos, destinos y condiciones legales, por decisión separada |

El reconocimiento inicial se acepta por su diagnóstico contrastable, cobertura de fuentes, riesgos y preparación de los tres paquetes, no por capacidades de comunicación entre herramientas. La aceptación de planificación no sustituye la de entregables ni los permisos específicos.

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

**SP3.** Cada ficha se vincula a una afirmación delimitada de la matriz vigente, identifica métodos, resultados, limitaciones, procedencia y estado de acceso. Se distingue evidencia sintética, empírica y demostración funcional. Los enlaces públicos y artefactos se verifican antes de ofrecerlos. Según [DEC-WEB-PT3.3-001](work-packages/EXEC-002/DEC-WEB-PT3.3-001.md), la paridad de diseño y ejemplos de [ST/EV v0.1](work-packages/PT3/pt3.3-contrato-st-ev.md) requiere nueva comprobación por ficha. En integración se probarán revisión e idioma exactos, destinos únicos y ausencia de enlaces ante ambigüedad, falta de permiso o destino no confirmado.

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

D01–D06 aprobadas por Dirección. [Decisión de Dirección PT0-TRANS-06](work-packages/PT0/PT0-TRANS-06-DIRECTION-DECISION.md). PT0-TRANS-06 está cerrado con reservas operativas conforme a su acta; aplicar [Work Workflow](TGCV_WEB_WORK_WORKFLOW.md) y [contrato operativo Work–Codex](technical/TGCV_WEB_WORK_CODEX_CONTRACT.md). La decisión DEC-WEB-GOV-002 elimina la evaluación experimental adicional; PT0 y F0 están cerrados.

### Reconciliación posterior · 2026-12-11

PT0-TRANS-06 cerrado con reservas operativas conforme al [acta de Dirección](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/00_GOVERNANCE/decisions/PT0-TRANS-06_ACTA_DE_CIERRE.md); PT0-TRANS-07 cerrado conforme a su acta en `06_WEB/development/work-packages/PT0/PT0-TRANS-07-ACTA-DE-CIERRE.md`. Las condiciones históricas de cierre de ambos paquetes han sido satisfechas a efectos de recepción. Reservas de planificación: actualizar D01–D06 en versión operativa derivada, descontar esfuerzo completado y calibrar capacidades, festivos y esperas antes de fijar fechas. La observación ARIA se traslada obligatoriamente a PT1.1 por decisión ya aprobada. PT0 y F0 están cerrados por aceptación global expresa; no se autoriza implementación ni nuevos despachos.

### Aceptación global · 2026-12-11

PT0 y F0: CERRADOS por Dirección con reservas controladas. [Acta de cierre global](work-packages/PT0/PT0-FINAL-CLOSURE.md). No se autoriza todavía la implementación ni nuevos despachos.

### DEC-WEB-ACC-001 · 2026-12-12

QA-002: 477 casos ejecutados PASS, 54 exclusiones previstas, 51 auditorías axe sin infracciones ni incomplete; observación ARIA heredada de PT0 resuelta en el alcance probado. Revisión editorial y visual favorable (nueve configuraciones ES/EN); Dirección confirma ocho controles humanos PASS. No acredita conformidad integral WCAG 2.2 AA ni evaluación con lectores de pantalla. Candidato `f8373034baff83ec0c7c5e08d9e7a20a36ab940b`. [Acta de aceptación](work-packages/EXEC-002/DEC-WEB-ACC-001.md). Sin modificación de main, publicación ni nuevos despachos de Actions.

### Verificación del registro administrativo

Para completar el registro conforme a [DEC-WEB-TRACK-007](work-packages/TRACK-002/DEC-WEB-TRACK-007.md) deben coincidir la decisión, el progreso, el corte remoto y el visor en los campos publicados. Si no procede un cambio de datos, documentar el motivo. Si la verificación falla, registrar la incidencia y la recuperación pendiente. La decisión formal de Dirección mantiene su validez.


### DEC-WEB-PT4.2-001 · 2026-12-13

PT4.3 deberá satisfacer A1–A13 del expediente aceptado, usar IBM Plex Sans y conservar claridad pedagógica; no se acredita cumplimiento de producción por aceptación de diseño. [Acta](work-packages/EXEC-002/DEC-WEB-PT4.2-001.md).

## DEC-WEB-PT1.4-DESIGN-001 · Aceptación de referencia visual · 2026-12-15

Dirección acepta el boceto TGCV-Aprende-boceto-v0.6.html como referencia de contenido y composición, subordinada a Master Brief, Information Architecture, Content Blueprint, criterios de aceptación y sistema de diseño vigente. No se autoriza copiar Header/Footer ilustrativos: reutilizar componentes transversales reales; única modificación de Header autorizada: DEC-WEB-NAV-002. Reutilizar Icon.astro (layers, gear, brain, target) conforme a DEC-WEB-ICON-001. Mantener tokens, IBM Plex Sans, identidad L1, anchuras, márgenes, separadores de paleta, CTA, foco, semántica y comportamiento responsive de las páginas anteriores. Hero integrado con degradados y ancho completo móvil, sin CTA redundante. Cubiertas vectoriales equivalentes ES/EN: VALOR TRANSFORMACIONAL — Comprender, diseñar y materializar el valor en sistemas cambiantes; TRANSFORMATIONAL VALUE — Understanding, Designing and Realizing Value in Changing Systems. Fundamentos 4/2/1 columnas, cierre 3/2+1/1; enlaces únicamente a destinos reales. Validar build y pruebas dirigidas de Aprende ES/EN, navegación transversal, Footer común y regresiones de Home, Explora e Investiga en escritorio/tablet/móvil, teclado y accesibilidad; revisión humana y QA hospedada proporcionada antes de aceptación integral. No modificar main, integrar ni publicar sin autorización. Implementación directa ChatGPT/GitHub conforme a EXEC-003, sin Codex. El boceto binario/HTML y Copy literal deberán depositarse y verificarse antes de fijar el candidato de implementación; esta acta no acredita su depósito ni pruebas ejecutadas.

### DEC-WEB-PT1.4-DESIGN-001 · Revisión v0.7 aprobada (2026-12-15)

Dirección aprueba TGCV-Aprende-boceto-v0.7.html, que sustituye a v0.6 como referencia visual de PT1.4. En ES/EN, el icono target de Construcción de Valor utiliza --color-cv (#9C542F); layers, gear y brain mantienen --color-tg (#176B78). Cursos y guías / Courses and guides utiliza exclusivamente la superficie canónica --color-sand (#FBF5EE), comprobada en web/src/styles/tokens.css de 87b2344cd91603eb011cb85e8181f5ad68eb703a. No introducir nuevos tokens ni alterar otras páginas. Mantener todas las condiciones de DEC-WEB-PT1.4-DESIGN-001 y comprobar ambos ajustes en la revisión visual ES/EN y responsive. La aprobación no acredita depósito del HTML, implementación ni QA.

## DEC-WEB-DESIGN-COLOR-001 · Regla cromática transversal de los fundamentos (2026-12-15)

Dirección aprueba la regla transversal ES/EN para Home, Explora, Investiga, Aprende y futuras páginas que presenten los cuatro fundamentos: separador, icono, título y CTA específicamente asociados a Construcción de Valor / Value Construction utilizarán el token --color-cv (#9C542F); los elementos equivalentes de los otros tres fundamentos utilizarán --color-tg (#176B78). Los textos descriptivos conservan los tokens neutros de lectura. La regla no obliga a añadir elementos inexistentes ni cambia CTA generales, Header, Footer o enlaces no asociados al concepto. Mantener contraste, foco visible, estados hover/focus y subrayado de enlaces activos; no depender exclusivamente del color para transmitir significado. SVG compartidos deben heredar currentColor o aplicar el token correspondiente sin trazos verdes fijos que anulen la regla. Comprobar estilos computados ES/EN, responsive y regresiones de las páginas afectadas. Aprende v0.9 incorpora esta corrección sobre v0.7; su comprobación visual y depósito siguen pendientes. Esta decisión documental no acredita cambios de producción ni autoriza integración o publicación.


## DEC-WEB-DESIGN-REF-003 · Consolidación de ajustes PT1.4 · 2026-12-15

AJ-10 (ampliado): en Home, Explora, Investiga y Aprende, ES/EN, título y texto Hero deben quedar fuera de la zona fotográfica visible que interfiera con su lectura. En disposición horizontal, referencia técnica de texto hasta 46% e imagen 50%, degradado lateral; en móvil, apilado y degradado vertical conforme a cada diseño aprobado, imagen a ancho completo. Conservar activos, CTA propios de Home y ausencia de CTA redundantes en las otras páginas. El resultado visual prevalece sobre porcentajes CSS; aplicar a futuras páginas principales.

AJ-11 (ampliado): los cuatro separadores de Fundamentos de Aprende ocupan el ancho completo de cada tarjeta en 4×1, 2×2 y 1×4, en ES/EN y cualquier viewport. Tres TG y cuarto CV, según DEC-WEB-DESIGN-COLOR-001. No extender automáticamente a otros tipos de separador.

AJ-12: CTA de navegación editorial con texto y flecha sin subrayado en reposo; subrayado al hover/foco y foco visible. AJ-13: activar Aprende/Learn desde Home, Explora e Investiga hacia /aprende/ y /en/learn/ respectivamente; no habilitar destinos aún inexistentes ni enlaces conceptuales específicos sin ruta autorizada.

AJ-14 (identificador asignado para trazabilidad): título de sección Home «De las posibilidades al valor» / «From possibilities to value», sin punto final, misma jerarquía h2, tamaño responsive, peso 700 e interlineado que las demás secciones Home. No modificar descripción ni Playground.

AJ-15 (identificador asignado para trazabilidad): Hero Explora con el mismo tratamiento que Investiga y Aprende: TG #176B78, IBM Plex Sans, peso 600, tamaño responsive, interlineado y espaciado equivalentes. Home conserva su título singular bicolor.

Validación exigida: matriz 4 páginas × 2 idiomas × 5 viewports (1440×900, 1152×900, 900×1152, 390×844, 360×800), 40 comprobaciones Hero con capturas y resultado individual. Verificar ausencia de interferencia visual, legibilidad, reflujo y no regresión; separadores Aprende a ancho completo y colores computados; CTA reales ES/EN, sin subrayado en reposo, hover/foco y teclado; equivalencia tipográfica de h2 Home y Hero Explora; conservar Header/Footer y contenido restante. Registrar fallos y repetir controles afectados. No declarar PASS sin evidencia renderizada.

Estado: requisitos solicitados por Dirección y persistidos para prevenir regresiones; aceptación visual final pendiente. Candidatos técnicos sucesivos 5a55d60fef0d2c23d8d04dbb66419380410eaec3, 838ef4b159e77a3c014ac5bd8ddcbde15c41bc5a y 6e1415bf8b15c0d2350535919d4540b1593486d3 (rama web/pt1-4-aprende). No acreditan QA, cierre de WP, integración protegida ni publicación. Esta enmienda prevalece sobre especificaciones anteriores incompatibles; conservar las referencias históricas.


## DEC-WEB-PT2.1-DESIGN-001 · Starlight Experience (2026-12-15)

Dirección acepta el boceto v0.1 como referencia visual de PT2.1. La especificación canónica es [Starlight Experience](../TGCV_WEB_STARLIGHT_EXPERIENCE_v0.1.md). Una plataforma Astro, identidad y navegación global compartidas, árbol documental, lectura central e índice contextual accesible en todos los tamaños; búsqueda real del corpus, equivalencia ES/EN y rutas autorizadas. Validación de tres tipos de documento en cinco viewports y dos idiomas (30 combinaciones), build, accesibilidad y no regresión. El boceto no acredita implementación ni publicación. Incorporar fundamentos e investigación antes del libro conforme a EXEC-003 y SP2-IE. Sin cierre ni autorización de despliegue.


## DEC-WEB-PT2.1-DESIGN-002 · AJ-16 y AJ-17 (2026-12-15)

Dirección confirma la corrección visual de ambos ajustes en el candidato [810661c8](https://github.com/jcarmonabastida-pixel/TGCV/commit/810661c81e2bec9ebaf3a59b50e12e75a589653b). AJ-16: una sola identidad corporativa en la cabecera global; la franja de herramientas Starlight conserva búsqueda y selector de tema sin repetir monograma ni descriptor. AJ-17: modo claro con monograma bicolor y texto oscuro; modo oscuro con monograma negativo original, fondo oscuro, descriptor, separador, navegación y controles con contraste adecuado. Modo automático sigue preferencia del sistema. Aplicar ES/EN y cinco viewports, comprobar foco y ausencia de regresiones en Astro. Confirmación visual de Dirección no equivale a matriz QA completa ni cierre PT2.1.


## DEC-WEB-PT2.1-NAV-001 · Arquitectura documental y contrato de rutas (2026-12-15)

Aprobado por Dirección. Starlight mantiene una biblioteca integrada en Astro, con seis corpus y segmentos técnicos comunes ES/EN. Prefijos ES: `/library/foundations/`, `/library/research/`, `/library/book/`, `/library/readings/`, `/library/guides/`, `/library/legal/`. EN añade `/en` al prefijo ES. Identificadores estables por documento, correspondencia bilingüe explícita, referencias cruzadas del mismo idioma y activación solo de destinos reales autorizados. No confundir rutas provisionales /library/preview/ con rutas definitivas.

- Fundamentos: pensamiento sistémico, ingeniería de sistemas, inteligencia transformacional, construcción de valor.
- Investigación: visión y posicionamiento, concepto y Core, evidencias y preguntas abiertas, impacto y transferencia, mapa de oportunidades, guía de investigación. Las fichas de evidencia pertenecen a este corpus, sin duplicación científica.
- Libro Valor Transformacional / Transformational Value: Parte I (capítulos 1–6, síntesis y reflexión), Partes II y III, anexos, glosario y referencias según fuente editorial aprobada. Integración privada progresiva, publicación pública íntegra bilingüe únicamente.
- Lecturas: artículos y publicaciones autorizados.
- Guías: contribución y demostrador, según sus paquetes.
- Información legal: condiciones, privacidad y licencias autorizadas.

Conexiones: Explora → Fundamentos; Investiga → Investigación y evidencias; Aprende → Fundamentos, Libro y Lecturas; Experimenta → Guías de experiencias; Conecta → Guía de contribución; Footer → Legal y licencias. Una fuente editorial por documento, menú ampliable, búsqueda del corpus autorizado. Validar correspondencia de rutas, enlaces, navegación, búsqueda y ausencia de destinos inexistentes en ambos idiomas. La aprobación no acredita implementación, QA, cierre PT2.1 ni publicación. Siguiente corpus PT2.2 conforme EXEC-003.

## DEC-WEB-THEME-001 · Sistema temático global TGCV Web · 2026-12-15

Aprobado por Dirección. Extender claro, oscuro y automático a toda la plataforma Astro/Starlight, ES/EN, mediante una preferencia persistente única compatible con el contrato de Starlight; automático sigue el sistema operativo y sus cambios. Selector accesible y coherente, sin duplicación en Starlight; conservar elección al navegar, cambiar idioma y recargar; evitar destello de tema incorrecto. Centralizar tokens semánticos de superficies, texto, TG/CV, foco y bordes; preservar composición, copy, rutas y activos aprobados en claro. Oscuro: reutilizar monograma negativo, iconos y variantes SVG trazables; adaptar degradados Hero mediante CSS, conservar fotografías originales salvo necesidad justificada; no invertir automáticamente imágenes. Aplicar DEC-WEB-ILL-002 y criterios de contraste, teclado, foco, reflujo, accesibilidad y equivalencia bilingüe. Validar ambos temas y automático, persistencia y transición Astro/Starlight, cinco viewports, build y no regresión del claro. Extender a Experimenta, Conecta y experiencias interactivas desde su diseño; demostrador completo fuera de la estimación inicial. Correctivo transversal F1/PT2.1, sin nuevo WP ni reapertura administrativa de paquetes cerrados. Primero Home como referencia visual, después Explora, Investiga y Aprende; mantener avance editorial PT2.2/PT2.3 conforme EXEC-003 y GOV-003, sin créditos adicionales. Estimación preliminar no medida: 8–14 horas de agente. Aprobación del requisito y preparación/implementación del candidato, no aceptación visual, integración protegida, publicación ni despacho de Actions.

### DEC-WEB-THEME-001 · Consolidación de correctivos y no regresión · 2026-12-15

Regresiones específicas obligatorias: Playground (texto, controles activos/inactivos, tablas y estados); Explora (cuatro tarjetas diferenciadas TG/CV, iconos y bordes, SVG); Investiga (T1–T4 y S legibles, líneas continuas/discontinuas); Aprende (portada delimitada). Comprobar claro/oscuro/auto, ES/EN, escritorio y móvil 390×844, demás viewports canónicos, contraste y persistencia. No acreditar PASS sin evidencia.

Candidato temático `web/theme-001` en `0903c7ee020c4d89bb9d79cbf65ed7d9465a7747`. Mantener modo claro aprobado. Validación final pendiente; no implica integración ni publicación.

### PT2.2-COR-003 · Coherencia editorial y cromática · 2026-12-15

En Fundamentos ES/EN, título y separador de Construcción de Valor usan --color-cv en claro y oscuro; los otros tres conservan TG. Los encabezados de sección de los cuatro fundamentos no llevan numeración ordinal; preservar orden, contenido y numeración interna cuando tenga significado. Aplicar como criterio de regresión. Candidato `738c3ab94510c5984daed90fdb3cfd173c1c2055` en web/theme-001. Revisar visualmente y repetir comprobaciones afectadas, incluidos anclajes; no implica aceptación formal.

### PT2.2-QA-FINAL-001 · Revisión humana y cabecera responsive · 2026-12-15

Dirección confirma las nueve comprobaciones humanas favorables: contenido, ilustraciones, contraste claro/oscuro, identidad/navegación/footer, idioma, teclado/foco, escritorio, tablet y móvil. Candidato web/theme-001 `da0bd825df0569191341c118d7c602ac85b03403`. Cabecera documental: dos filas independientes, marca global única, búsqueda y apariencia nativas, menú documental diferenciado, altura coordinada mediante --sl-nav-height, monograma 32px hasta 1024px, descriptor visualmente oculto hasta 352px conservando acceso semántico. Preservar estos requisitos en regresiones. Candidatos intermedios 2b88df27 y 29894dae no aceptados visualmente. QA estática previa sobre 0903c7ee: 63 archivos sin diagnósticos, 20 pruebas unitarias PASS, 23 páginas compiladas, 8 rutas sin recursos/destinos ausentes; advertencias i18n, 404 y sitemap pendientes de infraestructura. Repetir controles afectados sobre candidato definitivo y completar QA de navegador; la confirmación humana no equivale a aceptación formal ni certificación WCAG.


## TRACK-RECON-F1-F2-001 · Resolución de Dirección · 2026-12-16
Dirección aprueba expresamente las cinco resoluciones: PT1.1 ratificado cerrado y reservas QA superadas actualizadas; PT1.2 Explora, PT1.3 Investiga, PT1.4 Aprende (revisión humana integral favorable confirmada) y PT2.1 Starlight aceptados y cerrados. PT2.2 permanece cerrado. Evidencia transversal: run 49621323934, 906 PASS, 48 omisiones justificadas, candidato c23bdea423d8045439df37242de631ab2f09cf0b, integración aislada 42293a00bb89e0652242d5ea16298ebd542c1c37. No atribuir suite específica inexistente a Aprende ni cobertura de tres corpus a Fundamentos. Validación específica de Investigación y Libro trasladada a PT2.3 y PT2.4; preservar limitaciones de accesibilidad no acreditadas, dependencias futuras y puertas de publicación. Autorizada sincronización agrupada TRACK; pendiente commit atómico y verificación visor. No modificar producto ni main.

## Cierre formal PT1.5, PT2.4 y PT4.3 · 2026-12-18

Dirección autoriza el cierre formal de [PT1.5-CLOSE-001](work-packages/EXEC-002/PT1.5-CLOSE-001.md), [PT2.4-CLOSE-001](work-packages/EXEC-002/PT2.4-CLOSE-001.md) y [PT4.3-CLOSE-001](work-packages/EXEC-002/PT4.3-CLOSE-001.md) (2026-12-18), sobre [38d5dbdbe0b5](https://github.com/jcarmonabastida-pixel/TGCV/commit/38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5) y [run 50330858546](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50330858546). PT1.5 aceptación definitiva de Experimenta contenedora; PT2.4 aceptación y cierre de Parte I en previsualización aislada, sin promoción ni publicación, Partes II/III fuera del corte; PT4.3 aceptación y cierre con reservas A8, A9, A10 y A13 no acreditadas específicamente. Se preservan las puertas independientes de publicación y de futuros WP. No se modifica código ni se autoriza main. Los estados de aceptación pendientes en registros anteriores quedan superados únicamente en este alcance.

