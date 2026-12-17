# Anexo de fuentes documentales íntegras
Corte 312bad808dcf4ae81c1fdeafbbba2e8dc67b93a6

---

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


---

# TGCV Web · Catálogo prospectivo de oportunidades v0.1
## CAT-01 · Fundamentación y estructura · 2026-12-17
Propuesta editorial pendiente de revisión. Deriva del diseño MOI en 832deb1e86f57ac0f8fac8350f16d1869d6840bd. No constituye registro industrial admitido ni autorización de implementación.
Fuentes inspeccionadas: candidato web 33298f5fb3429af48699f4ab27467a8cac171de4, web/src/lib/home-content.ts (ES/EN), web/src/content/docs/library/foundations/transformational-intelligence.md y value-construction.md. TI capacidad candidata; VALUE framework en desarrollo, separado del Core; no inferir validación.
### Ámbitos exactos Home
| ID | ES | EN |
|---|---|---|
| A01 | Transformación organizativa | Organisational transformation |
| A02 | Innovación de productos y servicios | Product and service innovation |
| A03 | Operaciones y procesos | Operations and processes |
| A04 | IA y sistemas tecnológicos | AI and technological systems |
| A05 | Alternativas de transformación e inversión | Transformation and investment alternatives |
Ámbitos no excluyentes, no sectores. Seis necesidades preservadas en diseño MOI.
### Familias editoriales propuestas
| ID | Aportación | Descripción |
|---|---|---|
| AP-01 | Descubrir posibilidades | Identificar alternativas de transformación que podrían pasar inadvertidas al analizar únicamente el funcionamiento actual. |
| AP-02 | Comprender las condiciones de transformación | Identificar qué capacidades, recursos, relaciones y restricciones hacen posible o impiden una transformación. |
| AP-03 | Ampliar el espacio de posibilidades | Diseñar intervenciones orientadas a hacer accesibles nuevas alternativas de actuación. |
| AP-04 | Anticipar trayectorias de transformación | Explorar cómo las decisiones presentes pueden abrir o cerrar posibilidades futuras. |
| AP-05 | Coordinar transformaciones interdependientes | Comprender cómo las transformaciones de una parte del sistema afectan a las posibilidades de otras. |
| AP-06 | Adaptar la actuación | Revisar alternativas y decisiones cuando cambian las condiciones del sistema. |
| AP-07 | Orientar decisiones hacia el valor | Comparar alternativas atendiendo a resultados, propósitos, criterios y contextos. |
| AP-08 | Desarrollar la capacidad de construir valor | Integrar conocimiento, capacidades, decisiones y aprendizaje en procesos de transformación. |
Síntesis editorial, no capacidades validadas ni sustitución de cinco dimensiones candidatas TI o arquitectura VALUE. No usar experimentos incipientes Cloud, Redes 5G y Fabricación como referencia.
```mermaid
flowchart TD
 N["6 necesidades"] --> P["8 familias de aportaciones TGCV"]
 A["5 ámbitos"] --> P
 P --> C["Catálogo prospectivo · oportunidades contextualizadas"]
 C --> V["Potencial y madurez"]
```
Relaciones muchos-a-muchos justificadas, sin producto cartesiano automático. Diferenciar necesidad, aportación y oportunidad. Potencial contextual y madurez justificada o no determinada. Evidencia complementaria. 
### Plan propuesto
CAT-01 fundamentación; CAT-02 identificación y formulación de oportunidades; CAT-03 matching contextual; CAT-04 caracterización de potencial y madurez; CAT-05 reconciliación bilingüe y revisión. No asignaciones definitivas ni catálogo completo todavía. Custodia ejecutable de prototipos visuales sigue pendiente. No cambios científicos, código, main o TRACK.

