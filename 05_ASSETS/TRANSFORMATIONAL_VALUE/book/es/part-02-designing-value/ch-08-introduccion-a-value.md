---
content_id: TV-CH-08
language_pair_id: TV-CH-08
title: "Introducción a VALUE"
language: es
content_type: chapter
status: draft
version: 0.2
created: 2026-12-28
updated: 2026-12-28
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

El ejemplo plantea preguntas que no se resuelven proponiendo inmediatamente una solución. ¿Quién debe participar en su comprensión? ¿Qué información hace falta recabar y contrastar? ¿Qué capacidades y condiciones habría que examinar? ¿Quién puede decidir si conviene seguir investigando, diseñar una alternativa o realizar una intervención? Utilizaremos este caso a lo largo de la Parte II, a partir del [caso ficticio integral de acceso a citas, versión 1.1](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-041). La clínica y las situaciones que estudiaremos son inventadas con fines didácticos. No constituyen datos sanitarios reales ni evidencia sobre la eficacia de una intervención o de VALUE.

VALUE propone una forma de estructurar ese esfuerzo. Es un marco metodológico aplicado, en evolución, que orienta la construcción deliberada, repetible y sostenible de valor. Articula un proceso operativo con un modelo del sistema estudiado, registros que conservan el conocimiento y las decisiones, y responsabilidades explícitas. Su [diseño metodológico integrado, versión 0.4](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-039), y las [especificaciones de los artefactos, versión 0.1](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-040), sirven de referencia para comprender esa arquitectura. El proceso no es una secuencia que haya que completar obligatoriamente: comprender mejor la situación puede justificar reformular una intención, volver a examinar una alternativa, aplazar una decisión o detener el trabajo. Si se llega a realizar una intervención autorizada, todavía será necesario analizar qué resultados se han observado, qué valor tienen y qué evidencias permiten atribuirlos a ella.

El capítulo presenta la identidad, el propósito, los principios y los componentes de VALUE antes de aprender a aplicarlos en detalle. Distingue el marco del programa de investigación TGCV y del ecosistema digital y colaborativo ValueLabOS (véase la [arquitectura de identidad TGCV–VALUE–ValueLabOS, versión 0.1](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-042)). La posibilidad de aplicar la metodología con o sin herramientas digitales no elimina la necesidad de contrastar el conocimiento y asumir responsabilidades. Tampoco la aplicación del método garantiza que se construya valor ni demuestra, por sí sola, la validez científica de TGCV.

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

Lo denominamos **marco metodológico** porque establece una manera de organizar y relacionar el trabajo, sin prescribir de antemano qué transformación debería realizarse en cada sistema. El [diseño integrado de VALUE (versión 0.4)](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-039) establece esta arquitectura de referencia. El marco está en evolución: su aplicación, evaluación y revisión pueden aportar razones para perfeccionarlo.

Partimos del concepto de construcción de valor estudiado en el capítulo 7. Desde esta perspectiva, no se trata exclusivamente de obtener un resultado valioso en una intervención concreta. VALUE pretende contribuir a que el sistema desarrolle la [capacidad](../../../glossary/es/capacidad-del-sistema.md) de combinar conocimiento, capacidades y oportunidades para construir valor también en otras situaciones. El marco orienta el trabajo en ese sentido; que efectivamente se desarrolle esa capacidad dependerá de las condiciones del sistema, de cómo se aplique el método y de los resultados que puedan examinarse.

### Construir valor de forma deliberada, repetible y sostenible

Estas tres expresiones caracterizan la finalidad de VALUE y conviene distinguirlas.

- **De forma deliberada.** Hacer explícita la intención de construir valor, para quién y con qué criterios, de manera que oriente la exploración de posibilidades y la valoración de las alternativas. En el caso de la clínica, el propósito de facilitar el acceso a las citas no determina todavía qué cambio realizar.
- **De forma repetible.** Poder organizar nuevos esfuerzos de construcción de valor recurriendo al conocimiento, las capacidades y el aprendizaje adquiridos y revisándolos cuando sea necesario. Esto permite afrontar situaciones distintas sin imponer la misma solución ni esperar resultados idénticos. Si cambian las condiciones de la clínica, el equipo deberá reconsiderar qué transformaciones son pertinentes.
- **De forma sostenible.** Atender tanto a las condiciones que permiten mantener los beneficios como a la renovación de las capacidades necesarias para seguir construyendo valor. Como vimos en el [apartado 7.5](ch-07-comprender-la-construccion-de-valor.md), obtener una mejora en un momento determinado no garantiza su continuidad. En la clínica habría que considerar, entre otros aspectos, los costes, los riesgos y la carga de trabajo que supondría mantener una posible nueva práctica.

Estas orientaciones no son una definición distinta de la construcción de valor ni requisitos que deban cumplirse en todo proceso de construcción de valor. Expresan lo que VALUE pretende favorecer. Tampoco constituyen un resultado demostrado por el hecho de aplicar el marco.

### Qué no es VALUE y qué no garantiza

Comprender el alcance de una metodología también exige distinguir el trabajo que permite estructurar de aquello que no puede establecer por sí sola.

| VALUE no es… | Distinción |
|---|---|
| Una teoría científica validada | Propone organizar el trabajo de construcción de valor. Que sus componentes mantengan una relación coherente entre sí no demuestra su eficacia empírica ni verifica las hipótesis científicas sobre la transformación de los sistemas. |
| Una norma reconocida o una certificación | Constituye una arquitectura metodológica de referencia en evolución. Disponer de una versión documentada no equivale a contar con reconocimiento, acreditación o adopción externa. |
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

La [arquitectura de identidad TGCV–VALUE–ValueLabOS (versión 0.1)](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-042) distingue tres elementos complementarios. TGCV desarrolla y contrasta conocimiento sobre las posibilidades y dinámicas de transformación de los sistemas; VALUE estructura el esfuerzo metodológico de construcción de valor; y ValueLabOS constituye un ecosistema digital y colaborativo previsto para facilitar la aplicación, la experimentación, la evaluación y la evolución del marco. VALUE no es una implementación obligatoria de una teoría ni depende de que se utilice ese ecosistema. Volveremos sobre esta relación al final del capítulo.

Ahora que hemos precisado el propósito y el alcance de VALUE, podemos preguntarnos qué elementos de trabajo necesitamos relacionar para hacerlo operativo. ¿Cómo conectar las oportunidades que se pretende comprender, el modelo del sistema, el proceso que orienta la intervención y las decisiones que lo gobiernan? El siguiente apartado presenta la arquitectura que articula esos elementos.

## Referencias

- [VALUE — Diseño integrado del estándar metodológico](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-039). Versión 0.4 (2026-10-30). Documento metodológico interno no publicado.
- [VALUE — Fichas maestras de artefactos canónicos](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-040). Versión 0.1 (sin fecha documentada). Documento metodológico interno no publicado.
- [VALUE — Caso ficticio integral: mejora del acceso a citas en una clínica](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-041). Versión 1.1 (sin fecha documentada). Documento metodológico interno no publicado.
- [Arquitectura de identidad TGCV–VALUE–ValueLabOS](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-042). Versión 0.1 (2026-10-30). Documento metodológico interno no publicado.
