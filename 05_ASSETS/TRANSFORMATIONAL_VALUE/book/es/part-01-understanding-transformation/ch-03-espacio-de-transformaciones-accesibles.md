---
content_id: TV-CH-03
language_pair_id: TV-CH-03
title: "El espacio de transformaciones accesibles"
language: es
content_type: chapter
status: approved
version: 0.32
created: 2026-11-26
updated: 2026-12-11
authors: []
reviewers: []
summary: "Explica cómo representar las transformaciones que están disponibles para su realización por un sistema bajo condiciones especificadas, y por qué accesibilidad, realización, trayectoria, resultado y valor deben mantenerse diferenciados."
part: TV-P1
chapter: TV-CH-03
parent_id: TV-P1-OV
tags:
  - accessible-transformations
  - transformation-space
  - systems-engineering
concepts:
  - TV-TERM-001
  - TV-TERM-023
  - TV-TERM-024
prerequisites:
  - TV-CH-02
related:
  - TV-CH-02
  - TV-CH-04
  - TV-CH-05
  - TV-CH-06
  - TV-LR-001
  - TV-LR-002
  - TV-LR-003
references:
  - TV-REF-001
  - TV-REF-002
  - TV-REF-003
  - TV-REF-006
epistemic_status:
  - analytical_definition
  - bounded_empirical_evidence
  - open_hypothesis
source_assets:
  - 01_CORE/architecture/TGCV_CORE_v_current.md
  - 05_ASSETS/ARM/TGCV-EXT-ARM-001_v0.2.md
  - 03_EXPERIMENTS/TR-131/execution/TR131_TRANSFORMATION_SPACE_DYNAMICS_FORMAL_SPEC_001.md
  - 03_EXPERIMENTS/TR-131/execution/TR131_TRANSFORMATION_SPACE_DYNAMICS_ANALYSIS_001.md
  - 00_GOVERNANCE/EVIDENCE_TO_CLAIM_MATRIX_CURRENT.md
  - 00_GOVERNANCE/rma/TGCV_RMA_v3.38.md
  - 00_GOVERNANCE/SIP/TGCV_C09_CLAIM_LEVEL_CONSOLIDATION_RECORD_001.md
  - 00_GOVERNANCE/SIP/C10C002_BOUNDED_CAUSAL_EXPERIMENT_CLOSURE_001.md
  - 00_GOVERNANCE/SIP/TGCV_MT5_DYNAMIC_TRANSFORMATION_SPACE_RECONSTRUCTION_RESULT_001.md
  - 03_EXPERIMENTS/EXT-1.1_Rust/execution/RUST-DYN-2_SCIENTIFIC_INTEGRATION_CLOSURE_v01.md
  - 00_GOVERNANCE/SIP/TGCV_CROSS_DOMAIN_END_TO_END_ACCESSIBILITY_OUTCOME_VALUE_MAP_001.md
license: null
---

# El [espacio de transformaciones accesibles](../../../glossary/es/espacio-de-transformaciones-accesibles.md)

## Objetivos de aprendizaje

Al finalizar este capítulo, podrás:

1. Construir un universo de [transformaciones candidatas](../../../glossary/es/transformacion-candidata.md) a partir de un catálogo de acciones.
2. Evaluar la accesibilidad mediante un criterio explícito basado en el estado, el contexto y las restricciones, recursos y condiciones operativas.
3. Distinguir la condición de accesibilidad de la evidencia disponible, incluida la situación indeterminada.
4. Comparar espacios accesibles en distintos momentos, identificando transformaciones incorporadas, retiradas y persistentes.
5. Explicar por qué accesibilidad no implica selección, ejecución, trayectoria, resultado ni creación de valor.

## 3.1 Del catálogo de acciones al espacio de posibilidades


> **[Transformación candidata](../../../glossary/es/transformacion-candidata.md)**
>
> Descripción suficientemente concreta de un posible cambio en el sistema, formulada como objeto de análisis para determinar su viabilidad o accesibilidad. Su condición de candidata no demuestra que el sistema pueda realizarla ni que esté disponible para su realización.

Un catálogo de acciones puede ser un punto de partida útil para examinar un sistema. Permite identificar qué hacen sus actores o elementos, qué operaciones realizan y qué intervenciones están disponibles. Sin embargo, ese inventario no constituye por sí mismo un espacio de transformaciones. Una acción describe algo que un actor o elemento hace; una transformación describe un cambio en el estado o la configuración del sistema de interés. Por tanto, no existe necesariamente una correspondencia directa entre acciones y transformaciones: varias acciones pueden contribuir a una misma transformación, una acción puede no producir ningún cambio relevante en el sistema, y una transformación puede depender de la interacción de múltiples acciones y condiciones.

El análisis requiere, por ello, pasar del inventario de acciones a la identificación de cambios del sistema que merecen ser examinados. Estos cambios se formulan como **transformaciones candidatas**: descripciones suficientemente concretas de un posible cambio en el sistema, consideradas como objetos de análisis. Su condición de candidatas no implica que sean técnicamente viables, posibles bajo unas condiciones especificadas o accesibles para el sistema. Esas cuestiones requieren una evaluación posterior.

El propósito de este paso no es afirmar de antemano qué puede hacer el sistema, sino construir un conjunto explícito de transformaciones que puedan examinarse de manera sistemática. La distinción entre transformaciones candidatas y [transformaciones accesibles](../../../glossary/es/transformacion-accesible.md) permite evitar que la formulación inicial de una alternativa se confunda con la demostración de que está al alcance del sistema.

![Acciones de válvula y bombeo frente a cambios de configuración; no equivalencia uno a uno.](../../../assets/diagrams/TV-DIA-068/source/action-catalogue-candidate-universe.es.svg)

*Figura 3.1. Catálogo de acciones y universo candidato.*

## 3.2 Transformaciones candidatas y transformaciones accesibles


> **[Transformación accesible](../../../glossary/es/transformacion-accesible.md)**
>
> Es una transformación candidata que, bajo un estado del sistema y unas condiciones contextuales, restricciones, recursos y condiciones operativas especificados, satisface un criterio explícito de accesibilidad y está disponible para su realización. La accesibilidad se evalúa independientemente de la selección, planificación, intento, ejecución y resultados posteriores.

Una transformación candidata es accesible cuando, dadas unas condiciones especificadas, está al alcance del sistema: es decir, cuando el estado del sistema, el contexto y las restricciones, los recursos y las condiciones operativas pertinentes permiten considerarla disponible para su realización. La accesibilidad expresa una evaluación condicionada de esa disponibilidad; no significa que la transformación haya sido seleccionada, planificada, intentada, ejecutada o realizada. En el modelo analítico actual, el espacio se representa como una función del estado del sistema y de las condiciones y restricciones pertinentes:

\[
T_{acc}=F(S,C,L)
\]

Aquí, \(S\) representa el estado o configuración relevante del sistema; \(C\), las condiciones contextuales consideradas; y \(L\), las restricciones, los recursos y las condiciones operativas que intervienen en el análisis. El estado del sistema constituye el punto de partida ontológico. Las condiciones contextuales y los elementos recogidos en \(L\) se incorporan para evaluar la accesibilidad en cada caso; no se postulan como entidades ontológicas independientes ni deben confundirse con el propio espacio de transformaciones.

