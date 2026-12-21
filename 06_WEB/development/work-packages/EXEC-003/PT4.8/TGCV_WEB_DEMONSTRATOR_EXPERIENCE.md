# TGCV Web — Demonstrator Experience v0.4

Base documental · PT4-DESIGN-CLOSE-001 · 15 diciembre 2026; reconciliación prioritaria R4 · 21 diciembre 2026

Un único demostrador: VALUE estructura el recorrido; Full Chain aporta capacidades computacionales. Este expediente conserva las 87 secciones recuperadas y los 113 identificadores originales. Los bloques de texto mantienen la disposición de la extracción PDF; las páginas SVG conservan las composiciones estáticas de origen. No equivalen a prototipos ejecutables.

## Reconciliación de aplicación prioritaria

- DEC-WEB-NAV-002: Aprende/Learn directo, sin desplegable.
- AJ-14: «De las posibilidades al valor» sin punto final. EN propuesto: “From possibilities to value”.
- L1: utilizar exclusivamente el activo autorizado; los bocetos no constituyen una variante aprobada.
- Distinguir accesibilidad de transformaciones y alcanzabilidad de estados. Las cifras esquemáticas no acreditan cálculos ni ΔT_acc.
- CLINIC-001: ficción, formalización pendiente; aumento potencial de carga es una tensión, no refutación automática de la reducción de demora. Denominadores y censura pendientes. No atribuir causalidad.
- ACT: distinguir intento explícito bloqueado, ejecución computacional y realización efectiva; G5 según alcance y evidencia. Las puertas ilustrativas no registran una aceptación real.
- Los textos históricos de avance y reservas se conservan como fuente, no como estado actual. No se acredita cierre PT4.6 ni PT4.8, implementación, equivalencia de motores o conformidad WCAG.


## Reconciliación prioritaria de Dirección · R4 · Opción B (2026-12-21)

**Decisión:** se adopta el rediseño interactivo B como criterio canónico de experiencia del demostrador y alcance del único correctivo consolidado. No se aprueba una mera modernización estética A ni una reconstrucción tecnológica integral C. La presente reconciliación prevalece en los aspectos de interacción sobre las composiciones históricas recuperadas cuando sean incompatibles con el nuevo principio; preserva las 87 secciones, 113 identificadores, capacidades, contratos y significado metodológico de la fuente. Las composiciones concretas aún se deben revisar y aprobar. Véase [registro R4 y alcance del mandato único](R2-HV-003-CRITERIO-EXPERIENCIA-Y-REVISION-R4.md). No implica inicio de ejecución, aprobación de compra, aceptación formal ni cierre.

### Principio rector de experiencia: Show, don't tell. Experiment, don't just read.

En la demo, el resultado útil y su contexto preceden a la entrada de datos. Desde que se abre un caso didáctico, la primera superficie muestra un ejemplo preparado y operativo: grafo, comparador, matriz, traza, resultado o borrador documental pertinente al instrumento. El visitante debe poder identificar y probar la primera acción útil directamente, sin relleno previo de formularios ni paso obligado por la guía. «Desde el primer segundo» es una aspiración de experiencia, no una garantía de latencia no medida: estado inicial útil, carga bajo demanda conservada, respuesta visible y progreso/cancelación cuando corresponda.

```mermaid
flowchart LR
  subgraph A["Flujo a sustituir"]
    direction TB
    A1["Formulario vacío"] --> A2["Transcribir datos"]
    A2 --> A3["Registrar o calcular"]
    A3 --> A4["Buscar e interpretar resultado"]
  end
  subgraph B["Opción B · resultado primero"]
    direction TB
    B1["Ejemplo precargado y resultado visible"] --> B2["Seleccionar objeto o variable"]
    B2 --> B3["Editar inline o en popover"]
    B3 --> B4["Observar cambio y sus límites"]
    B4 --> B2
    B4 --> B5["Confirmar registro si procede"]
  end
```

La experiencia de caso propio empieza con lienzo vacío accionable, creación mínima y ayudas contextualizadas, no con resultados inventados. Las plantillas, si se adoptan, serán explícitas y separadas. Mantener tres entradas aprobadas, Guiado/Libre y Esencial/Ampliado/Técnico, sin crear aplicaciones o recorridos obligatorios adicionales. Valores precargados no constituyen afirmaciones reales ni confirmaciones del usuario.

### Patrón compartido de interacción y respuesta

| Patrón | Aplicación preferente | Condición |
|---|---|---|
| Edición inline | Texto, etiqueta, valor o parámetro simple en su objeto visual | Etiqueta accesible de edición, validación, confirmar/cancelar; no interferir con selección o lectura. |
| Popover contextual | Configuración breve, condición, filtro o propiedades de un objeto | Anclaje al objeto, foco reversible, cierre y equivalente teclado/táctil; panel/diálogo adaptativo si no cabe. |
| Manipulación directa | Seleccionar nodos/aristas, crear conexiones, componer secuencias, elegir trayectoria | Operación explícita y alternativa estructurada accesible. Arrastre, reorganización y deshacer/rehacer solo con alcance y contrato verificados. |
| Inspector/detalle | Metadatos, relaciones, evidencia, fundamento, incertidumbre, procedencia e identificadores | Mostrar información esencial junto al resultado; detalles no ocultan límites materiales ni contradicciones. |
| Respuesta reactiva | Cambio válido de variable que modifica un resultado computado o representable | Actualización localizada; cálculo pequeño inmediato por objetivo, trabajo costoso asíncrono con estado/progreso y vigencia. |
| Confirmación explícita | Edición persistente, registro de observación, juicio, decisión, permiso o realización efectiva | Vista previa no equivale a registro. No emitir consentimiento ni autorización automática. |

Los formularios largos dejan de ser la superficie principal. Se admiten editores compactos, formularios estructurados alternativos para accesibilidad y operaciones complejas justificadas (p. ej., importación, formalización, autorización). No todo texto es editable; hacer distinguibles datos derivados, campos de entrada, evidencia aportada, juicio y elementos de solo lectura. Evitar edición ambigua por clic en navegación y evitar creación de revisiones con cada pulsación. Mantener reflow ES/EN, foco, teclado, lector, contraste y tacto, incluso cuando popover se sustituya por panel/diálogo.

```mermaid
flowchart TB
  U["Lienzo, tarjeta, matriz, traza o documento"] --> E["Selección + editor contextual"]
  E --> V{"Cambio válido"}
  V -->|"No"| D["Diagnóstico junto al campo"]
  D --> E
  V -->|"Sí"| P["Borrador / vista previa"]
  P --> Q{"Requiere cómputo"}
  Q -->|"No"| R["Representación actualizada"]
  Q -->|"Sí"| C["Operación coordinada y versionada"]
  C --> K{"Resultado vigente"}
  K -->|"Sí"| R
  K -->|"No"| S["Descartar resultado obsoleto y avisar"]
  R --> H{"Registrar o continuar probando"}
  H -->|"Experimentar"| E
  H -->|"Confirmar"| T["Comando validado y revisión persistida"]
  T --> R
```

La distinción entre borrador, escenario, revisión, cálculo, evidencia, juicio, decisión, permiso y realización es vinculante. Si una operación existente es necesariamente mutante (p. ej., creación de escenario), presentar su efecto y confirmación de forma clara, conservar la referencia y usar contratos existentes; no fingir que todos los motores admiten una vista previa sin mutación. Cancelar/restablecer no debe borrar historial. La creación de variantes no autoriza realizar ni implica valor global.

### Arquitectura de integración: capa interactiva, núcleo preservado

