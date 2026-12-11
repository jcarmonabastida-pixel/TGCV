---
content_id: TV-CH-04
language_pair_id: TV-CH-04
title: "Condiciones, relaciones y restricciones"
language: es
content_type: chapter
status: approved
version: 0.4
created: 2026-12-01
updated: 2026-12-11
authors: []
reviewers: []
summary: "Analiza cómo las condiciones, los recursos, la información, las relaciones y las restricciones afectan a la accesibilidad de transformaciones candidatas, y cómo los cambios de configuración pueden reconfigurar las posibilidades disponibles."
part: TV-P1
chapter: TV-CH-04
parent_id: TV-P1-OV
concepts:
  - TV-TERM-007
  - TV-TERM-008
  - TV-TERM-012
  - TV-TERM-013
  - TV-TERM-014
  - TV-TERM-015
  - TV-TERM-016
  - TV-TERM-023
  - TV-TERM-024
prerequisites:
  - TV-CH-03
related:
  - TV-CH-05
  - TV-CH-06
references:
  - TV-REF-009
  - TV-REF-010
  - TV-REF-011
  - TV-REF-012
  - TV-REF-013
  - TV-REF-014
  - TV-REF-015
  - TV-REF-016
source_assets:
  - 01_CORE/architecture/TGCV_CORE_v_current.md
  - 05_ASSETS/TRANSFORMATIONAL_VALUE/TRANSFORMATIONAL_VALUE_DETAILED_TOC_v0.1.md
  - 05_ASSETS/TRANSFORMATIONAL_VALUE/metadata/reviews/TV_CH_04_SECTION_SOURCE_MAP_v0.1.md
  - 05_ASSETS/TRANSFORMATIONAL_VALUE/metadata/reviews/TV_CH_04_SOURCE_AND_ASSET_VERIFICATION_v0.1.md
---

# Capítulo 4 — Condiciones, relaciones y restricciones

## Objetivos de aprendizaje

Al finalizar este capítulo, el lector debería ser capaz de:

1. **Distinguir** las condiciones necesarias, habilitantes y limitantes de una [transformación candidata](../../../glossary/es/transformacion-candidata.md), comprendiendo que su función depende del sistema, la transformación y el contexto considerados.
2. **Analizar** cómo los recursos, las capacidades y las dependencias pueden condicionar la accesibilidad de una transformación, sin confundir su existencia con su disponibilidad efectiva.
3. **Reconocer** el papel de la información y el conocimiento, diferenciando la información necesaria, la disponible y la que puede interpretarse y utilizarse adecuadamente.
4. **Examinar** cómo los actores, las responsabilidades, las relaciones organizativas y las condiciones institucionales pueden habilitar o restringir transformaciones.
5. **Diferenciar** interfaces, coordinación e interdependencias, identificando cómo pueden afectar a la interacción entre elementos de un sistema.
6. **Identificar** [restricciones](../../../glossary/es/restriccion.md), [cuellos de botella](../../../glossary/es/cuello-de-botella.md) y [requisitos](../../../glossary/es/requisito.md) en competencia, distinguiendo las limitaciones efectivas de las [preferencias](../../../glossary/es/preferencia.md), los supuestos y las situaciones de incertidumbre.
7. **Analizar** cómo distintas capacidades pueden combinarse, complementarse, sustituirse o entrar en conflicto, sin asumir que su mera combinación garantiza la accesibilidad.
8. **Explicar** cómo los cambios en las condiciones pueden reconfigurar las [transformaciones accesibles](../../../glossary/es/transformacion-accesible.md), distinguiendo esa reconfiguración de la realización de transformaciones, las trayectorias y la construcción de valor.

## Introducción

Una transformación no puede comprenderse únicamente describiendo qué cambio podría producirse en un sistema. También es necesario examinar las condiciones bajo las cuales ese cambio podría estar a su alcance.

Una transformación candidata puede parecer técnicamente viable y, sin embargo, depender de recursos que no están disponibles, conocimientos que no se han adquirido, información que no puede interpretarse adecuadamente, autorizaciones que no se han obtenido o interacciones entre organizaciones que todavía no están resueltas. También puede encontrar restricciones operativas, requisitos incompatibles o dependencias que condicionen su accesibilidad.

Estas circunstancias muestran por qué las transformaciones no deben analizarse de forma aislada. Su accesibilidad depende de la configuración del sistema y de las condiciones y límites relevantes para la transformación considerada.

En el capítulo anterior introdujimos el espacio de transformaciones accesibles y la distinción entre una transformación candidata y una transformación accesible. El propósito de este capítulo es profundizar en las condiciones y relaciones que pueden intervenir en esa distinción.

Para ello examinaremos diferentes dimensiones del análisis: las condiciones necesarias, habilitantes y limitantes; los recursos, las capacidades y las dependencias; la información y el conocimiento; las relaciones sociales, organizativas e institucionales; las interfaces, la coordinación y la interdependencia; las restricciones y los requisitos en competencia; y las posibles combinaciones de capacidades.

Estas dimensiones no constituyen una taxonomía universal ni una lista cerrada de elementos que deban aparecer en todos los sistemas. Son perspectivas analíticas que ayudan a formular preguntas relevantes sobre una transformación concreta. Su importancia dependerá del sistema estudiado, de la transformación considerada y del contexto en el que se evalúe.

También será importante distinguir entre lo que puede determinarse y lo que permanece incierto. La falta de información, por ejemplo, puede impedir concluir si una transformación es accesible sin demostrar que sea imposible. Del mismo modo, identificar una capacidad o una relación no demuestra por sí solo que las condiciones necesarias estén satisfechas.

Por último, examinaremos cómo la modificación de las condiciones puede cambiar el conjunto de transformaciones accesibles. Este análisis permite cerrar el estudio de las condiciones de accesibilidad y preparar el paso siguiente: comprender cómo las posibilidades accesibles se relacionan con las elecciones, las transiciones y las trayectorias de un sistema.

**El límite central del capítulo es deliberado:** identificar una transformación como accesible no significa que vaya a seleccionarse, ejecutarse o producir un resultado determinado. Tampoco demuestra que se construya valor. Estas cuestiones requieren análisis adicionales, que abordaremos en los capítulos siguientes.

![Perspectivas contextuales convergen en una evaluación que contrasta el criterio de accesibilidad con la evidencia y distingue tres dictámenes.](../../../assets/diagrams/TV-DIA-079/source/architecture-accessibility-conditions.es.svg)

*Figura 4.1. Arquitectura de condiciones.*

---

## 4.1 Condiciones necesarias, habilitantes y limitantes

El análisis de accesibilidad no termina al identificar una transformación candidata ni al enumerar las condiciones que parecen relacionadas con ella. El trabajo consiste en determinar **qué papel desempeña cada condición en el cumplimiento del criterio de accesibilidad definido para un sistema, una configuración y un contexto concretos**. Una misma circunstancia puede ser decisiva en un caso y secundaria o irrelevante en otro.

En este apartado, **condición necesaria** designa una condición cuya ausencia impide satisfacer el criterio de accesibilidad establecido para la transformación y la configuración consideradas. Una **condición habilitante** contribuye a que ese criterio pueda satisfacerse, aunque no tiene por qué ser suficiente por sí sola. Una **condición limitante** restringe las circunstancias, configuraciones, procedimientos o alternativas bajo las que la transformación podría satisfacerlo.

Estas definiciones tienen un alcance analítico y contextual: no forman una clasificación universal, exhaustiva ni mutuamente excluyente. Una misma condición puede desempeñar más de un papel, y cada atribución debe justificarse respecto de la transformación examinada, el criterio aplicado y los supuestos declarados.

### Determinar el papel de una condición

Para analizar una condición conviene formular preguntas distintas, en lugar de asignarle una etiqueta por intuición:

- **Prueba de necesidad.** Si la condición no se satisface, ¿deja de cumplirse el criterio de accesibilidad establecido para esta transformación y esta configuración? La respuesta debe apoyarse en el criterio y en los supuestos del caso, no solo en que la condición parezca importante.
- **Contribución habilitante.** ¿De qué manera la condición contribuye a satisfacer el criterio o permite satisfacer otras condiciones? Hay que identificar esa contribución concreta y comprobar qué otros elementos siguen siendo necesarios. Que una condición facilite la transformación no demuestra que sea suficiente.
- **Alcance limitante.** ¿Qué configuraciones, circunstancias, procedimientos o alternativas quedan excluidos o restringidos por la condición? La limitación debe describirse con respecto a un ámbito definido; no debe generalizarse más allá de él.

Estas preguntas requieren distinguir entre la ausencia de una condición, la falta de evidencia sobre ella y la existencia de una alternativa. Si no se sabe si una condición se cumple, no puede tratarse automáticamente como incumplida. Y si una condición no se satisface para un procedimiento concreto, todavía puede existir otra configuración o procedimiento que permita evaluar la transformación de forma diferente.

La formulación de TGCV sitúa el análisis en relación con el estado o configuración del sistema y con las condiciones y límites especificados: $T_{acc}=F(S,C,L)$. Para una transformación candidata, el criterio debe expresarse mediante un predicado definido para el caso, por ejemplo $P_\tau(S,C,L)$. La formulación no proporciona por sí sola una lista de condiciones: obliga a explicitar cuáles se consideran relevantes, cómo se relacionan con el criterio y bajo qué supuestos se evalúan. [TGCV Core, §2]

![Tres círculos superpuestos muestran papeles necesarios, habilitantes y limitantes, con ejemplos de permiso de acceso, dispositivo compatible y ventana operativa.](../../../assets/diagrams/TV-DIA-080/source/roles-of-conditions.es.svg)

*Figura 4.2. Papeles de las condiciones.*

### Aplicar las distinciones sin convertirlas en una taxonomía

Considérese un equipo que debe inspeccionar remotamente un tramo determinado de tubería. Para el procedimiento elegido, la autorización de acceso a la instalación podría ser necesaria; disponer de un dispositivo compatible podría contribuir a habilitar la inspección; y una ventana operativa de dos horas podría limitar los procedimientos admisibles. Estas atribuciones no son propiedades universales de esos elementos. Dependen, entre otras cosas, del procedimiento, de la configuración técnica y de las reglas de acceso aplicables.

El análisis debe hacer explícito ese razonamiento. Por ejemplo:

| Elemento del caso | Pregunta analítica | Qué habría que justificar |
|---|---|---|
| Autorización de acceso | ¿Su ausencia impide satisfacer el criterio para el procedimiento elegido? | Por qué no existe una vía autorizada alternativa dentro del alcance definido. |
| Dispositivo compatible | ¿Qué contribución aporta y qué otras condiciones requiere? | Compatibilidad, operatividad y contribuciones adicionales necesarias; su mera presencia no basta. |
| Ventana operativa | ¿Qué procedimientos o configuraciones restringe? | Duración requerida y alternativas que quedan fuera o permanecen disponibles. |

La tabla no resuelve el caso por sí misma. Hace visibles las afirmaciones que deben contrastarse y evita que una etiqueta sustituya a la justificación. Si cambia el procedimiento o la configuración, hay que volver a evaluar el papel de cada condición.

El manual de ingeniería de sistemas publicado por la National Aeronautics and Space Administration (NASA), *NASA Systems Engineering Handbook*, ofrece contexto de ingeniería de sistemas para analizar expectativas y límites de un proyecto, incluidos recursos, tiempo, [objetivos de rendimiento](../../../glossary/es/objetivo-de-rendimiento.md), restricciones operativas y necesidades organizativas (§4.1.1.2.2, pp. 55–56). Esta referencia respalda la práctica de explicitar y gestionar límites en un contexto de ingeniería; no establece las distinciones de TGCV ni una clasificación universal de condiciones. [Hirshorn, Voss y Bromley (2016)](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-009)