Para cada transformación candidata puede definirse un predicado de accesibilidad:

\[
\tau \in T_{acc} \quad \text{si y solo si} \quad P_{\tau}(S,C,L)=1
\]

![A–C accesibles, D–F no accesibles, condiciones completamente determinadas.](../../../assets/diagrams/TV-DIA-069/source/candidate-accessible-space.es.svg)

*Figura 3.2. Universo candidato y espacio accesible.*

El predicado debe establecerse de manera independiente de los resultados posteriores. No sería válido definir una transformación como accesible simplemente porque observamos que tuvo éxito, ni concluir que estaba disponible porque el sistema acabó obteniendo un resultado favorable. Eso introduciría razonamiento retrospectivo y confundiría las condiciones de partida con lo que ocurrió después.

El predicado expresa una condición binaria de accesibilidad para una transformación candidata y unas condiciones de evaluación especificadas: se cumple o no se cumple. Esta condición de verdad es distinta de la capacidad del analista para determinarla a partir de la evidencia disponible. Por ello, la evaluación puede concluir que la accesibilidad está establecida, que la falta de accesibilidad está establecida o que la situación es indeterminada. «Indeterminada» describe aquí el estado del conocimiento y los límites de la evidencia; no constituye un tercer valor de verdad del predicado ni equivale a asignarle cero. La ausencia de evidencia suficiente no debe interpretarse automáticamente como evidencia de ausencia de accesibilidad.

![Predicado 0/1 separado de evaluación accesible/no accesible/indeterminada.](../../../assets/diagrams/TV-DIA-070/source/accessibility-predicate-evidence.es.svg)

*Figura 3.3. Condición y evidencia.*

## 3.3 Accesibilidad condicional, contextual y temporal

La accesibilidad no es una propiedad absoluta de una transformación considerada al margen del sistema. Se establece en relación con un estado o configuración, unas condiciones contextuales y unas restricciones y condiciones operativas determinadas. Por ello, una misma transformación candidata puede ser accesible en una configuración y no serlo en otra.

La dimensión temporal forma parte de esta evaluación. Las condiciones relevantes pueden cambiar, y una transformación que hoy está disponible puede dejar de estarlo —o suceder lo contrario— cuando cambian el estado del sistema, el contexto o las condiciones operativas.

En una red de suministro, una ruta alternativa puede quedar disponible al repararse una válvula, incluso si todavía no se ha desviado ningún caudal. También puede dejar de estar disponible por una avería externa. Por ello, comparar dos momentos exige evaluar nuevamente las condiciones, no solo registrar las operaciones realizadas.

Para estudiar la evolución temporal podemos comparar el espacio accesible en dos momentos sucesivos. Una secuencia analítica útil es:

\[
(S_t,C_t,L_t)\rightarrow T_{acc,t}
\]

\[
T_{acc,t}\rightarrow T_{real,t}\rightarrow S_{t+1}
\]

\[
(S_{t+1},C_{t+1},L_{t+1})\rightarrow T_{acc,t+1}
\]

Esta secuencia representa una organización analítica de las observaciones, no una dinámica universal ni una afirmación de que toda transición de estado proceda exclusivamente de una transformación realizada dentro del sistema. Los cambios contextuales y las condiciones externas también pueden modificar el espacio accesible.

![Dos momentos de evaluación del espacio accesible, con realización opcional, estado sucesor y cambios independientes de las condiciones externas.](../../../assets/diagrams/TV-DIA-001/source/accessible-transformation-space-sequence.es.svg)

*Figura 3.4. Evolución temporal del espacio accesible.*

## 3.4 Capacidad, recursos, conocimiento y preparación operativa

La accesibilidad práctica depende, entre otras condiciones, de que el sistema pueda movilizar las capacidades, los recursos y el conocimiento necesarios y de que estos estén disponibles de una forma operativamente utilizable. No basta con que esos elementos existan en algún lugar: importa si pueden combinarse, coordinarse y ponerse a disposición de la transformación considerada, en el momento y bajo las condiciones relevantes.

> **[Capacidad del sistema](../../../glossary/es/capacidad-del-sistema.md)**
>
> Aptitud del sistema, considerado como conjunto, para realizar una acción o alcanzar un resultado bajo determinadas condiciones. Esta capacidad depende de la combinación y coordinación de sus recursos, competencias, relaciones y condiciones operativas. Que exista una capacidad no implica que esté siempre disponible o pueda ejercerse efectivamente en cualquier situación.

La **capacidad** se refiere a la aptitud del sistema, considerado en su conjunto, para realizar una acción o alcanzar un resultado bajo determinadas condiciones. Puede depender de competencias distribuidas entre personas, equipos, procesos y otros sistemas relacionados. Por ello, no debe inferirse únicamente de la capacidad aislada de un componente. Tampoco debe confundirse la existencia de una capacidad con su disponibilidad efectiva en cualquier circunstancia: una capacidad puede estar limitada por dependencias, prioridades concurrentes, restricciones temporales o falta de coordinación.

Los **recursos** comprenden los medios materiales, financieros, energéticos, informativos y de infraestructura que requiere la transformación. La evaluación debe considerar su suficiencia, disponibilidad en el momento necesario, estado, ubicación, compatibilidad y posibilidad efectiva de uso. Un recurso puede existir y, sin embargo, no estar accesible para el sistema: puede encontrarse comprometido en otra actividad, fuera de servicio, ser incompatible o depender de un proveedor o actor externo. La disponibilidad nominal no equivale, por tanto, a disponibilidad operativa.

El **conocimiento** incluye información, experiencia y saber hacer necesarios para comprender, preparar y ejecutar las operaciones implicadas. Puede ser explícito o tácito y estar distribuido entre distintos actores. Conviene preguntar quién lo posee, si puede compartirse, si está actualizado y si existen procedimientos o competencias para aplicarlo. La presencia de documentación no demuestra por sí sola que el conocimiento pueda utilizarse correctamente en la situación concreta.

La **preparación operativa** reúne las condiciones que permiten pasar de una capacidad potencial a una posibilidad practicable en el contexto evaluado. Puede incluir personal disponible y habilitado, equipos preparados, procedimientos compatibles, interfaces coordinadas, mantenimiento al día, secuencias viables y condiciones de seguridad adecuadas. No es una afirmación de que la transformación se haya seleccionado o ejecutado; es parte de la evaluación ex ante de si está al alcance del sistema.

Estas dimensiones se relacionan, pero no son intercambiables. Un sistema puede disponer de recursos sin contar con el conocimiento necesario, tener conocimiento sin autoridad para actuar, o poseer capacidad técnica sin preparación operativa suficiente. El análisis debe identificar qué condiciones son relevantes para cada transformación candidata y qué evidencia permite establecer si se cumplen. Cuando la información no permite determinarlo, la clasificación debe permanecer indeterminada, en lugar de convertir la falta de evidencia en una conclusión de inaccesibilidad.

![Bomba, personal, conocimiento y coordinación; recursos aislados no bastan.](../../../assets/diagrams/TV-DIA-071/source/operational-accessibility-conditions.es.svg)

*Figura 3.5. Condiciones operativas de accesibilidad.*

## 3.5 Permisos, autoridad, reglas y condiciones institucionales

