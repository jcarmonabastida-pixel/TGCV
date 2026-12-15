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

![Información disponible antes de decidir y realización posterior](/images/research/next2/ILL-01.es.svg)

## Hallazgo principal
El contraste global no aportó evidencia suficiente de la diferencia prevista entre las condiciones. Esto no demuestra que sean equivalentes ni que el mecanismo sea imposible.

## Diseño experimental
El diseño cruza cuatro dominios, cinco operacionalizaciones del espacio futuro, cuatro presentaciones, cuatro condiciones de mapeo, 24 permutaciones equilibradas de A/B/C/D y 3 repeticiones por celda (23.040 unidades por ejecución según el diseño implementado). Las cuatro condiciones son informativa, permutación superficial, nula no informativa y contradictoria. Solo informativa y nula forman el contraste primario. No se afirma que las dos ejecuciones previstas se hayan realizado.

![Diseño y contraste primario](/images/research/next2/ILL-02.es.svg)

El contraste directo preespecificado compara la condición informativa y la nula no informativa. Se registraron 22.435 decisiones válidas en total, 11.182 en la comparación primaria. Se empleó regresión logística de efectos mixtos, con intercepto aleatorio por unidad de decisión y ajustes por presentación, operacionalización y dominio. El modelo completo incorpora la interacción triple identidad de acción × asignación futura × condición de mapeo; el reducido omite esa interacción triple.

## Resultado primario
El criterio de información de Akaike (AIC) compara ajuste y complejidad de modelos; un valor menor favorece el modelo en esa comparación. El valor p no mide la probabilidad de que la hipótesis sea cierta.

| Indicador | Resultado |
|---|---:|
| Razón de verosimilitudes, χ²(9) | 13,9707 |
| p global | 0,1234 |
| AIC reducido (criterio de información de Akaike) | 32015,8285 |
| AIC completo | 32019,8579 |

El contraste global no establece la dirección prevista del mecanismo: mayor dependencia de la selección de acciones respecto a la correspondencia futura reasignada en la condición informativa. Dos términos individuales de slot 3 presentan p nominal inferior a 0,05, pero no sustituyen el contraste global. Una ejecución no permite evaluar replicación.

## Comprobación secundaria
La información mutua cuantifica dependencia estadística entre variables; no establece causalidad.

La diferencia exploratoria de información mutua (MI, mutual information) MI(action;f) − MI(action;z) en el control negativo figura documentada como 0,002143 bits. La auditoría no encontró un artefacto que permitiera reproducir el cálculo. No es evidencia computacional reproducida ni reemplaza el resultado primario.

## ¿Qué queda abierto?
El resultado no confirma el mecanismo concreto, pero tampoco refuta la teoría general. Quedan abiertas la replicación independiente y la evaluación de otras operacionalizaciones. No acredita causalidad, valor, superioridad ni Inteligencia Transformacional general.

## Relación con la investigación de TGCV

El estudio aporta una calificación metodológica acotada y no confirmatoria al examen de la selección de decisiones. No establece un criterio general de admisibilidad de transformaciones, una dinámica temporal general de las transformaciones accesibles, un efecto causal sobre trayectorias, una vía de construcción de valor ni validez transversal. No modifica el respaldo científico de estas cuestiones.

## Referencias y materiales científicos

Fuentes del estudio: especificación del diseño, generador experimental, registro de ejecución, informe del contraste primario y auditorías de cierre y de trazabilidad secundaria. Los enlaces a materiales originales se incorporarán cuando estén habilitados.

La especificación declara treinta repeticiones por celda, mientras que el generador implementa tres, coherentes con las 23.040 decisiones registradas. Aquí se describe el diseño implementado. La comprobación secundaria no dispone de un cálculo reproducible localizado.
