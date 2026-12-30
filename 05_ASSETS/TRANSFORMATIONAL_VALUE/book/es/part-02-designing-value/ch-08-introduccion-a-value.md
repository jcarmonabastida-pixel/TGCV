---
content_id: TV-CH-08
language_pair_id: TV-CH-08
title: "Introducción a VALUE"
language: es
content_type: chapter
status: approved
version: 0.15
created: 2026-12-28
updated: 2026-12-30
authors: []
reviewers: []
summary: "Presenta la identidad, el propósito, los principios y la arquitectura de VALUE para coordinar la construcción deliberada de valor, distinguiendo método, investigación y tecnología de apoyo."
part: TV-P2
chapter: TV-CH-08
concepts:
  - TV-TERM-002
  - TV-TERM-003
  - TV-TERM-004
  - TV-TERM-005
  - TV-TERM-007
  - TV-TERM-008
  - TV-TERM-009
  - TV-TERM-010
  - TV-TERM-012
  - TV-TERM-014
  - TV-TERM-020
  - TV-TERM-023
  - TV-TERM-024
  - TV-TERM-025
  - TV-TERM-026
  - TV-TERM-028
  - TV-TERM-029
  - TV-TERM-030
  - TV-TERM-031
  - TV-TERM-033
  - TV-TERM-034
  - TV-TERM-035
  - TV-TERM-036
  - TV-TERM-037
  - TV-TERM-044
  - TV-TERM-045
  - TV-TERM-046
  - TV-TERM-047
prerequisites:
  - TV-CH-07
  - TV-CH-06
  - TV-P1-SYN
references:
  - TV-REF-039
  - TV-REF-040
  - TV-REF-041
  - TV-REF-042
source_assets:
  - 05_ASSETS/TRANSFORMATIONAL_VALUE/metadata/reviews/TV_CH_08_DIDACTIC_DESIGN_v0.1.md
  - 05_ASSETS/TRANSFORMATIONAL_VALUE/metadata/reviews/TV_CH_08_SECTION_SOURCE_MAP_v0.1.md
  - 05_ASSETS/Business_Translation/VALUE_METHODOLOGY_LIFECYCLE_001.md
  - 05_ASSETS/Business_Translation/VALUE_ARTIFACT_MASTER_SPECS_v0.1.md
  - 05_ASSETS/Business_Translation/VALUE_FICTIONAL_CASE_CLINIC_001_v1.1.md
  - 05_ASSETS/Business_Translation/TGCV_VALUE_VALUELABOS_IDENTITY_ARCH_v0.1.md
---

# Capítulo 8 — Introducción a VALUE

## Objetivos de aprendizaje

Al finalizar el capítulo, el lector debería ser capaz de:

1. Explicar el propósito y el alcance de VALUE como marco metodológico aplicado para orientar la construcción deliberada, repetible y sostenible de valor, distinguiéndolo de una teoría científica validada, una norma reconocida, una solución predeterminada y un producto tecnológico.
2. Relacionar la construcción de valor y la oportunidad de valor con las funciones del Value Construction Framework (VCF), el Value System Model (VSM) y Value Architecture, distinguiendo la capacidad de construcción de valor (CCV) de la propuesta exploratoria de evaluar aspectos de esa capacidad mediante el índice de valor sistémico (IVS).
3. Explicar los diez principios que orientan VALUE y reconocer sus consecuencias prácticas al comprender una oportunidad, contrastar las alternativas, justificar una decisión y aprender, distinguiendo los compromisos de diseño metodológico de las afirmaciones que requieren evidencia.
4. Reconstruir el ciclo operativo del VCF, distinguiendo ALIGN como entrada y marco de gobernanza de sus seis fases, relacionando las preguntas y funciones de cada fase con los artefactos A1–A8 e identificando el carácter transversal de A5, la evolución de A3 y los estados diferenciados de A7 como propuesta y como plan asociado a una ejecución explícitamente autorizada.
5. Justificar cuándo y por qué resulta necesario revisar una fase, modificar un registro o reconsiderar una decisión ante nueva evidencia, cambios de contexto o supuestos que dejan de sostenerse, manteniendo la coherencia y trazabilidad del trabajo sin duplicar registros ni presuponer una progresión lineal.
6. Interpretar las siete puertas de decisión del VCF (G0–G6) y justificar la acción siguiente según la evidencia, la incertidumbre, el alcance y la autoridad disponibles, distinguiendo seleccionar una alternativa, autorizar su diseño, autorizar preparativos operativos expresos y autorizar su ejecución, así como reformular, aplazar o detener la intervención.
7. Identificar los roles y responsabilidades mínimos de una intervención VALUE, distinguiendo facilitación, aportación de conocimiento, participación de las personas afectadas, decisión, ejecución y apoyo analítico, y justificar cómo pueden combinarse funciones sin perder claridad sobre quién aporta, verifica, decide y responde.
8. Explicar cómo llevar a cabo el trabajo metodológico con o sin herramientas digitales, distinguiendo los registros canónicos de sus vistas, mapas y plantillas, y justificando los requisitos de identidad, versión, procedencia, revisión y responsabilidad humana cuando intervienen herramientas analíticas o inteligencia artificial.
9. Explicar la relación de complementariedad entre TGCV, VALUE y ValueLabOS, distinguiendo investigación, metodología aplicada y ecosistema de apoyo, y argumentar por qué ni el modelado de las transformaciones accesibles, ni la aplicación de VALUE, ni los resultados de una intervención bastan por sí solos para demostrar la relación causal entre accesibilidad y valor realizado o la validez científica de TGCV.

## Introducción

En la [primera parte del libro](../part-01-understanding-transformation/synthesis-and-reflection.md) aprendimos a analizar un sistema atendiendo tanto a su funcionamiento como a sus posibilidades de transformación. En el [capítulo 7](ch-07-comprender-la-construccion-de-valor.md) avanzamos desde esa comprensión hacia la [construcción de valor](../../../glossary/es/construccion-de-valor.md): relacionamos las necesidades y los resultados deseados con el conocimiento, las capacidades y las condiciones del sistema, y examinamos las consecuencias que una intervención podría tener para distintas [partes interesadas](../../../glossary/es/parte-interesada.md). También distinguimos las posibilidades de construir valor de los resultados que se espera obtener y de los que efectivamente se alcanzan.

Estas distinciones nos permiten formular mejores preguntas, pero no nos indican por sí solas cómo organizar el trabajo necesario para responderlas. ¿Cómo pasar de una intención de construir valor a una intervención justificada, sin dar por supuesto qué transformación conviene realizar ni que necesariamente haya que intervenir? Para abordar esta cuestión necesitamos coordinar conocimientos, perspectivas, alternativas, evidencias y decisiones, así como aprender cuando aparecen nuevos conocimientos o cambian las condiciones del sistema.

Consideremos una clínica ambulatoria ficticia que recibe quejas por las demoras en la asignación de citas. Su dirección sospecha que existen dificultades de coordinación entre recepción, administración y los profesionales sanitarios, pero todavía desconoce sus causas. Mejorar el acceso oportuno a las citas podría ser valioso para los pacientes y sus cuidadores, siempre que se preservaran la calidad asistencial, la atención a quienes tienen mayores necesidades y unas condiciones de trabajo sostenibles para el personal. Identificar dónde se producen las demoras, comprender por qué se producen y determinar qué cambios podrían contribuir a reducirlas son tareas distintas. El propósito de la intervención no exige alterar los criterios clínicos de priorización ni presupone que una solución tecnológica sea necesaria.

El ejemplo plantea preguntas que no se resuelven proponiendo inmediatamente una solución. ¿Quién debe participar en su comprensión? ¿Qué información hace falta recabar y contrastar? ¿Qué capacidades y condiciones habría que examinar? ¿Quién puede decidir si conviene seguir investigando, diseñar una alternativa o realizar una intervención? Utilizaremos este caso a lo largo de la Parte II, a partir del [caso ficticio integral de acceso a citas](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-041). La clínica y las situaciones que estudiaremos son inventadas con fines didácticos. No constituyen datos sanitarios reales ni evidencia sobre la eficacia de una intervención o de VALUE.

VALUE propone una forma de estructurar ese esfuerzo. Es un marco metodológico aplicado, en evolución, que orienta la construcción deliberada, repetible y sostenible de valor. Articula un proceso operativo con un modelo del sistema estudiado, registros que conservan el conocimiento y las decisiones, y responsabilidades explícitas. Su [diseño metodológico integrado](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-039) y las [especificaciones de los artefactos](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-040) sirven de referencia para comprender esa arquitectura. El proceso no es una secuencia que haya que completar obligatoriamente: comprender mejor la situación puede justificar reformular una intención, volver a examinar una alternativa, aplazar una decisión o detener el trabajo. Si se llega a realizar una intervención autorizada, todavía será necesario analizar qué resultados se han observado, qué valor tienen y qué evidencias permiten atribuirlos a ella.

El capítulo presenta la identidad, el propósito, los principios y los componentes de VALUE antes de aprender a aplicarlos en detalle. Distingue el marco del programa de investigación TGCV y del ecosistema digital y colaborativo ValueLabOS (véase la [arquitectura de identidad TGCV–VALUE–ValueLabOS](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-042)). La posibilidad de aplicar la metodología con o sin herramientas digitales no elimina la necesidad de contrastar el conocimiento y asumir responsabilidades. Tampoco la aplicación del método garantiza que se construya valor ni demuestra, por sí sola, la validez científica de TGCV.

Al terminar este capítulo dispondremos de un mapa conceptual para entender cómo se organiza el trabajo de una intervención VALUE y cómo se relacionan sus fases, registros y decisiones. El ejercicio de aplicación permitirá reconstruir ese mapa y justificar cuál sería la siguiente acción razonable cuando la evidencia no basta para decidir. Sobre esa base, en el capítulo siguiente comenzaremos a trabajar el propósito, el alcance y el mandato que orientan una intervención.

## 8.1 Qué es VALUE y qué no es

### De una dificultad a un esfuerzo organizado

Volvamos a la clínica ficticia de la introducción. Si ante las quejas por las demoras en la asignación de citas la dirección propusiera adquirir una herramienta de gestión, ¿qué necesitaríamos saber para decidir si esa propuesta es adecuada?

Tal vez parte de la dificultad se deba a la coordinación entre recepción, administración y los profesionales sanitarios, como sospecha la dirección. Pero también podría relacionarse con la disponibilidad de recursos, con la manera de organizar el trabajo o con otras condiciones que aún no se conocen. Elegir una solución basándose únicamente en las quejas y en la sospecha inicial supondría dar por resueltas preguntas que todavía están abiertas.

Además, reducir las demoras no es el único aspecto que importa. Se pretende mejorar el acceso a las citas sin deteriorar la calidad de la atención, alterar los criterios clínicos de priorización ni imponer al personal una carga de trabajo insostenible. Para estudiar una posible transformación necesitamos comprender conjuntamente esas necesidades, las perspectivas de las personas afectadas y las condiciones que podrían favorecerla o limitarla.

El reto no consiste solamente en formular estas preguntas, sino en organizar un esfuerzo en el que las respuestas obtenidas, las alternativas consideradas y las decisiones adoptadas sean coherentes entre sí y puedan revisarse a medida que se aprende.

### Qué es VALUE y cuál es su propósito

**VALUE es el nombre de un marco metodológico aplicado de referencia, en evolución, orientado a desarrollar la capacidad de un sistema para construir valor de forma deliberada, repetible y sostenible.** Proporciona una estructura para comprender contextos y oportunidades, conectar conocimiento y evidencia, diseñar y contrastar alternativas, fundamentar decisiones, actuar cuando corresponda y aprender. Su utilización no garantiza la construcción de valor ni exige una herramienta digital específica.

Al nombre VALUE se asocia el descriptor de trabajo *Transformational Value Framework* (marco metodológico para la construcción de valor en sistemas cambiantes). El descriptor expresa la orientación del marco; VALUE es su nombre propio, no una sigla.

Lo denominamos **marco metodológico** porque establece una manera de organizar y relacionar el trabajo, sin prescribir de antemano qué transformación debería realizarse en cada sistema. El [diseño integrado de VALUE](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-039) establece esta arquitectura de referencia. El marco está en evolución: su aplicación, evaluación y revisión pueden aportar razones para perfeccionarlo.

Partimos del concepto de construcción de valor estudiado en el capítulo 7. Desde esta perspectiva, no se trata exclusivamente de obtener un resultado valioso en una intervención concreta. VALUE pretende contribuir a que el sistema desarrolle la [capacidad](../../../glossary/es/capacidad-del-sistema.md) de combinar conocimiento, capacidades y oportunidades para construir valor también en otras situaciones. El marco orienta el trabajo en ese sentido; que efectivamente se desarrolle esa capacidad dependerá de las condiciones del sistema, de cómo se aplique el método y de los resultados que puedan examinarse.

### Construir valor de forma deliberada, repetible y sostenible

Estas tres expresiones caracterizan la finalidad de VALUE y conviene distinguirlas.

- **De forma deliberada.** Hacer explícita la intención de construir valor, para quién y con qué criterios, de manera que oriente la exploración de posibilidades y la valoración de las alternativas. En el caso de la clínica, el propósito de facilitar el acceso a las citas no determina todavía qué cambio realizar.
- **De forma repetible.** Poder organizar nuevos esfuerzos de construcción de valor recurriendo al conocimiento, las capacidades y el aprendizaje adquiridos y revisándolos cuando sea necesario. Esto permite afrontar situaciones distintas sin imponer la misma solución ni esperar resultados idénticos. Si cambian las condiciones de la clínica, el equipo deberá reconsiderar qué transformaciones son pertinentes.
- **De forma sostenible.** Atender tanto a las condiciones que permiten mantener los beneficios como a la renovación de las capacidades necesarias para seguir construyendo valor. Como vimos en el [capítulo 7](ch-07-comprender-la-construccion-de-valor.md) (apartado 7.5), obtener una mejora en un momento determinado no garantiza su continuidad. En la clínica habría que considerar, entre otros aspectos, los costes, los riesgos y la carga de trabajo que supondría mantener una posible nueva práctica.

Estas orientaciones no son una definición distinta de la construcción de valor ni requisitos que deban cumplirse en todo proceso de construcción de valor. Expresan lo que VALUE pretende favorecer. Tampoco constituyen un resultado demostrado por el hecho de aplicar el marco.

### Qué no es VALUE y qué no garantiza

Comprender el alcance de una metodología también exige distinguir el trabajo que permite estructurar de aquello que no puede establecer por sí sola.

| VALUE no es… | Distinción |
|---|---|
| Una teoría científica validada | Propone organizar el trabajo de construcción de valor. Que sus componentes mantengan una relación coherente entre sí no demuestra su eficacia empírica ni verifica las hipótesis científicas sobre la transformación de los sistemas. |
| Una norma reconocida o una certificación | Constituye una arquitectura metodológica de referencia en evolución. Disponer de documentación metodológica no equivale a contar con reconocimiento, acreditación o adopción externa. |
| Una solución predeterminada o una receta universal | Orienta las preguntas, el contraste de alternativas y las decisiones teniendo en cuenta el [contexto](../../../glossary/es/contexto.md). No determina cuál debe ser la transformación ni obliga a realizarla. |
| Un producto tecnológico | Puede aplicarse mediante diferentes herramientas de trabajo, incluso sin software específico. Una herramienta puede facilitar la aplicación del método, pero no sustituye el conocimiento del sistema, la evidencia ni la responsabilidad de las personas que intervienen. |

La consistencia documental de un marco puede examinarse comprobando, por ejemplo, si sus componentes son compatibles y si permite relacionar una decisión con la información que la sustenta. Determinar si resulta útil en la práctica, en qué condiciones y con qué limitaciones requiere otras formas de evaluación. Son cuestiones relacionadas, pero una respuesta favorable a la primera no resuelve la segunda.

**Comprueba tu comprensión.** Considera las siguientes afirmaciones, referidas a la clínica ficticia. ¿Qué confusión introduce cada una?

| Afirmación | Interpretación razonada |
|---|---|
| «Ya sabemos que la demora se debe a la coordinación». | La dificultad de coordinación es una sospecha inicial, no una causa establecida. Debe contrastarse. |
| «VALUE nos dirá qué herramienta introducir». | VALUE orienta cómo comprender y contrastar alternativas y justificar una decisión. La elección de una herramienta sería una posible decisión, no una consecuencia automática del método. |
| «Si el equipo aplica VALUE, habrá construido valor». | Aplicar el método no demuestra que se hayan obtenido resultados valiosos. Habría que examinar los resultados, los criterios de valoración y las evidencias pertinentes. |
| «Sin ValueLabOS no podemos utilizar el marco». | Las herramientas digitales pueden apoyar el trabajo. No son un requisito para aplicar VALUE. |

### Situar el marco y preparar su arquitectura

La [arquitectura de identidad TGCV–VALUE–ValueLabOS](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-042) distingue tres elementos complementarios. TGCV desarrolla y contrasta conocimiento sobre las posibilidades y dinámicas de transformación de los sistemas; VALUE estructura el esfuerzo metodológico de construcción de valor; y ValueLabOS constituye un ecosistema digital y colaborativo previsto para facilitar la aplicación, la experimentación, la evaluación y la evolución del marco. VALUE no es una implementación obligatoria de una teoría ni depende de que se utilice ese ecosistema. Volveremos sobre esta relación al final del capítulo.

Ahora que hemos precisado el propósito y el alcance de VALUE, podemos preguntarnos qué elementos de trabajo necesitamos relacionar para hacerlo operativo. ¿Cómo conectar las oportunidades que se pretende comprender, el modelo del sistema, el proceso que orienta la intervención y las decisiones que lo gobiernan? El siguiente apartado presenta la arquitectura que articula esos elementos.

## 8.2 Propósito y arquitectura de un marco de construcción de valor

### Del propósito a una arquitectura de funciones

VALUE pretende orientar un proceso de [construcción de valor](../../../glossary/es/construccion-de-valor.md) y desarrollar la capacidad del sistema para llevarlo a cabo de forma deliberada, repetible y sostenible. ¿Qué elementos deben relacionarse para que ese propósito pueda orientar un trabajo concreto?

En el apartado 8.1 partimos de las demoras en la asignación de citas en una clínica ficticia. Queremos mejorar el acceso sin deteriorar la calidad de la atención ni las condiciones de trabajo y respetando los criterios clínicos de priorización. Pero aún no sabemos si las causas de las demoras se relacionan con la coordinación ni qué cambios serían adecuados. El propósito establece qué se pretende conseguir y permite reconocer una situación que merece ser estudiada; no constituye por sí mismo una solución ni un resultado logrado.

Una arquitectura metodológica relaciona varias funciones: comprender una oportunidad, organizar el trabajo, representar el sistema pertinente, contrastar alternativas y conectar las decisiones y las posibles actuaciones con los resultados esperados. Para entender VALUE necesitamos distinguir estas funciones y sus relaciones. No estamos describiendo todavía un orden obligatorio de actuación, un sistema informático ni una cadena de causas y efectos.

### Oportunidad de valor: ¿sobre qué situación trabajamos?

**Definición de trabajo — [Oportunidad de valor](../../../glossary/es/oportunidad-de-valor.md) (*Value Opportunity*)**

> Situación contextualizada en la que existe una posibilidad plausible de construir valor y que requiere comprensión, capacidades, hipótesis y contraste.

La oportunidad de valor es la unidad principal de trabajo de una intervención VALUE: la situación en torno a la cual dirigimos el esfuerzo de comprender, diseñar, decidir y aprender. Reconocerla supone algo más que identificar un síntoma o una necesidad. Debemos delimitar la situación y comprender por qué podría haber posibilidades de construir valor en ella, para quién y bajo qué condiciones.

En la clínica, las quejas por la demora son una señal inicial. La necesidad es mejorar el acceso oportuno a las citas, respetando las condiciones mencionadas. La oportunidad a examinar podría encontrarse en la gestión contextual de las solicitudes de citas: ¿hay posibilidades de mejorar el acceso y qué necesitaríamos comprender para evaluarlas? Todavía falta saber, entre otras cuestiones, dónde se originan las demoras y cómo repercuten sobre distintos grupos de pacientes.

Esta formulación mantiene abiertas las posibles alternativas. La adquisición de una herramienta sería, por ejemplo, una alternativa candidata que requeriría justificar su pertinencia; no es la oportunidad en sí. La reducción de las demoras sería un posible resultado deseado, no un resultado observado.

| Elemento | Distinción aplicada a la clínica |
|---|---|
| Señal inicial | Quejas sobre las demoras que invitan a examinar la situación. |
| Propósito | Mejorar el acceso oportuno preservando calidad asistencial, prioridad clínica y una carga de trabajo sostenible. |
| Oportunidad de valor | Posibilidad plausible de construir valor en el contexto de la gestión de citas, aún por comprender y contrastar. |
| Alternativa candidata | Una posible modificación del modo de gestionar las solicitudes, cuya adecuación habría que examinar. |
| Resultado esperado | Lo que se estima que podría obtenerse bajo unas condiciones y supuestos determinados, si se realizara una intervención basada en esa alternativa. |

Una oportunidad plausible no significa que se haya identificado una única [transformación accesible](../../../glossary/es/transformacion-accesible.md), que se haya establecido su [valor potencial](../../../glossary/es/valor-potencial.md) en las condiciones y con los criterios pertinentes, que se disponga de una estimación fundada de su [valor esperado](../../../glossary/es/valor-esperado.md) o que se disponga de autorización para actuar. El estudio puede conducir a varias alternativas, a reformular la oportunidad o a decidir que no conviene intervenir.

### Value Construction Framework (VCF): ¿cómo organizar el esfuerzo?

**Definición de trabajo — [Marco de construcción de valor (VCF)](../../../glossary/es/marco-de-construccion-de-valor.md) (*Value Construction Framework*)**

> Proceso operativo que guía la intervención desde la comprensión de una oportunidad hasta la acción y el aprendizaje.

El VCF es el proceso operativo dentro de VALUE. Propone una manera de organizar el trabajo mediante preguntas que deben responderse, fases con funciones diferenciadas, registros del conocimiento que se va adquiriendo y decisiones que permiten determinar cómo continuar. Así, la comprensión de una oportunidad orienta qué sistema estudiar; el conocimiento del sistema fundamenta el planteamiento y contraste de alternativas, y la evidencia obtenida ayuda a decidir qué hacer a continuación.

En la clínica supondría, por ejemplo, organizar el trabajo de comprensión de las demoras, recabar y relacionar información pertinente, plantear alternativas con sus supuestos y examinar qué evidencia permitiría adoptar una decisión justificada. Si faltase conocimiento relevante, podría ser necesario volver a comprender la situación antes de desarrollar una propuesta. Si no se justificase o autorizase la intervención, podría concluirse el trabajo sin ejecutarla.

El carácter operativo del VCF no significa que todas las intervenciones deban recorrer la misma trayectoria. Se puede aprender durante la indagación y el contraste de alternativas, aunque no se llegue a actuar. Una decisión de seguir estudiando una alternativa no equivale a autorizar su ejecución. Más adelante, al presentar el ciclo VCF y sus puertas de decisión, veremos cómo se articulan estas funciones y se conserva la trazabilidad de lo aprendido y decidido.

VCF no es otro nombre para el marco VALUE completo. Organiza **cómo se conduce el trabajo**; para conducirlo necesitamos también comprender **qué sistema se está estudiando** y cómo se relacionan sus elementos.

### Value System Model (VSM): ¿qué necesitamos comprender del sistema?

**Definición de trabajo — [Modelo del sistema de valor (VSM)](../../../glossary/es/modelo-del-sistema-de-valor.md) (*Value System Model*)**

