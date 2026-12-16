# PT2.3-B · Corpus editorial bilingüe v0.1

Candidato para revisión, no publicación. Corte científico d717c36831c7a203ec7cdc15c79bc23351f36e63. Referencias según PT2.3-SOURCES v0.3. Rutas propuestas; enlaces internos se activarán solo tras integración. Ilustraciones y auditoría transversal pendientes.

# vision

## ES — Visión y posicionamiento

¿Cómo cambian las posibilidades de transformación de un sistema? TGCV investiga cómo el estado y las condiciones de un sistema configuran sus posibilidades futuras, cómo estas evolucionan y cuándo contribuyen a trayectorias y valor. El programa integra pensamiento sistémico, ingeniería de sistemas, inteligencia transformacional y construcción de valor como perspectivas de investigación. Su contribución candidata es una arquitectura analítica de traducción transversal, no la invención aislada del espacio de transformación. La investigación comparativa ha identificado antecedentes próximos y redundancias locales; el protocolo D-OPS-23 preserva las semánticas propias de cada dominio.

## Un programa con resultados acumulados
La dinámica estructural ha sido observada en Rust; la reconstrucción operacional se ha desarrollado en varios dominios. C09 acredita soporte causal empírico delimitado sobre trayectorias y C10 soporte causal sintético delimitado sobre V_CONT. Estos avances permiten formular nuevas preguntas de replicación, predicción y transferencia sin reabrir los resultados consolidados.

## Qué buscamos
Identificar accesibilidad sin circularidad, distinguir su dinámica de Reach y trayectoria, evaluar la contribución a valor y contrastar la utilidad y no redundancia de la traducción transversal. El programa es falsable: los límites y resultados negativos también constituyen conocimiento.

## EN — Vision and positioning

How do a system’s transformation possibilities change? TGCV investigates how system state and conditions shape future possibilities, how these evolve and when they contribute to trajectories and value. The programme brings together systems thinking, systems engineering, transformational intelligence and value construction as research perspectives. Its candidate contribution is a transversal analytical translation architecture, not the isolated invention of transformation space. Comparative research has identified close precedents and local redundancy; the D-OPS-23 protocol preserves domain-native semantics.

## A programme with accumulated results
Structural dynamics have been observed in Rust, and operational reconstruction has been developed across several domains. C09 establishes bounded empirical causal support for trajectories and C10 bounded synthetic causal support for V_CONT. These advances enable new questions about replication, prediction and transfer without reopening consolidated results.

## What we seek
Identify accessibility without circularity, distinguish its dynamics from Reach and trajectory, assess its contribution to value, and test the usefulness and non-redundancy of transversal translation. The programme is falsifiable: boundaries and negative findings also constitute knowledge.

Fuentes / Sources: VP v0.4; RP v0.3

---

# concept-core

## ES — Concepto y Core

## Una ontología mínima
El Core ontológico es S. TR-131 establece que T_acc no es ontológicamente independiente de S, aunque resulta indispensable para analizar cambios de accesibilidad. La interacción I puede explicar cambios de estado y contexto, pero no es un primitivo.

T_acc,t = {τ ∈ Uτ | Pτ(S_t,C_t,L)=1}. Uτ es el universo candidato, Pτ el predicado de accesibilidad, C el contexto y L las restricciones y recursos. ΔT_acc expresa cambios de pertenencia o estructura, no solo cardinalidad.

## Capas distintas
Mecanismo → cambio de (S,C) → ΔT_acc → ΔReach → ΔTrajectory → Outcome → Value. Esta cadena organiza el análisis; no demuestra causalidad de cada eslabón. C09 y C10 acreditan contribuciones causales distintas. Accesibilidad no equivale a ejecución; Reach no equivale a trayectoria; resultado no equivale a valor.

## Operacionalización
No se exige universalmente enumerar todas las alternativas ex ante. Se requiere una transformación candidata explícita, condiciones de decisión congeladas, regla independiente del resultado y transición reconstruible. La transición arquitectónica sigue bajo evaluación; el Core permanece intacto.

