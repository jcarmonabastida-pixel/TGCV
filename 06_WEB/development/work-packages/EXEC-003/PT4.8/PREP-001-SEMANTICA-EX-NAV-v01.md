# PREP-001 — Reconciliación semántica EX/NAV v0.1

Fuentes: PT4.8 TGCV_WEB_DEMONSTRATOR_EXPERIENCE.md @ d837910d8ca9595d716f7463a21eade5b775f054 §§3–20; PT4.5 requisitos.csv @ 91c09bf76f4bb3e22c5a9f7eab196dfce84d2f22; PT4.6 requisitos.csv @ ad159d6110f53ced23496ea4b6d2da856d065b21; PREP-001-QA-CASOS-v01 @ ac814c39bf82cd2e9b8c7d867c58fc79e05c1c29. Contraste individual de intención y cobertura documental; no certificación funcional. Enlaces complementarios acumulativos respecto a matriz original y delta, no sustitución. Criterios siguientes son precisiones propuestas de aceptación.

| ID | PT4.5 | PT4.6 | QA | Aserción observable |
|---|---|---|---|---|
| EX01 | UX01 INT03 | AC04 | Q25 | Entrada permite comprender propósito y elegir caso antes de parámetros |
| EX02 | INT07 INT08 | CT07 | Q03 Q05 Q06 | Intervención editable produce comparación observable y explicación |
| EX03 | INT03 UX04 | AC05 | Q25 Q26 | Cada operación muestra propósito y condiciones antes de ejecutar |
| EX04 | INT08 | AC07 CT09 | Q05 Q06 | Mostrar cambios de accesibilidad y alcanzabilidad por separado |
| EX05 | UX07 INT10 | CT06 CT10 CT13 | Q08 Q11 | Diagnóstico distingue bloqueo, truncamiento e incertidumbre |
| EX06 | UX01 | AC04 ST02 | Q25 Q17 | Esencial ampliado detalle sin mutar dominio |
| EX07 | INT02 UX03 | ST11 ST01 | Q17 | Cambiar modo conserva caso, revisión y selección |
| EX08 | UX02 INT12 | MD01 CT15 | Q13 Q26 | Editar artefacto desde dos instrumentos conserva ID único |
| EX09 | UX05 VM07 VM09 | ARQ02 MD12 MD14 CT14 | Q12 Q15 | Posibilidad calculada, decisión, autorización y valoración separadas |
| EX10 | UX01 INT01 INT04 | AC04 ST12 | Q25 Q26 | Acceso directo a instrumentos y casos propios sin recorrido obligatorio |
| NAV01 | INT15 | AC01 AC12 | Q31 Q27 | Menú TGCV común, Aprende directo, Experimenta activo |
| NAV02 | INT03 UX03 | MD01 ST01 | Q25 Q26 | Caso escenario revisión y modo visibles y coherentes |
| NAV03 | INT02 INT04 | ST02 AC06 | Q17 Q26 Q31 | Tres niveles distinguibles sin aplicación paralela |
| NAV04 | INT13 | ST12 ST07 | Q15 Q17 Q18 | Revisitar fase sin aprobar puerta ni perder historial |
| NAV05 | INT04 | AC06 | Q26 | Seis instrumentos accesibles directamente |
| NAV06 | INT02 | ST11 | Q17 | Alternar modos conserva expediente y selección |
| NAV07 | UX01 | ST02 ST04 | Q17 Q25 | Cambiar profundidad no altera revisión ni resultados |
| NAV08 | UX09 INT04 | AC13 AC07 | Q27 Q26 | Tres composiciones reutilizables; paneles secundarios contraíbles |
| NAV09 | INT07 | AC07 MD10 | Q06 Q27 | Referencia y alternativa simultáneas; baseline intacto |
| NAV10 | INT12 | MD01 CT18 | Q13 Q26 | A1–A8 consultables desde cualquier fase; A5 transversal |
| NAV11 | INT13 VM07 | ST12 CT14 | Q15 | Navegar revisar y autorizar son acciones independientes |
| NAV12 | UX07 INT13 | ST09 MD14 CT06 | Q18 Q12 | Vigencia, estado documental, incertidumbre y diagnóstico independientes |
| NAV13 | INT15 UX09 | AC13 ARQ11 | Q27 | Mismas operaciones en móvil y escritorio; paneles reorganizados |
| NAV14 | UX08 INT14 | PV02 PV03 PV12 | Q21 Q22 | Recuperar última revisión confirmada y exportar ante fallo |
| NAV15 | INT15 | AC14 PV17 | Q28 | Teclado y tecnología asistiva; alternativa estructurada a grafos |

25/25 revisados documentalmente; pruebas NO EJECUTADAS. NAV08 requiere comprobar composiciones y contracción explícitamente en Q27; NAV15 requiere prueba humana. EX10 requiere recorrido libre y casos propios, no solo entrada guiada. NAV01 respeta DEC-WEB-NAV-002. No se modifica fuente original ni se levanta reserva global PT4.8. Pendientes REC, INS, CAS, ACC-D, VIS (88 requisitos).