> Modelo del sistema que se estudia: propósito, actores, necesidades, capacidades, conocimiento, relaciones, flujos, restricciones y resultados.

El VSM representa el [sistema de interés](../../../glossary/es/sistema-de-interes.md) pertinente a la oportunidad. Permite distinguir qué aspectos se conocen, cuáles están todavía por comprender y cómo se relacionan. Su alcance depende de las preguntas que orientan el trabajo; no se pretende representar exhaustivamente toda la organización.

La denominación «modelo del sistema de valor» no introduce una clase distinta de sistema. Se utiliza para designar el modelo que VALUE mantiene al estudiar una situación de construcción de valor. No es una función matemática que calcule el valor, el propio sistema real ni un modelo formal de TGCV.

El [diseño integrado de VALUE](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-039) distingue once familias de componentes que permiten representar diferentes aspectos del trabajo en el VSM:

| Familia de componentes | Qué permite comprender o representar en la clínica ficticia |
|---|---|
| Intención de valor | Propósito, oportunidad, grupos afectados, resultados esperados, criterios y restricciones. |
| Actores | Pacientes y cuidadores, personal de recepción, administración, profesionales sanitarios y responsables del trabajo que resulte pertinente. |
| Necesidades y tensiones | Acceso oportuno, calidad, prioridad clínica y posibles conflictos entre necesidades y objetivos. |
| Capacidades y recursos | Qué funciones podrían realizarse con los conocimientos, habilidades, procesos, recursos y soportes disponibles, y qué capacidades podrían faltar. |
| Conocimiento y evidencia | Qué información existe sobre las demoras, de dónde procede, qué se ha examinado y qué sigue siendo supuesto o cuestión abierta. |
| Relaciones | Cómo podrían relacionarse los actores mediante coordinación, intercambio de información o aprendizaje conjunto. |
| Flujos | Cómo se reciben, registran y tramitan las solicitudes, cómo se transmiten las decisiones y qué consecuencias tendría una interrupción de esos flujos. |
| Fricciones y restricciones | Posibles retrasos y bloqueos, dependencias, límites de recursos y reglas de priorización que habría que comprender. |
| Alternativas e hipótesis | Cambios que podrían considerarse, condiciones necesarias y efectos que se esperarían si se materializaran. |
| Decisiones y acciones | Qué se ha decidido, por quién, con qué autorización y qué se realizaría o se ha realizado, cuando corresponda. |
| Resultados y aprendizaje | Qué resultados podrían observarse si se realizara una intervención, qué efectos no previstos se identificarían y qué aprendizaje habría que conservar. |

Esta tabla identifica familias de elementos y preguntas de representación; no afirma que las posibles relaciones, capacidades o fricciones hayan sido comprobadas. Tampoco establece que deban cumplimentarse todos los componentes antes de examinar una oportunidad. En el modelo del caso importa representar lo pertinente, distinguir la situación actual de las alternativas propuestas, indicar en qué se basa una afirmación y hacer visibles las lagunas y discrepancias. Las relaciones deben tener un significado comprensible: una línea entre dos actores no basta para comprender qué intercambian o de qué dependen.

El modelo evoluciona con el conocimiento y las decisiones. Su estructura puede mantenerse mediante distintos soportes; las [especificaciones de los artefactos](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-040) establecen que las vistas deben reutilizar los mismos elementos subyacentes y que los cambios relevantes deben poder rastrearse. La formalización detallada de los tipos de elementos y relaciones sigue abierta. En el capítulo 11 estudiaremos cómo construir, revisar y utilizar el VSM.

#### Un modelo, varias vistas

Un modo de aprovechar el modelo consiste en observarlo desde perspectivas complementarias. Una vista selecciona y organiza elementos y relaciones pertinentes a una pregunta, sin crear por ello otro modelo del sistema.

| Vista del VSM | Para qué sirve |
|---|---|
| *Value System Map* (mapa del sistema de valor) | Vista principal que ofrece una representación de conjunto del sistema pertinente a la oportunidad. |
| *Value Network Map* (mapa de la red de valor) | Pone el foco en actores, relaciones e intercambios de conocimiento. |
| *Collective Intelligence Map* (mapa de inteligencia colectiva) | Hace visibles perspectivas, aportaciones de conocimiento, acuerdos, discrepancias y lagunas. |
| *Value Capability Map* (mapa de capacidades) | Distingue las capacidades actuales de las requeridas para determinadas funciones o posibles cambios. |
| *Value Flow Map* (mapa de flujos de valor) | Representa flujos, transiciones, bloqueos y pérdidas que interesa analizar. |

Por ejemplo, el personal de recepción de la clínica podría aparecer en la vista de red por sus relaciones con el equipo administrativo, en la vista de capacidades por las funciones que podría desempeñar y en la vista de flujos por su participación en el registro y transmisión de solicitudes. Las tres vistas hacen énfasis en aspectos diferentes del mismo elemento del modelo. Si al contrastar la información se descubre que se había atribuido a recepción una responsabilidad que corresponde a administración, habría que corregir la información compartida y revisar las vistas afectadas, no mantener tres versiones incompatibles de ese actor.

La noción de *Value Friction* permite identificar y clasificar fricciones relevantes, tales como un bloqueo o una dificultad de coordinación. En la clínica, si se comprobara que una transferencia de solicitudes entre recepción y administración se interrumpe, esa interrupción podría registrarse como una fricción; las quejas por demora no bastan para identificarla como causa.

*Value Gap* permite comparar, en su contexto, la situación actual con una deseada. Podemos examinar la diferencia entre el acceso a citas observado y el que se desea conseguir sin haber explicado todavía qué origina esa diferencia ni haber estimado el valor de reducirla. Estas nociones aportan formas de análisis dentro del VSM, no mapas obligatorios ni modelos adicionales que haya que mantener por separado.

### Value Architecture: ¿cómo se relacionan las piezas?

Se utiliza *Value Architecture* (arquitectura de valor) como noción de trabajo para designar el **diseño de conjunto que conecta el propósito, el modelo del sistema, las decisiones, la intervención y los resultados esperados**. La denominación y su alcance definitivo siguen en evolución. En su función integradora, la arquitectura relaciona el VSM con el proceso VCF para que la comprensión del sistema informe las alternativas y las decisiones, y para que las preguntas examinadas durante el proceso puedan orientar la revisión del modelo.

Pensemos en la relación entre el proceso y el modelo. Si durante el estudio de la clínica se plantea la hipótesis de que las demoras se relacionan con la forma de coordinar las solicitudes, el VCF ayudará a organizar cómo examinar esa hipótesis y qué decisión justificaría la evidencia. El VSM permitirá representar las relaciones, capacidades, flujos y lagunas de conocimiento pertinentes. Si la información obtenida contradice la hipótesis, deberá revisarse la comprensión del sistema y reconsiderarse el trabajo posterior. Esa conexión permite mantener la coherencia entre propósito, modelo, alternativas, decisión y resultados que se esperan obtener.

| Elemento de la arquitectura | Pregunta a la que ayuda a responder |
|---|---|
| Propósito y criterios | ¿Qué valor se pretende construir, para quién y en qué condiciones? |
| Oportunidad de valor | ¿Sobre qué situación contextualizada y aún por comprender se concentra el esfuerzo? |
| VCF | ¿Cómo organizar las preguntas, el contraste, las decisiones y el aprendizaje? |
| VSM | ¿Qué elementos y relaciones del sistema necesitamos comprender y revisar? |
| Value Architecture | ¿Cómo mantener coherentes el propósito, el modelo, el proceso, las decisiones, la posible intervención y los resultados esperados? |

Estas funciones se relacionan entre sí; no constituyen una cadena de etapas, una demostración causal ni una autorización para intervenir. La Value Architecture no sustituye al VCF o al VSM, ni requiere mantener un artefacto adicional que duplique sus contenidos.

### Capacidad de construcción de valor y eventual medición

El propósito de VALUE no se limita a construir valor en una situación aislada. Interesa también que el sistema desarrolle la **capacidad de construcción de valor (CCV)**: la capacidad de construir valor repetidamente y renovar las capacidades que lo hacen posible. Esta es una capacidad objetivo del marco, no un resultado que se obtenga automáticamente al aplicar la metodología.

En la clínica podrían interesar, además de los resultados de acceso a las citas, capacidades como comprender mejor las necesidades, conectar el conocimiento de los equipos, contrastar hipótesis y aprender de las decisiones para abordar nuevas situaciones. Si más adelante se realizara una intervención, habría que examinar qué cambios se han producido en las capacidades y qué condiciones permitirían mantenerlos o renovarlos. No basta con haber completado registros o celebrado reuniones para concluir que la CCV ha aumentado.

El **índice de valor sistémico (IVS)** es una propuesta para evaluar aspectos de la capacidad de construcción de valor. Constituye una línea de trabajo exploratoria, no una medida validada o lista para utilizarse. Su definición, dimensiones, indicadores, escalas y ponderaciones requieren desarrollo y evaluación. La CCV y el IVS no designan lo mismo: una es la capacidad que se pretende desarrollar; el otro sería un instrumento para evaluar aspectos de ella. El IVS tampoco mide por sí mismo el valor realizado ni constituye un requisito para aplicar VALUE.

Esta distinción remite a lo aprendido en los apartados 7.5 y 7.7 sobre sostenibilidad, medición y evaluación: disponer de indicadores no equivale a desarrollar capacidades, y medir una propiedad no resuelve automáticamente su valoración. En el capítulo 17 retomaremos estas cuestiones con mayor profundidad.

La figura 8.1 reúne las funciones de la arquitectura metodológica y las distingue de la capacidad que se pretende desarrollar.

![Esquema de VALUE que vincula la construcción de valor a un diseño de conjunto en evolución: propósito, oportunidad, VCF como proceso, VSM como modelo único observado mediante varias vistas, decisiones, posible intervención y resultados esperados. Una zona separada distingue CCV como capacidad objetivo e IVS como medición exploratoria no obligatoria ni validada.](../../../assets/diagrams/TV-DIA-100/source/value-architecture-functions.es.svg)

*Figura 8.1. Arquitectura de VALUE: funciones relacionadas y capacidad objetivo. VALUE relaciona el propósito y la oportunidad de valor con un proceso operativo (VCF) y un modelo compartido del sistema (VSM). Value Architecture es la noción de trabajo que integra estas funciones, mientras CCV representa la capacidad que se pretende desarrollar e IVS una propuesta exploratoria para evaluar aspectos de dicha capacidad. Las relaciones no implican una secuencia lineal ni valor garantizado.*

### Comprueba tu comprensión

Considera estas tres descripciones del trabajo que podría realizarse en la clínica ficticia:

1. Se pretende mejorar el acceso oportuno a las citas respetando las condiciones de calidad asistencial, prioridad clínica y carga de trabajo, y se examina si existen posibilidades plausibles de construir valor en la gestión de las solicitudes.
2. El equipo quiere organizar las preguntas que debe responder, el contraste de las hipótesis y las decisiones sobre cómo continuar.
3. Para algunas de esas preguntas, necesita representar las relaciones entre recepción, administración y los flujos de solicitudes, incluyendo aquello que todavía desconoce.

¿A qué funciones de la arquitectura corresponde cada descripción? ¿Cómo se relacionan? ¿Sería necesario crear modelos independientes para examinar las capacidades y los flujos, o calcular un IVS para estudiar la oportunidad?

**Respuesta razonada.** La primera descripción relaciona el propósito y la oportunidad de valor, sin prescribir una solución. La segunda corresponde al VCF: organiza el trabajo. La tercera corresponde al VSM: representa el sistema pertinente a ese trabajo. La arquitectura de conjunto conecta las tres funciones con las decisiones, la posible intervención y los resultados esperados de forma revisable. Las perspectivas de capacidades y flujos reutilizan un mismo modelo; no necesitan copias independientes. La CCV es lo que VALUE pretende desarrollar a través del tiempo y el IVS es una propuesta exploratoria para evaluar aspectos de ella, que no es obligatoria para trabajar sobre la oportunidad.

Disponer de componentes relacionados nos ayuda a organizar el trabajo, pero no garantiza por sí solo que se comprenda la situación con rigor, se contrasten las alternativas adecuadamente o se adopten decisiones justificadas. En el apartado siguiente examinaremos los principios que orientan la utilización de VALUE.

## 8.3 Los principios que orientan VALUE

Disponer de un proceso operativo, un modelo del sistema y registros de trabajo ayuda a organizar una intervención, pero no garantiza que las preguntas formuladas sean pertinentes, que se contrasten las hipótesis o que una decisión esté justificada. La metodología necesita explicitar los principios que orientan ese trabajo.

El [diseño integrado de VALUE](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-039) enuncia diez **principios metodológicos de referencia**. Son compromisos de diseño del marco: orientan la manera de comprender una situación, contrastar las alternativas, decidir, actuar cuando corresponda y aprender. No son leyes científicas demostradas ni condiciones cuyo mero cumplimiento garantice construir valor.

Para facilitar su comprensión, los presentaremos en cuatro grupos temáticos, respetando su denominación y orden. Los grupos no constituyen etapas del VCF: varios principios pueden orientar simultáneamente una misma actividad o decisión, y es posible volver a aplicarlos cuando cambien las condiciones o el conocimiento del sistema.

### Comprensión situada

**1. Comprender antes de prescribir.**

No elegir una solución antes de entender el contexto y la [oportunidad de valor](../../../glossary/es/oportunidad-de-valor.md). La comprensión previa permite reconocer qué necesidad se pretende satisfacer, qué aspectos del sistema están implicados y qué cuestiones siguen abiertas. Una petición de solución puede contener una hipótesis útil, pero no constituye evidencia de que esa solución sea la más adecuada.

En la clínica ficticia, las quejas por las demoras justifican examinar cuándo y dónde se producen, a quiénes afectan y qué se desconoce sobre sus posibles causas. La sospecha de problemas de coordinación no basta para decidir qué herramienta contratar o qué proceso modificar.

Comprender antes de prescribir no significa exigir certeza completa ni análisis ilimitado. El grado de comprensión necesario depende de la decisión que se pretende fundamentar. Puede ser suficiente para justificar un estudio más detallado y no para justificar una intervención. Reconocer esa diferencia permite continuar el trabajo sin confundir la investigación de una posibilidad con la selección de una solución.

**2. El valor es contextual.**

Especificar quién considera valioso qué resultado, en qué horizonte temporal y con qué restricciones. Como aprendimos en los capítulos 6 y 7, no basta con designar un resultado como mejora: es necesario precisar los criterios y las perspectivas desde las que se valora, y las condiciones en las que tendría significado.

Imaginemos que se propusiera evaluar el acceso a las citas mediante el tiempo medio de espera. Su posible reducción podría ser importante, pero no respondería por sí sola a preguntas sobre el acceso de pacientes con prioridad clínica, la calidad de la atención o la carga de trabajo del personal. Incluso sería posible que una misma alternativa tuviese consecuencias distintas para diferentes [partes interesadas](../../../glossary/es/parte-interesada.md).

Por ello, la intención de construir valor debe explicitar qué resultados interesan, a qué grupos afectan y qué condiciones deben preservarse. No se presupone que una mejora en un indicador compense un perjuicio en otro. Las restricciones vinculantes, como los criterios clínicos de priorización de la clínica, no se convierten en preferencias negociables por el hecho de considerar otros beneficios.

**3. El sistema importa.**

Analizar actores, conocimiento, capacidades, relaciones, flujos y bloqueos pertinentes, no solo departamentos o tecnologías aisladas. Los elementos de un sistema pueden contribuir a un resultado a través de sus relaciones; no podemos deducir el comportamiento del conjunto de suponer que un único componente funciona mejor.

En la clínica, si las solicitudes se acumulasen en recepción, interesaría comprender tanto las funciones que allí se realizan como las relaciones con administración, la disponibilidad de información y las condiciones que otros equipos deben satisfacer. La adquisición de un recurso no demostraría que el sistema ha desarrollado la [capacidad](../../../glossary/es/capacidad-del-sistema.md) necesaria para resolver las demoras.

Como vimos en 8.2, el [modelo del sistema de valor (VSM)](../../../glossary/es/modelo-del-sistema-de-valor.md) orienta la representación de aquello que es pertinente para comprender las preguntas de la oportunidad. No necesitamos representar toda la clínica ni considerar cada relación como una causa demostrada. Necesitamos delimitar el sistema y contrastar las relaciones que podrían ser relevantes para explicar y transformar la situación.

**4. El conocimiento debe conectarse.**

Facilitar la conexión entre perspectivas complementarias y hacer visibles los desacuerdos y las lagunas de conocimiento. Ningún participante tiene necesariamente acceso a toda la información necesaria para comprender una situación. Conectar conocimiento implica relacionar aportaciones con las preguntas del trabajo, conservar su procedencia y distinguir lo que está documentado de lo que se ha inferido o supuesto.

Las personas que tramitan las solicitudes de citas podrían aportar conocimiento sobre el proceso de recepción; los profesionales sanitarios, sobre las condiciones asistenciales y las reglas de prioridad; y los pacientes, sobre las dificultades que encuentran y las consecuencias de la espera. Si estas perspectivas discreparan acerca de dónde se originan los retrasos, el desacuerdo debería conservarse como cuestión a examinar, en lugar de ocultarlo mediante una síntesis que parezca concluyente.

Reunir participantes o compartir documentación no garantiza que exista una comprensión común, que se hayan identificado todas las restricciones ni que la evidencia sea suficiente. Tampoco todos los participantes tienen la misma autoridad para tomar decisiones. Interesa construir una representación que permita comprender aportaciones, lagunas y desacuerdos, identificar aquello que necesita contraste y determinar qué trabajo adicional merece realizarse.

### Contraste y decisión

**5. Las alternativas son hipótesis.**

Al formular una alternativa, explicitar qué tendría que ser cierto para que contribuyese a los resultados deseados y qué evidencia podría respaldar o contradecir esa expectativa. Una propuesta es una posibilidad de transformación cuyo comportamiento y consecuencias aún necesitan contrastarse, no una predicción confirmada.

Supongamos que alguien propusiera modificar la forma de seguir las solicitudes de citas pendientes. Para examinar esa alternativa habría que preguntarse cómo podría contribuir a mejorar el acceso, qué capacidades y condiciones requeriría, qué efectos no deseados podrían aparecer y qué información permitiría reconsiderar la hipótesis. Si las evidencias mostraran que la dificultad se encuentra en otras condiciones y no en el seguimiento de solicitudes, la propuesta podría dejar de estar justificada.

La plausibilidad de una alternativa permite estudiarla; no demuestra que la transformación sea accesible, que sus resultados sean alcanzables o que su valor esperado vaya a realizarse. El contraste debe permitir mantener, modificar o descartar la alternativa, no limitarse a buscar argumentos favorables a una solución elegida de antemano.

**6. La decisión debe ser trazable.**

Registrar los criterios, la evidencia, las incertidumbres, quién decide y las razones que fundamentan la decisión. Una decisión trazable permite reconstruir por qué se consideró apropiada, qué se sabía en ese momento, qué cuestiones permanecían abiertas y qué actividades están comprendidas en su alcance.

Si se seleccionara una alternativa de seguimiento de citas, por ejemplo, debería quedar claro qué se ha decidido y qué actuación, en su caso, se ha autorizado. No son equivalentes seleccionar, autorizar el desarrollo del diseño, autorizar preparativos operativos y autorizar la ejecución. El alcance de una autorización no puede ampliarse por inferencia. Veremos cómo se conserva esta distinción en los registros del ciclo (apartado 8.4) y cómo orienta las decisiones (apartado 8.6).

Documentar una decisión no demuestra que sea correcta. Hace posible examinar su fundamento y revisarla cuando cambie el conocimiento. Si se descubre que la información utilizada para justificarla no era suficiente, deberá conservarse la decisión anterior junto con las razones y la responsabilidad de su revisión. Las [especificaciones de los artefactos](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-040) establecen esta conservación de procedencia, identidad, estado e historial.

Comprender antes de prescribir y contrastar las alternativas no obliga a aplazar indefinidamente una decisión. La trazabilidad permite justificar cuál es la siguiente actuación legítima, incluso cuando esta consiste en reformular, aplazar o detener el trabajo.

### De la acción al aprendizaje

**7. La ejecución y la adopción cuentan.**

Un diseño o recomendación no equivale a un resultado realizado. Si se autoriza y lleva a cabo una intervención, interesa comprender qué se hizo efectivamente, bajo qué condiciones, cómo se incorporó el cambio al funcionamiento del sistema y qué resultados se observaron.

Consideremos la posibilidad hipotética de introducir una herramienta de gestión de citas. Que exista una propuesta documentada, que se adquiera la herramienta o incluso que se instale no demostraría que las personas la utilizan en su trabajo ni que el funcionamiento de la clínica haya cambiado en la forma esperada. Si los equipos la incorporasen a sus actividades, todavía habría que examinar los resultados, por ejemplo, qué sucede con el acceso a las citas, la atención prioritaria y la carga de trabajo. La adopción tampoco prueba por sí sola que esos resultados sean valiosos.

Esta distinción es importante para relacionar el valor esperado con el [valor realizado](../../../glossary/es/valor-realizado.md) y para examinar los posibles efectos de la intervención. No significa que todo trabajo realizado con VALUE deba culminar en una ejecución. Una oportunidad puede reformularse o descartarse de manera justificada, y el equipo puede adquirir conocimiento durante su estudio. En tal caso, se describirán los avances efectivamente realizados, no resultados de una intervención que no se ha ejecutado.

**8. Aprender significa cambiar capacidad.**

El aprendizaje organizativo que se pretende promover mediante VALUE debe poder traducirse en cambios de prácticas, criterios, herramientas o relaciones, no limitarse a acumular información documentada. El propósito es desarrollar la capacidad del sistema para actuar, comprender, decidir y adaptarse en situaciones futuras.

En el estudio de la clínica, podría descubrirse que los participantes necesitan distinguir mejor las fuentes de información sobre demoras. Aprender de esa constatación podría llevar a revisar cómo se reúnen y contrastan los registros o cómo se relacionan los conocimientos de los equipos. Ese aprendizaje puede producirse antes de decidir una intervención. Si posteriormente se realizara una intervención autorizada, el examen de sus resultados y efectos podría aportar otro tipo de aprendizaje, basado en lo observado durante su realización.

Conviene distinguir disponer de información, comprender algo nuevo y modificar efectivamente una capacidad del sistema. Documentar una lección no demuestra por sí mismo que la capacidad de construcción de valor (CCV) haya cambiado. Habría que examinar cómo se ha incorporado lo aprendido y bajo qué condiciones puede utilizarse o renovarse en situaciones posteriores. No se presupone que se haya alcanzado un nivel de capacidad concreto.

### Apoyos y límites de las afirmaciones

**9. La tecnología y la IA apoyan el proceso.**

Las herramientas digitales y la inteligencia artificial pueden ayudar a organizar información, consultar registros, relacionar aportaciones de conocimiento, formular preguntas y examinar hipótesis. No sustituyen la verificación, el juicio ni la responsabilidad de las personas que intervienen. Su utilización debe conservar la procedencia de las afirmaciones que se incorporan al trabajo y permitir su revisión.

Si en la clínica se utilizara una herramienta de IA para sintetizar información sobre las demoras, su respuesta podría ayudar a identificar cuestiones que merece la pena investigar. Sin embargo, antes de incorporar una conclusión al VSM o utilizarla para fundamentar una decisión, habría que examinar de dónde procede, comprobar que representa correctamente la información disponible y reconocer sus posibles errores o lagunas. Una respuesta generada por una herramienta no acredita por sí misma la causa de las demoras ni concede autoridad para decidir qué hacer. En especial, trabajar sobre la gestión de citas no implica automatizar decisiones clínicas ni alterar sus criterios de prioridad.