Una transformación puede ser técnicamente viable y contar con recursos suficientes, pero no estar disponible para el sistema si faltan las autorizaciones, los derechos de acceso o las condiciones institucionales necesarias. La accesibilidad práctica no depende únicamente de lo que un sistema puede hacer desde el punto de vista técnico u operativo; también depende de lo que está legitimado y autorizado a hacer en el contexto considerado.

Conviene distinguir varias dimensiones:

- **Permisos y derechos de acceso:** determinan si los actores pueden utilizar instalaciones, datos, equipos, espacios, servicios o recursos que no controlan directamente. La existencia física de un recurso no concede automáticamente el derecho a utilizarlo.
- **Autoridad y responsabilidad:** establecen quién puede decidir, autorizar o supervisar una transformación y quién responde por sus consecuencias. La capacidad de proponer o realizar una operación no implica necesariamente autoridad para aprobarla.
- **Reglas y procedimientos:** incluyen requisitos legales, regulatorios, contractuales, técnicos, organizativos y de seguridad que condicionan la actuación. Pueden definir obligaciones, límites, secuencias de aprobación o condiciones de cumplimiento.
- **Condiciones institucionales:** comprenden acuerdos, estructuras de coordinación, relaciones entre organizaciones, mecanismos de gobernanza y prácticas reconocidas que hacen posible —o impiden— la cooperación necesaria.

Estas condiciones pueden proceder de dentro o de fuera de la frontera analítica del sistema. Una autorización puede depender de una entidad reguladora, un propietario, un cliente, una autoridad pública o un socio cuya participación sea necesaria. Por ello, el análisis debe hacer visibles las dependencias institucionales relevantes, sin atribuir automáticamente al sistema de interés el control sobre ellas.

Las reglas tampoco tienen que operar siempre como prohibiciones absolutas. Pueden permitir una transformación bajo condiciones, exigir salvaguardas, limitar su alcance o establecer un proceso de autorización. La pregunta analítica no es simplemente si existe una regla, sino qué exige, a quién corresponde cumplirla y si las condiciones requeridas están satisfechas en el contexto evaluado.

La ausencia de una autorización necesaria puede impedir que una transformación esté actualmente al alcance del sistema, aunque este disponga de capacidad y recursos. Sin embargo, la falta de información sobre quién tiene autoridad o sobre el estado de un permiso no demuestra que la autorización no exista. Como en las demás dimensiones, hay que distinguir la condición real de la evidencia disponible para evaluarla.

La accesibilidad se determina para una transformación concreta y unas condiciones especificadas. No debe confundirse con la conveniencia de realizarla, con la decisión de hacerlo ni con la autorización operativa que pudiera emitirse después dentro de un proceso de intervención. La evaluación de permisos y autoridad forma parte de la descripción de las condiciones existentes; no sustituye los procedimientos de decisión y control que correspondan.

![Conexión vecina, derechos de acceso, autoridad y reglas; disponibilidad física no equivale a permiso.](../../../assets/diagrams/TV-DIA-072/source/institutional-accessibility-conditions.es.svg)

*Figura 3.6. Condiciones institucionales.*

## 3.6 Viabilidad técnica frente a accesibilidad práctica

La viabilidad técnica responde a una pregunta delimitada: si la transformación puede realizarse de acuerdo con los principios, componentes, interfaces y restricciones técnicas considerados. La accesibilidad práctica plantea una pregunta más amplia: si el sistema puede disponer de esa transformación bajo las condiciones concretas de estado, contexto, recursos, operación y autoridad que se han especificado.

Una solución puede ser técnicamente viable en abstracto y, sin embargo, no estar al alcance del sistema en el momento evaluado. Puede requerir equipos que no están disponibles, personal con competencias específicas, coordinación con otros actores, una ventana temporal que ya ha pasado o permisos que todavía no se han obtenido. En esos casos, la limitación no refuta necesariamente la viabilidad técnica; muestra que no concurren todas las condiciones necesarias para la accesibilidad práctica.

A la inversa, la accesibilidad no exige que la transformación ya haya sido seleccionada, planificada o ejecutada. Una transformación puede estar al alcance del sistema aunque nadie haya decidido utilizarla. La evaluación debe mantenerse independiente de la elección posterior y de los resultados observados, tal como se establece en §3.2.

Para evitar confusiones, conviene examinar al menos estas dimensiones:

- **Viabilidad técnica:** los componentes, interfaces e infraestructuras pueden realizar conjuntamente la operación descrita, dentro de las especificaciones y límites técnicos relevantes.
- **Disponibilidad de capacidades y recursos:** las competencias, el conocimiento y los medios necesarios pueden movilizarse en el momento requerido (§3.4).
- **Preparación operativa:** los procedimientos, la coordinación, la secuencia de actividades, el mantenimiento y las condiciones de seguridad permiten llevar a cabo la transformación en el caso concreto (§3.4).
- **Permiso y autoridad:** los derechos de acceso, las autorizaciones y las reglas aplicables permiten realizarla (§3.5).
- **Condiciones contextuales y temporales:** las dependencias externas, las condiciones ambientales y la ventana temporal son compatibles con la transformación.

No todas las dimensiones tienen la misma relevancia en todos los dominios. Tampoco forman una lista universal que pueda aplicarse sin adaptación. El análisis debe justificar cuáles son necesarias para cada transformación candidata y qué criterio permite evaluar su cumplimiento. Si una condición relevante no se ha investigado o la evidencia es insuficiente, corresponde mantener la evaluación como indeterminada, no asumir que la condición se cumple ni que está ausente.

La distinción puede resumirse así: la viabilidad técnica es una dimensión de la evaluación; la accesibilidad práctica depende de la concurrencia de las condiciones necesarias definidas para el sistema y la transformación considerados. Confundir ambas puede llevar tanto a sobreestimar las posibilidades reales del sistema como a descartar opciones que serían accesibles bajo otras condiciones.

![Misma solución técnica, condiciones operativas y autorización distintas; no garantía de ejecución.](../../../assets/diagrams/TV-DIA-073/source/technical-feasibility-practical-accessibility.es.svg)

*Figura 3.7. Viabilidad técnica y accesibilidad práctica.*

## 3.7 Transformaciones latentes, recién accesibles y que dejan de serlo

El espacio de transformaciones accesibles no tiene por qué permanecer constante. Puede cambiar cuando se modifica el estado del sistema o alguna de las condiciones relevantes. El cambio puede describirse atendiendo a distintas dimensiones, que no son necesariamente excluyentes:

- **Expansión:** se incorporan transformaciones que antes no eran accesibles.
- **Contracción:** algunas transformaciones dejan de estar disponibles.
- **Reconfiguración:** cambia la composición del espacio, con independencia de que su tamaño total aumente, disminuya o permanezca igual.
- **Sustitución:** unas transformaciones dejan de ser accesibles mientras otras se incorporan.

![Expansión, contracción, reconfiguración y sustitución; dimensiones no excluyentes.](../../../assets/diagrams/TV-DIA-074/source/accessible-space-dynamics.es.svg)

*Figura 3.8. Dinámica del espacio accesible.*

