# PT0-C-TRUST-CLOSURE-001 · Preparación del cierre de confianza

**Dictamen del 11 de diciembre de 2026. Candidato para revisión independiente. C01–C04 en STOP, PT0 abierto, Fase 1 sin iniciar.** Plus sigue siendo la modalidad preferente. El límite del circuito de pago es USD 10 y el mandato vigente conserva 3/7 despachos consumidos y cuatro productores reservados.

Base documental `d1ed88e12536bf289164ecc5d21c17f6ff92d704`. Se recuperó y reconstruyó el [candidato corregido](../PT0-C-OPERATIONAL-CORRECTION-001-REPORT.md) contra `1c44bba19429f5bc369990873a2406016dcee1f5`. El árbol de entrada `8b465346b7b51d76b8fe41f6635715532b3f3210` y el hash del parche `cfb9b8d75d7efaed3ad8906f5befe07fb0497478aa2a7fa5a14b048572ba163f` coincidieron. Se aplicaron los bloqueos del [dictamen independiente](../PT0-C-OPERATIONAL-CORRECTION-INDEPENDENT-REVIEW-001.md), el [mandato integrado](../PT0-CLOSURE-INTEGRATED-01.md) y la [evidencia administrativa](../PT0-C-ADMINISTRATIVE-EVIDENCE-001.md). B12, CF03/B10, H01–H06 y CLI–LINUX-002 conservan su alcance acreditado.

El [parche integral](candidate.patch) se aplica sobre la misma base técnica. Incluye la utilidad `finance.py`, el adaptador `hosted_terminal.py`, el aprovisionamiento y testigo de navegador, las pruebas focalizadas y el YAML con modos explícitos. El [árbol](tree.txt), [inventario](inventory.txt), [hashes](SHA256SUMS) y [evidencias locales](tests.txt) permiten reproducirlo. El marcador del ancla sigue inerte. El parche documental almacenado aquí carece de efecto sobre el workflow registrado.

## 1. Emisión económica por Dirección

**Puesto de emisión propuesto.** Usar una sesión hospedada privada de confianza, interactiva, desechable y bajo control exclusivo de Dirección. Preparar allí el código revisado y OpenSSL de distribución. No entregar acceso al agente productor, al runner de Actions ni a los procesos de revisión. Dirección debe disponer de un almacén corporativo autorizado para conservar el PEM cifrado y una copia cifrada recuperable. Guardar la frase de paso por un canal separado. La disponibilidad de ese puesto y almacén debe confirmarse antes de generar la clave. Para firmar, recuperar el PEM cifrado solo en la sesión privada, mantener archivos con permisos de propietario, cerrar la sesión desechable tras verificar la custodia y retirar las copias temporales. Nunca incluir el PEM privado, frase, recibos reales o extractos de Usage en GitHub TGCV público, logs, Actions o conversaciones. Ante sospecha de exposición o pérdida, STOP y nueva revisión de clave, árbol y autorización.

Desde `web/feedback-poc/c_operational` del candidato reconstruido:

```bash
python3 -B finance.py generate custodia-nueva
python3 -B finance.py fingerprint custodia-nueva/authority.pub
python3 -B finance.py nonce
```

OpenSSL pide la frase de paso en el terminal. `generate` crea un directorio nuevo, guarda la clave privada como PKCS#8 cifrado con AES-256 y emite la pública y su huella. Dirección entrega al revisor el PEM público por el canal documental y confirma por un canal autenticado distinto los 64 dígitos de SHA-256 de su clave pública en DER SubjectPublicKeyInfo. El revisor obtiene la huella desde los bytes recibidos, coteja toda la cadena con Dirección y registra fecha, identidad de ambos revisores, huella y blob del PEM. Al fijar el ancla se repite el cálculo sobre los bytes que se reconstruyen y publican. La clave operativa solo se obtiene de ese archivo del commit revisado.

Antes de cada C01–C03, el revisor coteja tarifa vigente del modelo, proyecto, ventana de Usage, cargos pendientes y saldo disponible con Dirección. Conservar en privado el expediente fechado con fuente, cifras, reserva, tope restante y juicio de reconciliación. Ante Usage incompleto, discrepancia, imposibilidad de atribuir gasto, margen insuficiente o desfase de reloj, detener. Elegir un cupo conservador, menor o igual al menor margen verificable del proyecto y de USD 10 menos el gasto acumulado. Cada recibo vincula esos datos al SHA final, caso y nonce asignados y caduca a los 30 minutos. No emitir varios recibos concurrentes ni reutilizar nonce, recibo o caso.

