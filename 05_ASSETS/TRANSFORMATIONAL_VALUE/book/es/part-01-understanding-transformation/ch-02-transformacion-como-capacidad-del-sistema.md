---
content_id: TV-CH-02
language_pair_id: TV-CH-02
title: "La transformación como capacidad del sistema"
language: es
content_type: chapter
status: approved
version: 0.6
created: 2026-11-30
updated: 2026-12-11
authors: []
reviewers: []
summary: "Distingue cambio, acción, operación y transformación como base para comprender qué cambios puede realizar un sistema."
part: TV-P1
chapter: TV-CH-02
parent_id: TV-P1-OV
tags:
  - systems-engineering
  - system-transformation
concepts:
  - TV-TERM-007
  - TV-TERM-008
  - TV-TERM-017
  - TV-TERM-018
  - TV-TERM-019
  - TV-TERM-020
  - TV-TERM-021
  - TV-TERM-022
prerequisites:
  - TV-CH-01
related: []
references:
  - TV-REF-007
  - TV-REF-008
  - TV-REF-009
epistemic_status:
  - established_external_knowledge
  - analytical_definition
source_assets:
  - 05_ASSETS/TRANSFORMATIONAL_VALUE/TRANSFORMATIONAL_VALUE_DETAILED_TOC_v0.1.md
  - 05_ASSETS/TRANSFORMATIONAL_VALUE/TRANSFORMATIONAL_VALUE_CONTENT_MODEL_EDITORIAL_WORKFLOW_v0.1.md
---

# La transformación como [capacidad del sistema](../../../glossary/es/capacidad-del-sistema.md)

## Objetivos de aprendizaje

Al finalizar este capítulo, podrás:

1. Distinguir cambio, acción, operación y transformación, explicando qué describe cada concepto.
2. Describir estados y transiciones con un alcance, unas propiedades y una escala temporal explícitos.
3. Representar una transformación mediante condiciones iniciales, modificación, operaciones, estado resultante y evidencia.
4. Analizar la capacidad del sistema para transformar, identificando recursos, competencias, relaciones, mecanismos, dependencias y condiciones.
5. Separar posibilidad, planificación, intento, ejecución y confirmación del resultado, así como intención, anticipación, deseabilidad y emergencia.

Un sistema no se comprende únicamente por los elementos que lo componen o por el servicio que presta. También importa qué puede hacer, cómo desarrolla sus operaciones y de qué manera puede modificar su propia configuración o condición. Para razonar sobre esas posibilidades conviene distinguir cuatro ideas que en el lenguaje cotidiano a veces se utilizan como si fueran equivalentes: [cambio](../../../glossary/es/cambio.md), [acción](../../../glossary/es/accion.md), [operación](../../../glossary/es/operacion.md) y [transformación](../../../glossary/es/transformacion.md).

La distinción no pretende imponer una terminología universal a todas las disciplinas. Es una herramienta analítica para describir con mayor precisión qué sucede en un sistema y qué parte de ese comportamiento depende de su capacidad.

## 2.1 Cambio, acción, operación y transformación

### Cambio: una diferencia entre situaciones


> **Cambio**
>
> Diferencia entre dos momentos o situaciones comparables en una propiedad, condición, relación o configuración del sistema, de uno de sus elementos o de su entorno.

En su sentido más general, hay cambio cuando una propiedad, condición, relación o configuración presenta una diferencia entre dos momentos o situaciones de comparación. El cambio puede afectar al propio sistema, a uno de sus elementos o al entorno en el que opera.

No todo cambio es producido por una acción del sistema. Puede deberse a una perturbación externa, a la evolución de las condiciones ambientales, al desgaste, a una variación de la demanda o a la interacción de varios factores. Tampoco todo cambio tiene que ser significativo para la pregunta que guía el análisis: su relevancia depende de qué se observa, durante qué periodo y con qué propósito.

Por ejemplo, si aumenta la demanda de agua en una zona de una red de suministro, ese aumento es un cambio en una condición de contexto. Si, como consecuencia, disminuye la presión en un punto de la red, observamos además un cambio en el comportamiento del sistema. Describir esas diferencias todavía no explica qué acción se ha realizado ni si el sistema ha cambiado su configuración.

### Acción: algo que un actor o elemento hace


> **Acción**
>
> Actividad realizada por un actor o elemento, deliberadamente o como parte de una respuesta automática. Describe lo que hace ese actor o elemento, pero no demuestra por sí sola que se haya producido un cambio o una transformación del sistema.

Una acción es algo que realiza un actor o un elemento: abrir una válvula, activar una bomba, emitir una orden de control, inspeccionar una conducción o comunicar una incidencia. Las acciones pueden ser deliberadas o formar parte de una respuesta automática; pueden ejecutarse individualmente o coordinarse con otras.

Una acción no implica por sí sola que el sistema haya experimentado una transformación. Puede no llegar a ejecutarse, no producir el efecto esperado o limitarse a mantener una condición existente. También puede contribuir a un cambio sin ser su única causa. Por ello, conviene identificar quién o qué realiza la acción, sobre qué actúa y bajo qué condiciones.

En la red de suministro, un controlador puede emitir una orden para modificar la apertura de una válvula. La orden es una acción de control. Para saber qué ha ocurrido después habrá que observar si la orden se ejecutó, qué respuesta produjo y cómo afectó al funcionamiento de la red.

### Operación: actividad organizada del sistema


> **Operación**
>
> Actividad organizada mediante la cual un sistema desarrolla una función o presta un servicio, integrando acciones, recursos, elementos y relaciones coordinados bajo determinadas condiciones.

Una operación es una actividad organizada mediante la cual el sistema desarrolla una función o presta un servicio. Puede integrar numerosas acciones, recursos, elementos y relaciones que deben coordinarse bajo determinadas condiciones.

En una red de suministro, captar agua, tratarla, almacenarla, bombearla, regular presiones y distribuirla forman parte de las operaciones que permiten prestar el servicio. Algunas operaciones producen cambios de estado; otras mantienen condiciones dentro de límites requeridos. La continuidad del servicio, por tanto, no exige que el sistema esté cambiando constantemente su configuración.

Una operación tampoco debe confundirse con una acción aislada. Una orden de apertura puede ser una acción; la regulación coordinada de caudales y presiones forma parte de una operación más amplia. La frontera entre ambos niveles depende del propósito y del nivel de análisis, por lo que la descripción debe dejar claro qué se considera acción y qué actividad organizada se está examinando.

### Transformación: modificación identificable de una condición o configuración


> **Transformación**
>
> Modificación del estado, la configuración o una condición relevante del sistema de interés, descrita mediante la comparación entre una situación inicial y otra resultante. No implica por sí sola intención, deseabilidad, ejecución completa ni creación de valor.

En este capítulo utilizaremos *transformación* para referirnos a una modificación identificable de la condición, el estado o la configuración de un sistema, de uno de sus elementos o de una relación relevante entre ellos. La transformación se describe comparando una situación de partida con otra resultante y especificando qué aspecto se ha modificado.

Esta formulación es deliberadamente general. No presupone que toda transformación sea profunda, permanente, beneficiosa o planificada. Una transformación puede ser temporal o duradera, deliberada o no prevista, local o extendida a varios componentes. Tampoco implica necesariamente que el sistema haya mejorado, que haya innovado o que haya creado valor.

En la red de suministro, modificar la configuración de válvulas para desviar parte del caudal por una ruta alternativa puede constituir una transformación de la configuración operativa. La modificación puede responder a una decisión de control, a una avería o a una condición imprevista. Para describirla no basta con mencionar la orden emitida: hay que identificar la configuración anterior, la modificación que efectivamente tuvo lugar y la configuración resultante.

### Cómo se relacionan los cuatro conceptos

Los cuatro conceptos permiten formular preguntas diferentes:

| Concepto | Pregunta principal | Ejemplo en la red de suministro |
|---|---|---|
| Cambio | ¿Qué diferencia se observa entre dos situaciones? | Aumenta la demanda o disminuye la presión |
| Acción | ¿Qué hace un actor o elemento? | El controlador ordena modificar una válvula |
| Operación | ¿Qué actividad organizada desarrolla el sistema? | La red regula y distribuye el caudal |
| Transformación | ¿Qué condición o configuración se ha modificado? | El caudal pasa a circular por una ruta alternativa |

![Cuatro paneles distinguen descenso de presión, orden de control, regulación coordinada y cambio de ruta.](../../../assets/diagrams/TV-DIA-057/source/change-action-operation-transformation.es.svg)

*Figura 2.1. Cuatro perspectivas complementarias sobre una situación de la red.*


No forman una secuencia obligatoria. Un cambio puede producirse sin una acción del sistema; una acción puede no generar una transformación; una operación puede mantener el sistema en condiciones estables; y una transformación puede ser consecuencia de varias acciones coordinadas o de factores externos. En ocasiones, una misma situación puede describirse legítimamente desde más de uno de estos conceptos, siempre que se explicite el aspecto que se está analizando.

La distinción también ayuda a evitar inferencias prematuras. Observar una diferencia no demuestra qué la causó. Registrar una acción no demuestra que se ejecutara correctamente. Describir una operación no identifica por sí mismo todas las modificaciones producidas. Y constatar una transformación no permite concluir, sin criterios y evidencia adicionales, que el resultado sea mejor o valioso.

### Aplicación: describir antes de explicar

Al examinar un cambio en un sistema conocido, puede ser útil separar la descripción en cuatro preguntas:

