# PT0 — Resultado de acreditación de inicio Cloud · 2026-12-07

**Dictamen:** NO ACREDITADO. Informe de Codex Cloud recibido de dirección; los datos del checkout provienen de ese informe y no han sido inspeccionados independientemente en la sesión Cloud. GitHub verificó que `strategy/tgcv-web-master` apuntaba a `08974c6bdeccff02a219e81184c6ae4ac58c558c` al registrar este resultado.

## Resultado C01–C10

| Control | Estado | Evidencia reportada |
|---|---|---|
| C01 Script provisional | BLOCKED | No hubo logs de ejecución al inicio; no se relanzó tras el incidente |
| C02 Orden script/habilidad | BLOCKED | Copia versionada aplicada por instrucción; sin evidencia de activación automática ni orden |
| C03 Checkout inicial | PASS | `/workspace/TGCV` raíz Git, remoto correcto, `work` y árbol inicialmente limpio en `eb17f40493f16f597774ae9dfbb0bdbc0b5a61e5` |
| C04 Rama autorizada | FAIL | Remoto `origin/strategy/tgcv-web-master` recuperado, pero `git switch --track` falló: `fatal: cannot set up tracking information; starting point 'origin/strategy/tgcv-web-master' is not a branch`; refspec de fetch configurado solo para main |
| C05 HEAD autorizado | FAIL | HEAD siguió en `work`, `eb17f40493f16f597774ae9dfbb0bdbc0b5a61e5`; referencia autorizada `08974c6bdeccff02a219e81184c6ae4ac58c558c` |
| C06 Integridad | FAIL | Tras fallo: 193 cambios preparados respecto a HEAD; índice y árbol de trabajo iguales al commit autorizado según informe |
| C07 Documentación | PASS | Recuperados AGENTS raíz y web, Master Plan, Workflow, Technical Baseline, Work Packages y Progress desde SHA autorizado |
| C08 Versiones | PASS | Node 24.22.3, npm 11.19.1, Git 2.56.1; Node cumple mínimo de package.json pero no coincide con línea base registrada |
| C09 package/lock | PASS | Ambos presentes; blobs reportados `61e3d5cbc7a7f7893340b319fd708e79ebdb145a` y `89eef82e079c0573283545e4e70e346d1f0267e3` |
| C10 Restricciones | FAIL | Cambio no deseado del índice y árbol tras operación de rama. Sin instalación, pruebas, ampliaciones, commits, pushes, PR, F1 ni despliegue reportados |

**Balance:** 4 PASS, 4 FAIL, 2 BLOCKED.

## Análisis y restricciones

- Hallazgo: rama de inicio `work` (no `main`), con HEAD de `origin/main`; la instrucción `git switch --track` falló porque el refspec local solo mapeaba `main`, aunque se recuperó una referencia remota manual.
- La preparación del checkout no debe modelarse como una transición atómica garantizada. Debe haber comprobaciones posteriores incluso en rutas de error.
- **No ejecutar** `git reset --hard`, `git clean`, `git switch -f`, `git stash`, nuevas tentativas de `git switch`, ni instalaciones hasta conservar evidencia y autorizar recuperación; la ausencia de cambios previos observada no equivale a una autorización general para descartar el estado actual.
- Corrección propuesta, aún no autorizada para ejecución: usar una estrategia de cambio de rama compatible con refspecs limitados y versiones de Git, basada en verificar el objeto commit y crear/seleccionar rama local sin depender de que el destino sea reconocido como remote-tracking branch; configurar upstream por separado solo cuando sea seguro y comprobable; verificar HEAD, índice, árbol y diferencias desde el inicio hasta cierre. No modificar la configuración de fetch global automáticamente.
- Recuperación propuesta en la misma tarea Cloud: primero inspección de solo lectura y copia de evidencia fuera del checkout según las capacidades existentes. Antes de cualquier operación correctiva obtener autorización expresa con procedimiento y criterios de reversión específicos. Preferir entorno Cloud nuevo y aislado para repetir acreditación si se requiere eliminar ambigüedad, sin dar por recuperado el checkout afectado.
- Resultado de C01 y C02: no existe prueba de ejecución automática del script ni de activación automática de la habilidad. Un texto disponible para el agente no equivale a un hook de arranque automático.
- El informe aporta una fotografía del checkout al cierre; no implica que el entorno siga existiendo ni que su estado sea persistente entre tareas.

## Próxima decisión

PT0 permanece **NO ACREDITADO**, sin aceptación de cierre. Acción siguiente: aprobar por separado el procedimiento de recuperación del checkout afectado, revisar la configuración de Cloud e instrumentar evidencias de arranque; después autorizar nueva acreditación delimitada con una referencia Git nuevamente fijada. No se autoriza instalación, validación de proyecto, F1 ni publicación.

Referencia inicial de acreditación: [PT0_STARTUP_ACCREDITATION.md](PT0_STARTUP_ACCREDITATION.md).
