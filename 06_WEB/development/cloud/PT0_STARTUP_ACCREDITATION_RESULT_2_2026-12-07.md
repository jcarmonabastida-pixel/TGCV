# PT0 — Segunda acreditación de inicio en Codex Cloud · 2026-12-07

**Resultado informado por Codex:** NO ACREDITADO (4 PASS, 1 FAIL, 5 BLOCKED). Informe facilitado por dirección; no se han inspeccionado directamente los diagnósticos internos de Codex Cloud. La referencia de partida `4059a7416a20efa12cb8274a9e3881f78cdc47b8` ha sido contrastada con el HEAD remoto de la rama al registrar el informe.

## Alcance y entorno

- Repositorio: `jcarmonabastida-pixel/TGCV`.
- Rama autorizada: `strategy/tgcv-web-master`.
- Checkout inicial de la tarea nueva: `/workspace/TGCV`, rama `work`, HEAD `eb17f40493f16f597774ae9dfbb0bdbc0b5a61e5`; remoto `https://github.com/jcarmonabastida-pixel/TGCV.git`; árbol inicial limpio según informe.
- Checkout final: rama `strategy/tgcv-web-master`, HEAD `4059a7416a20efa12cb8274a9e3881f78cdc47b8`; índice y árbol limpios; sin upstream, verificación explícita de referencia remota; refspec predeterminado limitado a main.
- No se reutilizó el checkout fallido de la primera acreditación.

## Resultados por control (clasificación original)

| Control | Resultado informado | Evidencia y límite |
|---|---|---|
| C01 · Script de diagnóstico | BLOCKED | No se obtuvo historial de diagnósticos (`not_found`, cero registros). Se recuperó `setup.sh` v2 desde el SHA autorizado, pero no consta su ejecución automática. |
| C02 · Orden script/habilidad | BLOCKED | Sin registro de eventos de arranque. La habilidad se leyó y aplicó por instrucción expresa de la tarea, no se verificó su activación automática. |
| C03 · Repositorio y checkout inicial | PASS | Checkout nuevo en `/workspace/TGCV`, remoto correcto, `work` en `eb17f40493f16f597774ae9dfbb0bdbc0b5a61e5`, limpio. |
| C04 · Selección automática de rama | BLOCKED | Selección explícita correcta con fetch de refspec y `git switch --no-track -c`, reflog de `work` a rama autorizada; no acreditado que ocurra durante el arranque automáticamente. |
| C05 · Correspondencia de HEAD | PASS | HEAD y `refs/remotes/origin/strategy/tgcv-web-master` iguales al SHA autorizado. |
| C06 · Integridad del árbol | PASS | Índice y árbol limpios antes y después; sin diferencias. |
| C07 · Fuentes normativas | PASS | Recuperados ambos AGENTS, Master Plan, Workflow, Technical Baseline, Work Packages, Progress y ficha PT0 desde SHA autorizado. |
| C08 · Versiones | FAIL | Node `v24.22.3`, npm `11.19.1`, Git `2.56.1`. Informado como FAIL por diferencia respecto a las versiones locales históricas `v22.23.5` y `10.9.9`. **Revisión documental independiente:** Technical Baseline §2 establece `Node.js requerido >=22.23.4`, satisfecho por `24.22.3`. Las versiones 22.23.5/10.9.9 registran entorno anterior, no fijación exacta obligatoria para Cloud; no se ha probado compatibilidad de dependencias ni instalación. La clasificación original FAIL se conserva sin reescribirla como PASS. |
| C09 · Manifiesto y lockfile | BLOCKED | Comprobación no ejecutada tras parada en C08. |
| C10 · Restricciones | BLOCKED | Revisión integral interrumpida; último estado limpio y tareas limitadas a lectura y Git autorizado. |

## Valoración y decisión de continuidad propuesta

El procedimiento corregido de selección de rama funciona **por aplicación explícita** y preserva integridad, pero su automatización no está acreditada. La ausencia de logs de arranque no demuestra que script o habilidad no se ejecutasen; tampoco demuestra que sí lo hicieran. No equiparar diagnóstico `not_found` con fallo probado del script.

La discrepancia de versiones no basta para justificar actualización del runtime: Node cumple el mínimo documental. npm 11.19.1 no se ha contrastado aún contra instalación reproducible; el requisito de npm exacto no figura como bloqueo explícito en la tabla de arquitectura/versión de §2. C08 requiere reclasificación formal por los responsables del criterio de aceptación, no una sustitución retroactiva del informe de Codex.

No realizar una tercera acreditación completa ni crear más infraestructura de arranque sin decidir antes si la autonomía de Codex Cloud es un requisito indispensable o si una tarea explícitamente iniciada con una ficha Git verificable satisface el modelo operativo. Completar C09/C10 en un paquete acotado solo tras nueva autorización. No iniciar F1, instalar dependencias, modificar código, desplegar ni ampliar permisos en virtud de este informe. Conservar evidencia de ambas tentativas y evaluar valor neto de Codex frente al coste de supervisión.

**Estado:** PT0 — procedimiento de inicio NO ACREDITADO, sin aceptación formal. Registro documental del segundo resultado; no ejecución técnica adicional.