## CAT-02 · Identificación y formulación de oportunidades
Dirección valora favorablemente el ejemplo OP-07 y autoriza avanzar con el plan. Primera propuesta de 16 oportunidades, dos por familia como decisión editorial provisional, no cuota definitiva. Todas prospectivas, sin dictamen de madurez ni potencial salvo ejemplo ilustrativo previo. IDs provisionales OP, distintos del registro MOI industrial. No derivadas de experimentos incipientes. Base conceptual CAT-01; no afirmar capacidades demostradas.
| ID | Familia primaria | Oportunidad | Problemática | Perspectiva TGCV | Aportación potencial |
|---|---|---|---|---|---|
| OP-01 | AP-01 | Descubrir capacidades latentes | Se desconoce qué nuevas actuaciones permitirían las capacidades existentes. | Examinar combinaciones de capacidades y condiciones de accesibilidad. | Identificar alternativas que merezcan estudio sin presuponer su viabilidad. |
| OP-02 | AP-01 | Identificar oportunidades entre sistemas | Las posibilidades se analizan dentro de límites organizativos o técnicos aislados. | Examinar relaciones entre sistemas y posibilidades que dependen de su interacción. | Formular oportunidades de integración y cooperación. |
| OP-03 | AP-02 | Identificar restricciones críticas de transformación | Se invierte en cambios sin conocer qué condiciones impiden realizarlos. | Distinguir condiciones habilitantes y restrictivas de cada alternativa. | Orientar el análisis hacia restricciones cuya modificación podría abrir opciones. |
| OP-04 | AP-02 | Comprender la dependencia de recursos y capacidades | La disponibilidad de recursos no explica por sí sola qué actuaciones son realizables. | Relacionar recursos, permisos, capacidades y contexto con transformaciones concretas. | Identificar requisitos y dependencias relevantes para decidir. |
| OP-05 | AP-03 | Diseñar intervenciones que abran nuevas posibilidades | Las mejoras se centran en resultados inmediatos. | Examinar intervenciones por su efecto potencial sobre alternativas accesibles. | Diseñar cambios que habiliten actuaciones antes inaccesibles. |
| OP-06 | AP-03 | Diseñar productos y servicios evolutivos | Las decisiones de diseño pueden limitar futuras funcionalidades. | Considerar arquitectura y condiciones de evolución desde el diseño. | Explorar configuraciones que faciliten futuras ampliaciones. |
| OP-07 | AP-04 | Preservar las opciones estratégicas de transformación | Las decisiones de transformación e inversión pueden condicionar posibilidades futuras. | Considerar resultados inmediatos y opciones que una transformación podría abrir o cerrar. | Incorporar la evolución del espacio accesible a la evaluación estratégica. |
| OP-08 | AP-04 | Explorar trayectorias alternativas de evolución | Los planes suelen asumir una trayectoria fija. | Examinar secuencias de transformaciones y condiciones posteriores. | Comparar rutas alternativas y puntos de revisión. |
| OP-09 | AP-05 | Coordinar transformaciones entre áreas y sistemas | Cambios locales pueden bloquear actuaciones en otras partes. | Examinar dependencias entre transformaciones de distintos subsistemas. | Diseñar coordinación que considere efectos cruzados. |
| OP-10 | AP-05 | Diseñar ecosistemas de capacidades complementarias | Capacidades distribuidas no siempre pueden combinarse eficazmente. | Examinar condiciones de interoperabilidad y complementariedad. | Explorar configuraciones colaborativas que habiliten nuevas actuaciones. |
| OP-11 | AP-06 | Reconfigurar operaciones ante cambios del contexto | Planes operativos pierden pertinencia cuando cambian condiciones. | Revisar alternativas accesibles según estado y contexto. | Diseñar mecanismos de revisión y adaptación de decisiones. |
| OP-12 | AP-06 | Preservar y recuperar posibilidades de actuación | Una perturbación puede eliminar alternativas aunque subsistan funciones. | Examinar qué posibilidades se pierden, conservan o recuperan. | Explorar estrategias de resiliencia basadas en alternativas accesibles. |
| OP-13 | AP-07 | Comparar alternativas por su contribución contextual al valor | Las decisiones pueden privilegiar indicadores aislados. | Distinguir accesibilidad, resultados y valoración contextual. | Estructurar comparaciones que expliciten criterios, actores y compensaciones. |
| OP-14 | AP-07 | Orientar inversiones hacia capacidades habilitantes | Las inversiones se evalúan sin considerar opciones que podrían habilitar. | Relacionar inversión, condiciones de transformación y resultados potenciales. | Explorar decisiones de inversión que consideren opciones futuras y costes. |
| OP-15 | AP-08 | Construir una comprensión compartida de las oportunidades | Los actores pueden discrepar sobre problemas, criterios y alternativas. | Integrar perspectivas del sistema mediante VALUE y VSM en desarrollo. | Estructurar una comprensión compartida y decisiones trazables. |
| OP-16 | AP-08 | Renovar la capacidad de construir valor | El aprendizaje de intervenciones puede quedar desconectado de decisiones posteriores. | Relacionar intención, alternativas, acción autorizada, resultados y aprendizaje. | Diseñar ciclos de aprendizaje que renueven capacidades sin presuponer eficacia. |

