---
title: "Evidencias y preguntas abiertas"
---

La arquitectura anterior distingue preguntas que no pueden responderse con una sola prueba. Primero debemos observar si las posibilidades cambian y si ese cambio se distingue del alcance; después, investigar sus consecuencias sobre trayectorias y valor. Los estudios de reconstrucción complementan esa secuencia al determinar qué puede medirse en cada dominio.

## Dinámica en ecosistemas de software

### Cuando cambiar no significa crecer

![Ilustración de resultados de investigación](/images/research/V09-es.svg)

Para investigar la dinámica de las transformaciones accesibles, realizamos un estudio estructural de la evolución de paquetes del ecosistema Rust. Este contexto ofrece una oportunidad singular para observar el fenómeno: las versiones sucesivas dejan un registro de configuraciones y dependencias que permite comparar posibilidades a través del tiempo. La pregunta no era si el software mejora con cada versión, sino si la estructura de alternativas accesibles permanece estable y si contar alternativas basta para describir su evolución.

La respuesta obliga a distinguir expansión de reconfiguración. De los 438.203 cambios observados, 426.122 fueron reconfiguraciones: aproximadamente el 97,24 % de los cambios. La imagen de una evolución que simplemente añade opciones resulta insuficiente en esta representación. También importa qué alternativas desaparecen y cuáles ocupan su lugar.

El análisis de 516.061 pares de versiones adyacentes distinguió 3.786 contracciones, 8.295 expansiones, 77.858 persistencias y 426.122 reconfiguraciones. El 84,91 % mostró cambios. La representación estructural permitió distinguir 159.921 cambios de accesibilidad sin cambio de alcance potencial de un paso y 278.282 con cambio de alcance. En 266.201 pares se observó igual cardinalidad del alcance con distinta pertenencia. Estos resultados corresponden a la representación estructural estudiada, no a ejecución observada del gestor de paquetes.

## De la accesibilidad a las trayectorias

### Del espacio de posibilidades a la vida de las personas

Observar una modificación estructural no basta para saber si influye en lo que sucede después. Para investigar esa relación se necesita una intervención identificable y una trayectoria posterior que pueda medirse por separado. Para investigar esa relación, desarrollamos un estudio empírico sobre la apertura de sucursales bancarias en entornos rurales, mediante el análisis de un diseño de asignación aleatoria de apertura temprana. El caso permite distinguir la disponibilidad estructural de servicios de las decisiones posteriores de los hogares.

La distinción es importante: si definiéramos el acceso a un préstamo por el hecho de haberlo contratado, confundiríamos la posibilidad con su realización. La asignación aleatoria de apertura temprana permite estudiar una modificación de las condiciones de acceso sin definirla a partir de la conducta posterior.

En este estudio, la apertura temprana aleatorizada de sucursales modifica la infraestructura de acceso a servicios financieros. La representación distingue las capacidades estructurales introducidas —préstamos, ahorro, seguros y asesoramiento— de su utilización posterior. La reconstrucción longitudinal, con 74 de 74 archivos auditados, sustenta una contribución causal empírica delimitada a trayectorias posteriores. No identifica un efecto universal ni un efecto causal sobre valor.

## De la accesibilidad al valor

### La pregunta más exigente

![Ilustración de resultados de investigación](/images/research/V10-es.svg)

Incluso si las posibilidades influyen en las trayectorias, ¿cuándo contribuyen al valor? Una alternativa adicional puede no utilizarse, o puede conducir a un resultado que no mejora el criterio de evaluación. El programa examinó primero esta separación mediante escenarios sintéticos emparejados, donde una alternativa adicional coexistía con valor inalterado. A partir de ahí, la pregunta dejó de ser si más opciones son siempre mejores y pasó a ser bajo qué condiciones una intervención de accesibilidad produce una contribución causal medible.

Para abordar esta pregunta diseñamos un experimento sintético sobre la contribución causal de la accesibilidad a la construcción de valor. Elegimos como indicador específico la continuidad de admisión: la posibilidad de continuar siendo admitido bajo las reglas del sistema. El experimento estudia cómo cambia ese indicador como consecuencia de una intervención estructural. El diseño sintético permite controlar mecanismos y contrastar condiciones favorables, adversas e inciertas sin confundir el indicador con una medida universal de valor.

En la fase confirmatoria de este experimento estudiamos una intervención estructural directa sobre la accesibilidad y su contribución a la continuidad de admisión, definida como indicador de valor en esa construcción. Tras 6.400 asignaciones de calibración, la confirmación utilizó nueve condiciones, veinte mundos por condición, 744 unidades y 186 grupos por mundo, diez asignaciones por mundo. Los 1.800 registros primarios se reprodujeron exactamente mediante una segunda ejecución; no se combinaron para inferencia.

La condición favorable de referencia presentó un efecto de +17,6013 puntos porcentuales, con intervalo simultáneo condicional del 95 % [14,0434; 21,1591]. Tres condiciones mostraron efectos positivos, dos adversos y cuatro inciertos. Cinco de seis contrastes preespecificados fueron direccionales. La atribución exige contraste efectivo de accesibilidad, condiciones previas comunes, exclusión de vías alternativas no resueltas, aislamiento de interferencia y medición completa del resultado especificado.

