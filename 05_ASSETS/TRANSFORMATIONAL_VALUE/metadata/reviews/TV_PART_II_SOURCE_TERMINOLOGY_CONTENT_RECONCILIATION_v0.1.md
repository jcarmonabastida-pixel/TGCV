# Parte II — Reconciliación de fuentes, terminología y contenidos

**ID:** TV-PART-II-RECONCILIATION-001  
**Versión:** 0.2  
**Fecha:** 2026-12-27  
**Estado:** APROBADA POR DIRECCIÓN — reconciliación documental de diseño con reservas de comprobación por apartado; correctivos autorizados. Paso 5 de 7 CERRADO, correctivos verificados en GitHub. No autorización de redacción.  
**Baseline:** `6464af8ae0917f5a5e40002d845e9df10db8f674` (aprobación del hilo conductor).

## 1. Alcance y fuentes

Contraste de [arquitectura](../../TRANSFORMATIONAL_VALUE_LEARNING_MASTER_ARCH_v0.1.md), [TOC](../../TRANSFORMATIONAL_VALUE_DETAILED_TOC_v0.1.md), [modelo editorial](../../TRANSFORMATIONAL_VALUE_CONTENT_MODEL_EDITORIAL_WORKFLOW_v0.1.md), [programación](TV_PART_II_CONCEPTUAL_PROGRAMME_v0.1.md), [continuidad](TV_PART_II_NARRATIVE_CONTINUITY_v0.1.md), [transferencias](TV_CH_06_PART_II_TRANSFER_REGISTER_v0.1.md), [matriz](TV_PART_II_CONCEPTUAL_METHODOLOGICAL_MAPPING_v0.1.md), [crosswalk](TV_LEARNING_22_CHAPTER_SOURCE_CROSSWALK_v0.1.md), [autoridad VALUE](TV_VALUE_SOURCE_AUTHORITY_RECONCILIATION_v0.1.md), [mapa de fuentes CH06](TV_CH_06_SECTION_SOURCE_MAP_v0.1.md), [terminología](../terminology.yml), [referencias](../../references/references.yml), [registro](../content-registry.yml), los doce manuscritos aprobados de Parte I (metadatos y enlaces bibliográficos) y ambas bibliografías consolidadas.

Las fuentes VALUE mantienen las versiones y los blobs previamente constatados:

| Fuente (ruta desde 05_ASSETS/Business_Translation) | Versión | Blob | Papel |
|---|---|---|---|
| VALUE_METHODOLOGY_LIFECYCLE_001.md | 0.4 | 668870ae63d91c97813404f0356a6c639bb5ec75 | Rector de arquitectura, funciones y límites |
| VALUE_ARTIFACT_MASTER_SPECS_v0.1.md | 0.1 | 01330ae01e1265a22c5e4947f620fb883b860af9 | Especificación A1–A8 |
| TGCV_VALUE_VALUELABOS_IDENTITY_ARCH_v0.1.md | 0.1 | 938c3e1766f29b0bc6e4b4276ad9d0bfb5f354f2 | Identidades, roles y separación |
| VALUE_DISCOVERY_SPRINT_v0.1.md | 0.1 | 5de45315efb0ae4bd6a1a7a7de2cd8ff142a3166 | Diseño piloto, ilustración operativa no validada |
| VALUE_FICTIONAL_CASE_CLINIC_001_v1.1.md | 1.1 | 8959089a7d9b3ec316137453737476fa85059c14 | Caso ficticio único, TV-CASE-001 planeado ES/EN |

Se revisan documentos y pasajes externos concretos; no se atribuye validación empírica a VALUE ni se repite auditoría científica de Parte I. Antes de emplear nuevas afirmaciones TGCV, comprobar Core, matriz evidencia→afirmación y fuentes científicas vigentes según gobierno científico. No se altera rama main, metodología ni manuscritos existentes.

## 2. Cobertura por capítulo

Estados: **B** base canónica suficiente para diseñar arquitectura didáctica; **P** cobertura complementaria parcial, requiere mapa por apartado y contraste específico; **A** cuestión metodológica explícitamente abierta, no inventar instrumento/definición. Todos requieren diseño y aprobación antes de redactar. La tabla propone focos de verificación, no TOC aprobado nuevo.

