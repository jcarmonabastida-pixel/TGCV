# PT0-TRANS-04B · B.3.2 — PASS inicial hospedado
Estado: AUTORIZADO expresamente por Dirección el 2026-12-10, junto al plan de cierre B.3. B.3.3 queda aprobada como planificación, no como autorización de nuevas ejecuciones o cambios.
## Contrato
Rama web/pt0-feedback-poc; SHA fc7e9a939fb3757e4ddf440aa79142f79e9cfd84; árbol 1028bf252dd89456dfa97ed5a155826dc8078ebb; workflow 446927310 .github/workflows/tgcv-web-feedback-linux-002.yml blob 9b9a3ed81a6b55031c1d29a3f0d53f9fefe42940. Un workflow_dispatch, reviewed_control_sha=fc7e9a939fb3757e4ddf440aa79142f79e9cfd84:initial-pass, intento 1, cero reintentos, máximo 30 minutos incluyendo cola. Ubuntu 24.04. Preflight: leer ambos AGENTS y maestros, comprobar identidad, ausencia de concurrencia, capacidad de vigilancia y cancelación, main b77a2f8e169aa7adc503778dd464888b600fd81b intacto. STOP ante discrepancia; cancelar si identidad incorrecta o límite excedido.
## Aceptación
J01 success con PASS inicial real en los tres motores, manifiesto íntegro y sin intervención; J02/J03/J04 skipped. Sin propuesta, integración, API del corrector ni escritura Git del circuito. Registrar B11 y controles efectivamente ejercitados; no extrapolar B12 ni CF03. Recuperar logs, metadatos, artefactos, hashes, tiempos y verificar referencias finales. Custodia conforme a política vigente; no presumir Actions deshabilitado en Evidence ni ampliar autorización de transferencia. Sin cambios técnicos, main, TinyFish, F1 ni nuevos despachos.
## Plan de cierre aprobado
B.3.1 recorrido correction acreditado run 48603795806; B.3.2 escenario initial-pass; B.3.3 revisión residual CF03 (vencimiento/cancelación/descendientes), cobertura D03–D08, S01–S14 separada del ERROR histórico B12 sin eliminar control de preservación, clasificación de tres TypeError auxiliares y cobertura negativa restante. Proteger versión funcional; cualquier ejecución o modificación residual requiere ficha y autorización específica. B.4 custodia, consolidación y aceptación formal; no cierre automático.

## Resultado hospedado · 2026-12-10

**B11 acreditado.** El [run 48607741068](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48607741068) concluyó `success`. Se consumió el único despacho autorizado con `reviewed_control_sha=fc7e9a939fb3757e4ddf440aa79142f79e9cfd84:initial-pass`, intento 1 y cero reintentos. GitHub registra 17:44:01–17:45:05 UTC, 64 s incluida la cola. J01 empezó a las 17:44:05 y terminó a las 17:45:04 UTC. La vigilancia observó cola, ejecución y finalización, sin necesidad de cancelar B.3.2.

El preflight verificó el SHA de la rama técnica, el árbol, la ruta, ID, estado activo y blob del workflow, y el SHA de `main`. Las consultas `queued`, `in_progress`, `waiting`, `pending` y `requested` devolvieron cero antes del despacho. La vigilancia incluyó validación de identidad y cancelación ante discrepancia o al alcanzar el umbral preventivo de 29 min 30 s. Como prueba de acceso se envió un POST de cancelación al run histórico ya completado 48603795806, fuera del objeto de este despacho. GitHub devolvió HTTP 409 por estado terminal y el run histórico siguió en `completed/success`. Esta comprobación no acredita una cancelación efectiva.

[J01 validate 149371281976](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48607741068/job/149371281976) terminó `success` en Ubuntu 24.04.5. El manifiesto registra el valor esperado y observado `fixed` a 1440 × 900 en Chromium 159.0.8154.6, Firefox 159.0 y WebKit 27.2, los tres `PASS`. El diario terminó en REVISIÓN HUMANA, iteración 0, sin propuesta. J02 correct, J03 integrate y J04 revalidate quedaron `skipped`, sin pasos ejecutados. Cero llamadas a la API del corrector. Cero integración y cero escritura Git en las referencias remotas del circuito. J01 sí creó un commit y una referencia en su repositorio Git sintético desechable al preparar el fixture. Por tanto, la condición de cero escritura Git, interpretada también para el fixture local de J01, no se cumple. Las referencias de `main` y de la rama técnica coincidieron con las de preflight.

### Matriz de controles

