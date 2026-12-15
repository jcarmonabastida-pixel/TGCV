# sistema-visual

## 64. Principios de diseño visual

```text
Principio                        Aplicación

     Continuidad                      Identidad, tipografía y lenguaje visual comunes a TGCV Web.

     Claridad                         Prioridad a los modelos, resultados y relaciones relevantes.

     Sobriedad                        Evitar una estética de videojuego o dashboard comercial.

     Consistencia                     Una misma gramática visual en los seis instrumentos.

     Legibilidad                      Jerarquía clara incluso en representaciones complejas.

     Rigor semántico                  Cada símbolo, línea y estado tendrá un significado explícito.

     Profundidad progresiva           Mostrar primero lo esencial y permitir ampliar la información.

     Accesibilidad                    Equivalencia funcional entre dispositivos y modalidades de interacción.
```

## 65. Identidad visual y sistema de tokens

```text
He contrastado la propuesta con el archivo de tokens CSS de TGCV Web                    y la arquitectura PT4.6   .

     Hay una actualización que debemos incorporar: el token de texto secundario del archivo CSS recuperado es actualmente #59636B , en lugar del #667078 utilizado en algunos bocetos anteriores.


       Colores de identidad


                                                                              TG                                                                                                                       CV


       #176B78                                                                                                                          #9C542F
       Identidad TG                                                                                                                     Identidad CV

       Superficies y texto




       #F7F7F4                                                                  #E9ECE9                                                 #242B31                                                          #59636B
       Fondo                                                                    Superficie                                              Texto                                                            Secundario



       TIPOGRAFÍA CORPORATIVA




            Aa Bb Cc
            Transformaciones generativas
            Construcción de valor
            0123456789 · Δ · T_acc · S₀
       IBM Plex Sans

       Pesos 400, 500 y 600. La muestra depende de la disponibilidad de la fuente en el entorno de visualización.



     Ampliación funcional propuesta

     El demostrador necesitará tokens adicionales para superficies de trabajo, selección, foco, estados computacionales, grafos y comparaciones.

     Estos tokens deberán derivarse del sistema general y no introducir colores arbitrarios en cada componente.




15/12/26, 19:53                                                                                                                                    F4 - Experiencias Interactivas




     Elemento                                Propuesta

     Superficie de edición                   Fondo neutro de alto contraste

     Panel contextual                        Superficie secundaria

     Selección activa                        Contorno reforzado y etiqueta

     Foco de teclado                         Contorno de 3 px, conforme al token existente

     Elemento bloqueado                      Línea discontinua y símbolo explicativo

     Resultado nuevo                         Énfasis visual acompañado de texto

     Diagnóstico                             Icono, estado y explicación

     Referencia histórica                    Identificación de revisión y tratamiento neutro


     Los colores TG y CV no deben convertirse en una oposición entre éxito y fracaso, ni asignarse rígidamente a Full Chain y VALUE.
```

## 66. Composición general en escritorio

```text
Propongo un espacio de trabajo que aproveche la anchura disponible sin reproducir la composición de una página editorial convencional.




              TGCV                     Experimenta / Demostrador                                                                                                                                                                ES / EN



                  Diamond · Caso de trabajo                                                                                                                                                                              Guardado
                  Escenario alternativo · Revisión 3


                             ALIGN                                   SENSE                            CONNECT                                  DESIGN                                    DECIDE        ACT                     LEARN



                   INSTRUMENTOS                                         Comparar escenarios                                                                                                              Contexto
                                                                        ¿Qué nuevas posibilidades podemos abrir?                                                                                         Condiciones
                     Modelizar
                                                                                                Referencia                                                                Alternativa                        C1 · TRUE
                     Experimentar

                                                                                                       S0                                                                           S0
                     Explorar                                                                                                                                                                                        Comparar


                     Evaluar                                                           S1                                 S2                                  S1                                  S2     Interpretación
                                                                                                                                                                                                         Una nueva posibilidad
                     Realizar
                                                                                                                                                                                                         no equivale todavía
                                                                                                       S3                                                                           S3                   a valor construido.
                     Valorar
                                                                                                 3 estados                                                                  4 estados
                                                                                                                                                                                                         Ver evidencia A5

                   Expediente A1–A8                                                                                                                                                                      Ver fundamentos
                                                                           RESULTADO DE LA COMPARACIÓN
                   Historial
                                                                           +1 estado alcanzable


        Boceto de composición de escritorio. Los grafos y resultados son ilustrativos; la cabecera representa esquemáticamente la identidad, no sustituye al monograma L1 aprobado.



     La composición contempla cinco regiones: cabecera del caso, recorrido VALUE, navegación instrumental, espacio principal y panel contextual.

     El panel contextual podrá contraerse cuando el usuario necesite más superficie para visualizar modelos o comparar escenarios.

     No incorporaría una segunda cabecera corporativa dentro del demostrador.
```

