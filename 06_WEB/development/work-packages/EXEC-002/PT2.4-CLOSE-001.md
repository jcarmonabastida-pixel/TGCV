# PT2.4-CLOSE-001 · Aceptación y cierre de Libro Parte I

**Fecha:** 2026-12-18. **Dirección:** «Sí, formalizar el cierre de PT1.5, PT2.4 y también de PT4.3».

**Referencia técnica aceptada:** rama `web/integration-current-001`, [38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5](https://github.com/jcarmonabastida-pixel/TGCV/commit/38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5); [run 50330858546](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50330858546), 1.512 PASS, 0 FAIL, 48 omisiones previstas. Dirección había confirmado las siete comprobaciones humanas del [acta INC-WEB-INTEGRATION-001](INC-WEB-INTEGRATION-001/README.md). Las pruebas específicas indicadas abajo se incluyen en ese total; no se suman de nuevo.

**Dictamen:** Aceptación del alcance de previsualización aislada, con reservas de alcance y publicación; paquete cerrado.

- Se acepta la materialización bilingüe de Parte I y las decisiones BE-01–BE-12, sobre la fuente editorial admitida [5861c6e4f302f49efa07b39ab5acf3c3c5cffc1f](https://github.com/jcarmonabastida-pixel/TGCV/commit/5861c6e4f302f49efa07b39ab5acf3c3c5cffc1f): 12 rutas por idioma, seis capítulos, síntesis, glosario de 43 entradas y 35 referencias por idioma, navegación, presentación matemática, tablas, ilustraciones y controles didácticos. Se preserva la revisión de 11 pares de ilustraciones del capítulo 1 y experiencia ES/EN.
- 90 E2E y 36 comprobaciones automatizadas de accesibilidad PASS (30 + 12 por navegador); 23 pruebas book-sync dentro del resultado integral. Generación determinista en `mode=book`; contenido no promovido al build ordinario.
- Normativa: [Book Experience](../../../TGCV_WEB_BOOK_EXPERIENCE_v0.1.md) y acta de integración. El Libro conserva su rama y autoridad editorial.
- Reserva: ninguna promoción de Parte I al build ordinario ni publicación se autoriza por este cierre. Partes II/III y futuros recursos interactivos de aprendizaje quedan fuera del corte; no se certifica su existencia ni aceptación. La validación automatizada no equivale a certificación integral WCAG.

**TRACK:** Pendiente de aceptación → Aceptado y cerrado; aceptado con reservas. Mantener la puerta de promoción/publicación como decisión independiente. Sin cambio del candidato técnico.
