# TGCV Web · MOI Interface Design v0.1
Fecha: 2026-12-17. Estado: apertura de bloque de diseño autorizada; propuestas pendientes de aprobación. Referencia: DEC-WEB-STARLIGHT-003. No autoriza implementación.

## Propósito
Interfaz entre ciencia TGCV y potencial de aplicación industrial, orientada a necesidades y problemáticas del visitante. Evitar el salto desde la aproximación general de Home al documento especializado. No añadir página estática principal ni menú. Identidad visual propia dentro del sistema TGCV.

## Fuentes y límites
Candidato técnico 33298f5fb3429af48699f4ab27467a8cac171de4, web/src/content/docs/library/research/opportunities.md. Reconciliar cinco ámbitos Home, seis escenarios ilustrativos Starlight y cuatro oportunidades industriales controladas (dos rutas de descubrimiento con evidencia delimitada y dos detenidas por límites de identificación/reproducibilidad). No son taxonomías equivalentes. No asignar madurez sectorial ni afirmar aplicaciones industriales validadas. Potencial y madurez de evidencia son dimensiones distintas.

## Boceto A · continuidad de experiencia
Home: De la exploración a la práctica → interfaz visual (necesidades, capacidades, madurez, potencial) → Starlight: fundamentación, alcance, evidencias y oportunidades de desarrollo.
Componente reutilizable: representación sintética en Home; interacción al comienzo de MOI Starlight, seguida del corpus; acceso desde Introducción de Investigación; enlaces selectivos desde Experimenta únicamente con correspondencia efectiva.

## Boceto B · mapa radial
Centro TGCV / Ciencia y valor, dos anillos concéntricos y seis nodos conectados radialmente: arriba Agentes de IA; arriba derecha Gemelos digitales; abajo derecha Infraestructuras digitales; abajo Energía y movilidad; abajo izquierda Organizaciones y sociedad; arriba izquierda Fabricación y producción. Primeros tres TG #176B78, últimos tres CV #9C542F, sin significado de madurez asociado al color. Sustituir abreviaturas del boceto por iconos originales TGCV. Leyenda conceptual provisional: potencial identificado, contexto explorado, evidencia delimitada, límites de evidencia. No constituye escala ordinal ni clasificación efectiva. Adaptar a claro/oscuro y móvil.

## Boceto C · explorador interactivo
Título: ¿Dónde puede ayudarte TGCV? Selector de seis ámbitos (3×2 en escritorio, adaptable). Panel: necesidad o problemática, potencial de aplicación, situación de evidencia, enlace Profundiza en la oportunidad. Ejemplos provisionales:
| Ámbito | Necesidad | Potencial | Evidencia |
|---|---|---|---|
| Agentes de IA | Cambios de herramientas, permisos y dependencias | Arquitecturas agénticas, planificación, autonomía, coordinación | Experimentación sintética delimitada |
| Gemelos digitales | Anticipar alternativas de mantenimiento y evolución | Mantenimiento, simulación, operación adaptativa | Contexto analizado en profundidad |
| Infraestructuras digitales | Alternativas de recuperación ante cambios operativos | Resiliencia, orquestación, automatización | Experimentación sintética en orquestación y evidencia delimitada cloud |
| Energía y movilidad | Restricciones energéticas y opciones de movilidad | Flexibilidad, coordinación multidominio, recursos | Experimentación sintética delimitada |
| Organizaciones y sociedad | Modificar oportunidades efectivas | Transformación organizativa, políticas públicas, acceso | Evidencias y límites diferenciados |
| Fabricación | Alternativas ante cambios de recursos y configuración | Fabricación flexible, planificación, reconfiguración | Límites de identificación de admisibilidad en caso industrial estudiado |

## Funciones
Orientar (reconocer necesidades), identificar posibilidades (aportación potencial), situar madurez (distinguir concepto, exploración, evidencia y fronteras). Futuro posible: descubrimiento de oportunidades y conexión con colaboradores, no autorizado.

## Bloque de diseño propuesto
1. Recuperar fuentes canónicas MOI, evidencia, Home y Starlight; reconciliar taxonomías y unidades de análisis.
2. Definir modelo de información y representación de madurez con trazabilidad por oportunidad, no por sector.
3. Diseñar alternativas visuales e interacción, incluyendo recorrido Home–MOI y accesibilidad.
4. Prototipar ES/EN, claro/oscuro y responsive; revisar con Dirección.
5. Consolidar especificación y criterios de aceptación; solicitar autorización de implementación separada.

Los bocetos son especificaciones conceptuales reproducibles, no capturas ni artefactos interactivos ejecutables. No se modifican corpus, código, TRACK ni main en esta apertura.