```mermaid
flowchart TB
  subgraph UI["Presentación TGCV · rediseño B"]
    SUR["6 superficies dominantes + expediente"]
    SH["Componentes comunes: edición inline, popover, inspector, comparación, estado vacío"]
    SUR <--> SH
    SH <--> AD["Adaptador de interacción: borradores, validación, comandos, foco, vigencia de resultados"]
  end
  subgraph EXIST["Arquitectura existente a preservar"]
    CO["Coordinador de operaciones"]
    ST["Store y revisiones"]
    API["Contratos FCAPI / VAPI"]
    EN["Motores y fixtures de referencia"]
    PE["Persistencia y recuperación"]
    CO <--> ST
    CO <--> API
    API <--> EN
    ST <--> PE
  end
  AD <--> CO
  AD <--> ST
```

Contraste preliminar con SHA técnico R4 `080883f98846063b5338d477dd2a4cc9bde5dc2f`: `web/src/lib/demonstrator/browser.mjs` usa Store/coordinador, operaciones, comandos, vigencia y render completo `panel.innerHTML`; `presentation.mjs` genera controles, formularios, tablas y SVG interactivo; `IntegratedDemonstrator.astro` mantiene apertura bajo demanda. Hay base favorable para reutilizar sin reescribir motor; la actualización localizada, editores accesibles, geometría, foco, equivalencia estructurada y control de borradores requieren ingeniería y pruebas. No se impone framework nuevo ni dependencia sin justificar impacto, licencia, carga y mantenimiento. No cambiar contrato científico por conveniencia visual.

### Superficies y primeras acciones visibles

| Instrumento | Resultado primero en ejemplo preparado | Edición y efecto |
|---|---|---|
| Modelizar | Grafo visible, tipos, relaciones y configuraciones | Crear/seleccionar/editar nodo o relación desde lienzo e inspector; validar y mostrar cambios; formalizar explícitamente antes de uso computacional. |
| Experimentar | Referencia y variante comparables de Diamond | Habilitar/deshabilitar transición, editar condición admitida, generar variante y visualizar diferencia; preservar referencia. |
| Explorar | Grafo de alcance, estado inicial y candidatas con límites | Elegir estado/objetivo/condiciones, recalcular y resaltar candidatas; transferir explícitamente a Realizar. |
| Evaluar | Alternativas y matriz comparativa con evidencia contextual | Cambiar criterio o perspectiva, comparar observaciones y límites, editar fundamento; registrar juicio/abstención/decisión y permiso separadamente. No crear puntuación global. |
| Realizar | Candidata y simulación ilustrativa claramente identificadas, traza navegable | Componer/seleccionar pasos, simular y mostrar primer bloqueo y no ejecutados; editar plan A7 y distinguir ejecución autorizada. |
| Valorar | Resultados sintéticos/ficticios reconocibles, diferencias y dimensiones no medidas | Seleccionar perspectiva y criterio, proponer registro desde fuente válida, editar juicio y A8. No atribuir causalidad, eficacia, seguridad ni valor global por diferencias ficticias. |
| Expediente | Borradores contextuales de A1–A8 y evidencia A5 accesibles | Editar texto/propiedades pertinentes sin duplicar entrada, confirmar revisión, volver al objeto origen con foco y posición. |

Diamond: ejemplo mínimo al abrir Experimentar/Explorar: A→C deshabilitada, desde A tres estados alcanzables y una candidata A→B→D; habilitar mediante control junto a transición y obtener cuatro estados y dos candidatas, incluyendo A→C→D. Mostrar que más posibilidades no implican más valor. Las cifras se obtienen del motor válido, no de una maqueta hardcodeada; la geometría y los estados visuales distinguen transición deshabilitada de nodo inalcanzable y transición habilitada no accesible en ese contexto. CLINIC: conservar H1–H6, H-V1, O0–O4, evidencia contradictoria, plan ilustrativo sin autorización, datos ficticios y límites; no ejecutar cálculo sobre formalización pendiente ni inferir causalidad. En cada superficie demostrar al menos una modificación material sin recorrer formulario largo y una forma equivalente de acceso no gráfico.

### Recepción del rediseño

La aceptación evaluará experiencia de primera apertura, interacción fluida sin transcripción de datos derivados, visualización legible de resultados/límites, respuesta y vigencia de cálculo, edición/confirmación/cancelación, foco y continuidad, regresión científica y persistencia. El estándar se aplica a los seis instrumentos, casos preparados y caso propio; no basta con una demostración aislada de Diamond. La guía final se escribirá sobre la versión estabilizada (PT4.11/PT2.7), con capturas reales ES/EN, campos relevantes y ejemplos completos. No exigir rediseños mayores tras la entrega: los ajustes finales previstos son localizados y no sustituyen criterios críticos o aceptación humana.


## Recuperación

Fuente original incluida, pp. 62–101. El PDF conserva la evidencia visual; la extracción no recupera código ni estados interactivos no impresos. Las secciones siguientes son recuperación documental, no una reescritura silenciosa.

## 1. Objetivo de PT4.8

```text
Transformar la arquitectura definida en una experiencia de usuario coherente, intuitiva y pedagógica que permita comprender cómo las transformaciones generativas pueden contribuir a la construcción de valor.

     No queremos simplemente trasladar las herramientas de Full Chain a una interfaz más atractiva. Queremos que el usuario comprenda qué está haciendo, por qué lo está haciendo, qué posibilidades descubre y cómo puede fundamentar sus decisiones.
```

## 2. Organización del trabajo

```text
He contrastado el alcance con EXEC-003                y los expedientes PT4.5 y PT4.6.

     Propongo siete bloques internos de diseño, sin modificar la WBS ni introducir nuevos Work Packages.


          1     Concepto de experiencia y perfiles de usuario
                Propósito, entrada y niveles de profundidad.

         2      Arquitectura de navegación y espacio de trabajo
                Composición visual, modos y navegación.

         3      Recorrido guiado VALUE
                Diseño detallado de ALIGN a LEARN.

         4      Experiencia de los seis instrumentos
                Editores, visualizaciones, controles y resultados.

         5      Casos de referencia y narrativa experimental
                Diamond, CLINIC-001 y casos propios.

         6      Sistema visual, Copy ES/EN y accesibilidad
                Pantallas, estados, mensajes y responsive.

          7     Consolidación y persistencia
                Experience, diagramas, prototipos y criterios de aceptación.



     Bloque 1 · Concepto de experiencia
```

## 3. La propuesta de valor del demostrador

```text
El demostrador debería permitir experimentar la diferencia entre comprender un sistema, transformar sus posibilidades y construir valor en un contexto determinado.


                   Comprender
          01
                   ¿Cómo funciona el sistema y qué limita sus posibilidades?



                   Transformar
          02
                   ¿Qué nuevas posibilidades podemos abrir?



                   Construir valor
          03
                   ¿Cuáles merecen ser realizadas, para quién y por qué?



                   Aprender
          04
                   ¿Qué hemos descubierto y qué podemos hacer ahora?


     Estas cuatro invitaciones son una síntesis comunicativa para el usuario, no una sustitución de las fases canónicas de VALUE.
```

## 4. Perfiles de usuario

```text
La misma experiencia debe resultar útil a personas con diferentes propósitos y conocimientos.

     Perfil               Propósito principal                                   Experiencia prioritaria

     Explorador           Comprender TGCV intuitivamente.                       Ejemplos y recorrido guiado.

     Estudiante           Asimilar los conceptos y sus relaciones.              Experimentación acompañada.

     Profesional          Analizar oportunidades de transformación.             VALUE y casos contextualizados.

     Investigador         Examinar mecanismos, resultados y límites.            Instrumentos, modelos y reproducibilidad.


     No construiremos cuatro aplicaciones diferentes. Adaptaremos la profundidad de una única experiencia.






15/12/26, 19:53                                                                                                                                     F4 - Experiencias Interactivas
```

