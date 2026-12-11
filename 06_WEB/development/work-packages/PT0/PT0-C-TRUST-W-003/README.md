# PT0-C-TRUST-W-003 · Diagnóstico y candidato documental

**Dictamen del 11 de diciembre de 2026. Candidato apto para revisión independiente. R03 sin acreditación positiva hospedada.** C01–C04 y publicación operativa en STOP. Base documental `59c6820e049aa62b3b6e4568850f57318c1de828`, base técnica `9b9901e95e2a0e174cb3f4517fab1120fbf95f32`, y política DEC-DEV-ADMIN-CONTINUITY-001 de ambos AGENTS.md. Se conservan [W-001](../PT0-C-TRUST-W-001.md), [W-002](../PT0-C-TRUST-W-002.md) y el [dictamen independiente de W-002](../PT0-C-TRUST-W-002-INDEPENDENT-REVIEW-001.md).

## Causa y alcance del diagnóstico

El [run 48789461959](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/48789461959) pasó Gate, npm y preparación de Chromium, falló en el paso de entrega y ejecución con un `CalledProcessError` genérico y retiró el perfil Chromium. El código de W-002 reduce el error tanto de comandos Git como del lanzador a esa misma clase. No quedó constancia del subproceso fallido. El fixture de esa revisión sí se reprodujo en Git 2.56.1 local con árbol `cf9fc48eab17020e9cd8a2e7218abf4626445fa5`, pero el resultado no permite atribuir el fallo histórico al lanzador ni a Git.

**Causa demostrada en el entorno actual:** el supervisor y el lanzador reales del candidato alcanzaron el control de AppArmor y devolvieron `PT0-J04 phase=LAUNCH_APPARMOR error=REJECTED rc=NA`, exit 1 y stdout vacío. Cloud carece del indicador AppArmor requerido y deniega el mapa UID de un namespace de usuario con filesystem de solo lectura. No se entró al worker ni se ejecutó el navegador. Este bloqueo local es una incompatibilidad de la plataforma, con parada segura. La causa histórica exacta del fallo hospedado permanece sin demostrar.

## Defectos reproducibles y correcciones

| Defecto | Corrección y contraste |
|---|---|
| Diferentes etapas aplastaban el diagnóstico a una clase genérica, y el lanzador descartaba incluso la categoría segura del worker. | El supervisor distingue fixture, reversión, árbol, TAR, exportación, lanzamiento y prueba. El lanzador separa insumos, AppArmor, Chromium y Bubblewrap. El worker separa namespaces, AppArmor, montajes, egreso, toolchain, caché, recibo, árbol, instalación y validaciones. Solo se puede retransmitir un registro completo con fase y categoría de enumeraciones cerradas y código de retorno acotado. Los errores sin registro válido se clasifican en el proceso que los observó. |
| El recibo de W usaba un nonce fijo aunque el despacho tenía uno único. | El testigo incorpora al recibo el nonce hexadecimal de la ejecución que pasó el Gate; el árbol, digest y resultado quedan vinculados a ese recibo. Un recorrido Git real comprueba el vínculo. |
| El supervisor podía aceptar una prueba sin bloque de aislamiento ni confirmación Chromium si coincidían manifiesto y hash de caché. El montaje del bundle Chromium tampoco figuraba entre los comprobados por el worker. | Se exige el bloque completo y exacto, incluido montaje del navegador de solo lectura para C03 y veredicto Chromium booleano. Las pruebas rechazan evidencia ausente, incompleta o con tipos incorrectos. |
| `Seccomp=2` y `NoNewPrivs=1` pueden heredarse del runner y no demuestran que un renderer haya instalado su propio filtro. La sesión de diagnóstico de Cloud ya presenta ambos valores. | La prueba de Chromium conserva el rechazo de flags de bypass y exige más filtros seccomp en cada renderer que en el proceso browser. Se comprueba que la evidencia heredada, ausente o incompatible se rechaza. La comprobación efectiva con Chromium hospedado sigue pendiente. |

La salida de aplicaciones y la salida cruda de procesos se mantienen capturadas. El canal de diagnóstico no publica comandos, paths, recibos, variables ni texto libre del subprocess. El nuevo módulo se carga explícitamente desde el directorio revisado cuando Python ejecuta el lanzador con `-I`. Ante cualquier error, la salida de prueba de éxito permanece cerrada.

## Reproducción y alcance de validación

- Se ejecutó la cadena real de Git para fixture, aplicación y reversión del parche, árbol, archivo TAR, digest y reconstrucción del índice desde su extracción. La prueba interceptó la instalación antes de ejecutar el payload. También constató que un TAR alterado se rechaza antes de instalar. Se ejercitó, por separado, la invocación real supervisor → lanzador con los argumentos y el entorno de producción limpiado.
- Pasaron **16 pruebas Python** entre integración y regresión, y **4 comprobaciones JavaScript** del criterio seccomp. Se verificaron sintaxis Bash/JavaScript, YAML, modos `workflow_dispatch` y permisos. Las pruebas que simulan GitHub, evidencia de aislamiento o salida del worker no son PASS hospedado.
- Se revisaron las interfaces Ubuntu 24.04, Bubblewrap de distribución y sus montajes, perfiles AppArmor, versiones Node/npm fijadas, caché offline, hashes/versiones de Chromium, sandbox y prueba del navegador. La corrección npm de W-002 permanece intacta. No hay prueba positiva nueva del kernel/AppArmor de Ubuntu, Chromium en namespaces ni de sus perfiles efectivos. No se sustituyeron por ejecución con red abierta. El plazo existente de 30 minutos y la separación de credenciales se conservan.
- El [parche](candidate.patch) contra la base técnica se reaplicó en un índice independiente y reconstruyó el árbol `8101214c1bbfac6101afde7462d6a2ae10d8b398` con [11 rutas](inventory.txt). SHA-256 del parche `247283ad6af55e501d26317862e0d7f567f48ea4a0c0332eeb8f3a59f46eacf8`. [Identidad de árbol](tree.txt) · [Manifiesto SHA-256](SHA256SUMS) · [Salida de pruebas](tests.txt).

## Matriz de aceptación

| Puerta | Estado |
|---|---|
| R01 | Ancla inerte. Pendientes implantación de custodia y cotejo de huella. |
| R02 | Vínculo de la prueba W con nonce y recibo reforzado localmente; consumidor terminal productivo sigue pendiente. |
| R03 | Diagnóstico seguro, controles de prueba reforzados e integración Git local PASS. Falta revisión independiente y testigo positivo hospedado, incluidos árbol exacto, instalación offline, namespaces, AppArmor/egreso, credenciales, montajes y sandbox Chromium. |
| R04 | Candidato en formato documental. Rama técnica en el SHA de W-002. Rama operativa ausente y publicación protegida STOP. |
| R05 | API productiva STOP. Cero invocaciones reales. |

**Perímetro:** cero despachos nuevos, sin publicación técnica ni cambios en `main`, secretos, permisos o rulesets. Se mantienen 5/9 despachos consumidos, cuatro productores reservados, Plus como modalidad preferente, límite API de USD 10, PT0 abierto y Fase 1 sin iniciar. El candidato queda disponible para revisión independiente. Un futuro ensayo hospedado requeriría su propio mandato.