### Registrar conclusiones y límites

Un análisis útil deja constancia de:

1. la transformación candidata y la configuración evaluadas;
2. el criterio de accesibilidad y los supuestos aplicados;
3. el papel atribuido a cada condición y la justificación correspondiente;
4. la evidencia disponible, las incertidumbres y las alternativas consideradas;
5. el alcance exacto de la conclusión.

Así se evita confundir una condición necesaria para un procedimiento con una condición necesaria para cualquier forma de realizar la transformación, o convertir una limitación local en una imposibilidad general. Cuando la evidencia no permite determinar si el criterio se satisface, la conclusión puede ser que la accesibilidad no está identificada. Esa conclusión expresa un límite del análisis, no demuestra que la transformación sea imposible.

El apartado se ocupa de la evaluación de condiciones de admisibilidad. No decide qué transformación es preferible, no prescribe su selección o ejecución y no anticipa sus resultados. El análisis más específico de restricciones, cuellos de botella y requisitos en conflicto se desarrolla en el apartado 4.6; los posibles cambios de condiciones y sus efectos sobre el conjunto accesible se retoman en el 4.8.

## 4.2 Recursos, capacidades y dependencias

Una vez delimitado el papel de las condiciones, el análisis debe examinar **cómo se reúnen y se hacen disponibles las contribuciones que una transformación requiere**. En muchos casos, estas contribuciones no están concentradas en un único componente: pueden distribuirse entre equipos, personas, funciones, instalaciones, servicios y sistemas externos. Por eso, identificar recursos o atribuir una capacidad al sistema no basta para concluir que una transformación es accesible.

### Recuperar los conceptos ya introducidos

Los **recursos** y la **disponibilidad efectiva** se explicaron en [§1.4, «Actores, capacidades, recursos y dependencias»](./ch-01-pensar-en-sistemas.md) y se retomaron desde la perspectiva de la accesibilidad en [§3.4, «Capacidad, recursos, conocimiento y preparación operativa»](./ch-03-espacio-de-transformaciones-accesibles.md). Las definiciones canónicas de [capacidad del sistema](../../../glossary/es/capacidad-del-sistema.md) y [dependencia](../../../glossary/es/dependencia.md) están recogidas en el glosario.

En esta sección utilizamos esos conceptos para examinar una cuestión más concreta: qué contribución aporta cada recurso, capacidad o dependencia a la transformación considerada, bajo qué condiciones puede movilizarse y qué evidencia permite establecer su disponibilidad. La comprobación puede atender al acceso, la asignación, el estado, la compatibilidad, la oportunidad temporal y las condiciones de uso. Estas son dimensiones de análisis para el caso, no una nueva definición ni una escala universal.

### De la existencia a la contribución disponible

Conviene separar varias cuestiones que a menudo se dan por supuestas:

- **Existencia o posesión:** el elemento está presente, pertenece al sistema o puede identificarse en su inventario.
- **Acceso y asignación:** el sistema puede disponer de él para la transformación examinada, en el lugar y momento pertinentes.
- **Estado y compatibilidad:** se encuentra operativo y es compatible con la configuración, el entorno y el procedimiento considerados.
- **Oportunidad de uso:** puede movilizarse dentro de la ventana temporal y de las condiciones organizativas aplicables.
- **Contribución suficiente en combinación:** junto con las demás contribuciones necesarias, permite satisfacer el criterio de accesibilidad definido para la transformación.

Estas comprobaciones no constituyen una escala universal ni garantizan que la transformación vaya a ejecutarse. Permiten identificar qué se sabe sobre la contribución de cada elemento y qué aspectos siguen pendientes de verificar.

La capacidad debe analizarse en relación con el sistema y con el límite elegido para el análisis. Una capacidad atribuida a un componente no puede trasladarse automáticamente al sistema completo: hay que establecer qué otras funciones, recursos y condiciones permiten que esa aptitud contribuya a la transformación. Del mismo modo, que el sistema haya realizado actividades similares anteriormente no demuestra, sin examinar la configuración y las condiciones actuales, que la capacidad esté disponible para el caso presente.

![Cuatro comprobaciones sobre el dispositivo rodean una evaluación de suficiencia conjunta con las demás aportaciones.](../../../assets/diagrams/TV-DIA-081/source/effective-contribution.es.svg)

*Figura 4.3. De la existencia a la contribución efectiva.*

### Analizar las dependencias

El análisis de dependencias empieza por identificar qué contribución se necesita y dónde se encuentra. La dependencia puede permanecer dentro del límite del sistema considerado o atravesarlo, por ejemplo cuando intervienen un proveedor, una infraestructura compartida, una autoridad externa o un servicio de comunicaciones.

Para cada dependencia conviene determinar:

1. **Objeto de la dependencia:** qué elemento, función, servicio, decisión o contribución se necesita.
2. **Relación con la transformación:** qué parte del procedimiento o qué capacidad depende de esa contribución.
3. **Condiciones de disponibilidad:** quién puede proporcionarla, con qué autorización, capacidad, plazo y condiciones de operación.
4. **Consecuencia de su ausencia:** qué parte del criterio de accesibilidad dejaría de satisfacerse si no estuviera disponible.
5. **Alternativas:** si puede sustituirse, evitarse o proporcionarse mediante otra configuración o procedimiento.

Una dependencia no es necesariamente un bloqueo ni una condición necesaria en todos los casos. Su carácter indispensable solo puede justificarse después de examinar las alternativas dentro del alcance declarado. Tampoco basta con dibujar una conexión entre dos componentes: hay que especificar qué se intercambia o aporta, en qué condiciones y por qué esa contribución importa para la transformación.

![Dentro del límite del sistema, el personal opera el dispositivo y este aporta imágenes a la plataforma, que recibe conectividad de un servicio externo.](../../../assets/diagrams/TV-DIA-082/source/capabilities-and-dependencies.es.svg)

*Figura 4.4. Arquitectura de capacidades y dependencias.*

### Ejemplo: inspección remota de un tramo de tubería

Supóngase que un equipo debe inspeccionar remotamente un tramo de tubería. El dispositivo de inspección es un recurso, pero su presencia física no acredita que pueda utilizarse: debe ser compatible con el diámetro y las condiciones del tramo, estar calibrado, operativo y disponible durante la ventana requerida. El personal puede tener experiencia general, pero el análisis debe comprobar si dispone de la cualificación y de la capacidad operativa pertinentes para ese dispositivo y procedimiento.

La inspección también puede depender de contribuciones que cruzan el límite del equipo de mantenimiento. La autorización de acceso puede corresponder al operador de la instalación; la transmisión de imágenes puede requerir una red o un servicio externo; y el análisis puede depender de una plataforma gestionada por otro proveedor. En cada caso hay que identificar la contribución concreta y sus condiciones, no asumir que la relación contractual o técnica garantiza su disponibilidad.

| Contribución | Qué debe comprobarse | Posible dependencia o alternativa |
|---|---|---|
| Dispositivo de inspección | Compatibilidad, calibración, estado operativo, ubicación y disponibilidad temporal | Otro dispositivo o procedimiento podría sustituirlo, si satisface el criterio. |
| Personal | Cualificación y capacidad para operar el dispositivo y seguir el procedimiento | Formación, apoyo especializado o un equipo alternativo podrían modificar la configuración. |
| Acceso a la instalación | Autorización y ventana de acceso aplicables | Otra ventana o autorización puede cambiar las condiciones del caso. |
| Transferencia y análisis de imágenes | Conectividad, formato, plataforma y disponibilidad del servicio | Almacenamiento local, otro canal o una plataforma alternativa podrían evitar una dependencia concreta. |

La tabla identifica cuestiones que deben investigarse; no afirma que las alternativas propuestas estén disponibles ni que sean equivalentes. Su viabilidad requiere evaluación en el caso concreto.

El *NASA Systems Engineering Handbook* recomienda identificar sistemas externos y sistemas habilitadores, así como las interfaces físicas y funcionales relevantes para el sistema de interés (§4.1.2, pp. 62–63). Su tratamiento de la integración de sistemas ofrece contexto adicional para examinar cómo se coordinan e integran las contribuciones de distintos elementos (§6.3, pp. 156–159). Estas prácticas respaldan la identificación y gestión de contribuciones e interfaces; no establecen una ontología universal de recursos o dependencias ni demuestran que toda dependencia sea indispensable. [Hirshorn, Voss y Bromley (2016)](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-009)

### Concluir dentro del alcance de la evidencia

El resultado debe indicar qué contribuciones están confirmadas, cuáles no están disponibles, cuáles no se han verificado y qué alternativas se han examinado. Si una contribución relevante no está confirmada, la accesibilidad puede permanecer no identificada; no debe transformarse esa falta de información en una afirmación de imposibilidad. Si una configuración no satisface el criterio, la conclusión debe limitarse a esa configuración y a las condiciones declaradas.

El Core reconoce la adquisición de recursos y el cambio organizativo entre los posibles mecanismos u ocasiones de transición del sistema, sin convertirlos en mecanismos únicos ni en garantías de cambio de accesibilidad. [TGCV Core, §5] La adquisición de un recurso, la incorporación de una capacidad o la modificación de una dependencia pueden cambiar las condiciones bajo las que se evalúa una transformación. Sin embargo, no garantizan por sí solas que cambie el conjunto de transformaciones accesibles: hay que volver a evaluar el criterio para la nueva configuración. Tampoco permiten inferir que la transformación será seleccionada, ejecutada o producirá un resultado determinado.

Este análisis prepara el paso a los apartados siguientes: la información y el conocimiento que hacen falta para evaluar y utilizar esas contribuciones (4.3), las relaciones entre actores y organizaciones (4.4) y las interfaces, la coordinación y la interdependencia (4.5).

## 4.3 Condiciones de información y conocimiento

El apartado 3.4 ya explicó que la accesibilidad práctica puede depender del conocimiento necesario para comprender, preparar y ejecutar una transformación, así como de que ese conocimiento pueda utilizarse en las condiciones relevantes. Aquí no repetimos esa explicación. Nos centramos en analizar con mayor precisión **qué información y conocimiento requiere una transformación, quién o qué función debe disponer de ellos, en qué momento y con qué características para que puedan contribuir a la accesibilidad**.

La presencia de información no equivale a su disponibilidad para quienes la necesitan; su disponibilidad no garantiza su calidad; y una información correcta y accesible puede seguir siendo difícil de interpretar o utilizar. Del mismo modo, disponer de conocimiento no significa necesariamente que pueda aplicarse a una situación concreta. Estas diferencias deben examinarse en relación con la transformación y el criterio de accesibilidad considerados, no mediante una lista universal de requisitos.

### Identificar la contribución informativa necesaria

El análisis comienza por precisar qué debe conocerse, observarse, comunicarse o interpretarse para evaluar o realizar la transformación candidata. Conviene especificar:

1. **Contenido requerido:** qué dato, señal, descripción, instrucción, modelo, experiencia o saber hacer resulta relevante.
2. **Destinatario o función:** qué actor, componente o función del sistema necesita esa contribución.
3. **Momento y oportunidad:** cuándo debe estar disponible y durante cuánto tiempo conserva su utilidad.
4. **Procedencia y condiciones de acceso:** de dónde procede, quién la genera o mantiene y qué condiciones permiten obtenerla y utilizarla.
5. **Uso previsto:** si sirve para habilitar una acción, fundamentar una decisión, controlar una operación, verificar una condición o reducir incertidumbre.

