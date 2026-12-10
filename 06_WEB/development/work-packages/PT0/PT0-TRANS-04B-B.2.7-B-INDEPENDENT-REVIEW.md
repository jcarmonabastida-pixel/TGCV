# PT0-TRANS-04B · B.2.7-B — Revisión independiente del expediente B.2.7-A

**Fecha:** 2026-12-10. **Dictamen:** APTO CONDICIONADO PARA PREPARAR B.3, exclusivamente en revisión documental, integridad y análisis estático. No equivale a aprobación de ejecución B.3, aceptación técnica final ni cierre B.2.

## 1. Autoridad y objeto

- Encargo B.2.7-A autorizado en `06_WEB/development/PT0-TRANS-04B-B.2.7-A.md`, commit `26629de52987008c8244f1090ded2be346b55f48`. Ficha B.2.7 original `55c777d32973902095025bd3dde7e0066c670b3b`.
- Expediente recibido de [TGCV-Exchange/main, commit 02e57da](https://github.com/jcarmonabastida-pixel/TGCV-Exchange/commit/02e57da1137cef32e868df194978e2bda52680d5): `PT0/TRANS-04B/B.2.7-A/PT0-TRANS-04B-B2.7-A-review.tar.gz`.
- Base técnica exigida y cabeza remota `web/pt0-feedback-poc` comprobada: `e3c9c84cf36f3b2bbe73bc4a0bdc3cca0d70928f`. Parche no integrado, sin commit ni push del candidato.

## 2. Recepción independiente e integridad

| Control | Verificación independiente |
|---|---|
| Repositorio y alcance | TGCV-Exchange privado, rama main; commit contiene exactamente un archivo en la ruta autorizada. |
| Recuperación | Descarga desde commit exacto mediante conector GitHub, reconstrucción binaria desde base64 y descompresión gzip/tar en la sesión de revisión. |
| Tamaño | 37262 bytes, coincide con la declaración. |
| SHA-256 exterior | `06b2b0d2c5acaf40a7e9fbfeadf30d36304536aa4bf5f7be035745459c84c75e`, recalculado y coincidente. |
| Contenido | 20 miembros tar: E01–E07 y SHA256SUMS. |
| Integridad interior | 19/19 sumas SHA-256 de SHA256SUMS recalculadas y coincidentes. |
| GitHub Actions | Consulta de runs de evento push asociados al commit: cero. No sustituye a una inspección administrativa de la configuración. |

## 3. Revisión estática del candidato

Se ha inspeccionado directamente el parche `E01-candidate.patch`, 95484 bytes, con 13 rutas modificadas o añadidas exclusivamente en `web/feedback-poc/`. Inventario E01, matriz E02, contraste E03 y evidencia E05 coherentes con las cuatro líneas CF.

| Control | Evidencia inspeccionada | Límite |
|---|---|---|
| CF01 · SEG02 | `linux/b_policy.py`, `linux/b_correct.sh`, `b_sandbox.py`, `linux/b_probe.py`; filtro sellado, restricción explícita AF_INET/AF_INET6 y control positivo exterior; registro local de aplicación del filtro a sonda inocua. | Aplicación efectiva de seccomp/Bubblewrap y etiqueta AppArmor en Ubuntu hospedado sin demostrar. |
| CF02 · SEG03 | `linux/b_probe.py`, `linux/b_observe.py`, `b_sandbox.py`; D03–D08, metadatos/identidad, snapshots externos, montajes, FDs, canario sintético y política global. | Denegaciones reales dentro del namespace y comparación exterior en runner compatibles pendientes. |
| CF03 · SEG04 | `b_sandbox.py`, `linux/b_correct.sh`, `templates/feedback.yml`; plazos, procesos supervisados y lógica fail closed, pruebas de terminación con procesos inocuos. | Cancelación, aprovisionamiento y ausencia de descendientes vivos en topología hospedada pendientes. |
| CF04 · ARQ03 | `b_bundle.py`, `git_adapter.py`, `handoff.py`, `job.py`; límites por operación y entrada, preflight, cuarentena, grafo, promoción sin sobrescritura y CAS. | Pruebas Git locales con fixtures registradas; traslado real de artefactos J03/J04 entre runners y presión efectiva de todos los RLIMIT pendientes. |

La plantilla permanece en `web/feedback-poc/templates/feedback.yml`, fuera de `.github/workflows`. El parche no altera workflows activos ni dependencias. El código inspeccionado mantiene parada sin propuesta utilizable ante ausencia de plataforma o prueba de aislamiento; no se ha invocado corrector real.

## 4. Pruebas registradas y límites de independencia

Se han inspeccionado E04 y E06: **40/40 Python de referencia, 11/11 CF01–CF04, 11/11 LINUX-002**, sintaxis, reproducción del parche y diff histórico protegido reportados PASS; `npm run validate` reporta `8/8` Vitest y build completo. La primera invocación falló por la ruta de telemetría de Astro; la posterior con telemetría deshabilitada finalizó correctamente, según los registros. E06 documenta manifiestos intactos.

**Estas ejecuciones fueron realizadas por Codex Cloud y sus logs se han examinado; no se han vuelto a ejecutar independientemente en esta revisión.** Tampoco se ha aplicado el parche en un checkout independiente desde este entorno. La comprobación de identidad y SHA del paquete es independiente; la reproducción de las pruebas, el confinamiento real y la ejecución del circuito no lo son.

## 5. Dictamen y condición de avance

**APTO CONDICIONADO para preparar autorización expresa B.3.** Las observaciones de R01–R05 tienen implementación identificada en el candidato y evidencias locales coherentes; no se ha identificado una contradicción estática que exija descartarlo. La evidencia disponible no acredita todavía equivalencia efectiva LINUX-002 ni funcionamiento hospedado.

**B.2 permanece ABIERTO. B.3, Actions y F1 NO AUTORIZADOS por este dictamen.** Antes de cualquier activación: fijar revisión exacta del parche y base, duración, límites y runner; autorizar separadamente B.3; ejecutar las pruebas hospedadas de E05 con contraste externo, B01–B12, navegadores, recursos y transporte J03/J04; conservar evidencias completas; revisar los resultados para aceptación final o nueva corrección focalizada. No activar plantillas ni modificar main por esta revisión.
