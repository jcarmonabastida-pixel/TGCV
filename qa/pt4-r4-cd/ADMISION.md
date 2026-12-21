# Admisión de R2-FID-004 v0.1

Dirección autorizó R+C+D+E y confirmó un saldo visible de 270 créditos antes de iniciar R. La capacidad conjunta autorizada es 160 créditos y se protegen 110. El entorno no muestra telemetría por tarea. Las referencias de planificación son R 25, C 55, D 55 y E 25. El control de saldo y de evidencia se repite al terminar cada incremento.

La rama `web/pt4-demostrador-integrado-r4-cd` parte de `7f992c30930e80e12a5673b54946ba7f99742170`. La entrega y `6e2b6b29d2ecbcc67ac9ffa8771d3f0c1fe6b068` tienen árbol web `e7eb293137b8714102517cd060383cd3985f304b` y blob del workflow `192e14287333f22e6c93f366d8a4650573971e6c`. La rama de origen se comprobó limpia, el manifiesto A+B verificó y la rama nueva estaba ausente de remoto.

Fuentes fijadas consultadas para la admisión y R:

- Mandato `a988104c81026495e69a766699e52999944ebb41` y acta `c19297bd3042f091e03d474df3b3eed7e73db3d8` en PT4.8.
- R2-HV-001 `6f72c44ebbd6b384de4964896308cd419f8dede5`, R2-FID-003 `892bd8d3f63cb2c3acbeea86c49a022e957478aa`, registro de 63 FID `e37513c28bc47ee8fa08296bf782a86311fd79a7` y R2-FID-002 `cc2d5f36094643a401ce36ccaa4251f1b1ed933f`.
- Experience, instrumentos, sistema visual y gráficos originales `b8aef4232a40bc27c0d13649aa9d4350ec44d74b`. Para R se cotejan la gramática de instrumentos §§36–40 y las composiciones de espacio de trabajo §§66–67, con los gráficos de comparación y diagnóstico de las páginas 083, 085, 087 y 092–095.
- Recepción A+B, matrices y capturas indexadas en `qa/pt4-r3-ab/` de la base y ejecución 50628602768. La captura `pt4-es-light-390.png` reproduce el selector que sobrepasa su columna y la comparación restaurada con una referencia distinta en el formulario. Los binarios de las capturas humanas citadas por R2-HV-002 no están disponibles en el expediente GitHub.

## Oráculos de R

| Reserva | Cotejo inicial en la base | Oráculo de corrección |
|---|---|---|
| AB-R01 | Flex del VSM y tamaños intrínsecos de los selectores. Captura de 390 px con selector fuera de la franja. | Medir cajas de selectores y grupos en seis anchuras, ambos idiomas y temas. Los controles entran en su contenedor, sus indicadores se conservan y el foco es visible. |
| AB-R02 | El botón cambia `data-zoom` y la regla global `svg { max-width: 100% }` limita el ancho renderizado. | Cambia geométricamente la escala entre Ajustar y Ampliar en las cinco vistas, las dos configuraciones y la comparación. Verificar enfoque y desplazamiento por teclado sin perder selección. |
| AB-R03 | En la captura móvil de Diamond la composición simultánea tiene un panel parcialmente visible; la ruta de colocación VSM permite desplazamientos de 92 px más auxiliares. | Capturas de comparación y métricas de cajas de nodos, legibilidad, líderes, relaciones y leyenda compartida. |
| AB-R04 | La selección inicial de Diamond abre Explorar. El valor base `representation: vsm` llega a Modelizar aunque su modelo contextual esté vacío. | Entrada nueva, Modelizar con Sistema si corresponde, elección explícita de VSM conservada y restauración en la sesión. |
| AB-R05 | La cabecera obtiene `scenario_refs` del motor, mientras el formulario arranca en `baseline`. Visible en la captura a 390 px. | Emparejar referencia elegida y activa con las entradas del resultado, cotejar el delta del motor e impedir la presentación de un resultado de otra pareja. |
| AB-R06 | Los inspectores se renderizan después de la gráfica; el clic VSM envía el foco al editor inferior. | La selección actual se ve junto a la gráfica y coincide con controles estructurados. Teclado, edición y foco verificables. |
| AB-R07 | Un `reason` cualquiera se dibuja como bloqueo con el mismo trazo que una candidata; los alias Diamond se muestran como IDs. | Separar causas verificadas por el contrato, candidata y ejecución. Etiquetas naturales ES/EN con IDs y significados técnicos conservados. |
| AB-R08 | El filtrado tipado y la geometría común existen; faltan leyenda tipológica y explicación de nodos sin relaciones visibles. | Conjunto de nodos y aristas igual al filtro fuente, dirección comprobada, marcas tipológicas no dependientes del color y descripción de aislados. |
