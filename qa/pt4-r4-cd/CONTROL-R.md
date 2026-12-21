# Control R y continuidad

La base de comparación es la entrega exacta A+B `7f992c30930e80e12a5673b54946ba7f99742170`. La revisión focalizada conserva el Store, el coordinador, los contratos, el núcleo computacional y los fixtures. El oráculo directo de Diamond confirma que restaurar A→C desde el escenario bloqueado incorpora C a la alcanzabilidad, habilita t_ac en el estado inicial e incorpora tau_t_ac y tau_t_cd a la accesibilidad de transformaciones. La condición local de t_bd en A es `transition_source_mismatch`. Los oráculos JS/Python y el replay histórico se comprobaron con `node qa/pt4-i0/candidate-concordance.mjs` y `node qa/pt4-i0/browser-fixtures.mjs`.

| Control | Saldo mostrado confirmado por Dirección | Diferencia neta mostrada | Reserva protegida | Referencia y alcance |
|---|---:|---:|---:|---|
| Admisión | 270 | — | 110 | 160 máximos para R+C+D+E. R tiene 25 orientativos. |
| R, previo a C | 270 | 0 | 110 | Comprobación tras implementar R, durante la verificación final de escala y tamaños. C tiene 55 orientativos. La previsión conjunta restante para C+D+E es 135. |

El consumo atribuible a cada tarea es **NO OBSERVABLE**. La diferencia neta del saldo mostrado no acredita consumo nulo. Se mantiene la referencia total del lanzamiento y la reserva de Dirección.

## Evidencia incremental

- [50699531568](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50699531568) verificó siete regresiones E2E y reprodujo el fallo VSM de escala de la base. El comparador se detuvo por un selector CSS numérico sin comillas.
- [50699778026](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50699778026), [50700056624](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50700056624) y [50700370511](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50700370511) conservaron siete regresiones y detectaron que el control cambiaba de estado sin un aumento comprobado de la escala.
- [50700658254](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50700658254) reprodujo en las cuatro combinaciones ES/EN y claro/oscuro el desbordamiento de la franja móvil de Diamond a 390 px, el VSM vacío como representación de entrada en Modelizar y la referencia desconectada del resultado.
- [50700928562](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50700928562) comprobó el aumento y la capacidad de desplazamiento de la superficie ampliada. La prueba confundía la rasterización fraccional del texto con la geometría del grafo. El comparador pasó a medir estructura y escala por separado.
- [50701143596](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50701143596) verificó las tareas Diamond en las cuatro combinaciones y registró el aumento en VSM de 882,30 a 1.323,44 px. Quedaron abiertos el retorno a la escala de ajuste y el desbordamiento de VSM a 320 px.
