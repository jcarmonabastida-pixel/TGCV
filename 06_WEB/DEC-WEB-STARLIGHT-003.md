# DEC-WEB-STARLIGHT-003 — Portadas y conectividad de la Biblioteca

Aceptado por Dirección el 2026-12-17. Autoriza diseño e implementación en candidato aislado, no publicación.

- Patrón común de portada basado en Valor Transformacional; portadas ES/EN de Fundamentos e Investigación, identidad propia y componentes reutilizables.
- Panel Starlight común: portada como primer acceso de cada grupo; conservar rutas y contenidos aceptados.
- Home y Explora: cuatro conceptos hacia sus fundamentos respectivos. Investiga: portada de Investigación y destinos científicos específicos. Aprende: portadas de Fundamentos, Investigación y Valor Transformacional. Auditar CTA existentes y activar únicamente destinos disponibles y aceptados, en idioma activo.
- Mantener IBM Plex Sans, paleta TGCV, iconos aprobados, separadores completos, temas y responsive.
- Reconciliar IA, Copy y Experience afectados; verificar enlaces, navegación, búsqueda Pagefind en preview, accesibilidad y ausencia de regresiones ES/EN.
- Trabajar sobre candidato integrado web/pt2-4-f2-f3-integrated, comprobar vigencia de bases F1/F2/F3 antes de editar. No modificar main, originales editoriales ni publicar. Cero créditos adicionales Codex.

Estado: decisión aceptada; implementación y QA pendientes.


## Revisión acumulada de Dirección · 2026-12-17

Candidato técnico `2d6bf4a6c277f9b55e26fdc24b5f3acc0029bb6c`. Enmiendas vigentes en Learn Copy, Learn Experience, Home Experience, Starlight Experience, Foundations Copy, Content Blueprint e Information Architecture, con precedencia sobre requisitos incompatibles anteriores. Introducción/Introduction; iconos transparentes; seis símbolos en Hero Investigación; sin avisos editoriales visibles en Fundamentos ni CTA internos redundantes; títulos conceptuales Home enlazados con colores propios; Aprende orientado a capacidades con títulos enlazados y único CTA general. Generación integrada del libro en preview exacto. Requisitos aprobados, QA visual pendiente; no autoriza publicación ni modifica reservas científicas.


## DEC-WEB-STARLIGHT-003 · Reconciliación narrativa Aprende · 2026-12-17

Dirección aprueba sustituir el enfoque de adquisición de capacidades de la sección Fundamentos por profundización conceptual. Home presenta los pilares y su complementariedad; Aprende orienta hacia el conocimiento; Starlight describe y explica los conceptos; cursos y guías asumirán finalidad didáctica cuando estén disponibles. No prometer competencias prácticas que el destino no desarrolla. Esta enmienda sustituye expresamente el copy y enfoque formativo de la revisión anterior. Mantener título Fundamentos/Foundations, iconos originales, colores, composición, denominaciones conceptuales secundarias, enlaces en títulos y CTA general; sin cambios en Home ni corpus Starlight.

**ES:** Profundiza en las cuatro bases conceptuales de TGCV y descubre cómo contribuyen a comprender los sistemas, sus posibilidades de transformación y la construcción de valor.

**EN:** Explore the four conceptual foundations of TGCV in greater depth and discover how they contribute to understanding systems, their transformation possibilities and value construction.

| Título ES | Descripción ES | Título EN | Descripción EN |
|---|---|---|---|
| La naturaleza de los sistemas | Relaciones, interdependencias, dinámicas y propiedades emergentes. | The nature of systems | Relationships, interdependencies, dynamics and emergent properties. |
| La transformación de los sistemas | Principios, procesos y enfoques de ingeniería para intervenir sobre los sistemas. | The transformation of systems | Engineering principles, processes and approaches to intervening in systems. |
| La inteligencia para transformar | La capacidad de comprender las posibilidades de transformación, explorar alternativas y orientar la evolución de los sistemas. | Intelligence for transformation | The ability to understand transformation possibilities, explore alternatives and guide the evolution of systems. |
| La naturaleza del valor | El significado del valor y su relación con las transformaciones, los propósitos y los contextos. | The nature of value | The meaning of value and its relationship to transformations, purposes and contexts. |

Candidato técnico `010bf574c757daba7e9c34a95846bdc53a91fbdf`. QA visual y aceptación integrada pendientes; sin publicación.


Ajuste editorial aprobado por Dirección (2026-12-17): la inteligencia se refiere a quienes comprenden y orientan las transformaciones, no necesariamente al sistema objeto de intervención. Se omite la calificación de hipótesis en la presentación divulgativa de Aprende, sin modificar las reservas científicas del corpus de destino. Resto de bloques intacto. Candidato acumulado `6626eaf2c24643574f79273f03684653ed32e460`; QA visual pendiente.