## Bloque 01 · Fundamentación y reconciliación conceptual (2026-12-17)
Resultado de revisión, pendiente de aceptación. Fuentes fijadas a 52bc0d04c2d967463956fcfbeaf771ae29d9d21c: 05_ASSETS/MOI/TGCV-EXT-MOI-001_v0.1.md (11 septiembre, CURRENT/CONTROLLED); 00_GOVERNANCE/impact/MOI_v0.1_CONSTRUCTION_CLOSURE_v0.1.md (11 septiembre); 05_ASSETS/MOI/TGCV-EXT-MOI-001_REGISTER_v0.1.csv y TGCV-EXT-MOI-001_CLOSURE_v0.1.md (cierre 10 septiembre, ocho entradas). El registro anterior de ocho no coincide con las cuatro entradas vigentes; para diseño prevalece provisionalmente el activo explícitamente CURRENT y cierre posterior concordante. No modificar ni borrar registros históricos; solicitar reconciliación de custodia separada si procede. Fuente web: candidato 33298f5fb3429af48699f4ab27467a8cac171de4, opportunities.md y Home.
### Taxonomía existente (sustituye leyenda provisional del boceto B)
SIGNAL: potencial identificado; R1-EVIDENCE-BOUNDED: oportunidad respaldada por evidencia metodológica delimitada; R2-CANDIDATE-HYPOTHESIS: hipótesis concreta definida para revisión de diseño; R3-DEMONSTRATOR-CANDIDATE: diseño de demostrador autorizado; R4-TRANSFER-CANDIDATE: efecto medido y condiciones para decisión de transferencia; R5-DEMONSTRATED-IMPACT: efecto/valor independientemente evidenciado frente a referencia. HOLD: límite material que impide progresión, no escalón. Etiquetas públicas propuestas, conservar códigos canónicos. No hay R3/R4/R5 vigentes. No atribuir madurez a sectores ni al programa global. Separar potencial, evidencia, resultado y valor.
### Tres niveles de navegación, no jerarquía estricta
Home cinco ámbitos: transformación organizativa, innovación de productos y servicios, operaciones y procesos, IA y sistemas tecnológicos, alternativas de transformación e inversión. Starlight seis escenarios: agentes IA, gemelos digitales, infraestructuras digitales, energía y movilidad, organizaciones y sociedad, fabricación. MOI cuatro entradas: MOI-01 cloud/remediación R1 descubrimiento dirigido; MOI-02 5G/handover R1 revisión de gate separada; MOI-03 fabricación/utillaje HOLD accesibilidad no resuelta; MOI-04 FAA AMOC HOLD cierre inconcluso sin reapertura. Relaciones múltiples, no inferir admisión de escenarios. Propuesta de correspondencias: infraestructuras digitales → MOI-01 y 02; fabricación → MOI-03; MOI-04 transversal a decisiones reguladas, sin escenario sectorial explícito. No asignar entradas a los demás escenarios sin evidencia.
### Unidad de interfaz propuesta
Necesidad del visitante → mecanismo TGCV (alternativas, condiciones de accesibilidad, cambios de contexto) → potencial → evidencia y estado de oportunidad concreta → siguiente paso permitido. Presentar límites sin convertirlos en el titular de cada tarjeta. Sin rankings ni porcentajes de madurez, sin prometer utilidad. Industrial Track PROPOSED, sin autorización permanente. No confundir demostradores web con R3 industrial.
### Siguiente bloque
Modelo de información: relaciones muchos-a-muchos, ficha de oportunidad, separación de estados de evidencia y progresión, trazabilidad y textos ES/EN. No implementación autorizada.


## Bloque 02 · Modelo de información y madurez (2026-12-17)
Propuesta de diseño pendiente de aceptación. Base: bloque 01 y MOI CURRENT/CONTROLLED fijado allí. Tres entradas al mismo modelo: necesidades, ámbitos, oportunidades. No crear tres mapas ni nueva página principal.
### Clasificación editorial de necesidades (provisional)
- Adaptarse a condiciones cambiantes / Adapt to changing conditions: evolución de posibilidades.
- Mejorar la resiliencia / Improve resilience: alternativas de recuperación y reconfiguración.
- Aprovechar mejor los recursos / Make better use of resources: condiciones habilitantes y restrictivas.
- Mejorar la toma de decisiones / Improve decision-making: comprender y comparar alternativas.
- Innovar y transformar / Innovate and transform: configuraciones y trayectorias.
- Construir valor / Build value: transformaciones, resultados, propósitos y contextos.
No son capacidades demostradas ni taxonomía científica. Iconos originales TGCV a diseñar/reutilizar tras auditoría.
### Modelo lógico
Entidades: Need (id, label ES/EN, description ES/EN); Area (cinco ámbitos Home); Scenario (seis escenarios Starlight); Opportunity (ID canónico, hipótesis, mecanismo, potencial, evidencia, estado, límite, siguiente operación permitida, fuentes); Relation (origen, destino, tipo, justificación, fuente, estado editorial propuesto/verificado). Relaciones muchos-a-muchos, sin inferencia transitiva automática. Ausencia de oportunidad vinculada significa no incorporada al MOI controlado, no ausencia de potencial. Boceto red tres filas: necesidades, ámbitos, oportunidades; conexiones ilustrativas no verificadas.
### Ficha de oportunidad
Vista breve: nombre, necesidad, perspectiva TGCV, potencial, estado y enlace. Vista ampliada: hipótesis, mecanismo, evidencia y procedencia, brecha, límites de afirmación, siguiente paso permitido, referencia exacta. Campos bilingües; identificadores y estados canónicos invariantes. No publicar datos no verificados.
### Madurez y potencial
Potencial cualitativo: qué podría investigarse/aplicarse, sin puntuación, ranking, tamaño de mercado ni impacto estimado. Madurez: SIGNAL, R1, R2, R3, R4, R5 según taxonomía canónica; HOLD separado como estado de bloqueo, conservar descripción original y evidencia subyacente (MOI-03 R1 boundary evidence, MOI-04 closed-inconclusive). No equiparar HOLD a cero ni asignar R1 a MOI-04. No usar porcentaje ni barra de progreso cuantitativa; preferir etiqueta y recorrido discreto de estados, sin insinuar avance inevitable. Los dos R1 y dos HOLD vigentes se mantienen. No confundir demostradores web con R3 industrial.
### Correspondencias iniciales
Infraestructuras digitales: MOI-01 y MOI-02; fabricación: MOI-03; decisiones reguladas: MOI-04 transversal sin escenario explícito. Necesidades sugeridas para revisión editorial: MOI-01 resiliencia/adaptación/decisiones; MOI-02 adaptación/decisiones; MOI-03 recursos/adaptación; MOI-04 decisiones. No afirmar utilidad ni asignar otros vínculos sin justificación.
### Reglas de interacción
Selección por necesidad o ámbito muestra escenarios y oportunidades vinculados diferenciados; ficha de oportunidad conserva estado y límites; sin coincidencias controladas mostrar mensaje explícito y escenarios potenciales separados. Acceso a evidencia y detalle Starlight; siguiente paso permitido no equivale a autorización. Accesibilidad teclado, no depender del color, ES/EN, claro/oscuro y responsive. Siguiente bloque: arquitectura de experiencia e interacción.