### Patrón editorial preservado OP-07
Necesidades: adaptación, decisiones, valor. Ámbitos: transformación organizativa, alternativas de transformación e inversión. Potencial diferencial ilustrativo, madurez por determinar. Familias AP-03, AP-04, AP-07. Las organizaciones pueden evaluar resultados esperados sin considerar suficientemente opciones futuras; incorporar la evolución del espacio accesible como dimensión adicional de evaluación. No dictamen validado.
### Próximo bloque
CAT-03: matching justificado por necesidad y ámbito, relaciones primarias/secundarias, sin producto cartesiano ni inferencia automática. CAT-04: caracterización contextual y revisión de madurez; CAT-05: equivalencia bilingüe y revisión. Revisar solapamientos OP-07/14 y OP-05/06, sin fusionar automáticamente. No cambios científicos ni implementación.

## CAT-03 · Matching contextual
Propuesta editorial, no recomendación validada. N1 Adaptarse a condiciones cambiantes; N2 Mejorar la resiliencia; N3 Aprovechar mejor los recursos; N4 Mejorar la toma de decisiones; N5 Innovar y transformar; N6 Construir valor. A1–A5 equivalen a A01–A05 de CAT-01.
Relaciones directas, complementarias y no establecidas. No establecida no implica inaplicabilidad. Cada fila contiene dos grupos de correspondencias explícitamente propuestos: necesidades directas × ámbitos directos y necesidades complementarias × ámbitos complementarios, con justificación contextual de ambos. No cruzar grupos ni inferir otras combinaciones. Dentro de cada grupo se propone la misma justificación para las combinaciones indicadas, pendiente de revisión granular. Sin puntuaciones, sin inferir potencial/madurez.
| OP | Necesidades directas | Ámbitos directos | Necesidades complementarias | Ámbitos complementarios | Justificación contextual |
|---|---|---|---|---|---|
| OP-01 | N5 | A1,A2,A4 | N3 | A3 | Identificar combinaciones de capacidades existentes para innovar; en operaciones, examinar aprovechamiento de recursos. |
| OP-02 | N5 | A1,A4 | N3 | A2 | Explorar integración entre organizaciones o tecnologías; en productos, complementar capacidades de servicio. |
| OP-03 | N3,N4 | A3,A5 | N1 | A4 | Identificar restricciones de procesos o inversiones; en tecnología, revisar condiciones cambiantes. |
| OP-04 | N3 | A1,A3,A4 | N4 | A5 | Relacionar recursos y capacidades con actuaciones concretas; en inversión, explicitar requisitos. |
| OP-05 | N5 | A1,A3,A4 | N6 | A5 | Diseñar cambios habilitantes en estructuras, procesos o tecnología; en inversión, explorar contribución contextual. |
| OP-06 | N5,N1 | A2 | N4 | A4 | Diseñar productos que admitan evolución; en tecnología, comparar arquitecturas y dependencias. |
| OP-07 | N1,N4 | A1,A5 | N6 | A2 | Preservar opciones ante cambios y decisiones estratégicas; en productos, considerar valor futuro de flexibilidad. |
| OP-08 | N1,N4 | A1,A5 | N5 | A2,A4 | Comparar secuencias de evolución organizativa o estratégica; en productos y tecnología, explorar rutas de innovación. |
| OP-09 | N1,N2 | A1,A3,A4 | N3 | A2 | Coordinar cambios dependientes para adaptación y continuidad; en productos, examinar recursos compartidos. |
| OP-10 | N5,N3 | A1,A4 | N6 | A2 | Combinar capacidades distribuidas; en productos y servicios, explorar valor de cooperación. |
| OP-11 | N1,N2 | A3,A4 | N3 | A1 | Revisar alternativas operativas y tecnológicas ante cambios; en organización, reconsiderar asignación de recursos. |
| OP-12 | N2 | A3,A4 | N1 | A1 | Explorar conservación y recuperación de alternativas operativas o técnicas; en organización, adaptar capacidades. |
| OP-13 | N4,N6 | A1,A2,A3,A4,A5 | — | — | Comparar alternativas de cada ámbito según resultados, actores y criterios contextuales. |
| OP-14 | N3,N4 | A5 | N6 | A1,A4 | Examinar inversiones habilitantes; en organización y tecnología, explorar valor contextual de capacidades. |
| OP-15 | N4,N6 | A1,A5 | N5 | A2,A3 | Integrar perspectivas para decisiones organizativas y estratégicas; en productos y procesos, formular oportunidades compartidas. |
| OP-16 | N6 | A1,A3 | N1 | A2,A4 | Conectar aprendizaje y renovación de capacidades; en productos y tecnología, adaptar decisiones posteriores. |