En ocasiones se habla de **posibilidades latentes** para referirse a transformaciones que ya forman parte del espacio accesible, pero todavía no se han realizado. El término debe utilizarse con cuidado: no designa una capacidad misteriosa ni una posibilidad meramente imaginable. Solo tiene sentido cuando las condiciones que hacen accesible la transformación pueden justificarse de forma independiente de su realización. Una transformación que se incorpora al espacio accesible puede describirse como recién habilitada; una que deja de cumplir las condiciones relevantes deja de formar parte de él.

Por ejemplo, supongamos que en un primer momento el sistema tiene accesibles las transformaciones \(A\), \(B\), \(C\) y \(D\). Más adelante, \(C\) y \(D\) dejan de estar disponibles, mientras que \(E\) y \(F\) pasan a ser accesibles:

\[
T_{acc,t}=\{A,B,C,D\}
\]
\[
T_{acc,t+1}=\{A,B,E,F\}
\]

Ambos espacios contienen cuatro transformaciones. Si comparáramos únicamente sus cardinalidades, concluiríamos que el tamaño del espacio no ha cambiado. Sin embargo, esa comparación ocultaría una modificación de su composición: dos transformaciones persisten, dos desaparecen y dos nuevas se incorporan. Ha habido reconfiguración con conservación de cardinalidad.

Esta observación introduce una distinción importante: **el número de transformaciones no describe por sí solo la identidad ni la estructura del espacio**. Dos espacios de igual tamaño pueden contener transformaciones diferentes. Un aumento del número de transformaciones accesibles tampoco permite concluir que el cambio sea favorable. Las nuevas opciones podrían tener escasa relevancia, exigir recursos adicionales o producir consecuencias desfavorables para determinados actores. Su valoración requiere un análisis posterior que no puede deducirse de la mera expansión del espacio.

Las comparaciones de cardinalidad solo son significativas cuando las fronteras de los sistemas, los universos de transformaciones candidatas, las identidades de las transformaciones y los niveles de granularidad son suficientemente compatibles. De lo contrario, una diferencia aparente en el número de transformaciones accesibles puede reflejar diferencias en la delimitación o representación de los espacios, en lugar de un cambio en el propio sistema. Incluso cuando las cardinalidades son comparables, un espacio mayor no implica necesariamente una mayor capacidad ni una mejora.

En análisis donde las transformaciones pueden identificarse de forma consistente, es útil distinguir:

- transformaciones añadidas;
- transformaciones retiradas;
- transformaciones que persisten;
- cambio neto en el número de elementos;
- volumen de sustitución o rotación de identidades.

Estas son descripciones estructurales, no puntuaciones de calidad. La forma adecuada de compararlas depende de cómo se definan las identidades de transformación en cada dominio. No debe suponerse que dos etiquetas distintas representan necesariamente transformaciones distintas, ni que etiquetas iguales garantizan equivalencia semántica.

## 3.8 Descripción y comparación de espacios de transformaciones accesibles

Una vez delimitadas las transformaciones candidatas y definido el criterio de accesibilidad, podemos representar el conjunto —o estructura— de transformaciones que están disponibles para su realización bajo las condiciones consideradas. A esa representación la llamamos **espacio de transformaciones accesibles**, y la expresamos como \(T_{acc}\).

> **[Espacio de transformaciones accesibles](../../../glossary/es/espacio-de-transformaciones-accesibles.md)**
>
> Representación analítica del conjunto o estructura de transformaciones que resultan accesibles a un sistema bajo un estado y unas condiciones relevantes especificados. En la formulación de TGCV, se deriva del estado del sistema y de las condiciones, restricciones y relaciones pertinentes mediante un criterio de accesibilidad explícito.

La palabra *espacio* no implica necesariamente un espacio geométrico ni una colección que deba enumerarse por completo. Designa una estructura analítica de posibilidades delimitadas. Según el dominio, esa estructura podrá representarse mediante conjuntos, relaciones, funciones, estados de admisibilidad u otras formas adecuadas.

En las representaciones basadas en conjuntos, las transformaciones accesibles se tratan como elementos identificables de \(T_{acc}\). En otros dominios puede ser necesario representar también relaciones, dependencias o restricciones entre ellas. La elección depende de la estructura del sistema y de la pregunta analítica; no debe suponerse que una representación basada únicamente en la pertenencia a un conjunto recoge toda la información relevante.

Su contenido depende de tres decisiones metodológicas:

1. **Delimitación del sistema:** qué elementos y relaciones forman parte de la unidad analizada.
2. **Universo de transformaciones candidatas:** qué cambios se consideran relevantes para la pregunta.
3. **Regla de accesibilidad:** qué condiciones deben cumplirse para considerar disponible cada transformación.

Estas decisiones deben ser explícitas y justificables. No siempre será posible observar directamente todas las condiciones relevantes ni identificar todas las transformaciones concebibles. La ausencia de una enumeración exhaustiva no invalida automáticamente el análisis, pero obliga a declarar su alcance y las transformaciones que quedan fuera.

El espacio de transformaciones accesibles es una representación derivada del estado y de las condiciones relevantes. No es una fuerza adicional que actúe sobre el sistema ni un componente ontológico independiente. Su utilidad reside en hacer analíticamente visible qué cambios están disponibles bajo una configuración determinada.

Tampoco debe confundirse con una medida general de capacidad. Un sistema puede tener muchas transformaciones accesibles en un dominio y estar severamente limitado en otro. La cantidad, la diversidad, la importancia y la distribución de las transformaciones son cuestiones diferentes. Para interpretarlas necesitamos conocer el significado de cada transformación y el contexto en el que puede realizarse. Incluso la comparación del número de transformaciones requiere cautela: depende de cómo se haya delimitado el universo candidato y de cómo se identifiquen y agrupen las transformaciones. Una mayor cardinalidad bajo una representación no implica necesariamente una mayor capacidad del sistema.

Consideremos primero un ejemplo ficticio con identidades comparables: inicialmente A, B, C y D son accesibles; después lo son C, D, E y F. Hay dos incorporaciones, dos retiradas y dos persistencias. El número total no cambia, pero sí las opciones disponibles. Los indicadores siguientes formalizan esta comparación.

### Indicadores de composición y cambio

![ABCD→CDEF; P=2 G=2 Q=2 R=4 D=0; R no es tasa.](../../../assets/diagrams/TV-DIA-075/source/composition-cardinality-comparison.es.svg)

*Figura 3.9. Comparación de composición y cardinalidad.*

Cuando las transformaciones pueden identificarse de forma consistente entre dos momentos, podemos describir el cambio mediante varios indicadores:

\[
\begin{aligned}
A_t &= |T_{acc,t}| \\
A_{t+1} &= |T_{acc,t+1}| \\
G_t &= |T_{acc,t+1} \setminus T_{acc,t}| \\
Q_t &= |T_{acc,t} \setminus T_{acc,t+1}| \\
P_t &= |T_{acc,t} \cap T_{acc,t+1}| \\
R_t &= G_t + Q_t \\
D_t &= A_{t+1}-A_t = G_t-Q_t
\end{aligned}
\]

| Indicador | Significado | Ejemplo |
|---|---|---:|
| Aₜ | Cardinalidad inicial | 4 |
| Aₜ₊₁ | Cardinalidad posterior | 4 |
| Pₜ | Persistencias | 2 |
| Gₜ | Incorporaciones | 2 |
| Qₜ | Retiradas | 2 |
| Rₜ | Volumen de cambio de identidades | 4 |
| Dₜ | Cambio neto | 0 |

