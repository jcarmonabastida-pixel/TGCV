# PREP-001 — Reconciliación semántica REC/INS v0.1

Fuentes: TGCV_WEB_DEMONSTRATOR_EXPERIENCE.md @ d837910d8ca9595d716f7463a21eade5b775f054 §§34,46; PT4.5 requisitos.csv @ 91c09bf76f4bb3e22c5a9f7eab196dfce84d2f22; PT4.6 requisitos.csv @ ad159d6110f53ced23496ea4b6d2da856d065b21; PREP-001-QA-CASOS-v01 @ ac814c39bf82cd2e9b8c7d867c58fc79e05c1c29. Enlaces complementarios acumulativos, no sustituyen matriz original ni delta. Aserciones propuestas; revisión documental, no aceptación funcional.

| ID | PT4.5 | PT4.6 | QA | Aserción observable |
|---|---|---|---|---|
| REC01 | INT02 | CT18 | Q25 | ALIGN transversal y SENSE CONNECT DESIGN DECIDE ACT LEARN identificables; no siete pasos obligatorios |
| REC02 | VM01 INT03 | CT18 AC05 | Q25 | Cada fase presenta propósito y preguntas guía antes de operar |
| REC03 | INT04 | AC06 | Q26 | Actividades invocan los mismos seis instrumentos del modo libre |
| REC04 | INT13 | ST12 ST07 | Q17 Q18 | Revisitar fase sin aprobar puerta; revisión conserva historial |
| REC05 | UX02 INT12 | MD01 CT15 | Q13 Q26 | Reutilizar A1–A8 por identidad y revisión, sin copias divergentes |
| REC06 | VM02 | CT18 MD11 | Q13 | Oportunidad contextual registrada antes e independientemente de alternativa |
| REC07 | VSM07 VSM08 | MD06 MD07 MD08 | Q14 Q02 | VSM contextual y formalización computacional diferenciados y vinculados explícitamente |
| REC08 | INT07 | MD10 PV04 | Q06 Q19 | Comparación simultánea sin modificar referencia |
| REC09 | VM04 | MD11 MD14 | Q10 Q13 | Hipótesis enlaza posibilidad calculada y mecanismo supuesto sin convertir cálculo en evidencia empírica |
| REC10 | VM06 UX06 | MD13 CT13 | Q10 Q11 | Criterios separados; abstención motivada ante incompatibilidad o evidencia insuficiente |
| REC11 | VM07 UX12 | CT14 ST14 | Q15 | Decisión registra fundamento, autoridad, alcance y revisión |
| REC12 | VM07 VM08 | CT14 ST12 | Q15 Q08 | Selección y diseño no autorizan actuación; simulación explícita no acredita autorización real |
| REC13 | VM08 | MD12 CT09 | Q12 Q08 | Intento bloqueado, ejecución computacional y realización efectiva registrados separadamente |
| REC14 | VM05 INT12 | MD11 MD14 | Q13 | A5 accesible transversalmente; evidencia contradictoria visible sin sobrescritura |
| REC15 | VM07 | ST12 CT14 | Q15 | G0–G6 requieren revisión humana explícita; navegar no cambia estado de puerta |
| REC16 | VM09 | CT12 MD14 | Q12 | Resultado enlazado a criterio, observador, contexto y evidencia; sin valoración automática |
| REC17 | VM10 | MD02 | Q16 | Aprendizaje origina ciclo vinculado y conserva decisiones anteriores |
| REC18 | INT13 | ST06 ST07 ST08 ST09 | Q18 Q19 | Revisión nueva invalida solo dependientes; historia recuperable |
| INS01 | INT04 | AC04 AC06 | Q26 | Seis instrumentos comparten patrón de contexto, acción, resultado y diagnóstico |
| INS02 | INT03 UX03 | ST01 MD04 | Q26 Q20 | Operación identifica caso, escenario y revisión efectivos |
| INS03 | INT05 | MD06 AC07 | Q14 | Editar representación visual y estructurada modifica misma entidad versionada |
| INS04 | VSM08 | MD06 MD07 MD08 | Q02 Q14 | VSM y ambos grafos distinguibles; relaciones y correspondencias explícitas |
| INS05 | VSM07 INT06 | MD08 | Q14 Q04 | Formalización propuesta revisable, no aplicada implícitamente |
| INS06 | INT06 | CT08 | Q04 | Derivar revisar aplicar son comandos distintos; rechazo sin efecto semántico |
| INS07 | INT07 | MD10 PV04 | Q19 | Variante editable preserva baseline y referencias |
| INS08 | INT07 | AC07 MD10 | Q06 Q27 | Escenarios simultáneos con identificación y diferencias observables |
| INS09 | INT07 | CT07 MD04 | Q03 Q06 | Mostrar intervención y condición efectiva con escenario y revisión |
| INS10 | INT08 | CT09 | Q05 Q06 | Accesibilidad local y alcanzabilidad de estados separadas; profundidad de enumeración no redefine alcance |
| INS11 | INT08 | CT06 | Q07 | Límites de profundidad y cantidad visibles; truncamiento explícito |
| INS12 | INT10 UX07 | CT06 CT10 | Q08 Q07 | Bloqueo, error y truncamiento diferenciados con traza parcial |
| INS13 | VM06 | CT04 CT05 CT13 | Q09 Q29 | Preferencias, restricciones, perfil y empates reproducibles; ranking no equivale a valor |
| INS14 | VM06 UX06 | MD13 CT13 | Q10 Q11 | Evaluación por criterio sin agregación universal |
| INS15 | VM06 UX07 | CT13 | Q09 Q11 | Restricción incumplida, incertidumbre e incomparabilidad explícitas |
| INS16 | VM05 VM07 | MD11 MD14 | Q13 Q15 | Hipótesis evidencia y decisión enlazadas por revisión; contradicción conservada |
| INS17 | VM07 | CT14 | Q15 Q08 | Decisión no habilita realización efectiva sin autorización explícita |
| INS18 | INT10 | CT10 | Q08 | Traza ordenada incluye pasos efectivos y motivo de bloqueo |
| INS19 | VM08 | MD12 CT09 | Q12 | Ejecución computacional no crea observación de realización efectiva |
| INS20 | VM08 VM07 | CT14 MD04 | Q15 | Plan vinculado a autorización vigente y alcance; fuera de alcance bloqueado |
| INS21 | VM09 | CT12 MD13 | Q12 | Perspectivas contextuales separadas con criterios y evidencia propios |
| INS22 | UX05 UX11 | MD14 ARQ10 CT12 | Q12 | Resultado calculado, valor contextual y atribución causal diferenciados; sin inferencia causal automática |
| INS23 | VM10 | MD02 | Q16 | Aprendizaje registra cambio de capacidad y vínculo a ciclo renovado |
| INS24 | INT12 UX03 | ST01 ST14 MD01 | Q26 Q18 | Cambiar instrumento conserva estado y referencias; registro de operaciones recuperable |

42/42 revisados documentalmente. NO EJECUTADO en producto integrado. Q15 debe materializar casos separados para cada G0–G6 y alcance de autorización; Q12 debe cubrir observadores/contextos múltiples y ausencia de evidencia; Q14 debe comprobar edición bidireccional sin formalización automática; Q09 requiere fixtures de empates y restricciones; Q16 requiere cambio de capacidad explícito. No inferir causalidad ni valor de ranking. No exigir autorización real para simulación didáctica claramente identificada. No levantar reserva global PT4.8. Acumulado EX/NAV/REC/INS 67/113; pendientes CAS/ACC-D/VIS 46.
