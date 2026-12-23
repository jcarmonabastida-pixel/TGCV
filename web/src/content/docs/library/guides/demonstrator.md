---
title: "Guía de uso del Demostrador TGCV"
description: "Experimenta con Diamond, el caso clínico ficticio y tus propios modelos; interpreta resultados y conserva el aprendizaje."
---

El Demostrador Integrado TGCV es un espacio de trabajo para descubrir posibilidades de transformación y explorar cómo construir valor en contexto. Combina el análisis computacional de modelos con el enfoque metodológico VALUE.

No es necesario dominar la teoría antes de comenzar. Elige un caso, modifica una condición, observa las consecuencias y pregúntate qué queda por comprobar.

[**Experimenta con el demostrador**](/experimenta/)

## Elige tu punto de partida

<table tabindex="0" aria-label="Entradas del demostrador">
<thead><tr><th scope="col">Entrada</th><th scope="col">Qué puedes descubrir</th></tr></thead>
<tbody>
<tr><th scope="row"><strong>Descubrir nuevas posibilidades</strong> · Diamond</th><td>Cómo una intervención altera las posibilidades accesibles de un modelo.</td></tr>
<tr><th scope="row"><strong>Construir valor en contexto</strong> · Acceso a citas clínicas</th><td>Cómo relacionar intenciones, alternativas, evidencia, decisiones y aprendizaje.</td></tr>
<tr><th scope="row"><strong>Trabajar con tus modelos</strong> · Caso propio</th><td>Cómo construir un modelo de un sistema y desarrollar tu propio expediente.</td></tr>
</tbody>
</table>

![Las tres entradas del demostrador: Diamond, caso clínico y caso propio.](/assets/guide-demonstrator/es-entrada.png)

*Tres formas de comenzar, según la pregunta que quieras investigar.*

La opción **Guiado** facilita el recorrido y **Libre** permite escoger acciones según tu pregunta. En **Modo y detalle**, los niveles Esencial, Ampliado y Técnico permiten consultar distinta profundidad de información. Cambiar de nivel no equivale a cambiar el modelo ni a validar un resultado.

Las capturas ilustran los instrumentos de la versión R6 aceptada. Las imágenes de indicadores clínicos se actualizaron en la revisión final de PT5.1.

Las fases ALIGN, SENSE, CONNECT, DESIGN, DECIDE, ACT y LEARN orientan el trabajo de VALUE. No son un procedimiento obligatorio y lineal: puedes volver a una fase anterior cuando aparezca nueva información.

## Los seis instrumentos

<table tabindex="0" aria-label="Los seis instrumentos del demostrador">
<thead><tr><th scope="col">Instrumento</th><th scope="col">Pregunta que ayuda a responder</th><th scope="col">Qué obtienes</th></tr></thead>
<tbody>
<tr><th scope="row">Modelizar</th><td>¿Cómo representamos el sistema?</td><td>Elementos y relaciones del sistema de valor (VSM), o un modelo computacional cuando existe una formalización válida.</td></tr>
<tr><th scope="row">Experimentar</th><td>¿Qué cambia si intervenimos?</td><td>Una variante y su comparación con la referencia preservada.</td></tr>
<tr><th scope="row">Explorar</th><td>¿Qué posibilidades abre el modelo?</td><td>Estados alcanzables, rutas y trayectorias candidatas en el contexto elegido.</td></tr>
<tr><th scope="row">Evaluar</th><td>¿Qué alternativas son pertinentes?</td><td>Observaciones por criterio, contexto y observador; fundamentos y límites.</td></tr>
<tr><th scope="row">Realizar</th><td>¿Qué ocurre al recorrer una secuencia o proponer una actuación?</td><td>Traza simulada o propuesta de plan; una realización efectiva exige un registro y autorización separados.</td></tr>
<tr><th scope="row">Valorar</th><td>¿Qué significa el resultado y qué aprendemos?</td><td>Resultados, valoraciones contextualizadas y aprendizaje.</td></tr>
</tbody>
</table>

