# PT0-TRANS-04B · B.2.6 — Paquete integrado autorizado
Dirección autoriza expresamente el 2026-12-10 C01–C04, límites, npm ci, encargo Codex Cloud y persistencia y verificación documental. B.3 y F1 no autorizadas.

## Encargo
Repositorio jcarmonabastida-pixel/TGCV, rama web/pt0-feedback-poc, base exacta e3c9c84cf36f3b2bbe73bc4a0bdc3cca0d70928f. Recuperar maestros vigentes y ambos AGENTS desde strategy/tgcv-web-master. Recuperar candidato B.1 y contrastar expediente TGCV-Evidence commit 52ed766a8066ef562e416703ffa6530bafffd946, PT0/TRANS-04B/B.2.1/PT0-TRANS-04B-B1-review.tar.gz, 30091 bytes, SHA-256 fdc8af59017474bb4509aece885e9961ad5682d87550d66cf553dde994041bbb. Verificar identidad, integridad, inventario, base y aplicabilidad; preservar original; STOP si reconstrucción no inequívoca. No rediseñar arquitectura.

## C01 Arquitectura
ARQ01 referencias operativas reales de run/intento/job/commit/evidencia; ARQ02 identidad y resultados efectivos de navegadores, fixtures diferenciados; ARQ03 límites operativos explícitos, justificados y probados, rechazo seguro. Preservar identidad Git, procedencia, integridad bundle y continuidad J03/J04.

## C02 Seguridad
SEG01 verificar identidad y modo efectivo AppArmor; SEG02 denegación efectiva de red; SEG03 evidencia externa de aislamiento de credenciales y recursos protegidos; SEG04 presupuesto integral J02 y terminación controlada. Comparación exhaustiva LINUX-002. Bubblewrap de distribución y perfil específico, sin relajación global ni ampliación de privilegios. Fail closed: STOP sin propuesta utilizable si no se acredita confinamiento.

## C03 Regresión
REG01 restaurar prueba automatizada parada segura y causas específicas de rechazo; REG02 continuidad de protección respecto a 7052a8cd66058cd047e8372d0019e4bd9d70b843 y base exacta. Preservar S01–S14, pruebas históricas, negativas ZIP y bundle. Regresión de 34 pruebas anteriores y nuevas específicas. Aplicación independiente del parche sobre base exacta y diff protegido.

## C04 Validación
REG03 npm ci cuando necesario con dependencias declaradas, npm run validate en web/. Sin cambios package.json ni lockfiles ni nuevas dependencias; BLOCKED si provisión imposible con permisos vigentes.

## Perímetro y límites
Allowlist B.1 bajo web/feedback-poc/: templates/feedback.yml, job.py, handoff.py, git_adapter.py, contract.py, coordinator.py, integration.py, test_jobs.py; nuevos módulos específicos B y lanzadores/pruebas específicos linux/. No modificar originales LINUX-002, test_feedback.py, escenarios históricos, workflows activos, Astro, E2E/axe, dependencias, maestros, AGENTS ni activos científicos/editoriales. STOP si ampliación necesaria.
60 minutos, 3 ciclos técnicos, 1 corrección por escenario sintético, cero API del circuito, cero Actions, cero nuevas dependencias; sin commit/push del candidato, PR, despliegue, main, macOS, TinyFish, DIAG-003. Plantilla inactiva fuera de .github/workflows. Mantener permisos/red vigentes; preservar trabajo al límite.

## Validación y entregables
Sintaxis Python/shell/YAML, identidad y parche, regresión y negativas, integridad/alcance/importación local bundle, protección histórica, parada segura, npm run validate, ausencia de activación. Distinguir PASS/FAIL/BLOCKED/PENDIENTE DE ACREDITACIÓN HOSPEDADA. No simular capacidades ausentes. Confinamiento efectivo J02, transferencia real entre runners, B01–B12 hospedados y navegadores reales requieren autorización posterior.
E01 candidato y diff completo; E02 matriz diez observaciones; E03 comparación LINUX-002; E04 regresión y pruebas específicas; E05 evidencias seguridad y limitaciones; E06 validación Astro; E07 informe autocontenido, inventario y manifiesto SHA-256. Paquete temporal conforme DEC-CLOUD-EXCHANGE-002 en TGCV-Exchange según política y capacidades acreditadas; si transferencia binaria no verificable, registrar bloqueo y preservar original. TGCV-Evidence solo custodia permanente previa aceptación.
Dictamen APTO PARA REVISIÓN INDEPENDIENTE / BLOCKED / NO APTO, identificar pendientes hospedados. No declarar cerrado B.2 ni iniciar B.3/F1.