Aquí, \(A_t\) y \(A_{t+1}\) son las cardinalidades inicial y sucesora; \(G_t\), las identidades incorporadas; \(Q_t\), las retiradas; \(P_t\), las que persisten; \(R_t\), el volumen de identidades añadidas y retiradas; y \(D_t\), el cambio neto de cardinalidad. Estas operaciones presuponen que las transformaciones se han identificado con criterios compatibles en ambos momentos y que sus identidades pueden compararse. Si cambia la granularidad, la definición de transformación o el procedimiento de identificación, las diferencias observadas podrían reflejar cambios en la representación y no necesariamente cambios en el sistema.

Las cantidades están relacionadas por las identidades:

\[
A_{t+1}=P_t+G_t
\]
\[
A_t=P_t+Q_t
\]

Estas relaciones permiten comprobar que la cardinalidad sucesora se compone de las transformaciones persistentes y las incorporadas, mientras que la cardinalidad inicial se compone de las persistentes y las retiradas. El volumen \(R_t\) no es una tasa normalizada de rotación: expresa el total de identidades añadidas y retiradas. Por ello, no debe compararse directamente entre espacios de tamaños muy distintos como si fuera una medida relativa.

Estas cantidades describen aspectos distintos: el cambio neto no revela por sí solo cuántas identidades se han sustituido, y el volumen de identidades añadidas y retiradas no indica si el espacio ha aumentado o disminuido en términos netos.

No es necesario reducir toda la dinámica a un único indicador. Un sistema puede mantener el mismo número de transformaciones y, aun así, experimentar una sustitución profunda. Otro puede ampliar el espacio incorporando opciones que apenas modifican las trayectorias que realmente puede seguir. La selección de descriptores debe responder a la pregunta analítica, a la calidad de los datos y a la semántica del dominio. Ninguno de estos descriptores constituye por sí mismo una puntuación de calidad, capacidad o valor.

### Alcance potencial a un paso

En algunos análisis puede estudiarse también el **alcance potencial a un paso**: el conjunto de estados sucesores estructuralmente posibles desde un estado dado, bajo una representación y unas reglas de transición especificadas. Su composición y cardinalidad dependen de cómo se definan los estados y las transiciones en el modelo. Este objeto no equivale a la ejecución observada ni a la alcanzabilidad efectiva en tiempo de ejecución. La evidencia disponible muestra que el cambio del espacio accesible y el cambio de ese alcance potencial pueden distinguirse; por tanto, no deben tratarse como una misma magnitud.

![A y B llevan a X e Y; C adicional lleva a X; alcance a un paso invariable.](../../../assets/diagrams/TV-DIA-076/source/accessible-space-potential-reach.es.svg)

*Figura 3.10. Espacio accesible y alcance potencial.*

La comparación entre dominios exige una precaución adicional. Puede ser posible utilizar una misma estructura analítica en sistemas diferentes sin asumir que sus transformaciones concretas, mecanismos o significados sean equivalentes. La consistencia debe buscarse en el papel que desempeñan los conceptos —estado, accesibilidad, realización y estado sucesor— y en la validez de las operaciones aplicadas, no en imponer etiquetas idénticas a fenómenos distintos. La equivalencia de los mecanismos o de los efectos debe establecerse mediante evidencia específica.

### Evidencia acotada: resultados y alcance

La evidencia disponible procede de estudios y análisis distintos. No constituye una única prueba ni permite combinar sus tamaños muestrales o alcances. Cada resultado responde a una pregunta diferente.

**Evidencia temporal en un ecosistema de paquetes de software.** Un análisis de 516.061 pares temporales consecutivos de versiones de paquetes, construidos a partir de un conjunto histórico de datos de Rust, examinó los cambios en el espacio de transformaciones accesibles bajo una operacionalización de un solo paso. Se observaron 438.203 pares no persistentes (aproximadamente el 84,91 %): 77.858 casos de persistencia, 8.295 de expansión, 3.786 de contracción y 426.122 de reconfiguración. La comparación también distinguió cambios en el espacio accesible de cambios en el alcance potencial de estados sucesores a un paso (\(Reach^{1}_{pot}\)): en 159.921 pares cambió el espacio accesible sin cambiar el alcance potencial de un paso; en 278.282 cambiaron ambos. Además, 266.201 pares mantuvieron la misma cardinalidad del alcance potencial, pero no la misma composición. La ejecución principal y su repetición obligatoria produjeron resultados estructurados idénticos. El análisis respalda, dentro de esta representación congelada y del horizonte de un paso, que el cambio en el espacio accesible no es equivalente al cambio en el alcance potencial de estados sucesores y que la cardinalidad por sí sola no describe su composición. No demuestra alcanzabilidad en tiempo de ejecución, suficiencia de trayectorias a horizontes mayores, causalidad, capacidad predictiva, efectos sobre resultados o valor, ni validez universal. La [nota de investigación complementaria](../../../learning-resources/research-notes/es/analisis-temporal-de-un-ecosistema-de-paquetes-de-software.md) documenta la operacionalización, la procedencia y los límites del resultado.

**Una representación común en dos dominios computacionales.** Un estudio acotado reconstruyó 36 transiciones en dos dominios estructuralmente diferentes. La validación no encontró registros inválidos y una auditoría matemática independiente no encontró discrepancias en los descriptores calculados. En ambos dominios se observaron cambios en la identidad de las transformaciones accesibles. En el modelo de coordinación probabilística, las identidades cambiaron sin variar la cardinalidad; en el dominio de planificación en cuadrícula también hubo rotación de identidades y algunas reducciones netas. La auditoría específica de este último dominio mostró que sus cambios podían reconstruirse completamente a partir del modelo nativo de estados y acciones: no demostró una ganancia representacional distinta. En conjunto, el resultado respalda la posibilidad de operacionalizar una estructura común de transición en esos dos casos, no su superioridad ni su validez universal. La [nota de investigación complementaria sobre la reconstrucción en dos dominios](../../../learning-resources/research-notes/es/observar-la-reconfiguracion-del-espacio-de-transformaciones-en-dos-dominios.md) documenta el método, los resultados y sus límites.

**Evidencia causal acotada sobre trayectorias posteriores.** En una evaluación experimental de expansión de servicios financieros rurales en el sur de India, la asignación aleatoria de aperturas de sucursales modificó la infraestructura local de acceso a servicios financieros formales. La intervención introdujo acceso estructural a un paquete de servicios que incluía préstamos, ahorro, seguros y asesoramiento financiero adaptado. La consolidación de la evidencia de TGCV interpreta esa intervención como una expansión estructural de la accesibilidad y reconoce apoyo causal acotado para su relación con cambios posteriores en las trayectorias de los hogares en el contexto estudiado. El efecto identificado corresponde a la intervención estructural de acceso tal como fue implementada; no permite atribuir efectos independientes a cada uno de los servicios que integraban el paquete. La interpretación mantiene separados el acceso estructural, la utilización posterior de productos financieros y los cambios observados en empleo, actividad económica e ingresos. Es evidencia de una relación acotada en un entorno concreto; no establece que cualquier cambio de accesibilidad produzca una modificación de trayectoria, ni que la accesibilidad sea su única causa.