## 5. Tres niveles de profundidad

```text
Esencial                                                                                                                                                                                                       Comprender

       Explicaciones intuitivas, acciones sugeridas, visualizaciones y resultados interpretados.




       Ampliado                                                                                                                                                                                                      Experimentar

       Configuración de escenarios, edición de modelos, comparación de alternativas y criterios.




       Detalle                                                                                                                                                                                                  Analizar y verificar

       Contratos, parámetros, trazas, procedencia, evidencias, integridad y reproducción.



     La profundidad será progresiva. El usuario podrá ampliar la información cuando la necesite, sin abandonar el caso ni reiniciar su trabajo.
```

## 6. Pantalla de entrada al demostrador

```text
Propongo este primer boceto de la experiencia de entrada, integrado bajo Experimenta.



        TGCV          Experimenta / Demostrador                                                                                                                                                                             ES · EN




                                                                                                                                     DEMOSTRADOR INTEGRADO TGCV

                                                                                                                                Transforma posibilidades.
                                                                                                                                     Construye valor.
                                                                                               Comprende un sistema, explora nuevas posibilidades y descubre cómo fundamentar decisiones de transformación.




        ¿Cómo quieres comenzar?


                  Descubrir las posibilidades
                  Experimenta cómo una transformación modifica lo que un sistema puede llegar a hacer.
          Caso Diamond · Introducción computacional

          Comenzar experiencia guiada



                  Construir valor en contexto
                  Explora una oportunidad, analiza alternativas y fundamenta decisiones mediante VALUE.
          Caso CLINIC-001 · Ejemplo ficticio

          Explorar el caso guiado



                  Trabajar con tus propios modelos
                  Accede libremente a los instrumentos del demostrador.

          Abrir espacio de trabajo


                                                                                                                                    Recuperar caso · Importar expediente




                                                                                                 Los ejemplos son didácticos. Los resultados computacionales no constituyen por sí mismos evidencia empírica.


     Primer boceto conceptual. Los accesos representan destinos previstos, todavía no implementados.
```

## 7. Dos modos de interacción, una misma experiencia

```text
Prototipo conceptual de navegación

        Caso de demostración
        Expediente DEMO-001 · Ilustrativo

           Modo guiado          Modo libre

        Recorrido VALUE

          ALIGN         SENSE      CONNECT        DESIGN        DECIDE    ACT      LEARN


          Comprende el sistema
          Representa relaciones, capacidades y restricciones.




            Expediente compartido A1–A8
            El caso y las selecciones se conservan al cambiar de modo.



     El modo guiado proporciona orientación metodológica. El modo libre proporciona acceso directo a las capacidades disponibles. Ambos conservan el mismo expediente.






15/12/26, 19:53                                                                                                                                F4 - Experiencias Interactivas
```

## 8. Principios de diseño de la experiencia

```text
ID              Principio propuesto

     EX01            Comprender antes de exigir configuración.

     EX02            Aprender mediante interacción y experimentación.

     EX03            Mostrar el propósito de cada operación.

     EX04            Visualizar las posibilidades y sus cambios.

     EX05            Explicar resultados, restricciones e incertidumbre.

     EX06            Ofrecer profundidad progresiva.

     EX07            Mantener continuidad entre modos.

     EX08            Evitar formularios y registros redundantes.

     EX09            Distinguir posibilidades, decisiones y valor.

     EX10            Facilitar la autonomía del usuario.
```

## 9. Avance de PT4.8

```text
Concepto de experiencia definido
     1/7 Primer bloque interno de diseño

     El siguiente bloque será Arquitectura de navegación y espacio de trabajo. Diseñaremos la pantalla principal del demostrador, que será el entorno desde el que el usuario realizará todo el recorrido VALUE y utilizará los instrumentos Full Chain.

     Las tres invitaciones de entrada, los cuatro perfiles, el Copy y los diez principios EX son propuestas nuevas de diseño. CLINIC-001 conserva su reserva de formalización computacional. Los bocetos son conceptuales, no implementación Astro.

     Persistiremos el diseño completo, incluyendo los diagramas y las composiciones visuales, al consolidar PT4.8.

     Consumo acumulado de Codex: cero.
```

## 10. Arquitectura de navegación

```text
Propongo distinguir tres niveles de navegación, cada uno con una función diferente.


          NIVEL 1 · NAVEGACIÓN GLOBAL TGCV
                                                                                                                           Explora Investiga Aprende Experimenta Conecta




          NIVEL 2 · DEMOSTRADOR INTEGRADO

                                                                            Inicio y casos                                                                                                    Recorrido guiado


                                                                       Espacio de trabajo libre                                                                                             Expediente e historial




          NIVEL 3 · CONTEXTO DE TRABAJO

                                                                                                                                           Caso activo
                                                                                                                                    Modelo · escenario · revisión

                                                       Modelizar                                                                            Experimentar                                                                 Explorar


                                                           Evaluar                                                                             Realizar                                                                  Valorar




     La navegación global permanece reconocible. El demostrador adquiere su propio espacio de trabajo, pero no se convierte en una aplicación visualmente ajena a TGCV.
```

## 11. Organización del espacio de trabajo

```text
La pantalla principal se estructura en seis regiones funcionales.






15/12/26, 19:53                                                                                                                        F4 - Experiencias Interactivas




                  01 · Cabecera global TGCV


                  02 · Contexto del caso y sesión


                                                                                                    03 · Recorrido VALUE / navegación instrumental


                     04 · Instrumentos                                                                      05 · Área principal de trabajo                                    06 · Panel contextual

                                 Modelizar                                                                                                                                         Orientación

                              Experimentar
                                                                                                                                                                                     Propósito
                                     Explorar
                                                                                                                                                                                    Evidencias
                                     Evaluar
                                                                                                                                                                                    Artefactos
                                     Realizar

                                     Valorar                                                                 Controles · acciones · resultados                                    Diagnósticos




                                                                                                    Estado · persistencia · integridad · información de ejecución

       Wireframe estructural de escritorio. Las proporciones son orientativas.


     Región                                    Función

     01 · Cabecera global                      Identidad, navegación TGCV e idioma.

     02 · Contexto del caso                    Caso activo, escenario, revisión, modo y sesión.

     03 · Orientación                          Fase VALUE activa y propósito del trabajo.

     04 · Instrumentos                         Acceso a las seis capacidades principales.

     05 · Área de trabajo                      Editores, visualizaciones, operaciones y resultados.

     06 · Panel contextual                     Orientación, evidencia, artefactos y diagnósticos.


     La región 05 debe dominar visualmente. Las demás regiones están al servicio de la actividad que el usuario realiza en ella.
```

## 12. Prototipo navegable del espacio de trabajo

```text
El siguiente boceto permite experimentar con la organización propuesta, cambiar de fase, seleccionar instrumentos, modificar la profundidad y consultar el expediente.

     No ejecuta el motor Full Chain: los datos y resultados son ilustrativos.



       TGCV Experimenta / Demostrador                                                                                                                                                                 ES · EN




       Caso Diamond
       DEMO-001 · Revisión ilustrativa 01
           Referencia


          Guiado         Libre


         ALIGN          SENSE        CONNECT     DESIGN         DECIDE      ACT      LEARN


         Comprende el sistema
         ¿Qué relaciones, capacidades y restricciones configuran sus posibilidades?


       Profundidad        Esencial



                                                    Modelizar                                                                       Experimentar                                   Explorar



                                                      Evaluar                                                                         Realizar                                     Valorar



         Representación del sistema
         Representa elementos, relaciones y condiciones.






15/12/26, 19:53                                                                                                                     F4 - Experiencias Interactivas




                                                                                                            S1



                                          S0                                                                                                                         S3            S4



                                                                                                            S2


         Modelo del sistema · Escenario de referencia


          Orientación      Expediente       Estado


         Comprende el sistema
         ¿Qué relaciones, capacidades y restricciones configuran sus posibilidades?
         Artefacto relacionado: A3 · Modelo del sistema de valor

           Anterior                                                                                                                                                                     Consultar siguiente fase


       Prototipo de interacción · Sin cálculos ni guardado real


     Este boceto permite apreciar una característica esencial: cambiar de instrumento no obliga a cambiar de fase metodológica, y cambiar de modo no obliga a reiniciar el caso.
```

