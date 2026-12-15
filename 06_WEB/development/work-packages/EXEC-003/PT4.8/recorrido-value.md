# recorrido-value

## 21. Estructura común de cada fase

```text
Propongo que todas las fases compartan una misma gramática de interacción. De este modo, el usuario aprende una vez cómo trabajar con el demostrador y puede concentrarse después en el contenido.


                   Comprende
         01
                   Qué buscamos conseguir en esta fase y por qué importa.



                   Analiza
         02
                   Qué preguntas debemos abordar y qué información tenemos.


                   Experimenta
         03
                   Utiliza los instrumentos pertinentes para explorar el sistema.



                   Interpreta
         04
                   Comprende los resultados, sus implicaciones y limitaciones.


                   Revisa
         05
                   Registra lo aprendido y determina si existe fundamento suficiente para continuar.


     Esta estructura es una pauta de interacción, no un nuevo procedimiento metodológico ni una secuencia obligatoria de cinco operaciones. Algunas fases necesitarán mayor reflexión contextual y otras tendrán un componente experimental más intenso.
```

## 22. Visión integrada del recorrido

```text
He contrastado el diseño con las dos fuentes metodológicas canónicas:

           VALUE Methodology Lifecycle v0.4               .
           VALUE Artifact Master Specifications v0.1                 .

     La correspondencia entre fases, artefactos y puertas se mantiene. Lo que diseñamos ahora es su materialización en la experiencia interactiva.


            ALIGN

            Alinear valor
            ¿Qué queremos conseguir y para quién?                                                                                                                                                                                                                   A5


            A1 · Intención de valor
            G0 · Encargo aceptado



            SENSE

            Percibir y descubrir
            ¿Qué oportunidad merece atención?                                                                                                                                                                                                                       A5


            A2 · Oportunidad de valor
            G1 · Oportunidad entendible



            CONNECT

            Comprender e integrar
            ¿Cómo funciona el sistema?                                                                                                                                                                                                                              A5






15/12/26, 19:53                                                                                                                                  F4 - Experiencias Interactivas



           A3 · Modelo del sistema de valor
           G2 · Sistema suficientemente comprendido



           DESIGN

           Diseñar alternativas
           ¿Qué posibilidades podemos abrir?                                                                                                                                                       A5


           A4 · Hipótesis y alternativas
           G3 · Alternativas contrastables



           DECIDE

           Decidir con evidencia
           ¿Qué alternativa o prueba está justificada?                                                                                                                                             A5


           A6 · Decisión de valor
           G4 · Decisión justificada



           ACT

           Ejecutar y adoptar
           ¿Cómo llevar una decisión autorizada a la práctica?                                                                                                                                     A5


           A7 · Plan y registro de realización
           G5 · Ejecución registrada



           LEARN

           Aprender y renovar
           ¿Qué hemos aprendido y qué debe cambiar?                                                                                                                                                A5


           A8 · Registro de aprendizaje
           G6 · Aprendizaje convertido en acción

       A5 · Registro de evidencia transversal. A7 comienza a desarrollarse en DESIGN. ALIGN establece las condiciones de entrada y gobernanza.
```

## 23. ALIGN — Alinear valor

```text
Antes de transformar un sistema, debemos comprender qué valor queremos construir.

     La primera interacción no debería exigir al usuario dibujar grafos ni configurar parámetros computacionales. Debe ayudarle a definir su propósito.


        ALIGN · Alinear valor

        ¿Qué queremos conseguir?
        Ejemplo ficticio basado en el contexto CLINIC-001.


          PROPÓSITO

          Mejorar la atención de las solicitudes asistenciales.
          Reducir retrasos evitables sin comprometer la calidad, la equidad ni la sostenibilidad de la carga de trabajo.


        ¿Para quién queremos construir valor?

         Pacientes      Profesionales      Equipos de coordinación   Organización


        Criterios de valor

         Acceso
         Atención en plazos adecuados.


         Calidad y seguridad
         Mantener las garantías asistenciales.


         Equidad
         Evitar diferencias injustificadas.


         Carga de trabajo
         Preservar la sostenibilidad operativa.




            A1 · Intención de valor                                                                                                                                                Borrador ilustrativo



     Dimensión                  Diseño de interacción

     Preguntas                  Propósito, afectados, criterios, restricciones, autoridad y horizonte.

     Instrumentos               Modelizar y Evaluar, cuando aporten utilidad.

     Visualización              Mapa sencillo de propósito, actores y criterios.

     Resultado                  A1 — Value Intent.

     Puerta G0                  Acuerdo mínimo sobre el reto, alcance y condiciones de trabajo.


     El sistema no debe inventar criterios, ponderaciones ni autoridades cuando el usuario no los haya definido.
```

