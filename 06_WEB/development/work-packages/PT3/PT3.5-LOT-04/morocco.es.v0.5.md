# Microcrédito y reconstrucción del indicador de empoderamiento

Candidato editorial — no autorizado para publicación.

## Pregunta

¿Puede reproducirse un indicador histórico desde las preguntas originales hasta su cálculo?

## Contexto

El estudio de microcrédito en Marruecos incluye preguntas sobre autonomía productiva y comercial de las mujeres.

## Hallazgo principal

La reconstrucción independiente documentada reproduce el indicador histórico, incluida una anomalía de su especificación.

## Diseño

Se vincularon preguntas, variables físicas y reglas de agregación por hogar; se estandarizaron catorce indicadores y se reprodujo la suma histórica.

![Del cuestionario al indicador](figures/morocco-trace.es.light.svg)

*Del cuestionario al indicador.* ([Tema oscuro](figures/morocco-trace.es.dark.svg))

## Resultados

Para las primeras nueve dimensiones y la décima (pregunta separada), el indicador del hogar vale uno si al menos una de las once posiciones de respuesta contiene un sí. Para las cuatro últimas dimensiones, vale uno si la respuesta correspondiente es 3 o 4. Cada indicador se estandariza con su media y desviación típica muestral antes de la suma histórica.

La estandarización permite combinar dimensiones expresadas en escalas diferentes. La reconstrucción debe conservar la correspondencia entre pregunta, variable, agregación y peso histórico. La duplicación y omisión afectan a la ponderación; reproducirlas no implica recomendarlas.

En 5.551 registros, el índice reconstruido tiene media cero, desviación típica muestral 8,2181 y ningún valor ausente. La segunda dimensión se suma dos veces y la tercera se omite.

![Construcción del indicador](figures/morocco-standard.es.light.svg)

*Construcción del indicador.* ([Tema oscuro](figures/morocco-standard.es.dark.svg))

## Comprobaciones

La implementación independiente conservó la anomalía histórica en vez de corregirla retrospectivamente.

![Anomalía histórica preservada](figures/morocco-anomaly.es.light.svg)

*Anomalía histórica preservada.* ([Tema oscuro](figures/morocco-anomaly.es.dark.svg))

## Límites y preguntas abiertas

La reconstrucción no estima el efecto del microcrédito. La reconstrucción no identifica un predicado independiente de admisibilidad ni el espacio de transformación accesible.

## Relación con TGCV

Ilustra trazabilidad entre semántica, datos e indicador, sin identificar accesibilidad ni valor.

## Referencias científicas

Crépon, B., Devoto, F., Duflo, E. y Parienté, W. (2015). *Estimating the Impact of Microcredit on Those Who Take It Up: Evidence from a Randomized Experiment in Morocco*. [DOI 10.1257/app.20130535](https://doi.org/10.1257/app.20130535). Datos de replicación: openICPSR, versión 1 (2019), [DOI 10.3886/E116333V1](https://doi.org/10.3886/E116333V1). Informe TGCV de reconstrucción operacional del indicador de empoderamiento en Marruecos.
