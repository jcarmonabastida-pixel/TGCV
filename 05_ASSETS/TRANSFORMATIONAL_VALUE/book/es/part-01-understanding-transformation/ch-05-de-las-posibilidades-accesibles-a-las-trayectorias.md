---
content_id: TV-CH-05
language_pair_id: TV-CH-05
title: "De las posibilidades accesibles a las trayectorias"
language: es
content_type: chapter
status: approved
version: 1.2
created: 2026-12-08
updated: 2026-12-10
authors: []
reviewers: []
summary: "Examina cómo las transformaciones accesibles se relacionan con las secuencias admisibles y la evolución efectiva del sistema."
part: TV-P1
chapter: TV-CH-05
parent_id: TV-P1-OV
concepts:
  - TV-TERM-001
  - TV-TERM-020
  - TV-TERM-021
  - TV-TERM-022
  - TV-TERM-024
prerequisites:
  - TV-CH-04
related:
  - TV-TERM-009
  - TV-CH-06
  - TV-TERM-025
  - TV-TERM-026
  - TV-TERM-027
references:
  - TV-REF-007
  - TV-REF-016
  - TV-REF-017
  - TV-REF-018
  - TV-REF-019
source_assets:
  - 01_CORE/architecture/TGCV_CORE_v_current.md
  - 05_ASSETS/TRANSFORMATIONAL_VALUE/metadata/reviews/TV_CH_05_DIDACTIC_DESIGN_v0.1.md
  - 05_ASSETS/TRANSFORMATIONAL_VALUE/metadata/reviews/TV_CH_05_SECTION_SOURCE_MAP_v0.1.md
---

# Capítulo 5 — De las posibilidades accesibles a las trayectorias

## Objetivos de aprendizaje

Al finalizar el capítulo, el lector debería ser capaz de:

1. **Distinguir** entre las transformaciones accesibles, las seleccionadas y las efectivamente realizadas.
2. **Analizar** la alcanzabilidad de estados mediante secuencias admisibles de transformaciones, bajo condiciones y horizontes de análisis especificados.
3. **Interpretar** la ramificación, la convergencia, la dependencia de la trayectoria y la reversibilidad en la evolución de un sistema.
4. **Analizar** cómo el tiempo, las demoras, las interrupciones y las alternativas de sustitución pueden modificar las posibilidades de continuar una trayectoria.
5. **Comprender** cómo las transformaciones realizadas, los mecanismos de realimentación y la adaptación pueden reconfigurar las posibilidades futuras del sistema.
6. **Distinguir** entre trayectorias admisibles, previstas, realizadas y observadas, e interpretar las diferencias entre ellas.
7. **Reconocer** los límites de la información disponible y de las inferencias explicativas, predictivas y causales sobre las posibilidades y las trayectorias de un sistema.

## Introducción

En los capítulos anteriores hemos estudiado qué transformaciones están al alcance de un sistema y cómo las condiciones, relaciones y restricciones pueden modificar esas posibilidades. Ahora nos interesa comprender cómo puede evolucionar el sistema a partir de ellas.

Conocer las posibilidades disponibles en un momento determinado no basta para saber qué sucederá después. Algunas pueden no utilizarse; otras pueden dejar de estar disponibles antes de realizarse. A su vez, una transformación realizada puede modificar las condiciones bajo las cuales se evaluarán las siguientes.

El análisis debe incorporar, por tanto, la sucesión de estados y transformaciones, las condiciones que permiten continuar una secuencia y el tiempo del que se dispone. También debe distinguir las posibilidades de evolución de lo que efectivamente ocurre y de aquello que podemos conocer mediante la observación.

Este capítulo desarrolla esas distinciones y prepara el análisis posterior de los resultados y del valor.

## 5.1 Posibilidades, elecciones y transiciones efectivas

### De las posibilidades a las elecciones

El [espacio de transformaciones accesibles](../../../glossary/es/espacio-de-transformaciones-accesibles.md) permite analizar qué transformaciones están al alcance de un sistema bajo determinadas condiciones. No describe necesariamente las transformaciones que se realizarán.

Cuando existe una decisión deliberada, pueden considerarse varias [transformaciones accesibles](../../../glossary/es/transformacion-accesible.md) y seleccionarse una de ellas atendiendo a los objetivos, las prioridades o los criterios de decisión aplicables. La selección expresa una elección; no modifica necesariamente por sí sola las posibilidades disponibles.

Retomemos el ejemplo de la inspección remota de una tubería del capítulo anterior. Supongamos que, bajo las condiciones consideradas, las imágenes obtenidas durante la inspección pueden transferirse a una plataforma remota o almacenarse localmente para su recuperación posterior. Ambas alternativas cumplen los requisitos establecidos para el tratamiento de las imágenes. El equipo responsable puede elegir la primera sin que la segunda deje de ser accesible.

### De la elección a la realización

Seleccionar una transformación no garantiza que llegue a realizarse. Entre la elección y la ejecución pueden cambiar las condiciones que permitían considerarla accesible. También puede iniciarse un intento que no produzca el cambio previsto.

En el ejemplo de la tubería, si se interrumpen las comunicaciones antes de iniciar la transferencia remota, será necesario comprobar si la alternativa seleccionada sigue siendo accesible. Si la transferencia requiere ese servicio y no existe otro canal compatible, ya no podrá realizarse mediante el procedimiento previsto mientras persista esa condición.

El almacenamiento local podría permitir continuar, siempre que las imágenes estén disponibles y se mantengan las condiciones necesarias para almacenarlas y recuperarlas. La existencia de esa alternativa en la evaluación inicial no exime de comprobar su accesibilidad en la nueva situación.

Conviene distinguir, por tanto, qué transformación estaba al alcance del sistema, cuál se seleccionó, cuál se intentó realizar y qué cambio se produjo efectivamente. Estas distinciones ayudan a analizar lo ocurrido, pero no constituyen una secuencia obligatoria de etapas.

| Transformación | Pregunta de análisis |
|---|---|
| Accesible | ¿Puede realizarse bajo las condiciones consideradas? |
| Seleccionada | ¿Se ha elegido realizarla? |
| Intentada | ¿Se ha emprendido su realización? |
| Realizada | ¿Se ha producido efectivamente el cambio correspondiente? |

### Transiciones deliberadas y no deliberadas

No todos los cambios que experimenta un sistema responden a una elección consciente. Algunos se producen mediante mecanismos automáticos; otros son cambios no previstos o no deseados.

Por ejemplo, una caída de presión podría activar automáticamente un mecanismo de protección de la instalación, si se cumplen sus condiciones de activación. Esta respuesta constituye un cambio distinto de la inspección y no requiere una nueva decisión humana en el momento de producirse.