**Un resultado causal no detectable en infraestructura urbana.** Un segundo análisis de TGCV utilizó los datos de replicación de un experimento de inversión en infraestructura en barrios urbanos de México. Sobre una operacionalización estructural acotada de factibilidad mínima —seis dimensiones de infraestructura y doce familias elementales de apertura o cierre— se estimó el efecto de la asignación del tratamiento sobre el cambio neto de cardinalidad de ese conjunto, no sobre una reconstrucción completa del espacio de transformaciones accesibles. La estimación no fue estadísticamente detectable: el efecto fue aproximadamente \(-0,031\) (error estándar agrupado: 0,165; valor p: 0,849), y el intervalo de confianza del 95 % incluyó efectos negativos y positivos. La inferencia robusta por remuestreo agrupado (*wild cluster bootstrap*) tampoco detectó un efecto. Por tanto, el resultado no demuestra que el efecto verdadero sea exactamente cero ni refuta la hipótesis general. La posible interferencia entre unidades permanece sin resolver y la factibilidad estructural mínima no equivale a una identificación mecanicista completa del predicado de accesibilidad. Este análisis de TGCV tiene un estimando propio y no debe confundirse con los resultados publicados por los autores del estudio original sobre acceso a infraestructura, inversión en vivienda o valor inmobiliario.

**Un caso de identificación parcial en pavimentación urbana.** En el estudio experimental de pavimentación de calles residenciales en Acayucan, México, fue posible especificar funciones candidatas —como facilitar desplazamientos de vehículos, peatones o bicicletas— y reconstruir cambios longitudinales de conectividad. Sin embargo, los datos no permitieron identificar de forma independiente el predicado completo de accesibilidad ni reconstruir todo el espacio de transformaciones accesibles. El caso muestra por qué una intervención física y un cambio observado de conectividad no equivalen automáticamente a una modificación identificada de \(T_{acc}\).

**Una ilustración sintética de no equivalencia.** En un entorno sintético controlado, una intervención modificó el espacio accesible mientras la trayectoria realizada especificada permanecía igual y el resultado de valor definido para ese ejercicio no cambiaba. Su función es mostrar que estos niveles pueden variar independientemente bajo una construcción especificada, no estimar la frecuencia con que ocurre esa situación en sistemas reales. No es evidencia de comportamiento real ni demuestra que las modificaciones de accesibilidad carezcan de efectos sobre trayectorias o valor en general.

**Evidencia causal sintética sobre la construcción de valor.** En un experimento controlado de TGCV se evaluó la contribución causal de cambios estructurales en la accesibilidad a un indicador de valor definido previamente, relativo a la continuidad de admisión en el sistema estudiado. La fase confirmatoria comprendió 1.800 asignaciones experimentales distribuidas en nueve configuraciones. En la configuración favorable de referencia se estimó un efecto positivo de 17,6 puntos porcentuales, con un intervalo de confianza simultáneo del 95 % de 14,0 a 21,2 puntos, condicionado al conjunto de mundos sintéticos estudiados. Tres configuraciones mostraron efectos positivos, dos negativos y cuatro no permitieron establecer su dirección. Estos resultados aportan evidencia causal acotada al sistema sintético y a las condiciones de identificación establecidas, con un mecanismo favorable incorporado en su diseño. No demuestran que ampliar la accesibilidad genere necesariamente valor positivo, ni establecen una relación causal general en sistemas reales o capacidad predictiva. La [nota de investigación complementaria](../../../learning-resources/research-notes/es/contribucion-causal-de-la-accesibilidad-a-la-construccion-de-valor.md) documenta el diseño, los resultados y sus límites.

| Evidencia | Aportación | Límite principal |
|---|---|---|
| Rust | Dinámica y composición | No demuestra alcanzabilidad efectiva |
| Dos dominios computacionales | Operacionalización común | No demuestra superioridad |
| Servicios financieros rurales | Apoyo causal acotado sobre trayectorias | No generalizable automáticamente |
| Infraestructura urbana | Efecto no detectable | No demuestra efecto nulo |
| Pavimentación urbana | Límites de identificación | Predicado completo no identificado |
| Ilustración sintética | No equivalencia entre niveles | No estima frecuencia real |
| Experimento sintético de valor | Contribución causal acotada | Validación empírica pendiente |

En conjunto, estos resultados respaldan operaciones y relaciones delimitadas: la distinción empírica entre cambios en el espacio accesible y en el alcance potencial a un paso; la operacionalización de una estructura común en dos dominios computacionales; y una relación causal acotada con trayectorias posteriores en un contexto real. También muestran límites de identificación y resultados no detectables. Aportan además evidencia causal sintética acotada sobre una medida específica de valor. No demuestran una teoría universal de la dinámica de transformaciones ni resuelven la relación general entre accesibilidad y valor.

## 3.9 Lo que la accesibilidad no implica: ejecución, adopción o valor

Consideremos un sistema que tiene disponibles cuatro transformaciones: \(A\), \(B\), \(C\) y \(D\). Que las cuatro formen parte de su espacio accesible no significa que vaya a realizar ninguna de ellas. Puede elegir \(B\), no actuar, posponer una decisión o seguir otra trayectoria.

Conviene mantener separados cinco niveles analíticos relacionados entre sí, pero no equivalentes:

1. **Accesibilidad:** qué transformaciones están disponibles bajo las condiciones especificadas.
2. **Realización:** qué transformación ocurre efectivamente.
3. **Trayectoria:** qué secuencia de transformaciones realizadas y estados sucesivos se observa.
4. **Resultado:** qué consecuencia específica aparece en el dominio considerado.
5. **Valor:** cómo se evalúa esa consecuencia atendiendo a criterios, actores y horizontes temporales pertinentes.

![Cinco niveles separados, vínculos condicionados, no cadena causal necesaria.](../../../assets/diagrams/TV-DIA-077/source/accessibility-realisation-trajectory-outcome-value.es.svg)

*Figura 3.11. Accesibilidad, realización, trayectoria, resultado y valor.*

Ningún nivel debe definirse retrospectivamente a partir del siguiente. La realización observada de una transformación aporta evidencia de que pudo llevarse a cabo bajo las condiciones concretas de ese caso. Sin embargo, no permite reconstruir automáticamente todo el espacio de alternativas ni demuestra, por sí sola, que el criterio de accesibilidad se haya especificado correctamente. Del mismo modo, un resultado favorable no demuestra que todas las transformaciones previas fueran accesibles ni que una modificación concreta del espacio causara ese resultado.

La diferencia también opera en sentido inverso. Una transformación puede ser accesible y no realizarse por falta de demanda, por una decisión deliberada, por incertidumbre, por costes de oportunidad o porque el sistema prioriza otra trayectoria. La no realización no demuestra necesariamente que la transformación fuera inaccesible.

En algunos dominios también es necesario distinguir la **adopción o utilización** de un servicio o una capacidad de su disponibilidad estructural. Que una infraestructura o un servicio estén disponibles no significa que las personas u organizaciones los utilicen. La utilización observada puede ser relevante para estudiar una trayectoria o un resultado, pero no debe emplearse automáticamente para definir qué transformaciones eran accesibles.

Esta separación evita dos errores simétricos: tratar toda posibilidad como si fuera una acción y tratar toda acción observada como si agotara las posibilidades del sistema.