Interfaz: selección de necesidad y ámbito, mostrar coincidencias directas y complementarias separadas, explicar motivo; sin coincidencias ofrecer cambiar filtros o explorar catálogo completo. Selección de una sola dimensión muestra relaciones de esa dimensión sin afirmar pertinencia conjunta. OP-07 preserva N6 como relación complementaria propuesta en A2, y requiere revisar N6 en A1/A5 (patrón CAT-02); no eliminarla del patrón. Añadir explícitamente N6×A1 y N6×A5 como complementarias: evaluar valor contextual de conservar opciones estratégicas. CAT-04 caracterizar potencial y madurez sin derivarlos del matching. No cambios de código ni ciencia.

## CAT-04 · Caracterización preliminar de potencial y madurez
Propuesta editorial contextual, no evaluación científica ni comercial. Fuentes: fundamentos TI y CV del candidato 33298f5fb3429af48699f4ab27467a8cac171de4 inspeccionados en CAT-01; catálogo CAT-02/03. Alcance de revisión limitado: no auditoría de todos los activos científicos o demostradores. No usar Cloud, 5G ni Fabricación incipientes como calibración. Potencial: exploratorio, complementario, diferencial, transformador; no escala cuantitativa ni ranking. Cada fila caracteriza un contexto de referencia explícito, no todos los matches. Madurez: nivel documental mínimo provisional; conceptual no implica ausencia de desarrollos adicionales. Metodológico parcial es una anotación de alcance, no nueva categoría: método de apoyo definido en VALUE, integración específica TGCV pendiente. No asignar experimental, demostrativo, aplicativo o transferible sin inspección específica. Estados de madurez pendientes de aceptación.
| OP | Potencial propuesto | Contexto N/A | Relevancia | Capacidad diferencial | Alcance | Valor posible | Madurez documental | Fundamento y brecha |
|---|---|---|---|---|---|---|---|---|
| OP-01 | Diferencial | N5/A1 | Detectar combinaciones no consideradas | Capacidades y accesibilidad, no solo inventario | Organizaciones, productos, tecnología | Nuevas actuaciones potenciales | Conceptual | Representación candidata TI; falta procedimiento específico |
| OP-02 | Exploratorio | N5/A4 | Identificar posibilidades entre sistemas | Accesibilidad dependiente de interacción | Integración y cooperación | Nuevas prestaciones conjuntas | Conceptual | Relaciones sistémicas y accesibilidad; falta método específico |
| OP-03 | Diferencial | N4/A3 | Identificar bloqueos relevantes | Condiciones de realización de alternativas concretas | Procesos e inversión | Evitar intervenciones mal orientadas | Conceptual | Condiciones de accesibilidad definidas conceptualmente; falta método aplicado revisado |
| OP-04 | Complementario | N3/A3 | Comprender uso de recursos | Relacionar recursos con actuaciones realizables | Organización, procesos, tecnología | Mejor fundamentación de requisitos | Conceptual | Fundamentos de accesibilidad; no método específico verificado |
| OP-05 | Transformador | N5/A1 | Abrir actuaciones antes inaccesibles | Intervenir sobre espacio de posibilidades, no solo resultados | Organización, procesos, tecnología | Nuevas vías de creación de valor | Conceptual | Dinámica del espacio definida; falta diseño aplicado específico |
| OP-06 | Complementario | N5/A2 | Facilitar evolución de productos | Añadir análisis de accesibilidad futura a ingeniería | Productos y servicios | Flexibilidad y ampliación potencial | Conceptual | Anticipación candidata TI; falta método de diseño específico |
| OP-07 | Diferencial | N4/A5 | Preservar opciones estratégicas | Evaluar cambios en opciones posteriores | Estrategia e inversión | Flexibilidad futura contextual | Conceptual | Anticipación candidata TI; no procedimiento estratégico verificado |
| OP-08 | Diferencial | N1/A5 | Comparar rutas de evolución | Secuencias y accesibilidad posterior | Estrategia y organización | Evitar cierres prematuros de opciones | Conceptual | Anticipación candidata TI; falta método aplicado |
| OP-09 | Diferencial | N2/A3 | Evitar bloqueos cruzados | Dependencia entre transformaciones | Organización, procesos, tecnología | Continuidad y coordinación potencial | Conceptual | Relaciones y condiciones de accesibilidad; falta método específico |
| OP-10 | Exploratorio | N5/A1 | Combinar capacidades distribuidas | Condiciones de accesibilidad conjunta | Organización y tecnología | Nuevas actuaciones colaborativas | Conceptual | Fundamentos sistémicos; falta método específico |
| OP-11 | Diferencial | N1/A3 | Revisar alternativas ante cambios | Adaptación según espacio accesible | Operaciones y tecnología | Continuidad y flexibilidad potencial | Conceptual | Adaptación candidata TI; falta método operativo verificado |
| OP-12 | Diferencial | N2/A3 | Recuperar alternativas perdidas | Resiliencia del espacio accesible, no solo función | Operaciones y tecnología | Capacidad potencial de recuperación | Conceptual | Dinámica de accesibilidad; falta método específico |
| OP-13 | Diferencial | N6/A5 | Comparar alternativas contextualizadas | Separar accesibilidad, resultado y valor | Cinco ámbitos | Decisiones trazables según criterios | Metodológico parcial | VALUE DESIGN/DECIDE definidos; integración específica TGCV no validada |
| OP-14 | Diferencial | N3/A5 | Orientar recursos a habilitadores | Valorar opciones que podría abrir inversión | Inversión, organización, tecnología | Mejor fundamentación de asignación | Conceptual | Fundamentos de accesibilidad y valor; falta método de inversión específico |
| OP-15 | Complementario | N4/A1 | Alinear comprensión y criterios | VSM y VALUE integran perspectivas | Organización y estrategia | Decisiones compartidas y trazables | Metodológico parcial | VALUE ALIGN/SENSE/CONNECT y VSM descritos; no eficacia validada |
| OP-16 | Complementario | N6/A1 | Conectar aprendizaje y capacidades | Ciclo VALUE y objetivo CCV | Organización y procesos | Renovación de capacidades potencial | Metodológico parcial | VALUE LEARN y ciclo definidos; CCV no medida validada |