El análisis de la evolución del sistema debe tener en cuenta estas posibilidades sin atribuir intenciones a todos sus cambios. Asimismo, obtener información sobre la tubería modifica el estado de información disponible, pero no implica que haya cambiado su condición física.

### Lo que podemos inferir de una transición

Una [transición](../../../glossary/es/transicion.md) relaciona dos [estados del sistema](../../../glossary/es/estado-del-sistema.md). Observar el estado posterior no permite reconstruir automáticamente todas las posibilidades que existían antes del cambio ni identificar el mecanismo que lo produjo.

Si sabemos que las imágenes de la tubería están disponibles para su análisis, ese dato no establece por sí solo si se transfirieron mediante la plataforma remota o se recuperaron de un almacenamiento local. Tampoco indica si ambas alternativas estaban disponibles cuando se tomó la decisión.

Para comprender la evolución del sistema será necesario considerar las transformaciones que podían realizarse en cada situación, las que efectivamente se realizaron y las condiciones bajo las cuales se sucedieron. En el siguiente apartado examinaremos cómo analizar esas secuencias.

## 5.2 Secuencias de transformaciones y trayectorias

### De las transformaciones individuales a las secuencias

Una transformación accesible desde un estado puede conducir a otro estado en el que las posibilidades disponibles sean diferentes. Por ello, para analizar una secuencia no basta con identificar las transformaciones accesibles al comienzo: es necesario evaluar cada paso en la situación en la que podría realizarse.

En el ejemplo de la tubería, preparar el equipo, obtener imágenes, transferirlas o recuperarlas y analizarlas son operaciones cuya realización puede requerir condiciones diferentes. Disponer del equipo al inicio no garantiza que las imágenes puedan transferirse después. La secuencia será admisible si cada transformación puede realizarse desde el estado correspondiente, respetando las condiciones, las reglas de transición y los límites temporales considerados.

La planificación discreta ofrece una representación formal útil para comprender esta distinción. [LaValle (2006, sección 2.1.1)](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-017) describe acciones aplicables en función del estado y reglas que determinan el estado resultante de su aplicación. Este modelo sirve aquí como recurso explicativo, no como una descripción universal de los sistemas.

### La alcanzabilidad de estados

> **[Alcanzabilidad](../../../glossary/es/alcanzabilidad.md)**
>
> Propiedad de un estado o configuración de poder alcanzarse desde un estado inicial mediante una secuencia admisible de transformaciones, bajo las condiciones, reglas de transición y horizonte de análisis especificados.

Mientras que la accesibilidad se refiere a una transformación evaluada en una situación determinada, la alcanzabilidad se refiere a un estado al que puede llegarse. Un estado puede ser alcanzable aunque no exista una transformación directa que conduzca a él desde el estado inicial.

![Desde S₀ parten dos ramas: S₁ y S₂, seguidas de S₃ y S₄ respectivamente; ambas llegan a S₅. Los cinco estados posteriores están sombreados.](../../../assets/diagrams/TV-DIA-003/source/admissible-sequences-reachability.es.svg)

*Figura 5.1. Secuencias admisibles y estados alcanzables.* Las flechas representan transiciones admisibles bajo reglas deterministas y condiciones estipuladas. El horizonte es de hasta tres transiciones. Se sombrean los estados alcanzables mediante una o más transiciones, excluyendo S₀ por convención de esta figura. Las flechas no representan necesariamente cambios realizados ni demuestran causalidad.

S₅ no puede alcanzarse mediante una única transición desde S₀, pero es alcanzable mediante cualquiera de las dos secuencias de tres transiciones representadas. Si el horizonte se redujera a dos transiciones, S₅ dejaría de ser alcanzable dentro de ese horizonte y modelo.

En la figura 5.1, las transiciones disponibles desde S₀ solo permiten llegar directamente a S₁ o S₂. Para determinar si S₅ es alcanzable debemos examinar también las posibilidades desde esos estados intermedios y desde S₃ o S₄. La accesibilidad inmediata no describe por sí sola el conjunto de estados alcanzables mediante varios pasos: este depende de las condiciones y reglas aplicables en cada estado y del horizonte elegido.

### Las trayectorias del sistema

> **[Trayectoria](../../../glossary/es/trayectoria.md)**
>
> Sucesión temporal de estados del sistema y de las transiciones que los conectan, dentro de un alcance de análisis determinado.

En la figura anterior, S₀ → S₁ → S₃ → S₅ y S₀ → S₂ → S₄ → S₅ representan dos trayectorias admisibles. Ambas alcanzan el mismo estado representado, pero recorren estados intermedios diferentes. La alcanzabilidad permite examinar si existe una secuencia admisible hacia un estado; el análisis de trayectorias permite examinar cómo se suceden los estados y las transiciones.

Una trayectoria admisible no es necesariamente la prevista ni la efectivamente realizada. En la inspección, dos procedimientos de tratamiento de imágenes podrían conducir a información diagnóstica que satisface los mismos requisitos. Ello no implica que tengan la misma duración, coste o consecuencias, ni que se haya modificado físicamente la tubería.

### Cambios en las posibilidades accesibles y en los estados alcanzables

Incorporar una transformación accesible puede ampliar los estados alcanzables, pero no necesariamente lo hace. Consideremos dos configuraciones de un modelo sencillo con los mismos estados A y B.

![En la primera configuración, τ₁ conecta A con B; en la segunda, τ₁ y τ₂ conectan A con B. En ambas, B es el único estado alcanzable mediante al menos un paso.](../../../assets/diagrams/TV-DIA-004/source/alternatives-same-reachable-states.es.svg)

*Figura 5.2. Más alternativas accesibles, mismos estados alcanzables.* Se mantienen los estados representados, las reglas de las transformaciones existentes, las condiciones restantes y el horizonte de una transición. La nueva alternativa τ₂ conduce al mismo estado B que τ₁.

En la segunda configuración existen dos transformaciones accesibles desde A en lugar de una, pero el conjunto de estados alcanzables mediante una transición sigue siendo {B}. Si las posibilidades posteriores desde B permanecen iguales, tampoco se amplía por ese solo cambio el conjunto alcanzable en horizontes mayores.

En la inspección, un canal adicional de transferencia podría permitir obtener la misma información diagnóstica que el canal existente. Aunque no amplíe los estados alcanzables en la representación elegida, podría reducir una dependencia o aportar una alternativa ante una interrupción. Estas posibles ventajas deben analizarse por separado; no se deducen únicamente del número de transformaciones accesibles.

El siguiente apartado examina cómo las trayectorias pueden ramificarse, converger y condicionar las posibilidades posteriores.

## 5.3 Ramificación, convergencia, dependencia de la trayectoria y reversibilidad

### Ramificación y convergencia