```bash
python3 -B finance.py issue C01 "$sha_final" "$nonce" \
  --private custodia-nueva/authority.pem --public custodia-nueva/authority.pub \
  --fingerprint "$huella_cotejada" --evidence "$expediente_privado" \
  --input-rate "$tarifa_entrada" --output-rate "$tarifa_salida" \
  --spent "$gasto_acumulado" --cap "$cupo_caso" --output recibo-c01.txt
python3 -B finance.py verify C01 "$sha_final" "$nonce" recibo-c01.txt \
  --public custodia-nueva/authority.pub --fingerprint "$huella_cotejada" \
  --evidence "$expediente_privado"
```

Tarifas en USD por millón de tokens. Gasto y cupo en USD. Se admiten punto o coma decimal y hasta seis decimales. Copiar el recibo completo al control de despacho sin editarlo. La ejecución pública puede exponer el sobre y sus importes a lectores con acceso a los metadatos de despacho. Dirección debe aprobar expresamente la clasificación del sobre antes de transmitirlo. El sobre contiene únicamente importes del caso, identificadores técnicos y el hash de la evidencia privada. El mediador verifica firma, identidad, vigencia y digest, reserva cada solicitud, rechaza fallos y no reintenta. C04 utiliza `{}` y queda sin inferencia.

## 2. Arquitectura hospedada y hora límite

Se propone reutilizar el workflow manual registrado `446927310` y Ubuntu 24.04 de GitHub Actions. La copia de registro en la rama por defecto ya declara `workflow_dispatch` en la misma ruta. Verificar por lectura que sigue registrada, activa y que el formulario/API de despacho acepta los inputs de la revisión seleccionada. No cambiar `main` para resolver una incompatibilidad. El job terminal vive en otro run y VM, con `contents: read` y `actions: read`, sin entorno de pago. Solo J02 del productor referencia el entorno con secreto.

```mermaid
sequenceDiagram
    actor D as Dirección
    participant R as Revisor independiente
    participant P as Actions · productor
    participant G as GitHub · metadata y artefactos
    participant C as Actions · consumidor
    participant V as J04 · worker aislado
    R->>D: Contrasta tarifas, Usage, saldo, SHA y nonce
    D->>P: Despacho autorizado con recibo firmado
    P->>G: Artefacto provisional y conclusión terminal
    R->>G: Lee identidad y vigencia desde el registro de despacho
    R->>C: Despacho posterior con recibo terminal y digest cotejados
    C->>G: Relee, descarga por ID y coteja de nuevo
    C->>C: J03 · aplica en índice desechable
    alt C01–C03 y parche admisible
      C->>V: Árbol, TAR y recibo independiente por montajes de solo lectura
      V->>V: Prueba aislamiento, reconstruye árbol, instala offline y valida
      V-->>C: Evidencia del mismo árbol
    else C04
      C->>C: Exige rechazo edit-scope
    end
    C->>G: Publica evidencia mínima dentro de la ventana
    R->>D: Verifica ambos runs y reconcilia Usage
```

