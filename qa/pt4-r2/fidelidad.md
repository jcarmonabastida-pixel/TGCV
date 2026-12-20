# Cotejo técnico de fidelidad

Fuentes de comparación fijadas en [R0](R0.md). Las capturas son de `38128d4bfae2da6c894e62321a277dba56e1af81`. Se cotejaron las superficies y la jerarquía con las figuras originales para encontrar desviaciones de implementación y orientar las comprobaciones humanas.

| Composición | Referencia | Resultado observado | Comprobación pendiente |
|---|---|---|---|
| Visual | §§66–68, pp. 066–068 y 094 | En escritorio la sesión y VALUE preceden a tres regiones. Modelizar/Sistema ocupa la columna principal. Los estados de Diamond son circulares. En 320 px la sesión se agrupa y las instrucciones son plegables. | Equivalencia al editar y ampliar los tres grafos. Etiquetas densas y enfoque con lector de pantalla. |
| Comparación | §69, pp. 069 y 094 | La referencia y la variante comparten coordenadas. El bloqueo usa trazo discontinuo y símbolo. El modo estrecho mantiene los dos grafos accesibles mediante desplazamiento lateral de su zona. | Ratificar la legibilidad al ampliar y leer pares que incluyan condiciones y prerrequisitos temporales. |
| Documental | §§57, 66–67 | El cuadro ficticio de CLINIC abre la lectura de Valorar/LEARN. La sesión, los indicadores, sus límites y las actuaciones de registro tienen posiciones distintas. El contexto permanece accesible. | Contrastar lectura por perspectivas con A5 y A8. Revisar controles por teclado y lector de pantalla con expedientes completos y vacíos. |

La primera comparación reveló que los estilos de la página editorial sobrescribían la compactación del caso y desplazaban el área de trabajo. Los commits `2ee7dd69` y `38128d4b` corrigen la prioridad de estilos, la ordenación del ejemplo CLINIC y la exposición en móvil. Las 24 combinaciones consideran el primer viewport, los estilos y el reflow de página. [Capturas verificadas](capturas/README.md)

Las figuras y el registro vinculan estados y transiciones, evidencia, aprendizaje y expedientes. La comparación visual no sustituye las tareas completas ni la verificación por requisito. [Matriz de correctivos](correctivos.csv) · [Controles humanos](ACC-humana.csv)
