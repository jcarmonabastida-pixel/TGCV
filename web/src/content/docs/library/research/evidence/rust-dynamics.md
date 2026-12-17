---
title: "Dinámica de los espacios de transformación en Rust"
pagefind: false
---


Candidato editorial v0.5 — no publicado.

## Pregunta

¿Cambian las transformaciones accesibles necesariamente los futuros alcanzables?

## Contexto

El ecosistema de paquetes Rust permite estudiar cambios entre versiones consecutivas. Se distingue el conjunto de transformaciones accesibles (T_acc) del conjunto de sucesores potenciales a un paso (Reach¹_pot).

Un paquete es una unidad de software distribuida en versiones. Aquí se comparan versiones consecutivas mediante una representación estructural congelada. Un paso significa un sucesor potencial en esa representación, no una ejecución del programa.

## Hallazgo principal

En la población congelada ambos objetos son distinguibles: pueden cambiar las transformaciones sin cambiar los sucesores potenciales.


![Dos conjuntos de transformaciones diferentes conducen a los mismos sucesores potenciales. Ejemplo conceptual.](/images/research/editorial/Rust/rust-distinction.es.light.svg)

*Dos conjuntos de transformaciones diferentes conducen a los mismos sucesores potenciales. Ejemplo conceptual.* ([versión oscura](/images/research/editorial/Rust/rust-distinction.es.dark.svg))

## Diseño

Se analizaron 516.061 pares de versiones adyacentes ordenadas por fecha de creación, con horizonte H=1. No se ejecutó Cargo ni se observaron resultados de ejecución.


![Ejemplos de persistencia, expansión, contracción y reconfiguración de conjuntos.](/images/research/editorial/Rust/rust-changes.es.light.svg)

*Ejemplos de persistencia, expansión, contracción y reconfiguración de conjuntos.* ([versión oscura](/images/research/editorial/Rust/rust-changes.es.dark.svg))

## Resultados

Persistencia: 77.858; expansión: 8.295; contracción: 3.786; reconfiguración: 426.122. En 159.921 pares cambió T_acc sin cambiar Reach; en 278.282 cambiaron ambos. En 266.201 pares Reach conservó cardinalidad pero cambió su composición; este último recuento no es una categoría adicional de la clasificación temporal.


![Distribución de los 516.061 pares temporales por tipo de cambio.](/images/research/editorial/Rust/rust-results.es.light.svg)

*Distribución de los 516.061 pares temporales por tipo de cambio.* ([versión oscura](/images/research/editorial/Rust/rust-results.es.dark.svg))

El 84,91 % de los pares presenta cambios. Entre los 438.203 pares no persistentes, el 36,5 % conserva los sucesores potenciales y el 63,5 % los modifica. Los porcentajes se calculan sobre esa población, no sobre una muestra.

### Dos dimensiones diferentes del cambio

Una transformación accesible describe una posibilidad de intervención en la representación congelada; un sucesor potencial describe un estado que puede resultar de dicha transformación en el horizonte especificado. Transformaciones distintas pueden conducir al mismo sucesor. Ninguno de los dos objetos describe una ejecución observada.

| Clasificación temporal | Pares | Proporción |
|---|---:|---:|
| Persistencia | 77.858 | 15,09 % |
| Expansión | 8.295 | 1,61 % |
| Contracción | 3.786 | 0,73 % |
| Reconfiguración | 426.122 | 82,57 % |

Del total de pares, 159.921 (30,99 %) cambian las transformaciones accesibles sin cambiar los sucesores potenciales y 278.282 (53,92 %) cambian ambos. Los 266.201 pares con cardinalidad de sucesores constante pero composición diferente (51,58 % del total) describen otra propiedad, no una categoría disjunta adicional. Contar sucesores por sí solo pierde, por tanto, información estructural.

Estas frecuencias descriptivas corresponden a la población y representación congeladas a un paso. No miden la probabilidad de ejecución satisfactoria del software ni establecen que un cambio estructural produzca valor. Esta distinción también motiva el análisis separado de composición y cardinalidad en la evidencia de México urbano, sin asumir un mecanismo causal común entre dominios.

## Comprobaciones

La ejecución primaria y su repetición coincidieron campo a campo según el cierre; no se acreditó igualdad binaria de archivos independientes.

## Límites y preguntas abiertas

No establece causalidad, predicción, valor, alcance observado en ejecución ni suficiencia de trayectorias a más de un paso.

## Relación con TGCV

Aporta evidencia estructural empírica acotada para distinguir accesibilidad y futuros potenciales.

## Referencias científicas

Registros de investigación TGCV; correspondencia exacta en expediente interno. Enlaces públicos pendientes de admisión.

## Lecturas relacionadas

- [Infraestructura urbana en México](/library/research/evidence/urban-mexico/)
- [Accesibilidad en sistemas software](/library/research/evidence/software-accessibility/)
- [Contrastes transversales](/library/research/evidence/comparative-evidence/)

[Volver al índice de evidencias](/library/research/evidence/)
