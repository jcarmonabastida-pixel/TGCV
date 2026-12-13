# PT4.3-QA-001 — Autorización condicionada de evaluación hospedada

Registro del 13 de diciembre de 2026 UTC. Dirección autoriza, solo tras controles favorables, publicar en una rama aislada de evaluación de TGCV exclusivamente el commit 412b1810be43c91d1d34dab1d7b900c5414b9862, árbol b18d938f2c99155406f125515bf89b9ea76e1a72, y realizar una única ejecución hospedada sobre ese SHA. [Aceptación del correctivo](DEC-WEB-PT4.3-REV-001.md).

## Puertas y alcance

Verificar reconstrucción, contenido público, permisos efectivos, reglas y protección, disparadores, aislamiento, versiones y sandbox, integridad del workflow, tiempo, cuota, coste cero adicional, concurrencia, monitorización y custodia. Detener ante incumplimiento. Verificar de nuevo el SHA remoto antes de cualquier despacho. Sin reintentos implícitos. Exigir regresión global, Playground, axe, recuperación ante fallos y controles técnicos aplicables de A1–A13. No simular comprensión humana. Registrar run, intento, checkout, resultados, exclusiones, artefactos, tamaños y huellas, recuperar y verificar conforme al procedimiento de custodia. Mantener PT4.3 abierto. Sin modificar main, integrar, desplegar, reejecutar ciencia, usar TinyFish ni incurrir en gastos adicionales.

## Resultado de admisión

**STOP previo a publicar y despachar.** Sin ejecución consumida. El workflow activo 445678261 en d717c36831c7a203ec7cdc15c79bc23351f36e63, blob 29a1e220082fc8131916c68f241b215b72f16c30, usa Ubuntu 24.04, permisos de lectura, verificación de SHA, aislamiento Chromium, límite de 30 minutos y retención de siete días. El modo full invoca E2E y axe. El inventario local enumera 621 casos, 531 E2E y 90 de accesibilidad, incluidos 72 del Playground. La enumeración no es ejecución.

La suite incluye ausencia de JS, selección inválida, reintento y permiso corrupto. No ejecuta la batería de fallo de fuente, cálculo y controles H3 del laboratorio ni la medición incremental A11. La consulta de configuración de Actions y la de uso de facturación devolvieron 403. No se acreditaron permisos efectivos de despacho, margen de almacenamiento ni cobertura completa sin gasto. La continuidad administrativa de hooks y Apps no suple estas puertas. Las reglas visibles no imponen protección a la rama técnica propuesta. No se alteró ninguna regla.

Para reanudar, acreditar permisos, capacidad, coste y aislamiento y disponer de un coordinador revisado que cubra lo requerido sin cambiar el candidato. Revalidar todas las puertas antes de publicar. No se autoriza modificar workflows mediante esta acta.

## Matriz A1–A13 al detener

Ningún criterio dispone de resultado hospedado de este intento.

| ID | Evidencia previa y reserva |
|---|---|
| A1 | Ciclos de apertura y retorno comprobados en Cloud. |
| A2 | Contratos de veto, desconocido y corrupción comprobados en Cloud. |
| A3 | Terna comparativa en Cloud y OBS-02 aceptada. |
| A4 | Perfiles y mecanismos contrastados en Cloud. |
| A5 | Cotejo del productor de 45 magnitudes, nueve celdas y seis contrastes. |
| A6 | OBS-01 aceptada. Falta cobertura hospedada de fallos de fuente. |
| A7 | H3 en laboratorio. Falta inyección hospedada. |
| A8 | Parcial. Pendientes lector real y evaluación humana WCAG. |
| A9 | Parcial. Pendientes zoom real al 400 % y dispositivos físicos. |
| A10 | Pendiente evaluación con personas. |
| A11 | Presupuestos cumplidos en Cloud. Sin medición hospedada. |
| A12 | Montaje y recuperación en Cloud. Falta regresión global hospedada y contingencia completa. |
| A13 | Pendiente protocolo real de cinco participantes por idioma. |