## 13. Composición adaptable a la actividad

```text
No todas las operaciones necesitan la misma distribución del espacio.

     Propongo tres composiciones reutilizables dentro de la misma interfaz.


       A · Exploración visual




       Grafos, mapas y trayectorias.




       B · Comparación simultánea






15/12/26, 19:53                                                                                                                     F4 - Experiencias Interactivas




                                                                              Referencia                                                                             Alternativa




       Escenarios, alternativas y resultados.




       C · Trabajo documental




       Hipótesis, evidencia, decisiones y aprendizaje.



     Instrumento                        Composición prioritaria

     Modelizar                          Exploración visual

     Experimentar                       Comparación simultánea

     Explorar                           Exploración visual y comparación

     Evaluar                            Comparación simultánea y documental

     Realizar                           Exploración visual y documental

     Valorar                            Comparación simultánea y documental


     El usuario podrá ampliar el área principal y contraer los paneles secundarios cuando necesite concentrarse en una representación compleja.
```

## 14. Navegación metodológica no lineal

```text
VALUE no debe representarse como un asistente convencional de siete pasos obligatorios.






15/12/26, 19:53                                                                                                                       F4 - Experiencias Interactivas




                                                                                                                                    SENSE



                                                      LEARN                                                                                                            CONNECT



                                                                                                                                    ALIGN
                                                                                                                               Gobernanza


                                                     ACT                                                                                                                 DESIGN




                                                                                                                                    DECIDE



              Recorrido de referencia     Revisión y realimentación


     El usuario podrá consultar cualquier fase, volver a revisar una hipótesis o modificar una representación anterior.

     Sin embargo, debemos separar claramente tres acciones:

          Navegar: acceder a cualquier fase o instrumento.
          Revisar: modificar información y comprobar sus consecuencias sobre el expediente.
          Aceptar o autorizar: registrar una decisión fundamentada con alcance explícito.

     La navegación nunca equivaldrá a superar una puerta VALUE.
```

## 15. Visibilidad del expediente de construcción de valor

```text
El expediente A1–A8 no debería quedar oculto en una sección administrativa. Debe estar disponible durante todo el trabajo.


              Expediente del caso
       Ejemplo ilustrativo de estados documentales
               Intención de valor
         A1
               Aceptado
               Oportunidad de valor
         A2
               En revisión
               Modelo del sistema
         A3
               Borrador
               Hipótesis y alternativas
         A4
               Borrador
               Registro de evidencia
         A5
               En revisión
               Decisión de valor
         A6
               Sin iniciar
               Plan de realización
         A7
               Sin iniciar
               Registro de aprendizaje
         A8
               Sin iniciar



         A5 permanece transversal: las evidencias pueden incorporarse y consultarse desde cualquier fase.



     Los estados documentales se mostrarán independientemente de la vigencia de los resultados, la naturaleza de la evidencia y las autorizaciones de actuación.
```

## 16. Adaptación responsive

```text
En dispositivos móviles no debemos intentar reproducir tres columnas estrechas. Debemos reorganizar el espacio manteniendo las capacidades funcionales.

     Escritorio                                                                                                                          Móvil






15/12/26, 19:53                                                                                                                       F4 - Experiencias Interactivas




                                                                                                                                                                                               Instrumentos ▾




                                                                                                                                                                                                  Trabajo




                                                                                                                                                                                                Contexto ▾
                                            Paneles simultáneos


     Orientación, instrumentos, trabajo y contexto visibles.                                                                             Área de trabajo prioritaria y paneles desplegables.


     Elemento                        Escritorio                            Móvil

     Recorrido VALUE                 Barra horizontal                      Fase activa y selector

     Instrumentos                    Panel lateral                         Selector desplegable

     Visualización                   Lienzo amplio                         Lienzo adaptable

     Comparación                     Paneles simultáneos                   Vista alternable y tabla comparativa

     Expediente                      Panel contextual                      Panel desplegable

     Detalle técnico                 Panel ampliable                       Secciones expandibles


     Las visualizaciones complejas deberán ofrecer zoom, desplazamiento controlado y una representación textual alternativa. La comparación móvil deberá preservar las diferencias relevantes, no limitarse a mostrar dos pantallas independientes sin contexto.
```

## 17. Continuidad del trabajo

```text
La interfaz deberá conservar el contexto de la actividad ante las operaciones habituales.

     Acción del usuario                    Comportamiento esperado

     Cambiar de fase                       Conserva caso y escenario.

     Cambiar de instrumento                Conserva modelo y resultados pertinentes.

     Cambiar de modo                       Conserva el expediente y permite recuperar la orientación anterior.

     Cambiar de idioma                     Conserva datos, identificadores y selecciones.

     Cambiar de profundidad                Amplía o reduce información, no modifica el modelo.

     Recargar la página                    Recupera la última revisión guardada correctamente.

     Modificar una condición               Señala los resultados dependientes que requieren actualización.

     Salir del demostrador                 Advierte si existen cambios no guardados.

     Importar otro caso                    Valida antes de sustituir el contexto activo.


     La continuidad no es únicamente una característica de usabilidad. Es también una garantía de integridad del trabajo realizado.
```

## 18. Correspondencia con la arquitectura PT4.6

```text
Elemento de experiencia                                               Componente arquitectónico

     Espacio de trabajo                                                    DemonstratorApp

     Contexto del caso                                                     CaseHeader

     Recorrido metodológico                                                ValueJourney

     Instrumentos y área principal                                         InstrumentWorkspace

     Expediente A1–A8                                                      ArtifactExplorer

     Orientación y diagnósticos                                            ContextPanel

     Sesión, recuperación e intercambio                                    SessionControls

     Continuidad y revisiones                                              Coordinador y Store compartido


     No se requiere introducir un segundo sistema de navegación o estado de dominio para implementar la experiencia guiada.
```

## 19. Requisitos de navegación y espacio de trabajo

```text
ID              Requisito propuesto

     NAV01           Integración reconocible en la navegación TGCV.






15/12/26, 19:53                                                                                                                     F4 - Experiencias Interactivas



     NAV02              Contexto del caso siempre identificable.

     NAV03              Separación de navegación global, metodológica e instrumental.

     NAV04              Acceso no lineal a las fases VALUE.

     NAV05              Acceso directo a los seis instrumentos.

     NAV06              Continuidad entre modos guiado y libre.

     NAV07              Profundidad progresiva sin modificación del dominio.

     NAV08              Composiciones adaptables a la actividad.

     NAV09              Comparación simultánea cuando el espacio lo permita.

     NAV10              Expediente A1–A8 accesible transversalmente.

     NAV11              Distinción entre navegación, revisión y autorización.

     NAV12              Visibilidad de vigencia, incertidumbre y diagnósticos.

     NAV13              Equivalencia funcional escritorio y móvil.

     NAV14              Recuperación del contexto y del trabajo guardado.

     NAV15              Navegación accesible mediante teclado y tecnologías de asistencia.
```

## 20. Avance de PT4.8