Desde un mismo estado pueden existir varias continuaciones admisibles. La realización de una u otra transformación puede conducir a estados intermedios diferentes y modificar las posibilidades disponibles en los pasos siguientes. Esta ramificación permite examinar alternativas de evolución, sin suponer que todas se realizarán ni asignarles probabilidades que no conocemos.

También puede ocurrir que secuencias diferentes conduzcan a un mismo estado representado. Hablamos entonces de convergencia respecto a las variables y al nivel de detalle elegidos para describir ese estado.

![Desde A se puede pasar a B o C; ambas ramas conducen a D.](../../../assets/diagrams/TV-DIA-005/source/branching-convergence.es.svg)

*Figura 5.3. Ramificación y convergencia.* Bajo condiciones y reglas deterministas estipuladas, las dos secuencias A → B → D y A → C → D son admisibles en un horizonte de dos transiciones. D representa el mismo estado según las variables seleccionadas. Las flechas no demuestran que las secuencias hayan ocurrido.

La convergencia no implica que ambas secuencias hayan requerido los mismos recursos, consumido el mismo tiempo o producido las mismas consecuencias. Si alguna de esas diferencias es relevante para la pregunta de análisis, deberá incorporarse a la descripción del sistema.

Si dos recorridos convergen según las variables seleccionadas, pero dejan capacidades, recursos o compromisos diferentes que afectan a las posibilidades posteriores, puede ser necesario enriquecer la representación del estado para distinguir esas condiciones. La convergencia depende de la representación elegida y no equivale a recuperar todas las condiciones anteriores.

### Dependencia de la trayectoria

La historia de un sistema puede ser relevante para comprender sus posibilidades actuales. No basta, sin embargo, con observar que dos acontecimientos se han sucedido o que dos sistemas han seguido recorridos distintos. Es necesario examinar qué efectos de esos recorridos persisten y cómo condicionan las posibilidades posteriores.

> **[Dependencia de la trayectoria](../../../glossary/es/dependencia-de-la-trayectoria.md)**
>
> Propiedad por la cual acontecimientos o secuencias anteriores condicionan las posibilidades posteriores mediante efectos persistentes sobre los estados o las condiciones relevantes del sistema.

En el estudio de la adopción tecnológica, [Arthur (1989)](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-018) analiza mecanismos de rendimientos crecientes mediante los cuales la experiencia acumulada puede reforzar determinadas alternativas. [Pierson (2000)](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-019) examina estos mecanismos en el análisis político y distingue concepciones más amplias y más restringidas de dependencia de la trayectoria.

Estos trabajos ilustran mecanismos particulares. La definición utilizada aquí no exige rendimientos crecientes ni que el sistema quede bloqueado permanentemente en una configuración.

Retomemos la inspección de la tubería. Supongamos que dos procedimientos producen información diagnóstica equivalente. En uno de ellos, el equipo desarrolla y conserva la capacidad de procesar imágenes localmente. En el otro, se establece una relación de servicio con una plataforma remota, sin adquirir esa capacidad local. Supongamos además que las capacidades y los compromisos adquiridos persisten hasta la siguiente inspección y que, en ese momento, cada procedimiento solo dispone de su correspondiente modalidad de procesamiento.

![A se ramifica en B y C, que conducen respectivamente a D₁ con capacidad local y D₂ con servicio remoto; las alternativas posteriores de procesamiento difieren.](../../../assets/diagrams/TV-DIA-006/source/path-dependence.es.svg)

*Figura 5.4. Dependencia de la trayectoria mediante condiciones persistentes.* En un modelo ilustrativo con dos transiciones admisibles por recorrido, D₁ y D₂ contienen información diagnóstica equivalente, pero difieren en las condiciones de procesamiento que se conservan. Se estipula que τL, procesamiento local, es accesible en D₁ y no en D₂, y que τR, procesamiento remoto, es accesible en D₂ y no en D₁. Las demás condiciones necesarias se consideran satisfechas. Las flechas no constituyen evidencia causal.

La diferencia en las posibilidades posteriores se explica, dentro del ejemplo, por la persistencia de capacidades y relaciones adquiridas en los recorridos anteriores. No se deduce únicamente de que los recorridos sean diferentes. En un sistema real habría que comprobar esas condiciones, su persistencia y las alternativas disponibles bajo recorridos distintos.

### Reversibilidad

Una transformación puede ser reversible respecto a determinadas propiedades del sistema si existe una secuencia admisible que permite recuperar sus valores anteriores dentro del horizonte considerado. Esta posibilidad debe evaluarse desde el estado resultante, no suponerse a partir de la accesibilidad de la transformación inicial.

Recuperar una configuración observable tampoco garantiza recuperar todas las condiciones anteriores. Por ejemplo, volver a utilizar una plataforma remota después de haber adoptado un procedimiento local podría requerir restablecer el servicio, recuperar conocimientos o renovar autorizaciones. Si estas condiciones no se cumplen, el retorno previsto puede no ser admisible en el horizonte considerado.

La dependencia de la trayectoria y la reversibilidad son cuestiones distintas. Los efectos persistentes de una decisión pueden condicionar las posibilidades posteriores sin impedir que se recupere una configuración anterior. Asimismo, la imposibilidad de recuperar una propiedad dentro de un horizonte no demuestra que exista un bloqueo permanente.

### Integración del ejemplo

Los procedimientos de inspección permiten distinguir tres preguntas: si distintas secuencias pueden producir información diagnóstica equivalente; si las capacidades y relaciones adquiridas condicionan las inspecciones futuras; y si es posible recuperar un procedimiento anterior bajo las condiciones actuales.

Responder a una de ellas no resuelve automáticamente las otras. En particular, la equivalencia de la información obtenida no demuestra equivalencia de las posibilidades futuras, ni permite concluir cuál de los procedimientos construye más valor.

En el siguiente apartado incorporaremos el tiempo, las demoras y las ventanas de oportunidad al análisis de las secuencias.

## 5.4 Tiempo, demoras, secuenciación y ventanas de oportunidad

### El tiempo como condición de accesibilidad

Las condiciones que permiten realizar una transformación pueden variar con el tiempo. Un recurso puede estar disponible únicamente durante un intervalo, una autorización puede caducar o una condición necesaria puede desaparecer antes de completar una operación.

Por tanto, al examinar una secuencia no basta con comprobar que sus transformaciones son accesibles en algún momento. Es necesario comprobar que las condiciones pertinentes se satisfacen cuando cada transformación las requiere, durante el tiempo necesario y dentro del horizonte de análisis.

### Duración y demora

La duración de una operación es el tiempo que transcurre entre su inicio y su finalización. Una demora, en cambio, puede desplazar su inicio o retrasar la disponibilidad de un resultado respecto al momento previsto. Una espera programada no constituye necesariamente una demora.

