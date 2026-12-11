# TGCV — Procedimiento de gestión con Work

## 1. Propósito y autoridad

Work coordina planificación, encargos, carga y seguimiento. GitHub conserva fuentes y decisiones; Dirección autoriza y acepta. Codex ejecuta ingeniería; QA y revisión humana validan. D01–D06 adoptan relevo humano, no despacho automático. Véanse [Plan Maestro](TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md), [Codex Workflow](TGCV_WEB_CODEX_WORKFLOW.md) y [contrato operativo Work–Codex](technical/TGCV_WEB_WORK_CODEX_CONTRACT.md).

## 2. Planificación y capacidad

Mantener 46 paquetes canónicos, actividades internas y hitos separados. La referencia recibida tiene 58 registros y 77 dependencias activas. No duplicar esfuerzo padre/hijo. Tres líneas objetivo, dos alternativa; 2 h humanas y 4 h agente activas por línea/día como hipótesis. Registrar disponibilidad, esperas, costes desconocidos y restante. CPM 41 días y nivelación heurística 151/80/57 con Learning provisional; no compromiso. F2 comienza al disponer de Starlight; Learning requiere Parte I aceptada y diseño autorizado. Aplicar D01–D06.

## 3. Ciclo de coordinación

![Ciclo operativo](figures/ciclo-operativo-work-codex.svg)

1. Preparar ficha y comprobar dependencias, fuentes, capacidad y conflictos.
2. Solicitar autorización específica de Dirección.
3. Despachar por relevo humano con versión, huella, sesión y acuse.
4. Seguir admisión y ejecución por ID; registrar bloqueos y responsables.
5. Recibir retorno, cotejar contrato y evidencias; QA verifica SHA, run/intento, exclusiones y custodia cuando procede.
6. Dirección acepta, solicita corrección o desbloquea. Recepción no habilita sucesores.
7. Replanificar restante, fechas, holguras, carga y costes; conservar previsión anterior, motivo y decisión.
8. Consolidar por responsable autorizado y verificar commit remoto.

## 4. Estados y concurrencia

Propuesto → autorizado → listo → en ejecución → recibido → en revisión → aceptado. Desde listo, ejecución o revisión puede pasar a bloqueado. Registrar causa, propietario, condición de desbloqueo y próxima revisión. Retornos corregidos conservan versión e intento anterior. Comparar archivos de todos los encargos abiertos; custodio de configuración, lockfile, layouts, estilos, rutas y suites comunes. Consumidores usan interfaces versionadas. Bloquear solo afectados por divergencia; escalar difusión restringida o SHA discrepante.

## 5. Mantenimiento y piloto

Consultar plan antes de asignar y tras cada retorno. Revisión semanal solo si Dirección adopta esa cadencia; recordatorios manuales mientras no se acredite programación persistente. Regenerar red y órdenes de recurso ante nueva arista o reactivación; verificar aciclicidad. CSV son instantáneas. Excel y previsión no autorizan escrituras. Piloto real tras F0 y permisos: medir continuidad entre turnos, sesiones independientes, acuses, tiempos y recepción. El ensayo local no acredita esas capacidades. PT0 sigue abierto hasta cierre de 06, LB0 y aceptación formal.