1. **Diferencia observada:** ¿qué propiedad, condición, relación o configuración es distinta respecto de la situación de comparación?
2. **Acciones relevantes:** ¿qué actores o elementos hicieron algo que pueda estar relacionado con esa diferencia?
3. **Operación del sistema:** ¿qué actividad organizada estaba desarrollando el sistema y cómo se coordinaban sus componentes?
4. **Transformación identificada:** ¿qué condición o configuración cambió efectivamente, en qué parte del sistema y durante qué periodo?

No siempre habrá información suficiente para responder a todas las preguntas. En ese caso, conviene señalar qué se ha observado, qué se conoce sobre las acciones y operaciones, y qué relación causal permanece sin determinar. La descripción debe distinguir los hechos disponibles de las explicaciones propuestas.

### Idea clave

Cambio, acción, operación y transformación no son términos intercambiables. Distinguirlos permite describir qué sucede, qué hace el sistema y qué modificación se ha producido sin confundir observación, actividad y resultado. Esta precisión prepara el análisis de los estados y las transiciones entre ellos, que se aborda en la siguiente sección.


## 2.2 Estados y transiciones

### Describir un sistema mediante estados


> **Estado del sistema**
>
> Descripción selectiva de las propiedades, condiciones, relaciones y configuraciones del sistema relevantes en un momento o intervalo para responder a una pregunta de análisis. No representa todo lo que existe en el sistema y depende del propósito, alcance y nivel de detalle elegidos.

Para comprender cómo cambia un sistema conviene disponer de una descripción de su situación en un momento o intervalo determinado. En este capítulo llamaremos [*estado*](../../../glossary/es/estado-del-sistema.md) a esa descripción, construida a partir de las propiedades, condiciones, relaciones y configuraciones que resultan relevantes para el análisis.

Un estado no es una representación completa de todo lo que existe en el sistema. Es una selección explícita de aspectos que permite responder a una pregunta. En una red de suministro de agua, por ejemplo, puede interesar describir qué depósitos están operativos, qué bombas se encuentran disponibles, cómo están configuradas determinadas válvulas, qué caudales circulan y qué niveles de presión se observan. Para estudiar otro problema podrían ser relevantes otras propiedades, como la calidad del agua, el consumo energético o la condición de mantenimiento.

Por tanto, la descripción de un estado depende del propósito, de los límites del sistema y del nivel de detalle elegido. Dos descripciones pueden ser compatibles aunque no incluyan exactamente las mismas variables, siempre que indiquen qué aspectos cubren y no oculten diferencias importantes para la cuestión examinada.

### De un estado a otro: la transición


> **Transición**
>
> Paso de una situación descrita como un estado del sistema a otra descrita mediante criterios comparables. Expresa la relación entre los estados, pero no explica automáticamente por qué ocurrió ni demuestra por sí sola causalidad.

Una [*transición*](../../../glossary/es/transicion.md) es el paso de una situación descrita como estado a otra situación descrita con criterios comparables. Permite expresar que una o varias propiedades, relaciones o configuraciones han cambiado entre una situación inicial y otra posterior.

En la red de suministro, un estado inicial podría describir una ruta principal en servicio, una válvula abierta y un determinado patrón de presión. Tras una incidencia en una conducción, la red puede pasar a una situación en la que esa ruta queda aislada y el caudal se distribuye por una ruta alternativa. La comparación entre ambos estados permite identificar qué ha cambiado en la configuración y en las condiciones de operación.

La transición describe la relación entre las situaciones comparadas; no explica automáticamente por qué se produjo. Para explicar una transición será necesario investigar las acciones, operaciones, mecanismos y condiciones que intervinieron. Una secuencia temporal por sí sola no demuestra causalidad.

### Estados, observaciones y modelos

Es importante distinguir el estado del sistema de la información disponible sobre él. El estado se refiere a la situación del sistema según la descripción adoptada; una observación es un dato, señal, registro o testimonio utilizado para conocer algún aspecto de esa situación. Las observaciones pueden ser incompletas, indirectas, tardías o inciertas.

Por ejemplo, un sensor puede registrar una presión inferior a la esperada. Ese registro aporta evidencia sobre una propiedad del estado de la red, pero no describe por sí solo el estado completo ni identifica la causa de la presión observada. Puede ser necesario contrastarlo con otros sensores, registros de operación, inspecciones o información sobre la demanda.

En consecuencia, no debe confundirse un estado desconocido con un estado en el que una propiedad tenga valor cero. Si no se dispone de una medición fiable del nivel de un depósito, lo correcto es señalar que ese dato no está determinado, no asumir que el depósito está vacío. La calidad y cobertura de la información condicionan lo que puede afirmarse sobre los estados y las transiciones.

### La escala temporal y el nivel de descripción

Las transiciones pueden describirse en distintas escalas temporales. Algunas se producen de forma abrupta, como el cierre de una válvula tras detectar una rotura. Otras se desarrollan gradualmente, como la reducción progresiva del nivel de un depósito o el deterioro de una conducción. También puede haber cambios que solo se aprecian al comparar periodos más largos.

La elección del intervalo de observación afecta a lo que se identifica como estado y transición. Si se observa una red cada pocos segundos, pueden distinguirse variaciones breves de presión y respuestas de control. Si se comparan estados al inicio y al final de una jornada, muchas de esas variaciones intermedias pueden quedar resumidas en una descripción agregada. Ninguna escala es universalmente correcta: debe ser adecuada al fenómeno y a la pregunta.

También importa el nivel del sistema considerado. Una transición en un componente —por ejemplo, el cambio de posición de una válvula— puede no alterar de manera apreciable el estado global del servicio. En cambio, la combinación de varias transiciones locales puede modificar la configuración de una zona completa de la red. Es necesario especificar si se está describiendo un elemento, un subsistema o el sistema de interés en su conjunto.

### Una transición puede tener distintos desencadenantes

Una transición puede estar asociada a una acción deliberada, a una operación ordinaria, a una perturbación externa o a la interacción de varios factores. Puede haber sido prevista o no, y sus efectos pueden coincidir solo parcialmente con lo esperado.

En la red de suministro, el paso a una configuración alternativa puede resultar de una decisión operativa planificada para realizar mantenimiento. También puede ser una respuesta automática ante una caída de presión o una consecuencia no planificada de una avería. En los tres casos se comparan estados y se identifica una transición, pero la explicación de cómo se produjo será diferente.

Además, un sistema puede experimentar varias transiciones simultáneas o encadenadas. Mientras una válvula cambia de posición, una bomba puede modificar su régimen y el nivel de un depósito puede seguir descendiendo. Para analizar estas situaciones conviene distinguir las transiciones relevantes sin asumir que existe una única causa o un único orden simple.

### Representar una comparación de estados

Una comparación útil debe indicar, al menos, qué sistema o parte se describe, qué propiedades se consideran, cuándo se refiere cada descripción y qué diferencias se han identificado. La siguiente tabla ilustra una comparación simplificada de la red de suministro:

| Aspecto observado | Estado inicial | Estado posterior |
|---|---|---|
| Ruta principal | En servicio | Aislada por una incidencia |
| Ruta alternativa | Disponible, sin conducir el caudal considerado | En servicio |
| Configuración de válvulas | Configuración habitual | Configuración reorientada |
| Distribución del caudal | Ruta principal | Ruta alternativa |
| Presión en la zona afectada | Dentro del intervalo operativo observado | En recuperación tras la reconfiguración |

![Ruta principal activa y alternativa disponible frente a principal aislada y alternativa activa; presión en recuperación.](../../../assets/diagrams/TV-DIA-058/source/comparable-states-transition.es.svg)

*Figura 2.2. Comparación de estados mediante propiedades equivalentes.*


La tabla no constituye un modelo hidráulico ni demuestra que la reconfiguración haya sido suficiente para restablecer el servicio. Es una representación didáctica que hace explícitas algunas diferencias entre dos situaciones. Para evaluar el comportamiento real serían necesarios datos adecuados, criterios operativos y una descripción más completa de las condiciones de la red.

### Idea clave

Un estado es una descripción selectiva y situada de la condición de un sistema; una transición expresa el paso entre dos estados comparables. Distinguir ambos conceptos permite describir qué ha cambiado sin confundir la observación con su explicación causal. La siguiente sección utilizará esta base para especificar con mayor precisión las condiciones iniciales, la operación y el estado resultante de una transformación.


## 2.3 Descripción de transformaciones: condiciones iniciales, operación y estado resultante

Describir una transformación requiere algo más que señalar que un sistema ha cambiado. Es necesario delimitar la situación de partida, la modificación examinada y la situación obtenida después. Esta estructura permite comunicar la transformación con precisión para analizarla, compararla o investigar cómo se produjo. Su primera función es hacer explícito qué se compara y qué se considera que ha cambiado; no sustituye la explicación de los mecanismos ni demuestra por sí misma una relación causal.

### Condiciones iniciales: desde dónde parte el sistema

Las condiciones iniciales describen la situación relevante del sistema antes de la transformación. Incluyen el estado de los elementos implicados, la configuración de sus relaciones, los recursos disponibles y las condiciones del entorno que puedan afectar a la modificación.

En la red de suministro, si se estudia el desvío de caudal por una ruta alternativa, las condiciones iniciales podrían incluir la ruta principal en servicio, la disponibilidad de la ruta alternativa, las posiciones de las válvulas, el régimen de bombeo y las condiciones de demanda. No es necesario describir todos los aspectos de la red: deben seleccionarse los que permiten comprender la transformación examinada.

Conviene distinguir las condiciones conocidas de aquellas que se suponen o no se han podido observar. Una descripción rigurosa no debe completar lagunas con valores inventados ni presentar como hecho una condición inferida. Cuando una condición relevante es desconocida, esa incertidumbre debe quedar indicada.

### Operación o proceso de modificación