Durante una espera, el sistema puede seguir evolucionando. [Meadows (2008, pp. 38–39)](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-007) ilustra esta cuestión mediante sistemas en los que las existencias continúan cambiando mientras se espera una respuesta, como ocurre con un inventario pendiente de reposición.

Una demora no tiene por qué modificar la duración de las operaciones posteriores para alterar su admisibilidad. Puede bastar con que desplace su ejecución a un momento en que ya no se satisfacen las condiciones necesarias.

### Secuenciación y concurrencia

Algunas operaciones requieren que otras hayan finalizado previamente. Otras pueden desarrollarse de forma simultánea o parcialmente solapada, siempre que sus requisitos y efectos sean compatibles. Por ejemplo, la preparación de un equipo y la revisión de documentación podrían realizarse en paralelo si no compiten por recursos indispensables.

En planificación temporal, [Fox y Long (2003, apartado 5.1)](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-016) distinguen las condiciones exigidas en los extremos temporales de una acción de aquellas que deben mantenerse durante su desarrollo. También establecen restricciones de compatibilidad para acciones concurrentes en PDDL2.1 (Planning Domain Definition Language, lenguaje de definición de dominios de planificación). Esta formulación ilustra la importancia de especificar cuándo deben cumplirse las condiciones; no constituye una regla universal de TGCV.

### Ventanas de oportunidad

Una ventana de oportunidad es, en este contexto, un intervalo durante el cual se satisfacen determinadas condiciones temporales necesarias para una transformación. Según los requisitos, puede ser suficiente iniciar la operación dentro del intervalo o puede ser necesario completarla íntegramente en él.

Retomemos la inspección de la tubería. Supongamos que existe una ventana de mantenimiento entre las horas 3 y 5, medidas desde un origen temporal común. La operación de inspección requiere dos horas ininterrumpidas dentro de esa ventana. La preparación dura dos horas y, una vez completada, debe transcurrir una hora de espera antes de iniciar la inspección. Las demás condiciones necesarias se consideran satisfechas.

![Dos líneas temporales: A realiza la preparación entre 0 y 2, espera entre 2 y 3 e inspecciona entre 3 y 5; B propone las mismas operaciones una hora más tarde, por lo que la inspección excede la ventana.](../../../assets/diagrams/TV-DIA-007/source/sequences-time-windows.es.svg)

*Figura 5.5. Secuencias y ventanas de oportunidad.* La secuencia A satisface el requisito temporal. La secuencia B, propuesta con una demora inicial de una hora, no lo satisface: la inspección prevista entre las horas 4 y 6 excede el intervalo permitido. B no representa una trayectoria realizada. Los tiempos son hipotéticos.

Las operaciones y sus duraciones son iguales en ambas secuencias. Lo que cambia es su ubicación temporal respecto a la ventana de mantenimiento. En B, la inspección no es admisible en el momento previsto bajo las condiciones estipuladas.

Esto no significa que la inspección sea imposible de forma permanente. Una nueva ventana o un procedimiento alternativo que satisfaga los requisitos podría permitirla posteriormente. Para determinar si el estado objetivo es alcanzable habría que examinar esas alternativas y el horizonte considerado.

Completar la inspección tampoco equivale por sí solo a obtener información diagnóstica que satisfaga los requisitos, ni demuestra que se haya construido valor.

En el siguiente apartado analizaremos cómo las interrupciones y las alternativas de sustitución pueden modificar las posibilidades de continuar una secuencia.

## 5.5 Interrupción, sustitución y pérdida de posibilidades

### Interrupción de una secuencia

Una secuencia admisible puede dejar de serlo si cambian las condiciones necesarias para realizar alguna de sus transformaciones. La pérdida de un recurso, la indisponibilidad de un servicio o una nueva restricción pueden impedir continuar por el recorrido previsto.

La interrupción no implica necesariamente que las transformaciones ya realizadas deban repetirse. Para examinar cómo continuar, es necesario partir del estado en el que se encuentra el sistema y comprobar las condiciones que se mantienen y las que han cambiado.

### Sustitución y continuidad

Una alternativa de sustitución permite continuar hacia un estado objetivo mediante una transformación o una secuencia diferente. No basta con identificar una operación que cumpla una función parecida: debe comprobarse que es accesible desde el estado actual y que sus resultados permiten satisfacer los requisitos de las operaciones posteriores.

Retomemos la inspección de la tubería. Supongamos que, después de adquirir las imágenes, se interrumpe el servicio de comunicaciones necesario para transferirlas a una plataforma remota. Si las imágenes siguen disponibles, existe almacenamiento local compatible y es posible recuperarlas y analizarlas dentro del plazo establecido, puede haber una secuencia alternativa que permita obtener la información diagnóstica requerida.

La sustitución no exige que ambos procedimientos sean equivalentes en duración, coste o recursos utilizados. Su admisibilidad y sus consecuencias deben evaluarse por separado.

### Pérdida de accesibilidad y pérdida de alcanzabilidad

La pérdida de una transformación accesible reduce las alternativas disponibles en el estado considerado si las demás posibilidades permanecen iguales. Sin embargo, un estado objetivo puede seguir siendo alcanzable mediante otra secuencia admisible.

![Tres grafos comparan dos recorridos desde A hasta D, la pérdida de uno de ellos y la pérdida de ambos.](../../../assets/diagrams/TV-DIA-008/source/disruption-substitution-reachability.es.svg)

*Figura 5.6. Interrupción, sustitución y alcanzabilidad.* Los tres grafos representan evaluaciones alternativas desde A, con reglas de transición deterministas estipuladas y un horizonte de dos transiciones. Inicialmente, D es alcanzable por A → B → D y A → C → D. Si deja de ser accesible la transformación de A a B, D sigue siendo alcanzable por C. Si también deja de ser accesible la transformación de A a C, D deja de ser alcanzable desde A en este modelo. Los trazos cruzados indican transformaciones que han perdido accesibilidad; los estados grises no son alcanzables desde A. Las transiciones posteriores representadas en gris conservan su admisibilidad condicionada a encontrarse en su estado de origen. No se representan trayectorias realizadas.

En el ejemplo de la tubería, la interrupción de las comunicaciones no impide necesariamente obtener la información diagnóstica. Si tampoco existe una alternativa local admisible, y no hay otros recorridos dentro del modelo y del horizonte especificados, el estado objetivo deja de ser alcanzable bajo esas condiciones.

No haber identificado una alternativa no equivale a haber demostrado que no existe. Esta distinción es importante cuando la descripción del sistema o el conocimiento de sus condiciones son incompletos.

### Recuperación de posibilidades