La metodología puede aplicarse sin software específico. El papel de la tecnología depende de cómo contribuya a las funciones del trabajo, sin reducir las operaciones de VALUE a las características de un producto. Estudiaremos más adelante cómo utilizar soportes manuales y digitales de manera coherente.

**10. Las afirmaciones no exceden la evidencia.**

No asumir que disponer de más información, alternativas o capacidades produce automáticamente más valor, ni establecer relaciones causales sin evaluación adecuada. Es necesario distinguir lo que se observa, lo que se infiere razonadamente, lo que se supone o se espera y lo que se desconoce.

Si, en un escenario hipotético posterior a una intervención autorizada, los tiempos de espera de la clínica disminuyeran, esa observación no bastaría para atribuir la mejora a la intervención. Habría que examinar qué se ha medido, respecto de qué situación de referencia, si las condiciones son comparables y qué otras explicaciones podrían contribuir al cambio. También habría que valorar ese resultado desde las perspectivas y criterios pertinentes; por ejemplo, examinar si se han preservado la prioridad clínica y las condiciones de trabajo.

La ausencia de información sobre un perjuicio tampoco constituye evidencia de que el perjuicio no exista. La fuerza de una afirmación debe corresponder al conocimiento y a la evidencia disponibles. El mero uso de VALUE no prueba que el marco haya producido un resultado, del mismo modo que los resultados de una intervención no bastan para validar las hipótesis científicas de TGCV.

### Comprueba tu comprensión

Imagina una reunión sobre la clínica ficticia. Una persona plantea:

> «Como ha habido quejas y sospechamos problemas de coordinación, contratemos una herramienta nueva; una síntesis generada por IA confirma que esa es la mejor opción, así que, una vez acordada, podemos anunciar que hemos mejorado el acceso».

Otra persona pregunta qué efectos tendría sobre la prioridad clínica y la carga de trabajo, y admite que no conoce la calidad de los registros disponibles.

Identifica al menos cuatro principios de VALUE que sean relevantes, explica qué afirmaciones no están respaldadas y plantea cómo reformularías el siguiente paso sin introducir nuevos supuestos.

**Respuesta razonada.** Los principios se complementan y permiten distinguir varios problemas en el razonamiento:

- **Comprensión del sistema y conexión de conocimiento (principios 1, 3 y 4).** Las quejas y la sospecha de dificultades de coordinación no demuestran la causa de las demoras. Habría que recabar y contrastar información, incluyendo las perspectivas pertinentes y la calidad de los registros.
- **Valor contextual (principio 2).** Precisar qué significa mejorar el acceso para las partes afectadas, en qué horizonte y bajo qué condiciones; preservar la prioridad clínica, la calidad asistencial y una carga de trabajo sostenible.
- **Alternativas como hipótesis (principio 5).** La herramienta sugerida es una posibilidad que debe examinarse, no una solución seleccionada de antemano. Habría que explicitar qué tendría que ser cierto para que contribuyera al propósito.
- **Apoyo tecnológico y evidencia (principios 9 y 10).** Una síntesis generada por IA no confirma por sí sola que la herramienta sea adecuada. Sus afirmaciones deben contrastarse con fuentes y evidencia correspondientes a la situación.
- **Decisión trazable (principio 6).** Justificar qué indagación o eventual trabajo de diseño se propone, qué conocimiento falta, quién puede decidir y qué se autoriza exactamente.
- **Ejecución, adopción y aprendizaje (principios 7 y 8).** Acordar la compra de una herramienta no demuestra su adopción, un resultado observado ni un cambio de capacidad. Es posible aprender durante el estudio de la oportunidad sin haber realizado la intervención.

Una siguiente actuación razonable sería delimitar y comprender mejor la oportunidad, contrastar la información disponible y determinar qué evidencia falta para justificar una decisión. No se puede todavía concluir que deba adquirirse la herramienta, ni afirmar que se ha mejorado el acceso. El ejemplo muestra que los diez principios pueden orientar conjuntamente el trabajo, sin establecer una correspondencia exclusiva con fases determinadas.

Una vez entendido qué criterios metodológicos orientan VALUE, necesitamos examinar de qué manera el [VCF](../../../glossary/es/marco-de-construccion-de-valor.md) organiza las preguntas, los registros, el proceso de trabajo y las decisiones. Ese será el propósito del apartado siguiente.

## 8.4 El ciclo VCF: ALIGN como entrada y gobernanza, seguido de seis fases

Los principios que acabamos de estudiar orientan el razonamiento durante una intervención VALUE. El [Value Construction Framework (VCF)](../../../glossary/es/marco-de-construccion-de-valor.md) convierte esa orientación en un ciclo de trabajo que ayuda a relacionar las preguntas que se plantean, el conocimiento que se adquiere, las alternativas que se consideran y las decisiones que se adoptan.

Para comprenderlo conviene distinguir dos aspectos: las **funciones del trabajo**, organizadas mediante la entrada ALIGN y seis fases de referencia, y los **registros metodológicos**, que permiten conservar y relacionar la información y las razones que sustentan el trabajo. Una fase no consiste simplemente en completar un registro, y la existencia de un registro no demuestra que la función correspondiente se haya realizado adecuadamente.

### ALIGN: alinear antes de comprometerse

Retomemos la clínica ficticia. Antes de iniciar una indagación sobre las demoras necesitamos aclarar qué se pretende conseguir, cuáles son los límites del trabajo, qué personas deberían participar y quién puede adoptar las decisiones que se necesitarán.

**ALIGN — Alinear valor** establece la entrada y el marco de gobernanza del trabajo: ¿qué valor buscamos, para quién y qué decisión hay que apoyar? Alinear significa explicitar y acordar suficientemente el propósito, el alcance, los actores clave y grupos afectados, los criterios de valor, las restricciones y la responsabilidad de decidir. En la clínica, el propósito de facilitar el acceso a las citas debe convivir con la calidad asistencial, los criterios clínicos de priorización vigentes y unas condiciones de trabajo sostenibles.

Este acuerdo proporciona una referencia para orientar las preguntas y juzgar si una alternativa o una decisión responde al propósito. No implica que se haya determinado la oportunidad con suficiente profundidad, que exista una solución acordada ni que se autorice su ejecución. El propósito y las condiciones del trabajo pueden requerir revisión cuando se adquiere conocimiento o cambian las circunstancias.

ALIGN se documenta mediante un único registro, **A1 — Value Intent**, que mantiene esa intención de valor y sus condiciones a lo largo del trabajo. No es una séptima fase del recorrido ni una actividad de la que desaparezca la necesidad una vez iniciada la indagación. En el capítulo 9 estudiaremos cómo se establece, documenta y revisa ese mandato.

### Seis preguntas, seis funciones del trabajo

El [diseño integrado de VALUE](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-039) establece seis fases de referencia del VCF, conservando explícitamente la función de decisión entre el diseño y la eventual ejecución. La tabla presenta la pregunta que guía cada fase y la información mínima que se pretende obtener mediante su trabajo.

| Fase | Pregunta guía | Función y salida mínima |
|---|---|---|
| **SENSE — Percibir y descubrir** | ¿Qué está ocurriendo y qué oportunidad merece atención? | Examinar señales, necesidades, contexto, personas afectadas y preguntas abiertas; delimitar una oportunidad contextualizada que merezca ser comprendida. |
| **CONNECT — Comprender e integrar** | ¿Cómo funciona el sistema y qué conocimiento debe conectarse? | Construir una representación compartida del sistema pertinente: actores, capacidades, relaciones, flujos, fricciones y lagunas de conocimiento y evidencia. |
| **DESIGN — Diseñar alternativas** | ¿Qué opciones plausibles podrían responder a la oportunidad? | Formular alternativas, hipótesis de valor, supuestos, riesgos y diseños preliminares, explicitando las condiciones que habría que contrastar. |
| **DECIDE — Decidir con evidencia** | ¿Qué opción o prueba está justificada ahora? | Adoptar y documentar una decisión justificada a partir de criterios, evidencia, incertidumbre y autoridad: investigar más, seguir diseñando, probar si se autoriza, reformular, aplazar o no continuar. |
| **ACT — Ejecutar y adoptar** | ¿Qué hace falta para llevar la decisión a la práctica? | Solo cuando exista autorización explícita de ejecución, concretar el plan y los responsables, y registrar lo realizado, las condiciones, las desviaciones, la adopción y los resultados observables. |
| **LEARN — Aprender y renovar** | ¿Qué hemos aprendido y qué debe cambiar en la capacidad del sistema? | Revisar lo aprendido respecto de la intención y los criterios, los resultados observados si los hay, las limitaciones, las capacidades a renovar y la decisión sobre cómo continuar. |

El orden **SENSE → CONNECT → DESIGN → DECIDE → ACT → LEARN** describe un recorrido de referencia. No implica que todas las intervenciones deban recorrerlo entero ni que una fase quede definitivamente cerrada al comenzar otra. Por ejemplo, al diseñar una alternativa puede advertirse que aún no se comprenden algunas relaciones del sistema y sea necesario volver a CONNECT.

La distinción entre DESIGN, DECIDE y ACT es esencial: diseñar una alternativa no equivale a decidir que conviene realizarla, ni a autorizar su ejecución.

En la clínica ficticia, los principios del apartado 8.3 orientan conjuntamente las seis funciones. Comprender la dificultad de acceso ayuda a identificar qué sistema estudiar; su representación permite formular alternativas atendiendo a las relaciones y restricciones pertinentes; el contraste de hipótesis informa la decisión. Si se justificase y autorizase una intervención, podrían observarse sus resultados y aprender de ellos. El aprendizaje adquirido durante el estudio también puede justificar reconsiderar la oportunidad o detener el trabajo antes de ejecutar.

### Los ocho artefactos canónicos: qué conocimiento se conserva

El ciclo necesita conservar información que pueda ser examinada, actualizada y relacionada. Llamaremos **artefacto**, en este contexto metodológico, al registro que mantiene la información y el razonamiento correspondiente a una función del trabajo, con identidad y trazabilidad. No es necesariamente un archivo, una ficha impresa, una pantalla ni un documento de un formato determinado.

Una ficha de trabajo puede ayudar a crear o consultar un registro; un mapa puede representar parte de su contenido. Lo importante es que se conserve una referencia común a la información. Por ejemplo, una intención de valor puede expresarse en una plantilla visual y consultarse en un documento, sin necesidad de mantener dos intenciones independientes.

VALUE normaliza ocho artefactos por sus funciones de gestión. La tabla conserva sus nombres originales, identifica su denominación descriptiva en español y explica qué información mantienen y qué relación guardan con el ciclo.

| Artefacto | Función | Relación con el VCF |
|---|---|---|
| **A1 — Value Intent** (intención de valor) | Explicitar qué se pretende conseguir y para quién, los criterios, el alcance, las condiciones y restricciones y la decisión que se necesita apoyar. | ALIGN; referencia revisable para comprender la oportunidad, comparar alternativas y examinar resultados y aprendizaje. |
| **A2 — Value Opportunity Brief** (ficha de oportunidad de valor) | Describir la oportunidad en su contexto: señales, necesidades, personas afectadas, fuentes, posibles efectos, preguntas abiertas y supuestos. | SENSE; informa las preguntas y el alcance del modelo del sistema. |
| **A3 — Value System Model** (modelo del sistema de valor, VSM) | Representar el sistema pertinente a la oportunidad, sus elementos y relaciones, capacidades, perspectivas, flujos, condiciones y lagunas, distinguiendo situación actual y propuesta. | Principalmente CONNECT; evoluciona durante todo el ciclo, mediante un modelo único con vistas compartidas. |
| **A4 — Value Hypothesis & Options Record** (registro de hipótesis de valor y alternativas) | Conservar alternativas, hipótesis de valor, supuestos, capacidades requeridas, condiciones de descarte, riesgos y efectos esperados. | DESIGN; relaciona oportunidad y modelo con el contraste de alternativas mediante evidencia. |
| **A5 — Evidence Record** (registro de evidencia) | Relacionar las afirmaciones e hipótesis con las fuentes, métodos, calidad, limitaciones, contradicciones, estados y lagunas de la evidencia. | Transversal a todas las fases, especialmente DESIGN y DECIDE. No constituye una fase adicional. |
| **A6 — Value Decision Record** (registro de decisión) | Conservar los criterios, las alternativas consideradas, la evidencia y la incertidumbre pertinentes, las razones, el responsable, el alcance autorizado y las condiciones de revisión. | DECIDE; documenta qué decisión se ha adoptado y qué siguiente actuación, en su caso, está expresamente autorizada. |
| **A7 — Value Blueprint & Delivery Plan** (diseño de la intervención y plan de ejecución) | Desarrollar el diseño de la alternativa cuando corresponda y se autorice, especificando cambios, capacidades, recursos, dependencias, responsables, riesgos y medidas previstas. Con autorización de ejecución explícita, mantener el plan y el registro de lo realizado y sus desviaciones. | DESIGN y ACT, con estados distintos y un único registro que conserva su identidad e historial. |
| **A8 — Value Learning Record** (registro de aprendizaje) | Recoger lo aprendido, contrastar los resultados observados si los hay con la intención y los criterios, examinar efectos y límites de atribución, y fundamentar qué capacidades necesitan renovación y cómo continuar. | LEARN; el aprendizaje puede llevar a revisar otros registros y decisiones. |

La correspondencia es funcional, no una asignación rígida de un artefacto a cada fase. No se crean ocho tareas que deban cumplimentarse en orden. Los registros pueden ser parciales o estar en revisión; lo importante es qué permiten comprender y con qué fundamento apoyan la decisión pertinente.

Según las [especificaciones de los artefactos](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-040), cada registro debe poder identificarse de manera estable, con su versión, estado, responsable, fecha, procedencia, relaciones con otros registros e historial de cambios relevantes. También debe distinguir la observación, su fuente, la inferencia, la hipótesis, el supuesto, la decisión y el resultado observado. Estos controles permiten recuperar qué conocimiento estaba disponible y qué se desconoce, sin convertir un registro documentado o aceptado para el caso en una afirmación validada universalmente.

La normalización distingue los registros de los medios que ayudan a elaborarlos y utilizarlos. Por ejemplo, una técnica de exploración de señales puede ayudar a identificar información relevante para A2; una herramienta de exploración de escenarios puede ayudar a examinar las hipótesis de A4, sin conferir a sus resultados por sí sola el carácter de evidencia validada; una tabla de comparación de alternativas puede facilitar el razonamiento documentado en A6; y un informe puede comunicar a otras personas información procedente de los registros. En cada caso, el medio sirve a una función metodológica y no constituye una nueva fuente canónica de información. Su pertinencia depende de la situación y de la decisión que se necesita apoyar; ninguno es obligatorio por el hecho de aplicar VALUE. Los capítulos posteriores introducirán las técnicas y herramientas pertinentes cuando se explique la función que desempeñan.

### Un modelo que evoluciona y evidencia transversal

Dos artefactos permiten apreciar por qué el ciclo no debe interpretarse como una cadena de documentos que se cierran sucesivamente.

El **A3 — VSM** adquiere especial protagonismo en CONNECT, cuando se necesita comprender el sistema. Pero el [modelo del sistema de valor](../../../glossary/es/modelo-del-sistema-de-valor.md) no queda fijado al pasar a DESIGN. Puede necesitar revisión al identificar una capacidad requerida por alguna alternativa, examinar una hipótesis, adoptar una decisión o aprender de una intervención. Las vistas del modelo, estudiadas en 8.2, reutilizan los elementos subyacentes; una actualización pertinente modifica el modelo compartido, no genera un nuevo VSM para cada fase.

En la clínica, supongamos que una relación de coordinación entre dos equipos se hubiera incluido inicialmente en el VSM como hipótesis. Si durante el estudio apareciera información que la contradijera, habría que conservar esa evidencia y revisar la relación representada, así como las hipótesis o alternativas que dependen de ella. El modelo y las decisiones se benefician de conservar la procedencia y el estado del conocimiento.

El **A5 — Evidence Record** cumple precisamente una función transversal. Puede relacionar una afirmación sobre la oportunidad con una fuente desde SENSE, informar la representación del sistema en CONNECT, apoyar o contradecir hipótesis en DESIGN, sustentar decisiones en DECIDE y documentar observaciones de una ejecución o aprendizaje posterior cuando los haya. No constituye una fase adicional de validación que comience al terminar DESIGN. El examen de evidencia es una actividad que puede realizarse durante todo el ciclo.

La trazabilidad relaciona los registros. Por ejemplo, la cadena documental mínima de referencia puede expresarse así:

**A1 → A2 → A3 → A4 ↔ A5 → A6 → A7 → A8**

Estas conexiones indican procedencia y dependencias de información, no temporalidad estricta ni causalidad. A4 relaciona alternativas e hipótesis con la oportunidad y el modelo; A5 permite examinar qué evidencia las apoya o contradice; A6 fundamenta la decisión con los criterios y la evidencia pertinentes; A7 remite a la decisión que autoriza el trabajo que se pueda llevar a cabo; y A8 relaciona lo aprendido con la intención y los criterios iniciales, las decisiones y lo efectivamente observado. A5 puede informar cualquier artefacto, A3 evoluciona y el aprendizaje puede motivar una nueva revisión de A1, A2, A3 u otros registros.

En particular, no se debe interpretar la posición de A5 en el esquema como el momento en que comienza a recabarse evidencia. Una ausencia de información no se registra como evidencia favorable y una conexión documental entre una decisión y un resultado no demuestra que la decisión haya causado ese resultado.

### Diseño, autorización, realización y aprendizaje

La relación entre DECIDE y ACT merece especial atención. Una alternativa puede haber sido seleccionada porque resulta pertinente desarrollar su diseño, pero esa selección no autoriza por sí misma ninguna actividad posterior. La autoridad competente debe especificar qué actuación habilita, con qué alcance y condiciones.

El **A6 — Value Decision Record** conserva esta distinción. El registro **A7 — Value Blueprint & Delivery Plan** mantiene un único diseño y plan cuya disposición depende de lo autorizado. Podemos distinguir:

| Situación | Implicación para A7 y el trabajo |
|---|---|
| Se selecciona una alternativa, sin autorización de trabajo posterior | A6 registra la selección; no se habilita el desarrollo del diseño, la preparación operativa ni la ejecución. |
| Se autoriza expresamente el desarrollo del diseño | A7 puede desarrollarse como propuesta dentro del alcance concedido. No se inicia ACT. |
| Se autorizan determinados preparativos operativos | A6 delimita los preparativos permitidos; A7 sigue siendo una propuesta mientras no se autorice la ejecución. |
| Se autoriza expresamente la ejecución de la intervención | A7 pasa a contener el diseño y plan autorizado, preservando su identidad e historial. ACT queda limitado al alcance, recursos, condiciones y salvaguardas concedidos. |
| Si se realiza la intervención | A7 se actualiza con lo realmente realizado, las desviaciones respecto del plan, las condiciones, la adopción y la evidencia de aceptación. Completar tareas no demuestra por sí solo un resultado valioso. |

Mantener un único A7 permite reconocer la continuidad entre lo propuesto, lo autorizado y lo realizado sin volver a crear una copia del diseño que pierda sus relaciones y razones. Un plan autorizado no constituye un registro de ejecución completada; y lo realizado, aun cuando se haya aceptado conforme al plan, requiere examinar sus resultados y valor.

El aprendizaje se documenta en A8. Si en la clínica se llegara a una comprensión más fundada de la oportunidad durante la indagación, ese aprendizaje podría utilizarse aunque no se hubiera ejecutado una intervención. Pero no habría resultados observados de una intervención inexistente. Si se realizara una intervención autorizada, interesaría contrastar sus resultados con la intención y los criterios, examinar efectos previstos y no previstos y sus límites de atribución, y decidir qué mantener, adaptar, revisar o detener.

La figura 8.2 permite relacionar la entrada de gobernanza, las seis fases de referencia y los registros canónicos.

![ALIGN, separado del recorrido de seis fases, se asocia a A1; SENSE a A2, CONNECT al modelo evolutivo A3, DESIGN a A4, DECIDE a A6 y LEARN a A8. A5 aporta evidencia transversal, especialmente a diseño y decisión; A7 conecta propuesta, plan autorizado y lo realizado como único artefacto. ACT requiere autorización de ejecución explícita. Revisar, no avanzar o detener son alternativas, y se puede aprender sin ejecutar.](../../../assets/diagrams/TV-DIA-101/source/vcf-lifecycle-artefacts.es.svg)

*Figura 8.2. El ciclo VCF y sus artefactos. ALIGN establece la entrada y gobernanza del VCF. Las seis fases relacionan preguntas y registros de referencia, sin obligar a avanzar. El modelo A3 evoluciona, A5 conserva evidencia durante el ciclo y A7 mantiene una sola identidad desde la propuesta hasta el plan autorizado y el registro de lo efectivamente realizado, si se autoriza y ejecuta.*

### Comprueba tu comprensión

Considera las siguientes preguntas relativas al estudio de la clínica ficticia. Están deliberadamente desordenadas. Relaciona cada una con el artefacto canónico que mantiene la información pertinente y con su función en el ciclo.

| Pregunta |
|---|
| **a.** ¿Qué siguiente actuación se justifica, con qué evidencia y límites, y qué está expresamente autorizado? |
| **b.** ¿Qué elementos, reglas existentes, relaciones y flujos de solicitudes intervienen y qué información falta para comprenderlos? |
| **c.** ¿Qué se quiere mejorar, para quién, con qué criterios y quién podría decidir? |
| **d.** ¿Qué conocimiento se ha adquirido del estudio y, si hubiera resultados realmente observados, qué podrían enseñar respecto de los criterios? |
| **e.** ¿Qué afirmaciones tienen respaldo, de qué fuente procede, qué contradicciones y lagunas quedan? |
| **f.** ¿En qué consiste la dificultad de acceso, qué se sabe, quién está afectado y qué preguntas conviene investigar? |
| **g.** ¿Cómo se especificaría una posible prueba y qué trabajo se podría realizar únicamente si la autoridad competente lo autorizara? |
| **h.** ¿Qué alternativas podrían contribuir a la oportunidad y bajo qué hipótesis, condiciones y riesgos? |

Supongamos además que en esta situación hipotética se hubiera seleccionado una alternativa y que la autoridad competente hubiera autorizado expresamente solo el desarrollo de su diseño documental. Quedan lagunas de evidencia y no se ha autorizado la ejecución. ¿Qué registros podrían mantenerse o desarrollarse, cuáles podrían requerir revisión y qué no se podría realizar ni afirmar?

**Respuesta razonada.**

| Pregunta | Registro y función |
|---|---|
| a | A6 — DECIDE. Conservar la decisión, su fundamento y el alcance autorizado. |
| b | A3 — principalmente CONNECT. Comprender el sistema mediante un modelo que puede revisarse durante todo el ciclo. |
| c | A1 — ALIGN. Establecer la intención de valor y las condiciones del trabajo. |
| d | A8 — LEARN. Registrar el aprendizaje y distinguirlo de los resultados observados de una eventual intervención. |
| e | A5 — transversal. Relacionar evidencias con las afirmaciones de cualquier fase. |
| f | A2 — SENSE. Delimitar la oportunidad y las preguntas que merecen comprensión. |
| g | A7 — diseño y, solo bajo autorización de ejecución, plan y registro de lo realizado. |
| h | A4 — DESIGN. Formular alternativas e hipótesis contrastables. |

