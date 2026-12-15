# instrumentos

## 36. Arquitectura funcional de los instrumentos

```text
Recorrido metodológico VALUE
                                                                                                                       ALIGN · SENSE · CONNECT · DESIGN · DECIDE · ACT · LEARN




                                                                                                                                             I01                                                                                                                 I02

          Modelizar                                                                                                                                     Experimentar
          Representar y comprender el sistema.                                                                                                          Modificar condiciones y comparar escenarios.



                                                                                                                                             I03                                                                                                                 I04

          Explorar                                                                                                                                      Evaluar
          Descubrir posibilidades y trayectorias.                                                                                                       Contrastar alternativas y fundamentos.



                                                                                                                                             I05                                                                                                                 I06

          Realizar                                                                                                                                      Valorar
          Examinar secuencias y llevar decisiones a la acción.                                                                                          Interpretar resultados y renovar capacidades.




                                                                                                                                    Caso de construcción de valor
                                                                                                                      Estado compartido · Modelos · Escenarios · Expediente A1–A8




                                                                             Full Chain                                                                                                                          VALUE
                                                                    Capacidades computacionales                                                                                                         Capacidades metodológicas
```

## 37. Gramática común de interacción

```text
Cada instrumento dispondrá de cinco regiones funcionales reutilizables.

     Región                        Función

     Contexto                      Identificar caso, modelo, escenario y revisión activos.

     Configuración                 Seleccionar entradas, parámetros y condiciones.

     Representación                Visualizar el objeto sobre el que se trabaja.

     Operaciones                   Editar, calcular, comparar o registrar.

     Resultados                    Interpretar salidas, diagnósticos, evidencias y limitaciones.


     Las operaciones computacionales tendrán una identidad visual diferenciada de las operaciones de edición, aceptación metodológica y autorización.






15/12/26, 19:53                                                                                                                      F4 - Experiencias Interactivas



     Por ejemplo, calcular una trayectoria, seleccionar una alternativa y autorizar su realización son tres acciones distintas, aunque se refieran a la misma transformación.
```

## 38. I01 — Modelizar / Model

```text
Propósito: comprender el sistema y construir las representaciones necesarias para investigar sus posibilidades de transformación.

     Modelizar debe permitir avanzar desde una representación contextual, comprensible para un usuario no especializado, hasta una representación formal susceptible de tratamiento computacional.



              Modelizar
        Prototipo de interfaz · Modelo ilustrativo

           VSM         Sistema         TGCV




                                                                                                             S1




                                              S0                                                                                                                      S3                             S4




                                                                                                             S2


        Inspeccionar
                                 S2
        estado


           Estado S2
           Transiciones salientes: 1
           La posición gráfica no modifica la semántica del modelo.




              A3 · Modelo del sistema de valor



     Capacidades de edición

     Editor                        Operaciones

     VSM                           Actores, necesidades, capacidades, relaciones, conocimiento y flujos.

     Grafo del sistema             Estados, transiciones, condiciones y restricciones.

     Grafo TGCV                    Transformaciones y relaciones entre transformaciones.

     Condiciones                   Definición, evaluación contextual y revisión de vigencia.

     Correspondencias              Derivación, inspección, aceptación, rechazo y aplicación explícita.

     Formalización                 Vinculación justificada entre VSM y modelos computacionales.


     El editor visual, la representación tabular y la importación estructurada deberán operar sobre el mismo modelo subyacente.


     Revisión de correspondencias


        Revisar una correspondencia candidata
        Ejemplo conceptual de correspondencia derivada






15/12/26, 19:53                                                                                                                                  F4 - Experiencias Interactivas




                                                                                                            Transición candidata
                                             S1                                                                                                                                                        S2




                                                                                                             Transformación T2

              Pendiente de revisión

              Aceptar correspondencia

              Rechazar correspondencia

                                                                                                                                    Aplicar correspondencia aceptada


         Sin decisión de revisión.

        Demostración del flujo de interacción, sin modificar un modelo real.



     Este mecanismo preserva la separación entre derivación, revisión y aplicación establecida en PT4.6.
```

## 39. I02 — Experimentar / Experiment

