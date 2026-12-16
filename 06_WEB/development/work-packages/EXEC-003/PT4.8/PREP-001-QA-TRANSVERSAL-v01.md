# PREP-001 — Controles transversales v0.1

Fuente: PREP-001-HEREDADA-RECONCILIADA-v01.csv @ ed3c4c097eb6b52c7000eff3fbdf225e55c8e51c. Precisiones propuestas de QA para los 46 requisitos sin vínculo directo registrado. No ejecución ni aceptación.

| ID | Requisito | Aserción |
|---|---|---|
| VSM01 | Modelo contextual compartido | Q14: las cinco vistas consultan el mismo modelo contextual |
| VSM02 | IDs estables | Q14: editar y reabrir conserva IDs de entidades no sustituidas |
| VSM03 | Cinco vistas compartidas | Q14/Q26: comprobar las cinco vistas canónicas y su identidad compartida |
| VSM04 | Filtros de fricciones y restricciones | Q14: filtros de fricción y restricción no mutan modelo |
| VSM05 | Comparación actual/deseada | Q14/Q06: actual y deseado distinguibles y comparables |
| VSM09 | Trazabilidad modelo hipótesis evidencia | Q13: navegar vínculos modelo hipótesis evidencia por revisión |
| VSM10 | Versionado | Q18/Q19: revisión anterior recuperable |
| VSM11 | Proporcionalidad | Q25: detalle opcional sin campos innecesarios obligatorios |
| VM03 | VSM contextual | Q14: contexto y relaciones del VSM recuperables |
| INT09 | Evaluar y justificar | Q10/Q11: evaluación justificada por criterio y abstención |
| INT11 | Resultados y valoraciones | Q12: resultados y valoraciones vinculados sin confusión |
| ARQ01 | Único Astro | Q31: un build Astro y rutas integradas |
| ARQ03 | Capas separadas | Q29/Q30: inspección de dependencias entre cuatro capas |
| ARQ04 | Motor independiente DOM | Q29: ejecutar motor en entorno sin DOM |
| ARQ05 | Estado único | Q17/Q20: un Store autoritativo sin duplicados |
| ARQ06 | Contratos versionados | Q24: versión explícita y rechazo de versión incompatible |
| ARQ08 | Equivalencia | Q29: resultados semánticos equivalentes por perfil |
| ARQ09 | Sin servicios obligatorios | Q31: flujo local sin servicio remoto obligatorio |
| ARQ12 | Modularidad | Q30: módulos con interfaces y dependencias verificables |
| MD05 | Esquemas versionados | Q24: validar esquemas y versiones |
| MD09 | Compatibilidad FC | Q24/Q30: importar formatos FC históricos |
| MD15 | Integridad historial | Q19/Q32: detectar alteración de historial y preservar revisiones |
| ST03 | Comandos validados | Q20: comando inválido no muta estado |
| ST05 | Atomicidad | Q21: fallo intermedio no confirma estado parcial |
| ST10 | Ramificación | Q19: dos ramas independientes desde revisión común |
| ST13 | Resultados asíncronos | Q20: respuesta tardía no sobrescribe estado |
| ST15 | Independencia biblioteca | Q29: dominio ejecutable sin biblioteca de UI |
| CT01 | Motor independiente DOM VALUE | Q29: motor sin DOM ni dependencias VALUE |
| CT02 | Contratos versionados | Q24: contrato versionado y compatibilidad explícita |
| CT03 | Validar entradas salidas | Q01/Q23: rechazar entrada inválida y validar salida |
| CT11 | Resultados explícitos | Q08/Q12: resultado explícito con estado y motivo |
| CT16 | Integridad replay | Q24: replay semántico y detección de alteración |
| CT17 | Concordancia JS Python | Q29: comparación independiente Python JS |
| AC02 | Isla principal | Q31: isla principal integrada en Astro |
| AC03 | Motor independiente framework | Q29: motor ejecutable sin framework UI |
| AC15 | Componentes verificables | Q26: pruebas aisladas de componentes y contratos |
| PV01 | Persistencia local | Q21: guardar y recuperar localmente sin red |
| PV05 | Exportación autocontenida | Q22: importar exportación autocontenida en sesión limpia |
| PV06 | Compatibilidad paquetes | Q24: paquetes históricos compatibles |
| PV08 | Huellas referencias | Q22/Q23: comprobar huellas y referencias |
| PV09 | Integridad distinta autenticidad | Q23: integridad no presentada como autenticidad |
| PV10 | Replay | Q24: replay conserva semántica |
| PV11 | Conflictos revisión | Q20/Q21: conflicto de revisión no sobrescribe silenciosamente |
| PV14 | Concordancia independiente | Q29: oráculos independientes |
| PV15 | Regresión | Q30: regresión por capacidad histórica |
| PV16 | Validación funcional metodológica | Q25/Q26: recorrido funcional y metodológico con evidencia separada |

Los 95 restantes conservan vínculos complementarios; su suficiencia individual no se acredita por este control. Materializar aserciones ejecutables en I0.