## Decisión de Dirección · Reorientación de la interfaz MOI (2026-12-17)
Dirección confirma las tres perspectivas de exploración y el matching necesidades–perspectiva TGCV. Esta decisión prevalece sobre propuestas anteriores que tomaban los experimentos incipientes cloud, redes 5G y fabricación como referencia de diseño, contenido ejemplar o calibración de potencial/madurez. Se excluyen esos experimentos de tales funciones; se conserva intacto el registro científico histórico y sus estados. No se convierte la ausencia de evidencia suficiente en una afirmación de validación.
### Diagrama aprobado como concepto de experiencia
```mermaid
flowchart TD
 N["Necesidades · ¿Qué quiero resolver?"] --> M["Mapa de Oportunidades · Perspectiva TGCV sobre las posibilidades de transformación"]
 A["Ámbitos · ¿Dónde desarrollo mi actividad?"] --> M
 O["Oportunidades · ¿Qué puede aportar TGCV?"] --> M
 M --> P["Potencial de aplicación"]
 M --> D["Madurez de la oportunidad"]
 M --> E["Evidencias y límites · información complementaria"]
```
Las tres perspectivas son accesos al mismo modelo. El recorrido prioritario combina necesidades y ámbitos entendidos por el destinatario, y devuelve visual e interactivamente oportunidades TGCV pertinentes. La exploración directa por oportunidades es complementaria. No exigir conocimientos previos de TGCV.
### Matching editorial preservado
| Necesidad del destinatario | Perspectiva que aporta TGCV |
|---|---|
| Adaptarse a condiciones cambiantes | Comprender cómo evolucionan las posibilidades de transformación. |
| Mejorar la resiliencia | Identificar alternativas accesibles de recuperación y reconfiguración. |
| Aprovechar mejor los recursos | Analizar las condiciones que habilitan o restringen alternativas. |
| Mejorar la toma de decisiones | Comprender y comparar posibilidades de actuación. |
| Innovar y transformar | Explorar nuevas configuraciones y trayectorias de evolución. |
| Construir valor | Relacionar las transformaciones con resultados, propósitos y contextos. |
### Criterio rector para los bloques siguientes
Entrada: necesidades × ámbitos. Proceso: matching explicable mediante mecanismos y perspectivas TGCV. Salida: oportunidades pertinentes, caracterizadas al menos cualitativamente por potencial y madurez. Evidencia: información complementaria y límite de afirmaciones, no eje principal de navegación ni sustituto de madurez. No inventar puntuaciones, categorías definitivas, beneficios demostrados o estados de madurez. Diseñar y someter a revisión criterios cualitativos de potencial y madurez, distinguiendo madurez conceptual/metodológica de preparación industrial y preservando la taxonomía formal del MOI controlado sin trasladarla automáticamente a nuevas oportunidades prospectivas. El universo prospectivo de la interfaz no queda limitado a las cuatro entradas históricas controladas; distinguir explícitamente propuestas de aplicación de entradas formalmente admitidas. No usar cloud, 5G o fabricación experimental como ejemplos de referencia ni calibración. No se autoriza expansión del registro científico, pilotos ni implementación. Siguiente: revisar modelo del bloque 02 bajo este mandato y desarrollar arquitectura de interacción.


## Custodia de segundo diagrama, dimensiones y visión MOI · 2026-12-17
Dirección solicita preservar las siguientes propuestas de diseño. Complementan el diagrama original de tres perspectivas; no sustituyen la taxonomía científica ni constituyen aprobación de categorías definitivas.
### Diagrama 2 · Recorrido prioritario desde el destinatario
```mermaid
flowchart TD
 subgraph U["PERSPECTIVA DEL DESTINATARIO"]
 N["Necesidades · ¿Qué quiero resolver?"]
 A["Ámbitos · ¿Dónde desarrollo mi actividad?"]
 end
 N --> T
 A --> T
 T["TGCV · Perspectiva transformacional<br/>Interpretación de necesidades y ámbitos en clave de posibilidades de transformación y construcción de valor"] --> O
 subgraph S["Exploración visual, interactiva y progresiva"]
 O["Oportunidades · ¿Qué puede aportarme TGCV?"]
 O --> P["Potencial · Posibilidades de aplicación"]
 O --> M["Madurez · Grado de desarrollo alcanzado"]
 end
 classDef tg fill:#176B78,color:#fff,stroke:#176B78
 classDef cv fill:#9C542F,color:#fff,stroke:#9C542F
 class T tg
 class O cv
```
Composición original: dos tarjetas superiores con iconos objetivo y fábrica, convergencia hacia tarjeta TGCV verde, flecha descendente hacia oportunidades terracota con dos columnas potencial/madurez. Acceso directo por oportunidades permanece como tercera perspectiva complementaria.
### Diagrama 3 · Potencial y madurez
```mermaid
flowchart LR
 subgraph P["Potencial · ¿Qué podría aportar TGCV?"]
 P1["Relevancia para la necesidad"]
 P2["Capacidad diferencial"]
 P3["Alcance de aplicación"]
 P4["Posibilidades de construcción de valor"]
 end
 subgraph M["Madurez · ¿Hasta dónde hemos llegado?"]
 M1["Desarrollo conceptual"]
 M2["Desarrollo metodológico"]
 M3["Capacidad de materialización"]
 M4["Preparación para la aplicación"]
 end
```
Composición: dos tarjetas paralelas, icono bombilla verde TG #176B78 y gráfico terracota CV #9C542F. Dimensiones cualitativas propuestas, no categorías definitivas, sin puntuaciones ni atribución de beneficios demostrados. Evidencia complementaria y garantía de rigor, no eje principal.
### Visión del MOI
| MOI prospectivo | MOI industrial controlado |
|---|---|
| Descubrimiento de oportunidades. | Registro formal de oportunidades investigadas. |
| Orientado al destinatario. | Orientado al control científico e industrial. |
| Explora el potencial de TGCV. | Documenta el desarrollo efectivamente alcanzado. |
| Abierto a nuevas posibilidades. | Sujeto a procedimientos de admisión y progresión. |
| Constituye el foco de la interfaz visual. | Proporciona trazabilidad cuando existe correspondencia. |

