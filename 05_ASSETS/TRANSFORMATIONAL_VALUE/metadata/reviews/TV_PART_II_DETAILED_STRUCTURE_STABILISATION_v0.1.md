# Parte II — Estabilización de la estructura detallada

**ID:** TV-PART-II-STRUCTURE-001  
**Versión:** 0.2  
**Fecha:** 2026-12-27  
**Estado:** APROBADO POR DIRECCIÓN — paso 6 de 7 CERRADO, integración documental verificada en GitHub; no autoriza redacción.  
**Baseline:** `f932976390e575e572999ceccce00f7340935517` (paso 5 cerrado, correctivos P2-REC-001–003 verificados).

## 1. Dictamen estructural y regla de revisión

Se propone conservar los once capítulos 7–17 y los **103 apartados numerados** existentes (8+9+9+9+10+11+10+11+9+9+8). No se propone añadir capítulos, suprimir apartados ni cambiar identificadores. Se precisan 20 títulos EN y sus equivalentes ES para hacer visible el alcance ya aprobado; los otros 83 títulos EN se conservan literalmente. Todos los títulos ES se proponen como encabezados naturales, no traducciones mecánicas. El alcance compartido se documenta en español para gobernar el diseño de ambas versiones, no sustituye la autoría nativa ES y EN ni constituye manuscrito.

La numeración preserva los destinos de las 17 transferencias, incluso cuando varios contenidos se desarrollan en un mismo apartado. En particular, 14.2 y 14.3 se desarrollarán mediante subapartados internos identificables durante el diseño de ese capítulo, no como seis capítulos nuevos o una nueva secuencia numerada que rompa los anclajes. 13.2 y 13.4 también necesitan estructura interna para enseñar métodos sin convertirse en un tratado estadístico. Esta propuesta no fija IDs HTML de manuscritos todavía inexistentes.

Se parte de las distinciones y límites de Parte I; Parte II construye una capacidad aplicada (comprender, orientar, diseñar, decidir, actuar y aprender). VALUE es un marco de referencia en evolución, no una metodología científicamente validada ni una norma reconocida. ALIGN es entrada/gobernanza; VCF tiene seis fases, SENSE–LEARN; el Loop de cinco pasos es solo resumen comunicativo. VSM único, A5 transversal, A7 único con estados diferentes, autorización expresa previa a ACT, CCV objetivo e IVS exploratorio. Se conservan las decisiones pendientes de Lifecycle §12. VALUE puede aplicarse sin software específico; TGCV, VALUE y ValueLabOS no son equivalentes.

### Fuentes canónicas contrastadas

| Documento | Blob en baseline |
|---|---|
| [TRANSFORMATIONAL_VALUE_DETAILED_TOC_v0.1.md](../../TRANSFORMATIONAL_VALUE_DETAILED_TOC_v0.1.md) | `6230df3b105937e95880db3dc4b1eaeb705351d9` |
| [TRANSFORMATIONAL_VALUE_LEARNING_MASTER_ARCH_v0.1.md](../../TRANSFORMATIONAL_VALUE_LEARNING_MASTER_ARCH_v0.1.md) | `e070a6daedd7d17236ef326f8a05e29e2190d0ae` |
| [TRANSFORMATIONAL_VALUE_CONTENT_MODEL_EDITORIAL_WORKFLOW_v0.1.md](../../TRANSFORMATIONAL_VALUE_CONTENT_MODEL_EDITORIAL_WORKFLOW_v0.1.md) | `776fe5f77d124fb3f1d23a62e8f9b1803e9a8454` |
| [TV_CH_06_PART_II_TRANSFER_REGISTER_v0.1.md](TV_CH_06_PART_II_TRANSFER_REGISTER_v0.1.md) | `1373d2c5beca3a3d9b298767f1aca485e2d7bb54` |
| [TV_PART_II_CONCEPTUAL_METHODOLOGICAL_MAPPING_v0.1.md](TV_PART_II_CONCEPTUAL_METHODOLOGICAL_MAPPING_v0.1.md) | `7521704698c1eb225be22674cf280721ca074a5f` |
| [TV_PART_II_CONCEPTUAL_PROGRAMME_v0.1.md](TV_PART_II_CONCEPTUAL_PROGRAMME_v0.1.md) | `56d2825e4238a4af9a0e94bf78ecf12236a05de4` |
| [TV_PART_II_NARRATIVE_CONTINUITY_v0.1.md](TV_PART_II_NARRATIVE_CONTINUITY_v0.1.md) | `4042e0e764e69af02a014b3194dc57e55fb1c9d2` |
| [TV_PART_II_SOURCE_TERMINOLOGY_CONTENT_RECONCILIATION_v0.1.md](TV_PART_II_SOURCE_TERMINOLOGY_CONTENT_RECONCILIATION_v0.1.md) | `8e31740dd7437dc80228e5d1068666b7134c6e27` |
| [TV_VALUE_SOURCE_AUTHORITY_RECONCILIATION_v0.1.md](TV_VALUE_SOURCE_AUTHORITY_RECONCILIATION_v0.1.md) | `79459ed531ef8b0db42241f4bffbd1060de91bfa` |
| [TV_LEARNING_22_CHAPTER_SOURCE_CROSSWALK_v0.1.md](TV_LEARNING_22_CHAPTER_SOURCE_CROSSWALK_v0.1.md) | `1f7dab3d73c844138aad41bc7e1b194d493b679a` |
| [VALUE_METHODOLOGY_LIFECYCLE_001.md](../../../Business_Translation/VALUE_METHODOLOGY_LIFECYCLE_001.md) | `668870ae63d91c97813404f0356a6c639bb5ec75` |
| [VALUE_ARTIFACT_MASTER_SPECS_v0.1.md](../../../Business_Translation/VALUE_ARTIFACT_MASTER_SPECS_v0.1.md) | `01330ae01e1265a22c5e4947f620fb883b860af9` |
| [TGCV_VALUE_VALUELABOS_IDENTITY_ARCH_v0.1.md](../../../Business_Translation/TGCV_VALUE_VALUELABOS_IDENTITY_ARCH_v0.1.md) | `938c3e1766f29b0bc6e4b4276ad9d0bfb5f354f2` |
| [VALUE_DISCOVERY_SPRINT_v0.1.md](../../../Business_Translation/VALUE_DISCOVERY_SPRINT_v0.1.md) | `5de45315efb0ae4bd6a1a7a7de2cd8ff142a3166` |
| [VALUE_FICTIONAL_CASE_CLINIC_001_v1.1.md](../../../Business_Translation/VALUE_FICTIONAL_CASE_CLINIC_001_v1.1.md) | `8959089a7d9b3ec316137453737476fa85059c14` |

Las cinco fuentes VALUE se recuperaron de la misma rama y sus blobs coinciden con la reconciliación del paso 5. Las referencias complementarias indicadas por capítulo son candidatos del mapa de fuentes aprobado, con los límites de consulta registrados allí. No se repite ni se da por realizada la verificación bibliográfica de cada pasaje; deberá hacerse antes de desarrollar afirmaciones o procedimientos en cada unidad.

## 2. Contrato de diseño de cada capítulo

Todos los capítulos conservarán propósito y objetivos de aprendizaje, apertura contextual, explicación autocontenida enriquecida, distinciones y definiciones justificadas, referencias al glosario para términos ya definidos, ejemplos y diagramas cuando aporten claridad, limitaciones, síntesis, ejercicio de aplicación con solución razonada, preguntas de reflexión/autoevaluación, referencias enlazadas al registro consolidado, y transición al siguiente capítulo. Las ilustraciones y ejercicios específicos se diseñarán junto con cada unidad; no se aprobarán por anticipado. La revisión inicial del borrador será integral y bilingüe: completitud, autonomía, profundidad, calidad editorial y equivalencia ES/EN. No duplicar definiciones aprobadas ni presentar procedimientos complementarios como exigencias universales de VALUE.

