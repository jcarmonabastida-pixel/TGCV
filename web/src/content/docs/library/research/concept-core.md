---
title: "Concepto y Core"
---

La pregunta planteada en Visión y posicionamiento requiere una representación que distinga el sistema, sus posibilidades de transformación y las consecuencias de sus cambios. Construiremos esa representación paso a paso, desde el sistema hasta el valor.

## Sistema y representación

### ¿Qué necesitamos representar?

![Ilustración conceptual de investigación](/images/research/V03-es.svg)

Retomemos el ejemplo del agente de IA. El agente, sus herramientas y su configuración forman parte del sistema que estudiamos. Las condiciones externas de autorización pueden cambiar sin que se haya ejecutado una tarea. Para explicar qué operaciones quedan disponibles necesitamos distinguir el sistema de la representación de sus posibilidades.

Esta distinción es fruto de una revisión de la arquitectura científica: el espacio accesible depende del sistema y sus condiciones, pero hacerlo explícito resulta indispensable cuando queremos estudiar cómo cambia. No necesitamos postular una entidad ontológica adicional para analizar ese fenómeno.

El núcleo ontológico vigente es el sistema S. El espacio accesible no es un segundo objeto ontológico independiente: es una representación analítica del sistema bajo condiciones relevantes. La interacción puede explicar modificaciones del sistema y su contexto, sin constituir un primitivo adicional.

$$\mathrm{Core}_{ontological}=S$$

$$T_{\mathrm{acc},t}=F(S_t,C_t,L)$$

Sea $U_\tau$ el universo candidato declarado y $P_\tau$ una regla de accesibilidad previa a la ejecución:

$$T_{\mathrm{acc},t}=\{\tau\in U_\tau\mid P_\tau(S_t,C_t,L)=1\}$$

Aquí $C_t$ representa el contexto y $L$ las restricciones, recursos y condiciones de admisibilidad. Una transformación candidata no es un estado, ni su ejecución demuestra por sí sola que era accesible bajo las condiciones de decisión originales. La regla no puede utilizar información futura ni el resultado que se pretende explicar.

## Dinámica

### Cuando una transformación modifica otras posibilidades

![Ilustración conceptual de investigación](/images/research/V04-es.svg)

La ejecución de una operación puede modificar el estado del sistema; también pueden cambiar las condiciones externas sin que el sistema ejecute ninguna operación. En ambos casos interesa comparar la estructura accesible antes y después. Por ejemplo, conceder permiso de modificación a un agente puede abrir una alternativa; revocar simultáneamente el permiso de consulta puede cerrar otra. El número de alternativas podría mantenerse aunque su composición cambie.

La formulación científica vigente expresa el cambio estructural, no una resta escalar:

$$\Delta T_{\mathrm{acc}}(t,t+1)=T_{\mathrm{acc},t+1}\not\simeq T_{\mathrm{acc},t}$$

La notación representa la diferencia estructural bajo la semántica declarada; no asigna por sí misma magnitud ni signo de valor.

El fenómeno central es la modificación de la estructura accesible. Para conjuntos comparables A y B en instantes consecutivos, la siguiente descomposición es una derivación didáctica de teoría de conjuntos, no un axioma adicional:

$$A=T_{\mathrm{acc},t},\quad B=T_{\mathrm{acc},t+1}$$
$$G=B\setminus A,\quad D=A\setminus B,\quad K=A\cap B$$

En conjuntos finitos, $|B|-|A|=|G|-|D|$. La expansión estricta conserva las alternativas anteriores e incorpora otras; la contracción estricta pierde alternativas sin incorporar otras; la persistencia conserva el conjunto; la reconfiguración combina ganancias y pérdidas. Una reconfiguración puede mantener o cambiar la cardinalidad.

Ejemplo didáctico: A contiene a,b,c y B contiene a,b,d. Ambos tienen tres elementos, pero c deja de ser accesible y d pasa a serlo. El cambio no se detecta contando alternativas.