```text
Propósito: investigar cómo las modificaciones de un sistema afectan a sus posibilidades, manteniendo una referencia estable.

     El concepto central será el escenario experimental. El usuario podrá crear variantes, introducir intervenciones y comparar sus consecuencias sin sobrescribir el modelo de referencia.



             Experimentar
        Experimento abstracto · Resultados ilustrativos predefinidos


          Referencia                                                                                                                                  Variante A
          SC-000                                                                                                                                      SC-001
          Condición C1: FALSE                                                                                                                         Condición C1:
          Revisión preservada                                                                                                                           UNKNOWN



                                                                                                                                          Comparar escenarios



        Referencia                                                                                                                                  Variante A

        4                                                                                                                                           4
        Estados alcanzables                                                                                                                         Estados alcanzables


          Δ alcanzabilidad: 0
          La condición es desconocida. No se habilita la transición.


        No se ejecuta Full Chain. El ejemplo presupone satisfechas las demás restricciones.



     Organización del instrumento

     Componente                        Función

     Gestor de escenarios              Crear, duplicar, seleccionar y recuperar variantes.

     Editor de intervenciones          Modificar condiciones, capacidades, relaciones o configuraciones admitidas.

     Comparador                        Mostrar diferencias entre referencia y alternativa.

     Inspector de cambios              Identificar qué se ha modificado y qué permanece constante.

     Registro experimental             Conservar entradas, resultados, configuración y procedencia.


     La comparación deberá distinguir cambios estructurales del modelo, cambios de condiciones y cambios de preferencias. No todas estas modificaciones afectan de la misma manera a los resultados.
```

## 40. I03 — Explorar / Explore

```text
Propósito: descubrir qué transformaciones están disponibles, qué estados pueden alcanzarse y qué trayectorias permiten llegar a ellos.

     Este instrumento debe ser especialmente relevante para comprender la aportación conceptual de TGCV.


     Tres perspectivas complementarias


             Explorar

            Accesibilidad       Alcanzabilidad      Trayectorias






15/12/26, 19:53                                                                                                                                     F4 - Experiencias Interactivas




                                                                                                                      S1




                                          S0                                                                                                                                                               S3              S4




                                                                                                                      S2



        Transformaciones accesibles desde S0

        T1 · S0 → S1                                                                                                                                                                                                            Disponible

        T2 · S0 → S2                                                                                                                                                                                                            Disponible

        Accesibilidad local bajo las condiciones del escenario.



        Ejemplo didáctico estático. No es una salida del motor computacional.



     Exploración acotada

     El usuario deberá poder configurar límites de exploración y comprender su efecto.



        Límite de enumeración

        Máximo de trayectorias a mostrar                                                                                                                                                                                                8


            Trayectoria candidata 1                                                                                                                                                                                               3 pasos

            Trayectoria candidata 2                                                                                                                                                                                               3 pasos

            Trayectoria candidata 3                                                                                                                                                                                               4 pasos

            Trayectoria candidata 4                                                                                                                                                                                               4 pasos

            Trayectoria candidata 5                                                                                                                                                                                               5 pasos

            Trayectoria candidata 6                                                                                                                                                                                               6 pasos



            Enumeración completa en este ejemplo

        Conjunto ficticio de seis trayectorias. La alcanzabilidad se calcula independientemente de este límite de enumeración.



     Controles previstos

     Control                    Función

     Estado inicial             Determinar el punto de partida.

     Objetivo                   Seleccionar un estado o transformación de interés.

     Restricciones              Exigir o excluir elementos cuando el contrato lo admita.

     Preferencias               Ordenar candidatos mediante criterios explícitos.

     Límites                    Acotar enumeración y recursos computacionales.

     Inspector                  Examinar trayectoria, condiciones y razones de bloqueo.


     El instrumento nunca presentará una búsqueda truncada como prueba de inexistencia de otras trayectorias.
```

## 41. I04 — Evaluar / Evaluate