Nivel de profundidad: explicar conceptos, condiciones de aplicación, procedimiento práctico, interpretación, un ejemplo resuelto y un ejercicio cuando corresponda. Especialización matemática o estadística avanzada en suplementos enlazados tras aprobación, sin desplazar fuera del libro la explicación esencial. Learning podrá incorporar escenarios manipulables y materiales adicionales; las plantillas completas podrán mantenerse en recursos VALUE. No exigir software, monetización, compensación, agregación, modelo causal universal ni IVS.

Cada objetivo OA-II-01–12 se desarrolla en el capítulo asignado en la programación (14 incluye 08 y 09); OA-II-13 es transversal e integrado en caso, ejercicios, retornos y síntesis. Los cinco bloques son didácticos, no partes formales ni orden obligatorio de ejecución.

## 3. Índice detallado propuesto — ES / EN

Las filas conservan los números y las obligaciones; el asterisco (*) señala los 20 encabezados ingleses refinados respecto al TOC v1.4. Las precisiones de alcance son requisitos de diseño y no nuevos resultados de investigación. Los números bibliográficos son TV-REF-XXX; no se añaden referencias al registro por este documento.

### Bloque I — Fundamentar la construcción de valor / Foundations of value construction

#### Capítulo 7 — Comprender la construcción de valor / Understanding Value Construction

**Objetivo global:** OA-II-01 + OA-II-13 transversal. **Anclajes primarios:** TR06-14.  
**Autoridad:** Lifecycle §§2–3; identidad §§3–4; CH06 y síntesis. **Referencias complementarias candidatas:** 021–024,036–037,028; 007,012–013.  
**Actividad final propuesta:** Comparar dos resultados hipotéticos para varios actores y horizontes; explicar por qué un mismo cambio puede generar beneficios, pérdidas y distribución diferente. Salida: argumento contextual y cuadro de efectos; ejemplo económico limitado de 7.6.  
**Caso TV-CASE-001:** Contextualización breve, sin convertir la clínica en evidencia empírica.

| Apartado | Título ES | Title EN | Alcance didáctico común |
|---|---|---|---|
| 7.1 | El valor es contextual: ¿quién valora qué, cuándo y bajo qué condiciones? | Value is contextual: who values what, when and under which conditions? | Recuperar §6.1–2 y aplicar perspectiva, situación, criterio y horizonte; distinguir afectados y evaluadores. |
| 7.2 | La construcción de valor como proceso, no como una métrica única | Value construction as a process, not a single metric | Valor potencial, esperado y realizado; disponibilidad no equivale a beneficio de uso; remitir a 10.4. |
| 7.3 | Necesidades, resultados, capacidades y restricciones | Needs, outcomes, capabilities and constraints | Relacionar necesidades con criterios, resultados y condiciones sin inferir accesibilidad, realización o valor. |
| 7.4 | Perspectivas individuales, colectivas, organizativas y del sistema | Individual, collective, organisational and system perspectives | Pluralidad, conflicto y efectos cruzados; distinguir niveles de análisis y no sumar automáticamente valoraciones. |
| 7.5 | Valor sostenible y renovación de capacidades | Sustainable value and the renewal of capabilities | Horizonte, persistencia, costes y condiciones de continuidad; no identificar sostenibilidad con permanencia o solo medio ambiente. |
| 7.6 | Creación, apropiación, distribución y pérdida de valor | Value creation, capture, distribution and loss | TR06-14: ejemplo económico acotado, disposición a pagar, coste de oportunidad, excedente, aportación marginal, reparto y negociación; distinguir dimensiones no monetarias; 14.3 aplica la comparación. |
| 7.7 * | Construir, evaluar y medir valor: distinciones necesarias | Constructing, evaluating and measuring value: necessary distinctions | Vincular criterios e indicadores sin sustituir el constructo por la medida; enlace a 9.4, 13 y 14.3. |
| 7.8 | De comprender el valor a diseñar una intervención | From understanding value to designing an intervention | Transición a VALUE; no presuponer una solución, maximización ni ejecución. |

#### Capítulo 8 — Introducción a VALUE / Introducing VALUE

**Objetivo global:** OA-II-02 + OA-II-13 transversal. **Anclajes primarios:** —.  
**Autoridad:** Lifecycle §§1–7,9–13; identidad; fichas §§1–2 (orientación general). **Referencias complementarias candidatas:** Rectoras VALUE, sin definiciones externas sustitutivas.  
**Actividad final propuesta:** Reconstruir el mapa VCF–VSM–A1–A8 de una intervención y elegir la siguiente acción legítima ante evidencia insuficiente. Salida: mapa y justificación.  
**Caso TV-CASE-001:** Contextualizar caso, mapa de fases, artefactos, retornos y límites.

| Apartado | Título ES | Title EN | Alcance didáctico común |
|---|---|---|---|
| 8.1 | Qué es VALUE y qué no es | What VALUE is—and what it is not | Nombres y funciones; marco aplicado de referencia en evolución, no prueba científica, norma reconocida ni producto. |
| 8.2 * | Propósito y arquitectura de un marco de construcción de valor | Purpose and architecture of a value-construction framework | Value Construction, Value Opportunity, VCF, VSM, Value Architecture (nombre/alcance en evolución), CCV e IVS; no sinonimia. |
| 8.3 | Los principios que orientan VALUE | The principles that guide VALUE | Los diez principios de Lifecycle §3 como compromisos de diseño y ejemplos de consecuencias prácticas, no leyes. |
| 8.4 * | El ciclo VCF: ALIGN como entrada y gobernanza, seguido de seis fases | The VCF lifecycle: ALIGN as entry and governance, followed by six phases | SENSE, CONNECT, DESIGN, DECIDE, ACT, LEARN; Loop de cinco pasos solo resumen; relación A1–A8, A5 transversal y A7 dos estados. |
| 8.5 | Iteración, realimentación y progresión no lineal | Iteration, feedback and non-linear progression | Retornos, cambios de supuestos, trazabilidad; no cascada ni duplicación de artefactos. |
| 8.6 | Puertas de decisión y puntos legítimos de detención | Decision gates and legitimate stopping points | G0–G6, insuficiencia de evidencia, reapertura, diferir y detener; puertas no obligan a avanzar. |
| 8.7 | Roles y responsabilidades en una intervención VALUE | Roles and responsibilities in a VALUE intervention | Roles mínimos §9 y fichas; separar juicio, facilitación, decisión, ejecución y afectados. |
| 8.8 | Aplicar VALUE con o sin herramientas digitales | Applying VALUE with or without digital tools | Registros, vistas y plantillas; tecnología/IA no reemplaza responsabilidad, verificación o juicio. |
| 8.9 | Relación con TGCV y ValueLabOS: complementariedad sin equivalencia | Relationship with TGCV and ValueLabOS: complementarity without equivalence | Puente de investigación abierto; VSM no es modelo formal de TGCV, ni producto define método. |

### Bloque II — Orientar y comprender / Orienting and understanding

#### Capítulo 9 — ALIGN: establecer la intención de valor / ALIGN: Establishing Value Intent

**Objetivo global:** OA-II-03 + OA-II-13 transversal. **Anclajes primarios:** TR06-01/02.  
**Autoridad:** Lifecycle §§4.2–4.4,6 A1,7,9; fichas §3; clínica §4; CH01 y CH06. **Referencias complementarias candidatas:** 009,021–024,026–027.  
**Actividad final propuesta:** Redactar un A1 proporcional a partir de una petición prematura de solución, incluyendo afectados, criterio operacionalizado y restricción. Salida: A1 y justificación G0.  
**Caso TV-CASE-001:** A1 desde el relato ficticio; evidencias y límites como en la fuente.

