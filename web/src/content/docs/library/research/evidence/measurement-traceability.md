---
title: "Medición y trazabilidad: del cuestionario al indicador"
pagefind: false
---


## Pregunta científica
¿Cómo verificar qué mide un indicador antes de utilizarlo para estudiar resultados o valor? La trazabilidad exige conectar significado, variables físicas, codificación, reglas de construcción y reproducción independiente. Reproducir una medida no demuestra su validez causal ni normativa.

## Caso de Marruecos
El estudio de microcrédito y autonomía de las mujeres utiliza una encuesta final con 5551 registros. La reconstrucción independiente en Python 3.14 y pandas sigue el programa histórico Stata de construcción de resultados, líneas 1547–1577, sin ejecutar Stata. Los nueve primeros indicadores representan actividad independiente y autonomía sobre materiales, insumos, producción e intercambio. La pregunta adicional J9b se mantiene separada.

## De respuestas a indicadores
Para cada una de las primeras diez dimensiones se asigna uno al hogar si al menos una de las once posiciones contiene una respuesta afirmativa (código 1); en otro caso, cero, conforme a la regla histórica. Las cuatro dimensiones restantes se codifican como uno para respuestas 3 o 4. La auditoría de las nueve primeras preguntas no encontró códigos observados fuera de 1, 2 y −99. El código −99 corresponde a no sabe/no responde; no debe interpretarse semánticamente como una respuesta negativa aunque la regla histórica no lo cuente como afirmativo.

| Dimensión | Registros con indicador igual a uno |
|---|---:|
| Actividad independiente | 510 |
| Decisión sobre materiales | 383 |
| Compra autónoma de materiales | 125 |
| Decisión sobre insumos | 373 |
| Compra autónoma de insumos | 121 |
| Decisión sobre producción | 353 |
| Producción potencialmente comerciable | 240 |
| Decisión de comerciar | 121 |
| Comercio autónomo | 73 |
| Pregunta adicional J9b | 326 |
| J10 | 1680 |
| J11 | 1847 |
| J12 | 3141 |
| J13 | 3256 |

Las últimas cinco etiquetas se mantienen como referencias al cuestionario hasta verificar su semántica específica; no se inventan nombres. Los recuentos corresponden a indicadores de hogar, no a mujeres individuales.

![Trazabilidad desde la pregunta hasta la medida reconstruida.](/images/research/editorial/S05/measurement-trace.es.light.svg)

*Trazabilidad desde la pregunta hasta la medida reconstruida.*

![Recuentos afirmativos por indicador en 5.551 hogares.](/images/research/editorial/S05/indicator-counts.es.light.svg)

*Recuentos afirmativos por indicador en 5.551 hogares.*

## Estandarización y agregación
Cada indicador <math><msub><mi>x</mi><mi>i</mi></msub></math> se estandariza utilizando su media y desviación típica muestral <math><msub><mi>s</mi><mi>i</mi></msub></math>.

<div class="editorial-equation"><math display="block"><mrow><msub><mi>z</mi><mi>i</mi></msub><mo>=</mo><mfrac><mrow><msub><mi>x</mi><mi>i</mi></msub><mo>−</mo><mover><msub><mi>x</mi><mi>i</mi></msub><mo>¯</mo></mover></mrow><msub><mi>s</mi><mi>i</mi></msub></mfrac></mrow></math></div>

La expresión histórica es:

<div class="editorial-equation"><math display="block"><mrow><mi>I</mi><mo>=</mo><msub><mi>z</mi><mn>1</mn></msub><mo>+</mo><mn>2</mn><msub><mi>z</mi><mn>2</mn></msub><mo>+</mo><msub><mi>z</mi><mn>4</mn></msub><mo>+</mo><mo>⋯</mo><mo>+</mo><msub><mi>z</mi><mn>14</mn></msub></mrow></math></div>

Esta regla duplica la segunda dimensión y omite la tercera. La reconstrucción conserva esta anomalía explícitamente; corregirla sería una especificación diferente, no una reproducción fiel.

![Pesos de la regla histórica, incluida la duplicación y omisión.](/images/research/editorial/S05/historical-weights.es.light.svg)

*Pesos de la regla histórica, incluida la duplicación y omisión.*

## Resultado de la reconstrucción
N = 5551; media aproximadamente cero; desviación típica muestral 8,218129454; mínimo −5,965017097; máximo 53,466739700; cero valores faltantes en el índice construido. El expediente verifica la cadena operacional completa dentro del alcance fijado. Los datos no contenían el índice ni sus indicadores precomputados. La media cero es consecuencia de la estandarización, no ausencia de autonomía; el índice agregado no está estandarizado a varianza unitaria. Cero faltantes en el índice no implica ausencia de no respuesta en el cuestionario.

## Contribución y límites
La reconstrucción verifica fidelidad a la especificación histórica, no que la anomalía sea deseable, que la medida represente exhaustivamente autonomía ni que el microcrédito cause cambios en ella. Tampoco identifica accesibilidad, trayectorias o valor TGCV. Una valoración independiente requiere justificar objetivo, dirección, agregación y referencia antes del contraste. Una corrección del índice exigiría un análisis separado y autorizado.

## Continuar investigando
Consultar posibilidades y construcción de valor e identificación empírica. Referencia de estudio: DOI 10.1257/app.20130535; paquete de replicación registrado DOI 10.3886/E116333V1. Trazabilidad en expediente editorial.

## Lecturas relacionadas

- [Acceso a servicios financieros](/library/research/evidence/kgfs/)
- [Identificación empírica](/library/research/evidence/empirical-identification/)
- [Posibilidades y valor](/library/research/evidence/possibilities-value/)

[Volver al índice de evidencias](/library/research/evidence/)
