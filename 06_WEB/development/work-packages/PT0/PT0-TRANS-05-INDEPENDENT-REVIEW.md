# PT0-TRANS-05 — Revisión independiente de la ejecución final

**Fecha:** 11 de diciembre de 2026. **Dictamen:** validación técnica satisfactoria, con observación de accesibilidad por resolver; custodia permanente y aceptación final de PT0 todavía pendientes.

## Ejecución y alcance

La ejecución [48833531571, intento 1](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48833531571/attempts/1), job `150154039162`, verificó el candidato `8f7ced8950c7d56b567f3ddc253e2acece273ddc` antes de las pruebas, en modo `full`. Las pruebas abarcaron Chromium, Firefox y WebKit, con escritorio, tableta y móvil. El workflow concluyó correctamente, incluidas la preparación y retirada del perfil temporal de Chromium.

| Conjunto | Superadas | Omitidas justificadas | Fallos | Inestables |
|---|---:|---:|---:|---:|
| E2E | 330 | 39 | 0 | 0 |
| Accesibilidad | 51 | 3 | 0 | 0 |
| **Total** | **381** | **42** | **0** | **0** |

Los totales proceden de los `report.json` incrustados en los informes HTML originales, no exclusivamente de los resúmenes de GitHub Actions.

## Identidad e integridad comprobadas

Los dos ZIP originales se recuperaron mediante el conector de GitHub y se analizaron byte a byte; sus SHA-256 coinciden con los publicados por Actions y las entradas superan CRC/ZIP.

| Artefacto | ID de GitHub | Tamaño | SHA-256 |
|---|---:|---:|---|
| Playwright E2E | 16551130474 | 376225 bytes | `edf12e9873e4321a55947d9731cf8c57d3a56817ec1eaa11d4bff949ddbd9249` |
| Playwright accesibilidad | 16551710314 | 1234088 bytes | `f673eb724f44f05df4e7388c40f06d32985e13e0f4b3cf1e2d3bf05f583142ee` |

Este informe **no equivale a custodia permanente**: falta depositar los originales en el repositorio privado `TGCV-Evidence`, recuperar los archivos por su commit de custodia y comparar nuevamente los bytes. GitHub señala el 18 de diciembre de 2026 como vencimiento de los artefactos temporales de origen.

## Inspección complementaria

Se recuperaron e inspeccionaron visualmente las nueve capturas PNG de la Home. No se observaron desbordamientos, superposiciones ni recortes graves evidentes en estas vistas; esta inspección no acredita la revisión visual completa de la plataforma.

Se extrajeron y examinaron los **15 informes JSON de axe** incrustados en el HTML: nueve auditorías iniciales y seis del menú compacto abierto. Todos registran **cero violaciones confirmadas**. Sin embargo, todos contienen una comprobación `incomplete` de impacto `serious` en la regla `aria-prohibited-attr`, sobre dos nodos del encabezado: `div.header__languages[aria-label="Idioma"]` y `span[lang="en"][aria-label="English, no disponible todavía"]`. Axe indica que esos atributos carecen de soporte fiable sin semántica apropiada. La prueba automatizada ha pasado, pero la observación requiere revisión humana y resolución o registro explícito como deuda de F1; no debe interpretarse como accesibilidad sin reservas. Las pruebas de detección de defecto deliberado y restauración también pasaron.

## Condiciones de custodia y continuidad

La política de `TGCV-Evidence` exige privacidad, conservación íntegra e inmutable, procedencia e integridad verificadas, y Actions deshabilitado. Dirección confirmó administrativamente `Disable actions` el 9 y el 10 de diciembre de 2026. La API devolvió HTTP 403 para esa lectura administrativa; no equivale por sí mismo a ausencia de configuración. Antes del depósito, se mantendrá la comprobación de ausencia de cambios administrativos relevantes.

**Pendientes reales:** depósito y relectura independiente de ZIP, evaluación de la observación ARIA, reconciliación documental de maestros, Prompt y AGENTS, y aceptación formal por Dirección. El circuito autónomo permanece congelado y no bloquea la arquitectura B. No se autorizan nuevos despachos, modificaciones de `main`, API de pago ni cambios de sandbox como consecuencia de este informe.