No convertir potencial en impacto ni madurez documental en preparación industrial. En interfaz mostrar justificación y contexto, y madurez por determinar cuando no se haya revisado la aportación específica. CAT-05 revisar solapamientos, equivalencia bilingüe, trazabilidad y criterios; no publicar todavía. No cambios científicos, código, main ni TRACK.

## CAT-05 · Reconciliación editorial y revisión
Conservar 16 oportunidades; distinguir OP01/05 descubrimiento/intervención, OP02/10 identificación/diseño colaborativo, OP03/04 restricciones/requisitos, OP05/06 intervención general/diseño evolutivo, OP07/08 opciones/secuencias, OP07/14 estrategia/asignación, OP11/12 adaptación/recuperación, OP15/16 comprensión/aprendizaje. Relaciones editoriales no implican dependencia causal.
### Denominaciones inglesas propuestas
| ID | EN |
|---|---|
| OP-01 | Discover latent capabilities |
| OP-02 | Identify opportunities across systems |
| OP-03 | Identify critical transformation constraints |
| OP-04 | Understand resource and capability dependencies |
| OP-05 | Design interventions that open new possibilities |
| OP-06 | Design products and services that can evolve |
| OP-07 | Preserve strategic transformation options |
| OP-08 | Explore alternative evolutionary pathways |
| OP-09 | Coordinate transformations across areas and systems |
| OP-10 | Design ecosystems of complementary capabilities |
| OP-11 | Reconfigure operations as context changes |
| OP-12 | Preserve and recover possibilities for action |
| OP-13 | Compare alternatives by their contextual contribution to value |
| OP-14 | Direct investment towards enabling capabilities |
| OP-15 | Build a shared understanding of opportunities |
| OP-16 | Renew value construction capability |

### Control estructural
16 IDs coincidentes en CAT-02/03/04; 80 relaciones explícitas (incluidas excepciones OP-07), 59 directas y 21 complementarias; 27/30 combinaciones cubiertas. Sin duplicados de OP/need/area; 16 contextos CAT-04 presentes en matching. Combinaciones sin relación: N2/A2, N2/A5, N5/A5. No rellenar huecos artificialmente.
### Contrato de datos propuesto
IDs estables; fichas ES/EN; relaciones explícitas need+area+op+tipo+justificación; potencial contextual con cuatro dimensiones; madurez documental y brecha; enlaces a fuentes, oportunidades relacionadas, estado editorial. No inferencia transitiva. Pendiente traducción completa de fichas, justificaciones y caracterizaciones, auditoría de activos científicos/metodológicos/demostradores, revisión granular y aceptación de categorías. No afirmar catálogo bilingüe completo. No implementación ni publicación. 5/5 bloques abordados, CAT-05 pendiente de completar reservas. Próximo: completar reservas y prototipo ejecutable, reconciliar documentación web tras aceptación.

### CAT-05 · Custodia del diagrama del núcleo del explorador
Persistido por solicitud expresa de Dirección. Reproducción vectorial del diagrama presentado en CAT-05, con cifras de la revisión b56ac225297863202cfe5236bc52040e906083f7. Las cifras son una instantánea editorial, no constantes del modelo.

