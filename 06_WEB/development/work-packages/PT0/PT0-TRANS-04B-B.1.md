# PT0-TRANS-04B-B.1 — Ficha autorizada y encargo Codex Cloud

Dirección aprueba expresamente el 2026-12-10: Git bundle, plantilla inactiva, perímetro y exclusiones, 60 minutos y 3 ciclos de corrección técnica. No autoriza push remoto del candidato ni GitHub Actions. La escritura documental solicitada es independiente. Autorización de implementación y validación previa, no de B.2/B.3/B.4 ni F1.

## Encargo
Trabaja en jcarmonabastida-pixel/TGCV, rama técnica web/pt0-feedback-poc, base exacta e3c9c84cf36f3b2bbe73bc4a0bdc3cca0d70928f. Recupera instrucciones AGENTS raíz y web y maestros desde referencia documental 1598d91b12aecf3fc3b195b7067823e94ec4f4fd. Verifica identidad, checkout limpio, fuentes y alcance antes de editar; si no coinciden, STOP. Antecedente 5a61d95825417d1c48f985c309ff8c8385086826. No ejecutar Initial Prompt F1.

## Entregables
E01: adaptar templates/feedback.yml inactiva fuera de .github/workflows: cuatro jobs Ubuntu 24.04, futuro workflow_dispatch manual, J01 validación, J02 corrección determinista, J03 integración Git local, J04 importación y revalidación real. PASS inicial omite corrección.
E02: lanzador J02 reutilizando LINUX-002, Bubblewrap de distribución y perfil AppArmor específico, sin relajación global; preparación confiable separada de proceso sin privilegios, red, secretos ni escritura de objetos protegidos; lectura autorizada y salida acotada; verificación externa. No simular capacidades privilegiadas ausentes.
E03: distinguir SHA control, base autorizada, base sintética efectiva, candidato; run/attempt reales, ticket sintético, iteración, artifact ID y digest. Preservar contrato histórico.
E04: Git bundle limitado a repositorio sintético, manifiesto con procedencia, identidad, tamaño, SHA-256, padre, árbol y diff; verificar objetos, referencias, alcance e integridad antes de importar en J04. Rechazar manipulación, incompletitud y objetos ajenos; no reconstruir silenciosamente.
E05: compare-and-swap local, transferencia del estado y registro de intervención, rechazo de estados obsoletos y duplicados conflictivos, parada ante seguridad/identidad/alcance; no atribuir coordinación remota.
E06: adaptar B01–B12 conforme a Acceptance Criteria A.2, conservar S01–S14 y pruebas negativas ZIP, añadir negativas de bundle, identidad, manifiesto, estados y protección.
E07: informe autocontenido, inventario, diff recuperable y evidencias.

## Allowlist
web/feedback-poc/ bajo estas restricciones: templates/feedback.yml, job.py, handoff.py, git_adapter.py, contract.py, coordinator.py, integration.py, test_jobs.py; nuevos módulos específicos B y nuevos lanzador/pruebas en linux/. No modificar archivos originales acreditados LINUX-002, test_feedback.py, escenarios S01–S14, workflows activos, producto Astro, E2E/axe, dependencias/lockfiles, maestros, AGENTS, activos científicos/editoriales. Solicitar autorización si precisa ampliar.

## Límites
60 minutos de trabajo, máximo 3 ciclos de corrección técnica; máximo 1 corrección por escenario sintético; cero API del circuito, cero Actions, cero nuevas dependencias sin autorización. Sin push, PR, integración remota, publicación, despliegue, main, macOS ni DIAG-003. Mantener red y permisos vigentes. No debilitar controles. Preservar trabajo al detenerse. No prometer cancelación automática.

## Validación y entrega
Ejecutar sintaxis Python/shell/YAML, regresión S01–S14, pruebas locales B01–B12 adaptadas, negativas de transferencia, integración/importación Git local, integridad protegidos, ausencia de activación y nuevas dependencias. Usar herramientas disponibles; si falta capacidad, registrar PENDIENTE DE ACREDITACIÓN HOSPEDADA o BLOCKED según impacto, nunca fingir PASS. B01–B12 hospedados no acreditados por pruebas locales. Informe: identidad inicial/final, archivos y justificación, matrices E01–E07 y B01–B12 local/hospedado, comandos/recuentos, protección, riesgos, limitaciones, decisiones, diff completo recuperable, dictamen APTO para B.2 / BLOCKED / NO APTO. Mantener evidencias en entorno Cloud hasta revisión y autorización de custodia. No iniciar B.2 ni B.3.
