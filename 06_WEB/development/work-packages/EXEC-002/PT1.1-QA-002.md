# PT1.1-QA-002 · Autorización de Dirección · 2026-12-12

Dirección autoriza la segunda QA de PT1.1, condicionada a la persistencia y verificación remota previa de esta decisión. El [primer run](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48913202906/attempts/1) registró 33 fallos de label-content-name-mismatch y superó aria-prohibited-attr en 33 análisis. Los originales están en TGCV-Evidence, commits 4b962b36aa99996959ced4ac3732053cc38e2c89 y 2349dc1e412b5734cc1854e103d3561c134233be.

Se permite únicamente el avance directo sin force de web/pt1-1-infra-home-bilingue desde 6556eb3c840c59171fafc543197b7c7084fce871 hasta f8373034baff83ec0c7c5e08d9e7a20a36ab940b en jcarmonabastida-pixel/TGCV. Antes de escribir, comprobar origen, ascendencia, integridad, diff limitado al selector y sus dos expectativas, controles y disparadores. Verificar SHA remoto y ausencia de actividad inesperada.

Dirección autoriza un único despacho nuevo de tgcv-web-browser-validation.yml (445678261) desde main en modo full con esa rama y SHA correctivo exacto. Verificar el checkout efectivo y comunicar el enlace del run. Matriz ES/EN en Chromium, Firefox y WebKit a 1440×900, 768×1024 y 390×844. Contrastar 531 casos, 54 exclusiones, 477 ejecutables y 51 informes axe. Revisar ambas reglas, Aprende abierto, teclado, foco, navegación, responsive y capturas comparables. Documentar desviaciones sin alterar pruebas.

Custodiar los ZIP originales y manifiestos en TGCV-Evidence conforme a su política y verificar su recuperación por commit. Si fuera necesario, aplicar el procedimiento de fragmentos binarios con Dirección. Devolver comparación con QA-001, dictamen y pendientes. Detener ante desviaciones de alcance. Sin cambios en main, integración, publicación web, despachos adicionales, TinyFish, corrector ni gastos de API. PT1.1 y WEB-01 quedan pendientes de aceptación expresa.

## Resultado técnico y paso a PT1.1-REV-001 · 2026-12-12

Dirección considera satisfactoria la QA técnica del [correctivo f8373034](https://github.com/jcarmonabastida-pixel/TGCV/commit/f8373034baff83ec0c7c5e08d9e7a20a36ab940b). El [run 48918074368, intento 1](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48918074368/attempts/1) y su [job](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48918074368/job/150450012473) concluyeron con éxito. De 531 casos, 408 E2E y 69 de accesibilidad superados, 54 exclusiones justificadas y ningún fallo. Pasaron los 33 casos que fallaron en QA-001. Los 51 informes axe, incluidos los estados abiertos de Aprende y Learn, registraron PASS para ambas reglas del selector, sin infracciones ni resultados incompletos.

Las 18 capturas completas ES/EN coinciden en RGB con QA-001 y las nueve primeras pantallas ES coinciden también con PT0. Los dos ZIP originales y el manifiesto se recuperaron íntegros del commit privado de custodia b954e230cabb4b525b27ad1546b1ec62efc8e1ee.

Dirección autoriza PT1.1-REV-001 para transferir temporalmente el ZIP de revisión original y su manifiesto a TGCV-Exchange en la rama review/pt1-1-rev-001 y comprobar la recuperación por commit. La revisión visual, editorial y manual corresponde a Dirección. El resultado técnico no certifica WCAG ni acepta PT1.1 o WEB-01. No autoriza integración, publicación, nuevas ejecuciones ni sucesores.
