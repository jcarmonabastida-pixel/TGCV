# PT0 — Acreditación del procedimiento de inicio en Codex Cloud

Estado vigente: dos ejecuciones históricas NO ACREDITADAS bajo el criterio original; dirección aprueba DEC-PT0-CLOUD-002, inicio explícito verificable. Sin aceptación de PT0. Primera ejecución: 4 PASS, 4 FAIL, 2 BLOCKED. Véase [informe de resultados de 2026-12-07](PT0_STARTUP_ACCREDITATION_RESULT_2026-12-07.md).

## Ficha operativa histórica (criterio original)

| Campo | Especificación |
|---|---|
| Identificador | PT0 — Acreditación de inicio Cloud |
| Objetivo | Verificar la inicialización automática del entorno |
| Alcance | Inspección, selección de rama y comprobaciones no destructivas |
| Exclusiones | Instalación, modificación de código o documentación desde Codex, pruebas del proyecto, ampliación de permisos, commits, push, PR, publicación y despliegues |
| Fuentes | setup.sh, startup-skill.md y documentación vigente en GitHub |
| Dependencias | Entorno TGCV configurado |
| Entregables | Informe único con evidencias de C01–C10 |
| Validación | Controles indicados abajo |
| Aceptación | Todos los controles PASS y aceptación expresa de dirección |
| Consolidación | Persistencia de resultados en GitHub tras revisión y autorización |

Repositorio: jcarmonabastida-pixel/TGCV. Rama autorizada: strategy/tgcv-web-master. Referencia de partida: HEAD remoto fijado por ChatGPT después de persistir esta ficha y antes de iniciar la tarea; comunicar el SHA completo en el mensaje de ejecución. No sustituirlo unilateralmente.

## Procedimiento

Aplicar [setup.sh](setup.sh), [startup-skill.md](startup-skill.md) y el [Plan Maestro](../TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md). Ejecutar autónomamente dentro del alcance autorizado; preservar el checkout, detenerse ante discrepancias y no instalar dependencias. Registrar evidencias observables, distinguiendo lo observado de lo inferido. No atribuir ejecución automática a la habilidad si solo se ejecutó por instrucciones de la tarea.

| Control | Comprobación |
|---|---|
| C01 | Ejecución del script provisional de diagnóstico |
| C02 | Orden efectivo entre script y habilidad de inicio |
| C03 | Identidad del repositorio y checkout inicial |
| C04 | Selección automática de la rama autorizada |
| C05 | Correspondencia de HEAD con referencia autorizada |
| C06 | Integridad del árbol de trabajo |
| C07 | Recuperación de AGENTS.md y documentación vigente |
| C08 | Versiones disponibles de Node, npm y Git |
| C09 | Disponibilidad del manifiesto y lockfile |
| C10 | Cumplimiento de restricciones y ausencia de modificaciones |

## Entregable y cierre

Informe único con resultado PASS, FAIL o BLOCKED por control, evidencia concreta, rama y SHA iniciales y efectivos, incidencias y estado final. Si no se dispone de logs o evidencia del orden real, declarar BLOCKED el control correspondiente. Si la rama inicial ya es la autorizada, no simular un cambio: registrar que la transición desde main no ha sido acreditada. No declarar aceptación ni iniciar otro paquete. ChatGPT y dirección revisarán el informe y consolidarán los resultados en GitHub.

## Segunda acreditación — autorización de dirección, 2026-12-07

Autorizada expresamente. Repetir C01–C10 en una tarea nueva y aislada, sin reutilizar el checkout fallido. Aplicar setup.sh v2 y startup-skill.md corregido, confirmados como guardados en Cloud por dirección. Mantener las exclusiones originales. Fijar HEAD remoto tras persistir esta autorización y el seguimiento. Registrar evidencia real de arranque y activación; no confundir lectura explícita con activación automática. Comprobar rama, SHA, índice y árbol limpio; ausencia de upstream no impide la comparación explícita con la referencia remota recuperada. No instalar ni modificar archivos del proyecto. Evaluar fiabilidad, autonomía, continuidad, seguridad y eficiencia antes de decidir continuidad de Codex. Estado: segunda ejecución autorizada, pendiente de resultado y aceptación.

## Segunda acreditación — resultado recibido el 2026-12-07