```text
Arquitectura de experiencia definida
     2/7 Dos bloques de diseño completados

         Concepto de experiencia

         Arquitectura de navegación y espacio de trabajo

         Recorrido guiado VALUE

         Experiencia de los seis instrumentos

         Casos de referencia y narrativa experimental

         Sistema visual, Copy ES/EN y accesibilidad

         Consolidación y persistencia

     Las seis regiones funcionales, las tres composiciones adaptables y los quince requisitos NAV constituyen propuestas nuevas de diseño. Las proporciones definitivas, los puntos de ruptura responsive y la usabilidad efectiva deberán verificarse durante la
     implementación.

     Los diagramas y wireframes de este bloque se incorporarán al expediente canónico de PT4.8. Todavía no he realizado escrituras en GitHub ni modificaciones de código.

     Siguiente bloque: diseño detallado del recorrido guiado VALUE, donde definiremos, para cada fase, qué verá el usuario, qué preguntas deberá abordar, qué instrumentos utilizará, qué resultados obtendrá y cómo podrá revisar las puertas metodológicas.

     Consumo acumulado de Codex: cero.
```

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

## 35. Avance de PT4.8

```text
Recorrido guiado definido
     3/7 42,9 % de los bloques internos de diseño

         Concepto de experiencia

         Arquitectura de navegación y espacio de trabajo

         Recorrido guiado VALUE

         Experiencia de los seis instrumentos

         Casos de referencia y narrativa experimental

         Sistema visual, Copy ES/EN y accesibilidad

         Consolidación y persistencia

     Hasta ahora hemos definido 43 principios y requisitos de experiencia: 10 EX, 15 NAV y 18 REC.

     Los bocetos interactivos de este bloque constituyen propuestas de diseño, no resultados de Full Chain ni validación de VALUE. La formalización computacional de CLINIC-001 sigue pendiente. No he modificado el estándar metodológico, escrito código en
     GitHub ni actualizado TRACK.

     En la consolidación de PT4.8 deberán persistirse tanto el diseño del recorrido como los diagramas y las especificaciones de interacción.

     Siguiente bloque: experiencia detallada de los seis instrumentos. Entraremos en el diseño de los editores, controles, visualizaciones y resultados de Modelizar, Experimentar, Explorar, Evaluar, Realizar y Valorar, conectando cada operación con los contratos
     definidos en PT4.6.

     Consumo acumulado de Codex: cero.
```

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

## 47. Avance de PT4.8

```text
Experiencia instrumental definida
     4/7 57,1 % de los bloques internos de diseño

         Concepto de experiencia

         Arquitectura de navegación y espacio de trabajo

         Recorrido guiado VALUE

         Experiencia de los seis instrumentos

         Casos de referencia y narrativa experimental

         Sistema visual, Copy ES/EN y accesibilidad

         Consolidación y persistencia


     67                                                                                             6/6                                                                            0
     Requisitos de experiencia acumulados                                                           Instrumentos diseñados                                                         Créditos adicionales Codex

     Las interfaces, los controles y los 24 requisitos INS son nuevas propuestas de diseño. Los bocetos son interactivos, pero utilizan datos ilustrativos y no ejecutan el motor Full Chain. Quedan pendientes su implementación, validación funcional y persistencia
     canónica en el bloque 7. No he efectuado escrituras en GitHub ni actualizado TRACK.

     Siguiente bloque: casos de referencia y narrativa experimental.

     Definiremos cómo utilizar Diamond y CLINIC-001 como experiencias complementarias de descubrimiento: una orientada a comprender las transformaciones generativas y otra a comprender el proceso contextual de construcción de valor, ambas dentro del
     mismo demostrador integrado.
```

## 48. Dos casos, un único demostrador

```text
S0



                               S1                                                                                 S2



                                                                               S3
       CASO COMPUTACIONAL                                                                                                                  CASO METODOLÓGICO






15/12/26, 19:53                                                                                                                         F4 - Experiencias Interactivas



       Diamond                                                                                                                                CLINIC-001
       Descubrir nuevas posibilidades                                                                                                         Construir valor en contexto
       Comprender cómo las condiciones, las transformaciones y sus relaciones modifican las posibilidades de un sistema.                      Comprender cómo identificar oportunidades, formular hipótesis, decidir y aprender en un sistema organizativo.


       Abstracción elevada. Complejidad contextual reducida.                                                                                  Contexto enriquecido. Complejidad metodológica mayor.


     Las ilustraciones representan la naturaleza de cada caso, no sus modelos computacionales exactos.

     Dimensión               Diamond                                          CLINIC-001

     Pregunta central        ¿Qué nuevas posibilidades podemos abrir?         ¿Cómo podemos construir valor?

     Fundamento              Full Chain                                       VALUE

     Énfasis                 Transformaciones generativas                     Construcción contextual de valor

     Experiencia inicial     Experimental                                     Metodológica

     Aprendizaje             Accesibilidad, alcanzabilidad, trayectorias      Propósito, criterios, evidencia, decisión y aprendizaje

     Naturaleza              Modelo computacional de referencia               Caso organizativo ficticio


     Ambos utilizarán la misma arquitectura, los mismos instrumentos y el mismo sistema de persistencia. La diferencia estará en el contenido del caso, su narrativa y las actividades sugeridas.
```

## 49. Fundamento documental

```text
He recuperado las dos fuentes originales en el corte canónico d717c36831c7… :

     Fuente                                              Función

     Full Chain Demonstrator Contract 001                Contrato computacional, recorrido completo y criterios de aceptación.

     VALUE Case CLINIC-001 v1.1                          Caso ficticio integral, artefactos A1–A8 y razonamiento metodológico.


     La narrativa experimental debe respetar estas fuentes. No vamos a sustituir los casos existentes por ejemplos nuevos que pierdan la trazabilidad con el trabajo anterior.
```

## 50. Experiencia de entrada al demostrador

```text
Propongo que la entrada no obligue al usuario a conocer previamente VALUE ni Full Chain.


        TGCV · EXPERIMENTA


        De las posibilidades a la construcción de valor
        Explora cómo transformar un sistema, descubrir nuevas posibilidades y convertirlas en oportunidades de valor.



        ¿Por dónde quieres comenzar?

                  Descubrir nuevas posibilidades
                  Diamond · Experiencia computacional
          Experimenta con las condiciones de un sistema y descubre cómo cambia su espacio de transformaciones.



                  Construir valor en contexto
                  CLINIC-001 · Experiencia metodológica
          Investiga una oportunidad organizativa y recorre el proceso de construcción de valor.




            Crear un caso propio

            Recuperar un caso



     Boceto de composición de la pantalla inicial.

     No introduciría un cuestionario previo sobre el perfil del usuario. La propia elección de experiencia y la profundidad progresiva permitirán adaptar el recorrido sin añadir fricción.
```

## 51. Diamond — Narrativa de descubrimiento computacional

```text
La narrativa se organizará alrededor de una pregunta fundamental:

     ¿Qué podemos hacer que antes no podíamos hacer?

     El usuario irá descubriendo que las posibilidades de transformación no dependen únicamente de la estructura de un sistema, sino también de las condiciones, restricciones y relaciones que operan sobre él.


     Secuencia de descubrimientos


                  01 · Comprende el sistema
                  Identifica sus estados, transformaciones y relaciones.


                  02 · Descubre las restricciones
                  Investiga por qué determinadas transformaciones no están disponibles.


                  03 · Introduce un cambio
                  Modifica una condición o intervención manteniendo la referencia.


                  04 · Abre nuevas posibilidades
                  Compara las transformaciones accesibles y los estados alcanzables.


                  05 · Explora las trayectorias
                  Identifica diferentes caminos y sus requisitos.


                  06 · Realiza una transformación
                  Ejecuta una secuencia y examina sus resultados o bloqueos.


                  07 · Interpreta el valor
                  Relaciona los resultados con un propósito y un contexto explícitos.


                  08 · Conserva lo aprendido
                  Inspecciona, exporta y reproduce el expediente experimental.


     Estas ocho actividades pedagógicas agrupan las diez etapas del contrato Full Chain. No las sustituyen ni eliminan ninguna de sus capacidades.
```