| Apartado | Título ES | Title EN | Alcance didáctico común |
|---|---|---|---|
| 9.1 | Por qué alinear antes de descubrir | Why alignment precedes discovery | ALIGN es condición y gobernanza, no diagnóstico concluido; revisar cuando cambie la comprensión. |
| 9.2 | Definir propósito y decisión que debe fundamentarse | Defining the purpose and the decision to be supported | Mandato, necesidad, alcance de decisión, cómo sabremos que es útil; no fijar solución. |
| 9.3 * | Identificación de actores, beneficiarios, evaluadores y afectados | Identifying stakeholders, beneficiaries, evaluators and affected groups | TR06-02: identificar perspectivas, horizonte y contexto; saliencia como instrumento descriptivo candidato, no prioridad moral. |
| 9.4 * | Criterios de valor, resultados deseados y su operacionalización | Establishing and operationalising value criteria and desired outcomes | TR06-01: construir criterios, indicadores, unidades, umbral, fuente y revisión; restricciones no compensables; distinguir medida/objetivo. |
| 9.5 | Alcance, fronteras, restricciones y supuestos | Scope, boundaries, constraints and assumptions | Cap.1 y 4; explicitar exclusiones, recursos, horizonte y condiciones; no confundir frontera con contexto. |
| 9.6 | Autoridad, patrocinio y responsabilidades | Authority, sponsorship and responsibilities | Quién decide, participa, patrocina, informa y responde; alcance y disensos. |
| 9.7 | El artefacto A1 Value Intent | The A1 Value Intent artefact | Campos y control de versión según ficha; único registro; ejemplo CLINIC A1. |
| 9.8 | G0: aceptación y delimitación del encargo | G0: accepting and bounding the engagement | Criterios y condiciones de trabajo, decisiones de revisión/no continuar; no autorización posterior. |
| 9.9 | Revisar la intención a medida que cambia la comprensión | Reviewing and updating intent as understanding changes | Cambios con motivo, evidencia, responsable y consecuencias en A2–A8. |

#### Capítulo 10 — SENSE: descubrir oportunidades de valor / SENSE: Discovering Value Opportunities

**Objetivo global:** OA-II-04 + OA-II-13 transversal. **Anclajes primarios:** TR06-03.  
**Autoridad:** Lifecycle §§2–4,6 A2; fichas §4; clínica §5; CH03 y CH06 §§6.2–4. **Referencias complementarias candidatas:** 024–025,028.  
**Actividad final propuesta:** Reformular señales contradictorias como hipótesis de oportunidad y distinguir disponibilidad/beneficio de uso; registrar qué falta saber. Salida: A2 y dictamen G1.  
**Caso TV-CASE-001:** A2 y preguntas, no deducir solución.

| Apartado | Título ES | Title EN | Alcance didáctico común |
|---|---|---|---|
| 10.1 | Señales, observaciones, necesidades y tensiones | Signals, observations, needs and tensions | Distinguir observación, interpretación y necesidad; buscar señales, no asumir oportunidad. |
| 10.2 | Distinguir el problema planteado de la solución propuesta | Distinguishing a problem statement from a proposed solution | Reformular solicitud en pregunta abierta; alternativas de encuadre y no intervención. |
| 10.3 | Escuchar a las personas afectadas y actores relevantes | Listening to affected people and relevant actors | Perspectivas, discrepancias y sesgo de muestreo; A1 y A3. |
| 10.4 * | Hipótesis de oportunidad, valor potencial y valor de disponibilidad u opción | Opportunity hypotheses, potential value, and availability or option value | TR06-03: diferenciar posibilidad, valor potencial, beneficio si se usa y medida económica de opción bajo supuestos; no doble cómputo. |
| 10.5 | Fuentes de evidencia, incertidumbre y preguntas abiertas | Evidence sources, uncertainty and unanswered questions | Registrar fuente, vacíos y supuestos en A5; evidencia proporcional, no certeza. |
| 10.6 | Encuadrar oportunidades y criterios de priorización | Opportunity framing and prioritisation considerations | Pertinencia, alcance y plausibilidad frente a A1; no anticipar ranking DECIDE ni equivaler oportunidad y alternativa. |
| 10.7 | El A2 Value Opportunity Brief | The A2 Value Opportunity Brief | Campos, vínculo A1 y preguntas; único registro y vistas auxiliares. |
| 10.8 | G1: decidir si la oportunidad es entendible | G1: deciding whether the opportunity is sufficiently understood | Contexto, afectados y posibilidad plausible; no exige demostrar valor o aprobar ejecución. |
| 10.9 | Cuándo reformular, aplazar o detenerse | When to reframe, defer or stop | A1/A2, insuficiencia de evidencia y recursos; registrar decisión y razón. |

#### Capítulo 11 — CONNECT: comprender el sistema / CONNECT: Understanding the System

**Objetivo global:** OA-II-05 + OA-II-13 transversal. **Anclajes primarios:** —.  
**Autoridad:** Lifecycle §5,6 A3,7; fichas §5; clínica §6; CH01–05. **Referencias complementarias candidatas:** 007–015,020 como candidatos.  
**Actividad final propuesta:** Construir un VSM proporcionado con vistas reutilizables, dependencias, desacuerdos y lagunas. Salida: A3 con vistas y justificación G2.  
**Caso TV-CASE-001:** A3 de la clínica; sin ampliar escenarios ni ontología.

| Apartado | Título ES | Title EN | Alcance didáctico común |
|---|---|---|---|
| 11.1 | Por qué comprender la oportunidad exige un modelo del sistema | Why opportunity understanding requires a system model | Finalidad, alcance, proporcionalidad; reutilizar fundamentos CH1–5 sin repetir teoría. |
| 11.2 | Value System Model (VSM): propósito y componentes | The Value System Model (VSM): purpose and components | Once componentes canónicos de Lifecycle §5.1; modelo único y límites de representación, sin ontología inventada. |
| 11.3 | Actores, necesidades, capacidades, recursos y conocimiento | Actors, needs, capabilities, resources and knowledge | Identidades y relaciones con A1/2, estado actual, requerimientos y vacíos. |
| 11.4 * | Relaciones, redes, conocimiento distribuido y perspectivas colectivas | Relationships, networks, distributed knowledge and collective perspectives | Vista de redes e inteligencia colectiva; acuerdos, desacuerdos y lagunas, no modelo independiente. |
| 11.5 | Flujos, traspasos, dependencias y retrasos | Flows, hand-offs, dependencies and delays | Vista flujo, puntos de espera, realimentación y efectos indirectos; conexión TR06-13. |
| 11.6 | Fricciones, restricciones, brechas y tensiones | Frictions, constraints, gaps and tensions | Distinguir fricción, restricción y gap; evaluar consecuencias contextualizadas, no inferir bloqueo. |
| 11.7 | Vistas del sistema actual y deseado | Current and desired system views | Comparación contextual, alternativas por diseñar; no representar futuro como hecho. |
| 11.8 | Evidencia, supuestos, desacuerdos y lagunas de conocimiento | Evidence, assumptions, disagreements and knowledge gaps | A5 y versiones; distinguir dato registrado, hipótesis e información faltante. |
| 11.9 | El A3 Value System Model y sus vistas reutilizables | The A3 Value System Model and its reusable views | Value System Map vista principal; red, inteligencia colectiva, capacidades y flujos; datos compartidos, no duplicación. |
| 11.10 | G2: decidir si el sistema se comprende suficientemente | G2: deciding whether the system is sufficiently understood | Criterio proporcional a decisión y preguntas; lagunas visibles; reformulación posible. |

### Bloque III — Diseñar y decidir / Designing and deciding

#### Capítulo 12 — DESIGN: desarrollar alternativas e hipótesis / DESIGN: Developing Alternatives and Hypotheses

**Objetivo global:** OA-II-06 + OA-II-13 transversal. **Anclajes primarios:** TR06-06/12.  
**Autoridad:** Lifecycle §4,6 A4/A7,7; fichas §§6,9; clínica §7; CH02–06. **Referencias complementarias candidatas:** 009,028,030–034.  
**Actividad final propuesta:** Diseñar alternativas incluida no intervención, formular mecanismo, hipótesis rival, pruebas y efectos sobre actores. Salida: A4 y propuesta A7, dictamen G3.  
**Caso TV-CASE-001:** A4 y estado de diseño A7, no autorización.

