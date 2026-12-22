# TGCV — Contrato de encargo y retorno Dirección–Codex

Adaptación normativa del Protocolo-Work-Codex.md recibido en PT0-TRANS-06, aprobado por Dirección mediante D01–D06 el 11-12-2026. Actualizado por DEC-WEB-GOV-002: Dirección coordina directamente a Codex; Work puede apoyar la preparación y el análisis, sin intermediación obligatoria. Aplicable a web. GitHub es autoridad. Véanse [Work Workflow](../TGCV_WEB_WORK_WORKFLOW.md) y [Codex Workflow](../TGCV_WEB_CODEX_WORKFLOW.md).

## Encargo

Codex resuelve correcciones técnicas ordinarias dentro del alcance autorizado; Dirección decide alcance, arquitectura relevante, riesgo, permisos y aceptación. Consolidar retornos, evitar fragmentación y controles duplicados. Registrar sesión, intento, acuse y evidencias. Mantener permisos separados.

```yaml
id: ID estable de WBS
revision_ficha: versión y huella del contenido
autorizacion: referencia, alcance, permisos y caducidad si aplica
repositorio: propietario/repositorio
base: SHA exacto y referencia LB0 verificada
rama_propuesta: nombre por aprobar y rama de integración
predecesores_aceptados: IDs y SHA o acta de cada uno
archivos_exclusivos: lista exacta y custodio
interfaces: ID, versión, productor, consumidor, pruebas de contrato
fuentes: revisión por dominio y restricciones de acceso
entregables: artefactos, clasificación, destinos autorizados
pruebas: comandos locales y suites hospedadas si autorizadas
limites: exclusiones, coste, disparadores y límites de datos
cierre: condiciones, evidencias y órgano de aceptación
```

Dirección compara archivos abiertos, registra sesión, versión, hash y acuse. Codex acredita admisión, checkout, LB0, cambios ajenos, precedentes, interfaces y permisos. Separar desarrollo, Git remoto, Actions, gasto y publicación. Custodio integra cambios compartidos; cambios de base/interfaz bloquean consumidores afectados. No restaurar LB0 sin autorización.

## Retorno

```yaml
id: mismo ID de WBS
revision_ficha: versión recibida
sha_base: SHA admitido
sha_candidato: SHA exacto o estado sin candidato
diff: resumen y localización verificable de cambios
pruebas: comando o suite, resultado, cobertura, exclusiones y run/intento
evidencias: rutas, hashes, clasificación y destino
incidencias: bloqueo, causa, alcance y acción
real: horas humanas, tiempo activo de agente y tiempo transcurrido
restante: horas humanas, horas agente, días y esperas previstos
coste: medido o desconocido
decision_requerida: aceptar, corregir, desbloquear o resolver alcance
```

Cotejar ID, revisión, base, candidato, archivos y huellas. Registrar faltantes; conservar retorno anterior y asignar intento nuevo. Difusión restringida o SHA divergente: detener afectado y escalar. QA verifica evidencias, exclusiones y custodia; Dirección acepta. Acuse no equivale a aceptación. Dirección registra restante, desfases, holguras, colisiones y revisión anterior. Consolidar únicamente con autorización y verificar contenido remoto exacto.

## Efecto en el seguimiento

Aplicar [DEC-WEB-TRACK-007](../work-packages/TRACK-002/DEC-WEB-TRACK-007.md) dentro del mismo retorno. Indicar ID, fecha, fuente y SHA, estado anterior y resultante, aceptación, cierre, integración, próxima actuación, bloqueo y decisión pendiente. Si hay variación de previsión, identificar su revisión y motivo. Quien consolida añade SHA del corte y resultado de la comprobación remota y del visor, o motivo de ausencia de cambio e incidencias. Reutilizar los datos del retorno sin exigir un expediente paralelo.

## Retorno de despacho QA asíncrono · DEC-WEB-GOV-004 (2026-12-22)

Adicionalmente al contrato precedente, registrar en el encargo las previsiones separadas de implementación y validación, suites/perfiles autorizados, responsable de seguimiento (Dirección), criterios de reactivación y límites/reserva. Tras el despacho autorizado, el retorno deberá contener como mínimo ID del encargo, SHA técnico y rama, workflow/modo/perfiles, IDs/enlaces de runs e intento, pruebas locales realizadas, alcance/oráculos/exclusiones, evidencia disponible, estado pendiente de QA y próxima actuación. Con ese retorno termina o queda suspendida la ejecución activa de Codex; Actions continúa sin monitorización de Codex. Dirección recupera evidencias, consulta resultados y autoriza únicamente actuaciones que lo requieran. Ante fallos, conservar el histórico y vincular cada corrección y revalidación a sus SHA y alcance. No confundir retorno de despacho con PASS, aceptación o cierre. Aplicar [DEC-WEB-GOV-004](../TGCV_WEB_DEVELOPMENT_DECISION_REGISTER.md#dec-web-gov-004--validación-asíncrona-y-separación-de-consumo--2026-12-22--aprobada-por-dirección) sin rebajar garantías ni permisos.
