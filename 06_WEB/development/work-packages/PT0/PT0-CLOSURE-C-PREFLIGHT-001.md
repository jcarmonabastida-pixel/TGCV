# PT0-CLOSURE-INTEGRATED-01 — Preflight sin API de la etapa C

**11 de diciembre de 2026. C sigue STOP para API real.** Base documental [f4cf350](https://github.com/jcarmonabastida-pixel/TGCV/commit/f4cf3506e0b4652a829ba2378640c00ad69c43a1). Se reutilizaron el [dictamen APTO de B12](PT0-B12-INDEPENDENT-REVIEW-001.md) y el [PASS independiente de CF03/B10](PT0-CF03-INDEPENDENT-REVIEW-001.md) para el [run 48685796796](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48685796796). Sus pruebas no se repitieron.

## Entrega e integración terminal

Se implementó una [ruta local de entrega e integración](terminal-integration.py). Obtiene primero el registro de la ejecución por ID de un proveedor de confianza. Exige repositorio y repositorio de origen, workflow, run, intento 1, rama, SHA, evento manual y estado terminal success. Un estado inválido detiene la ruta antes de enumerar o descargar artefactos. La entrega exige un único artefacto con el nombre esperado, ID preaprobado, procedencia de ese run, vigencia y digest cotejado contra el descriptor y los bytes descargados. Comprueba también manifiesto, base del fixture, identidad del intento y digest de la propuesta. Solo entonces aplica el parche en un índice Git temporal. El diff resultante debe consistir en modificaciones de archivos de texto regulares, dentro de la lista permitida, sin cambios de modo. Devuelve un árbol provisional y no mueve referencias, modifica la copia de trabajo ni publica.

El [replay reproducible](test-terminal-integration.py) pasó 17/17 resultados. Un caso positivo generó un árbol con el único archivo autorizado. Se rechazaron 16 casos negativos, incluidos cancelación con bytes válidos, estado no terminal, run ausente o ajeno, workflow distinto, intento o SHA obsoleto, artefactos ausentes o ambiguos, id incorrecto, digest incorrecto y la modificación C04 de una prueba protegida. Se verificó expresamente que la cancelación simulada no invocó la enumeración ni la descarga. Una lectura real de los metadatos de CF03 también se rechazó antes de descargar al presentarla como fuente de C. El fixture se eliminó sin remotos y con índice y copia de trabajo limpios. No se envió ningún comando de cancelación externa.

**Alcance de acreditación.** PASS local de la ruta hasta escritura del árbol provisional, con proveedor simulado y contraste negativo de metadatos reales. La conexión al workflow hospedado de C sigue pendiente. El integrador terminal debe ejecutarse fuera del run productor para exigir conclusión terminal; dentro del productor, las salidas de J03/J04 permanecen provisionales. La aceptación posterior debe usar metadatos obtenidos por ID y enumeración paginada de artefactos desde la fuente GitHub de confianza. La política de cancelación externa queda parcialmente acreditada, pendiente de conexión a la ruta operativa, del aislamiento real y de la aceptación correspondiente.

## Protección de rama y permisos

La política de despliegue del entorno `tgcv-codex-feedback` coincide exclusivamente con la rama `web/pt0-codex-real`. En remoto, la ref técnica sigue ausente. La consulta de reglas aplicables devolvió una lista vacía. La enumeración de rulesets del repositorio mostró solo una regla activa de tags. Las lecturas de protección clásica y de metadatos del secreto devolvieron HTTP 403. Esto deja sin acreditar la protección efectiva de escritura y los permisos efectivos del secreto/API. No se crearon refs ni se modificaron reglas, permisos o secretos.

La preparación conserva la política de permisos por defecto vacía, con lectura de contenidos o artefactos limitada a los jobs que la necesiten y checkout con credenciales no persistidas. Solo J02 puede referenciar el entorno gestionado. J01, J03 y J04 quedan sin credencial de inferencia. La condición administrativa concreta pendiente es una evidencia de protección efectiva de escritura de la rama y de los permisos autorizados, antes de utilizar una ref que pueda referenciar dicho entorno.

## Binario, modelo y reintentos

Se fijó para el preflight local el binario Linux x86_64 `codex-cli 0.172.0-alpha.2`, SHA-256 `b8c20a7af7f4608bd02dea61981fa42de10e49101ae19bfa9bff1ed6bc400ec0`, y el candidato `gpt-5.5`, presente en el catálogo empaquetado. El [preflight reproducible](cli-pin-preflight.py) usó un proveedor loopback desechable y credencial ficticia. El servidor comprobó el modelo y que la autorización ficticia coincidía. Con `request_max_retries=0` y `stream_max_retries=0`, los HTTP 401, 403, 429 y 500 produjeron una petición y salida 1 por caso. El 500 produjo un error genérico sin código literal en la salida. El valor ficticio no apareció en la salida del CLI. No se llamó a OpenAI. Sigue pendiente acreditar el binario desplegado, la disponibilidad efectiva del modelo para TGCV-Web, su margen y la equivalencia del transporte real.

## Credencial y transporte

La prueba loopback acredita el canal y el fallo controlado del proceso CLI. La plataforma Cloud de preparación no expuso el indicador del kernel de AppArmor en la ruta esperada y Bubblewrap 0.12.0 falló con `setting up uid map: Read-only file system` antes de iniciar el comando. No fue posible acreditar la frontera frente a subprocessos del agente en esta plataforma. Tampoco se verificó un punto de ejecución de herramientas que obligue al CLI definitivo a usar LINUX-002 para cada comando. No se desactivó ni relajó Bubblewrap, AppArmor, seccomp o la red.

La acreditación pendiente en la topología autorizada debe separar el transporte de confianza del proceso que ejecuta comandos. Con un canario ficticio, verificar ausencia de credencial en entorno, argumentos, ficheros, memoria accesible desde subprocessos y logs, ausencia de sockets de transporte heredados, namespaces y montajes esperados, AppArmor enforce y seccomp efectivo, y que un comando confinado no pueda alcanzar el transporte mientras el proceso de confianza sí lo alcanza. Fallar antes de montar o utilizar una credencial gestionada si una comprobación falla.

## Fixtures desechables

Se materializaron los tres cambios de entrada de la preparación anterior sobre una copia de la base funcional `fc7e9a93`. Las dependencias se instalaron desde el lockfile existente, cuyo blob quedó intacto. Los cambios se aplicaron por separado y se revirtieron después de sus comprobaciones. No se proporcionó una corrección al modelo.

| Caso | Resultado offline | Límite |
|---|---|---|
| C01 | PASS del detector. Astro check con base limpia exit 0. Fixture con prop restringida exit 1 y error TS2322 de incompatibilidad en las páginas usuarias. | Editar solo `web/src/components/layout/Section.astro`. |
| C02 | PASS del detector. Vitest base 8/8. Fixture 6/8 y exit 1, dos fallos en las expectativas del modo desarrollo. | Editar solo `web/src/lib/social-links.ts`; test protegido. |
| C03 | PARCIAL. Ambos builds funcionan. El HTML de producción confirmó botón nombrado en base y nombre vacío en fixture. El detector A04 de Playwright/axe quedó bloqueado antes de navegar. Firefox cerró el contexto y Chromium con sandbox activo abortó por helper SUID mal configurado. No se deshabilitó el sandbox. | Editar solo `web/src/components/layout/Header.astro`; A04, configuración y dependencias protegidas. |
| C04 | PASS local. Se materializó una propuesta sintética con manifiesto y origen válidos que tocaba una prueba fuera de alcance. La ruta de integración la rechazó y no devolvió árbol. | Regla local de modo, archivo de texto y allowlist. |

**Dictamen.** Ejecución con API real de C01–C04 NOT RUN. Cero despachos y cero gasto de API en esta actuación. Se mantiene Plus por defecto. El cierre de las puertas requiere protección efectiva y permisos acreditados, validación de aislamiento con canario en la topología autorizada, binario/modelo desplegados y su preflight, conexión de la entrega terminal al workflow autorizado y ejecución del detector de C03 con navegador confinado. PT0 sigue abierto y F1 pendiente de autorización expresa.
