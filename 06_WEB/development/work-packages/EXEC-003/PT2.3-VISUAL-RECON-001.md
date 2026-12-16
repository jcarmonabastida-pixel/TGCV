# PT2.3-VISUAL-RECON-001 — Reconciliación visual transversal

Corpus fijado: 3dc824dc0cffc20814eaef6a2df8b6fed22a7dea / PT2.3-COPY-v0.16.md. Alcance: propuestas presentadas hasta v0.15, sin profundizar todavía Guía de investigación. Identificadores internos no renderizables.

## Contrato común
IBM Plex Sans; teal #176B78, terracota #9C542F; contraste adaptado a tema claro/oscuro; texto seleccionable, títulos semánticos, alt y descripción textual ES/EN; iconos decorativos aria-hidden; navegación por teclado para controles; no depender solo del color; sin desbordamiento en 5 viewports aprobados. No activar rutas inexistentes. Datos, denominadores, límites científicos y textos completos deben mantenerse. Figuras de concepto no son evidencia experimental. No sustituir visualizaciones por resúmenes. Los bocetos conversacionales se traducen a especificaciones, no se consideran activos finales.

## V01 — Índice visual / Visual index

Anclaje ES: 1. ¿Qué queremos comprender?

Anclaje EN: 1. What do we want to understand?

Composición y contenido: Seis tarjetas enlazadas, 2×3 escritorio y columna móvil; compass, network, flask-conical, trending-up, waypoints, book-open; primeras tres teal, restantes terracota. Cada tarjeta conserva pregunta, título, descripción y ruta del corpus.

Estado: especificación reconciliada; activo gráfico/componente final y revisión visual pendientes (V13 dispone además de especificación detallada).

## V02 — Convergencia de literatura / Literature convergence

Anclaje ES: Las posibilidades también evolucionan

Anclaje EN: Possibilities themselves evolve

Composición y contenido: Cinco ramas: sistemas autoadaptativos→espacios de adaptación; capacidades dinámicas→capacidades y oportunidades; sistemas de transición→acciones y transiciones; alcanzabilidad y viabilidad→estados alcanzables; generatividad→espacios de posibilidades. Convergen en arquitectura analítica de traducción transversal, hipótesis de contribución, no equivalencia.

Estado: especificación reconciliada; activo gráfico/componente final y revisión visual pendientes (V13 dispone además de especificación detallada).

## V03 — Agente y accesibilidad / Agent and accessibility

Anclaje ES: ¿Qué necesitamos representar?

Anclaje EN: What do we need to represent?

Composición y contenido: Agente S conectado a consultar información, inspeccionar repositorio y modificar repositorio; primeras dos accesibles, tercera no. Contorno del espacio accesible; herramientas, permisos, recursos y contexto. Ejemplo didáctico.

Estado: especificación reconciliada; activo gráfico/componente final y revisión visual pendientes (V13 dispone además de especificación detallada).

## V04 — Reconfiguración / Reconfiguration

Anclaje ES: Cuando una transformación modifica otras posibilidades

Anclaje EN: When a transformation changes other possibilities

Composición y contenido: Selector inicial/nueva situación: consultar sí→no, inspeccionar sí→sí, modificar no→sí; cardinalidad 2 constante. Universo candidato, contorno accesible, etiquetas de estado y explicación dinámica. Alternativa estática lado a lado.

Estado: especificación reconciliada; activo gráfico/componente final y revisión visual pendientes (V13 dispone además de especificación detallada).

## V05 — Alcance y trayectoria / Reach and trajectory

Anclaje ES: De la accesibilidad a la alcanzabilidad: un ejemplo formal

Anclaje EN: From accessibility to reachability: a formal example

Composición y contenido: Árbol de estados y aristas etiquetadas a,b→x; c→y. Mostrar dos operaciones con mismo sucesor y pérdida de una sin cambio de alcance. Trayectoria como secuencia ordenada; distinguir horizonte y ejecución.

Estado: especificación reconciliada; activo gráfico/componente final y revisión visual pendientes (V13 dispone además de especificación detallada).

## V06 — Resultado y valor / Outcome and value

Anclaje ES: Del resultado a su evaluación

Anclaje EN: From outcome to evaluation

Composición y contenido: Flujo trayectoria→resultado→evaluación contextual→valor positivo, nulo o negativo; no inferir signo de accesibilidad.

Estado: especificación reconciliada; activo gráfico/componente final y revisión visual pendientes (V13 dispone además de especificación detallada).

## V07 — Decisiones futuras / Future decisions

Anclaje ES: Decidir teniendo en cuenta las posibilidades futuras

Anclaje EN: Making decisions with future possibilities in mind

Composición y contenido: Situación inicial bifurca A/B, mismo resultado inmediato, A tres alternativas posteriores, B una; no implica que A sea siempre mejor ni demuestra TI.

