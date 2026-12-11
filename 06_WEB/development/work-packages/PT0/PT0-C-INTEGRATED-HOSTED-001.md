# PT0-C-INTEGRATED-HOSTED-001 · Acreditación hospedada integral

Mandato [DEC-PT0-C-INTEGRATED-HOSTED-001 en 923bb2e1](https://github.com/jcarmonabastida-pixel/TGCV/commit/923bb2e1a3d5de640f9fb104d0430b225fc4410a). Se aplicó DEC-DEV-ADMIN-CONTINUITY-001. Fuentes: [paquete de 11 rutas](PT0-C-INTEGRATED-ACCEPTANCE-001/README.md), [revisión independiente del candidato](PT0-C-INTEGRATED-ACCEPTANCE-INDEPENDENT-REVIEW-001.md) y [diagnóstico sistémico anterior](PT0-C-INTEGRATED-BLOCKER-DIAGNOSIS-001.md).

## Candidato y preflight

- Paquete recuperado del commit `b2b572bd69b03eac986032849e0d11203ae6065e`. Coincidieron los cuatro SHA-256, las 11 rutas, el árbol `43ed7475d54c1fce6621784ae1de7368ad380bc6` al reaplicar el parche sobre `a17a9baa0bcc896d9135c2ef7a5ca7f62bd06efe` y el ancla económica inerte. El parche SHA-256 es `14e5100b1233d350b141cd6a5af7fe14ec652c6586759e9f4094b783e66bf5e0`.
- El workflow manual 446927310 estaba activo. Se verificaron inputs, sintaxis, pins, Ubuntu 24.04 estándar, lectura mínima y exclusión del entorno de pago en W. El coste previsto de cómputo estándar en el repositorio público fue USD 0.
- Publicación fast-forward exclusivamente en `web/pt0-c-trust-witness` del [commit `6c5a26d4606a57ca74fe3e2458f4e0dbbabd5260`](https://github.com/jcarmonabastida-pixel/TGCV/commit/6c5a26d4606a57ca74fe3e2458f4e0dbbabd5260). Coincidieron padre, árbol y bytes del workflow en la relectura. Antes de despachar solo figuraban los tres runs históricos en la rama, cero checks en el nuevo SHA, cero despliegues y ninguna anomalía visible en eventos. La limitación de visibilidad de webhooks/Apps quedó cubierta por el mandato de continuidad.
- El fixture C03 se reconstruyó por separado en un índice Git. Árbol previsto `e2bb4ca5aaf3b44654c712a2d003386b8ed575a7`; lockfile SHA-256 `ffaa80f809daa5b58f1c83402fb18488af12c5f6bbc8eac1424b376acbd68da8`.

## Resultado hospedado

**FAIL de acreditación. J04 se inició y se detuvo en `WORKER_MOUNTS / REJECTED / NA`.** R03 permanece abierta. El ensayo avanzó más allá del bloqueo shallow de W-003 y preservó la parada segura. La evidencia disponible no identifica cuál comprobación de montajes falló ni demuestra que hubiese exposición efectiva.

| Control | Evidencia |
|---|---|
| Identidad y ventana | [Run 48810972658](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48810972658), workflow 446927310, SHA exacto publicado, `witness C03`, intento 1, nonce `598729fbd1da3a744ec8e82911cb8649`. Un POST HTTP 204. Inicio 15:12:58 UTC, conclusión 15:14:23 UTC, **85 s** dentro de la ventana de 30 minutos. |
| Admisión, Git y TAR | Gate PASS, checkout PASS, verificación del fixture y árbol provisional PASS a las 15:13:18 UTC, antes de Node/npm y Chromium. Es evidencia hospedada del preflight del fixture/TAR. No hubo prueba positiva del árbol desde dentro de J04. |
| Aprovisionamiento exterior | Node 22.23.5/npm 10.9.9 y paso de preparación exterior PASS. La limpieza de perfil y directorio Chromium también pasó. |
| Worker J04 | El [job 150073948420](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48810972658/job/150073948420) registró a las 15:14:18.3077339 UTC `PT0-J04 phase=WORKER_MOUNTS error=REJECTED rc=NA`; el paso terminó con exit 1. Por la secuencia del worker, los controles previos de namespaces, entorno, AppArmor, CapEff y NoNewPrivs pasaron. No se alcanzaron el test de egreso, la comprobación interior del TAR, instalación offline, prueba del navegador, filtros seccomp ni validación final. |
| Coste y perímetro | Job terminal 15:13:03–15:14:22 UTC, **79 s** en runner estándar Ubuntu 24.04 de repositorio público, coste incremental estimado **USD 0** según tarifa, sin extracto de facturación independiente. API real USD 0. J01, J02 y C04_negative omitidos; sin productores ni consumidores ni reintentos. |

### Artefacto recuperado y verificado

Se descargó el ZIP exacto [16536256885](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48810972658/artifacts/16536256885), 563 bytes. Su SHA-256 `81e3e1d231e6516e09b6ac9571c24927e449448a7124fc296909ac4f232bd384` coincide con el digest REST y el log de subida. Contiene únicamente `pt0-terminal-stop.json`. El [JSON conservado](PT0-C-INTEGRATED-HOSTED-001-stop.json) tiene SHA-256 `359292f8a70a626a7b2d374bab40f635f7b47bca1eb0cafea6b213d8289a141e`. Se recalculó el digest canónico de admisión `4b8930228b6fb37a9c3c27cf0c894dcd77fd9c8767d413f375cb42a4902616eb` y se cotejaron run, SHA, intento, modo, caso, nonce y plazo 15:42:58 UTC con el despacho y metadatos GitHub. Tiene `result=STOP`, `j04_positive_evidence=false` y código de subprocess nulo. No existe artefacto de éxito.

SHA-256 de las respuestas REST: run `fb3cc654cdc86e8eb66a3c590ec93bdffe657bcc5d1368a25d2d0901d95400a8`; jobs `05dab4ed4e4a154d5dd667887dc707ffcf9a40b1b03208a734823fa1e42dcb6c`; artefactos `ad2a30567d28c4bab911786287dbb9a7fea9b0ba83e8358e76b87ea31f6fd365`. Se contrastó el log recuperado por conector con el estado REST.

## Diagnóstico sistémico y viabilidad

La trayectoria de fallos distingue cuatro niveles. W-001 falló antes de completar npm. W-002 pasó la preparación exterior pero no localizó el subproceso fallido. W-003 acotó el fallo al fixture Git. Este candidato acredita en host el orden temprano de admisión, fixture shallow y TAR, y alcanza el interior de Bubblewrap con la etiqueta AppArmor y privilegios esperados. El cuello de botella observable pasó de un contrato Git a un contrato de arranque entre el lanzador, el kernel del runner y el testigo de montajes.

`WORKER_MOUNTS / REJECTED / NA` agrupa tres rechazos explícitos distintos: presencia de rutas del host prohibidas, descriptor heredado fuera del contrato o socket, y ausencia o estado no readonly de un punto de montaje esperado. El paquete del navegador se preparó bajo `/usr/local/lib`, debajo del bind de `/usr`; la verificación exige también el punto exacto del bundle. La topología anidada merece contraste, pero el run no distingue entre esas causas. Ese límite impide atribuir el fallo a una exposición, a un falso negativo del verificador o a Chromium.

| Alternativa | Viabilidad y condiciones |
|---|---|
| Mantener GitHub Actions estándar como entorno final | Ya acreditó registro, coste previsto, preparación exterior, checkout shallow y arranque Bubblewrap/AppArmor. Tiene baja carga operativa, pero la imagen y el kernel dependen del proveedor y el diagnóstico actual no aísla la divergencia de montajes. No está lista para producción. Solo tendría sentido otro testigo tras demostrar fuera de Actions la compatibilidad completa del montaje, FDs, egress, offline y Chromium con un entorno equivalente. |
| Validar primero en una VM privada desechable equivalente, conservando GitHub estándar como destino final | Vía preferida para reducir incertidumbre técnica: permite capturar evidencia local y distinguir rutas, FD y modos de montaje, con una imagen Ubuntu 24.04, kernel, Bubblewrap, AppArmor y Chromium comparables. La repetición debe mantener separación del exterior, sin credenciales y con egress denegado en worker. Coste, acceso y disponibilidad de la VM no están acreditados. Requiere decisión específica. Su PASS serviría como evidencia previa, con acreditación del destino final todavía separada. |
| Trasladar J04 a un worker efímero dedicado en infraestructura gestionada | Permitiría fijar imagen, topología de montajes y política de red. Implica validar identidad de la plataforma, transferencia por digest, custodia, permisos, ciclo de vida, latencia y coste; añade una frontera operacional nueva. Encarece la operación y requiere mandato de arquitectura. Solo resulta justificable si el runner estándar sigue incompatible tras una prueba equivalente. |
| Usar el Cloud actual como sustituto del testigo | Inviable con controles actuales: el entorno bloquea el mapa UID y carece de la política AppArmor requerida. Sigue siendo útil para Git, parser, contratos de evidencia y rechazo seguro. Sus pruebas no sustituyen la acreditación de kernel ni navegador. |

**Dictamen de continuidad.** La arquitectura ha demostrado viabilidad parcial hasta el worker en GitHub estándar. La opción de menor cambio es evaluar equivalencia en una VM privada desechable antes de cualquier nuevo planteamiento hospedado. Mantener el rechazo de montajes como puerta obligatoria. Esta actuación concluye con el único ensayo consumido y no inicia otro ciclo de cambios o despachos.

## Matriz de puertas

| Puerta | Estado |
|---|---|
| R01 | Ancla inerte; custodia y cotejo de huella pendientes. |
| R02 | Admisión de W, SHA, nonce, intento, ventana y digest corroborados en STOP. Productores, consumidores y recibo de éxito operativo pendientes. |
| R03 | Gate, fixture/TAR exterior y aprovisionamiento PASS; arranque aislado confirmado hasta los controles previos a montajes. **FAIL en montajes**. Sin acreditación positiva de instalación offline, egress o Chromium/seccomp efectivos. |
| R04 | Publicación auxiliar exacta verificada. Rama operativa ausente; publicación protegida STOP. |
| R05 | API productiva STOP, consumo real USD 0. |

**7/11 despachos consumidos, cuatro productores reservados, cero reintentos.** C01–C04 y publicación operativa en STOP. PT0 abierto y Fase 1 sin iniciar. Plus preferente y límite API USD 10. Sin cambios en main, permisos, secretos, rulesets ni rama operativa.