![Modelo de información MOI](MOI/diagrams/MOI-EXPLORER-CORE-v0.1.svg)

```mermaid
flowchart TD
 N["Necesidades · 6"] --> M["Matching contextual · 80 correspondencias"]
 A["Ámbitos · 5"] --> M
 F["Aportaciones · 8"] --> M
 M --> O["16 oportunidades · Fichas prospectivas"]
 O --> P["Potencial · Contextual"]
 O --> D["Madurez · Desarrollo"]
 O --> C["Conocimiento · Trazabilidad"]
 P --> V["Representaciones visuales · ES / EN"]
 D --> V
 C --> V
 classDef tg fill:#176B78,color:#fff,stroke:#176B78
 classDef cv fill:#9C542F,color:#fff,stroke:#9C542F
 class M tg
 class O cv
```
Custodia gráfica y documental, no implementación del explorador ni aceptación definitiva del catálogo.

## CAT-05-COR · Revisión de cobertura contextual
Propuesta editorial pendiente de aceptación. Añadir tres correspondencias complementarias explícitas, sin alterar las 80 anteriores:
| OP | Necesidad | Ámbito | Justificación ES | Justification EN |
|---|---|---|---|---|
| OP-06 | N2 | A2 | Diseñar configuraciones que permitan conservar o recuperar alternativas funcionales ante cambios o perturbaciones. | Design configurations that could preserve or recover functional alternatives under change or disruption. |
| OP-07 | N2 | A5 | Mantener alternativas estratégicas disponibles ante escenarios adversos o cambios inesperados. | Keep strategic alternatives available under adverse scenarios or unexpected changes. |
| OP-14 | N5 | A5 | Explorar inversiones que permitan acceder a nuevas posibilidades de innovación y transformación. | Explore investments that could enable new innovation and transformation possibilities. |
Candidato resultante: 83 correspondencias (59 directas, 24 complementarias), 30/30 combinaciones. No implica cobertura industrial ni validación. No extrapolar potencial o madurez de otros contextos. El SVG v0.1 permanece como instantánea de 80 relaciones. Pendientes auditoría de madurez, traducción íntegra, revisión granular y contrato de datos ejecutable. No implementación ni cambios científicos.