## DEC-WEB-STARLIGHT-003 · Enlaces editoriales de las introducciones (2026-12-17)

Estándar aprobado: enlaces editoriales de las introducciones de Fundamentos, Investigación y Valor Transformacional, ES/EN, sin subrayado en reposo, con flecha derecha visible y decorativa; en hover o foco se subraya únicamente el texto y el foco de teclado dispone de contorno visible. Colores TG/CV adaptados al tema claro/oscuro. Estilo CSS compartido, sin alterar enlaces ordinarios del corpus ni botones principales. Candidato técnico `254299b32671c89729e2d8e64083a34937ce463a`. Validación visual y compilación pendientes.


## DEC-WEB-STARLIGHT-003 · Posicionamiento de navegación (2026-12-17)

Los seis enlaces editoriales de la introducción de Investigación, ES/EN, deben llevar directamente al encabezado del documento de destino, sin desplazamiento manual adicional. Se conserva la ruta y se añade el fragmento `#_top` de Starlight, con margen de desplazamiento que compensa la cabecera fija. No se modifican textos ni composición. Verificar los doce enlaces, en escritorio y móvil, ambos temas, y ausencia de regresiones en Fundamentos y libro. Candidato `ee0d2364b8178c1529d727b49e7d86d60057deff`; compilación y comprobación en navegador pendientes.


## DEC-WEB-STARLIGHT-003 · Continuidad cromática (2026-12-17)

El título principal y su línea decorativa mantienen el acento semántico de la introducción de Investigación: Visión y posicionamiento, Concepto y Core, Evidencias y preguntas abiertas conservan verde TG; Impacto y transferencia, Mapa de oportunidades y Guía de investigación utilizan terracota CV (#9C542F en claro, #E6AD89 en oscuro), ES/EN. La selección se realiza por ruta exacta normalizada, sin modificar los documentos ni su jerarquía tipográfica. Candidato `1be7c97343a73fe93b4c1e7fbe27b72aac23ce4b`; compilación y QA visual pendientes.


## DEC-WEB-STARLIGHT-003 · CTA Home a Mapa de oportunidades (2026-12-17)

En la sección «De la exploración a la práctica» / «From exploration to practice», después de las cinco áreas y su nota, incorporar CTA editorial centrado en terracota CV, sin subrayado en reposo, flecha derecha y foco visible. Copy ES: «Descubre el mapa de oportunidades»; EN: «Explore the opportunity map». Destinos `/library/research/opportunities/#_top` y `/en/library/research/opportunities/#_top`. Mantener composición y contenidos restantes. Candidato `3cb4ced47b991a4148bd8b08d6773f39978dae81`; compilación y QA visual pendientes.


## DEC-WEB-STARLIGHT-003 · Armonización de CTA Home (2026-12-17)

Decisión aprobada: «Aprende sus fundamentos» / «Learn their foundations» sustituye el CTA anterior de Cuatro conceptos que se complementan, conservando destino Aprende y acento TG. «Explora el mapa de oportunidades» / «Explore the opportunity map» sustituye el CTA anterior de De la exploración a la práctica, conservando destino Starlight y acento CV. Ambos sin subrayado en reposo, flecha derecha, subrayado del texto en hover/foco y foco visible. Esta decisión prevalece sobre formulaciones anteriores. Candidato `8e92c7bd297fbffb5a611a6b5d91d0eb5c05333a`; QA renderizada pendiente.


## DEC-WEB-STARLIGHT-003 · Progresión narrativa Home–Aprende–Fundamentos (2026-12-17)

Decisión aprobada: mantener en Home «Aprende sus fundamentos» / «Learn their foundations» y sustituir el CTA general de Aprende por «Profundiza en los fundamentos» / «Explore the foundations in depth», con flecha derecha y destino existente `/library/foundations/` o `/en/library/foundations/`. Se conserva composición y estilo. Esta decisión prevalece sobre copy anterior del CTA general. Candidato `668ac7ae511cb667ac9fafad845cd5396e9fb8c1`; QA renderizada pendiente.


## DEC-WEB-STARLIGHT-003 · CTA Hero Investiga (2026-12-17)

Decisión aprobada: sustituir «Descubre la investigación» / «Explore the research» por «Conoce la investigación» / «Get to know the research», conservando flecha, estilo, posición y destino de la introducción de Investigación en Starlight ES/EN. Prevalece sobre copy anterior del CTA Hero. Candidato `33298f5fb3429af48699f4ab27467a8cac171de4`; QA renderizada pendiente.


## Apertura de diseño MOI · 2026-12-17
Dirección autoriza bloque específico de diseño de interfaz MOI y custodia de propuestas iniciales en [MOI Interface Design v0.1](TGCV_WEB_MOI_INTERFACE_DESIGN_v0.1.md). No implica aprobación de bocetos ni autorización de implementación.
