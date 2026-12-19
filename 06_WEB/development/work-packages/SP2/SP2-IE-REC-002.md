# SP2-IE-REC-002 · Dictamen de aceptación propuesto: SP2-IE.1 y SP2-IE.3

**Fecha:** 2026-12-19. **Resultado:** recepción y contraste de evidencias favorables; propuesta de aceptación y cierre de dos WP, pendiente de decisión expresa de Dirección. Continuación de [SP2-IE-REC-001](SP2-IE-REC-001.md). No se ejecutan pruebas nuevas ni se altera TRACK en este expediente.

## 1. Identidad de las bases

- Documental: acfdf20e6eecbfaf403f121f4e8771319bbdf5ef, strategy/tgcv-web-master.
- Técnica actual: f9dc540a752c38e58d23e603a5d50d0d6d78eb45, web/integration-current-001. Técnica aceptada para PT2.4: 38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5, [PT2.4-CLOSE-001](../EXEC-002/PT2.4-CLOSE-001.md).
- Fuente editorial única: [5861c6e4f302f49efa07b39ab5acf3c3c5cffc1f](https://github.com/jcarmonabastida-pixel/TGCV/commit/5861c6e4f302f49efa07b39ab5acf3c3c5cffc1f), strategy/transformational-value-learning. Raíz 05_ASSETS/TRANSFORMATIONAL_VALUE. Acta editorial TV_PART_I_INTEGRATED_EDITORIAL_REVIEW_v0.1.md recuperada en esa revisión: cierre editorial aprobado por Dirección el 11-12, seis capítulos bilingües, 89 pares de figuras, 43 pares de términos y síntesis v0.4. Las 17 obligaciones transferidas a Parte II continúan abiertas. Actas independientes de glosario y síntesis recuperadas y favorables.
- Contrato y autorización previas: [PT2.4-SOURCE-001](../EXEC-003/PT2.4-SOURCE-001.md), [PT2.4-IMPL-001](../EXEC-003/PT2.4-IMPL-001.md), [BE-12](../../../book-experience/BE-12-sync-contract.md), DEC-WEB-PT2.4-REF-001 (aceptación explícita de 35 fuentes bibliográficas bilingües, 78 destinos reconciliados, 20 referencias científicas conservadas narrativamente; excluye expedientes internos y borradores).

## 2. SP2-IE.1 · Contrato editorial y manifiesto de entrada

Contraste independiente de admission.json del candidato actual con árboles Git de la revisión editorial fijada (assets, book, glossary, metadata, references; ninguno truncado). **278/278** entradas únicas coinciden en ruta, SHA de blob Git, tamaño y tipo. 14 manuscritos/síntesis, 86 términos, 178 SVG. Ninguna discrepancia. Las dos fuentes bibliográficas aprobadas adicionales coinciden por blob y sus capítulos están en la lista de admisión; la huella de references/references.yml coincide. No se admiten fuentes por mera presencia en árbol.

| Artefacto | Blob Git idéntico en referencia aceptada y vigente |
|---|---|
| admission.json | `3d7a1764ea08f754c42872796aae8889a1c12ea2` |
| DEC-WEB-PT2.4-REF-001.json | `a94d132bf4f8606b8abd36e82c52b9a1ddf1d444` |
| bibliography-candidate.json | `b4d9c2f3ac1a79eae1d3e0e15c976ebaf4bb59dc` |
| manifest.schema.json | `0e32fb7cc45327966dcbe93e19c806ecb1608c9e` |

Admisión estricta por lista, revisión y permiso, con separación editorial→web, reglas reproducibles, PoC excluida y prohibición de modificar manuscrito desde web. Se verifica la identidad de la entrada, no se rehashean independientemente los 278 blobs completos; la ejecución histórica sí realizó comprobación de bytes. Esquema y manifiesto de salida materializado verificados mediante el run histórico recuperado. El contrato establece requisitos de sincronización, no acredita por sí solo su cumplimiento.

**Dictamen propuesto:** aceptar y cerrar SP2-IE.1 en el alcance del contrato y admisión de la Parte I inicial. Toda futura revisión o recurso exige aprobación y admisión expresas; las capacidades IE.2/IE.4/IE.5 no se cierran por esta decisión.

## 3. SP2-IE.3 · Parte I completa derivada ES/EN

GitHub Actions [50330858546](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50330858546), intento 1, success, SHA exacto 38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5. Recuperación independiente de **los tres ZIP originales** antes de su expiración, con manifest.json, sync.json y preview.json. Huella SHA-256 de manifest.json idéntica (583210 bytes) en los tres: `c6a2f3da86a64a9ad573bb8011d9960133c8d8798012e1ce6e1d514b6747287b`.

| Control | Resultado de lectura de los tres artefactos |
|---|---:|
| Fuentes del manifiesto | 280 (278 admitidas + 2 bibliografías aprobadas) |
| Derivados únicos | 376 (20 Markdown + 356 SVG) |
| Relaciones fuente-salida únicas | 472 |
| Ilustraciones originales | 178/178 con igualdad de hash fuente y salida |
| Variantes dark | 178 |
| Referencias resueltas | 604 |
| Referencias conservadas narrativamente | 20 |
| Referencias externas | 36 |
| Pendientes de resolución / errores de validación | 0 / 0 |
| Identidad entre tres manifiestos completos | PASS |
| Generación, integridad y determinismo | PASS |
| Puerta de promoción | STOP deliberado; PREVIEW_ONLY |

Ninguna fuente fuera del inventario autorizado (278 + 2), ninguna fuente omitida, ninguna relación duplicada o salida con hashes conflictivos. 10 Markdown por idioma dentro del manifiesto; la portada e introducción de Parte I por idioma (cuatro páginas shell) se materializan mediante preview.mjs fuera de este manifiesto, dando las **12 rutas por idioma** acreditadas por E2E. Cambios de configuración para preview tampoco forman parte del manifiesto generado. Su incorporación a inventario gestionado corresponde a IE.2, no se oculta la carencia.

El acta de integración acredita 23 pruebas book-sync, 90 E2E y 36 a11y específicos, incluidas en 1512 PASS acumulados, 0 FAIL, 48 omisiones previstas. Dirección aceptó revisión humana 7/7 y PT2.4 con alcance preview aislada: libro completo en dos idiomas (seis capítulos cada uno, síntesis, glosario 43, referencias 35, ilustraciones, tablas, fórmulas, controles didácticos y navegación). No se transfieren las cifras de QA a la cabecera técnica posterior ni se suman recuentos solapados. El motor y los archivos de admisión conservan identidad en la base vigente, aunque hubo cambios en componentes compartidos. La aceptación previa no equivale a certificar fidelidad exhaustiva, contraste instrumental ni compilación autónoma.

**Dictamen propuesto:** aceptar y cerrar SP2-IE.3 en el mismo alcance de Parte I inicial aceptada en PT2.4, sin promoción al build ordinario, sin publicación, sin Partes II/III ni recursos didácticos futuros. IE.4 conserva validación de fidelidad exhaustiva y reservas; no se declara completado.

## 4. Custodia durable de la evidencia original

Los tres archivos se custodian sin recomprimir ni modificar en [evidence/SP2-IE-REC-002](evidence/SP2-IE-REC-002); [registro JSON](evidence/SP2-IE-REC-002/SP2-IE-REC-002-EVIDENCE.json). SHA de Git calculado localmente y contrastado con GitHub create_blob; hashes SHA-256 de ZIP y miembros en JSON. Los ZIP contienen manifiesto y metadatos de ejecución, no los bytes de todos los derivados; no afirmar custodia de estos últimos. La recuperación de las evidencias históricas no es una nueva ejecución.

| Motor | ID artefacto Actions | SHA-256 ZIP | Blob Git |
|---|---:|---|---|
| chromium | 17242805634 | `f640c9f3260be67cd46f4e680ef5ba708cada0a2e3686a76d27cfbd78a6b76a7` | `b4031eea915dab08600c9dc0d033cb0b5151ceb7` |
| firefox | 17242675889 | `284147e63857cd5e6ff3d16bca4fe28b0dc2506a17a4fa9d73d5f2b7e5034394` | `134080e140237f9218d3aaa0fe4593706c6c37c2` |
| webkit | 17240249562 | `a67b2a8f8c0df85a707c8ad38fbdb8c70eee373de69ca53215323389e2dfdb13` | `f45ab77f5a4845baaf69b86649988a9aa33de246` |

## 5. Propuesta a Dirección y reservas

1. Aceptar SP2-IE.1 (contrato editorial/manifiesto de entrada de la Parte I inicial).
2. Aceptar SP2-IE.3 (Parte I completa derivada ES/EN, **solo previsualización aislada**), con las reservas de PT2.4 y BE-12 aplicables.
3. Autorizar sus cierres y sincronización TRACK exclusivamente para esos dos WP mediante DEC-WEB-TRACK-007 (46 WP conservados; proyección si se aceptan: 36/46 cerrados y F2 8/13; no es todavía estado real).
4. Reservar IE.2, IE.4 e IE.5 para completar los controles pendientes indicados en REC-001. Implantación mediante rama aislada desde base vigente, sin modificación editorial, no main, no promoción, no publicación, no nuevo gasto. F5 conserva autorización de release separada. No asumir derecho de publicación por aprobación interna.

**Estado:** propuesta de aceptación favorable, todavía no autorizada. No modifica TRACK, código técnico, fuente editorial ni estados de otro WP. Siguiente paso: decisión expresa de Dirección; después cierre documental y TRACK verificado. 