La operación describe la actividad o conjunto de actividades mediante las cuales se produce —o se intenta producir— la modificación considerada. Puede incluir acciones de actores, funcionamiento de componentes, secuencias de control, intercambios de recursos y coordinación entre elementos.

En el ejemplo, la modificación puede implicar aislar la conducción afectada, accionar determinadas válvulas, ajustar el bombeo y conducir el caudal por una ruta alternativa. Puede registrarse el orden de esas actividades cuando sea conocido y relevante, pero no debe presuponerse que toda transformación responde a una secuencia lineal ni que cada acción planificada llegó a ejecutarse.

También es importante separar la operación planificada de la efectivamente desarrollada. Un plan de maniobra o una orden de control expresa lo que se pretendía hacer; los registros de ejecución y las observaciones permiten establecer qué actividades tuvieron lugar. Si no se dispone de esa evidencia, la diferencia debe mantenerse abierta.

### Estado resultante: qué situación se obtiene

El estado resultante describe la situación del sistema después de la modificación examinada, utilizando criterios comparables con los de la descripción inicial. Debe permitir identificar qué propiedades, relaciones o configuraciones cambiaron, cuáles permanecieron y qué aspectos no pueden determinarse.

En la red de suministro, el estado resultante podría mostrar la ruta principal aislada, la ruta alternativa en servicio y una distribución de caudal distinta. También puede incluir condiciones de presión, disponibilidad de equipos o continuidad del servicio, siempre que esos aspectos formen parte del alcance y exista información para caracterizarlos.

No debe suponerse que el estado resultante coincide con el estado deseado. La transformación puede haberse completado solo parcialmente, producir efectos distintos de los previstos o dejar al sistema en una situación transitoria. Es útil diferenciar el resultado observado del objetivo que motivó la intervención.

### Una estructura mínima de descripción

Como guía práctica, una descripción de transformación puede organizarse mediante los siguientes elementos:

| Elemento | Qué debe especificar | Pregunta orientadora |
|---|---|---|
| Sistema y alcance | Sistema, subsistema o elemento considerado y límites relevantes | ¿Qué parte del sistema se describe? |
| Condiciones iniciales | Estado y condiciones relevantes antes de la modificación | ¿Desde qué situación parte? |
| Modificación examinada | Propiedad, relación o configuración que se pretende modificar o se observa modificada | ¿Qué cambia? |
| Operación o proceso | Actividades y acciones relevantes, distinguiendo lo previsto de lo ejecutado | ¿Cómo se intentó o se produjo la modificación? |
| Estado resultante | Situación posterior descrita con criterios comparables | ¿Qué situación se obtuvo? |
| Evidencia y límites | Observaciones disponibles, incertidumbres y aspectos no determinados | ¿Qué sabemos y qué permanece incierto? |

![Alcance, condiciones iniciales, modificación, operación, estado resultante y evidencia delimitan la descripción.](../../../assets/diagrams/TV-DIA-059/source/transformation-description.es.svg)

*Figura 2.3. Seis elementos para describir una transformación y sus límites.*


Esta estructura es deliberadamente descriptiva. No establece por sí sola que la operación sea la causa única del estado resultante ni que la transformación haya sido eficaz. Para sostener esas conclusiones se necesitaría un análisis adicional, adecuado al sistema y a la pregunta.

### Comparar lo planificado, lo ejecutado y lo observado

En la práctica, pueden existir diferencias entre tres descripciones que conviene mantener separadas:

- **Transformación planificada:** modificación cuya realización se ha incorporado a un plan o procedimiento. La planificación no demuestra que haya sido autorizada, intentada ni ejecutada.
- **Transformación ejecutada:** modificación que efectivamente se lleva a cabo mediante acciones y operaciones.
- **Transformación observada:** modificación que puede establecerse a partir de las observaciones y registros disponibles.

Las tres pueden coincidir, pero no necesariamente. Una intervención puede planificarse y no ejecutarse; puede ejecutarse de manera incompleta; o puede haberse producido una modificación que los instrumentos disponibles no permiten observar con suficiente detalle. A la inversa, una diferencia observada no identifica por sí misma la operación que la produjo.

En la red de suministro, el operador puede planificar desviar el caudal, pero una válvula puede no responder a la orden. La operación ejecutada diferirá entonces de la planificada y el estado resultante puede no corresponder al esperado. También es posible que la reconfiguración se complete, pero que las mediciones disponibles no permitan confirmar todos sus efectos. La descripción debe reflejar esas diferencias en lugar de reducirlas a una única afirmación de éxito o fracaso.

### Límites de la descripción

Una descripción clara es una condición necesaria para razonar sobre una transformación, pero no resuelve todas las preguntas. Por sí sola no determina qué mecanismo explica el cambio, qué condiciones fueron indispensables, si el sistema tenía capacidad suficiente para realizarlo o si la modificación produjo una mejora.

Tampoco permite inferir automáticamente que la transformación fuera accesible antes de ejecutarse, que fuera elegida entre otras alternativas o que generase valor. Esas cuestiones requieren conceptos, criterios y análisis específicos que se desarrollan en otras partes del libro.

### Idea clave

Una transformación se describe comparando condiciones iniciales y estado resultante, e identificando la modificación y la operación relacionada con ella. Separar lo planificado, lo ejecutado y lo observado evita confundir planificación, actividad y resultado, y hace explícitos los límites de la información disponible. La siguiente sección aborda las capacidades del sistema y la posibilidad de realizar transformaciones.


## 2.4 Capacidades y capacidad de transformar

Describir una transformación permite identificar qué se modifica y comparar la situación inicial con la resultante. Sin embargo, todavía queda una pregunta distinta: ¿qué hace posible que un sistema pueda realizar una modificación de ese tipo? Para abordarla es necesario considerar las capacidades del sistema y, dentro de ellas, su capacidad para transformar su propio estado, configuración o forma de operar.

Una capacidad no reside necesariamente en un único componente. En un sistema considerado como conjunto, depende de cómo se combinan y coordinan sus recursos, competencias, relaciones y condiciones operativas. Por eso, disponer de un equipo, una tecnología o una persona con conocimientos específicos no demuestra, por sí solo, que el sistema pueda completar una transformación. También pueden ser necesarias interfaces compatibles, información suficiente, procedimientos, energía, coordinación y condiciones de operación adecuadas.

### De los recursos a la capacidad del sistema

Los recursos contribuyen a una capacidad, pero no son equivalentes a ella. Una bomba instalada en una red de suministro, por ejemplo, aporta una función y unos medios físicos. Para que la red pueda modificar la distribución del caudal mediante esa bomba, también deben existir conexiones apropiadas, alimentación energética, controles operativos, información sobre las condiciones de la red y coordinación con válvulas y otros equipos.

La capacidad se aprecia, por tanto, en la configuración conjunta que permite realizar una acción o alcanzar un resultado bajo determinadas condiciones. Puede depender de varios elementos que, considerados aisladamente, no podrían producirlo. También puede verse limitada por un único componente o relación crítica, aunque el resto de los recursos esté disponible.

Esta perspectiva evita atribuir automáticamente al sistema la capacidad de un componente individual. Que una válvula pueda abrirse no significa que la red pueda reconfigurarse de forma segura; que exista una ruta alternativa no significa que pueda utilizarse en cualquier circunstancia. La capacidad del conjunto depende de las condiciones y de la coordinación necesarias para que sus partes contribuyan al resultado considerado.

### La capacidad de transformar

> **Capacidad de transformar**
>
> Aptitud del sistema, considerado como conjunto, para modificar su estado, configuración o una condición relevante bajo determinadas condiciones, mediante la combinación y coordinación de sus recursos, competencias y relaciones.

La capacidad de transformar puede entenderse como la aptitud del sistema para realizar modificaciones en su estado, configuración, relaciones o modo de operación. No constituye necesariamente una capacidad aislada ni un recurso adicional: suele apoyarse en la combinación de capacidades más específicas y en la forma en que estas se integran.

En la red de suministro, poder desviar el caudal por una ruta alternativa puede requerir que la conducción esté conectada y sea adecuada, que las válvulas puedan accionarse, que el bombeo proporcione condiciones suficientes, que el sistema de control coordine las maniobras y que se disponga de información para supervisar el resultado. La posibilidad de efectuar la modificación no depende de una sola pieza, sino de la configuración del conjunto.

La capacidad de transformar tampoco significa que el sistema pueda modificar cualquier aspecto de sí mismo. Su alcance está limitado por su diseño, sus recursos, sus relaciones internas, las condiciones del entorno y las restricciones que afectan a su funcionamiento. Un sistema puede ser capaz de realizar determinadas modificaciones y no otras; incluso una transformación técnicamente realizable puede quedar fuera de su capacidad efectiva bajo ciertas condiciones.

### Capacidad, disponibilidad y rendimiento

Conviene distinguir tres cuestiones que a menudo se confunden:

- **Capacidad:** aptitud del sistema para realizar una acción o alcanzar un resultado bajo determinadas condiciones.
- **Disponibilidad:** posibilidad de contar con los elementos, recursos o servicios necesarios en un momento y contexto concretos.
- **Rendimiento observado:** comportamiento o resultado que el sistema muestra durante una operación determinada.

Una capacidad puede existir sin estar disponible en todo momento. Una bomba puede formar parte de la configuración capaz de apoyar una reconfiguración, pero encontrarse temporalmente fuera de servicio. Del mismo modo, que los recursos estén disponibles no garantiza que la capacidad pueda ejercerse con eficacia: pueden faltar coordinación, información o condiciones operativas apropiadas.

El rendimiento observado tampoco es una medida directa y completa de la capacidad. Un sistema puede rendir por debajo de lo esperado debido a condiciones adversas, aun cuando conserve la capacidad pertinente; o puede mostrar un buen resultado en una situación concreta sin que ello demuestre que pueda repetirlo bajo otras condiciones. Para interpretar el rendimiento es necesario conocer el contexto y las condiciones en que se produjo.

