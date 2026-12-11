# PT0-C-MOUNT-CONTRACT-001 — especificación y decisión de entorno

DEC-PT0-C-MOUNT-CONTRACT-001: Dirección aprueba expresamente («Sí», 2026-12-11) auditoría estática, evaluación de entornos, diseño M01–M07 y persistencia documental, coste incremental cero. No autoriza aprovisionar VM, contratar, modificar código técnico, despachar Actions, API real ni relajar aislamiento.

## Base y auditoría
Base técnica 6c5a26d4606a57ca74fe3e2458f4e0dbbabd5260, árbol 43ed7475d54c1fce6621784ae1de7368ad380bc6. [Resultado anterior](PT0-C-INTEGRATED-HOSTED-001.md). Run 48810972658 FAIL WORKER_MOUNTS/REJECTED/NA. Lectura estática de launch_j04.py y j04_entry.py: H01 existencia de /run,/root,/home,/workspace; H02 FD >2 o socket; H03 punto exacto ausente o sin ro en mountinfo. Ninguna causa histórica demostrada. El launcher usa close_fds, DEVNULL, captura de salida, unshare-all, cap-drop ALL, clearenv y binds ro; ello no acredita su efecto. Chromium bajo /usr/local/lib implica bind anidado. Revisar también escapes de mountinfo, montajes superpuestos, symlinks y diferencia entre directorio vacío y exposición real; preservar rechazo vigente. El testigo se invoca antes y durante revalidación; no equiparar PASS parcial con resultado final.

## Selección de entorno
Preferencia condicional: VM privada desechable Ubuntu 24.04, sin credenciales ni datos reales. Hyper-V local: candidato sin coste incremental si licencia, virtualización, RAM/disco y acceso disponibles; no comprobados. WSL2: útil para lógica estática, no equivalente por kernel/política. Codex Cloud: bloqueo previo de UID/AppArmor, no sustituye prueba positiva. VM cloud: disponibilidad, precio y acceso no acreditados; no contratar. Actions estándar: destino final, no usar para diagnóstico repetitivo. Worker dedicado: alternativa arquitectónica si incompatibilidad demostrada. Ningún entorno seleccionado definitivamente ni aprovisionado. Verificar versión/arquitectura/kernel/configuración, Bubblewrap de distribución, AppArmor efectivo y sysctl, UID/GID, seccomp, imagen y paquetes, Node/npm y hash Chromium, topología de montajes, límites y red. Registrar diferencias y justificar su relevancia; no declarar equivalencia por versión Ubuntu solamente.

## Matriz de pruebas (diseño, NOT RUN)
M01: reproducir candidato intacto; instrumentación diagnóstica separada, enumeraciones acotadas sin rutas sensibles ni contenido; distinguir H01/H02/H03, ausencia vs rw; no modificar guardas.
M02: inventario comparativo de plataforma y procedencia, manifiesto de versiones y hashes; STOP si diferencia crítica no resuelta.
M03: casos positivos de todos los binds ro, incluidos bundle Chromium anidado; negativos independientes de ruta prohibida, montaje ausente y rw con datos sintéticos; comprobar ausencia de exposición y escritura efectiva denegada.
M04: stdio esperado, descriptor extra y socket sintéticos como negativos; comprobar cierre efectivo, no ocultar FDs.
M05: namespaces distintos, AppArmor exacto, CapEff=0, NoNewPrivs=1, filtros seccomp y negativos; sin desactivar controles.
M06: cadena completa con fixture y TAR exactos, caché íntegra, instalación offline, egreso IPv4/IPv6 denegado, Chromium confinado, validación final y evidencia positiva ligada a identidad; STOP separado ante cualquier rechazo.
M07: informe reproducible, comparación con destino, costes, límites, riesgos y decisión viable/no viable/inconclusa. PASS VM no cierra R03 hospedada.

## Evidencia y puertas
Manifiesto de entorno, matriz por caso, trazas saneadas, hashes y resultados positivos/negativos separados; custodia privada, sin secretos. Antes de ejecución futura exigir decisión explícita sobre entorno, coste, instrumentación y límites. No nuevo despacho automático. 7/11 consumidos, cuatro productores reservados, API real 0 USD reportado. R03 abierta, C01–C04 y publicación operativa STOP, PT0 abierto, F1 sin iniciar.
