# C10-S — F1 within: diagnóstico analítico exacto frente al bootstrap

**Audit ID:** C10S-NESTED-MR-F1-WITHIN-EXACT-CHISQUARE-DIAGNOSTIC-001  
**Fecha:** 2026-11-29  
**Estado:** POST_HOC_ANALYTICAL_DIAGNOSTIC_COMPLETE / F1_WITHIN_BOOTSTRAP_SMALL_R_UNDERCOVERAGE_CONFIRMED / NO_METHOD_CHANGE / TIER_A_GLOBAL_NOT_VALIDATED  
**Alcance:** seis celdas F1 Tier A, 6.000 registros originales. Solo análisis determinista de los estimadores y límites ya registrados; sin generación de datos, simulaciones ni remuestreos.

## 1. Autorización y procedencia

- Repositorio: `jcarmonabastida-pixel/TGCV`
- Run original: `46104676103` (completed / success).
- Artifact ID: `15246882314`.
- Artifact ZIP: `tier-a-original.zip`.
- SHA-256 recalculado: `dfd0c0ebbc5a567db92328015762905b37a6dcc07b3014151e264103f7c5c20a`; coincide con el digest publicado por GitHub.
- Integridad interna: los 18 hashes de `SHA256SUMS.txt` coinciden.
- Se utilizaron exclusivamente los seis JSONL F1 y sus resúmenes originales.
- Código del estimador: commit `6406d22ab5d94ca4db05bdd37cef5d5b37b39dc7`; blob `theta_a_nested_mc_precision.py`, SHA `e009ff1a95eef58ed746e2b8d47e5b19c9c503e8`.
- Generador F1: blob `c10s_nested_mr_fixtures.py`, SHA `2d3b050f1ac70da6a5a022c1f6d84bbef26ca0b4`.
- Método original: `TGCV_NESTED_MR_BOOTSTRAP` v1.2; protocolo de validación v002.
- Autorización: confirmación explícita del usuario para el diagnóstico analítico post-hoc sobre los registros F1 Tier A existentes.

## 2. Integridad y adecuación de la referencia

**Integridad de los datos: PASS.**

- Seis celdas F1, 1.000 registros cada una (6.000 en total).
- Índices de réplica completos por celda.
- Semillas de dataset y bootstrap únicas dentro de cada celda.
- Cada registro declara 1.000 réplicas bootstrap válidas.
- Los estimadores y límites `within_ms` utilizados son finitos.
- Los parámetros y verdades analíticas de cada celda concuerdan con los resúmenes originales.

El código de las fixtures define F1 como un modelo de intercepto aleatorio gaussiano: cada mundo tiene un efecto aleatorio independiente y, dentro de cada mundo, las observaciones son errores normales independientes con varianza `sigma2_within`. El código del estimador calcula `within_ms` como el promedio de las varianzas muestrales de los M mundos, cada una con divisor R−1.

Bajo ese contrato gaussiano, la suma de las variabilidades intramundo tiene una referencia exacta: el estimador multiplicado por los grados de libertad `df = M × (R−1)` y dividido por la varianza verdadera sigue una distribución chi-cuadrado con esos grados de libertad.

Por tanto, se puede construir para cada registro un intervalo exacto del 95% para la varianza intramundo, usando solo `estimate_within`, M y R. No es una nueva simulación ni una estimación bootstrap.

## 3. Comparación por celda

Se comparó la cobertura del intervalo percentil v1.2 ya almacenado con la cobertura del intervalo exacto chi-cuadrado calculado sobre el mismo estimador y los mismos 1.000 registros de cada celda.

| Celda F1 | df | Percentil v1.2 | Referencia exacta | Wilson 95% de la referencia |
|---|---:|---:|---:|---:|
| balanced M10/R5 | 40 | 84,0% | 95,6% | 94,1–96,7% |
| balanced M30/R20 | 570 | 94,9% | 94,6% | 93,0–95,8% |
| high-between M10/R5 | 40 | 84,3% | 95,4% | 93,9–96,5% |
| high-between M30/R20 | 570 | 93,8% | 95,4% | 93,9–96,5% |
| low-between M10/R5 | 40 | 79,9% | 94,6% | 93,0–95,8% |
| low-between M30/R20 | 570 | 95,5% | 94,6% | 93,0–95,8% |

Las seis referencias exactas cumplen los dos criterios de cobertura de v002: cobertura empírica entre 93% y 97%, e intervalo Wilson del 95% que contiene el 95%.