![Cuatro paneles separan aptitud coordinada, condiciones disponibles, rendimiento observado y maniobra realizada.](../../../assets/diagrams/TV-DIA-060/source/capability-availability-performance-execution.es.svg)

*Figura 2.4. Capacidad, disponibilidad, rendimiento y ejecución son afirmaciones distintas.*


### La capacidad no equivale a la transformación ejecutada

Que un sistema tenga capacidad para transformarse no significa que la transformación vaya a realizarse. La capacidad describe una aptitud; la ejecución implica que se lleven a cabo acciones y operaciones concretas. Entre ambas pueden intervenir decisiones, prioridades, autorizaciones, condiciones de oportunidad y restricciones. Esas cuestiones no deben darse por resueltas por el mero hecho de que la capacidad exista.

En la red de suministro, la configuración puede permitir desviar el caudal, pero los operadores pueden decidir mantener la ruta actual, esperar a una ventana de mantenimiento o no ejecutar la maniobra porque las condiciones de demanda no son adecuadas. En cada caso, la capacidad del sistema y la transformación efectivamente realizada son cuestiones diferentes.

También es posible que una capacidad solo pueda ejercerse dentro de un rango limitado de condiciones. La descripción de esa capacidad debe indicar, cuando se conozcan, las condiciones relevantes y los límites que afectan a su ejercicio. No basta con afirmar que el sistema «puede» realizar una transformación sin precisar en qué circunstancias se sostiene esa afirmación.

### Cómo analizar una capacidad de transformación

Para examinar si un sistema puede realizar una transformación concreta, resulta útil plantear preguntas como las siguientes:

- ¿Qué modificación del estado, la configuración, las relaciones o el modo de operación se considera?
- ¿Qué elementos, recursos y competencias deben contribuir?
- ¿Qué relaciones, interfaces y mecanismos de coordinación son necesarios?
- ¿Qué condiciones operativas y ambientales deben cumplirse?
- ¿Qué restricciones o dependencias podrían impedir o limitar la modificación?
- ¿Qué información permite justificar que el sistema tiene esa capacidad y bajo qué condiciones?

Estas preguntas orientan el análisis sin presuponer que toda capacidad identificada esté siempre disponible o que la transformación vaya a ejecutarse. También ayudan a distinguir una capacidad demostrada en determinadas condiciones de una posibilidad meramente supuesta.

### Límites de esta noción

La capacidad describe una aptitud del sistema considerada en relación con una clase de acciones o resultados y con las condiciones que la sustentan. La posibilidad, en cambio, es una afirmación más concreta: sostiene que una transformación determinada podría realizarse en un escenario definido, si se cumplen las condiciones especificadas. Esa afirmación debe apoyarse en la capacidad pertinente y en el examen de las condiciones del caso; no equivale a afirmar que la transformación se haya ejecutado.

Tampoco debe confundirse la posibilidad de una transformación individual con el análisis del conjunto de transformaciones que están al alcance del sistema. Este último requiere examinar de forma sistemática cómo las condiciones técnicas, operativas, relacionales y contextuales delimitan ese conjunto. El capítulo 3 desarrollará el concepto de espacio de transformaciones accesibles y sus criterios de análisis. En este capítulo basta con mantener la distinción: capacidad es aptitud del sistema; posibilidad es una afirmación condicional sobre una transformación concreta; accesibilidad será el análisis contextual y sistemático del conjunto de transformaciones al alcance del sistema.

### Idea clave

La capacidad de transformar es una aptitud del sistema considerado como conjunto, sustentada en la combinación y coordinación de recursos, competencias, relaciones y condiciones operativas. No equivale a disponer de recursos, tenerlos disponibles en un momento dado, mostrar un rendimiento determinado ni ejecutar una transformación. La siguiente sección examina los mecanismos y dependencias que intervienen en la producción de transformaciones.


## 2.5 Mecanismos de transformación y [dependencias](../../../glossary/es/dependencia.md)

La capacidad de un sistema para realizar una transformación depende de algo más que la presencia de recursos y competencias. Es necesario comprender cómo intervienen sus elementos, cómo se coordinan y qué condiciones permiten que sus interacciones produzcan la modificación considerada. Para ello conviene distinguir entre los mecanismos mediante los que se desarrolla una transformación y las dependencias que condicionan su funcionamiento.

Ambas perspectivas están relacionadas, pero no son equivalentes. Un mecanismo ayuda a explicar cómo se produce una modificación mediante la actuación e interacción de determinados elementos. Una dependencia identifica las contribuciones, servicios, estados o condiciones proporcionados por otros elementos de los que depende el funcionamiento considerado. Describir una dependencia no explica por sí solo todo el mecanismo; describir una secuencia de actividades tampoco permite identificar automáticamente todas las dependencias relevantes.

### Cómo intervienen los mecanismos

> **Mecanismo de transformación**
>
> Conjunto organizado de procesos, acciones e interacciones mediante los cuales se produce una modificación del sistema.

En el análisis de sistemas, un mecanismo de transformación puede examinarse como la organización de acciones, procesos e interacciones mediante la que una modificación llega a producirse. Puede incluir fenómenos físicos, operaciones de componentes, señales de control, decisiones de actores y coordinación entre subsistemas. Su descripción debe mostrar cómo se relacionan esas contribuciones, y no limitarse a enumerar los elementos presentes.

En una red de suministro de agua, desviar el caudal por una conducción alternativa puede implicar una secuencia coordinada: aislar un tramo, modificar la posición de determinadas válvulas, ajustar el bombeo y supervisar las presiones y los caudales. La transformación no se explica simplemente porque existan válvulas y bombas. Es necesario comprender cómo sus estados e interacciones permiten modificar la ruta del agua y mantener el comportamiento requerido de la red.

El mecanismo puede incluir actividades simultáneas, ciclos de control, retroalimentación y ajustes durante la operación. Por tanto, no debe suponerse que toda transformación responde a una cadena lineal y completamente predeterminada. En sistemas complejos, distintas interacciones pueden contribuir al mismo resultado, y una misma acción puede producir efectos diferentes según las condiciones en las que se desarrolla.

### Dependencias que condicionan una transformación

> **Dependencia**
>
> Existe una dependencia cuando el funcionamiento, la disponibilidad o la capacidad de un elemento, proceso o sistema para alcanzar un resultado está condicionada por una contribución, servicio, estado o condición proporcionada por otro elemento. La dependencia puede ser total o parcial, crítica o sustituible, y no implica necesariamente una relación recíproca.

Una dependencia existe cuando el funcionamiento, la disponibilidad o la capacidad de un elemento, proceso o sistema para alcanzar un resultado está condicionada por una contribución, servicio, estado o condición proporcionada por otro elemento. No toda relación entre elementos constituye una dependencia: debe existir una condición efectiva sobre el funcionamiento o el resultado considerado.

En el ejemplo de la red, la posibilidad de utilizar una conducción alternativa puede depender de que una válvula pueda accionarse, de que exista alimentación eléctrica para los equipos de bombeo o de que el sistema de control disponga de información fiable. También puede depender de condiciones externas, como una presión de entrada suficiente o la disponibilidad de una fuente de suministro. Cada dependencia debe describirse respecto del resultado y del contexto concretos; no es una propiedad absoluta desligada de las condiciones de operación.

Las dependencias pueden ser totales o parciales, críticas o sustituibles, y no tienen por qué ser recíprocas. Si una función depende de un único equipo sin alternativa disponible, su indisponibilidad puede impedir la transformación. Si existe un equipo redundante o una ruta alternativa operativa, la dependencia respecto de un elemento concreto puede ser sustituible. La sustitución, sin embargo, no debe darse por supuesta: la alternativa debe ser compatible, estar disponible y poder cumplir la función requerida bajo las condiciones pertinentes.

### La relación entre mecanismos y dependencias

Los mecanismos y las dependencias ofrecen perspectivas complementarias. El mecanismo describe cómo se articulan las acciones e interacciones que producen una modificación; las dependencias muestran qué contribuciones o condiciones son necesarias para que determinados elementos del mecanismo puedan funcionar o alcanzar el resultado esperado.

Por ejemplo, la secuencia de maniobras para desviar el caudal forma parte de la descripción del mecanismo. La necesidad de disponer de energía para accionar una bomba, de comunicación entre el sistema de control y los actuadores, o de una presión suficiente en la conducción de entrada expresa dependencias que condicionan el funcionamiento de ese mecanismo. Si una de ellas deja de cumplirse, el mecanismo puede no operar, hacerlo de forma parcial o producir un resultado distinto del previsto.

Esta distinción ayuda a localizar puntos sensibles de una transformación. También permite identificar dónde puede ser necesario introducir redundancia, modificar una interfaz, cambiar una secuencia operativa o revisar las condiciones de funcionamiento. No obstante, reconocer una dependencia no demuestra que sea la causa única de un resultado ni que eliminarla garantice que la transformación se complete.

![Aislamiento, válvulas, bombeo y supervisión coordinados; energía, información y ruta alternativa como dependencias.](../../../assets/diagrams/TV-DIA-061/source/transformation-mechanisms-dependencies.es.svg)

*Figura 2.5. Mecanismo de desvío y dependencias que condicionan su funcionamiento.*


### Dependencias críticas, alternativas y propagación de efectos

No todas las dependencias tienen la misma importancia. Algunas condicionan una función esencial y carecen de sustitutos disponibles; otras admiten alternativas o pueden compensarse mediante una configuración diferente. Su criticidad depende del alcance de la transformación, del estado del sistema y de las condiciones concretas en que se pretende realizarla.

