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