Esta especificación evita tratar «necesitar información» como una afirmación genérica. Una transformación puede requerir conocer un parámetro antes de actuar, disponer de una instrucción durante la operación o interpretar una señal para comprobar que se cumple una condición. En cada caso, la contribución informativa y el momento en que se necesita son distintos.

### Disponibilidad, calidad e interpretación

La evaluación debe mantener separadas varias preguntas relacionadas:

- **Disponibilidad:** ¿la información existe y puede obtenerla el actor o la función que la necesita, dentro del plazo y bajo las condiciones de acceso pertinentes?
- **Calidad:** ¿sus características son adecuadas para el uso previsto? Según el caso, pueden importar la exactitud, integridad, consistencia, credibilidad, actualidad, trazabilidad o relevancia.
- **Interpretabilidad:** ¿el destinatario puede comprender su significado en el contexto de uso? Esto puede depender de formatos, convenciones, modelos, referencias, competencias y conocimiento contextual.
- **Utilización efectiva:** ¿puede incorporarse a la actividad, procedimiento o decisión en la que debe contribuir, sin obstáculos incompatibles con la transformación?

Estas dimensiones no constituyen una nueva taxonomía TGCV ni una lista que deba aplicarse íntegramente en todos los casos. La norma 25012 de la Organización Internacional de Normalización (ISO) y la Comisión Electrotécnica Internacional (IEC), identificada como ISO/IEC 25012, ofrece un modelo de características de calidad para datos estructurados mantenidos en sistemas informáticos. Es una referencia útil para formular requisitos y evaluaciones de calidad de datos, pero su alcance no debe extenderse automáticamente a todo tipo de información, experiencia o conocimiento tácito. La característica pertinente y el nivel requerido dependen del contexto de uso y de la transformación examinada. [ISO/IEC 25012:2008](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-010)

Por tanto, una base de datos puede estar disponible y contener registros completos, pero estar desactualizada para la decisión actual; un informe puede ser exacto, pero llegar después de la ventana operativa; una imagen puede haberse transmitido correctamente, pero no tener resolución suficiente para identificar el defecto relevante; o un procedimiento puede estar documentado sin que el personal tenga el conocimiento necesario para aplicarlo. No son fallos equivalentes y requieren evidencias diferentes.

![La captura de imágenes se vincula con disponibilidad, calidad, interpretación y uso. Dos ramas distinguen la información requerida para actuar de la que aporta evidencia sobre una condición.](../../../assets/diagrams/TV-DIA-083/source/usable-information-and-knowledge.es.svg)

*Figura 4.5. Información y conocimiento utilizables.*

### El papel de la información en la transformación

La información y el conocimiento pueden intervenir de maneras distintas. Conviene no confundir al menos tres papeles:

- **Condición para la acción:** la transformación requiere disponer de una información o conocimiento determinado para satisfacer el criterio de accesibilidad. Por ejemplo, identificar con suficiente certeza una instalación antes de intervenir sobre ella puede ser una condición necesaria del procedimiento.
- **Entrada para una decisión:** la información permite comparar alternativas, estimar consecuencias o decidir si conviene seleccionar una transformación. Puede influir en la elección sin ser una condición para que la transformación esté al alcance del sistema.
- **Factor de reducción de incertidumbre:** la información adicional puede mejorar lo que se sabe sobre el estado del sistema o sobre las consecuencias posibles, sin modificar necesariamente las condiciones que determinan la accesibilidad.

Una misma información puede desempeñar más de uno de estos papeles, pero no deben darse por equivalentes. Que una información sea útil para decidir no demuestra que sea necesaria para la accesibilidad; y que reduzca incertidumbre no significa que amplíe el conjunto de transformaciones accesibles. A la inversa, la falta de una información que sí sea condición para actuar puede dejar la accesibilidad sin identificar si no se ha podido establecer si esa condición se cumple.

El conocimiento también puede estar distribuido entre personas, procedimientos, herramientas y sistemas externos. Como se señaló en §3.4, no basta con que exista documentación o experiencia en algún lugar: debe examinarse quién puede acceder a ella, interpretarla y aplicarla en la situación concreta. La pérdida de una persona experta, la falta de transferencia de conocimiento o la imposibilidad de consultar un sistema externo pueden afectar a la contribución disponible. No se presupone que todo conocimiento pueda codificarse, transferirse o sustituirse con facilidad.

### Ejemplo: información para una inspección remota

En la inspección remota de un tramo de tubería, el equipo puede obtener imágenes del interior, pero la mera captura o transmisión de imágenes no demuestra que la información necesaria esté disponible para evaluar el estado del tramo. Hay que comprobar si las imágenes cubren la zona relevante, tienen resolución suficiente, están asociadas a la ubicación correcta y llegan a la persona competente antes de que expire la ventana operativa. También debe comprobarse si quien las interpreta conoce los criterios técnicos aplicables y puede distinguir una anomalía relevante de un artefacto de captura.

La información sobre la localización y las condiciones del tramo puede ser una condición para ejecutar una intervención segura. Un informe comparativo sobre métodos alternativos puede ser una entrada para decidir qué procedimiento seleccionar. Una medición adicional puede reducir la incertidumbre sobre la gravedad de una anomalía sin cambiar, por sí misma, las condiciones materiales o de autorización que determinan la accesibilidad de la inspección.

Si las imágenes no permiten evaluar el defecto y no existe otra fuente o procedimiento alternativo cuya disponibilidad se haya confirmado, no cabe concluir automáticamente que la inspección sea imposible. La conclusión adecuada puede ser que la accesibilidad no está identificada con la evidencia disponible. Si, por el contrario, se establece que un dato concreto es imprescindible para satisfacer el criterio y no puede obtenerse bajo las condiciones consideradas, la conclusión debe limitarse a esa configuración y a ese alcance.

### Registrar la evaluación y sus límites

Para hacer trazable el análisis, conviene registrar la información o conocimiento requerido, su destinatario, el momento de uso, la procedencia, las condiciones de acceso, las características de calidad relevantes, la capacidad de interpretación y aplicación, la evidencia disponible y las alternativas examinadas. También debe indicarse qué función cumple la información: condición para la acción, entrada para una decisión o factor de reducción de incertidumbre.

El análisis debe distinguir entre información inexistente, información no disponible, información disponible pero inadecuada para el uso, y situaciones en las que no se ha podido verificar alguna de esas circunstancias. No son estados intercambiables. La falta de evidencia no demuestra que la información no exista ni que la transformación sea inaccesible. Tampoco debe suponerse que acumular más información conduce siempre a mejores decisiones: su utilidad depende de la pregunta, la calidad, la oportunidad, la capacidad de interpretación y el coste o la demora que implique obtenerla.

El propósito de esta sección no es establecer una clasificación universal de información y conocimiento. Es asegurar que, al evaluar una transformación, se especifique qué contribución informativa resulta relevante, para quién, cuándo y con qué evidencia puede considerarse disponible y utilizable. Esta precisión prepara el análisis de las relaciones entre actores, organizaciones e instituciones en el apartado 4.4.

## 4.4 Relaciones sociales, organizativas e institucionales

Las condiciones de accesibilidad no dependen únicamente de las capacidades, los recursos y la información disponibles. En muchos sistemas también importa **cómo se distribuyen las funciones y la autoridad entre los actores, cómo se relacionan las organizaciones implicadas y qué reglas y acuerdos condicionan su actuación**. Los actores y las relaciones ya se introdujeron en el capítulo 1 (§§1.4–1.5), mientras que el capítulo 3 (§3.5) examinó permisos, autoridad, reglas y condiciones institucionales desde la perspectiva de la accesibilidad. Aquí retomamos esos elementos para analizar su configuración en un caso concreto, sin volver a definirlos.

### Identificar quién debe contribuir y con qué autoridad

Una transformación puede requerir la participación de varios actores, pero no todos intervienen del mismo modo. Conviene distinguir, según el caso, quién:

- propone o solicita la transformación;
- aporta recursos, conocimientos, instalaciones o servicios;
- realiza las actividades técnicas u operativas;
- autoriza el acceso o la intervención;
- establece requisitos, supervisa o verifica su cumplimiento;
- asume responsabilidades por los riesgos y las consecuencias;
- recibe la información o el resultado necesario para continuar.

Estas funciones pueden recaer en una misma organización o distribuirse entre varias. Tampoco debe suponerse que la persona que dispone de conocimientos técnicos tenga autoridad para aprobar una actuación, que quien puede autorizarla pueda ejecutarla, o que quien asume la responsabilidad controle todos los recursos necesarios.

Para evaluar la contribución de cada actor hay que identificar la función concreta que desempeña, las decisiones que puede adoptar, el alcance de su autoridad y las condiciones bajo las que puede intervenir. La influencia práctica, la responsabilidad formal, la capacidad técnica y la autoridad para decidir son dimensiones relacionadas, pero no equivalentes.

### Examinar las relaciones entre organizaciones

Cuando una transformación atraviesa fronteras organizativas, su accesibilidad puede depender de acuerdos y arreglos que regulan el intercambio de recursos, información, servicios y responsabilidades. Una relación entre organizaciones puede facilitar el acceso a capacidades que ninguna de ellas reúne por separado; también puede introducir dependencias, costes de coordinación, asimetrías de poder, riesgos de intercambio o condiciones adicionales.

La literatura sobre dependencia de recursos estudia cómo las organizaciones responden a su interdependencia con el entorno y a la incertidumbre, incluidas las relaciones con otras organizaciones. Las revisiones de las relaciones interorganizativas, por su parte, reúnen perspectivas distintas —como costes de transacción, dependencia de recursos, partes interesadas, aprendizaje e institucionalismo— y muestran por qué no conviene explicar todas las relaciones mediante una única lógica. Estas contribuciones sirven como antecedentes disciplinares, no como prueba de que una asociación concreta habilite una transformación ni como una teoría general adoptada por TGCV. [Hillman, Withers y Collins (2009)](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-011) [Barringer y Harrison (2000)](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-013)

Por ello, no basta con registrar que dos organizaciones mantienen una relación o que existe un contrato. Hay que examinar qué cubre realmente el acuerdo, qué compromisos establece, qué recursos o accesos garantiza, qué responsabilidades asigna, qué condiciones de intercambio impone y qué ocurre si una de las partes no puede cumplir. También conviene comprobar si existen alternativas, sustitutos o vías de autorización independientes. Una relación formal puede estar vigente y, aun así, no cubrir la actividad, el activo, el periodo o el uso de datos que requiere la transformación.

### Distinguir organizaciones, instituciones y reglas efectivas

Una organización es un actor colectivo con una estructura y unas funciones determinadas; una institución no debe tratarse simplemente como otro nombre para una organización. En el análisis institucional, el término remite a reglas, normas y patrones compartidos que configuran las expectativas y la conducta en un ámbito social. Scott ofrece una síntesis de distintas perspectivas institucionales y de las dimensiones regulativas, normativas y cultural-cognitivas que pueden orientar el análisis. [Scott (2014)](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-014)

También es importante no limitar el examen a los documentos formales. El marco de Análisis Institucional y Desarrollo (IAD, por sus siglas en inglés) de Ostrom permite estudiar situaciones de acción y las reglas que operan en ellas, atendiendo al contexto comunitario y a las condiciones materiales. Su aportación ayuda a preguntar qué reglas se aplican efectivamente y cómo ordenan las interacciones; no convierte el marco IAD en una plantilla universal para cualquier sistema. [Ostrom (2005)](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-015)

