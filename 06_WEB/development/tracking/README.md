# TGCV Web · TRACK-001

**Procedimiento candidato para Dirección.** [Consultar los 46 WP](WP-STATUS.csv) · [Histórico](WP-HISTORY.csv) · [Libro](TGCV-WEB-TRACK-001.xlsx)

GitHub muestra los CSV como tablas. Buscar por WP y recargar tras cada commit. Cada revisión contiene una instantánea completa. El Excel ofrece filtros, agrupaciones, fórmulas y gráficos al abrirlo en un lector compatible. No se requiere ningún servicio de sincronización.

## Corte inicial

[Rama al inicializar](https://github.com/jcarmonabastida-pixel/TGCV/commit/fbba9b259607e64ec0d5d86eae1ac301ab30e68f) · [Catálogo](../TGCV_WEB_WORK_PACKAGES.md) · [Progreso](../TGCV_WEB_DEVELOPMENT_PROGRESS.md) · [Decisiones](../TGCV_WEB_DEVELOPMENT_DECISION_REGISTER.md) · [Aceptaciones](../work-packages/EXEC-002/Seguimiento-aceptacion.csv).

El histórico conserva las 15 entradas del libro recibido (SHA-256 9de2c921343e37c12364d9f3618e7436794d2dbeedd098f5b0b8bc61da60f587), incluidos hitos y fuentes. La primera entrada cubre solo PT0.1–PT0.7. Los WP sin transición parten de Pendiente según el corte original. Se excluyen cinco subtareas del recuento. No se imputan fechas reales, horas ni integraciones por inferencia.

El indicador de aceptación conserva la categoría original «Aceptado y cerrado». Para conocer qué se cerró consultar las columnas independientes. En PT1.1 se cerró la revisión, la integración sigue pendiente de autorización. PT3.1 se cerró con reservas y se integraron derivados documentales. PT4.1 solo cubre localización, sin fecha acreditada en la fila original. PT3.2 conserva la autorización del intento 1 hasta que una fuente canónica documente otro estado.

## Cada cambio de estado o decisión

1. Trabajar en una copia limpia de strategy/tgcv-web-master actualizada con git pull --ff-only. Contrastar el cambio con el acta o registro de GitHub y comprobar que el commit citado existe y respalda el alcance. El script valida la forma del enlace sin consultar la red.
2. Desde este directorio copiar la cabecera de WP-HISTORY.csv a un lote externo y añadir una fila por transición, en orden. Una sola fila sirve para un WP. Completar la situación resultante, repitiendo los campos que sigan vigentes. No editar las salidas a mano.
3. Ejecutar con Python 3.10 o superior y biblioteca estándar.

```sh
python3 track.py check
python3 track.py apply /tmp/lote.csv
python3 track.py check
git diff -- WP-HISTORY.csv WP-STATUS.csv
```

4. Verificar que el histórico anterior permanece íntegro y que los cambios coinciden con la decisión. Revisar los disparadores de Actions antes de publicar. Si pueden activarse, detener la publicación. Con autorización, guardar juntos los tres archivos en un único commit. Sin forzar ni sobrescribir cambios concurrentes.

```sh
git add -- WP-HISTORY.csv WP-STATUS.csv TGCV-WEB-TRACK-001.xlsx
git commit -m "docs(web): actualizar TRACK-001 [skip ci]" -- WP-HISTORY.csv WP-STATUS.csv TGCV-WEB-TRACK-001.xlsx
git push origin HEAD:refs/heads/strategy/tgcv-web-master
git fetch origin strategy/tgcv-web-master
test "$(git rev-parse HEAD)" = "$(git rev-parse FETCH_HEAD)" || exit 1
dest=$(mktemp -d)
git archive FETCH_HEAD . | tar -xf - -C "$dest"
(cd "$dest" && python3 track.py check && sha256sum *.csv *.xlsx)
sha256sum *.csv *.xlsx
```

Confirmar las mismas huellas y registrar el enlace al commit en el retorno. Si la rama avanza, recuperar el corte nuevo y volver a validar el lote. Para una recuperación independiente usar un clon nuevo o descargar los cinco archivos del mismo SHA. Si se interrumpe la escritura local, recuperar la última revisión coherente y repetir el lote. El comando build reconstruye salidas a partir del histórico completo y un libro TRACK-001 compatible, solo para recuperación en copia separada. No sustituye a check.

## Esquema y controles

CSV UTF-8, coma, cabecera, comillas dobles para campos con comas. Vacío significa sin dato o sin asunto vigente. WP-HISTORY.csv es acumulativo. Mantener el prefijo del último commit y corregir mediante nuevas entradas.

| Campos | Contenido |
|---|---|
| fecha, wp | Día documentado AAAA-MM-DD e identificador exacto. No retroceder en fecha por WP. |
| anterior, estado | Pendiente, Autorizado, En ejecución, En QA, Pendiente de aceptación, Aceptado y cerrado o Bloqueado. |
| decision, nota, referencia | Identificador único de la decisión para la transición, alcance y URL GitHub con SHA completo de TGCV, TGCV-Evidence o TGCV-Exchange. |
| aceptacion, cierre, integracion | Aceptación acreditada, alcance preciso del cierre e integración acreditada o pendiente. No dar por cerrado el WP por el cierre de una revisión. |
| siguiente, bloqueo, pendiente | Siguiente actuación, desviación y decisión pendiente de Dirección. |

WP-STATUS.csv añade fase y nombre del catálogo del libro, toma fecha_registro del último evento y conserva la referencia aplicable. La fecha de aceptación se fija al entrar en la categoría de aceptados. Para una integración posterior mantener el estado y modificar el campo correspondiente con su decisión. No se modifica EXEC-001.

Se comprueban los 46 identificadores, las 408 fórmulas, el prefijo inicial, la clave (wp, decision, anterior, estado), la continuidad y las salidas generadas. El script recalcula los valores guardados del Dashboard y las series de ambos gráficos. El libro conserva sus fórmulas. No volver a guardarlo con un editor que reescriba su estructura antes de ejecutar el script. Se admiten 200 registros en la plantilla. Ampliarla antes de superar ese límite, sin truncar el CSV. La actualización requiere ejecutar el comando en cada cambio. No hay vigilancia automática ni ejecución de Actions.