En cambio, las tres celdas con R=5 presentan cobertura bootstrap entre 79,9% y 84,3%. Las tres con R=20 presentan cobertura entre 93,8% y 95,5%.

## 4. Sesgo del estimador y posición de los intervalos

El sesgo medio del estimador `within_ms` frente a su verdad analítica es pequeño en las seis celdas:

- balanced M10/R5: +0,00343 frente a verdad 1.
- high-between M10/R5: −0,00138 frente a verdad 0,25.
- low-between M10/R5: −0,01536 frente a verdad 1.
- balanced M30/R20: −0,00024 frente a verdad 1.
- high-between M30/R20: −0,00087 frente a verdad 0,25.
- low-between M30/R20: +0,00239 frente a verdad 1.

La comparación pareada de los 6.000 registros muestra que, en 511 casos, la referencia exacta cubre la verdad y el intervalo percentil no; en 133 sucede lo contrario. En 5.191 casos ambos cubren y en 165 ninguno cubre.

La posición de los límites también cambia con R:

- Con R=5, los dos límites percentiles son, en promedio, inferiores a los límites exactos en las tres relaciones de varianza. En balanced y low-between, el desplazamiento medio es aproximadamente −0,26 en el límite inferior y −0,33 en el superior.
- Con R=20, los límites percentiles siguen algo desplazados hacia abajo, pero el intervalo es más ancho que el exacto y la cobertura empírica permanece cerca del 95%.

Este patrón concuerda con la debilidad observada para muestras intramundo pequeñas. No permite atribuir todo el fallo a una única causa más allá de la aproximación bootstrap observada.

## 5. Interpretación

**Hallazgo principal:** para F1 `within_ms`, el estimador puntual no presenta un sesgo material que explique las pérdidas de cobertura de R=5. La referencia exacta construida con el mismo estimador alcanza la cobertura esperada. La pérdida de cobertura está, por tanto, en la construcción del intervalo percentil bootstrap v1.2 para R=5, no en la definición del estimador `within_ms` ni en la verdad analítica de la fixture.

La evidencia descarta que el problema de F1 `within_ms` con R=5 sea exclusivo de la fixture low-between: aparece también en balanced y high-between. La comparación R=20 no reproduce el mismo deterioro.

La implementación v1.2 remuestrea mundos con reemplazo y, dentro de cada mundo seleccionado, R observaciones con reemplazo; después calcula la varianza muestral con divisor R−1 y toma cuantiles percentiles interpolados linealmente. La referencia exacta permite observar el resultado de esa construcción sin necesidad de reconstruir las 1.000 réplicas bootstrap originales.

## 6. Límites

- El resultado es específico de las seis fixtures F1 gaussianas Tier A y del componente `within_ms`.
- No analiza `between_raw`, F5 ni distribuciones no gaussianas.
- No prueba una causa matemática única del fallo ni demuestra que la referencia chi-cuadrado sea aplicable fuera del contrato F1.
- No constituye una validación general del método v1.2 ni valida Tier A global.
- No se modificaron el método v1.2, protocolo v002, código, fixtures, semillas ni datos.
- No se generaron datos, no se ejecutó bootstrap nuevo, no se ejecutó Tier B ni la ejecución científica C10-S.

## 7. Dictamen y consecuencia metodológica

**Diagnóstico confirmado dentro del alcance:** el intervalo percentil bootstrap para `within_ms` presenta una pérdida severa de cobertura en las tres fixtures F1 con R=5, mientras que la referencia exacta chi-cuadrado aplicada al mismo estimador cubre aproximadamente al 95%. Con R=20, la cobertura percentil se aproxima a la nominal en las tres fixtures.

Esto orienta la siguiente investigación hacia la aproximación de la distribución bootstrap cuando R es pequeño. No autoriza a sustituir el método, a aplicar la referencia exacta fuera de F1, ni a modificar los criterios de aceptación.

**Disposición:** `F1_WITHIN_R5_BOOTSTRAP_COVERAGE_FAILURE_CONFIRMED` / `EXACT_GAUSSIAN_REFERENCE_COVERAGE_COMPATIBLE_WITH_95_PERCENT` / `NO_METHOD_CHANGE` / `TIER_A_GLOBAL_NOT_VALIDATED`.

**Siguiente operación recomendada:** analizar `between_raw` por separado. Su estimador combina la variabilidad entre medias de mundo con la corrección intramundo, por lo que la referencia chi-cuadrado simple de `within_ms` no se traslada directamente. La revisión debe comenzar por su distribución teórica bajo la fixture gaussiana y seguir siendo post-hoc sobre los registros existentes, si la información registrada basta para ello.