| Cap. y objetivos | Anclaje rector VALUE / Parte I | Conocimientos complementarios y referencias candidatas existentes | Trabajo necesario y estado |
|---|---|---|---|
| 7 OA-II-01 | Lifecycle §§2–3; identidad §3–4; CH06 §§6.1–7 y síntesis | 021–024; 036 y 037; 028 para distinción valoración/medición, 007/012–013 para perspectiva sistémica | B/P: construcción vs creación/apropiación/distribución/pérdida; sostenibilidad temporal y de capacidades; teoría de valor basada en empresa acotada. TR06-14. |
| 8 OA-II-02 | Lifecycle §§1–7, 9–13; identidad; A1–A8 introducción | Fuentes rectoras primarias, no convertir marcos externos en definiciones VALUE | B/A: vocabulario de VCF/VSM/Value Architecture, vistas, puertas; preservar decisiones pendientes de §12; VALUE sin software. |
| 9 OA-II-03 | Lifecycle §§4.2–4.4,6 A1,7,9; fichas §3; clínica §4; CH01 y CH06 | 009, 021–024, 026–027 | B/P: identificación de afectados, criterios e indicadores, prioridades, mandato y responsabilidades; no confundir saliencia con legitimidad normativa. TR06-01/02. |
| 10 OA-II-04 | Lifecycle §§2–4,6 A2; fichas §4; clínica §5; CH03 y CH06 §§6.2–4 | 024–025,028 | B/P: framing, oportunidad vs solución, valor de disponibilidad/opción y no doble cómputo; necesidad de métodos y supuestos específicos. TR06-03. |
| 11 OA-II-05 | Lifecycle §5,6 A3,7; fichas §5; clínica §6; CH01–05 | 007–015 y 020 como candidatos para relaciones y flujos, conocimiento distribuido, interdependencia y aprendizaje colectivo | B/P/A: proporcionalidad de VSM; metodología de construcción e interpretación, límites ontológicos (sin inventar tipos/cardinalidades canónicos); investigar métodos de representación y conocimiento colectivo si se incorporan. |
| 12 OA-II-06 | Lifecycle §4,6 A4/A7,7; fichas §§6,9; clínica §7; CH02–06 | 009,028,030–033,034 | B/P: alternativas, causalidad y teoría de cambio, pruebas, viabilidad y efectos; mecanismo no equivale a demostración; alternativas no obligan a ejecución. TR06-06/12. |
| 13 OA-II-07 | Lifecycle §§3,6 A5,7,12; fichas §7; clínica §8; CH06 §§6.5,6.8–9 | 010,023,030–033 | B/P: métodos, identificación, incertidumbre, contribución y triangulación. A5 transversal; evidencias formal/computacional/empírica no intercambiables. TR06-07/08/17. |
| 14 OA-II-08/09 | Lifecycle §§4.4–4.5,6 A6,7,9; fichas §8; clínica §9; CH06 §§6.3,6.6–7 | 009,023–024,028,036–038; complemento MCDA identificado | B/P: comparación, dominancia, equidad, evaluación económica, multicriterio y distributiva, sensibilidad, decisión explícita y no compensabilidad de restricciones. TR06-04/09/10/11/15/16. |
| 15 OA-II-10 | Lifecycle §§4.5,6 A7,7; fichas §9; clínica §10 hipotético | 009,029,030 | B/P: implantación, adopción, monitoreo y realización de beneficios; métodos de adopción/cambio organizativo requieren fuentes específicas si se desarrollan. TR06-05. |
| 16 OA-II-11 | Lifecycle §§4,6 A8,7–8; fichas §10; clínica §11 y límites; CH06 | 007,023,029–035 | B/P: evaluar, efectos indirectos y diferidos, atribución, aprendizaje reutilizable; requerir fuentes específicas para desarrollo del aprendizaje organizativo. TR06-13. |
| 17 OA-II-12 | Lifecycle §§2,8,12; identidad; CH02,CH04–06 | 007,012–013,024,029–030 como antecedentes acotados, no medida de CCV; falta fundamentación específica de aprendizaje, renovación y capacidades organizativas | B/P/A: CCV objetivo y evidencia contextual, IVS exploratorio; escalas y fórmula pendientes. No elegir una escala ni presentar comparabilidad validada. |