La autorización limitada permite desarrollar A7 como propuesta documental dentro del alcance concedido. Si las lagunas de conocimiento afectan a las hipótesis sobre la alternativa, deben examinarse en A5 y revisarse las hipótesis en A4; si afectan a la comprensión del sistema, puede necesitar actualizarse A3. La nueva información puede requerir reconsiderar la oportunidad, la intención o la decisión registrada en A6. No hace falta duplicar el modelo o crear otra fuente de evidencia para realizar esas revisiones.

En esta situación no cabe inferir autorización de preparativos operativos ni iniciar ACT. Tampoco se pueden registrar en A8 resultados de ejecución que no existen. Sí puede registrarse lo aprendido durante el estudio y plantearse, con sus razones, qué trabajo adicional merece realizarse o si conviene reformular, aplazar o detener la intervención.

El ejercicio muestra que reconstruir el ciclo no consiste solamente en recordar una secuencia de nombres. Es necesario comprender cómo se relacionan las preguntas, los registros y las decisiones, y cómo se pueden reconsiderar cuando cambia el conocimiento disponible. En el apartado siguiente profundizaremos en la iteración, la realimentación y la progresión no lineal del VCF.

## 8.5 Iteración, realimentación y progresión no lineal

### Del recorrido de referencia al trabajo revisable

El ciclo operativo presentado en el apartado anterior organiza el trabajo en torno a unas funciones diferenciadas. Su recorrido de referencia ayuda a comprender qué preguntas deben abordarse y cómo se relacionan los registros que permiten fundamentar las decisiones. Sin embargo, no establece un orden invariable de actividades. Podemos empezar a formular una hipótesis sobre una alternativa y descubrir que necesitamos comprender mejor una relación del sistema; al profundizar en esa relación, podemos advertir que la oportunidad que habíamos delimitado requiere otra formulación.

El carácter iterativo del [VCF](../../../glossary/es/marco-de-construccion-de-valor.md) consiste precisamente en la posibilidad de volver sobre el trabajo cuando cambian las razones que lo sustentan. No se trata necesariamente de repetir una fase entera, sino de identificar qué parte del razonamiento merece reconsiderarse. La progresión no lineal se refiere aquí al orden en que se desarrolla y revisa el trabajo metodológico, no a las propiedades matemáticas de una función ni a las trayectorias de transformación de un sistema estudiadas en la Parte I.

Conviene distinguir dos sentidos relacionados de la realimentación:

- En el trabajo metodológico, las observaciones, las discrepancias, la información adicional y el aprendizaje pueden incorporarse al razonamiento y modificar preguntas, supuestos, modelos, alternativas o decisiones. Esta realimentación puede tener lugar antes de ejecutar intervención alguna.
- En el sistema de interés, un [bucle de realimentación](../../../glossary/es/bucle-de-realimentacion.md) es una estructura de relaciones causales en la que los efectos repercuten sobre los procesos o condiciones de los que surgen, tal como vimos en el apartado 1.5. Identificar un bucle de esta naturaleza requiere fundamentar esas relaciones, no simplemente constatar que un equipo ha reconsiderado su modelo.

Por ejemplo, advertir que una fuente de información no permite responder a una pregunta sobre la gestión de citas puede llevar al equipo a revisarla. Esa revisión cambia lo que el equipo puede sostener sobre el sistema, pero no demuestra que haya cambiado el funcionamiento de la clínica ni que exista en ella un bucle causal. Por otra parte, si se ejecuta una intervención debidamente autorizada, sus resultados observados pueden aportar conocimiento para reconsiderar el trabajo. Tampoco en ese caso el retorno metodológico establece por sí solo la naturaleza causal de los efectos.

### Cuándo resulta pertinente reconsiderar el trabajo

El [diseño integrado de VALUE](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-039) identifica tres circunstancias que pueden justificar la reapertura de una fase: la aparición de nueva evidencia, un cambio de contexto y la pérdida de fundamento de un supuesto crítico.

La nueva evidencia no tiene necesariamente carácter contradictorio. Puede confirmar una afirmación, enriquecerla, precisar en qué condiciones resulta válida o mostrar que su fundamento es más débil de lo que se pensaba. En ocasiones, no afecta materialmente a la pregunta o a la decisión que se está considerando.

El [contexto](../../../glossary/es/contexto.md) también puede cambiar mientras se desarrolla el trabajo. Una alternativa que parecía factible bajo ciertas condiciones puede requerir una nueva evaluación si se modifican los recursos, la capacidad disponible, las restricciones o las necesidades de las partes interesadas. Esto no implica que todas las alternativas anteriores dejen de ser pertinentes.

Un [supuesto](../../../glossary/es/supuesto.md) merece especial atención cuando de él depende una afirmación o una decisión importante. Si deja de sostenerse, es necesario revisar aquello que dependía de él. Cuestionar un supuesto no equivale a demostrar que su contrario es cierto; puede significar simplemente que la información disponible ya no permite darlo provisionalmente por válido.

Consideremos tres situaciones hipotéticas relacionadas con el caso ficticio de la clínica.

| Circunstancia | Situación ilustrativa | Qué conviene examinar |
|---|---|---|
| Nueva evidencia | Una revisión autorizada de la calidad de los registros revela que algunas solicitudes no pueden reconstruirse en cuanto a su estado o al momento de traspaso entre tareas. | Registrar la limitación en A5. Examinar qué preguntas de A2 y qué componentes de A3 dependían de esa información, así como las hipótesis o decisiones que se apoyasen en ella. |
| Cambio de contexto | La disponibilidad de personal administrativo para la gestión de citas cambia significativamente durante el horizonte considerado. | Revisar en A3 la capacidad y las dependencias afectadas, y en A4 las alternativas que descansaban en las condiciones anteriores. Examinar A1, A6 y A7 si sus criterios, decisiones o planes resultan afectados. |
| Supuesto crítico cuestionado | El caso contempla como supuesto de trabajo la gestión adecuada de las ausencias planificadas y no planificadas. Aparece información que cuestiona ese supuesto. | Documentar en A5 la información y su alcance; reconsiderar el supuesto de A2 y las capacidades e interdependencias pertinentes en A3. Determinar si alguna hipótesis o decisión depende materialmente del supuesto. |

Las situaciones son variantes ilustrativas, no hallazgos del caso ni observaciones de una clínica real. Tampoco permiten deducir una causa de demora, una pérdida de calidad asistencial o la conveniencia de una intervención determinada. Los tres motivos de revisión pueden coincidir: una nueva evidencia, por ejemplo, puede cuestionar un supuesto acerca de la capacidad disponible.

Lo decisivo no es únicamente que haya aparecido información nueva, sino **qué modifica respecto al propósito, los criterios, las hipótesis, las condiciones y las incertidumbres del trabajo**. Para determinarlo, debemos considerar el alcance de la información, su procedencia y las condiciones a las que se refiere, comparándolos con los fundamentos de las afirmaciones que pretendemos revisar.

### Revisar las funciones y los registros afectados

El carácter iterativo del VCF adquiere sentido cuando podemos determinar qué funciones interesa volver a desarrollar. No hay razón para reabrir automáticamente la fase inmediatamente anterior: el contenido afectado puede exigir reconsiderar una función mucho más temprana o bien limitarse a contrastar una hipótesis concreta.

Supongamos que surge una discrepancia sobre la capacidad de un sistema. Si afecta a nuestra comprensión de las relaciones entre demanda y recursos, habrá que volver sobre el trabajo de CONNECT y actualizar el modelo cuando proceda. Si modifica las hipótesis relativas a una alternativa, deberá examinarse también el trabajo de DESIGN. Si la discrepancia afecta a los criterios que justificaban la intervención, podría ser necesario reconsiderar ALIGN. Y si deja sin fundamento una decisión, será necesario revisarla como tal, aunque el resto del trabajo siga siendo válido.

Los artefactos presentados en 8.4 nos permiten examinar estas dependencias.

| Si cambia… | Conviene preguntarse… |
|---|---|
| El propósito, los criterios o las condiciones del encargo | ¿Qué aspectos de A1 requieren reconsideración? |
| La delimitación de la oportunidad, las preguntas o los supuestos de descubrimiento | ¿Qué debe precisarse o investigarse nuevamente en A2? |
| La comprensión de capacidades, relaciones, flujos o restricciones | ¿Qué elementos o vistas del mismo VSM (A3) necesitan contrastarse o actualizarse? |
| El fundamento de una hipótesis o una alternativa | ¿Qué formulación, supuesto o criterio de comparación de A4 debe revisarse? |
| La información con la que se fundamentan afirmaciones | ¿Qué evidencia, limitación, discrepancia o procedencia debe incorporarse a A5 y con qué afirmaciones se relaciona? |
| El fundamento o alcance de una decisión | ¿Qué razones, condiciones o autorizaciones de A6 deben reexaminarse? |
| Las condiciones de una propuesta o de un plan | ¿Qué elementos de A7 deben ajustarse y qué actividades están autorizadas? |
| El conocimiento obtenido durante el trabajo o a partir de resultados observados | ¿Qué aprendizaje merece registrarse en A8 y qué cuestiones anteriores plantea revisar? |

La tabla no establece una ruta obligatoria. A5 aporta evidencia a cualquier fase y A3 evoluciona con el conocimiento del sistema; ninguno necesita duplicarse porque el equipo vuelva a una pregunta. Examinar una dependencia tampoco significa que todos los registros relacionados deban modificarse. Es posible que una revisión confirme que el propósito, la representación de una parte del sistema o una alternativa sigue estando suficientemente fundamentada. Dejar constancia de esa conclusión permite conservar lo que continúa siendo útil.

### Versionar sin borrar las razones

Para que una revisión contribuya a la coherencia del trabajo, debemos distinguir el registro vigente de sus estados anteriores y poder reconstruir las razones de su evolución. Las [fichas maestras de los artefactos](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-040) establecen para ello campos comunes y reglas de trazabilidad. Su utilidad no depende de implantar una herramienta informática concreta.

Cuando se actualiza un artefacto existente se conserva su identidad; se registra la versión y el estado correspondientes, la fecha y la persona responsable de la actualización, la procedencia de la información, qué ha cambiado y por qué. Los enlaces permiten identificar qué otros registros se apoyan en esa información o requieren revisión. Si se desconoce todavía la repercusión del cambio, conviene dejar explícita esa cuestión abierta en lugar de presentar como aceptada una revisión pendiente.

Así, no es lo mismo incorporar evidencia a A5 que modificar una hipótesis de A4. El primer registro recoge la fuente, lo que aporta y sus limitaciones; el segundo refleja qué consecuencias tiene esa evidencia para la formulación de la hipótesis, cuando se haya examinado. Si la evidencia es contradictoria, debemos conservar las discrepancias pertinentes junto con las razones por las que una interpretación merece o no sostenerse.

De forma análoga, una decisión de A6 puede quedar en revisión, mantenerse, retirarse o ser sustituida por otra debidamente fundamentada. En ningún caso debe desaparecer silenciosamente la decisión anterior, sus criterios, las condiciones con las que se emitió o los motivos del cambio. Una referencia a una versión anterior permite reconstruir la evolución del razonamiento sin convertir esa versión en otra fuente paralela de verdad. Las vistas del VSM se mantienen coherentes con el modelo del que proceden.

Esta forma de trabajo permite distinguir entre los cambios ya realizados, aquellos que se están estudiando y los que aún no se justifican. Preservar el historial no consiste en acumular copias, sino en mantener inteligible la relación entre el conocimiento disponible en cada momento y las decisiones adoptadas sobre esa base.

### Aplicación: una revisión selectiva en la clínica

Retomemos el [caso ficticio de mejora del acceso a citas](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-041). Antes de elegir una intervención, el equipo quiere comprender en qué puntos se acumulan las solicitudes pendientes. Para ello, supone provisionalmente que los registros permitirán identificar el estado de cada solicitud en las etapas pertinentes.

Imaginemos que una revisión legítima y acotada de la calidad de los datos revela que, para determinadas solicitudes, la información registrada no permite reconstruir su situación. El hallazgo es hipotético y se refiere a la aptitud de una fuente de información. No demuestra que exista un bloqueo en un punto determinado ni que una alternativa concreta vaya a reducir las demoras.

La figura 8.3 representa esta revisión selectiva del razonamiento ante la nueva información.

![Una suposición sobre la cobertura de registros se contrasta con nueva información hipotética de estados no reconstruibles. A5 registra la limitación; al examinar sus dependencias se revisan preguntas y el mismo VSM en A2/A3 y, si dependen del supuesto, hipótesis A4 o una decisión A6. Se conservan identidades, versiones, fuentes y motivos. Es posible seguir comprendiendo, revisar, aplazar o detenerse sin autorización de ejecución.](../../../assets/diagrams/TV-DIA-102/source/selective-review-new-evidence.es.svg)

*Figura 8.3. Revisión selectiva ante nueva evidencia. Una nueva información puede cuestionar un supuesto y exigir revisar determinadas preguntas, modelos, hipótesis o decisiones. El retorno es selectivo y conserva procedencia, identidad, versiones y motivos; no obliga a reiniciar el ciclo ni autoriza a ejecutar.*

Podemos examinar las repercusiones de esta información sin reiniciar todo el ciclo.

| Antes de considerar la nueva información | Revisión justificada o cuestión pendiente | Qué conviene conservar |
|---|---|---|
| A5 identifica las fuentes que interesa comprobar y el supuesto provisional de cobertura de los registros. | Incorporar la revisión de calidad, su alcance, procedencia y limitaciones. Distinguir las afirmaciones que pueden mantenerse de las que quedan sin confirmar. | El mismo A5, su versión anterior y los enlaces a los supuestos afectados; fecha, responsable y motivo de la revisión. |
| A2 pregunta en qué puntos se acumulan solicitudes; A3 representa el flujo y la información necesaria para comprenderlo. | Volver sobre las preguntas de SENSE y la representación pertinente en CONNECT. Precisar qué datos faltan, qué partes del modelo dependen de ellos y qué fuentes o preguntas permitirían contrastarlas. | La formulación anterior de las preguntas y el mismo VSM, con sus vistas, historial y lagunas explícitas. |
| Una hipótesis o alternativa podría depender de que se identificasen los estados y traspasos. | Si existe esa dependencia, revisar A4 en DESIGN y señalar qué requiere contraste adicional; no rechazar automáticamente todas las opciones. | La formulación de partida, sus supuestos, fundamentos y las razones de una eventual modificación. |
| En esta situación hipotética no se ha seleccionado ni autorizado una intervención. | No dar por completados A6 o A7 ni iniciar ACT. Si en otra situación existiera una decisión dependiente de la información cuestionada, revisar su fundamento y alcance con la autoridad competente y ajustar A7 únicamente cuando proceda. | El estado de la decisión y, cuando existan antecedentes, sus razones, límites y condiciones. |

La cuestión de valor que motiva el estudio puede seguir siendo pertinente: nada en la situación descrita obliga por sí mismo a modificar A1. Lo que cambia es el fundamento de determinadas inferencias sobre el sistema. El resultado inmediato es una revisión acotada de preguntas, evidencias y representaciones, así como el examen de sus consecuencias sobre hipótesis o decisiones dependientes.

Si existe autorización para continuar la investigación dentro del alcance establecido, puede resultar razonable buscar otra fuente legítima o reformular la pregunta para que pueda responderse con la información disponible. Si no se dispone de evidencia suficiente, cabe aplazar la decisión o detener el trabajo. Lo que no cabe es presentar la ausencia de información como evidencia favorable.

### Aprendizaje, decisiones y límites de la iteración

Revisar el trabajo puede abrir posibilidades que antes no se habían considerado, pero **poder avanzar no equivale a estar justificado o autorizado para hacerlo**. Si cambia una condición material de una decisión previa, las personas responsables de decidir deben revisar su fundamento y el alcance de la autorización antes de extender el trabajo a actividades diferentes. A7 puede continuar como propuesta documental; una nueva revisión del modelo o de la evidencia no autoriza a iniciar ACT ni a realizar preparativos operativos ajenos al mandato.

También se puede aprender durante SENSE, CONNECT o DESIGN. Ese aprendizaje puede modificar preguntas, supuestos o representaciones sin que hayan ocurrido cambios en el sistema estudiado. Cuando hay resultados de una intervención autorizada, A8 permite relacionarlos con los criterios acordados y registrar qué se ha aprendido, con las limitaciones correspondientes. Esta información puede llevar a reconsiderar la intención de valor, la oportunidad, el modelo, las hipótesis u otra decisión. No toda realimentación requiere una nueva intervención, ni todo resultado observado puede atribuirse a la aplicación de VALUE.

La posibilidad de realizar más iteraciones tampoco garantiza una mejor comprensión, una mayor capacidad o la construcción de valor. Un problema puede seguir sin resolverse y la decisión razonada puede ser no continuar.

### Actividad formativa

Considera de nuevo la situación hipotética de la revisión de los registros de solicitudes de citas.

1. Distingue el hallazgo de la revisión, el supuesto inicial y una conclusión que no sería legítimo extraer.
2. Identifica la dependencia entre al menos dos registros y explica qué preguntas o funciones del VCF reconsiderarías.
3. Explica qué información incorporarías, qué conservarías de las versiones anteriores y qué actividad no está autorizada por el hallazgo.
4. ¿Estamos ante la identificación de un bucle causal de realimentación en la clínica o ante la revisión del trabajo metodológico? Justifica tu respuesta.

**Respuesta razonada.** La revisión hipotética revela una limitación para reconstruir el estado de ciertas solicitudes con esa fuente. El supuesto inicial era que los registros permitirían hacerlo. No cabe concluir que se haya identificado la causa de las demoras, que una alternativa sea viable o que vaya a producir beneficios.

A5 debería incorporar la información relativa a la calidad de la fuente y vincularla con las preguntas de A2 y los elementos del modelo A3 que dependan del supuesto de cobertura. SENSE y CONNECT pueden requerir trabajo adicional; DESIGN solo necesita reconsiderarse en lo que afecte a sus hipótesis o alternativas. Una decisión previa, si existiera, debe examinarse si dependía materialmente de la misma información. No es preciso reformular A1 si el propósito y los criterios permanecen adecuados.

Se conservarían la identidad de los registros, sus versiones y los fundamentos previos, incorporando la procedencia, el alcance y las limitaciones de la nueva información y los motivos de los cambios. La revisión no autoriza ejecutar una intervención. Tampoco permite registrar resultados observados de una ejecución inexistente.

Estamos ante una realimentación del razonamiento metodológico: se ha cuestionado el fundamento de determinadas afirmaciones, no establecido una estructura causal del sistema. Pueden existir otras respuestas razonadas si precisan qué información afecta a qué registro y justifican el alcance de la revisión y de la acción siguiente.

La iteración hace posible adaptar el trabajo a lo que vamos comprendiendo. Queda por examinar qué condiciones justifican avanzar, revisar, aplazar o detenernos. A ello dedicaremos el apartado siguiente, sobre las puertas de decisión del VCF.


## 8.6 Puertas de decisión y puntos legítimos de detención

### ¿Qué justifica la siguiente actuación?

En 8.5 vimos que el trabajo puede revisarse a medida que aumenta nuestro conocimiento del sistema o cambian las condiciones. Pero ¿cómo decidir si está justificado avanzar desde la comprensión de una oportunidad hacia el diseño de alternativas, o desde el diseño hacia una intervención? ¿Qué hacer si no disponemos todavía de fundamento suficiente para decidir?

Para responder a estas preguntas, el [diseño integrado de VALUE](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-039) establece siete puertas de decisión dentro del [VCF](../../../glossary/es/marco-de-construccion-de-valor.md). Una puerta de decisión es un punto de revisión en el que se examina si existen razones suficientes para adoptar una decisión concreta sobre la actuación siguiente. Permite distinguir lo que está suficientemente fundamentado de lo que necesita más trabajo, e identificar qué actuaciones son admisibles.

Una puerta no constituye una fase adicional ni un artefacto. Tampoco es una certificación o un mecanismo que decide automáticamente. Por ejemplo, disponer de un modelo del sistema y de un documento de alternativas no significa que se hayan comprendido suficientemente las relaciones de las que depende una hipótesis de valor. Completar los registros es un medio para fundamentar el trabajo, no el criterio que determina por sí solo si cabe avanzar.

En estas revisiones conviene distinguir tres cuestiones:

- **Justificación.** ¿Qué decisión concreta respalda la evidencia disponible? ¿Qué incertidumbres relevantes subsisten y qué consecuencias tienen?
- **Autoridad.** ¿A quién corresponde adoptar esa decisión y con qué mandato? ¿Qué actuación comprende la autorización otorgada?
- **Condiciones y límites.** ¿En qué condiciones cabe realizar la actuación? Cuando se trata de ejecutar una intervención, ¿están disponibles los recursos pertinentes y se han establecido las salvaguardas y los límites necesarios?

La respuesta a una de estas cuestiones no sustituye a las restantes. Podemos tener razones para preferir una alternativa sin disponer aún de autorización para desarrollarla. También puede existir un mandato para investigar una oportunidad sin que dispongamos de evidencia suficiente para seleccionar una alternativa. Y la autorización de una intervención en unas condiciones determinadas no implica que pueda ejecutarse en condiciones diferentes.

Esta distinción prolonga una idea de la Parte I: reconocer una posibilidad no equivale a establecer su realización. En el contexto metodológico, tampoco equivale a justificarla, autorizarla o demostrar que construirá valor.

### Las siete puertas de decisión del VCF

Cada puerta se corresponde con una pregunta fundamental del trabajo que describimos en 8.4. Las denominaciones indican qué se pretende establecer en cada revisión, no qué resultado debe obtenerse necesariamente.

| Puerta y función del VCF | Pregunta de revisión | Qué debe quedar establecido y cómo puede fundamentarse |
|---|---|---|
| G0 — **Encargo aceptado** (ALIGN) | ¿Están acordados el reto, el alcance, el responsable, los participantes y las condiciones de trabajo? | El acuerdo sobre estos elementos se documenta mediante A1. Si no está suficientemente claro el encargo, corresponde aclararlo antes de ampliar el trabajo. Aceptarlo no autoriza ejecutar una intervención. |
| G1 — **Oportunidad entendible** (SENSE) | ¿Se entiende qué oportunidad merece atención, para quién y en qué contexto? | La oportunidad describe su contexto, las personas afectadas y el posible valor. A2 permite documentar estos aspectos, las señales y las preguntas abiertas; no basta con que alguien haya solicitado una solución. Comprender la oportunidad no significa demostrar el valor que podría construirse. |
| G2 — **Sistema suficientemente comprendido** (CONNECT) | ¿El modelo distingue lo que se observa de lo que se supone o se desconoce? | A3 permite distinguir observaciones, hipótesis, desacuerdos y lagunas. La comprensión ha de ser suficiente para la cuestión que se aborda, sin exigir un conocimiento exhaustivo del sistema. |
| G3 — **Alternativas contrastables** (DESIGN) | ¿Están explícitas las opciones y sus supuestos? ¿Pueden ponerse a prueba las hipótesis críticas? | A4 recoge las opciones y sus fundamentos; A5 permite examinar la evidencia y sus limitaciones. Que una hipótesis sea contrastable no significa que esté confirmada ni autoriza a realizar una prueba en operación. |
| G4 — **Decisión justificada** (DECIDE) | ¿Qué decisión concreta respalda la evidencia disponible o qué incertidumbre impide decidir? | A6 registra las razones, los límites y la autorización del siguiente paso. Puede justificar seleccionar, investigar más, reformular, aplazar o no continuar, entre otras actuaciones. |
| G5 — **Ejecución registrada** (ACT, si ha sido autorizada) | ¿Se sabe qué se hizo, en qué condiciones y qué resultados se observaron? | A7 debe permitir identificar el trabajo efectivamente realizado, su estado y las desviaciones respecto del plan. Una propuesta o una simulación no acredita ejecución ni resultados observados. Registrar la ejecución tampoco demuestra por sí solo atribución causal ni valor construido. |
| G6 — **Aprendizaje convertido en acción** (LEARN) | ¿Qué se decide mantener, cambiar, ampliar, repetir o detener? | A8 relaciona el aprendizaje con lo que se decide hacer a continuación. La decisión puede consistir en revisar o detener el trabajo; no exige iniciar otro ciclo. |

