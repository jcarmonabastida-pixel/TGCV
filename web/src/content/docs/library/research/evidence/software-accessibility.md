---
title: "Accesibilidad en sistemas software"
pagefind: false
---


## Pregunta científica
¿Cómo distinguir las transformaciones definidas por un sistema, las accesibles en su estado actual y las efectivamente ejecutadas? Los sistemas software permiten observar estas distinciones mediante semántica, estados y registros de ejecución, sin definir la accesibilidad a partir del resultado.

![Distinción entre estructura, accesibilidad y ejecución.](/images/research/editorial/S01/software-chain.es.light.svg)

*Distinción entre estructura, accesibilidad y ejecución.* ([versión oscura](/images/research/editorial/S01/software-chain.es.dark.svg))

## Adaptación de recursos y servicio
SWIM ofrece un caso de adaptación de servidores y nivel de servicio. Una acción definida puede no ser admisible: retirar un servidor cuando solo queda uno. La reconstrucción de la variante Reactive 0 separa admisibilidad previa y selección posterior. Cambia la accesibilidad de añadir servidores en los intervalos 600–660 y 4680–4740, y de retirarlos en 660–3960 y 3960–4680. Los límites de capacidad condicionan ambas familias; los ajustes de servicio son otra familia.

## Trayectorias observadas
Un análisis secundario de la misma ejecución, sin nueva simulación, reconstruye incorporaciones en 3960 y 4680: de uno a dos y de dos a tres servidores, seguidas de ajustes de servicio y retiradas. La asociación temporal y estructural no identifica qué habría ocurrido bajo otra intervención. No se cuentan estos análisis como experimentos independientes.

![Trayectoria observada de recursos en SWIM.](/images/research/editorial/S01/swim-traj-state.es.light.svg)

*Trayectoria observada de recursos en SWIM.* ([versión oscura](/images/research/editorial/S01/swim-traj-state.es.dark.svg))

## Accesibilidad y política
La segunda variante de adaptación conserva la separación analítica entre candidatos, accesibilidad previa, selección y ejecución en los puntos inspeccionados. Coincidencias temporales y parciales de variables no acreditan equivalencia completa de estados y contextos; las historias y el orden de eventos pueden diferir. No se demuestra invariancia general ante cambios de política.

## Observar transformaciones de modelos
VIATRA aporta una ejecución serial de una instancia congelada de transformación de modelos. El contrato especifica seis reglas en orden histórico, identidad de transformación y activación, secuencia de eventos y huellas de estados previo y posterior, con procedencia de la instancia e instrumentación. El catálogo registra ejecución científica y repetición; ambas ejecuciones hospedadas terminaron satisfactoriamente. El contrato del ejecutor no calcula accesibilidad, alcanzabilidad, trayectorias, utilidad ni valor. El éxito de ejecución no demuestra identificación de esas magnitudes. La identidad de los resultados de la repetición requiere cotejo de artefactos, no solo del estado de los trabajos.

![Observación de ejecuciones de reglas de modelos.](/images/research/editorial/S01/viatra-observation.es.light.svg)

*Observación de ejecuciones de reglas de modelos.* ([versión oscura](/images/research/editorial/S01/viatra-observation.es.dark.svg))

## Cuando la accesibilidad no puede determinarse
Una reevaluación de una opción de transformación distingue definición nativa del candidato y condiciones materiales de admisibilidad. De tres condiciones materiales, una quedó resuelta mediante evidencia nativa y dos sin resolver. La reparación del ejecutor corrigió una incoherencia interna sin modificar las entradas congeladas ni la conclusión científica: accesibilidad indeterminada. Se activó la parada prevista; no se completó el contraste comparativo. No se usaron resultados posteriores ni se introdujo una estimación causal o de valor. La ausencia de evidencia suficiente no equivale a inaccesibilidad.

![Una cuestión resuelta y dos abiertas: abstención de identificación.](/images/research/editorial/S01/o3-abstention.es.light.svg)

*Una cuestión resuelta y dos abiertas: abstención de identificación.* ([versión oscura](/images/research/editorial/S01/o3-abstention.es.dark.svg))

## Contribución y límites
SWIM aporta reconstrucción de accesibilidad y trayectorias; VIATRA, observabilidad de ejecución controlada; la reevaluación, disciplina de abstención cuando faltan condiciones. Son contribuciones metodológicas distintas, no una demostración de generalidad, superioridad, causalidad o utilidad industrial. Una ejecución reproducible y una identificación científica válida son requisitos diferentes.

## Continuar investigando
Consultar la ficha nuclear de dinámica estructural en Rust y la síntesis de contrastes transversales. Referencias: registros TGCV de SWIM, ejecución serial VIATRA y reevaluación de accesibilidad; trazabilidad en expediente editorial.

## Lecturas relacionadas

- [Dinámica de transformaciones en Rust](/library/research/evidence/rust-dynamics/)
- [Contrastes transversales](/library/research/evidence/comparative-evidence/)
- [Identificación empírica](/library/research/evidence/empirical-identification/)
- [Aplicaciones y demostradores](/library/research/evidence/applications-demonstrators/)

[Volver al índice de evidencias](/library/research/evidence/)