Una dependencia puede además transmitir restricciones o perturbaciones entre elementos. Si falla el suministro eléctrico, por ejemplo, pueden quedar limitados los equipos de bombeo y, a través de ellos, la capacidad de mantener determinados caudales o presiones. El efecto puede extenderse a otras partes de la red que dependen de esos servicios. La extensión y magnitud de esa propagación dependerán de la arquitectura del sistema, de sus protecciones, de las alternativas disponibles y de las condiciones existentes en ese momento.

Por ello, el análisis no debe detenerse en la identificación de una dependencia directa. Cuando sea relevante, conviene examinar dependencias indirectas, posibles sustitutos, restricciones compartidas y efectos que puedan propagarse a través de varias relaciones. Esto no implica que toda perturbación se propague necesariamente ni que su consecuencia pueda determinarse sin analizar el contexto.

### Qué permite afirmar el análisis

La identificación de mecanismos y dependencias mejora la explicación técnica de una transformación, pero sus conclusiones deben ajustarse a la evidencia disponible. Una representación funcional o un procedimiento de operación puede mostrar cómo se espera que actúe el sistema; no demuestra por sí solo que el mecanismo funcione como se ha descrito en todas las condiciones. Del mismo modo, un fallo observado puede revelar una dependencia no considerada, pero será necesario investigar si esa dependencia explica el resultado y bajo qué circunstancias.

Conviene distinguir, por tanto, entre dependencias especificadas en el diseño, dependencias identificadas durante el análisis y dependencias observadas durante la operación. También deben señalarse las hipótesis, las condiciones no verificadas y las alternativas cuya disponibilidad no se haya confirmado. La explicación de un mecanismo puede ser parcial cuando faltan datos sobre el comportamiento de algún componente o sobre las interacciones entre subsistemas.

### Idea clave

Los mecanismos permiten examinar cómo las acciones e interacciones de un sistema producen una transformación; las dependencias identifican las contribuciones y condiciones de las que depende ese funcionamiento. Analizarlos conjuntamente ayuda a comprender qué hace posible una modificación, dónde puede quedar limitada y cómo podrían propagarse sus efectos, sin confundir una dependencia con una explicación causal completa. La siguiente sección examina las transformaciones desde las dimensiones de intención, anticipación y deseabilidad, y considera la emergencia como una propiedad explicativa de los patrones que surgen de las interacciones del sistema.


## 2.6 Intención, anticipación, deseabilidad y emergencia en las transformaciones

Las transformaciones pueden analizarse desde varias dimensiones que conviene mantener separadas. Una dimensión se refiere a la **intención** de los actores: si buscaban o no producir la modificación. Otra se refiere a la **anticipación**: si el resultado estaba contemplado en sus expectativas, modelos o previsiones. Una tercera considera su **deseabilidad**: si el resultado se juzga compatible con los objetivos, restricciones o preferencias de los actores afectados. Por último, la **emergencia** describe cómo ciertos patrones o comportamientos aparecen a partir de las interacciones entre elementos del sistema.

Estas dimensiones no son categorías equivalentes ni mutuamente excluyentes. Una transformación puede ser intencionada y anticipada, intencionada pero acompañada de efectos no anticipados, o no intencionada aunque se hubiera previsto como un riesgo. También puede ser deseada por unos actores y no deseada por otros. La emergencia, por su parte, no es simplemente otra etiqueta de intención o previsión: se refiere a la explicación del patrón observado y a las interacciones de las que surge.

Para utilizar estas distinciones con rigor, es necesario indicar quién tenía la intención o mantenía una expectativa, qué resultado se está evaluando, qué actores aplican el criterio de deseabilidad y en qué nivel y horizonte temporal se examina el sistema.

### Intención: transformaciones intencionadas y no intencionadas

Una transformación es **intencionada** cuando uno o varios actores buscan producirla como parte de una decisión, un diseño, un plan o una intervención. Es **no intencionada** cuando no constituye el resultado que esos actores pretendían producir. La intención debe atribuirse a actores identificables y situarse en relación con el resultado concreto que se analiza; no debe inferirse únicamente a partir de que una operación haya ocurrido.

En la red de suministro de agua, desviar deliberadamente el caudal para aislar una conducción que requiere mantenimiento es una transformación intencionada por parte del equipo que planifica la maniobra. Una variación adicional de presión en otra zona puede no haber sido intencionada, aunque la maniobra que la desencadenó sí lo fuera.

La intención de producir una transformación no garantiza que llegue a ejecutarse ni que se obtenga el resultado buscado. El plan puede modificarse, la operación puede interrumpirse o las condiciones reales pueden impedir que se complete. Por ello, deben mantenerse separadas la intención, la ejecución y la observación del resultado, tal como se ha establecido en la sección 2.3.

### Anticipación: resultados anticipados y no anticipados

Un resultado es **anticipado** cuando estaba contemplado en las expectativas, modelos, análisis, requisitos o previsiones relevantes antes de que se produjera. Es **no anticipado** cuando no estaba incluido en esa referencia previa. La anticipación no equivale a la intención: un actor puede prever una consecuencia sin buscarla, del mismo modo que puede perseguir un resultado sin anticipar todos sus efectos.

En la red de suministro, una variación de presión puede haberse identificado en el análisis previo como consecuencia probable de una maniobra. Si ocurre, será un resultado anticipado aunque no fuera el objetivo de la intervención. Por el contrario, una oscilación no contemplada en los modelos ni en el plan será no anticipada respecto de esas referencias, aunque posteriormente pueda explicarse.

La clasificación exige identificar la referencia temporal y documental utilizada. Un efecto no debe calificarse como no anticipado solo porque sorprenda a un observador: es necesario precisar qué modelo, plan, análisis o conjunto de expectativas se está tomando como referencia. Las expectativas pueden diferir entre diseño, operación, mantenimiento, usuarios y otros actores.

### Deseabilidad: resultados deseados y no deseados

La **deseabilidad** expresa una valoración respecto de objetivos, restricciones o preferencias. Un resultado es deseado desde la perspectiva de un actor o grupo cuando se considera compatible con esos criterios; es no deseado cuando entra en conflicto con ellos. Esta valoración no se deduce de que el resultado fuera intencionado o anticipado.

Un efecto puede ser intencionado y anticipado, pero no deseado por otro grupo afectado. También puede ser no intencionado y no anticipado, pero resultar aceptable o incluso favorable. En la red de suministro, una reducción temporal de presión puede haberse anticipado y aceptado por el equipo de operación, mientras que los usuarios de una zona la consideran no deseada porque afecta al servicio. Ambas valoraciones pueden coexistir y deben atribuirse a sus respectivas perspectivas.

Por tanto, al describir la deseabilidad conviene indicar quién evalúa el resultado, con qué objetivos o criterios y en qué horizonte temporal. El término no debe utilizarse como sinónimo de fallo, perjuicio objetivo o ausencia de valor: expresa una evaluación situada que puede ser plural y, en ocasiones, conflictiva.

### Emergencia: patrones que surgen de las interacciones

Un patrón o comportamiento es **emergente** cuando aparece a partir de las interacciones entre elementos del sistema y no queda explicado adecuadamente por la acción aislada de uno de ellos. El resultado depende de cómo se combinan múltiples contribuciones y de las relaciones que se desarrollan en el conjunto. La emergencia se refiere, por tanto, a una propiedad del comportamiento o de la configuración observada y a su explicación sistémica; no determina por sí misma si el resultado fue intencionado, anticipado o deseado.

En una red de suministro, las decisiones locales de control sobre distintas zonas pueden interactuar con variaciones de demanda, presiones y tiempos de respuesta. Bajo determinadas condiciones, esas interacciones podrían producir un patrón colectivo de oscilaciones o ajustes sucesivos que no puede explicarse examinando un único controlador o una sola válvula. El patrón podría haber sido anticipado o no, y podría ser deseado o no por los operadores y usuarios.

Emergencia no significa simplemente que algo sea accidental, inesperado o no planificado. Un comportamiento emergente puede ser conocido, modelado e incluso aprovechado deliberadamente una vez comprendido. Del mismo modo, que un efecto no haya sido anticipado no demuestra que sea emergente: podría deberse a un fallo puntual, a una condición externa omitida o a un mecanismo local todavía no identificado.

La atribución de emergencia requiere evidencia y una explicación adecuada de las interacciones relevantes y del nivel del sistema en el que aparece el patrón. Cuando la evidencia no permite establecerlo, es preferible describir el resultado como no anticipado o insuficientemente explicado, sin elevarlo prematuramente a la categoría de emergente.

### Cómo combinar las dimensiones al analizar una transformación

Las dimensiones pueden combinarse sin reducirse unas a otras. Por ejemplo:

- Una maniobra de desvío de caudal puede ser intencionada y anticipada; sus efectos pueden ser deseados por el equipo de operación.
- Una variación de presión puede no ser intencionada, pero haber sido anticipada en el análisis previo como una consecuencia probable.
- Un efecto no intencionado y no anticipado puede resultar aceptable para algunos actores y no deseado para otros.
- Un patrón emergente puede ser anticipado mediante un modelo, o detectarse por primera vez durante la operación; puede además ser deseado o no deseado según los criterios aplicados.

Al documentar el caso, conviene registrar por separado:

- qué resultado pretendía producir cada actor relevante;
- qué resultados y efectos estaban anticipados, y según qué modelo, plan o expectativa previa;
- qué resultados se observaron y cuáles no pudieron confirmarse;
- qué actores consideran deseables o no deseables esos resultados y con qué criterios;
- si existe evidencia suficiente para explicar algún patrón como emergente y qué interacciones lo sustentan.