La correspondencia entre puertas, funciones y registros facilita la comprensión de las revisiones, pero no establece que cada artefacto solo pueda utilizarse en una puerta. A5 aporta evidencia durante todo el ciclo; A3 evoluciona con el conocimiento disponible y A7 conserva su identidad al actualizarse. ALIGN sigue cumpliendo su función de entrada y gobernanza; G0 no introduce una séptima fase del ciclo operativo.

Una misma puerta puede necesitar reexaminarse. Por ejemplo, una limitación de la evidencia descubierta al comparar alternativas puede afectar a la suficiencia de la comprensión del sistema (G2) o a la posibilidad de contrastar una hipótesis crítica (G3). No se trata de invalidar automáticamente todo lo anterior, sino de examinar las dependencias afectadas, como explicamos en 8.5.

### La suficiencia de la evidencia depende de la decisión

La pregunta que debemos formular primero no es cuánta evidencia poseemos, sino qué decisión corresponde adoptar y qué necesitamos saber para fundamentarla. Delimitar una pregunta de investigación y autorizar un cambio en el funcionamiento de una clínica son decisiones de naturaleza y alcance diferentes.

En el primer caso, puede bastar con disponer de señales suficientemente pertinentes para justificar que una situación merece estudiarse. Para seleccionar una alternativa, necesitaremos comprender su relación con la oportunidad, los supuestos de los que depende, su posible contribución al valor y sus riesgos en comparación con otras opciones. Autorizar su ejecución requiere examinar, además, las condiciones que hacen admisible la intervención concreta y sus consecuencias para las personas afectadas.

Una cantidad elevada de datos no compensa necesariamente que falte información relevante, que los registros no sean comparables o que no pueda examinarse un supuesto del que dependa la decisión. Si conocemos una limitación material, debemos conservarla en A5 y explicar qué permite sostener la evidencia disponible y qué queda pendiente. Si se adopta una decisión, A6 debe dejar constancia de cómo se han considerado esas limitaciones y en qué condiciones procede revisarla.

Por ejemplo, una hipótesis según la cual modificar una tarea administrativa permitiría disminuir determinadas esperas puede justificar nuevas preguntas para comprender mejor el proceso. Si no sabemos aún si la tarea constituye efectivamente una restricción relevante, la misma información podría ser insuficiente para autorizar el cambio. La suficiencia se juzga con respecto a la actuación que se pretende decidir, no mediante un umbral general aplicable a todas las puertas y situaciones.

### Seleccionar, diseñar, preparar y ejecutar son actos distintos

Esta distinción resulta especialmente importante en G4. Las [fichas maestras de los artefactos](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-040) establecen qué debe conservarse en A6, el registro de decisión, y A7, el diseño y plan de entrega. Una recomendación fundamentada o una alternativa preferida no se convierte, por el mero hecho de estar documentada, en un compromiso de ejecución.

Consideremos cuatro actos de diferente alcance.

| Acto | Qué justifica o habilita | Qué no implica |
|---|---|---|
| Seleccionar una alternativa | Dejar constancia de una preferencia justificada entre las opciones consideradas. | Por sí sola no concede autorización para actividades posteriores. |
| Autorizar la continuación del diseño | Desarrollar el diseño documental de la alternativa dentro del alcance expresamente autorizado. A7 puede mantenerse como propuesta. | No autoriza preparativos operativos ni la ejecución. |
| Autorizar expresamente preparativos operativos | Realizar únicamente las actividades preparatorias que se hayan incluido de forma explícita en la autorización, con sus condiciones y límites. | No permite ampliar el alcance a otras actividades, personas, recursos o periodos por inferencia, ni iniciar ACT. |
| Autorizar la ejecución | Habilitar la intervención expresamente autorizada por la autoridad competente, con alcance, recursos, condiciones, salvaguardas y límites definidos. | No acredita que se haya realizado la intervención ni que haya producido valor; tampoco permite actuar fuera de sus límites. |

Los cuatro actos no constituyen una secuencia adicional de fases ni de puertas. Pueden corresponder a decisiones separadas o formar parte de una decisión que recoja expresamente las autorizaciones pertinentes. Lo importante es que A6 permita identificar sin ambigüedad qué se ha decidido, por qué, quién tiene autoridad para decidirlo, qué se autoriza exactamente y cuáles son sus condiciones.

Así, cabe desarrollar una propuesta A7 sin que haya sido autorizada para ejecución. Incluso pueden existir preparativos expresamente autorizados que no habiliten todavía la intervención. El mismo registro permite distinguir el estado de cada actividad: una acción propuesta no es una acción autorizada, y una acción autorizada no es una acción realizada.

**Sin autorización expresa de ejecución, A7 permanece como propuesta y ACT no se inicia.** Cuando corresponde y se obtiene esa autorización, el mismo A7 pasa a recoger el plan de ejecución autorizado. Durante ACT se registra en él el trabajo realizado y sus desviaciones. Ni su aprobación como plan acredita que se haya ejecutado, ni la finalización de las tareas demuestra por sí sola el valor producido.

La figura 8.4 distingue los actos y sus diferentes alcances, manteniendo un único registro A7.

![Registro A6 relacionado con selección, permiso de diseño, permiso expreso de preparativos y permiso expreso de ejecución, sin flechas secuenciales entre estos actos. A7 sigue siendo propuesta sin autorización de ejecución; solo esta autorización habilita ACT dentro de su alcance.](../../../assets/diagrams/TV-DIA-103/source/selection-and-authorisation.es.svg)

*Figura 8.4. Separar la elección de una opción de la autorización de actuar. Selección y autorizaciones de alcance diferente en una decisión VALUE; la ejecución solo puede iniciarse con autorización expresa y dentro de sus límites.*

### Reformular, aplazar o detener también son decisiones legítimas

El VCF no obliga a recorrer todas las fases o a obtener una respuesta favorable en cada puerta. Una revisión puede concluir que la evidencia es insuficiente o que no está justificado continuar. Entre las actuaciones que merece considerar, según las razones y el alcance del mandato, se encuentran:

- **Investigar más** dentro de la autorización vigente, cuando la incertidumbre pueda abordarse y resolverla sea pertinente para decidir.
- **Reconsiderar o reformular** la oportunidad, el modelo, la hipótesis o la alternativa cuando sus fundamentos hayan cambiado.
- **Aplazar** una decisión mientras estén pendientes condiciones o información material, dejando indicado qué permitiría volver a examinarla.
- **No continuar** cuando no existan razones suficientes para seguir empleando recursos en ese trabajo o cuando las condiciones, riesgos o límites hagan injustificada la actuación planteada.
- **Avanzar con la actuación que se haya justificado y autorizado**, sin extender su alcance a otras actividades.

Una detención puede ser pertinente tanto durante la comprensión o el diseño de una oportunidad como después de una intervención. No tiene por qué representar un fracaso ni una renuncia irreversible. Puede permitir evitar actuaciones sin suficiente fundamento, conservar lo aprendido y explicitar las condiciones bajo las cuales podría reabrirse la cuestión. Tampoco equivale, por el mero hecho de decidirla, a un éxito o a valor construido.

Documentar una detención o un aplazamiento en A6 permite reconstruir las razones, la evidencia y las incertidumbres que los justifican. Si existe aprendizaje pertinente, A8 puede conservarlo para decisiones futuras. Lo que importa no es que el trabajo termine en una intervención, sino que la actuación decidida sea defendible en las condiciones conocidas.

### Aplicación: decidir hasta dónde avanzar en la clínica

Volvamos al [caso ficticio de la clínica ambulatoria](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-041), cuyo propósito es mejorar el acceso oportuno a las citas preservando la calidad, las prioridades clínicas existentes y una carga de trabajo sostenible. El caso no presupone que se haya establecido una causa de las demoras.

Imaginemos que se considera una alternativa para desarrollar el diseño de una posible prueba acotada. Antes de decidir, convendría examinar si la alternativa se relaciona con la oportunidad identificada, qué hipótesis permitiría contrastar, qué evidencia motiva su consideración y qué ventajas, inconvenientes e incertidumbres presenta respecto de las demás alternativas.

Estas razones pueden fundamentar una preferencia sin resolver todavía cómo autorizar una prueba. En el caso hipotético siguen sin acordarse los criterios previos para decidir sobre la intervención y quedan pendientes cuestiones materiales.

| Cuestión pendiente | Por qué importa para decidir sobre la prueba |
|---|---|
| Criterios de mejora del acceso y calidad y comparabilidad de la información | Determinar qué observaciones permitirían valorar el resultado y cuándo la información sería insuficiente, evitando ajustar los criterios retrospectivamente al resultado. |
| Capacidad y carga de trabajo del equipo | Examinar si los recursos y el tiempo requeridos son compatibles con las funciones que deben mantenerse. |
| Protección de las prioridades clínicas, privacidad y calidad | Establecer las salvaguardas pertinentes y sus límites con las personas competentes, respetando las reglas clínicas existentes. |
| Responsabilidades y condiciones de parada | Aclarar quién responde de las actuaciones, quién tiene autoridad para decidir y en qué circunstancias correspondería detener o revisar la prueba. |

Si se seleccionara una alternativa y se autorizara únicamente desarrollar su diseño documental, A6 recogería esa decisión, las razones que la sustentan y el alcance limitado de la autorización. A7 permitiría elaborar la propuesta y explicitar las condiciones pendientes, sin presentarlas como resueltas.

La existencia de ese diseño no habilitaría convocar al equipo para poner en marcha la prueba, acceder a datos reales como preparativo no autorizado ni iniciar la intervención. Si surgiera la necesidad de realizar una actividad fuera del mandato, habría que examinar su justificación y solicitar la autorización correspondiente antes de realizarla.

En función de lo que se conozca, podría ser razonable seguir desarrollando el diseño autorizado, investigar una incertidumbre dentro del alcance permitido, reconsiderar la alternativa o aplazar o detener el trabajo. No se han fijado umbrales de aprobación ni se afirma que la clínica haya autorizado, ejecutado u obtenido resultados de una prueba real.

### Actividad formativa

Considera una variante explícitamente hipotética de la situación anterior: se ha seleccionado una alternativa y se ha autorizado únicamente el desarrollo documental de su diseño. Todavía no se han acordado los criterios previos de decisión ni se ha autorizado su ejecución. Un participante propone comenzar la prueba porque ya existe una propuesta A7.

1. ¿Qué puerta de decisión es pertinente y por qué?
2. ¿Qué debe registrar A6 y en qué estado queda A7?
3. ¿Qué actuación es admisible ahora y qué faltaría para autorizar la ejecución?
4. Si aparece nueva información que cuestiona un supuesto crítico de la alternativa, ¿qué otra decisión sería legítima?

**Respuesta razonada.** La puerta pertinente es G4, porque todavía debemos establecer qué actuación está justificada y autorizada. No corresponde G5: no hay una ejecución realizada que registrar. La existencia de una propuesta no resuelve las cuestiones pendientes ni concede permisos adicionales.

A6 registra la alternativa seleccionada, los fundamentos de la decisión, la autorización limitada al desarrollo documental, las condiciones pendientes y la ausencia de autorización de ejecución. A7 permanece como propuesta. Puede desarrollarse el diseño expresamente autorizado y, cuando el mandato lo permita, investigar las cuestiones pertinentes. No cabe iniciar ACT ni extender automáticamente la autorización a preparativos operativos.

Para autorizar la prueba habría que resolver las cuestiones materiales pendientes, acordar sus criterios y determinar expresamente el alcance, recursos, condiciones, salvaguardas y límites de la intervención mediante una autorización de la autoridad competente. Incluso si el diseño está suficientemente desarrollado, ello no sustituye esa decisión.

Si una nueva información cuestiona un supuesto del que depende materialmente la alternativa, cabe reabrir el análisis de la hipótesis o del sistema, reconsiderar la decisión registrada, aplazarla o decidir no continuar. Las razones y el alcance de la revisión deben quedar explícitos.

Comprender las puertas de decisión permite distinguir qué trabajo merece realizarse de lo que simplemente sería posible realizar. Pero la puerta no decide por sí misma. ¿Quién aporta conocimiento, quién verifica las afirmaciones, quién facilita el trabajo, quién puede decidir y quién responde de ejecutarlo? En el próximo apartado abordaremos los roles y responsabilidades en una intervención VALUE.


## 8.7 Roles y responsabilidades en una intervención VALUE

### Las personas que sostienen el trabajo metodológico

Las puertas de decisión que hemos examinado en 8.6 permiten identificar qué necesita quedar fundamentado para decidir sobre la siguiente actuación. Pero son las personas quienes aportan conocimiento, contrastan las afirmaciones, orientan el trabajo y adoptan las decisiones. Para comprender cómo se aplica VALUE es necesario distinguir las funciones que desempeñan y las responsabilidades que asumen.

En la Parte I estudiamos las relaciones entre el sistema y las [partes interesadas](../../../glossary/es/parte-interesada.md). Una persona puede influir en el funcionamiento del sistema o verse afectada por él sin formar parte del equipo que estudia una oportunidad de valor. En el capítulo 7 vimos también que las valoraciones pueden diferir según las necesidades, circunstancias y perspectivas de las personas implicadas.

Estas dos ideas tienen consecuencias importantes para organizar el trabajo con VALUE. Quien cuenta con mayor capacidad de influir sobre una decisión no es necesariamente quien experimentará sus efectos más significativos. Quien conoce bien una tarea puede aportar información esencial sobre su funcionamiento sin conocer todos los efectos que tiene sobre otros. Y quien facilita la comprensión compartida de una situación no adquiere por ello autoridad para decidir qué cambios deben realizarse.

Conviene distinguir, en este contexto, tres aspectos.

- **Rol:** la función que se espera que desempeñe una persona o un equipo en el trabajo.
- **Responsabilidad:** aquello de lo que una persona debe responder, como la calidad de una contribución, el fundamento de una decisión o el desarrollo de una actividad acordada.
- **Autoridad:** el mandato que permite adoptar una decisión o autorizar una actuación concreta, dentro de unos límites.

Esta distinción ayuda a comprender por qué no basta con enumerar a los integrantes de un equipo. Una persona puede asumir varias funciones, y una función puede requerir contribuciones de varias personas. El nombre de un cargo no permite deducir automáticamente qué responsabilidades o autoridad se han acordado para una intervención determinada.

### Los seis roles mínimos de VALUE

El [diseño integrado de VALUE](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-039) identifica seis grupos de roles mínimos. La tabla siguiente desarrolla sus aportaciones, responsabilidades y límites.

| Rol | Aportación y responsabilidad | Distinción y límite |
|---|---|---|
| **Patrocinador / responsable de decisión** | Define el reto y responde por la decisión. Contribuye a hacer explícitos el propósito, el alcance, los criterios, las condiciones del encargo y los fundamentos de las decisiones que le corresponden. | La condición de patrocinador no acredita por sí sola autoridad para autorizar una intervención determinada. Si esta corresponde a otra persona o instancia, o está pendiente de confirmación, debe quedar indicado en A1 y A6. |
| **Facilitador VALUE** | Guía el proceso, cuida su rigor y trazabilidad, facilita la integración de perspectivas y contribuye a hacer visibles las discrepancias, los supuestos y las lagunas de conocimiento. | Facilitar el trabajo no equivale a decidir, verificar por sí mismo toda la evidencia o asumir la responsabilidad de ejecutar. |
| **Participantes de dominio y operación** | Aportan conocimiento especializado o adquirido mediante la experiencia del funcionamiento del sistema; contrastan el modelo y contribuyen a examinar restricciones, supuestos y alternativas. | La experiencia no transforma automáticamente una inferencia en una observación ni confiere autoridad de decisión. Las diferencias de interpretación y sus fundamentos deben poder examinarse. |
| **Personas afectadas / usuarios / clientes** | Aportan, cuando procede, sus necesidades, experiencias y evidencia pertinente para comprender qué valoran distintas personas, en qué condiciones y qué efectos podrían experimentar. | La participación de una persona no garantiza que represente a todo un grupo, ni le atribuye por sí misma autoridad de decisión o responsabilidad de ejecución. Su experiencia tampoco constituye una demostración causal. |
| **Responsable de ejecución** | Responde del plan, la adopción, los riesgos y el seguimiento de la intervención cuando esta se autoriza. Hace explícitos los responsables de las actividades, su estado, las desviaciones y las cuestiones que deben revisarse. | Identificar un posible responsable o desarrollar un plan no autoriza ACT. La ejecución de las actividades planificadas tampoco demuestra por sí sola que se haya construido valor. |
| **Apoyo analítico o IA** | Realiza tareas delimitadas, como organizar información, identificar lagunas o ayudar a documentar el análisis, manteniendo la procedencia de las aportaciones y su revisión y verificación humanas. | Una salida de IA no constituye por sí misma evidencia de los hechos que describe. Un sistema de IA no puede asumir la responsabilidad humana de decidir o ejecutar. Tampoco quien realiza el análisis adquiere por ello autoridad de decisión. |

Los seis grupos no representan seis puestos de trabajo obligatoriamente distintos ni excluyen otras funciones que resulten pertinentes en un caso concreto. Su finalidad es hacer visibles las contribuciones y responsabilidades que sostienen el trabajo.

En particular, hay que distinguir la aportación de conocimiento de la responsabilidad de verificar las afirmaciones que se incorporan a los registros. Un participante puede comunicar una dificultad que ha experimentado; otro puede contrastar la relación entre esa dificultad y una restricción del sistema mediante información de la que dispone legítimamente. La verificación requiere determinar quién tiene el conocimiento, acceso y responsabilidad apropiados para revisar la afirmación concreta y su fundamento. El facilitador puede ayudar a coordinar esta revisión, pero no sustituye automáticamente a quien debe realizarla.

### Comprender las perspectivas de las personas afectadas

La participación de las personas afectadas resulta especialmente relevante porque el valor que se pretende construir no puede comprenderse únicamente desde los objetivos de quien promueve una intervención.

En una organización, por ejemplo, una alternativa podría parecer atractiva si facilita la coordinación de un proceso. Sin embargo, para examinar su posible contribución al valor habría que comprender también las necesidades de quienes utilizan el servicio, las tareas que realizan los profesionales implicados y los efectos que el cambio podría tener sobre unos y otros. La mejora de un aspecto del funcionamiento no permite concluir que todas las personas resultarán beneficiadas.

Los participantes de dominio, el facilitador y el responsable de decisión contribuyen a comprender esas perspectivas, pero no cabe presumir que cualquiera de ellos pueda hablar en nombre de todas las personas afectadas. Tampoco la aportación de una experiencia individual permite atribuirla automáticamente a un colectivo.

Escuchar a las personas afectadas y examinar su experiencia puede ayudar a identificar necesidades que no se habían considerado, revisar la delimitación de una oportunidad o precisar los criterios aplicables a una decisión. Ese conocimiento se incorpora al trabajo con las cautelas correspondientes sobre su alcance, procedencia, privacidad y representatividad. No equivale a demostrar una relación causal ni a transferir a esas personas la responsabilidad de decidir o ejecutar.

### Combinar funciones sin perder claridad

Un equipo pequeño puede combinar roles sin adoptar una estructura organizativa compleja. Una persona puede facilitar el trabajo y proporcionar apoyo analítico. Una persona con conocimiento de dominio puede asumir además la coordinación de una intervención, si se le asigna esa responsabilidad y dispone del mandato correspondiente. El patrocinador puede asumir la responsabilidad de una decisión cuando se haya confirmado su autoridad para adoptarla.

Estas combinaciones pueden ser apropiadas, pero no hacen intercambiables las funciones. Por ejemplo, si quien facilita el trabajo también realiza un análisis, conviene identificar esa segunda contribución y quién puede contrastar las afirmaciones que de ella se derivan. Si la misma persona propone una alternativa y tiene autoridad para decidir sobre ella, las razones de la decisión y los límites de su autoridad deben seguir siendo explícitos.

Para examinar una posible asignación de funciones, resulta útil formular cuatro preguntas:

1. ¿Quién aporta conocimiento del sistema y quién puede verse afectado por las transformaciones que se consideran?
2. ¿Quién contrasta las afirmaciones relevantes y la evidencia en la que se apoyan?
3. ¿Quién tiene el mandato para adoptar la decisión concreta o autorizar la siguiente actuación?
4. ¿Quién responde del trabajo acordado y, si llega a autorizarse la ejecución, de su plan, adopción, riesgos y seguimiento?

Las respuestas no dependen de alcanzar un número determinado de personas, sino de que las responsabilidades estén claramente identificadas, de que las contribuciones puedan revisarse y de que cada actuación respete el mandato y las condiciones acordadas. Cuando las reglas del caso requieren una revisión adicional o reservan una decisión a una autoridad concreta, combinar funciones no permite eludir esas condiciones.

Las [fichas maestras de los artefactos](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-040) permiten conservar esta información en los registros que ya conocemos.

| Registro | Información relevante para identificar las responsabilidades |
|---|---|
| A1 | El encargo, las partes interesadas, los criterios, las condiciones acordadas y el responsable de decisión. |
| A3 | La procedencia de las contribuciones al modelo, las distintas perspectivas y las lagunas o desacuerdos que requieren contraste. |
| A5 | Las fuentes y autoría de la evidencia, sus limitaciones, el estado de verificación y la persona revisora. |
| A6 | La autoridad responsable de decidir, los fundamentos de la decisión, el mandato y el alcance autorizado para la siguiente actuación. |
| A7 | Los responsables de cada actividad, sus condiciones y estado, los riesgos, las desviaciones y el seguimiento del plan. |

No es necesario crear otro artefacto para identificar estas funciones. Cada registro conserva además su responsable, autoría y contribuciones, que no necesariamente corresponden a la misma persona. Así se puede reconstruir quién elaboró una afirmación, quién aportó información, quién la revisó y cómo llegó a fundamentar una decisión.

### Aplicación: las distintas perspectivas de la clínica

Retomemos el [caso ficticio de la clínica ambulatoria](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-041). Queremos comprender las demoras en el acceso a las citas y estudiar cómo mejorar el acceso oportuno preservando la calidad, las prioridades clínicas existentes y una carga de trabajo sostenible. No se ha establecido la causa de las demoras.

Para orientar ese trabajo, interesa comprender las aportaciones de las personas que participan en el proceso y de quienes pueden experimentar sus efectos.

| Perspectiva o función | Aportación que interesa comprender | Límite |
|---|---|---|
| Pacientes y cuidadores | Experiencias de acceso, incertidumbres y necesidades, recogidas cuando procede y respetando la privacidad. | No atribuir una experiencia particular a todos los pacientes ni presumir autorización de acceso a datos clínicos. |
| Recepción y administración | Conocimiento de la gestión y coordinación de citas, de los registros y de posibles incidencias. | No atribuir causas a las incidencias sin evidencia ni delegar decisiones clínicas. |
| Profesionales sanitarios y función de salvaguardas clínicas | Conocimiento de las restricciones asistenciales y de las condiciones que permiten preservar los criterios clínicos existentes. | Participar en el estudio no autoriza cambiar las prioridades clínicas o ejecutar una intervención. |
| Dirección y operaciones | Conocimiento de las condiciones del encargo, los recursos y las decisiones; posible función de patrocinio. | Debe identificarse formalmente la autoridad competente para autorizar una eventual prueba. |
| Coordinación del proceso de citas | Conocimiento del proceso y posible responsabilidad operativa del plan, si se asigna y autoriza. | No se ha iniciado ACT ni se han autorizado preparativos operativos. |

