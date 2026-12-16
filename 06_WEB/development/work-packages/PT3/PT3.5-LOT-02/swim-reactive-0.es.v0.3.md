# Accesibilidad dinámica en sistemas autoadaptativos

Candidato editorial v0.3 — no publicado.

## Pregunta

¿Puede reconstruirse la accesibilidad antes de observar el resultado?

## Contexto

SWIM permite estudiar decisiones de adaptación de recursos y servicio. Una acción candidata puede existir aunque no sea admisible en el estado actual: por ejemplo, retirar un servidor cuando solo queda uno.

Sistema SWIM de adaptación de recursos y nivel de servicio.

![Distinción entre estado, accesibilidad y selección.](figures/swim-r0-system.es.light.svg)

*Distinción entre estado, accesibilidad y selección.* ([Tema oscuro](figures/swim-r0-system.es.dark.svg))

## Hallazgo principal

La accesibilidad cambia con el estado y es reconstruible independientemente del resultado posterior.

## Diseño

Reconstrucción de una ejecución congelada mediante semántica de origen y registros de ejecución.

![Límites de capacidad que condicionan añadir o retirar servidores.](figures/swim-r0-capacity.es.light.svg)

*Límites de capacidad que condicionan añadir o retirar servidores.* ([Tema oscuro](figures/swim-r0-capacity.es.dark.svg))

## Resultados

La reconstrucción separa las condiciones previas de admisibilidad de la selección posterior. En los intervalos 600–660 y 4680–4740 cambia la accesibilidad de añadir servidores; en 660–3960 y 3960–4680 cambia la de retirarlos.

Añadir y retirar servidores y modificar el nivel de servicio son familias diferenciadas. La accesibilidad de añadir o retirar servidores cambia al alcanzar límites de capacidad.

![Cambios de accesibilidad reconstruidos en la ejecución.](figures/swim-r0-access.es.light.svg)

*Cambios de accesibilidad reconstruidos en la ejecución.* ([Tema oscuro](figures/swim-r0-access.es.dark.svg))

## Comprobaciones

Se documentan controles de procedencia, reproducibilidad y ausencia de dependencia del resultado.

## Límites y preguntas abiertas

No acredita generalidad, novedad transversal ni utilidad industrial.

## Relación con TGCV

Operacionalización metodológica de la distinción entre existencia, accesibilidad, selección y resultado.

## Referencias científicas

Registro científico de referencia: TGCV_SWIM_REACTIVE0_OPERATIONALIZATION_DISPOSITION_001. Referencia pública pendiente de admisión.
