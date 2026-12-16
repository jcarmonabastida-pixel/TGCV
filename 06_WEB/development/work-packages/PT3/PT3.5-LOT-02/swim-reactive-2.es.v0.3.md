# Accesibilidad y políticas de adaptación

Candidato editorial v0.3 — no publicado.

## Pregunta

¿Puede distinguirse la accesibilidad de la política que selecciona acciones?

## Contexto

La política de adaptación selecciona acciones entre las alternativas admisibles. Comparar políticas requiere distinguir esta selección de las condiciones que hacen accesible cada acción.

Segunda variante de adaptación SWIM bajo infraestructura e inputs congelados.

![Separación analítica entre accesibilidad y selección.](figures/swim-r2-selection.es.light.svg)

*Separación analítica entre accesibilidad y selección.* ([Tema oscuro](figures/swim-r2-selection.es.dark.svg))

## Hallazgo principal

La separación analítica se conserva en los puntos inspeccionados.

## Diseño

Reconstrucción de candidatos, accesibilidad previa, selección y ejecución.

![Comparación de políticas sin equivalencia acreditada.](figures/swim-r2-policy.es.light.svg)

*Comparación de políticas sin equivalencia acreditada.* ([Tema oscuro](figures/swim-r2-policy.es.dark.svg))

## Resultados

Las coincidencias de tiempo y de algunas variables no garantizan igualdad del estado previo completo: las historias de adaptación y el orden de eventos pueden diferir. Por ello la separación analítica no demuestra invariancia de la accesibilidad ante un cambio de política.

La política puede cambiar la secuencia seleccionada. No se acreditaron pares equivalentes de estado y contexto entre variantes.

![Las coincidencias parciales no acreditan estados y contextos equivalentes.](figures/swim-r2-limit.es.light.svg)

*Las coincidencias parciales no acreditan estados y contextos equivalentes.* ([Tema oscuro](figures/swim-r2-limit.es.dark.svg))

## Comprobaciones

Se documentan controles de integridad, procedencia e identidad de candidatos.

## Límites y preguntas abiertas

La comparación entre variantes no es concluyente por diferencias de historia y orden de eventos; no demuestra independencia general.

## Relación con TGCV

Apoyo metodológico acotado a la separación entre accesibilidad y selección.

## Referencias científicas

Registro científico de referencia: TGCV_SWIM_REACTIVE2_POLICY_INDEPENDENCE_GATE_DISPOSITION_001. Referencia pública pendiente de admisión.