### Decisiones de representación y operacionalización

**Delimitación del sistema y del universo de candidatas.** Si los límites del sistema son inadecuados, pueden omitirse condiciones externas decisivas o atribuirse al sistema capacidades que dependen de otros actores e infraestructuras. El universo de transformaciones debe delimitarse de forma justificable para la pregunta estudiada. No siempre es posible enumerar todas las transformaciones concebibles; el análisis debe explicar qué incluye, qué deja fuera y por qué el cierre operacional adoptado resulta adecuado para la pregunta y el estimando declarados. Esa justificación no convierte el universo delimitado en una representación exhaustiva de todas las transformaciones posibles.

**Identidad y equivalencia de las transformaciones.** Para comparar espacios a lo largo del tiempo necesitamos saber cuándo una transformación persiste, cuándo cambia y cuándo debe considerarse distinta. Entre dominios, las etiquetas no pueden equipararse automáticamente: una estructura analítica común no implica identidad semántica de las transformaciones. La equivalencia debe justificarse atendiendo al significado y a la función de las transformaciones en cada sistema.

**Criterio de accesibilidad y evaluación de la evidencia.** El predicado debe definirse con independencia de la realización y de los resultados posteriores. Su especificación debe incluir qué condiciones se consideran necesarias, qué evidencia permite establecer que se cumplen y cómo se tratan los casos indeterminados. Estas reglas deben fijarse con independencia de las realizaciones y los resultados que posteriormente se observen. De otro modo, existe el riesgo de adaptar retrospectivamente la definición a los datos. También debe distinguirse la disponibilidad estructural de la adopción o utilización efectiva.

**Medición y escalarización.** La cardinalidad es solo un descriptor. Puede ocultar sustituciones, cambios de identidad y diferencias semánticas. Reducir el espacio a una cifra puede ser útil para un estimando concreto, pero no equivale a medir toda su estructura. Los resultados basados en una operacionalización escalar deben interpretarse dentro de esa delimitación y no extrapolarse automáticamente a dimensiones que no fueron medidas.

### Límites de observación e inferencia

**Dependencias externas e interferencia.** Las dependencias externas pueden formar parte de las condiciones que hacen accesible una transformación, aunque se encuentren fuera de la frontera analítica del sistema. Por otra parte, en estudios causales, la interferencia entre unidades puede comprometer la interpretación de los efectos si una intervención afecta a unidades distintas de aquellas a las que fue asignada. Ambos problemas requieren declarar la frontera del análisis, las dependencias relevantes y los supuestos utilizados; no son necesariamente el mismo problema ni se resuelven con una única estrategia.

**Heterogeneidad entre dominios.** Una estructura analítica común no implica que los mecanismos, las transformaciones o sus significados sean iguales en todos los sistemas. La generalidad debe probarse, no presuponerse. La transferencia de un criterio o de un resultado entre dominios requiere justificar qué aspectos son comparables y cuáles dependen del contexto.

**Alcance de la evidencia disponible.** Los estudios examinados tampoco permiten realizar el mismo tipo de inferencia. Los análisis computacionales aportan evidencia estructural y metodológica bajo operacionalizaciones delimitadas; el análisis temporal de un ecosistema de paquetes de software permite observar cambios y diferencias entre la composición de los espacios y el alcance potencial a un paso, pero no demuestra alcanzabilidad efectiva ni causalidad. La intervención de expansión de servicios financieros rurales aporta evidencia causal acotada sobre trayectorias posteriores en su contexto. El análisis de infraestructura urbana no detecta el efecto en el estimando estructural examinado, sin demostrar que el efecto sea universalmente nulo, mientras que el caso de pavimentación conserva una identificación parcial. La ilustración sintética muestra una posibilidad lógica bajo una construcción especificada; el experimento causal sintético aporta evidencia sobre una medida de valor dentro de su diseño. Ninguno establece una regularidad empírica. Estas diferencias deben mantenerse al valorar el conjunto de la evidencia.

### Preguntas científicas abiertas

**Relación con las trayectorias.** Existe evidencia causal acotada de que una expansión estructural de accesibilidad afectó trayectorias posteriores en un contexto estudiado. Otros análisis aportan evidencia estructural o metodológica, pero no todos identifican una relación causal. La generalidad de la relación, los mecanismos implicados y las condiciones bajo las cuales se mantiene siguen siendo cuestiones abiertas.

**Relación con el valor.** El valor requiere una evaluación adicional: qué resultados cuentan, para quién, con qué criterios y en qué horizonte temporal. Que una transformación sea accesible, o incluso que se realice, no determina por sí mismo el valor de sus consecuencias. Existe evidencia sintética acotada de una contribución causal de los cambios de accesibilidad a una medida específica de valor. Su validación empírica, su generalización a otros sistemas y la capacidad predictiva de esta relación permanecen abiertas.

Estas limitaciones no hacen inútil el concepto. Definen las condiciones bajo las cuales puede utilizarse de forma rigurosa, delimitan qué inferencias permite la evidencia disponible y señalan qué investigación adicional sería necesaria.

## 3.10 Síntesis y preguntas de reflexión

El espacio de transformaciones accesibles representa qué transformaciones están disponibles para su realización por un sistema bajo un estado y unas condiciones especificadas. Se deriva de la configuración relevante del sistema y de un criterio explícito de accesibilidad; no es una causa independiente ni una lista ilimitada de posibilidades imaginables.

Su composición puede cambiar mediante expansión, contracción, reconfiguración o sustitución. Por eso, observar únicamente el número de transformaciones puede ser insuficiente: también importa qué transformaciones aparecen, cuáles desaparecen y cuáles permanecen. La dinámica del espacio accesible tampoco debe confundirse con el cambio en el alcance potencial de estados sucesores ni con la ejecución observada.

La evidencia examinada aporta resultados de naturaleza diferente. El análisis temporal de un ecosistema de paquetes de software muestra que los cambios en el espacio accesible y en el alcance potencial a un paso pueden diferir bajo la operacionalización estudiada. El estudio en dos dominios computacionales muestra que una estructura común de transición puede operacionalizarse en esos casos, sin demostrar superioridad representacional ni validez universal. Una intervención experimental de expansión del acceso a servicios financieros rurales aporta evidencia causal acotada sobre cambios posteriores en las trayectorias de los hogares, atribuibles al paquete de intervención tal como fue implementado y en aquel contexto.

Otros casos delimitan lo que todavía no puede identificarse: el análisis de infraestructura urbana no detectó un efecto en el estimando estructural examinado; el estudio de pavimentación permitió una identificación parcial, pero no reconstruir el espacio completo de transformaciones accesibles. Por su parte, la ilustración sintética muestra que accesibilidad, trayectoria y valor pueden variar independientemente bajo una construcción especificada, pero no establece que ese patrón sea frecuente en sistemas reales. El experimento causal sintético aporta evidencia complementaria de que los cambios de accesibilidad pueden contribuir a una medida específica de valor bajo condiciones delimitadas.

Estos resultados no constituyen una única prueba ni permiten combinar sus alcances. Cada uno responde a una pregunta diferente y admite un tipo de inferencia distinto.

La distinción fundamental debe conservarse a lo largo de todo el análisis:

**accesibilidad no es realización; realización no es trayectoria; trayectoria no es resultado; resultado no es automáticamente valor.**