1. **Recepción y custodia.** El revisor usa un checkout dedicado en el SHA publicado y acceso GitHub de lectura mediante el canal hospedado autorizado. Obtiene caso, SHA, nonce y run ID del registro independiente de despacho. Una vez que GitHub indica intento 1 completado con éxito, ejecuta `python3 -B hosted_terminal.py review C01 "$sha_final" "$nonce" "$run_id"`. Revisa contra el registro, conserva el recibo canónico y su digest en el expediente de control y entrega al operador las dos líneas. El productor no controla esos inputs. El operador selecciona `consume`, mismo SHA, caso y nonce, `signed_budget={}`, y suministra ambas líneas. No se requiere estación local ni credencial de escritura para el revisor. Separar custodia económica privada de metadatos terminales publicables. Conservar en evidencia aprobada IDs, horas UTC, hashes y resultados antes de la caducidad de Actions. Custodia externa privada de archivos originales solo por vía expresamente autorizada.
2. **J03.** Coteja la conclusión e identidad GitHub del productor y el único artefacto con nombre esperado, digest, vigencia, repositorio, rama, SHA, intento, caso, nonce, workflow y blob. Tras descargar relee run, head y lista de artefactos. Reconstruye la base sintética, aplica el parche en índice desechable y comprueba scope. C04 debe llegar a `edit-scope`; un fallo anterior o la creación de un árbol aceptado detienen el circuito. Para C01–C03, exporta TAR con digest y manifiesto de árbol provisional y mantiene separado el recibo cotejado.
3. **Aprovisionamiento.** En el runner exterior, el script fija Node 22.23.5/npm 10.9.9, registra hash del lockfile, precarga una caché fresca mediante npm sin scripts y con HOME y configuración vacíos, empaqueta solo `_cacache` y calcula SHA-256. Para C03 usa el Playwright del lockfile, las dependencias de sistema del navegador y el script acreditado para Chromium 1255 con binario, ubicación y perfil AppArmor revisados. La limpieza se intenta incluso tras fallo. El worker vuelve a comprobar versiones y hash y solo instala con npm offline.
4. **J04.** El supervisor pasa el TAR y recibo por montajes de solo lectura y arranca Bubblewrap con entorno nuevo, descriptores cerrados y namespaces separados. El testigo exige identidad distinta de namespaces de red, PID y montajes, acceso a loopback propio, denegación del listener del host, ausencia de ruta IPv4 e IPv6, ausencia de rutas del host y sockets heredados, montajes de solo lectura, capacidades nulas y `NoNewPrivs`. Comprueba los bytes del TAR y reconstruye el árbol Git completo antes de ejecutar el detector original y `npm run validate`. Para C03 también lanza Chromium con sandbox habilitado y comprueba ausencia de flags de bypass, seccomp y `NoNewPrivs` efectivos en renderers. El resultado sigue provisional. El worker carece de secreto GitHub o API y de camino alternativo de ejecución.
5. **Ventana.** Deadline único = `created_at` del run productor + 1.800 s, en UTC. Se imputan cola y cierre del productor, revisión, entrega, cola del consumidor, aprovisionamiento, J03, J04, limpieza y cierre remoto. La segunda ejecución no reinicia la ventana. Preparar operador y revisor antes de iniciar, guardar tiempo y presentar entrega al cerrar el productor. El consumidor comprueba el plazo al admitir y antes de publicar, acota procesos al saldo y el revisor coteja el cierre GitHub y el artefacto antes del vencimiento. Al llegar al límite sin ambas conclusiones válidas, cancelar el run activo por identidad verificada si está autorizado, descartar el árbol, reconciliar Usage y pasar a STOP. GitHub no garantiza cola ni tiempos de cierre. El testigo debe registrar la duración y permitir decidir si queda margen real para la topología completa.

## 3. Propuesta única de despachos y decisión agrupada

**Solicitar cinco despachos adicionales, todos sin API, intento 1 y cero reintentos.** Uno para el testigo positivo `witness` en `web/pt0-c-trust-witness`, con el candidato sin ancla, fixture C03 de reversión conocida y runner aislado. Cuatro consumidores posteriores, uno por cada productor autorizado, contando el de C04 para probar el rechazo terminal. Total máximo propuesto: 12 despachos de PT0 = 3 históricos + 4 productores reservados + 5 adicionales. Los ocho runs de los cuatro casos comparten cuatro ventanas de 30 minutos, una por caso. El testigo tiene su propia ventana. Si el primer testigo falla, caduca o revela incompatibilidad de la vía registrada, los cuatro consumidores quedan sin uso y los productores continúan en STOP. Verificar también el coste del runner estándar y la retención antes de autorizar. El límite API de USD 10 permanece.

El testigo prueba esta frontera J04 nueva con fixture conocido y no acredita por sí solo el recorrido productivo posterior al run. La intervención operacional solicitada es la entrega independiente y el lanzamiento del consumidor. Tras ese lanzamiento, la integración, el control de alcance y la revalidación son deterministas. Se requiere decisión explícita de Dirección sobre si ese relevo satisface el criterio vigente de ciclo sin intervención humana o si se acepta delimitar el criterio a la corrección e integración automáticas. Conservar STOP si se exige automatizar también el enlace entre runs. El diseño no presupone permisos de despacho, Apps nuevas, modificación de `main` ni un orquestador desatendido ya acreditado.

**Una intervención de Dirección.** Confirmar puesto privado y custodia de firma, asignar emisor/revisor/operador, entregar PEM y cotejar huella, aprobar clasificación de metadatos, decidir sobre el relevo y despachos, y autorizar de forma escalonada el testigo, los dos perímetros exactos de publicación y la ejecución condicionada. La creación de la rama protegida es actuación del administrador autorizado y queda condicionada al testigo y a la revisión del árbol definitivo. El revisor y el operador ejecutan las comprobaciones y tramitan los recibos de cada caso con Dirección conforme al procedimiento. La aceptación final queda reservada a Dirección.

## 4. Preflight de publicación y operación

