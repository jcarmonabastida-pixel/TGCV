# PT0-TRANS-04B · B.3.2 — Transferencia delimitada de evidencias (propuesta)
Estado vigente: AUTORIZADO. DEPÓSITO DETENIDO POR RECUPERACIÓN INCOMPLETA Y VERIFICACIONES DE DESTINO PENDIENTES.
## Objetivo temporal
Conservar antes de vencimiento 2026-12-17T17:45:01Z los originales verificables del run 48607741068, sin relanzar Actions ni ampliar el circuito.
## Fuentes
GitHub Actions run 48607741068; artifact 16432489826, ZIP original 896 bytes, SHA256 ffd23ed06a65d7b2ed5a28df2896daa8da49354fef3a76dc054d9ddfe4f54e69. J01 ID 149371281976 y su log por conector; run/jobs/artifact JSON, manifest.json del ZIP, hashes reportados en ficha B.3.2; ZIP agregado de logs HTTP 403, NO ACCESIBLE y no imprescindible si se conserva el único log de job ejecutado.
## Destino propuesto
Repositorio privado jcarmonabastida-pixel/TGCV-Evidence, rama de custodia vigente tras verificar permisos, commit esperado y políticas, ruta nueva 06_WEB/PT0/PT0-FEEDBACK-LINUX-002/B.3.2/run-48607741068/. No sobrescribir, sin secretos, límites de tamaño y contenido, sin modificar configuración GitHub Actions. Registrar origen, timestamps, identificador, pesos, SHA256, límites de acceso, manifest y método de recuperación. Recuperar cada objeto por commit exacto y verificar byte a byte/sha.
## Condición de seguridad
La configuración Actions de TGCV-Evidence es NO VERIFICADA por HTTP 403. Privacidad y ausencia de workflows/runs no prueban que Actions esté deshabilitado. Antes de depositar, solicitar confirmación administrativa verificable de la política requerida; si no está disponible, optar por destino alternativo autorizado con equivalentes controles, sin ampliar permisos ni presumir ausencia de riesgo. No usar TinyFish.
## Límites
Solo evidencias de B.3.2 ya recuperadas (ZIP original, manifest.json, log J01, run/jobs/artifacts JSON y SHA256SUMS + observación). Un único push supervisado dentro del destino aprobado, sin tocar TGCV técnico, main ni workflows; no se ejecutan nuevos despachos, no hay reconciliación de código. La recuperación de ZIP puede reintentarse como lectura si su hash/bytes no están disponibles en origen, nunca un run nuevo. STOP ante discrepancia, automatismo incompatible o transferencia no autorizada.


### Autorización expresa de Dirección — 2026-12-10
Autorizada custodia delimitada B.3.2 conforme a ficha 0c20a641f7fe2b44f46f5fe070a518eff0a6f3f7, manteniendo condiciones de seguridad y sin nuevos despachos. Depósito condicionado a verificación de política de destino; Actions NO VERIFICADA no equivale a deshabilitada. Sin cambios de permisos, código o main. Vencimiento artefacto 16432489826: 2026-12-17T17:45:01Z. Estado AUTORIZADO CONDICIONAL, pendiente depósito y relectura.


### Confirmación administrativa de Dirección — 2026-12-10
Dirección confirma expresamente haber comprobado en TGCV-Evidence > Settings > Actions > General que está seleccionada la opción Disable actions. Se satisface la condición administrativa de custodia mediante confirmación humana; no equivale a verificación independiente API, que sigue limitada. Puede continuar el encargo de custodia ya autorizado, sujeto al resto de controles de la ficha. Sin nuevos despachos ni cambios de permisos. Depósito pendiente de ejecución y relectura.

### Custodia B.3.2 · verificación parcial y depósito detenido — 2026-12-10

La autorización de Dirección `1c858fc3090af19569aaef72f0f42e48f25072be` permanece sin consumir. La confirmación administrativa `4956b607cbb8942c59521fdc41b7aac0b812e699` satisface la condición de Actions deshabilitado. Se verificaron privacidad, acceso del propietario y ausencia de la ruta autorizada en la rama `custody/pt0-recovery-01`, cabeza `a97c016ecfde5875dd75317d005c3923890ed32b`, sin workflows ni runs observados. La API devolvió HTTP 403 al consultar webhooks y reglas efectivas, por lo que esas comprobaciones siguen limitadas.

Se recuperaron el log J01 y los JSON del intento, jobs y artefactos con 4/4 SHA-256 coincidentes con la ficha B.3.2. GitHub anuncia para el artefacto `16432489826` 896 bytes, SHA-256 `ffd23ed06a65d7b2ed5a28df2896daa8da49354fef3a76dc054d9ddfe4f54e69` y vencimiento `2026-12-17T17:45:01Z`. La redirección de descarga y el acceso al archivo materializado desde Cloud devolvieron HTTP 403. Quedaron pendientes los bytes del ZIP original, la extracción y verificación de `manifest.json`, el depósito único y la relectura remota. Reanudar con los bytes originales por una vía de lectura autorizada y completar los controles de destino. B11 conserva su dictamen técnico y B.3 sigue en revisión humana.