```text
Propósito: transformar resultados, alternativas e hipótesis en fundamentos explícitos para la decisión.

     Evaluar será el punto de encuentro entre la exploración computacional y el razonamiento contextual VALUE.



         Full Chain                                                                                                                                      VALUE
         Trayectorias, restricciones, preferencias y resultados computacionales.                                                                         Propósito, criterios, hipótesis, evidencia, riesgos y contexto.




                                                                                                                                      Evaluación multidimensional
                                                                                                                                 Admisibilidad · Preferencia · Fundamentación





15/12/26, 19:53                                                                                                                                   F4 - Experiencias Interactivas




                                                                                                                                    Decisión humana fundamentada
                                                                                                                                        A6 · Value Decision Record




     Comparador de alternativas


             Evaluar
        Alternativas ficticias

        Perspectiva de comparación

           Trayectoria        Recursos     Evidencia



          Alternativa A                                                                                                                                                                                                                 Admisible

                                                                                                                                                                                                                                          3 pasos



          Alternativa B                                                                                                                                                                                                                 Admisible

                                                                                                                                                                                                                                          5 pasos



          Alternativa C                                                                                                                                                                                                              No admisible

                                                                                                                                                                                                                                          2 pasos



          Interpretación
          A es preferible a B si solo se minimiza el número de pasos. C incumple una restricción y queda excluida.


        La preferencia computacional no equivale a una decisión de valor.



     Componentes de evaluación

     Componente                               Función

     Editor de criterios                      Criterios de A1, restricciones, unidades y reglas de comparación.

     Comparador de alternativas               Diferencias, ventajas, inconvenientes y trade-offs.

     Inspector de evidencia                   Fuentes, contradicciones, calidad y limitaciones.

     Editor de hipótesis                      Mecanismos esperados y condiciones de refutación.

     Registro de decisión                     Fundamentos, autoridad, alcance y revisión futura.


     No se incorporará una puntuación universal de valor. Cuando los criterios o resultados no sean comparables, el sistema deberá permitir una conclusión de incomparabilidad o abstención.
```

## 42. I05 — Realizar / Realize

```text
Propósito: comprender la dinámica de una secuencia de transformación y conectar las decisiones autorizadas con su realización.

     Este instrumento tendrá dos espacios diferenciados.




       Ejecución computacional                                                                                                                         Plan y realización efectiva
       Secuencias, estados, condiciones, trazas y bloqueos.                                                                                            Actuaciones, responsables, dependencias, adopción y resultados.
       Full Chain                                                                                                                                      VALUE · A7



     Inspector de ejecución


             Realizar
        Secuencia computacional ilustrativa


                                                                                                                                             T1 → T2 → T3


                                                                        Ejemplo bloqueado                                                                                                                       Ejemplo completado


               T1
               S0 → S1

               T2
               S1 → S2

               T3
               Condición requerida no satisfecha



        BLOCKED · Secuencia bloqueada

        Estado final de la traza: S2. No existe resultado de ejecución completada.

        Resultados predefinidos para ilustrar la interfaz; no son ejecuciones reales.



     Plan de realización

     El espacio metodológico de A7 deberá permitir organizar las actuaciones en función de su alcance autorizado.

     Actuación ilustrativa                              Estado                          Dependencia

     Diseñar la intervención                            Completada                      Decisión de diseño

     Preparar recursos                                  Propuesta                       Autorización específica

     Ejecutar prueba piloto                             No autorizada                   Recursos y autorización

     Registrar observaciones                            Pendiente                       Realización efectiva

     Revisar resultados                                 Pendiente                       Evidencia disponible


     El demostrador facilitará el registro de actuaciones. No ejecutará automáticamente intervenciones externas ni confundirá la aceptación de una propuesta con una autorización operativa.
```

## 43. I06 — Valorar / Assess Value

```text
Propósito: comprender el significado de los resultados en relación con el propósito, los criterios de valor, los afectados y el contexto.

     Aquí culmina la conexión entre transformaciones generativas y construcción de valor.



         Transformación
         Cambio realizado sobre el sistema.






15/12/26, 19:53                                                                                                                                         F4 - Experiencias Interactivas



           Resultado
           Qué ha cambiado o qué se ha observado.




           Valoración contextual
           Qué significa ese resultado para los afectados y los criterios.




           Aprendizaje
           Qué debemos conservar, modificar o investigar.




     Cuadro de valoración contextual


                Valorar
          CLINIC-001 · Resultados ficticios

          Perspectiva de valoración

               Pacientes       Profesionales        Organización

          Solicitudes fuera de plazo

          Referencia                                                                                                                                                                                      28%

          Alternativa                                                                                                                                                                                     18%
          −10 puntos porcentuales en el ejemplo.



          Atención prioritaria                                                                                                                                                                    96% → 96%

          Equidad                                                                                                                                                                            No determinada


            Valor global no determinado
            Las perspectivas no se agregan automáticamente. Deben examinarse las limitaciones, los conflictos y los efectos sobre los diferentes afectados.


          Datos ilustrativos, con reservas sobre denominadores y comparabilidad. No constituyen evidencia empírica.



     Componentes previstos

     Componente                              Función

     Registro de resultados                  Resultados computacionales u observaciones externas diferenciadas.

     Comparador contextual                   Contraste con intención, criterios y referencia.

     Inspector de efectos                    Consecuencias previstas, imprevistas y distributivas.

     Registro de aprendizaje                 Lecciones, incertidumbres y capacidades a renovar.

     Renovación del ciclo                    Propuesta de mantenimiento, revisión o nueva iteración.


     No se introducirá el IVS como indicador operativo ni una escala de madurez CCV no validada.
```