En un caso concreto, las condiciones relevantes pueden incluir legislación y regulación, contratos, protocolos de seguridad, procedimientos internos, acuerdos de intercambio, normas profesionales y prácticas efectivamente seguidas. Estas fuentes pueden coincidir, complementarse o entrar en tensión. El análisis debe identificar cuál resulta aplicable a la transformación considerada, quién tiene competencia para interpretarla o hacerla cumplir y qué evidencia permite establecer su vigencia y cumplimiento. No debe inferirse que una práctica habitual equivale a una autorización formal, ni que la existencia de una regla demuestra por sí sola cómo se aplica.

### Aplicar el análisis a la inspección remota de una tubería

Considérese de nuevo el equipo que pretende inspeccionar remotamente un tramo de tubería. La operación puede implicar a la organización propietaria del activo, al operador de la instalación, a una empresa especializada que aporta el equipo de inspección, al personal que interpreta las imágenes y, según el caso, a una autoridad o entidad responsable de establecer o verificar requisitos.

La participación de estos actores no garantiza que la inspección esté al alcance del sistema. Habría que comprobar, por ejemplo, si el propietario ha autorizado el acceso al tramo; si el operador puede detener o aislar la instalación durante la ventana prevista; si el contrato permite realizar la inspección y utilizar o transferir las imágenes; si la empresa especializada dispone de personal habilitado; y si las responsabilidades sobre seguridad, incidencias y aceptación de resultados están asignadas. También habría que identificar qué reglas regulatorias, contractuales y operativas resultan aplicables y si existen acuerdos suficientes para resolver cualquier dependencia entre las organizaciones.

| Dimensión | Pregunta de análisis | Evidencia que conviene comprobar |
|---|---|---|
| Funciones de los actores | ¿Quién solicita, aporta, ejecuta, autoriza, supervisa y recibe? | Responsabilidades documentadas y funciones efectivamente desempeñadas. |
| Autoridad y permisos | ¿Quién puede autorizar el acceso y la intervención? | Delegaciones, permisos vigentes y alcance de cada autorización. |
| Acuerdos entre organizaciones | ¿Qué recursos, servicios, datos y compromisos cubre el acuerdo? | Contratos, anexos, acuerdos de servicio y condiciones de intercambio. |
| Reglas institucionales | ¿Qué requisitos formales y prácticas aplicables condicionan la actuación? | Normativa, procedimientos, protocolos y evidencia de su aplicación. |
| Dependencias y alternativas | ¿Qué sucede si un actor no puede contribuir o cambia las condiciones? | Sustitutos, vías alternativas, plazos, responsabilidades y restricciones. |

La tabla no constituye una lista universal ni sustituye la revisión jurídica, contractual, regulatoria o de seguridad que corresponda. Su función es hacer explícitas las preguntas necesarias para evaluar el caso y evitar que una relación nominal se confunda con una contribución disponible.

![El propietario, el operador, el proveedor y el intérprete se relacionan con la inspección mediante autorización, responsabilidad operativa y aportaciones técnicas diferenciadas.](../../../assets/diagrams/TV-DIA-084/source/actors-authority-and-relations.es.svg)

*Figura 4.6. Actores, autoridad y relaciones.*

### Registrar lo que se sabe y lo que sigue sin determinarse

El análisis debe dejar constancia de los actores relevantes y de su posición respecto de la frontera del sistema; las funciones, competencias y autoridades atribuidas; los acuerdos y reglas aplicables; la evidencia de que están vigentes y pueden cumplirse; las dependencias entre organizaciones; las alternativas consideradas; y las incertidumbres que permanecen abiertas.

Hay que distinguir entre una autorización que se ha comprobado como ausente, una autorización cuya existencia no se ha podido verificar y una autorización existente cuyo alcance no cubre la transformación considerada. Del mismo modo, la existencia de un acuerdo no demuestra que todos los participantes puedan cumplir sus compromisos en el momento requerido. Cuando la evidencia sea insuficiente, la conclusión debe reflejar esa limitación, no convertirla en una afirmación de ausencia o imposibilidad.

Las relaciones sociales, organizativas e institucionales pueden habilitar, limitar o condicionar la accesibilidad, según la configuración y el contexto. **Su mera existencia no demuestra que haya coordinación efectiva, acuerdo, permiso, autoridad suficiente ni capacidad disponible.** Tampoco permite inferir que la transformación será seleccionada, ejecutada o producirá un resultado determinado. La evaluación debe seguir vinculada al criterio de accesibilidad especificado para el sistema, la transformación y las condiciones consideradas.

El análisis de cómo se coordinan las actividades, cómo se gestionan las interfaces y cómo surgen las interdependencias se desarrolla en el apartado 4.5. Esta separación permite centrar aquí la atención en los actores, los arreglos organizativos y las condiciones institucionales, sin confundirlos con los mecanismos concretos de coordinación.

## 4.5 Coordinación, interfaces e interdependencias

Los apartados anteriores han examinado las condiciones, los recursos, las capacidades, las dependencias, la información, los actores y los arreglos organizativos que pueden intervenir en la accesibilidad de una transformación. El paso siguiente consiste en analizar **cómo interactúan en la práctica los elementos y las actividades implicados**. No basta con identificar quién participa o qué contribución aporta: también hay que determinar cómo se intercambia esa contribución, qué actividades deben alinearse y de qué manera la operación o disponibilidad de un elemento puede afectar a otros.

Conviene mantener separadas tres nociones relacionadas, pero no equivalentes:

- **Interfaz:** punto o límite de interacción entre elementos, funciones o sistemas. Según el caso, puede ser física, funcional, informativa u organizativa. Describir una interfaz requiere especificar qué elementos conecta y qué se intercambia, transfiere o coordina a través de ella.
- **Coordinación:** alineación de actividades, decisiones o acciones de distintos actores o funciones para que sus contribuciones puedan encajar en el contexto considerado. Puede requerir acuerdos sobre secuencia, tiempos, responsabilidades, información o condiciones de intervención.
- **Interdependencia:** situación en la que la operación, disponibilidad o modificación de un elemento puede afectar a otro. Para analizarla hay que identificar qué elemento depende de cuál, en qué dirección y bajo qué condiciones.

Estas nociones se solapan en algunos casos, pero no deben utilizarse como sinónimos. Una interfaz puede existir sin que haya coordinación efectiva; puede haber coordinación entre actividades sin una interfaz técnica directa; y una interdependencia puede estar presente aunque los elementos implicados no interactúen de forma simultánea. Tampoco toda interdependencia constituye una restricción: su efecto depende de la configuración, de las alternativas disponibles y del criterio de accesibilidad aplicado.

### Analizar las interfaces como puntos de interacción

La identificación de una interfaz debe ir más allá de dibujar una conexión entre dos componentes. Hay que precisar qué elementos o funciones interactúan, qué información, materia, energía, servicio o decisión atraviesa el límite, qué formato o condiciones se requieren y quién es responsable de mantener la interacción cuando resulte pertinente.

La naturaleza de la interfaz depende de la arquitectura del sistema y del análisis que se esté realizando. Por ejemplo, una conexión física entre un dispositivo y una instalación no plantea las mismas cuestiones que el intercambio de datos entre una plataforma y un sistema de análisis. Una interfaz organizativa, por su parte, puede establecer cómo se transfiere una solicitud o quién recibe una decisión. En cada caso deben identificarse las propiedades relevantes, sin asumir que una conexión definida garantiza compatibilidad, interoperabilidad o funcionamiento conjunto.

El *NASA Systems Engineering Handbook* trata la identificación de sistemas externos y habilitadores y la gestión de interfaces como prácticas de ingeniería de sistemas, incluyendo interfaces relevantes para la arquitectura y su gestión organizativa (§4.1.2, pp. 62–63; §6.3, pp. 156–159). Esta referencia proporciona contexto para examinar y gestionar interfaces en proyectos de ingeniería; no establece una definición TGCV ni una clasificación universal de todas las interfaces. [Hirshorn, Voss y Bromley (2016)](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-009)

### Examinar qué coordinación requiere la transformación

La coordinación se refiere a la relación práctica entre actividades y decisiones, no a la mera existencia de actores, acuerdos o canales de comunicación. Para una transformación concreta conviene preguntar:

- qué actividades deben alinearse y cuáles pueden realizarse de forma independiente;
- qué orden o ventana temporal requiere cada contribución;
- quién debe comunicar, confirmar o autorizar cada paso;
- qué información debe estar disponible para los demás participantes y en qué momento;
- qué ocurre si una actividad se retrasa, cambia o no puede realizarse;
- qué mecanismos alternativos permitirían ajustar la operación.

Estas preguntas no presuponen que toda transformación requiera coordinación compleja ni que exista un único mecanismo adecuado. La coordinación necesaria puede ser mínima en una configuración y crítica en otra. Además, un procedimiento documentado o una reunión programada no demuestran por sí solos que las actividades estén efectivamente alineadas cuando se necesitan. La evidencia debe referirse a las condiciones y al momento relevantes para la transformación examinada.

### Especificar las interdependencias

Una interdependencia debe describirse indicando qué elemento o actividad puede afectar a cuál, mediante qué contribución y bajo qué condiciones. También conviene examinar si el efecto es recíproco o asimétrico, si se produce de forma directa o a través de otros elementos, y si existen alternativas que reduzcan o eviten esa dependencia.

En el ejemplo de inspección remota de la tubería que se desarrolla a continuación, la disponibilidad de la plataforma de monitorización puede depender de un servicio externo de comunicaciones. Si ese servicio deja de estar disponible, la transferencia o el análisis de las imágenes de la tubería podría verse afectado. Sin embargo, no debe concluirse que la inspección sea imposible sin comprobar si existe almacenamiento local, otro canal de transmisión o un procedimiento alternativo que satisfaga el criterio definido. La interdependencia identifica una posible vía de influencia; no determina por sí sola que exista un bloqueo.

La distinción entre dependencia e interdependencia también ayuda a evitar afirmaciones demasiado amplias. Que un elemento necesite una contribución de otro no significa que ambos dependan mutuamente en el mismo grado. La dirección, el alcance y las condiciones de la relación deben especificarse en lugar de inferirse a partir de la proximidad, la conexión o la pertenencia a una misma red.

### Aplicar las distinciones a la inspección remota de una tubería

Considérese el equipo que pretende inspeccionar remotamente un tramo de tubería. El dispositivo transmite imágenes a una plataforma de monitorización, que constituye una interfaz técnica entre el equipo de inspección y el sistema que recibe los datos. El proveedor del dispositivo y el equipo de mantenimiento deben acordar cuándo se realizará la inspección y cómo se coordinará con la ventana de acceso de la instalación. A su vez, la disponibilidad de la plataforma puede depender de un servicio externo de comunicaciones.

Son cuestiones diferentes. La interfaz técnica exige comprobar que los sistemas pueden intercambiar los datos necesarios en las condiciones previstas. La coordinación exige comprobar que las actividades y decisiones de los participantes encajan en el tiempo y en las condiciones operativas. La interdependencia exige examinar cómo la disponibilidad del servicio de comunicaciones puede afectar a la plataforma y qué alternativas existen si falla.