A estas perspectivas podría añadirse, en una situación hipotética, una persona que facilite el estudio y apoye el análisis. Podría ayudar a relacionar las preguntas sobre el proceso con la información disponible, documentar las perspectivas divergentes y hacer visibles las cuestiones que requieren revisión. No podría sustituir por su propia interpretación el conocimiento de los profesionales, la experiencia de las personas afectadas o el mandato de quien deba decidir.

La asignación de funciones en este ejemplo no representa nombramientos, permisos ni actividades efectivamente realizados. Sirve para examinar qué conocimientos y responsabilidades serían necesarios, cuáles pueden combinarse y qué cuestiones siguen pendientes antes de una eventual intervención.

### Actividad formativa

Imaginemos, como variante del caso ficticio, que el equipo está constituido por un representante de operaciones, una persona que combina facilitación y apoyo analítico y otra que conoce la coordinación del proceso de citas. Cuando sea pertinente y esté permitido, podrán consultarse pacientes y cuidadores, personal de recepción y administración y referentes clínicos.

La autoridad para autorizar la ejecución no se ha confirmado formalmente. Una herramienta de IA ha producido un resumen de información que todavía no ha sido contrastado.

1. ¿Qué funciones pueden combinarse en este equipo y qué aportaciones pueden realizar sus integrantes y las demás personas consultadas?
2. ¿Quién debería contrastar las afirmaciones materiales del resumen y cómo quedaría constancia de la revisión?
3. ¿Quién podría adoptar una decisión y quién respondería de una eventual ejecución?
4. ¿Qué perspectivas, responsabilidades o mandatos requieren confirmación? ¿Qué actividades no cabe iniciar?

**Respuesta razonada.** La persona que facilita el trabajo puede realizar también tareas de apoyo analítico, haciendo explícitas ambas funciones y sus aportaciones. La persona que conoce el proceso de citas puede contribuir al modelo y contrastar las afirmaciones correspondientes a su ámbito. Las personas afectadas, el personal de recepción y administración y los profesionales sanitarios pueden aportar perspectivas pertinentes respetando sus distintos ámbitos de conocimiento y las condiciones de participación.

Los elementos materiales del resumen producido con IA deben ser contrastados por una persona con conocimiento pertinente y acceso legítimo a las fuentes. En A5 deben documentarse su procedencia, las limitaciones y el estado de revisión. No cabe presentar una afirmación generada por IA como una observación del sistema sin verificarla.

El representante de operaciones puede contribuir a formular o fundamentar una decisión dentro del encargo que le corresponda, pero su autoridad concreta debe identificarse en A1 y A6. La persona conocedora de la coordinación podría asumir la responsabilidad operativa de un plan si esta se le asigna expresamente y dispone del mandato pertinente. Nada en el ejemplo acredita que ese nombramiento o esa autorización ya existan.

Deberían confirmarse las perspectivas que necesitan incorporarse, las responsabilidades de revisión, las salvaguardas, la responsabilidad del eventual plan y la autoridad competente. Es posible continuar el trabajo de comprensión dentro del mandato vigente. No es legítimo iniciar una ejecución o preparativos operativos no autorizados. Pueden proponerse otras combinaciones de funciones siempre que se justifique quién contribuye, quién contrasta, quién decide y quién responde, y se mantenga explícito lo que sigue pendiente.

Las personas que desempeñan estas funciones necesitan compartir y revisar conocimiento, preservar la procedencia de sus contribuciones y documentar las decisiones. Pueden hacerlo con soportes y herramientas distintos. ¿Qué elementos del trabajo deben mantenerse íntegros aunque cambien esas herramientas? Esta cuestión nos lleva al apartado siguiente.


## 8.8 Aplicar VALUE con o sin herramientas digitales

### El método no depende de la herramienta

Supongamos que dos equipos intentan comprender una oportunidad de valor. Uno desarrolla el trabajo mediante fichas en papel, reuniones y mapas que elabora durante las sesiones. El otro utiliza documentos compartidos y aplicaciones que facilitan la organización de la información. ¿En qué condiciones podemos considerar que ambos aplican VALUE?

Lo que importa no es que utilicen los mismos instrumentos, sino que preserven el significado y las relaciones de los elementos metodológicos que hemos estudiado: la intención de valor, las preguntas, los modelos, las hipótesis, las evidencias, las decisiones, las responsabilidades y lo aprendido.

El [diseño integrado de VALUE](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-039) establece que el método debe poder aplicarse sin depender de un software específico. Por ejemplo, ValueLabOS, el ecosistema digital y colaborativo de apoyo presentado en 8.1, no constituye un requisito para comprender o utilizar VALUE, tal como se explicita en la [arquitectura de identidad de TGCV, VALUE y ValueLabOS](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-042).

Esto no significa que todos los soportes sean igualmente adecuados en cualquier situación. El volumen y la complejidad de la información, la necesidad de colaborar, las posibilidades de acceso, la seguridad, la privacidad y los requisitos de conservación y revisión del historial pueden condicionar la elección. Un equipo reducido puede mantener un registro mediante fichas físicas bien identificadas, mientras que otro puede necesitar un sistema digital que permita consultar y revisar de manera controlada un conjunto más amplio de registros relacionados. En ambos casos debe poder reconstruirse el fundamento de las afirmaciones y decisiones.

Una herramienta puede facilitar el trabajo metodológico, pero su implementación no define por sí misma el método. Incorporar, por ejemplo, una función de visualización que permita consultar de otra manera las relaciones de un sistema no introduce un nuevo artefacto de VALUE. Los cambios en el significado de sus conceptos, funciones, artefactos o reglas requieren una justificación y una revisión metodológica, así como su incorporación explícita a las especificaciones de referencia y su historial de versiones. El desarrollo de aplicaciones de referencia puede contribuir a identificar necesidades y oportunidades de mejora; su existencia no demuestra la validez ni la eficacia de VALUE.

### Distinguir el registro de sus soportes y representaciones

Hemos visto que los artefactos A1–A8 estructuran el contenido del trabajo. Al llevarlos a la práctica resulta importante distinguir qué información se mantiene como registro de referencia y cómo se elabora, conserva o presenta.

| Elemento | Función y ejemplo |
|---|---|
| **Registro canónico** | Conserva el contenido identificable y revisable de una instancia de un artefacto, con su estado, procedencia, responsabilidad y vínculos. Por ejemplo, la ficha de oportunidad A2 de un caso determinado. |
| **Soporte** | Medio físico o digital en el que se mantiene el registro: una ficha en papel, un expediente documental o un sistema digital apropiado. |
| **Vista** | Selección o representación de información del registro para facilitar su comprensión desde una perspectiva o en respuesta a una pregunta. Por ejemplo, un mapa de actores o de capacidades elaborado a partir del modelo del sistema de valor (A3). |
| **Plantilla o formulario** | Estructura que facilita recoger, editar o consultar la información pertinente de un artefacto. Una plantilla vacía proporciona una forma de trabajar, pero no acredita que el trabajo requerido haya sido realizado. |

Una ficha en papel puede constituir el registro de referencia o ser una copia de consulta, según la forma en que el equipo acuerde mantenerla. De manera análoga, una pantalla que presenta información de un artefacto puede utilizarse para actualizar dicho registro o simplemente para consultar una parte de su contenido.

En VALUE, mantener un único registro de referencia no significa prohibir que existan varias hipótesis sobre una oportunidad, numerosas entradas de evidencia, contribuciones de diferentes personas o representaciones diversas de un mismo modelo. Significa que cada instancia de un artefacto debe tener una identidad estable y una versión de referencia controlada, con la que se relacionen las diferentes representaciones, revisiones y copias de consulta.

Veamos tres consecuencias prácticas:

- La intención de valor (A1) puede elaborarse utilizando una plantilla visual y consultarse mediante un documento. No deben mantenerse como dos intenciones de valor independientes que puedan llegar a expresar propósitos y criterios diferentes para el mismo encargo.
- El modelo del sistema de valor (VSM, A3) integra el conocimiento sobre el sistema. Las vistas de actores, capacidades, flujos y perspectivas permiten comprender distintos aspectos del mismo modelo; no deben convertirse en modelos paralelos que mantengan independientemente las mismas capacidades o relaciones.
- Una matriz comparativa puede facilitar el examen de alternativas y un informe ejecutivo puede comunicar las razones de una decisión. Ninguno sustituye al registro de decisión A6 ni a los registros de evidencia de los que proceden esas razones.

Las vistas pueden ser complementarias, ya que cada una selecciona información relevante para determinados propósitos. Si una vista omite una relación que no es pertinente para la cuestión que presenta, ello no significa que la relación esté ausente del modelo. Tampoco una representación puede acreditar información que el equipo no ha documentado ni contrastado.

### Qué debe conservarse al cambiar de soporte

Las [fichas maestras de los artefactos](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-040) establecen un conjunto de requisitos comunes para identificar y revisar cada instancia. Con independencia del soporte elegido, conviene examinar cuatro dimensiones.

| Dimensión | Información que debe conservarse |
|---|---|
| Identificación y contexto | Identificador estable del registro, caso o iniciativa al que pertenece, finalidad y vínculos con los artefactos relacionados. Las referencias permiten localizar el contenido sin tener que duplicarlo. |
| Estado y evolución | Versión, estado de trabajo, fecha de creación y última actualización, historial de los cambios relevantes y sus motivos. Debe ser posible recuperar las versiones y decisiones previas sin sobrescribirlas silenciosamente. |
| Responsabilidad y contribución | Responsable del registro, autoría y contribuciones distinguibles, persona que revisa las afirmaciones pertinentes y, cuando corresponda, autoridad responsable de la decisión. |
| Fundamento y límites | Fuentes y procedencia, distinción entre observaciones, hipótesis, supuestos, inferencias, decisiones y resultados observados; evidencia contradictoria, cuestiones abiertas, limitaciones y datos ausentes o campos no aplicables. |

Estos requisitos comunes se complementan con el contenido específico de cada artefacto. Por ejemplo, A2 recoge las preguntas y los supuestos iniciales sobre la oportunidad, mientras que A6 documenta la decisión y el mandato del siguiente paso.

El estado de cada registro debe corresponder al trabajo efectuado y a su revisión. Una versión más reciente puede ser un borrador que introduce cambios todavía no aceptados. Que otra versión se haya aceptado para el caso no significa que el conocimiento que contiene haya quedado validado universalmente.

En un soporte físico, las referencias pueden consistir en identificadores y localizaciones legibles de otros registros y fuentes. Las anotaciones fechadas, las firmas o atribuciones pertinentes y la conservación controlada de versiones pueden ayudar a reconstruir la evolución del trabajo. En un soporte digital, los campos estructurados, los mecanismos de consulta, los vínculos y el historial de cambios pueden facilitar esta labor cuando funcionan y se utilizan adecuadamente. Un hipervínculo roto o cuyo contenido no puede consultarse legítimamente no permite por sí mismo verificar una afirmación.

Al pasar de un soporte a otro, por tanto, es necesario identificar el registro y la versión de referencia, contrastar el contenido y sus relaciones con el origen, documentar el cambio y mantener las versiones y estados pertinentes. Las copias destinadas a consulta necesitan indicar de qué registro y versión proceden. Así pueden utilizarse sin constituir nuevas fuentes autorizadas que evolucionen de forma independiente.

Si al cambiar de soporte se pierde información relevante, debe documentarse la limitación y revisarse si impide considerar equivalente el registro resultante. Digitalizar documentación o cambiar su presentación no justifica eliminar incertidumbres, modificar las condiciones de una autorización o trasladar información fuera del alcance permitido.

### Aplicación: una misma oportunidad de valor en dos soportes

Retomemos el [caso ficticio de la clínica ambulatoria](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-041). En el escenario se mencionan quejas por las demoras en el acceso a las citas y una sospecha de problemas de coordinación. Todavía no se ha establecido qué factores contribuyen a esas demoras ni se ha comprobado la calidad y disponibilidad de los registros que permitirían investigar la cuestión.

Veamos cómo podría mantenerse un extracto de A2, la ficha de oportunidad, mediante dos soportes alternativos. La identidad y la versión de la tabla son únicamente ilustrativas. El contenido es parcial y no representa un registro completo, revisado o aceptado en una organización real.

| Información | Ficha manual | Registro digital |
|---|---|---|
| Identidad y versión | Oportunidad de citas (A2); versión ilustrativa 1. | Oportunidad de citas (A2); versión ilustrativa 1. Se mantiene la misma identidad. |
| Estado y responsable | Borrador de ejercicio; responsable pendiente de asignación. | Borrador de ejercicio; responsable pendiente de asignación. |
| Contexto y señal | Clínica ficticia; quejas por demora según el escenario. | Clínica ficticia; quejas por demora según el escenario. La naturaleza ficticia de la información queda explícita. |
| Interpretación e incertidumbre | Sospecha de problemas de coordinación, no causa confirmada. Calidad y disponibilidad de los datos pendientes de comprobar. | Sospecha de problemas de coordinación, no causa confirmada. Calidad y disponibilidad de los datos pendientes de comprobar. |
| Procedencia, referencias y requisitos pendientes | Remisión al apartado 5 del caso ficticio y a la intención de valor A1 del caso. En este extracto no se han cumplimentado fecha real, autoría, revisión ni responsable del caso. | Mismas referencias localizables, limitaciones y requisitos pendientes; no se introducen datos para completar los campos. |

Aunque cambie el modo de introducir y consultar la información, los elementos del registro permanecen. Si posteriormente se decidiera mantenerlo en un soporte digital, habría que conservar la identidad, contrastar la transcripción del contenido y sus referencias, y documentar el traslado y su procedencia. Una eventual nueva versión debería distinguirse de la versión de origen. La ficha física podría conservarse como copia identificada de esta última, sin mantenerla como otro registro de referencia independiente.

La transcripción no implica que la oportunidad haya cambiado, que las preguntas hayan recibido respuesta o que el trabajo haya sido revisado. En particular, la sospecha sobre la coordinación debe conservar su carácter de hipótesis no confirmada. Tampoco puede asignarse un responsable ficticio o dar por realizada una revisión solo para que la representación parezca completa. Una vista resumida puede omitir algunos detalles de un registro completo, pero debe permitir identificar de dónde procede y conservar las incertidumbres pertinentes para no inducir a una interpretación incorrecta.

La figura 8.5 muestra el mismo registro en soportes alternativos y sus formas de consulta y captura.

![Un registro A2 identificado se muestra como contenido común de dos soportes alternativos, manual y digital, no como dos registros maestros. Una vista resumida y una plantilla de captura referencian el mismo registro y su versión.](../../../assets/diagrams/TV-DIA-104/source/one-record-alternative-media.es.svg)

*Figura 8.5. Un mismo registro, diferentes soportes y representaciones. La forma de mantener o consultar un registro puede cambiar sin alterar su significado, siempre que se preserve su identidad, procedencia, estado y trazabilidad. Las vistas y plantillas no crean otras fuentes de verdad.*

### Herramientas analíticas, inteligencia artificial y revisión humana

El noveno principio de VALUE, presentado en 8.3, establece que la tecnología y la inteligencia artificial apoyan el proceso, pero no sustituyen la verificación, el juicio ni la responsabilidad humana. Esta distinción se aplica tanto a la elaboración de los registros como al análisis del sistema y la exploración de alternativas.

Las herramientas digitales pueden facilitar la organización, búsqueda y representación de información, y las herramientas analíticas pueden ayudar a examinar relaciones o explorar las consecuencias hipotéticas de determinadas condiciones. La IA puede apoyar tareas como la elaboración de resúmenes o borradores y la identificación de cuestiones que merecen contraste. Ninguna de estas aportaciones elimina la necesidad de examinar las fuentes, criterios, supuestos y limitaciones del resultado.

Supongamos, por ejemplo, que durante la transcripción de la ficha A2 de la clínica una herramienta genera la frase: «Las demoras se deben a problemas de coordinación». La fuente solo menciona una sospecha, de manera que la frase producida introduce una afirmación causal no fundamentada en el material de origen.

Una persona con conocimiento pertinente y acceso legítimo a la fuente debe contrastar esa afirmación, recuperar la distinción entre una sospecha y una causa establecida, y dejar constancia de la procedencia y revisión de la propuesta. Deben conservarse las limitaciones correspondientes y los motivos de los cambios relevantes. La corrección permite restituir el significado de la información que se pretendía documentar; no demuestra que la sospecha sea verdadera.

Para examinar una aportación de una herramienta analítica o de IA interesa poder responder a cuestiones como:

- ¿Qué tarea se le ha encomendado y de qué fuentes procede la información utilizada?
- ¿Qué procedimiento o herramienta ha producido el resultado y qué condiciones o supuestos son relevantes para interpretarlo?
- ¿Qué afirmaciones pueden contrastarse con el material de origen? ¿Qué limitaciones, discrepancias o incertidumbres subsisten?
- ¿Quién ha revisado los elementos materiales de la aportación y qué queda pendiente de verificación?

Una afirmación todavía no contrastada debe mantenerse identificada como tal. Si se incorpora al trabajo para facilitar una investigación, por ejemplo como hipótesis por examinar, no debe convertirse por ese motivo en evidencia positiva en A5. De la misma manera, los resultados de una simulación pueden servir para explorar las consecuencias de ciertos supuestos, pero no acreditan una observación real del sistema ni la eficacia de la intervención.

El uso de una herramienta tampoco amplía el mandato del equipo. No autoriza acceder a datos reales, contactar a las personas afectadas o realizar preparativos operativos fuera del alcance permitido. No deben introducirse en una herramienta de generación datos identificables o información cuyo tratamiento no esté autorizado. La revisión de una aportación no sustituye a la autorización de las decisiones ni permite presumir validación científica.

### Actividad formativa

Considera que dos personas mantienen el extracto de A2 de la clínica, una mediante una ficha manual y la otra a través de una representación digital. Esta última utiliza otro identificador, omite la procedencia de la información y, por sugerencia de una IA, expresa que los problemas de coordinación son la causa de las demoras. Además, aparece marcada como «aceptado» pese a que no se ha realizado una revisión.

1. ¿Qué diferencias corresponden al cambio de soporte y cuáles alteran el contenido o el estado del registro?
2. ¿Qué elementos deben recuperarse y cómo evitar que existan dos fuentes de referencia que evolucionen de forma independiente?
3. ¿Qué papel pueden cumplir las herramientas y quién debería revisar el contenido generado?
4. ¿Qué podemos afirmar una vez corregido el registro y qué no podemos deducir de esa corrección?

**Respuesta razonada.** Cambiar el soporte o la presentación puede ser compatible con mantener el mismo registro. Cambiar su identidad, eliminar la procedencia, expresar una hipótesis como un hecho y atribuirle un estado de aceptación sin revisión no son meros cambios de presentación.

Debe identificarse el registro de referencia y la versión de origen, restituir la identidad, referencias, procedencia y estado real del trabajo, conservar la hipótesis como no confirmada y explicitar las cuestiones que siguen pendientes, entre ellas responsable, fecha y revisión. El historial debe permitir reconstruir los cambios relevantes y sus motivos. Si se decide mantener el registro en un soporte digital, las copias o vistas de consulta deberán indicar su relación con la versión de referencia, sin convertirse en otros registros maestros.

Las herramientas pueden ayudar a elaborar, trasladar, organizar o revisar la información, pero las afirmaciones materiales generadas permanecen como propuestas hasta que una persona adecuada las contraste y documente la revisión. Los límites de acceso y tratamiento de información se mantienen.

Al corregir la frase relativa a la coordinación recuperamos la distinción que constaba en la fuente entre una sospecha y una causa confirmada. No hemos obtenido por ello evidencia de causalidad, demostrado el valor de una alternativa ni autorizado ACT.

Hemos visto que VALUE puede mantenerse como un método independiente de las herramientas que lo facilitan. Queda por precisar el significado de esa independencia en relación con TGCV como programa de investigación y ValueLabOS como ecosistema digital de apoyo. Abordaremos esa complementariedad en el último apartado del capítulo.


## 8.9 Relación con TGCV y ValueLabOS: complementariedad sin equivalencia

### Tres ámbitos con funciones complementarias

A lo largo del capítulo hemos comprendido cómo VALUE organiza el esfuerzo deliberado de construcción de valor. En la Parte I estudiamos las posibilidades y dinámicas de transformación de los sistemas, y en el capítulo 7 examinamos cómo se relacionan esas posibilidades con las cuestiones de valoración y construcción de valor. Conviene precisar ahora qué conexión existe entre esos fundamentos, VALUE y las herramientas que pueden apoyar su aplicación.

La [arquitectura de identidad de TGCV, VALUE y ValueLabOS](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-042) establece tres ámbitos complementarios con funciones diferentes.

| Ámbito | Pregunta distintiva | Función y alcance de sus afirmaciones |
|---|---|---|
| **TGCV — Programa de investigación** | ¿Cómo cambian las posibilidades de transformación de los sistemas, bajo qué condiciones y qué trayectorias pueden considerarse? | Formula y desarrolla conceptos, modelos e hipótesis susceptibles de contraste científico. No prescribe por sí solo qué transformación o criterio de valoración debe elegirse en un caso. |
| **VALUE — Metodología aplicada de referencia** | ¿Cómo organizar la comprensión, el diseño, la decisión, la actuación autorizada y el aprendizaje sobre la construcción de valor? | Orienta el trabajo mediante el VCF, el VSM, los artefactos, la evidencia y las responsabilidades. Su utilidad y eficacia requieren evaluación. No constituye una teoría científica validada ni una traducción literal de TGCV. |
| **ValueLabOS — Ecosistema digital y colaborativo de apoyo** | ¿Cómo facilitar la aplicación, la experimentación, la documentación, la evaluación, el aprendizaje compartido y la evolución del marco? | Se concibe para facilitar el trabajo con VALUE y contribuir a examinarlo y desarrollarlo a partir de la experiencia. No es un requisito para aplicar VALUE, no redefine automáticamente la metodología y no constituye una demostración de su eficacia ni de los fundamentos científicos. |

La relación entre los tres ámbitos no representa una cadena de fases por las que deba transcurrir toda intervención. Las preguntas y modelos desarrollados en la investigación pueden orientar cuestiones que interese explorar a través de VALUE. A su vez, el trabajo metodológico permite documentar los supuestos, evidencias, decisiones y aprendizajes de los casos. Un ecosistema concebido para apoyar ese trabajo puede facilitar el examen compartido de la experiencia y la formulación de propuestas de mejora y nuevas preguntas de investigación.

Sin embargo, la posibilidad de establecer esas relaciones no equivale a demostrar que cada componente de VALUE se deriva de TGCV o que la experiencia de una intervención valida las hipótesis científicas. Para que la experiencia contribuya al contraste de una hipótesis es necesario determinar qué evidencia pertinente proporciona, en qué condiciones se obtuvo y mediante qué diseño de evaluación puede interpretarse.

TGCV conserva su autonomía como programa de investigación y sus preguntas no quedan subordinadas al desarrollo de un producto o a la necesidad de justificar una propuesta metodológica. VALUE, por su parte, puede utilizarse para organizar una intervención sin que las hipótesis científicas abiertas de TGCV hayan sido confirmadas. Y, como vimos en 8.8, el método no depende de la utilización de ValueLabOS.

La figura 8.6 sintetiza las funciones complementarias de los tres ámbitos y los límites de su relación.

![Tres ámbitos separados: TGCV estudia transformaciones y contrasta hipótesis, VALUE organiza la intervención y ValueLabOS apoya aplicación y evaluación. La articulación entre investigación y método está por contrastar; el ecosistema no es requisito y ninguno demuestra causalidad por sí solo.](../../../assets/diagrams/TV-DIA-105/source/tgcv-value-valuelabos-complementarity.es.svg)