La contribución causal a una medida específica de valor cuenta con respaldo sintético acotado; la relación general entre cambios en el espacio accesible y creación de valor requiere evidencia y evaluación adicionales.

### Preguntas para la reflexión

1. Piensa en un sistema que conozcas. ¿Qué transformaciones están disponibles para su realización hoy que no lo estaban hace un año? ¿Qué condiciones cambiaron?
2. ¿Cómo distinguirías una transformación técnicamente factible en principio de una transformación realmente accesible en las condiciones del sistema?
3. ¿Podría cambiar profundamente el espacio accesible sin variar el número total de transformaciones? Construye un ejemplo.
4. ¿Qué información necesitarías para determinar si una transformación estaba accesible antes de que se realizara?
5. ¿Qué errores cometerías si utilizaras los resultados observados para definir retrospectivamente la accesibilidad?
6. ¿Qué evidencia adicional sería necesaria para afirmar que un cambio en el espacio accesible contribuyó a crear valor?

### Ejercicio de aplicación: comparar el espacio accesible de una red de suministro

**Situación ficticia.** Considera cinco transformaciones candidatas: A) aislar un tramo dañado; B) desviar el caudal por una ruta alternativa; C) conectar con la red de un municipio vecino; D) instalar una bomba móvil; E) utilizar un depósito de emergencia.

Evalúa dos momentos:

| Transformación | Momento inicial \(t_0\) | Momento posterior \(t_1\) |
|---|---|---|
| A. Aislar el tramo | Válvulas operativas y personal autorizado disponible | Se mantienen las condiciones |
| B. Desviar el caudal | Válvulas operativas y capacidad verificada | Falla el actuador de una válvula crítica |
| C. Conectar con la red vecina | No existe conexión física | No existe conexión física |
| D. Instalar bomba móvil | No se ha confirmado la disponibilidad de bomba ni de personal habilitado | La bomba ha llegado y hay personal habilitado y autorizado |
| E. Usar el depósito | Depósito aislado por mantenimiento | Continúa aislado por mantenimiento |


![Esquema de rutas principal y alternativa, válvulas, red vecina sin conexión, bomba móvil y depósito aislado; anotaciones de condiciones en t₀ y t₁.](../../../assets/diagrams/TV-DIA-078/source/water-network-accessibility-exercise.es.svg)

*Figura 3.12. Escenario de la red de suministro.*

Para este ejercicio, supone que las condiciones enumeradas son suficientes y que las restantes condiciones relevantes se mantienen satisfechas. En una evaluación real habría que verificar esta hipótesis.

Realiza estas tareas:

1. Delimita el universo candidato y explica por qué las alternativas no son automáticamente accesibles.
2. Especifica para cada alternativa las condiciones necesarias para considerarla accesible, con independencia de su ejecución o resultado.
3. Clasifica cada transformación como accesible, no accesible o indeterminada en ambos momentos, distinguiendo condición y evidencia.
4. Identifica las transformaciones persistentes, incorporadas y retiradas. Compara la cardinalidad y explica por qué no describe por sí sola la reconfiguración.
5. Delimita qué puede afirmarse y qué información falta. Explica por qué la accesibilidad no demuestra selección, ejecución, cambio de trayectoria ni creación de valor.

El escenario es ficticio y sirve únicamente para practicar el criterio analítico; no representa una evaluación real ni una estimación empírica.

### Resolución razonada del ejercicio

El universo candidato es {A, B, C, D, E}. Para este ejercicio se supone que las condiciones enumeradas son suficientes y que las restantes condiciones relevantes se mantienen satisfechas. En una evaluación real habría que verificar esa hipótesis.

| Transformación | Evaluación en t₀ | Evaluación en t₁ | Justificación |
|---|---|---|---|
| A | Accesible | Accesible | Válvulas y autorización disponibles |
| B | Accesible | No accesible | Falla un actuador necesario |
| C | No accesible | No accesible | Falta la conexión física |
| D | Indeterminada | Accesible | La disponibilidad inicial no está acreditada; después se confirma |
| E | No accesible | No accesible | El depósito permanece aislado |

A persiste y B se retira. D está acreditada como accesible en el segundo momento, pero no puede afirmarse que se haya incorporado realmente sin resolver su condición inicial. Los conjuntos compatibles con la evidencia inicial son {A, B} y {A, B, D}; el posterior es {A, D}. En el primer caso, \(P_t=1\), \(G_t=1\), \(Q_t=1\), \(R_t=2\) y \(D_t=0\); en el segundo, \(P_t=2\), \(G_t=0\), \(Q_t=1\), \(R_t=1\) y \(D_t=-1\). La cardinalidad inicial es, por tanto, 2 o 3, no necesariamente 2.

Este ejemplo muestra por qué la falta de evidencia no equivale a inaccesibilidad y por qué una comparación de conjuntos exige declarar la incertidumbre. No sabemos qué alternativa se seleccionó, si se ejecutó correctamente, cómo evolucionó el suministro ni qué valor produjo.

### Autoevaluación del aprendizaje

Comprueba si puedes justificar cada afirmación sin consultar la resolución:

1. Delimito el universo candidato sin confundirlo con el conjunto accesible.
2. Explicito el criterio de accesibilidad y sus condiciones.
3. Distingo la condición de accesibilidad de la evidencia y justifico los casos indeterminados.
4. Comparo incorporaciones, retiradas y persistencias, declarando incertidumbre y límites de la cardinalidad.
5. Explico por qué la accesibilidad no demuestra selección, ejecución, trayectoria, resultado ni valor.

Si algún criterio no se cumple, vuelve al apartado correspondiente y revisa tu razonamiento.

### Transición al siguiente capítulo

El espacio accesible depende de condiciones, recursos, relaciones y restricciones. El siguiente capítulo examina esos elementos con mayor detalle y muestra cómo interactúan para habilitar o limitar las transformaciones de un sistema.

## Referencias y lecturas adicionales

- [Field, E., & Pande, R. *Evaluating the economic impacts of rural banking: experimental evidence from southern India*](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-001). 3ie Impact Evaluation Report 85. https://doi.org/10.23846/OW3IE85
- [McIntosh, C., Alegría, T., Ordóñez, G., & Zenteno, R. (2018). The Neighborhood Impacts of Local Infrastructure Investment: Evidence from Urban Mexico](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-002). *American Economic Journal: Applied Economics, 10*(3), 263–286. https://doi.org/10.1257/app.20160429
- [Gonzalez-Navarro, M., & Quintana-Domeque, C. (2016). Paving Streets for the Poor: Experimental Analysis of Infrastructure Effects](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-003). *The Review of Economics and Statistics, 98*(2), 254–267. https://doi.org/10.1162/REST_a_00553. Replication data: https://doi.org/10.7910/DVN/6TC8RO
- [Figshare. *Full dataset*](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-006) [conjunto de datos histórico del ecosistema de paquetes de Rust]. https://springernature.figshare.com/articles/dataset/Full_dataset/21345990. Licencia declarada: CC0.

Los análisis computacionales propios de TGCV citados en este capítulo se documentan mediante notas de investigación complementarias que describen sus fuentes, métodos, resultados y límites. Estas notas son documentación de investigación del proyecto y no deben confundirse con publicaciones externas independientes.
