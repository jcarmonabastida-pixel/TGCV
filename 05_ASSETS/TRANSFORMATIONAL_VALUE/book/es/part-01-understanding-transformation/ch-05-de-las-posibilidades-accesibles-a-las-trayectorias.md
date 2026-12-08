---
content_id: TV-CH-05
language_pair_id: TV-CH-05
title: "De las posibilidades accesibles a las trayectorias"
language: es
content_type: chapter
status: draft
version: 0.2
created: 2026-12-08
updated: 2026-12-08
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
  - TV-CH-06
  - TV-TERM-025
  - TV-TERM-026
references:
  - TV-REF-017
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

La [alcanzabilidad](../../../glossary/es/alcanzabilidad.md) es la propiedad de un estado o configuración de poder alcanzarse desde un estado inicial mediante una secuencia admisible de transformaciones, bajo las condiciones, reglas de transición y horizonte de análisis especificados.

Mientras que la accesibilidad se refiere a una transformación evaluada en una situación determinada, la alcanzabilidad se refiere a un estado al que puede llegarse. Un estado puede ser alcanzable aunque no exista una transformación directa que conduzca a él desde el estado inicial.

![Desde S₀ parten dos ramas: S₁ y S₂, seguidas de S₃ y S₄ respectivamente; ambas llegan a S₅. Los cinco estados posteriores están sombreados.](../../../assets/diagrams/TV-DIA-003/source/admissible-sequences-reachability.es.svg)

*Figura 5.1. Secuencias admisibles y estados alcanzables.* Las flechas representan transiciones admisibles bajo reglas deterministas y condiciones estipuladas. El horizonte es de hasta tres transiciones. Se sombrean los estados alcanzables mediante una o más transiciones, excluyendo S₀ por convención de esta figura. Las flechas no representan necesariamente cambios realizados ni demuestran causalidad.

S₅ no es accesible mediante un único paso desde S₀, pero es alcanzable mediante cualquiera de las dos secuencias de tres transiciones representadas. Si el horizonte se redujera a dos transiciones, S₅ dejaría de ser alcanzable dentro de ese horizonte y modelo.

### Las trayectorias del sistema

Una [trayectoria](../../../glossary/es/trayectoria.md) es una sucesión temporal de estados del sistema y de las transiciones que los conectan, dentro de un alcance de análisis determinado.

En la figura anterior, S₀ → S₁ → S₃ → S₅ y S₀ → S₂ → S₄ → S₅ representan dos trayectorias admisibles. Ambas alcanzan el mismo estado representado, pero recorren estados intermedios diferentes. La alcanzabilidad permite examinar si existe una secuencia admisible hacia un estado; el análisis de trayectorias permite examinar cómo se suceden los estados y las transiciones.

Una trayectoria admisible no es necesariamente la prevista ni la efectivamente realizada. En la inspección, dos procedimientos de tratamiento de imágenes podrían conducir a información diagnóstica que satisface los mismos requisitos. Ello no implica que tengan la misma duración, coste o consecuencias, ni que se haya modificado físicamente la tubería.

### Cambios en las posibilidades accesibles y en los estados alcanzables

Incorporar una transformación accesible puede ampliar los estados alcanzables, pero no necesariamente lo hace. Consideremos dos configuraciones de un modelo sencillo con los mismos estados A y B.

![En la primera configuración, τ₁ conecta A con B; en la segunda, τ₁ y τ₂ conectan A con B. En ambas, B es el único estado alcanzable mediante al menos un paso.](../../../assets/diagrams/TV-DIA-004/source/alternatives-same-reachable-states.es.svg)

*Figura 5.2. Más alternativas accesibles, mismos estados alcanzables.* Se mantienen los estados representados, las reglas de las transformaciones existentes, las condiciones restantes y el horizonte de una transición. La nueva alternativa τ₂ conduce al mismo estado B que τ₁.

En la segunda configuración existen dos transformaciones accesibles desde A en lugar de una, pero el conjunto de estados alcanzables mediante una transición sigue siendo {B}. Si las posibilidades posteriores desde B permanecen iguales, tampoco se amplía por ese solo cambio el conjunto alcanzable en horizontes mayores.

En la inspección, un canal adicional de transferencia podría permitir obtener la misma información diagnóstica que el canal existente. Aunque no amplíe los estados alcanzables en la representación elegida, podría reducir una dependencia o aportar una alternativa ante una interrupción. Estas posibles ventajas deben analizarse por separado; no se deducen únicamente del número de transformaciones accesibles.

El siguiente apartado examina cómo las trayectorias pueden ramificarse, converger y condicionar las posibilidades posteriores.

## Referencias

- [LaValle, S. M. (2006). *Planning Algorithms*. Cambridge University Press.](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-017)