*Figura 8.6. Investigación, método y ecosistema: complementariedad y límites. TGCV, VALUE y ValueLabOS cumplen funciones complementarias; el puente científico-metodológico debe contrastarse y la implementación no define ni valida el método.*

### ¿Qué podría aportar el análisis de las posibilidades de transformación?

El [diseño integrado de VALUE](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-039) plantea una cuestión de investigación que resulta central para comprender la posible articulación entre TGCV y el trabajo metodológico:

**¿Aporta información adicional para comprender oportunidades y justificar decisiones el hecho de modelar explícitamente las transformaciones accesibles, sus condiciones y restricciones?**

Conocer cómo funciona actualmente un sistema, qué relaciones existen entre sus componentes y qué resultados se obtienen permite identificar necesidades y formular preguntas sobre posibles mejoras. TGCV añade otra perspectiva: examinar qué transformaciones podrían estar accesibles bajo las condiciones del sistema y cómo esas posibilidades podrían cambiar.

La cuestión tiene importancia para VALUE porque, al estudiar una oportunidad, podemos encontrarnos no solo ante una elección entre alternativas ya disponibles, sino ante la necesidad de modificar las condiciones que permitirían realizar una transformación. El conocimiento de las capacidades, dependencias, recursos y restricciones del sistema puede contribuir a comprender cuáles son esas condiciones y qué cuestiones siguen pendientes.

No obstante, reconocer una [transformación candidata](../../../glossary/es/transformacion-candidata.md) no demuestra que sea una [transformación accesible](../../../glossary/es/transformacion-accesible.md). Para establecer su accesibilidad es necesario analizar si se satisface el criterio correspondiente bajo las condiciones especificadas. Del mismo modo, la accesibilidad de una transformación no equivale a la [alcanzabilidad](../../../glossary/es/alcanzabilidad.md) de un determinado estado, y las [trayectorias](../../../glossary/es/trayectoria.md) que podrían considerarse no demuestran las que efectivamente se realizarán.

El [modelo del sistema de valor (VSM)](../../../glossary/es/modelo-del-sistema-de-valor.md) de VALUE permite recoger información sobre el propósito, las capacidades, relaciones, conocimiento, flujos y restricciones del sistema. Parte de esa información podría resultar pertinente para estudiar sus posibilidades de transformación. Sin embargo, un VSM o una vista elaborada a partir de él no equivale por sí mismo a un modelo formal de TGCV, ni acredita que se hayan caracterizado las transformaciones accesibles o las trayectorias. Aplicar VALUE no exige construir un modelo matemático de TGCV para cada caso.

#### Examinar el posible aporte informacional

Para investigar si el análisis explícito de las posibilidades aporta algo al trabajo, necesitamos una referencia adecuada respecto a la cual examinarlo. Por ejemplo, podríamos comparar dos maneras de abordar una misma cuestión suficientemente delimitada:

| Análisis de referencia | Análisis que incorpora explícitamente las posibilidades de transformación |
|---|---|
| Examina el funcionamiento del sistema, sus condiciones, sus relaciones y los resultados obtenidos. | Incorpora además el examen explícito de las transformaciones candidatas, sus condiciones de accesibilidad y las restricciones que afectan a sus posibilidades. |

La comparación no debería construirse de manera que se atribuyan artificialmente las limitaciones de un análisis insuficiente a la ausencia de esa perspectiva adicional. Ambos análisis deben examinarse en relación con una misma pregunta y condiciones suficientemente especificadas.

Podríamos preguntarnos, por ejemplo, si el segundo análisis permite identificar alternativas pertinentes que no se habían considerado, poner de manifiesto condiciones previamente ignoradas o aportar fundamentos verificables para una decisión. Sería necesario examinar la procedencia de la información, sus supuestos, límites y posibles explicaciones alternativas de las diferencias entre ambos análisis. También interesa determinar qué recursos requiere ese trabajo y si la aportación es pertinente para la cuestión que motiva la comparación.

Estos son ejemplos de preguntas para orientar una evaluación, no criterios universales, una escala de utilidad ni un protocolo validado. Enumerar más alternativas o disponer de una representación visual más detallada no demuestra por sí solo que se comprenda mejor la oportunidad. El posible aporte informacional debe evaluarse: podría ser relevante y verificable, pero también insuficiente o poco pertinente para una determinada decisión.

### Aportar conocimiento y contribuir causalmente al valor son cuestiones diferentes

Una vez formulada la pregunta sobre el posible aporte informacional de TGCV al trabajo de VALUE, es necesario distinguirla de otra cuestión científica: ¿en qué condiciones los cambios en la accesibilidad de las transformaciones contribuyen causalmente a modificar el valor realizado?

Como vimos en el apartado 6.8 del [capítulo 6](../part-01-understanding-transformation/ch-06-transformacion-y-valor-las-distinciones-necesarias.md), se han obtenido evidencias acotadas en la investigación de TGCV: evidencia causal empírica acotada sobre trayectorias posteriores bajo una operacionalización específica de accesibilidad y evidencia causal sintética acotada sobre una medida de valor definida experimentalmente. Esos resultados no establecen una relación causal general entre accesibilidad y valor. Quedan abiertas la investigación empírica de esa relación y las cuestiones acerca de su alcance, capacidad predictiva y generalización.

Encontrar que un análisis de las transformaciones accesibles aporta información útil para justificar una decisión no demuestra por sí mismo que dicha información produzca un incremento del valor realizado ni que ampliar las posibilidades del sistema tenga necesariamente ese efecto. Tampoco establecer una contribución causal en un contexto y sobre una medida determinada demuestra que cualquier utilización de VALUE vaya a mejorar las decisiones o los resultados.

La complementariedad entre los ámbitos permite plantear diferentes preguntas de investigación y evaluación. Pero la respuesta a cada una requiere evidencia apropiada a la afirmación que se pretende sostener. En particular, comprobar que una herramienta conserva correctamente la información de un registro no equivale a demostrar que su uso mejora el trabajo metodológico; demostrar una mejora del trabajo metodológico no equivale a confirmar una relación causal científica entre accesibilidad y valor.

### Qué permiten afirmar las distintas evidencias

En los capítulos 6 y 7 distinguimos la disponibilidad de posibilidades, las valoraciones prospectivas, las acciones efectivamente realizadas, sus resultados y la atribución causal. Estas distinciones nos ayudan a interpretar las afirmaciones que puedan formularse al aplicar VALUE.

| Afirmación | Qué se necesitaría para fundamentarla | Qué no implica |
|---|---|---|
| Una transformación es accesible o ha cambiado el conjunto de posibilidades. | Identificar la transformación candidata, el criterio de accesibilidad y las condiciones pertinentes. Para establecer un cambio, comparar con una configuración de referencia bajo condiciones explícitas. | Que la transformación vaya a realizarse, esté autorizada, sea deseable o contribuya al valor realizado. |
| Existe [valor potencial](../../../glossary/es/valor-potencial.md) o se ha estimado un [valor esperado](../../../glossary/es/valor-esperado.md). | Especificar los criterios de valoración, perspectivas, referencia y horizonte pertinentes. Para una estimación, también la información utilizada, los supuestos y la incertidumbre. | Que se haya obtenido ese valor o que aumentar el número de posibilidades lo garantice. |
| Se adoptó una decisión, se autorizó o se ejecutó una actuación. | Registro de la decisión y de la autorización, cuando corresponda; para afirmar ejecución, evidencia de las actividades efectivamente realizadas en sus condiciones. | Que se haya obtenido un resultado útil, construido valor o demostrado una relación causal. |
| Se ha observado y valorado un resultado. | Evidencia del resultado, criterios y referencia para valorarlo, alcance, horizonte y partes interesadas. | Que todas las diferencias observadas sean atribuibles a VALUE, al ecosistema de apoyo o a cambios de accesibilidad; que el valor total haya aumentado para todos. |
| Una actuación o cambio ha realizado una [contribución causal](../../../glossary/es/contribucion-causal.md) al resultado. | Una pregunta causal especificada, comparación y diseño de evaluación adecuados, evidencia y supuestos pertinentes, examen de explicaciones alternativas y límites de atribución. | Que un solo resultado acredite la validez general del programa de investigación, la eficacia de la metodología o la utilidad de toda implementación. |

Las distinciones no constituyen una cadena causal obligatoria. Por ejemplo, obtener información fiable que responda a una necesidad de conocimiento puede constituir por sí mismo un resultado valioso. No hace falta esperar a una intervención posterior para examinar si se ha construido ese tipo de valor. También la disponibilidad de una posibilidad puede ser valorada en el presente si responde a necesidades y existen criterios y evidencias pertinentes. Como veremos más adelante, su valoración exige considerar las condiciones, los costes y los efectos asociados.

En ambos casos, determinar el [valor realizado](../../../glossary/es/valor-realizado.md) requiere examinar lo efectivamente obtenido y valorarlo dentro del alcance y horizonte correspondientes. Ni conocer una posibilidad ni hacerla disponible basta por sí mismo para concluir que su valoración es favorable. Y observar un resultado valorado favorablemente no permite realizar automáticamente una [atribución causal](../../../glossary/es/atribucion-causal.md).

De ahí que podamos aprender de una aplicación de VALUE, examinar los fundamentos de las decisiones que se adoptaron y formular nuevas hipótesis sobre el sistema sin convertir ese aprendizaje en una demostración científica de una relación causal. La posibilidad de aprender de la experiencia es precisamente una de las razones para mantener la procedencia, las limitaciones y el historial de los registros.

### Aplicación: comprender qué podrían aportar los tres ámbitos en la clínica

Volvamos al [caso ficticio de la clínica ambulatoria](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-041). La cuestión planteada es cómo mejorar el acceso oportuno a las citas preservando la calidad, las prioridades clínicas existentes y una carga de trabajo sostenible. La sospecha inicial acerca de los problemas de coordinación todavía no acredita una causa de las demoras.

Supongamos que, durante el estudio de cómo se gestiona actualmente el proceso de citas, surge la posibilidad de examinar distintas maneras de organizar su coordinación.

- Desde **TGCV**, podríamos investigar qué cambios candidatos son accesibles en condiciones explícitas de la clínica, qué condiciones o recursos faltan y qué información adicional proporciona ese examen respecto de un análisis de referencia adecuado. No se presupone que una alternativa concreta sea accesible o que ampliar el conjunto de posibilidades resulte favorable.
- Con **VALUE**, podríamos estructurar las preguntas sobre el sistema y la oportunidad, incorporar al VSM el conocimiento pertinente acerca de las capacidades, relaciones y restricciones, relacionar las hipótesis y alternativas con la evidencia y justificar qué trabajo merece realizarse a continuación. La metodología permite explicitar criterios, responsabilidades y autorizaciones sin elegir todavía una solución ni presumir la ejecución.
- Un ecosistema como **ValueLabOS** se concibe para facilitar la documentación y revisión de ese trabajo, el intercambio de conocimiento, el aprendizaje y la evaluación de la experiencia. Sus funcionalidades no demostrarían por sí mismas que se dispone de mayor valor ni que una hipótesis científica es cierta.

El estudio podría permitir obtener información fiable que resultara útil para comprender qué ocurre y qué posibilidades merecen examinarse. Si se obtiene esa información, habrá que evaluar su contribución a las necesidades de conocimiento del caso. En cuanto a la mejora del acceso a las citas, sigue siendo una posibilidad por estudiar: no se ha establecido que una nueva forma de coordinación vaya a producirla, ni se ha autorizado o realizado una intervención.

### Actividad formativa

Considera exclusivamente como variante hipotética del caso que un equipo ha elaborado un mapa del VSM, enumerado más alternativas candidatas y preparado una ficha digital. Alguien afirma: «Hemos ampliado las transformaciones accesibles y, por tanto, el valor de la clínica; además, hemos demostrado la relación científica en que se apoya VALUE».

1. ¿Qué funciones corresponden a TGCV, VALUE y ValueLabOS en esta situación?
2. ¿Qué información necesitaríamos para establecer que las transformaciones candidatas son accesibles y que el conjunto de posibilidades ha cambiado?
3. ¿Cómo podríamos examinar el aporte informacional del análisis adicional?
4. ¿Qué falta para afirmar valor realizado o una contribución causal? ¿Sería legítimo iniciar una intervención?

**Respuesta razonada.** TGCV estudia las posibilidades de transformación y sus condiciones y formula preguntas científicas susceptibles de contraste. VALUE organiza el trabajo metodológico de comprensión, diseño y decisión mediante registros, evidencia y responsabilidades. ValueLabOS se concibe para facilitar la aplicación y evaluación del marco, sin definirlo ni validarlo. El mapa del VSM no constituye por sí mismo un modelo formal de TGCV.

Enumerar más transformaciones candidatas no establece que sean accesibles o que las posibilidades hayan cambiado. Habría que identificar los criterios, condiciones, recursos y restricciones correspondientes y comparar las posibilidades con una configuración de referencia. Para examinar el aporte informacional del análisis, debería precisarse qué información adicional proporciona respecto de un análisis adecuado de referencia, si es verificable y qué relevancia tendría para una decisión determinada.

El valor potencial y el esperado requieren criterios de valoración y, para las estimaciones, supuestos e incertidumbre explícitos. Para afirmar valor realizado serían necesarios resultados efectivamente obtenidos y una valoración fundada. Esto no excluye que la información que se obtenga durante el estudio pueda constituir un resultado valioso; su contribución debe examinarse. Atribuir causalmente un cambio al análisis, al uso de VALUE o a una modificación de las posibilidades exigiría una pregunta y un diseño de evaluación adecuados, así como examinar otras explicaciones.

Ni el mapa ni la ficha digital constituyen una autorización de ejecución. Sin autorización expresa no cabe iniciar ACT. La situación descrita no acredita eficacia de la metodología ni validación científica.

### De comprender la arquitectura a justificar una decisión

Las preguntas de la clínica ficticia siguen abiertas. Disponemos de una arquitectura metodológica para ordenar el trabajo, no de una solución predeterminada, un mandato o una autorización para intervenir. El ejercicio de aplicación que sigue permite integrar las funciones, los registros, la evidencia y las responsabilidades estudiadas: utiliza lo aprendido para justificar la siguiente actuación, reconocer sus límites y explicar qué haría necesario reconsiderarla.


## Ejercicio de aplicación

### De una arquitectura metodológica a la siguiente decisión justificada

El propósito de este ejercicio es integrar lo estudiado en el capítulo representando las relaciones entre las funciones del VCF, el VSM y los registros que sustentan el trabajo metodológico, y utilizar esas relaciones para justificar qué actuación procede ante una limitación de la evidencia. No se trata de completar todas las fases de VALUE ni de elegir o ejecutar una solución.

Puedes realizarlo individualmente o en grupo. Dedica, de forma orientativa, entre 45 y 60 minutos. Intenta resolver las tareas antes de consultar la solución razonada y utiliza después la autoevaluación para revisar tus respuestas. No necesitas herramientas informáticas ni información externa.

### Información del caso

En el [caso ficticio de la clínica ambulatoria](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-041), se reciben quejas sobre demoras en la asignación de citas. Algunas solicitudes permanecen pendientes. La dirección sospecha dificultades de coordinación entre recepción, administración y profesionales sanitarios, pero aún se desconoce qué explica las demoras.

El propósito es mejorar el acceso oportuno a las citas sin deteriorar la calidad y seguridad asistencial, perjudicar a pacientes con mayor necesidad clínica ni imponer una carga desproporcionada al personal. Se estudia el proceso de recepción, registro, priorización según las reglas existentes, asignación y comunicación de citas programadas. Quedan fuera del alcance el diagnóstico y tratamiento de pacientes, la modificación de las reglas clínicas y la automatización de decisiones clínicas.

Para realizar el ejercicio, consideraremos una variante hipotética independiente de las situaciones ilustradas en los apartados anteriores, con cuatro premisas:

1. Se ha acordado, únicamente dentro de la ficción, un encargo limitado a comprender la oportunidad, organizar información sintética y elaborar un diseño documental preliminar. No se han autorizado accesos adicionales a datos reales, preparativos operativos ni una prueba en la clínica. La autoridad que podría autorizar una ejecución real no está formalmente confirmada.
2. Existen borradores de intención y oportunidad de valor y un esquema provisional del sistema que representa actores, pasos, capacidades y relaciones todavía por comprobar. Se ha seleccionado provisionalmente una alternativa candidata, que no identificaremos, únicamente para elaborar su diseño documental dentro del alcance establecido. Hay un borrador de propuesta A7, no un plan de ejecución autorizado. La selección y ese mandato limitado deben distinguirse al documentar la decisión. No se ha ejecutado ninguna intervención ni observado sus resultados.
3. En el análisis inicial se suponía que los registros permitirían reconstruir los estados de las solicitudes durante las etapas relevantes. Una comprobación sintética de una fuente de ejemplo revela que algunos estados no pueden reconstruirse mediante esa fuente. El supuesto de cobertura suficiente queda cuestionado. No se facilita el tamaño de la muestra, la proporción de las solicitudes afectadas, la causa de la omisión ni datos de resultados. La limitación no demuestra que falten estados en todas las fuentes ni que la coordinación sea la causa de las demoras.
4. Una síntesis generada mediante IA para facilitar la documentación propone: «Los problemas de coordinación son la causa de las demoras; la alternativa seleccionada resolverá el problema». El texto no se ha contrastado y no aporta otra fuente. Un participante sugiere iniciar la prueba porque ya existe una propuesta A7.

Las cuatro premisas constituyen una sola situación didáctica construida para razonar sobre la siguiente actuación. No son acontecimientos observados en una clínica real ni conceden autorización alguna fuera del ejercicio. El objetivo no es resolver el problema de la clínica, sino fundamentar qué trabajo merece realizarse a continuación, en las condiciones descritas.

### Tareas

Organiza tu respuesta en torno a las dos aportaciones principales que se solicitan más abajo. Las seis tareas te ayudarán a construirlas y justificarlas.

1. **Propósito, arquitectura y principios.** Reformula el reto sin predeterminar una solución. Explica qué constituye la oportunidad de valor, qué funciones tienen el VCF, el VSM y Value Architecture y en qué se diferencian la CCV y el IVS. Elige al menos tres de los principios estudiados que permitan evaluar las afirmaciones y la actuación sugerida, justificando sus implicaciones.
2. **Mapa de trabajo.** Dibuja o describe un mapa que relacione ALIGN, las seis fases del VCF, sus preguntas o funciones, el VSM y los ocho artefactos A1–A8. Representa sus vínculos, el carácter transversal de la evidencia, la evolución del modelo, el estado del plan A7 y las posibilidades de revisión o detención. Distingue lo que solo forma parte del mapa de referencia de lo que consta en la situación.
3. **Nueva información y revisión.** Separa lo que permite afirmar la comprobación sintética de lo que sigue siendo un supuesto o una hipótesis. Indica qué revisarías en A5, A2/A3, A4, A6 y, si procede, A7; explica qué cambios son necesarios, cuáles son condicionales y cómo conservarías la identidad e historial de los registros. ¿Se trata de una revisión metodológica o has demostrado un bucle causal de realimentación?
4. **Puertas de decisión y siguiente actuación.** Asocia las siete puertas con el mapa; identifica las más afectadas por la nueva información y por la propuesta de iniciar una prueba. Justifica qué actuación elegirías ahora, qué estaría autorizada dentro del encargo documental y qué no. Distingue la preferencia por una opción, la autorización de diseño, la autorización expresa de preparativos operativos y la autorización de ejecución. Identifica las condiciones o autoridades pendientes y cuándo tendría sentido aplazar o detener el trabajo.
5. **Personas, registros y herramientas.** Propón una distribución razonada de los roles mínimos, pudiendo combinar funciones. ¿Quién aporta experiencia y conocimiento, quién contrasta el resumen de IA, quién tiene que decidir y quién respondería de una ejecución autorizada? Explica cómo conservarías un registro A5 con su fuente, versión, estado y revisión tanto en papel como en soporte digital sin duplicarlo.
6. **Límites de la conclusión y síntesis de la decisión.** Explica qué aportaría cada uno de TGCV, VALUE y ValueLabOS. Formula qué comparación permitiría investigar la posible aportación adicional de examinar las transformaciones accesibles. Distingue el valor potencial, esperado y realizado en la situación. Cierra con una justificación breve de tu siguiente actuación, sus límites, información pendiente y condición para reconsiderarla.

**Primera aportación: mapa metodológico.** Puedes utilizar un dibujo o una tabla como la siguiente y añadir las anotaciones necesarias para mostrar los vínculos entre registros, la aportación transversal de la evidencia y las posibilidades de retorno.

| Entrada o fase y pregunta | Registro(s) | Relación o puerta de decisión | Estado o cuestión pendiente en el caso |
|---|---|---|---|
| … | … | … | … |

**Segunda aportación: justificación de la siguiente actuación.** Formula un argumento breve que indique qué se pretende decidir, qué información y limitaciones importan, qué registros necesitan reconsiderarse, qué puerta y actuación son pertinentes, quién tiene responsabilidad y con qué alcance, qué condiciones o autorizaciones faltan y cuándo procedería reconsiderar la decisión.

No es necesario cumplimentar todas las fichas, calcular la CCV o el IVS, elaborar un diseño de la prueba ni utilizar software específico. Las respuestas a las seis tareas sirven para fundamentar el mapa y la justificación, no para crear seis documentos independientes.

### Solución razonada

Esta es una solución de referencia. Puedes haber representado el mapa de otro modo o justificado una actuación diferente si respetas el mandato, distingues las afirmaciones según su fundamento y explicas por qué procede la actuación elegida.

#### 1. Propósito, arquitectura y principios

El reto consiste en comprender cómo mejorar el acceso oportuno a las citas bajo los criterios y salvaguardas descritos, no en introducir una tecnología o corregir una causa ya diagnosticada. La oportunidad de valor se encuentra en la posibilidad contextualizada de que exista margen de mejora del acceso sin perjudicar los demás criterios. No se ha demostrado aún qué transformación sería accesible y pertinente.

VALUE organiza el esfuerzo metodológico: el VCF constituye el proceso operativo que orienta sus preguntas y funciones; el VSM representa el sistema de interés (actores, capacidades, relaciones, reglas, flujos y lagunas); y Value Architecture expresa la noción integradora de diseño que relaciona estas funciones con el propósito, las decisiones, la posible intervención y los resultados esperados. La CCV es la capacidad de construcción de valor que se pretende desarrollar, mientras que el IVS es una propuesta exploratoria para evaluar aspectos de esa capacidad, no una medida validada ni un requisito del trabajo.

Son pertinentes, entre otros, los siguientes principios:

- **Comprender antes de prescribir:** la sospecha sobre la coordinación y la existencia de una propuesta no justifican elegir una solución definitiva ni iniciar una prueba.
- **El valor es contextual:** comprender las consecuencias sobre acceso, prioridad, calidad, seguridad y carga requiere considerar distintos criterios y personas afectadas.
- **Las alternativas son hipótesis:** la opción candidata expresa una posibilidad que debe examinarse, no una mejora asegurada.
- **La decisión debe ser trazable:** deben conservarse las razones, la incertidumbre, los límites del mandato y la responsabilidad de decidir.
- **La tecnología y la IA apoyan el proceso:** el resumen generado requiere revisión humana y no sustituye la evidencia.
- **Las afirmaciones no exceden la evidencia:** una limitación identificada en una fuente no permite atribuir una causa a las demoras.

Otros principios estudiados pueden aplicarse razonadamente. Lo importante no es recordarlos por su nombre, sino explicar cómo orientan el trabajo sin presentarlos como leyes empíricamente demostradas por el caso.