## De la accesibilidad a la alcanzabilidad: un ejemplo formal

![Ilustración conceptual de investigación](/images/research/V05-es.svg)

La accesibilidad responde a una pregunta sobre transformaciones: ¿qué operaciones son admisibles ahora? La alcanzabilidad responde a una pregunta diferente: ¿a qué configuraciones permiten llegar esas operaciones? Para ilustrar la diferencia, consideremos un modelo determinista de un paso, con una función de transición $f(s,\tau)$. Esta es una instanciación didáctica, no una definición universal de Reach.

$$R_1(s)=\{f(s,\tau):\tau\in T_{\mathrm{acc}}(s)\}$$

Supongamos que dos operaciones distintas, a y b, conducen a la configuración x, mientras c conduce a y. Si inicialmente son accesibles a y c, y posteriormente b y c, el espacio de transformaciones cambia, pero el conjunto de destinos sigue siendo {x,y}. Si desaparece c, el alcance se reduce a {x}. Si se incorpora una operación hacia z, aparece un nuevo destino. La comparación exige mantener explícitas las condiciones y la semántica de transición.

Para una extensión didáctica de horizonte finito, definimos $R_0=\{s_0\}$ y:

$$R_{h+1}=\bigcup_{s\in R_h}\{f(s,\tau):\tau\in T_{\mathrm{acc}}(s)\}$$

Esta recurrencia presupone que el estado contiene las condiciones necesarias para evaluar cada transición; si contexto, restricciones o tiempo cambian, deben incorporarse explícitamente al modelo. No presupone que los sistemas reales sean deterministas. Tampoco implica que el estudio empírico de alcance potencial de un paso haya validado horizontes superiores.

Una trayectoria admisible de longitud n puede representarse como:

$$\omega=(s_0,\tau_0,s_1,\ldots,\tau_{n-1},s_n),\qquad \tau_i\in T_{\mathrm{acc}}(s_i),\quad s_{i+1}=f(s_i,\tau_i)$$

Dos trayectorias pueden alcanzar el mismo destino con diferentes operaciones, costes o tiempos. El conjunto de destinos no conserva necesariamente esa información. Una trayectoria posible tampoco es una trayectoria realizada.

## Del resultado a su evaluación

![Ilustración conceptual de investigación](/images/research/V06-es.svg)

En una instanciación didáctica, sea $O(\omega)$ una medida de resultado y $v(O(\omega),c)$ una regla evaluativa explícita en un contexto c. No se propone una función universal de valor. Por ejemplo, dos procesos pueden completar la misma tarea, pero requerir recursos distintos; si el criterio de evaluación incluye esos recursos, los resultados funcionales iguales pueden recibir evaluaciones distintas. Inversamente, añadir una alternativa que nunca se utiliza puede dejar inalterado el indicador de valor.

La evidencia sintética disponible demuestra precisamente que el incremento de accesibilidad no implica necesariamente incremento de valor. El experimento causal posterior identifica una contribución a un indicador específico de continuidad de admisión, bajo condiciones explícitas. La formulación general debe conservar ambas conclusiones.

## Inteligencia transformacional

### Decidir teniendo en cuenta las posibilidades futuras

![Ilustración conceptual de investigación](/images/research/V07-es.svg)

Hasta aquí hemos descrito cómo cambian las posibilidades. Surge entonces una pregunta distinta: ¿puede un sistema de decisión reconocer esos cambios y seleccionar acciones teniendo en cuenta las posibilidades que abrirán o cerrarán?

Como ejemplo didáctico, imaginemos dos acciones con el mismo resultado inmediato. Una conserva alternativas para resolver una contingencia posterior; la otra las elimina. Elegir la primera puede ser coherente con una estrategia sensible a posibilidades futuras, pero observar esa elección una sola vez no demuestra que exista tal mecanismo. Podría deberse a una preferencia fija.

