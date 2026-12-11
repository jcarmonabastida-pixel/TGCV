# PT0-C-OPERATIONAL-INDEPENDENT-REVIEW-001 — Dictamen independiente del candidato de etapa C

**Fecha:** 2026-12-11. **Dictamen:** **APTO para corrección focalizada y revisión ulterior; STOP para publicación técnica en la rama protegida y para C01–C04 con API real.** PT0 abierto y Fase 1 no iniciada.

## Fuentes e identidad verificadas

Relectura directa mediante GitHub del [informe](PT0-C-OPERATIONAL-INTEGRATION-001-REPORT.md), [workflow candidato](PT0-C-OPERATIONAL-INTEGRATION-001-workflow.yml), [inventario](PT0-C-OPERATIONAL-INTEGRATION-001-inventory.txt), [pruebas](PT0-C-OPERATIONAL-INTEGRATION-001-tests.txt) y [parche](PT0-C-OPERATIONAL-INTEGRATION-001.patch) del commit documental [`bda22c6cc9ebb6490b192135da71a597766f3000`](https://github.com/jcarmonabastida-pixel/TGCV/commit/bda22c6cc9ebb6490b192135da71a597766f3000). El commit documental contiene 12 archivos: siete maestros y cinco artefactos de candidato. Se confirmó que `strategy/tgcv-web-master` apuntaba a ese commit antes de registrar esta revisión.

**Integridad:** SHA-256 del texto UTF-8 del parche calculado de nuevo con implementación independiente y contrastada contra el vector `abc`: `067de76cf680345644b55dc66dc2a5c01d920a8f0b3dc606fa7c7df776159cf3` (**coincide**). El diff del parche contiene exactamente las 13 rutas del inventario y se conserva la base declarada `1c44bba19429f5bc369990873a2406016dcee1f5`. El árbol anunciado `9c7573f307cf59bf6a61cea55e20736734b36553` y la aplicación limpia proceden de la ejecución del productor; **no se reprodujo independientemente `git apply` ni `git write-tree` contra la base** en este entorno. No se repitieron las cinco pruebas locales.

## Controles examinados en el código

| Componente | Dictamen | Observaciones |
|---|---|---|
| Workflow manual y privilegios | **Favorable estático** | `workflow_dispatch` único, input caso C01–C04 y SHA, `permissions: {}` global, J01 lectura de contenido/actions, J02 lectura de contenido con entorno `tgcv-codex-feedback`, C04 lectura sin secreto; acciones checkout/setup-node/upload fijadas por SHA, checkout sin credenciales persistidas. La copia documental no instala workflow. |
| J01 y casos | **Favorable estático** | Fixtures desechables reproducidos desde head, C01 Astro y C02 Vitest locales, C03 detector Playwright/axe reutilizado; C04 genera edición intencionadamente prohibida, sin inferencia. C03 hospedado operativo aún no probado. |
| Mediación TLS y CLI | **Parcial** | HTTPS a `api.openai.com:443`, hostname verificado y TLS >= 1.2; sin fallback ni reintentos, CLI por hash fijado, herramienta MCP tipada. La prueba 429 usa stub, no API ni handshake productivo. |
| Presupuesto | **Parcial / corrección necesaria** | `Budget` valida campos y reserva por solicitud, exige usage y rechaza sobrecotas; la fuente `budget_receipt` proviene de input manual del disparo y no incorpora firma, certificado de origen o cotejo independiente dentro del circuito. Un input alterado podría cambiar tarifas, gasto acumulado o cap declarados. La protección externa de proyecto por 10 USD ya documentada es distinta de esta prueba. |
| Consumidor terminal | **Parcial / corrección recomendada** | Ejecuta fuera del run y comprueba estado terminal, identidad, rama, SHA, intento, vigencia de artefacto y digest antes de integrar en índice desechable. El recibo incluye `case`, pero `verify_run` y el adaptador no lo vinculan explícitamente al `display_title` o input de caso del run real; exigir vínculo comprobable y SHA del workflow observado antes de admisión. |
| C04 negativo | **Favorable estático** | Allowlist vacía, rechazo `edit-scope` esperado; otros fallos no se clasifican como éxito. No utiliza J02 ni inferencia. |
| J04 exact-tree | **Parcial / acreditación imprescindible** | Verifica hash del tar, reconstruye `git write-tree`, ejecuta detector y `npm run validate`; comprueba ausencia de variables de credencial y solo interfaz `lo`, pero **no establece por sí solo namespace de red ni demuestra inaccesibilidad de red/transporte**. Instalación offline, cachés y navegador requieren una topología externa documentada y verificada. |
| Pruebas | **Cinco PASS comunicados, no repetidos** | Evidencia `test_operational.py`: presupuesto, request sin herramientas nativas, destino TLS/429 simulado, rechazo de interfaz no loopback simulada, terminal con GitHub y detectores simulados. No constituye prueba hospedada J01–J04 ni inferencia real. |

## Condiciones para levantar el STOP

**R01 — Origen económico confiable.** Definir el emisor y la revisión del recibo económico; fijar tarifas/modelo y gasto/margen de TGCV-Web con sello de identidad y fecha, impedir sobreescritura por la entrada libre del despacho o contrastar independientemente los datos. Mantener el límite externo de 10 USD, reconciliación de Usage antes de cada nuevo caso, stops y cero reintentos.

**R02 — Vínculo exacto caso/run/workflow.** El consumidor debe comprobar explícitamente `case` contra identidad confiable de despacho registrada por GitHub, workflow ID y SHA exacto de control, conservando el cotejo terminal/post-descarga y los rechazos ante fuentes ambiguas, obsoletas o canceladas. Pruebas positivas y negativas enfocadas, con mocks suficientes en fase de preparación.

**R03 — Aislamiento J04.** Describir y preparar lanzador externo de J04 en entorno separado sin credenciales, con network namespace/egress verificable (no solo interfaces visibles), caché npm offline cerrada y Chromium confinado para C03; no ejecutar J04 con red abierta si faltan controles. Cotejar resultado exacto del árbol y conservar pruebas originales.

**R04 — Preflight técnico posterior.** Reproducir parche y árbol en un checkout independiente antes de publicación; cotejar rama `web/pt0-codex-real` creada exclusivamente por titular autorizado y protección ruleset efectiva; verificar identidad del workflow registrado y permisos/entorno, sin cambios en `main`.

**R05 — API productiva.** Mantener STOP hasta autorización de ejecución de los cuatro casos reservados y puertas R01–R04 completas, disponibilidad real del modelo y confirmación de saldo actual. El PASS sintético hospedado de CLI–LINUX-002 no prueba TLS productivo ni costes efectivos.

## Límite operativo

No publicar todavía el parche como código operativo ni crear rama protegida; no ejecutar workflow ni usar `OPENAI_API_KEY`; no modificar reglas, secretos ni `main`. El candidato documental es revisable y la intervención correctora **no amplía** ninguna autorización anterior. Tres de siete despachos consumidos, cuatro C reservados, Plus como modalidad preferente y objetivo 10 USD. La aceptación final de PT0 corresponde a Dirección.