Selecciona un elemento del lienzo para consultar sus propiedades en **Contexto e inspector**. Usa **Ajustar** y **Ampliar** para examinar los grafos. Cuando una acción requiera confirmación, revisa su contenido antes de registrarla. En pantallas estrechas los instrumentos y el inspector se reorganizan; también puedes navegar con teclado, activar controles con Enter o Espacio y cancelar un diálogo con Escape.

## Recorrido 1 · Diamond: abrir posibilidades de transformación

**Pregunta:** ¿qué posibilidades aparecen al habilitar una transición?

Diamond ofrece un recorrido computacional acotado. Las fases VALUE abren la orientación y, cuando existe, una actividad correspondiente; ALIGN y SENSE no tienen actividad Diamond propia. El caso clínico desarrolla el ciclo completo.

1. En Experimenta, pulsa **Abrir Diamond**. Abre **Experimentar**. La referencia tiene A → C deshabilitada.
2. Observa los indicadores: desde A son alcanzables tres estados (incluido A) y existe una trayectoria candidata hacia D, A → B → D.
3. En la variante, pulsa el control **A → C · Deshabilitada**. También puedes abrir la intervención desde la arista del grafo o el inspector. Revisa la vista previa y confirma **Crear variante**. Si cancelas, no se modifica la referencia.
4. Comprueba el cambio: cuatro estados alcanzables y dos trayectorias hacia D. La referencia permanece disponible, con su configuración original.

![Comparación de la referencia con A → C deshabilitada y la variante habilitada: 4 estados alcanzables y 2 trayectorias hacia D.](/assets/guide-demonstrator/es-diamond.png)

*La intervención conserva la referencia y abre una trayectoria adicional.*

<table tabindex="0" aria-label="Comparación Diamond: referencia y variante">
<thead><tr><th scope="col">Indicador</th><th scope="col">Referencia</th><th scope="col">Variante</th></tr></thead>
<tbody>
<tr><th scope="row">Estados alcanzables desde A</th><td>3</td><td>4</td></tr>
<tr><th scope="row">Trayectorias candidatas hacia D</th><td>1</td><td>2</td></tr>
</tbody>
</table>

5. En **Explorar**, selecciona origen A y objetivo D. Examina A → B → D y A → C → D. Cambia el objetivo a C: A → C aparece como ruta a un estado intermedio, no como una candidata completa hacia D; el contador de candidatas que terminan en C es 0 en este ejemplo.

![Grafo Diamond con origen A, objetivo D, dos candidatas y la trayectoria A → C → D seleccionada.](/assets/guide-demonstrator/es-explore.png)

*Explorar diferencia la alcanzabilidad y las trayectorias hacia el objetivo elegido.*

6. Vuelve al objetivo D, selecciona A → C → D y usa **Abrir Realizar**. La vista previa muestra el resultado de simular la secuencia. En la variante alcanza D; en la referencia la transición A → C se bloquea. Confirma la simulación que quieras registrar. Examina los pasos de la traza y el primer bloqueo si lo hay.

![Vista previa de la secuencia A → C → D, completada en D, con los pasos resaltados en el grafo.](/assets/guide-demonstrator/es-trace.png)

*La traza es una simulación; el registro requiere confirmación.*

7. En **Valorar**, revisa el resultado sintético: estado D, unidad «Estado del modelo», escenario, fuente, fecha, incertidumbre y procedencia de la traza. **Revisar y registrar resultado sintético** permite confirmar el registro. Registrar el resultado es una decisión distinta de valorarlo.

La secuencia contrafactual ilustrativa no representa una ejecución realizada.
8. En el aprendizaje de A8, guarda una sección como borrador. Puedes completar después las preguntas abiertas y la siguiente actuación antes de **Formalizar aprendizaje**.

**Qué has descubierto:** habilitar A → C abre una posibilidad adicional. No demuestra por sí solo que la transformación cree valor, ni que pueda realizarse en un sistema real. Prueba a volver a la referencia o cambiar el origen: ¿qué información necesitarías para decidir si te interesa una nueva trayectoria?