Para distinguir ambas explicaciones, el programa ha desarrollado una línea experimental sobre selección de acciones y seguimiento del espacio futuro. Sus resultados aportan evidencia acotada sobre mecanismos, trazabilidad y potencia de diseño; la validación general del constructo sigue siendo una pregunta científica.

La capacidad de seleccionar acciones atendiendo a cómo cambian las posibilidades futuras constituye una línea de investigación. Una preferencia estable por una acción puede parecer navegación inteligente sin que exista seguimiento del espacio futuro. Los diseños experimentales deben discriminar ambas explicaciones. La evidencia disponible localiza mecanismos y límites de discriminación, sin establecer una capacidad general validada.

## Identificación parcial
No es universalmente necesario enumerar exhaustivamente todas las alternativas. Una investigación puede identificar una transformación concreta, reconstruir el estado y contexto previos, especificar una regla de admisibilidad independiente del resultado y reconstruir la transición. La falta de información sobre otras alternativas limita el alcance de la inferencia, pero no invalida automáticamente el estudio.

## La cadena analítica completa

![Ilustración conceptual de investigación](/images/research/V08-es.svg)

$$\text{mecanismo}\to(S_t,C_t)\to(S_{t+1},C_{t+1})$$

$$\to\Delta T_{\mathrm{acc}}\to\Delta Reach\to\Delta Trajectory\to Outcome\to Value$$

La primera parte representa la modificación de las condiciones del sistema; la segunda examina sus consecuencias analíticas y evaluativas. La interacción es un mecanismo explicativo posible, no un primitivo ontológico. Las flechas no afirman causalidad universal ni identifican efectos mediados individuales.


La evidencia estructural distingue accesibilidad y alcance potencial de un paso. La evidencia de banca rural identifica una contribución causal empírica delimitada a trayectorias. La evidencia sintética identifica una contribución causal delimitada de una intervención estructural a continuidad de admisión, sin identificar por separado todos los eslabones intermedios. El criterio de valor debe permanecer independiente. La extensión empírica del vínculo con valor, su predicción y la generalización siguen siendo preguntas de investigación.

## Diccionario científico integrado

| Concepto | Definición y frontera |
|---|---|
| Sistema $S$ | Objeto ontológico mínimo; su representación de estado depende del dominio. |
| Contexto $C$ | Condiciones relevantes para evaluar las transformaciones. |
| Restricciones y recursos $L$ | Condiciones de admisibilidad de la operacionalización. |
| Transformación $\tau$ | Operación candidata distinguible del estado y de su resultado. |
| Accesibilidad | Admisibilidad de una transformación bajo condiciones declaradas antes de observar el resultado, expresada por $P_\tau(S,C,L)=1$. |
| Espacio accesible | Conjunto de candidatos que satisfacen esa regla. |
| Cambio de accesibilidad | Modificación de membresía o estructura, sin signo valorativo inherente. |
| Alcanzabilidad (Reach) | Configuraciones o estados alcanzables mediante transiciones admisibles, bajo semántica y horizonte declarados. |
| Trayectoria | Desarrollo temporal ordenado de estados y transiciones; distinguir posible de realizado. |
| Resultado (Outcome) | Consecuencia observada, medida independientemente de la definición de accesibilidad. |
| Valor (Value) | Consecuencia evaluativa dependiente de un criterio explícito y contexto; no sinónimo de resultado. |
| Inteligencia transformacional | Constructo de investigación sobre reconocimiento y navegación de posibilidades cambiantes; su validez general requiere pruebas discriminantes. |

Con esta arquitectura podemos distinguir qué ha demostrado cada estudio y qué preguntas siguen abiertas.

## Fuentes de investigación y evidencias

- [Documento de concepto contrastable](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/05_ASSETS/TCP/TGCV-EXT-TCP-001_v0.5.md).
- [Mapa de arquitectura de investigación](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/05_ASSETS/ARM/TGCV-EXT-ARM-001_v0.3.md).
