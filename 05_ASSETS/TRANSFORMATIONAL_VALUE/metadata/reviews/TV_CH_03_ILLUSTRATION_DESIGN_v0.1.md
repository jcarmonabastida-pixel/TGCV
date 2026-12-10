# TV-CH-03 — Detailed illustration design

Date: 2026-12-10
Baseline: 06413614162aceb70bdcbae3e1325fba3acf055e (ES 0.27 / EN 1.9)
Status: detailed specification candidate; conceptual programme owner-approved; production pending.

Registry and complete Git tree checked: TV-DIA-001–067 occupied; 068–078 free at baseline. Proposed allocation, not canonical registry reservation; repeat collision check before production. Existing TV-DIA-001 source pair preserved byte-for-byte.

| Figure | ID | Section | Caption ES | Caption EN | Composition / alt ES | Composition / alt EN |
|---|---|---|---|---|---|---|
| 3.1 | TV-DIA-068 | 3.1 | Catálogo de acciones y universo candidato | Action catalogue and candidate universe | Acciones de válvula y bombeo frente a cambios de configuración; no equivalencia uno a uno. | Valve and pumping actions versus configuration changes; no one-to-one equivalence. |
| 3.2 | TV-DIA-069 | 3.2 | Universo candidato y espacio accesible | Candidate universe and accessible space | A–C accesibles, D–F no accesibles, condiciones completamente determinadas. | A–C accessible, D–F inaccessible, fully determined conditions. |
| 3.3 | TV-DIA-070 | 3.2 | Condición y evidencia | Condition and evidence | Predicado 0/1 separado de evaluación accesible/no accesible/indeterminada. | Binary predicate separate from accessible/inaccessible/undetermined assessment. |
| 3.4 | TV-DIA-001 | 3.3 | Evolución temporal del espacio accesible | Temporal evolution of the accessible space | Dos momentos, realización opcional, estado sucesor y condiciones cambiantes independientes; conservar Mermaid ES/EN. | Two moments, optional realisation, successor state and independently changing conditions; preserve ES/EN Mermaid. |
| 3.5 | TV-DIA-071 | 3.4 | Condiciones operativas de accesibilidad | Operational accessibility conditions | Bomba, personal, conocimiento y coordinación; recursos aislados no bastan. | Pump, staff, knowledge and coordination; isolated resources are insufficient. |
| 3.6 | TV-DIA-072 | 3.5 | Condiciones institucionales | Institutional conditions | Conexión vecina, derechos de acceso, autoridad y reglas; disponibilidad física no equivale a permiso. | Neighbouring connection, access rights, authority and rules; physical availability is not permission. |
| 3.7 | TV-DIA-073 | 3.6 | Viabilidad técnica y accesibilidad práctica | Technical feasibility and practical accessibility | Misma solución técnica, condiciones operativas y autorización distintas; no garantía de ejecución. | Same technical solution, different operational and authorisation conditions; no execution guarantee. |
| 3.8 | TV-DIA-074 | 3.7 | Dinámica del espacio accesible | Accessible-space dynamics | Expansión, contracción, reconfiguración y sustitución; dimensiones no excluyentes. | Expansion, contraction, reconfiguration and substitution; non-exclusive dimensions. |
| 3.9 | TV-DIA-075 | 3.8 | Comparación de composición y cardinalidad | Comparing composition and cardinality | ABCD→CDEF; P=2 G=2 Q=2 R=4 D=0; R no es tasa. | ABCD→CDEF; P=2 G=2 Q=2 R=4 D=0; R is not a rate. |
| 3.10 | TV-DIA-076 | 3.8 | Espacio accesible y alcance potencial | Accessible space and potential reach | A y B llevan a X e Y; C adicional lleva a X; alcance a un paso invariable. | A and B lead to X and Y; added C leads to X; one-step reach unchanged. |
| 3.11 | TV-DIA-077 | 3.9 | Accesibilidad, realización, trayectoria, resultado y valor | Accessibility, realisation, trajectory, outcome and value | Cinco niveles separados, vínculos condicionados, no cadena causal necesaria. | Five separate levels, conditional links, no necessary causal chain. |
| 3.12 | TV-DIA-078 | 3.10 | Escenario de la red de suministro | Water supply network scenario | Cinco alternativas A–E y condiciones t0/t1 del ejercicio; D inicialmente no confirmada; sin solución incrustada. | Five alternatives A–E and t0/t1 exercise conditions; D initially unconfirmed; no embedded solution. |

## Production and acceptance
Follow illustration-validation/PROCEDURE.md and established CH02 design. Native SVG ES/EN, IBM Plex Sans, common TGCV palette, white background, redundant non-colour encoding, accessible title/desc, readable at 1440 px, no clipped text or overlapping connectors. Use fictional examples explicitly; no invented empirical findings. Figure 3.4 retains both original Mermaid sources unchanged and displays only enriched SVG. Show optional realisation and independently changing conditions, no necessary removal or addition of identities. Figure 3.12 must not reveal solution. Exact paragraph anchors, final captions/alt text, render inspection and registry integration remain to be verified before acceptance. No main changes or publication.
