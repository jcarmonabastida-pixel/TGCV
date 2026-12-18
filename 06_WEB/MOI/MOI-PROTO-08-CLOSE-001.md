# MOI-PROTO-08 · Cierre funcional con reservas

El 18 de diciembre de 2026 Dirección acepta funcionalmente MOI-PROTOTYPE-001 y autoriza el cierre de PROTO-08 con las cinco reservas del dictamen. Candidato [f81c125c1268813c1bddc37675ff15a5fb209042](https://github.com/jcarmonabastida-pixel/TGCV/commit/f81c125c1268813c1bddc37675ff15a5fb209042) en `web/moi-prototype-001`. Árbol web `153c94647a244b281339738edfa9b68818d83c0f`.

## Alcance aceptado

[PROTO-07](MOI-PROTO-07-RESULT.md) recoge las cinco comprobaciones humanas. [COR-002](MOI-PROTO-08-COR-002.md) y [PREFLIGHT-002](MOI-PROTO-08-PREFLIGHT-002.md) fijan la geometría y la procedencia. La [ejecución 50184050758](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50184050758) superó 90 E2E y 36 de accesibilidad en nueve combinaciones de motor y dispositivo. Astro check sin errores y Vitest 29/29. Véanse [resultados](MOI-PROTO-08-RESULT-001.md), [reconciliación](MOI-PROTO-08-RECON-001.md) y [auditoría de informes](MOI-PROTO-08-EVIDENCE-001.md).

La aceptación comprende la experiencia bilingüe en Home y Starlight. Se mantienen abiertas la aprobación editorial de las clasificaciones y la ampliación del catálogo. Las 83 relaciones propuestas incluyen 16 caracterizaciones. Las otras 67 permanecen sin caracterizar. La integración definitiva, publicación y actualización de TRACK quedan fuera de esta decisión.

## Reservas y comprobaciones para resolverlas

| Reserva | Evidencia pendiente |
|---|---|
| Calidad estática | Reconciliar los 84 errores ESLint, incluidos 12 en cuatro archivos nuevos MOI, y los 93 archivos señalados por Prettier. Registrar los controles tras el correctivo transversal. |
| Dependencias | Clasificar las 4 alertas bajas y 6 moderadas por dependencia y exposición. Documentar resolución o riesgo aceptado. |
| Contraste | Verificar sobre las capturas la interferencia de trazos SVG con textos centrales y botones en ambos temas. Axe no detectó infracciones pero dejó contraste incompleto. |
| Custodia | Depositar los seis ZIP privados en TGCV-Evidence y verificar recuperación frente a las huellas de EVIDENCE-001. |
| Validación global | Reconciliar por separado los 99 fallos ajenos al MOI del ensayo completo en sus versiones vigentes. No se presupone su origen. |

El cierre funcional conserva estas reservas y los resultados históricos. No certifica conformidad WCAG ni validación global de la web.
