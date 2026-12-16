# Planificación y espacios de transformación

Candidato editorial v0.3 — no publicado.

## Pregunta

¿Aporta una representación explícita de la accesibilidad información distinta del modelo convencional?

## Contexto

En VisitAll, un agente debe recorrer posiciones conectadas de una cuadrícula. La evaluación no busca resolver toda la tarea, sino examinar exhaustivamente las alternativas de los dos primeros pasos.

Problema de planificación VisitAll, cuadrícula de cinco por cinco, árbol exhaustivo de profundidad dos.

![Árbol exhaustivo: cuatro alternativas iniciales y dieciséis nodos de segundo nivel.](figures/visitall-tree.es.light.svg)

*Árbol exhaustivo: cuatro alternativas iniciales y dieciséis nodos de segundo nivel.* ([Tema oscuro](figures/visitall-tree.es.dark.svg))

## Hallazgo principal

No se demostró ganancia representacional diferenciada.

## Diseño

Comparación de dos registros independientes sobre la misma instancia congelada.

![Las veinte transiciones evaluadas presentan cambios de accesibilidad.](figures/visitall-change.es.light.svg)

*Las veinte transiciones evaluadas presentan cambios de accesibilidad.* ([Tema oscuro](figures/visitall-change.es.dark.svg))

## Resultados

El conjunto de acciones aplicables del modelo convencional permite reconstruir exactamente la accesibilidad. El resultado negativo delimita dónde una representación explícita no añade información independiente.

Cuatro alternativas iniciales, 16 nodos de segundo nivel y 20 transiciones con cambios de accesibilidad. Cero discrepancias respecto a la reconstrucción convencional.

![No se demuestra ganancia representacional frente al modelo convencional.](figures/visitall-baseline.es.light.svg)

*No se demuestra ganancia representacional frente al modelo convencional.* ([Tema oscuro](figures/visitall-baseline.es.dark.svg))

## Comprobaciones

La comparación independiente coincide en número de nodos y accesibilidad inicial.

## Límites y preguntas abiertas

La accesibilidad depende determinísticamente del estado y conectividad; no se puede contrastar el mismo estado con distinta accesibilidad.

## Relación con TGCV

Instrumentación metodológica acotada y resultado negativo para la hipótesis de ganancia representacional; sin inferencia sobre valor.

## Referencias científicas

Registro científico de referencia: TR131_VISITALL_DYNAMIC_SPACE_SCIENTIFIC_EVALUATION_AUDIT_001. Referencia pública pendiente de admisión.