## 24. SENSE — Percibir y descubrir

```text
Una oportunidad no es todavía una solución.

     El usuario debe poder distinguir las señales que observa de las interpretaciones que realiza sobre ellas.


        SENSE · Percibir y descubrir

        ¿Qué está ocurriendo?

          SITUACIÓN ILUSTRATIVA
          Se acumulan solicitudes pendientes y existen dificultades para coordinar su resolución.


         Señales del caso                                                                                                                             Hipótesis iniciales

         Retrasos en solicitudes.                                                                                                                     Fricciones en los flujos.

         Dificultades de coordinación.                                                                                                                Capacidades insuficientes.
         Datos ficticios del ejemplo                                                                                                                  Pendientes de contraste



          Preguntas abiertas
          ¿Dónde se producen los retrasos?

          ¿Qué información falta para resolverlos?

          ¿Qué grupos resultan afectados?






15/12/26, 19:53                                                                                                                                   F4 - Experiencias Interactivas


            A2 · Oportunidad de valor



     Dimensión              Diseño de interacción

     Preguntas              Qué sucede, a quién afecta, en qué contexto y con qué fundamento.

     Instrumentos           Modelizar, Explorar y Evaluar.

     Visualización          Señales, necesidades, tensiones y oportunidades.

     Resultado              A2 — Value Opportunity Brief.

     Puerta G1              Oportunidad contextualizada, no mera petición de una solución.


     La información de A1 se reutiliza por referencia. No se vuelve a pedir al usuario que describa el mismo propósito.
```

## 25. CONNECT — Comprender e integrar

```text
Esta fase establece el puente entre la representación contextual de VALUE y la representación computacional de Full Chain.

     Propongo que el usuario pueda trabajar con tres representaciones vinculadas, pero diferenciadas.


        CONNECT · Comprender e integrar

        ¿Cómo funciona el sistema?

           VSM       Sistema       TGCV




                                                                                                                                    Pacientes




                                           Recepción                                                                                                                                  Profesionales

                                                                                                                         Coordinación




                                        Información                                                                           Resolución                                                Capacidades

        Modelo contextual de valor

        Actores, relaciones, capacidades, flujos y restricciones. Es una representación conceptual simplificada.



        Selecciona las tres vistas para apreciar sus diferentes funciones.



     La formalización deberá ser una actividad explícita y revisable.



                                                                                                                                        Value System Model
                                                                                                                                        Comprensión contextual




                                                                                                                                            Formalización
                                                                                                                              Selección · Abstracción · Supuestos · Revisión




                                                                        Grafo del sistema                                                                                                 Grafo TGCV
                                                                       Estados y transiciones                                                                                      Transformaciones y relaciones




                                                                                                                                               Full Chain
                                                                                                                                     Capacidades computacionales



     Dimensión            Diseño de interacción

     Preguntas            Relaciones, capacidades, flujos, fricciones y conocimiento disponible.

     Instrumentos         Modelizar y Explorar, principalmente.






15/12/26, 19:53                                                                                                                                        F4 - Experiencias Interactivas



     Visualización       Cinco vistas del VSM, grafo del sistema y grafo TGCV.

     Resultado           A3 — Value System Model y formalizaciones vinculadas.

     Puerta G2           Comprensión suficiente para la decisión del caso, no exhaustividad del modelo.
```

## 26. DESIGN — Diseñar alternativas