## Recorrido 2 · Acceso a citas clínicas: construir valor en contexto

**Pregunta:** ¿cómo valorar una posible mejora del acceso a citas sin confundir una hipótesis con un resultado probado?

El caso es ficticio. Pulsa **Explorar caso clínico**. Recorre ALIGN y SENSE para comprender la intención de valor y el problema de decisión. En CONNECT, abre el mapa del sistema de valor: pacientes o cuidadores, recepción, administración y coordinación de citas, recursos, necesidades y restricciones. Selecciona elementos para examinar sus relaciones.

En DESIGN y DECIDE, examina las hipótesis y compara las opciones:

- O0 · Mantener y medir.
- O1 · Revisión diaria de pendientes.
- O2 · Mejorar completitud en la entrada.
- O3 · Aumentar capacidad.
- O4 · Rediseño integral.

En **Evaluar**, contrasta alternativas mediante demoras, prioridad a tiempo, carga de trabajo, equidad y cobertura. Selecciona una celda de la matriz y añade una observación; identifica unidad, contexto y observador y documenta fundamento, incertidumbre y evidencia A5. Puedes abstenerte de valorar si no hay fundamento suficiente. El registro no selecciona una alternativa automáticamente.

![Matriz de observaciones para Mantener y medir y Revisión diaria de pendientes, con cuatro criterios sin observación.](/assets/guide-demonstrator/es-clinic-matrix.png)

*Comparar alternativas no equivale a elegirlas: registra observaciones cuando exista fundamento.*

En el caso clínico se emplean denominaciones comprensibles para las evidencias y sus fuentes. Los códigos originales permanecen en «Fuente, contexto y método», «Referencias técnicas» y el expediente exportado.

En A5 consulta la evidencia favorable, incierta y contradictoria. Una reducción de demoras ficticia respalda una diferencia observada en el ejemplo, pero no identifica el mecanismo causal. El aumento de carga comunicado merece atención aunque no exista una medida comparable.

En ACT / **Realizar**, consulta el plan A7. Revisa alcance, actuaciones, responsable, recursos y dependencias; editar una propuesta no concede autorización de ejecución. La formalización computacional de este caso está pendiente: no se dispone de una simulación clínica válida equivalente a Diamond.

En LEARN / **Valorar**, selecciona un indicador y cambia la perspectiva entre organización y pacientes. Los valores ficticios no cambian al cambiar el observador, pero sí las preguntas y los criterios para interpretarlos.

![Panel de indicadores ficticios desde la perspectiva de pacientes: demoras 28 a 18 %, prioridad 96 % y devoluciones 15 a 12 %, con límites.](/assets/guide-demonstrator/es-clinic-indicators.png)

*Los indicadores conservan sus cifras al cambiar de perspectiva; las limitaciones siguen visibles.*

<table tabindex="0" aria-label="Indicadores ficticios Acceso a citas clínicas">
<thead><tr><th scope="col">Indicador ficticio</th><th scope="col">Referencia</th><th scope="col">Seguimiento</th></tr></thead>
<tbody>
<tr><th scope="row">Demoras</th><td>28 % (56/200)</td><td>18 % (36/200)</td></tr>
<tr><th scope="row">Prioridad a tiempo</th><td>96 % (48/50)</td><td>96 % (48/50)</td></tr>
<tr><th scope="row">Devoluciones</th><td>15 % (30/200)</td><td>12 % (24/200)</td></tr>
</tbody>
</table>

Dos ventanas ficticias de cuatro semanas. El denominador de prioridad es supuesto; la carga carece de medida comparable y la cobertura y equidad están sin determinar. No tomes estas diferencias por evidencia empírica, prueba de seguridad o efecto causal.

Registra en A8 qué has aprendido, qué preguntas permanecen abiertas y qué siguiente actuación propondrías. Por ejemplo: revisar las solicitudes abiertas y validar denominadores antes de comparar las ventanas. No es necesario cerrar todas las preguntas para guardar un borrador de aprendizaje.