| Apartado | Título ES | Title EN | Alcance didáctico común |
|---|---|---|---|
| 12.1 | De comprender el sistema a diseñar | Moving from understanding to design | Vínculo A2/A3; condiciones y puntos de intervención plausibles, no solución automática. |
| 12.2 | Principios y requisitos de diseño | Design principles and requirements | Traducir A1 a requisitos trazables; restricciones, criterios y afectados; no imponer método externo. |
| 12.3 | Futuros alternativos y opciones de intervención | Alternative futures and intervention options | Incluido no intervenir y alternativas de prueba; diferenciar alternativas, trayectorias y escenarios; anticipar dominancia sin cerrar DECIDE. |
| 12.4 | Cambios de capacidad y requisitos de transformación | Capability changes and transformation requirements | Capacidades actuales/requeridas, condiciones y secuencias; no asumir accesibilidad implica alcanzabilidad. |
| 12.5 * | Hipótesis de valor, mecanismos causales y teoría del cambio | Value hypotheses, causal mechanisms and theory of change | TR06-06: resultados, beneficiarios, mecanismo, supuestos, causas rivales, condiciones de descarte y vínculo a A5; hipótesis no prueba. |
| 12.6 * | Supuestos, dependencias, riesgos, externalidades y efectos no deseados | Assumptions, dependencies, risks, externalities and unintended effects | TR06-12: identificación, internalización y compensación como alternativas condicionadas; efectos indirectos/diferidos, afectados y riesgos; no compensar derechos por defecto. |
| 12.7 | Factibilidad, deseabilidad, viabilidad y coherencia sistémica | Feasibility, desirability, viability and system coherence | Comparar requisitos/condiciones, consecuencias locales y globales; no garantía de valor. |
| 12.8 | Diseñar pruebas y requisitos de evidencia | Designing tests and evidence requirements | A5, indicadores, línea base, contraste, desagregación, evidencia necesaria y límites de autorización. |
| 12.9 | El A4 Value Hypothesis & Options Record | The A4 Value Hypothesis & Options Record | Función, campos y enlaces A1–A3/A5; hipótesis explícitas y alternativas. |
| 12.10 | El estado de diseño de A7 Value Blueprint & Delivery Plan | The design state of A7 Value Blueprint & Delivery Plan | Propuesta y componentes, capacidades, dependencias, pruebas, adopción, hitos; no autoriza preparativos o ejecución. |
| 12.11 * | G3: decidir si las alternativas son contrastables | G3: deciding whether alternatives are testable | Especificación suficiente para contrastar supuestos críticos; no selección ni autorización. |

#### Capítulo 13 — La evidencia a lo largo del ciclo VALUE / Evidence Across the VALUE Lifecycle

**Objetivo global:** OA-II-07 + OA-II-13 transversal. **Anclajes primarios:** TR06-07/08/17.  
**Autoridad:** Lifecycle §§3,6 A5,7,12; fichas §7; clínica §8; CH06 §§6.5,6.8–9. **Referencias complementarias candidatas:** 010,023,030–033.  
**Actividad final propuesta:** A partir de una hipótesis y datos ficticios incompletos, elegir diseño de contraste, examinar supuestos y registrar apoyos, contradicciones, vacíos. Salida: A5 y decisión de evidencia adicional.  
**Caso TV-CASE-001:** Examinar A5 existente, no inventar observaciones reales ni una fase.

| Apartado | Título ES | Title EN | Alcance didáctico común |
|---|---|---|---|
| 13.1 | Evidencia, datos, información, conocimiento y juicio | Evidence, data, information, knowledge and judgement | Diferencias y función respecto de pregunta/afirmación; evidencia formal, computacional y empírica no intercambiables. |
| 13.2 * | Métodos de obtención y contraste de evidencia, incluida la evaluación contrafactual | Evidence gathering and testing methods, including counterfactual evaluation | TR06-07: observación, testimonio, medición, experimento, simulación, diseños comparativos/contrafactuales, identificación y estimación; supuestos y límites. |
| 13.3 | Calidad, procedencia, pertinencia y actualidad de las fuentes | Source quality, provenance, relevance and timeliness | Registrar método y contexto, adecuación, desagregación y trazabilidad; no escala universal. |
| 13.4 * | Vincular hipótesis y evidencia: contribución y triangulación | Linking hypotheses and evidence: contribution and triangulation | TR06-08: mecanismo, teoría del cambio, explicaciones rivales, triangulación y contribución; no equivale a identificar causalidad. |
| 13.5 | Evidencia que apoya, contradice o no permite concluir | Supporting, contradicting and inconclusive evidence | Reconocer resultados contradictorios y limitaciones, decidir qué nueva evidencia buscar. |
| 13.6 | Evidencia ausente y diferencia entre ausencia y cero | Missing evidence and the difference between absence and zero | No convertir falta de dato en cero ni ausencia de evidencia en inexistencia; registrar desconocidos. |
| 13.7 | Incertidumbre, sesgos, límites y confianza | Uncertainty, bias, limitations and confidence | Fuentes de error, supuestos de identificación/comparabilidad, incertidumbre de medición y límites de inferencia. |
| 13.8 | El A5 Evidence Record | The A5 Evidence Record | Campos, calidad/estado, trazas hacia hipótesis y decisiones; transversal, no fase. |
| 13.9 * | Selección de métodos y suficiencia de evidencia según la decisión | Method selection and evidence sufficiency for the decision at hand | TR06-17: propósito, diseños y condiciones, coste/esfuerzo, incertidumbre y límites de generalización; decisión sobre pruebas adicionales. |
| 13.10 | Validar es una actividad, no una fase adicional del ciclo | Validation is an activity, not an extra lifecycle phase | Diferenciar contraste, aceptación para un caso, validación general y evidencia científica; enlazar DECIDE. |

#### Capítulo 14 — DECIDE: elegir y autorizar / DECIDE: Choosing and Authorising

**Objetivo global:** OA-II-08, OA-II-09 + OA-II-13 transversal. **Anclajes primarios:** TR06-04/09/10/11/15/16.  
**Autoridad:** Lifecycle §§4.4–4.5,6 A6,7,9; fichas §8; clínica §9; CH06 §§6.3,6.6–7. **Referencias complementarias candidatas:** 009,023–024,028,036–038; guía MCDA candidata sin ID.  
**Actividad final propuesta:** Comparar alternativas ficticias con restricción vinculante, criterios no monetarios, costes y distribución; sensibilidad y evidencia faltante. Salida: A6, decisión razonada y alcance de lo que se autoriza (o no).  
**Caso TV-CASE-001:** A6 registra selección de diseño ilustrativa: no autoriza preparación operativa ni ejecución del test; comparar mediante una actividad didáctica auxiliar explícitamente ficticia.

| Apartado | Título ES | Title EN | Alcance didáctico común |
|---|---|---|---|
| 14.1 | Contextos de decisión y derechos de decisión | Decision contexts and decision rights | Objetivo, autoridad, opciones legítimas y necesidad de justificación; leer A1/A5. |
| 14.2 * | Criterios, restricciones, dominancia, equidad y compromisos | Criteria, constraints, dominance, equity and trade-offs | TR06-09/16: criterios frente a derechos/restricciones, Pareto y dominancia, conflictos, compensación real/hipotética, agregación y equidad. |
| 14.3 * | Comparar alternativas: evaluación ex ante, multicriterio, económica y distributiva | Comparing alternatives: ex ante, multicriteria, economic and distributional appraisal | TR06-04/10/11/15: escenarios, incertidumbre, MCDA, valoración monetaria/no monetaria y temporal, matrices distributivas, sensibilidad y comparación integrada sin falsa precisión. |
| 14.4 | La priorización como ayuda, no como respuesta automática | Prioritisation as a decision aid, not an automatic answer | A6, matrices/vistas, robustez, desacuerdos, comparación parcial o no ordenabilidad; no ranking obligatorio. |
| 14.5 | Suficiencia de evidencia e incertidumbre residual | Evidence sufficiency and residual uncertainty | Justificar suficiencia para la decisión concreta, sensibilidad y límites; no universalizar umbral, pesos ni tasa. |
| 14.6 | Avanzar, probar, reformular, aplazar o detenerse | Advance, test, reformulate, defer or stop | Explorar valor de aprender y consecuencias de no actuar; evidencias y límites de decisión. |
| 14.7 | El A6 Value Decision Record | The A6 Value Decision Record | Campos, razones, alternativas, criterios, A5, riesgos, responsable, alcance y revisión; único registro. |
| 14.8 | G4: registrar una decisión justificada | G4: recording a justified decision | Evidencia suficiente o incertidumbre impeditiva; estado/documento y acción siguiente permitida. |
| 14.9 | Seleccionar una alternativa no autoriza su ejecución | Selecting an option is not authorisation to execute | Distinguir selección, aprobación de diseño, preparativos explícitamente autorizados y autorización ACT. |
| 14.10 | Autoridad explícita, alcance, recursos y salvaguardas | Explicit authority, scope, resources and safeguards | Competencia, límites temporales/materiales, recursos, condiciones; sin autorización A7 sigue propuesta. |
| 14.11 | Revisar decisiones si cambian los supuestos o las condiciones | Revisiting decisions when assumptions or conditions change | Trazar revisiones, detener actividades fuera de alcance, volver a fases relevantes. |

