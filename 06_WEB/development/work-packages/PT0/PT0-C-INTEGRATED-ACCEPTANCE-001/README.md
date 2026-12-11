# PT0-C-INTEGRATED-ACCEPTANCE-001 · Cierre integrado de las cautelas

**Dictamen del 11 de diciembre de 2026. Las dos cautelas superan las comprobaciones locales de aceptación. El paquete está preparado para una revisión independiente del candidato completo. R03 hospedada y C01–C04 operativos siguen en STOP.**

Referencia revisada conservada `fee503b74f92ccab20a7cc533247e68da4eeda44`, de [PT0-C-INTEGRATED-RESOLUTION-001](../PT0-C-INTEGRATED-RESOLUTION-001/README.md). Cautelas de [PT0-C-INTEGRATED-RESOLUTION-INDEPENDENT-REVIEW-001](../PT0-C-INTEGRATED-RESOLUTION-INDEPENDENT-REVIEW-001.md), incluida su última actualización documental `8d5d6434`. Los antecedentes W y las decisiones aplicables, incluida DEC-DEV-ADMIN-CONTINUITY-001, mantienen su alcance.

El [parche consolidado](candidate.patch) contiene código, workflow y pruebas, contra la base técnica original `a17a9baa0bcc896d9135c2ef7a5ca7f62bd06efe`. Sus [11 rutas](inventory.txt) reconstruyen el nuevo árbol `43ed7475d54c1fce6621784ae1de7368ad380bc6`. La revisión puede comprobar el [manifiesto SHA-256](SHA256SUMS), aplicar el parche en un índice limpio de esa base y cotejar [árbol e inventario](tree.txt). El árbol de referencia queda trazado por separado y permanece recuperable en su paquete original. [Registro de pruebas](tests.txt).

## 1. Preflight exterior del TAR

- **Procedencia.** W genera el TAR mediante `git archive --format=tar` a partir del fixture reconstruido del SHA admitido. Para consumidores, J03 lo genera desde el árbol de la integración validada conforme al recibo terminal, la política de rutas y el digest del artefacto productor. El TAR exterior no se toma del ZIP del productor. Git escribe sobre un archivo nuevo con tope de tamaño del kernel; ninguna salida de fallo cruda se entrega al log. Se verifica el SHA-256 del flujo completo y el ID del árbol Git desde los bytes y modos reales.
- **Contrato acotado.** TAR sin compresión, máximo **128 MiB** en disco y durante generación; **8192 cabeceras** como máximo, incluidos registros extendidos; **112 MiB** de carga útil total y **32 MiB** por archivo. Profundidad máxima 32. Solo USTAR de archivos regulares y directorios, con extensión local PAX de un único atributo `path` y máximo 1024 bytes. El árbol de referencia contiene 3290 archivos, 211 directorios, ocho cabeceras PAX de ruta y 94.507.145 bytes de carga útil. Se valida el cierre del TAR, el padding y la ausencia de contenido posterior.
- **Aislamiento de contenido.** El preflight exterior lee el TAR sin extraer archivos ni ejecutar Git, filtros, atributos o scripts sobre el contenido. Rechaza el archivo de entrada si es enlace o tipo no regular. Dentro del TAR se rechazan enlaces simbólicos y duros, dispositivos, FIFO, tipos dispersos u otros tipos ajenos al contrato, rutas absolutas, ascenso, nombres de control o reservados, duplicados, padres ausentes y colisiones. Dentro de J04 se repite el contrato y se materializan únicamente archivos regulares y directorios privados. La validación no usa `extractall` ni el índice de una copia de trabajo, y reconstruye los objetos Git por bytes. Ningún payload se ejecuta antes del árbol y digest verificados.
- **Rechazos demostrados.** Tamaño, número de entradas, volumen y tamaño por archivo, digest o árbol incorrecto, cabecera o trailer malformado, enlaces, ruta fuera de contrato, duplicado, entradas especiales y PAX de ruta inválida. El control de identidad se contrastó con Git real, incluidos paths PAX y modo ejecutable.

