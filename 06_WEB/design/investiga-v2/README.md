# PT1.3-DOC-001 · Expediente para Dirección

Dirección aprueba [Investigate Copy v1.0](../../TGCV_WEB_INVESTIGATE_COPY_v1.0.md) y [Investigate Experience v1.0](../../TGCV_WEB_INVESTIGATE_EXPERIENCE_v1.0.md) mediante [DEC-WEB-PT1.3-DESIGN-001](../../development/TGCV_WEB_DEVELOPMENT_DECISION_REGISTER.md#dec-web-pt13-design-001--investiga). Se conservan byte a byte, incluidas las menciones a persistencia pendiente que describen el momento de firma. La incorporación se acredita con el commit que contiene este expediente. El [boceto v2](TGCV-Investiga-boceto-v2.html) queda custodiado fuera de la aplicación.

**Decisión solicitada.** Confirmar el mapa de destinos de las dos funciones de IA y el tratamiento de los enlaces aún no disponibles. Se mantienen los tres bloques aprobados del cierre. Someter a decisión separada el patrón intermedio de tres elementos y las observaciones de accesibilidad y contenedor. No se ha ejecutado ningún correctivo.

## Procedencia y alcance

- ZIP recibido, SHA-256 `ae62ad63555289667c23098bee0096fe3db252a400a7dcedb0adcadbb87a6250`. [Huellas de los tres originales](SHA256SUMS). Desde 06_WEB/design/investiga-v2 ejecutar `sha256sum -c SHA256SUMS`. El HTML coincide también con el boceto de la entrega técnica.
- [Base documental](https://github.com/jcarmonabastida-pixel/TGCV/commit/bc965d2d462ad026c670209ee95b032746bf9675) y [cabecera previa](https://github.com/jcarmonabastida-pixel/TGCV/commit/0985b9d22ff0c81b16f561799a57b01f8f15337e). Se conservan 972a4f24 y 0985b9d2 de TRACK-007, la reserva del visor, el historial y los estados. Master Brief 5.35, Blueprint 9.12 e IA 8.13 actualizan 5.34, 9.11 y 8.12. Los cinco documentos operativos se identifican por commit.
- [Home y Explora](https://github.com/jcarmonabastida-pixel/TGCV/commit/159b177f9438c742e297cf45b60be25d7cc4191a) conservan AJ-01 a AJ-05. Las reservas A8, A9, A10 y A13 permanecen abiertas.
- [Candidato protegido y pruebas anteriores](https://github.com/jcarmonabastida-pixel/TGCV/tree/8d5bacc713b8fa7097f48da3e82d1a112663291a/06_WEB/development/work-packages/PT1.3), árbol `7febc52586f588406274ee68e0566f848ff61c8c`. Se verificaron 40 entradas de su manifiesto. Los resultados de 20 unitarias, 36 WebKit, 84 comparaciones del pie y 18 exteriores son antecedentes del candidato. No se repitieron pruebas de aplicación en este mandato.
- Fuentes del cotejo en el [árbol técnico fijo](https://github.com/jcarmonabastida-pixel/TGCV/tree/8d5bacc713b8fa7097f48da3e82d1a112663291a/web/src): lib/investigate-content.ts, pages/investiga/index.astro, pages/en/investigate/index.astro, components/ResearchDiagram.astro, components/explore/Icon.astro, layouts/SiteLayout.astro, lib/site-navigation.ts y componentes de layout. La comparación es documental y estática.

## Matriz de reconciliación

El [cotejo literal](COTEJO.md) incluye las 54 unidades de cada idioma en los siete bloques. Las 54 españolas están en el HTML original. En el candidato coinciden 43 ES y 24 EN. Se detectan 19 reformulaciones EN y 11 ausencias por idioma. Los añadidos sin equivalente, los textos gráficos y la navegación se contabilizan aparte. Las acciones siguientes son propuestas para un mandato futuro.

| Bloque | Diferencia ES | Diferencia EN | Cambio delimitado e invariantes |
|---|---|---|---|
| 1 · Hero | Coincide | 1.2 reformula cómo se configuran las posibilidades y su relación con el valor | Restablecer el párrafo aprobado. Mantener etiqueta, H1, CTA, hoja íntegra y anclas #objeto y #focus |
| 2 · Objeto | Tres párrafos conformes | 2.3 sustituye reconfiguración por otra forma. 2.4 convierte la formulación en pregunta y cambia espacios por conjunto | Recuperar ambos párrafos EN. Preservar el primero, el título y el sistema S |
| 3 · Mecanismos | Coincide | 3.2 y las cinco descripciones 3.4, 6, 8, 10 y 12 se reformulan como introducción abreviada y preguntas directas | Aplicar los seis textos exactos. Mantener los cinco títulos, equivalencia, separadores y retícula |
| 4 · Métodos | Falta «Profundizar en la arquitectura científica →» | 4.2 y 4.3 simplifican arquitectura y fundamentos. Falta «Explore the scientific architecture →» | Recuperar dos párrafos EN y la invitación bilingüe. Conservar diagrama, orden y realimentación |
| 5 · Evidencia | Se añade un tercer párrafo de Rust. Falta «Consultar la investigación y sus evidencias →» | Mismo añadido. Cambian 5.2, 5.9 y 5.11. Falta «Explore the research and its evidence →» | Retirar el párrafo completo sobre RUST-DYN-2, ND-1 y alcance a un paso en ambos idiomas. Mantener dos párrafos, cuatro ámbitos y restaurar la invitación |
| 6 · Programa | Coincide | 6.2 y 6.3 condensan el horizonte interdisciplinar y suprimen relaciones explícitas. 6.5, 6.7 y 6.9 pasan a preguntas | Recuperar las cinco unidades EN. Mantener títulos, tres líneas e iconografía |
| 7 · Continuidad | Faltan Aprende, Experimenta y Conecta con sus textos y llamadas | Faltan Learn, Experiment y Connect con sus textos y llamadas | Mantener el título en ambos idiomas. Restituir nueve unidades por idioma tras resolver IA. Conservar superficie suave y continuidad sin tarjetas añadidas |

**Adiciones al cierre.** En lugar de las tres invitaciones, el candidato incorpora «Investiga más / Explore the research» con un aviso sobre métodos, protocolos y expedientes, y «Participa en la investigación / Contribute to the research» con una pregunta sobre la réplica de Rust, requisitos propuestos y un aviso de guía y canal ausentes. Son dos artículos de texto sin enlaces en ambos idiomas. Retirar avisos, pregunta y condiciones ajenas a Copy. Los dos rótulos pertenecen al contrato funcional de IA. Su posición y redacción visible requieren resolución expresa.

### Gráficos, presentación y accesibilidad

| Elemento | Observación en ambos idiomas | Tratamiento |
|---|---|---|
| Identidad e imagen | L1, descriptor y hoja conceptual aprobada. WebP de 1774 × 887, SHA-256 `8b13572ba2fb30fcd782af0ea5f30ae79bcebb9072467fddeffe1ede982e2294`, idéntico al [pack HERO-001](https://github.com/jcarmonabastida-pixel/TGCV/tree/159b177f9438c742e297cf45b60be25d7cc4191a/06_WEB/assets/TGCV-HERO-001). La reserva del HTML está resuelta por Experience | Preservar binario, función evocadora y alt vacío mientras sea decorativa. La aprobación visual no otorga por sí sola derechos de publicación |
| A/B | Configuración / Configuration, S y T1–T4 correctos. A permite T1/T2 y B permite T1/T3/T4. El trazo y relleno distinguen accesibilidad. Faltan los dos rótulos de conjuntos accesibles por idioma. El pie explica la transición y la leyenda con palabras distintas y omite la exclusión experimental expresa | Restituir rótulos y leyenda literal de Copy en los dos idiomas fuera de la geometría protegida. Conservar equivalente textual accesible de ambos conjuntos, pues el dibujo está oculto a lectores de pantalla |
| Método | Las cuatro etapas coinciden. El pie «La evaluación permite revisar los fundamentos y repetir el ciclo» / «Evaluation can lead us to revisit the foundations and repeat the cycle» sustituye el pie aprobado | Recuperar «Proceso de investigación y revisión iterativa.» / «Iterative research and review process.». Preservar lista, flechas y explicación accesible del retorno, sin añadir prosa visible al manuscrito |
| Iconografía | Búsqueda, red, bifurcación, capas, objetivo. Libro, matraz, barras, búsqueda de límites. Ciclo, cerebro, objetivo | Los doce motivos corresponden a Experience. Conservar SVG, tamaño de 36 px, trazo, acentos TG/CV y carácter decorativo. No copiar los trazados aproximados del HTML |
| Composición | IBM Plex Sans, superficies y jerarquía acordes. Hero apilado hasta 48rem inclusive. Cinco y cuatro elementos pasan a dos columnas hasta 64rem y a una hasta 40rem. Las dos configuraciones se apilan hasta 24rem | Mantener reglas P1–P5, aire lateral y textos de desarrollo a la izquierda. Los valores 768, 1024, 640 y 384 px suponen raíz de 16 px |
| Tríos | Programa tiene tres columnas sobre 48rem y una hasta ese corte. El cierre tiene dos y una. El boceto y Experience señalan 2 + 1 centrado en tableta | Confirmar con Dirección el patrón entre 40rem excluido y 64rem incluido. No cambiar el Programa por inferencia ni importar excepciones de Home. Cierre en tres bloques, sin separadores heredados que alteren la composición aprobada |
| Sistema común | SiteLayout, Header, Footer, navegación y selector presentes. El cuerpo usa .wrap local y Container en los extremos. No se localiza el enlace de salto al contenido previsto en Experience y en el HTML | Elevar a Dirección el alcance del salto y la equivalencia del contenedor. No alterar componentes comunes en un correctivo editorial. Proteger estados activos, foco, orden y Footer de 8d5bacc7 |

### Mapa de navegación sometido a Dirección

| Recorrido | Estado comprobado y decisión necesaria |
|---|---|
| Inicio, Explora, idiomas y Hero | Preservar /investiga/ ↔ /en/investigate/, /explora/ ↔ /en/explore/, / ↔ /en/, retorno L1 y anclas internas. El CTA del Hero es el único enlace del cuerpo |
| Métodos y evidencia | Las dos invitaciones expresan la función de profundización de IA §29.5. Proponer arquitectura científica y expedientes como dos entradas al detalle Starlight. No existen páginas equivalentes en el árbol del candidato |
| Aprende y Experimenta | Preservar títulos, textos y rótulos de Copy. No hay rutas de contenido verificadas para estos bloques en el candidato. El retorno genérico a Home no acredita destino |
| Conecta | Proponer la guía de contribución para la segunda función de IA, con cuestiones abiertas, estándares y proceso verificables. No se ha localizado guía operativa. Confirmar destino, rótulo y ubicación antes de modificar el cierre |

No activar enlaces por anticipado. Si falta destino, proponer texto editorial sin interacción ni apariencia de enlace y solicitar decisión sobre el tratamiento de la flecha. No introducir formularios, URL supuestas ni avisos definitivos. La exigencia de dos funciones no impone dos bloques visuales.

## Contraste científico F3

Se siguió el [puntero de main](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/00_GOVERNANCE/EVIDENCE_TO_CLAIM_MATRIX_CURRENT_POINTER.md) hasta la [matriz v1.51](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/00_GOVERNANCE/EVIDENCE_TO_CLAIM_MATRIX_CURRENT.md). Se revisaron las afirmaciones del manuscrito ES/EN y las adiciones del candidato. No se reabren experimentos.

| Pasaje | Fuente y límite |
|---|---|
| 1–2 y A/B | [Ontología](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/01_SCIENTIFIC_CORE/TGCV_CORE_ONTOLOGY_POST_EMP11_v0.2.md), C01–C07 y C14. S y el espacio accesible son distintos. La reconfiguración puede incluir pérdidas. Anticipar cambios es un objetivo de investigación. El dibujo ilustra una posibilidad |
| 3 · Mecanismos y trayectorias | C08 y C11 siguen siendo hipótesis. C09 admite apoyo causal empírico acotado en [KGFS D5-A](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/00_GOVERNANCE/SIP/TGCV_C09_KGFS_D5A_CLOSURE_RECORD_001.md). Las preguntas de mecanismos comunes no establecen universalidad |
| 4–5 · Método y evidencia | La [metodología](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/01_SCIENTIFIC_CORE/TGCV_METHODOLOGY_POST_EMP11_v0.2.md) es provisional. La secuencia de contraste y revisión no garantiza resultados. Separar hipótesis, modelos, experimentos, evidencia y límites |
| 5 y 7 · Rust añadido | [Revisión EXEC-1A](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/03_EXPERIMENTS/EXT-1.1_Rust/execution/RUST-DYN-2_EXEC-1A_PRIMARY_TECHNICAL_REVIEW_v01.md), C04 y C15. ND-1 respalda cambios de accesibilidad sin cambio de alcance potencial a un paso en la representación congelada. No acredita ejecución real ni valor. Se retira por alcance editorial. La réplica no constituye una convocatoria autorizada |
| 1, 3 y 6 · Valor e inteligencia | C10 y [aceptación C10-S](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/00_GOVERNANCE/decisions/C10_S_DIRECT_ZT_CONFIRMATORY_SCIENTIFIC_ACCEPTANCE.md) delimitan evidencia causal sintética. No demuestran valor empírico general ni predicción universal. C16 y [TI-001 NEXT3](https://github.com/jcarmonabastida-pixel/TGCV/blob/d717c36831c7a203ec7cdc15c79bc23351f36e63/03_EXPERIMENTS/TI-001/TI001_V012_NEXT3_Q1_Q5_FINAL_CLOSURE_AUDIT_001.json) no autorizan presentar inteligencia transformacional como capacidad transversal validada |

**Resultado.** No se identifica contradicción sustantiva que exija modificar el manuscrito leído como programa de investigación. Mantener las formas condicionales y las preguntas en ambos idiomas. El requisito histórico de detalle probatorio se atiende en Starlight. Cualquier petición futura de introducir resultados específicos en la landing se eleva a Dirección.

## Propuesta de nuevo PT1.3-COR-001

1. Obtener resolución sobre navegación, tríos, salto y contenedor. Fijar este expediente por SHA y el candidato 8d5bacc7 por árbol, inventario, capturas y resultados. Requiere nuevo mandato. El encargo anterior queda sin ejecutar.
2. Limitar la intervención al contenido ES/EN de Investiga, textos gráficos, invitaciones y cierre autorizado. Aplicar el cotejo, retirar añadidos y conservar la semántica accesible. No modificar Home, Explora, Header, Footer, estilos compartidos, activos ni evidencia científica. Cualquier excepción requiere decisión separada.
3. Verificar texto literal, destinos, teclado, foco, contraste, zoom, lectura de figuras y reflujo. Comparar ES/EN a 1440, 768 y 390 px y a ambos lados de los cortes efectivos. Exigir identidad de Home y Explora completas y diferencias de Investiga justificadas por el alcance autorizado. Registrar Chromium, Firefox, WebKit y revisión humana por separado.
4. Devolver diferencias y evidencias a revisión independiente. El expediente no autoriza Actions, integración, despliegue, cierre ni cambios de estado de PT1.3.