**NO ACREDITADO (4 PASS, 1 FAIL, 5 BLOCKED, clasificación original de Codex).** Informe completo y reconciliación documental: [segunda acreditación](PT0_STARTUP_ACCREDITATION_RESULT_2_2026-12-07.md). La transición de `work` a la rama autorizada y el estado limpio se comprobaron en la tarea de Cloud tras aplicar explícitamente la habilidad; no existe evidencia de activación automática de la habilidad ni ejecución de `setup.sh` v2. Node 24.22.3 cumple el requisito `>=22.23.4` de Technical Baseline; la divergencia respecto al runtime histórico no demuestra incompatibilidad, aunque se conserva C08=FAIL tal como fue informado. C09 y C10 no completados. No autorizar tercera acreditación completa ni cambios de versiones por esta discrepancia. Resolver si el inicio automático constituye requisito estricto antes de modificar los criterios, y separar cualquier nueva autorización. PT0 sin aceptación; F1 sin autorización.

## Criterio vigente — DEC-PT0-CLOUD-002

Dirección aprueba inicio explícito por paquete; C01/C02 no son condiciones obligatorias de aceptación futura, sin alterar los resultados históricos. C04 exige selección efectiva verificable, no activación automática; la segunda ejecución aporta evidencia favorable junto con C03/C05/C06/C07. C08 requiere comprobar requisitos reales de runtime y dependencias, no igualdad con versiones históricas; C09/C10 deben completarse. No se declara acreditación ni aceptación por esta decisión. Próximo paquete acotado: verificar manifiesto/lockfile, requisitos efectivos, restricciones y cierre del checkout; autorización separada. Instalación y pruebas de proyecto requieren autorización específica posterior. No repetir acreditación completa ni desarrollar infraestructura adicional de arranque.

## Comprobaciones residuales C08–C10 — autorización 2026-12-07

Dirección autoriza exclusivamente completar C08–C10 mediante inicio explícito conforme a DEC-PT0-CLOUD-002. Recuperar rama strategy/tgcv-web-master y SHA fijado tras consolidación documental; verificar checkout y fuentes. C08: contrastar versiones efectivas con engines del manifiesto y del lockfile, distinguir requisitos obligatorios, opcionales y compatibilidad empírica pendiente. C09: comprobar existencia, identidad Git, formato y coherencia de dependencias directas manifiesto/lockfile. C10: verificar restricciones, HEAD, índice y árbol final limpios. Entregar informe único con evidencias, PASS/FAIL/BLOCKED y límites. No repetir C01–C07 salvo controles previos imprescindibles; no instalar, ejecutar pruebas, modificar archivos, ampliar permisos, commit, push, PR, publicar ni iniciar F1. Detener ante discrepancia de seguridad o integridad. Aceptación posterior expresa.

## Resultado comprobaciones residuales C08–C10 (2026-12-07)

[Informe de Codex y límites de evidencia](PT0_STARTUP_CHECKS_C08_C10_RESULT_2026-12-07.md): **C08 PASS, C09 PASS, C10 PASS; 0 FAIL, 0 BLOCKED** en el paquete residual autorizado. Rama y SHA `96019d0549c9c501e484668d0fad51eaccb8d030` coincidentes, checkout limpio; 15/15 dependencias directas coherentes entre manifiesto y lockfile. Observación: `@img/sharp-win32-ia32@0.35.6` es opcional, exclusiva de Windows ia32, inaplicable al Cloud Linux x64; no bloquea estos controles. Los resultados históricos de las acreditaciones primera y segunda se conservan sin modificación. El inicio explícito se ha demostrado para comprobaciones y cambio seguro de rama; su **aceptación formal** sigue reservada a dirección. La instalación y validaciones empíricas del proyecto en Cloud, la operacionalización integral y el cierre global de PT0 permanecen pendientes, así como PT0.7 (auditoría 14/14). No se autoriza instalación, pruebas, F1 ni publicación mediante este registro.

## Aceptación formal del inicio explícito — 2026-12-07

Dirección acepta expresamente el procedimiento de inicio explícito conforme a DEC-PT0-CLOUD-002. C03–C07: evidencia favorable de selección efectiva, contexto e integridad; C08–C10: PASS en paquete residual; C01–C02 no exigibles bajo criterio vigente. Se cierra exclusivamente el bloque de acreditación del inicio explícito. PT0 global permanece abierto. Preparar instalación reproducible y validaciones técnicas en Cloud para autorización separada; no autorizar ejecución, cambios técnicos, F1 ni publicación por esta aceptación.
