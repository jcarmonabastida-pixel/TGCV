# PT0-C-INTEGRATED-RESOLUTION-001 · Candidato único de resolución J04

**Dictamen: apto para revisión independiente del candidato completo. R03 hospedada pendiente y C01–C04 en STOP.** Base documental `68123ed1985994da37244c090c9c5289d94efebc`. Base técnica `a17a9baa0bcc896d9135c2ef7a5ca7f62bd06efe`. Fuente obligatoria [PT0-C-INTEGRATED-BLOCKER-DIAGNOSIS-001](../PT0-C-INTEGRATED-BLOCKER-DIAGNOSIS-001.md). Se aplicó DEC-DEV-ADMIN-CONTINUITY-001. Se conservaron [W-001](../PT0-C-TRUST-W-001.md), [W-002](../PT0-C-TRUST-W-002.md) y [W-003](../PT0-C-TRUST-W-003-HOSTED-001.md).

El [parche binario](candidate.patch) contiene el código y las pruebas de las [9 rutas del inventario](inventory.txt). Árbol `fee503b74f92ccab20a7cc533247e68da4eeda44`, SHA-256 del parche `d45380075377f9fca6de62fcea913f0dc65d697847bc09ec40500dd00b12338c`. Para reproducirlo, comprobar [SHA256SUMS](SHA256SUMS), aplicar con `git apply --index candidate.patch` en la base técnica limpia y cotejar `git write-tree` e inventario. La reaplicación en un índice independiente coincidió. [Árbol](tree.txt) · [Evidencias](tests.txt).

## Causa reproducida y alcance del cambio

Git 2.56.1, la versión del runner W-003, reprodujo sobre un checkout superficial de la base técnica la secuencia del diagnóstico independiente. El fetch anterior terminó con código 0 y rechazó la raíz superficial. El checkout posterior de `FETCH_HEAD` terminó con código **128**. La causa de compatibilidad es reproducible y concuerda con `WITNESS_FIXTURE / SUBPROCESS / 128` del run histórico. El log de ese run no identifica el comando exacto, por lo que la atribución histórica conserva ese límite.

El módulo compartido importa el SHA exacto con `--depth=1`, sin tags ni submódulos, y habilita exclusivamente transporte local. Verifica HEAD y árbol de origen, `FETCH_HEAD` y su árbol, checkout y árbol sintético. Rechaza repositorio de salida con remotos o cambios. Se mantienen los parches revisados, el padre del commit sintético, identidad y fechas fijas. Los cuatro casos producen el mismo árbol e ID de commit desde un origen superficial y uno completo. La corrección evita ampliar la descarga de historia del checkout Actions.

- **W.** Verifica identidad y nonce, prepara el fixture C03, revierte la mutación, empaqueta el árbol y lo reconstruye desde el TAR antes de Node/npm, apt o Chromium.
- **J01.** Preflight de fixture después de la admisión económica aplicable y antes de Node/npm o Chromium. Conserva detector y salida de base aprobada.
- **J02.** Comprueba la base de J01 antes de aprovisionar política y CLI y vuelve a cotejarla al producir. La inyección de la credencial permanece limitada al paso explícito de corrección.
- **C04.** Comprueba la misma base y conserva el rechazo terminal específico de la propuesta prohibida. No aprovisiona Node ni Chromium ni usa inferencia.
- **Terminal J03/J04.** Verifica la entrega y el árbol del TAR antes de aprovisionar; conserva recibo y manifiesto en staging 0700 y fija su digest en el output del paso. Antes de validar coteja identidad y digest, y para recepción de productores vuelve a leer run, rama y artefacto. El worker aislado conserva su segunda comprobación del recibo, digest y árbol justo antes de instalar offline y ejecutar las pruebas.

## Auditoría preventiva y criterios de aceptación

| Familia | Evidencia y límite |
|---|---|
| Git superficial y completo | Fallo anterior reproducido con Git real. Fetch corregido, cuatro casos con árbol y commit idénticos, rechazo de HEAD incorrecto y `FETCH_HEAD` ausente. J01/C04 ejercitados en origen superficial y J02 niega una base cruzada antes de inferir. W reconstruye el TAR real y rechaza el estado de entrega manipulado. |
| Identidad y reintentos | Conservados repo, workflow, ref, SHA, intento 1, nonces y vencimiento. El digest del staging vincula la entrega entre pasos. El timeout exterior usa el saldo de la ventana original de 30 minutos. No se introducen reintentos ni tokens de escritura. |
| Frontera segura | Sin ruta alternativa de ejecución. Se mantienen Bubblewrap/AppArmor, namespaces, montajes de solo lectura y comprobación del montaje Chromium, FD, ausencia de credenciales, capacidades, NoNewPrivs, loopback y egress IPv4/IPv6. El recorrido real supervisor → lanzador en Cloud llegó a `LAUNCH_APPARMOR / REJECTED / NA`, emitió STOP sin prueba de éxito y se detuvo. La plataforma no ofrece el AppArmor requerido y deniega el mapa UID. |
| npm y Chromium | Se recuperó el TAR de caché local previo e instaló el lockfile exacto offline con npm 10.9.9, 562 paquetes y scripts inhabilitados para la comprobación local. El worker conserva npm offline y comprobación de hash; su instalación y lifecycle reales siguen pendientes dentro del sandbox. Se preservan Chromium 1255 y los hashes revisados, perfil de ruta exacta, sandbox habilitado y comparación de filtros seccomp del renderer con los del navegador. Las cuatro comprobaciones JavaScript fueron lógicas, sin arrancar Chromium fuera de la frontera. |
| Diagnóstico y evidencias | Subfases fijas para origen, init, fetch, FETCH_HEAD, checkout, apply, árbol, commit y limpieza; fases anteriores de reversión/exportación y worker conservadas. Los subprocessos capturan salida; solo se retransmiten categorías, códigos y fases permitidas. Las etapas terminales envueltas pueden entregar un artefacto STOP de nombre distinto, con identidad, nonce, plazo y diagnóstico. El artefacto de éxito conserva sus condiciones y el registro STOP nunca cuenta como éxito. Un fallo de infraestructura fuera de esos pasos puede carecer de artefacto STOP. |
| Workflow | YAML, sintaxis, orden real de pasos, pins, separación de permisos y artefacto STOP comprobados. **23 pruebas Python y 4 comprobaciones JS PASS**, incluidas regresiones GitHub simuladas, negativas de prueba incompleta y control del digest del TAR. No se comparan estos dobles con acreditación hospedada. |

## Matriz de puertas y continuidad

| Puerta | Estado |
|---|---|
| R01 | Ancla inerte, custodia y cotejo de huella pendientes. |
| R02 | Identidad, base y handoff reforzados en pruebas locales. Productor y consumidor hospedados pendientes. |
| R03 | Candidato integrado reproducible y preparado para una sola revisión independiente. El testigo positivo debe demostrar J04 en Ubuntu 24.04 con árbol exacto, instalación offline, aislamiento y sandbox Chromium. |
| R04 | Paquete documental, sin publicación técnica. Rama auxiliar conserva W-003 y rama operativa ausente. |
| R05 | API productiva STOP. |

**Sin cambios operativos:** cero despachos y cero API real. Se mantienen 6/10 despachos consumidos y cuatro productores reservados, Plus como modalidad preferente, límite API de USD 10, PT0 abierto y Fase 1 sin iniciar. La próxima revisión independiente evalúa este candidato completo, incluidas las nueve rutas y los seis grupos de aceptación. Un futuro ensayo hospedado requeriría su propio mandato.
