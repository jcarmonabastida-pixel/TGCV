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
| 3.4 | TV-DIA-001 | 3.3 | Evolución temporal del espacio accesible | Temporal evolution of the accessible space | Dos momentos de evaluación del espacio accesible, con realización opcional, estado sucesor y cambios independientes de las condiciones externas. | Two assessments of the accessible space, with optional realisation, successor state and independently changing external conditions. |
| 3.5 | TV-DIA-071 | 3.4 | Condiciones operativas de accesibilidad | Operational accessibility conditions | Bomba, personal, conocimiento y coordinación; recursos aislados no bastan. | Pump, staff, knowledge and coordination; isolated resources are insufficient. |
| 3.6 | TV-DIA-072 | 3.5 | Condiciones institucionales | Institutional conditions | Conexión vecina, derechos de acceso, autoridad y reglas; disponibilidad física no equivale a permiso. | Neighbouring connection, access rights, authority and rules; physical availability is not permission. |
| 3.7 | TV-DIA-073 | 3.6 | Viabilidad técnica y accesibilidad práctica | Technical feasibility and practical accessibility | Misma solución técnica, condiciones operativas y autorización distintas; no garantía de ejecución. | Same technical solution, different operational and authorisation conditions; no execution guarantee. |
| 3.8 | TV-DIA-074 | 3.7 | Dinámica del espacio accesible | Accessible-space dynamics | Expansión, contracción, reconfiguración y sustitución; dimensiones no excluyentes. | Expansion, contraction, reconfiguration and substitution; non-exclusive dimensions. |
| 3.9 | TV-DIA-075 | 3.8 | Comparación de composición y cardinalidad | Comparing composition and cardinality | ABCD→CDEF; P=2 G=2 Q=2 R=4 D=0; R no es tasa. | ABCD→CDEF; P=2 G=2 Q=2 R=4 D=0; R is not a rate. |
| 3.10 | TV-DIA-076 | 3.8 | Espacio accesible y alcance potencial | Accessible space and potential reach | A y B llevan a X e Y; C adicional lleva a X; alcance a un paso invariable. | A and B lead to X and Y; added C leads to X; one-step reach unchanged. |
| 3.11 | TV-DIA-077 | 3.9 | Accesibilidad, realización, trayectoria, resultado y valor | Accessibility, realisation, trajectory, outcome and value | Cinco niveles separados, vínculos condicionados, no cadena causal necesaria. | Five separate levels, conditional links, no necessary causal chain. |
| 3.12 | TV-DIA-078 | 3.10 | Escenario de la red de suministro | Water supply network scenario | Esquema de rutas principal y alternativa, válvulas, red vecina sin conexión, bomba móvil y depósito aislado; anotaciones de condiciones en t₀ y t₁. | Schematic of main and alternative routes, valves, unconnected neighbouring network, mobile pump and isolated tank; condition annotations at t₀ and t₁. |

## Production and acceptance
Follow illustration-validation/PROCEDURE.md and established CH02 design. Native SVG ES/EN, IBM Plex Sans, common TGCV palette, white background, redundant non-colour encoding, accessible title/desc, readable at 1440 px, no clipped text or overlapping connectors. Use fictional examples explicitly; no invented empirical findings. Figure 3.4 retains both original Mermaid sources unchanged and displays only enriched SVG. Show optional realisation and independently changing conditions, no necessary removal or addition of identities. Figure 3.12 must not reveal solution. Exact paragraph anchors, final captions/alt text, render inspection and registry integration remain to be verified before acceptance. No main changes or publication.

## Verified insertion anchors

Insert immediately before the unique paragraph/list opening below, except 3.1, 3.3, 3.4, 3.5, 3.6 and 3.7 which go immediately after the complete anchored paragraph. Figure 3.12 goes after the scenario table and before tasks. Anchors checked once in each manuscript at ES 0.27 / EN 1.9. Preserve order and no duplicated figures.

| Figure | ES unique anchor | EN unique anchor |
|---|---|---|
| 3.1 | El propósito de este paso | The purpose of this step |
| 3.2 | El predicado debe establecerse | The predicate must be specified |
| 3.3 | El predicado expresa una condición binaria | The predicate expresses a binary |
| 3.4 | Esta secuencia representa | This sequence provides |
| 3.5 | Estas dimensiones se relacionan | These dimensions are related |
| 3.6 | La accesibilidad se determina para una transformación concreta | Accessibility is assessed for a specific transformation |
| 3.7 | La distinción puede resumirse así | The distinction can be summarised as follows |
| 3.8 | En ocasiones se habla de **posibilidades latentes** | The term **latent possibilities** |
| 3.9 | Cuando las transformaciones pueden identificarse de forma consistente entre dos momentos | Where transformations can be identified consistently across two points |
| 3.10 | La comparación entre dominios exige | Cross-domain comparison requires |
| 3.11 | Ningún nivel debe definirse retrospectivamente | No level should be defined retrospectively |
| 3.12 | 1. Delimita el universo candidato | 1. Delimit the candidate universe |

Caption and alt columns above constitute production wording; translate no identifiers or equations. For 3.4 preserve original Mermaid source topology and explicitly distinguish external changes and optional realisation. For 3.10 use solid accessible transition arrows, not execution arrows. For 3.12 show conditions only, no classifications. Final rendered visual and editorial acceptance remain pending.

The [CH03 integration record](illustration-validation/TV-ILLUSTRATION-CH03-INTEGRATION-001.md) documents the implemented placements, R01–R03 verification and preserved Mermaid sources.