| Dimensión | Pregunta de análisis | Evidencia o comprobación pertinente |
|---|---|---|
| Interfaz | ¿Qué elementos interactúan y qué se intercambia a través del límite? | Especificaciones, formatos, compatibilidad, pruebas de conexión y responsabilidades de mantenimiento. |
| Coordinación | ¿Qué actividades o decisiones deben alinearse, por quién y cuándo? | Planes de trabajo, confirmaciones, autorizaciones, secuencias y disponibilidad efectiva de participantes. |
| Interdependencia | ¿Qué elemento puede afectar a otro y bajo qué condiciones? | Dependencias técnicas u operativas, condiciones del servicio, registros de disponibilidad y alternativas. |
| Respuesta ante cambios | ¿Qué sucede si una interfaz falla, una actividad se retrasa o una contribución deja de estar disponible? | Procedimientos alternativos, sustitutos, márgenes temporales y condiciones para reconfigurar la operación. |

La tabla organiza preguntas para este caso hipotético; no es una lista universal ni afirma que las interfaces, acuerdos o alternativas descritos estén implementados o disponibles. Cada conclusión requiere evidencia adecuada a la configuración y al criterio de accesibilidad considerados.

![Tres conexiones diferenciadas muestran la transferencia de imágenes a la plataforma, el acuerdo de horario entre equipos y la dependencia de la plataforma respecto del servicio de comunicaciones.](../../../assets/diagrams/TV-DIA-085/source/interfaces-coordination-interdependence.es.svg)

*Figura 4.7. Interfaces, coordinación e interdependencias.*

### Registrar interacciones y límites de la conclusión

El análisis debe dejar constancia de las interfaces relevantes y de sus extremos; de lo que se intercambia a través de ellas; de las actividades y decisiones que requieren coordinación; de las interdependencias identificadas, incluida su dirección y sus condiciones; de las alternativas consideradas; y de la evidencia que respalda cada afirmación. También debe registrar los aspectos no verificados y distinguir entre una interacción que se ha comprobado que no funciona, una que no se ha podido probar y otra cuya existencia o condiciones siguen siendo desconocidas.

Las interfaces y las interdependencias pueden introducir condiciones, restricciones o puntos de fallo relevantes para una transformación. Pero no todas lo hacen, ni sus efectos pueden deducirse únicamente de la existencia de una conexión o relación. Del mismo modo, identificar un mecanismo de coordinación no demuestra que opere eficazmente en el momento requerido. Cuando la evidencia no permita resolver estas cuestiones, la accesibilidad debe permanecer no identificada en el alcance correspondiente, en lugar de concluir que la transformación es imposible.

Este análisis tampoco decide qué transformación debe preferirse, seleccionarse o ejecutarse. Se limita a examinar cómo las interacciones entre elementos y actividades pueden condicionar el cumplimiento del criterio de accesibilidad especificado. El apartado siguiente profundiza en las restricciones, los cuellos de botella y los requisitos en competencia que pueden surgir en estas configuraciones.

## 4.6 Restricciones, cuellos de botella y requisitos en competencia

Los apartados anteriores han examinado distintas condiciones que pueden intervenir en la accesibilidad de una transformación. En este punto conviene precisar **qué limita realmente las alternativas disponibles, cuándo una limitación se convierte en un cuello de botella y cómo tratar los requisitos que no pueden satisfacerse simultáneamente o que generan tensiones entre sí**. El análisis no consiste en reunir todos los factores desfavorables, sino en determinar su efecto respecto de una transformación candidata, un sistema y unas condiciones especificadas.

El capítulo 1 (§1.8) ya introdujo las distinciones entre restricciones, cuellos de botella, requisitos, objetivos de rendimiento y preferencias. Aquí no se vuelven a definir: se aplican al examen de una transformación concreta y a la determinación de qué condiciones afectan a su admisibilidad. Estas categorías están relacionadas, pero no son intercambiables.

### Determinar qué tipo de límite se está observando

Una restricción reduce las alternativas, acciones o condiciones de operación disponibles, o limita el rendimiento o los resultados que pueden alcanzarse en una situación determinada. Para analizarla hay que especificar qué limita, respecto de qué transformación u objetivo, bajo qué condiciones y con qué evidencia. Una misma condición puede ser restrictiva para una transformación y no serlo para otra.

No toda dificultad observada constituye una restricción efectiva. Conviene distinguir, al menos, entre:

- **Límites obligatorios o no negociables en el marco considerado:** por ejemplo, una prohibición legal aplicable, una condición de seguridad que debe cumplirse o una autorización sin la cual no puede realizarse una intervención. Su carácter obligatorio depende de la regla y del marco de decisión pertinentes.
- **Límites de recursos y capacidad operativa:** disponibilidad insuficiente de personal, equipos, presupuesto, tiempo, energía o capacidad de procesamiento. Pueden restringir la transformación en una configuración y dejar de hacerlo si se movilizan recursos adicionales o se modifica la operación.
- **Reglas y políticas organizativas:** procedimientos, prioridades, criterios de acceso o condiciones contractuales que limitan lo que una organización permite o puede realizar. Debe comprobarse su vigencia, alcance y aplicabilidad, sin asumir que toda política tiene el mismo carácter que una obligación legal o un requisito obligatorio.
- **Supuestos e incertidumbres:** condiciones adoptadas para el análisis o aspectos cuyo valor, existencia o efecto no se conoce suficientemente. Pueden influir en la conclusión, pero no deben presentarse automáticamente como restricciones comprobadas.

Esta distinción evita convertir cualquier escasez, dificultad, política o incertidumbre en una imposibilidad. Una limitación de recursos puede ser real en el momento considerado, pero contingente; una regla puede ser modificable por quien tenga autoridad; y una incertidumbre puede requerir información adicional antes de concluir si existe una restricción. Del mismo modo, una condición que no se ha verificado no equivale a una condición ausente.

### Identificar cuándo una limitación es un cuello de botella

Un cuello de botella es una limitación que restringe de manera significativa el rendimiento, la capacidad operativa o el flujo del sistema respecto de una transformación u objetivo especificado y bajo unas condiciones determinadas. No es una propiedad absoluta de un componente ni un sinónimo de cualquier restricción.

Para identificarlo hay que explicar:

- qué transformación, flujo u objetivo se está examinando;
- qué elemento, capacidad, proceso o condición limita su consecución;
- cómo se transmite esa limitación al funcionamiento del conjunto;
- qué evidencia muestra que el efecto es significativo en las condiciones consideradas;
- qué otras limitaciones o rutas alternativas podrían alterar la conclusión.

Un elemento con menor capacidad nominal que otros no es necesariamente el cuello de botella relevante. Puede existir capacidad redundante, una ruta alternativa o una demanda que no llegue a utilizar el recurso. A la inversa, una limitación aparentemente pequeña puede ser determinante si afecta a una actividad indispensable y no existen sustitutos viables. La identificación depende de la configuración, de la transformación y del objetivo considerados.

Tampoco debe inferirse que un único cuello de botella explique todo el comportamiento del sistema. Puede haber varias limitaciones simultáneas, y la que resulta dominante para una transformación puede no serlo para otra. Si se modifica la configuración o se alivia una limitación, otra puede adquirir mayor importancia; pero ese desplazamiento debe comprobarse, no darse por supuesto.

### Diferenciar restricciones, requisitos, objetivos y preferencias

Las restricciones y los requisitos desempeñan funciones distintas en el análisis. Una restricción delimita las alternativas, acciones o condiciones disponibles. Un requisito expresa una condición, capacidad o característica que una solución debe satisfacer para ser aceptable dentro de un marco de decisión. Un objetivo de rendimiento expresa un resultado o nivel que se pretende alcanzar o mejorar. Una preferencia permite comparar alternativas que ya cumplen los requisitos aplicables, según la importancia atribuida a determinados atributos.

La distinción es importante cuando se evalúa si una transformación satisface las condiciones de admisibilidad. Un objetivo ambicioso no debe convertirse sin justificación en un umbral obligatorio; una preferencia no debe presentarse como una prohibición; y el incumplimiento de un requisito obligatorio aplicable no queda compensado automáticamente por un mejor resultado en otro criterio. El carácter obligatorio de un requisito depende del marco de decisión, de su fuente y de las condiciones en las que resulta aplicable.

En la práctica, los requisitos pueden proceder de fuentes diferentes: legislación y regulación, condiciones de seguridad, especificaciones técnicas, contratos, políticas organizativas o criterios establecidos para aceptar una solución. Antes de tratarlos como incompatibles hay que comprobar que se refieren al mismo sistema, alcance, periodo, configuración y escenario de operación. Dos requisitos que parecen entrar en conflicto pueden aplicarse a contextos distintos o admitir una solución mediante una configuración alternativa. Si el conflicto persiste y ambos son obligatorios, no corresponde resolverlo ponderándolos como preferencias: habrá que identificar la autoridad competente y determinar si alguno puede modificarse legítimamente, si existe una alternativa admisible o si la transformación no satisface el marco vigente.

La ingeniería de sistemas ofrece prácticas para explicitar expectativas, restricciones y requisitos técnicos, gestionar su trazabilidad y examinar alternativas. El *NASA Systems Engineering Handbook* trata las expectativas de las partes interesadas y las restricciones del proyecto (§4.1.1.2.2, pp. 55–56), los requisitos técnicos (§4.2, pp. 63–72) y la gestión de requisitos (§6.2, pp. 150–155). Estas referencias respaldan prácticas de ingeniería para identificar y gestionar requisitos y límites; no establecen las distinciones conceptuales de TGCV ni una regla universal para resolver cualquier conflicto. [Hirshorn, Voss y Bromley (2016)](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-009)

### Aplicar el análisis a la inspección remota de una tubería

Considérese la transformación candidata de inspeccionar remotamente un tramo de tubería dentro de una ventana operativa determinada. El análisis podría identificar una autorización de acceso y una condición de seguridad como requisitos obligatorios; una disponibilidad limitada de personal especializado como restricción de recursos; y la capacidad de procesar las imágenes dentro del plazo como posible limitación operativa.

No todos estos factores constituyen necesariamente cuellos de botella. La falta de personal solo sería un cuello de botella para esta inspección si limita de manera significativa la posibilidad de realizarla en la ventana considerada y no existe un sustituto o una alternativa viable. La capacidad de procesamiento podría ser más relevante si el volumen de imágenes y el plazo requerido superan lo que la plataforma puede gestionar. La identificación exige datos sobre la configuración y las condiciones reales, no solo una comparación aislada de capacidades nominales.

También pueden aparecer requisitos o criterios en tensión. Por ejemplo, la operación podría tener que respetar simultáneamente una ventana de acceso breve, un nivel mínimo de cobertura de inspección y un límite de interrupción del servicio. Si todos son obligatorios, habría que determinar si existe una configuración que los satisfaga conjuntamente. Si alguno expresa un objetivo o una preferencia, podrá evaluarse el grado de consecución o el compromiso aceptable, sin rebajar implícitamente los requisitos obligatorios.

| Elemento de análisis | Pregunta | Qué debe comprobarse |
|---|---|---|
| Restricción | ¿Qué alternativas, acciones o condiciones quedan limitadas? | Fuente, alcance, condiciones de aplicación y evidencia de su efecto. |
| Cuello de botella | ¿Qué limitación restringe significativamente la inspección respecto del objetivo y la ventana considerados? | Efecto sobre el conjunto, capacidad efectiva, demanda y alternativas disponibles. |
| Requisito | ¿Qué condiciones deben cumplirse para que la inspección sea aceptable? | Fuente, carácter obligatorio, criterio de aceptación y autoridad competente. |
| Objetivo de rendimiento | ¿Qué resultado o nivel se pretende alcanzar? | Indicador pertinente y grado de consecución esperado. |
| Preferencia | ¿Qué atributos se valoran más al comparar alternativas admisibles? | Prioridades, importancia relativa y compromisos aceptables. |
| Incertidumbre o supuesto | ¿Qué condición no está verificada o se ha adoptado para el análisis? | Evidencia pendiente, justificación y efecto sobre la conclusión. |