Restablecer un servicio o incorporar un recurso puede recuperar una posibilidad perdida o habilitar una alternativa diferente. Para determinar si esto permite alcanzar el estado objetivo, deben evaluarse nuevamente las condiciones, el estado actual y el tiempo restante. El restablecimiento de las comunicaciones, por ejemplo, no garantiza que las imágenes sigan disponibles ni que pueda completarse su análisis dentro del plazo.

La recuperación de una posibilidad tampoco demuestra por sí sola que se haya mejorado el resultado o construido valor.

En el siguiente apartado examinaremos cómo las propias transformaciones realizadas pueden modificar las condiciones de las que dependen las posibilidades posteriores.

## 5.6 Realimentación, adaptación y cambio de trayectoria

### La reconfiguración de las posibilidades accesibles

Hasta ahora hemos examinado cómo los cambios en las condiciones pueden alterar la admisibilidad de una secuencia. Las propias transformaciones realizadas también pueden modificar los estados y las condiciones relevantes para evaluar las posibilidades posteriores.

La adquisición de conocimientos, la utilización de recursos o el establecimiento de nuevas relaciones pueden habilitar algunas transformaciones y dejar otras fuera del espacio accesible. No es necesario que aumente o disminuya el número total de posibilidades para que cambie su composición.

![Dos estados con sus condiciones y conjuntos accesibles de cuatro elementos, antes y después de realizar τ₁; τ₃ desaparece y τ₅ se incorpora.](../../../assets/diagrams/TV-DIA-009/source/accessible-space-reconfiguration.es.svg)

*Figura 5.7. Reconfiguración del espacio de transformaciones accesibles.* Se comparan dos evaluaciones bajo las condiciones estipuladas para cada estado. Tras realizar τ₁, el conjunto pasa de {τ₁, τ₂, τ₃, τ₄} a {τ₁, τ₂, τ₄, τ₅}. Se supone que τ₁ es repetible y sigue siendo accesible. Las líneas verticales relacionan cada evaluación con su estado y condiciones; la flecha horizontal representa una transformación realizada, no una demostración de que esta haya causado todas las diferencias observadas.

La comparación permite identificar qué posibilidades se mantienen, cuáles se pierden y cuáles aparecen. Explicar por qué se han producido esos cambios requiere examinar los mecanismos y otras modificaciones de las condiciones que hayan podido intervenir.

En la figura 5.7 se conservan tres transformaciones, se pierde τ₃ y se incorpora τ₅. El número de elementos sigue siendo cuatro, pero la composición del espacio cambia. Por ello, comparar únicamente cantidades puede ocultar cambios relevantes en las secuencias admisibles o en sus consecuencias. Para valorar esos cambios se necesitan criterios y evidencias adicionales.

### Realimentación

Como vimos en el capítulo 1, un [bucle de realimentación](../../../glossary/es/bucle-de-realimentacion.md) implica una cadena de influencias que retorna a una variable del sistema. No todo cambio de condiciones después de una transformación constituye un bucle de realimentación.

Retomemos la inspección de la tubería. Supongamos que el análisis de imágenes proporciona información que indica un posible defecto. Bajo un procedimiento que exige investigar esas indicaciones, una inspección dirigida a una zona concreta puede pasar a ser admisible mientras se suspende la inspección rutinaria.

Si la decisión sobre qué inspeccionar determina la información que se obtiene y esa información interviene a su vez en las decisiones posteriores de inspección, existe un mecanismo de realimentación. Para identificarlo es necesario especificar ese recorrido de influencias, no limitarse a observar una sucesión de cambios.

La indicación de un posible defecto no equivale a confirmar su existencia ni a modificar físicamente la tubería.

### Adaptación del sistema

Un sistema puede modificar su funcionamiento, sus capacidades o sus relaciones en respuesta a cambios internos o del entorno. En este apartado utilizamos adaptación para describir esos ajustes, sin presuponer que sean deliberados, eficaces o beneficiosos.

En el ejemplo, modificar el procedimiento de inspección ante nueva información puede constituir una adaptación. Sin embargo, la nueva modalidad puede requerir recursos adicionales, restringir otras operaciones o introducir nuevas dependencias. Por ello, la adaptación no implica necesariamente una ampliación del espacio accesible ni una mejora de los resultados.

### Posibilidades de evolución y trayectorias

Cuando cambia el espacio de transformaciones accesibles, es necesario reevaluar las secuencias admisibles desde el estado actual y los estados que pueden alcanzarse dentro del horizonte considerado.

Una nueva posibilidad puede habilitar un recorrido antes inadmisible, pero también puede ofrecer una alternativa para alcanzar un estado que ya era alcanzable. La pérdida de una posibilidad puede eliminar un recorrido sin impedir alcanzar su estado objetivo por otros medios.

Estas modificaciones tampoco determinan por sí solas la trayectoria que se realizará. Es necesario distinguir las posibilidades disponibles de las transformaciones que efectivamente ocurren y de los resultados que producen.

En el siguiente apartado examinaremos esta distinción comparando las trayectorias admisibles, previstas, realizadas y observadas.

## 5.7 Trayectorias previstas frente a trayectorias observadas

### Cuatro perspectivas sobre las trayectorias

Para analizar la evolución de un sistema conviene distinguir cuatro perspectivas sobre sus trayectorias:

- **Admisibles:** las que pueden seguirse mediante secuencias de transformaciones que satisfacen las condiciones y reglas de transición dentro del horizonte considerado.
- **Previstas:** las que se pretende seguir, de acuerdo con un plan o una decisión.
- **Realizadas:** las que el sistema ha seguido efectivamente.
- **Observadas:** las representaciones de las trayectorias realizadas que podemos construir a partir de las observaciones y registros disponibles.

Estas perspectivas no constituyen cuatro etapas que deban sucederse necesariamente. Una trayectoria prevista puede no ser admisible, una trayectoria realizada puede no haber sido prevista y una observación puede ser incompleta o inexacta.

### De las posibilidades a la trayectoria realizada

Conocer las transformaciones accesibles y las secuencias admisibles permite delimitar posibilidades de evolución, pero no determina por sí solo cuál de ellas se realizará. Las decisiones, las reglas de selección y los cambios de condiciones durante la ejecución pueden influir en el recorrido efectivo.

![Tres grafos muestran dos recorridos admisibles desde A hasta F, el recorrido superior previsto y el inferior observado.](../../../assets/diagrams/TV-DIA-010/source/trajectory-perspectives.es.svg)

*Figura 5.8. Perspectivas sobre las trayectorias.* Bajo las reglas de transición deterministas y las condiciones estipuladas, con un horizonte de tres transiciones, ambos recorridos son admisibles. Se prevé A → B → D → F, pero se observa A → C → E → F. Solo para esta ilustración se supone que los registros son completos y exactos, por lo que la trayectoria observada coincide con la realizada. Los recorridos grises son alternativas del modelo, no posibilidades deducidas de la observación.

