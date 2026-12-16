# Representación común entre dominios sintéticos

Candidato editorial v0.3 — no publicado.

## Pregunta

¿Puede aplicarse un mismo contrato analítico a dominios heterogéneos?

## Contexto

Los tres casos son construcciones sintéticas: orquestación mediante reglas, agentes con permisos de acceso y recursos sujetos a restricciones de capacidad. No son despliegues industriales.

Demostrador sintético de orquestación técnica, agentes y permisos, recursos y restricciones.

![Tres dominios sintéticos del demostrador.](figures/tstc-domains.es.light.svg)

*Tres dominios sintéticos del demostrador.* ([Tema oscuro](figures/tstc-domains.es.dark.svg))

## Hallazgo principal

El contrato común se instancia en tres dominios; las tres comparaciones muestran equivalencia representacional.

## Diseño

Representación congelada de estado, contexto, candidatos, accesibilidad, intervención y trayectoria acotada.

![Contrato común de representación analítica.](figures/tstc-contract.es.light.svg)

*Contrato común de representación analítica.* ([Tema oscuro](figures/tstc-contract.es.dark.svg))

## Resultados

La pérdida de confianza cierra una opción de despliegue; la revocación de permisos cierra operaciones sobre un repositorio; la reducción de capacidad cierra dos operaciones de activación. Los tres controles negativos conservan el conjunto accesible pese a cambios de estado o contexto. Equivalencia representacional significa que el modelo convencional reconstruye los mismos conjuntos factibles bajo las reglas congeladas, no superioridad.

Se documentan cambios de accesibilidad y propagación explícita por reglas sintéticas.

![Equivalencia representacional en los tres dominios, no superioridad.](figures/tstc-equivalence.es.light.svg)

*Equivalencia representacional en los tres dominios, no superioridad.* ([Tema oscuro](figures/tstc-equivalence.es.dark.svg))

## Comprobaciones

El registro científico documenta controles negativos y metadatos reproducibles.

## Límites y preguntas abiertas

No acredita causalidad empírica, superioridad, generalidad real ni utilidad industrial.

## Relación con TGCV

Aplicabilidad metodológica transversal acotada, sin elevar el nivel de las afirmaciones científicas.

## Referencias científicas

Registro científico de referencia: TGCV_APPLICATION_FIT_WP2_TSTC_EVIDENCE_TO_CLAIM_PROPAGATION_001. Referencia pública pendiente de admisión.