Esta separación permite revisar previsiones e intenciones sin confundirlas con los hechos observados ni con su valoración. También evita atribuir intencionalidad a resultados que surgieron de interacciones distribuidas o presentar como emergente cualquier efecto cuya explicación todavía se desconoce.

![Intención, anticipación, deseabilidad y emergencia rodean el resultado analizado como preguntas diferentes.](../../../assets/diagrams/TV-DIA-062/source/transformation-analysis-dimensions.es.svg)

*Figura 2.6. Cuatro dimensiones distintas y combinables de análisis.*


### Idea clave

La intención indica si los actores buscaban producir un resultado; la anticipación, si lo habían contemplado en sus expectativas o modelos; la deseabilidad, cómo lo valoran respecto de sus objetivos y preferencias; y la emergencia, si un patrón surge de las interacciones del sistema. Son dimensiones distintas que pueden combinarse y deben analizarse desde una perspectiva, un nivel y un horizonte temporal explícitos. La siguiente sección examina cómo una transformación puede afectar a distintos niveles y escalas del sistema.
## 2.7 Transformación en distintos niveles y escalas

Una transformación no afecta necesariamente a todo un sistema de la misma manera. Puede modificar un componente, alterar la coordinación de un subsistema o cambiar el comportamiento del sistema considerado en conjunto. También puede desarrollarse en escalas espaciales y temporales diferentes. Para comprender su alcance es necesario indicar qué nivel del sistema se transforma, qué otros niveles resultan afectados y durante qué intervalo se observa el cambio.

Los niveles y las escalas no son intercambiables. Un nivel se refiere a la posición de un elemento o conjunto dentro de una organización sistémica —por ejemplo, componente, subsistema o sistema—. Una escala se refiere a la extensión o resolución con la que se examina un fenómeno y puede ser espacial o temporal. El alcance funcional, en cambio, delimita las funciones o aspectos del funcionamiento incluidos en el análisis. Una misma transformación puede analizarse en varios niveles y escalas, y la descripción obtenida puede variar según la perspectiva elegida.

### Niveles: componente, subsistema y sistema

En una descripción jerárquica, un componente forma parte de un subsistema y este, a su vez, puede integrarse en un sistema de mayor alcance. La delimitación depende del propósito del análisis: lo que se considera un sistema en un estudio puede tratarse como un subsistema dentro de otro más amplio. Por ello, es importante declarar el límite del sistema y la relación entre el nivel observado y el conjunto del que forma parte.

En la red de suministro de agua, el accionamiento de una válvula puede constituir una transformación en el nivel del componente: cambia su estado de cerrado a abierto. Si esa maniobra modifica la ruta del caudal junto con otras válvulas y equipos, la transformación afecta a la configuración de un subsistema de distribución. Si la nueva configuración altera la continuidad, capacidad o patrón de suministro de toda la red, también puede tener consecuencias en el nivel del sistema.

Estos niveles no describen necesariamente tres transformaciones independientes. Pueden ser distintas descripciones de una misma secuencia de modificaciones relacionadas. Sin embargo, tampoco debe suponerse que todo cambio local se traduzca en un cambio relevante del sistema completo. El efecto a niveles superiores depende de las conexiones, las interacciones, las restricciones y las condiciones operativas.

![Válvula, subsistema de distribución y servicio de red conectados mediante efectos condicionados.](../../../assets/diagrams/TV-DIA-063/source/transformation-system-levels.es.svg)

*Figura 2.7. Los efectos entre niveles dependen de las relaciones del sistema.*


### Escala espacial y alcance funcional

La escala espacial indica la extensión física considerada. Una modificación puede afectar a un punto de la red, a una zona de distribución, a una ciudad o a una infraestructura regional. El **alcance funcional**, por su parte, delimita la función o el conjunto de funciones incluidas en el análisis: por ejemplo, el control de presión, la distribución de caudal o la continuidad del suministro. No constituye una escala adicional en el mismo sentido que la extensión espacial o la resolución temporal; especifica qué aspectos del funcionamiento del sistema se examinan.

Una modificación localizada puede tener un efecto amplio si afecta a un punto crítico o a una conexión compartida. En cambio, una modificación físicamente extensa puede tener consecuencias funcionales limitadas si existen rutas alternativas o mecanismos de aislamiento. La extensión geográfica de una transformación no determina por sí sola su importancia para el funcionamiento del sistema.

La escala espacial y el alcance funcional elegidos deben corresponder a la pregunta que se intenta responder. Analizar una válvula puede ser suficiente para verificar una maniobra concreta, pero no para concluir que la red mantiene el nivel de servicio esperado. Para esa conclusión será necesario observar o modelar las zonas y funciones relevantes, además de explicitar los límites de la evaluación.

### Escalas temporales: duración, secuencia y efectos diferidos

Las transformaciones también se distinguen por su escala temporal. Algunas ocurren en segundos o minutos, como una maniobra de control; otras requieren horas o días, como una reconfiguración operativa o una intervención de mantenimiento; y otras se desarrollan durante meses o años, como la sustitución progresiva de infraestructuras o la adaptación de una organización.

La duración de la operación no coincide necesariamente con la duración de sus efectos. Una maniobra breve puede modificar durante mucho tiempo la configuración de la red; una intervención prolongada puede producir un cambio que se revierte al terminar. También pueden aparecer efectos diferidos, cuando una modificación inicial altera condiciones que influyen en el comportamiento posterior del sistema.

Por ello, describir una transformación requiere indicar el horizonte temporal relevante: cuándo comienza, cuánto dura la operación, cuándo se observa el estado resultante y durante cuánto tiempo se mantienen sus efectos. Una observación puntual puede ser insuficiente para distinguir un cambio estable de una fluctuación transitoria.

![Bandas temporales cualitativas muestran maniobra, recuperación y posibles efectos posteriores.](../../../assets/diagrams/TV-DIA-064/source/time-scales-delayed-effects.es.svg)

*Figura 2.8. Duración de la maniobra, recuperación y posibles efectos diferidos.*


### Interacciones y efectos entre niveles

Una transformación en un nivel puede habilitar, limitar o modificar el comportamiento de otros niveles. Las relaciones entre componentes pueden acumularse y alterar el funcionamiento de un subsistema; a su vez, las condiciones del sistema completo pueden restringir lo que un componente puede hacer. La influencia puede operar en ambas direcciones, aunque no necesariamente con la misma intensidad ni de manera simultánea.

En la red de suministro, una modificación local de una válvula puede redistribuir presiones y caudales en varias zonas. Esas variaciones pueden afectar a la operación de otros equipos y exigir ajustes adicionales. A la inversa, una restricción de suministro a escala regional puede limitar las maniobras disponibles en una zona concreta. Para comprender estos efectos es necesario seguir las relaciones relevantes entre niveles, sin asumir que una modificación local se propaga siempre ni que sus consecuencias son proporcionales a su magnitud inicial.

Conviene distinguir, además, entre el cambio directo en el elemento intervenido y los efectos que aparecen en otros elementos o niveles. Estos últimos pueden estar previstos, ser imprevistos o requerir investigación adicional. La descripción debe evitar atribuirlos automáticamente a una única acción cuando intervienen varias condiciones y mecanismos.

### Elegir el nivel y la escala adecuados

No existe un nivel o una escala universalmente correcto para describir todas las transformaciones. La elección depende del propósito, del comportamiento que se desea comprender y de la evidencia disponible. Un análisis demasiado estrecho puede omitir efectos relevantes en el conjunto; uno excesivamente amplio puede ocultar los mecanismos concretos que explican la modificación.

Antes de formular una conclusión, conviene precisar:

- ¿Qué sistema se está considerando y dónde se sitúan sus límites?
- ¿En qué nivel ocurre la modificación: componente, subsistema o sistema?
- ¿Qué otros niveles pueden verse afectados y mediante qué relaciones?
- ¿Qué extensión espacial y qué alcance funcional son relevantes?
- ¿Qué horizonte temporal permite distinguir la operación, el resultado y sus efectos?
- ¿Qué aspectos se han observado directamente y cuáles se infieren o permanecen sin verificar?

Estas preguntas permiten ajustar el alcance de la descripción y evitar generalizaciones que la evidencia no sostiene. También hacen posible comparar transformaciones descritas a escalas distintas, siempre que se expliciten las diferencias de límites, resolución y condiciones.

### Idea clave

Una transformación debe describirse indicando el nivel del sistema en el que ocurre, las escalas espaciales y temporales pertinentes y el alcance funcional considerado. Los cambios en componentes, subsistemas y sistemas pueden estar relacionados, pero no son automáticamente equivalentes ni se propagan de forma necesaria. La siguiente sección distinguirá entre que una transformación sea posible para un sistema y que haya sido efectivamente ejecutada.


## 2.8 Transformación posible frente a transformación ejecutada

A lo largo de este capítulo se han examinado los estados de un sistema, las transformaciones que pueden describirse entre ellos, las capacidades que las sustentan y los mecanismos y dependencias que intervienen. Estas distinciones permiten abordar una cuestión fundamental: que una transformación sea posible no significa que se haya realizado. Confundir ambas situaciones lleva a atribuir al sistema cambios que solo estaban dentro de su capacidad, que se habían planificado o que se consideraban técnicamente viables.

Una transformación posible es aquella que, a partir de la capacidad pertinente y bajo un conjunto explícito de condiciones, el sistema podría realizar en el escenario considerado. Se trata de una afirmación condicional sobre una transformación concreta, no de una descripción exhaustiva de todas las transformaciones que están al alcance del sistema. Una transformación ejecutada es aquella para la que se han llevado a cabo las acciones y operaciones pertinentes. Para afirmar que se ha producido, además, es necesario examinar el estado resultante y la evidencia que permite distinguirlo del estado inicial. La posibilidad, la ejecución y el resultado observado son, por tanto, afirmaciones diferentes y requieren fundamentos distintos.

