# Infraestructuras urbanas y posibilidades de transformación

Candidato editorial — no autorizado para publicación.

## Pregunta

¿Cambia una intervención aleatorizada el número neto de transformaciones estructuralmente accesibles?

## Contexto

El estudio de McIntosh, Alegría, Ordóñez y Zenteno (2018) examina inversiones urbanas en México. Se aleatorizaron 370 polígonos, 176 de tratamiento y 194 de control.

## Hallazgo principal

No se detectó un efecto estadísticamente significativo en el resultado acotado.

## Diseño

Se definieron aperturas y cierres de seis dimensiones: agua, saneamiento, electricidad, bordillos y medianas, aceras y pavimentación. Una apertura es factible si la cobertura es inferior a uno; un cierre si es superior a cero. La asignación no forma parte de estas reglas.

![Doce transformaciones candidatas](figures/urban-universe.es.light.svg)

*Doce transformaciones candidatas.* ([Tema oscuro](figures/urban-universe.es.dark.svg))

## Resultados

El indicador es la diferencia entre cardinalidades posterior e inicial:

$\Delta T_{\mathrm{net}}=|T_{\mathrm{acc},1}^{*}|-|T_{\mathrm{acc},0}^{*}|$

Ejemplo conceptual: si el conjunto pasa de A, B, C, D a A, B, C, E, su composición cambia pero el indicador vale cero. El estimando se refiere a esta medida estructural acotada, no a toda la accesibilidad efectiva.

En 342 polígonos longitudinales, 238 presentan cambios en el conjunto accesible y 217 un cambio neto de cardinalidad distinto de cero. El efecto por intención de tratar fue −0,0314; intervalo del 95 % [−0,309; 0,246], p = 0,8354 mediante bootstrap por conglomerados con 9.999 extracciones.

![Cambios en 342 polígonos](figures/urban-changes.es.light.svg)

*Cambios en 342 polígonos.* ([Tema oscuro](figures/urban-changes.es.dark.svg))

![Estimación e intervalo del 95 %](figures/urban-effect.es.light.svg)

*Estimación e intervalo del 95 %.* ([Tema oscuro](figures/urban-effect.es.dark.svg))

## Comprobaciones

El resultado se fijó antes del contraste como diferencia entre cardinalidades posterior e inicial. Los resultados económicos se excluyeron de la regla de accesibilidad.

## Límites y preguntas abiertas

La interferencia municipal sigue sin resolverse. No se ejecutó la vía hacia el valor. La ausencia de significación no demuestra efecto cero.

## Relación con TGCV

Demuestra la viabilidad metodológica de un contraste falsable acotado, no una confirmación ni una refutación general de TGCV.

## Referencias científicas

McIntosh, Alegría, Ordóñez y Zenteno (2018), The Neighborhood Impacts of Local Infrastructure Investment: Evidence from Urban Mexico. OpenICPSR 113705, versión 1. Informe TGCV de cierre causal.
