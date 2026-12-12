# TGCV — Procedimiento de gestión con Work

## 1. Propósito y autoridad

La adopción permanente de Work como oficina técnica queda condicionada a acreditar comunicación automática bidireccional con Codex Cloud y beneficio operativo neto. El relevo humano de D01–D06 es una contingencia inicial, no el modelo objetivo. Si la comunicación es exclusivamente manual, Dirección coordinará Codex directamente y utilizará Work puntualmente para planificación y análisis; si es parcial, decidirá según beneficio neto. El desarrollo autorizado no queda subordinado al piloto.

Codex resuelve implementación, pruebas y correcciones ordinarias dentro del alcance autorizado; Work (cuando opere como coordinador) resuelve secuenciación, dependencias y revisión ordinaria. Dirección conserva alcance, arquitectura relevante, riesgos significativos, autorizaciones y aceptación. No fragmentar encargos ni duplicar controles; consolidar retornos y documentación por hitos, replanificar ante desviaciones relevantes y detener solo líneas afectadas. No ampliar permisos de Git, Actions, gasto, publicación ni acceso a datos.

Work coordina planificación, encargos, carga y seguimiento. GitHub conserva fuentes y decisiones; Dirección autoriza y acepta. Codex ejecuta ingeniería; QA y revisión humana validan. D01–D06 adoptan relevo humano, no despacho automático. Véanse [Plan Maestro](TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md), [Codex Workflow](TGCV_WEB_CODEX_WORKFLOW.md) y [contrato operativo Work–Codex](technical/TGCV_WEB_WORK_CODEX_CONTRACT.md).

## 2. Planificación y capacidad

Mantener 46 paquetes canónicos, actividades internas y hitos separados. La referencia recibida tiene 58 registros y 77 dependencias activas. No duplicar esfuerzo padre/hijo. Tres líneas objetivo, dos alternativa; 2 h humanas y 4 h agente activas por línea/día como hipótesis. Registrar disponibilidad, esperas, costes desconocidos y restante. CPM 41 días y nivelación heurística 151/80/57 con Learning provisional; no compromiso. F2 comienza al disponer de Starlight; Learning requiere Parte I aceptada y diseño autorizado. Aplicar D01–D06.

## 3. Ciclo de coordinación

![Ciclo operativo](figures/ciclo-operativo-work-codex.svg)

1. Preparar ficha y comprobar dependencias, fuentes, capacidad y conflictos.
2. Solicitar autorización específica de Dirección.
3. Despachar por canal automático acreditado o contingencia directa autorizada, con versión, huella, sesión y acuse.
4. Seguir admisión y ejecución por ID; registrar bloqueos y responsables.
5. Recibir retorno, cotejar contrato y evidencias; QA verifica SHA, run/intento, exclusiones y custodia cuando procede.
6. El coordinador resuelve correcciones ordinarias; Dirección acepta o decide excepciones relevantes. Recepción no habilita sucesores.
7. Replanificar restante, fechas, holguras, carga y costes; conservar previsión anterior, motivo y decisión.
8. Consolidar por responsable autorizado y verificar commit remoto.

## 4. Estados y concurrencia

Propuesto → autorizado → listo → en ejecución → recibido → en revisión → aceptado. Desde listo, ejecución o revisión puede pasar a bloqueado. Registrar causa, propietario, condición de desbloqueo y próxima revisión. Retornos corregidos conservan versión e intento anterior. Comparar archivos de todos los encargos abiertos; custodio de configuración, lockfile, layouts, estilos, rutas y suites comunes. Consumidores usan interfaces versionadas. Bloquear solo afectados por divergencia; escalar difusión restringida o SHA discrepante.

## 5. Mantenimiento y piloto

Consultar plan antes de asignar y tras cada retorno. Revisión semanal solo si Dirección adopta esa cadencia; recordatorios manuales mientras no se acredite programación persistente. Regenerar red y órdenes de recurso ante nueva arista o reactivación; verificar aciclicidad. CSV son instantáneas. Excel y previsión no autorizan escrituras. El Initial Prompt será el primer encargo real, de solo lectura y con autorización expresa, antes de PT1.1, PT3.1 y PT4.1. Intentar desde Work despacho, seguimiento y recepción automática del diagnóstico, con identidad de sesión y evidencia verificable; no simular capacidades ni usar TinyFish o API de pago. Si falla, comunicar el límite y completar el reconocimiento por dirección directa. Dirección acepta el diagnóstico y autoriza su persistencia; cada sesión sucesora verifica su propio preflight. Durante ejecución autorizada acreditar concurrencia efectiva, retorno y correcciones bidireccionales sin relevo manual. Medir horas humanas de coordinación, intervenciones, transferencias, esperas, duplicación, esfuerzo activo y retrabajo evitado; distinguir QA útil de administración. El 10–15 % de sobrecarga administrativa sobre esfuerzo activo total es referencia propuesta, no umbral validado ni aprobado. Dirección decide continuidad según evidencia. El ensayo local no acredita esas capacidades. PT0 y F0 están formalmente cerrados; el piloto no reabre su aceptación.