```text
Esta fase debe ofrecer uno de los momentos más reveladores del demostrador: descubrir que una intervención puede modificar el espacio de posibilidades de un sistema.

     El usuario debe poder comparar el escenario de referencia con alternativas sin perder el contexto original.


        DESIGN · Diseñar alternativas

        ¿Qué nuevas posibilidades podemos abrir?
        Ejemplo abstracto de interacción. No corresponde a una ejecución del motor Diamond.

              Habilitar una transformación adicional

         Referencia                                                                                                                                         Alternativa




                                                                             S0                                                                                                                    S0




                                   S1                                                                               S2                                                                  S1                    S2




                                   S3                                                                               S4                                                                  S3                    S4


                                                    S4 bloqueado                                                                                                                               S4 bloqueado
         4                                                                                                                                                  4
         Estados alcanzables, incluido S0                                                                                                                   Estados alcanzables, incluido S0


          CAMBIO EN ALCANZABILIDAD

          0
          No hay diferencias respecto al escenario de referencia.



          ¿Qué valor tiene esta nueva posibilidad?
          Todavía no podemos determinarlo. Necesitamos relacionarla con el propósito, los criterios, los recursos y las consecuencias de realizarla.



     El ejemplo muestra deliberadamente un cambio de alcanzabilidad, no una medición de valor ni una estimación científica de ΔT_acc.


     De las posibilidades a las hipótesis



         Intervención
         Modificar una condición, capacidad o relación.




         Cambio computacional
         Identificar nuevas transformaciones o estados alcanzables.




         Hipótesis de valor
         Explicar por qué esas posibilidades podrían contribuir al propósito.




         Contraste
         Identificar evidencias, riesgos y condiciones que permitirían refutarla.



     Dimensión             Diseño de interacción

     Preguntas             Qué alternativas existen, cómo funcionarían y bajo qué supuestos.

     Instrumentos          Modelizar, Experimentar, Explorar y Evaluar.

     Visualización         Escenarios simultáneos, diferencias, trayectorias y condiciones.

     Resultado             A4 — Hipótesis y alternativas; A5 — Evidencia; A7 — Diseño preliminar.

     Puerta G3             Alternativas comparables, supuestos explícitos e hipótesis contrastables.
```

## 27. DECIDE — Decidir con evidencia

```text
El demostrador no debe convertirse en una herramienta que selecciona automáticamente la alternativa con mayor puntuación.






15/12/26, 19:53                                                                                                                          F4 - Experiencias Interactivas



     Debe ayudar a fundamentar una decisión responsable.


        DECIDE · Decidir con evidencia

        ¿Qué alternativa está justificada?
        Comparación cualitativa ilustrativa

        Criterio                                 Opción A                                    Opción B

        Acceso                                   Mejora esperada                             Mejora esperada

        Calidad                                  Por contrastar                              Por contrastar

        Equidad                                  Incierta                                    Incierta

        Esfuerzo                                 Moderado                                    Elevado

        Reversibilidad                           Alta                                        Limitada

        Evidencia                                Parcial                                     Insuficiente



              Conclusión provisional
          La evidencia no permite justificar todavía una ejecución. Puede ser razonable diseñar una prueba adicional.


        Posibles decisiones

            Seleccionar una alternativa

            Diseñar una prueba

            Investigar más

            Reformular las alternativas

            Aplazar o no continuar

        La selección y la autorización del siguiente paso se registrarán explícitamente en A6.



     La evaluación se organiza en cuatro dimensiones diferenciadas.


       Admisibilidad                                                                                                                          Preferencia
       ¿Respeta las restricciones?                                                                                                            ¿Cómo se compara según los criterios?



       Fundamentación                                                                                                                         Decisión
       ¿Qué evidencia respalda la evaluación?                                                                                                 ¿Qué actuación está justificada ahora?



     Dimensión               Diseño de interacción

     Preguntas               Qué alternativa, qué fundamento, qué incertidumbres y quién decide.

     Instrumentos            Evaluar, con apoyo de Experimentar y Explorar.

     Visualización           Matriz multidimensional, evidencias y trade-offs.

     Resultado               A6 — Value Decision Record.

     Puerta G4               Decisión justificada o incertidumbre impeditiva explícita.
```

## 28. ACT — Ejecutar y adoptar

