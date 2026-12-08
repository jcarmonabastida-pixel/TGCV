---
content_id: TV-CH-05
language_pair_id: TV-CH-05
title: "De las posibilidades accesibles a las trayectorias"
language: es
content_type: chapter
status: draft
version: 0.1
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
references: []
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