## 44. Continuidad entre instrumentos

```text
Uno de los principales objetivos de diseño es que el usuario no tenga que reconstruir su trabajo al cambiar de instrumento.


                  Modelizar
           1                                                                                                                                                                                      Modelo M-001
                  Representación del sistema


                  Experimentar
           2                                                                                                                                                                                    Escenario SC-001
                  Intervención sobre el modelo


                  Explorar
           3                                                                                                                                                                                 Exploración EXP-001
                  Trayectorias y posibilidades


                  Evaluar
           4                                                                                                                                                                                 Alternativa ALT-001
                  Hipótesis, evidencia y decisión


                  Realizar
           5                                                                                                                                                                                  Ejecución RUN-001
                  Traza y resultado


                  Valorar
           6                                                                                                                                                                                 Valoración VAL-001
                  Interpretación y aprendizaje



                                                                                                                                             Un mismo expediente
                                                                                                                           Referencias a entidades y revisiones, no copias independientes.



     El diagrama muestra una posible secuencia de trabajo, no un orden obligatorio de utilización.
```

## 45. Correspondencia con PT4.6

```text
He recuperado y contrastado el expediente de arquitectura integrada PT4.6                       .

     Los instrumentos mantienen los componentes y la separación de responsabilidades allí definidos.

     Instrumento           Componentes principales                                                         Contratos lógicos
                                                                                                           asociados

     Modelizar             VSMEditor, SystemGraphEditor, TransformationGraph, ConditionEditor,             FCAPI01–07; VAPI01–04
                           CorrespondenceReview

     Experimentar          ScenarioManager, InterventionEditor, ScenarioComparison                         FCAPI06–10, 13; VAPI05–
                                                                                                           07

     Explorar              AccessibilityView, ReachabilityView, TrajectoryExplorer, CandidateInspector     FCAPI08–12, 15; VAPI04–
                                                                                                           07

     Evaluar               CriteriaEditor, AlternativeComparison, EvidencePanel, DecisionEditor            FCAPI10–12, 14; VAPI07–
                                                                                                           10

     Realizar              SequenceEditor, ExecutionTrace, BlockageInspector, DeliveryPlanEditor           FCAPI13–15; VAPI10–13

     Valorar               OutcomeEditor, ContextualAssessment, LearningEditor                             FCAPI14–15; VAPI13–15


     Las operaciones de intercambio, recuperación, revisión de puertas y renovación del ciclo serán transversales.

     Esta asignación conserva el diseño lógico anterior. No acredita todavía firmas implementadas ni equivalencia entre motores.
```

## 46. Requisitos de experiencia de los instrumentos

```text
ID                 Requisito propuesto

     INS01              Gramática de interacción común a los seis instrumentos.






15/12/26, 19:53                                                                                                                      F4 - Experiencias Interactivas



     INS02           Contexto activo identificable en todas las operaciones.

     INS03           Edición visual y estructurada sobre el mismo modelo.

     INS04           Diferenciación entre VSM y los dos grafos computacionales.

     INS05           Formalización explícita y revisable.

     INS06           Derivación, revisión y aplicación separadas de correspondencias.

     INS07           Creación de variantes sin sobrescribir la referencia.

     INS08           Comparación simultánea de escenarios.

     INS09           Identificación de intervenciones y condiciones efectivas.

     INS10           Diferenciación entre accesibilidad y alcanzabilidad.

     INS11           Exploración de trayectorias con límites visibles.

     INS12           Diagnóstico de bloqueos y resultados incompletos.

     INS13           Preferencias computacionales explícitas y reproducibles.

     INS14           Evaluación multidimensional sin agregación universal.

     INS15           Visibilidad de restricciones, incertidumbres e incomparabilidad.

     INS16           Vinculación de hipótesis, evidencia y decisiones.

     INS17           Separación de decisión y autorización.

     INS18           Inspección de secuencias y trazas de ejecución.

     INS19           Separación de ejecución computacional y realización efectiva.

     INS20           Plan de realización vinculado al alcance autorizado.

     INS21           Valoración desde diferentes perspectivas contextuales.

     INS22           Distinción entre resultados, valor y atribución causal.

     INS23           Aprendizaje y renovación de capacidades.

     INS24           Continuidad del estado y trazabilidad entre instrumentos.
```
