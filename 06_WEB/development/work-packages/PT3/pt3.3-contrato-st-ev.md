# ST/EV v0.1 · Contrato documental propuesto

[Plantilla](pt3.3-plantilla.md) · [Informe](pt3.3-informe.md). EV-01 v0.1 sigue siendo la entrada de inventario. PT3.2 aporta dictámenes y reservas. La autoridad científica es la matriz v1.51 de main d717c36831c7a203ec7cdc15c79bc23351f36e63. Este contrato describe la consulta de evidencia desde contenido detallado de la aplicación Astro/Starlight. Requiere conformidad de los custodios.

## Diccionario y uniones

| Objeto | Identidad y multiplicidad | Regla de lectura |
|---|---|---|
| Afirmación | id estable, una fila por versión de matriz | Conservar id, afirmacion, estado_md, base, impacto_y_limites y siguiente_requisito. version y linea son procedencia. |
| Ficha | (id, revisión de ficha, idioma), una por idioma es y en en cada par completo | Una revisión de ficha fija una versión de matriz, corte EV y auditoría. Pregunta y método son elaboración trazable. |
| Registro | brecha única en el corte, un expediente y una revision declarada | Conservar incluso «sin precisar». No unir por nombre parcial. Verificar los tres valores contra brechas. |
| Relación | una afirmación y un registro, 0..n por extremo | Conservar cada ocurrencia con categoria, funcion, linea_tabla, linea_relacion, cita_matriz, localizacion_matriz y verificacion_original. |
| Dictamen | uno por campo y uno por ocurrencia | Para campos unir id y nombre de columna. Para anclajes cotejar id, brecha, expediente, revision, línea y función como multiconjunto. Conservar texto_fuente, dictamen, fundamento y destino. |
| Localización | una cabecera sección o mención por brecha, 0..n rutas | Heredar main_sha, referencia, ubicación o candidato, estado, accesos declarado y efectivo, fundamento y destino. Una alternativa conserva la referencia fallida. |
| Referencia ST | 0..n por contenido, un destino lógico por referencia resuelta | Origen, idioma, id, revisión de ficha y, si procede, brecha y revisión de expediente. Comprobar pertenencia al conjunto de relaciones. |

Los códigos B y BT se conservan como claves recibidas aunque cambie la posición física. No recalcularlos desde líneas. Fijar corte y versión al resolverlos. Si cambia el inventario, exigir correspondencia revisada antes de reutilizar una clave. La línea sirve para reproducir un cotejo puntual. Si coinciden varios anclajes, preservarlos sin elegir uno por orden. Sin correspondencia única, impedir enlace específico. B551 (fixture) y BT12 (cierre inconcluso) siguen consultables en inventario sin crear afirmaciones.

## Representación y revisión

1. Leer las seis columnas de matriz en orden. Conservar Markdown de estado como fuente y exponer su texto accesible. La categoría pertenece a la relación (empírica, sintética, metodológica, demostración o sin clasificar). Separar hipótesis y estado científico de la madurez documental.
2. Una cita literal exige continuidad exacta, fuente, idioma y localizador. Ejemplo interno en L24, «TGCV represents system state/context/conditions and constraints/resources». Una traducción se rotula como tal y conserva el original en procedencia. Toda reproducción pública exige permiso aplicable.
3. Una composición conserva las celdas 4 y 5, sus coordenadas y la operación de recorte exterior y unión con ` | `. Rotular «Composición de celdas / Cell composition». Nunca entrecomillar el conjunto como cita. Casos cerrados en el informe.
4. Una síntesis combina fuentes identificadas y distingue inferencia editorial de texto citado. La plantilla usa este modo. Ninguna traducción puede cambiar signo, modalidad, variable, ámbito, exclusión, magnitud o incertidumbre.
5. Conservar soporte estructural y causal por separado. Calificación, límite, mención, ausencia, referencia incierta y atribución ambigua no suman respaldo. Una referencia contradictoria queda visible con reserva y se deriva al revisor. Si falta un ID interno esperado o se duplica una ficha, bloquear la referencia y el par afectado.
6. Cambios de contenido o procedencia requieren nueva revisión pareada y nuevo cotejo. Mantener el histórico sin redirigir automáticamente a la última revisión. Si cambia la matriz, suspender la proyección afectada hasta reconciliar. Una revisión de contrato incompatible requiere acuerdo previo de productores y consumidores.

## Acceso por recurso

| Situación | Mensaje ES / EN | Efecto |
|---|---|---|
| Cita sin resolución | Referencia pendiente / Unresolved reference | Conservar mención sin destino |
| Atribución ambigua | Atribución en revisión / Attribution under review | Conservar alternativas sin asignación positiva |
| Ausencia comparativa | Sin comparación / No comparison | Sin inferencia de efecto nulo |
| Ruta presente | Localizada en Git / Located in Git | Acredita nombre en árbol únicamente |
| Solo alternativa | Posible coincidencia / Possible match | Mostrar reserva sin sustitución |
| Ausente | Ruta sin localizar / Path not found | Mantener cita sin enlace roto |
| Restringida | Acceso restringido / Restricted access | Omitir ubicaciones sensibles y acciones |
| Externa | Custodia externa / Held externally | Sin copia ni enlace hasta comprobar condiciones |
| Sin acreditar | Permiso pendiente / Permission pending | Denegar por defecto la operación solicitada |

Registrar por separado cita (qué se menciona), localización (dónde consta), verificación (qué original se cotejó y con qué resultado) y permiso (titular, acto, recurso, revisión, alcance, evidencia y vigencia). Un dato desconocido queda explícito. Acceso declarado y efectivo pueden diferir. Verificación pendiente, parcial, fallida o completa jamás concede derechos. Comprobar por separado citar, reproducir, enlazar y descargar. Para ofrecer descarga exigir destino confirmado, original verificado y autorización vigente específica de distribución. Restricción, caducidad, discrepancia o cualquier falta bloquean la acción. No exponer rutas privadas en mensajes públicos.

## Interfaz común

Aprende plantea la pregunta, Investiga conserva el detalle y Experimenta distingue demostración de prueba científica. Los tres consumen la misma revisión con límites visibles. El consumidor busca una coincidencia exacta en el manifiesto aprobado del mismo idioma. Cero o varias coincidencias producen texto de indisponibilidad localizado, sin enlace. El selector de idioma cambia únicamente el idioma del par validado. No deducir URL, slug ni ancla del título, fila o fichero. Comprobar también enlaces de retorno por idioma.

La jerarquía de encabezados, metadatos de idioma, etiquetas descriptivas y avisos textuales son compatibles en principio con contenido detallado Starlight dentro de la única aplicación Astro. PT3.3 propone campos y pruebas. PT3.4 comprobará originales y derechos. PT3.5 redactará pares y manifiesto. PT3.6 resolverá rutas e integración con el custodio. Quedan abiertos el formato físico, la navegación efectiva y la conformidad de interfaz. No hay implementación ni autorización de estos trabajos.