### De la posibilidad a la ejecución

La posibilidad de una transformación puede sustentarse en el diseño del sistema, en sus capacidades conocidas, en la disponibilidad de recursos, en procedimientos establecidos o en análisis técnicos. Sin embargo, esos elementos no demuestran que la transformación se haya ejecutado en una ocasión concreta. Entre la posibilidad y la ejecución pueden intervenir decisiones, autorizaciones, prioridades, coordinación, oportunidad y condiciones operativas.

En la red de suministro de agua, una configuración puede permitir desviar el caudal por una conducción alternativa. La existencia de válvulas adecuadas, equipos operativos y procedimientos compatibles sustenta que la maniobra sea posible bajo ciertas condiciones. Pero mientras no se realicen las operaciones correspondientes, el caudal continúa siguiendo la configuración vigente. La capacidad de cambiar la ruta no equivale a haberla cambiado.

Incluso cuando se inicia una maniobra, no debe suponerse que se ha completado. Puede interrumpirse, ejecutarse solo parcialmente o no producir el cambio previsto. Por ello, es importante distinguir entre una transformación considerada posible, una transformación intentada, una operación ejecutada y una modificación confirmada del estado del sistema.

### Una secuencia de afirmaciones distintas

Para describir con precisión la relación entre posibilidad y ejecución conviene separar al menos cinco situaciones:

1. **Posible bajo condiciones especificadas:** existe una base para sostener que el sistema podría realizar la transformación si se cumplen determinadas condiciones.
2. **Planificada o autorizada:** se ha decidido realizarla y existe un plan o una autorización pertinente.
3. **Intentada o iniciada:** se han comenzado las acciones destinadas a producirla.
4. **Ejecutada:** se han llevado a cabo las operaciones definidas como necesarias para la intervención.
5. **Resultado confirmado:** la evidencia disponible permite afirmar que el sistema alcanzó el estado resultante considerado.

Estas situaciones no forman siempre una progresión lineal. Una transformación puede ser posible sin haber sido planificada; una intervención puede iniciarse y detenerse; y la ejecución de todas las operaciones previstas puede no producir el estado esperado. La confirmación del resultado requiere criterios de observación adecuados al sistema y a la transformación examinada.

La terminología debe utilizarse con cuidado. En algunos contextos, «ejecutada» se refiere a que se completó el procedimiento operativo; en otros, puede entenderse como que la transformación se produjo efectivamente. Cuando esa diferencia sea relevante, conviene especificar si se habla de operaciones completadas o de un cambio de estado verificado. Esta precisión evita que una afirmación sobre actividad se interprete como evidencia de resultado.

![Cinco filas independientes relacionan posibilidad, planificación, intento, ejecución y confirmación con sus evidencias.](../../../assets/diagrams/TV-DIA-065/source/possibility-confirmed-outcome.es.svg)

*Figura 2.9. Cada afirmación requiere evidencia proporcionada a su alcance.*


### Condiciones que median entre posibilidad y ejecución

Que una transformación sea posible bajo ciertas condiciones no implica que esas condiciones estén presentes en el momento en que se considera realizarla. Puede faltar un recurso, no estar disponible un equipo, no existir autorización, haber cambiado la demanda o aparecer una restricción que haga inadecuada la intervención.

En la red de suministro, una ruta alternativa puede ser técnicamente utilizable, pero no estar disponible durante una reparación, no admitir el caudal requerido o no poder activarse sin comprometer el servicio en otra zona. La evaluación debe referirse a condiciones concretas y temporalmente situadas, no a una posibilidad abstracta desligada del contexto.

También puede ocurrir que las condiciones cambien entre la planificación y la ejecución. Una transformación inicialmente viable puede dejar de serlo; otra que no era practicable puede volverse posible tras una reparación, una modificación de configuración o la disponibilidad de nueva información. Esto no altera retrospectivamente lo que el sistema podía hacer en el momento anterior: obliga a situar cada afirmación en su contexto temporal.

### Ejecución parcial, interrupción y reversión

Las transformaciones no siempre se ejecutan de forma completa. Una operación puede alcanzar solo parte del estado previsto, detenerse por una condición de seguridad o requerir una secuencia adicional que no llega a realizarse. En tales casos, describir la intervención simplemente como «realizada» puede ocultar diferencias importantes entre el resultado esperado y el alcanzado.

En el ejemplo de la red, puede aislarse la conducción prevista, pero no completarse la apertura de la ruta alternativa. También puede restablecerse temporalmente el suministro mediante una configuración provisional que después se revierte. Cada caso supone una historia distinta de operaciones y estados, y debe documentarse de acuerdo con lo que realmente ocurrió.

La reversión tampoco significa necesariamente que no haya habido transformación. Puede haberse producido un cambio temporal que posteriormente se deshizo. Para describirlo es necesario identificar la secuencia temporal: estado inicial, modificación intermedia, estado posterior y, cuando corresponda, retorno a una configuración anterior. La duración del cambio y la persistencia de sus efectos forman parte de la descripción.

![Tres trayectorias muestran finalización, modificación parcial interrumpida y retorno posterior a una configuración anterior.](../../../assets/diagrams/TV-DIA-066/source/partial-execution-interruption-reversal.es.svg)

*Figura 2.10. Ejecución completa, interrupción y reversión de configuración.*


### Evidencia proporcional a la afirmación

Las afirmaciones sobre posibilidad, ejecución y resultado requieren evidencias diferentes. Un diseño o modelo puede respaldar una posibilidad bajo determinadas hipótesis; un procedimiento y un registro operativo pueden mostrar que se llevaron a cabo acciones; mediciones, inspecciones u observaciones del sistema pueden ayudar a confirmar el estado resultante. Ninguna fuente debe interpretarse más allá de lo que permite establecer.

Por ejemplo, una orden de maniobra demuestra que se solicitó o autorizó una intervención, no que se ejecutara. Un registro de accionamiento puede demostrar que se envió una orden a una válvula, pero no necesariamente que alcanzó la posición requerida. Una medición de caudal puede mostrar una modificación compatible con el desvío, aunque su interpretación puede requerir información adicional sobre el resto de la red. La fuerza de la conclusión depende de la calidad, cobertura y pertinencia de la evidencia.

Cuando no sea posible confirmar el resultado, debe indicarse esa limitación. La ausencia de evidencia de ejecución no demuestra por sí sola que la transformación fuera imposible; del mismo modo, la ausencia de un cambio observado no permite concluir automáticamente que no se intentara la operación. Es necesario distinguir lo que se conoce, lo que se infiere y lo que permanece sin determinar.

### Una disciplina para describir lo posible y lo realizado

Al documentar una transformación conviene responder de forma explícita:

- ¿Qué transformación se considera posible y bajo qué condiciones?
- ¿Qué evidencia sustenta esa posibilidad?
- ¿Fue planificada, autorizada, intentada o iniciada?
- ¿Qué operaciones se completaron y cuáles quedaron pendientes o se interrumpieron?
- ¿Qué estado resultante se esperaba y cuál se observó?
- ¿Qué evidencia permite confirmar el resultado y cuáles son sus límites?
- ¿El cambio fue temporal, parcial, revertido o persistente?

Esta disciplina permite comparar capacidad y actividad sin confundirlas, y evita que los planes se presenten como logros o que una ejecución parcial se describa como una transformación completa.

### Idea clave

Una transformación posible expresa lo que un sistema podría realizar bajo determinadas condiciones; una transformación ejecutada se refiere a las operaciones efectivamente llevadas a cabo; y un resultado confirmado requiere evidencia de que se alcanzó el estado considerado. Mantener separadas estas afirmaciones es esencial para describir sistemas con rigor y para no convertir capacidades, planes o intentos en cambios supuestamente realizados. La sección final sintetiza el capítulo y plantea preguntas para consolidar estas distinciones.


## 2.9 Síntesis del capítulo y preguntas de reflexión

Este capítulo ha desarrollado la transformación como una modificación que puede realizar un sistema, describiendo las condiciones, capacidades, operaciones y relaciones que intervienen. El propósito ha sido construir una base conceptual para analizar qué puede cambiar en un sistema y cómo describir ese cambio con precisión, sin confundirlo con cualquier diferencia observada ni dar por realizado aquello que solo es posible, anticipado o planificado.

### Síntesis de las ideas principales

Las distinciones introducidas a lo largo del capítulo pueden resumirse en los siguientes puntos:

- **Cambio, acción, operación y transformación** están relacionados, pero no son equivalentes. El cambio expresa una diferencia; la acción y la operación describen actividades; la transformación identifica una modificación del sistema que puede analizarse en términos de condiciones y estados.
- **Los estados y las transiciones** permiten describir cómo se encuentra un sistema y cómo pasa de una configuración a otra. La descripción depende del alcance, las variables y el horizonte temporal elegidos.
- **Una descripción de transformación** debe hacer explícitos el sistema y su alcance, las condiciones iniciales, la modificación examinada, la operación o proceso, el estado resultante y la evidencia disponible, incluidos sus límites.
- **La capacidad de transformar** es una aptitud del sistema sustentada en la combinación y coordinación de recursos, competencias, relaciones y condiciones operativas. La posibilidad es una afirmación condicional sobre una transformación concreta; la accesibilidad, que se desarrollará en el capítulo 3, analiza sistemáticamente el conjunto de transformaciones al alcance del sistema. Ninguna de estas nociones implica por sí sola ejecución.
- **Los mecanismos y las dependencias** ayudan a explicar cómo se produce una transformación y qué contribuciones o condiciones la hacen posible, la condicionan o la limitan.
- **La intención, la anticipación, la deseabilidad y la emergencia** son dimensiones distintas: indican, respectivamente, si los actores buscaban un resultado, si lo habían contemplado, cómo lo valoran y si un patrón surge de las interacciones del sistema. Pueden combinarse y deben situarse en una perspectiva y un nivel de análisis determinados.
- **Los niveles, las escalas y el alcance funcional** importan: una modificación en un componente puede relacionarse con cambios en un subsistema o en el sistema completo, pero esa propagación no debe darse por supuesta. Deben considerarse las escalas espaciales y temporales y delimitarse el alcance funcional del análisis.
- **La posibilidad, la planificación, el intento, la ejecución y la confirmación del resultado** son afirmaciones distintas. Cada una requiere evidencia adecuada y una formulación proporcionada a lo que realmente se conoce.