## 67. Adaptación a tablet y móvil

```text
La versión móvil no debe ser una reducción proporcional de la versión de escritorio. Debe reorganizar las mismas capacidades en una secuencia de interacción adecuada al dispositivo.






15/12/26, 19:53                                                                                                                         F4 - Experiencias Interactivas




                  TGCV                                                                                                                                  TGCV                                           ×

              Diamond
                                                                                                                                                      Contexto del caso
              Caso guardado · Rev. 3


                   DESIGN · Diseñar                                                                                                 ⌄                     Condición C1

                                                                                                                                                                  TRUE
                   Experimentar                                                                                                     ⌄


                   Comparar escenarios                                                                                                                                           Comparar escenarios
                                Referencia                                                    Alternativa

                                                                                                                                                          RESULTADO

                                                                                                                                                          +1 estado
                                                                                                                                                          Nueva posibilidad alcanzable
                                                                                                                                                          Valor todavía no determinado
                                3 estados                                                     4 estados

                                                                                                                                                          Consultar evidencia A5
                                        Contexto y resultados ⌃                                                                                           Consultar fundamentos

     Vista principal                                                                                                                       Panel contextual
     Recorrido, instrumento y comparación.                                                                                                 Controles, resultados e interpretación.


     Comportamiento responsive propuesto

     Anchura disponible        Composición

     Desde 1280 px             Tres paneles de trabajo simultáneos.

     768–1279 px               Espacio principal y paneles auxiliares desplegables.

     Menos de 768 px           Una región principal con navegación y contexto accesibles mediante controles.


     Estos umbrales son hipótesis iniciales. Se ajustarán según el espacio real de los componentes durante PT4.9.

     En móvil mantendremos la comparación simultánea cuando sea legible. Para grafos complejos, se ofrecerá ampliación, navegación y representación estructurada alternativa.
```

## 68. Lenguaje visual de los grafos

```text
La diferenciación entre el grafo del sistema y el grafo TGCV no debe depender únicamente del color.



         Grafo del sistema                                                                                                                   Grafo TGCV






15/12/26, 19:53                                                                                                                       F4 - Experiencias Interactivas




                                                                        S0                                                                                                                          T1




                                  S1                                                                             S2                                                T2                                              T3

         Nodos: estados.                                                                                                                   Nodos: transformaciones.
         Aristas: transiciones.                                                                                                            Aristas: relaciones tipadas.

        Convenciones gráficas propuestas. La semántica de cada relación procederá del contrato computacional correspondiente.



     Convenciones de representación


                           Estado del sistema
                  S1
                           Nodo circular

                           Transformación TGCV
                  T1
                           Nodo rectangular redondeado

                           Elemento seleccionado
                  S1
                           Contorno reforzado

                           Transición disponible
                           Línea continua y dirección

                           Transición bloqueada
                           Línea discontinua y marca de bloqueo

                           Nueva posibilidad
                  +
                           Contorno destacado y etiqueta +

                  ?        Correspondencia candidata
                           Conexión discontinua con identificación


     Cada relación TGCV deberá disponer de una identificación textual de su tipo. No asignaremos significados científicos a los estilos gráficos sin contrastarlos con las relaciones admitidas por el contrato.
```

## 69. Visualización de cambios entre escenarios

```text
La comparación será una de las características visuales más importantes del demostrador.

     Propongo mantener tres perspectivas complementarias.



        Comparar posibilidades

           Simultánea        Diferencias     Tabla


         Referencia                                                                                                                        Alternativa




                                                                        S0                                                                                                                          S0




                                      S1                                                                     S2                                                           S1                                       S2




                                                                        S3                                                                                                                          S3



15/12/26, 19:53                                                                                                                     F4 - Experiencias Interactivas


         Una ruta hacia S3                                                                                                               Dos rutas hacia S3



        Ejemplo ilustrativo de tres vistas del mismo resultado. No es una salida de Full Chain.


     La posición de los nodos deberá conservarse entre escenarios siempre que sea posible, para que el usuario pueda reconocer los cambios sin tener que reinterpretar toda la geometría.
```