## CAT-05-COR-02 · Contraste documental de madurez
Revisión acotada de activos en corte 88d58c5c5a8139dbc333bfa172adb941f08b6a19, no auditoría exhaustiva ni ejecución nueva. Fuentes inspeccionadas: 06_WEB/development/work-packages/EXEC-003/PT4.4/README.md (40 capacidades Full Chain, inspección estática y PASS históricos no repetidos), PT4.5/README.md (VALUE, CLINIC ficticio, cobertura parcial), PT4.6/README.md (arquitectura propuesta), PT4.8/CONSOLIDACION.md y PREP-001-DICTAMEN-v01.md (preparación condicionada, pruebas integradas pendientes); 05_ASSETS/Business_Translation/VALUE_METHODOLOGY_LIFECYCLE_001.md v0.4 y VALUE_COHERENCE_REVIEW_v0.1.md; 06_WEB/development/work-packages/EXEC-002/PT3.7/COR-001/es/software-accessibility.md y applications-demonstrators.md; 00_GOVERNANCE/architecture/TGCV_ARCHITECTURAL_CANDIDATE_EVIDENCE_INVENTORY_AUDIT_v0.1.md (sin objeto B cualificado, no negar TSDI). No usar experimentos industriales incipientes Cloud/5G/Fabricación.
Distinguir madurez de oportunidad específica y madurez de activos habilitantes. Full Chain histórico materializado en ámbito sintético según auditoría PT4.4; no equivale a demostrador integrado implementado ni a F(S,C,L) científica. VALUE estándar metodológico en evolución, separado del Core; CLINIC ficticio no valida eficacia. SWIM reconstrucción secundaria y EV-grid sintético con límites; no generalidad, causalidad ni valor. Mantener CAT-04 como mínimo documental de oportunidad hasta contraste específico; añadir trazabilidad de activos, no ascenso automático. Para OP13/15/16 usar categoría metodológico con alcance parcial explícito, pendiente aceptación; no nueva categoría. 
| OP | Activos habilitantes | Alcance y brecha |
|---|---|---|
| OP-01 | FC06–09,13; VSM | Representación y exploración sintética de alternativas; no descubrimiento de capacidades reales. |
| OP-02 | VSM relaciones; FC07–09 | Correspondencias y relaciones; no integración intersistemas validada. |
| OP-03 | FC05,19,27; EV-grid sintético | Condiciones y diagnóstico de bloqueo operacionalizados; no diagnóstico industrial. |
| OP-04 | VSM capacidades/recursos; FC05; SWIM | Método de representación y reconstrucción acotada; no asignación óptima. |
| OP-05 | FC11–15; EV-grid sintético | Comparación de intervenciones y accesibilidad; no efecto causal o valor. |
| OP-06 | FC01,05,14,16 | Exploración de evolución formal; no método específico de diseño de producto. |
| OP-07 | FC15–23; VALUE A4/A6 | Comparación de escenarios y trayectorias, decisión documentada; no método estratégico específico. |
| OP-08 | FC14–18; SWIM | Trayectorias computables y reconstruidas; no predicción ni óptimo global. |
| OP-09 | FC05–09,27; VSM | Dependencias y bloqueos representables; no coordinación real validada. |
| OP-10 | VSM; FC06–09 | Modelado de relaciones; no diseño de ecosistemas validado. |
| OP-11 | FC11–16,26–30; SWIM | Revisión de escenarios y ejecución sintética; no adaptación operativa real. |
| OP-12 | FC11–16; EV-grid sintético | Cambios de accesibilidad examinables; recuperación específica no acreditada. |
| OP-13 | VALUE A4/A5/A6; FC19–23,31 | Método definido y valoración contextual heredada; comparabilidad requiere extensión. |
| OP-14 | VALUE A3/A4/A6; FC12–15 | Instrumentos de apoyo; no método de inversión específico. |
| OP-15 | VALUE A1–A3; CLINIC ficticio | Método definido y recorrido documental; evaluación externa diferida. |
| OP-16 | VALUE A7/A8; FC33 nuevo | Método de aprendizaje definido; capacidad renovada no medida, integración pendiente. |
Pendiente revisión de código/artefactos históricos exactos, pruebas actuales, inventario científico completo y evaluación de correspondencia específica; no declarar auditoría exhaustiva. Propuesta interfaz: grado de desarrollo de oportunidad + activos disponibles y límites; no confundir con potencial. Siguiente COR-03 traducción íntegra. No cambios científicos, main, código ni TRACK.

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

## CAT-05-COR-03 · Consolidación editorial bilingüe
[16 fichas enriquecidas ES/EN](MOI/MOI-ENRICHED-CARDS-v0.1.md). Traducción de problemática, perspectiva, aportación, cuatro dimensiones, brechas, justificaciones agrupadas y límites de activos; IDs y contexto preservados. Excepciones bilingües referenciadas. Pendiente separar editorialmente activos metodológicos y tecnológicos en cada ficha, traducir taxonomías de navegación y revisar enlaces específicos y equivalencia humana. No declarar cierre definitivo ni implementación. COR-04 estructurar datos, COR-05 validar. 

## CAT-05-COR-04 · Modelo de datos estructurado
[JSON candidato](MOI/MOI-CATALOG-DATA-v0.1.json) y [control estructural](MOI/MOI-CATALOG-DATA-VALIDATION-v0.1.json). Fuente editorial fijada en 7ea947ebd7d4c48f2d3161ff6fb49af46f6e365e. 6 necesidades, 5 ámbitos, 8 familias, 16 oportunidades, 83 relaciones, 16 caracterizaciones. Traducciones de taxonomía propuestas. Clasificación de referencias de activos por tipo provisional; resumen y límites originales preservados, sin inventar instrumentos. No equivale a separación editorial completa ni inventario de activos verificado. Justificaciones agrupadas conservadas; revisión granular pendiente. A1–A5 alias de A01–A05. JSON candidato, no integración Astro. COR-05 pendiente: esquema formal, pruebas de consulta, equivalencia humana, enlaces y aceptación.

### CAT-05-COR-04 · Custodia de arquitectura de datos
Por solicitud de Dirección, se conserva el diagrama presentado en COR-04 como SVG independiente y representación Mermaid. Cifras de la revisión 57707d68badbead1b82f870f55f99bd64c71a7e5, no constantes del modelo. Una fuente de información, múltiples experiencias de exploración.

![Arquitectura del núcleo de datos](MOI/diagrams/MOI-DATA-ARCHITECTURE-v0.1.svg)