### Desviaciones respecto a lo previsto

Retomemos la inspección de la tubería. Supongamos que el procedimiento previsto comprende la adquisición de imágenes, su transferencia a una plataforma remota, su recepción y su análisis. Sin embargo, después de adquirirlas se interrumpe el servicio de comunicaciones.

Si se satisfacen las condiciones necesarias para almacenar las imágenes localmente, recuperarlas y analizarlas dentro del plazo, el sistema puede seguir ese recorrido alternativo. Supongamos que lo realiza y obtiene información diagnóstica equivalente a la prevista.

La desviación respecto al procedimiento inicial no constituye necesariamente un fracaso. Del mismo modo, seguir exactamente un procedimiento previsto no garantiza un resultado favorable. La equivalencia de la información diagnóstica tampoco implica que ambos recorridos tengan los mismos costes, tiempos, riesgos o consecuencias para el estado físico de la tubería, ni que construyan el mismo valor.

### La trayectoria observada y los límites del registro

Los registros de la inspección podrían recoger la adquisición de imágenes, su recuperación local y su análisis, pero omitir el almacenamiento intermedio o el momento en que se interrumpieron las comunicaciones.

En ese caso, la representación observada sería parcial. La ausencia de una operación en el registro no demuestra que no haya ocurrido. Tampoco permite identificar por sí sola todas las alternativas que estaban disponibles ni explicar por qué se siguió un recorrido en lugar de otro.

Para contrastar lo previsto con lo realizado es necesario examinar la cobertura y fiabilidad de los registros y distinguir los hechos observados de las reconstrucciones que requieren supuestos adicionales.

En el siguiente apartado profundizaremos en los límites de la inferencia sobre trayectorias y posibilidades no realizadas.

## 5.8 Incertidumbre y límites de la inferencia sobre trayectorias

### Incertidumbre sobre las posibilidades accesibles

Al estudiar un sistema no siempre conocemos con suficiente precisión su estado, las condiciones que afectan a sus transformaciones o las consecuencias de estas. La incertidumbre puede afectar a distintos aspectos del análisis:

- El estado del sistema y las condiciones relevantes.
- La accesibilidad de las transformaciones candidatas.
- Los efectos de las transiciones sobre el estado.
- La selección de transformaciones entre las posibilidades disponibles.
- La cobertura y fiabilidad de las observaciones.

Conviene distinguir una transformación cuya accesibilidad no hemos podido establecer de otra cuya inaccesibilidad hemos comprobado bajo las condiciones especificadas. La falta de información no permite equiparar ambas situaciones.

### Inferencia a partir de las trayectorias observadas

Una trayectoria observada proporciona información sobre la evolución del sistema. Si los registros son fiables y permiten identificar las transformaciones realizadas, podemos utilizarlos para examinar las condiciones en las que ocurrieron. Sin embargo, conocer esas transformaciones no basta para reconstruir todas las posibilidades que existían en cada estado.

![Dos modelos comparten la trayectoria observada A → B → C, pero contienen distintas alternativas postuladas.](../../../assets/diagrams/TV-DIA-011/source/observational-inference-limits.es.svg)

*Figura 5.9. Una misma trayectoria observada, diferentes espacios de posibilidades.* Se comparan dos modelos con reglas de transición deterministas estipuladas y un horizonte de dos transiciones. Se supone que el registro de A → B → C es completo y exacto. Las líneas discontinuas representan alternativas postuladas en cada modelo, no transformaciones cuya accesibilidad haya sido demostrada mediante ese registro. La observación de la trayectoria común no permite por sí sola distinguir entre ambos modelos.

### Alternativas no realizadas

Retomemos la inspección de la tubería. Si los registros muestran la adquisición de imágenes, su recuperación local y su análisis, sabemos qué operaciones se han registrado. No podemos concluir únicamente a partir de esos datos que la transferencia remota era inaccesible, ni que se eligió la recuperación local debido a un fallo de comunicaciones.

Para evaluar esas posibilidades necesitamos información adicional: la disponibilidad y compatibilidad de los equipos, los registros del servicio de comunicaciones, las condiciones de almacenamiento, los requisitos del procedimiento y los plazos aplicables en aquel momento.

Reconstruir una alternativa no realizada exige examinar si sus condiciones de accesibilidad y las de las transformaciones posteriores se habrían satisfecho. No basta con describir un recorrido imaginable ni con comprobar que su primera operación era accesible.

### Anticipación de trayectorias futuras

El análisis de las secuencias admisibles permite explorar cómo podría evolucionar un sistema bajo determinados supuestos. Para ello es necesario especificar el estado inicial, las condiciones, las reglas de transición y el horizonte de análisis.

Una trayectoria admisible según ese modelo no constituye por sí sola una predicción. Para anticipar qué recorrido se realizará necesitamos considerar también cómo se seleccionan las transformaciones, cómo pueden cambiar las condiciones y qué incertidumbre afecta a los efectos de las transiciones.

Cuando no disponemos de información suficiente para estimar la probabilidad de las alternativas, es preferible describir las posibilidades y los supuestos bajo los que se consideran admisibles antes que asignarles probabilidades sin fundamento.

### Límites de la atribución causal

Observar que un cambio en las condiciones precede a un cambio de trayectoria permite plantear una explicación, pero no demuestra que el primero haya causado el segundo.

En el ejemplo de la inspección, una interrupción de las comunicaciones podría explicar el abandono del recorrido remoto. Para sostener esa explicación sería necesario comprobar, entre otros aspectos, que la interrupción afectó a las condiciones requeridas para la transferencia, que ocurrió en el momento relevante y que otras explicaciones plausibles han sido examinadas. La mera coincidencia temporal no basta.

TGCV distingue así entre caracterizar las posibilidades accesibles, analizar las trayectorias que permiten las condiciones, observar las trayectorias realizadas y establecer relaciones causales entre sus cambios. Los resultados obtenidos bajo condiciones de investigación específicas no autorizan a generalizar automáticamente esas relaciones a otros sistemas.

Estas distinciones nos permiten explorar posibilidades de evolución sin confundirlas con predicciones, y formular explicaciones sin presentarlas como demostraciones causales antes de disponer de evidencia suficiente.

| Propósito del análisis | Información necesaria, entre otras |
|---|---|
| Reconstruir posibilidades pasadas | Estados, condiciones y requisitos de las alternativas en aquel momento. |
| Anticipar trayectorias futuras | Reglas de transición, posibles condiciones futuras y mecanismos de selección. |
| Establecer relaciones causales | Evidencias del mecanismo, condiciones relevantes y examen de explicaciones alternativas. |

Estas tareas requieren evidencias diferentes; disponer de información suficiente para una no garantiza que sea suficiente para las demás.

