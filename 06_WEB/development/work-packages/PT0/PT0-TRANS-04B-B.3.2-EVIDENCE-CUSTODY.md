# PT0-TRANS-04B · B.3.2 — Transferencia delimitada de evidencias (propuesta)
Estado: PENDIENTE DE AUTORIZACIÓN DE DIRECCIÓN. NO ejecutar transferencia por esta ficha.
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
