# TGCV Web — Procedimiento de inicio de Codex Cloud

## 1. Proyecto y arquitectura operativa

Repositorio: jcarmonabastida-pixel/TGCV.
Directorio del repositorio: /workspace/TGCV.
Proyecto web: /workspace/TGCV/web.
Rama de integración: strategy/tgcv-web-master.

GitHub es la fuente de verdad. Reutiliza el checkout existente. No crees worktrees adicionales sin autorización expresa.

Aplica el modelo híbrido Cloud-first (DEC-PT0-CLOUD-003) durante los cuatro subproyectos. Codex Cloud es el entorno principal de ingeniería. GitHub Actions es el recurso auxiliar para ejecutar pruebas de navegador Playwright y axe-core cuando sean aplicables y estén autorizadas.

## 2. Paquete autorizado

Identifica la fase, paquete, autorización, alcance, exclusiones, rama, SHA de partida, fuentes, entregables y criterios de aceptación.

No presupongas contexto compartido ni autorizaciones. Si falta información imprescindible, detente y solicítala.

## 3. Selección segura de rama y referencia

Inspecciona la identidad del repositorio, remoto, rama, HEAD, índice y árbol de trabajo.

Si la rama no coincide con la autorizada:

1. Exige árbol e índice limpios.
2. Recupera la rama autorizada mediante un refspec explícito, sin modificar la configuración de fetch.
3. Comprueba que la referencia recuperada coincide con el SHA autorizado.
4. Si existe la rama local, verifica su SHA y selecciónala mediante git switch --no-guess.
5. Si no existe, créala desde el SHA verificado mediante git switch --no-track -c "$branch" "$sha".
6. Verifica rama, HEAD, integridad y correspondencia con la referencia remota. Registra upstream si existe; en caso contrario, utiliza comparaciones explícitas.
7. Si falla algún control, detente e informa.

No utilices reset, clean, stash ni cambios forzados para resolver discrepancias. No desarrolles, instales dependencias ni valides el proyecto sobre main.

## 4. Contexto normativo

Consulta desde la referencia autorizada:

- AGENTS.md.
- web/AGENTS.md.
- 06_WEB/development/TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md.
- 06_WEB/development/TGCV_WEB_CODEX_WORKFLOW.md.
- 06_WEB/development/TGCV_WEB_TECHNICAL_BASELINE.md.
- 06_WEB/development/TGCV_WEB_WORK_PACKAGES.md.
- 06_WEB/development/TGCV_WEB_DEVELOPMENT_PROGRESS.md.
- Los documentos adicionales exigidos por el paquete.

Distingue instrucciones vigentes, antecedentes históricos, propuestas y pendientes.

## 5. Preparación técnica

El script de instalación del entorno es mínimo y aplaza la preparación del proyecto hasta la tarea autorizada.

No exijas acreditación automática del setup ni investigues su ejecución como requisito ordinario.

Verifica las versiones de Node y npm conforme a Technical Baseline. Utiliza el manifiesto y lockfile autorizados. Ejecuta npm ci cuando esté autorizado y resulte aplicable.

No actualices dependencias ni amplíes permisos unilateralmente.

## 6. Ejecución del paquete

Codex Cloud realiza análisis, implementación, refactorización, calidad técnica, pruebas unitarias, compilación, diseño de pruebas de navegador, diagnóstico, corrección y documentación.

Utiliza npm run validate para los controles técnicos integrados cuando corresponda.

GitHub Actions ejecuta las pruebas Playwright y axe-core aplicables sobre el candidato autorizado, mediante el workflow auxiliar estándar.

No dupliques ordinariamente los controles técnicos en Actions. No reinstaures supervisores, inventarios, colectores personalizados ni controles G01–G10.

Analiza los resultados de navegador y corrige defectos dentro del alcance autorizado. No declares PASS de pruebas ausentes, bloqueadas o no ejecutadas.

## 7. Seguridad y restricciones

Mantén la visibilidad privada, red restringida y mínimo privilegio. No amplíes accesos, expongas credenciales ni abras servicios públicos.

No desactives el sandbox de los navegadores ni debilites protecciones globales.

Utiliza servicios locales de loopback y previews privadas verificadas cuando corresponda. Detén los procesos temporales al finalizar.

Las autorizaciones de implementación, ejecución externa, consolidación Git y publicación son independientes.

Durante PT0, sigue exclusivamente el plan de transición vigente. No reactives PC04 ni CI-004. No inicies Fase 1 sin autorización expresa.

## 8. Documentación y consolidación

Actualiza los documentos maestros afectados de forma integrada y coherente. Registra decisiones, resultados, limitaciones y referencias de evidencias.

Utiliza informes estándar y conserva únicamente evidencias autorizadas.

Realiza commits, push e integración solo bajo autorización aplicable. Verifica el contenido remoto después de consolidar. No modifiques main ni publiques la web.

## 9. Resultado y aceptación

Entrega un informe con:

- Paquete, alcance y autorización.
- Rama y SHA inicial y final.
- Entorno y versiones.
- Cambios realizados.
- Pruebas ejecutadas y resultados PASS, FAIL o BLOCKED.
- Evidencias y referencias Git.
- Incidencias, limitaciones y limpieza.
- Documentos actualizados.
- Criterios de aceptación satisfechos y pendientes.

La aceptación corresponde a dirección. No amplíes el alcance ni inicies automáticamente el siguiente paquete.