No limitar artificialmente el potencial de TGCV a las oportunidades industriales investigadas hasta el momento. Mantener distinción entre propuesta prospectiva y registro controlado; no usar experimentos incipientes Cloud, Redes 5G y Fabricación como referencia o calibración. Próximo trabajo: caracterización cualitativa de potencial y madurez antes de bloque 03. Sin modificación de implementación ni activos científicos.


## Bloque 02.1 · Caracterización cualitativa del potencial y madurez
Propuesta pendiente de revisión de Dirección. No aplicar TRL directamente ni sustituir taxonomía formal del MOI industrial. No utilizar experimentos incipientes Cloud, Redes 5G o Fabricación como referencia.
### Potencial
Cuatro dimensiones: relevancia para la necesidad, capacidad diferencial respecto de enfoques existentes, alcance sobre sistemas/procesos/decisiones/contextos, posibilidades de construcción de valor. Categorías editoriales propuestas: Exploratorio (conexión conceptual); Complementario (enriquece enfoques existentes); Diferencial (aportación adicional relevante); Transformador (posible replanteamiento de problemática o posibilidades del sistema). No son una escala cuantitativa, ni mutuamente excluyentes necesariamente, ni impacto demostrado. Caracterizar respecto de necesidad y ámbito; justificar etiqueta, admitir indeterminado cuando falte fundamento.
### Madurez
Cuatro dimensiones: desarrollo conceptual, desarrollo metodológico, capacidad de materialización, preparación para aplicación. Estados propuestos: Conceptual (fundamentos identificados); Metodológico (enfoque definido); Experimental (aportación examinable mediante instrumentos/modelos/experimentos); Demostrativo (materialización funcional en condiciones delimitadas); Aplicativo (preparada para evaluación en contexto real); Transferible (condiciones suficientes para sustentar decisión de transferencia). No inferir estado por mera existencia de artefacto ni equiparar demostrador web a madurez industrial. Justificar por oportunidad y contexto; no asignar automáticamente estados, admitir no determinada. Los estados no sustituyen SIGNAL/R1–R5/HOLD ni autorizan ejecución.
### Representación conjunta
Boceto matriz cualitativa: columnas Exploratorio, Complementario, Diferencial, Transformador; filas Conceptual, Metodológico, Experimental, Demostrativo, Aplicativo, Transferible. Ejes independientes, sin puntuación, sin ranking ni diagonal de progreso. Matriz como vista opcional de exploración, no obligatoria si categorías se solapan; ficha primaria con etiquetas textuales, explicación y límites. No poblar matriz con oportunidades reales sin caracterización justificada. Ejemplo conceptual hipotético: necesidad de adaptación en sistemas productivos; explorar cómo cambian alternativas al variar condiciones habilitantes; potencial diferencial y madurez conceptual exclusivamente ilustrativos, no dictamen ni referencia experimental.
### Reglas
Matching necesidades × ámbitos → perspectiva TGCV → oportunidades prospectivas → potencial y madurez con justificación. Evidencia complementaria, visible en detalle y límites; no eje principal. Mantener acceso a registro industrial controlado cuando corresponda. Sin cambios científicos ni implementación. Siguiente bloque 03: arquitectura de experiencia e interacción tras revisión de Dirección.


## Custodia específica · Caracterización y categorías del potencial de aplicación
Dirección solicita preservar íntegramente la caracterización del potencial, su diagrama y categorías del bloque 02.1. No implica aprobación definitiva de la clasificación de madurez ni de la matriz bidimensional.
### Diagrama reproducible
```mermaid
flowchart TD
 P["Potencial de aplicación"]
 P --> R["Relevancia<br/>¿En qué medida responde a la necesidad del destinatario?"]
 P --> D["Capacidad diferencial<br/>¿Qué perspectiva, conocimiento o capacidad adicional podría aportar TGCV?"]
 P --> A["Alcance<br/>¿A qué sistemas, procesos, decisiones y contextos podría extenderse?"]
 P --> V["Construcción de valor<br/>¿Qué posibilidades de creación de valor permitiría explorar?"]
 classDef tg fill:#176B78,color:#fff,stroke:#176B78
 class P tg
```
Especificación del boceto original: tarjeta vertical con título Potencial de aplicación en verde TG #176B78; cuatro filas con icono objetivo, huella, red y gema respectivamente, título y pregunta de caracterización. Fondo neutro adaptable claro/oscuro.
### Categorías preservadas
| Potencial | Interpretación |
|---|---|
| Exploratorio | Existe una conexión conceptual interesante con la necesidad. |
| Complementario | TGCV podría enriquecer enfoques y capacidades existentes. |
| Diferencial | TGCV podría aportar una perspectiva o capacidad adicional relevante para resolver la problemática. |
| Transformador | TGCV podría contribuir a replantear la forma de abordar la problemática o las posibilidades del sistema. |

