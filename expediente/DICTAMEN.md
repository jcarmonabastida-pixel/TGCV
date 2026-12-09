# LINUX-002 F.4.3 · Dictamen R04

**Favorable para revisión independiente.** R04 es una preparación local. El run técnico R02 48308368089 dio 9 PASS y V06a FAIL. La hipótesis de EXDEV en R02 permanece abierta porque la sonda no registró errno por operación ni la integridad individual. El run accidental 48308239409 en main quedó skipped, con el único job omitido. El expediente R03 se recuperó del commit ee0dc2c76edf51820d92eb89b9aa4508b4349dec, se validó su manifiesto y se reprodujeron ambos árboles originales antes de editar.

## Matriz de resolución

| Hallazgo | Resolución | Evidencia y límite |
|---|---|---|
| H01 | El estado vigente de Master Plan, Progress y Work Packages incorpora el resultado R02 y el estado de R04. Evidence Artifact Register integra el run y la custodia en el registro operativo. D y D.3, el dictamen previo a R02 y la divergencia de checkout quedan identificados como antecedentes. | Comparación de los cuatro maestros sobre la base documental, conservando los bloques históricos. La copia de custodia de R02 permanece privada y su depósito duradero sigue pendiente. |
| H02 | D01 verifica el perfil canónico completo: managed, filesystem restricted, network restricted, y exactamente las cinco entradas autorizadas. Coteja fase interna seccomp, cwd y namespaces de usuario y red. Registra perfil observado, esperado, verificaciones internas y discrepancias. Rechaza duplicados, extensiones, permisos adicionales y formas desconocidas. | Fuentes oficiales de Codex CLI 0.175.0, pruebas negativas y comparación del TOML sin cambios. No se ha observado aún el perfil del candidato en un runner hospedado. |
| H03 | Pruebas contra escritura exitosa, mutación de contenido/inodo, permisos extra, EXDEV engañoso, política incompleta o desconocida y evidencias faltantes. El agregado exige los 18 resultados, registros D01–D07 y dos inventarios independientes D08 coincidentes. | 11 unitarias, incluidas las cuatro originales. Regresiones R02 y R04: 26/27, B12 como único fallo preexistente. Bash, Python, YAML, TOML y actionlint PASS. YAML idénticos. |

## Criterio de interpretación de D01

Se examinó rust-v0.175.0, commit e238de1bcd1053af0d24da373a37391f5dd4df63. El compilador del perfil en core/src/config/permissions.rs mantiene la entrada especial minimal y las rutas explícitas. protocol/src/models.rs y protocol/src/permissions.rs definen el perfil managed, el tipo restricted y la serialización de sus entradas: se cotejan las rutas absolutas y su forma URI canónica. CLI debug_sandbox usa SandboxExecutables::Launcher, por lo que las ampliaciones de lectura del camino Executor en sandboxing/src/manager.rs y launch.rs no se aceptan como excepciones para este lanzamiento. Las capas internas de solo lectura y las máscaras de metadatos/daemon se materializan en la proyección LinuxMounts y bwrap.rs; no son permisos extra en el perfil serializado. linux_run_main.rs serializa ese perfil en la fase interna de seccomp. launcher.rs puede agregar verificaciones de montajes por descriptor al traducir ro-bind-fd; se registran como parámetros internos de comprobación, sin tratarlos como permisos. Se rechazan opciones de proxy o de red administrada en esta modalidad.

D01 es una comprobación del perfil observado y del encuadre del lanzamiento. D02 y las operaciones sintéticas comprueban por separado montajes e integridad. Las pruebas unitarias no sustituyen al runner. Un cambio en la representación canónica exige revisión antes de ampliar el validador.

No se modifica la política aprobada ni se acredita confinamiento hospedado. PT0 sigue abierto, Fase 1 no iniciada, DIAG-003 suspendido. No se autorizan integración, publicación ni ejecución desde este expediente.
