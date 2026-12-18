# PT4.3-CLOSE-001 · Aceptación y cierre del Playground en Home

**Fecha:** 2026-12-18. **Dirección:** «Sí, formalizar el cierre de PT1.5, PT2.4 y también de PT4.3».

**Referencia técnica aceptada:** rama `web/integration-current-001`, [38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5](https://github.com/jcarmonabastida-pixel/TGCV/commit/38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5); [run 50330858546](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50330858546), 1.512 PASS, 0 FAIL, 48 omisiones previstas. Dirección había confirmado las siete comprobaciones humanas del [acta INC-WEB-INTEGRATION-001](INC-WEB-INTEGRATION-001/README.md). Las pruebas específicas indicadas abajo se incluyen en ese total; no se suman de nuevo.

**Dictamen:** Aceptado y cerrado con reservas explícitas A8, A9, A10 y A13. No se declara superación de estos controles humanos pendientes.

Se acepta el Playground integrado en Home, ahora desplegable, sin duplicación en Experimenta, conforme al diseño funcional y visual aprobado. 54 E2E y 18 comprobaciones automatizadas de accesibilidad PASS en el candidato acumulativo (18 + 6 por navegador).

## Evidencia anterior preservada

[DEC-WEB-PT4.3-INTEG-001-RESULTADO](DEC-WEB-PT4.3-INTEG-001-RESULTADO.md), [protocolo QA](PT4.3-QA-001.md), [protocolo humano](DEC-WEB-PT4.3-INTEG-001-HUMANA.md). El [run 49250268445](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/49250268445) corresponde al candidato histórico `412b1810be43c91d1d34dab1d7b900c5414b9862`: 567 browser PASS, 54 omisiones previstas, 72 pruebas Playground incluidas; 14 unitarias/contratos, 60 de fallo y recuperación y A11 de laboratorio (80 cargas y 120 interacciones); custodia verificada de 208 archivos. No extrapolar medición de laboratorio a INP de campo ni atribuir esas evidencias al nuevo SHA. A1–A7 y A11–A12 se conservan según alcance y dictamen técnico de dicho expediente. Los controles A3/A4 no sustituyen evaluación científica o editorial humana.

## Reservas que permanecen abiertas

| Criterio | Situación al cierre | Evidencia aún necesaria |
|---|---|---|
| A8 | Automatización favorable; comprobación humana específica incompleta | Lector de pantalla real y revisión experta WCAG. |
| A9 | Reflow y perfiles de prueba favorables; comprobación real incompleta | Zoom real al 400 % y dispositivos físicos. |
| A10 | Sin resultado específico acreditado | Evaluación de comprensión con personas. |
| A13 | Sin resultado específico acreditado | Protocolo con cinco participantes ES y cinco EN y rúbrica aprobada. |

La revisión humana global 7/7 y la autorización expresa permiten cerrar el alcance aceptado sin declarar realizados esos ensayos. Conservar reservas visibles y atenderlas antes de formular una aceptación sin reservas. Ejemplos sintéticos: posibilidad estructural no equivale a ejecución, predicción material o efecto real; abstención fuera de perfiles acreditados. No se extiende aceptación a PT4.10/PT4.11 ni a otras experiencias.

**TRACK:** Pendiente de aceptación → Aceptado y cerrado; aceptado con reservas. A8, A9, A10 y A13 continúan identificadas. No se autoriza main, producción ni modificación técnica.