## Recorrido 3 · Construir un caso propio

**Pregunta:** ¿qué información necesitas representar para explorar una transformación en tu contexto?

1. En la entrada del demostrador, pulsa **Crear caso propio** y asigna un nombre que no incluya datos personales.
2. En **Modelizar**, utiliza **Añadir primer actor**. Crea un actor, por ejemplo «Equipo operativo». Añade otro, «Equipo de coordinación», y utiliza **Añadir relación** para vincularlos.
3. Selecciona el actor o la relación en el mapa y examina el inspector. Ajusta propiedades y distingue qué pertenece a la configuración actual y qué a la propuesta. Amplía el modelo con necesidades, recursos, capacidades o restricciones pertinentes.
4. Abre A1 para describir qué quieres conseguir y para quién; añade evidencia y explicita las hipótesis que requieran contraste.

![Mapa de un caso propio con Equipo operativo y Equipo de coordinación unidos mediante una relación de coordinación.](/assets/guide-demonstrator/es-own.png)

*Un primer modelo contextual construido desde el lienzo.*

5. Si deseas operar computacionalmente, define o importa una formalización válida antes de calcular. Un mapa contextual VSM no es automáticamente un grafo de estados y transiciones.
6. Registra alternativas, decisiones y aprendizaje conforme avanzas. No es preciso rellenar todos los documentos a la vez. Conserva los vacíos como pendientes.

## Conservar y recuperar el trabajo

El expediente A1–A8 organiza el razonamiento, no sustituye al modelo ni acredita por sí mismo el valor de una intervención.

<table tabindex="0" aria-label="Documentos del expediente A1–A8">
<thead><tr><th scope="col">Documento</th><th scope="col">Contenido</th></tr></thead>
<tbody>
<tr><th scope="row">A1</th><td>Intención de valor</td></tr>
<tr><th scope="row">A2</th><td>Oportunidad de valor</td></tr>
<tr><th scope="row">A3</th><td>Modelo del sistema de valor</td></tr>
<tr><th scope="row">A4</th><td>Hipótesis y alternativas</td></tr>
<tr><th scope="row">A5</th><td>Registro de evidencia</td></tr>
<tr><th scope="row">A6</th><td>Decisión de valor</td></tr>
<tr><th scope="row">A7</th><td>Plan y registro de realización</td></tr>
<tr><th scope="row">A8</th><td>Registro de aprendizaje</td></tr>
</tbody>
</table>

Puedes consultar las secciones en lectura y editar las que necesites. Distingue borradores, registros confirmados y decisiones autorizadas.

En **Sesión y recuperación**, consulta la revisión guardada y usa **Exportar expediente** para conservar una copia JSON. El trabajo guardado puede recuperarse en el mismo navegador desde **Recuperar caso o paquete** y **Abrir caso guardado**. Si hay varias copias, selecciona la que corresponda a tu última revisión. Para recuperar un JSON, selecciona el archivo, revisa la previsualización y confirma la importación. Verifica los elementos, relaciones y registros tras abrir el caso. La copia exportada evita depender exclusivamente del almacenamiento del navegador.

## Interpretar los resultados

- **Posibilidad:** algo accesible en un modelo y escenario, bajo sus supuestos.
- **Traza sintética:** resultado de simular una secuencia; no es una realización efectiva.
- **Evidencia empírica:** requiere observaciones, fuentes y métodos adecuados.
- **Valor:** se construye y valora en contexto, considerando observadores, criterios, efectos y límites.

No conviertas una hipótesis, una simulación o un indicador ficticio en un hecho observado. No introduzcas datos clínicos reales, identificadores de pacientes ni información confidencial en los casos didácticos. El demostrador no sustituye a decisiones profesionales ni acredita autorizaciones.

Volver sobre lo que creías saber, corregir el modelo y conservar preguntas abiertas forma parte de experimentar.

[**Vuelve al demostrador**](/experimenta/) · [Profundiza en los fundamentos](/library/foundations/) · [Explora TGCV](/explora/)
