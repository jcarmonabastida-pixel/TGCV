# TGCV — Contrato operativo Work–Codex

Adaptación normativa del Protocolo-Work-Codex.md recibido en PT0-TRANS-06, aprobado por Dirección mediante D01–D06 el 11-12-2026. Aplicable a web. GitHub es autoridad. Véanse [Work Workflow](../TGCV_WEB_WORK_WORKFLOW.md) y [Codex Workflow](../TGCV_WEB_CODEX_WORKFLOW.md).

## Encargo

La adopción permanente de Work queda condicionada a acreditar comunicación automática bidireccional con Codex Cloud y beneficio operativo neto. El relevo humano es contingencia inicial; si es exclusivamente manual, Dirección coordina Codex directamente y utiliza Work puntualmente. Si es parcial, Dirección decide según beneficio neto. El piloto no bloquea el desarrollo autorizado.

El Initial Prompt autorizado, de solo lectura, precede a PT1.1, PT3.1 y PT4.1. Work intenta despacho, seguimiento y recepción automática del diagnóstico; registra sesión, canal, acuse, tiempos y evidencia, sin simular capacidades ni usar TinyFish o API de pago. Si falla, completar por dirección directa. Dirección acepta el diagnóstico y autoriza persistencia; cada sesión sucesora verifica su preflight. Durante ejecución autorizada acreditar concurrencia efectiva y realimentación automática. Medir carga humana, esperas, duplicación y retrabajo evitado. No añadir fases preparatorias.

Codex resuelve correcciones técnicas ordinarias y el coordinador las de coordinación; Dirección decide alcance, arquitectura relevante, riesgo, permisos y aceptación. Consolidar retornos, evitar fragmentación y controles duplicados. Registrar canal automático/manual de despacho y retorno, sesión, intento, acuse, tiempos y evidencias. No equiparar intercambio de archivos a control de sesiones. Mantener permisos separados.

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

Coordinador compara archivos abiertos, registra sesión, versión, hash y acuse. Codex acredita admisión, checkout, LB0, cambios ajenos, precedentes, interfaces y permisos. Separar desarrollo, Git remoto, Actions, gasto y publicación. Custodio integra cambios compartidos; cambios de base/interfaz bloquean consumidores afectados. No restaurar LB0 sin autorización.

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

Cotejar ID, revisión, base, candidato, archivos y huellas. Registrar faltantes; conservar retorno anterior y asignar intento nuevo. Difusión restringida o SHA divergente: detener afectado y escalar. QA verifica evidencias, exclusiones y custodia; Dirección acepta. Acuse no equivale a aceptación. Work registra restante, desfases, holguras, colisiones y revisión anterior. Consolidar únicamente con autorización y verificar contenido remoto exacto.