Describen naturaleza y alcance de aportación potencial, no impacto demostrado ni escala cuantitativa. Caracterizar en relación con necesidad y ámbito seleccionados, no como propiedad absoluta. No recurrir a estimaciones económicas, porcentajes de mejora o puntuaciones sin fundamento. Admitir solapamiento e indeterminación. Se conserva el resto del bloque 02.1 como propuesta pendiente de revisión; sin cambios de implementación ni científicos.


## Bloque 03 · Arquitectura de experiencia e interacción
Propuesta pendiente de aceptación. Mantener tres perspectivas, priorizar necesidades × ámbitos, no usar experimentos incipientes como referencia. Categorías de potencial preservadas; madurez y matriz pendientes de revisión.
```mermaid
flowchart TD
 H["Home · De la exploración a la práctica"] --> N["Mis necesidades"]
 H --> A["Mis ámbitos"]
 N --> T["TGCV · Perspectiva transformacional"]
 A --> T
 T --> O["Mis oportunidades · Potencial, madurez, aportación TGCV"]
 O --> S["Starlight · Profundización"]
 S --> C["Conecta · Explorar posibilidades de colaboración"]
 O -. correspondencia efectiva .-> X["Experimenta"]
```
Composición vertical: Home, explorador en marco verde, dos tarjetas de entrada, convergencia TGCV, resultados terracota, profundización y colaboración opcional. Home versión sintética visual; explorador completo al inicio de MOI Starlight, conservar selección al navegar mediante parámetros de URL con identificadores estables, sin datos personales. No nueva página principal ni menú. Alternativa pendiente de revisión: acceso directo a oportunidades sin selección previa. Experimenta solo cuando correspondencia efectiva, Conecta opcional sin prometer servicios.
### Interacción propuesta
1. Reconocer necesidad (seis categorías preservadas); 2. seleccionar ámbito (taxonomía a reconciliar con Home y escenarios); permitir invertir orden, cambiar, limpiar o explorar sin filtros; 3. mostrar matching explicable y oportunidades prospectivas pertinentes; 4. seleccionar oportunidad y ver aportación, potencial contextual justificado, madurez justificada o no determinada, límites y enlaces; 5. profundizar en corpus y opcionalmente Conecta. No resultados inventados, no inferir por coincidencia léxica, no presentar ausencia de coincidencias como ausencia de potencial. Selección de una necesidad y un ámbito inicialmente, multiselección pendiente de diseño. Mantener estado al volver; enlace compartible; teclado, foco, anuncios de actualización, no depender de color, ES/EN, claro/oscuro, móvil.
### Boceto de interfaz
Cabecera ¿Qué oportunidades te ofrece TGCV? Dos selectores visuales de necesidad y ámbito; resultados con título, explicación de correspondencia, potencial y madurez (sin asignar si no evaluados), CTA Explora esta oportunidad. Vista de mapa bidimensional opcional, pendiente de aceptación, no obligatoria. Ejemplo conceptual sin dictamen: adaptación + sistemas productivos → explorar cómo cambian alternativas ante condiciones habilitantes y restrictivas. No es caso industrial ni resultado validado. No asignar categoría real sin revisión.
### Siguiente
Bloque 04: alternativas visuales y prototipos; antes de implementación reconciliar taxonomía de ámbitos, catálogo prospectivo y matching, madurez y criterios de aceptación. No cambios de código, científicos ni TRACK.


## Custodia específica · Arquitectura de experiencia y diagrama
Dirección solicita preservar la arquitectura del bloque 03 y su diagrama. Se conserva el diagrama Mermaid anterior y se añade la especificación fiel de la composición visual presentada:
```mermaid
flowchart TD
 H["HOME · De la exploración a la práctica<br/>Despertar el interés por las posibilidades de aplicación de TGCV"]
 subgraph E["Explorador de oportunidades"]
 N["Mis necesidades"] --> T["TGCV · Perspectiva transformacional"]
 A["Mis ámbitos"] --> T
 T --> O["Mis oportunidades<br/>Potencial · Madurez · Aportación TGCV"]
 end
 H --> N
 H --> A
 O --> S["STARLIGHT · Profundización<br/>Fundamentos, mecanismos, investigación y posibilidades de aplicación"]
 S --> C["CONECTA · Explorar posibilidades de colaboración"]
 classDef tg fill:#176B78,color:#fff,stroke:#176B78
 classDef cv fill:#9C542F,color:#fff,stroke:#9C542F
 class T tg
 class O cv
```
Composición vertical: Home centrado; flecha verde hacia explorador en marco verde, dos tarjetas paralelas con iconos objetivo y fábrica, convergencia hacia TGCV, flecha terracota hacia Mis oportunidades, salida hacia Starlight y Conecta. El explorador es la pieza intermedia entre Home y corpus, no una ilustración meramente decorativa ni nueva página principal del menú.
| Espacio | Función |
|---|---|
| Home | Suscitar interés y presentar visualmente el potencial de TGCV. |
| Explorador MOI | Identificar oportunidades relacionadas con las necesidades y ámbitos del visitante. |
| Starlight | Comprender y profundizar en las oportunidades. |
| Experimenta | Experimentar con mecanismos TGCV cuando exista correspondencia. |
| Conecta | Facilitar el diálogo y la exploración de posibles colaboraciones. |
Se preserva como propuesta la versión sintética en Home y explorador completo al comienzo de MOI Starlight, trasladando selección inicial. Niveles de profundidad: Descubrir, Explorar, Comprender, Profundizar, Conectar; recorrido no obligatorio. Custodia no equivale a aprobación definitiva de ubicación, controles, catálogo ni implementación. Sin cambios científicos, técnicos ni TRACK.


