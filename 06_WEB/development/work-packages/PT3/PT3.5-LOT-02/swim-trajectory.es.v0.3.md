# Accesibilidad y trayectorias observadas

Candidato editorial v0.3 — no publicado.

## Pregunta

¿Pueden seguirse trayectorias posteriores a cambios de accesibilidad?

## Contexto

Esta investigación reutiliza la evidencia de Reactive 0 para estudiar la secuencia de acciones efectivamente realizadas, no todas las trayectorias posibles.

Análisis secundario de la ejecución Reactive 0, sin nueva simulación.

![Secuencia analítica reconstruida, sin inferencia causal.](figures/swim-traj-sequence.es.light.svg)

*Secuencia analítica reconstruida, sin inferencia causal.* ([Tema oscuro](figures/swim-traj-sequence.es.dark.svg))

## Hallazgo principal

Se reconstruye una asociación temporal y estructural acotada, no causal.

## Diseño

Ordenación de eventos y transiciones mediante registros existentes y semántica del sistema.

![Evolución observada de uno a tres servidores mediante dos incorporaciones.](figures/swim-traj-state.es.light.svg)

*Evolución observada de uno a tres servidores mediante dos incorporaciones.* ([Tema oscuro](figures/swim-traj-state.es.dark.svg))

## Resultados

Una trayectoria observada es una secuencia concreta de transformaciones y estados. Reconstruirla no permite afirmar qué habría ocurrido bajo una intervención alternativa ni que el cambio de accesibilidad causó la trayectoria.

Las incorporaciones de servidores registradas en 3960 y 4680 corresponden a transiciones de uno a dos y de dos a tres servidores; después se observan ajustes de servicio y retirada de servidores.

![La asociación observada no identifica un efecto causal.](figures/swim-traj-limit.es.light.svg)

*La asociación observada no identifica un efecto causal.* ([Tema oscuro](figures/swim-traj-limit.es.dark.svg))

## Comprobaciones

Los controles de procedencia, separación previa a la decisión y orden de eventos constan como superados.

## Límites y preguntas abiertas

Coincidencias temporales no garantizan equivalencia de estados previos; no hay contraste contrafactual.

## Relación con TGCV

Vinculación metodológica entre cambios de accesibilidad y trayectoria observada, sin atribución causal.

## Referencias científicas

Registro científico de referencia: TGCV_SWIM_TRAJECTORY_LINKAGE_DISPOSITION_001. Referencia pública pendiente de admisión.
