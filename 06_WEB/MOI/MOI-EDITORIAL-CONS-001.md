# MOI · Consolidación editorial y revisión de potencial y madurez

18 de diciembre de 2026 · [Revisión de origen](https://github.com/jcarmonabastida-pixel/TGCV/commit/cfe0a2239ffe056c7e52cd50bd8c2da103cf939b)

Dirección ha aprobado los ocho lotes de justificaciones ES/EN. La [decisión del 18 de diciembre](MOI-EDITORIAL-REV-001.md) incorpora tres sustituciones ES/EN y ratifica tres potenciales. Los lotes originales conservan la redacción histórica. Este documento conserva los textos aprobados y no modifica el catálogo operativo.

## Catálogo editorial aprobado

El [catálogo editorial v1.0](MOI-CATALOG-EDITORIAL-v1.0.json) reúne las 83 justificaciones ES/EN y las 16 valoraciones ratificadas. Para integrarlo, cruzar los registros con el catálogo de base por la clave completa `op`, `need`, `area`. Mostrar una sola vez la justificación del idioma seleccionado. Las notas agrupadas anteriores quedan sustituidas en la capa editorial. Mantener el indicador `partial` para los tres casos metodológicos. Cuando no exista una valoración para la clave exacta, ambas dimensiones quedan indeterminadas.

El archivo cubre las decisiones editoriales y conserva por separado los datos de base. La integración web y su validación quedan pendientes.

## Control de cobertura

El cruce con el [catálogo documental](MOI-CATALOG-DATA-v0.2.1.json) por oportunidad, necesidad y ámbito cubre las 83 relaciones una sola vez. Coinciden los 59 vínculos directos y los 24 complementarios. Hay 83 textos distintos en cada idioma. Los identificadores son internos.

| Familia y fuente | Directas | Complementarias | Total |
|---|---:|---:|---:|
| [Descubrir posibilidades](MOI-EDITORIAL-001.md) | 5 | 2 | 7 |
| [Comprender las condiciones de transformación](MOI-EDITORIAL-002.md) | 7 | 2 | 9 |
| [Ampliar el espacio de posibilidades](MOI-EDITORIAL-003.md) | 5 | 3 | 8 |
| [Anticipar trayectorias de transformación](MOI-EDITORIAL-004.md) | 8 | 6 | 14 |
| [Coordinar transformaciones interdependientes](MOI-EDITORIAL-005.md) | 10 | 2 | 12 |
| [Adaptar la actuación](MOI-EDITORIAL-006.md) | 6 | 2 | 8 |
| [Orientar decisiones hacia el valor](MOI-EDITORIAL-007.md) | 12 | 3 | 15 |
| [Desarrollar la capacidad de construir valor](MOI-EDITORIAL-008.md) | 6 | 4 | 10 |

## Revisión de las 16 caracterizaciones

Cada valoración se limita a la combinación indicada. Las otras 67 relaciones conservan potencial y madurez indeterminados. La relación directa o complementaria expresa el vínculo con la necesidad. El potencial se valora por separado.

Dirección ratifica 13 valoraciones de madurez conceptual y 3 de madurez metodológica parcial. En estas últimas el campo `partial` del catálogo es verdadero. El [ciclo VALUE](https://github.com/jcarmonabastida-pixel/TGCV/blob/47247a5141d35b569e6145648f4a287f8c544f3d/05_ASSETS/Business_Translation/VALUE_METHODOLOGY_LIFECYCLE_001.md) documenta fases aplicables. Sigue pendiente validar su aplicación específica. Los ejemplos son hipotéticos.

Dirección ratificó el potencial de OP-05, OP-11 y OP-14 solo en los contextos indicados. La [segunda decisión](MOI-EDITORIAL-REV-002.md) ratifica los 13 potenciales restantes y las 16 valoraciones de madurez. Las observaciones se basan en los ejemplos aprobados, las dimensiones y las limitaciones documentadas de cada oportunidad.

| Contexto | Potencial | Madurez | Fundamento y reserva |
|---|---|---|---|
| OP-01 / N5 / A1 | Diferencial | Conceptual | La combinación permite formular una actuación que el inventario aislado de cada equipo no revela. Falta un procedimiento para identificarla. |
| OP-02 / N5 / A4 | Exploratorio | Conceptual | La nueva función depende de la compatibilidad de las interfaces. Hay que comprobar que los sistemas puedan intercambiar e interpretar los resultados. |
| OP-03 / N4 / A3 | Diferencial | Conceptual | La inspección delimita qué tareas pueden adelantarse. Conservar «diferencial» si se explicita qué alternativa queda bloqueada y por qué. |
| OP-04 / N3 / A3 | Complementario | Conceptual | La coincidencia de personal, herramientas y equipos complementa la planificación de turnos. La relación con la necesidad es directa. |
| OP-05 / N5 / A1 | Transformador | Conceptual | Potencial ratificado. El presupuesto propio y la autonomía permiten iniciar pilotos que antes requerían autorización central. |
| OP-06 / N5 / A2 | Complementario | Conceptual | La intercambiabilidad amplía las opciones futuras de un instrumento. El análisis completa el diseño modular y carece de un método específico verificado. |
| OP-07 / N4 / A5 | Diferencial | Conceptual | La posibilidad de cambiar de proveedor distingue ofertas hoy equivalentes. Falta comprobar las condiciones de sustitución. |
| OP-08 / N1 / A5 | Diferencial | Conceptual | Alquilar o construir modifica la secuencia de decisiones disponibles si cambia la demanda. Falta evaluar una trayectoria concreta. |
| OP-09 / N2 / A3 | Diferencial | Conceptual | El traslado de pedidos depende de cambios coordinados en tres áreas. Identificar qué dependencia impediría la continuidad. |
| OP-10 / N5 / A1 | Exploratorio | Conceptual | El servicio conjunto es una hipótesis. Queda por comprobar qué capacidad aporta cada socio y si basta la combinación. |
| OP-11 / N1 / A3 | Diferencial | Conceptual | Potencial ratificado. Cambiar el punto de recogida puede recuperar envíos que ya no salen a tiempo aunque se preparen primero. |
| OP-12 / N2 / A3 | Diferencial | Conceptual | El caso distingue los formatos que siguen siendo viables de los que podrían recuperarse. Falta demostrar la viabilidad del ajuste. |
| OP-13 / N6 / A5 | Diferencial | Metodológica parcial | DESIGN y DECIDE permiten comparar propuestas y criterios por grupo. Queda pendiente validar la integración específica y las estimaciones de tiempo. |
| OP-14 / N3 / A5 | Diferencial | Conceptual | Potencial ratificado. La formación puede habilitar ajustes autónomos y la segunda máquina puede permitir trabajo en paralelo si hay personal disponible. |
| OP-15 / N4 / A1 | Complementario | Metodológica parcial | ALIGN, SENSE y CONNECT ayudan a contrastar los compromisos de ventas con las restricciones del taller. El acuerdo efectivo entre equipos sigue por comprobar. |
| OP-16 / N6 / A1 | Complementario | Metodológica parcial | LEARN vincula los reembolsos pendientes con la revisión de la siguiente decisión. Falta medir si el cambio mejora la capacidad del equipo. |

## Justificaciones aprobadas

### OP-01 · Descubrir capacidades latentes / Discover latent capabilities

#### N5 · Innovar y transformar / A1 · Transformación organizativa · Directa

**ES** ¿Qué cambio organizativo sería posible si dos equipos combinaran capacidades que hoy utilizan por separado?

**EN** What organisational change could two teams make by combining capabilities they currently use separately?

#### N5 · Innovar y transformar / A2 · Innovación de productos y servicios · Directa

**ES** ¿Qué servicio nuevo se podría ofrecer combinando prestaciones que ya existen en distintos productos?

**EN** What new service could be offered by combining features already available in different products?

#### N5 · Innovar y transformar / A4 · IA y sistemas tecnológicos · Directa

**ES** ¿Qué tarea nueva podría asumir un sistema si otro de sus módulos pudiera utilizar los datos que ya recoge?

**EN** What new task could a system perform if another of its modules could use the data it already collects?

#### N3 · Aprovechar mejor los recursos / A3 · Operaciones y procesos · Complementaria

**ES** Antes de ampliar recursos, conviene comprobar si una capacidad disponible en una etapa del proceso podría cubrir una necesidad en otra.

**EN** Before adding resources, check whether a capability available at one stage of the process could meet a need at another.

### OP-02 · Identificar oportunidades entre sistemas / Identify opportunities across systems

#### N5 · Innovar y transformar / A1 · Transformación organizativa · Directa

**ES** ¿Qué servicio podrían prestar conjuntamente dos organizaciones si acordaran cómo compartir responsabilidades y coordinar sus procesos?

**EN** What service could two organisations provide together if they agreed on how to share responsibilities and coordinate their processes?

#### N5 · Innovar y transformar / A4 · IA y sistemas tecnológicos · Directa

**ES** ¿Qué nueva función sería posible si un sistema pudiera interpretar y utilizar los resultados de otro? La respuesta depende de la compatibilidad de sus interfaces.

**EN** What new function could one system perform if it could interpret and use another system’s output? The answer depends on whether their interfaces are compatible.

#### N3 · Aprovechar mejor los recursos / A2 · Innovación de productos y servicios · Complementaria

**ES** Para evitar duplicar recursos al diseñar un servicio, conviene examinar qué funciones podría aportar un sistema asociado y en qué condiciones.

**EN** To avoid duplicating resources when designing a service, consider which functions a partner system could provide and under what conditions.

### OP-03 · Identificar restricciones críticas de transformación / Identify critical transformation constraints

#### N3 · Aprovechar mejor los recursos / A3 · Operaciones y procesos · Directa

**ES** ¿Qué impide aprovechar las horas libres de una máquina si los componentes que necesita llegan al final del turno?

**EN** What prevents a team from using a machine’s spare hours if the parts it needs arrive at the end of the shift?

#### N3 · Aprovechar mejor los recursos / A5 · Alternativas de transformación e inversión · Directa

**ES** Si se ampliara la capacidad de producción, ¿qué límite de almacenamiento o distribución podría dejar sin uso parte de la inversión?

**EN** If production capacity increased, what storage or distribution limit could leave some of the new capacity unused?

#### N4 · Mejorar la toma de decisiones / A3 · Operaciones y procesos · Directa

**ES** Antes de cambiar el orden de las tareas, ¿cuáles deben esperar una inspección y cuáles podrían empezar en paralelo?

**EN** Before changing the order of tasks, which ones must wait for an inspection and which could start in parallel?

#### N4 · Mejorar la toma de decisiones / A5 · Alternativas de transformación e inversión · Directa

**ES** ¿Qué alternativas de inversión seguirían siendo viables si el permiso necesario para iniciar las obras se retrasara seis meses?

**EN** Which investment options would remain feasible if the permit needed to start construction were delayed by six months?

#### N1 · Adaptarse a condiciones cambiantes / A4 · IA y sistemas tecnológicos · Complementaria

**ES** Si cambia el formato de los datos de entrada, identificar qué componente deja de interpretarlos ayuda a decidir dónde adaptar el sistema.

**EN** If the input data format changes, identifying which component can no longer read it helps the team decide where to adapt the system.

### OP-04 · Comprender la dependencia de recursos y capacidades / Understand resource and capability dependencies

#### N3 · Aprovechar mejor los recursos / A1 · Transformación organizativa · Directa

**ES** ¿Qué formación y qué autoridad necesitaría un equipo para asumir tareas de otra área cuando dispone de tiempo para hacerlo?

**EN** When a team has time to take on work from another department, what training and authority would it need?

#### N3 · Aprovechar mejor los recursos / A3 · Operaciones y procesos · Directa

**ES** ¿En qué turnos coinciden la disponibilidad del equipo, las herramientas y el personal cualificado para realizar el mantenimiento?

**EN** On which shifts are the equipment, tools and qualified staff all available for maintenance?

#### N3 · Aprovechar mejor los recursos / A4 · IA y sistemas tecnológicos · Directa

**ES** ¿Qué datos podría reutilizar el equipo para evaluar un modelo de IA teniendo en cuenta los permisos de uso y la calidad de las etiquetas?

**EN** Which data could the team reuse to evaluate an AI model, given the permissions governing their use and the quality of the labels?

#### N4 · Mejorar la toma de decisiones / A5 · Alternativas de transformación e inversión · Complementaria

**ES** Para comparar dos inversiones, conviene identificar qué capacidades exige cada una y cuáles habría que desarrollar o contratar antes de ponerla en marcha.

**EN** To compare two investments, identify the capabilities each requires and which would need to be developed or sourced externally before work could begin.

### OP-05 · Diseñar intervenciones que abran nuevas posibilidades / Design interventions that open new possibilities

#### N5 · Innovar y transformar / A1 · Transformación organizativa · Directa

**ES** Hoy solo la dirección central puede aprobar proyectos piloto. Si cada equipo local pudiera decidir cómo usar un presupuesto propio, ¿qué iniciativas podría poner en marcha por primera vez sin pedir autorización a la central?

**EN** Today, only head office can approve pilot projects. If local teams could decide how to spend their own budgets, which initiatives could they launch for the first time without seeking approval from head office?

#### N5 · Innovar y transformar / A3 · Operaciones y procesos · Directa

**ES** Si una línea de producción pudiera cambiar de formato en minutos, ¿qué pedidos de series cortas podría aceptar por primera vez?

**EN** If a production line could switch formats in minutes, which small orders could it accept for the first time?

#### N5 · Innovar y transformar / A4 · IA y sistemas tecnológicos · Directa

**ES** ¿Qué tareas podría asumir un asistente de IA si pudiera consultar las existencias en tiempo real y solicitar autorización antes de reservar material?

**EN** What tasks could an AI assistant take on if it could check stock in real time and request approval before reserving supplies?

#### N6 · Construir valor / A5 · Alternativas de transformación e inversión · Complementaria

**ES** Para valorar una inversión en una red de distribución, conviene identificar a qué poblaciones se podría llegar por primera vez y qué necesidades se podrían atender allí.

**EN** To assess the value of investing in a distribution network, consider which communities it could reach for the first time and what needs it could meet there.

### OP-06 · Diseñar productos y servicios evolutivos / Design products and services that can evolve

#### N5 · Innovar y transformar / A2 · Innovación de productos y servicios · Directa

**ES** ¿Qué partes de un equipo de medición convendría hacer intercambiables para que sus usuarios pudieran medir otras variables en el futuro?

**EN** Which parts of a measuring instrument should be interchangeable so users could measure other variables in the future?

#### N1 · Adaptarse a condiciones cambiantes / A2 · Innovación de productos y servicios · Directa

**ES** Si cambian los requisitos de acceso a un servicio, ¿cómo podrían actualizarse las reglas de admisión sin tener que rediseñar todo el proceso de solicitud?

**EN** If eligibility requirements for a service change, how could the rules be updated without redesigning the entire application process?

#### N4 · Mejorar la toma de decisiones / A4 · IA y sistemas tecnológicos · Complementaria

**ES** Para elegir entre dos arquitecturas, conviene comparar qué habría que modificar en cada una para sustituir el modelo de IA sin interrumpir el servicio.

**EN** To choose between two architectures, compare what would need to change in each to replace the AI model without interrupting the service.

#### N2 · Mejorar la resiliencia / A2 · Innovación de productos y servicios · Complementaria

**ES** Si falla el canal principal de atención, disponer de otro que permita retomar una solicitud en el punto en que se interrumpió podría evitar que el usuario tuviera que empezar de nuevo.

**EN** If the main support channel fails, an alternative channel that lets users resume an application where they left off could spare them from starting over.

### OP-07 · Preservar las opciones estratégicas de transformación / Preserve strategic transformation options

#### N1 · Adaptarse a condiciones cambiantes / A1 · Transformación organizativa · Directa

**ES** Si centralizamos la atención al cliente, ¿qué decisiones deberían conservar las oficinas locales para responder a cambios en su zona?

**EN** If we centralise customer service, which decisions should local offices retain to respond to changes in their area?

#### N1 · Adaptarse a condiciones cambiantes / A5 · Alternativas de transformación e inversión · Directa

**ES** Si cambia la demanda, ¿qué parte de la inversión podríamos aplazar o destinar a otro uso sin perder lo ya construido?

**EN** If demand shifts, how much of the investment could we defer or redirect while keeping what we have already built?

#### N4 · Mejorar la toma de decisiones / A1 · Transformación organizativa · Directa

**ES** Antes de externalizar el mantenimiento, ¿qué conocimientos tendríamos que conservar para poder volver a asumirlo?

**EN** Before outsourcing maintenance, what expertise would we need to retain to bring it back in-house?

#### N4 · Mejorar la toma de decisiones / A5 · Alternativas de transformación e inversión · Directa

**ES** Al comparar dos ofertas para equipar una planta, ¿cuál nos permitiría cambiar de proveedor sin sustituir toda la instalación?

**EN** When comparing two bids to equip a plant, which would let us switch suppliers without replacing the entire installation?

#### N6 · Construir valor / A2 · Innovación de productos y servicios · Complementaria

**ES** Para valorar si merece la pena diseñar una batería reemplazable, conviene estimar cuánto tiempo más podría utilizar el cliente el producto y a qué coste.

**EN** To decide whether a replaceable battery is worth designing, estimate how much longer customers could use the product and at what cost.

#### N6 · Construir valor / A1 · Transformación organizativa · Complementaria

**ES** Mantener un equipo interno de soporte tiene un coste. Para valorar esa opción, conviene identificar qué servicios esenciales podría sostener si cambiara el contrato externo.

**EN** Keeping an in-house support team has a cost. To assess its value, identify which essential services it could sustain if the external contract changed.

#### N6 · Construir valor / A5 · Alternativas de transformación e inversión · Complementaria

**ES** Para valorar una parcela con espacio para ampliar la planta, conviene comparar el sobrecoste actual con el coste de trasladarse si la producción crece.

**EN** To assess the value of a site with room for expansion, compare the extra cost today with the cost of relocating if production grows.

#### N2 · Mejorar la resiliencia / A5 · Alternativas de transformación e inversión · Complementaria

**ES** Al estudiar una inversión en una segunda fuente de suministro, conviene comprobar cuánto tardaría en entrar en servicio si fallara la principal.

**EN** When considering an investment in a second source of supply, check how quickly it could take over if the main source failed.

### OP-08 · Explorar trayectorias alternativas de evolución / Explore alternative evolutionary pathways

#### N1 · Adaptarse a condiciones cambiantes / A1 · Transformación organizativa · Directa

**ES** Si cambia la demanda en cada zona, ¿cómo variaría nuestra capacidad de respuesta si formáramos primero a los equipos locales o si empezáramos por redistribuir las tareas?

**EN** If demand changes across regions, how would our ability to respond differ depending on whether we trained local teams first or started by reallocating tasks?

#### N1 · Adaptarse a condiciones cambiantes / A5 · Alternativas de transformación e inversión · Directa

**ES** Si la demanda crece más despacio de lo previsto, ¿cómo cambiarían los siguientes pasos si empezáramos alquilando capacidad en lugar de construir una planta propia?

**EN** If demand grows more slowly than expected, how would our next steps differ if we started by leasing capacity instead of building our own plant?

#### N4 · Mejorar la toma de decisiones / A1 · Transformación organizativa · Directa

**ES** ¿Qué aprenderíamos antes de reorganizar todas las oficinas si probáramos el nuevo reparto de responsabilidades en una de ellas? ¿Qué decisiones podríamos revisar con esa experiencia?

**EN** What could we learn by testing the new division of responsibilities in one office before reorganising them all? Which decisions could we revisit as a result?

#### N4 · Mejorar la toma de decisiones / A5 · Alternativas de transformación e inversión · Directa

**ES** ¿Qué ampliaciones serían viables en una segunda fase si primero modernizáramos la red eléctrica de la planta? ¿Y si empezáramos por instalar otra línea de producción?

**EN** Which expansions would be feasible in phase two if we upgraded the plant’s electrical system first? What if we started by installing another production line?

#### N5 · Innovar y transformar / A2 · Innovación de productos y servicios · Complementaria

**ES** Comparar un lanzamiento inicial para un grupo pequeño con uno dirigido a todo el mercado ayuda a decidir qué aprender de los usuarios antes de diseñar la siguiente versión.

**EN** Comparing a small initial release with a market-wide launch helps identify what to learn from users before designing the next version.

#### N5 · Innovar y transformar / A4 · IA y sistemas tecnológicos · Complementaria

**ES** Para explorar nuevas funciones de IA, conviene comparar dos secuencias. ¿Qué podríamos probar antes si empezáramos por integrar los datos? ¿Y si empezáramos con un prototipo que utilizara una muestra?

**EN** To explore new AI features, compare two approaches. What could we test sooner if we integrated the data first? What if we started with a prototype using a sample?

### OP-09 · Coordinar transformaciones entre áreas y sistemas / Coordinate transformations across areas and systems

#### N1 · Adaptarse a condiciones cambiantes / A1 · Transformación organizativa · Directa

**ES** Si los clientes pasan a comprar por internet, ¿cómo deberían repartirse las tiendas y el equipo de venta en línea la gestión de las devoluciones?

**EN** If customers shift to online shopping, how should stores and the online sales team divide responsibility for returns?

#### N1 · Adaptarse a condiciones cambiantes / A3 · Operaciones y procesos · Directa

**ES** Si los clientes empiezan a pedir entregas más frecuentes, ¿cómo tendrían que ajustar el almacén y los transportistas sus horarios de preparación y recogida?

**EN** If customers start requesting more frequent deliveries, how would the warehouse and carriers need to adjust picking and collection schedules?

#### N1 · Adaptarse a condiciones cambiantes / A4 · IA y sistemas tecnológicos · Directa

**ES** Si un modelo de IA empieza a expresar la incertidumbre de otra forma, ¿qué tendrían que cambiar los sistemas que usan esa información para enviar casos a revisión humana?

**EN** If an AI model changes how it reports uncertainty, what would the systems that use that information to refer cases for human review need to change?

#### N2 · Mejorar la resiliencia / A1 · Transformación organizativa · Directa

**ES** Si una oficina queda temporalmente fuera de servicio, ¿quién puede delegar en otra la autoridad para resolver los expedientes pendientes y cómo se traspasarían esos expedientes?

**EN** If an office temporarily closes, who can authorise another office to resolve pending cases, and how would those cases be transferred?

#### N2 · Mejorar la resiliencia / A3 · Operaciones y procesos · Directa

**ES** Si se detiene una línea de producción, ¿qué cambios deben coordinar planificación, almacén y control de calidad para trasladar los pedidos urgentes a otra línea?

**EN** If a production line stops, what changes must the planning, warehouse and quality control teams coordinate to move urgent orders to another line?

#### N2 · Mejorar la resiliencia / A4 · IA y sistemas tecnológicos · Directa

**ES** Si falla el sistema de reservas, ¿cómo se coordinarían el servicio de respaldo y el de pagos para evitar cobros duplicados al restablecer la conexión?

**EN** If the booking system fails, how would the backup service and the payment system coordinate to prevent duplicate charges when the connection is restored?

#### N3 · Aprovechar mejor los recursos / A2 · Innovación de productos y servicios · Complementaria

**ES** Cuando dos productos comparten un banco de pruebas, coordinar los cambios de diseño permite identificar qué ensayos podrían servir para ambos.

**EN** When two products share a test bench, coordinating design changes helps identify which tests could serve both products.

### OP-10 · Diseñar ecosistemas de capacidades complementarias / Design ecosystems of complementary capabilities

#### N5 · Innovar y transformar / A1 · Transformación organizativa · Directa

**ES** ¿Qué servicio de reparación a domicilio podrían ofrecer juntos un fabricante, una red de talleres y un operador logístico que ninguno podría prestar por sí solo?

**EN** What home repair service could a manufacturer, a network of repair shops and a logistics provider offer together that none could provide alone?

#### N5 · Innovar y transformar / A4 · IA y sistemas tecnológicos · Directa

**ES** ¿Qué averías se podrían anticipar si un modelo de IA pudiera relacionar las lecturas de los sensores de cada máquina con su historial de reparaciones?

**EN** Which faults might an AI model anticipate if it could link each machine’s sensor readings to its repair history?

#### N3 · Aprovechar mejor los recursos / A1 · Transformación organizativa · Directa

**ES** ¿Cómo podrían varias cooperativas compartir un laboratorio y aprovechar la experiencia de sus respectivos técnicos sin que cada una tuviera que equipar el suyo?

**EN** How could several cooperatives share a laboratory and draw on their technicians’ expertise without each having to equip a lab of its own?

#### N3 · Aprovechar mejor los recursos / A4 · IA y sistemas tecnológicos · Directa

**ES** ¿Qué formatos de datos y permisos de acceso permitirían a varios equipos utilizar la capacidad de cálculo que queda libre en los servidores de otras unidades?

**EN** Which data formats and access permissions would allow teams to use spare computing capacity on other units’ servers?

#### N6 · Construir valor / A2 · Innovación de productos y servicios · Complementaria

**ES** Para valorar un servicio conjunto de reparación a domicilio, conviene estimar cuánto tiempo ahorraría el cliente si el taller y el distribuidor de repuestos coordinaran la entrega y la visita en una sola cita.

**EN** To assess the value of a joint home repair service, estimate how much time customers could save if the repair shop and parts distributor scheduled delivery and repair for a single appointment.

### OP-11 · Reconfigurar operaciones ante cambios del contexto / Reconfigure operations as context changes

#### N1 · Adaptarse a condiciones cambiantes / A3 · Operaciones y procesos · Directa

**ES** Si el transportista adelanta la última recogida, ¿qué pedidos ya no podrían salir hoy aunque se preparasen primero? ¿Cuáles aún podrían enviarse si se trasladaran a otro punto de recogida?

**EN** If the carrier brings the last collection forward, which orders could no longer ship today even if packed first? Which of those could still ship today from another collection point?

#### N1 · Adaptarse a condiciones cambiantes / A4 · IA y sistemas tecnológicos · Directa

**ES** Si cambia el formato de las facturas, ¿qué documentos puede seguir procesando el sistema automáticamente y cuáles conviene enviar a revisión manual?

**EN** If the invoice format changes, which invoices can the system still process automatically and which should go to a reviewer?

#### N2 · Mejorar la resiliencia / A3 · Operaciones y procesos · Directa

**ES** Si se avería una línea de envasado, ¿cómo repartir los pedidos entre las demás líneas para mantener las entregas prioritarias?

**EN** If a packaging line breaks down, how can the team redistribute orders across the remaining lines to keep priority deliveries on schedule?

#### N2 · Mejorar la resiliencia / A4 · IA y sistemas tecnológicos · Directa

**ES** Si un servidor deja de responder, ¿qué tareas puede aplazar el sistema para que los demás servidores sigan procesando los pagos?

**EN** If a server stops responding, which tasks can the system defer so the remaining servers can keep processing payments?

#### N3 · Aprovechar mejor los recursos / A1 · Transformación organizativa · Complementaria

**ES** Antes de pedir horas extra, revisa qué tareas pueden cambiar de turno. ¿Cuántas horas de trabajo podría cubrir así el equipo dentro de su jornada habitual?

**EN** Before requesting overtime, check which tasks could move to another shift. How many hours of work could the team then cover within regular working hours?

### OP-12 · Preservar y recuperar posibilidades de actuación / Preserve and recover possibilities for action

#### N2 · Mejorar la resiliencia / A3 · Operaciones y procesos · Directa

**ES** Si se avería una línea de envasado, ¿qué formatos aún pueden procesarse en las demás líneas y qué ajuste permitiría volver a envasar los que han quedado fuera?

**EN** If a packaging line breaks down, which pack sizes can the remaining lines still handle? What adjustment would let them handle the other sizes again?

#### N2 · Mejorar la resiliencia / A4 · IA y sistemas tecnológicos · Directa

**ES** Si falla el servicio de identificación, ¿qué trámites pueden continuar con las sesiones abiertas y cómo podrían volver a acceder quienes necesitan iniciar sesión?

**EN** If the identity service fails, which tasks can users complete in existing sessions? How could users who need to sign in regain access?

#### N1 · Adaptarse a condiciones cambiantes / A1 · Transformación organizativa · Complementaria

**ES** Si cambia la estructura de los equipos, identifica primero qué decisiones se quedarían sin responsable. ¿A quién habría que delegarlas para que el trabajo pueda continuar?

**EN** If teams are reorganised, first identify which decisions would have no owner. Who could take responsibility for those decisions so work can continue?

### OP-13 · Comparar alternativas por su contribución contextual al valor / Compare alternatives by their contextual contribution to value

#### N4 · Mejorar la toma de decisiones / A1 · Transformación organizativa · Directa

**ES** ¿Conviene que cada tienda resuelva las reclamaciones o que lo haga un equipo central? Compara el tiempo de respuesta y la coherencia de las decisiones entre tiendas.

**EN** Should each shop handle complaints or should a central team take them on? Compare response times and how consistently shops treat similar cases.

#### N4 · Mejorar la toma de decisiones / A2 · Innovación de productos y servicios · Directa

**ES** Para que más personas completen su primera reserva, ¿conviene simplificar el formulario u ofrecer ayuda en directo?

**EN** Would simplifying the form or offering live support help more people complete their first booking?

#### N4 · Mejorar la toma de decisiones / A3 · Operaciones y procesos · Directa

**ES** ¿Conviene agrupar los envíos o despachar cada pedido en cuanto esté listo? Compara el coste por entrega y el riesgo de incumplir los plazos prometidos.

**EN** Should you group shipments or dispatch each order as soon as it is ready? Compare the cost per delivery and the risk of missing promised delivery dates.

#### N4 · Mejorar la toma de decisiones / A4 · IA y sistemas tecnológicos · Directa

**ES** Al filtrar mensajes sospechosos, ¿cuándo compensa bloquear más amenazas si también se retienen más mensajes legítimos? Compara el buzón de consultas con el de pedidos urgentes.

**EN** When filtering suspicious email, when is it worth blocking more threats if that also delays more legitimate messages? Compare a general enquiries inbox with one for urgent orders.

#### N4 · Mejorar la toma de decisiones / A5 · Alternativas de transformación e inversión · Directa

**ES** Si el presupuesto permite abrir un punto de atención o ampliar el horario de los actuales, ¿qué opción facilitaría el acceso a más personas y cuánto costaría mantenerla?

**EN** If the budget allows you to open a service centre or extend opening hours at existing centres, which option would improve access for more people and what would it cost to maintain?

#### N6 · Construir valor / A1 · Transformación organizativa · Directa

**ES** Si cada tienda pudiera resolver reclamaciones, ¿qué desplazamientos se ahorrarían los clientes y cuánto trabajo adicional asumiría el personal de tienda frente al modelo centralizado?

**EN** If each shop could handle complaints, which trips could customers avoid and how much extra work would shop staff take on compared with a centralised service?

#### N6 · Construir valor / A2 · Innovación de productos y servicios · Directa

**ES** ¿A quién le resultaría más útil poder cambiar una reserva sin llamar y quién seguiría necesitando ayuda para elegir otra fecha?

**EN** Who would benefit most from being able to change a booking without calling, and who would still need help choosing another date?

#### N6 · Construir valor / A3 · Operaciones y procesos · Directa

**ES** Si agrupas las entregas, ¿cuánto tiempo de recepción ahorraría una tienda y qué coste tendría para ella esperar un artículo que ya se ha agotado?

**EN** If you consolidate deliveries, how much time would a shop save receiving goods, and what would it cost the shop to wait for an item that is already out of stock?

#### N6 · Construir valor / A4 · IA y sistemas tecnológicos · Directa

**ES** Si un asistente de IA redacta las respuestas, ¿cuánto tiempo ahorra el equipo después de revisarlas y con qué frecuencia tiene que volver a escribir el cliente para resolver su consulta?

**EN** If an AI assistant drafts replies, how much time does the team save after checking them, and how often do customers have to write back to get their issue resolved?

#### N6 · Construir valor / A5 · Alternativas de transformación e inversión · Directa

**ES** ¿Quién ganaría más con un nuevo punto de atención cerca de su domicilio y quién con un horario más amplio? Compara el tiempo de viaje y las horas de trabajo que perdería cada grupo.

**EN** Who would benefit more from a new service centre near home and who from longer opening hours? Compare travel time and time off work for each group.

### OP-14 · Orientar inversiones hacia capacidades habilitantes / Direct investment towards enabling capabilities

#### N3 · Aprovechar mejor los recursos / A5 · Alternativas de transformación e inversión · Directa

**ES** Con el mismo presupuesto, ¿qué ajustes podría hacer el equipo sin esperar a un técnico si recibiera formación? Si se comprara otra máquina, ¿qué pedidos podrían fabricarse en paralelo con el personal disponible?

**EN** For the same budget, which adjustments could the team make without waiting for a technician if they received training? If the business bought a second machine instead, which orders could the available staff produce in parallel?

#### N4 · Mejorar la toma de decisiones / A5 · Alternativas de transformación e inversión · Directa

**ES** Para cubrir las tardes con personal cualificado, ¿conviene formar al equipo actual o contratar especialistas? ¿Cuándo permitiría cada inversión ampliar el horario de atención?

**EN** To staff evening shifts with qualified people, should you train the current team or hire specialists? How soon would each investment let you extend opening hours?

#### N6 · Construir valor / A1 · Transformación organizativa · Complementaria

**ES** Para resolver reclamaciones en tienda, identifica primero qué decisiones podría tomar el personal tras recibir formación. ¿En qué casos evitaría así que el cliente tuviera que volver?

**EN** To handle complaints in shops, first identify which decisions staff could make after training. When would that spare customers a return trip?

#### N6 · Construir valor / A4 · IA y sistemas tecnológicos · Complementaria

**ES** Antes de invertir en conectar los sistemas de pedidos y transporte, comprueba qué retrasos se podrían detectar a tiempo. ¿En cuáles podría el cliente cambiar la entrega antes de salir de casa?

**EN** Before investing in a link between ordering and delivery systems, check which delays the team could detect early. In which cases could customers reschedule delivery before leaving home?

#### N5 · Innovar y transformar / A5 · Alternativas de transformación e inversión · Complementaria

**ES** ¿Qué nuevos servicios podría probar el equipo si invirtiera en un entorno de pruebas compartido? Identifica qué experimentos serían viables allí y qué haría falta después para ofrecer el servicio al público.

**EN** Which new services could the team try out by investing in a shared test environment? Identify which experiments would be feasible there and what else it would take to offer the service to the public.

### OP-15 · Construir una comprensión compartida de las oportunidades / Build a shared understanding of opportunities

#### N4 · Mejorar la toma de decisiones / A1 · Transformación organizativa · Directa

**ES** Cuando ventas promete una fecha que el taller considera inviable, ¿qué datos deberían revisar juntos antes de confirmar el plazo al cliente?

**EN** When sales promises a date the workshop considers unrealistic, what information should both teams review before confirming a delivery date with the customer?

#### N4 · Mejorar la toma de decisiones / A5 · Alternativas de transformación e inversión · Directa

**ES** Antes de invertir en un nuevo almacén, ¿cómo podrían comprobar juntos los equipos de compras y distribución si los retrasos se deben a la falta de espacio o a la llegada tardía de los suministros?

**EN** Before investing in a new warehouse, how could purchasing and distribution teams jointly check whether delays stem from a lack of space or from supplies arriving late?

#### N6 · Construir valor / A1 · Transformación organizativa · Directa

**ES** Para el equipo de atención, una reclamación termina al cerrar el expediente. Para el cliente, puede terminar cuando recibe el reembolso. ¿Cómo podrían acordar qué cuenta como un problema resuelto?

**EN** For the support team, a complaint may end when the case is closed. For the customer, it may end when the refund arrives. How could they agree on what counts as a resolution?

#### N6 · Construir valor / A5 · Alternativas de transformación e inversión · Directa

**ES** Al valorar una nueva línea de autobús, ¿cómo podrían los vecinos, el operador y el ayuntamiento acordar qué mejoras de acceso justificarían el coste del servicio?

**EN** When considering a new bus route, how could residents, the operator and the local council agree on which improvements in access would justify the cost of the service?

#### N5 · Innovar y transformar / A2 · Innovación de productos y servicios · Complementaria

**ES** Antes de diseñar una nueva forma de reservar citas, pide a pacientes y personal de recepción que identifiquen dónde surgen las dificultades. ¿Qué cambio probarían juntos primero?

**EN** Before designing a new way to book appointments, ask patients and reception staff to identify where they run into difficulties. Which change would they test together first?

#### N5 · Innovar y transformar / A3 · Operaciones y procesos · Complementaria

**ES** Sigue un pedido con quienes lo preparan y quienes lo reparten. Una vez que ambos equipos identifiquen dónde se pierde tiempo, ¿qué cambio en la entrega de los paquetes al repartidor podrían probar?

**EN** Follow an order with the people who pack it and those who deliver it. Once both teams agree on where time is lost, what change could they test when handing parcels over to the courier?

### OP-16 · Renovar la capacidad de construir valor / Renew value construction capability

#### N6 · Construir valor / A1 · Transformación organizativa · Directa

**ES** Tras cambiar la gestión de las reclamaciones, ¿qué casos se cerraron sin que el cliente recibiera el reembolso? ¿Qué debería aprender el equipo a comprobar antes de cerrar el siguiente caso?

**EN** After the complaints process changed, which cases were closed before the customer received a refund? What should the team learn to check before closing the next case?

#### N6 · Construir valor / A3 · Operaciones y procesos · Directa

**ES** Al agrupar envíos, ¿en qué entregas bajó el coste pero aumentó la espera del cliente? ¿Cómo usaría el equipo esos resultados para decidir qué pedidos agrupar la próxima vez?

**EN** When shipments were combined, which deliveries cost less but left customers waiting longer? How would the team use those findings to decide which orders to group next time?

#### N1 · Adaptarse a condiciones cambiantes / A2 · Innovación de productos y servicios · Complementaria

**ES** Si más pacientes empiezan a reservar desde el móvil, revisa dónde abandonaron la reserva durante la última prueba. ¿Qué cambiarías en la siguiente versión y cómo comprobarías si ahora pueden terminarla?

**EN** If more patients start booking on their phones, review where they dropped out during the last trial. What would you change in the next version, and how would you check whether they can now complete the booking?

#### N1 · Adaptarse a condiciones cambiantes / A4 · IA y sistemas tecnológicos · Complementaria

**ES** Si llegan consultas en un nuevo idioma, revisa con el equipo qué errores cometió el asistente de IA al responderlas. ¿Qué ejemplos añadirías a las pruebas antes de decidir qué respuestas necesitan revisión humana?

**EN** If enquiries start arriving in a new language, review the AI assistant’s mistakes with the team. Which examples would you add to the tests before deciding which replies need human review?