## 52. El momento de descubrimiento

```text
Considero especialmente importante que Diamond permita al usuario experimentar personalmente el cambio en el espacio de posibilidades.

     No debería limitarse a observar una animación predeterminada.

     El siguiente boceto muestra el tipo de interacción que buscamos, utilizando un modelo didáctico simplificado, independiente del fixture Diamond original.






15/12/26, 19:53                                                                                                                                      F4 - Experiencias Interactivas


        EXPERIENCIA COMPUTACIONAL · BOCETO

        ¿Qué nuevas posibilidades puedes abrir?

          Intervenciones disponibles

                  Habilitar la condición de T3

                  Satisfacer el prerrequisito de T4


                                                                                                                                          Comparar con la referencia


         Referencia                                                                                                                                       Escenario alternativo




                                                                           S0                                                                                                                    S0
                                             T1                                                                 T2                                                                     T1                 T2



                                    S1                                                                           S2                                                                   S1                      S2


                                           T3                                                                T4                                                                        T3                T4
                                                                           S3                                                                                                                    S3


                                                 S3 no alcanzable                                                                                                                          S3 no alcanzable

        Modelo lógico simplificado. Los resultados se derivan de los controles de este boceto, no del motor Full Chain ni de una evaluación temporal acreditada.



     Este ejemplo permite introducir una distinción importante: aumentar el número de trayectorias posibles no implica necesariamente aumentar el número de estados alcanzables.

     También permite plantear preguntas posteriores sobre redundancia, flexibilidad, restricciones y capacidad de adaptación.
```

## 53. Descubrimientos conceptuales de Diamond

```text
Descubrimiento                   Comprensión que buscamos

     D01 · Estructura                 Un sistema admite diferentes representaciones.

     D02 · Condiciones                Una transformación declarada no es necesariamente accesible.

     D03 · Relaciones                 Las relaciones entre transformaciones condicionan sus posibilidades.

     D04 · Intervención               Modificar condiciones puede modificar el espacio accesible.

     D05 · Alcanzabilidad             Un cambio local puede producir consecuencias indirectas.

     D06 · Trayectorias               Diferentes secuencias pueden conducir al mismo resultado.

     D07 · Ejecución                  Una trayectoria candidata no garantiza una ejecución satisfactoria.

     D08 · Valor                      Abrir posibilidades no equivale automáticamente a construir valor.

     D09 · Reproducibilidad           Las conclusiones dependen de entradas, reglas y condiciones explícitas.


     Estas ideas conectarán con los contenidos de fundamentos TGCV y, posteriormente, con las explicaciones correspondientes del libro.
```

## 54. CLINIC-001 — Narrativa de construcción de valor

```text
El segundo caso partirá de una situación organizativa reconocible.

     La pregunta que articula el caso original es cómo mejorar el acceso a las citas sin deteriorar la calidad asistencial, perjudicar a determinados pacientes ni sobrecargar al personal.


        CLINIC-001 · CASO FICTICIO






15/12/26, 19:53                                                                                                                             F4 - Experiencias Interactivas



        Una clínica necesita mejorar el acceso a las citas




        La dirección recibe quejas por demoras en la asignación de citas. Sospecha que existen dificultades de coordinación, pero todavía desconoce las causas.


          Tu reto
          Investigar la oportunidad y fundamentar una actuación que contribuya al propósito sin comprometer las salvaguardas del sistema.


        La organización, las personas y los datos del caso son ficticios. No se trabaja con datos sanitarios reales.



     A diferencia de Diamond, aquí no empezaremos por el grafo. Empezaremos por la intención de valor y el problema de decisión.
```

## 55. El sistema de valor de CLINIC-001

```text
El documento canónico identifica siete elementos y siete relaciones funcionales en su representación inicial. Podemos aprovechar directamente sus identificadores para construir la experiencia visual.



        Value System Map
        Representación propuesta de E01–E07 y R01–R07






15/12/26, 19:53                                                                                                                        F4 - Experiencias Interactivas




                                                                                                                                      E01
                                                                                                                                    Paciente
                                                                                                                                    Cuidador

                                                                                          R01


                                                      E02                                                                             E04
                                          Recepción                                                                            Coordinación
                                                                                                                                 de citas                                              R06


                                     R02                                                                                        R04


                                                                                                    R02                                                                 R05
                                                      E06                                                                             E03                                        E05
                                          Sistema de                                                                           Administración                                 Profesional
                                            registro                                                                             de citas                                      sanitario
                                                                                                    R03

                                                                                                                                R07

                                                                                                                                                                                        R07
                                                                                                                                      E07
                                                                                                                                Dirección de
                                                                                                                                operaciones
        Modelo contextual provisional. Las conexiones funcionales no acreditan relaciones causales ni procedimientos reales.



     A partir de esta representación, el usuario podrá cambiar entre las cinco vistas del VSM:

     Vista                                    Pregunta que facilita

     Value System Map                         ¿Cómo funciona el conjunto?

     Value Network Map                        ¿Cómo se relacionan los actores?

     Collective Intelligence Map              ¿Qué sabemos y qué conocimiento falta?

     Value Capability Map                     ¿Qué capacidades existen y cuáles necesitamos?

     Value Flow Map                           ¿Cómo fluyen las solicitudes y dónde aparecen fricciones?


     No será necesario crear cinco modelos diferentes. Serán cinco perspectivas del mismo VSM.
```

## 56. El descubrimiento metodológico

```text
La experiencia debe permitir que el usuario comprenda por qué una hipótesis aparentemente razonable necesita ser contrastada.


        SENSE · HIPÓTESIS DE DESCUBRIMIENTO

        ¿Qué podría explicar las demoras?

             H1 · Solicitudes incompletas

             H2 · Revisión de pendientes

             H3 · Demanda y capacidad

             H4 · Duplicidades

             H5 · Diferencias entre solicitudes

             H6 · Variación temporal



        Hipótesis seleccionada
        La ausencia de revisión compartida podría retrasar la detección de bloqueos.
        ¿Qué necesitamos investigar?
        Examinar antigüedad de pendientes, frecuencia de revisión y tiempos de resolución.
        Estado: hipótesis no confirmada






15/12/26, 19:53                                                                                                                     F4 - Experiencias Interactivas



     Las seis hipótesis proceden del caso CLINIC-001. Las sugerencias de contraste son propuestas de interacción coherentes con sus preguntas de descubrimiento.

     Seleccionar una hipótesis no descartará las demás ni la convertirá en una causa demostrada.
```

## 57. Recorrido de CLINIC-001

