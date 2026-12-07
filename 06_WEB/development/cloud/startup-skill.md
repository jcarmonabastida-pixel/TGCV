# TGCV Web — Procedimiento de inicio del entorno Codex Cloud

## 1. Identificación del proyecto

Repositorio: `jcarmonabastida-pixel/TGCV`.

Directorio del repositorio: `/workspace/TGCV`.

Directorio del proyecto web: `/workspace/TGCV/web`.

Rama de integración: `strategy/tgcv-web-master`.

GitHub es la fuente única de verdad. Cada tarea de Cloud dispone de su propio entorno de trabajo. Reutiliza el checkout existente; no crees worktrees adicionales sin autorización expresa.

## 2. Identificación del paquete autorizado

Antes de realizar actuaciones operativas, identifica:

- Fase y paquete de trabajo.
- Autorización expresa y alcance.
- Rama de trabajo autorizada.
- Referencia Git de partida autorizada.
- Restricciones, entregables y criterios de aceptación.

No presupongas autorizaciones ni contexto compartido con otros chats. Si falta información imprescindible, detente y solicítala.

## 3. Selección automática de rama y referencia

No dependas de la disponibilidad de un selector de rama en la interfaz de Codex.

Inspecciona el checkout existente desde `/workspace/TGCV` y comprueba la identidad del repositorio, el remoto, la rama actual, HEAD y el estado del árbol de trabajo.

Si la rama actual no coincide con la autorizada:

1. Exige árbol e índice limpios; registra HEAD, rama, remoto y refspec de fetch. No reutilices un checkout con una transición fallida.
2. Recupera la rama autorizada mediante un refspec explícito, sin modificar la configuración de fetch. Comprueba que la referencia recuperada coincide exactamente con el SHA autorizado.
3. Si la rama local existe, comprueba antes del cambio que apunta al SHA autorizado; si no coincide, detente. Selecciónala con `git switch --no-guess`.
4. Si no existe, crea únicamente la rama local autorizada desde el SHA verificado mediante `git switch --no-track -c "$branch" "$sha"`. No uses `--track` ni presupongas que el refspec de Cloud permite configurar upstream.
5. Comprueba rama, HEAD, índice y árbol limpios y coincidencia con la referencia remota autorizada. Registra upstream si existe; si no existe, registra la limitación y usa comparaciones explícitas con la referencia recuperada. No autorices push por este procedimiento.
6. Si cualquier operación falla, inspecciona el estado sin nuevas escrituras, registra la incidencia y detente. No reset, clean, stash ni cambio forzado.

No utilices operaciones destructivas ni resuelvas divergencias unilateralmente. No crees ramas de desarrollo adicionales sin autorización.

Nunca instales dependencias, desarrolles o ejecutes validaciones del proyecto sobre `main` ni sobre una rama de trabajo cuyo HEAD no coincida con la referencia autorizada.

Si no puedes garantizar la integridad del checkout o la correspondencia con la referencia autorizada, detente e informa.

## 4. Recuperación del contexto normativo

Una vez seleccionada y verificada la rama autorizada, consulta:

- `AGENTS.md`.
- `web/AGENTS.md`.
- `06_WEB/development/TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md`.
- `06_WEB/development/TGCV_WEB_CODEX_WORKFLOW.md`.
- `06_WEB/development/TGCV_WEB_TECHNICAL_BASELINE.md`.
- `06_WEB/development/TGCV_WEB_WORK_PACKAGES.md`.
- `06_WEB/development/TGCV_WEB_DEVELOPMENT_PROGRESS.md`.

Recupera los documentos adicionales y las fuentes que requiera el paquete autorizado.

Aplica las instrucciones vigentes, distinguiéndolas de los antecedentes históricos.

## 5. Preparación técnica

Comprueba las versiones de las herramientas y los requisitos técnicos definidos en Technical Baseline.

Utiliza el manifiesto y el lockfile de la referencia Git autorizada.

Si el script de instalación se ejecuta antes de esta habilidad, deberá haber realizado el control de rama y referencia o haber aplazado la instalación.

No instales dependencias hasta superar los controles de inicio y disponer de autorización.

No actualices versiones, modifiques dependencias ni amplíes permisos unilateralmente.

Comprueba las herramientas, navegadores y bibliotecas de sistema que requiera el paquete. No declares acreditadas pruebas que no se hayan ejecutado satisfactoriamente.

## 6. Seguridad y límites operativos

Mantén la visibilidad privada del entorno, la política de red restringida y los permisos autorizados.

No habilites accesos adicionales, expongas credenciales ni abras servicios públicos sin autorización.

Las autorizaciones de implementación, consolidación en GitHub y publicación son independientes.

Durante PT0, realiza exclusivamente las actuaciones de preparación y acreditación expresamente autorizadas. No inicies Fase 1 ni ejecutes el Prompt Inicial de diagnóstico antes de su autorización.

## 7. Resultado del procedimiento de inicio

Registra:

- Repositorio y paquete autorizado.
- Rama y commit iniciales.
- Rama y commit efectivos.
- Estado del árbol de trabajo.
- Correspondencia con la referencia autorizada.
- Versiones y disponibilidad de herramientas.
- Resultado de los controles de inicio.
- Incidencias, restricciones y bloqueos.

Continúa con la ejecución autónoma del paquete únicamente cuando se hayan satisfecho sus condiciones de inicio y exista autorización expresa.

Si algún control falla, detente e informa sin ampliar el alcance autorizado.
