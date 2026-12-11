# Protocolo de continuidad de Git y visibilidad administrativa

## Regla de aplicación

Para TGCV Web se admite una limitación conocida: algunas consultas administrativas de webhooks y GitHub Apps pueden responder con HTTP 403 o 404 por falta de permisos de lectura. Esa respuesta, por sí sola, no demuestra que una integración esté ausente ni obliga a suspender una escritura previamente autorizada en una rama de trabajo o auxiliar delimitada.

La aceptación del riesgo es específica para ese contexto y se mantiene mientras repositorio, configuración, alcance y política permanezcan sin cambios. No se extiende a otros repositorios, a investigación científica ni a TGCV-Exchange, que conserva su propia política.

## Antes de una escritura autorizada

1. Confirmar autorización expresa y comprobar repositorio, rama, base, SHA y diferencias que se van a publicar.
2. Verificar que el contenido es apto para el repositorio público, incluidos archivos nuevos y datos de pruebas.
3. Revisar disparadores internos de Actions, reglas de protección, permisos, seguridad y coste aplicables.
4. Registrar las comprobaciones administrativas que no son visibles; reutilizar confirmaciones vigentes solo si no existe indicio de cambio.
5. Detenerse ante cualquier fallo de un control sustantivo. Un 403/404 de lectura no autoriza a eludir permisos de escritura ni a relajar protecciones.

## Después de una escritura

Comprobar inmediatamente la identidad remota del commit y revisar los eventos y runs accesibles. Si aparece actividad inesperada, una modificación de configuración, una contradicción de política o una pérdida de vigilancia compensatoria, detener la operación y escalar antes de continuar. No reintentar escrituras denegadas ni forzar operaciones.

## Límites

Este protocolo no concede autorización de commit, push, merge, cambios en main, despliegue, API, secretos, gasto, dispatch o administración. Mantiene íntegros el aislamiento, el mínimo privilegio, la protección de credenciales, las rulesets y las puertas de aceptación. Las autorizaciones de desarrollo, escritura y publicación se gestionan por separado.

**Referencia de decisión:** DEC-DEV-ADMIN-CONTINUITY-001, aprobada el 11 de diciembre de 2026 y conservada en el [Expediente histórico fijado](https://github.com/jcarmonabastida-pixel/TGCV/tree/7f95a7258652a67a48e35283284f59938e04cdfd/06_WEB/development).