El mecanismo favorable estaba incorporado al generador sintético. Recuperarlo respalda la operacionalización causal dentro de esa construcción, no una ley descubierta independientemente en sistemas materiales. La inferencia se limita al banco finito y a la incertidumbre de asignación. La extensión empírica y la predicción requieren estudios propios. Otro estudio sintético mostró que una alternativa accesible adicional puede coexistir con valor construido inalterado.

## Investigar cómo se eligen las posibilidades futuras

![Ilustración de resultados de investigación](/images/research/V11-es.svg)

La formulación de inteligencia transformacional plantea un desafío experimental: una elección aparentemente sensible al futuro podría explicarse por una preferencia estable por una acción. Para distinguir ambas explicaciones desarrollamos una serie de experimentos de selección en los que se reasignan las estructuras de transformación futura.

En uno de los experimentos, la reasignación produjo una reorganización dependiente de la condición experimental de la correspondencia entre la acción seleccionada y el perfil asociado. El contraste de interacción entre identidad de acción, perfil y condición obtuvo un estadístico chi-cuadrado de 2902,9464 con nueve grados de libertad. El resultado localiza una diferencia en esa correspondencia, pero no identifica un mecanismo único ni demuestra inteligencia transformacional general.

Un estudio metodológico complementario examinó la capacidad del diseño para detectar efectos mediante simulación Monte Carlo: cuarenta condiciones de diseño y mil réplicas por condición. La calibración bajo la hipótesis nula y el comportamiento creciente de la potencia permiten fundamentar el diseño de futuras pruebas, no afirmar que el constructo esté validado. La pregunta sigue siendo cómo discriminar de manera convincente el seguimiento de posibilidades futuras frente a explicaciones alternativas.

## Cuando una transformación atraviesa dominios

![Ilustración de resultados de investigación](/images/research/V12-es.svg)

Para estudiar si la misma representación puede conservar significado en sistemas heterogéneos, desarrollamos un demostrador sintético que conecta tres contextos: orquestación de infraestructura digital, agentes de IA y movilidad eléctrica. En lugar de suponer que compartir vocabulario demuestra transversalidad, definimos transformaciones candidatas y reglas de admisibilidad propias de cada contexto.

En la infraestructura digital, perder la confianza en un nodo cierra la opción de desplegar allí. En el agente, retirar la autorización de repositorio cierra tres operaciones: inspeccionar, abrir una solicitud de cambios y modificar el repositorio; consultar la base de datos y completar la tarea permanecen admisibles según las reglas del escenario. En movilidad eléctrica, reducir la capacidad de red cierra dos alternativas de inicio de carga. Los tres controles negativos preservaron los espacios accesibles.

El demostrador también estudia dos conexiones mediante reglas sintéticas explícitas. Una restricción de seguridad en la infraestructura revoca permisos del agente. En un segundo escenario independiente, una modificación autorizada del repositorio cambia un requisito de movilidad y cierra una alternativa de redirección de carga. No se trata de una secuencia única en la que el agente modifica un repositorio después de perder autorización.

La comparación es tan importante como la ejecución: reconstruimos los conjuntos factibles con un modelo de orquestación de estados finitos, una matriz de control de acceso con flujo de trabajo y un modelo de factibilidad de recursos. Los tres modelos convencionales recuperaron los mismos conjuntos que TGCV. Este resultado de equivalencia local permite estudiar una representación común sin atribuirle superioridad inexistente. La posible aportación adicional reside en la traducción entre dominios y requiere pruebas comparativas específicas.

## Evidencia metodológica y límites
Para comprobar si la representación puede trasladarse a otros dominios, desarrollamos estudios de software adaptativo, planificación, verificación probabilística y transformación de modelos. Estos estudios aportan reconstrucción e instrumentación reproducibles bajo semánticas específicas. Otros estudios muestran que disponer de datos estructurales y longitudinales no basta para identificar accesibilidad. La evidencia negativa y los resultados indeterminados delimitan la aplicabilidad, no se reinterpretan como confirmaciones.

## Preguntas que continúan
La replicación independiente de la contribución a trayectorias, la extensión causal empírica del resultado sintético, la predicción separada de valor, la suficiencia de trayectorias de mayor horizonte, la utilidad transversal y la comparación con antecedentes son preguntas distintas. Resolver una no cierra automáticamente las demás.

Estos resultados permiten formular hipótesis de intervención y explorar su potencial de transferencia.

## Fuentes de investigación y evidencias

- [Reconstrucción temporal de accesibilidad en Rust](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/03_EXPERIMENTS/EXT-1.1_Rust/AUDIT_TGCV_RUST_FULL_TEMPORAL_TACC_DELTA_TACC_v0.1_RESULT_REVIEW.md).
- [Reconstrucción de alcanzabilidad potencial en Rust](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/03_EXPERIMENTS/EXT-1.1_Rust/AUDIT_TGCV_RUST_POTENTIAL_REACH_TEMPORAL_RECONSTRUCTION_v0.1_RESULT_REVIEW.md).
- [Consolidación de evidencia causal empírica sobre trayectorias](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/00_GOVERNANCE/SIP/TGCV_C09_CLAIM_LEVEL_CONSOLIDATION_RECORD_001.md).
- [Consolidación de evidencia causal sintética sobre valor](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/00_GOVERNANCE/SIP/TGCV_C10_CLAIM_LEVEL_CONSOLIDATION_RECORD_001.md).
- [Auditoría de experimentos sintéticos entre dominios](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/00_GOVERNANCE/SIP/TGCV_APPLICATION_FIT_WP2_TSTC_POST_EXECUTION_AUDIT_002.md).