1. **Reconstrucción independiente.** Verificar hashes del paquete y padre técnico. En checkout desechable y limpio de la base autorizada: `git apply --index --check candidate.patch`, `git apply --index candidate.patch`, `git write-tree` y contraste de inventario y diff binario. Para el árbol definitivo, sustituir únicamente el marcador `web/feedback-poc/c_operational/economy-authority.pub` por el PEM cotejado. Recalcular parche, inventario, SHA-256, árbol, blob PEM, blob YAML, SHA y padre del commit. Revisar estáticamente diff, YAML, modos, pins y pruebas focalizadas. Conservar el árbol sin ancla para el testigo. Solicitar aceptación delimitada al árbol si la política de workflows protegidos requiere excepción específica. Las excepciones B12 de otros árboles conservan su alcance.
2. **Antes de publicar.** Verificar alcance y autorizaciones de las ramas, triggers de Actions aplicables, PR, webhooks/Apps y controles observables. Si la visibilidad es insuficiente, exigir constatación administrativa o decisión expresa de riesgo residual para ese único push. Confirmar ruleset `29247744` activo para el nombre exacto de rama, operaciones restringidas y bypass exclusivamente administrativo previsto. Confirmar que `main` y el workflow registrado se mantienen intactos. Verificar entorno restringido a rama exacta y que solo J02 solicita su secreto. El administrador autorizado crea la rama operativa en el commit final exacto mediante creación fast-forward sin force. El workflow queda instalado con la rama, sin despacho automático.
3. **Relectura efectiva.** Verificar refs, SHA, padre, árbol, blobs, rutas, regla efectiva para la rama, solicitante y registro administrativo. Cotejar cobertura de creación, actualización, eliminación y force-push mediante reglas activas de la rama, inventario de bypass y registros de evaluación disponibles en GitHub. Si no se puede acreditar la aplicación efectiva por lectura, STOP. No probar con escrituras destructivas. Confirmar nombre/ruta/ID y estado activo del workflow, inputs en ref seleccionada y token mínimo por job. Vigilar ejecuciones inesperadas tras el push. Ningún despacho hasta pasar esta revisión.
4. **C01 → C02 → C03 → C04.** Admitir un caso cada vez. Justo antes de C01–C03, verificar acceso administrativo, saldo, tarifas y Usage y firmar recibo nuevo. Confirmar vigilancia y cancelación operativas. Despachar productor únicamente tras autorización y preflight, controlar J01 y J02 y después el consumidor dentro del plazo. Para C04 despacho productor con `{}` y consumidor posterior que acredite `edit-scope`. Ningún caso reintentado, sustituido o delegado ante error. Tras cada caso verificar resultados y reconciliar externamente Usage y cargos pendientes antes de liberar el siguiente, también tras error o cancelación. Conservar eventos y coste por caso, cadenas hash, tiempos y dictamen. No promover ni escribir automáticamente el árbol.
5. **Parada.** STOP ante divergencia de SHA, protección, identidad, estado, digest, scope, prueba, entorno, ventana, conciliación, modelo, transporte o margen. Fallo de autenticación, 429 o respuesta no acreditada detienen el mediador sin reintentos. Registrar uso observado, preservar evidencia admisible y suspender los siguientes casos. C04 exige rechazo específico y cero inferencia.

| Puerta | Evidencia verificable sin API real | Evidencia pendiente y condición |
|---|---|---|
| R01 | Utilidad local, firma efímera, importes exactos, hash de fuente, rechazo con marcador y de huella o margen incorrectos. | Huella cotejada, PEM fijado en árbol definitivo, tarifas/Usage contrastados y clasificación aprobada. Reconciliación efectiva de cargos tras cada invocación productiva. |
| R02 | Identidad de entrega y recibo ligados a digest; pruebas locales del relevo y rechazo. | Conclusión y artefacto de cada productor observados desde un segundo run, en ventana. El rechazo C04 puede acreditarse sin API tras autorización de su caso. |
| R03 | Aprovisionamiento, frontera y testigos implementados; lectura estática y pruebas focalizadas. | Testigo hospedado positivo de J04 con caché, egress, Chromium y árbol exacto. Completar luego verificación en el árbol de cada caso. |
| R04 | Procedimiento de reconstrucción, comparación y publicación; ruta de registro existente por Git. | Publicación expresamente autorizada y relectura efectiva de ruleset, rama, workflow, privilegios y disparadores. |
| R05 | Referencias administrativas previas, modelo permitido, contrato de presupuesto y frontera ficticia reutilizada. | Vigencia de margen/modelo antes de cada caso. Solo una invocación productiva autorizada acredita TLS al destino real, autenticación efectiva, ejecución gpt-5.5, Usage y coste atribuible. Tratar el primer C como observación supervisada, jamás como garantía anticipada. |

**Resultado local.** Cuatro pruebas nuevas PASS, comprobaciones estáticas y reconstrucción del árbol PASS. No se ejecutó el testigo ni se modificaron rama operativa, main, secretos, permisos o rulesets. La relectura y la revisión independiente de este paquete preceden cualquier nueva autorización operativa.
