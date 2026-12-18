# DEC-WEB-CONTINUITY-001 · Orden de ejecución restante
Fecha: 2026-12-18. Dirección: «De acuerdo con el orden de ejecución que propones».

## Referencias
- Candidato acumulativo aceptado: [38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5](https://github.com/jcarmonabastida-pixel/TGCV/commit/38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5), rama `web/integration-current-001`.
- TRACK verificado: [5160da7dc830560e9cc58991aa38f4d32e2764e2](https://github.com/jcarmonabastida-pixel/TGCV/commit/5160da7dc830560e9cc58991aa38f4d32e2764e2), 46 WP, 157 registros, 30 aceptados y cerrados, 3 autorizados, 13 pendientes.

## Secuencia aprobada
1. Completar web principal: evaluar correctivo CTA hacia Experimenta, PT1.6 Conecta ES/EN, PT2.5 guía de contribución y PT2.6 corpus legal y mapa de enlaces.
2. Reconciliar SP2-IE.1 a SP2-IE.5 con las evidencias de PT2.4 y determinar qué cierres corresponden sin repetir trabajo realizado. Parte I aceptada en previsualización aislada, no promovida; SP2-IE.5 capacidad permanente.
3. Experiencias interactivas: especificar y autorizar exploradores de aprendizaje (F4 etapa 2, todavía sin nuevos WP aprobados); desarrollar e integrar el Demostrador TGCV mediante PT4.7, PT4.9 y PT4.10 previamente autorizados, respetando admisión y disponibilidad. Ambas líneas pueden avanzar con independencia cuando sus dependencias estén satisfechas.
4. Guía definitiva y aceptación del Demostrador (PT4.11/PT2.7), informes PT1.7 y PT2.8, validación y aceptación final PT5.1. Los informes pueden prepararse antes cuando sus requisitos estén satisfechos. Preservar decisión independiente de promoción del Libro y publicación, y reservas PT1.1/PT4.3 y científicas vigentes.

Esta decisión ordena el trabajo; no cambia estados, WBS, reservas ni autoriza automáticamente paquetes nuevos, publicación, producción o main. No implica gasto adicional.

## Evaluación inicial del correctivo CTA
Inspección estática de las páginas y textos ES/EN del candidato aceptado. La navegación global ya tiene Experimenta activa. No hace falta introducir secciones ni CTAs adicionales.

| Página | Hallazgo | Propuesta a confirmar |
|---|---|---|
| Home | Hero `destination('demo')` y tarjeta de Descubre TGCV `destination('experiment')` enlazan a Experimenta ES/EN. El copy de la tarjeta alude a demostradores, laboratorios y aplicaciones (alcance histórico). | Conservar ambos enlaces existentes. Ajustar copy para reflejar el Demostrador Integrado y evitar prometer funcionalidad no montada: Hero «Conoce el demostrador» / «Get to know the demonstrator»; tarjeta «Descubre cómo explorar transformaciones y evaluar alternativas con el Demostrador Integrado TGCV.» / «Discover how to explore transformations and assess alternatives with the TGCV Integrated Demonstrator.»; CTA «Conoce el demostrador» / «Get to know the demonstrator». |
| Explora | CTA final `t.experiment` es un span deshabilitado. CTA de la ilustración `t.demo` también deshabilitado, pero describe el Playground de Home. | Activar CTA final a `experimentRoutes[lang]`, sin cambiar texto. Como correctivo separado en la misma revisión de enlaces, valorar enlazar la ilustración al Playground de Home localizado (`/#playground` o `/en/#playground`). No redirigirla a Experimenta. |
| Investiga | Tarjeta Experimenta presenta invitación no enlazada; ya existe texto «Ver experiencias →» / «View experiences →». | Activar enlace localizado a Experimenta conservando tarjeta y texto. |
| Aprende | Tarjeta Experimenta presenta span `t.links[1]`, no enlace. | Activar enlace localizado a Experimenta conservando tarjeta y texto. |

Destino ES `/experimenta/`; EN `/en/experiment/`. Conservar etiqueta, color, flecha, comportamiento de foco y estilo canónico de las páginas. No simular demostrador funcional ni guía no disponible. Conecta y lecturas no se activarán mediante este correctivo. Validar enlaces reales, teclado, paridad ES/EN, aspecto y regresión acumulativa antes de aceptación; actualizar Experience/Copy para cambios textuales aprobados. No se han modificado las páginas: la propuesta de ajustes específicos está pendiente de conformidad de Dirección.

## Conformidad y enmienda de etiquetas

Dirección acepta la propuesta con puntualización de las llamadas de Investiga y Aprende. [DEC-WEB-CTA-EXPERIMENTA-001](DEC-WEB-CTA-EXPERIMENTA-001.md) registra el ajuste y el candidato, pendiente QA. Sustituye la referencia anterior a conservar literalmente «Ver experiencias →» / «View experiences →» en dichas tarjetas.

## Ajuste definitivo de CTA · Dirección conforme

Se sustituye la redacción provisional por imperativos «Explora el programa» y «Prueba el demostrador» en el Hero de Home, y «Experimenta con el demostrador →» en las tarjetas de Descubre TGCV, Investiga y Aprende, con equivalencia EN. El copy Home invita a trabajar con modelos y casos de uso. Explora conserva sus dos destinos. [Acta vigente](DEC-WEB-CTA-EXPERIMENTA-001.md). Este ajuste prevalece sobre la propuesta de etiquetas anterior; candidato 83e44905f52563cae8ac7c6f92c8417a3479df55, pendiente QA.