## Bloque 04 · Diseño visual y prototipos
Propuestas pendientes de selección por Dirección. Tres representaciones complementarias; no catálogo evaluado ni implementación.
### A · Constelación de oportunidades
TGCV central, seis necesidades radiales en orden Adaptación, Resiliencia, Recursos, Decisiones, Innovación, Valor. Círculos concéntricos discretos, conexiones verdes TG #176B78, selección terracota CV #9C542F; selección accesible mediante controles externos, muestra matching textual preservado. Candidata a Home, compacta, sin duplicar contenidos. Limitación: densidad al añadir ámbitos y oportunidades.
### B · Mapa de conexiones
Tres columnas: seis necesidades, TGCV central (matching), aportaciones ilustrativas Explorar alternativas, Comprender restricciones, Orientar transformaciones, Construir valor. Conexiones curvas verdes hacia TGCV y terracota hacia aportaciones; ámbito contextualiza relaciones. No afirmar correspondencias específicas hasta justificar catálogo. Candidata al explorador Starlight; alternativa lineal accesible en móvil.
### C · Espacio de oportunidades
Vista de resultados tras matching, potencial y madurez como dimensiones independientes; matriz opcional del bloque 02.1 o fichas con etiquetas y justificación. No posicionar oportunidades sin caracterización, admitir no determinada, no usar gradientes como puntuación. Categorías de madurez y matriz pendientes de aceptación.
### Bocetos reproducibles
```mermaid
flowchart LR
 A["Adaptación"] --- T["TGCV"]
 R["Resiliencia"] --- T
 U["Recursos"] --- T
 D["Decisiones"] --- T
 I["Innovación"] --- T
 V["Valor"] --- T
 T --> X["Explorar alternativas"]
 T --> Y["Comprender restricciones"]
 T --> Z["Orientar transformaciones"]
 T --> W["Construir valor"]
```
Recomendación de diseño: A en Home como invitación; B en Starlight como explicación del matching; C como resultados y vista opcional, no tres interfaces independientes. Compartir estado y catálogo. Mantener identidad IBM Plex Sans, verde/terracota, enlaces editoriales con flecha, claro/oscuro, ES/EN, teclado y responsive. No usar experimentos incipientes como referencia. Pendiente reconciliar ámbitos reales de Home, catálogo prospectivo, criterios de madurez y validación visual. No modificar código ni activos científicos. Los bocetos se conservan como especificaciones y Mermaid, no como copia ejecutable de los prototipos de conversación.


## Bloque 05 · Consolidación y propuesta de cierre de diseño
Estado: expediente de diseño elaborado, pendiente de aceptación de Dirección; no autorización de implementación. Denominación funcional propuesta: Explorador de Oportunidades TGCV.
```mermaid
flowchart TD
 N["Necesidades"] --> T["TGCV · Perspectiva transformacional"]
 A["Ámbitos"] --> T
 O["Oportunidades"] --> T
 T --> P["Potencial · Naturaleza de aportación"]
 T --> M["Madurez · Desarrollo alcanzado"]
 P --> V["Representaciones complementarias"]
 M --> V
 V --> C["Constelación · Descubrir"]
 V --> R["Conexiones · Comprender"]
 V --> E["Espacio · Explorar"]
 C --> S["Profundizar · Experimentar · Conectar"]
 R --> S
 E --> S
```
Un modelo, tres perspectivas y tres representaciones. Composición visual: tres entradas superiores, TGCV central verde, dos tarjetas potencial verde y madurez terracota, tres miniaturas radiales/conexiones/matriz y continuidad web. Prioridad necesidades × ámbitos, matching explicable y oportunidades prospectivas. Evidencia complementaria, límites explícitos. Excluir experimentos incipientes Cloud, Redes 5G y Fabricación como referencias de diseño/calibración; preservar registro histórico.
### Integración propuesta
Home: constelación sintética; MOI Starlight: conexiones y espacio de oportunidades; corpus: profundización; Experimenta: solo correspondencia efectiva; Conecta: colaboración opcional. Sin nueva página principal ni menú. Mantener selección, enlaces compartibles, navegación reversible, ES/EN, claro/oscuro, responsive y accesibilidad.
### Estado de decisiones
Preservados por petición expresa: tres perspectivas, matching de seis necesidades, visión prospectiva/controlada, diagramas de potencial/madurez, arquitectura de experiencia, cuatro dimensiones y categorías de potencial. Pendientes de aceptación: seis estados de madurez, matriz bidimensional, selección definitiva A/B/C, ubicación y denominación funcional. Persistir no equivale a aprobar. No asignar madurez o potencial a oportunidades reales sin justificación.
### Condiciones previas a implementación
Reconciliar etiquetas reales de ámbitos Home y escenarios Starlight; elaborar catálogo prospectivo bilingüe con identificadores, necesidades/ámbitos, mecanismo, aportación, potencial contextual, madurez o no determinada, justificación, límites y enlaces; revisar criterios de caracterización; producir prototipo ejecutable y revisar visualmente; reconciliar Experience/Copy/IA/Blueprint tras aceptación; preparar mandato separado. Resolver discrepancia histórica de registro MOI por vía documental independiente, sin reabrir ciencia. No convertir ausencia de evidencia en validación. No usar categorías como puntuación ni prometer impacto.
### Criterios de aceptación propuestos
Matching pertinente y explicable; no resultados ficticios; filtros reversibles y estado conservado; categorías comprensibles con límites; ausencia de coincidencias no equivale a ausencia de potencial; navegación y enlaces correctos; teclado/foco/lectores, contraste, móvil/tablet/escritorio, ES/EN, claro/oscuro; sin regresiones ni nueva navegación principal. Verificación técnica posterior, no realizada en diseño.
### Dictamen
6/6 bloques elaborados documentalmente; cierre de diseño pendiente de Dirección y reservas anteriores. Los bocetos son especificaciones y Mermaid, no prototipos ejecutables custodiados. No cambios de código, activos científicos, main, TRACK ni publicación.