### Bloque IV — Realizar y aprender / Realising and learning

#### Capítulo 15 — ACT: ejecutar, integrar y adoptar / ACT: Executing, Integrating and Adopting

**Objetivo global:** OA-II-10 + OA-II-13 transversal. **Anclajes primarios:** TR06-05.  
**Autoridad:** Lifecycle §§4.5,6 A7,7; fichas §9; clínica §10 hipotético. **Referencias complementarias candidatas:** 009,029,030.  
**Actividad final propuesta:** Ante un escenario ficticio distinto explícitamente autorizado para el ejercicio, traducir condiciones en A7, seguimiento y gestión de desviaciones/beneficios; ante ausencia de autorización, detenerse. Salida: plan y registro hipotético, G5 si simula ejecución.  
**Caso TV-CASE-001:** A7 de clínica queda propuesta; mostrar lo hipotético, no afirmar resultados.

| Apartado | Título ES | Title EN | Alcance didáctico común |
|---|---|---|---|
| 15.1 * | De la decisión autorizada a la entrega | From an authorised decision to delivery | Requisito de autorización y alcance; si no existe, ACT no empieza. |
| 15.2 * | A7 Value Blueprint & Delivery Plan: estado de ejecución | A7 Value Blueprint & Delivery Plan: execution state | Vincular diseño y autorización, un solo artefacto; no copiar ni confundir propuesta con ejecución. |
| 15.3 | Capacidades, recursos, dependencias y responsabilidades | Capabilities, resources, dependencies and responsibilities | Verificar disponibilidad y secuencias, dependencias y responsables; restricciones. |
| 15.4 | Implementación, integración y transición operativa | Implementation, integration and operational transition | Gestión de hitos, pruebas, ajustes, continuidad y trazabilidad; no prescribir metodología de gestión. |
| 15.5 | Adopción, uso y cambios de comportamiento | Adoption, use and behavioural change | Distinguir entrega, uso y resultados; barreras, aprendizaje y evidencia; métodos organizativos sujetos a fuentes. |
| 15.6 * | Seguimiento de la ejecución y realización de beneficios | Monitoring execution and benefits realisation | TR06-05: línea base, indicadores, horizonte, responsables, valores objetivo, desviaciones, beneficios emergentes y cambio controlado; seguimiento no atribución. |
| 15.7 | Resultados previstos y no previstos | Intended and unintended outcomes | Registrar resultados observables, fuentes y no observados; conectar efectos indirectos y diferidos con 16.3. |
| 15.8 | G5: confirmar que la ejecución está registrada y es evaluable | G5: confirming that execution is recorded and assessable | Qué se hizo, condiciones, observaciones y lagunas; no validar éxito automáticamente. |
| 15.9 | Por qué desplegar no demuestra valor por sí mismo | Why deployment does not by itself prove value | Entrega, adopción, resultado, valor y atribución distintos; preparar LEARN. |

#### Capítulo 16 — LEARN: evaluar y renovar capacidades / LEARN: Evaluating and Renewing Capability

**Objetivo global:** OA-II-11 + OA-II-13 transversal. **Anclajes primarios:** TR06-13.  
**Autoridad:** Lifecycle §§4,6 A8,7–8; fichas §10; clínica §11 y límites; CH06. **Referencias complementarias candidatas:** 007,023,029–035.  
**Actividad final propuesta:** Interpretar un conjunto de resultados simulados y lagunas, distinguir efectos, contribución y atribución; decidir qué revisar. Salida: A8, G6 y aprendizaje accionable.  
**Caso TV-CASE-001:** A8 es retrospectiva documental y reconstrucción hipotética; no aprendizaje empírico.

| Apartado | Título ES | Title EN | Alcance didáctico común |
|---|---|---|---|
| 16.1 | Comparar los resultados con Value Intent | Comparing outcomes with Value Intent | Criterios, línea base, horizonte, condiciones, evidencia y límites; actualizar A1 con trazabilidad. |
| 16.2 | ¿Qué cambió, para quién y durante qué periodo? | What changed, for whom and over what period? | Examinar grupos, costes/beneficios/riesgos desagregados y distribución; TR06-15 aplicación. |
| 16.3 * | Resultados esperados, ausentes, indirectos, diferidos, no intencionados y no anticipados | Expected, absent, indirect, delayed, unintended and unanticipated outcomes | TR06-13: diferenciar no intencionado/no anticipado, indirecto/diferido, no observado/ausente; seguimiento proporcional, realimentación. |
| 16.4 | Límites de atribución e interpretación causal | Limits of attribution and causal interpretation | Aplicar selección 13.2/4/9, comparación, explicaciones rivales; no atribución por mera sucesión ni a VALUE. |
| 16.5 | Lecciones, adaptaciones y conocimiento reutilizable | Lessons, adaptations and reusable knowledge | Aprendizaje documental versus observado; cambios explícitos de prácticas, criterios y preguntas. |
| 16.6 | Cambios de capacidades, relaciones y prácticas | Changes in capabilities, relationships and practices | Reconfiguración y aprendizaje; distinguir actividad formativa de evidencia de capacidad renovada. |
| 16.7 | El A8 Value Learning Record | The A8 Value Learning Record | Vínculos A1–A7, resultados, límites, lecciones y decisiones; caso hipotético y evidencia claramente separados. |
| 16.8 | G6: decidir qué mantener, cambiar, ampliar, repetir o detener | G6: deciding what to maintain, change, extend, repeat or stop | Decisión sustentada y responsables; no expansión automática por resultado. |
| 16.9 * | Volver a ALIGN o reabrir el elemento pertinente | Returning to ALIGN or reopening the relevant element | Aprendizaje reabre cualquier fase pertinente, no solo reinicio lineal; nuevo ciclo cuando corresponda. |

### Bloque V — Desarrollar la capacidad de construir valor / Developing value construction capability

#### Capítulo 17 — CCV, IVS y desarrollo de la capacidad de construir valor / CCV, IVS and the Development of Value Capability

**Objetivo global:** OA-II-12 + OA-II-13 transversal. **Anclajes primarios:** —.  
**Autoridad:** Lifecycle §§2,8,12; identidad; CH02,CH04–06. **Referencias complementarias candidatas:** 007,012–013,024,029–030 como antecedentes acotados; fuentes específicas por investigar.  
**Actividad final propuesta:** Diseñar una evaluación contextual de renovación de capacidades con evidencias, límites y criterios de revisión; no calcular IVS. Salida: propuesta de aprendizaje y desarrollo de capacidad.  
**Caso TV-CASE-001:** Reflexión sobre indicios de capacidades, no métricas de clínica validadas.