En conjunto, estas ideas ofrecen una disciplina de descripción y análisis. Antes de explicar por qué se ha producido un cambio o valorar sus consecuencias, conviene aclarar qué sistema se examina, qué modificación se considera, bajo qué condiciones podría realizarse, qué operaciones tuvieron lugar y qué resultado puede sostenerse con la evidencia disponible.

### Una secuencia práctica de razonamiento

Ante una transformación concreta, puede utilizarse la siguiente secuencia como guía:

1. **Delimitar el sistema:** establecer el propósito del análisis, los límites del sistema y los niveles relevantes.
2. **Describir la situación inicial:** identificar los estados y condiciones de partida que importan para la modificación.
3. **Precisar la transformación:** expresar qué condición, configuración o comportamiento se pretende modificar.
4. **Examinar la capacidad y las condiciones:** identificar recursos, competencias, relaciones, mecanismos y dependencias pertinentes.
5. **Separar las dimensiones y los estados de la transformación:** identificar si el resultado fue anticipado y si la transformación fue intencionada; registrar por separado si fue planificada, autorizada, intentada o ejecutada.
6. **Examinar el resultado:** describir el estado alcanzado u observado, su alcance, duración y posibles efectos en otros niveles.
7. **Valorar la evidencia:** separar observaciones, inferencias y aspectos no determinados, sin extender las conclusiones más allá de su soporte.

Esta secuencia no es un procedimiento universal ni garantiza que una transformación pueda realizarse. Es una estructura de razonamiento que ayuda a formular preguntas pertinentes y a mantener separadas las distintas clases de afirmaciones.

### Preguntas de reflexión

Las preguntas siguientes permiten comprobar y profundizar la comprensión de las distinciones del capítulo:

1. ¿En qué se diferencia describir un cambio de identificar una transformación de un sistema? ¿Qué información adicional se necesita?
2. ¿Por qué una acción aislada o la disponibilidad de un recurso no demuestran, por sí solas, que un sistema tenga capacidad para transformar su estado?
3. En una red de suministro de agua, ¿qué condiciones iniciales y qué evidencias serían necesarias para describir una maniobra de desvío de caudal?
4. ¿Cómo distinguirías el mecanismo que produce una modificación de las dependencias que condicionan su funcionamiento?
5. ¿Cómo pueden diferir la intención de los actores, la anticipación de un efecto y su deseabilidad? Construye un ejemplo en el que las tres dimensiones no coincidan.
6. ¿Qué evidencia permitiría sostener que un patrón de comportamiento es emergente, en lugar de ser simplemente no anticipado o insuficientemente explicado? ¿Puede ese patrón haber sido anticipado?
7. ¿Por qué un cambio en un componente no implica necesariamente un cambio equivalente en el sistema completo? ¿Qué relaciones habría que examinar?
8. ¿Qué diferencia existe entre demostrar que una transformación es posible bajo determinadas condiciones y demostrar que se ejecutó y produjo el resultado esperado?
9. ¿Cómo describirías una transformación que se inició, se interrumpió y posteriormente se revirtió? ¿Qué estados y momentos habría que documentar?
10. Elige un sistema que conozcas y describe una transformación posible en él utilizando la estructura de seis elementos presentada en la sección 2.3. Indica qué parte de tu descripción está observada, cuál es inferida y qué permanece sin verificar.

### Ejercicio de aplicación: analizar una transformación en una red de suministro

**Situación ficticia.** Una incidencia obliga a aislar un tramo de la conducción principal. Existe una ruta alternativa. El procedimiento contempla cerrar las válvulas de aislamiento, abrir las de la ruta alternativa y ajustar el bombeo. El registro confirma que las órdenes se emitieron y que las válvulas alcanzaron las posiciones ordenadas. Los sensores muestran que el caudal circula por la ruta alternativa y que la presión se recupera gradualmente. Todavía no hay una inspección que permita determinar si la conducción dañada quedó reparada.

![Ruta alternativa con caudal observado, válvulas confirmadas y presión en recuperación; reparación no verificada.](../../../assets/diagrams/TV-DIA-067/source/water-network-reconfiguration-exercise.es.svg)

*Figura 2.11. Situación ficticia del ejercicio: datos disponibles y aspectos no verificados.*


Prepara un análisis que:

1. Identifique un cambio observado, dos acciones, la operación organizada y la transformación del sistema, explicando sus diferencias.
2. Compare los estados inicial y posterior con propiedades equivalentes e indique qué aspectos se desconocen.
3. Describa el sistema y su alcance, las condiciones iniciales, la modificación, las operaciones, el estado resultante y la evidencia.
4. Identifique los recursos, competencias, relaciones, mecanismos y condiciones que sostienen la maniobra, así como sus dependencias.
5. Distinga lo planificado, intentado, ejecutado y confirmado, e indique qué evidencia adicional permitiría afirmar que la incidencia quedó resuelta.

No supongas que recuperar la presión demuestra la reparación de la conducción ni que la maniobra mejoró globalmente el sistema. Separa conclusiones respaldadas, inferencias y aspectos no determinados.

### Solución razonada del ejercicio

1. **Distinciones:** la recuperación gradual de presión es un cambio observado; emitir órdenes y accionar válvulas son acciones; la regulación y distribución coordinadas constituyen la operación; el desvío confirmado del caudal constituye la transformación de la configuración operativa.
2. **Estados:** inicialmente se utiliza la conducción principal; después, el tramo queda aislado y la ruta alternativa conduce caudal. La presión se recupera, pero no se conoce su valor final ni el estado de reparación.
3. **Descripción:** el alcance es la zona afectada de la red; la incidencia y la ruta alternativa son condiciones iniciales; la modificación es el desvío; las operaciones previstas incluyen aislamiento, apertura y ajuste del bombeo. Las posiciones de válvulas y el caudal observado respaldan el resultado; el ajuste efectivo del bombeo no está confirmado.
4. **Capacidad y dependencias:** válvulas, conducciones, bombeo, sensores, procedimientos y competencias de operación sustentan la maniobra. El mecanismo depende de la disponibilidad de la ruta, energía, información y coordinación. Son condiciones pertinentes, no todas verificadas por el enunciado.
5. **Evidencia:** el procedimiento acredita planificación; las órdenes y posiciones acreditan acciones realizadas; el caudal confirma el desvío. La recuperación de presión no acredita por sí sola el restablecimiento completo del servicio ni la reparación. Se requieren inspección del tramo y mediciones contrastadas con criterios de servicio.

### Autoevaluación del aprendizaje

Comprueba si puedes justificar cada afirmación sin consultar la resolución:

1. Distingo cambio, acción, operación y transformación mediante ejemplos justificados.
2. Comparo estados y transiciones con propiedades, alcance y horizonte equivalentes.
3. Describo condiciones iniciales, modificación, operaciones, estado resultante y evidencia.
4. Identifico capacidades, recursos, competencias, relaciones, mecanismos y dependencias.
5. Separo posibilidad, planificación, intento, ejecución y confirmación; no confundo intención, anticipación, deseabilidad y emergencia.

Si algún criterio no se cumple, vuelve al apartado correspondiente y revisa tu razonamiento.

### Transición al capítulo siguiente

La posibilidad se utiliza aquí en su sentido descriptivo, no como una categoría formal independiente. El capítulo 3 introducirá la transformación accesible para precisar qué modificaciones están al alcance del sistema en un contexto determinado.

Este capítulo ha estudiado las transformaciones de un sistema y las capacidades que le permiten realizarlas, considerando sus condiciones, mecanismos, dependencias y operaciones. Sin embargo, identificar lo que un sistema puede transformar todavía no permite caracterizar de manera completa el conjunto de transformaciones que tiene a su alcance en un contexto determinado.

El capítulo 3 introduce el **espacio de transformaciones accesibles**. El análisis pasará de describir transformaciones individuales y las capacidades que las sustentan a examinar cómo las condiciones de un sistema delimitan, en cada contexto, las transformaciones que están efectivamente a su alcance. Esta transición no debe confundirse con afirmar que las transformaciones accesibles vayan a ejecutarse, adoptarse o producir valor.

## Referencias

- [International Council on Systems Engineering (INCOSE). (2023). *Systems Engineering Handbook: A Guide for System Life Cycle Processes and Activities*](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-008) (5th ed.). John Wiley & Sons.
- [Hirshorn, S. R., Voss, L. D., & Bromley, L. K. (2016). *NASA Systems Engineering Handbook*](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-009) (NASA/SP-2016-6105 Rev 2). National Aeronautics and Space Administration.
- [Meadows, D. H. (2008). *Thinking in Systems: A Primer*](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-007). Chelsea Green Publishing.

Estas referencias aportan fundamentos generales de pensamiento sistémico e ingeniería de sistemas. La distinción editorial presentada en esta sección se formula para los fines didácticos del libro y no se atribuye como definición literal a dichas publicaciones.