## 5.9 Síntesis del capítulo y preguntas de reflexión

### De las posibilidades a la evolución del sistema

El espacio de transformaciones accesibles caracteriza las posibilidades disponibles bajo unas condiciones determinadas, no las elecciones ni las transformaciones que necesariamente se realizarán. Para estudiar cómo puede evolucionar un sistema debemos considerar también las secuencias admisibles desde su estado inicial.

La alcanzabilidad y las trayectorias admisibles ofrecen dos perspectivas complementarias: qué estados pueden alcanzarse y mediante qué recorridos. Una ampliación del espacio accesible puede proporcionar nuevos recorridos sin ampliar el conjunto de estados alcanzables. De forma análoga, perder una transformación no implica necesariamente perder la posibilidad de alcanzar un estado objetivo.

Las trayectorias pueden ramificarse y converger. Alcanzar un mismo estado representado por recorridos diferentes no garantiza que sus consecuencias sean equivalentes. Los efectos persistentes de acontecimientos anteriores pueden condicionar las posibilidades posteriores, y retornar a un estado representado no implica recuperar todas las condiciones anteriores.

El orden de las transformaciones, su duración, las demoras y las ventanas temporales afectan a la admisibilidad de las secuencias. Una interrupción puede impedir un recorrido previsto sin impedir necesariamente otros. La disponibilidad de sustituciones debe evaluarse desde el estado actual y dentro del horizonte considerado.

Las transformaciones realizadas pueden modificar las condiciones y reconfigurar las posibilidades posteriores. Cuando existe un mecanismo cerrado de influencias podemos identificar un bucle de realimentación. La adaptación del sistema no supone necesariamente una ampliación de sus posibilidades ni una mejora de sus resultados.

Finalmente, distinguir las trayectorias admisibles, previstas, realizadas y observadas permite separar lo posible, lo pretendido, lo ocurrido y lo que conocemos de ello. Incluso un registro completo de una trayectoria no basta para reconstruir todas las alternativas no realizadas, predecir la evolución posterior o demostrar las causas de los cambios observados.

### Preguntas de reflexión

**Posibilidades y alcanzabilidad**

1. ¿Puede aumentar el número de transformaciones accesibles sin que aumente el conjunto de estados alcanzables? ¿En qué condiciones?
2. ¿Puede perderse una transformación accesible y seguir siendo alcanzable el estado objetivo? ¿Qué habría que comprobar?

**Trayectorias y tiempo**

3. ¿Por qué dos trayectorias que llegan al mismo estado representado pueden tener consecuencias diferentes?
4. ¿Cómo pueden las demoras y las ventanas temporales modificar la admisibilidad de una secuencia?

**Realimentación y adaptación**

5. ¿Cómo pueden las transformaciones realizadas modificar las posibilidades posteriores del sistema?
6. ¿Por qué una adaptación no implica necesariamente una ampliación del espacio de transformaciones accesibles?

**Evidencia e inferencia**

7. ¿Qué información adicional necesitaríamos para identificar alternativas no realizadas a partir de una trayectoria observada?
8. ¿Por qué conocer el espacio de transformaciones accesibles no basta para predecir la trayectoria que se realizará?
9. ¿Qué evidencia necesitaríamos para sostener que un cambio en las condiciones de accesibilidad ha causado un cambio de trayectoria?

### Hacia el análisis de los resultados y el valor

Hasta aquí hemos estudiado qué transformaciones son accesibles, qué estados pueden alcanzarse y cómo pueden evolucionar los sistemas mediante distintas trayectorias. Sin embargo, alcanzar un estado o realizar una trayectoria no implica necesariamente obtener un resultado favorable ni construir valor.

El siguiente capítulo abordará la relación entre las transformaciones, sus resultados y la construcción de valor, distinguiendo las posibilidades de evolución de las consecuencias que resultan relevantes para su evaluación.

## Ejercicio integrador — Secuencias alternativas de inspección

### Situación de partida

Retomemos el caso de la inspección de la tubería del capítulo 4. El objetivo es alcanzar un estado en el que se dispone de información diagnóstica que satisface los requisitos estipulados. No se pretende demostrar una reparación, una mejora de la seguridad ni la construcción de valor.

En su configuración inicial, este modelo didáctico considera exclusivamente dos secuencias de operaciones: una mediante una plataforma remota y otra mediante almacenamiento y recuperación locales. Las operaciones son secuenciales, sin solapamientos ni esperas adicionales. El horizonte se mide desde el inicio de la preparación. Las imágenes permanecen disponibles en el punto de bifurcación y, salvo las modificaciones indicadas en cada escenario, se satisfacen los demás requisitos de ambas secuencias. Las duraciones son ficticias, no estimaciones de una inspección real.

![Preparación y adquisición de imágenes seguidas de dos secuencias alternativas, remota y local, que terminan en el análisis.](../../../assets/diagrams/TV-DIA-012/source/inspection-alternative-sequences.es.svg)

*Figura 5.10. Secuencias alternativas de inspección.* El esquema representa operaciones y su orden, no un grafo de estados. Las duraciones corresponden a las condiciones iniciales del ejercicio.

| Operación | Duración | Condición relevante estipulada |
|---|---:|---|
| Preparación | 1 h | Recursos y equipos disponibles |
| Adquisición de imágenes | 2 h | Preparación completada y acceso a la zona |
| Transferencia remota | 1 h | Imágenes disponibles y comunicaciones operativas |
| Recepción en plataforma | 0,5 h | Transferencia completada y plataforma disponible |
| Almacenamiento local | 0,5 h | Imágenes disponibles y almacenamiento compatible |
| Recuperación local | 2 h | Almacenamiento completado y medios de recuperación compatibles |
| Análisis de imágenes | 1 h | Imágenes recibidas o recuperadas, medios de análisis disponibles |

Se estipula que completar cualquiera de las dos secuencias dentro del horizonte, cumpliendo sus condiciones, proporciona información diagnóstica que satisface los mismos requisitos.

### Escenarios

| Escenario | Condiciones |
|---|---|
| A | Ambas secuencias disponibles. Horizonte de 7 h. |
| B | Las comunicaciones dejan de estar disponibles al terminar la adquisición y permanecen interrumpidas durante el horizonte de 7 h. La secuencia local sigue disponible. |
| C | Las condiciones de B, con un horizonte de 6 h. |
| D | Las condiciones de B, pero se dispone, desde el punto de bifurcación, de un medio alternativo compatible de recuperación local que requiere 1 h en lugar de 2 h. Se satisfacen sus requisitos. Evaluar con horizontes de 7 y 6 h. |
| E | Caso de observación independiente: los registros disponibles solo recogen la adquisición de imágenes, la recuperación local y el análisis. No se presupone que corresponda a ninguno de los escenarios anteriores. |