La tabla organiza el análisis del caso hipotético; no es una taxonomía exhaustiva ni determina de antemano qué factores son obligatorios, restrictivos o dominantes. Esas conclusiones dependen de la evidencia y del marco de decisión aplicables.

![Ventana de acceso, cobertura mínima y límite de interrupción convergen en la evaluación conjunta. El posible cuello de botella se examina en la configuración concreta y las preferencias se aplican entre opciones admisibles.](../../../assets/diagrams/TV-DIA-086/source/constraints-and-competing-requirements.es.svg)

*Figura 4.8. Restricciones y requisitos en competencia.*

### Utilizar modelos formales sin confundirlos con el sistema real

Un modelo formal de acciones puede ayudar a representar que una acción solo es aplicable cuando se cumplen determinadas precondiciones en un estado simbólico declarado. El *Planning Domain Description Language* (PDDL, lenguaje de descripción de dominios de planificación) permite representar dominios de planificación y acciones parametrizadas. En PDDL2.1, la extensión de PDDL descrita en la referencia citada, los esquemas de acción incluyen parámetros, precondiciones y efectos, y su aplicabilidad se evalúa respecto del estado representado [Fox y Long (2003)](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-016). Esta estructura permite ilustrar de manera acotada cómo una condición puede delimitar la aplicabilidad de una acción.

Sin embargo, la representación depende de los objetos, predicados, reglas y supuestos incluidos en el modelo. No recoge automáticamente todas las restricciones materiales, institucionales, temporales o informativas de un sistema real. Una auditoría metodológica interna examinó PDDL como candidato formal, pero concluyó que no se había identificado un puente válido hacia un dominio empírico longitudinal independiente y listo para ejecución. Por tanto, este ejemplo debe entenderse como analogía formal y no como evidencia empírica, implementación universal de TGCV ni validación de la accesibilidad en sistemas reales.

### Registrar el alcance y los límites de la conclusión

Para cada restricción o requisito relevante conviene registrar su fuente, alcance, condiciones de aplicación, carácter obligatorio cuando corresponda, evidencia disponible, incertidumbres, alternativas y relación con la transformación candidata. Si se identifica un cuello de botella, también debe documentarse el objetivo respecto del que se considera limitante y la evidencia de su efecto sobre el conjunto.

La conclusión debe distinguir entre una transformación cuyo criterio de accesibilidad no se satisface bajo las condiciones especificadas, una situación en la que no se ha identificado una configuración admisible y otra en la que la evidencia es insuficiente para determinarlo. No debe inferirse imposibilidad general a partir de una restricción contextual, ni accesibilidad a partir de la mera existencia de una alternativa no verificada.

El análisis de restricciones, cuellos de botella y requisitos en competencia permite delimitar con mayor precisión las condiciones bajo las que una transformación puede considerarse accesible. No determina qué alternativa debe preferirse, ni demuestra que vaya a seleccionarse, ejecutarse o producir un resultado o valor. El apartado siguiente examina cómo las capacidades pueden combinarse o complementarse, y por qué esa combinación tampoco garantiza por sí sola la suficiencia de una configuración.

## 4.7 Complementariedad y combinaciones de capacidades

Una transformación candidata puede depender de varias condiciones y capacidades que deben estar disponibles de forma conjunta. Sin embargo, identificar varios elementos necesarios o relevantes no basta para concluir que se complementan, que su combinación es suficiente o que el sistema adquiere una capacidad efectiva. El análisis debe examinar **qué aporta cada elemento, cómo interactúan sus contribuciones y qué cambia cuando se consideran en una misma configuración**.

El capítulo 1 (§§1.4 y 1.8) ya introdujo la capacidad del sistema y la importancia de razonar sobre el conjunto, no solo sobre sus componentes. El apartado 4.2 examinó recursos, capacidades y dependencias; los apartados 4.5 y 4.6 trataron interfaces, interdependencias y restricciones. Aquí el foco es distinto: analizar qué ocurre cuando varias contribuciones se consideran conjuntamente respecto de una transformación concreta. No se propone una nueva definición de capacidad ni una taxonomía universal de combinaciones.

### No toda combinación implica complementariedad

Varias capacidades pueden concurrir en una misma transformación sin que exista complementariedad entre ellas. Conviene distinguir, como posibilidades analíticas dependientes del caso:

- **Contribuciones conjuntamente necesarias:** dos o más condiciones deben cumplirse para que la transformación sea admisible. Que sean necesarias en conjunto no demuestra que sus efectos se refuercen mutuamente.
- **Complementariedad:** la contribución de un elemento aumenta o mejora la contribución que otro puede aportar respecto de un resultado especificado. La relación debe observarse o justificarse en el dominio considerado; no se deduce de la mera presencia simultánea de los elementos.
- **Sustitución:** una capacidad, recurso o procedimiento puede reemplazar total o parcialmente la contribución de otro bajo determinadas condiciones. La sustitución puede estar limitada por alcance, calidad, coste, tiempo o requisitos obligatorios.
- **Redundancia:** existen contribuciones alternativas o duplicadas que pueden proporcionar continuidad, tolerancia a fallos o margen operativo. Su presencia no implica que ambas sean necesarias para cada ejecución.
- **Conflicto o interferencia:** la combinación puede generar incompatibilidades, competencia por recursos, cargas adicionales o efectos que reduzcan la contribución conjunta.

Estas posibilidades no constituyen categorías mutuamente excluyentes ni una clasificación exhaustiva. Una configuración puede combinar, por ejemplo, complementariedad entre dos capacidades y redundancia entre dos canales alternativos. También puede ser complementaria para un objetivo y conflictiva para otro.

La complementariedad merece especial cuidado porque suele asociarse a la idea de que el conjunto produce más que la suma de sus partes. En la literatura empírica sobre organizaciones, Ennen y Richter (2010) revisan estudios que examinan interacciones entre recursos y elementos organizativos. Su revisión encuentra ejemplos en los que la combinación adecuada de recursos heterogéneos genera rendimientos adicionales a los que producirían por separado, pero también recoge resultados empíricos mixtos para determinadas prácticas organizativas y advierte que no existe una teoría general capaz de predecir qué elementos serán complementarios ni bajo qué condiciones aparecerá esa relación. Por tanto, la revisión respalda la relevancia de estudiar combinaciones en contextos concretos; no establece una ley universal ni una medida general de complementariedad aplicable a TGCV. [Ennen y Richter (2010)](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-012)

![Cinco esquemas distinguen necesidad conjunta, complementariedad, sustitución, redundancia y conflicto, con preguntas para evaluar cada relación.](../../../assets/diagrams/TV-DIA-087/source/capability-combinations.es.svg)

*Figura 4.9. Combinaciones de capacidades.*

### Analizar la contribución conjunta

Para examinar una combinación conviene especificar:

1. **La transformación y el resultado de referencia.** Qué se pretende hacer y qué criterio permite evaluar si la configuración puede contribuir a ello.
2. **Las contribuciones requeridas.** Qué aporta cada capacidad, recurso, función o condición y qué evidencia respalda esa atribución.
3. **La relación entre contribuciones.** Si son conjuntamente necesarias, complementarias, sustituibles, redundantes, conflictivas o si su relación todavía no está identificada.
4. **Las condiciones de integración.** Qué interfaces, coordinación, secuencia temporal, información, compatibilidad o dependencias hacen posible que las contribuciones se articulen.
5. **La suficiencia de la configuración.** Qué otras condiciones pueden seguir faltando y qué criterio debe satisfacerse para considerar admisible la transformación.

El análisis debe distinguir entre la existencia de una capacidad, su disponibilidad en el momento requerido y su contribución efectiva dentro de la configuración. También debe considerar si los elementos pueden operar simultáneamente, si requieren una secuencia determinada, si compiten por un recurso compartido o si dependen de condiciones externas. Una lista de capacidades no describe por sí sola cómo funcionan conjuntamente.

### Aplicar el análisis a la inspección remota de una tubería

Considérese de nuevo la inspección remota de un tramo de tubería. La configuración hipotética puede incluir un dispositivo de captura de imágenes, una persona capaz de operarlo e interpretar la información, un canal de transmisión y una plataforma de análisis. Cada elemento puede aportar algo diferente, pero su presencia no garantiza que la inspección cumpla el criterio establecido.

Por ejemplo, podría existir una relación complementaria entre la calidad de las imágenes y la capacidad del personal para interpretarlas: imágenes más claras pueden facilitar la identificación de defectos, mientras que la experiencia del personal puede permitir extraer información relevante de imágenes que, por sí solas, no ofrecen una conclusión suficiente. Esta es una hipótesis ilustrativa sobre una posible interacción, no un resultado empírico demostrado para la inspección de tuberías. Para sostenerla habría que definir qué se entiende por calidad de imagen e interpretación adecuada, especificar el resultado de inspección y aportar evidencia de que la contribución conjunta supera la que cabría esperar de cada elemento por separado.

En cambio, un almacenamiento local podría sustituir temporalmente a la transmisión continua si permite conservar las imágenes y transferirlas después sin incumplir el plazo ni otros requisitos. Dos canales de comunicación podrían aportar redundancia si uno mantiene la transferencia cuando el otro falla. Pero si ambos dependen de la misma infraestructura externa, esa redundancia podría ser solo aparente. Asimismo, el dispositivo y la plataforma podrían entrar en conflicto si utilizan formatos incompatibles o si la resolución de captura excede la capacidad de procesamiento disponible.

| Relación posible | Pregunta para el caso | Evidencia que permitiría evaluarla |
|---|---|---|
| Contribuciones conjuntamente necesarias | ¿Qué elementos o condiciones deben estar presentes para satisfacer el criterio de inspección? | Criterio explícito, especificaciones y pruebas de cada condición. |
| Complementariedad | ¿La contribución de un elemento mejora la que otro puede aportar? | Comparación de resultados con contribuciones separadas y combinadas, manteniendo explícitas las condiciones relevantes. |
| Sustitución | ¿Puede otra capacidad o procedimiento cubrir la función si falla el elemento previsto? | Prueba de la alternativa frente al mismo criterio, plazo y restricciones. |
| Redundancia | ¿Existe una vía alternativa que mantenga la función ante un fallo? | Análisis de fallos y verificación de que las alternativas no comparten la misma dependencia crítica. |
| Conflicto o interferencia | ¿La combinación introduce incompatibilidades o competencia por recursos? | Pruebas de integración, capacidad disponible, secuencias operativas y registros de incidencias. |

La tabla no determina qué relación existe en el caso real. Organiza preguntas que requieren evidencia específica. Una combinación puede parecer complementaria desde el punto de vista técnico y no serlo respecto del criterio de inspección elegido; también puede resultar suficiente para una inspección preliminar, pero no para una inspección que exija mayor cobertura o precisión.

### La combinación no demuestra suficiencia

Incluso cuando varias capacidades se complementan, su combinación puede no satisfacer el criterio de accesibilidad. Puede faltar una autorización, una condición de seguridad, información adecuada, una ventana operativa o una interfaz compatible. También puede ocurrir que las contribuciones existan, pero no estén disponibles en el momento necesario o no puedan integrarse en la configuración considerada.

Por ello, deben mantenerse separadas tres preguntas:

- **¿Qué capacidades y condiciones existen?** Identifica los elementos y contribuciones potenciales.
- **¿Cómo se relacionan cuando se combinan?** Examina complementariedad, sustitución, redundancia, conflicto y dependencias.
- **¿La configuración satisface el criterio de accesibilidad?** Evalúa la combinación completa frente a las condiciones y al predicado especificados.

