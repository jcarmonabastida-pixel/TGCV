# R2-HV-003 · Criterio de experiencia de Dirección y revisión humana R4

**Versión:** 0.1 · 2026-12-21 (Europe/Madrid).  
**Estado:** Dirección autoriza la persistencia de los seis puntos de la propuesta y la consolidación de la revisión humana. Revisión en curso; observaciones provisionales, no acta de aceptación. No constituye mandato de implementación, aprobación de composiciones concretas, autorización presupuestaria, compra, publicación, integración, cierre WP ni sincronización TRACK.

## 0. Propósito y base

La web invita desde Home a conocer y probar el demostrador. Este debe poner en valor TGCV y alcanzar un estándar contemporáneo («state of the art») de calidad de interacción, experiencia de usuario y look & feel, no limitarse a exhibir capacidades técnicamente disponibles. Una primera sesión tediosa o visualmente pobre contradice esa invitación. La calidad se juzgará por tareas y resultados observables, no por el número de pruebas ni por calificativos estéticos.

Base exacta de revisión: rama `web/pt4-demostrador-integrado-r4-cd`, entrega `f60caa15878118b8d83ae423c2544089437bee54`, técnico probado `080883f98846063b5338d477dd2a4cc9bde5dc2f`. [Expediente R4](https://github.com/jcarmonabastida-pixel/TGCV/tree/f60caa15878118b8d83ae423c2544089437bee54/qa/pt4-r4-cd) y [Actions 50764001009](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50764001009): Chromium y WebKit favorables; Firefox failure por cierres Q28 en ambos intentos (cada perfil pasó en alguno, no acumulativo reproducible). La accesibilidad humana sigue pendiente. Los árboles web y workflow de entrega y prueba son idénticos según cotejo de Dirección. No convertir reservas ni PASS históricos en aceptación global.

Fuentes vinculantes: [Experience](TGCV_WEB_DEMONSTRATOR_EXPERIENCE.md), [instrumentos](instrumentos.md) §§36–46, [sistema visual](sistema-visual.md) §§64–79 y composiciones de fuente-original.pdf, [recorrido VALUE](recorrido-value.md), [registro FID](R2-FID-001-REGISTRO-CORRECTIVOS.md), [HV-001](R2-HV-001-REVISION-HUMANA-CONSOLIDADA.md), [aceptación A+B con reservas](R2-HV-002-ACEPTACION-AB-CON-RESERVAS.md), [mandato R4](R2-FID-004-MANDATO-CORRECTIVO-CD-v01.md). Este documento complementa los criterios canónicos; no sustituye requisitos literales ni altera reglas científicas. Las soluciones concretas se cotejarán con el diseño y serán aprobadas antes de implementación.

## 1. Estándar de experiencia e interacción

| Dimensión | Problema observado | Objetivo para la aceptación |
|---|---|---|
| Representación | Grafos desplazados por bloques de texto y controles | Superficie visual dominante, con configuración, operación e interpretación contextual. |
| Introducción de información | Formularios largos, repetición y falta de orientación | Edición contextual, ayudas y ejemplos, valores precargados o reutilizados de manera explícita y revisable. |
| Continuidad | Reintroducción manual de resultados de instrumentos previos | Selección y transferencia consciente de información y resultados con trazabilidad; no confundir escenarios con alternativas ni observaciones con valoraciones. |
| Comparación | Tablas fragmentadas, criterios desalineados, demasiado texto | Comparaciones alineadas y simultáneas; resultados/diferencias visibles, fundamento y límites en detalle accesible. |
| Aprendizaje | Bloque pedagógico que desplaza la representación o no corresponde al instrumento activo | Orientación compacta y contextual, conservación del progreso y retorno explícito, sin recorrido obligatorio. |
| Complejidad | Exceso de campos simultáneos | Profundidad progresiva Esencial/Ampliado/Técnico, edición eficiente, errores claros y continuidad de sesión. |
| Primera experiencia | Obligación práctica de configurar datos antes de obtener resultados | Casos preparados para explorar desde el primer momento; usuario descubre, actúa e interpreta sin transcribir el expediente. |
| Look & feel | Densidad, jerarquía, cortes de palabras y aprovechamiento irregular de superficies | Composición moderna y sobria, consistente con TGCV Web; tipografía, espaciado, alineación, contraste, estados interactivos y respuesta adaptativa coherentes. |

Preservar identidad TG #176B78 / CV #9C542F, tipografía IBM Plex Sans, tokens L1, temas y navegación compartida. Los estados visuales se distinguen semánticamente y por texto/símbolos además de color. No convertir identidad en código universal de éxito/error ni adoptar estética de videojuego/dashboard comercial. Accesibilidad equivalente por teclado y controles estructurados, foco, reflow, tacto y lector reales. El significado no depende de la geometría ni de animaciones. Medir legibilidad y uso de primera pantalla en las tres composiciones canónicas y anchuras 320/390/768/1024/1440/1920, ES/EN y temas; justificar excepciones por contenido. Sin imponer un grafo a un instrumento cuya representación pertinente sea matriz, secuencia u observación.

## 2. Tres experiencias de uso, un solo demostrador

- **Descubrir TGCV:** Diamond y CLINIC-001 preparados, propósito claro, acciones guiadas cortas, resultados visibles y descubrimientos desde la primera sesión, sin configurar todo el expediente.
- **Experimentar y aprender:** modificar datos e hipótesis existentes, condiciones, escenarios, alternativas y criterios; generar, comparar e interpretar resultados y límites, con retorno libre y sin pérdida de sesión.
- **Trabajar con un caso propio:** construcción progresiva de modelos y expediente, punto de partida mínimo o plantilla admitida, ejemplos contextuales, edición estructurada y acceso técnico.

Son experiencias de uso complementarias, no tres aplicaciones, no tres Stores ni nuevos modos obligatorios. Se conservan Guiado/Libre y Esencial/Ampliado/Técnico. Mantener entrada permanente con las tres opciones aprobadas y recuperación explícita; referencias inmutables, copias independientes. No introducir una barrera de registro de datos antes de probar los casos guía.

## 3. Precarga, reutilización y procedencia

Diamond: disponer de modelos y escenarios de referencia, alternativas de intervención, ejemplos de criterios/fundamentos, secuencias candidatas listas para simular y preguntas de interpretación. Reutilizar resultados válidos del motor (estado, escenario, modelo, revisión y procedencia); recalcular o advertir de obsolescencia al cambiar entradas. Ofrecer derivaciones como propuestas editables, con confirmación y sin mutar modelo ni expediente por mera navegación. No confundir accesibilidad local, alcanzabilidad, trayectorias candidatas, simulación y realización. No fabricar costes, riesgos, preferencias, autorizaciones ni puntuación universal de valor.

CLINIC-001: aprovechar el contenido metodológico canónico ya desarrollado (H1–H6, H-V1, VSM, O0–O4, evidencias, criterios, propuesta A7 y observaciones/valoraciones ilustrativas A8). Mantener ficción, procedencia, incertidumbre y formalización computacional pendiente; sin cómputo no autorizado, eficacia, causalidad o autorización real. Separar ejemplos formativos, datos aportados, cálculos, evidencia, juicio, decisión y permiso. A1–A8 y A5 transversal conservan identidad, revisión e independencia de borradores. La precarga no debe confirmar hipótesis ni decidir por el usuario.

En ambos, estado vacío intencional con explicación y acción siguiente, ejemplos editables, reutilización de unidades/contexto/observador y apoyo al registro posterior. No sobrescribir datos propios, autogenerar juicios o introducir resultados ficticios como reales. Caso propio admite ausencia de datos sin inventarlos.

## 4. Superficies de trabajo de los seis instrumentos

| Instrumento | Representación principal y criterio |
|---|---|
| Modelizar | Grafo VSM/Sistema/TGCV, edición e inspección contextual de entidades y relaciones, equivalencia estructurada, formalización y correspondencias revisables. |
| Experimentar | Comparador visual de escenarios e intervenciones, simultánea/diferencias/tabla, referencia efectiva y estado de vigencia. |
| Explorar | Grafo dinámico de accesibilidad y alcanzabilidad, trayectorias candidatas seleccionables, límites de enumeración y diagnóstico. |
| Evaluar | Matriz multidimensional interactiva con alternativas identificadas, criterios alineados, unidades/contexto/observador comunes, observaciones, riesgos, incertidumbre, contradicciones, abstención y fundamentos accesibles. Sin ranking universal ni convertir preferencia en autorización. |
| Realizar | Secuencias visuales, estados, transformaciones, condiciones, trazas y primer bloqueo; separar simulación, planificación A7, autorización y realización efectiva. |
| Valorar | Comparación de resultados y observaciones por perspectivas; dimensión, unidad, fuente, incertidumbre, efectos y ausencia de medidas/valoración; aprendizaje A8 sin borrar historial. |

Formularios de registro/edición subordinados a las superficies dominantes. Reutilizar campos, operaciones, validadores, sincronización y persistencia ya existentes; evitar reconstruir el núcleo. Antes de decidir qué se modifica, comprobar el alcance real de cada control y de las representaciones ya presentes.

## 5. Procedimiento del único correctivo consolidado e integrado

1. Terminar revisión humana R4 (Realizar, Valorar, recorridos Diamond/CLINIC, caso propio/recuperación, modos y profundidades, accesibilidad y web integrada; conservar reservas y resultados positivos ya observados).
2. Consolidar observaciones con casos, pasos, configuración, comportamiento, esperado, evidencia, FID/HV/AB-R afectados, prioridad y criterio de recepción; distinguir defecto, reserva, mejora y ampliación de alcance. Reconciliar evidencia histórica y nueva por ID y SHA.
3. Contrastar implementación y fuentes canónicas, recuperar composiciones originales; mantener lo aprobado y elevar conflictos o cambios de contrato.
4. Preparar un **único mandato consolidado de calidad de interacción, UX y look & feel**, con alcance, diseños de las superficies, navegación contextual, estados vacíos/precargados, edición, reflow, tareas representativas y criterios verificables. Priorizar tareas completas y calidad visual comparable a una app moderna; no una colección de parches ni mero cambio cosmético.
5. Presentar composiciones y criterios a Dirección antes de autorizar implementación. Incluir presupuesto por bloques, checkpoints y reserva; no iniciar automáticamente.
6. Implementar sobre candidato R4 exacto en rama aislada que se autorice, preservando motor, Store/coordinador, fixtures, contratos FCAPI/VAPI, trazabilidad, copias, protección científica y web integrada. Verificar cambios focalizados y pasada acumulativa final; resolver o delimitar Firefox Q28 sin disfrazar fallos. Entrega verificable con evidencias y revisión humana. No main/publicación/cierre/actualización TRACK sin autorización.
7. Tras estabilizar la experiencia, elaborar PT4.11 y PT2.7 de forma coordinada: guía práctica ES/EN con capturas reales de la versión finalizada, recorrido completo Diamond y CLINIC, casos propios desde cero, campos explicados, ejemplos cumplimentados, resultados esperados y su interpretación, limitaciones, recuperación y rutas alternativas. Guía no sustituye una interacción intuitiva. Aceptación final por Dirección conforme a PT4.11.

## 6. Presupuesto

Último control comunicado (durante E): 243 créditos visibles, cuota cinco horas 0 %, semanal 39 % disponible, reserva protegida 110. No es lectura posterior a la entrega ni telemetría de consumo atribuible. Dirección considerará inversión adicional si el alcance y la calidad prevista la justifican. Antes de cualquier decisión: confirmar cuotas/saldo, delimitar trabajo y estimar capacidad real, priorizar cuota ordinaria, preservar reserva y solicitar autorización expresa de cualquier compra o gasto adicional. No se autoriza recarga con este documento. No aumentar el gasto para acumular pruebas sin impacto en calidad de uso.

## 7. Registro humano R4 en curso

Observaciones realizadas por Dirección durante la revisión WSL del candidato indicado. El registro recoge hechos comunicados y propuestas provisionales; no supone que todas las comprobaciones hayan sido ejecutadas. Capturas aportadas en conversación por nombre de archivo, no binarios custodiados en este repositorio. Validar enlaces e identidad de evidencias antes del acta final.

| ID provisional | Observación constatada | Propuesta y cobertura pendiente | Vínculo orientativo |
|---|---|---|---|
| HV-R4-01 | Actividades guiadas desplazan grafo y representación deja de dominar. Diamond Modelizar, capturas image(20261221-091928).webp e image(20261221-091945).webp; confirmado transversalmente por Dirección. | Alta: orientación compacta junto a acciones pertinentes, representación dominante, reflexión/avance sin desplazarla. Cotejar ambos casos y seis instrumentos. | FID-01, FID-03, FID-05, AB-R03/04 |
| HV-R4-02 | CLINIC VSM: incorporaciones terracota y + en comparación, no diferenciadas en Deseada individual. | Media: estudiar consistencia de semántica de incorporación en Deseada si referencia aplicable, con símbolo/leyenda y sin confundir configuración con resultado computacional. | FID-03, FID-06, AB-R07/08 |
| HV-R4-03 | Rótulos pequeños y aristas/flechas visualmente próximas o solapadas en comparación VSM; captura image(20261221-093647).webp. Dirección confirma que Ampliar permite leer. | Mejorar vista Ajustar, geometría, rótulos y leyenda; no romper posiciones comunes ni inventar relaciones. | AB-R02/03/08 |
| HV-R4-04 | Selección de nodos e inspector contextual sincronizado funcionan. Pulsar flecha/etiqueta de relación VSM no responde; no se encuentra control alternativo de inspección. | Contrastar requisitos de edición/inspección de relaciones. Propuesta: inspección gráfica y estructurada equivalente con origen/destino/tipo/atributos reales. | FID-03, AB-R06 |
| HV-R4-05 | En Evaluar Guiado sigue visible actividad «¿Qué representa cada grafo?» de Modelizar, captura image(20261221-100358).webp. En Libre, actividades relegadas al final y plegadas (image(20261221-100605).webp). | Alta: coherencia instrumento/actividad y retorno explícito al progreso, sin imposición lineal. Conservar comportamiento Libre favorable. | FID-01, FID-02, FID-05, AB-R04 |
| HV-R4-06 | Evaluar: selector vacío sin alternativas registradas; registro manual de dos alternativas y cuatro observaciones funciona; tabla inferior no identifica alternativa, repite contexto y corta palabras (image(20261221-102625).webp). Después se constató comparación simultánea superior de tarjetas (image(20261221-110000).webp); textos extensos desplazan resultados y desalinean criterios. Estado «Valorado» requiere cotejar significado, pues se registraron observaciones, no juicio global. | Alta: no reconstruir lo existente; matriz comparativa dominante, alternativas explícitas, criterios alineados, datos y contexto común, detalles accesibles. Estado vacío orientado y vínculo explícito con escenarios/resultados sin equipararlos automáticamente. | FID-03-C09, FID-04-C06, mandato C Evaluar |
| HV-R4-07 | Dirección considera formularios tediosos, difíciles de interpretar y poco adecuados a una app moderna; durante prueba fue necesario asistencia paso a paso, reintroducción de contexto/observador/unidad y textos. Capturas image(20261221-100653).webp, image(20261221-101013).webp, image(20261221-101032).webp, image(20261221-101050).webp, image(20261221-101113).webp. | Alta transversal: precarga, reutilización, edición contextual y profundidad progresiva. Guía ilustrada posterior como complemento, no sustituto. | FID-01/03/05/06, PT4.11/PT2.7 |

### Comprobaciones favorables comunicadas, alcance acotado

- CLINIC VSM: lectura al ampliar comparación Actual/Deseada; cinco vistas visualmente distintas; selección e inspector de nodos actualizado al cambiar de nodo. No equivale a aceptación de todas las vistas/configuraciones, semántica o accesibilidad.
- Diamond Experimentar: desde actividad Introduce un cambio se restaura A→C, referencia Paso A→C deshabilitado y alternativa restaurada identificadas; comparación simultánea (image(20261221-095308).webp), estado C nuevo alcanzable y transición destacada, tabla con dos transformaciones, C y transición inicial añadidas; Dirección confirma referencia coherente. Leyendas duplicadas: mejora menor (una común cuando proceda). Localización de la acción requiere orientación; verificar acceso Libre sin recorrer guía.
- Diamond Explorar: escenario restrictivo, desde A solo A→B habilitada, A/B/D alcanzables y candidata A→B→D confirmados; variante restaurada con ambas rutas, resaltado de A→B→D y A→C→D (image(20261221-100128).webp e image(20261221-100254).webp); símbolo y trazo de candidata distinguidos de bloqueo. Mantener separación candidata/ejecución.
- Diamond Evaluar: registradas «Mantener la restricción» y «Restaurar A→C», criterios Alcanzabilidad (3/4 estados) y Trayectorias hacia D (1/2 candidatas), mismo contexto Modelo sintético Diamond desde A, observador Dirección, fundamentos y límites. No se evaluaron costes, riesgos ni efectos sobre valor. Resultado PARTIAL del instrumento: registro y comparación existentes, experiencia insuficiente.

### Pendientes de revisión y delimitación

- Completar Realizar y Valorar, los recorridos guiados completos de ambos casos, edición A1–A8, continuidad Libre/Guiado y tres profundidades.
- Entrada permanente, caso propio, guardado/exportación/importación/recuperación y siete entradas históricas del perfil WSL: cotejar identidades sin eliminar datos. R4 documenta correctivos y pruebas automatizadas favorables; revisión humana integral pendiente. Renombrar/eliminar casos requieren definición y autorización, no se presuponen implementados.
- Revisar formularios laterales y archivos JSON, foco/teclado/táctil/lector, reflow y temas/idiomas; reconciliar los ocho controles humanos y reserva Firefox Q28. Revisión integrada Home/Playground/MOI, navegación, buscador, libro PREVIEW_ONLY y legal.
- Cotejar matriz literal de 63 FID, 113 HV y ocho AB-R; no cerrar por conteos agregados. Prioridades y soluciones de este registro son propuestas a confirmar en consolidación; no iniciar Codex hasta recibir autorización del mandato único.

