# TGCV Web · TRACK-001 y TRACK-002

**Procedimiento oficial de Dirección. [Aceptación definitiva](../work-packages/TRACK-002/DEC-WEB-TRACK-006.md).** [Consultar los 46 WP](WP-STATUS.csv) · [Histórico](WP-HISTORY.csv) · [Libro](TGCV-WEB-TRACK-001.xlsx)

GitHub muestra los CSV como tablas. Buscar por WP y recargar tras cada commit. Cada revisión contiene una instantánea completa. El Excel ofrece filtros, agrupaciones, fórmulas y gráficos al abrirlo en un lector compatible. No se requiere ningún servicio de sincronización.

## Corte inicial

[Rama al inicializar](https://github.com/jcarmonabastida-pixel/TGCV/commit/fbba9b259607e64ec0d5d86eae1ac301ab30e68f) · [Catálogo](../TGCV_WEB_WORK_PACKAGES.md) · [Progreso](../TGCV_WEB_DEVELOPMENT_PROGRESS.md) · [Decisiones](../TGCV_WEB_DEVELOPMENT_DECISION_REGISTER.md) · [Aceptaciones](../work-packages/EXEC-002/Seguimiento-aceptacion.csv).

El histórico conserva las 15 entradas del libro recibido (SHA-256 9de2c921343e37c12364d9f3618e7436794d2dbeedd098f5b0b8bc61da60f587), incluidos hitos y fuentes. La primera entrada cubre solo PT0.1–PT0.7. Los WP sin transición parten de Pendiente según el corte original. Se excluyen cinco subtareas del recuento. No se imputan fechas reales, horas ni integraciones por inferencia.

El indicador de aceptación conserva la categoría original «Aceptado y cerrado». Para conocer qué se cerró consultar las columnas independientes. En PT1.1 se cerró la revisión, la integración sigue pendiente de autorización. PT3.1 se cerró con reservas y se integraron derivados documentales. PT4.1 solo cubre localización, sin fecha acreditada en la fila original. PT3.2 conserva la autorización del intento 1 hasta que una fuente canónica documente otro estado.

## TRACK-002 · Manual de Dirección

[Abrir el cuadro de mando](https://jcarmonabastida-pixel.github.io/TGCV-Tracking/). Mantener la pestaña visible para la consulta automática. Dashboard cuenta WP, no horas. Cada barra tiene su cifra. Seguimiento permite buscar por texto, combinar fase, responsable y estado, ordenar y abrir fichas con Intro. Histórico conserva el orden del CSV por defecto y muestra también hitos sin WP. Limpiar restablece los filtros. Los campos vacíos carecen de dato o asunto vigente. Contrastar el cierre y la integración por separado.

Comprobar el SHA, la fecha de datos y la hora local de consulta. Cada 180 s visibles se pregunta por el último commit de la ruta JSON en strategy/tgcv-web-master. Las pestañas ocultas suspenden la consulta. Al volver o recuperar conexión se respeta un mínimo de 60 s entre intentos y la espera por errores o cuota. Una revisión nueva carga el JSON por SHA y conserva el contexto compatible. Si hay error, consultar la última válida guardada en el navegador y esperar el reintento. Sin copia inicial no se presentan cifras. Web Locks y almacenamiento local coordinan pestañas del mismo origen y perfil. Su bloqueo puede multiplicar consultas. La cuota pública se comparte por IP. Objetivo inferior a cuatro minutos en condiciones normales, sujeto a cachés, red y cuota.

La descarga solicita el libro del SHA visible y solo lo entrega si coincide el SHA-256 y sigue vigente la revisión. El libro público sustituye los enlaces privados por el acta de saneamiento. Los hashes permiten detectar incoherencias, no autentican al autor.

## Contrato público propuesto · TRACK-VIEW v1

Aprobado en DEC-WEB-TRACK-005. UTF-8. Lista exhaustiva de propiedades de salida.

- version (1), generado (día lógico de generación ISO, máxima fecha acreditada para reproducibilidad, sin reloj de ejecución), sha256 (hexadecimal por nombre de ambos CSV y XLSX), estados (siete categorías ordenadas), catalogo y eventos. El SHA del commit procede de la API.
- catalogo contiene 46 objetos de cadenas con wp, fase, nombre, linea, responsable, dependencias, inicioPrevisto, finPrevisto, inicioReal, finReal, humanoBase, humanoReal, agenteBase y agenteReal. Horas decimales como texto. Vacío y cero son diferentes. El catálogo está fijado por huella.
- eventos contiene de 15 a 200 objetos ordenados con fecha, wp, anterior, estado, aceptacion, cierre, integracion y resumen como cadenas, más bloqueo, pendiente y accion como booleanos de presencia. Los primeros 15 llevan resúmenes revisados. Las nuevas notas, decisiones, referencias y textos de tareas se omiten. Las categorías no reconocidas se reducen a presencia sin detalle. El primer evento aplica a PT0.1–7. Cada transición posterior sustituye la situación del WP y conserva la fecha de entrada mientras mantenga la aceptación.
- El consumidor valida la serialización compacta en orden de emisión del catálogo y prefijo por SHA-256, esquema, vocabulario y continuidad. El productor compara también la plantilla reconstruida, las fórmulas, los productos completos y el prefijo de HEAD. Una nueva plantilla o vocabulario requiere revisión coordinada. Añadir eventos compatibles no requiere redesplegar.
- Sin credenciales, escrituras remotas, fuentes externas ni HTML interpolado. CSP limita las conexiones a GitHub. noindex es auxiliar y no restringe el acceso. No se consultan evidencias privadas.

## Cada cambio de estado o decisión

[DEC-WEB-TRACK-007](../work-packages/TRACK-002/DEC-WEB-TRACK-007.md) autoriza de forma permanente esta operación ante hechos acreditados. Consultar allí la correspondencia de estados y los límites. Cada evento repite la situación completa vigente. El SHA de respaldo debe existir antes del lote. Revisar el texto para difusión pública.

1. Trabajar en una copia limpia de strategy/tgcv-web-master actualizada con git pull --ff-only. Contrastar el cambio con el acta o registro de GitHub y comprobar que el commit citado existe y respalda el alcance. El script valida la forma del enlace sin consultar la red.
2. Desde este directorio copiar la cabecera de WP-HISTORY.csv a un lote externo y añadir una fila por transición, en orden. Una sola fila sirve para un WP. Completar la situación resultante, repitiendo los campos que sigan vigentes. No editar las salidas a mano.
3. Ejecutar con Linux, Python 3.10 o superior y biblioteca estándar.

```sh
python3 track.py check
# Fijar esta huella al preparar el lote, antes de editarlo. Conservarla con él.
base=$(sha256sum WP-HISTORY.csv | cut -d" " -f1)
python3 track.py apply /tmp/lote.csv "$base"
python3 track.py check
git diff -- WP-HISTORY.csv WP-STATUS.csv
```

4. Verificar que el histórico anterior permanece íntegro y que los cambios coinciden con la decisión. Revisar los disparadores de Actions antes de publicar. Si pueden activarse, detener la publicación. Dentro del mandato permanente, guardar juntos los cuatro archivos en un único commit. Sin forzar ni sobrescribir cambios concurrentes.

```sh
# Partir de un HEAD actualizado y limpio antes del lote.
git fetch origin strategy/tgcv-web-master
test "$(git rev-parse HEAD)" = "$(git rev-parse FETCH_HEAD)" || exit 1
git add -- WP-HISTORY.csv WP-STATUS.csv TGCV-WEB-TRACK-001.xlsx TRACK-VIEW.json
git commit -m "docs(web): actualizar TRACK-001 [skip ci]" -- WP-HISTORY.csv WP-STATUS.csv TGCV-WEB-TRACK-001.xlsx TRACK-VIEW.json
git push origin HEAD:refs/heads/strategy/tgcv-web-master
git fetch origin strategy/tgcv-web-master
test "$(git rev-parse HEAD)" = "$(git rev-parse FETCH_HEAD)" || exit 1
dest=$(mktemp -d)
git archive FETCH_HEAD . | tar -xf - -C "$dest"
(cd "$dest" && python3 track.py check && sha256sum *.csv *.xlsx TRACK-VIEW.json)
sha256sum *.csv *.xlsx TRACK-VIEW.json
```

Confirmar las mismas huellas y registrar el enlace al commit en el retorno. Si la rama avanza, recuperar el corte nuevo y volver a validar el lote. Para una recuperación independiente usar un clon nuevo o descargar los cuatro productos y track.py del mismo SHA. El bloqueo exclusivo del directorio serializa escritores cooperantes. Si se interrumpe una escritura, ejecutar check antes de leer o preparar un commit. El diario .track.pending restaura los cuatro originales incluso si se interrumpió la recuperación. Si ya terminó el commit local de archivos, comprobar primero si el evento existe. Nunca versionar diarios ni temporales. Si falla la restauración, conservar la copia y el lote para diagnóstico. El comando build reconstruye salidas a partir del histórico completo y un libro TRACK-001 compatible, solo para recuperación en copia separada. No sustituye a check.

## Esquema y controles

CSV UTF-8, coma, cabecera, comillas dobles para campos con comas. Vacío significa sin dato o sin asunto vigente. WP-HISTORY.csv es acumulativo. Mantener el prefijo del último commit y corregir mediante nuevas entradas.

| Campos | Contenido |
|---|---|
| fecha, wp | Día documentado AAAA-MM-DD e identificador exacto. No retroceder en fecha por WP. |
| anterior, estado | Pendiente, Autorizado, En ejecución, En QA, Pendiente de aceptación, Aceptado y cerrado o Bloqueado. |
| decision, nota, referencia | Identificador único de la decisión para la transición, alcance y URL GitHub con SHA completo de TGCV público. |
| aceptacion, cierre, integracion | Aceptación acreditada, alcance preciso del cierre e integración acreditada o pendiente. No dar por cerrado el WP por el cierre de una revisión. |
| siguiente, bloqueo, pendiente | Siguiente actuación, desviación y decisión pendiente de Dirección. |

WP-STATUS.csv añade fase y nombre del catálogo del libro, toma fecha_registro del último evento y conserva la referencia aplicable. La fecha de aceptación se fija al entrar en la categoría de aceptados. Para una integración posterior mantener el estado y modificar el campo correspondiente con su decisión. No se modifica EXEC-001.

Se comprueban los 46 identificadores, las 408 fórmulas, el prefijo inicial, la clave (wp, decision sin espacios extremos ni distinción de mayúsculas), la continuidad y las salidas generadas. El script recalcula los valores guardados del Dashboard y las series de ambos gráficos. El libro conserva sus fórmulas. No volver a guardarlo con un editor que reescriba su estructura antes de ejecutar el script. Se admiten 200 registros en la plantilla. Ampliarla antes de superar ese límite, sin truncar el CSV. La actualización requiere ejecutar el comando en cada cambio. No hay vigilancia automática ni ejecución de Actions.

## Verificación en línea

Abrir el [visor](https://jcarmonabastida-pixel.github.io/TGCV-Tracking/) y comprobar sincronización, SHA del JSON, indicadores, ficha, histórico y huella de descarga. Devolver la referencia al corte. Si persiste una divergencia, registrar la incidencia y comprobar primero si el evento ya existe antes de reintentar.

## Validación reproducible y resultados del corte inicial

Desde tracking, con Chromium y Playwright Python locales para la segunda suite. Las pruebas usan copias temporales y respuestas interceptadas. El segundo SHA simulado solo acredita el comportamiento del cliente.

```sh
python3 -B track.py check
python3 -B tests/maintenance.py
python3 -B tests/browser.py /tmp/track-capturas
```

| AC | Prueba y resultado local |
|---|---|
| 01–04 | PASS. Huella de 46 IDs, cinco agrupaciones excluidas, 46/9/19,6 %/1/0/0/35/1/0. F0–F5 con 7/7, 1/7, 0/13, 1/7, 0/11, 0/1. Estados con 35/1/1/0/0/9/0. |
| 05–09 | PASS. Prefijo 15, tres dimensiones separadas, vacíos, tres hojas, 408 fórmulas, dos filtros y dos gráficos. Rechazo de cuatro productos alterados. |
| 10 | NOT RUN. Enlace reservado a decisión posterior. |
| 11–13 | PASS local. Tres vistas, búsqueda, filtros, orden, expansión y cambio simulado. |
| 14–18 | PASS simulado. Primer sondeo a 180 s, contexto, SHA, fecha y XLSX verificado sin redespliegue. Prueba real remota NOT RUN. |
| 19–21 | PASS local. Desconexión, reconexión, JSON inválido, caché entre pestañas, 304 y 429 con espera. |
| 22–25 | PASS local. GET sin credenciales, proyección restringida, sustitución por revisión y rechazo del XLSX corrupto. |

Chromium local. Capturas por vista en 1920×1080, 1440×900, 1366×768, 1024×768, 820×1180, 768×1024, 430×932, 390×844, 360×800, 320×400 y zoom nativo 200 %. Sin desbordamiento horizontal de página. Teclado, foco visible, etiquetas nativas, texto de gráficos y regiones status. Ocho contrastes de texto y foco de 5,11 a 14,12. Lectores de pantalla y otros motores NOT RUN. Sin certificación WCAG.

## Publicación autorizada por DEC-WEB-TRACK-005

Trasladar solo los archivos de viewer/ a la raíz del repositorio de publicación. Probar enlace, CORS, ETag, cuota, persistencia, descarga y latencia con una transición auténtica autorizada. Ante fallo, suspender la exposición bajo autorización, conservar las revisiones y diagnosticar sin reescribir historial.

## Uso tras DEC-WEB-TRACK-004

«Actualizar ahora» consulta la revisión sin esperar al próximo ciclo automático. Respeta el mínimo de 60 segundos, las pausas por error y la cuota compartida. El enlace de revisión abre el commit que contiene los datos mostrados. Puede ser anterior al último cambio del visor.

Seguimiento e Histórico permiten combinar línea, aceptación, cierre registrado, bloqueo, decisión pendiente e integración con los filtros originales. En Histórico se evalúan los atributos del evento y se toma la línea del catálogo del WP. «Sin registro» indica ausencia de marca afirmativa en los datos disponibles. No acredita una decisión negativa. Limpiar restablece los filtros de la vista.

## Derivado público y trazabilidad

El maestro del corte inicial permanece en custodia privada. En un directorio vacío con solo track.py y sanitize.py, ejecutar `python3 -B sanitize.py /ruta/al/corte` y luego `python3 -B track.py check`. El exportador verifica los cuatro originales y reconstruye el corte inicial. Para actualizaciones posteriores usar apply sobre la base pública, con notas revisadas para difusión y referencias a actas públicas. Conservar en privado la correspondencia por WP y decisión antes de incorporar nuevos eventos. Revisar manualmente el texto libre. No incluir confidencias ni credenciales. El saneamiento no elimina las versiones anteriores de Git.