La respuesta a una pregunta no resuelve automáticamente las otras. En particular, la complementariedad no es una prueba de suficiencia, y una configuración que satisface un criterio de accesibilidad no demuestra por sí misma que vaya a seleccionarse, ejecutarse o generar valor.

### Registrar las combinaciones y lo que sigue sin determinarse

Para que el análisis sea revisable, conviene registrar la transformación candidata, el sistema y la configuración considerados; las contribuciones atribuidas a cada elemento; la relación propuesta entre ellas y su justificación; las condiciones de disponibilidad e integración; las alternativas o sustitutos; los conflictos y dependencias compartidas; el criterio de accesibilidad; y la evidencia que respalda o limita la conclusión.

Cuando la complementariedad sea solo plausible, debe registrarse como hipótesis o cuestión pendiente, no como propiedad demostrada de la configuración. Si no se conoce el efecto conjunto, la conclusión adecuada es que la relación no está identificada. La ausencia de evidencia de complementariedad tampoco demuestra que las capacidades sean independientes o incompatibles.

El análisis de combinaciones permite comprender mejor cómo distintas contribuciones pueden participar en la accesibilidad de una transformación. No establece que la combinación produzca necesariamente una nueva capacidad, una mejora neta o valor. El apartado siguiente examina cómo los cambios en las condiciones pueden modificar la evaluación del conjunto de transformaciones accesibles, manteniendo separadas esas posibilidades de sus efectos sobre la alcanzabilidad y las trayectorias.

## 4.8 Cambios en las condiciones y reconfiguración de las posibilidades

Las condiciones bajo las que se evalúa una transformación no son necesariamente estables. Pueden cambiar el estado de los recursos, la disponibilidad de capacidades, el acceso al conocimiento, las relaciones con otros actores, las reglas aplicables, las condiciones operativas o el entorno. También pueden cambiar los requisitos y restricciones que delimitan lo admisible. Por ello, una transformación que no satisfacía un criterio de accesibilidad en una configuración puede llegar a satisfacerlo en otra; y una transformación previamente accesible puede dejar de serlo.

Para determinar si se ha reconfigurado el conjunto de transformaciones accesibles no basta con constatar que algo ha cambiado. Es necesario hacer explícitos el sistema examinado, la transformación candidata, el criterio de accesibilidad y las condiciones bajo las que se realiza cada evaluación. Si esos elementos cambian simultáneamente y no se distinguen, puede resultar imposible saber qué explica la diferencia observada.

### Qué puede cambiar en la evaluación de accesibilidad

Un cambio en una condición puede eliminar una limitación, introducir otra, modificar la contribución de un recurso o alterar la compatibilidad entre elementos. También puede no afectar al criterio relevante. No debe suponerse que todo cambio de condición modifica necesariamente la accesibilidad.

La comparación puede conducir, por ejemplo, a cuatro conclusiones descriptivas:

- **Una transformación pasa a ser accesible:** no satisfacía el criterio en la configuración anterior, pero sí lo satisface en la nueva.
- **Una transformación deja de ser accesible:** satisfacía el criterio anteriormente, pero ya no lo satisface.
- **La accesibilidad se mantiene:** el cambio de condiciones no altera la evaluación respecto del criterio considerado.
- **El cambio no puede determinarse:** la información disponible no permite establecer si la transformación satisface el criterio en una o ambas configuraciones.

Estas expresiones describen el resultado de una comparación concreta; no constituyen una clasificación exhaustiva ni implican que una condición sea la causa única de la diferencia. Pueden cambiar varias condiciones a la vez, producirse interacciones o persistir incertidumbre sobre la configuración efectiva.

### Comparar configuraciones sin confundir cambio y explicación

Una comparación rigurosa debe hacer visibles, al menos, los siguientes aspectos:

| Aspecto | Pregunta de análisis |
|---|---|
| Referencia temporal | ¿Qué momento o periodo corresponde a cada configuración? |
| Sistema y alcance | ¿Se mantiene el mismo sistema de interés y el mismo límite de análisis? |
| Transformación candidata | ¿Se evalúa la misma transformación, descrita con igual precisión? |
| Criterio | ¿Se aplica el mismo criterio de accesibilidad en ambas situaciones? |
| Condiciones | ¿Qué condiciones han cambiado y cuáles permanecen? |
| Configuración conjunta | ¿Cómo interactúan los cambios con los recursos, capacidades, dependencias y restricciones restantes? |
| Evidencia | ¿Qué observaciones respaldan cada evaluación y qué aspectos siguen siendo desconocidos? |

Mantener constante el criterio no significa que todas las condiciones deban permanecer iguales: precisamente se pretende examinar qué ocurre cuando algunas cambian. Significa evitar que se modifique inadvertidamente la regla utilizada para decidir si la transformación está disponible. Si cambia el propio criterio o el alcance del sistema, esa modificación debe identificarse y justificarse por separado.

Tampoco debe atribuirse automáticamente el resultado a la condición más visible. Una nueva herramienta puede coincidir con una mejora de conectividad, una modificación de permisos, formación del personal o cambios en los procedimientos. La comparación puede mostrar que la accesibilidad difiere entre configuraciones sin identificar cuál de esos cambios explica la diferencia. La atribución causal requiere análisis adicional y evidencia adecuada; no se obtiene únicamente observando una secuencia temporal.

![Dos configuraciones se evalúan con la misma candidata y el mismo criterio. La comparación puede mostrar ganancia, pérdida, ausencia de cambio o indeterminación, sin atribuir causalidad a cambios concurrentes.](../../../assets/diagrams/TV-DIA-088/source/changing-conditions-and-reassessment.es.svg)

*Figura 4.10. Cambio de condiciones y reevaluación.*

### Ejemplo: cambios en la inspección remota de una tubería

Supongamos que la inspección remota de un tramo de tubería requiere obtener imágenes, transmitirlas o disponer de ellas localmente, analizarlas y producir un informe que satisfaga un criterio técnico previamente establecido.

En una primera configuración, el equipo dispone de una cámara adecuada y de personal capacitado, pero la conectividad no permite transferir las imágenes dentro de la ventana operativa requerida. La inspección remota, tal como se ha definido, no satisface entonces el criterio de accesibilidad. Más adelante se habilita un canal alternativo de transmisión. Si las demás condiciones relevantes siguen siendo adecuadas y se verifica que el nuevo canal permite completar la transferencia dentro de la ventana establecida, la transformación puede pasar a considerarse accesible bajo esa nueva configuración.

Sin embargo, la mera instalación del canal alternativo no basta para concluirlo. La cobertura puede ser irregular, el volumen de imágenes puede exceder la capacidad disponible, el procedimiento puede no permitir almacenamiento local o el personal puede no estar autorizado para utilizar el canal. También es posible que la alternativa ya existiera y que el cambio relevante fuera una modificación del procedimiento o de los permisos. La evaluación debe atender a la configuración efectiva y a la evidencia, no solo a la presencia de una nueva tecnología.

El movimiento inverso también es posible. Una inspección que antes satisfacía el criterio puede dejar de hacerlo si se pierde el acceso al tramo, se retira una autorización, deja de estar disponible un recurso indispensable o cambian las condiciones de seguridad. No obstante, la pérdida de un recurso concreto no demuestra por sí sola que la transformación haya dejado de ser accesible si existe un sustituto o un procedimiento alternativo que satisface el mismo criterio.

### Reconfiguración de posibilidades y evolución posterior

Una modificación del conjunto de transformaciones accesibles cambia lo que el sistema tiene disponible bajo las condiciones examinadas. No determina qué opción se elegirá, si se intentará realizar, si llegará a ejecutarse ni qué resultado producirá. Tampoco demuestra por sí sola que se haya iniciado una trayectoria distinta.

La relación entre posibilidades accesibles, elecciones, transiciones efectivas y trayectorias se estudia en el capítulo siguiente. Del mismo modo, que una transformación nueva llegue a ser accesible no implica que genere valor: su relevancia depende de qué se haga con esa posibilidad, de los resultados que se produzcan y de cómo se valoren en el contexto correspondiente. Estas distinciones se desarrollan en el capítulo 6.

El análisis debe concluir en el nivel que permite la evidencia: qué transformaciones parecen haber ganado o perdido accesibilidad, cuáles mantienen su situación y cuáles no pueden evaluarse con suficiente fundamento. Cuando los cambios concurrentes impiden identificar la contribución de una condición concreta, esa limitación debe permanecer explícita. Así se describe la reconfiguración de las posibilidades sin convertir una comparación de accesibilidad en una afirmación no demostrada sobre causalidad, trayectorias o valor.

## 4.9 Síntesis del capítulo y preguntas de reflexión

El análisis de la accesibilidad de una transformación exige examinar las condiciones concretas bajo las que podría estar al alcance de un sistema. No basta con describir una transformación candidata ni con identificar recursos o capacidades que parezcan relevantes: es necesario determinar cómo intervienen las condiciones, relaciones y restricciones en el cumplimiento de un criterio explícito.

A lo largo del capítulo hemos distinguido las condiciones necesarias, habilitantes y limitantes; examinado la disponibilidad efectiva de recursos y capacidades y las dependencias que pueden condicionarla; y considerado el papel de la información, el conocimiento, las relaciones organizativas e institucionales, las interfaces, la coordinación y la interdependencia. También hemos analizado restricciones, cuellos de botella, requisitos en competencia y combinaciones de capacidades, sin asumir que la presencia o combinación de elementos garantice por sí misma la accesibilidad.

Estas dimensiones son perspectivas de análisis, no una taxonomía universal ni una lista que deba aplicarse de forma idéntica a todos los sistemas. Su relevancia depende de la transformación examinada, del criterio de accesibilidad, de la configuración del sistema y del contexto. Por ello, las conclusiones deben explicitar su alcance, la evidencia disponible, los supuestos y las incertidumbres que permanecen.

### Una secuencia para integrar el análisis

Para organizar una evaluación concreta puede resultar útil la siguiente secuencia. Es un recurso didáctico para ordenar preguntas, no una receta universal ni un procedimiento validado. Puede ser necesario volver sobre pasos anteriores cuando aparezcan nuevas dependencias, cambie la delimitación del sistema o se revise la transformación candidata.

1. **Delimitar el sistema:** especificar el sistema, la configuración y el contexto o límite relevante.
2. **Precisar la transformación:** identificar la transformación candidata que se va a evaluar.
3. **Identificar las condiciones:** declarar las condiciones y los límites relevantes para esa transformación.
4. **Examinar recursos y capacidades:** identificar los recursos, las capacidades y las dependencias que pueden intervenir.
5. **Examinar información y conocimiento:** precisar qué información se necesita, cuál está disponible y cómo puede interpretarse y utilizarse.
6. **Analizar el contexto social y organizativo:** identificar los actores, las responsabilidades, los acuerdos, la autoridad y las reglas aplicables.
7. **Analizar interacciones y restricciones:** examinar interfaces, coordinación, interdependencias, restricciones y cuellos de botella.
8. **Examinar combinaciones y cambios:** considerar cómo interactúan las capacidades y qué puede cambiar cuando se reconfiguran las condiciones.
9. **Evaluar y declarar los límites:** valorar la accesibilidad únicamente frente al predicado especificado y la evidencia disponible, explicitando los supuestos y aspectos no determinados.

![Nueve pasos del manuscrito se agrupan en tres filas. Una flecha de retorno permite revisar pasos anteriores al evaluar los límites del análisis.](../../../assets/diagrams/TV-DIA-089/source/integrated-analytical-sequence.es.svg)

