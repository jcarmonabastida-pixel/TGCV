# R2-FID-006 rev. 3 · Puerta 1

**Puerta abierta por desviación visual material.** La conformidad preliminar de Dirección para el patrón de escritorio queda registrada en [R6-P1-001](https://github.com/jcarmonabastida-pixel/TGCV/blob/aeebb803c54a37ed6c8e6d269341fbe31064c69b/06_WEB/development/work-packages/EXEC-003/PT4.8/R6-P1-001-CONFORMIDAD-HUMANA-PRELIMINAR.md). El cotejo posterior encontró que parte del resultado inicial queda fuera de pantalla en Experimentar y Explorar, con mayor impacto en móvil. La revisión 3 exige elevar la desviación antes de extender el patrón.

## Identidad y evidencia

- Producto probado `66f97675db651cb14bcfb5061f298e57a0e76e51`, árbol `web` `74eff4310f73a844a7f82d7a3855d957b60dcae9`. El workflow `778c19fcb983f73a2e710c973d048db61839f358` verificó el árbol y separó HEAD en el checkpoint antes de instalar las dependencias y compilar. [Run 50866126188](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50866126188)
- El HTML aprobado corresponde al commit `bfa17dc7cff3bb2b394279ee9c1829e84b638615` y blob `e8b4998438ea87fab00e6b28379e34812ef4efa6`. El arnés verificó el blob antes de renderizarlo sin las bandas de revisión y con IBM Plex Sans desde las dependencias fijadas. [HTML aprobado](https://github.com/jcarmonabastida-pixel/TGCV/blob/bfa17dc7cff3bb2b394279ee9c1829e84b638615/06_WEB/development/work-packages/EXEC-003/PT4.8/R5-DISENO-001-composiciones-v01.html)
- El ZIP existente, aportado por Dirección tras el bloqueo de la descarga en Cloud, coincide con la huella SHA-256 publicada por GitHub `7683600e848061db6f881106064a3dffdfedb8f48ad9c44d0526833be5c384e6`. Dentro de `test-results/e2e/` están las 40 capturas originales, en los directorios terminados en `chromium-desktop` y `chromium-mobile`. Cada par tiene versión `-viewport.png` y `-completa.png`. El ZIP caduca el 28 de diciembre de 2026 a las 18:12 UTC. [Artefacto 17465519670](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50866126188/artifacts/17465519670)

## Resultado focalizado

Pasaron 37 pruebas del motor y expediente PT4 y las dos ejecuciones de la Puerta 1 en Chromium, a 1440 × 900 y 390 × 844 CSS px, en español y tema claro. La prueba verifica entrada inmediata en Experimentar, métricas iniciales 3/1, vista previa 4/2 al editar A → C desde la arista sin cambio de revisión ni escenario, cancelación con retorno de foco, confirmación de una variante nueva con referencia preservada y recálculo de Explorar al cambiar escenario u origen. También verifica la selección y el resaltado de A → C → D. La regresión acumulativa y la accesibilidad de recepción siguen pendientes.

## Cotejo de las capturas

| Criterio | Pares por prefijo | Hallazgo |
| --- | --- | --- |
| V01 Entrada | `01-boceto-entrada`, `01-candidato-entrada` | Las tres tarjetas, la jerarquía y las acciones siguen el boceto. El candidato conserva la cabecera y el pie de la web real, y Recuperar es accionable. |
| V00 shell | `03-*-experimentar`, `04-*-explorar` | Se mantienen las proporciones de escritorio y el panel contextual. En móvil, la cabecera integrada, los controles de sesión, VALUE y la navegación instrumental ocupan casi toda la primera pantalla. La cuadrícula del rail de dos columnas y la exposición de sus acciones secundarias desplazan la superficie principal. El botón Ayuda del caso se superpone a parte del texto descriptivo en las dos pantallas móviles. |
| V03 Experimentar | `03-boceto-experimentar`, `03-candidato-experimentar`, `03-boceto-editor`, `03-candidato-editor` | La composición paralela y el editor funcionan en escritorio. El diálogo accesible muestra el cálculo real y exige confirmación explícita. En 390 px, al abrir Experimentar quedan fuera de la primera pantalla los valores completos y los grafos. La apertura del diálogo móvil conserva confirmación y cancelación, pero la captura muestra los resultados y el objeto de origen separados verticalmente. |
| V04 Explorar | `04-boceto-explorar`, `04-candidato-explorar` | La superficie incluye controles reales, selección por ruta, resaltado e inspector. El boceto muestra A → B → D y el candidato acredita la selección real de A → C → D, con los mismos valores 4/2. En 390 px, el grafo y ambas métricas quedan por debajo de la primera pantalla. En 1440 × 900, el grafo se muestra y los valores y rutas quedan debajo del borde inferior, por la altura combinada de la cabecera, el recorrido y el lienzo. El boceto muestra el grafo y las cifras en ambas primeras pantallas. |
| Evidencia complementaria | `03-candidato-variante-confirmada`, `04-candidato-recalculado` | La revisión y el escenario reflejan la intervención confirmada. Volver al escenario restrictivo recalcula el grafo y las candidatas sin un botón de cálculo. |

## Condición de reanudación

El ajuste localizado debe recuperar la prioridad de las superficies, comprimir la navegación móvil sin apartar sus controles accesibles, eliminar el solapamiento de Ayuda y hacer visibles grafo y métricas de Explorar en la primera pantalla. La conformidad preliminar de escritorio sigue siendo el patrón de referencia. Se conservó el artefacto existente y no se repitieron pruebas ni capturas durante su recuperación. Las seis composiciones restantes y la validación acumulativa esperan el cierre de esta puerta.

## Corrección focalizada de distribución

El candidato `5692914e7b4d6398c5853daf06925ac218f03a74` compacta la navegación móvil, coloca las acciones auxiliares en un desplegable y separa el botón Ayuda del texto descriptivo. En escritorio reduce la altura del lienzo de Explorar en modo Ajustar y preserva su ampliación. El cambio afecta a la capa de presentación y al arnés focalizado.

El [run 50869043930](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50869043930) compiló ese SHA y falló en los dos perfiles focalizados de Chromium. Las aserciones de geometría mantienen el criterio de visibilidad completa al abrir.

| Perfil | Verificado antes del fallo | Fallo |
| --- | --- | --- |
| Escritorio 1440 × 900 | Edición y confirmación de A → C, grafo y valores de Explorar en el área visible, ayuda sin solapamiento | El primer control de ruta A → B → D queda visible en un 33,1 %. El escenario restrictivo y el cambio de origen no se volvieron a verificar en este SHA. |
| Móvil 390 × 844 | Valores de Experimentar y ayuda sin solapamiento | El primer grafo de Experimentar queda visible en un 41,6 %. El flujo se detuvo antes de la edición y la verificación de Explorar. |

GitHub conserva el [artefacto 17467232355](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50869043930/artifacts/17467232355), con trazas y capturas del fallo. Su huella SHA-256 es `58e5880c966a1d6f94faf4e929ee2b91f1353dc6cfc0bfb0526fe2e653ba7ede`. Conserva también el run anterior y su evidencia.

Dirección comunica 306 créditos, 0 % de cuota de cinco horas y 23 % semanal. El contador compartido cayó 52 créditos desde la lectura de 358 y 114 desde el inicio en 420. Esa variación no es un coste atribuible al mandato. El margen frente a la reserva de 110 es 196. Si toda la diferencia se imputara al techo de 180, quedarían 66 para cerrar esta puerta, ejecutar el desarrollo restante y validar. Con la cuota de cinco horas agotada, falta acreditar capacidad para completar ese alcance. La Puerta 1 y la ejecución del resto quedan pausadas. Se conserva el candidato, las aserciones y la evidencia del fallo para reanudar.

## Relectura del resultado geométrico

Dirección aportó el ZIP exacto del ajuste. Su huella coincide con la publicada en GitHub. Se conservan en el expediente las dos capturas de fallo y un fotograma original de la traza móvil tras abrir Diamond. Los [resultados del run](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50869043930) mantienen ambos fallos y los umbrales de la prueba.

| Observación | Criterio y lectura de la evidencia |
| --- | --- |
| V03 · 41,6 % del primer SVG a 390 px | El porcentaje se midió tras cambiar a Libre y forzar `scrollTo(0)`. La [traza de apertura efectiva](evidencia/ajuste-puerta-1/experimentar-390-tras-abrir-diamond.jpeg) muestra que el caso se sitúa arriba y aparecen 3/1 y los cuatro estados de la referencia sin desplazamiento manual. El [estado forzado al inicio del documento](evidencia/ajuste-puerta-1/experimentar-390-al-inicio-del-documento.png) muestra la cabecera global y oculta parte del grafo. En el boceto móvil, referencia y variante siguen una lectura vertical y la variante empieza tras el primer viewport. El requisito es legibilidad, acceso a la comparación y primera acción útil, sin exigir que el rectángulo SVG entre entero cuando se fuerza otra posición de página. |
| V04 · 33,1 % del botón A → B → D a 1440 px | La [captura de fallo](evidencia/ajuste-puerta-1/explorar-1440-al-inicio-del-documento.png) muestra el grafo, los estados y las métricas completas, junto a origen, objetivo, perspectiva, la secuencia A → B → D seleccionada y el acceso a Realizar en el inspector. El boceto muestra además el primer selector completo y deja parcialmente cortado el segundo. La diferencia de posición del listado es real. V04 exige selección directa y detalle inmediato, sin fijar que todo el primer botón de ruta quede dentro de 900 px. La ruta aparece inmediatamente después de las métricas y antes de las secciones técnicas. |

La navegación excesiva y el solapamiento de Ayuda quedan resueltos en la apertura móvil observada. En escritorio se cumple el requisito de ver juntos grafo, estados y métricas de Explorar. Las aserciones de intersección total aportan un dato diagnóstico de la geometría, sin sustituir el cotejo con V00, V03 y V04. La edición móvil y el flujo de Explorar tras el ajuste no se alcanzaron en ese run. El flujo anterior sí se ejecutó en ambos perfiles. Queda pendiente comprobar esos pasos y el reflujo de Explorar móvil en la siguiente evidencia integral, sin repetir una iteración aislada por los porcentajes. No se declaran aprobadas aserciones fallidas ni se cambian oráculos.
