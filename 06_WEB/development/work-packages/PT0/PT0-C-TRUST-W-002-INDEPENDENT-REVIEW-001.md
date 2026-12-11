# PT0-C-TRUST-W-002 — revisión independiente de la segunda ejecución

**Fecha:** 2026-12-11. **Dictamen:** FAIL de la entrega terminal, causa específica todavía NO demostrada; R03 sin acreditación positiva. La evidencia disponible no demuestra una vulneración del aislamiento J04, ni permite afirmar que el proceso confinado se haya iniciado. No hay autorización adicional de despachos ni API.

## Evidencia contrastada directamente

- [Commit técnico 9b9901e95e2a0e174cb3f4517fab1120fbf95f32](https://github.com/jcarmonabastida-pixel/TGCV/commit/9b9901e95e2a0e174cb3f4517fab1120fbf95f32). GitHub informa un único archivo modificado, `web/feedback-poc/c_operational/hosted_prepare.sh`: reemplazo de dos referencias idénticas a `/dev/null` por dos ficheros npmrc vacíos, distintos y privados; el resto del comando permanece. El informe productor declara árbol `2be00f4287d65a41436d4ec75d3b79cbfa2b3fc4`; esta revisión no reconstruyó el árbol.
- [Run 48789461959](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48789461959), `workflow_dispatch`, branch `web/pt0-c-trust-witness`, SHA de ejecución exacto, intento 1, `completed/failure`, 13:10:50–13:11:44 UTC (54 s).
- Job `terminal` 149998364582: Gate, checkout, setup-node y **Prepare reviewed offline inputs on the outer runner** PASS; **Verify the terminal handoff and run J04** FAIL; limpieza de Chromium PASS; no publicación de artefactos. J01, J02 y C04_negative SKIPPED. Lista remota de artefactos: vacía.
- Log del job: npm añadió 562 paquetes y verificó Chromium 159.0.8154.6/revisión 1255 y perfil específico. A las 13:11:42 UTC: `PT0 hosted terminal stopped (CalledProcessError)` y exit 1. No figura en ese mensaje el comando, fase, código del subproceso ni salida que permita identificar el punto exacto. No atribuir el fallo a una guardia de seguridad sin más datos.
- [Informe productor W-002](PT0-C-TRUST-W-002.md), commit `8bbace0fe85935a9da79ef8240898b343f5c93ce`: evidencia y limitaciones, matriz R01–R05; declara coste estimado de runner de USD 0 y API USD 0. No se auditó extracto de facturación de forma independiente.

## Análisis de código revisado

En `web/feedback-poc/c_operational/hosted_terminal.py`, `main()` intercepta `subprocess.SubprocessError` y solo imprime la **clase** de la excepción. Hay dos zonas de subprocess relevantes antes de terminar el testigo: `witness()` invoca `fixtures.git(..., "apply", "--reverse", "--index", ...)`, `git(..., "write-tree")` y `git(..., "archive")`; `validate()` invoca el lanzador `launch_j04.py` con `check=True` y `capture_output=True`. Cualquiera de estas rutas puede producir `CalledProcessError`; la fuente exacta no está determinada. La reconstrucción local separada del árbol C03 no acredita que el Git del runner haya pasado.

En `launch_j04.py`, el lanzador oculta deliberadamente stdout/stderr del subprocess confinado y devuelve `J04 isolated execution unavailable or rejected` ante código no cero. `j04_entry.py` aplica los controles positivos de aislamiento, pero su ejecución no ha quedado confirmada. Hay que **mantener** la separación entre subproceso confiable, lanzamiento de aislamiento y diagnóstico del interior confinado; no imprimir stdout/stderr sin filtrar ni exponer datos del worker.

## Propuesta de continuidad técnica sin nuevo despacho

A) Reproducir de forma aislada y con árbol Git exacto la secuencia `fixture → git apply --reverse --index → write-tree → archive`, con las mismas versiones y entorno del runner. Revisar también el control de ruta/argumentos y las condiciones de `launch_j04.py`.

B) Añadir **solo al supervisor confiable** códigos de fase de una enumeración cerrada (p. ej. `WITNESS_FIXTURE`, `WITNESS_REVERSE_APPLY`, `WITNESS_TREE`, `WITNESS_ARCHIVE`, `J04_LAUNCH`, `J04_PROOF`) y salida segura `phase / error-class / returncode`. No incluir comando, paths absolutos, contenidos de stderr/stdout, tokens, variables sensibles, recibos ni material del candidato. Asegurar que un fallo en seguridad siga produciendo STOP; no habilitar fallback ni relajar guardias. La fase de `J04_LAUNCH` debe permitir distinguir `launch_j04.py` retornado con error de un error previo de Git. La presencia de fase no acredita J04.

C) Ejecutar pruebas de regresión sintéticas para todas las ramas de fallo; pruebas de sintaxis y verificación del diff. Comprobar que no hay cambios de arquitectura, AppArmor, caché offline, aislamiento, red, montaje o claves. Conservar exactos los dos runs fallidos y evidencias previas. Antes de otro despacho hospedado debe existir diagnóstico concreto y nuevo mandato.

**No aprobados ni ejecutados por esta revisión:** nuevo commit en `web/pt0-c-trust-witness`, despacho W, uso API, consumidores, productores C, publicación operativa, cambios de `main`/permisos/secretos/rulesets.

## Matriz de puertas

| Puerta | Dictamen |
|---|---|
| R01 | Ancla inerte; custodia privada y cotejo de huella pendientes. |
| R02 | Identidad, dispatcher y entrega a supervisor confirmados, no consumidores terminales de productores. |
| R03 | Aprovisionamiento npm/Chromium PASS; causa de `CalledProcessError` no aislada y J04 positivo pendiente. |
| R04 | Rama auxiliar publicada; rama operativa ausente, publicación protegida STOP. |
| R05 | API productiva STOP; ninguna inferencia observada. |

**Estado:** 5/9 despachos consumidos, cuatro productores C reservados, ninguno nuevo W autorizado; 0 USD API real reportados; PT0 abierto, Fase 1 no iniciada, C01–C04 y publicación operativa STOP.