```text
Aquí debemos distinguir cuidadosamente dos actividades que utilizan instrumentos relacionados, pero tienen naturaleza diferente.




       Ejecución computacional                                                                                                                Realización efectiva
       Realizar una secuencia sobre un modelo y examinar su traza.                                                                            Llevar una intervención autorizada a la práctica en su contexto.


       Produce resultados computacionales y diagnósticos.                                                                                     Requiere actuación, adopción y resultados observados.



     La ejecución computacional también puede utilizarse durante DESIGN como experimento. No requiere declarar que se ha iniciado ACT en el mundo real.


     Ejemplo de experiencia de ejecución computacional


        ACT · Instrumento Realizar

        Examinar una secuencia de transformación

              Condición de T3 no satisfecha




                                                                    T1                                                              T2                                                                T3

                                S0                                                                          S1                                                     S2                                            S3


                                                                                                                    Estado actual: S0
              Reiniciar                                                                                                                                                                                               Siguiente transformación


          Traza ilustrativa
          Secuencia pendiente de iniciar.

        Simulación de interfaz con estados predefinidos; no ejecuta Full Chain ni representa una intervención efectiva.



     Gobernanza de la realización



                                                                                                                                     Decisión A6






15/12/26, 19:53                                                                                                                                    F4 - Experiencias Interactivas



         Sin autorización de ejecución                                                                                                                  Con autorización explícita


         A7 permanece como propuesta. Puede desarrollarse el diseño o realizar preparativos únicamente dentro del alcance autorizado.                   Se habilitan las actuaciones incluidas en el alcance, recursos, condiciones y límites aprobados.



     Dimensión             Diseño de interacción

     Preguntas             Qué se realizará, quién, cómo, con qué autorización y qué se observará.

     Instrumentos          Realizar, principalmente.

     Visualización         Secuencias, trazas, bloqueos, dependencias y plan.

     Resultado             A7 — Value Blueprint & Delivery Plan.

     Puerta G5             Registro de lo efectivamente realizado, condiciones y resultados observados.


     Una traza computacional completada no supera por sí misma G5 para una intervención real.
```

## 29. LEARN — Aprender y renovar

```text
El recorrido no termina al obtener un resultado. Termina una iteración cuando el conocimiento obtenido puede informar una decisión o modificar la capacidad futura del sistema.


        LEARN · Aprender y renovar

        ¿Qué hemos aprendido?
        Datos ficticios de CLINIC-001 · No son observaciones empíricas


          Solicitudes fuera de plazo                                                                                                                    Atención prioritaria

          28% → 18%                                                                                                                                     96% → 96%
          −10 puntos porcentuales                                                                                                                       Sin cambio ilustrativo



          Carga de trabajo
          Posible incremento, sin medición comparable.



          Interpretación
          Una mejora parcial no permite concluir que se haya construido valor global. Existen criterios pendientes y limitaciones de atribución.


        ¿Qué conviene hacer ahora?

            Mantener lo que funciona

            Adaptar la intervención

            Investigar efectos secundarios

            Revisar el modelo y los criterios

            Abrir un nuevo ciclo



     Los indicadores de este ejemplo mantienen la reserva ya identificada en PT4.5 sobre denominadores, solicitudes abiertas y comparabilidad. No deben utilizarse como métricas operativas validadas.

     Dimensión            Diseño de interacción

     Preguntas            Qué ocurrió, qué sabemos, qué desconocemos y qué debe cambiar.

     Instrumentos         Valorar y Evaluar.

     Visualización        Criterios frente a resultados, efectos secundarios y evolución.

     Resultado            A8 — Value Learning Record.

     Puerta G6            Aprendizaje traducido en una decisión de mantenimiento, cambio o renovación.


     Puede registrarse aprendizaje metodológico o computacional sin haber ejecutado una intervención real, siempre que su naturaleza quede explícita.
```

## 30. A5 — La evidencia como elemento transversal

```text
A5 no debe aparecer como un formulario aislado entre DESIGN y DECIDE. Debe acompañar las afirmaciones relevantes durante todo el recorrido.



             Registro de evidencia

          AFIRMACIÓN
          La intervención podría reducir los retrasos.


              Evidencia a favor
          Resultado computacional compatible con el mecanismo propuesto.



              Evidencia contradictoria
          Posible incremento de carga de trabajo.



              Información pendiente
          Datos comparables y observaciones de una intervención efectiva.

        Ejemplo conceptual. Cada entrada real deberá conservar fuente, método, contexto, calidad, limitaciones y estado de verificación.



     El usuario podrá incorporar evidencia desde una hipótesis, un elemento del VSM, un resultado computacional o una evaluación. Todas estas operaciones actualizarán el mismo registro A5 mediante referencias, sin generar copias divergentes.
```

