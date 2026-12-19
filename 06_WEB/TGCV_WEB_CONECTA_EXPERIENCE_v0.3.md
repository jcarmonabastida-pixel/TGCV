# TGCV Web · Conecta — Experience v0.3

**Estado:** diseño visual v0.10 aprobado por Dirección el 2026-12-19. Candidato PT2.5 para validación; no implica integración ni reapertura del PT1.6 aceptado. [Copy v0.3](TGCV_WEB_CONECTA_COPY_v0.3.md) · [estrategia de participación](TGCV_WEB_PARTICIPATION_ECOSYSTEM_v0.1.md).

## Intención y recorrido

Conecta reconoce tres motivaciones de acercamiento de personas, instituciones y organizaciones. El conocimiento abierto es el punto común de una colaboración recíproca. Se muestra una visión posible de evolución, no una comunidad ya activa ni una oferta de servicios o de inversión.

| Bloque | Composición |
|---|---|
| Hero | Mantiene imagen custodiada, titular, etiqueta y composición PT1.6. Nuevo lead y CTA hacia #ecosystem. |
| Hacia un ecosistema de participación | Título e introducción centrados en escritorio; tres entradas con iconos lineales y, a su derecha, constelación de cinco nodos. No repetir subtítulos «Formas de acercamiento» o «Visión de evolución» ni añadir nota redundante bajo el gráfico. |
| Programa y principios | Mantener programa y tres principios, con ajuste editorial que evita repetición de «explorar». |
| Cuatro ámbitos de colaboración | Investigación, aplicación, desarrollo tecnológico y conocimiento/aprendizaje; transversales a los tres acercamientos. Mantener cuadrícula 4/2/1 y los cuatro iconos PT1.6. |
| Da un primer paso | Tres orientaciones recíprocas: interés, contexto, encaje. CTA «Conoce las posibilidades de colaboración» al detalle Starlight. |
| Contacto y footer | Mantener contacto al final, estructura no operativa y seis controles deshabilitados; incluir motivos de reto y apoyo. Footer común intacto. |

## Constelación y accesibilidad

Centro de fondo suave, borde discreto y wordmark TG verde / CV terracota; «Conocimiento abierto» en color secundario. Cinco nodos alrededor con conexiones discretas: diálogo (superior), comunidad (derecha), transferencia (inferior derecha), investigación aplicada (inferior izquierda), aprendizaje compartido (izquierda). Selección mediante pulsación o teclado nativo; resumen y CTA contextual por nodo, estado seleccionado visible y comunicado con aria-pressed. Primer nodo seleccionado inicialmente. Disposición de una columna en móvil, contenido legible, foco visible; alternativa de enlaces nativos sin JavaScript. No depender de hover ni de color para explicar el significado. No duplicar el MOI.

| Familia | TG verde #176B78 | CV terracota #9C542F |
|---|---|---|
| Tres acercamientos | Contribuye al conocimiento; Impulsa el desarrollo de TGCV | Aborda un reto real |
| Cinco capacidades | Foro de diálogo; Investigación aplicada; Aprendizaje compartido | Comunidad de práctica; Transferencia tecnológica |
| Cuatro ámbitos | Investigación; Desarrollo tecnológico | Aplicación; Conocimiento y aprendizaje |

Los mismos colores semánticos se mantienen en el detalle y la guía de Starlight, en ambos idiomas y temas, usando tokens comunes (oscuro TG #83C9D0 / CV #E6AD89). Iconos de acercamientos: personas, diana, brote. Guía: cinco iconos sobrios para secciones y cuatro para ámbitos; no iconizar cada párrafo. Las figuras son recursos comunicativos, no evidencia científica.

En el detalle del ecosistema, conservar el realce de cierre de los tres acercamientos: cada declaración de principios se presenta como un párrafo sobre fondo arena suave, línea vertical terracota (3 px), espaciado interior y tipografía ordinaria. Usar los tokens comunes de superficie, texto y CV en ambos temas e idiomas, sin icono de advertencia ni título adicional. No alterar el texto ni los acentos semánticos del recorrido.

## Rutas y destinos

| ES | EN |
|---|---|
| /conecta/#ecosystem | /en/connect/#ecosystem |
| /library/guides/participation-ecosystem/ | /en/library/guides/participation-ecosystem/ |
| /library/guides/contribution/ | /en/library/guides/contribution/ |

Anclas de detalle estables: participation-contribute, participation-challenge, participation-support, participation-dialogue, participation-community, participation-transfer, participation-research y participation-learning. Agrupación Guías / Guides de Starlight, cambio de idioma nativo, retorno a Conecta, enlaces contextualizados a investigación, MOI y guía de contribución. La guía de investigación existente enlaza ahora a contribución. No cambiar navegación global, libro, contenidos científicos ni oportunidad como evidencia comercial.

## Aceptación

Verificar build desde la integración vigente, equivalencia ES/EN, temas claro/oscuro, reflujo, interacción por teclado, anclas, contraste, iconografía, entrada desde Conecta y navegación Starlight. Comprobar que los nuevos destinos no alteran libro, MOI ni páginas principales. Contacto permanece pendiente de PT2.6. La implementación no acredita operaciones, servicios, financiación, comunidad, foro ni compromiso de respuesta.

## Reconciliación normativa PT2.6-COPY-05 · 2026-12-19
Footer común con cuatro documentos legales ES/EN; enlaces contextuales Privacidad y Aviso legal junto al contacto, Licencias y reutilización en guía. No habilitar controles.
Fuente editorial: [corpus legal aprobado](development/work-packages/EXEC-002/PT2.6-DESIGN-001.md). Condición de producción DEC-WEB-PT2.6-PROD-F4. Esta adenda prevalece sobre instrucciones incompatibles anteriores, sin alterar registros históricos ni autorizar publicación.

### PT1.7-COR-002 · Semántica del wordmark de la constelación · 2026-12-19

El núcleo conserva el texto TGCV mediante las dos partes TG y CV en un elemento strong de texto nativo, con su tratamiento corporativo y tokens temáticos ya aprobados. No añadir aria-label al strong: axe lo señaló como aria-prohibited-attr incomplete en la revisión PT1.7. No convertir en imagen, ocultar texto, introducir títulos adicionales ni cambiar apariencia, contenido o interacción. Comprobar texto visible, representación en el árbol de accesibilidad y ausencia de la incidencia en ES/EN, claro/oscuro y escritorio/tableta/móvil. Corrección en [f9dc540a752c38e58d23e603a5d50d0d6d78eb45](https://github.com/jcarmonabastida-pixel/TGCV/commit/f9dc540a752c38e58d23e603a5d50d0d6d78eb45); trazabilidad [PT1.7-REVIEW-001](development/work-packages/EXEC-002/PT1.7-REVIEW-001.md). Pendiente QA; no altera el Copy ni habilita contacto, Libro, legal o publicación.