OA-II-13 es transversal. El caso TV-CASE-001 no está adaptado ni aprobado en ambas lenguas; no constituye prueba de usabilidad, éxito ni efectos. Los cinco bloques, siete ejes y cinco hilos permanecen.

## 3. Reconciliación de las 17 transferencias

Control automático: **17/17 destinos primarios presentes en el TOC sin renumeración; 20/20 IDs bibliográficos citados en el inventario de transferencias existentes en el registro (007, 009, 021–038).** Tener un ID, título o URL no verifica un método. Todos los contenidos siguen abiertos; procedencia E/C y refinamientos se mantienen íntegros en el registro rector.

| ID | Destino | Fuentes de inventario | Disposición de preparación |
|---|---|---|---|
| TR06-01 | 9.4 | 021–024 | Criterios, operacionalización y separación de indicadores/objetivos; alcance ISO sectorial y OECD evaluación, no universalización. |
| TR06-02 | 9.3 | 023,026,027 | Identificar afectados, beneficiarios, evaluadores; Mitchell abstract verificado; modelo descriptivo de saliencia no criterio moral de prioridad. |
| TR06-03 | 10.4 | 024,025,028 | Hanemann original recuperado por repositorio universitario alternativo; diferencia valor de disponibilidad vs medida económica, no sumarlos automáticamente. |
| TR06-04 | 14.3 | 028 | Green Book cap. 6 y 9; métodos ex ante y riesgo/sensibilidad sujetos a criterios de caso. |
| TR06-05 | 15.6 | 029,030 | DTA policy statement 4 y benefit change control; Magenta §1.8 y evaluación: distinguir beneficio monitorizado y atribución. |
| TR06-06 | 12.5 | 030–033 | Magenta §2.2.1, mecanismos, supuestos, alternativas; hipótesis no equivale a evidencia causal. |
| TR06-07 | 13.2 | 030–032 | Magenta caps. 2–3, contrafactual y comparabilidad; fuente Hernán/Robins requiere fijar edición/pasajes; Pearl URL no recuperó texto en esta consulta. |
| TR06-08 | 13.4 | 030,033 | Magenta cap. 3, análisis de contribución y límites; Mayne restringido; recuperar fuente accesible para procedimiento detallado. |
| TR06-09 | 14.2 | 007,009,028 | Dominancia de alternativas según criterios vs Pareto entre actores; consulta de guía MCDA complementaria y SEP; no equiparar eficiencia y equidad. |
| TR06-10 | 14.3 | 009,028 | Green Book cap. 5, guía MCDA pp. 4 y 10; distinguir ponderación de cambios de desempeño de pesos arbitrarios de importancia. Guía adicional candidata a registro. |
| TR06-11 | 14.3 | 028 | Cap. 6, 8, 9: descuento, monetizable/no monetizable y sensibilidad; no adoptar una tasa pública británica como regla VALUE. |
| TR06-12 | 12.6 | 028,034 | Registro previo §29.42 SNA y Green Book; verificación de mecanismos de internalización/compensación para diseño específico pendiente. |
| TR06-13 | 16.3 | 007,023,030,035 | Magenta §1 y 3; Merton y sistemas según verificación previa; separar indirecto, diferido, no intencionado y no anticipado. |
| TR06-14 | 7.6 | 036 | Original completo localizado en copia universitaria del coautor, §§2–5 y 7.1–7.2; creación económica, apropiación, valor añadido y supuestos de negociación. Modelo monetario delimitado, no teoría general. |
| TR06-15 | 14.3 | 023,027,028,030 | Green Book cap. 7 y 9 y OECD criterios: impactos por grupos, monetarios/no monetarios, sensibilidad; diseño de evidencias antes de ejecutar. |
| TR06-16 | 14.2 | 024,028,037,038 | Cap. 7, Sen §2; ponderación distributiva, equidad y límites de agregación. Páginas SEP e historia económica requieren contrastar Pareto/compensación y no compensabilidad por separado; originales Kaldor/Hicks siguen pendientes. |
| TR06-17 | 13.9 | 023,030–033 | Magenta §2.2 y caps. 2–3, selección según pregunta y contexto; no escala universal de evidencia ni garantía de generalización. |

## 4. Comprobaciones bibliográficas externas — alcance y hallazgos

