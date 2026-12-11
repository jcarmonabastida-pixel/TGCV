# PT0-C-TRUST-W-002 · Corrección y ensayo hospedado

Mandato [DEC-PT0-C-TRUST-W-002, f9f04705](https://github.com/jcarmonabastida-pixel/TGCV/commit/f9f04705e2183243cfde389d0f6a190b0a189619). Se aplicó DEC-DEV-ADMIN-CONTINUITY-001 en ambos AGENTS.md. Se conservaron el [informe W-001](PT0-C-TRUST-W-001.md), el [postmortem independiente](PT0-C-TRUST-W-POSTMORTEM-INDEPENDENT-001.md) y el [run histórico 48786842075](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48786842075).

## Corrección, revisión preventiva y publicación

- Único cambio en `web/feedback-poc/c_operational/hosted_prepare.sh`: dos archivos npmrc distintos, vacíos y 0600 dentro de HOME privado 0700. Conservados `env -i`, npm sin scripts durante la precarga, caché nueva, versiones fijadas, control de lockfile y frontera J04. El workflow y el ancla económica inerte quedaron intactos.
- Con Node 22.23.5 y npm 10.9.9 se reprodujo el rechazo de la ruta doble. Se verificaron los dos inodos y permisos y la aceptación de los nuevos paths mediante `npm config list` con entorno limpio. La precarga de 562 paquetes y la instalación offline desde el TAR extraído pasaron con scripts desactivados. La precarga local usó el proxy y CA del entorno de desarrollo para resolver el registro público; la comprobación offline se hizo sin proxy. El lockfile permaneció idéntico. Caché local de preflight SHA-256 `89dea39a0992b9b5d41ea34e37d04aa86317effc45016a3b21e50215282cddb4`.
- Se revisaron las etapas restantes: aprovisionamiento AppArmor de distribución, cierre de entorno y FDs, montajes, testigos de egress, reconstrucción Git, npm offline, Playwright y guardas de tiempo. Pasaron sintaxis Bash, Python y JavaScript, correspondencia Playwright Chromium 1255/159.0.8154.6 y verificación de los SHA-256 fijados del ZIP y binario Chromium. Estas comprobaciones locales no ejecutaron J04 en el host. Árbol exacto del fixture C03 calculado por separado: `cf9fc48eab17020e9cd8a2e7218abf4626445fa5`.
- Push fast-forward únicamente en `web/pt0-c-trust-witness`. Relectura remota del commit [`9b9901e95e2a0e174cb3f4517fab1120fbf95f32`](https://github.com/jcarmonabastida-pixel/TGCV/commit/9b9901e95e2a0e174cb3f4517fab1120fbf95f32), padre `9c09604cfe57215eac1148ce7f6760df984c3f3d`, árbol `2be00f4287d65a41436d4ec75d3b79cbfa2b3fc4`, y bytes del único archivo editado y del workflow. Antes del único despacho, la vigilancia mostró solo el run W anterior, cero checks en el nuevo SHA, cero despliegues y ninguna anomalía visible en eventos. La falta de visibilidad administrativa de webhooks/Apps quedó cubierta por el mandato de continuidad.

## Resultado hospedado y contraste de evidencias

**Dictamen técnico: corrección npm PASS; W-002 FAIL en el paso de entrega y ejecución J04; R03 sigue sin acreditación positiva.** El contraste usa el estado y los pasos de la API REST, el log leído por el conector GitHub y una reconstrucción local separada del fixture. Esta actuación no incluye una revisión humana independiente posterior.

| Evidencia | Resultado |
|---|---|
| Run | [48789461959](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48789461959), workflow 446927310, SHA técnico exacto, nonce `dff87d658f511e2aa654ee0f9391d0fb`, evento manual `witness C03`, intento 1, `completed/failure`. El POST único devolvió HTTP 204. |
| Ventana UTC | 13:10:50–13:11:44, 54 s desde creación hasta conclusión. [Job terminal 149998364582](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48789461959/job/149998364582) 13:10:54–13:11:44, 50 s. |
| Aprovisionamiento PASS | Gate, checkout y Node/npm PASS. El log confirma `added 562 packages in 9s` y la verificación de Chromium 159.0.8154.6, revisión 1255 y perfil AppArmor de ruta exacta. La etapa de preparación concluyó satisfactoriamente. El paso de limpieza confirmó la retirada del perfil y del directorio. |
| Paso de entrega/J04 FAIL | A las 13:11:42 UTC, `PT0 hosted terminal stopped (CalledProcessError)`, exit 1. La instrumentación solo muestra el tipo de excepción. Puede proceder de un comando Git de preparación del fixture o de la invocación del lanzador. La ejecución local posterior del código exacto de exportación reprodujo el árbol esperado, pero no identifica el subproceso que falló en el runner. |
| Evidencia y coste | Cero artefactos en la lista remota; publicación omitida. J01, J02 y C04_negative omitidos. Cómputo estimado USD 0 para runner público estándar; no se consultó extracto de facturación. API real USD 0. |

SHA-256 de las respuestas REST recuperadas: run `36ad1e17b90bf99a9002e1754ddc2d012c1e5e1958b3112ef5927cd4ace63ac8`, jobs `f8d13a6c09a685ed6c89d46d2695b04b52c3bf6d0cb624db2c5f4631cbc5d75c`, artefactos `244563f989470892c537c9a4622920af0d228ee4528f7d00c64a06d6cd95856c`. En el log del job exacto se contrastaron el avance de npm, la preparación de Chromium, la excepción y la limpieza con los pasos REST.

| Puerta | Estado |
|---|---|
| R01 | Ancla inerte, implantación de custodia y cotejo de huella pendientes. |
| R02 | Identidad, entrega de inputs y ruta manual W verificadas en el nuevo SHA. Siguen pendientes los consumidores terminales de productores; el relevo supervisado se mantiene limitado a PT0. |
| R03 | Resuelto el defecto de configuración npm de W-001. Persiste un fallo posterior sin causa aislada. El resultado no demuestra ni la ejecución positiva del worker ni un incumplimiento efectivo de seguridad. Siguen pendientes las pruebas hospedadas de árbol exacto, caché offline, namespaces, AppArmor efectivo, egreso, ausencia de credenciales, montajes de solo lectura y sandbox Chromium. |
| R04 | Publicación auxiliar corregida verificada. Rama operativa ausente y publicación protegida STOP. |
| R05 | API productiva STOP. Sin invocación ni acceso al entorno de pago. |

Para una actuación posterior, el diagnóstico focal puede registrar categorías de fase y códigos de salida sanitizados en el supervisor y el lanzador, preservando todos los controles de frontera. La actuación presente no introduce esa modificación ni efectúa reintentos. **5/9 despachos consumidos, cuatro productores reservados, C01–C04 y publicación operativa en STOP.** PT0 abierto, Fase 1 sin iniciar, Plus preferente y límite API USD 10. Se conservaron `main`, permisos, secretos y rulesets.
