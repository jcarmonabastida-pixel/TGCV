# PT0-C-TRUST-W-PREFLIGHT-INDEPENDENT-REVIEW-001 — Dictamen independiente de bloqueo administrativo

Fecha: 2026-12-11. Mandato: DEC-PT0-C-TRUST-W-001. **STOP de publicación y ejecución del testigo W hasta constancia administrativa o aceptación expresa y delimitada de riesgo residual.**

## Evidencia contrastada
- Recuperado el informe remoto [PT0-C-TRUST-W-001](PT0-C-TRUST-W-001.md), commit `1d413ed8bb5a010d4e47176d870f20a3f74101c5`; dicho commit modifica siete documentos maestros y un informe único. La rama `strategy/tgcv-web-master` apuntaba a ese commit antes de la revisión.
- La relectura independiente del [workflow 446927310](https://github.com/jcarmonabastida-pixel/TGCV/actions/workflows/tgcv-web-feedback-linux-002.yml) confirma estado **active** y ruta `.github/workflows/tgcv-web-feedback-linux-002.yml`; el repositorio es público. Se obtuvo el inventario de workflows de `main`, pero la consulta completa de triggers existentes y externos no quedó acreditada para todos los workflows.
- El informe productor acredita reconstrucción del árbol `bb9d1ef30fe4d533c28eb6a3145e3d9fad5c09b1`, tres SHA-256, 23 rutas, ancla `PENDING` y verificación estática del modo `witness`. **Esta revisión no reejecutó** la reconstrucción ni las pruebas.
- La conexión GitHub usada por este revisor **no permite consultar** las familias administrativas de webhooks y permisos Actions mediante su operación de lectura; su rechazo no prueba inexistencia ni presencia de integraciones disparadoras. La lista visible de instalaciones no acredita todas las posibles reacciones externas. El informe productor registró HTTP 403 para las consultas de administración y acceso insuficiente a la interfaz.

## Decisión pendiente
**Vía A — comprobación administrativa:** Dirección, en una sesión autenticada con permisos del repositorio, verifica las suscripciones de **Settings → Webhooks**, las Apps instaladas y los permisos/automatismos que pudieran reaccionar a `create`/`push` de `web/pt0-c-trust-witness`; registra resultado fechado y ausencia de ejecución automática peligrosa. No copiar tokens, secretos ni datos de usuario al repositorio público.

**Vía B — aceptación expresa de riesgo residual:** Dirección acepta, **solo para un push de creación de `web/pt0-c-trust-witness` con SHA y árbol reconstruidos del candidato W**, la incertidumbre sobre webhooks/Apps externos no inventariados. Esto no declara que no existan disparadores, no permite nuevos workflows, ejecuciones o cambios de configuración por terceros, ni levanta otras puertas. Antes del push: preflight completo de SHA/árbol, workflow y refs, disparadores internos, coste y vigilancia de runs. Después del push: lectura inmediata de eventos/runs inesperados; anomalía = STOP y no despacho W.

Ambas vías deben conservar el mandato: un solo `workflow_dispatch` W sin API, intento 1 y cero reintentos, ventana máxima 30 minutos, sin `main`, sin secreto real, sin permiso para cuatro consumidores ni productores C. No publicar rama operativa. El coste API objetivo 10 USD se mantiene separado del coste de runner.

## Estado
**3/8 despachos consumidos, W autorizado condicionado todavía no consumido, 4 productores reservados; C01–C04 STOP; PT0 abierto; Fase 1 no iniciada.** No se creó rama, no hubo run, gasto, artefactos o minutos de W en esta revisión.