| Control | Dictamen de B.3.2 |
|---|---|
| B11 | PASS. J01 acredita PASS inicial en los tres motores y omisión de J02–J04. |
| B02 | PASS limitado a identidad, procedencia e integridad de la evidencia de J01. El ZIP coincide con el digest de Actions y del log, y el digest interno del payload coincide con los bytes canónicos. |
| B04 | Parcial. J01 ejecutó con `contents: read`, checkout sin persistir credenciales y preparación y limpieza del perfil Chromium. El confinamiento del corrector quedó sin ejercicio. |
| B10 | Parcial. Un despacho, un intento, cero reintentos, concurrencia comprobada y finalización bajo el límite con cola incluida. Vencimiento, cancelación efectiva y descendientes sin ejercicio. |
| B01, B03, B05–B09 | No ejercitados. J02–J04 omitidos. |
| B12 | ERROR histórico preservado. S01–S14 sin ejercicio en esta ejecución. |
| CF03 | Sin ejercicio. El flujo terminó dentro del presupuesto. |

### Evidencia y custodia

| Elemento | Bytes | SHA-256 de la copia recuperada |
|---|---:|---|
| ZIP del artefacto 16432489826 | 896 | `ffd23ed06a65d7b2ed5a28df2896daa8da49354fef3a76dc054d9ddfe4f54e69` |
| `manifest.json` | 2238 | `b51630fe78119386a0e7508842e5dd411eb7ada090ddf3633b1079f5205a7be7` |
| Log de J01, texto del conector | 161095 | `782520cd90e426fc573994b2c2dbd647db662320553a8898ec3fc025bf5a64bb` |
| Metadatos del intento | 13318 | `2c7fd9d7571bbb972ac52b3fdbdad5def82657244da93534c28c8319ed5d2e80` |
| Metadatos de jobs | 5818 | `5585b245f73d61836e6f5e81c1c74a3758f691274270b5d5568264f3ebacf444` |
| Metadatos de artefactos | 752 | `11c7bdaef30d5838d5bf9bf46e880bd364f24428d35b568f8039c541f069682d` |

El ZIP tuvo un único miembro regular, `manifest.json`, con CRC válido y JSON canónico. SHA-256 del payload `d28c7011f6a2c4c01db02d5b21b0ea2e0d58b1eef67287ad49ae4d176f666000`. El log recuperado por conector cubre el único job ejecutado y confirma digest, ID y tamaño del artefacto. El ZIP agregado de logs de Actions devolvió HTTP 403 en su redirección, por lo que su integridad quedó sin verificar.

Copias de trabajo recuperadas en Cloud. GitHub indica vencimiento del artefacto el 2026-12-17 a las 17:45:01 UTC. TGCV-Evidence es privado y la consulta de configuración de Actions devolvió HTTP 403. La ficha carece de una transferencia delimitada y no se acreditó Actions deshabilitado. No hubo depósito permanente ni transferencia a Exchange. Se registra esta limitación conforme a la política vigente.

**Dictamen integrado:** PASS técnico de la trayectoria initial-pass y B11, con la salvedad de escritura del fixture local y custodia permanente pendiente. B.3 continúa en revisión humana. B.3.3, B.4 y F1 no se iniciaron.

## Recepción independiente de B.3.2 · 2026-12-10
Reconsulta GitHub del run 48607741068: `completed/success`, `workflow_dispatch`, intento 1, SHA técnico `fc7e9a939fb3757e4ddf440aa79142f79e9cfd84`, `2026-12-10T17:44:01Z` a `17:45:05Z` (64s). J01 `149371281976` `success`; J02 `149372008010`, J03 `149372005430`, J04 `149372007651` `skipped`. Log directo de J01 registra `POC_CASE: initial-pass`, `validate PASS` y artefacto `16432489826`, 896B, SHA256 `ffd23ed06a65d7b2ed5a28df2896daa8da49354fef3a76dc054d9ddfe4f54e69`. La API registra vencimiento `2026-12-17T17:45:01Z`. Main `b77a2f8e169aa7adc503778dd464888b600fd81b`, cabeza técnica sin cambios. **B11 PASS hospedado confirmado independientemente**, B02 solo J01, B04/B10 parciales, resto NO RUN conforme matriz previa. No hacer inferencias sobre B12 ni CF03.