## Refinamiento de caracterización y ficha enriquecida — 2026-12-17
Dirección solicita persistir el diagrama y expresa valoración favorable del tipo de ficha enriquecida OP-07. Adoptar como referencia de diseño para las 16 fichas, sin inferir aceptación definitiva de sus contenidos, categorías o madurez. 

![Refinamiento del modelo de caracterización](MOI/diagrams/MOI-CHARACTERIZATION-REFINEMENT-v0.1.svg)

```mermaid
flowchart TD
 O["Oportunidad TGCV"] --> P["Potencial · ¿Qué podría aportar?"]
 O --> M["Madurez · ¿Qué desarrollo ha alcanzado?"]
 M --> D["Desarrollo específico de la oportunidad"]
 M --> A["Activos habilitantes disponibles en TGCV"]
 A --> C["Conocimiento científico"]
 A --> I["Metodología · Instrumentos"]
 A --> T["Tecnología · Demostradores"]
```
### Patrón de ficha enriquecida
ID y título; aportación contextual; potencial propuesto y madurez específica mínima (indeterminada cuando corresponda); ¿Con qué contamos en TGCV? con conocimiento científico, instrumentos metodológicos y capacidades computacionales/demostradores, cada uno con alcance y referencia; ¿Qué queda por desarrollar? con brechas específicas. Mantener justificación contextual, límites y enlaces de profundización. ES/EN, accesibilidad, claro/oscuro y responsive. No heredar madurez automáticamente.
### Ejemplo de referencia OP-07
Preservar las opciones estratégicas de transformación. Incorporar a la evaluación de decisiones estratégicas las posibilidades futuras que una transformación puede abrir o cerrar. Potencial propuesto: Diferencial. Madurez específica mínima: Conceptual. Conocimiento: dinámica de las posibilidades de transformación y anticipación como dimensión candidata de la Inteligencia Transformacional. Metodología: VALUE, formulación de alternativas, hipótesis de valor y decisiones justificadas. Computación: Full Chain, comparación de escenarios, exploración de trayectorias y evaluación de alternativas en modelos sintéticos. Brecha: metodología específica que integre estas capacidades en la evaluación de decisiones estratégicas y su contraste en contextos de aplicación. Ejemplo editorial, no acreditación de eficacia. SVG reproducción vectorial del boceto, no captura exacta; sin implementación.

## DEC-WEB-MOI · Caracterización a dos niveles — 2026-12-17
Dirección acepta el modelo de caracterización propuesto. Nivel oportunidad: aportación general, desarrollo específico, conocimiento científico, metodología, tecnología y brechas. Nivel contextual: relevancia, capacidad diferencial, alcance y posibilidades de construcción de valor para necesidad y ámbito seleccionados. Mostrar ficha enriquecida aun sin caracterización contextual; distinguir información disponible y pendiente. No elevar madurez ni extrapolar potencial automáticamente. Los 16 contextos caracterizados siguen siendo propuestas; 67 relaciones pendientes. Aceptación del modelo no equivale a aceptación de clasificaciones individuales.

## Enmienda MOI-HOME-001 · Descubrimiento compacto de oportunidades
Dirección decide enriquecer Home sin sobrecargarla: bajo la constelación, tras seleccionar necesidad, desplegable inicialmente cerrado con títulos únicos de oportunidades relacionadas, consultados del mismo catálogo/motor. Sin fichas, filtros de ámbito ni caracterización en Home; CTA existente conserva necesidad hacia MOI Starlight. Al cambiar necesidad se actualiza lista y conserva apertura; al limpiar se oculta y cierra. ES/EN, details/summary nativos. Candidato cc1899d038aab4577b35ba762fa130d9d4b6511c. Mantener orden Home y detalle en Starlight. Regla editorial confirmada: capacidades TGCV, no antecedentes experimentales. Pendientes build, navegador y revisión humana.

## Enmienda MOI-HOME-002 · Selección contextual y divulgación progresiva
Dirección modifica MOI-HOME-001: Home incluye selector de ámbito; listado y contador solo con necesidad y ámbito seleccionados, nunca catálogo completo. CTA conserva ambos parámetros; selección parcial permite acceder al MOI con filtro parcial. Cambios de filtros actualizan listado, limpiar elimina ambos. Mismo motor, 30 combinaciones, ES/EN. Candidato cae358c103ece3a8314054fb3c3706310f5fa912. Además, correctivo Home Playground: «03 — Comprende el proceso» se convierte en details cerrado inicialmente, independiente de Método, fuentes y límites; conserva apertura durante render y cambio de idioma, reset cierra ambos. No modifica modelo científico. Pendientes check/build, pruebas de regresión Playground, navegador y revisión humana. 

## Enmienda MOI-HOME-003 · Experiencia integrada aprobada
Dirección aprueba alternativa B: Home presenta fichas enriquecidas compartidas dentro de «Explora tus oportunidades», cerrado inicialmente, únicamente con necesidad y ámbito seleccionados; Starlight conserva mapa y catálogo completo como exploración complementaria, no paso obligatorio. Sustituye listado de títulos de MOI-HOME-001/002. Mismo catálogo, motor, renderizador y CSS compartidos, sin duplicar contenido ni cambiar orden Home. CTA conserva filtros. Candidato bd8e5bfac012c547941ed28f2e35ccb3a9af939b. Pendientes compilación, revisión visual, regresiones y separación de datos internos del bundle público (ahora también Home). No publicación ni cambios main.

## Enmienda MOI-HOME-004 · Tarjetas compactas
Dirección simplifica MOI-HOME-003: en Home, exclusivamente título, aportación, problema y perspectiva TGCV, sin desplegables individuales ni caracterización, activos o brechas. Starlight conserva ficha completa. Renderizador compartido con modalidad compact/full; mismo catálogo, matching, idiomas y estilos. Se mantiene desplegable general condicionado a necesidad y ámbito y CTA con filtros. Candidato bae2b11df3eab8147705d2db27e9ed398493fa5c. Pendientes compilación, navegador y separación de datos internos del bundle público. 

