# TGCV Web · Experiment Experience v0.4
Fecha: 2026-12-18 · BORRADOR ES/EN para revisión de Dirección. No mandato de ejecución, publicación ni aceptación.

## Propósito único
Experimenta aloja el Demostrador Integrado TGCV, no un catálogo de herramientas. Home conserva su Playground; Cross Domain Demo conserva su carácter de antecedente científico y no se presenta aquí; MOI mantiene la exploración de oportunidades en la dimensión de investigación aplicada; Full Chain y Value Explorer son piezas integradas y no ofertas autónomas. ValueLabOS queda en reflexión estratégica, sin anuncio ni tarjeta en la página, sin alterar su tratamiento en el libro.

## Composición
1. Header común con Experimenta activo y ruta ES/EN propuesta /experimenta/ y /en/experiment/.
2. Hero compacto, foto original v0.1 conservada, título propuesto «De las posibilidades a la construcción de valor» (recupera narrativa F4 §50), degradado horizontal texto 46% / imagen 50%, móvil apilado. No CTA redundantes.
3. Demostrador Integrado TGCV: la sección principal reserva ancho completo del contenedor compartido (hasta 82.5rem con márgenes y padding canónicos); en pantallas amplias, altura útil orientativa 64vh, mínimo 470px en el boceto de entrada, sin limitar la altura efectiva del futuro instrumento. La vista de trabajo activa debe poder aprovechar el viewport, sin forzar un scroll prolongado por contenidos promocionales o reducir el área central para encajar un marco decorativo. En móvil altura natural, sin scroll horizontal. La composición provisional representa los tres puntos de entrada previstos por F4: Diamond, ejemplo ficticio de construcción de valor y caso propio. No son controles funcionales: el candidato solo permite alternar idioma/tema. La nota de revisión no forma parte del copy público.
4. CTA editorial de la guía de uso: «Guía de uso del Demostrador →» / «Demonstrator user guide →», junto al encabezado del demostrador y por encima del espacio de trabajo; a la derecha en escritorio y bajo la introducción en móvil. Destino Starlight ES/EN a definir y construir en PT4.11 (Guía de uso técnico y acta funcional). En el boceto se muestra como referencia estática; en producción, activar como enlace accesible solo cuando estén disponibles y verificadas las dos rutas. No ocupa superficie del instrumento, ni se fusiona con el CTA de entrada. Mantener subrayado al hover/foco y foco visible.
5. Footer común. No repetir catálogo, sección Aplicaciones, MOI, cierre promocional ni una segunda pantalla de entrada. La navegación a Investiga, Aprende y demás contenidos se mantiene global y, en el demostrador, contextual según F4.
6. Conservar IBM Plex Sans, tokens reales, L1, contraste, tema y navegación responsive. El boceto no sustituye los componentes Astro compartidos. Hero generado v0.1 reutilizado sin modificación.

## Contrato de integración
- PT1.5: página contenedora ES/EN y destino estable; PT4.10: montaje del demostrador integrado; PT4.11: guía y acta funcional. Separar temporalmente diseño, implementación y aceptación. No habilitar acceso, controles o enlaces ficticios.
- F4 tiene prioridad en la composición, instrumentos, estados, casos y contratos del demostrador. §62 establece literalmente Home · Playground → curiosidad; Experimenta · Demostrador integrado → descubrir, comprender y aplicar; referencias contextuales a Investiga y Aprende. Si el componente incluye su hero/entrada, reconciliarlo para mostrarlo una sola vez. No crear un segundo demostrador, ni rediseñar los instrumentos desde F1.
- La revisión de ValueLabOS se realizará por separado a partir de su presentación en el libro y de la arquitectura TGCV–VALUE–ValueLabOS. No afirmar que sea producto disponible ni denominar al demostrador ValueLabOS sin decisión fundamentada. No excluirlo de la estrategia del ecosistema.
- Al fijar candidato, identificar la base acumulada aceptada, incluir solo cambios de PT1.5, activar enlaces reales desde páginas existentes y comprobar no regresión. Conservar Home, MOI, corpus, F4, main, TRACK y condiciones de publicación. No consumir créditos adicionales.

## Criterios de validación
- Una única experiencia central ES/EN; ausencia de bloques redundantes. Dimensiones de reserva adecuadas para la futura entrada/área de trabajo, sin simulación de funcionalidad.
- Revisión visual 1440×900, 1152×900, 900×1152, 390×844, 360×800, claro/oscuro ES/EN; verificar lectura del Hero, reflujo, foco, contraste y ausencia de desbordamientos. Aceptación humana. Después, QA de Astro y navegador hospedado al fijar implementación.
- Copy v0.4 y composición pendientes de aprobación; denominación inglesa propuesta. Referencias a casos e instrumentos no acreditan implementación.

## Fuentes
- IA §29.7 y Blueprint §20.5: reconciliar con la decisión de alcance de Dirección del 18 de diciembre; textos anteriores sobre Labs & Applications quedan históricos.
- Demonstrator Experience v0.3, PT4.8, §§6, 10–11, 50 y 62, revisión documental 9178aa5cf990e64fc670f828a6ee616d153e5399; PAC de F4 y mandato vigente no modificados.
- TGCV–VALUE–ValueLabOS identity architecture v0.1, commit d717c36831c7a203ec7cdc15c79bc23351f36e63, §§2–5. Es una arquitectura propuesta; no prueba de producto disponible.
- Boceto v0.1: 59259b297afaf21ad6093eb205641076356e5674. Base visual inspeccionada: 96a270a817156c8bd2ce9ddaf16f54d50cbb8ec2, no aprobada como base de integración.

## Enmienda v0.3
Dirección requiere expresamente un CTA hacia la guía. Se conserva el resto de v0.2, incluido el área reservada, el Hero y las tres entradas de referencia. El diseño no ejecuta PT4.11 ni adopta una ruta inventada.

## Enmienda v0.4 · Hero y ancho de lectura
Dirección observa problemas con la imagen Hero y aprovechamiento del ancho del texto bajo el título. Se recupera el activo Hero exacto desde el candidato remoto v0.3: hero-experimenta-v0.1.webp SHA Git ebff6c25a1148169f1ddb810a9ee37027f4c4ec8, SHA-256 00db7e1a7a5ab0627fa14c9c45f6dc67257f3302e582ee476080053ce660f480. Se incrusta en ambos idiomas y se añade recuperación desde el commit remoto si falla la imagen incrustada. En el boceto, se evita una capa de z-index negativo y se dibuja el degradado en una capa separada sobre la fotografía; horizontal en escritorio y vertical en móvil. Hero: el párrafo aprovecha el ancho completo de la columna textual autorizada (46%, sin límite adicional de 39ch), preservando que texto e imagen no interfieran. Cabecera del demostrador: título y CTA guía en la primera fila; descripción en segunda fila a todo el ancho útil del contenedor; móvil título, descripción y CTA apilados. No se toca copy literal, identidad, espacio central ni controles de entrada. Revisión humana y QA renderizada pendientes.