**Dos incidencias de alcance a clasificar en revisión humana:** (i) inicialización/commit/ref Git en fixture local desechable por J01; no es escritura remota ni la integración correctiva de J03, pero la redacción `cero escritura Git del circuito` es ambigua: si comprende todo repositorio de fixture, hubo desviación; conservar como no conformidad documental hasta que Dirección resuelva, sin exención retroactiva automática. (ii) POST de cancelación sobre run histórico 48603795806 durante preflight, fuera del objeto específico autorizado; HTTP 409 y run histórico sigue finalizado success; clasificar `incidencia de perímetro / sin efecto observado`, no una prueba válida de capacidad de cancelación activa ni precedente autorizado para acciones fuera del run. Documentar y prohibir en preflights sucesivos pruebas mutantes fuera del objeto.

**Custodia prioritaria pendiente:** ya se recuperaron log, metadatos y ZIP en Cloud, pero no hay evidencia de depósito permanente del run B.3.2. TGCV-Evidence es privado y muestra cero workflows en rama inspeccionada; la configuración Actions se mantiene NO VERIFICADA (HTTP 403). La ficha B.3.2 no autoriza por sí misma transferencia. Abrir autorización delimitada para depósito de SOLO originales e índices ya recuperados en carpeta única `06_WEB/PT0/PT0-FEEDBACK-LINUX-002/B.3.2/run-48607741068/`, previa verificación de privacidad, paths, SHA256, tamaño, cero secretos y controles de seguridad del repositorio; no reproducir ni disparar workflows; comprobar relectura remota byte a byte; STOP si se necesita relajar permisos o controles. Si no se acredita configuración requerida de Actions, decisión de Dirección para depósito alternativo, no suponer deshabilitado. ZIP de logs agregados 403: conservar log individual del único job ejecutado y metadatos con limitación explícita. No realizar transferencia/push sin autorización expresa.

**Dictamen:** aptitud técnica de B.3.2 / B11 confirmada; cierre documental y custodia aún pendientes. B.3.3, B.4, F1 sin iniciar.


### B.3.2 · Custodia permanente efectuada y comprobada independientemente (2026-12-10)
**PASS de custodia, sin nuevo despacho.** Se resolvió el HTTP 403 del canal usado por Codex mediante la operación específica de descarga de artefactos del conector de GitHub, que materializó el ZIP original `16432489826`. Comprobación local real del ZIP: 896 bytes, SHA256 `ffd23ed06a65d7b2ed5a28df2896daa8da49354fef3a76dc054d9ddfe4f54e69` contra Actions, CRC ZIP PASS, exactamente un miembro `manifest.json` de 2238 bytes, SHA256 `b51630fe78119386a0e7508842e5dd411eb7ada090ddf3633b1079f5205a7be7`, JSON válido. Contenido confirma `initial-pass`, Chromium/Firefox/WebKit PASS y `REVISIÓN HUMANA`.
Depósito atómico autorizado en privado `jcarmonabastida-pixel/TGCV-Evidence`, rama `custody/pt0-recovery-01`, commit `bfbc834241fb0cab7d7e52dc216b76e4acf3d74c`, padre exacto `a97c016ecfde5875dd75317d005c3923890ed32b`, ruta `06_WEB/PT0/PT0-FEEDBACK-LINUX-002/B.3.2/run-48607741068/`. Siete entradas: ZIP original (incluye manifiesto dentro), log único job ejecutado J01, run.json, jobs.json, artifacts.json, SHA256SUMS, OBSERVACION.md. Relectura remota independiente 7/7 blobs SHA Git correctos, incluidos ZIP binario recuperado como base64; no se realizó segundo push, se modificó ningún workflow ni se lanzó Actions. Recuento de workflows en repositorio 0, runs 0 en observación posterior. No declarar que se ha comprobado el ZIP agregado de logs (anterior HTTP 403); el log individual de J01 sí quedó custodiado.
Seguridad administrativa: Dirección confirmó `Disable actions` en UI de TGCV-Evidence. La consulta de reglas por API devolvió HTTP 403 con mensaje `Upgrade to GitHub Pro or make this repository public to enable this feature`, indicador de indisponibilidad de la funcionalidad en repositorio privado, **no** prueba de reglas configuradas. Consulta de webhooks no soportada por el conector; la visibilidad de automatismos externos sigue incompleta, sin señal positiva de automatismo incompatible. Sin permisos ampliados, sin cambios de visibilidad, rama técnica ni main. El expediente privado protege los bytes originales frente a caducidad de Actions (2026-12-17T17:45:01Z). El cierre general de B.3 continúa en revisión humana por B.3.3/CF03, B12 y cuestiones históricas.
[Repositorio privado de evidencias](https://github.com/jcarmonabastida-pixel/TGCV-Evidence/tree/bfbc834241fb0cab7d7e52dc216b76e4acf3d74c/06_WEB/PT0/PT0-FEEDBACK-LINUX-002/B.3.2/run-48607741068)