## EN — Concept and Core

## A minimal ontology
The ontological Core is S. TR-131 establishes that T_acc is not ontologically independent of S, although it is indispensable for analysing accessibility changes. Interaction I may explain changes in state and context but is not a primitive.

T_acc,t = {τ ∈ Uτ | Pτ(S_t,C_t,L)=1}. Uτ is the candidate universe, Pτ the accessibility predicate, C the context and L constraints and resources. ΔT_acc expresses changes in membership or structure, not merely cardinality.

## Distinct layers
Mechanism → change in (S,C) → ΔT_acc → ΔReach → ΔTrajectory → Outcome → Value. This chain organizes analysis; it does not demonstrate causality for every link. C09 and C10 establish distinct causal contributions. Accessibility is not execution; Reach is not trajectory; outcome is not value.

## Operationalization
Exhaustive ex-ante enumeration of alternatives is not universally required. An explicit candidate transformation, frozen decision conditions, outcome-independent rule and reconstructable transition are required. The architectural transition remains under evaluation; the Core is unchanged.

Fuentes / Sources: TCP v0.5; ARM v0.3

---

# evidence-open-questions

## ES — Evidencias y preguntas abiertas

## Dinámica y reconstrucción
Rust analizó 516.061 pares temporales adyacentes: 438.203 no persistentes (84,91%). ND-1 (159.921) y ND-2 (278.282) distinguen cambios de accesibilidad sin y con cambios de Reach potencial H=1; ND-4 (266.201) muestra que igual cardinalidad no implica identidad. SWIM, VisitAll, PRISM y VIATRA aportan reconstrucción e instrumentación delimitadas, no superioridad general.

## Dos avances causales
C09 — PASS, soporte causal empírico delimitado. KGFS D5-A identifica una contribución de la apertura temprana aleatorizada de sucursales a trayectorias posteriores; auditoría 74/74 archivos longitudinales.

C10 — PASS, soporte causal sintético delimitado. C10-S Direct Z_T evalúa una intervención estructural directa sobre V_CONT (continuidad de admisión). Calibración: 6.400 asignaciones. Confirmación: nueve celdas, 20 mundos por celda, 744 unidades y 186 clústeres por mundo, diez asignaciones por mundo; 1.800 registros primarios y replay exacto no agrupado. P1-F: +17,6013 puntos porcentuales, intervalo simultáneo condicional 95% [14,0434; 21,1591]. Tres celdas positivas, dos adversas, cuatro inciertas. Atribución condicionada a contraste efectivo, condiciones pre-Z comunes, exclusión de vías alternativas no resueltas, aislamiento de interferencia y medición S3 completa. El mecanismo favorable está estipulado; la inferencia se limita al banco sintético. No garantiza valor positivo.

## Aprender de los límites
VSL distingue Outcome y Value; mayor accesibilidad puede coexistir con valor inalterado. C10C-002 registra un resultado negativo intervención→accesibilidad; C10C-001/003 límites de identificación; C10C-004 reconstrucción operacional. NEXT2 no confirma el contraste primario; TI-001 conserva evidencia acotada sin validación general de TI. Las prioridades son replicación C09, extensión empírica y prueba predictiva separada C10, transversalidad, comparación y originalidad.

## EN — Evidence and open questions

## Dynamics and reconstruction
Rust analysed 516,061 adjacent temporal pairs: 438,203 nonpersistent (84.91%). ND-1 (159,921) and ND-2 (278,282) distinguish accessibility changes without and with changes in H=1 potential Reach; ND-4 (266,201) shows that equal cardinality does not imply identity. SWIM, VisitAll, PRISM and VIATRA provide bounded reconstruction and instrumentation, not general superiority.

## Two causal advances
C09 — PASS, bounded empirical causal support. KGFS D5-A identifies a contribution of randomized early branch opening to subsequent trajectories; 74/74 longitudinal files audited.

