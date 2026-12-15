---
title: "Selección de decisiones ante correspondencias futuras"
pagefind: false
---

**Candidato aislado de revisión — no autorizado para publicación.**
TI-001 · V012 NEXT2 · B196 · ficha v0.4 · ES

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

El contraste directo preespecificado compara INFORMATIVE y UNINFORMATIVE_NULL. Se registraron 22.435 decisiones válidas en total, 11.182 en la comparación primaria. Se empleó regresión logística de efectos mixtos, con intercepto aleatorio por unidad de decisión y ajustes por presentación, operacionalización y dominio. El modelo completo incorpora la interacción triple identidad de acción × asignación futura × condición de mapeo; el reducido omite esa interacción triple.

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

La diferencia exploratoria de información mutua (MI, mutual information) MI(action;f) − MI(action;z) en el control negativo figura documentada como 0,002143 bits. La auditoría no encontró artefacto de cálculo reproducible en el ámbito TI-001: NOT_EXECUTED. No es evidencia computacional reproducida ni reemplaza el resultado primario.

## ¿Qué queda abierto?
El resultado no confirma el mecanismo concreto, pero tampoco refuta la teoría general. Quedan abiertas la replicación independiente y la evaluación de otras operacionalizaciones. No acredita causalidad, valor, superioridad ni Inteligencia Transformacional general.

## Afirmaciones relacionadas
C16: calificación metodológica acotada, no confirmatoria; sin cambio de nivel. C02, C07, C08, C10 y C11: sin cambio de estado ni propagación positiva. No identifica un predicado general de admisibilidad, dinámica temporal general de T_acc, efecto causal sobre trayectorias, vía de valor ni validez transversal.

## Procedencia y acceso
Nota de trazabilidad: la especificación de diseño declara 30 repeticiones por celda, pero el generador implementa tres (REPLICATES = range(1,4)). El producto factorial con tres coincide con las 23.040 unidades de los registros de auditoría, congelación y ejecución. Se describe el diseño implementado; la discrepancia de la especificación permanece registrada, sin modificar la fuente científica.

Matriz v1.51, B196, líneas 196–240; revisión auditada d717c36831c7a203ec7cdc15c79bc23351f36e63. Resultado primario y auditoría secundaria: integridad contrastada según PT3.4; auditoría de cierre: repetible sin patrón independiente. La auditoría de cierre no es una nueva ejecución científica. Autorización editorial propia DEC-WEB-F3-PERM-001; enlaces y descargas no activados en este candidato. Véase registro interno de admisión.