## Enmienda MOI-HOME-005 · Diferenciación editorial
El desplegable Home se denomina «Oportunidades relacionadas» / «Related opportunities», sustituyendo «Explora tus oportunidades» / «Explore your opportunities». CTA «Explora el mapa de oportunidades» / «Explore the opportunity map» permanece intacto. Evita redundancia y distingue contenido de navegación. Candidato 4a16b0ed3185a8412a7ba28d5eb41e8e76d1154b. Sin cambios funcionales; revisión visual pendiente.

## Enmienda MOI-HOME-006 · Refinamiento visual
Centro TGCV transparente, texto bicolor TG/CV y descriptor; órbita y conexiones discretas, nodos con fondo tintado y contorno verde petróleo, selección/hover terracota con texto blanco. «Oportunidades relacionadas» / «Related opportunities» en negrita 700 y terracota, con variante clara para fondo oscuro. Conserva geometría, filtros, tarjetas y CTA. Candidato 7cea8bbbaf086902e8814b5f9c8cc3e33a1a4c47. Decisiones visuales delegadas, pendientes comprobación de contraste, solapamiento de líneas con centro transparente, responsive y navegador. No modifica copy ni modelo de datos.

## Enmienda MOI-HOME-007 · Legibilidad central
Dirección detecta solapamiento de líneas con wordmark y descriptor pequeño en MOI-HOME-006. Centro transparente conservado; inicio radial desplazado al 53% de cada radio; descriptor 0.95–1.1rem, peso 600, separación .55rem, ancho central 30%, móvil 1rem y ancho automático. Candidato 5b0735b6b6c548bc395521892c121b664768d936. Pendiente verificar ausencia de solapamiento en todas las disposiciones y ambos idiomas. Sin cambios funcionales ni de copy.

## Enmienda MOI-HOME-008 · Longitud de conexiones
Dirección solicita prolongar líneas tras MOI-HOME-007. Inicio radial al 39% en lugar de 53%; protección central mediante fondo del entorno (sin bloque cromático), ancho ajustado al contenido y máximo 30%, móvil transparente. Conserva tamaño descriptor. Candidato 26735dddd3b91f5e309fe8f16f460e08ef0f2e13. Pendiente verificar coincidencia del fondo con sección, longitud visible y ausencia de solapamiento en navegador. Sin cambios funcionales.

## Enmienda MOI-HOME-009 · Despliegue progresivo
Por solicitud de Dirección de reducir altura de múltiples tarjetas Home, se modifica MOI-HOME-004: primer nivel general «Oportunidades relacionadas», segundo nivel individual «Problema y perspectiva TGCV» / «Problem and TGCV perspective», cerrado inicialmente. Título y aportación siempre visibles dentro del primer nivel. Una tarjeta ampliada simultáneamente; selección nueva reconstruye tarjetas cerradas. Details/summary nativos. Starlight conserva modalidad completa. Candidato 868529d590e1e5b15b42b864486062bd2e8c01f2. Decisión de diseño delegada: acordeón exclusivo en vez de carrusel o columnas adicionales. Pendiente check/build y QA visual, teclado, cambio de filtros y ambos idiomas.

## Enmienda MOI-HOME-010 · Supresión de contadores Home
Dirección aprueba eliminar contadores de oportunidades en Home: constelación, respuesta, desplegable y tarjetas sin cantidades ni numeración. Se elimina «Oportunidades propuestas» / «Proposed opportunities» y precálculo de 30 combinaciones para conteo, así como atributos redundantes. El número de coincidencias no mide valor, relevancia ni madurez. Starlight conserva contadores funcionales sin interpretación de valor. Filtros, tarjetas, estados vacíos y CTA permanecen. Candidato 7334a5fc5afd0db5a870f5833e618d0de5562aa6. Se reduce espacio reservado a respuesta de 4 a 2rem; pendiente check/build y revisión visual ES/EN.

## Enmienda MOI-HOME-011 · Transparencia central en ambos temas
Dirección detecta fondo negro central en modo oscuro. Se sustituye fondo del centro por transparencia real en ambos temas y se protege el texto mediante máscara SVG de exclusión central (32×28 unidades sobre viewBox 100×100), conservando inicio radial al 39%. Sustituye la protección por fondo de MOI-HOME-008. Candidato 8d602e780b22f2bcb64bacee577d063158a2576b. Pendiente verificar longitud visible, legibilidad y ausencia de solapamiento ES/EN en navegador. Sin cambios funcionales ni de copy.

## MOI · Aceptación funcional del 18 de diciembre de 2026

Dirección acepta el prototipo bilingüe con las [cinco reservas de PROTO-08](MOI/MOI-PROTO-08-CLOSE-001.md). Esta enmienda prevalece sobre estados provisionales anteriores del MOI. La integración definitiva y el cierre editorial del catálogo quedan pendientes.

Home permite elegir necesidad y ámbito mediante la constelación y el selector. Conserva la máscara central y la interacción por teclado. Presenta oportunidades relacionadas sin contadores, con título y aportación visibles al desplegar el conjunto y un único detalle individual abierto. Al cambiar la selección se cierran los detalles.

Starlight mantiene el mapa de conexiones, las fichas completas y los contadores funcionales. El enlace individual abre la ficha mediante `op`. El retorno recupera el contexto. Las flechas decorativas no interceptan pulsaciones.

Los parámetros válidos `need` y `area` conservan la selección al navegar, recargar y cambiar de idioma. La apertura de los desplegables no se serializa.