### Actividades

1. **Posibilidades, selección y realización.** En A, identificar las operaciones candidatas en el punto de bifurcación y distinguir las accesibles de las que se seleccionan y realizan. Explicar qué información sería necesaria para afirmar que una operación se ha realizado.
2. **Secuencias y alcanzabilidad.** Calcular las duraciones de las secuencias remota y local. Para A, B, C y D, determinar qué secuencias son admisibles y si el estado objetivo es alcanzable dentro del horizonte correspondiente. Justificar cada respuesta con las condiciones y duraciones estipuladas.
3. **Ramificación, convergencia y dependencia de la trayectoria.** Identificar la bifurcación y la convergencia de las secuencias en el esquema. Explicar por qué obtener información diagnóstica equivalente no implica que todos los estados y condiciones sean iguales. Considerar, como hipótesis adicionales, que una secuencia deja una pérdida persistente de capacidad remota o que la otra permite conservar conocimientos de recuperación local. ¿Cómo podrían afectar estos efectos a las posibilidades posteriores? ¿Retornar al mismo estado de información restablecería necesariamente las condiciones anteriores?
4. **Tiempo, interrupción y sustitución.** Comparar B, C y D. Distinguir la pérdida de accesibilidad de una operación de la pérdida de alcanzabilidad del estado objetivo. Explicar el papel del horizonte y del medio alternativo de recuperación.
5. **Realimentación y adaptación.** Identificar qué posibilidades se pierden o incorporan al cambiar las condiciones de B a D, distinguiendo las que ya se habían perdido respecto de A. Supongamos además que la información diagnóstica influye en la elección de una nueva inspección y que esta actualiza dicha información. Describir el mecanismo de realimentación bajo este supuesto y explicar por qué la adaptación no garantiza una mejora.
6. **Trayectorias previstas, realizadas y observadas.** Supongamos que en B se había previsto la secuencia remota y que se realizó la local. Comparar ambas con las secuencias admisibles de B. Por separado, describir qué parte de una trayectoria puede reconstruirse a partir de los registros de E y qué aspectos quedan sin establecer.
7. **Límites de la inferencia.** Para E, identificar qué información adicional sería necesaria para evaluar la accesibilidad de la alternativa remota, anticipar futuras trayectorias y sostener una explicación causal de la elección de la recuperación local. Distinguir estas tres tareas.

Justificar las respuestas mediante las condiciones, reglas y horizontes del modelo. Cuando se introduzcan hipótesis adicionales, declararlas expresamente. No extrapolar las conclusiones a una inspección real ni interpretar la alcanzabilidad del objetivo como demostración de valor.

### Orientaciones para las respuestas

Contrasta tu razonamiento con estas orientaciones después de resolver las actividades.


**1.** En A, a la hora 3, son accesibles la transferencia remota y el almacenamiento local. Su disponibilidad no demuestra selección ni realización; hacen falta registros de ejecución y del cambio producido.

**2.** Remota: 1 + 2 + 1 + 0,5 + 1 = 5,5 h. Local original: 1 + 2 + 0,5 + 2 + 1 = 6,5 h. Local rápida: 1 + 2 + 0,5 + 1 + 1 = 5,5 h.

| Escenario y horizonte | Secuencias admisibles completas | Estado objetivo alcanzable |
|---|---|---|
| A, 7 h | Remota y local original | Sí |
| B, 7 h | Local original | Sí |
| C, 6 h | Ninguna | No |
| D, 7 h | Local rápida; también original si se conserva | Sí |
| D, 6 h | Local rápida | Sí |

D no especifica si se conserva el medio de recuperación original. Ambas interpretaciones son aceptables si se declaran; no modifican la alcanzabilidad del objetivo.


**3.** La bifurcación se produce después de la adquisición y las secuencias convergen en el análisis. La equivalencia de información no garantiza igualdad de condiciones. Una pérdida persistente de capacidad o la conservación de conocimientos pueden modificar posibilidades posteriores. Recuperar la información no restablece necesariamente las demás condiciones.

**4.** B pierde la transferencia remota, pero conserva la alcanzabilidad. En C, el horizonte impide completar la secuencia local, sin que necesariamente deje de ser accesible el almacenamiento inmediato. D recupera la alcanzabilidad a 6 h mediante la recuperación rápida, no mediante la restauración de comunicaciones.

**5.** De A a B se pierde la transferencia remota; de B a D se incorpora la recuperación rápida desde el estado posterior al almacenamiento. No se presupone que desaparezca la recuperación original. La información diagnóstica influye en la elección de inspección, esta produce nueva información y se cierra el bucle estipulado. La adaptación no demuestra mejora.

**6.** En B, la secuencia remota prevista deja de ser admisible y la local realizada es admisible. En E solo constan adquisición, recuperación y análisis; no se establecen todas las operaciones, estados, tiempos ni alternativas.

**7.** Para reconstruir la accesibilidad hacen falta registros contemporáneos de comunicaciones, plataforma, imágenes, recursos y plazos. Para anticipar trayectorias se requieren además reglas, condiciones futuras y mecanismos de selección. Para sostener una explicación causal se necesitan evidencias del mecanismo de decisión y una comparación o contrafactual creíble, no solo el orden observado.

### Autoevaluación del aprendizaje

Comprueba si puedes, sin consultar las orientaciones:

- Distinguir transformaciones accesibles, seleccionadas, intentadas y realizadas.
- Determinar la alcanzabilidad bajo condiciones y horizontes estipulados.
- Explicar ramificación, convergencia, dependencia de la trayectoria y reversibilidad.
- Analizar demoras, interrupciones y sustituciones.
- Explicar cómo la realimentación y la adaptación pueden reconfigurar posibilidades.
- Distinguir trayectorias admisibles, previstas, realizadas y observadas.
- Diferenciar los límites de reconstrucción, anticipación y atribución causal.

Si alguna distinción no está clara, vuelve al apartado correspondiente y justifica tu respuesta con el ejemplo de inspección.

## Referencias

- [LaValle, S. M. (2006). *Planning Algorithms*. Cambridge University Press.](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-017)
- [Arthur, W. B. (1989). “Competing Technologies, Increasing Returns, and Lock-In by Historical Events”. *The Economic Journal, 99*(394), 116–131.](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-018)
- [Pierson, P. (2000). “Increasing Returns, Path Dependence, and the Study of Politics”. *American Political Science Review, 94*(2), 251–267.](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-019)
- [Meadows, D. H. (2008). *Thinking in Systems: A Primer*. Chelsea Green Publishing.](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-007)
- [Fox, M., & Long, D. (2003). “PDDL2.1: An Extension to PDDL for Expressing Temporal Planning Domains”. *Journal of Artificial Intelligence Research, 20*, 61–124.](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-016)
