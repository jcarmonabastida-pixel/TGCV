# PT0 — Expediente integrado de aceptación global

**2026-12-11 · Dictamen: APTO con reservas controladas. Estado: CERRADO por decisión expresa de Dirección.**

## Evidencias y condiciones

| Condición | Resultado | Fuente |
|---|---|---|
| Infraestructura Cloud-first, Astro/Starlight, calidad y navegadores | PASS técnico | [PT0-TRANS-05](PT0-TRANS-05-ACCEPTANCE-DOSSIER.md) |
| Custodia de evidencias | PASS | [Acta de custodia](PT0-TRANS-05-CUSTODY-RECEIPT.md) |
| Planificación y Work–Codex | Cerrado con reservas | [Acta de Dirección PT0-TRANS-06](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/00_GOVERNANCE/decisions/PT0-TRANS-06_ACTA_DE_CIERRE.md) |
| Backup Git LB0 | Cerrado; custodia privada y copia local | [Acta PT0-TRANS-07](PT0-TRANS-07-ACTA-DE-CIERRE.md) |

Run 48833531571, intento 1, candidato 8f7ced8950c7d56b567f3ddc253e2acece273ddc: 330 E2E, 51 accesibilidad, cero fallos/inestables y 42 omisiones justificadas. No certifica WCAG ni funcionalidades futuras. Revisión documental basada en expedientes y actas, no repetición de pruebas.

## Reservas y controles de continuidad

- PT1.1: resolver y verificar aria-prohibited-attr (incomplete/serious) del selector de idioma antes de aceptar PT1.1.
- Coordinación: Work con relevo humano; piloto real para capacidades no acreditadas de concurrencia de sesiones, transferencia y persistencia automática. Corrector autónomo congelado; R03/J04 no bloquean arquitectura B. E2E en Actions autorizadas.
- Planificación: D01–D06 en versión operativa derivada, descontar trabajo completado, calibrar capacidad, festivos y esperas antes de fijar fechas. CPM 41 días y nivelación 57 días con tres líneas son estimaciones, no compromisos. Learning provisional.
- LB0: respaldo Git íntegro según restauraciones reportadas; metadatos externos parciales; release vacío sustituido por custodia privada. Copia local confirmada por Dirección.

## Puerta de Dirección

Dirección acepta y cierra PT0 y F0 con las reservas anteriores. No se autoriza por ello implementación, main, nuevos workflows, API de pago ni publicación. Tras aceptación, preparar y autorizar separadamente F1, F3 y F4 etapa 1, con dependencias F2 y F4 etapa 2 según Plan Maestro. Mantener GitHub como fuente de verdad. No repetir pruebas ni backup para esta puerta sin nueva incidencia.



### Aceptación global · 2026-12-11

PT0 y F0: CERRADOS por Dirección con reservas controladas. [Acta de cierre global](PT0-FINAL-CLOSURE.md). No se autoriza todavía la implementación ni nuevos despachos.