C10 — PASS, bounded synthetic causal support. C10-S Direct Z_T evaluates a direct structural intervention on V_CONT (continuity of admission). Calibration: 6,400 assignments. Confirmation: nine cells, 20 worlds per cell, 744 units and 186 clusters per world, ten assignments per world; 1,800 primary records and exact replay, not pooled. P1-F: +17.6013 percentage points, simultaneous conditional 95% interval [14.0434, 21.1591]. Three positive cells, two adverse, four uncertain. Attribution is conditional on effective contrast, common pre-Z conditions, exclusion of unresolved alternative pathways, interference isolation and complete S3 measurement. The favorable mechanism is stipulated; inference is limited to the synthetic bank. Positive value is not guaranteed.

## Learning from boundaries
VSL distinguishes Outcome and Value; increased accessibility can coexist with unchanged value. C10C-002 records a negative intervention→accessibility result; C10C-001/003 identification limits; C10C-004 operational reconstruction. NEXT2 does not confirm the primary contrast; TI-001 retains bounded evidence without general TI validation. Priorities are C09 replication, empirical extension and separate predictive testing of C10, transversality, comparison and originality.

Fuentes / Sources: ARM v0.3; RP v0.3; Matrix v1.51

---

# impact-transfer

## ES — Impacto y transferencia

## Del conocimiento a la aplicación
La interfaz RII distingue madurez científica, técnica, preparación para transferencia e impacto realizado. Los resultados causales C09 y C10 son puntos de partida científicos distintos. La instrumentación reproducible y la recuperación funcional IT-G1 permiten explorar patrones técnicos; no acreditan beneficio industrial general.

## Una progresión medible
Pregunta → evidencia → interpretación delimitada → replicación → método reutilizable → maduración técnica → hipótesis de aplicación → demostrador controlado → efecto medido → transferencia → valor demostrado. Cada transición requiere evidencia propia. El programa se encuentra principalmente en investigación, con transferencia exploratoria.

## Colaboración
Las vías potenciales incluyen colaboración académica, doctorado, programas competitivos, investigación industrial y demostradores. Cada aplicación debe fijar sistema, alternativas, accesibilidad, baseline, controles, resultado, criterio de valor independiente y condiciones de parada. Los niveles R0–R5 son estados internos, no certificaciones. C10 orienta el diseño de endpoints independientes y la comparación de condiciones favorables y adversas, no una promesa de retorno.

## EN — Impact and transfer

## From knowledge to application
The RII interface distinguishes scientific readiness, technical readiness, transfer readiness and realized impact. C09 and C10 are distinct scientific starting points. Reproducible instrumentation and IT-G1 functional recovery enable exploration of technical patterns; they do not establish general industrial benefit.

## Measurable progression
Question → evidence → bounded interpretation → replication → reusable method → technical maturation → application hypothesis → controlled demonstrator → measured effect → transfer → demonstrated value. Each transition requires its own evidence. The programme is primarily research-bound, with exploratory transfer.

## Collaboration
Potential channels include academic collaboration, doctoral research, competitive programmes, industrial research and demonstrators. Each application must define the system, alternatives, accessibility, baseline, controls, outcome, independent value criterion and stop conditions. R0–R5 are internal routing states, not certifications. C10 informs independent endpoint design and comparison of favorable and adverse conditions, not a promise of return.

Fuentes / Sources: RII v0.2

---

# opportunities

## ES — Mapa de oportunidades

## Oportunidades respaldadas por evidencia delimitada
Operaciones cloud: IT-G1 acredita recuperación funcional en un caso AWS, con condiciones habilitantes externas; se conserva como ruta R1 de descubrimiento de casos. Movilidad 5G: IT-NOSD-010 acredita reconstrucción reproducible de un evento y separación downstream; ruta R1, sin mejora de rendimiento demostrada.

## Fronteras que orientan la búsqueda
Fabricación y tooling alternativo: HOLD, accesibilidad de O3 indeterminada. Decisiones reguladas FAA AMOC: HOLD, reconstrucción independiente insuficiente. No se reabren estos casos cerrados.