#### 2. Mapa razonado de referencia

La tabla siguiente representa el mapa de forma textual. Las puertas se muestran asociadas a sus funciones; el estado descrito no significa que se hayan superado.

| Entrada o fase y pregunta | Artefacto y función principal | Puerta y estado razonado |
|---|---|---|
| ALIGN — entrada y gobernanza. ¿Qué valor buscamos, para quién y con qué alcance? | A1 — Value Intent: intención, criterios, límites y encargo. | G0 — Encargo aceptado. Se estipula trabajo documental acotado y hay una intención en borrador. Deben revisarse alcance y autoridad pendiente antes de ampliar el trabajo. No consta un encargo de ejecución. |
| SENSE — percibir y descubrir. ¿Qué oportunidad merece atención? | A2 — Value Opportunity Brief: señales, necesidades y preguntas. | G1 — Oportunidad entendible. Existen quejas y finalidad contextual, pero la causa y los datos están pendientes. Reconsiderar el encuadre si la limitación afecta a las preguntas. |
| CONNECT — comprender e integrar. ¿Cómo funciona el sistema y qué falta saber? | A3 — Value System Model: actores, capacidades, relaciones, reglas y flujos en un modelo revisable. | G2 — Sistema suficientemente comprendido. El modelo es provisional; revisar las partes que dependen de la fuente cuestionada sin afirmar causas. |
| DESIGN — diseñar alternativas. ¿Qué opciones podrían responder a la oportunidad? | A4 — Value Hypothesis & Options Record: alternativas, hipótesis y condiciones; A5 informa su contraste. A7 permite desarrollar el diseño documental autorizado. | G3 — Alternativas contrastables. La candidata no está identificada y un supuesto está cuestionado; revisar las hipótesis y condiciones de contraste dependientes. La propuesta no autoriza la prueba. |
| DECIDE — decidir con evidencia. ¿Qué decisión está justificada ahora? | A6 — Value Decision Record: razones, criterios, evidencia, incertidumbres y alcance autorizado. | G4 — Decisión justificada. Distinguir la preferencia provisional y el diseño documental permitido; reconsiderar los fundamentos afectados por la limitación. No se justifica iniciar una prueba por la existencia de una propuesta. |
| ACT — ejecutar y adoptar. ¿Qué requiere llevar a la práctica una decisión expresamente autorizada? | A7 — Value Blueprint & Delivery Plan: el mismo registro recoge propuesta, plan autorizado y, si se realizan, actividades de ejecución. | G5 — Ejecución registrada. No existe ejecución ni resultados observados; A7 sigue siendo propuesta y ACT no se inicia. |
| LEARN — aprender y renovar. ¿Qué hemos aprendido y qué debe cambiar en la capacidad del sistema? | A8 — Value Learning Record: aprendizaje, resultados observados cuando existan, límites y decisión siguiente. | G6 — Aprendizaje convertido en acción. Puede documentarse una lección sobre la cobertura de información y proponer nuevas revisiones. No se acredita que esta puerta se haya superado ni aprendizaje empírico de una intervención. |
| Función transversal, no una fase. | A5 — Evidence Record: fuentes, afirmaciones, calidad, limitaciones, revisión y vínculos. | Registrar la comprobación sintética y sus límites. A5 puede aportar información a cualquier artefacto, especialmente en DESIGN y DECIDE. |

El mapa necesita mostrar también las relaciones entre registros:

- A1 orienta la comprensión de la oportunidad en A2 y proporciona criterios para las decisiones y el aprendizaje. A2 contribuye a delimitar A3. El VSM es un modelo único que evoluciona con el conocimiento.
- A2 y A3 sustentan la formulación de hipótesis y alternativas en A4. A5 informa transversalmente el trabajo y permite relacionar las hipótesis con las evidencias pertinentes. No es una fase de validación.
- A6 vincula intención, criterios, alternativas y evidencia con la decisión y el alcance autorizado. A7 conserva su identidad al pasar, cuando corresponde y se autoriza expresamente, de propuesta a plan autorizado y registro de lo realizado.
- A8 conserva el aprendizaje y puede motivar reconsiderar la intención, la oportunidad, el modelo, las hipótesis o una decisión.

Estas conexiones expresan dependencias y procedencia, no relaciones causales entre los fenómenos de la clínica ni obligación de recorrer todas las fases. Se puede revisar o detener el trabajo antes de ACT.

#### 3. Nueva información y revisión selectiva

La comprobación sintética únicamente permite afirmar que algunos estados no pueden reconstruirse con la fuente comprobada en el ejercicio. No permite conocer por qué ocurre, cuál es su magnitud, si otras fuentes cubrirían esas lagunas o si existen omisiones en todas las etapas. Ni mucho menos establece que la coordinación sea la causa de las demoras.

La afirmación generada por IA transforma una sospecha en explicación causal y convierte una alternativa candidata en un resultado seguro. Debe mantenerse como aportación no verificada o corregirse con trazabilidad; no puede incorporarse como evidencia favorable.

| Registro | Revisión justificada |
|---|---|
| A5 | Incorporar la comprobación como información sintética del ejercicio, identificar su procedencia y alcance, documentar la limitación, el estado de revisión y las afirmaciones que podrían verse afectadas. |
| A2 y A3 | Examinar qué preguntas necesitan precisar las fuentes y qué elementos del mismo VSM dependen de reconstruir los estados. Revisar únicamente lo afectado. |
| A4 | Reconsiderar las hipótesis y la comparación de alternativas si dependían del supuesto de cobertura suficiente. |
| A6 | Conservar la selección provisional y el permiso documental previo en el historial. Reconsiderar sus razones y alcance si se apoyaban en la información cuestionada. |
| A7 | Revisar o mantener el diseño propuesto según los efectos sobre sus fundamentos y criterios. No convertir la propuesta en un plan de ejecución autorizado. |

A1 requeriría modificación solo si el propósito, el alcance o los criterios se vieran afectados. A8 puede conservar una lección acerca de la cobertura de la información, sin presentar aprendizaje empírico de una intervención no realizada.

En todos los casos se conserva la identidad de los registros, sus versiones previas, fuentes, vínculos, responsables, fechas y motivos de los cambios. La revisión del trabajo constituye una iteración metodológica. No hemos demostrado un bucle causal de realimentación en el sistema de la clínica.

#### 4. Puertas de decisión y actuación admisible

Son especialmente pertinentes G2, por la limitación que afecta a la comprensión del sistema; G3, cuando esa limitación afecta a hipótesis y alternativas; y G4, porque es necesario examinar qué siguiente actuación se justifica. G0 delimita el encargo de trabajo documental y G1 puede reconsiderarse si resulta afectado el encuadre de la oportunidad. Una propuesta no satisface G5, ni es necesario llegar a G6 para que una revisión del trabajo esté justificada.

Una actuación admisible y razonable consiste en **registrar la limitación y reabrir selectivamente la comprensión y el contraste de las hipótesis dentro del mandato documental acordado**. Interesa precisar qué elementos dependen de la fuente, comprobar su cobertura y delimitar qué otra información sería pertinente. No es necesario reiniciar el proceso o modificar todos los registros.

Si no es posible obtener información suficiente dentro del mandato, cabe proponer a la autoridad competente una ampliación explícita de su alcance, reformular la hipótesis, aplazar la decisión operativa o detener el trabajo cuando no se justifique continuarlo. Si el equipo carece de autoridad para adoptar una nueva decisión, puede formular una propuesta para su revisión, pero no declararla aprobada.

Seleccionar la alternativa es una preferencia provisional. El permiso de diseño estipulado permite únicamente el trabajo documental acordado. Cualquier preparativo operativo necesita autorización expresa, que no se ha concedido. La ejecución requeriría autorización explícita de la autoridad competente, indicando alcance, recursos, condiciones, salvaguardas y límites. Antes de considerar la prueba convendría confirmar la calidad y comparabilidad de la evidencia, los criterios de decisión, la capacidad disponible, las responsabilidades, la privacidad, la protección de prioridades clínicas y las condiciones de revisión o parada. A6 permite documentar el alcance y las razones de la decisión competente. A7 sigue siendo propuesta y ACT no se inicia.

#### 5. Responsabilidades e integridad del registro

La función de patrocinio puede corresponder a operaciones en la ficción, sin que eso acredite la autoridad de ejecución. La facilitación ayuda a organizar el trabajo y su trazabilidad; los participantes de dominio y operación aportan conocimiento de la coordinación y contrastan el modelo; las personas afectadas aportan sus experiencias cuando procede, sin presumir que representan a todo un colectivo. Debe identificarse quién respondería de una eventual ejecución, incluido el plan, adopción, riesgos y seguimiento, si se asigna y autoriza esa responsabilidad. El apoyo analítico y de IA se limita a tareas delimitadas. Estas funciones pueden combinarse, por ejemplo facilitación y apoyo analítico, sin que la autoridad o las obligaciones de revisión queden implícitas.

El resumen generado por IA debe contrastarse por una persona con conocimiento pertinente y acceso legítimo a la fuente. La aportación se identifica como no verificada mientras quede pendiente el contraste, conservando las discrepancias y limitaciones en A5. La autorización y el encargo de cada persona requieren identificación expresa.

Una ficha de evidencia en papel puede incluir una identidad estable, versión, referencias localizables a la fuente sintética y otros registros, estado de verificación, responsable, autoría y contribuciones, fechas, limitaciones e historial de cambios. Su equivalente digital debe preservar esos mismos elementos. Si se cambia de soporte, debe quedar claro qué versión constituye la referencia y de qué versiones proceden las copias de consulta. No se crea otro A5 independiente ni se marca un contenido como aceptado por transcribirlo. Las vistas y plantillas facilitan el trabajo sin constituir otras fuentes de verdad.

#### 6. Límites de la conclusión y justificación integrada

TGCV estudia cómo cambian las posibilidades accesibles, sus condiciones y restricciones y las trayectorias pertinentes; no prescribe una solución ni equivale al mapa VSM. VALUE estructura el esfuerzo metodológico de comprensión, diseño, decisión, eventual actuación y aprendizaje. ValueLabOS se concibe como ecosistema digital y colaborativo de apoyo a la aplicación, experimentación y evolución. No es requisito de la metodología ni demostración de una teoría.

Para estudiar una posible aportación informacional de TGCV, podríamos comparar un análisis del funcionamiento, condiciones y resultados del proceso con otro que examine además las transformaciones candidatas, sus criterios de accesibilidad y sus restricciones, en relación con una pregunta de decisión y una referencia adecuada. Deben explicitarse criterios, fuentes, supuestos, límites y explicaciones alternativas de las diferencias. No cabe dar por accesible una candidata, tomar más opciones como medida de valor o inferir causalidad de una mejora prevista.

El valor potencial depende de qué podría resultar valioso, para quién y bajo qué criterios. Una estimación del valor esperado requiere información y supuestos que no se han especificado suficientemente. No existe un resultado observado de la intervención ni se ha acreditado valor realizado de ella. La información que pudiera obtenerse en el propio análisis puede constituir un resultado valioso si se verifica y satisface necesidades pertinentes; ello no exige ejecutar una intervención. Valorar un resultado favorable y atribuirlo causalmente son preguntas distintas.

**Ejemplo de justificación de la segunda aportación:**

> La decisión que debemos fundamentar es si existe evidencia suficiente para seguir desarrollando y, en un momento posterior, considerar una prueba de la alternativa candidata. La comprobación sintética cuestiona el supuesto sobre cobertura de estados sin establecer la causa de las demoras. Propongo registrar en A5 la limitación y su procedencia, revisar las preguntas y el modelo de A2/A3 y reconsiderar las hipótesis y fundamentos de A4/A6 y la propuesta A7 solo en lo que dependan de esa fuente. G2, G3 y especialmente G4 requieren revisar fundamentos.
>
> Podemos continuar el trabajo de comprensión dentro del alcance documental acordado y dejar constancia de quién revisa la evidencia. Cualquier acceso adicional, preparación o ejecución requiere el correspondiente mandato. Las decisiones que excedan nuestro alcance deben someterse a la autoridad competente, aún por confirmar. A7 continúa siendo una propuesta y ACT no se inicia.
>
> Reconsideraremos el siguiente paso cuando la cobertura, comparabilidad, hipótesis, criterios y condiciones pertinentes se hayan aclarado con evidencia suficiente para esa decisión. Si no es posible, puede justificarse aplazar, reformular o detener según el mandato. No hemos establecido la causa de las demoras ni obtenido resultados o valor realizado de una intervención.

Son admisibles otras respuestas que expliquen las dependencias afectadas y justifiquen una revisión, un aplazamiento o una reformulación dentro de un alcance válido. Lo que no sería admisible es dar por autorizada la prueba, inventar evidencia para completar los registros o presentar la hipótesis como una causa demostrada.

### Autoevaluación formativa

Utiliza las siguientes comprobaciones para revisar tu trabajo. En cada una, considera si la has conseguido con justificación, si necesitas revisar tu respuesta o si todavía no has demostrado que la comprendes. No se trata de asignar una puntuación.

| Comprobación | Criterio |
|---|---|
| Propósito de VALUE | Expliqué qué esfuerzo orienta VALUE sin afirmar que sea una teoría validada, solución predeterminada, norma reconocida o plataforma necesaria. |
| Arquitectura | Diferencié oportunidad, proceso VCF, VSM, arquitectura integradora, CCV como capacidad objetivo e IVS exploratorio. |
| Principios | Apliqué principios pertinentes para fundamentar la respuesta, distinguir hipótesis y evidencia y no prescribir antes de comprender. |
| Mapa metodológico | Representé ALIGN separado de las seis fases y los ocho registros, con A5 transversal, A3 evolutivo y un único A7 de estados distintos. Diferencié el mapa de referencia de los hechos estipulados. |
| Revisión | Identifiqué el supuesto y fuente cuestionados, los registros dependientes y cómo conservar versiones y razones, sin deducir causalidad del retorno metodológico. |
| Puertas y decisión | Relacioné las puertas con la decisión, distinguí los cuatro actos y justifiqué la actuación y sus límites de autoridad y evidencia. |
| Responsabilidades | Asigné roles combinables, participación pertinente, revisión humana, autoridad y responsabilidad de ejecución sin inferir permisos. |
| Integridad de los registros | Conservé identidad, versión, estado y procedencia del mismo registro entre soportes y distinguí el resultado generado por IA de evidencia comprobada. |
| Complementariedad y límites | Expliqué las tres funciones complementarias, una comparación investigable y las distinciones entre accesibilidad, valor potencial, esperado y realizado, resultados y atribución, sin equiparar el VSM al modelo formal de TGCV. |

Hay dos condiciones indispensables para considerar fundamentada la respuesta: no presentar una hipótesis, información ficticia, salida de IA o propuesta A7 como evidencia, resultado o permiso que no existe; y respetar los límites del mandato, sin iniciar ACT en ausencia de autorización explícita de ejecución.

Para cerrar el ejercicio, considera qué necesitarías acordar acerca del propósito, alcance, mandato, partes interesadas, criterios y autoridad si comenzaras de nuevo el trabajo antes de cualquier intervención.

## Síntesis: organizar la construcción de valor sin predeterminar la intervención

VALUE permite orientar un esfuerzo deliberado de construcción de valor sin considerar de antemano que una transformación determinada sea conveniente. Distinguir entre la intención, la oportunidad contextualizada y las alternativas permite empezar por comprender la necesidad y las condiciones del sistema. Los principios del marco orientan las preguntas, el contraste y el juicio; no garantizan los resultados.

La arquitectura que hemos estudiado conecta el propósito y los criterios con la comprensión del sistema, las hipótesis, las decisiones y el aprendizaje. El VCF organiza las funciones del trabajo, con ALIGN como condición de entrada y gobernanza, seguido de seis fases operativas. El VSM representa el sistema de interés y permanece abierto a la revisión. Los ocho registros conservan el contenido y las razones del trabajo, no constituyen una lista obligatoria de tareas. Desarrollar la CCV orienta el método; el IVS es una propuesta exploratoria no validada ni obligatoria para evaluar aspectos de dicha capacidad.

La coherencia del trabajo no depende de que se mantenga invariable lo que se pensaba al comienzo. Cambios en la información, las condiciones o los supuestos pueden justificar reconsiderar una pregunta, una parte del modelo, una hipótesis o una decisión. La evolución de A3, la aportación transversal de A5 y la conservación de la identidad, procedencia, versiones e historial permiten revisar sin perder lo aprendido. El conocimiento obtenido puede resultar valioso por sí mismo cuando responde a una necesidad y se evalúa con criterios pertinentes, incluso antes de ejecutar una intervención.

Avanzar no es una consecuencia automática de haber completado una fase. Las puertas permiten examinar qué actuación está justificada, dadas la evidencia disponible, la incertidumbre, las consecuencias y el mandato. Investigar más, reformular, aplazar o detener el trabajo son decisiones legítimas. La selección de una alternativa, la autorización de su diseño, la autorización expresa de preparativos operativos y la de ejecución son actos diferentes. A7 permanece como propuesta mientras no se autorice expresamente la ejecución, y ACT no se inicia.

Son las personas quienes sostienen ese trabajo mediante sus contribuciones, la revisión de la información, la participación de quienes pueden verse afectados y la responsabilidad de las decisiones. Combinar funciones no permite dejar implícitas las responsabilidades o el mandato. Es posible trabajar con registros en papel o en soporte digital, utilizando vistas y plantillas que faciliten su elaboración y consulta sin duplicarlos como fuentes independientes. El apoyo de herramientas analíticas o de IA no sustituye la procedencia de las afirmaciones, la verificación y el juicio humano.

La conexión entre TGCV, VALUE y ValueLabOS permite distinguir las preguntas de investigación del trabajo metodológico y del ecosistema que puede facilitarlo. Examinar las posibilidades de transformación explícitamente podría aportar información adicional para comprender oportunidades y justificar decisiones, pero esa aportación debe contrastarse con una referencia adecuada. Ampliar posibilidades, aplicar una metodología o utilizar una herramienta no demuestra por sí solo mayor valor realizado ni causalidad. Incluso un resultado favorable, debidamente observado y valorado, requiere otra clase de evaluación para atribuirlo a una transformación o fundamentar una afirmación científica.

### Preguntas de reflexión y transferencia

Estas preguntas te invitan a aplicar lo comprendido a situaciones que conozcas. No requieren repetir el mapa completo de la clínica ni diseñar una intervención. Al responder, procura explicitar el propósito, el contexto, los criterios, las condiciones, las perspectivas, las evidencias, las incertidumbres y los límites pertinentes. No necesitas datos privados ni realizar actuaciones reales.

#### Orientar el trabajo y comprender el sistema

1. En un sistema que conozcas, ¿qué diferencia encontrarías entre organizar el trabajo a partir de una solución solicitada y organizarlo a partir de una oportunidad de valor que aún requiere comprensión? ¿Qué podría cambiar en las preguntas y alternativas consideradas?
2. ¿Qué información perderíamos si describiéramos únicamente las actividades que realiza hoy un sistema, sin examinar sus relaciones, capacidades, restricciones y posibilidades de transformación? ¿Por qué un modelo del sistema sigue siendo revisable?
3. Dos equipos emplean el mismo VCF: uno conserva modelos, razones y evidencia, mientras el otro solo marca etapas completadas. ¿Qué diferencias esperarías en su capacidad para fundamentar una decisión o aprender? ¿Qué habría que examinar antes de atribuirles una diferencia de capacidad de construcción de valor?

#### Revisar, contrastar y justificar la actuación

4. ¿En qué circunstancias una nueva observación puede justificar cambiar una parte del modelo sin alterar la intención de valor? ¿Cuándo, en cambio, sería necesario reconsiderar también esa intención?
5. Imagina dos decisiones sobre una misma oportunidad, una para seguir investigando y otra para intervenir de forma efectiva. ¿Por qué podría ser suficiente cierta evidencia para la primera y no para la segunda? ¿Cómo influyen las consecuencias y las incertidumbres?
6. ¿Cuándo puede estar mejor justificado aplazar, reformular o detener una intervención que seguir avanzando? ¿Qué aprendizaje, razones y condiciones futuras de revisión convendría conservar aunque no se ejecute?

#### Responsabilidad, tecnología e integridad del trabajo

7. Si una misma persona facilita, analiza y también recomienda una alternativa, ¿cómo distinguirías sus contribuciones de la responsabilidad de verificar las afirmaciones y de la autoridad para decidir? ¿Qué funciones o perspectivas podrían quedar desatendidas?
8. ¿Por qué un resumen ejecutivo, un mapa visual y un registro detallado pueden ofrecer perspectivas útiles sobre el mismo trabajo sin constituir tres fuentes de verdad? ¿Qué consecuencias tendría perder sus vínculos y versiones de referencia?
9. ¿Qué posibilidades puede aportar una herramienta analítica o de IA al trabajo de VALUE sin desplazar el juicio y la responsabilidad humana? ¿Qué debe poder verificarse antes de utilizar una afirmación generada como fundamento de una decisión?

#### Alcance, investigación y preparación de un encargo

10. En una situación con varias transformaciones candidatas, ¿qué comparación te permitiría investigar si examinar explícitamente su accesibilidad y sus condiciones aporta información útil a una decisión? ¿Por qué una aportación de conocimiento no demuestra por sí sola que se haya ampliado el valor realizado por una intervención?
11. Si una organización aplica VALUE y registra una mejora mediante herramientas digitales, ¿qué cuestiones diferentes habría que investigar para valorar el resultado, atribuirlo a una intervención y examinar la utilidad del método o una hipótesis científica?
12. Elige una situación que merezca ser comprendida en un sistema que conozcas, sin seleccionar aún una transformación. ¿Qué habría que acordar sobre el propósito, el alcance, las personas afectadas, los criterios de valoración y la autoridad para iniciar un trabajo metodológico responsable?

### Hacia el capítulo 9

Ahora conocemos una arquitectura que permite organizar el esfuerzo de comprender un sistema y sus oportunidades, diseñar y contrastar alternativas, fundamentar las decisiones y aprender de lo que se conoce y, cuando se autoriza y realiza una intervención, de sus resultados. Lo importante no es recorrer todas las fases o completar todos los registros, sino que cada actuación pueda justificarse en relación con el propósito, la evidencia y las condiciones del contexto.

Esta arquitectura no determina de antemano qué transformación conviene realizar. Tampoco establece que sea necesario intervenir. Puede que la comprensión disponible sea insuficiente, que los supuestos iniciales deban revisarse o que resulte más razonable aplazar la actuación. Lo que se pretende construir, para quién y con qué criterios necesita ser explícito para que las preguntas posteriores tengan una orientación común.

Por tanto, antes de descubrir oportunidades y diseñar alternativas, hay una cuestión que debemos abordar: ¿qué intención de valor queremos establecer, qué decisión debe apoyar nuestro trabajo, dentro de qué alcance y con qué responsabilidades?

El capítulo siguiente, **ALIGN: establecer la intención de valor**, desarrolla esa condición de entrada y gobernanza de VALUE. No se trata de fijar prematuramente una solución, sino de acordar el sentido y los límites del trabajo, conservando la posibilidad de revisar la intención a medida que mejora nuestra comprensión.


## Referencias

- [VALUE — Diseño integrado del estándar metodológico](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-039). Documento metodológico interno no publicado.
- [VALUE — Fichas maestras de artefactos canónicos](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-040). Documento metodológico interno no publicado.
- [VALUE — Caso ficticio integral: mejora del acceso a citas en una clínica](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-041). Documento metodológico interno no publicado.
- [Arquitectura de identidad TGCV–VALUE–ValueLabOS](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-042). Documento metodológico interno no publicado.
