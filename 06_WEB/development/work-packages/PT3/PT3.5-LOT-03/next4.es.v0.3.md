# Potencia estadística y calibración del diseño experimental

Candidato documental v0.3 — basado en la matriz de evidencias; no publicado.

## Pregunta

¿Cómo se comporta el contraste estadístico cuando no hay efecto y cuando existen efectos simulados de distintos tamaños?

## Contexto

La potencia es la frecuencia con que un procedimiento detecta un efecto bajo condiciones especificadas. La calibración bajo la hipótesis nula examina la frecuencia de falsos positivos.

## Hallazgo principal

El diseño queda caracterizado bajo el modelo de simulación congelado; no se demuestra la existencia del fenómeno en sistemas reales.

## Diseño

Simulación Monte Carlo de cinco tamaños muestrales (1728, 2304, 3456, 5184, 6912) y ocho efectos (0; 0,1; 0,2; 0,3; 0,4; 0,5; 0,75; 1), con 1000 réplicas previstas por celda.

![Diseño Monte Carlo de cinco tamaños y ocho efectos.](figures/next4-design.es.light.svg)

*Diseño Monte Carlo de cinco tamaños y ocho efectos.* ([Tema oscuro](figures/next4-design.es.dark.svg))

![Tasas de rechazo de las 40 celdas simuladas; segmentos entre puntos registrados.](figures/next4-grid.es.light.svg)

*Tasas de rechazo de las 40 celdas simuladas; segmentos entre puntos registrados.* ([Tema oscuro](figures/next4-grid.es.dark.svg))

## Resultados

Para un efecto simulado de 0,2, las tasas de rechazo son 42,7 %, 70,1 % y 94,4 % con tamaños 1728, 3456 y 6912. Se han recuperado las 40 tasas del agregado canónico. El 100 % observado no garantiza detección universal.

Tasas de rechazo bajo efecto nulo: 4,2 %, 4,7 %, 5,2 %, 5,8 % y 5,105 %. Media próxima al 5 %. La tasa de rechazo no decrece al aumentar el tamaño muestral o el efecto positivo en la cuadrícula registrada.

![Tasas documentadas de rechazo bajo efecto nulo frente al nivel nominal del 5 %.](figures/next4-null.es.light.svg)

*Tasas documentadas de rechazo bajo efecto nulo frente al nivel nominal del 5 %.* ([Tema oscuro](figures/next4-null.es.dark.svg))

## Comprobaciones

40/40 celdas cubiertas. Una réplica inválida en la última celda nula: 51/999 rechazos. La matriz registra integridad de agregación superada.

## Límites y preguntas abiertas

La potencia depende del modelo generador y del procedimiento congelado. No se extrapola a datos reales .

## Relación con TGCV

Proporciona una referencia metodológica para interpretar futuros contrastes, sin elevar el nivel de evidencia del constructo.

## Referencias científicas

TGCV — Simulación Monte Carlo de potencia y calibración del diseño experimental.