*Figura 4.11. Secuencia integrada de análisis.*

### Interpretar el resultado de la evaluación

La conclusión debe distinguir entre tres resultados posibles:

- **Accesibilidad identificada:** las condiciones y la evidencia disponibles permiten determinar que se satisface el predicado de accesibilidad de la transformación candidata.
- **Inaccesibilidad identificada:** el predicado no se satisface bajo la configuración y las condiciones especificadas. Esta conclusión se limita a ese alcance; no demuestra una imposibilidad general bajo cualquier configuración.
- **Accesibilidad no identificada:** la información o la base justificativa disponible no permite determinar si se satisface el predicado.

El tercer resultado es esencial: la insuficiencia de evidencia no demuestra imposibilidad. Estos resultados describen el estado de una evaluación concreta; no constituyen una nueva clasificación ontológica de TGCV.

Los cambios en las condiciones pueden dar lugar a una ampliación, una contracción, una reconfiguración o una sustitución dentro del espacio de transformaciones accesibles. El cambio en el número de transformaciones, por sí solo, no describe necesariamente qué posibilidades se han incorporado, perdido o reemplazado. Además, observar una diferencia entre configuraciones no identifica automáticamente qué cambio la ha causado.

Determinar que una transformación es accesible tampoco demuestra que vaya a seleccionarse, intentarse o ejecutarse, que exista una secuencia para alcanzar un estado determinado o que se produzca una trayectoria concreta. Tampoco demuestra que la transformación genere un resultado valioso ni establece una relación causal entre un cambio en la accesibilidad y la construcción de valor. Esos niveles requieren análisis y evidencia independientes.

### Preguntas de reflexión

**A. Condiciones y dependencias**

1. ¿Qué condiciones son realmente necesarias para la transformación considerada?
2. ¿Qué factores parecen habilitantes, pero no son suficientes por sí solos?
3. ¿Qué dependencias atraviesan el límite del sistema?
4. ¿Qué restricciones son efectivas y cuáles son preferencias o supuestos?

**B. Información y relaciones**

5. ¿Qué información se necesita y cuál está realmente disponible?
6. ¿Quién puede interpretar y utilizar esa información?
7. ¿Una relación identificada demuestra también autoridad, acuerdo o coordinación?
8. ¿Qué interfaces o interdependencias pueden afectar a la transformación?

**C. Combinaciones y cambios**

9. ¿Qué capacidades deben combinarse para que la transformación sea admisible?
10. ¿Existen alternativas, sustituciones o redundancias?
11. ¿Qué condiciones tendrían que cambiar para modificar la evaluación?
12. ¿Podría una reconfiguración introducir nuevas dependencias o restricciones?

**D. Evidencia y límites**

13. ¿Qué evidencia respalda la evaluación de accesibilidad?
14. ¿Qué aspectos se han supuesto y cuáles siguen sin identificarse?
15. ¿Qué información adicional podría cambiar la conclusión?
16. ¿Se mantienen diferenciadas la accesibilidad, la alcanzabilidad, la realización de trayectorias y la construcción de valor?

El análisis de las condiciones permite establecer bajo qué circunstancias una transformación candidata puede satisfacer su predicado de accesibilidad. Sin embargo, identificar una transformación accesible no demuestra que exista una secuencia para alcanzar un estado concreto, que esa secuencia vaya a ejecutarse ni que produzca un resultado valioso.

El capítulo siguiente aborda el nivel analítico posterior: las posibilidades accesibles, las elecciones, las transiciones efectivas, la alcanzabilidad y las trayectorias. La relación dinámica entre estos elementos debe desarrollarse con sus condiciones y límites explícitos, sin convertirla en una afirmación empírica universal. La conexión posterior con los resultados y el valor requiere una evaluación independiente.

## Ejercicio de aplicación

### Evaluar una reconfiguración de posibilidades

Una empresa realiza inspecciones remotas de tuberías. En la configuración inicial, dispone de una cámara adecuada y de personal capacitado, pero la conectividad no permite transferir imágenes dentro de la ventana operativa definida. Posteriormente, la organización instala un canal alternativo de transmisión. En el mismo periodo, revisa el procedimiento de inspección y actualiza las autorizaciones de acceso.

![En la configuración inicial, la cámara y el personal están disponibles, pero el enlace no permite transferir imágenes en plazo. Un segundo panel muestra el canal instalado, el procedimiento revisado y las autorizaciones actualizadas en el mismo periodo.](../../../assets/diagrams/TV-DIA-090/source/remote-inspection-scenario.es.svg)

*Figura 4.12. Escenario de inspección remota.*

Prepara una ficha estructurada de evaluación que incluya:

1. **Sistema y transformación candidata:** delimita el sistema y las configuraciones comparadas, identifica la transformación concreta y establece el criterio que debe satisfacer para considerarse accesible.
2. **Condiciones:** distingue las condiciones necesarias, habilitantes y limitantes para esa transformación, justificando cada atribución.
3. **Recursos, capacidades y dependencias:** identifica las contribuciones necesarias, su disponibilidad efectiva, las dependencias relevantes y las alternativas o sustitutos posibles.
4. **Información y conocimiento:** especifica qué información se necesita, quién debe disponer de ella, su disponibilidad, calidad e interpretabilidad, y las incertidumbres que permanecen.
5. **Actores y relaciones:** identifica actores, funciones, responsabilidades, autoridad, autorizaciones, acuerdos, reglas e interfaces relevantes, así como las necesidades de coordinación.
6. **Restricciones y combinaciones:** examina restricciones, posibles cuellos de botella, requisitos en competencia y combinaciones de capacidades; distingue complementariedad, sustitución, redundancia y conflicto cuando haya base para hacerlo.
7. **Comparación de configuraciones:** determina qué condiciones cambian y cuáles permanecen, evalúa el predicado de accesibilidad en cada configuración e identifica la evidencia necesaria y los aspectos que no pueden darse por supuestos.
8. **Conclusión y límites:** indica, para cada configuración, si la accesibilidad está identificada, si el predicado no se satisface bajo las condiciones especificadas o si la accesibilidad no puede identificarse. Si la comparación muestra una diferencia, considera explicaciones alternativas y explica por qué la secuencia temporal no basta para atribuir causalidad a la instalación del canal, a la revisión del procedimiento o a la actualización de autorizaciones.

**Resultado esperado:** una ficha razonada de evaluación de accesibilidad que explicite las condiciones, los supuestos, la evidencia disponible, las incertidumbres y los límites de la conclusión. El caso es ficticio y no constituye evidencia industrial. El ejercicio es una actividad de aprendizaje, no un procedimiento TGCV validado ni un sustituto de VALUE.

### Guía razonada de resolución

Una posible ficha de evaluación es la siguiente. Contrasta tu respuesta con ella después de realizar el ejercicio.

1. **Sistema y criterio.** Delimita el proceso de inspección, desde la adquisición hasta la recepción de imágenes utilizables dentro de la ventana operativa. La transformación candidata es realizar esa inspección remota bajo los requisitos estipulados; una modalidad que permita procesar imágenes más tarde sería otra candidata si cambia el criterio.
2. **Condiciones.** La transferencia en plazo es necesaria para el criterio elegido; la cámara y el personal capacitado son contribuciones habilitantes, cuya suficiencia no está establecida. La conectividad inicial es limitante. El canal alternativo puede eliminar esa limitación, pero su instalación no demuestra que funcione en plazo.
3. **Recursos y dependencias.** Identifica cámara, personal, alimentación, transmisión y medios de recepción. Comprueba disponibilidad, compatibilidad y capacidad efectiva. El canal alternativo podría sustituir al enlace inicial si satisface los mismos requisitos; no se presume esa equivalencia.
4. **Información.** Se necesitan imágenes con calidad suficiente, datos de identificación y tiempo, requisitos de recepción y registros de transferencia. El personal responsable del análisis debe poder acceder a ellos e interpretarlos. El enunciado no acredita calidad, integridad ni latencia del nuevo canal.
5. **Actores y relaciones.** Identifica las funciones de inspección, comunicaciones, análisis y autorización de acceso. Verifica quién puede autorizar, operar y recibir información, y cómo se coordinan esas funciones. La actualización de autorizaciones no acredita por sí sola que todas sean suficientes o estén vigentes.
6. **Restricciones y combinaciones.** La ventana operativa es un requisito estipulado; la conectividad inicial es un cuello de botella para la transferencia en plazo. Cámara, transmisión y recepción son contribuciones complementarias. Los canales podrían ser sustitutos o aportar redundancia si se verifica su funcionamiento; posibles conflictos de capacidad o seguridad requieren evidencia adicional.
7. **Comparación.** En la configuración inicial no se satisface el criterio de transferencia en plazo. En la posterior cambian el canal, el procedimiento y las autorizaciones; no se acredita que las demás condiciones permanezcan satisfechas. Comprueba mediante pruebas de transferencia, registros, revisión del procedimiento y autorizaciones efectivas si el conjunto de condiciones es suficiente.
8. **Conclusión.** La candidata no es accesible inicialmente bajo el criterio estipulado; en la configuración posterior su accesibilidad es indeterminada con la evidencia disponible. Si se verifican todas las condiciones suficientes, podrá identificarse como accesible. Incluso entonces, la comparación no aislaría el efecto causal del canal respecto del procedimiento y las autorizaciones. No demuestra ejecución, diagnóstico, reparación ni valor.

Esta guía ilustra un razonamiento condicionado por el enunciado, no una evaluación industrial ni un procedimiento validado.

### Autoevaluación del aprendizaje

Comprueba si puedes justificar cada afirmación sin consultar la resolución:

1. Justifico la función de las condiciones necesarias, habilitantes y limitantes.
2. Distingo existencia y disponibilidad efectiva de recursos y capacidades, e identifico dependencias.
3. Identifico la información necesaria, disponible e interpretable y sus incertidumbres.
4. Analizo actores, responsabilidades, autoridad y condiciones institucionales.
5. Distingo interfaces, coordinación e interdependencias.
6. Identifico restricciones, cuellos de botella y requisitos en competencia sin confundirlos con preferencias o supuestos.
7. Justifico complementariedad, sustitución o conflicto sin presuponer accesibilidad.
8. Comparo configuraciones y separo accesibilidad, realización, trayectoria, valor y atribución causal.

Si algún criterio no se cumple, vuelve al apartado correspondiente y revisa tu razonamiento.

## Referencias

- [Hirshorn, S. R., Voss, L. D. y Bromley, L. K. (2016). *NASA Systems Engineering Handbook*.](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-009)
- [International Organization for Standardization e International Electrotechnical Commission (2008). *ISO/IEC 25012:2008 — Data quality model*.](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-010)
- [Hillman, A. J., Withers, M. C. y Collins, B. J. (2009). “Resource Dependence Theory: A Review”.](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-011)
- [Ennen, E. y Richter, A. (2010). “The Whole Is More Than the Sum of Its Parts—Or Is It? A Review of the Empirical Literature on Complementarities in Organizations”.](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-012)
- [Barringer, B. R. y Harrison, J. S. (2000). “Walking a Tightrope: Creating Value Through Interorganizational Relationships”.](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-013)
- [Scott, W. R. (2014). *Institutions and Organizations: Ideas, Interests, and Identities*.](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-014)
- [Ostrom, E. (2005). *Understanding Institutional Diversity*.](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-015)
- [Fox, M. y Long, D. (2003). “PDDL2.1: An Extension to PDDL for Expressing Temporal Planning Domains”.](../back-matter/bm-06-referencias-y-lecturas-adicionales.md#tv-ref-016)