```text
Fase              Experiencia propuesta                                                                   Artefacto

     ALIGN             Comprender el propósito y las salvaguardas.                                             A1

     SENSE             Investigar síntomas, hipótesis e incertidumbres.                                        A2

     CONNECT           Comprender actores, capacidades, flujos y restricciones.                                A3

     DESIGN            Formular y contrastar opciones de intervención.                                         A4

     DECIDE            Justificar qué actuación sería razonable.                                               A6

     ACT               Examinar una prueba operativa hipotética y sus condiciones.                             A7

     LEARN             Interpretar los resultados simulados y sus limitaciones.                                A8


     A5 conservará las evidencias, supuestos, contradicciones e incertidumbres durante todo el recorrido.


     El desenlace del caso

     El documento original plantea, como decisión ilustrativa, una prueba de cuatro semanas basada en la revisión diaria de solicitudes pendientes y excepciones de prioridad, condicionada a la confirmación de recursos, responsables y salvaguardas.

     La experiencia no presentará esta opción como la solución que el usuario debe necesariamente descubrir.

     Será una alternativa de referencia que podrá examinar, cuestionar y comparar.


        LEARN · RESULTADOS SIMULADOS

        ¿Ha mejorado el sistema?

        Solicitudes fuera de plazo

        Referencia                                                                                                                                                                                                                                         28%


        Resultado simulado                                                                                                                                                                                                                                 18%

        Reducción ilustrativa de 10 puntos porcentuales.



        Atención prioritaria dentro de plazo
                                                                                                                                                                                                                                                     96% → 96%
        Sin variación en el ejemplo



        Carga administrativa
        Incremento comunicado en el escenario ficticio



        ¿Qué podemos concluir?

              La intervención ha demostrado su eficacia.

              Existe una mejora parcial simulada que requiere mayor contraste.

              No existe ningún aprendizaje posible.


     Se mantienen las reservas sobre la definición de los indicadores, denominadores y comparabilidad identificadas en PT4.5.
```

## 58. El puente entre Diamond y CLINIC-001

```text
Este es probablemente el aspecto más importante del diseño narrativo integrado.

     No queremos que el usuario perciba TGCV como una teoría de grafos por un lado y VALUE como una metodología de gestión por otro.






15/12/26, 19:53                                                                                                                                        F4 - Experiencias Interactivas




                                                                          TRANSFORMACIONES GENERATIVAS




                                                                                                    Nuevas posibilidades
                                                                                             Transformaciones · Capacidades
                                                                                                Alternativas · Trayectorias




                                                                                              CONSTRUCCIÓN DE VALOR


                                            Propósito                                                                                   Contexto                                                                                     Criterios



                                             Evidencia                                                                                   Decisión                                                                             Aprendizaje



       Relación conceptual: las posibilidades abiertas se interpretan, seleccionan y realizan en un contexto de construcción de valor. El propósito y el aprendizaje también realimentan la investigación de nuevas posibilidades.


     Diamond permite comprender cómo se abre un espacio de posibilidades. CLINIC-001 permite comprender cómo investigar, seleccionar y valorar posibilidades en un contexto determinado.

     La integración computacional de ambos niveles deberá demostrarse, no darse por supuesta. La formalización ejecutable de CLINIC-001 continúa pendiente y no debe inventarse para completar artificialmente la narrativa.
```

## 59. Profundidad progresiva de la experiencia

```text
En lugar de crear versiones básica y avanzada del demostrador, propongo tres niveles de profundidad sobre las mismas entidades e instrumentos.



        Una experiencia, diferentes niveles de profundidad

           Esencial     Ampliado       Técnico

        DESCUBRIMIENTO

        Una condición ha cambiado.

        Ahora existe una posibilidad que antes no estaba disponible.






15/12/26, 19:53                                                                                                                                   F4 - Experiencias Interactivas




                                                                                                           Nueva posibilidad
                                                S1                                                                                                                                                                   S2



          La profundidad modifica la presentación, no las reglas, el estado del caso ni los resultados.



     Esta solución permitirá atender tanto al público que descubre TGCV como a investigadores, ingenieros y profesionales que necesitan examinar el fundamento técnico.
```

## 60. Casos de referencia y casos propios

```text
Los casos precargados deberán mantenerse como referencias inmutables.




                                                                         Diamond original                                                                                                CLINIC-001 original


                                                                                                                                         Crear copia de trabajo


                                                                                                                                     Caso editable del usuario
                                                                                                                           Identidad propia · Referencia de origen · Revisiones




                                                                        Guardar localmente                                                                                              Exportar expediente



     El usuario también podrá iniciar un caso vacío o importar un modelo compatible. Estas opciones no dependerán de haber completado previamente los casos de referencia.
```

## 61. Requisitos de la narrativa experimental

```text
ID             Requisito propuesto

     CAS01          Incorporar Diamond y CLINIC-001 como referencias complementarias.

     CAS02          Mantener la trazabilidad con sus fuentes canónicas.

     CAS03          Utilizar la misma arquitectura e instrumentos en ambos casos.

     CAS04          Preservar los casos originales y generar copias editables.

     CAS05          Facilitar la creación e importación de casos propios.

     CAS06          Permitir descubrimiento mediante intervención activa.

     CAS07          Mantener las diez etapas computacionales de Full Chain.

     CAS08          Mostrar cambios de accesibilidad y alcanzabilidad diferenciados.

     CAS09          Conservar el recorrido VALUE y los artefactos A1–A8.

     CAS10          Diferenciar ficción, hipótesis, cálculo y observación.

     CAS11          Evitar atribuciones causales no fundamentadas.

     CAS12          Conectar las posibilidades con el propósito y los criterios de valor.

     CAS13          Incorporar profundidad progresiva sin duplicar modelos.

     CAS14          Facilitar la continuidad entre experimentación y aprendizaje.

     CAS15          Vincular los descubrimientos con fundamentos y contenidos del libro.

     CAS16          No presentar formalizaciones pendientes como capacidades acreditadas.
```

## 62. Relación con la arquitectura general de TGCV Web

```text
El demostrador ocupará una posición central entre las diferentes experiencias de la web.



                                                                                                                                         Home · Playground
                                                                                                                                         Despertar la curiosidad




                                                                                                                              Experimenta · Demostrador integrado
                                                                                                                                    Descubrir, comprender y aplicar

                                                                                 Diamond                                                                                                    CLINIC-001




                                                                              Investiga                                                                                                        Aprende
                                                                       Fundamentos y evidencia                                                                                        Libro y guía del demostrador



     Las referencias a contenidos profundos serán contextuales. Por ejemplo, al explorar una transformación bloqueada, el usuario podrá acceder a la explicación del concepto correspondiente sin perder el estado de su experimento.

     Los destinos concretos se reconciliarán con la arquitectura Starlight que se está desarrollando en F1 y F2.
```

## 63. Avance de PT4.8

```text
Narrativa experimental definida
     5/7 71,4 % de los bloques internos de diseño

           Concepto de experiencia

           Arquitectura de navegación y espacio de trabajo

           Recorrido guiado VALUE




15/12/26, 19:53                                                                                                                      F4 - Experiencias Interactivas



         Experiencia de los seis instrumentos

         Casos de referencia y narrativa experimental

         Sistema visual, Copy ES/EN y accesibilidad

         Consolidación y persistencia


     83                                                                                                2                                                                            0
     Requisitos acumulados                                                                             Casos de referencia                                                          Consumo Codex


     Reservas y decisiones de diseño

     La pantalla de entrada, las ocho actividades pedagógicas de Diamond, los nueve descubrimientos conceptuales y los tres niveles de profundidad son propuestas nuevas de diseño. El fixture exacto Diamond deberá recuperarse y contrastarse antes de
     implementar su narrativa definitiva. Los bocetos presentados no ejecutan Full Chain.

     No he efectuado escrituras en GitHub ni actualizado TRACK. La persistencia de las especificaciones, matrices y diagramas queda incluida en el bloque 7.

     Siguiente bloque: sistema visual, Copy ES/EN y accesibilidad.

     Definiremos la identidad específica del demostrador dentro de TGCV Web, la composición en escritorio y móvil, el lenguaje visual de los grafos, las convenciones de interacción, los textos bilingües y los criterios de aceptación de accesibilidad.
```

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

## 80. Avance de PT4.8

