# INC-WEB-INTEGRATION-001 · Acta de aceptación y cierre

**Fecha:** 2026-12-18. **Dictamen:** PASS técnico; favorable humano 7/7; incidencia aceptada y cerrada por Dirección.

> Confirmo las siete comprobaciones humanas de INC-WEB-INTEGRATION-001. Autorizo la consolidación documental y el cierre de la incidencia.

## Identidad de la referencia aceptada

- Rama técnica de continuidad: `web/integration-current-001`.
- [Candidato exacto](https://github.com/jcarmonabastida-pixel/TGCV/commit/38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5): `38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5`.
- Árbol Git `web/`: `a290f4e3b9b9355062404a54b27dc7f6d1b7b7de`.
- Base actualizada MOI: [b34891fcf](https://github.com/jcarmonabastida-pixel/TGCV/commit/b34891fcf06b29f32d3cc5ca3718ad8fdde203bc), comprobada como antecesor del candidato (12 commits por delante, 0 por detrás); coincide con la cabecera de `web/moi-prototype-001` consultada al cierre.
- Incorporación selectiva de Experimenta sobre esa base: [f2a44ed7](https://github.com/jcarmonabastida-pixel/TGCV/commit/f2a44ed746b654aca803fa5ee9c31c4bc5d6e3c0). El Hero incorporado coincide con el blob original custodiado `9185572a1c895de26cc7482c2f1c13e39bec41f0`.
- Fuente editorial del Libro admitida: `5861c6e4f302f49efa07b39ab5acf3c3c5cffc1f`. No se modifica la rama editorial.

La regresión se originó al utilizar una rama de integración obsoleta al montar Experimenta. La integración vigente conserva MOI, Playground desplegable, páginas principales y correctivos acumulados de Starlight. Esta referencia sustituye la antigua como punto de partida técnico para nuevos trabajos web acumulativos; los documentos canónicos de cada dominio mantienen su autoridad, así como los registros históricos y las reservas no verificadas.

## Evidencia técnica definitiva

[GitHub Actions 50330858546, intento 1](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50330858546), modalidad `book`, rama y SHA exactos, ejecución completada con success. Node 22.23.5, npm 10.9.9, lockfile congelado. La previsualización aislada se generó y validó sobre ese SHA en los tres jobs. Resultados recuperados de los logs:

| Control | Chromium | Firefox | WebKit | Total PASS |
|---|---:|---:|---:|---:|
| E2E | 363 | 363 | 363 | 1.089 |
| Accesibilidad | 83 | 83 | 83 | 249 |
| Vitest | 29 | — | — | 29 |
| Contratos MOI | 122 | — | — | 122 |
| Book-sync | 23 | — | — | 23 |
| Total | 620 | 446 | 446 | 1.512 |

0 fallos; 45 omisiones E2E y 3 de accesibilidad previstas (16 por motor). Jobs: Chromium [155257856731](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50330858546/job/155257856731), Firefox [155257856653](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50330858546/job/155257856653), WebKit [155257855869](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50330858546/job/155257855869). Tres viewports (1440×900, 768×1024, 390×844) y suites bilingües. No equivale a certificación WCAG completa ni acredita dispositivos físicos o lectores de pantalla no ensayados. Conservación de evidencias del run (artefactos de generación, informes E2E y accesibilidad por motor; retención temporal de Actions); este acta preserva identificadores y resultados, no afirma custodia independiente de ZIP binarios.

## Correctivos y no regresión

- Integración sobre la base MOI acumulativa; armonización de pruebas Home, navegación, teclado, Investiga y MOI con las páginas reales.
- QA `mode=book`: generación determinista desde la revisión editorial admitida, manifiesto y validación PASS con STOP deliberado de staging (sin promoción), preview aislada comprobada, todas las suites acumulativas y las específicas del Libro.
- [BOOK-COR-001](https://github.com/jcarmonabastida-pixel/TGCV/blob/38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5/web/tests/INC-WEB-INTEGRATION-001-BOOK-COR-001.md): mantener el registro bibliográfico interno como texto, 35 referencias por idioma con anclas estables; buscar entradas editoriales completas, 43 conceptos por idioma; tablas con desplazamiento horizontal accesibles por teclado.
- [BOOK-COR-002](https://github.com/jcarmonabastida-pixel/TGCV/blob/38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5/web/tests/INC-WEB-INTEGRATION-001-BOOK-COR-002.md): verificar individualmente las 12 rutas por idioma y enlaces/anclas reales; preservar toda la cobertura, y área pulsable mínima de 26 × 26 CSS px del selector de idioma en Starlight móvil, manteniendo el umbral de prueba de 24 px.
- Antecedentes: runs [50322087742](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50322087742) y [50327207314](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50327207314) FAIL, conservados como historial; no atribuir su resultado a la referencia final.

## Revisión humana confirmada por Dirección

1. Home: MOI integrado y Playground desplegable.
2. Explora, Investiga y Aprende: conservación de correctivos aprobados.
3. Experimenta: Hero, estructura, espacio protagonista reservado al Demostrador.
4. Starlight: navegación, buscador, ilustraciones, tablas y fórmulas.
5. Libro: portada, índice, seis capítulos Parte I, glosario y referencias.
6. Libro: ilustraciones, ampliación y soluciones razonadas.
7. Coherencia ES/EN, temas claro y oscuro, escritorio y móvil.

Aceptación comunicada por Dirección, no inspección humana independiente del agente. No se presume la recuperación independiente del ZIP ni se afirma un cotejo local de manifiestos no aportado como log.

## Regla de continuidad

Leer primero este acta y verificar SHA y ascendencia antes de integrar un WP. Partir de la referencia acumulativa vigente o derivado expresamente autorizado que la conserve; no reintegrar sobre ramas obsoletas ni sobrescribir por bloques páginas/estilos compartidos. Revisar diffs y conflictos, preservar decisiones de diseño/copy, comprobar Hero, MOI, Playground y corpus Starlight. Ejecutar validación integral `mode=book` cuando se afecte a la web acumulativa y al Libro; distinguir archivos generados solo en preview de los versionados en el candidato. Los resultados previos no se transfieren automáticamente a otro SHA. Todo cambio de contenido canónico y nueva integración se tramita según su ámbito.

## Efectos administrativos y límites

- Incidencia transversal cerrada, sin crear WP.
- PT1.5: contenedor bilingüe implementado, integrado y revisado dentro del candidato. Pendiente acta formal del paquete. PT4.10 (montaje real) y PT4.11 (guía y aceptación funcional) conservan sus estados; el CTA de guía no tiene destino simulado.
- PT2.4: revisión humana favorable y QA de la Parte I en previsualización aislada; pendiente acta formal de paquete y decisión de promoción, no se presenta la generación aislada como contenido publicado. Partes II y III siguen en preparación.
- Conforme a DEC-WEB-TRACK-007, reflejar los hitos acreditados de PT1.5 y PT2.4 como **Pendiente de aceptación**, no cerrar paquetes por el cierre de una incidencia. Conservar estados y reservas de los restantes 44 WP.
- MOI-INT-009 conserva el cierre previamente aprobado; la evidencia acumulativa presente no se identifica retroactivamente con el SHA exacto de INT-008.
- No se autoriza main, despliegue, publicación, modificación de fuente editorial, ni nuevo gasto Codex. El SHA técnico aceptado permanece inalterado; documentos y TRACK se versionan por separado en `strategy/tgcv-web-master`.

## Recepción y sincronización TRACK · 2026-12-18

**PASS.** Respaldo documental [4cfdd85b42cb](https://github.com/jcarmonabastida-pixel/TGCV/commit/4cfdd85b42cb9063ce690a61e47c56381f67ef0d); corte TRACK [5f4b7a9c087e](https://github.com/jcarmonabastida-pixel/TGCV/commit/5f4b7a9c087ef48eac755bb2c7c56b9a68a0eb6d). Los cuatro productos se regeneraron mediante `track.py apply/check`, se recuperaron independientemente desde GitHub y se comprobó su identidad binaria. 46 WP, 154 registros (152 previos preservados íntegramente); transición exclusiva de PT1.5 y PT2.4 de Pendiente a Pendiente de aceptación. 27 aceptados, 3 pendientes de aceptación, 13 pendientes, 3 autorizados, cero en ejecución, QA y bloqueados. Visor público en vivo actualizado a ese SHA a las 17:38:09 de Madrid, 154 resultados en Histórico y descarga con indicador «Huella verificada · 5f4b7a9c». Sin alteración del visor ni de su mecanismo de publicación.

| Archivo | SHA-256 |
|---|---|
| WP-HISTORY.csv | `44a789d0e8278d33804c7f0bc84eb6e65d0c36601653360828cd783b16125216` |
| WP-STATUS.csv | `b3a4b48a016cbba618dcc57ac0a122103a1d592e84a9b525173284a82b7a59d6` |
| TGCV-WEB-TRACK-001.xlsx | `3e3bc7f0802b01cf9a353595fe8ed06daa655fc3e13a7f8bd86f8080347ae6e0` |
| TRACK-VIEW.json | `c31e88d22897371995e9f4bf3e89043d3a9c34b5dd9d8c401e855eef6387d021` |

La sincronización y comprobación completan el cierre de la operación administrativa. El SHA del visor corresponde al corte del JSON y no al commit posterior de recepción, que no modifica TRACK.

## Cierres formales derivados · 2026-12-18

Dirección autoriza los cierres [PT1.5](../PT1.5-CLOSE-001.md), [PT2.4](../PT2.4-CLOSE-001.md) y [PT4.3](../PT4.3-CLOSE-001.md). Los estados pendientes de aceptación de esos WP quedan superados en el alcance de sus actas. PT2.4 se cierra sin promoción; PT4.3 mantiene A8/A9/A10/A13 como reservas. El candidato aceptado y los resultados de esta incidencia se conservan intactos.