| Apartado | Título ES | Title EN | Alcance didáctico común |
|---|---|---|---|
| 17.1 | Capacidad de Construcción de Valor: el concepto CCV | Capability to construct value: the CCV concept | Capacidad objetivo de construir valor repetidamente y renovar capacidades; no confundir con cantidad de valor producido. |
| 17.2 | Desarrollar, integrar, amplificar y renovar capacidades | Developing, integrating, amplifying and renewing capabilities | Conocimiento, relaciones, acción, aprendizaje y condiciones; fundamentos TGCV y complementarios separados. |
| 17.3 | Capacidades individuales y capacidad del sistema | Individual capabilities and system-level capability | Interdependencia, coordinación y perspectivas; no suma de aptitudes individuales. |
| 17.4 | Indicios observables del desarrollo de capacidades | Observable indications of capability development | Cambios en comprensión, decisiones, adopción, prácticas y aprendizaje contextual; evidencia no equivale a medida validada. |
| 17.5 | El IVS propuesto: finalidad y límites actuales | The proposed IVS: purpose and current limitations | Índice de Valor Sistémico como línea exploratoria y divergencias de dimensiones; no KPI ni requisito. |
| 17.6 | Por qué no presuponer una puntuación o escala de madurez canónica | Why no canonical score or maturity scale should be assumed prematurely | Divergencias de escalas, falta de fórmula, anclajes y validación; no ranking ni comparación universal. |
| 17.7 | Diseñar una evaluación adecuada al caso | Designing case-appropriate evaluation | Criterios, fuentes, temporalidad, evidencias, sesgos y límites de comparación; TR06-17 aplicación; no crear IVS. |
| 17.8 | De la medición al aprendizaje, no a la clasificación por sí misma | From measurement to learning—not ranking for its own sake | Renovación y revisión de criterios/capacidades; puente a Parte III, gobernanza y sostenibilidad. |

## 4. Profundidad y organización interna de las unidades de mayor densidad

Los siguientes bloques internos son **propuestas de diseño**, sin renumerar el TOC ni reasignar ninguna transferencia. Los subtítulos definitivos y el mapa de fuentes por pasaje se aprobarán al diseñar cada capítulo.

| Apartado | Subunidades internas ES / EN (provisionales) | Resultado didáctico y límites |
|---|---|---|
| 7.6 | Creación y pérdida / Creation and loss; creación de valor económico conjunto / Joint economic value creation; contribución marginal y negociación / Marginal contribution and bargaining; apropiación y distribución / Capture and distribution | TR06-14. Explicación básica de disposición a pagar, coste de oportunidad, excedente y valor añadido de actores, con ejemplo resuelto de un modelo monetario explícitamente delimitado. Fundamentos de juego cooperativo pertinentes al reparto y sus supuestos, sin universalizar oportunismo, reparto único ni excedente monetario. Formalismo avanzado de coaliciones y soluciones de reparto solo suplemento candidato. Conectar 14.3. |
| 12.5 | Resultado y mecanismo / Outcome and mechanism; teoría del cambio y explicaciones rivales / Theory of change and rival explanations; hipótesis contrastable / Testable hypothesis | TR06-06. Construir un esquema explicativo, explicitar supuestos y qué lo contradiría; no confundir mecanismo propuesto e identificación causal. |
| 12.6 | Mapa de efectos y riesgos / Mapping effects and risks; externalidades / Externalities; medidas de internalización y compensación / Internalisation and compensation measures | TR06-12. Identificar terceros, horizonte y tipo de efecto; considerar prevención, rediseño, mitigación y compensación solo cuando sean admisibles; remitir a restricciones de 14.2 y distribución de 14.3. |
| 13.2 | Fuentes y métodos de observación / Sources and observation methods; experimentos y simulaciones / Experiments and simulations; pregunta causal y contrafactual / Causal question and counterfactual; diseños de contraste, identificación y estimación / Designs, identification and estimation | TR06-07. Distinguir estimación de un efecto de observación o simulación, condiciones de una comparación creíble y límites. Ejemplo simulado de una comparación sesgada por condiciones no equivalentes; no recetar un diseño universal ni enseñar fórmulas sin fuentes suficientes. |
| 13.4 | Trazabilidad de hipótesis / Hypothesis traceability; análisis de contribución / Contribution analysis; triangulación / Triangulation; explicaciones rivales y revisión / Rival explanations and revision | TR06-08. Ejemplo de evidencias convergentes y en desacuerdo; identificar qué se puede sostener y qué se desconoce. No confundir contribución razonada con atribución identificada. |
| 13.9 | Pregunta, contexto y método / Question, context and method; calidad, proporcionalidad y suficiencia / Quality, proportionality and sufficiency; transferencia y generalización / Transfer and generalisation | TR06-17. Cuadro de criterios de elección, comparación de diseños y decisión sobre información faltante; no jerarquía inflexible de evidencias. |
| 14.2 | Admisibilidad: criterios frente a restricciones / Admissibility: criteria versus constraints; optimización, dominancia y Pareto / Optimisation, dominance and Pareto; conflictos locales/globales / Local and global trade-offs; equidad, agregación y compensación / Equity, aggregation and compensation | TR06-09 y 16. Ilustrar dominancia entre opciones y Pareto entre actores como distinciones distintas; identificar frontera respecto al conjunto considerado, mejora local/global y equidad de recursos, oportunidades y resultados. Diferenciar compensación hipotética de real, Kaldor/Hicks, condiciones, transferencias y límites, derechos no compensables. Las fuentes originales y límites de estos métodos deben verificarse; no universalizar un criterio de bienestar ni pesar a todos los actores de una única manera. |
| 14.3 | Encuadre ex ante y comparadores / Ex ante framing and comparators; escenarios y riesgo / Scenarios and risk; comparación multicriterio / Multicriteria comparison; análisis económico e intertemporal / Economic and intertemporal appraisal; distribución y equidad / Distribution and equity; integración y sensibilidad / Integration and sensitivity | TR06-04/10/11/15. Considerar situación de referencia, no intervención, horizonte; incertidumbres y esperanza matemática cuando el modelo lo permita. MCDA: criterios, escalas, ponderación de cambios, comparabilidad y sensibilidad, no suma arbitraria. Análisis económico: oportunidad, costes, beneficios, efectos no monetizables, descuento y sensibilidad, no monetización obligatoria. Matrices desagregadas por actor/lugar/horizonte; ponderaciones de bienestar, utilidad marginal, equivalencia de ingresos, transferencias y resultados ponderados/no ponderados como métodos sectoriales con supuestos y límites, no fórmula VALUE. Ejemplo integrado donde una alternativa domina otra, otra implica compromiso, hay restricción no compensable y la conclusión depende de evidencia o ponderación. A6 deja constancia de razones, disensos e incertidumbre: no se obtiene necesariamente ranking total ni autorización. |
| 15.6 | Línea base y plan de seguimiento / Baseline and monitoring plan; entrega, adopción y beneficios / Delivery, adoption and benefits; desviaciones y cambio / Deviations and change | TR06-05. Tabla de indicadores, responsables, valores objetivo, fuentes, horizontes y revisión, beneficios previstos/emergentes. Seguimiento no prueba atribución. |
| 16.3 | Clasificación temporal y causal de efectos / Temporal and causal classification of effects; no observación, efectos indirectos y diferidos / Non-observation, indirect and delayed effects; efectos no intencionados/no anticipados / Unintended and unanticipated effects; seguimiento y retorno / Monitoring and feedback | TR06-13. Distinguir categorías que pueden coexistir, evidencia requerida, horizontes, afectados y rediseño. No convertir ausencia de dato en cero ni deducir causa. |

Las herramientas especializadas que requieran profundidad adicional (formalismo de juegos cooperativos y soluciones de reparto, identificaciones causales avanzadas, algoritmos MCDA, bienestar y ponderación distributiva, fórmulas sectoriales de evaluación económica) son **candidatos** a suplementos, no transferencias cerradas ni recursos ya producidos. El libro debe dar comprensión, procedimiento proporcional y ejemplo interpretable. El diseño de cada capítulo precisará la frontera y solo enlazará recursos realmente existentes o identificados como pendientes. El ejemplo de comparación de 14.3 será didáctico, sintético o ficticio con supuestos explícitos, no una recomendación real ni un resultado de CLINIC-001.

## 5. Matriz de transferencias — preservación explícita de obligaciones

