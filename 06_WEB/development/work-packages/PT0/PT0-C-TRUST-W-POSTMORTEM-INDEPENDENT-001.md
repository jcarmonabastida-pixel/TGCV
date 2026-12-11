# PT0-C-TRUST-W-POSTMORTEM-INDEPENDENT-001 — Incidente técnico npm y continuidad

**11 de diciembre de 2026 · revisión independiente del run 48786842075.** El resultado no acredita J04: **FAIL en el aprovisionamiento previo**. No constituye evidencia de fallo de la frontera confinada J04.

## Hechos reproducidos mediante API/lector de GitHub

- Run [48786842075](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48786842075): evento `workflow_dispatch`, branch `web/pt0-c-trust-witness`, commit `9c09604cfe57215eac1148ce7f6760df984c3f3d`, `run_attempt=1`, estado `completed/failure`, creado 12:54:46Z, actualizado 12:55:21Z (**35 segundos**).
- Job `terminal` [149989308849](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48786842075/job/149989308849): Gate, checkout y setup-node PASS; `Prepare reviewed offline inputs on the outer runner` FAIL; J04, limpieza condicionada y publicación de artefacto SKIPPED. J01, J02 y C04_negative SKIPPED.
- Log del job, 12:55:18Z: `Exit prior to config file resolving`, `double-loading config "/dev/null" as "global", previously loaded as "user"`, exit code 1.
- La relectura del archivo técnico exacto `web/feedback-poc/c_operational/hosted_prepare.sh` (blob `b8db175a4978174241d2e83b626e4620156c2a7c`) confirma `npm ci ... --userconfig /dev/null --globalconfig /dev/null`.
- El [informe de producción](PT0-C-TRUST-W-001.md), commit `60232b450a58f97d114ad7af3bc6e0ebeb03615a`, registra cero artefactos, cero API y coste estimado de cómputo USD 0 en runner público estándar; este revisor no cotejó independiente un extracto de facturación.

## Corrección propuesta, aún no autorizada para publicación/ejecución

Sustituir las dos rutas idénticas por ficheros diferentes, vacíos y de permisos 0600, creados en el staging privado del runner **antes del npm ci**:

```bash
: > "$stage/home/npm-user.npmrc"
: > "$stage/home/npm-global.npmrc"
chmod 600 "$stage/home/npm-user.npmrc" "$stage/home/npm-global.npmrc"
env -i "PATH=$PATH" "HOME=$stage/home" CI=1 npm ci --ignore-scripts --no-audit --no-fund \
  --userconfig "$stage/home/npm-user.npmrc" --globalconfig "$stage/home/npm-global.npmrc" \
  --engine-strict --strict-peer-deps --include=optional --cache "$stage/cache"
```

Preservar `env -i`, HOME privado, caché nueva, hash del lockfile, opción `--ignore-scripts`, versiones fijadas y ausencia de credenciales. Preflight local **sin despacho**: comprobar que la combinación es aceptada por npm 10.9.9 sin doble carga, que no hereda credenciales, que los dos paths son distintos, que script conserva controles de AppArmor/Browser y que el diff es exactamente el focal autorizado. El éxito de esta comprobación no probaría todavía J04 hospedado. Revisar además condiciones posteriores del mismo `hosted_prepare.sh` para detectar problemas evidentes antes de otro run, sin modificar silenciosamente otros componentes.

**No aplicar de forma automática:** este dictamen es autorización de diagnóstico, no nueva publicación técnica, reintento ni ejecución. El único W se agotó. La continuidad requiere delimitación expresa para un nuevo commit en la rama auxiliar y un **nuevo despacho**, no rerun del intento 1 ya fallido. Si se autoriza, el nuevo ensayo debe tener identificador/nonce, SHA y evidencia propios; conservar inmutable la evidencia histórica.

## Estado

**4/8 despachos consumidos**, cuatro productores reservados; ningún nuevo W autorizado; J04 positivo pendiente; C01–C04 y publicación operativa STOP, API real 0/10 USD; PT0 abierto y Fase 1 no iniciada. No cambiar main, secretos, permisos ni rulesets.
