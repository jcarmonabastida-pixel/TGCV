# R2-FID-005 · M2 · Cobertura focalizada de los seis instrumentos

SHA técnico `5931b802846c1b532edd7ae5a63dd78a416371b3`. Árbol `web=6435264e65e984adfb74ef450deda701178c69dd` y `.github=118c582f06044a5254d1c4cffd86bb8ef19dfcd8`. Cotejo en la rama local `web/pt4-demostrador-integrado-r5-interactive`.

| Criterio | Comportamiento observado sobre la compilación M2 |
|---|---|
| C04 · Modelizar | Se creó un caso propio con dos actores desde el lienzo. La arista se seleccionó con Enter y el editor cambió el tipo de la relación a Flujo manteniendo origen y destino. El inspector mostró la misma relación y permaneció una única arista. |
| C05 · Experimentar | El editor A→C mostró 4 estados y 2 trayectorias hacia D. Se guardó la variante restaurada con `block_ac` como referencia. Las pruebas unitarias verificaron copia independiente y los tres estados de las evaluaciones de condición. |
| C06 · Explorar | Se eligió D, se seleccionó la candidata A→C→D entre las enumeradas por el motor y se transfirieron los dos pasos a Realizar. La transferencia dejó una secuencia preparada y una vista previa. |
| C07 · Evaluar | En CLINIC se seleccionó O3 frente a O0, se registró una observación con unidad, observador y contexto y se conservó como abstención. La acción DECIDE abrió el editor de decisión. El caso ficticio dejó la autorización pendiente. |
| C08 · Realizar | A→C→D llegó a D en la variante restaurada. La misma secuencia se bloqueó en A→C en la referencia y C→D quedó sin ejecutar. El borrador A7 de CLINIC se confirmó como propuesta con el responsable cambiado. El registro de realización efectiva no se ofrece en el caso ficticio. |
| C09 · Valorar | Una traza vigente precargó D, unidad, origen, fecha y limitación para confirmar el resultado sintético. CLINIC mostró 56/200→36/200, 48/50→48/50 y 30/200→24/200, con −10, 0 y −3 pp, denominador supuesto y límites explícitos. |

Evidencia en Chrome Cloud a 1180 × 757 CSS px, idioma español y tema claro. [Observaciones por tarea](evidencia/M2/instrumentos-es.json) · [Indicadores de CLINIC](evidencia/M2/valorar-clinic-es.jpg) · [Huellas](evidencia/M2/manifest.sha256).

Las vistas previas de intervención, exploración y simulación reutilizan operaciones del motor sobre el contexto vigente. Preparar una secuencia o consultar una candidata no crea una traza registrada. La variante, la traza, el plan, la observación y el resultado se guardan por acciones explícitas. El editor verifica caso, revisión, escenario e instrumento antes de enviar el comando. El expediente A3 conserva su texto al editar el VSM.

Pasaron 35 pruebas focalizadas en 7 archivos, eslint y formato del diff de producto, Astro check con 0 errores y 5 indicaciones previas, y build local de 74 páginas. La tarea nueva Playwright se incorporó a los perfiles configurados. La ejecución acumulativa oficial sigue pendiente. Los árboles de motor, Store, coordinador, persistencia, fixtures, lockfile, workflow y expediente R4 conservan su contenido.

En M3 corresponde cerrar continuidad de recorridos, retorno contextual, expediente y sesión. La ayuda CLINIC aún conserva la fase al cambiar de instrumento y puede presentar el contenido de DECIDE debajo de Valorar. La evidencia focalizada del corte tampoco cubre los perfiles completos, el reflujo, la reserva Q28 de Firefox ni la recepción humana. La lectura comunicada de M1 quedó registrada en la bitácora del ejecutor. La lectura del checkpoint M2 está pendiente por §8.