```mermaid
flowchart TD
 N["Necesidades · 6"] --> M["Matching contextual · 83 relaciones explícitas"]
 A["Ámbitos · 5"] --> M
 F["Aportaciones · 8"] --> M
 M --> J["Catálogo JSON · 16 oportunidades · ES / EN"]
 J --> P["Potencial · 4 dimensiones"]
 J --> D["Madurez · Específica"]
 J --> R["Activos · Referencias"]
 P --> Q["Consulta y filtrado compartidos"]
 D --> Q
 R --> Q
 Q --> H["Home"]
 Q --> S["Starlight"]
 Q --> E["Ficha enriquecida"]
```
Reproducción vectorial del boceto, no captura exacta. No implica implementación ni aceptación definitiva.

## CAT-05-COR-05 · Validación integrada inicial
Consulta ejecutada sobre JSON remoto fijado en 8f3c0f83b303be62d4800794d5ab60833dc45bcb. 30 combinaciones ES/EN, 83 relaciones, 16 caracterizaciones exactas y 67 relaciones sin caracterización específica. Controles: {"allContexts":true,"total":true,"exactCharacterizations":true,"allBilingual":true,"invalidFilter":true,"unfiltered":true,"uniqueMatches":true}. [Informe](MOI/MOI-CATALOG-INTEGRATED-VALIDATION-v0.1.json). No extrapolar caracterizaciones. Consulta sin filtros devuelve relaciones; presentación debe agrupar por oportunidad y conservar contextos. Pendientes: esquema formal, separación editorial de activos, enlaces individuales verificados, revisión humana bilingüe y granular, pruebas Astro/navegador. No cierre definitivo ni autorización de implementación. 

## DEC-WEB-MOI · Caracterización a dos niveles — 2026-12-17
Dirección acepta el modelo de caracterización propuesto. Nivel oportunidad: aportación general, desarrollo específico, conocimiento científico, metodología, tecnología y brechas. Nivel contextual: relevancia, capacidad diferencial, alcance y posibilidades de construcción de valor para necesidad y ámbito seleccionados. Mostrar ficha enriquecida aun sin caracterización contextual; distinguir información disponible y pendiente. No elevar madurez ni extrapolar potencial automáticamente. Los 16 contextos caracterizados siguen siendo propuestas; 67 relaciones pendientes. Aceptación del modelo no equivale a aceptación de clasificaciones individuales.

## PROTO-01 · Custodia del comportamiento del prototipo
![Mecanismo de consulta](MOI/diagrams/MOI-PROTOTYPE-BEHAVIOR-v0.1.svg)
```mermaid
flowchart TD
 N[Necesidad] --> Q[Motor de consulta: relaciones explícitas]
 A[Ámbito] --> Q
 Q --> O[Oportunidades únicas]
 O --> G[Información general: ficha enriquecida siempre disponible]
 O --> C[Información contextual: potencial específico cuando esté caracterizado]
```
Selección opcional e independiente; deduplicación conservando contextos. Reproducción vectorial del boceto. Datos candidatos v0.2 en f8ef75d8608b6aeba7c8d4ccad3e16b406c14f97; reservas PROTO-01 vigentes.


---

# MOI-PROTOTYPE-001 · Mandato candidato
Estado: preparado para revisión, no autorización de implementación. Base documental 465fd67c85f56579c96c1049c372e6a357f5c8aa; decisión de caracterización a dos niveles incorporada en el mismo commit que este mandato.
## Alcance
Prototipo aislado sobre candidato técnico 33298f5fb3429af48699f4ab27467a8cac171de4, previa comprobación de vigencia. Una fuente JSON, consulta compartida, constelación Home, mapa de conexiones Starlight, filtros por necesidad/ámbito, fichas enriquecidas ES/EN, navegación reversible y enlaces reales. Sin nueva página principal ni menú. No main, publicación, ciencia ni TRACK. Cero créditos adicionales.
## Precondiciones
Resolver esquema formal y validación reproducible, deduplicación sin filtros conservando contextos, justificaciones granulares, separación editorial de activos, enlaces verificables, revisión bilingüe. Conservar 83 relaciones propuestas y 16 caracterizaciones; no rellenar las 67 restantes artificialmente. Aceptación de categorías y clasificaciones individuales pendiente. No declarar catálogo cerrado.
## Criterios de aceptación
30 combinaciones en ambos idiomas; selección individual y sin filtros; 16 fichas únicas sin filtros; coincidencias directas y complementarias diferenciadas; no inferencia transitiva; contexto no caracterizado explícito; madurez específica separada de activos; teclado, foco, anuncios, contraste, móvil/tablet/escritorio, claro/oscuro; URL estable y retorno; check/test/build y QA navegador con evidencia. No presentar demostrador integrado como implementado sin prueba. Reconciliar documentos web tras aceptación. Entregar candidato y evidencias para Dirección.

