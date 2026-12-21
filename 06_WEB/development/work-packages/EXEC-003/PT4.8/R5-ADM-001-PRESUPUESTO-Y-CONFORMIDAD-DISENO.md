# R5-ADM-001 · Control previo de capacidad y propuesta de composiciones

**Fecha:** 2026-12-21 (Europe/Madrid). **Estado:** diseño aceptado y disponibilidad presupuestaria suficiente respecto de la envolvente orientativa; autorización de consumo y lanzamiento concedida; ejecución aún no iniciada. Revisión 3, 2026-12-21.  
**Mandato:** [R2-FID-005 v0.1](https://github.com/jcarmonabastida-pixel/TGCV/blob/229c3635fe52679d25045e890e2923908f51c384/06_WEB/development/work-packages/EXEC-003/PT4.8/R2-FID-005-MANDATO-CORRECTIVO-INTERACTIVO-R5-v01.md).  
**Fuentes:** [Experience v0.4](TGCV_WEB_DEMONSTRATOR_EXPERIENCE.md), [HV-003 v0.3](R2-HV-003-CRITERIO-EXPERIENCIA-Y-REVISION-R4.md), [sistema visual](sistema-visual.md) §§64–79 e [instrumentos](instrumentos.md) §§36–46. Cotejo de identidad, composición escritorio/tableta/móvil y representaciones con fuente visual recuperada, pp. 78–81 y 92–93, conservando el criterio B. Canónicos de Experience y HV-003 conservados; mandato actualizado en este mismo depósito documental para incorporar la conformidad.

## 1. Control histórico de capacidad comunicado por Dirección (131 créditos, superado por §4)

| Indicador | Lectura |
|---|---:|
| Saldo visible | 131 créditos |
| Cuota ordinaria de cinco horas restante | 100 % |
| Cuota ordinaria semanal restante | 39 % |
| Reserva protegida, no modificada | 110 créditos |
| Margen de créditos sobre reserva | 21 |
| Recarga prevista (no confirmada) | 20 EUR |

Variación neta del contador desde 148: −17; no es telemetría atribuible a tarea/modelo. No se conoce equivalencia de porcentaje de cuota a créditos ni importe/beneficio de recarga; no se presume compra. Envolvente preliminar del mandato completo 160–220, incluida contingencia 30–40; no es predicción empírica. Si todo se pagase con créditos, déficit teórico para mantener reserva: 139–199. Sensibilidad meramente aritmética (si la cuota ordinaria cubriera parte de la envolvente expresada en créditos equivalentes; NO predicción):

| Fracción hipotética cubierta por cuota | Créditos restantes requeridos | Adicional sobre margen 21 |
|---|---:|---:|
| 0 % | 160–220 | 139–199 |
| 50 % | 80–110 | 59–89 |
| 75 % | 40–55 | 19–34 |
| 100 % | 0 | 0 |

Dictamen provisional: no se acredita capacidad suficiente para garantizar un mandato continuo con solo 21 créditos de margen; la cuota renovada ayuda y debe priorizarse. Si Dirección desea contratar colchón de 20 EUR antes de lanzar, debe comprobar créditos ofertados y saldo posterior, fijar un límite de consumo, preservar 110 y no autorizar compras automáticas. Valorar en admisión si la capacidad cubre implementación y QA final, no solo el primer corte. La compra no está ejecutada ni autorizada por este registro. Permitir esperar renovación de cuota dentro de un único mandato si fuese necesario, no fragmentar el alcance. Controles M0/M1/M2/M3/pre-QA/M5 según R2-FID-005. La condición presupuestaria queda pendiente hasta confirmación del saldo y límite.

## 2. Propuesta de composiciones específicas (no código de producto)

Abrir [R5-DISENO-001-composiciones-v01.html](./R5-DISENO-001-composiciones-v01.html) descargando el HTML y abriéndolo localmente. Documento de diseño, sin dependencias externas, sin conexión a motor, datos, persistencia o backend. Los cambios ilustrativos de Diamond, vistas, selección nodal, traza, editor A8 y lienzo propio son una demostración de interacción, no pruebas computacionales. Las etiquetas de controles no activos representan posición prevista. En escritorio, cabecera de caso, recorrido VALUE, navegación instrumental, superficie dominante, contexto/inspector; en móvil reordenación, no escala proporcional. La navegación del prototipo es una banda de revisión ajena al producto. No debe reproducirse en la versión pública. Marca esquemática; no sustituir L1. Fuente IBM Plex Sans si instalada; fallback en entorno de revisión. HTML en español y tema claro; adaptación ES/EN y oscuro vinculante en código final, sin afirmar revisión visual de esas variantes en maqueta.

| Composición | Decisión visual a confirmar |
|---|---|
| Entrada | Tres tarjetas, Propósito/acción reconocibles; recuperar explícitamente, crear nombre mínimo. |
| Modelizar | Grafo principal, herramientas persistentes, inspector contextual, selección y edición. |
| Experimentar | Referencia y variante simultáneas, métricas arriba, control A→C junto a objeto, resultado y explicación visibles. |
| Explorar | Grafo y candidatas con selección directa, estado/objetivo, límites y transferencia a Realizar. |
| Evaluar | Matriz legible con alternativas, criterios y evidencia no atribuida; detalle lateral, decisión/permiso separados. |
| Realizar | Secuencia visual, traza/estado/bloqueo explícitos, comparación y plan separados. |
| Valorar | Comparación visual de cifras/denominadores/deltas, incertidumbres y aprendizaje. |
| Expediente | Borrador legible, edición contextual, registro explícito y retorno al instrumento. |
| Caso propio | Lienzo vacío accionable, alta y conexión ilustrativas, inspector. |

Se han cotejado HTML y sintaxis JS (node --check); navegador Chromium local no ejecutable (binario ausente); no se verificó render, reflow, funcionalidad en navegador o accesibilidad. Dirección ha examinado el boceto y expresa conformidad con su diseño; esta conformidad no acredita pruebas técnicas ni revisión exhaustiva de todas las variantes. Estas composiciones no certifican calidad final; medidas, contraste, teclado, lector, temas/ES-EN, cinco VSM, variantes complejas, contratos y motor se verifican en candidato R5. No sustituir criterios del mandato ni matriz de fuentes. Adaptación tablet/móvil prevista con región contextual bajo área principal/panel contextual; aprobar ajuste específico en implementación si no cabe. No inferir aceptación de variantes no vistas.

## 3. Dictamen de conformidad de Dirección · FAVORABLE

2026-12-21: Dirección confirma «Si queda como el boceto está muy bien» y posteriormente «Acepto el diseño. Persistelo». **Aceptada la disposición común y las nueve composiciones de R5-DISENO-001 v0.1** como referencia vinculante de diseño de R2-FID-005, con alcance de interfaz, jerarquía, visualizaciones y patrones de interacción. [Boceto exacto aceptado](https://github.com/jcarmonabastida-pixel/TGCV/blob/bfa17dc7cff3bb2b394279ee9c1829e84b638615/06_WEB/development/work-packages/EXEC-003/PT4.8/R5-DISENO-001-composiciones-v01.html), commit `bfa17dc7cff3bb2b394279ee9c1829e84b638615`, blob `e8b4998438ea87fab00e6b28379e34812ef4efa6`. No modificar el boceto aceptado silenciosamente. La conformidad exige realizar efectivamente las capacidades descritas en el mandato: no basta reproducir apariencia ni datos estáticos. La banda de revisión del boceto no se incorpora al producto.

Resolver variantes restantes ES/EN, claro/oscuro, reflow, foco y popover adaptativo conforme a especificación, sin variar línea gráfica ni contratos; elevar únicamente desviaciones materiales. La revisión de diseño de M0 pasa a cotejo y adaptación técnica de la composición aprobada, no nueva ronda de diseño general. Conservar íntegros criterios y pruebas de recepción. No se afirma que la maqueta haya sido probada en todos los navegadores, que sus controles sean reales ni que se haya aceptado el producto.

**Puerta de diseño: RESUELTA.** Puerta de disponibilidad presupuestaria: FAVORABLE según nueva lectura de §4; autorización de consumo y lanzamiento concedida en §5. No iniciar fuera del mandato ni comprar, publicar, modificar main, cerrar WP ni TRACK.

## 4. Control actualizado de capacidad · FAVORABLE

Dirección comunica 631 créditos visibles, cuota cinco horas 85 % restante y semanal 35 % restante (2026-12-21). Variación neta del saldo compartido desde 131: +500 créditos; no se presume modalidad, precio ni compra realizada. Reserva protegida 110, sin modificación. Margen sobre reserva 521. Envolvente del mandato 160–220 (incluida contingencia 30–40), propuesta de límite máximo 220 créditos para autorización expresa posterior. Incluso si toda la envolvente superior se consumiera como créditos, quedarían 411 de saldo y 301 por encima de reserva; si se consumieran 160, saldo 471, margen 361. No requiere recarga adicional en esta planificación; cuota ordinaria primero. No garantiza consumo efectivo ni latencia, no autoriza gastar ni comprar. Controlar capacidad en cada checkpoint, reservar fondos para QA y detenerse ante riesgo de superar el límite autorizado. **Disponibilidad favorable (dictamen histórico de revisión 2); autorización posterior en §5.**

## 5. Autorización de Dirección · 2026-12-21

Dirección responde «Autorizo» a la propuesta expresa de lanzamiento del mandato único R5 y de techo de 220 créditos, incluidos 30–40 de contingencia. Quedan autorizados el lanzamiento y la ejecución del mandato R2-FID-005, con techo acumulado de 220 créditos, reserva protegida de 110 y prioridad de cuota ordinaria. Lectura de referencia comunicada: 631 créditos, 85 % de cinco horas, 35 % semanal; reconfirmar en admisión y checkpoints según el mandato. El límite es máximo, no objetivo de gasto; detenerse y conservar evidencia si no se puede acreditar capacidad restante o se amenaza el límite o la reserva. No autoriza recarga, uso de reserva, cambio material, merge, main, publicación, cierre de WP, TRACK ni aceptación final. Diseño B y nueve composiciones ya aprobados. **AUTORIZADO PARA LANZAMIENTO; ejecución no iniciada ni verificada por este registro.**