## 70. Estados, diagnósticos y retroalimentación

```text
Los estados del sistema deben ser comprensibles para el usuario y conservar su correspondencia con los códigos técnicos.


            Pendiente de ejecutar
            Todavía no se ha realizado el cálculo.
            NOT_RUN

            Comprobación superada
            La operación ha satisfecho sus comprobaciones.
            PASS

            Bloqueado
            Una condición o restricción impide continuar.
            BLOCKED

            Exploración truncada
            Se ha alcanzado un límite de búsqueda.
            TRUNCATED

            Sin valorar
            No existe una valoración registrada.
            NOT_ASSESSED

            Error
            La operación no ha podido completarse correctamente.
            ERROR


     El rojo funcional de error es una ampliación propuesta, no un color corporativo aprobado.

     Además, deberán mantenerse separados los estados de:

          Ejecución computacional.
          Vigencia y revisión de resultados.
          Aceptación documental.
          Naturaleza epistemológica de la información.
          Autorización de actuaciones.
          Persistencia local.

     Por ejemplo, una ejecución computacional puede estar completada, corresponder a una revisión histórica, contener resultados sintéticos y no tener todavía valoración.

     Ninguno de esos estados contradice necesariamente a los demás.
```

## 71. Modo claro y modo oscuro

```text
El demostrador deberá heredar la preferencia visual de TGCV Web. No incorporará un sistema de temas independiente.



           Modo claro        Modo oscuro



          Experimentar                                                                                                                                                                           SC-001 · Rev. 3




                                                                                                                                    S0



                                                                   S1                                                                                                                       S2



                                                                                                                                    S3

          Una nueva trayectoria disponible

          El significado del resultado no cambia con el tema visual.


        Paleta oscura experimental, pendiente de reconciliación con los tokens definitivos de F1 y Starlight.


     La identidad L1 deberá utilizar sus variantes autorizadas para cada fondo. No se modificarán sus colores mediante filtros CSS improvisados.
```

## 72. Copy principal bilingüe

```text
El lenguaje debe ser directo, comprensible y riguroso, manteniendo el tono no académico adoptado para las páginas principales de TGCV Web.


     Entrada al demostrador






15/12/26, 19:53                                                                                                                            F4 - Experiencias Interactivas



        TGCV · EXPERIMENTA                                                                                                                                                  ES   EN


        De las posibilidades a la construcción de valor.
        Descubre cómo funcionan los sistemas, explora nuevas posibilidades de transformación y aprende a construir valor en su contexto.



            Descubrir nuevas posibilidades
            Experimenta con las condiciones de un sistema y explora qué cambia.



            Construir valor en contexto
            Investiga una oportunidad y fundamenta tus decisiones.


        Copy candidato para revisión editorial.



     Denominaciones de los instrumentos

     Español                                                               English

     Modelizar                                                             Model

     Experimentar                                                          Experiment

     Explorar                                                              Explore

     Evaluar                                                               Evaluate

     Realizar                                                              Realize

     Valorar                                                               Assess Value


     Mantendremos los identificadores de las fases VALUE en inglés por su función metodológica canónica, acompañados de una denominación comprensible en español.

     Fase                      Español                                                English

     ALIGN                     Alinear valor                                          Align Value

     SENSE                     Percibir y descubrir                                   Sense and Discover

     CONNECT                   Comprender e integrar                                  Understand and Connect

     DESIGN                    Diseñar alternativas                                   Design Alternatives

     DECIDE                    Decidir con evidencia                                  Decide with Evidence

     ACT                       Ejecutar y adoptar                                     Act and Adopt

     LEARN                     Aprender y renovar                                     Learn and Renew
```

## 73. Microcopy de interacción