## 2. Evidencia STOP y recorrido integrado

1. El Gate contrasta en GitHub repo, workflow, evento, run, intento, SHA, rama, título y nonce. El modo consumidor verifica también la identidad de la ejecución productora que fija el inicio de la ventana. Solo tras pasar esa admisión se generan el registro canónico de alcance `terminal_dispatch_gate` y su digest SHA-256 como outputs del paso.
2. Los tres pasos terminales verifican el digest, el esquema canónico y la coincidencia del registro con el contexto efectivo de ejecución, caso, modo, SHA de workflow y código, run, intento, nonce, rama y plazo. El vencimiento debe ser el inicio de la ventana admitida más 1800 segundos. El supervisor pasa el run que fija la ventana al handoff, que comprueba también run y vencimiento contra el estado preparado y, en consumo, contra la relectura terminal.
3. Ante un fallo admitido, se emite un artefacto con nombre STOP, alcance, registro de admisión con digest, fase, categoría y código sanitizados. Se elimina el antiguo `identity_verified`. El campo `j04_positive_evidence: false` y el tipo `terminal_diagnostic` impiden confundir el diagnóstico con acreditación. Si falta o no coincide la admisión, el paso se detiene antes del subproceso y no genera una evidencia que simule admisión. La ausencia de STOP ante fallos no instrumentados no prueba éxito.
4. El artefacto positivo permanece diferenciado y añade el digest de la admisión. Solo el recorrido exitoso con manifiesto, aislamiento, prueba Chromium y plazo comprobados puede producirlo. C04 conserva su recibo de rechazo específico, sin inferencia ni artefacto positivo de aislamiento.

## 3. Evidencia disponible y límites

- **28 pruebas Python y cuatro comprobaciones JavaScript PASS.** Incluyen Git superficial/completo y fixture, npm/firmas simuladas según los tests existentes, TAR real y alterado, límites negativos, diagnóstico sin texto crudo, contexto y digest de admisión manipulados, ausencia de ejecución en preflight y rechazo de pruebas incompletas.
- Sintaxis Bash y JavaScript, YAML, orden de preflight, separación del entorno de pago y artefactos STOP/éxito comprobados. Se usó el Gate del YAML con respuestas GitHub sintéticas, se ejecutó el recorrido real del fixture, hash del TAR y subproceso de lanzamiento, y se cotejó el STOP contra el digest de la admisión. Resultado local `LAUNCH_APPARMOR / REJECTED / NA`, sin salida de éxito. Cloud sigue denegando el mapa UID. No se ejecutó el worker o navegador fuera del aislamiento.
- Permanecen las garantías de namespaces, AppArmor, ausencia de capacidades y credenciales, montajes de solo lectura, egress, instalación offline, prueba Chromium y seccomp incremental. Ninguna simulación del Gate o del worker acredita estos controles en Ubuntu hospedado.

| Puerta | Estado |
|---|---|
| R01 | Ancla inerte; custodia y cotejo de huella pendientes. |
| R02 | Registro de admisión, nonce, plazo y handoff contrastados localmente. Productores y consumidores reales pendientes. |
| R03 | Cautelas de seguridad y semántica cerradas en pruebas locales. Pendiente acreditar en host el árbol exacto, caché offline, namespaces, credenciales, red y Chromium confinado. |
| R04 | Revisión documental única. Rama auxiliar técnica en W-003, rama operativa ausente y publicación protegida STOP. |
| R05 | API productiva STOP, consumo real USD 0. |

**Perímetro.** Cero nuevos despachos, consumo de API o publicación técnica. Sin cambios en main, permisos, secretos o rulesets. Se conservan 6/10 despachos consumidos, cuatro productores reservados, USD 10 y Plus preferente. PT0 abierto, Fase 1 sin iniciar. La siguiente revisión debe contrastar el candidato conjunto; cualquier acreditación hospedada requerirá autorización propia.