Consultas realizadas en esta revisión; URL y localizadores permiten reproducción. Los resultados no reemplazan verificación sección por sección. Fuente documental de Parte I presenta límites de acceso a ISO, fuentes primarias y antecedentes; se mantienen en lugar de rellenarlos por inferencia.

| Ref. | Pasaje recuperado | Resultado y límite |
|---|---|---|
| 036 | [PDF en Columbia, copia del coautor](https://www.columbia.edu/~hws7/VBBS.pdf), §§2–5; §7.1–7.2 | Se examinaron creación económica, disposición a pagar, coste de oportunidad, reparto, contribución marginal y negociación. El tope de apropiación en el modelo depende de negociación sin restricciones. Mejor cobertura que el abstract previo; no extender a valor no monetario ni afirmar reparto único. |
| 024 | [OUP, Capability and Well-Being](https://academic.oup.com/book/9949/chapter/157296473), §2 | Recuperado razonamiento de capacidades humanas como alternativas de realizaciones alcanzables y selección evaluativa; no equiparar con TGCV ni CCV. No se afirma lectura de todo el capítulo. |
| 025 | [Hanemann WP 295, repositorio AgEcon Search](https://ageconsearch.umn.edu/record/6279/files/wp840295.pdf), discusión del precio de opción y ecuación (5) | Original recuperado por otra ruta; eScholarship solicita verificación antirobot. Diferencia entre medidas ex ante y ex post en economía ambiental bajo incertidumbre, no suma universal de beneficios. |
| 026 | [Academy of Management Review, DOI](https://doi.org/10.5465/amr.1997.9711022105), abstract | Confirma atributos relacionales poder, legitimidad y urgencia; alcance descriptivo centrado en percepción gerencial. Revisar texto completo si se enseña tipología operacional. |
| 028 | [Green Book 2026](https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026), actualización 28-10-2026, ch.5–7,9 (métodos longlist, descuento, riesgo, ponderaciones de bienestar, valoración no monetizable) | Confirma evaluación económica contextual, comparación de efectos heterogéneos, pesos y sensibilidad. Guía pública británica, no metodología universal. |
| Complemento 028 (candidato nuevo, sin ID) | [Use of MCDA in options appraisal of economic cases](https://assets.publishing.service.gov.uk/media/663cf4f8bd01f5ed32793896/use-mcda-options-appraisal-supplementary-green-book-guidance.pdf), pp.4,10 | Ponderación de variaciones (swing weighting), dominancia y sensibilidad; distingue MCDA de puntuaciones ponderadas simplistas. Registrar referencia si se incorpora a CH14 y verificar ejemplo íntegro. |
| 029 | [DTA guidance](https://www.digital.gov.au/policy/benefits-management-policy/guidance), policy statement 4, Benefit Change Control | Confirma indicadores, línea base, valores objetivo y registro de desviaciones en inversiones digitales públicas australianas. No convertir definiciones sectoriales en universales. |
| 030 | [Magenta Book](https://www.gov.uk/government/publications/the-magenta-book/magenta-book-central-government-guidance-on-evaluation-html), actualización 15-05-2026, §2.2.1, caps.2–3, tabla métodos de contribución y contrafactual; relación benefits/evaluation | Confirma diseño de teoría de cambio, mecanismos, alternativas, incertidumbre, contribución, evaluación contrafactual y distinción entre seguimiento y evaluación. Enseñar condiciones de aplicación. |
| 023 | [OECD](https://doi.org/10.1787/543e84ed-en), cap. 4, resultados diferenciales | Verificados resultados por grupos y consideración de brechas de equidad; marco de evaluación de intervenciones, no algoritmo de valor. |
| 031 | [Página oficial del autor](https://miguelhernan.org/whatifbook) | URL antigua del registro redirige al perfil de Harvard, no al PDF. Página del autor recuperada y ya usada en CH06 ES/EN; enlaza versión actual (el PDF enlazado no fue accesible por herramienta). Mantener revisión enero 2024 como registro histórico; fijar versión y pasajes para CH13, no afirmar verificación del PDF. |
| 032 | [Pearl DOI](https://doi.org/10.1214/09-SS057) | Landing redirige a Project Euclid, texto no visible en esta consulta. Mantener verificación pendiente para nuevas afirmaciones detalladas. |
| 033 | [Mayne DOI](https://doi.org/10.1177/1356389012451663) | Ficha con acceso restringido; contrastado enfoque en Magenta; no presentar revisión íntegra del original. |

No se han vuelto a abrir en esta revisión todos los textos de 007,009,021–022,027,034–035,037–038; se conserva verificación previa acotada y se planifica profundización cuando se diseñe el apartado correspondiente. Se han detectado candidatos sin registro: guía MCDA; fuentes de aprendizaje organizativo, capacidades dinámicas, adopción de cambios y construcción de representaciones sistémicas (búsqueda y relevancia pendientes, no se asignan IDs). Las técnicas avanzadas de causalidad, valoración intertemporal, negociación cooperativa y compensación requieren contrastar sus supuestos y no generalizar resultados.

## 5. Reconciliación terminológica

Los 43 IDs existentes se reutilizan sin renumeración ni cambio de definiciones. La siguiente matriz identifica núcleos relevantes por capítulo; no ordena menciones obligatorias ni duplica glosarios. Los prefijos de IDs son TV-TERM-.

| Capítulo | Términos de Parte I pertinentes | Definiciones nuevas o distinciones candidatas (no aprobadas) |
|---|---|---|
| 7 | 005,007,020,028–031,036–043 (según pertinencia) | construcción de valor / value construction; creación y pérdida de valor; medición vs evaluación; beneficio, sostenibilidad y renovación de capacidades como explicaciones contextualizadas. Valor general ya explicado en 6.1–2. |
| 8 | 002–005,007,009,012,020,028–031 | VALUE (nombre propio), VCF, VSM, Value Architecture (nombre/alcance en evolución), Value Opportunity; terminología marco, no redefinición científica. |
| 9 | 002–005,010,012,014–016,028–031,042 | intención de valor / Value Intent, criterio de valor, resultado deseado, indicador, mandato y autoridad. |
| 10 | 001,005,007,010,012,023–025,028–030 | oportunidad de valor, señal, necesidad, hipótesis de oportunidad, valor de disponibilidad/opción (distinguir ámbitos). |
| 11 | 002–009,010–014,019–027,028 | VSM y sus vistas, flujo, fricción, conocimiento distribuido; definir o explicar según recurrencia y fuente. |
| 12 | 001,007–010,012,020,023–027,029–039 | alternativa de intervención, hipótesis de valor, mecanismo causal, teoría del cambio, prueba y riesgo; distinguir términos de definiciones operativas. |
| 13 | 010,029–035,038–039 | evidencia, observación, medición, inferencia, incertidumbre, triangulación y análisis de contribución; no redefinir contrafactual ni identificación/atribución causal. |
| 14 | 012,014–016,028–031,036–043 | dominancia, eficiencia de Pareto, evaluación multicriterio, ponderación, sensibilidad, coste de oportunidad, descuento, restricción no compensable, selección/autorización. |
| 15 | 007–010,012–014,017–020,026,028,031,038–039 | adopción, beneficio, línea base, indicador, seguimiento, realización de beneficios; entrega y ejecución vs resultado. |
| 16 | 007–010,020,026–027,029–035,037–042 | aprendizaje organizativo, evaluación de resultados, efectos indirectos/diferidos, actualización de capacidades. |
| 17 | 001,007–009,020,025–027,029–031 | CCV / Value Construction Capability; IVS / System Value Index; renovación y evaluación de capacidad contextual; ningún índice o escala canónica validada. |

Regla: introducir o aclarar un término cuando haga falta, pero elevarlo a término canónico solo si su definición desempeña un papel estable y transversal; primero revisar la definición ya existente, la fuente y el alcance. El nombre propio de un artefacto no requiere automáticamente un nuevo término de glosario. No asignar IDs antes de aprobación del mapa conceptual por capítulo.

Distinciones sensibles: Value System Model (modelo único) vs Value System Map (vista principal) — la fuente VALUE §5.2 prevalece sobre la denominación histórica SR-04; CCV no es cualquier capacidad del sistema; valor esperado del libro (anticipated value) no equivale a esperanza matemática; contribución causal no equivale a atribución identificada; mejora de Pareto no equivale a eficiencia, equidad ni compensación efectiva. La terminología VALUE se vincula a su fuente, no se propone cambiar el Core.

## 6. Desajustes heredados comprobados

| ID | Evidencia actual | Corrección propuesta (pendiente de autorización) |
|---|---|---|
| P2-REC-001 | Los 43 TV-TERM tienen estado `draft` en terminology.yml; 16 además `review_status: pending`. Los 43 pares del content-registry están approved; [cierre de glosario](TV_PART_I_GLOSSARY_EDITORIAL_REVIEW_v0.1.md) confirma aprobación editorial de los 86 archivos y registro, no una auditoría científica nueva. | Reconciliar metadatos de estado del registro terminológico con aprobación editorial (mantener indicación explícita de alcance y no declarar validación científica ni revisión independiente; revisar semántica de review_status). No cambiar ni reabrir definiciones aprobadas. |
| P2-REC-002 | Manuscritos CH01–06 registran 35 IDs bibliográficos únicos, idénticos por pares. Ambos back matter tienen 17 anclas, faltan 18 entradas y anclas TV-REF-021–038 ya citadas por CH06. Frontmatter de back matter lista 13 IDs, faltan también 016–019 ya presentes como contenido; content-registry TV-BM-06 lista 14 IDs. Enlaces locales CH06: 36 por idioma a anclas locales ref-*; no hay enlaces a bibliografía consolidada. | Añadir 18 entradas bilingües usando bibliografía aprobada del capítulo y registro, conservar los 17 anclajes existentes, completar los 35 metadatos en ambos back matter y registro (relación capítulos 1–6); armonizar enlaces de CH06 con el contrato §24.6 sin cambiar redacción ni fuentes ni anclas locales útiles. Revisión y comprobación automática de anclas y paridad. Cambio acotado en CH06 ya aprobado requiere autorización explícita. |
| P2-REC-003 | TV-REF-031 en registro apunta al antiguo PDF Harvard que redirige a perfil; ambos CH06 ya usan la página del autor. TV-REF-025 eScholarship bloquea consulta mediante robot; copia universitaria alternativa recuperada. TV-REF-036 PDF del coautor en Columbia mejora acceso. | Actualizar URL de consulta de 031 y distinguir revisión 2024 de versión posterior no comprobada; registrar vías alternativas de consulta de 025/036 sin sustituir DOI ni alterar fuente histórica; mantener alcance y las limitaciones. |

Los 35 identificadores bibliográficos usados por los capítulos son 001–003,006–019,021–038; no insertar 004,005,020 solo porque existan en el registro. La ausencia de entradas consolidadas no invalida el cierre editorial de CH06, cuyo enlace local está operativo, pero incumple un requisito de referencias consolidadas y dificulta reutilizar citas durante Parte II. Las dos reservas son documentales y corregibles sin cambiar la tesis de Parte I. No se han aplicado en este paso para no tocar contenido ya aprobado ni semántica de estados sin decisión explícita.

## 7. Decisiones de alcance y readiness

- Conservar once capítulos, las 17 transferencias y sus anclajes principales/medios de trazabilidad. No hay evidencia en esta revisión que obligue a renumerar. Cap.14 necesita mayor detalle didáctico, no convertirse en seis capítulos por automatismo.
- Antes de redactar el capítulo 7, mapa por apartado: 7.1 contextual y actores; 7.2 proceso y potencial/esperado/realizado; 7.3 necesidades, resultados, capacidades y restricciones; 7.4 perspectivas; 7.5 sostenibilidad y renovación (no reducir a sostenibilidad ambiental ni asumir permanencia); 7.6 TR06-14 modelo económico, distribución y pérdida; 7.7 construcción vs medición; 7.8 transición a VALUE. Cada apartado exige fuentes y términos aplicables, verificar límites, objetivos y ejemplos.
- Para 7.6 se ha recuperado una fuente primaria antes accesible solo parcialmente. La fuente permite explicar valor económico conjunto y distribución bajo supuestos; no hay base para identificar toda construcción de valor con excedente monetario ni hacer obligatorio el modelo. Otras dimensiones necesitan su propio fundamento.
- Mantener fuentes complementarias y propuestas de evolución separadas de VALUE. Registros A1–A8 y puertas G0–G6, A5 transversal, VSM único, A7 propuesta/diseño y ejecución autorizada, sin IVS obligatorio. Mantener futuras cuestiones metodológicas de Lifecycle §12.
- No se añaden referencias/definiciones canónicas nuevas, ni se cambian TOC, investigación, VALUE, manuscritos o web por esta reconciliación.

## 8. Propuesta de decisión

Aprobar la reconciliación documental de diseño y el mapa de cobertura por capítulo, con reservas de verificación de fuentes por apartado. Autorizar separadamente P2-REC-001–003 como correctivo editorial/documental acotado, manteniendo el cierre de Parte I; señalizar explícitamente el alcance editorial. Una vez corregidos y verificados los desajustes, estabilizar la estructura detallada de la Parte II (paso 6) y elaborar el mapa y diseño didáctico del capítulo 7. No autorizar redacción por este solo dictamen.

## 9. Aprobación y ejecución acotada — 2026-12-27

Dirección aprobó explícitamente («Aprobada») el dictamen v0.1 persistido en `01058008a4b55b3b84f27223fbd033e94e1e2df3` y la ejecución de P2-REC-001–003. Las observaciones de §§1–8 describen el estado anterior al correctivo y se conservan como evidencia histórica.

| Correctivo | Actuación | Comprobación del candidato fuente |
|---|---|---|
| P2-REC-001 | Registro terminológico: 43 estados de concepto y 49 campos `review_status` pendientes (16 principales y 33 anidados) reconciliados con la aprobación editorial de los 43 pares; no cambia ninguna definición, nota ni página de glosario. | 43/43 conceptos aprobados; 0 pendientes de los campos reconciliados; igualdad íntegra del contenido original al revertir únicamente los metadatos modificados y el comentario explicativo. |
| P2-REC-002 | BM-06 ES y EN v0.2: 18 entradas y anclajes añadidos a los 17 previos; registro y metadatos de BM-06 sincronizados con los 6 capítulos y sus 35 referencias. Capítulo 6 ES y EN v0.25: 36 enlaces de cita y 18 enlaces de bibliografía por idioma al destino consolidado; se preservan los 18 anclajes locales de cada versión, las fuentes y el texto aprobado. | 35/35 destinos únicos y presentes en cada idioma; los 35 identificadores y 6 relaciones coinciden; enlaces nuevos resuelven al anclaje fuente; contenido original recuperable revirtiendo únicamente los cambios de enlaces y metadatos. |
| P2-REC-003 | TV-REF-031: página del autor en lugar de URL directa obsoleta; conserva la revisión consultada de enero de 2024. TV-REF-025 y 036: registrar accesos alternativos al documento original; se conservan registro primario y DOI cuando existe. | 38 registros existentes conservados, sin alta o eliminación; únicamente los tres registros previstos modificados. |

El estado `author_approved` significa aquí aprobación interna editorial, no revisión científica, evaluación independiente por pares ni autorización de publicación. BM-06 permanece en borrador hasta la revisión bibliográfica del libro completo. Las comprobaciones son de documentos fuente, no del HTML publicado ni de accesibilidad en navegador. No se ha recuperado el PDF actual enlazado desde la página de los autores de TV-REF-031; se mantiene la evidencia de la revisión histórica. Las verificaciones detalladas de pasajes por apartado siguen siendo requisito de diseño de cada capítulo.

Se conserva el cierre editorial de Parte I, los once capítulos propuestos (7–17), cinco bloques didácticos, trece objetivos, siete ejes, cinco hilos narrativos, TV-CASE-001 y las 17 obligaciones de transferencia abiertas para desarrollo y verificación. Tras verificar el cambio contra GitHub, el paso 5 podrá darse por cerrado dentro de sus límites documentales y se procederá al paso 6: estabilización de la estructura detallada de Parte II. No se autoriza redactar el capítulo 7, alterar VALUE/Core, ampliar afirmaciones científicas ni publicar mediante esta decisión.

## 10. Verificación remota y cierre del paso 5 — 2026-12-27

Commit de ejecución `2d0903798f1ff903b7744bb60d63a763881d6d07` sobre `01058008a4b55b3b84f27223fbd033e94e1e2df3`: comparación GitHub PASS (1 commit por delante, 0 por detrás; 12 archivos modificados, exactamente los previstos). Relectura de la rama editorial: 12/12 contenidos idénticos al candidato y 12/12 SHA de blob coincidentes. P2-REC-001–003 cerrados en el alcance aprobado; paso 5 cerrado. Las reservas por apartado, revisión científica, HTML, accesibilidad y publicación permanecen separadas. Siguiente paso: estabilización de la estructura detallada de Parte II (6/7).