| Unidad | Destino primario inalterado | Enlaces secundarios y refinamientos | Fuentes de inventario | Disposición de diseño |
|---|---|---|---|---|
| TR06-01 | 9.4 | 7.1, 7.7; 12.2, 14.2 y 16.1 como uso | 021–024 | Criterios e indicadores, operacionalización y revisión; no universalizar medidas. |
| TR06-02 | 9.3 | 9.4–5, 11.3–4 | 023,026,027 | Actores, beneficiarios, afectados, evaluadores y horizonte; saliencia ≠ norma. |
| TR06-03 | 10.4 | 7.2, 12.5, 14.3 | 024,025,028 | Disponibilidad, opción, incertidumbre y doble cómputo; supuestos económicos. |
| TR06-04 | 14.3 | 12.5, 13.7, 14.4–5 | 028 | Ex ante, escenarios, estimaciones, riesgo, probabilidad y esperanza cuando justificadas. |
| TR06-05 | 15.6 | 12.5, 15.7–9, 16.1–3 | 029,030 | Línea base, indicador, responsable, seguimiento, beneficios emergentes vs atribución. |
| TR06-06 | 12.5 | 12.6–8, 13.4, 16.4 | 030–033 | Teoría del cambio, mecanismos, hipótesis rivales y condiciones de contraste. |
| TR06-07 | 13.2 | 13.7, 16.4, CH18 | 030–032 | Contrafactual, diseños de comparación, identificación, estimación, supuestos, límites. |
| TR06-08 | 13.4 | 13.5, 16.4, CH18 | 030,033 | Contribución, triangulación y explicaciones alternativas. |
| TR06-09 | 14.2 | 12.3, 12.7, 14.3 | 007,009,028 | Optimización acotada, dominancia, Pareto, frontera y compromisos local/global. |
| TR06-10 | 14.3 | 9.4, 14.2, 14.4–5 | 009,028 | MCDA, ponderación, comparabilidad y sensibilidad. |
| TR06-11 | 14.3 | 7.7, 14.4–5 | 028 | Costes/beneficios monetizables y no monetizables, oportunidad, descuento y horizonte; no tasa universal. |
| TR06-12 | 12.6 | 14.2–3 | 028,034 | Externalidades, internalización y compensación como opciones, sin inferir compensabilidad. |
| TR06-13 | 16.3 | 11.5, 12.6, 15.7 | 007,023,030,035 | Efectos indirectos, diferidos, no intencionados/no anticipados y feedback. |
| TR06-14 | 7.6 | 14.3 (aplicación del refinamiento explícito) | 036 | Disposición a pagar, coste de oportunidad, excedente, valor añadido marginal, negociación y apropiación; juego cooperativo acotado. |
| TR06-15 | 14.3 | 9.3–4, 12.5–6, 13.3, 16.2 | 023,027,028,030 | Matrices de costes, beneficios y riesgos por grupo/lugar/horizonte; desagregación y seguimiento proporcional. |
| TR06-16 | 14.2 | 7.1, 7.6–7, 9.4, 14.3–5 | 024,028,037,038 | Equidad, igualdad, comparabilidad, agregación, utilidad marginal/ponderación, transferencias, compensaciones y restricciones no compensables. |
| TR06-17 | 13.9 | 14.5, 16.4, 17.7 | 023,030–033 | Elección de métodos según pregunta, evidencia y alcance; límites de generalización. |

Esta matriz es un índice de comprobación, no sustituye el [registro completo](TV_CH_06_PART_II_TRANSFER_REGISTER_v0.1.md): las procedencias E/C, refinamientos explícitos, enlaces secundarios y notas históricas se conservan íntegramente. Los 17/17 destinos primarios coinciden con la aprobación del 2026-12-11. Seis unidades tienen función canónica con métodos complementarios (01,02,05,06,13,17); las otras once son conocimiento complementario. Todas permanecen **abiertas** para desarrollo, revisión y verificación; estar cubiertas en el índice no constituye cumplimiento editorial definitivo.

## 6. Cobertura didáctica y continuidad

| Objetivo | Anclaje de diseño |
|---|---|
| OA-II-01 — construcción contextual y deliberada | 7.1–7.8, ejercicio de perspectivas y distribución. |
| OA-II-02 — arquitectura y límites VALUE | 8.1–8.9, identificación de componentes, roles y retornos. |
| OA-II-03 — intención de valor | 9.2–9.8, A1/G0. |
| OA-II-04 — oportunidades sin presuponer soluciones | 10.1–10.8, A2/G1. |
| OA-II-05 — representación compartida y trazable | 11.2–11.10, A3/G2. |
| OA-II-06 — alternativas e hipótesis contrastables | 12.3–12.11, A4 y propuesta A7/G3. |
| OA-II-07 — evidencias proporcionadas | 13.1–13.10, A5 transversal. |
| OA-II-08 — comparar alternativas y compromisos | 14.1–14.5, métodos acotados, A6. |
| OA-II-09 — decisiones justificadas y autorización | 14.6–14.11, A6/G4 y decisión explícita de ejecución. |
| OA-II-10 — realizar acciones autorizadas y adopción | 15.1–15.9, A7/G5 solo cuando autorizado. |
| OA-II-11 — resultados, atribución y aprendizaje | 16.1–16.9, A8/G6 y retornos. |
| OA-II-12 — capacidad de construcción de valor | 17.1–17.8, evaluación contextual, IVS exploratorio. |
| OA-II-13 — aplicación integrada, iterativa y adaptada | 8.4–8.6; 9.9, 10.9, 11.10, 12.11, 13.9, 14.11, 15.8, 16.8–9, 17.7–8; caso integral, ejercicios y síntesis. |

Los siete ejes se preservan con la intensidad cualitativa aprobada por bloque (3 central, 2 relevante). La siguiente tabla explicita **anclajes ilustrativos**, no reemplaza la matriz transversal ni los convierte en nueva métrica.

| Eje | I (7–8) | II (9–11) | III (12–14) | IV (15–16) | V (17) |
|---|---|---|---|---|---|
| Perspectiva sistémica | 3 · 7.3–4, 8.2 | 3 · 9.5, 11.2–9 | 3 · 12.4, 12.7, 14.2 | 2 · 15.3–4, 16.6 | 3 · 17.2–3 |
| Construcción de valor | 3 · 7.1–7 | 3 · 9.4, 10.4 | 3 · 12.5–6, 14.2–3 | 3 · 15.6–9, 16.1–3 | 3 · 17.1–4 |
| Conocimiento y evidencia | 2 · 7.7, 8.3–4 | 3 · 10.5, 11.3–4,8 | 3 · 12.8, 13.1–10, 14.5 | 3 · 15.6–8, 16.4–7 | 2 · 17.4,7 |
| Incertidumbre y causalidad | 2 · 7.2, 8.3,6 | 2 · 9.5, 10.4–5, 11.8 | 3 · 12.5–8, 13.2,4,7,9, 14.3,5 | 3 · 15.7–9, 16.3–4 | 2 · 17.4,6–7 |
| Actores y responsabilidades | 2 · 7.1,4,6, 8.7 | 3 · 9.3,6, 10.3, 11.3–4 | 3 · 12.5–6, 14.1–3,9–10 | 3 · 15.1,3,5–6, 16.2,8 | 2 · 17.3,7 |
| Capacidades y aprendizaje | 2 · 7.3,5, 8.5 | 3 · 10.4–5, 11.3,7–8 | 2 · 12.4,8, 13.9, 14.6 | 3 · 15.3,5, 16.5–9 | 3 · 17.1–8 |
| Trazabilidad e iteración | 2 · 8.4–6 | 3 · 9.7–9, 10.7–9, 11.9–10 | 3 · 12.9–11, 13.4,8, 14.7–11 | 3 · 15.2,6,8, 16.7–9 | 2 · 17.7–8 |

Los cinco hilos narrativos aprobados permanecen explícitos: **valor contextual/distribución** 6→7→9→12→14→16; **posibilidades/condiciones/trayectorias** 1–5→10–12→15→16–17; **evidencia/incertidumbre** 6→todas→13 como integración transversal; **decisión/responsabilidad** 8–9→12–13→14→15→16; **aprendizaje/capacidad** 2,4,5→11–12→15–16→17. Los retornos se presentan como posibles, no obligatorios, y no sustituyen las puertas.

### Matriz operativa de funciones canónicas