```text
Diseño visual y editorial definido
     6/7 85,7 % de los bloques internos de diseño

          Concepto de experiencia

          Arquitectura de navegación y espacio de trabajo

          Recorrido guiado VALUE






15/12/26, 19:53                                                                                                                            F4 - Experiencias Interactivas



         Experiencia de los seis instrumentos

         Casos de referencia y narrativa experimental

         Sistema visual, Copy ES/EN y accesibilidad

         Consolidación y persistencia


       Requisitos acumulados                                                                         Configuraciones visuales propuestas                                         Consumo Codex

       113                                                                                           24                                                                          0

       EX · Experiencia                                                                                                                                                                                                                                          10

       NAV · Navegación                                                                                                                                                                                                                                          15

       REC · Recorrido VALUE                                                                                                                                                                                                                                     18

       INS · Instrumentos                                                                                                                                                                                                                                        24

       CAS · Casos de
                                                                                                                                                                                                                                                                 16
       referencia

       VIS · Sistema visual                                                                                                                                                                                                                                      18

       ACC-D · Accesibilidad                                                                                                                                                                                                                                     12



     Reservas y decisiones de diseño

     Los umbrales responsive, las convenciones gráficas, la paleta oscura, el microcopy bilingüe y las configuraciones de validación son propuestas nuevas pendientes de aceptación. Los bocetos no constituyen una implementación ni acreditan accesibilidad.

     He recuperado los tokens CSS vigentes en la rama documental, pero queda pendiente reconciliar las últimas modificaciones de identidad y temas de F1 y F2. No he efectuado escrituras en GitHub ni actualizado TRACK.


     Siguiente bloque: consolidación completa de PT4.8
     El último bloque deberá producir un expediente directamente utilizable por Codex cuando esté disponible su cuota incluida:

           TGCV Web Demonstrator Experience v0.3, como especificación maestra de experiencia.
           Matriz consolidada de los 113 requisitos y su trazabilidad.
           Especificaciones de los seis instrumentos y del recorrido VALUE.
           Diagramas SVG de navegación, espacio de trabajo, grafos, narrativa y composiciones responsive.
           Catálogo de Copy ES/EN.
           Matriz de aceptación visual, funcional y de accesibilidad.
           Persistencia en GitHub, recuperación independiente y comprobación de integridad, incluida la inspección visual de los diagramas.

     Con ello podremos presentar PT4.8 para aceptación y preparar los mandatos agrupados de implementación de PT4.7, PT4.9 y PT4.10, sin consumir créditos adicionales de Codex.
```

## 81. Estructura del expediente

```text
Entregable                                 Función

     Demonstrator Experience v0.3               Especificación maestra de experiencia.

     Matriz de requisitos                       Consolidación de los 113 requisitos propuestos.

     Matriz de trazabilidad                     Correspondencia con PT4.4, PT4.5 y PT4.6.

     Especificación instrumental                Comportamiento de los seis instrumentos.

     Recorrido VALUE                            Fases, actividades, artefactos y puertas.

     Catálogo Copy ES/EN                        Textos de interfaz y diagnósticos.

     Diagramas y composiciones                  Referencias visuales para implementación.

     Matriz de aceptación                       Comprobaciones funcionales, visuales y de accesibilidad.


     La especificación no sustituirá los contratos computacionales ni los documentos metodológicos canónicos. Definirá cómo se presentan y utilizan sus capacidades dentro de TGCV Web.
```

## 82. Arquitectura consolidada de la experiencia

```text
15/12/26, 19:53                                                                                                                         F4 - Experiencias Interactivas




                                                                                                                                    TGCV WEB
                                                                                                                         Experimenta


                                                                                         ENTRADA AL DEMOSTRADOR

                                               Diamond                                                                          CLINIC-001                                      Caso propio


                                                                                                    Crear · Recuperar · Importar




                                                                           CASO DE CONSTRUCCIÓN DE VALOR

                                                    Recorrido guiado                                                                                                     Exploración libre




                                                                            ESPACIO DE TRABAJO COMPARTIDO

                                              Modelizar                                                                      Experimentar                                         Explorar


                                                  Evaluar                                                                            Realizar                                      Valorar

                                                                                         Contexto · Inspección · Resultados



                                                                                              EXPEDIENTE TRANSVERSAL

                                A1                             A2                             A3                             A4                     A5                   A6        A7        A8




                                                                                    CONTINUIDAD Y TRAZABILIDAD
                                                                                       Persistencia · Historial · Exportación


15/12/26, 19:53                                                                                                                                F4 - Experiencias Interactivas




        Arquitectura de experiencia consolidada. Las conexiones representan acceso y continuidad, no una secuencia obligatoria de ejecución.
```

## 83. Inventario consolidado

```text
113 requisitos
     EX · Experiencia                                                                                                                                                                                                                                               10

     NAV · Navegación                                                                                                                                                                                                                                               15

     REC · Recorrido VALUE                                                                                                                                                                                                                                          18

     INS · Instrumentos                                                                                                                                                                                                                                             24

     CAS · Casos de
                                                                                                                                                                                                                                                                    16
     referencia

     VIS · Sistema visual                                                                                                                                                                                                                                           18

     ACC-D · Accesibilidad                                                                                                                                                                                                                                          12

     La trazabilidad deberá conservar los identificadores originales. No procede renumerar ni reformular silenciosamente los requisitos al trasladarlos al documento maestro.
```

## 84. Correspondencia con los trabajos anteriores y posteriores

```text
Paquete                Relación con PT4.8

     PT4.4                  Capacidades computacionales y garantías de Full Chain.

     PT4.5                  Recorrido VALUE, artefactos e instrumentos.

     PT4.6                  Arquitectura, contratos, estado y persistencia.

     PT4.7                  Adaptación y validación del motor y componentes.

     PT4.9                  Implementación de la experiencia interactiva.

     PT4.10                 Integración definitiva en Experimenta.

     PT4.11                 Guía y aceptación funcional.

     PT2.7                  Documentación del demostrador en Starlight.

     PT5.1                  Validación integrada de TGCV Web.
```

## 85. Reconciliación con las decisiones recientes de F1

```text
He identificado dos decisiones posteriores que deben prevalecer sobre los bocetos anteriores:

           DEC-WEB-NAV-002: Aprende/Learn como acceso directo, sin desplegable.
           AJ-14: «De las posibilidades al valor» como expresión editorial aprobada, sin punto final.

     La consolidación debe incorporar estas decisiones y recuperar el monograma L1 exacto, evitando introducir una variante de identidad no autorizada.
```

## 86. Puertas de aceptación propuestas

```text
Puerta             Condición

     P01                Integridad documental de los 113 requisitos.

     P02                Trazabilidad con las fuentes canónicas.

     P03                Coherencia entre experiencia y arquitectura técnica.

     P04                Equivalencia funcional de los dos modos.

     P05                Cobertura de los seis instrumentos.

     P06                Fidelidad de los casos de referencia.

     P07                Coherencia visual con TGCV Web.

     P08                Equivalencia editorial ES/EN.

     P09                Especificación de accesibilidad verificable.

     P10                Persistencia remota y recuperación íntegra.
```

## 87. Estado de consolidación y siguiente actuación

La recuperación literal de los 113 requisitos está completada y contrastada con el PDF. Las 87 secciones se conservan; la versión histórica permanece en CONS-001. La matriz individual canónica incorpora correspondencias propuestas, no aceptadas, con PT4.5 y PT4.6. Los criterios de aceptación no se han ejecutado.

| Puerta | Estado documental |
|---|---|
| P01 | 113 identificadores y criterios recuperados |
| P02 | Correspondencias propuestas; revisión semántica pendiente |
| P03–P06 | Especificaciones recuperadas; contraste integrado pendiente |
| P07 | Diagramas parciales; activo L1 e inspección integral pendientes |
| P08–P09 | Especificaciones recuperadas; validación pendiente |
| P10 | Depósito y recuperación remota pendientes |

No se declara aceptación formal ni se inicia implementación. El mandato agrupado se encuentra en MANDATO-IMPLEMENTACION.md.