## 31. Experiencia de revisión de las puertas VALUE

```text
Las puertas metodológicas deben facilitar el juicio del usuario, no simular una validación automática inexistente.


        Prototipo conceptual de revisión humana

           G3 · Alternativas contrastables


        Alternativas contrastables

             Alternativas explícitas

             Supuestos críticos identificados

             Hipótesis contrastables

        0/3 aspectos marcados como revisados. Esto no acredita su conformidad.



        Conclusión propuesta de la revisión

             Avanzar con fundamento

             Revisar o reformular

             Evidencia insuficiente

             Aplazar





15/12/26, 19:53                                                                                                                         F4 - Experiencias Interactivas



               No continuar


     Los aspectos de revisión mostrados son propuestas de interfaz derivadas de las puertas canónicas. No constituyen una nueva escala de madurez ni criterios automáticos de certificación.
```

## 32. Matriz de instrumentos y fases

```text
Se conserva la matriz de relevancia propuesta en PT4.5.




                                                                            Mod.                                   Exp.                 Expl.                            Eval.                 Real.   Val.

            ALIGN                                                                  C                                      –                    –                          C                     –       C


            SENSE                                                                  P                                      C                    C                          C                     –       –


            CONNECT                                                                P                                      C                    P                          C                     –       –


            DESIGN                                                                 P                                      P                    P                          P                     C       C


            DECIDE                                                                 C                                      C                    C                          P                     C       C

            ACT                                                                    C                                      C                    C                          C                     P       C

            LEARN                                                                  C                                      C                    C                          P                     C       P

           P · Principal   C · Complementario        No prioritario


     La matriz orientará las sugerencias del recorrido guiado. No restringirá el acceso a los instrumentos ni sustituirá las autorizaciones.
```

## 33. Renovación del ciclo y revisión de decisiones

```text
Una característica diferenciadora del demostrador será permitir que el usuario comprenda las consecuencias de revisar una decisión anterior.



          ¿Qué ocurre si revisamos el caso?

             Modificar un criterio de valor


          Modelo computacional
          Conservado

          Exploraciones
          Conservadas si son independientes

          Evaluaciones
          Revisión requerida

          Decisión
          Revisión requerida



          Ejemplo de propagación selectiva. Los impactos efectivos dependerán de las referencias y revisiones del caso.


     Reabrir una fase no borra el trabajo anterior. Tampoco equivale automáticamente a revocar una autorización: ambas operaciones tendrán significado y trazabilidad propios.
```

## 34. Requisitos del recorrido guiado

```text
ID               Requisito propuesto

     REC01            Mantener ALIGN y las seis fases canónicas VALUE.

     REC02            Presentar propósito y preguntas guía en cada fase.

     REC03            Facilitar actividades mediante instrumentos compartidos.

     REC04            Permitir navegación iterativa y no lineal.

     REC05            Reutilizar información sin duplicar artefactos.

     REC06            Diferenciar oportunidad y solución.






15/12/26, 19:53                                                                                                                                    F4 - Experiencias Interactivas



     REC07           Mostrar VSM y formalización computacional diferenciados.

     REC08           Comparar escenarios preservando la referencia.

     REC09           Vincular posibilidades computacionales con hipótesis de valor.

     REC10           Facilitar evaluación multidimensional y abstención.

     REC11           Registrar fundamentos y autoridad de decisión.

     REC12           Diferenciar selección, diseño y autorización de ejecución.

     REC13           Separar ejecución computacional y realización efectiva.

     REC14           Mantener evidencia transversal y contradicciones visibles.

     REC15           Facilitar revisión humana de las puertas G0–G6.

     REC16           Relacionar resultados con criterios y contexto.

     REC17           Permitir aprendizaje y renovación del ciclo.

     REC18           Conservar historia y gestionar revisiones selectivamente.
```
