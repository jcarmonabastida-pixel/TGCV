# R2-FID-008 — Resolución de Q28 Firefox

Base técnica: df9bb2a4efaa87e5c884ef22c2654289a1108511.

- Playwright 1.65.2 / Firefox 1572: SIGSEGV durante axe.analyze().
- Reproducción en WSL: 6/6 fallos headless y 1/1 headed.
- Incidencia relacionada: https://github.com/microsoft/playwright/issues/44135
- Playwright 1.66.1 / Firefox 1589: 6/6 PASS en WSL.
- Sin cambios funcionales ni reducción de criterios Q28.
- Actualización aislada del instrumental QA.
- Validación alojada pendiente al depositar el correctivo.

## Evidencia local
  ✓  1 [firefox-desktop] › tests/a11y/pt4-demonstrator.spec.ts:9:3 › Q28 · keyboard, live feedback and axe in es (16.9s)
  ✓  2 [firefox-desktop] › tests/a11y/pt4-demonstrator.spec.ts:9:3 › Q28 · keyboard, live feedback and axe in en (7.9s)
  ✓  3 [firefox-tablet] › tests/a11y/pt4-demonstrator.spec.ts:9:3 › Q28 · keyboard, live feedback and axe in es (9.7s)
  ✓  4 [firefox-tablet] › tests/a11y/pt4-demonstrator.spec.ts:9:3 › Q28 · keyboard, live feedback and axe in en (5.1s)
  ✓  5 [firefox-mobile] › tests/a11y/pt4-demonstrator.spec.ts:9:3 › Q28 · keyboard, live feedback and axe in es (8.0s)
  ✓  6 [firefox-mobile] › tests/a11y/pt4-demonstrator.spec.ts:9:3 › Q28 · keyboard, live feedback and axe in en (6.7s)
  6 passed (1.8m)
