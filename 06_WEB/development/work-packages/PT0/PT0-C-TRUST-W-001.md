# PT0-C-TRUST-W-001 · Dictamen de preflight del testigo W

**STOP antes de publicación técnica y despacho.** La comprobación de disparadores externos quedó incompleta. No se creó la rama auxiliar, no se consumió el despacho W y no existe run ni evidencia hospedada J04.

## Mandato y candidato

Autorización exacta [e74b24bc36cc853750540db3d961f8a50adfb48f](https://github.com/jcarmonabastida-pixel/TGCV/commit/e74b24bc36cc853750540db3d961f8a50adfb48f). Se recuperaron el [paquete integrado](PT0-C-TRUST-CLOSURE-001/README.md) y el [dictamen independiente](PT0-C-TRUST-CLOSURE-INDEPENDENT-REVIEW-001.md). Reconstrucción en índice Git separado desde `1c44bba19429f5bc369990873a2406016dcee1f5`. El árbol obtenido fue `bb9d1ef30fe4d533c28eb6a3145e3d9fad5c09b1`. Coincidieron las 23 rutas y estados del inventario y los tres SHA-256. El ancla económica contiene el marcador `PENDING`.

| Archivo | SHA-256 verificado |
|---|---|
| candidate.patch | `89ca09ea4de647a3247a4f916582534665b9a6de294aceb4971277cea147c5e4` |
| inventory.txt | `bf61fdb0236fe6f0db528287c7182f3dccbb718d6b9e51656d04aed6419e59af` |
| tree.txt | `205ff8da47e830c04f61bd4c7dc798845ca0015fdf451c5482ba6294ca672791` |

## Preflight

| Control | Resultado |
|---|---|
| Identidad y registro | Repositorio público `jcarmonabastida-pixel/TGCV`, ID `1348691577`, rama por defecto `main` en `b77a2f8e169aa7adc503778dd464888b600fd81b`. Workflow `446927310` activo en `.github/workflows/tgcv-web-feedback-linux-002.yml`; el archivo de registro en main conserva `workflow_dispatch`. |
| Inputs y ruta sin API | El blob candidato expone estáticamente `mode=witness`, `case=C03`, SHA de control, nonce de 32 hex, `signed_budget={}` y recibos terminales vacíos. El job terminal comprueba repositorio, ref, SHA, intento, modo y caso y solo solicita lectura de contenido y Actions. J01 se omite en modo witness y J02 y C04 dependen de J01. Solo J02 referencia el entorno de pago. La compatibilidad efectiva de inputs GitHub con la ref auxiliar exacta quedó pendiente de la publicación y relectura. |
| Disparadores internos | La revisión de workflows versionados no encontró un evento aplicable a la creación de la rama testigo. GitHub devolvió cero PR y cero runs del workflow para esa rama. Las refs auxiliares y operativas estaban ausentes. |
| Disparadores externos | La API de webhooks y la de permisos administrativos de Actions devolvieron HTTP 403. La consulta de instalaciones devolvió HTTP 404. La interfaz de webhooks mostró página no encontrada con sesión sin autenticar. Estos resultados no acreditan el inventario de webhooks/Apps. Falta constatación administrativa vigente o aceptación expresa del riesgo residual para este único push. La aceptación anterior de ese riesgo correspondía a otro árbol y push. |
| Coste | El YAML solicita un runner estándar hospedado Ubuntu 24.04, un solo job, timeout de 25 min, ventana global de 30 min y un artefacto de prueba con retención de siete días. El coste previsto de cómputo estándar en repositorio público es USD 0. No se facturó ejecución de W por esta actuación. [Documentación de facturación de GitHub Actions](https://docs.github.com/en/billing/concepts/product-billing/github-actions). |

**Run, tiempos y artefactos:** no aplica. Sin ID, enlace, minuto de inicio, conclusión, tiempo de cola, duración ni ZIP. Cero minutos consumidos por W y cero API real. El commit técnico de W no se creó ni publicó. No se reejecutaron acreditaciones anteriores.

## Matriz de puertas

| Puerta | Estado |
|---|---|
| R01 | Custodia privada cifrada aceptada por Dirección. Pendientes implantación y cotejo de huella. Ancla inerte, admisión productiva STOP. |
| R02 | Relevo humano supervisado aceptado excepcionalmente para PT0. Consumidor terminal hospedado pendiente y despachos de consumidores fuera del mandato W. Automatización integral no acreditada. |
| R03 | W no ejecutado. Pendiente observación positiva de árbol exacto, caché offline, namespaces, AppArmor efectivo, egreso, ausencia de credenciales, montajes de solo lectura y sandbox Chromium. |
| R04 | STOP de publicación técnica antes de crear la rama auxiliar. Rama operativa ausente. Publicación protegida fuera del alcance W. |
| R05 | STOP productivo. Cero invocaciones y ningún acceso al entorno de pago. |

**Continuidad.** Completar solo la constatación administrativa para el push a `web/pt0-c-trust-witness` o registrar aceptación expresa de su riesgo residual. La constatación debe cubrir webhooks/Apps que puedan reaccionar a la creación de la rama o al push, y la habilitación del runner estándar para el workflow. Tras ello verificar de nuevo identidad, estado de refs y compatibilidad en la ref exacta antes del único despacho autorizado. C01–C04 STOP. Máximo autorizado ocho, tres consumidos, cuatro productores reservados y un W condicionado sin consumir. USD 10 para API, Plus como modalidad preferente, PT0 abierto y Fase 1 sin iniciar.

Blob candidato del workflow reconstruido: `ef895d68f43621eed1a164622161fc9528724a72`.
