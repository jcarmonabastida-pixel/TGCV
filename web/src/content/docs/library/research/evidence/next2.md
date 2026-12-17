---
title: "Selección de decisiones ante correspondencias futuras"
pagefind: false
---

**Candidato aislado de revisión — no autorizado para publicación.**

**Evidencia metodológica — resultado primario no confirmatorio.** Expediente cerrado con limitación de trazabilidad secundaria. No implica confirmación ni refutación general de TGCV.

## ¿Qué se investiga?
Si la relación entre la identidad de una acción y la correspondencia futura reasignada difiere cuando el mapeo es informativo frente a un control negativo no informativo. Se examina una operacionalización concreta del mecanismo de selección de decisiones, no el valor generado.

## Contexto y explicación conceptual
Antes de decidir, el agente recibe el estado actual, cuatro acciones posibles y un descriptor de su correspondencia con el espacio futuro. No conoce el sucesor realizado, las transformaciones accesibles realizadas, la trayectoria ni el valor. El simulador ejecuta la acción elegida después de decidir. La pregunta es si la selección cambia sistemáticamente con la correspondencia reasignada cuando esta aporta información predictiva, frente a descriptores de aspecto similar que no la aportan.

![Información disponible antes de decidir y realización posterior](/images/research/editorial/TI/ILL-01.es.light.svg)

[Versión oscura](/images/research/editorial/TI/ILL-01.es.dark.svg)

## Hallazgo principal
El contraste global no aportó evidencia suficiente de la diferencia prevista entre las condiciones. Esto no demuestra que sean equivalentes ni que el mecanismo sea imposible.

## Diseño experimental
El diseño cruza cuatro dominios, cinco operacionalizaciones del espacio futuro, cuatro presentaciones, cuatro condiciones de mapeo, 24 permutaciones equilibradas de A/B/C/D y 3 repeticiones por celda (23.040 unidades por ejecución según el diseño implementado). Las cuatro condiciones son informativa, permutación superficial, nula no informativa y contradictoria. Solo informativa y nula forman el contraste primario. No se afirma que las dos ejecuciones previstas se hayan realizado.

![Diseño y contraste primario](/images/research/editorial/TI/ti-design.es.light.svg)

[Versión oscura](/images/research/editorial/TI/ti-design.es.dark.svg)

El contraste directo preespecificado compara la condición informativa y la nula no informativa. Se registraron 22.435 decisiones válidas en total, 11.182 en la comparación primaria. Se empleó regresión logística de efectos mixtos, con intercepto aleatorio por unidad de decisión y ajustes por presentación, operacionalización y dominio. El modelo completo incorpora la interacción triple identidad de acción × asignación futura × condición de mapeo; el reducido omite esa interacción triple.

La especificación del análisis contemplaba efectos aleatorios por unidad de decisión y bloque de dominio. El modelo recogido en el informe de resultados incorpora un intercepto aleatorio por unidad de decisión y el dominio como efecto fijo. La diferencia queda documentada, sin que se haya establecido su repercusión sobre el resultado.

## Resultado primario
El criterio de información de Akaike (AIC) compara ajuste y complejidad de modelos; un valor menor favorece el modelo en esa comparación. El valor p no mide la probabilidad de que la hipótesis sea cierta.

| Indicador | Resultado |
|---|---:|
| Razón de verosimilitudes, χ²(9) | 13,9707 |
| p global | 0,1234 |
| AIC reducido (criterio de información de Akaike) | 32015,8285 |
| AIC completo | 32019,8579 |

El contraste global no establece la dirección prevista del mecanismo: mayor dependencia de la selección de acciones respecto a la correspondencia futura reasignada en la condición informativa. Dos coeficientes individuales asociados a la tercera posición de asignación futura presentan valores p nominales inferiores a 0,05. Estos resultados parciales no sustituyen el contraste global ni permiten confirmar el mecanismo investigado. Una ejecución no permite evaluar replicación.

### Interpretación del resultado

El modelo completo presenta un AIC aproximadamente 4,03 puntos superior al reducido (32019,8579 − 32015,8285). Por tanto, este criterio no favorece incorporar la interacción triple. El valor p global de 0,1234 no establece la diferencia prevista. Ninguno de los dos indicadores demuestra equivalencia ni excluye efectos bajo otras operacionalizaciones. Las 11.182 decisiones del contraste primario son observaciones del contraste, no 11.182 replicaciones independientes del experimento.

## Comprobación secundaria
La información mutua cuantifica dependencia estadística entre variables; no establece causalidad.

La comparación exploratoria de información mutua presenta un valor documentado de 0,002143 bits. No se ha localizado el artefacto computacional necesario para reproducir su cálculo, por lo que no se considera evidencia computacional verificada.

## ¿Qué queda abierto?
El resultado no confirma el mecanismo concreto, pero tampoco refuta la teoría general. Quedan abiertas la replicación independiente y la evaluación de otras operacionalizaciones. No acredita causalidad, valor, superioridad ni Inteligencia Transformacional general.

La importancia editorial de este estudio reside en su control negativo explícito y en la separación entre el contraste global y los hallazgos exploratorios. Forma parte del programa experimental de Inteligencia Transformacional; su presentación individual no implica evidencia positiva del constructo.

## Relación con la investigación de TGCV

El estudio aporta una calificación metodológica acotada y no confirmatoria al examen de la selección de decisiones. No establece un criterio general de admisibilidad de transformaciones, una dinámica temporal general de las transformaciones accesibles, un efecto causal sobre trayectorias, una vía de construcción de valor ni validez transversal. No modifica el respaldo científico de estas cuestiones.

## Referencias y materiales científicos

Fuentes del estudio: especificación del diseño, generador experimental, registro de ejecución, informe del contraste primario y auditorías de cierre y de trazabilidad secundaria. Los enlaces a materiales originales se incorporarán cuando estén habilitados.

La especificación declara treinta repeticiones por celda, mientras que el generador implementa tres, coherentes con las 23.040 decisiones registradas. Aquí se describe el diseño implementado. La comprobación secundaria no dispone de un cálculo reproducible localizado.

## Lecturas relacionadas

- [Programa experimental de Inteligencia Transformacional](/library/research/evidence/transformational-intelligence-programme/)

[Volver al índice de evidencias](/library/research/evidence/)
