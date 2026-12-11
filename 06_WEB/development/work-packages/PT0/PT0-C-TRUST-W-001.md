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

## Reanudación autorizada y resultado de ejecución

**Dictamen vigente: W ejecutado, FAIL en preparación de runner; J04 no ejecutado. C01–C04 y publicación operativa en STOP.** Esta sección actualiza el preflight histórico anterior. Se retomó desde [933eb5180ee7702804148570ad1c92b4d8bcc5f8](https://github.com/jcarmonabastida-pixel/TGCV/commit/933eb5180ee7702804148570ad1c92b4d8bcc5f8) conforme a DEC-PT0-C-TRUST-W-RESIDUAL-001 y DEC-DEV-ADMIN-CONTINUITY-001. La limitación de lectura de webhooks/Apps quedó registrada y cubierta por ambas decisiones.

| Control | Evidencia |
|---|---|
| Reconstrucción | Reaplicación desde `1c44bba19429f5bc369990873a2406016dcee1f5`. Coinciden los tres SHA-256, 23 rutas, árbol `bb9d1ef30fe4d533c28eb6a3145e3d9fad5c09b1` y marcador económico `PENDING`. |
| Única publicación técnica | Creación de `web/pt0-c-trust-witness` a las 12:54 UTC. Relectura remota del commit `9c09604cfe57215eac1148ce7f6760df984c3f3d`, padre, árbol y blob YAML `ef895d68f43621eed1a164622161fc9528724a72`; bytes del workflow contrastados contra la reconstrucción. |
| Vigilancia tras push | Antes del despacho, GitHub devolvió cero runs de esa rama, cero checks del commit, cero despliegues y ningún evento visible de automatización inesperada en la rama. La consulta de PR anterior al push devolvió cero. |
| Único despacho W | Workflow activo `446927310`, POST aceptado HTTP 204 a las 12:54:45 UTC. GitHub confirmó `workflow_dispatch`, título con nonce `9b807e1a0bfb123711adc275ac8a11ce`, rama, SHA, intento 1, modo witness y caso C03. J01, J02 y C04_negative quedaron omitidos. |
| Resultado y tiempos UTC | [Run 48786842075](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48786842075), creado 12:54:46, terminal failure 12:55:21, 35 s totales frente a ventana de 1.800 s. [Job terminal 149989308849](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48786842075/job/149989308849), 12:54:51–12:55:20, 29 s. |
| Coste y artefactos | Un job en runner estándar hospedado Ubuntu 24.04 de repositorio público, 29 s observados, USD 0 de cómputo según tarifa aplicable. API real USD 0. La lista remota contiene cero artefactos. |

### Causa y alcance del fallo

Pasaron admisión, checkout exacto y setup-node con Node 22.23.5 y npm 10.9.9. El log recuperado mediante el conector GitHub confirma instalación de Bubblewrap y paquetes AppArmor, seguida del fallo de npm en `Prepare reviewed offline inputs on the outer runner`. La causa observable es que `hosted_prepare.sh` ejecuta npm con `--userconfig /dev/null --globalconfig /dev/null`. npm 10.9.9 rechaza cargar la misma ruta para ambas capas. Registro del job a las 12:55:18 UTC:

```text
Exit prior to config file resolving
cause
double-loading config "/dev/null" as "global", previously loaded as "user"
Process completed with exit code 1.
```

Por tanto, el aprovisionamiento de caché no concluyó y GitHub omitió J04 y la publicación de evidencia. La reconstrucción independiente del fixture de reversión C03 produjo localmente el árbol `23f0b142379936c1de5132fc659cc3841e585830`; ese árbol no llegó a ser verificado dentro del worker. La ejecución no acredita caché offline, aislamiento de namespaces, etiqueta AppArmor efectiva en J04, egreso, ausencia de credenciales en el worker, montajes de solo lectura ni sandbox Chromium.

SHA-256 de las respuestas REST recuperadas por CLI: run `ca489db78fd52bacb1cafd7789bfd8885434d6bfae90b1c1b2c26a3777149e36`; jobs `07db1ec56668b618d11586f1aead3d8f870cadc86da305bc3ae4f03a6cc1afe4`; artefactos `244563f989470892c537c9a4622920af0d228ee4528f7d00c64a06d6cd95856c`. La descarga directa del log por CLI no pudo seguir la redirección de almacenamiento. El conector GitHub sí recuperó el log del job exacto y se cotejó el error con la conclusión y pasos del mismo job.

| Puerta | Estado tras W |
|---|---|
| R01 | Ancla inerte. Custodia aceptada, implantación y cotejo de huella pendientes. |
| R02 | Se acreditó la admisión hospedada del modo W y el aislamiento de su ruta de ejecución respecto de J01/J02/C04. El consumo terminal de productores y la automatización integral siguen sin acreditar. |
| R03 | W FAIL por configuración npm. Sin evidencia positiva de J04 confinado. |
| R04 | Publicación auxiliar W verificada y vigilancia previa al despacho completada. Rama operativa ausente y publicación protegida STOP. |
| R05 | Cero inferencias y J02 omitido. API productiva STOP. |

Para una actuación nueva, la causa permite una corrección focalizada con dos archivos de configuración vacíos y distintos, bajo la misma frontera. El mandato actual agotó el único W. Una nueva publicación técnica o ejecución exigiría autorización específica. **4/8 despachos consumidos, cuatro productores reservados, cero reintentos, PT0 abierto y Fase 1 sin iniciar.** Plus sigue siendo preferente y se conserva el límite de USD 10 para API. `main`, permisos, secretos y rulesets no fueron modificados.
