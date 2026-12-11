# PT0-TRANS-05 — Expediente de aceptación de F0

**Preparado para decisión de Dirección · 11 de diciembre de 2026.** La validación técnica y la custodia están acreditadas. PT0 **no se declara aceptado** por la preparación de este expediente.

## 1. Propósito y resultado

F0 debía establecer una arquitectura web reproducible, fuentes y responsabilidades claras, instrucciones de desarrollo, una línea base de calidad, pruebas de navegador y un relevo humano de resultados. La arquitectura aprobada es Codex Cloud para ingeniería, GitHub como fuente de verdad y GitHub Actions para E2E/responsive/accesibilidad. El corrector autónomo experimental se conserva detenido y no es una dependencia de F1.

El [run 48833531571, intento 1](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48833531571/attempts/1) verificó el candidato exacto `8f7ced8950c7d56b567f3ddc253e2acece273ddc` y concluyó con **330 E2E y 51 pruebas de accesibilidad superadas**, cero fallos, cero inestables y 42 omisiones justificadas. Su [acta de custodia](PT0-TRANS-05-CUSTODY-RECEIPT.md) documenta la conservación inmutable de los dos originales en TGCV-Evidence. La ejecución no valida prestaciones que aún no existen ni certifica WCAG 2.2 AA.

## 2. Coherencia documental

Se realizó una lectura de los catorce documentos e instrucciones de trabajo vigentes y se reconciliaron los hechos nuevos con los maestros afectados, sin agregar crónicas administrativas a su cuerpo principal.

| Documentos revisados | Conclusión operativa |
|---|---|
| Plan Maestro y Work Packages | F0 y dependencias; F1/F3/F4 etapa 1 concurrentes con permisos propios; F4 etapa 2 tras Parte I aceptada |
| Development Progress y Decision Register | Estado de PT0, decisiones vigentes, corrección autónoma congelada, autorización de cada ejecución |
| Codex Workflow e Initial Prompt | Ciclo humano de realimentación; reconocimiento F1 de solo lectura y condicionado a autorización |
| Technical Baseline y Acceptance Criteria | Runner, cobertura y límites; controles de accesibilidad manual y puertas separadas |
| Evidence Artifact Register | Procedencia, resultado, hashes y custodia permanente |
| Authorized Source Map, Source Inventory, Local Sources Configuration Guide | Autoridades editoriales/científicas, inventario de activos y recuperación auxiliar delimitada |
| AGENTS.md raíz y web/AGENTS.md | Restricciones de Git, aislamiento, fidelidad científica, pruebas, autorizaciones y control de cambios |

Las instrucciones para Codex mantienen una única arquitectura vigente y no ordenan activar el corrector autónomo. Los documentos técnicos contienen los contratos de pruebas, custodia, Learning y continuidad. El inventario y los enlaces canónicos no deben confundirse con permisos de copiar datos privados. Esta revisión acredita concordancia **operativa de F0**; no supone una nueva auditoría semántica línea a línea de todas las decisiones históricas archivadas, que mantienen sus referencias Git.

## 3. Observación abierta y propuesta

Los quince informes de axe registran cero violaciones confirmadas, pero un resultado `incomplete` de impacto `serious` en la regla `aria-prohibited-attr` sobre el selector de idioma de Home. No se debe convertir esa salida en una declaración de plena accesibilidad. La propuesta es **incorporar una corrección identificable y obligatoria en PT1.1**, validarla en los navegadores y tamaños previstos y exigir su cierre antes de aceptar PT1.1. Esto precisa aprobación expresa de Dirección como excepción acotada a la puerta de infraestructura de PT0; no es una renuncia a WCAG 2.2 AA ni a la aceptación posterior de F5.

## 4. Dictamen y puertas siguientes

**Dictamen para Dirección: técnicamente apto para aceptar PT0 con una excepción de accesibilidad expresamente controlada.** La custodia permanente es PASS. La observación ARIA permanece abierta. El circuito C (R03/J04) no bloquea la arquitectura B. No hay un motivo técnico acreditado para repetir la validación del runner.

La aceptación final de PT0 y la autorización del diagnóstico inicial de F1 son decisiones separadas. Tampoco se autoriza de forma tácita implementación, escritura en `main`, nuevos despachos, API de pago ni publicación. Después de la aceptación podrán prepararse los paquetes de F1, F3 y F4 etapa 1 conforme a la planificación concurrente y a sus autorizaciones.

El [informe independiente](PT0-TRANS-05-INDEPENDENT-REVIEW.md) conserva el estado anterior al depósito y el [acta de custodia](PT0-TRANS-05-CUSTODY-RECEIPT.md) acredita su resolución posterior. La petición de decisión pendiente a Dirección comprende aceptar PT0 y resolver explícitamente el tratamiento de la advertencia ARIA.


### Reconciliación posterior · 2026-12-11

PT0-TRANS-06 cerrado con reservas operativas conforme al [acta de Dirección](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/00_GOVERNANCE/decisions/PT0-TRANS-06_ACTA_DE_CIERRE.md); PT0-TRANS-07 cerrado conforme a su acta en `06_WEB/development/work-packages/PT0/PT0-TRANS-07-ACTA-DE-CIERRE.md`. Las condiciones históricas de cierre de ambos paquetes han sido satisfechas a efectos de recepción. Reservas de planificación: actualizar D01–D06 en versión operativa derivada, descontar esfuerzo completado y calibrar capacidades, festivos y esperas antes de fijar fechas. La observación ARIA se traslada obligatoriamente a PT1.1 por decisión ya aprobada. PT0 sigue abierto hasta aceptación global expresa; no se autoriza implementación ni nuevos despachos.