## Nuevas señales de investigación
Rust orienta monitorización de posibilidades cambiantes; SWIM, PRISM, VIATRA, MT4/MT5 orientan modelado y adaptación; KGFS orienta intervenciones estructurales y trayectorias; VSL/C10-S orientan comparación de alternativas y endpoints de valor; TI-001 orienta investigación de navegación del espacio futuro. Son señales, no nuevas admisiones MOI. Ninguna entrada vigente alcanza R3–R5. La progresión exige hipótesis concreta, evidencia independiente y autorización específica.

## EN — Opportunity map

## Opportunities informed by bounded evidence
Cloud operations: IT-G1 establishes functional recovery in an AWS case with external enabling conditions; retained as an R1 case-discovery route. 5G mobility: IT-NOSD-010 establishes reproducible reconstruction of an event and downstream separation; R1 route, without demonstrated performance improvement.

## Boundaries guiding discovery
Manufacturing and alternative tooling: HOLD, O3 accessibility indeterminate. Regulated FAA AMOC decisions: HOLD, insufficient independent reconstruction. These closed cases are not reopened.

## New research signals
Rust informs monitoring of changing possibilities; SWIM, PRISM, VIATRA and MT4/MT5 inform modelling and adaptation; KGFS informs structural interventions and trajectories; VSL/C10-S inform comparison of alternatives and value endpoints; TI-001 informs research on future-space navigation. These are signals, not new MOI admissions. No current entry reaches R3–R5. Progression requires a concrete hypothesis, independent evidence and specific authorization.

Fuentes / Sources: MOI v0.2; RII v0.2

---

# guide

## ES — Guía de investigación

## Cómo leer el corpus
Comienza por Visión y Concepto; consulta Evidencias para distinguir respaldo estructural, metodológico, experimental y causal. El catálogo de fichas F3 permite profundizar en cada expediente sin duplicar su contenido. Consulta el estado, protocolo, resultados, límites y procedencia de cada ficha.

## Cómo se construye evidencia
Problema → preguntas → evidencia → síntesis → modelo → operacionalización → validación → traducción → transferencia → aprendizaje. Las pruebas fijan unidades, candidatos, reglas de accesibilidad, condiciones temporales, controles y criterios de parada antes de observar resultados. La reproducción independiente y la trazabilidad permiten contrastar los resultados. Los negativos e indeterminados se preservan.

## Líneas del programa
El SIP organiza consolidación científica, dinámica de espacios, aplicabilidad transversal, inteligencia transformacional, Outcome/Value, transferencia, gobernanza del Core y ruta doctoral. C09 y C10 permanecen cerrados en sus niveles alcanzados; sus extensiones requieren diseños nuevos. La evidencia precede a cualquier cambio ontológico. Las fichas y documentos de síntesis deben mantener sus fuentes y niveles de evidencia; ninguna guía autoriza por sí misma ejecución.

## EN — Research guide

## How to read the corpus
Start with Vision and Concept; consult Evidence to distinguish structural, methodological, experimental and causal support. The F3 evidence catalogue enables deeper examination of each record without duplicating its content. Consult the status, protocol, results, boundaries and provenance of each record.

## How evidence is built
Problem → questions → evidence → synthesis → model → operationalization → validation → translation → transfer → learning. Tests freeze units, candidates, accessibility rules, temporal conditions, controls and stop criteria before observing outcomes. Independent reproduction and traceability enable scrutiny. Negative and indeterminate results are preserved.

## Programme lines
The SIP organizes scientific consolidation, transformation-space dynamics, cross-domain applicability, transformational intelligence, Outcome/Value, transfer, Core governance and doctoral pathways. C09 and C10 remain closed at their attained levels; extensions require new designs. Evidence precedes any ontological change. Evidence records and synthesis documents must retain their sources and evidence tiers; no guide itself authorizes execution.

Fuentes / Sources: SIP v0.3; RP v0.3; ARM v0.3
