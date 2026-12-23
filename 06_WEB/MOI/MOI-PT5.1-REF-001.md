# MOI-PT5.1-REF-001 · Refinamiento contextual del MOI

Fecha: 2026-12-23. Dirección, durante recepción final de PT5.1, solicita revisión de las 16 oportunidades y la matriz de correspondencias; aprueba la propuesta de conservar las existentes, contextualizar y añadir cinco relaciones («Me parece acertado tu planteamiento y propuesta»). Sin nueva WP ni reapertura del acta histórica [MOI-INT-009](MOI-INT-009.md).

Base técnica: a66bba958ac354f17e61e32a521d91b535b9dd39. Candidato: [a20bfa289cfd72f15a2a99340a3aecbd71f4cb5b](https://github.com/jcarmonabastida-pixel/TGCV/commit/a20bfa289cfd72f15a2a99340a3aecbd71f4cb5b). 7 archivos técnicos; rama `web/pt5-1-demonstrator-corrective-001`.

## Catálogo y matriz

Se revisaron las 83 justificaciones de partida, 71 se conservan y 12 se precisan; todos los IDs, parejas existentes, clasificaciones, desarrollos, activos y caracterizaciones se mantienen. Se añaden únicamente estas relaciones directas:

| Oportunidad | Ámbito | Necesidad | Aplicación |
|---|---|---|---|
| OP-12 | A1 | N2 | Si un equipo clave queda temporalmente indisponible, identifica qué decisiones y servicios perderían sus alternativas de actuación. ¿Qué autorizaciones, sustituciones o conocimientos permitirían recuperarlas? |
| OP-12 | A2 | N2 | Si falla el canal principal de un servicio, analiza qué actuaciones del usuario seguirían disponibles y cuáles podría recuperar mediante un canal alternativo que conserve el estado de la solicitud. |
| OP-16 | A4 | N6 | Tras introducir un sistema de IA, compara los resultados para usuarios y equipos con los criterios previstos. ¿Qué errores, revisiones o efectos inesperados deberían orientar el siguiente cambio para mejorar el servicio? |
| OP-14 | A5 | N6 | Compara invertir en formar al personal, integrar datos o ampliar instalaciones. ¿Qué servicios nuevos o mejoras habilitaría cada capacidad, para quién y con qué costes y condiciones de realización? |
| OP-05 | A5 | N5 | Si se dispone de presupuesto para transformar un proceso productivo, compara intervenciones como una línea flexible o un entorno de prototipado. ¿Qué productos o experimentos antes inviables permitiría cada una y qué requisitos quedarían pendientes? |

Justificaciones revisadas: OP-14/A4/N6, OP-13/A4/N6, OP-13/A2/N6, OP-14/A1/N6, OP-07/A1/N6, OP-07/A2/N6, OP-07/A5/N6, OP-05/A5/N6, OP-14/A5/N3, OP-02/A2/N3, OP-01/A3/N3, OP-11/A1/N3. OP-14/A4/N6 sigue complementaria y no significa que la IA recomiende inversiones ni que invertir cree valor necesariamente. El lenguaje es prospectivo, no evidencia de eficacia. El catálogo no se declara exhaustivo ni se equilibran artificialmente las celdas.

| Magnitud | Antes | Después |
|---|---:|---:|
| Oportunidades | 16 | 16 |
| Contextos ámbito × necesidad | 30 | 30 |
| Correspondencias | 83 | 88 |
| Directas | 59 | 64 |
| Complementarias | 24 | 24 |
| Caracterizadas | 16 | 16 |
| Sin caracterizar | 67 | 72 |

Fuentes vigentes: [catálogo v0.2.2](MOI-CATALOG-DATA-v0.2.2.json) y [aprobación editorial v1.1](MOI-EDITORIAL-APPROVED-v1.1.json); idénticas a los dos ficheros internos del candidato. Se mantiene la procedencia histórica `sourceCommit` y `decisionCommit` de la base; la aprobación de esta revisión corresponde a esta acta. La proyección pública se reproduce mediante `prepare-moi-public.mjs`, con whitelist sin datos técnicos. No alterar v0.2.1 histórico.

## Experiencia

Home: con selección completa, cada tarjeta muestra justificación del contexto y relación directa/complementaria. El acordeón mantiene problema, perspectiva TGCV y contribución general. Starlight: misma presentación con ambos filtros; sin filtros completos, descripción general y contextos; profundidad y caracterización siguen disponibles. No se duplican justificaciones en el detalle al tener ambos filtros. Conservar navegación bilingüe, URL, diseño de constelación, recarga y retorno.

## Evidencia y recepción

Proyección exacta PASS; 123/123 contratos Node PASS, incluidos 30 contextos × 2 idiomas, unicidad, ausencia de caracterización heredada y concordancia editorial. 120 renderizados aislados con DOM mínimo (352 fichas) PASS; no constituye prueba en navegador. E2E Playwright nuevo ES/EN sobre las 30 combinaciones preparado, sin ejecución. Compilación y revisión visual aún pendientes. No se lanzan runs ni se promociona integración/main. Revisión dentro de PT5.1, sin reabrir cierre MOI ni alterar TRACK.