```text
El microcopy deberá explicar las consecuencias de una operación, especialmente cuando pueda afectar a resultados anteriores.

     Español                                                              English

     Crear caso                                                           Create case

     Crear variante                                                       Create variant

     Comparar escenarios                                                  Compare scenarios

     Calcular accesibilidad                                               Compute accessibility

     Explorar trayectorias                                                Explore trajectories

     Ejecutar secuencia                                                   Execute sequence

     Registrar resultado                                                  Record outcome

     Revisar evidencia                                                    Review evidence

     Registrar decisión                                                   Record decision

     Registrar autorización                                               Record authorization

     Valorar resultado                                                    Assess outcome value

     Reabrir fase                                                         Reopen phase

     Exportar expediente                                                  Export case package

     Recuperar caso                                                       Restore case



     Mensajes de diagnóstico y revisión

     Situación                  ES                                                       EN

     Condición                  No se ha determinado si la condición se satisface.       Whether the condition is satisfied has not been
     desconocida                                                                         determined.

     Búsqueda truncada          Pueden existir otras trayectorias no exploradas.         Other unexplored trajectories may exist.

     Resultado                  Las entradas han cambiado. Vuelve a calcular el          The inputs have changed. Recompute the
     desactualizado             resultado.                                               result.

     Evidencia insuficiente     La información disponible no permite                     The available information does not support this
                                fundamentar esta conclusión.                             conclusion.

     Valor no determinado       El resultado todavía no se ha valorado en su             The outcome has not yet been assessed in
                                contexto.                                                context.

     Error de guardado          No se han guardado los últimos cambios. Puedes           The latest changes have not been saved. You
                                exportar el caso.                                        can export the case.

     Ejecución no               La decisión registrada no autoriza esta actuación.       The recorded decision does not authorize this
     autorizada                                                                          action.


     Los códigos de diagnóstico serán independientes del idioma. La traducción afectará a su presentación, no a su significado ni a los resultados exportados.
```

## 74. Terminología y rigor conceptual

```text
Hay términos próximos que el demostrador debe distinguir sistemáticamente.

     Concepto                Distinción necesaria

     Accesibilidad           Disponibilidad de transformaciones según las reglas operativas aplicables.

     Alcanzabilidad          Estados que pueden alcanzarse desde unas entradas y condiciones determinadas.

     Trayectoria             Secuencia candidata de transformaciones o transiciones.

     Ejecución               Aplicación ordenada de una secuencia conforme al contrato.

     Resultado               Cambio u observación explícitamente registrada.

     Valoración              Interpretación contextual de un resultado.

     Valor                   No reducible automáticamente a métricas del grafo.






15/12/26, 19:53                                                                                                                      F4 - Experiencias Interactivas



     Evidencia              Información con procedencia y limitaciones explícitas.


     El lenguaje del demostrador deberá respetar la distinción entre la operacionalización sintética de Full Chain y los conceptos científicos canónicos de TGCV.
```

## 75. Accesibilidad de las representaciones interactivas

```text
El objetivo será WCAG 2.2 AA, con comprobaciones automatizadas y humanas. No se declarará conformidad antes de disponer de las evidencias correspondientes.

     Una dificultad particular del demostrador es la interacción con grafos. No basta con hacer accesibles los botones que los rodean.



          Dos representaciones, un mismo modelo

            Grafo      Vista estructurada




                                                                                                                                    S1



                                     S0                                                                                                                                                                                       S3



                                                                                                                                    S2


          Inspeccionar estado

            S0



           Estado S0
           Dos transiciones salientes disponibles: hacia S1 y S2.


          Boceto de equivalencia informativa. La implementación deberá extenderla también a las operaciones de edición.



     La alternativa estructurada no será una mera descripción estática. Deberá permitir seleccionar, inspeccionar y editar los mismos elementos que la representación gráfica.
```

## 76. Criterios específicos de accesibilidad

```text
Se mantienen las ocho comprobaciones humanas aprobadas en DEC-WEB-ACC-001. Propongo añadir criterios específicos para la naturaleza instrumental del demostrador.

     ID                Comprobación

     ACC-D01           Navegación completa mediante teclado.

     ACC-D02           Orden de foco coherente con la tarea.

     ACC-D03           Foco visible y no oculto por paneles.

     ACC-D04           Equivalencia funcional de grafos y editores estructurados.

     ACC-D05           Alternativa a arrastrar y soltar.

     ACC-D06           Estados diferenciados mediante texto, símbolos y forma, además del color.

     ACC-D07           Contraste de texto, controles y elementos gráficos significativos.

     ACC-D08           Anuncio accesible de resultados y diagnósticos dinámicos.

     ACC-D09           Etiquetas y mensajes de error asociados a sus controles.

     ACC-D10           Ampliación y reorganización sin pérdida funcional.

     ACC-D11           Respeto a la preferencia de movimiento reducido.

     ACC-D12           Controles táctiles suficientemente amplios y separados.


     Como referencias cuantitativas se utilizarán los mínimos WCAG aplicables: contraste de 4,5:1 para texto normal, 3:1 para texto grande y componentes gráficos relevantes, y tamaño mínimo de objetivo de 24 × 24 píxeles CSS con las excepciones previstas por
     el estándar.

     Como objetivo de diseño táctil, propongo utilizar 44 × 44 píxeles CSS siempre que resulte viable.
```

