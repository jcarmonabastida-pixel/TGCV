# DEC-WEB-TRACK-007 · Mantenimiento permanente del seguimiento

**Aprobada por Dirección el 12 de diciembre de 2026.** Rige para TGCV Web en `strategy/tgcv-web-master`. Complementa la [aceptación de los instrumentos](DEC-WEB-TRACK-006.md).

## Mandato y límites

Dirección autoriza de forma permanente la actualización del histórico, sus derivados y los registros administrativos afectados por hechos acreditados. Incluye corregir divergencias mediante nuevas entradas, consolidar en la rama documental y verificar GitHub y el [visor](https://jcarmonabastida-pixel.github.io/TGCV-Tracking/). Dentro de ese alcance se actúa con cada acontecimiento sin solicitar otra autorización de mantenimiento.

Dirección decide y acepta. Codex ejecuta y devuelve los hechos con sus evidencias. Quien tramita la actuación incorpora la actualización en la misma operación administrativa. Work puede preparar, contrastar y verificar el seguimiento sin intermediar obligatoriamente. Si el encargo limita las escrituras de una línea, el responsable de la línea remite los datos y Dirección consolida el seguimiento con el apoyo autorizado.

Quedan fuera nuevas autorizaciones de ejecución, aceptaciones, integraciones, cambios en main, arquitectura o planificación base. El mantenimiento tampoco habilita publicar información restringida, modificar el visor ni despachar flujos de trabajo.

## Efecto de cada hecho acreditado

| Hecho | Registro |
|---|---|
| Autorización de ejecución | Autorizado, con alcance e intento. Una autorización parcial conserva sus límites. |
| Inicio confirmado | En ejecución. La autorización por sí sola no acredita inicio. |
| Inicio de validación técnica | En QA. |
| Retorno completo listo para decisión | Pendiente de aceptación. Un retorno parcial conserva la situación acreditada e indica qué falta. |
| Aceptación formal | Aceptado y cerrado según el alcance del acta. Distinguir cierre de revisión, cierre de paquete e integración. |
| Bloqueo | Bloqueado, con causa, responsable y condición de salida. Limitarlo a los paquetes afectados. |
| Desbloqueo | Recuperar el estado acreditado, retirar el impedimento resuelto y registrar la acción siguiente. |
| Integración, reserva o nueva actuación | Actualizar los campos afectados aunque se conserve el estado. Mantener vigentes los demás campos. |
| Estimación revisada | Registrar revisión, motivo y fuente en progreso. Si cambia una actuación o decisión del paquete, reflejarla también en el lote. Mantener la base y los datos desconocidos. |

Aplicar el efecto al objeto exacto de la decisión. Un correctivo pendiente no reabre una revisión aceptada. Si el hecho carece de paquete o no modifica ningún campo representable, dejar constancia en el registro correspondiente con el motivo. Evitar duplicados, estados ficticios y paquetes adicionales.

## Cierre de la operación

1. Contrastar el hecho con el [registro de decisiones](../../TGCV_WEB_DEVELOPMENT_DECISION_REGISTER.md) y el [progreso](../../TGCV_WEB_DEVELOPMENT_PROGRESS.md). Fijar primero el SHA público de respaldo si todavía no existe. Mantener la correspondencia privada separada.
2. Seguir el [manual](../../tracking/README.md) con una fila por transición y paquete. Revisar la difusión del texto y conservar el prefijo completo. Aplicar el lote sobre la huella de partida y validar antes y después.
3. Guardar juntos histórico, estado, Excel público y JSON en un commit. Ante concurrencia, releer el corte y comprobar qué eventos faltan antes de reconstruir el lote. Nunca forzar la rama.
4. Recuperar la revisión remota y cotejar huellas, coherencia, paquetes afectados y recuentos. En el visor comprobar la revisión de datos, el histórico, el resultado y la descarga. El SHA del visor corresponde al último cambio del JSON y puede diferir del último commit documental.
5. Devolver enlaces al respaldo y al corte, resultado de verificación, cambios, excepciones y próxima actuación. Si falla cualquier paso, conservar la decisión original y registrar una incidencia de seguimiento con el último corte válido, el alcance afectado y la acción de recuperación. Mantener pendiente la conciliación hasta verificarla. Corregir por adición sin reescribir el histórico.
