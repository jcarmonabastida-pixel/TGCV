# TGCV — Procedimiento de gestión con Work

**DEC-WEB-GOV-003, ampliación de 2026-12-15:** ChatGPT/Work auxilia directamente diseño, edición, análisis, planificación, revisión y persistencia documental cuando sea viable, sin delegar estas actividades a Codex por defecto. Presupuesto adicional Codex: 0 créditos cada 30 días; aplicar admisión C0–C3 y reglas R01–R10 del [registro canónico](TGCV_WEB_DEVELOPMENT_DECISION_REGISTER.md#ampliación-vinculante-de-dec-web-gov-003--2026-12-15--aprobada-por-dirección). Mantener las autorizaciones N1–N5 y agrupar seguimiento administrativo por hitos.

## 1. Propósito y autoridad

Dirección coordina directamente a Codex Cloud y utiliza ChatGPT Work como instrumento auxiliar de organización, planificación, seguimiento y control. GitHub es la fuente de verdad. No se realizará una PoC, piloto ni integración programática Work–Codex; una futura capacidad nativa documentada podrá reconsiderarse mediante decisión expresa. Véanse [Plan Maestro](TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md) y [contrato de encargo y retorno](technical/TGCV_WEB_WORK_CODEX_CONTRACT.md).

## 2. Planificación y capacidad

Mantener 46 paquetes canónicos, actividades internas y hitos separados. La referencia recibida tiene 58 registros y 77 dependencias activas. No duplicar esfuerzo padre/hijo. Tres líneas objetivo, dos alternativa; 2 h humanas y 4 h agente activas por línea/día como hipótesis. Registrar disponibilidad, esperas, costes desconocidos y restante. CPM 41 días y nivelación heurística 151/80/57 con Learning provisional; no compromiso. F2 comienza al disponer de Starlight; Learning requiere Parte I aceptada y diseño autorizado. Conservar D01–D05 y aplicar el modelo vigente en sustitución del relevo de D06.

## 3. Apoyo al ciclo de dirección

![Ciclo operativo](figures/ciclo-operativo-work-codex.svg)

Dirección prepara, autoriza y entrega directamente los encargos a Codex, recibe resultados y acepta entregables. Work puede preparar fichas, contrastar dependencias, analizar retornos y actualizar previsiones cuando Dirección lo solicite. No constituye una puerta de admisión ni un intermediario obligatorio. Mantener una única referencia de estado y evitar duplicar informes o revisiones.

## 4. Estados y concurrencia

Propuesto → autorizado → listo → en ejecución → recibido → en revisión → aceptado. Desde listo, ejecución o revisión puede pasar a bloqueado. Registrar causa, propietario, condición de desbloqueo y próxima revisión. Retornos corregidos conservan versión e intento anterior. Comparar archivos de todos los encargos abiertos; custodio de configuración, lockfile, layouts, estilos, rutas y suites comunes. Consumidores usan interfaces versionadas. Bloquear solo afectados por divergencia; escalar difusión restringida o SHA discrepante.

## 5. Mantenimiento y control

Actualizar previsiones por hitos o desviaciones relevantes; conservar revisión anterior, motivo y decisión. Regenerar red y nivelación ante cambios de dependencias y verificar aciclicidad. CSV son instantáneas; Excel no concede permisos. Registrar esfuerzo real conocido, esperas, restante y costes sin inventar datos. La carga administrativa debe ser proporcional al valor de gestión. PT0 y F0 están cerrados.

### Conciliación con Dirección

Según [DEC-WEB-TRACK-007](work-packages/TRACK-002/DEC-WEB-TRACK-007.md), Work puede actualizar y verificar el seguimiento dentro del mandato permanente. Distinguir las etapas internas de coordinación de los siete estados del registro. Contrastar el alcance de cada retorno antes de clasificarlo. El histórico CSV es acumulativo y el CSV de estado representa el último corte. Comunicar el SHA y las excepciones a Dirección.

## 6. Seguimiento asíncrono de QA · DEC-WEB-GOV-004 (2026-12-22)

Dirección asume el seguimiento ordinario de los runs de GitHub Actions, con apoyo auxiliar de ChatGPT cuando sea necesario, después del retorno de despacho de Codex. Consultar resultados, SHA, intento, exclusiones y artefactos directamente en GitHub, no consumir una sesión de Codex para esperas o sondeos. Clasificar fallos y escalar únicamente diagnósticos/correcciones técnicas concretas; relanzar solo comprobaciones afectadas dentro de autorización. Mantener evidencias, oráculos y aceptación humana. Planificar por separado implementación, validación, espera y seguimiento humano; no inferir atribución de créditos compartidos ni activar nuevos gastos. Véase [decisión vinculante DEC-WEB-GOV-004](TGCV_WEB_DEVELOPMENT_DECISION_REGISTER.md#dec-web-gov-004--validación-asíncrona-y-separación-de-consumo--2026-12-22--aprobada-por-dirección). No implica cambio de estados TRACK ni nuevas autorizaciones.