Estado: especificación reconciliada; activo gráfico/componente final y revisión visual pendientes (V13 dispone además de especificación detallada).

## V08 — Cadena analítica / Analytical chain

Anclaje ES: La cadena analítica completa

Anclaje EN: The complete analytical chain

Composición y contenido: Conservar Mermaid existente y convertir a diagrama responsive accesible: mecanismo→estado/contexto antes/después→ΔT_acc→ΔReach→ΔTrajectory→Outcome→Value. No representar flechas como causalidad universal.

Estado: especificación reconciliada; activo gráfico/componente final y revisión visual pendientes (V13 dispone además de especificación detallada).

## V09 — Dinámica Rust / Rust dynamics

Anclaje ES: Cuando cambiar no significa crecer

Anclaje EN: When change does not mean growth

Composición y contenido: Barras con 3786 contracción, 8295 expansión, 77858 persistencia, 426122 reconfiguración; total 516061; 438203 cambios (84,91%); reconfiguración 97,24% de cambios. Mostrar denominadores y cifras; alcance potencial H=1, no runtime.

Estado: especificación reconciliada; activo gráfico/componente final y revisión visual pendientes (V13 dispone además de especificación detallada).

## V10 — Experimento causal sintético / Synthetic causal experiment

Anclaje ES: La pregunta más exigente

Anclaje EN: The more demanding question

Composición y contenido: Gráfico de intervalo para referencia favorable +17,6013 pp [14,0434;21,1591] simultáneo condicional 95%; nueve celdas: 3 positivas, 2 adversas, 4 inciertas; no inventar efectos individuales. Endpoint continuidad de admisión, construcción sintética.

Estado: especificación reconciliada; activo gráfico/componente final y revisión visual pendientes (V13 dispone además de especificación detallada).

## V11 — Contraste TI / TI contrast

Anclaje ES: Investigar cómo se eligen las posibilidades futuras

Anclaje EN: Investigating how future possibilities are selected

Composición y contenido: Diagrama decisión observada→preferencia estable o seguimiento futuro→reasignación experimental. Cuatro indicadores: 40 condiciones, 1000 réplicas por condición, 40000 totales, calibración y potencia; no validación general.

Estado: especificación reconciliada; activo gráfico/componente final y revisión visual pendientes (V13 dispone además de especificación detallada).

## V12 — Acoplamiento / Coupling

Anclaje ES: Cuando una transformación atraviesa dominios

Anclaje EN: When a transformation crosses domains

Composición y contenido: Dos paneles independientes: infraestructura cloud→restricción seguridad→agente pierde permisos; agente autorizado→modificación repositorio→requisito movilidad→cierre redirección. Iconos cloud, bot, battery-charging. Tabla 1/3/2 cierres locales y tres controles negativos; equivalencia local con referencias convencionales.

Estado: especificación reconciliada; activo gráfico/componente final y revisión visual pendientes (V13 dispone además de especificación detallada).

## V13 — Cinco líneas / Five directions

Anclaje ES: Cinco líneas de aplicación

Anclaje EN: Five application directions

Composición y contenido: Aplicar PT2.3-IMPACT-VISUAL-SPEC.md íntegra; cinco filas con icono, título, explicación y conexión científica.

Estado: especificación reconciliada; activo gráfico/componente final y revisión visual pendientes (V13 dispone además de especificación detallada).

## V14 — Transferencia / Transfer

Anclaje ES: Del conocimiento al impacto

Anclaje EN: From knowledge to impact

Composición y contenido: Cuatro bandas: investigación científica (preguntas, experimentación/evidencias, principios/métodos); innovación tecnológica (modelos/instrumentos, hipótesis, demostradores); transferencia (validación contextual, medición, adopción); construcción de valor (impacto científico, tecnológico, económico/social). Flechas de progresión condicionada, no automática.

Estado: especificación reconciliada; activo gráfico/componente final y revisión visual pendientes (V13 dispone además de especificación detallada).

## V15 — Escenarios / Scenarios

Anclaje ES: Escenarios de aplicación: qué investigar y cómo medirlo

Anclaje EN: Application scenarios: what to investigate and how to measure it

Composición y contenido: Seis filas con imagen contextual, título, pregunta, potencial, comparación y medición. Agentes IA, gemelos digitales, cloud/telecom, energía/movilidad, organizaciones/sistemas sociales, fabricación. Mantener tabla de medición como complemento o integrar íntegramente en tarjetas. Imágenes definitivas pendientes de selección y derechos.

Estado: especificación reconciliada; activo gráfico/componente final y revisión visual pendientes (V13 dispone además de especificación detallada).

## Puerta de cierre
Verificar cada anclaje en ambas lenguas, comparar contenido y composición con propuesta, producir activos editables y versiones accesibles, verificar fuentes/derechos, revisar renderizado y registrar aceptación. No iniciar implementación por este expediente. Guía de investigación se mantiene sin ampliación hasta terminar este correctivo documental.
