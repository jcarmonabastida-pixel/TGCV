# Dinámica de los espacios de transformación en Rust

Candidato editorial v0.1 — no publicado.

## Pregunta

¿Cambian las transformaciones accesibles necesariamente los futuros alcanzables?

## Contexto

El ecosistema de paquetes Rust permite estudiar cambios entre versiones consecutivas. Se distingue el conjunto de transformaciones accesibles (T_acc) del conjunto de sucesores potenciales a un paso (Reach¹_pot).

## Hallazgo principal

En la población congelada ambos objetos son distinguibles: pueden cambiar las transformaciones sin cambiar los sucesores potenciales.

## Diseño

Se analizaron 516.061 pares de versiones adyacentes ordenadas por fecha de creación, con horizonte H=1. No se ejecutó Cargo ni se observaron resultados de ejecución.

## Resultados

Persistencia: 77.858; expansión: 8.295; contracción: 3.786; reconfiguración: 426.122. En 159.921 pares cambió T_acc sin cambiar Reach; en 278.282 cambiaron ambos. En 266.201 pares Reach conservó cardinalidad pero cambió su composición; este último recuento no es una categoría adicional de la clasificación temporal.

## Comprobaciones

La ejecución primaria y su repetición coincidieron campo a campo según el cierre; no se acreditó igualdad binaria de archivos independientes.

## Límites y preguntas abiertas

No establece causalidad, predicción, valor, alcance observado en ejecución ni suficiencia de trayectorias a más de un paso.

## Relación con TGCV

Aporta evidencia estructural empírica acotada para distinguir accesibilidad y futuros potenciales.

## Referencias científicas

Registros de investigación TGCV; correspondencia exacta en expediente interno. Enlaces públicos pendientes de admisión.