| Ubicación | Registro | Puerta y salvaguarda |
|---|---|---|
| 9 ALIGN | A1 Value Intent | G0, entrada y gobernanza; A1 único revisable. |
| 10 SENSE | A2 Value Opportunity Brief | G1, oportunidad entendible, no solución. |
| 11 CONNECT | A3 Value System Model | G2, modelo proporcionado y evolutivo, un modelo con vistas. |
| 12 DESIGN | A4 Value Hypothesis & Options Record; A7 Value Blueprint & Delivery Plan (diseño) | G3, contrastabilidad; no ejecución por diseño. |
| Transversal, integración didáctica 13 | A5 Evidence Record | No puerta ni fase adicional; se utiliza en todas las fases. |
| 14 DECIDE | A6 Value Decision Record | G4, decisión justificada; selección, diseño, preparación y ejecución son distintos. |
| 15 ACT | A7 Value Blueprint & Delivery Plan (ejecución) | G5, ejecución registrada y evaluable; solo dentro de autorización expresa de autoridad competente. |
| 16 LEARN | A8 Value Learning Record | G6, aprendizaje y siguiente decisión; posibles retornos. |
| 17 CCV / IVS | Capacidad objetivo y línea exploratoria | Fuera del flujo obligatorio; no nuevo artefacto, escala o puntuación. |

Cada capítulo remite a la ficha maestra, sin crear artefactos paralelos ni duplicar el registro. A5 no es una etapa entre A4 y A6; se utiliza antes, durante y después. Se distinguen versión, estado, responsable, fecha y procedencia, hipótesis, evidencia, decisión, ejecución autorizada y aprendizaje.

## 7. Parte II — síntesis y reflexión (propuesta de alcance)

Conservar la síntesis prevista por el TOC: ciclo y puertas; los ocho registros y sus relaciones; roles y elección de la siguiente actuación; enlaces a caso y plantillas. Enriquecerla con: ejercicio integrador de transferencia a otro sistema distinto de la clínica; preguntas que obliguen a justificar encuadre, método, criterios, evidencia, decisión y límites; reflexión sobre detenerse, reformular, aprender y renovar capacidades; puente a Parte III. El diseño exacto, preguntas, soluciones, ilustraciones y textos se aprobarán tras redactar y revisar los capítulos 7–17. No se afirma que el caso CLINIC-001 se haya ejecutado ni que sus resultados sean evidencia empírica.

## 8. Fronteras con Partes I y III

- Parte I: se enlazan conceptos ya definidos (capítulos 1–6 y glosario). 7.1–7.7 desarrollan construcción y evaluación deliberadas, no reenseñan el estatuto de TGCV ni afirman que accesibilidad, alcanzabilidad, trayectorias, resultados y valor se impliquen automáticamente. Los contenidos transferidos conservan los límites del capítulo 6.
- Parte II: se enseña la aplicación de VALUE y técnicas complementarias asociadas a preguntas, fases y decisiones concretas. Cap.13 trabaja selección de métodos, contraste y evidencia; 14 evaluación prospectiva y decisión; 15 seguimiento; 16 evaluación retrospectiva y aprendizaje; 17 renovación de capacidades.
- Parte III, en especial cap.18: mantiene la visión transversal de evaluación, distinción resultado/impacto/valor, calidad de reporte, atribución, efectos temporales y distributivos y límites. Remitirá a procedimientos ya explicados en 13–16, evitando repetirlos. La arquitectura aprobada de Parte III permanece intacta. Capítulos de gobernanza, evolución y ValueLabOS no se anticipan como manuales operativos.

## 9. Control de aceptación y limitaciones

| Control | Resultado de diseño |
|---|---|
| Identidades y numeración de capítulos | 11/11, 7–17 sin cambios. |
| Apartados numerados | 103/103, identidades preservadas; 20 títulos EN precisados (83 intactos), 103 títulos ES propuestos y alcance compartido. |
| Transferencias | 17/17 destinos primarios mantenidos y todos presentes; unidades abiertas, registro original íntegro. |
| Programación y continuidad | 5 bloques, 13 objetivos, 7 ejes, 5 hilos; OA-II-13 integrador, caso único TV-CASE-001. |
| Autoridad VALUE | 5/5 blobs iguales a paso 5; arquitectura y límites conservados, sin cambios a fuentes rectoras. |
| Profundidad | Desarrollo interno explícito de 7.6, 12.5–6, 13.2/4/9, 14.2–3, 15.6, 16.3; actividades de aplicación propuestas 11/11 capítulos. |
| Evidencia | Cobertura y alcance documental, no verificación pasaje por pasaje ni validación de métodos. Permanecen fuentes pendientes, incluyendo TV-REF-031–033 y originales sobre compensación; guía MCDA candidata no incorporada sin aprobación. |
| Repositorio y publicación | Solo documento de propuesta; los documentos maestros, Core, VALUE, manuscritos, registro de contenido, web y main quedan intactos hasta decisión posterior. No hay capítulos nuevos. |

## 10. Decisión solicitada

Aprobar: (1) mantener los capítulos 7–17 y los 103 identificadores de apartados; (2) los refinamientos de títulos ES/EN y alcance de cada apartado; (3) la organización interna y profundidad señaladas, en particular 14.2–3; (4) las matrices de continuidad y destino y la separación respecto a Parte III. Tras aprobación se persistirá en el TOC maestro y los documentos rectores, sin cerrar transferencias. El paso 7 será preparación del desarrollo editorial: mapa de fuentes y términos por apartado, objetivos y diseño didáctico de CH07, incluyendo ejemplos e ilustraciones justificadas, antes de autorizar su redacción bilingüe. Ningún manuscrito ni nuevo término canónico se aprueba mediante esta propuesta.

## 11. Aprobación de Dirección e integración — 2026-12-27

Dirección respondió «Sí» a la solicitud expresa de aprobación de la estabilización, refinamiento de contenidos y profundidad didáctica del dictamen v0.1, commit `79e623dd6df568637d569cbe5f5d49f425354b2e`. Se aprueban los capítulos 7–17, 103 apartados numerados, los 20 encabezados EN refinados y todos los títulos ES correspondientes, el alcance compartido y la organización interna, las matrices de continuidad y destino y la separación respecto a Partes I y III. Las §§1–10 conservan la evidencia y formulación de la propuesta sometida a aprobación.

Integración: el TOC maestro v1.5 actualiza las 20 denominaciones EN in situ y enlaza este registro como autoridad de títulos ES/EN y alcance, sin duplicar la matriz completa. La arquitectura maestra v2.8 y el modelo editorial v0.28 registran el acuerdo; el registro de transferencias v0.11 conserva las 17 obligaciones abiertas; la programación conceptual v0.2 referencia el diseño aprobado. Comprobaciones de candidato: 103/103 IDs en orden, 20 títulos EN refinados y 83 exactos, los 17 destinos primarios coinciden con la matriz y están presentes, y la estructura numerada de las demás partes permanece intacta. Se preservan alcance, fuentes y límites; no se dan por comprobados los pasajes específicos ni autorizan manuscritos, nuevos términos canónicos, publicación o cambios a VALUE/Core. Tras la verificación remota, se cerrará el paso 6 y se abrirá el paso 7: preparar el mapa de fuentes y términos, objetivos y diseño didáctico de CH07 antes de su redacción bilingüe.

## 12. Cierre del paso 6 — 2026-12-27

Commit de integración `ba3d84ea5484edcf2d4d5dcd12ce8246a8ae2454`: GitHub confirma exactamente los seis documentos previstos modificados (1 commit por delante, 0 por detrás del candidato aprobado). Relectura remota de la rama editorial: 6/6 contenidos idénticos y 6/6 SHA de blob coincidentes con el candidato. Comprobaciones de estructura: 103/103 IDs en orden, 20/20 refinamientos EN exactos, 83/83 títulos EN restantes intactos; 17/17 destinos de transferencia preservados y existentes. Integración y aprobación editorial verificadas; paso 6 CERRADO. Ninguna transferencia se cierra; verificación de fuentes por apartado, diseño didáctico y posterior aprobación de manuscritos continúan siendo puertas separadas. Siguiente: paso 7, preparación editorial del capítulo 7.