## 77. Matriz de validación visual y funcional

```text
La validación deberá comprobar no solo páginas aisladas, sino también tareas completas.

     Configuración propuesta                                                                                              Anchura

     Móvil compacto                                                                                                        320 px

     Móvil habitual                                                                                                        390 px

     Tablet vertical                                                                                                       768 px

     Tablet horizontal                                                                                                    1024 px

     Escritorio                                                                                                           1440 px

     Escritorio amplio                                                                                                    1920 px





15/12/26, 19:53                                                                                                                      F4 - Experiencias Interactivas




                                                    320 px                                                                          390 px                                                                                    768 px




                                                   1024 px                                                                          1440 px                                                                                   1920 px


     Las seis anchuras, dos idiomas y dos temas producen 24 configuraciones visuales de referencia. Esto no equivale todavía a 24 pruebas ejecutadas ni define por sí solo el número final de pruebas.

     La cobertura funcional incluirá, entre otras tareas, crear un caso, editar modelos, comparar escenarios, explorar trayectorias, registrar decisiones, recuperar expedientes y cambiar de idioma conservando el estado.
```

## 78. Rendimiento y experiencia percibida

```text
El demostrador tendrá una carga funcional considerablemente mayor que las páginas editoriales de TGCV Web.

     Se aplicará el principio de cargar lo necesario cuando sea necesario.

     Elemento                              Estrategia

     Entrada a Experimenta                 Contenido Astro sin cargar innecesariamente el motor.

     Inicio del demostrador                Inicialización de la isla interactiva.

     Instrumentos                          Carga diferida cuando resulte beneficiosa.

     Modelos y grafos                      Actualización de las representaciones afectadas.

     Cálculos prolongados                  Estado visible y protección frente a resultados obsoletos.

     Web Worker                            Incorporación condicionada a mediciones de rendimiento.

     Guardado                              Confirmación tras persistencia efectiva.


     No establecería todavía límites arbitrarios de nodos, transformaciones o tiempos de cálculo. Deberán fundamentarse en los contratos existentes y en las mediciones de PT4.7 y PT4.9.
```

## 79. Requisitos del sistema visual y editorial

```text
ID           Requisito propuesto

     VIS01        Reutilizar la identidad y los tokens TGCV vigentes.

     VIS02        Mantener IBM Plex Sans y la jerarquía tipográfica común.

     VIS03        Utilizar la identidad L1 sin duplicación corporativa.

     VIS04        Adaptar el espacio de trabajo a la anchura disponible.

     VIS05        Conservar las capacidades funcionales en móvil.

     VIS06        Diferenciar visualmente estados y transformaciones.

     VIS07        Identificar las relaciones mediante convenciones explícitas.

     VIS08        Facilitar comparación simultánea, diferencial y estructurada.

     VIS09        Preservar la estabilidad espacial de los grafos comparados.

     VIS10        Diferenciar estados computacionales, documentales y de vigencia.

     VIS11        No utilizar exclusivamente el color para transmitir significado.

     VIS12        Heredar los modos claro y oscuro de TGCV Web.

     VIS13        Mantener equivalencia editorial ES/EN.

     VIS14        Separar códigos técnicos de textos localizados.

     VIS15        Mantener terminología científica y metodológica rigurosa.

     VIS16        Facilitar diagnóstico comprensible y recuperación ante errores.

     VIS17        Validar visualmente las configuraciones representativas.

     VIS18        Mantener carga progresiva y rendimiento verificable.


     A estos 18 requisitos se añaden las 12 comprobaciones específicas de accesibilidad ACC-D01–12.
```
