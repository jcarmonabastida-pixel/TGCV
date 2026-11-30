---
content_id: TV-CH-02
language_pair_id: TV-CH-02
title: "La transformación como capacidad del sistema"
language: es
content_type: chapter
status: draft
version: 0.1
created: 2026-11-30
updated: 2026-11-30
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

# La transformación como capacidad del sistema

Un sistema no se comprende únicamente por los elementos que lo componen o por el servicio que presta. También importa qué puede hacer, cómo desarrolla sus operaciones y de qué manera puede modificar su propia configuración o condición. Para razonar sobre esas posibilidades conviene distinguir cuatro ideas que en el lenguaje cotidiano a veces se utilizan como si fueran equivalentes: cambio, acción, operación y transformación.

La distinción no pretende imponer una terminología universal a todas las disciplinas. Es una herramienta analítica para describir con mayor precisión qué sucede en un sistema y qué parte de ese comportamiento depende de su capacidad.

## 2.1 Cambio, acción, operación y transformación

### Cambio: una diferencia entre situaciones

En su sentido más general, hay cambio cuando una propiedad, condición, relación o configuración presenta una diferencia entre dos momentos o situaciones de comparación. El cambio puede afectar al propio sistema, a uno de sus elementos o al entorno en el que opera.

No todo cambio es producido por una acción del sistema. Puede deberse a una perturbación externa, a la evolución de las condiciones ambientales, al desgaste, a una variación de la demanda o a la interacción de varios factores. Tampoco todo cambio tiene que ser significativo para la pregunta que guía el análisis: su relevancia depende de qué se observa, durante qué periodo y con qué propósito.

Por ejemplo, si aumenta la demanda de agua en una zona de una red de suministro, ese aumento es un cambio en una condición de contexto. Si, como consecuencia, disminuye la presión en un punto de la red, observamos además un cambio en el comportamiento del sistema. Describir esas diferencias todavía no explica qué acción se ha realizado ni si el sistema ha cambiado su configuración.

### Acción: algo que un actor o elemento hace

Una acción es algo que realiza un actor o un elemento: abrir una válvula, activar una bomba, emitir una orden de control, inspeccionar una conducción o comunicar una incidencia. Las acciones pueden ser deliberadas o formar parte de una respuesta automática; pueden ejecutarse individualmente o coordinarse con otras.

Una acción no implica por sí sola que el sistema haya experimentado una transformación. Puede no llegar a ejecutarse, no producir el efecto esperado o limitarse a mantener una condición existente. También puede contribuir a un cambio sin ser su única causa. Por ello, conviene identificar quién o qué realiza la acción, sobre qué actúa y bajo qué condiciones.

En la red de suministro, un controlador puede emitir una orden para modificar la apertura de una válvula. La orden es una acción de control. Para saber qué ha ocurrido después habrá que observar si la orden se ejecutó, qué respuesta produjo y cómo afectó al funcionamiento de la red.

### Operación: actividad organizada del sistema

Una operación es una actividad organizada mediante la cual el sistema desarrolla una función o presta un servicio. Puede integrar numerosas acciones, recursos, elementos y relaciones que deben coordinarse bajo determinadas condiciones.

En una red de suministro, captar agua, tratarla, almacenarla, bombearla, regular presiones y distribuirla forman parte de las operaciones que permiten prestar el servicio. Algunas operaciones producen cambios de estado; otras mantienen condiciones dentro de límites requeridos. La continuidad del servicio, por tanto, no exige que el sistema esté cambiando constantemente su configuración.

Una operación tampoco debe confundirse con una acción aislada. Una orden de apertura puede ser una acción; la regulación coordinada de caudales y presiones forma parte de una operación más amplia. La frontera entre ambos niveles depende del propósito y del nivel de análisis, por lo que la descripción debe dejar claro qué se considera acción y qué actividad organizada se está examinando.

### Transformación: modificación identificable de una condición o configuración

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

## Referencias

- International Council on Systems Engineering (INCOSE). (2023). *Systems Engineering Handbook: A Guide for System Life Cycle Processes and Activities* (5th ed.). John Wiley & Sons. TV-REF-008.
- Hirshorn, S. R., Voss, L. D., & Bromley, L. K. (2016). *NASA Systems Engineering Handbook* (NASA/SP-2016-6105 Rev 2). National Aeronautics and Space Administration. TV-REF-009.
- Meadows, D. H. (2008). *Thinking in Systems: A Primer*. Chelsea Green Publishing. TV-REF-007.

Estas referencias aportan fundamentos generales de pensamiento sistémico e ingeniería de sistemas. La distinción editorial presentada en esta sección se formula para los fines didácticos del libro y no se atribuye como definición literal a dichas publicaciones.

## 2.2 Estados y transiciones

### Describir un sistema mediante estados

Para comprender cómo cambia un sistema conviene disponer de una descripción de su situación en un momento o intervalo determinado. En este capítulo llamaremos *estado* a esa descripción, construida a partir de las propiedades, condiciones, relaciones y configuraciones que resultan relevantes para el análisis.

Un estado no es una representación completa de todo lo que existe en el sistema. Es una selección explícita de aspectos que permite responder a una pregunta. En una red de suministro de agua, por ejemplo, puede interesar describir qué depósitos están operativos, qué bombas se encuentran disponibles, cómo están configuradas determinadas válvulas, qué caudales circulan y qué niveles de presión se observan. Para estudiar otro problema podrían ser relevantes otras propiedades, como la calidad del agua, el consumo energético o la condición de mantenimiento.

Por tanto, la descripción de un estado depende del propósito, de los límites del sistema y del nivel de detalle elegido. Dos descripciones pueden ser compatibles aunque no incluyan exactamente las mismas variables, siempre que indiquen qué aspectos cubren y no oculten diferencias importantes para la cuestión examinada.

### De un estado a otro: la transición

Una *transición* es el paso de una situación descrita como estado a otra situación descrita con criterios comparables. Permite expresar que una o varias propiedades, relaciones o configuraciones han cambiado entre una situación inicial y otra posterior.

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

La tabla no constituye un modelo hidráulico ni demuestra que la reconfiguración haya sido suficiente para restablecer el servicio. Es una representación didáctica que hace explícitas algunas diferencias entre dos situaciones. Para evaluar el comportamiento real serían necesarios datos adecuados, criterios operativos y una descripción más completa de las condiciones de la red.

### Idea clave

Un estado es una descripción selectiva y situada de la condición de un sistema; una transición expresa el paso entre dos estados comparables. Distinguir ambos conceptos permite describir qué ha cambiado sin confundir la observación con su explicación causal. La siguiente sección utilizará esta base para especificar con mayor precisión las condiciones iniciales, la operación y el estado resultante de una transformación.
