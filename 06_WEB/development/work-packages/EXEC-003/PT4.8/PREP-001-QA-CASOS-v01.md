# PREP-001 — Especificación de casos QA v0.1

Derivada de PT4.6 validacion.csv @ ad159d6110f53ced23496ea4b6d2da856d065b21 y mandato PT4.8. Especificación propuesta, no código de pruebas ni aceptación. Cada grupo exige fixture versionado, precondiciones, pasos, aserciones, evidencia y resultado por caso; materializar entradas exactas y expectativas faltantes en I0 antes de implementar el requisito afectado. No sustituye revisión individual de requisitos.

| Grupo | Estímulo / procedimiento | Oráculo / criterio de paso | Contrato |
|---|---|---|---|
| Q01 | Importar fixture válido; editar copia; importar variante inválida | Identidad original y revisión de copia distintas; rechazo sin mutación activa | FCAPI01/02 |
| Q02 | Representar S0–S3 y T1–T5 con R1; mover nodos | Grafos diferenciados; R1 visible; cambio de posición no altera semántica | MD07 AC07/08 |
| Q03 | Evaluar T1 en baseline,false_T1,unknown_T1 | TRUE,FALSE,UNKNOWN; dos últimos no habilitan ejecución | CT07 |
| Q04 | Derivar candidato de correspondencia; rechazar; aceptar otro y aplicar explícitamente; cambiar modelo | Sin efecto antes de aplicar; rechazo conservado; revisión obsoleta no aplicable | FCAPI03–05 |
| Q05 | Consultar accesibilidad inicial y tras T1; comparar false_T1 | Motivos por transición y contexto; no confundir con conjunto alcanzable | FCAPI08 |
| Q06 | Fixture temporal profundidad 4 y 1; comparar baseline y disable_T2 | Oráculo histórico REACH 4/1; delta por conjuntos, baseline inmutable | FCAPI09/10 |
| Q07 | Enumerar con límites 1 y 4 y límite de cantidad explícito | No exceder límites; truncamiento explícito; no presentar enumeración como exhaustiva | FCAPI11 |
| Q08 | Ejecutar O01–O07 | Oráculos históricos exactos; O02 exige T1; bloqueo no equivale a realización | FCAPI13 |
| Q09 | Alternativas con restricción incumplida, empate y preferencias invertidas | Excluir inadmisible; empate conservado; orden reproducible con configuración registrada | FCAPI12 |
| Q10 | Dos alternativas con criterios contrapuestos y evidencia parcial | Resultados por criterio; no puntuación universal ni ganador inventado | VAPI08 |
| Q11 | Comparar unidades/contextos incompatibles y evidencia insuficiente | Incomparabilidad o abstención motivada; no selección automática | CT13 |
| Q12 | Registrar ejecución computacional bloqueada y exitosa; resultado observado ausente | Sin resultado completado para bloqueo; valoración NOT_ASSESSED cuando falta evidencia; no causalidad inferida | VAPI12–14 |
| Q13 | Crear ciclo con A1–A8; vincular evidencia contradictoria a hipótesis | IDs y vínculos conservados; A5 transversal; procedencia visible; sin duplicación | MD01/11/14 |
| Q14 | Editar VSM; proponer formalización y revisar antes de aplicar | VSM y formalización distintos; representación estructurada equivalente; CLINIC no formalizado sin evidencia | VAPI03/04 |
| Q15 | Registrar decisión; intentar plan autorizado sin autorización; revisar puerta | Decisión no autoriza; navegación libre no concede permiso; autorización explícita y alcance comprobado | VAPI09–11/16 |
| Q16 | Registrar aprendizaje y renovar ciclo | Nuevo ciclo vinculado al anterior; evidencia y decisiones anteriores recuperables | VAPI15/17 |
| Q17 | Cambiar guiado/libre durante edición y volver | Mismo caso, revisión y artefactos; sin reinicio ni autorización implícita | ST11/12 |
| Q18 | Modificar dependencia de un cálculo con otro independiente | Solo dependientes invalidados; historial preservado; diagnóstico visible | ST07–09 |
| Q19 | Crear dos variantes y editar una | Baseline y otra variante idénticas; historial y referencias inmutables | MD10 PV04 |
| Q20 | Lanzar cálculo A; cambiar revisión; recibir respuesta A tardía | Respuesta no sobrescribe revisión activa; diagnóstico de obsolescencia | ST13 |
| Q21 | Guardar; recargar; simular fallo de transacción | Recuperar última revisión confirmada; fallo conserva memoria y ofrece exportación | PV02/03/12 |
| Q22 | Exportar expediente y paquete FC; importar en sesión limpia | Referencias y semántica equivalentes; confirmación antes de sustituir activo | PV05–08 |
| Q23 | Alterar hash, referencia, tamaño o etapa; añadir HTML no confiable | Rechazo o diagnóstico seguro sin ejecución ni mutación; bloqueo no admite outcome completado | PV07/13 |
| Q24 | Reproducir paquetes históricos v001/v002 y uno incompatible | Concordancia semántica sin exigir timestamps iguales; incompatibilidad explícita; integridad no autenticidad | PV06/10 |
| Q25 | Recorrer Diamond y CLINIC en modo guiado | Propósito y preguntas visibles; profundidad progresiva; ficción identificada; enlaces a fundamentos | UX01/04/10 |
| Q26 | Abrir seis instrumentos en ambos modos | Mismo expediente y contexto; operaciones por contrato; sin almacenes paralelos | AC06 ST01 |
| Q27 | Matriz seis anchuras por ES/EN y claro/oscuro | 24 combinaciones; sin pérdida funcional; L1 y tokens; IBM Plex Sans computada y cargada; códigos estables | AC11–13 |
| Q28 | axe y revisión humana teclado, foco, alternativas gráficas, contraste, anuncios, zoom, movimiento, tacto | Resultados por ACC-D01–12; sin certificar WCAG por axe; revisión humana separada | AC14 PV17 |
| Q29 | Ejecutar fixture y casos históricos en Python y JS independientes | Concordancia semántica por perfil y oráculo; no compartir implementación de referencia | CT17 PV14 |
| Q30 | Ejecutar inventario histórico FC y pruebas existentes | Cobertura por FC ID; FC10 diferido explícito; sin regresiones ni reinterpretación silenciosa | PV15 |
| Q31 | Compilar Astro; medir carga Home y Experimenta frente a base fijada | Una aplicación; carga diferida; navegación y Playground intactos; métricas comparables sin umbral inventado | AC01/09/10 |
| Q32 | Recuperar candidato exacto, manifiesto, logs, capturas y resultados por ID | SHA y huellas coinciden; resultados reproducibles; reservas y NOT RUN explícitos | PV18 |

Evidencia obligatoria: SHA candidato, versión fixture, perfil, esperado/observado, PASS/FAIL/NOT RUN, log y captura cuando aplique. Q06/Q08/Q29 incorporan PREP-001-QA-HISTORICA-001 y script v02. Los demás casos no se han ejecutado. Los límites, datos de ranking, paquetes adversariales, anchos exactos y métricas de base se fijarán a partir de fuentes canónicas en I0; no inventar umbrales. PT4.11 conserva aceptación funcional.
