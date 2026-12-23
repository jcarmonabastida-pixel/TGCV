# TGCV — Home Experience Specification

## DEC-WEB-CTA-EXPERIMENTA-001 · Enmienda definitiva aprobada (2026-12-18)

Los CTA de las secciones previas al footer de Home, Explora, Investiga y Aprende se expresan en imperativo (segunda persona del singular en ES), al igual que sus invitaciones descriptivas. Se conserva la equivalencia editorial y funcional EN. La etiqueta «Prueba el demostrador» / «Try the demonstrator» invita a la experiencia funcional y evita repetir Experimenta / Experiment. Correctivo aceptado y cerrado el 2026-12-18; incorporado a la referencia acumulativa `web/integration-current-001` en [1b1b848eaf6f4e06351708eec7837afca5ce30df](https://github.com/jcarmonabastida-pixel/TGCV/commit/1b1b848eaf6f4e06351708eec7837afca5ce30df). [Acta de decisión](development/work-packages/EXEC-002/DEC-WEB-CTA-EXPERIMENTA-001.md) y validación focalizada [50363986805](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50363986805) (243 PASS, 0 FAIL, 0 omisiones), más revisión visual conforme de Dirección. Prevalece sobre las referencias anteriores incompatibles; no acredita el motor, la guía ni la publicación.

Home Hero: CTA principal «Explora el programa» / «Explore the programme» enlaza a Explora; CTA secundario «Prueba el demostrador» / «Try the demonstrator» enlaza a Experimenta. La tarjeta Experimenta dentro de Descubre TGCV utiliza «Prueba el demostrador» / «Try the demonstrator» con flecha editorial. Ambos enlaces al Demostrador apuntan a `/experimenta/` o `/en/experiment/`. Copy de tarjeta ES: «Trabaja con modelos de sistemas y explora casos de uso.» EN: «Work with system models and explore use cases.». No se duplica ni altera el Playground o MOI de Home; no se promete una implementación ya disponible en esta fase. Los cinco CTA finales son «Descubre la propuesta», «Conoce la investigación», «Explora los contenidos», «Prueba el demostrador» y «Conoce cómo participar». En cada fila, los títulos se alinean arriba y los CTA se anclan al mismo nivel mediante descripciones de altura flexible; no igualar los textos artificialmente ni fijar alturas. En móvil se conserva la separación natural. Mantener la composición responsive, flecha, tratamiento editorial, foco visible y estados de navegación existentes.

## Lectura normativa consolidada · DEC-WEB-QA-RECON-001 · 2026-12-15

Dirección aprueba preservar el diseño revisado y distinguir requisitos vigentes de antecedentes. Las enmiendas aprobadas prevalecen únicamente en las materias que modifican; el resto de requisitos permanece aplicable. En particular, DEC-WEB-NAV-002 sustituye las disposiciones históricas sobre el desplegable global Aprende/Learn por un enlace directo ES/EN; no afecta a los controles documentales propios de Starlight. AJ-13 sustituye los destinos provisionales de Aprende en Home, Explora e Investiga por /aprende/ y /en/learn/. AJ-14 fija el título Home «De las posibilidades al valor» / «From possibilities to value» sin punto final. AJ-12 conserva foco visible y subrayado al hover/foco. Las referencias anteriores incompatibles se conservan exclusivamente como historial, no como requisitos de implementación o QA. No se modifican las restantes decisiones, composición, identidad, copy, cobertura ni puertas de aceptación. Véase [expediente de reconciliación](development/work-packages/EXEC-002/DEC-WEB-QA-RECON-001.md).

**Identifier:** TGCV-WEB-HOME-001  
**Version:** 3.71<br>
**Date:** 2026-12-14<br>
**Status:** Approved visual and technical reference · WP reservations retained<br>
**Parent:** `06_WEB/TGCV_WEB_INFORMATION_ARCHITECTURE_v0.1.md`, §29 (v8.12); `06_WEB/TGCV_WEB_CONTENT_BLUEPRINT_v0.1.md`, §20 (v9.11)<br>
**Supersedes:** v1.9 as the active Home experience specification. The historical v1.9 snapshot is retained in `06_WEB/archive/2026-12-02_pre-five-menu-architecture/`.  
**Branch:** `strategy/tgcv-web-master`

## Referencia vigente · 2026-12-14

[AJ-01, AJ-02 y AJ-03 aprobados definitivamente](development/TGCV_WEB_DEVELOPMENT_DECISION_REGISTER.md#aj-01-a-aj-05) en 159b177f. Rige la variante de COR-001 descrita a continuación. Se conservan VIS-01 a VIS-05 y las reservas de PT4.3.

## DEC-WEB-DESIGN-REF-001-COR-001

En ambas secciones, 5×1 desde 66,625rem útiles (1066px con raíz de 16px). Se preserva el margen común de 40px por lado en escritorio. El mínimo de 203,6px por ficha deja 179,6px de texto en Práctica. En el barrido bilingüe es el primer ancho estable con hasta tres líneas de título, seis de descripción y dos de enlace. Este criterio local de lectura sustituye los 75rem previos. Separaciones y rellenos laterales progresan desde 12px hasta recuperar los 18 y 16px de la composición amplia al alcanzar 1200px útiles. Sin cambios en tipo, textos ni orden. Se mantienen los demás cortes de RESPONSIVE-001.

## DEC-WEB-DESIGN-REF-001 · 2026-12-14

AJ-01. Hasta 40rem inclusive, centrar solo el título y la entrada de Práctica. Conservar a la izquierda sus fichas y cierre y todo Cuatro conceptos. AJ-02 y AJ-03. Solo Práctica y Descubre aplican la variante corregida de DEC-WEB-DESIGN-REF-001-COR-001.

## DEC-WEB-TYPOGRAPHY-001

Conservar el espacio lateral del río. En apilado, liberar el ancho de la descripción y del texto destacado de El potencial de los sistemas. Mantener el ancho común de introducciones, práctica y Playground. Los topes históricos de columna no se trasladan a estos bloques. [P1–P5](development/TGCV_WEB_TECHNICAL_BASELINE.md#dec-web-typography-001).

## DEC-WEB-RESPONSIVE-001 · 2026-12-14

Se recuperan §§27.37–27.38 para Conceptos, Práctica, Descubre y pie. Rige la [línea base](development/TGCV_WEB_TECHNICAL_BASELINE.md). El bloque El potencial de los sistemas se centra al apilarse. Se conservan VIS-01 a VIS-05 y la interfaz del Playground.

## DEC-WEB-HOME-REF-002 · 2026-12-14

- **VIS-01.** La introducción general utiliza el mismo ancho útil que la de ámbitos en cada pantalla.
- **VIS-02.** Presentar título y párrafo general, etiqueta del experimento sintético, contexto del servicio, título y descripción de 01, modalidades y reinicio. Mantener el contexto legible sin JavaScript.
- **VIS-03.** Conservar Explorar / Explore como leyenda accesible del grupo, oculta visualmente y sin reservar espacio.
- **VIS-04.** Agrupar las tres modalidades. Reiniciar / Reset es una acción secundaria con flecha circular decorativa y texto, alineada a la derecha y separada en una fila propia cuando falte espacio. Mantener altura mínima de 44 px, foco visible, teclado y restablecimiento neutro.
- **VIS-05.** Separar etiqueta, contexto, título de 01, descripción y controles con los tokens space-3, space-8, space-3 y space-6 (12, 32, 12 y 24 px a escala normal). Repetir el ritmo título–descripción en 02 y 03 y separar los bloques sin romper la pareja de comparación.

La composición es común a ambos idiomas. Se conserva el contrato de interacción 3.64 y el contenido de Home Copy 2.19.

## Home vigente · v3.64 · DEC-WEB-HOME-REF-001 · 2026-12-14

Hero → El potencial de los sistemas / The potential of systems → Cuatro conceptos que se complementan / Four complementary concepts → De las posibilidades al valor / From possibilities to value → De la exploración a la práctica / From exploration to practice → Descubre TGCV / Discover TGCV → Footer.

El titular abre directamente la propuesta, con río y dos CTA. La ilustración acompaña tres párrafos sobre el potencial. Las introducciones de conceptos y de participación enlazan las cuatro perspectivas y las cinco invitaciones equivalentes. El Playground distingue acceso, realización y valor antes de presentar los cinco ámbitos exploratorios. Introducción y cierre de ámbitos aprovechan el ancho de la cuadrícula. Se conservan identidad, rutas, navegación y pie.

Para Home prevalecen [Home Copy 2.19](TGCV_WEB_HOME_COPY_v0.1.md) y Home Experience 3.65. Son históricas todas las menciones anteriores a la pregunta inicial, rótulos y textos sustituidos, omisión de introducciones, maqueta, códigos visibles, estados y anchos incompatibles. Las demás decisiones siguen vigentes. [Especificación previa y antecedentes](https://github.com/jcarmonabastida-pixel/TGCV/blob/1d3377fabc22a4d4666ce11d01b13d2e2e525ff0/06_WEB/TGCV_WEB_HOME_EXPERIENCE_v0.1.md).

Cada acción debe tener una consecuencia visible, cada mensaje una función narrativa y cada elemento interactivo un propósito inequívoco. Centrar verticalmente la composición del Hero con aire proporcional. Mantener el orden de lectura al apilar bloques en móvil, sin recortes ni desplazamiento lateral.

01. Antes permanece en cero. Después espera la intervención, sin selección implícita al cambiar de modalidad. Guía con tres situaciones desmarcadas, pulsar de nuevo deshace. Casos conserva una selección explícita compatible. Libre inicia sin permiso elegido. Reiniciar borra borrador, comparación y detalles, devuelve el foco a la primera situación. Mantener foco y anunciar cambios al operar por teclado.

02. Solo un perfil verificado permite estimación, intervalo y comparación. En libre explicar permiso y barrera de forma conjunta incluso sin acceso determinado. Nunca extrapolar. Conservar recuperación y abstención por integridad, atribución, cobertura o medición.

03. Lista de seis etapas con explicación visible, sin botones. Distinguir acceso, barrera hipotética, condición del perfil y medición. No inferir ejecuciones a partir del efecto. Datos internos y modelo permanecen trazables en el catálogo.

---

## Identidad vigente · DEC-WEB-ID-002 · v3.61 · 2026-12-12

Dirección aprueba el [monograma generativo L1 refinado](identity/TGCV-ID-002/v0.1/assets/monograma-color.svg) de TGCV-ID-002 v0.1. Sustituye al wordmark tipográfico continuo en la cabecera compartida de Astro y Starlight. Las menciones anteriores al wordmark y al bloque de marca en el Hero quedan como antecedentes. No repetir las siglas junto al símbolo.

**DEC-WEB-IDENTITY-003 · 14 de diciembre de 2026.** La misma identidad enlaza al inicio del idioma activo desde la primera columna del pie global. Sustituye las siglas tipográficas y el nombre anterior en todas las páginas que comparten Footer. Se mantienen los cinco trazados, el separador, la tipografía y los textos siguientes. La escala se ajusta al ancho disponible sin alterar la descripción, los enlaces sociales, los grupos ni la línea de derechos. En móvil la identidad encabeza las áreas apiladas.

Las cuatro letras abiertas forman dos filas, TG en azul petróleo `#176B78` y CV en terracota `#9C542F`. Se congelan los cinco trazados del SVG maestro. Las versiones monocroma y negativa conservan la geometría. Usar negativo sobre fondo oscuro si falta contraste. No deformar, girar, añadir sombras ni cerrar discontinuidades.

En escritorio y móvil, alinear el monograma, un separador vertical fino y el descriptor en IBM Plex Sans regular o media, centrado verticalmente en dos líneas.

| Idioma | Primera línea | Segunda línea |
|---|---|---|
| ES | Transformaciones Generativas | y Construcción de Valor |
| EN | Generative Transformations | and Value Construction |

La [maqueta bilingüe](identity/TGCV-ID-002/v0.1/web/composicion.html) propone 64 px en escritorio y 48 px en móvil. El margen mínimo del 10 % del ancho, los tamaños y la composición inglesa requieren validación en contexto. La aprobación gráfica no acredita implementación ni conformidad WCAG.

El enlace a Inicio debe tener un nombre accesible localizado que identifique TGCV sin duplicar la lectura del descriptor. En móvil, redistribuir los controles de idioma y menú antes de comprometer la legibilidad. El Hero empieza por la pregunta y conserva titular bicolor, texto y CTA. Verificar foco, teclado y ausencia de desbordamiento en ES y EN.

## 1. Purpose and authority

This document specifies the visitor experience, content hierarchy, narrative sequence and content requirements for the TGCV Home page under the five-action information architecture approved on 2026-12-02.

It is a web editorial and experience-design artifact. It does not modify TGCV's scientific Core, canonical definitions, evidence status, execution authorization or research priorities.

The current authority for navigation, page roles and visitor journeys is Information Architecture §29. The Content Blueprint §20 defines the corresponding content model. This specification translates those decisions into a coherent Home experience. If a legacy Home document conflicts with this specification or Section 29, it is historical reference only.

Home is a concise executive entry point to a research, systems-engineering and experimentation programme. It is not a consultancy landing page, an AI-agency homepage, a product launch page or an institutional brochure.

## 2. Visitor needs and intended understanding

### 2.1 Primary audiences

Address people who research, model, design, develop, integrate or engineer systems. The explanation must also be understandable to interested newcomers and adjacent practitioners who do not know TGCV.

Do not assume that all visitors share the same motivation. Home should make the identity and central question clear, then let visitors choose among the five actions without imposing a linear journey.

### 2.2 Intended understanding

After engaging with Home, a visitor should understand that:

1. TGCV is a programme of applied research and innovation, not a consolidated theory or a promise of automatic value creation.
2. A system's capabilities, relationships and operating conditions shape which transformations are accessible to it.
3. When relevant conditions change, the accessible transformation space may expand, contract or be reorganised.
4. A newly accessible transformation is an option, not an execution.
5. An executed transformation may change the system's state and the possibilities available afterwards.
6. Trajectories, outcomes and value are related but distinct; value requires contextual evaluation.
7. TGCV investigates whether and how changes in accessible transformations may contribute to value construction; that contribution is not established as a general causal result.
8. The site offers five distinct ways to explore, investigate, learn, experiment and connect.

Home should communicate the question and orientation, not teach the full conceptual framework. Detailed definitions, examples, methods and evidence belong in the destination pages.

## 3. Identity and terminology

### 3.1 Public identity

Use the approved name consistently:

- Spanish: **TGCV — Transformaciones Generativas y Construcción de Valor**
- English: **TGCV — Generative Transformations and Value Construction**

The programme descriptor is:

- ES: *Un programa de investigación aplicada e innovación sobre cómo la ampliación de las posibilidades de transformación de los sistemas puede contribuir a la construcción de valor.*
- EN: *A programme of applied research and innovation exploring how expanding the transformations available to systems may contribute to value construction.*

The descriptor may appear in the Home introduction or footer, but must not displace the concise opening message.

“Generative” must not be interpreted as referring exclusively to generative AI, content generation or autonomous self-modification. Relevant conditions may change through intervention, system dynamics or changes in the environment.

### 3.2 Four complementary concepts

Home introduces four concepts briefly, in the language of the page. They are not four equivalent disciplines, departments or pillars:

- **Systems Thinking / Pensamiento sistémico:** a perspective for understanding systems, boundaries, relationships, dependencies, context and dynamics.
- **Systems Engineering / Ingeniería de sistemas:** an established discipline and practice for modelling, designing, developing, integrating and intervening in systems.
- **Transformational Intelligence / Inteligencia transformacional:** a developing integrative capability concept concerned with understanding, reasoning about and navigating changes in accessible transformation spaces. It is not a generally validated capability or an established academic discipline.
- **Value Construction / Construcción de valor:** an applied, complementary framework for exploring opportunities and structuring work towards value. It is not a proven causal consequence of TGCV, nor is its effectiveness established by TGCV evidence.

Explain the distinction between their natures and roles. Do not frame Transformational Intelligence as a replacement for Systems Thinking or Systems Engineering.

### 3.3 Programme, research and application

TGCV is the research programme. Research communicates its questions, models, methods, experiments, evidence and limitations. Experiment presents bounded demonstrators, synthetic work and exploratory application contexts. These are related activity areas, not separate institutional departments or promises of staffed laboratories.

Do not imply a formal institute, company, research centre, consortium, external board, team, partners or affiliations unless independently established and authorised for publication.

## 4. Secuencia de Home

Hero → El potencial de los sistemas / The potential of systems → Cuatro conceptos que se complementan / Four complementary concepts → De las posibilidades al valor / From possibilities to value → De la exploración a la práctica / From exploration to practice → Descubre TGCV / Discover TGCV → Footer.

## 5. Requisitos de sección

### 5.1 Hero

La identidad L1 permanece en la cabecera. La primera línea del Hero es el titular. Siguen el texto de apoyo y las dos acciones de Home Copy. Mantener el río, la alineación del diseño aprobado y el tratamiento bicolor. El lema de trabajo queda fuera del Hero.

**Two-colour brand relationship — desktop and mobile:** the L1 monogram uses two distinct brand colours: one for **TG** and one for **CV**. The Hero headline carries that same two-part colour relationship by sentence: **“Abre nuevas posibilidades.”** uses the colour assigned to **TG**, and **“Construye valor.”** uses the colour assigned to **CV**. Apply the equivalent mapping in English: **“Unlock new possibilities.”** uses the **TG** colour and **“Build value.”** uses the **CV** colour. Keep both headline lines at the same typographic scale and weight; the colour distinction supplies the semantic pairing, not a hierarchy between the two statements. Use #176B78 for TG and #9C542F for CV. Verify contrast in both themes.

### 5.2 El potencial de los sistemas / The potential of systems

Conservar la ilustración conceptual junto a los tres párrafos, con énfasis en el primero. En móvil apilar texto e imagen. Las preguntas siguientes son criterios editoriales internos.

This section must answer three questions concisely:

**What is the issue?** Understanding a system's current capabilities and state is not always enough to understand what it may become able to do after relevant conditions change.

**What is the research focus?** Systems approaches and engineering disciplines already address capabilities, relationships, dependencies, constraints and change. TGCV makes changes in the space of accessible transformations an explicit object of investigation and studies how those changes may relate to trajectories, outcomes and value.

**What is not yet established?** TGCV has bounded synthetic causal evidence concerning a specific value measure under explicit conditions. Empirical identification and generalisation remain open. It must not claim that it has solved the gap or that expanding possibilities necessarily creates value.

Avoid claiming that existing disciplines ignore system dynamics, capabilities, dependencies or constraints. The distinction is one of explicit research focus, not a claim that other fields are incapable of addressing these matters.

### 5.3 Four concepts

Tras el título, introducir las perspectivas complementarias. Cada tarjeta conserva icono, nombre, categoría y definición. Hay un único enlace común a Aprende.

Use the categories and limits in §3.2. Do not introduce unexplained acronyms such as TI, VALUE, CCV or IVS in visitor-facing Home copy. Use the full approved names. Avoid iconography or visual metaphors that imply four equivalent disciplines, departments or organisational units.

**Visual treatment (desktop and mobile):** present the four concepts on a very soft, lightly tinted neutral surface that is visibly distinct from the white/page background. Do not use white card fills, visible borders, pronounced shadows or icons. The surface should subtly group the content without making it look like four conventional cards or boxed UI modules. On desktop, arrange the four equal-weight groupings in a balanced four-column grid. On mobile, reflow the same groupings into a single column, one per row, retaining exactly the same tinted surface treatment, equal visual weight and conceptual order. Keep the descriptive category labels in the page language—**Perspectiva / Perspective**, **Disciplina / Discipline**, **Capacidad integradora / Integrative capability** and **Marco aplicado / Applied framework**—to distinguish the different natures of the concepts; they are explanatory labels, not rankings or additional navigation. Align titles and descriptions to the left and use comfortable spacing without making the sequence unnecessarily tall. Do not add icons, carousel or horizontal scrolling. This is a visual/responsive design decision only; it does not imply implementation.

### 5.4 De las posibilidades al valor / From possibilities to value

La guía compara situaciones, los nueve casos permiten examinar estimaciones y seis contrastes, y la exploración libre interpreta condiciones sin asignar efectos. Los tres bloques muestran la intervención, sus consecuencias y el proceso. El estado pendiente se distingue del cero y de un permiso sin verificar. La lista de etapas informa sin aceptar pulsaciones. Se preservan los límites del experimento sintético. Aplicar el contrato 01–03 de la apertura del documento y el anexo bilingüe.

Publication intent is established once the experiment is complete and the preview faithfully represents its traceable results. Before publication, verify fidelity, reproducibility/traceability, rights and clear explanation of synthetic scope and limitations. This interactive candidate still requires review and separate publication approval.

Do not expose internal experiment codes, workflow names, private run identifiers or internal implementation details in visitor-facing content. Describe the work generically as a synthetic experiment about changes in accessible transformation possibilities.

### 5.5 De la exploración a la práctica / From exploration to practice

Mantener introducción y cierre al ancho del conjunto de cinco ámbitos.

Present the five broad opportunity families from the approved Home Copy as five independent editorial blocks with equal visual weight. Each block contains its approved label and one concise sentence from the bilingual Home Copy, with no additional examples on Home. Do not group the five families under higher-level territories or imply a taxonomy, hierarchy, mutually exclusive classification or settled structure of TGCV application domains. Their arrangement is a visual/layout decision only and must not encode conceptual priority. Use the same labels in both languages:

**Composición vigente.** 5×1 desde 66,625rem útiles, 3+2 en el resto del escritorio, 2+2+1 en tablet y una columna hasta 40rem según DEC-WEB-RESPONSIVE-001. Mantener el mismo peso visual para todos los elementos.

1. **Transformación organizativa / Organisational transformation.**
2. **Innovación de productos y servicios / Product and service innovation.**
3. **Operaciones y procesos / Operations and processes.**
4. **IA y sistemas tecnológicos / AI and technological systems.**
5. **Alternativas de transformación e inversión / Transformation and investment alternatives.**

**Approved mobile composition:** stack the five blocks in one column, one per row. Place a fine, low-contrast horizontal rule above each block, including the first, and use generous but controlled vertical spacing. Do not use individual card borders, background panels, icons, illustrations or buttons. Align titles and descriptions to the left. Keep the non-exclusivity clarification below the fifth block as a quieter, visually separate note. This treatment preserves the same editorial language as desktop; only the layout changes. This is a responsive design decision only and does not imply implementation.

These are broad exploratory fields, not specific application cases or a taxonomy of TGCV application domains. Add this brief editorial clarification in the page language: ES **“Estos ámbitos son orientativos y no excluyentes. Las oportunidades de transformación pueden conectar varios de ellos.”** / EN **“These areas are indicative and non-exclusive. Transformation opportunities may connect several of them.”** Keep the cards visually light and avoid turning them into long descriptions. The clarification communicates overlap without introducing a formal classification. Keep concrete examples such as AI agents and permissions, digital twins and predictive maintenance, and energy/mobility coordination for **Experimenta / Experiment**. There, distinguish active demonstrators, exploratory Application-Fit contexts and broader opportunity areas. Do not imply validated applications, qualified Application-Fit, deployed solutions or demonstrated value opportunities. Preserve the public term **EV–Grid** when it appears in the relevant destination; do not replace it with an internal code.

### 5.6 Descubre TGCV / Discover TGCV

La introducción precede a las cinco invitaciones.

Use **«Descubre TGCV»** as the Spanish section heading and **“Discover TGCV”** as its English counterpart. The heading introduces the five ways to continue from Home; it does not replace or rename any navigation destination.

Present five concise visual destination blocks, using the approved menu names and their language-specific labels exactly. These are invitations into the destinations, not a duplicate navigation bar:

| Spanish | English | Invitation (ES) | Invitation (EN) | Link label (ES) | Link label (EN) |
|---|---|---|---|---|---|
| **Explora** | **Explore** | Comprende la propuesta de TGCV y las ideas que la sustentan. | Understand TGCV's proposition and the ideas behind it. | Descubre la propuesta | Discover the proposition |
| **Investiga** | **Investigate** | Consulta las preguntas abiertas, los métodos y la evidencia disponible. | Examine open questions, methods and available evidence. | Conoce la investigación | Explore the research |
| **Aprende** | **Learn** | Profundiza en los fundamentos y accede a cursos, guías y lecturas. | Build on the foundations and access courses, guides and readings. | Explora los contenidos | Explore the content |
| **Experimenta** | **Experiment** | Trabaja con modelos de sistemas y explora casos de uso. | Work with system models and explore use cases. | Prueba el demostrador | Try the demonstrator |
| **Conecta** | **Connect** | Descubre cómo participar y contribuir al programa. | Find out how to take part in and contribute to the programme. | Conoce cómo participar | Find out how to participate |

**Composición vigente.** 5×1 desde 66,625rem útiles, 3+2 en el resto del escritorio, 2+2+1 en tablet y una columna hasta 40rem según DEC-WEB-RESPONSIVE-001. Mantener el mismo peso visual para todos los elementos.

**Approved mobile composition:** stack the five blocks in one column, separated by vertical whitespace only: do not add horizontal rules, card surfaces, backgrounds, borders or shadows between them. Emphasise each destination name, place its concise invitation beneath it, then show the corresponding call to action as a discreet text link—not a button or button-like control. Keep all five destinations at equal visual weight and preserve the approved bilingual wording in the table above. This mobile treatment is intentionally distinct from the fine-rule opportunity-area blocks; it presents navigable invitations, not a second taxonomy or menu. The same text-link-only CTA treatment applies at both breakpoints; only the block layout changes. Do not recreate the old nine-item navigation or retain former top-level destinations as parallel menu items.

### 5.7 Footer

Use the shared four-area footer defined in IA §26 and the Content Blueprint. Preserve the same structure in Spanish and English:

1. **Identidad TGCV / TGCV identity:** display the TGCV logo and the concise approved programme descriptor. This is the identity area, not a second Hero or promotional block.
2. **Descubre TGCV / Discover TGCV:** link only to the five primary destinations (**Explora, Investiga, Aprende, Experimenta, Conecta** / **Explore, Investigate, Learn, Experiment, Connect**). Do not add a separate Contacto / Contact link; contact is an action integrated within Conecta on both desktop and mobile.
3. **Legal:** link to **Términos de uso / Terms of Use**, **Política de privacidad / Privacy Policy** and **Política de cookies / Cookie Policy**.
4. **Investigación abierta y software / Open Research & Software:** link to **Licencia de contenidos de investigación / Research Content License**, **Licencias de software / Software Licenses** and **Licencias y atribuciones de terceros / Third-Party Licenses & Attributions**.

**Approved visual composition:** use four areas in a restrained footer. On desktop, arrange them as four columns, giving the identity area more width; on mobile, stack the four areas vertically in the same order. Use a subtle background distinction, generous separation and clear, understated links. Keep the TGCV logo and descriptor identifiable without turning the footer into a second Hero. Add a subtle horizontal divider above a compact bottom line for copyright/rights information. Do not add decorative icons, social links for channels that have not been established, or excessive visual emphasis.

**Approved transition from «Descubre TGCV / Discover TGCV» to the footer (2026-12-03):** after the fifth invitation (**Conecta / Connect**), use generous but controlled vertical whitespace before the footer begins. Do not add a closing slogan, transition heading, explanatory sentence, decorative element or separator line. Begin the footer on its own subtly differentiated background surface. On mobile, retain the four approved footer areas stacked vertically in this order: TGCV identity; Descubre TGCV / Discover TGCV; Legal; Open Research & Software / Investigación abierta y software. Keep the identity descriptor concise in presentation but preserve the full approved programme descriptor; use understated, readable links. Separate the compact copyright/rights line with the approved subtle horizontal divider. This closes the Home functionally without creating a sixth content section or a second navigation menu. The footer remains subject to the existing legal, licensing and contact-readiness publication gates. This is a responsive composition decision only; it does not imply implementation or publication readiness.

Do not present draft policies or candidate licences as effective. Their publication and activation depend on the actual website, services, data processing, rights and adopted licence records. The contact action belongs at the end of Conecta and must not be presented as operational until its form has a monitored destination, defined processing responsibilities, appropriate privacy information, secure handling and a functioning submission/response process. Do not provide a separate Contact link in the footer.

### 6.1 Hilo conductor

El titular presenta el programa. La ilustración ayuda a comprender el potencial y las tarjetas aportan su fundamento. El visitante experimenta con el permiso, examina ámbitos de aplicación y elige una forma de participar. El pie cierra la página.

### 6.4 Synthetic demonstrator → opportunity areas — approved responsive transition (2026-12-03)

After the synthetic demonstrator, allow generous but controlled vertical whitespace before the **From exploration to practice / De la exploración a la práctica** section. The demonstrator's subtly differentiated principal surface ends with the demonstrator; it must not extend into or visually merge with the opportunity-area blocks. Do not add a transition sentence, decorative divider, illustration or other bridge. Begin the next section with its approved heading and introductory sentence, followed by the five independent editorial blocks. On desktop retain the balanced 3 + 2 arrangement; on mobile retain one column, with a fine, low-contrast rule above every block including the first. Keep the non-exclusivity clarification below the fifth block as a quieter, separate note. This change of visual treatment marks the shift from observing one bounded synthetic experiment to considering broader exploratory fields; it does not imply that the five areas are experimental findings or validated applications.

### 6.5 Opportunity areas → «Descubre TGCV» — approved responsive transition (2026-12-03)

After the non-exclusivity clarification below the fifth opportunity-area block, use generous but controlled vertical whitespace before **«Descubre TGCV» / “Discover TGCV”**. Do not add a concluding sentence, decorative divider, background band, card, illustration or other transition device. The opportunity-area blocks retain their fine-rule editorial treatment; the five destination invitations begin as a distinct, open editorial group with no rules, cards, backgrounds, borders or shadows between them. On desktop retain the balanced 3 + 2 arrangement; on mobile stack the five invitations in one column, separated by vertical whitespace only. Keep the five destinations at equal visual weight, with the approved name, concise invitation and discreet text link. This transition marks the shift from exploratory fields to practical next steps without presenting the five destinations as a classification or a second navigation bar.

## 6.2 Composición y adaptación

Preservar DEC-WEB-DESIGN-002. En escritorio el río ocupa el lado derecho del Hero. En móvil la imagen precede a la propuesta, con márgenes cómodos y botones que pueden saltar de línea. Mantener la cabecera L1. Alinear los párrafos de ámbitos con ambos extremos del conjunto de tarjetas sin estrecharlos al ancho de un texto de apoyo. El Playground conserva la pareja antes y después y apila las consecuencias bajo la comparación cuando faltan columnas. Las etapas se leen en orden sin depender del color.

**Astro template handoff**
The intended implementation is **one Astro project**, not two separate websites or independently maintained front ends. Within that project, use one shared TGCV design system and two presentation families: **TGCV discovery pages built on an Astro project generated from the official `create-astro@5.3.3` CLI using its documented `minimal` starter** for Home and the five concise action-oriented landing pages; and **Starlight-based in-depth pages** for long-form detail, research, concepts, guides, publications and laboratory usage. Starlight is integrated into the same Astro site, not maintained as a separate website or identity. AstroWind is not the selected template or a runtime dependency; its components and patterns may be consulted selectively as external references, but no AstroWind code, configuration or design system is assumed.
- The checked versions are `astro@7.4.14` and `@astrojs/starlight@0.43.2`; the declared Starlight peer range includes Astro `^7.2.10`. Local Node.js `v22.23.5` meets the generator's `>=22.23.4` requirement.
- Map the approved experience to reusable TGCV components for the Hero, navigation, footer, grids, typography, responsive breakpoints and shared page structure; do not assume a template-specific component exists.
- Maintain one shared TGCV design system across discovery and Starlight pages: logo and identity, typography, colour tokens, navigation and route behaviour, spacing, responsive rules, accessibility conventions, reusable components and global footer. A visitor moving between the two presentation families must experience one continuous TGCV website.
- Reuse common page-section and content components where practical; do not duplicate five landing-page implementations.
- Keep content separate from presentation wherever practical, using Markdown/MDX or structured content as appropriate.
- Do not begin detailed implementation estimates or claim technical simplicity until the selected Astro and Starlight versions, dependencies and integration constraints have been verified.

This handoff is a planning principle only. It does not authorise production implementation, imply that either template has already been adapted, or establish that the synthetic demonstrator is available.


## 6. Visitor journeys

Home supports multiple entry motivations without requiring a fixed sequence:

- **Curious newcomer:** Hero → The potential of systems → Explore.
- **Research-oriented visitor:** The potential of systems → Investigate.
- **Learner:** Four concepts → Learn.
- **Technical practitioner:** Synthetic preview or candidate context → Experiment.
- **Potential contributor or contact:** Connect.

These are invitations, not assumptions about visitor identity or a funnel that every visitor must complete.

## 7. Content boundaries and exclusions

Home must not:

- present TGCV as a consolidated theory, standard, certified method or validated industrial framework;
- promise that expanded accessibility produces execution, favourable outcomes or value;
- claim universal causal, predictive or cross-domain validity;
- imply that Transformational Intelligence is a generally validated capability or established academic discipline;
- portray Systems Thinking or Systems Engineering as inadequate or unaware of capabilities, dependencies, constraints or change;
- present candidate application contexts as validated applications;
- present a synthetic demonstration as empirical evidence about real systems;
- imply that TGCV Playground, Value Explorer, ValueLabsOS Preview or other proposed tools are operational unless their actual availability is verified;
- expose internal experiment identifiers, governance codes, private workflow details or run IDs;
- invent an operating team, research institute, community, partnerships, affiliations, contact channel or service offer;
- reproduce the full detail intended for the destination pages.

## 8. Bilingual and naming requirements

The Spanish and English Home pages must be complete and conceptually equivalent. Adapt idiom and syntax naturally; do not translate literally where that produces awkward or misleading copy.

Approved proper names must remain unchanged in both language versions. In particular, do not translate or invent variants for:

- TGCV;
- Systems Thinking;
- Systems Engineering;
- Transformational Intelligence;
- VALUE;
- Value Discovery Sprint;
- TGCV Full Chain Demo;
- TGCV Cross Domain Demo;
- TGCV Playground;
- Value Explorer;
- ValueLabsOS Preview;
- ValueLabOS;
- EV–Grid.

Translate descriptive prose and navigation labels where appropriate, but keep approved proper names intact. Acronyms and internal project labels must not enter public copy unless explicitly approved.

## 9. Editorial quality and acceptance criteria

The Home Experience is ready for bilingual copy development when all of the following hold:

1. The page has the seven-block sequence in §4 and remains materially shorter than the archived Home v1.9.
2. El Hero abre con el titular, seguido del texto y dos CTA.
3. The potential of systems preserves the approved three-paragraph progression and does not caricature established disciplines or overstate the contribution.
4. The four ecosystem concepts use four equal-weight editorial groupings on one shared, softly tinted neutral surface, with one concise definition each; they are not individual cards and remain categorically distinguished.
5. Las tres modalidades cumplen las reglas de intervención y abstención de §5.4.
6. The five broad opportunity families use independent editorial blocks with fine-rule separators and remain exploratory; concrete application contexts are reserved for Experimenta.
7. The five action invitations use short visual destination blocks, approved names and accurate descriptions.
8. The footer follows the approved Legal & Licensing structure and does not imply live legal documents, licences or contact channels that do not yet exist.
9. Spanish and English can be developed as complete, equivalent pages with the same hierarchy.
10. The Home remains useful if the synthetic preview is not yet ready.

Efecto Ajá remains a desired quality objective, not a mandatory publication gate. Before public release, conduct an integral editorial review of the concept, narrative, visitor journey and examples, including representative visitor-profile simulations. External visitor testing should be added when feasible; its absence alone does not block publication.

## 10. Historial de revisiones y decisiones de diseño

Historical baseline v3.29, aligned with Information Architecture v7.5, Content Blueprint v8.6 and Web Master Brief v4.5; Home Copy v2.15 is the active bilingual working copy. This version records the approved responsive composition and narrative decisions and the updated implementation foundation; it does not imply implementation or publication readiness. The archived v1.9 and earlier bilingual copy remain historical source material only and may be reused selectively after reconciliation with the current architecture and copy.

**v2.5 change:** specifies the approved TGCV logo as the Hero's sole brand identifier, replacing a separate expanded-name text line; the rest of the approved copy and hierarchy remain unchanged.

**v2.6 change:** defines the Why TGCV block as a restrained editorial composition, with stronger emphasis on the first approved paragraph, supporting treatment for the other two, contained width, responsive single-column layout and no decorative elements or additional copy.

**v2.7 change:** gives the synthetic experiment preview greater visual prominence and specifies a guided visitor experience around the experiment's predefined intervention, without implying free parameter variation or arbitrary scenario exploration.

**Next step:** conduct the implementation-readiness handoff against the minimal Astro foundation and the planned Starlight integration. Verify the current Astro CLI starter options, selected Astro and Starlight versions, Node.js requirements, dependencies, bilingual routes, accessibility, responsive behaviour, legal/licensing readiness and the synthetic demonstrator's fidelity and traceability. Build reusable TGCV components for the approved discovery-page experience; consult AstroWind only as an optional external reference for individual components or patterns. Do not imply that the planned synthetic preview or any proposed tool is operational before its actual asset and readiness have been verified.


### v2.8 — 2026-12-03
- Records the approved Home opportunity-area treatment: five independent cards with equal visual weight, no higher-level grouping or implied taxonomy, and a concise clarification that the areas are indicative, non-exclusive and may overlap.
- Home Copy v2.13 remains unchanged; no application-fit, scientific or publication claim is added.


### v2.9 — 2026-12-03
- Gives the five-destination invitation block the heading **Descubre TGCV / Discover TGCV**, avoiding repetition of **Explora / Explore** while preserving it as the name of the first navigation destination.
- Records the approved concise bilingual invitations and link labels, with equal visual weight and a restrained five-block layout.


### v3.0 — 2026-12-03
- Adopts the approved four-area global footer: TGCV identity; **Descubre TGCV / Discover TGCV**; Legal; and **Investigación abierta y software / Open Research & Software**.
- Specifies the footer's responsive composition: four desktop columns with a wider identity area, stacked areas on mobile, restrained styling, and no decorative icons or unestablished social links.
- Preserves the publication gates for legal policies, adopted licences and a genuinely monitored Contact route; Home Copy v2.13 remains unchanged.


### v3.1 — 2026-12-03
- Defines the Home's approved three-moment narrative arc: Discover (Hero and Why TGCV?), Understand (four concepts and synthetic experiment preview), and Explore possibilities (opportunity areas, five destination invitations and footer).
- Clarifies that this is a narrative and visual-rhythm framework, not a mandatory linear visitor funnel; preserves direct access to all five destinations and the experiment's evidence boundaries.


### v3.2 — 2026-12-03
- Records the approved desktop composition direction for all seven Home blocks, including the restrained editorial visual language, balanced card groups and four-area footer.
- Adopts progressive visual revelation as the preferred direction for the synthetic demonstrator, subject to completed experimental results, traceability and proportional implementation effort; a static sequence remains acceptable if animation or interaction adds unnecessary complexity.
- Defines the design-to-template handoff: Astrowind for Home and the five concise landing pages; Starlight for long-form detail pages; shared identity and reusable components across both.
- Clarifies that the desktop design is a review baseline, mobile composition remains to be reviewed, and no implementation or demonstrator availability is implied.


### v3.3 — 2026-12-03
- Closes the desktop composition of the fifth Home block: five independent opportunity-area cards in a balanced 3 + 2 arrangement, equal in visual weight, with a soft background and moderate contrast.
- Specifies no icons, illustrations or individual CTAs; card heights should feel balanced without forcing identical dimensions or line counts. The section remains visually lighter than the synthetic demonstrator.
- Confirms the approved five-area copy and non-exclusivity clarification remain unchanged. The fourth-block demonstrator direction and its readiness/fidelity gates are unchanged; no implementation or publication readiness is implied.


### v3.4 — 2026-12-03
- Closes the desktop composition of the sixth Home block, **Descubre TGCV / Discover TGCV**: five equal-weight destination invitations in a balanced 3 + 2 arrangement, with the second row centred.
- Specifies an editorial, low-chrome presentation with emphasized destination names, concise descriptions and discreet text links; no prominent bordered cards, icons, illustrations or button-like CTAs.
- Clarifies generous separation from the primary navigation and a single-column mobile reflow. Approved bilingual copy remains unchanged; no implementation is implied.


### v3.5 — 2026-12-03
- Closes the approved visual composition of the global footer: four desktop columns with a wider TGCV identity area; four vertically stacked areas on mobile; restrained styling, subtle background distinction, generous spacing and understated links.
- Specifies a subtle divider above a compact copyright/rights line and keeps the identity visible without creating a second Hero.
- Preserves the Legal & Licensing and monitored-Contact publication gates; no legal page, licence, contact channel or implementation is represented as live.


### v3.6 — 2026-12-03
- Standardises the detail-page framework name as **Starlight** throughout this specification.

### v3.7 — 2026-12-03
- Makes the implementation architecture explicit: one Astro project, one shared TGCV design system and two presentation families—AstroWind-based discovery pages and Starlight-based in-depth pages.
- Clarifies that AstroWind and Starlight are integrated presentation foundations, not separate websites, identities or independently maintained front ends.
- Defines the shared design-system scope across identity, typography, colour tokens, navigation/routes, spacing, responsive rules, accessibility conventions, reusable components and global footer. No production implementation is implied.


### v3.8 — 2026-12-03
- Closes the mobile Hero composition: one centred column, including the logo, question, headline, supporting copy and primary action.
- Preserves the approved bilingual wording and hierarchy; allows supporting copy to continue below the first viewport rather than shrinking typography to force-fit the Hero.
- Keeps the desktop Hero left-aligned and makes no claim that the responsive design has been implemented.


### v3.9 — 2026-12-03
- Adds the proposed bilingual framing question beneath the existing “Why TGCV?” section label and records the associated mobile composition for review.


### v3.10 — 2026-12-03
- Records the decision to retain Variant A: the “Why TGCV? / ¿Por qué TGCV?” section label is followed directly by the original three approved paragraphs, with no added framing question or subheading.
- Confirms the mobile composition as a centred single column for the section label and three paragraphs; the first paragraph retains stronger emphasis and the other two remain supporting text.
- Keeps the desktop composition left-aligned and editorial, with a contained reading width and generous whitespace. This is a design decision, not an implementation claim.


### v3.11 — 2026-12-03
- Approves the mobile presentation of the four Home concepts as a single column with one equal-weight card per row.
- Retains the four descriptive category labels to distinguish perspective, discipline, developing integrative capability and applied framework; keeps titles and descriptions left-aligned and uses no icons or carousel.
- Preserves the balanced four-card desktop grid and makes no implementation claim.


### v3.12 — 2026-12-03
- Approves the mobile presentation of the synthetic experiment preview as a four-stage vertical sequence.
- Requires a simultaneous, clearly labelled Before/After comparison in a single mobile reading column, with the predefined intervention visible between the states.
- Prohibits invented experiment details and preserves the distinction between accessibility, execution, outcomes and value.
- Updates parent references to Information Architecture v6.1 and Content Blueprint v7.2; no implementation or publication readiness is implied.


### v3.13 — 2026-12-03
- Establishes a coherent visual language for the first five Home blocks: open editorial compositions for Hero and Why TGCV; soft, borderless surfaces for the four concepts; a subtly differentiated surface for the synthetic demonstrator; and fine-rule editorial blocks for opportunity areas.
- Confirms that concept cards use a very soft neutral background without visible borders, pronounced shadows or icons on desktop and mobile.
- Replaces boxed opportunity cards with five equal-weight editorial blocks in the desktop 3 + 2 arrangement and a single mobile column, each introduced by a fine, low-contrast horizontal rule.
- Preserves the demonstrator's visual prominence without heavy framing and keeps all visual treatments restrained, functional and coherent; no implementation or publication readiness is implied.


### v3.14 — 2026-12-03
- Approves the mobile composition of **Descubre TGCV / Discover TGCV**: five equal-weight invitations in one column, separated by vertical whitespace only, without rules, cards, backgrounds, borders or shadows.
- Specifies emphasized destination names, concise descriptions and discreet text-link CTAs; CTAs must not look or behave like buttons.
- Keeps this treatment distinct from the fine-rule opportunity-area blocks and confirms that the bilingual invitation copy is unchanged.
- Updates parent references to Information Architecture v6.3 and Content Blueprint v7.4. This is a visual/responsive decision only; no implementation is implied.


### v3.16 — 2026-12-03
- Integrates Contacto / Contact as an action within Conecta / Connect on both desktop and mobile; removes the separate quick Contact link from the global footer.
- Specifies that the contact form appears at the end of Conecta, after participation and collaboration information, and remains inactive until its operational, privacy, security and response requirements are met.
- Updates parent references to Information Architecture v6.5 and Content Blueprint v7.6. Home Copy v2.13 remains unchanged; no implementation is implied.


### v3.17 — 2026-12-03
- Reconciles the bilingual Home Copy with the approved experience: the invitation section is **Descubre TGCV / Discover TGCV**, and Contacto / Contact is not a separate footer item.
- Clarifies that the four concepts use a lightly tinted neutral surface distinct from the white/page background, without white card fills, borders, shadows or icons; the same treatment applies on desktop and mobile, with responsive reflow only.
- Updates parent references to Information Architecture v6.6 and Content Blueprint v7.7, and aligns the active copy reference to Home Copy v2.14. No implementation is implied.


### v3.18 — 2026-12-03
- Establishes a **page-wide text-link-only rule for every Home call to action**, not only the five invitations in **Descubre TGCV / Discover TGCV**.
- All CTAs—including the Hero primary action, the link from the four-concept section and the five destination-invitation links—must be text links, never buttons or button-like controls.
- Give CTA links a restrained, consistent text colour that distinguishes them clearly from ordinary body text while preserving the understated editorial appearance shown in the approved composition. Do not use button fills, button borders, shadows, pill shapes or button-like containers.
- Apply the same link treatment on desktop and mobile. Links remain recognisable, readable and accessible; responsive changes must not turn them into buttons.
- The opportunity-area blocks have no individual CTAs. Any future CTA added elsewhere on Home is covered by this global rule.
- The visual scheme is a design reference, not evidence that the site has been implemented. Preserve the exact visitor-facing wording in Home Copy v2.14; this revision changes presentation only.


### v3.19 — 2026-12-03
- Records the intended two-colour TGCV wordmark: one brand colour for **TG** and another for **CV**.
- Maps the two Hero headline sentences to the corresponding wordmark colours in Spanish and English, while keeping equal typographic scale and weight.
- Leaves exact hues, contrast values and wider colour applications open for the later visual-identity definition; no copy change or implementation is implied.


### 27.12 Home four-concept section — remove introductory sentence (2026-12-03)

The **Cuatro conceptos que se complementan / Four complementary concepts** section proceeds directly from its heading to the four approved concept groupings. Do not insert an introductory sentence or paragraph. This reduces continuous prose before the synthetic experiment preview. Preserve all four concept names, descriptions, category labels, equal visual weight, shared softly tinted neutral surface and existing text-link CTA unchanged. Apply the same content hierarchy in Spanish and English. This is a copy-density and composition decision; it does not imply implementation.

### v3.20 — 2026-12-03
- Removes the introductory paragraph from the four-concept section in both languages and specifies a direct transition from heading to the four groupings.
- Preserves the four concept descriptions, categories, approved desktop/mobile surface treatment and CTA.
- Updates parent references to Information Architecture v6.9 and Content Blueprint v8.0; no implementation is implied.


### v3.21 — 2026-12-03
- Approves the desktop composition of the Home synthetic-demonstrator block: contained heading/explanation, a wide and visually dominant before/after comparison, equal emphasis for both states and differentiated internal comparison surfaces within the principal demonstrator surface.
- Establishes a generous spatial transition from the four concepts to the demonstrator without adding transition copy or a decorative divider.
- Preserves the schematic/non-results disclaimer and all synthetic-experiment fidelity, traceability, scope and publication-readiness constraints.
- Synchronises active references to Information Architecture v7.0 and Content Blueprint v8.1. The desktop design reference does not imply implementation or publication readiness.


**Hero → Why TGCV transition — approved desktop and mobile composition (2026-12-03):** keep the transition open and editorial. Do not insert a horizontal rule, divider, border, background band, card, panel or decorative element between the Hero and **Why TGCV?**; the earlier schematic separator is not part of the design. Mark the change of section through generous but controlled vertical whitespace only. On desktop, retain the left-aligned Hero and the left-aligned, contained Why TGCV text block. On mobile, centre the complete Hero composition and centre the Why TGCV section label and all three paragraphs in a single readable column. Preserve the existing content order and hierarchy: the Hero ends with its discreet text-link CTA; after the whitespace, the Why TGCV label is followed directly by the three approved paragraphs, with the first paragraph receiving stronger typographic emphasis. Do not add transition copy, a framing question, a subheading or another CTA. This decision changes presentation only; Home Copy v2.15 remains unchanged and no implementation is implied.

### v3.22 — 2026-12-03
- Approves the Hero → Why TGCV transition as an open editorial transition using vertical whitespace only; removes the horizontal line shown in the review schematic from the design direction.
- Reaffirms desktop left alignment for both blocks and centred, single-column alignment for the complete Hero and Why TGCV block on mobile.
- Preserves the existing bilingual copy, order, hierarchy and text-link CTA; no added transition copy or decorative separator, and no implementation is implied.
- Synchronises active references to Information Architecture v7.1, Content Blueprint v8.2 and Web Master Brief v3.8.

## 6.3 Why TGCV → four concepts — approved responsive transition (2026-12-03)

The transition from **Why TGCV? / ¿Por qué TGCV?** to **Four complementary concepts / Cuatro conceptos que se complementan** is open and editorial. Use vertical whitespace and the change to the four-concept section's shared, very softly tinted neutral surface to signal the shift. Do not insert a horizontal rule, divider, border, background band, card, panel, decorative element or transition copy between the sections. The Why TGCV block retains its approved alignment: left-aligned on desktop and centred on mobile, including its section label and three paragraphs. The four-concept section begins directly with its heading and then the four unchanged concept groupings. On both desktop and mobile, keep the four groupings on one shared softly tinted surface, distinct from the white/page background, with no individual card fills, borders, shadows, icons or internal separator lines. Desktop uses a balanced four-column grid; mobile uses one column with one grouping per row. Titles, descriptions and category labels within all four groupings remain left-aligned on mobile as well as desktop, even though the preceding Why TGCV block is centred on mobile. Distinguish the groupings through typography and comfortable vertical spacing only; avoid excessive vertical height. Preserve equal visual weight, conceptual order, approved wording and the existing Learn text-link CTA. This decision resolves the transition and interior-separator question; it changes presentation only and does not imply implementation.


### 27.16 Home four concepts → synthetic demonstrator — approved transition (2026-12-03)

The transition from **Four complementary concepts / Cuatro conceptos que se complementan** to the **New possibilities** synthetic-demonstrator block is open and editorial. Use generous but controlled vertical whitespace to mark the change from conceptual orientation to observing the experiment. Do not insert a horizontal rule, divider, border, background band, card, panel, decorative element or transition sentence. The shared softly tinted surface of the four-concept section ends with that section; it must not extend into or visually merge with the demonstrator's separate, subtly differentiated principal surface. The demonstrator begins with its existing heading and explanatory sentence in a contained upper area, followed by the approved wide before/after comparison as its visual focus. Preserve the equal visual weight of both states, the mobile vertical sequence and all requirements for schematic clarification, experimental fidelity, traceability and the distinction between accessibility, execution, outcomes and value. This decision changes presentation only; it does not change copy, imply implementation, establish experiment completion or authorise publication.

### v3.24 — 2026-12-03
- Approves the open, whitespace-led transition from the four-concept section to the Home synthetic demonstrator.
- Confirms that the four-concept shared tinted surface ends before the demonstrator's separate principal surface; no divider, decorative element or transition copy is added.
- Preserves the existing demonstrator heading, explanatory copy, wide before/after focus, equal state weighting, mobile composition and all experimental-fidelity/publication constraints.
- Synchronises Information Architecture v7.3, Content Blueprint v8.4 and Web Master Brief v4.0. No implementation or publication readiness is implied.


### v3.25 — 2026-12-03
- Approves the transition from the five **Descubre TGCV / Discover TGCV** invitations to the global footer: controlled whitespace only, no extra closing copy or decorative separator, then a subtly differentiated footer surface.
- Confirms the mobile footer's four-area vertical order and the compact rights line separated by a subtle divider.
- Preserves the existing desktop four-column composition, bilingual group labels, approved descriptor and all legal, licensing and contact-readiness publication gates.
- Synchronises with Information Architecture v7.3 and Content Blueprint v8.4. This is a design decision only; no implementation or publication readiness is implied.


### v3.26 — 2026-12-03
- Reconciles the synthetic-demonstrator desktop direction with the approved simultaneous Before/After comparison: no essential progressive reveal, hidden toggle or animation dependency; the predefined intervention remains visible.
- Aligns active references to Home Copy v2.15 and corrects the current status/parent-version statement.
- Corrects the overall acceptance criterion for the four concepts: shared softly tinted surface with equal-weight editorial groupings, not individual cards.
- Records the approved responsive transitions from the synthetic demonstrator to opportunity areas and from opportunity areas to **Descubre TGCV / Discover TGCV**, without additional transition copy or decoration.
- Updates the implementation-readiness next step; no implementation, experiment completion or publication readiness is implied.


### v3.27 — 2026-12-03
- Corrects the remaining active Hero design note to reference Home Copy v2.15; historical changelog entries retain their original version references.
- No visitor-facing copy or design decision is changed.

### v3.28 — 2026-12-03
- Replaces AstroWind-based discovery pages with an Astro project generated from the smallest starter option supported by the selected CLI release and reusable TGCV components.
- Retains Starlight for long-form content within the same Astro project and one shared TGCV design system.
- Clarifies that AstroWind is an optional external reference for individual components/patterns only, not a selected template or runtime dependency.
- Requires verification of the current Astro CLI starter options, Node.js requirements and Astro–Starlight compatibility before implementation. The approved visitor experience and copy are unchanged; no implementation is implied.

### v3.29 — 2026-12-03
- Records the selected official `minimal` Astro starter and pinned generator `create-astro@5.3.3`.
- Records `astro@7.4.14`, `@astrojs/starlight@0.43.2` and local Node.js v22.23.5 meeting the generator minimum.
- Requires review of the no-install/no-git scaffolding command and target directory before project creation in the existing worktree.
- Package-level compatibility is not an integration/build test; no implementation is implied.

### v3.30 — 2026-12-03
- Updates parent-document references to Information Architecture v7.6 and Content Blueprint v8.7.
- Records the implementation-status distinction: the minimal Astro scaffold exists in `web/` and Starlight is declared in the local Astro configuration, but dependencies, content collection configuration, integration and build remain unverified.
- No Home copy, composition, responsive behaviour or visitor-experience requirement changes; this version update records implementation context only.

### v3.31 — 2026-12-03
- Updates parent-document references to Information Architecture v7.7 and Content Blueprint v8.8.
- Records that the pinned Astro/Starlight dependencies are installed, the Starlight content collection is configured and the production build succeeds.
- Clarifies that the build still contains only starter routes; approved Home implementation, visitor-facing pages, shared design-system components and publication readiness remain unverified.
- No Home copy, composition, responsive behaviour or visitor-experience requirement changes.


### 27.17 Dirección estética y aplicación inicial en Home (2026-12-03)

Home adopta la dirección editorial técnico-contemporánea compartida por el sitio: composición ligera y abierta, retícula clara, alineaciones precisas, espacios en blanco generosos y jerarquía tipográfica legible. Debe comunicar rigor, exploración y construcción, sin recurrir a códigos visuales genéricos de consultoría, startup, IA o academia tradicional.

**Paleta inicial aplicada a las decisiones ya aprobadas**
- **TG — azul petróleo `#176B78`:** color de identidad TG y de la frase “Abre nuevas posibilidades.” en el Hero.
- **CV — terracota `#9C542F`:** color de identidad CV y de la frase “Construye valor.” en el Hero.
- **Fondo principal `#F7F7F4`**, **texto principal `#242B31`**, **superficie secundaria `#E9ECE9`** y **texto secundario `#667078`**.
- Las dos frases del Hero conservan idéntica escala y peso. La asignación TG/CV se mantiene en inglés.

La tipografía inicial es **IBM Plex Sans**, prevista como familia única para titulares, cuerpo, navegación e interfaz. La escala y los pesos concretos no se consideran cerrados.

Esta paleta debe convivir con las composiciones Home ya aprobadas, no sustituirlas: los cuatro conceptos mantienen su superficie neutra compartida y sin tarjetas individuales; el demostrador conserva su superficie propia, discretamente diferenciada; las áreas de oportunidad mantienen su tratamiento editorial; las invitaciones de destino y las llamadas a la acción siguen siendo enlaces de texto, nunca botones.

**Evitar en Home:** gradientes neón, estética genérica de IA/startup o consultoría, exceso de tarjetas/paneles, iconos decorativos, sombras fuertes, bordes superfluos y gráficos abstractos que puedan confundirse con resultados experimentales. El color no debe ser el único portador de significado.

**Pendiente antes de implementar:** comprobar contraste y legibilidad de cada combinación, comportamiento de enlaces y estados, jerarquía tipográfica, adaptación móvil y consistencia con Starlight. Esta especificación no implica que la paleta esté implementada ni que Home esté construida.

### v3.32 — 2026-12-03
- Incorpora la dirección estética editorial técnico-contemporánea y su aplicación a la composición Home ya aprobada.
- Registra los seis colores iniciales, la correspondencia TG/CV del Hero y IBM Plex Sans como familia tipográfica inicial.
- Preserva las decisiones previas de superficies, demostrador, áreas de oportunidad y enlaces de texto; no reabre ni sustituye la composición aprobada.
- Sincroniza Information Architecture v7.8, Content Blueprint v8.9 y Web Master Brief v4.8. No implica implementación.


## 27.18 Home: recursos visuales y adaptación responsive (2026-12-03)

El boceto visual aprobado como referencia confirma que Home debe combinar contenido editorial con recursos gráficos selectivos. Su objetivo es evitar una página visualmente monótona sin desplazar el protagonismo del mensaje, la explicación conceptual y el demostrador sintético ya especificados.

**Criterios**
- **Ilustraciones conceptuales:** utilizar ilustraciones explicativas cuando ayuden a comprender sistemas, relaciones o posibilidades de transformación. Deben ser conceptualmente fieles y no confundirse con evidencia o resultados.
- **Iconografía selectiva:** emplear iconos lineales y discretos solo para orientar o reforzar una idea. No añadir iconos decorativos ni introducirlos en agrupaciones cuya especificación aprobada los excluye.
- **Composición editorial:** alternar texto, diagramas, ilustraciones y espacios en blanco con una jerarquía clara. Mantener el contenido como protagonista y respetar las superficies, transiciones, alineaciones y CTAs ya aprobados.
- **Adaptación real a móvil:** diseñar la versión móvil como una composición propia, apilando y reordenando los elementos según su función y conservando legibilidad y jerarquía. No reducir simplemente la composición de escritorio.

**Construcción prevista**
Home se implementará con componentes reutilizables de Astro. Los recursos gráficos deberán optimizarse, tener alternativas textuales cuando transmitan información y adaptarse a las dimensiones y al orden de lectura de cada pantalla. La versión móvil se verificará con el contenido real, no solo con un wireframe reducido. El lenguaje visual deberá ser compatible con Starlight y con el sistema compartido de TGCV.

**Precauciones y alcance**
El boceto no sustituye Home Experience ni Home Copy y no autoriza a inventar secciones, textos, botones, imágenes o iconos que contradigan las decisiones previas. En particular, se mantienen las reglas de CTA como enlaces de texto, las composiciones de los cuatro conceptos y del demostrador, y las decisiones específicas de alineación y superficies. Las ilustraciones no deben parecer resultados científicos; los iconos no deben ser ornamentales; el diseño no debe perjudicar accesibilidad, rendimiento o legibilidad. Esta especificación no afirma que los recursos o componentes estén implementados.

### v3.33 — 2026-12-03
- Incorpora los cuatro criterios visuales aprobados para Home y su construcción progresiva con componentes Astro.
- Define el boceto como referencia de dirección, subordinada a Home Experience y Home Copy y a las decisiones de composición ya aprobadas.
- Añade precauciones para evitar contenido inventado, iconografía decorativa, falsa apariencia de evidencia y pérdida de accesibilidad o legibilidad.
- Sincroniza Information Architecture v8.1, Content Blueprint v9.2 y Web Master Brief v4.9. No implica implementación.


## 27.19 Hero: dos CTA en forma de botón (2026-12-03)

El Hero incluye dos acciones complementarias, presentadas como botones y no como enlaces de texto:

1. **Explora el programa** / **Explore the programme** — CTA principal, dirige a Explora / Explore.
2. **Prueba el demostrador** / **Try the demonstrator** — CTA secundario, dirige a la página Experimenta / Experiment del Demostrador Integrado TGCV.

La pareja de botones debe mantener una jerarquía clara: el CTA principal recibe el énfasis visual; el secundario conserva suficiente contraste y reconocimiento sin competir con él. Se aplicarán la paleta y tipografía aprobadas, con estados hover/focus/active, foco visible, contraste suficiente y áreas de interacción cómodas. En móvil los botones se apilan o adaptan al espacio sin perder orden ni legibilidad.

**Regla de alcance y compatibilidad con decisiones anteriores:** esta excepción reemplaza la indicación previa de CTA exclusivamente textuales únicamente para los dos controles del Hero. El CTA de la sección de conceptos y las cinco invitaciones de destino continúan siendo enlaces de texto. No añadir botones a otras secciones. No modificar copy, jerarquía, transiciones ni superficies ya aprobadas.

Los destinos se conectarán a las páginas/secciones correspondientes cuando se implementen; no se fijan rutas no verificadas en esta especificación. La pareja de CTA se incorporará también a la composición inglesa con etiquetas equivalentes.

### v3.34 — 2026-12-03
- Añade dos botones al Hero: «Explora el programa» (principal) y «Prueba el demostrador» (secundario), con equivalentes ingleses.
- Precisa jerarquía, accesibilidad y adaptación móvil.
- Mantiene como enlaces de texto todos los demás CTA de Home y no modifica el copy restante.
- Sincroniza Information Architecture v8.0, Content Blueprint v9.1 y Web Master Brief v5.0. No implica implementación.


## 27.20 Home: subrayado de pregunta y separadores entre conceptos (2026-12-03)

Se aprueban dos detalles del boceto como recursos editoriales discretos:

1. **Segunda pregunta del Hero / bloque introductorio:** colocar una línea horizontal corta y fina inmediatamente debajo de «¿Qué nuevas opciones aparecen cuando un sistema puede hacer algo que antes no estaba a su alcance?». La línea subraya la pregunta y crea una pausa visual antes del contenido siguiente; no debe parecer una regla pesada ni un adorno independiente.
2. **Cuatro conceptos:** colocar líneas verticales cortas y finas entre los conceptos cuando se dispongan en columnas paralelas. Deben separar visualmente sin encerrar cada concepto ni transformarlo en tarjeta.

**Responsive:** cuando los conceptos se apilen en móvil, retirar los separadores verticales y utilizar espacio y jerarquía tipográfica para mantener la distinción. No introducir separadores alternativos automáticamente.

**Alcance y precedencia:** esta decisión concreta y sustituye, solo para estos cuatro conceptos, la indicación anterior de no añadir líneas internas entre agrupaciones. No autoriza líneas o separadores en otras transiciones o secciones. Se mantienen copy, orden, superficies, jerarquía, CTAs y demás decisiones aprobadas. El trazo debe ser fino, corto y visualmente secundario, con contraste suficiente y sin depender exclusivamente del color. Especificación, no implementación.

### v3.35 — 2026-12-03
- Añade una línea editorial fina bajo la segunda pregunta de Home y separadores verticales cortos entre conceptos en disposición de columnas.
- Hace explícita la excepción a la regla previa sin extender los separadores a otras secciones.
- Define el tratamiento móvil sin líneas verticales cuando los conceptos se apilan; no implica implementación ni cambios de copy.


## 27.21 Hero — identidad tipográfica TGCV y descriptor (2026-12-03)

Se aprueba una composición de identidad tipográfica para el Hero, sencilla y coherente con el sistema visual inicial de la web:

- **Wordmark:** `TGCV` como una única secuencia tipográfica, sin espacio entre `TG` y `CV`. `TG` utiliza el azul petróleo asignado a TG (`#176B78`) y `CV` el terracota asignado a CV (`#9C542F`). Ambos segmentos deben compartir familia tipográfica, escala y peso, y leerse como una sola palabra.
- **Tipografía:** IBM Plex Sans, la misma familia tipográfica prevista para el sitio.
- **Separador:** una línea vertical fina y discreta a continuación del wordmark.
- **Descriptor en dos líneas:** a la derecha del separador, el nombre completo se distribuye como **«Transformaciones Generativas»** / **«y Construcción de Valor»**. En inglés: **“Generative Transformations”** / **“and Value Construction”**.
- **Alineación y estilo:** el bloque de dos líneas se alinea verticalmente con el centro del wordmark. Se utiliza IBM Plex Sans en peso regular o medio, tamaño menor que el wordmark y color grafito discreto; debe leerse con comodidad sin competir con la identidad TGCV.
- **Composición responsive:** en escritorio, wordmark, separador y descriptor de dos líneas se disponen en un mismo bloque horizontal. En móvil, se centra el conjunto y se ajustan escala y separación sin reducir excesivamente el descriptor; se conserva la relación horizontal siempre que la legibilidad lo permita y solo se refluye el bloque completo si el ancho disponible lo exige.

Esta composición sustituye la indicación anterior de utilizar el logotipo como identificador único sin descriptor a su derecha. El nombre desarrollado forma parte del bloque de identidad y no constituye un eslogan, una cuarta frase del Hero ni copy promocional adicional. Se mantienen sin cambios la pregunta, el titular, el texto explicativo, los CTA, sus jerarquías y el resto de la composición aprobada. Es una decisión de diseño, no una afirmación de implementación.

### v3.36 — 2026-12-03
- Aprueba el wordmark continuo TGCV en dos colores, IBM Plex Sans, separador vertical fino y descriptor completo a su derecha.
- Sustituye la regla anterior del Hero que excluía el descriptor junto al logotipo.
- Define el comportamiento responsive sin imponer una reducción tipográfica que perjudique la legibilidad.
- No modifica el copy ni la arquitectura de Home y no implica implementación.

### v3.37 — 2026-12-03
- Precisa que el descriptor de identidad del Hero se presenta en dos líneas, tanto en español como en inglés.
- Establece su alineación vertical centrada respecto al wordmark, con tipografía de peso regular/medio, menor escala y color grafito discreto.
- Mantiene la composición horizontal del bloque en escritorio y prioriza la legibilidad en móvil sin reducir excesivamente el descriptor.
- No modifica el copy del Hero, sus CTA ni el resto de la composición; no implica implementación.

## 27.22 Home — implementación en dos fases de la experiencia de nuevas posibilidades (2026-12-03)

Se aprueba una implementación en dos fases de la sección de nuevas posibilidades de Home, sin bloquear el desarrollo web por la calibración de C10-S Direct ZT.

- **Fase 1 — estructura editorial y visual local:** implementar el copy vigente, la segunda pregunta y su subrayado editorial aprobado, el componente Astro modular, las superficies y la composición responsive prevista para la comparación antes/después y la intervención. Separar presentación de datos y lógica experimental. Durante el desarrollo local se permite una maqueta estructural claramente identificada como provisional, sin inventar estados, transformaciones, valores, resultados ni controles que aparenten funcionar. La maqueta no es un activo experimental ni una versión publicable del demostrador.
- **Fase 2 — integración experimental:** incorporar únicamente estados, intervención, diferencias de accesibilidad y explicaciones sustentados por el experimento completado y revisado, con trazabilidad y verificación de fidelidad. La calibración técnica por sí sola no acredita resultados causales. Mantener el objetivo de que el visitante comprenda y experimente la idea central, sin confundir accesibilidad, ejecución, resultados favorables y construcción de valor. El formato definitivo y la interacción quedan sujetos a revisión.
- **Publicación:** mientras no exista un activo revisado, mantener una alternativa textual concisa o excluir la experiencia visual provisional, sin controles ficticios ni promesas de disponibilidad. Continuar entretanto con las demás secciones de Home.

Se conservan el copy, la jerarquía, las decisiones responsive y los requisitos de evidencia y publicación existentes. Esta decisión no autoriza ejecución científica ni modifica estados de evidencia.

Sincronización: Home Experience v3.38 y Web Master Brief v5.4.

### v3.38 — 2026-12-03
- Aprueba el desarrollo local de la estructura visual y editorial antes de completar C10-S Direct ZT.
- Difiere la integración experimental y su publicación hasta disponer de evidencia revisada y trazable.
- Mantiene las decisiones de diseño y los límites científicos existentes.

## 27.23 Cabecera de navegación general (2026-12-03)

Cabecera global compartida por páginas de descubrimiento y contenidos Astro/Starlight. En escritorio, identidad compacta con wordmark continuo TGCV bicolor IBM Plex Sans, separador vertical fino y nombre completo en dos líneas; navegación Explora / Investiga / Aprende / Experimenta / Conecta y selector ES / EN. Aprende conserva su destino principal y un control desplegable independiente, accesible mediante teclado y pulsación (no solo hover), con Fundamentos, Cursos y guías y Lecturas. En móvil se prioriza visualmente el wordmark, manteniendo el nombre completo accesible, selector de idioma y control de menú accesible. Cabecera inicialmente no fija, ligera, sin sombras, CTA promocionales ni decoración. Mantener la identidad completa del Hero hasta revisar la posible redundancia en la composición integral. Los destinos y el cambio efectivo de idioma quedan pendientes de implementación; no simular su funcionamiento ni inventar rutas. Validar adaptación responsive, foco, teclado y legibilidad antes de publicación. Para las llamadas a la acción se conserva el infinitivo y para los nombres de navegación e invitaciones editoriales el imperativo. No modifica copy, arquitectura de destinos ni requisitos de publicación.

Sincronización: Web Master Brief v5.5, Information Architecture v8.2 y Home Experience v3.39.

### v3.39 — 2026-12-03
- Aprueba composición, comportamiento responsive y accesibilidad de la cabecera global; conserva identidad del Hero hasta revisión integral.

## 27.24 Identidad única en cabecera y corrección responsive (2026-12-03)

Decisión aprobada tras revisar la implementación inicial en escritorio y móvil. Sustituye las instrucciones anteriores de mantener la identidad completa en el Hero y priorizar únicamente el wordmark visible en la cabecera móvil. La cabecera global presenta en ambos formatos el monograma L1 refinado (DEC-WEB-ID-002), separador vertical fino y nombre completo en dos líneas (ES/EN según idioma). En móvil se adapta la composición y, si el ancho lo requiere, se redistribuyen los controles de idioma y menú sin sacrificar la legibilidad del nombre. El Hero elimina íntegramente su bloque de identidad en ambos formatos y comienza directamente con la pregunta aprobada; conserva titular, descripción, CTA y alineaciones. El footer mantiene su composición. En móvil, el desplegable de Aprende muestra sus tres opciones debajo de la entrada principal, con sangría discreta, no lateralmente; se mantiene el comportamiento de escritorio y la accesibilidad. Los ajustes generales de espaciado se revisarán después de estas correcciones. No modifica rutas, copy ni requisitos de publicación.

Sincronización: Web Master Brief v5.6, Information Architecture v8.3 y Home Experience v3.40.

### v3.40 — 2026-12-03
- Elimina la duplicación de identidad del Hero, completa la cabecera móvil y corrige la disposición del submenú móvil.

## 27.25 Refinamiento inicial de cabecera y Hero (2026-12-03)

Tras la revisión visual se aprueba acercar el indicador desplegable móvil a Aprende y favorecer una cabecera móvil de una fila cuando la identidad completa sea legible, permitiendo dos filas cuando sea necesario. Reducir el espacio anterior a la pregunta del Hero, equilibrar su salto de línea evitando palabras aisladas, acercar el titular a la pregunta, moderar las separaciones entre titular, descripción y CTA y reducir el espacio hasta ¿Por qué TGCV?. Procurar que ambos CTA sean visibles en una primera pantalla de escritorio habitual sin imponer una altura fija ni sacrificar legibilidad. Mantener por ahora escala y colores del titular, copy y alineaciones aprobadas. Las dimensiones CSS concretas son provisionales hasta revisión visual responsive. No modifica otras secciones ni condiciones de publicación.

### v3.41 — 2026-12-03
- Aprueba refinamiento de espaciado y cabecera móvil sin alterar la jerarquía de contenido.

## 27.26 Refinamiento de ¿Por qué TGCV? (2026-12-03)

Decisión aprobada: reducir el espacio superior para dar continuidad al Hero; equilibrar el texto destacado en dos líneas en escritorio cuando el ancho lo permita, evitando palabras aisladas y moderando su tamaño si es necesario; oscurecer ligeramente los párrafos secundarios, con revisión transversal posterior del contraste. Conservar íntegramente el copy y la jerarquía editorial (encabezado discreto, afirmación destacada, dos párrafos explicativos), alineación izquierda en escritorio y centrada en móvil. Las dimensiones y el contraste concretos se validarán en navegador. Se prevé una ilustración conceptual a la derecha del texto en escritorio, pendiente de creación y aprobación posterior por el usuario; adaptar su composición en móvil y preservar la legibilidad, sin representar resultados experimentales ni añadirla todavía. No modifica requisitos de publicación.

### v3.42 — 2026-12-03
- Registra criterios de refinamiento de ¿Por qué TGCV? y la ilustración conceptual pendiente.

## 27.27 Ilustración aprobada de ¿Por qué TGCV? (2026-12-03)

Tras revisión visual en escritorio y móvil se aprueba la ilustración conceptual integrada en WhyTGCV.astro, recurso local web/public/images/tgcv-why-illustration.webp, WebP optimizado. Composición de dos columnas aproximadamente 58/42 (texto/imagen), imagen centrada verticalmente a la derecha; en móvil texto centrado e imagen debajo. Sin marcos, bordes ni sombras adicionales; mantener texto alternativo y adaptación responsive. El estilo isométrico minimalista constituye una referencia selectiva para futuras ilustraciones, no una obligación general. La imagen no representa resultados experimentales ni garantiza valor. Se acepta la afirmación destacada en tres líneas en el escritorio revisado, sustituyendo el objetivo anterior de dos líneas; evitar palabras aisladas en el primer párrafo explicativo mediante ajuste de presentación, sin modificar copy ni reducir la ilustración. Se mantienen pendientes revisión transversal de contraste, tablet, accesibilidad y condiciones de publicación. La aprobación visual no implica que los archivos locales de implementación estén ya incorporados al repositorio remoto.

### v3.43 — 2026-12-03
- Consolida ilustración conceptual y composición responsive aprobadas de ¿Por qué TGCV?.

## 27.28 Iconografía de los cuatro conceptos (2026-12-03)

Dirección gráfica aprobada: cuatro iconos SVG vectoriales reutilizables, transparentes, de trazo uniforme y geometría común, basados en los bocetos aprobados: red de elementos y contexto (Pensamiento sistémico), módulos isométricos integrados (Ingeniería de sistemas), ramificación hacia nuevas posibilidades (Inteligencia transformacional), alternativas convergentes hacia una construcción (Construcción de valor). Azul petróleo #176B78 y acentos terracota #9C542F en los dos últimos motivos; no depender del color para transmitir significado. Icono encima del nombre, igual peso visual, cuatro columnas y separadores verticales cortos en escritorio, composición vertical alineada a la izquierda sin separadores en móvil. Mantener superficie compartida, sin tarjetas ni fondos individuales, categorías y copy aprobados, enlace final textual. Aplicar gris #59636B a descripciones, pendiente de consolidación transversal. Iconos redundantes con títulos, ocultos a tecnologías de asistencia. Dimensiones concretas y composición final pendientes de validación visual y responsive. No representan evidencia experimental ni garantizan valor.

### v3.44 — 2026-12-03
- Registra dirección iconográfica aprobada y criterios de integración de los cuatro conceptos.

## 27.29 Composición aprobada de los cuatro conceptos (2026-12-03)

Tras compilación local satisfactoria y revisión de capturas de escritorio y móvil, el usuario aprueba la composición implementada en Concepts.astro sin cambios adicionales. Se mantienen los cuatro SVG de public/icons/ (systems-thinking.svg, systems-engineering.svg, transformational-intelligence.svg y value-construction.svg), viewBox 100 × 80, trazo 2, ancho de presentación 4rem y altura automática, encima de cada título con margen inferior space-4. Separadores cortos de 3rem a la altura de los títulos en escritorio, dos columnas en tablet y una en móvil sin separadores; alineación izquierda, superficie compartida, categorías y copy intactos, descripciones #59636B con text-wrap: pretty y enlace final textual. Iconos redundantes con títulos (alt vacío y aria-hidden). No igualar artificialmente las longitudes de las descripciones ni añadir decoración. Esta aprobación cierra el refinamiento visual de la sección en las dimensiones revisadas; quedan pendientes revisión transversal de contraste, accesibilidad y tablet, y condiciones de publicación. La implementación permanece local y no se presume incorporada al repositorio remoto.

### v3.45 — 2026-12-03
- Consolida composición e iconografía aprobadas de los cuatro conceptos tras revisión visual.

## 27.30 Dirección visual aprobada y refinamiento experimental diferido (2026-12-04)

Tras revisión de capturas de escritorio, el usuario aprueba mantener la maqueta estructural local de ¿Qué nuevas posibilidades pueden abrirse? sin refinamiento adicional por ahora. Conservar título e introducción alineados a la izquierda en escritorio, superficie diferenciada, representaciones comparables de igual peso visual, intervención intermedia con flecha discreta azul petróleo y segunda pregunta centrada con línea horizontal corta. El demostrador será protagonista gráfico, sin iconografía ni ilustración decorativa adicional. Mantener adaptación móvil prevista. No cerrar dimensiones de paneles, representación de intervención, interacción ni conclusión hasta disponer del experimento C10-S Direct ZT completado y revisado. El texto provisional bajo la segunda pregunta no queda aprobado como copy definitivo: deberá conectar constructivamente la experiencia con oportunidades de construcción de valor, preservando la distinción entre accesibilidad, ejecución, resultados favorables y valor, sin sobreafirmaciones. No introducir datos, controles o resultados ficticios. La maqueta sigue siendo de desarrollo, no publicable; se mantienen las condiciones de integración y publicación previamente establecidas. No se autoriza ejecución científica. Continuar el refinamiento de las restantes secciones de Home, comenzando por Ámbitos para descubrir oportunidades, sin esperar al experimento. La dirección visual está aprobada, no la implementación experimental definitiva.

### v3.46 — 2026-12-04
- Registra aprobación de dirección visual del demostrador y aplazamiento de su refinamiento definitivo sin bloquear el resto de Home.

## 27.31 Refinamiento de Ámbitos para descubrir oportunidades (2026-12-04)

El usuario aprueba conservar la composición editorial 3+2 centrada en escritorio, alineación izquierda, fondo general claro, ausencia de tarjetas individuales, nota final de menor protagonismo y copy íntegro. Aplicar gris #59636B a introducción, descripciones y nota, y mejorar distribución tipográfica evitando últimas líneas excesivamente cortas sin modificar contenido. Probar líneas horizontales cortas en azul petróleo encima de cada ámbito en escritorio, manteniendo líneas grises completas y discretas en móvil. Longitud, grosor y espaciado pendientes de validación visual. No añadir iconos ni ilustraciones: preservar variedad editorial respecto a las secciones precedentes. No presentar ámbitos como aplicaciones validadas. Mantener revisión transversal de accesibilidad, contraste y tablet pendiente.

### v3.47 — 2026-12-04
- Registra criterios aprobados de refinamiento de Ámbitos para descubrir oportunidades, pendientes de comprobación visual.

## 27.32 Cierre del refinamiento visual de Ámbitos para descubrir oportunidades (2026-12-04)

Tras revisar capturas de escritorio y móvil, el usuario aprueba el resultado final del refinamiento local. Consolidar composición 3+2 centrada en escritorio y una columna en móvil, alineación izquierda, fondo general claro, copy íntegro y ausencia de tarjetas, iconos e ilustraciones. Líneas superiores azul petróleo de 2.5rem de ancho y 2px de grosor en escritorio; conservar separadores grises completos en móvil. Introducción, descripciones y nota en #59636B con text-wrap: pretty; introducción y nota con max-width: 52rem; descripciones width: 100% y max-width: none. Títulos con min-height: 2.6em en el breakpoint min-width: 48.01rem para alinear las descripciones por fila, sin imponer esa altura en móvil. Se descarta text-wrap: balance en esta sección por estrechar visualmente los bloques. Nota final discreta. No modificar copy para forzar saltos de línea ni presentar ámbitos como aplicaciones validadas. Refinamiento cerrado en las dimensiones revisadas; quedan pendientes revisión transversal de accesibilidad, contraste y tablet, y condiciones de publicación. La implementación sigue local; no se presume incorporada al repositorio remoto. Continuar con Descubre TGCV.

### v3.48 — 2026-12-04
- Consolida el diseño final aprobado de Ámbitos para descubrir oportunidades tras revisión de escritorio y móvil.

## 27.33 Refinamiento de Descubre TGCV (2026-12-04)

Tras revisar capturas de escritorio y móvil, el usuario aprueba conservar la composición editorial 3+2 en escritorio y una columna en móvil, alineación izquierda, fondo general claro, títulos en grafito, tamaños y pesos tipográficos, distribución de textos, separación entre bloques y enlaces textuales subrayados en azul petróleo. Aplicar #59636B a las descripciones y reducir ligeramente el espacio entre descripción y enlace, especialmente en móvil, conservando el área interactiva y la alineación por fila. No añadir tarjetas, botones, iconos, ilustraciones ni separadores. Mantener copy y destinos previstos sin cambios. Ajustes pendientes de comprobación visual local; revisión transversal de accesibilidad, contraste, tablet y destinos reales pendiente.

### v3.49 — 2026-12-04
- Registra los dos ajustes aprobados para el refinamiento de Descubre TGCV.

## 27.34 Cierre del refinamiento visual de Descubre TGCV (2026-12-04)

Tras revisar las capturas locales de escritorio y móvil, el usuario aprueba el resultado de los dos ajustes: descripciones en #59636B y margen inferior de 0.5rem (var(--space-2)), conservando el área interactiva de los enlaces. Se mantiene la composición editorial 3+2 en escritorio y una columna en móvil, alineación izquierda, fondo general claro, títulos en grafito, enlaces textuales subrayados en azul petróleo, copy íntegro y separación entre bloques. Sin tarjetas, botones, iconos, ilustraciones ni separadores adicionales. Se aprueba la transición visual al footer mediante cambio de fondo. Refinamiento cerrado en las dimensiones revisadas; quedan pendientes revisión transversal de accesibilidad, contraste, tablet y destinos reales de enlaces, así como condiciones de publicación. La implementación sigue local y no se presume incorporada al repositorio remoto. Continuar con el footer; permanece aplazada la integración experimental del demostrador.

### v3.50 — 2026-12-04
- Consolida la aprobación visual de Descubre TGCV en escritorio y móvil.

## 27.35 Refinamiento del footer y previsión de canales sociales (2026-12-04)

El usuario aprueba conservar las cuatro áreas, identidad bicolor, fondo gris claro, columna de identidad más ancha en escritorio, apilado móvil, línea inferior y copyright. Aplicar #59636B a descripción, enlaces y copyright; reducir ligeramente el espaciado vertical móvil sin reducir áreas interactivas; mantener enlaces sin subrayado permanente, con subrayado en hover y foco. Contacto permanece integrado en Conecta, sin enlace independiente en footer. Preparar componente reutilizable SocialLinks.astro bajo la descripción de TGCV, con iconos monocromáticos discretos y nombres accesibles para enlaces reales. En desarrollo mostrar una previsualización no interactiva de LinkedIn, GitHub y YouTube, únicamente como ejemplos de composición, sin adoptar plataformas definitivamente. En producción mostrar exclusivamente canales oficiales activos con URL configurada; sin canales configurados no renderizar iconos ni reservar espacio. No publicar enlaces vacíos ni inventar direcciones. Validar composición escritorio y móvil; quedan pendientes revisión transversal de accesibilidad, contraste, tablet y condiciones de publicación. Implementación local pendiente de comprobación.

### v3.51 — 2026-12-04
- Registra refinamiento aprobado del footer y previsualización local de futuros canales sociales.

## 27.36 Cierre visual del footer y revisión transversal de Home (2026-12-04)

Se acepta el resultado visual local del footer tras revisión de escritorio y móvil: cuatro áreas, identidad y fondo conservados, contraste #59636B, espaciado móvil reducido y previsualización social bajo la descripción con iconos de 20px y áreas de 44px. Compilación correcta y comprobación comunicada por el usuario de ausencia de la lista social provisional en dist/index.html. Canales definitivos, URLs, derechos de iconos y validación funcional de enlaces pendientes. Contacto integrado en Conecta. La implementación permanece local.

Tras revisar capturas completas de Home en escritorio y móvil, el usuario aprueba conservar dirección estética, composición global, jerarquía, secuencia narrativa, alternancia de fondos, ilustración e iconografía selectivas y estructura de secciones. Refinar conjuntamente y de forma localizada tres espacios: transición Hero a ¿Por qué TGCV? (reducción moderada), separación entre los cuatro conceptos y enlace a Aprende (reducción ligera), transición Ámbitos para descubrir oportunidades a Descubre TGCV (reducción ligera). Mantener separación suficiente y adaptación responsive, sin cambiar tokens globales, copy, estructura, orden ni añadir decoración. Dimensiones CSS concretas pendientes de inspección y validación visual. No reabrir el demostrador hasta integración experimental revisada. Continuar después con revisión de tablet, accesibilidad, contraste, semántica y validación técnica. No implica preparación para publicación.

### v3.52 — 2026-12-04
- Consolida revisión visual del footer y registra ajustes transversales de ritmo aprobados.

## 27.37 Revisión de ritmo y adaptación a tablet (2026-12-04)

Revisión visual global satisfactoria tras ajustes localizados de ritmo en Hero, Conceptos y transición Ámbitos–Descubre TGCV. El usuario confirma que la ilustración de ¿Por qué TGCV? aparece durante navegación móvil normal. Captura de 1024 × 768 satisfactoria visualmente. A 768 × 1024 se propone y aprueba probar dos columnas en Conceptos, Ámbitos, Descubre TGCV y Footer hasta el umbral de 640 px inclusive para composición de una columna; por encima de 640 px y hasta 1024 px mantener distribución tablet (2+2, 2+2+1, 2+2+1 y 2+2 respectivamente). Conservar otros puntos de transición, espaciado general, copy, identidad y orden. Umbral provisional sujeto a comprobación de legibilidad y desbordamientos, incluidos tamaños próximos al límite. Implementación local pendiente de validación; accesibilidad, enlaces, publicación e integración experimental pendientes.

### v3.53 — 2026-12-04
- Registra revisión global de ritmo y ajuste responsive provisional aprobado.

## 27.38 Cierre de revisión visual responsive (2026-12-04)

El usuario aprueba consolidar el umbral de 40rem (640 px con tamaño inicial habitual de 16 px) para Conceptos, Ámbitos, Descubre TGCV y Footer. Capturas completas revisadas a 1280 × 800, 1024 × 768 (antes del ajuste), 768 × 1024, 641 × 900, 640 × 900 y 390 × 844, además de escritorio completo. Distribución tablet de dos columnas hasta el límite inferior de 641 px observado; una columna a 640 px y por debajo. Se mantienen los demás puntos de transición. No se aprecian problemas de composición en las capturas; esto no certifica legibilidad, ausencia de desbordamientos ni accesibilidad. Implementación local. Continuar con revisión automatizada y manual de accesibilidad tomando WCAG 2.2 AA como referencia, sin declarar conformidad anticipada. Demostrador, destinos reales y condiciones de publicación pendientes.

### v3.54 — 2026-12-04
- Consolida aprobación visual responsive y cierre de revisión de composición.

## 27.39 Revisión automatizada de la Home (2026-12-04)

El usuario aprueba registrar el cierre de la revisión automatizada de la implementación local actual. Resultados comunicados de Lighthouse: 100/100 en rendimiento, accesibilidad, buenas prácticas y SEO, tanto en escritorio como en la última prueba móvil. Correcciones realizadas: región semántica main, metadescripción y nombre accesible de la identidad TGCV. Se posponen optimizaciones menores de imágenes y CSS. No se declara conformidad WCAG 2.2 AA: quedan comprobaciones manuales de teclado, foco, menús, contraste, ampliación y reflujo. Los destinos definitivos, demostrador y condiciones de publicación quedan pendientes de validación. No se requieren cambios estéticos adicionales por esta revisión.

### v3.55 — 2026-12-04
- Registra resultados comunicados de Lighthouse y alcance limitado del cierre automatizado; mantiene revisión manual pendiente.

## 27.40 Cierre de la primera revisión manual de accesibilidad (2026-12-04)

Resultados comunicados por el usuario sobre la implementación local: navegación por teclado de controles disponibles, foco visible, apertura y cierre de Aprende en escritorio mediante Enter, Escape y clic exterior; menú móvil mediante Tab, Enter y Escape con recuperación del foco; ampliación al 200 %, reflujo a 320 px sin pérdida de contenido ni funcionalidad (cabecera en dos filas aceptable), interacción táctil emulada a 390 px y estados visuales normal, hover, foco y activación satisfactorios. Las opciones de Aprende son spans sin href y los enlaces provisionales de secciones apuntan a /; no se valida navegación a destinos reales. No se crean enlaces ficticios adicionales ni focos artificiales.

Se registra también la corrección aprobada e implementada localmente del token global de texto secundario de #667078 a #59636B: contraste calculado sobre fondo principal #F7F7F4 de 5,72:1 y sobre superficie #E9ECE9 de 5,16:1, frente a 4,25:1 del anterior sobre esta última. La identidad usa su texto visible como nombre accesible, manteniendo oculto únicamente el separador decorativo. En el informe móvil final el audit label-content-name-mismatch no resulta aplicable; la prueba de escritorio precede a esta última corrección.

Cierre limitado a las comprobaciones realizadas; no equivale a conformidad WCAG 2.2 AA. Pendientes: destinos reales y recorrido completo de navegación, lector de pantalla, pruebas táctiles físicas, revisión final de contraste y tamaños de objetivos en todos los estados y componentes definitivos, integración accesible del demostrador y validación previa a publicación. No se requieren cambios adicionales por las comprobaciones manuales comunicadas. Implementación local aún pendiente de consolidación en GitHub.

### v3.56 — 2026-12-04
- Registra cierre acotado de revisión manual, corrección de contraste y pendientes de publicación.

## 27.41 Consolidación de la implementación inicial de Home (2026-12-04)

El usuario autoriza y confirma el push del commit ec78d8089 (feat(web): implement responsive TGCV Home and accessibility refinements) a strategy/tgcv-web-master, tras rebase sin conflictos sobre las actualizaciones documentales. Se consolidan 21 archivos de implementación, componentes Astro, estilos, recursos gráficos y dependencia tipográfica. Compilación local posterior al rebase satisfactoria: dos páginas estáticas, 14,44 s, índice Pagefind generado. Advertencias no bloqueantes: colecciones docs/i18n vacías y sitemap pendiente de site. Estado limpio y sincronizado en el momento del push. No se modifica main.

Cierre de la fase inicial de implementación, revisión visual responsive y primera revisión de accesibilidad, con el alcance limitado registrado en los apartados anteriores. No equivale a autorización de publicación ni conformidad WCAG completa. Permanecen pendientes el demostrador definitivo, destinos reales, navegación completa, versión inglesa, contenidos de biblioteca, dominio, condiciones legales/contacto y validaciones finales. Las actualizaciones documentales posteriores al push deberán sincronizarse localmente antes de continuar.

### v3.57 — 2026-12-04
- Registra consolidación de la implementación inicial de Home en GitHub y compilación final comunicada por el usuario.


### Scientific evidence reconciliation — 2026-12-04

The bilingual [evidence brief](archive/2026-12-04/TGCV_WEB_EVIDENCE_ACCESSIBILITY_VALUE_v0.1.md) and evidence portfolio v0.3 record the bounded synthetic causal contribution to a specific value indicator, conditional on explicit identification assumptions. Empirical identification, predictive evaluation and generalisation remain open. Historical design decisions and their original chronology are preserved; the completed scientific experiment does not itself approve a visitor-facing demonstrator, implementation change or publication. This reconciliation supersedes earlier statements of wholly open causal status only, not approved design or copy.

## Bilingual implementation gate — 2026-12-06

DEC-SP1-BILINGUAL-001: preserve the consolidated Spanish Home and its approved design, including single header identity, two Hero buttons and secondary text #59636B. English Home has an editorial basis but is not yet implemented and accepted. Complete PT1.1.1 shared bilingual infrastructure, PT1.1.2 English Home using existing components and styles, and PT1.1.3 integrated validation of both languages, routes, language switching, desktop/tablet/mobile, accessibility and no Spanish regression before Explore. Reconcile English copy with current approved experience decisions; do not invent translations or destinations. Historical Spanish tests retain their limited scope; no new tests or publication are authorized.

### v3.59 — 2026-12-06
- Records approved development decisions without rewriting historical sections or authorizing implementation.

### CD1.5 — Current reference reconciliation (2026-12-06)

Historical references at CD1.5: Master Brief v5.25, Information Architecture v8.6, Content Blueprint v9.5, Home Experience v3.60 and Home Copy v2.17. Earlier version references in historical decisions retain their original meaning; this metadata reconciliation changes no visitor-facing copy, design decision or implementation. The branch in the header identifies the intended integration branch; this revision is prepared in `web/f0-documentation-consolidation` pending authorized CD1.6 integration.


## DEC-WEB-HERO-001 · 2026-12-13 — Imágenes representativas de Hero
Dirección aprueba una imagen representativa de la idea central en cada Hero de las seis páginas principales (Home, Explora, Investiga, Aprende, Experimenta, Conecta), como familia visual coherente, evocadora y sobria. Una imagen principal por Hero; diagramas interiores solo cuando aporten comprensión, iconografía limitada y funcional, espacio en blanco y jerarquía tipográfica. No usar decoración redundante ni imágenes como evidencia científica. Composición responsive, recursos optimizados, procedencia/licencia verificadas, texto alternativo según función, contraste y legibilidad; no incrustar copy en la imagen. Las metáforas de las restantes páginas son orientativas, no activos aprobados. Explora conserva paisaje montañoso con camino y prolongación gráfica de la trayectoria; Home incorpora imagen sin alterar copy, CTA, identidad ni secuencia editorial. Selección y producción de activos pendientes; no implica integración, despliegue, reapertura de PT1.1 ni nuevo WP.

Referencias vigentes para esta decisión: Master Brief v5.27, IA v8.7, Content Blueprint v9.6, Home Experience v3.62, Home Copy sin cambios y Explore Experience/Copy v2.0. Las referencias históricas conservan su sentido.

## DEC-WEB-DESIGN-002 · 2026-12-14 — Estándar visual transversal aprobado

Dirección adopta Home v3 (`TGCV-Home-boceto-v3.html`) como referencia visual definitiva y Home y Explora conjuntamente como estándar de look & feel de TGCV Web, aplicable a todas sus páginas con adaptación a su función, incluidas las familias de navegación y contenidos. No es una plantilla rígida. Complementa DEC-WEB-HERO-001 y DEC-WEB-ID-002; prevalece sobre orientaciones visuales anteriores incompatibles, sin alterar la autoridad editorial o científica.

- Hero con una imagen representativa aprobada, integrada mediante transición gradual hacia el texto, composición responsive y legibilidad; preservar activos originales y sus condiciones de uso.
- IBM Plex Sans, titulares contundentes, jerarquía clara, mismo peso y tamaño en las dos frases del Hero de Home, diferenciadas por color corporativo.
- Composición compacta, aprovechamiento horizontal, espaciado proporcionado, transiciones naturales y fondos suaves selectivos; evitar repetición monótona, decoración redundante y tarjetas innecesarias.
- Iconografía SVG compartida; los cuatro conceptos de Home reutilizan exactamente layers, gear, brain y target de Explora (tres primeros TG, último CV).
- CTA editoriales con flecha a la derecha y subrayado en hover/foco; botones reservados para acciones principales. No activar destinos pendientes.
- Footer legible, identidad y descripción con mayor anchura (aproximadamente 40 % en escritorio), adaptación responsive. El Footer compartido reutiliza el componente Brand de la cabecera con L1 y el descriptor de la página en dos líneas (DEC-WEB-IDENTITY-003). Solo se adaptan escala y espaciado.
- Accesibilidad, contraste, teclado, foco, equivalencia ES/EN y recursos optimizados; diagramas funcionales, no evidencia científica por sí mismos.

Home: Hero #F7F7F4; El potencial de los sistemas #EEF4F3; Cuatro conceptos #FFFFFF; De las posibilidades al valor #FBF5EE (arena suave); De la exploración a la práctica #FFFFFF; Descubre TGCV #EEF4F3; Footer #E9ECE9. Esta distribución es específica de Home; las demás páginas adaptan el lenguaje visual a su contenido.

**Invariancia editorial y funcional:** conservar literalmente textos, títulos, traducciones, imágenes aprobadas, orden de secciones, CTA y destinos, funcionalidades y arquitectura. Mantener texto y espacio previsto para Playground, sin anticipar integración experimental. El HTML es referencia visual, no sustituto de Astro ni de los recursos corporativos originales.

**Estado:** decisión estratégica aprobada y vigente desde 2026-12-14. Referencia de Explora: candidato `deacad3f44da93c361fee6663e0d7db1f929940e`. Custodia íntegra del HTML en TGCV-Evidence, manifiesto SHA-256, recuperación remota, implementación integrada Home ES/EN, capturas, pruebas proporcionadas e invariancia y seguimiento corresponden al mandato Codex ya autorizado. No se declaran realizados por este registro. Sin nuevo WP, reapertura PT1.1, integración protegida, publicación, despliegue ni inicio PT1.3. Aplicar GOV-003 y preservar reservas QA vigentes.


## DEC-WEB-DESIGN-REF-003 · Consolidación de ajustes PT1.4 · 2026-12-15

AJ-10 (ampliado): en Home, Explora, Investiga y Aprende, ES/EN, título y texto Hero deben quedar fuera de la zona fotográfica visible que interfiera con su lectura. En disposición horizontal, referencia técnica de texto hasta 46% e imagen 50%, degradado lateral; en móvil, apilado y degradado vertical conforme a cada diseño aprobado, imagen a ancho completo. Conservar activos, CTA propios de Home y ausencia de CTA redundantes en las otras páginas. El resultado visual prevalece sobre porcentajes CSS; aplicar a futuras páginas principales.

AJ-14 (identificador asignado para trazabilidad): título de sección Home «De las posibilidades al valor» / «From possibilities to value», sin punto final, misma jerarquía h2, tamaño responsive, peso 700 e interlineado que las demás secciones Home. No modificar descripción ni Playground.

AJ-12: CTA de navegación editorial con texto y flecha sin subrayado en reposo; subrayado al hover/foco y foco visible. AJ-13: activar Aprende/Learn desde Home, Explora e Investiga hacia /aprende/ y /en/learn/ respectivamente; no habilitar destinos aún inexistentes ni enlaces conceptuales específicos sin ruta autorizada.

Estado: requisitos solicitados por Dirección y persistidos para prevenir regresiones; aceptación visual final pendiente. Candidatos técnicos sucesivos 5a55d60fef0d2c23d8d04dbb66419380410eaec3, 838ef4b159e77a3c014ac5bd8ddcbde15c41bc5a y 6e1415bf8b15c0d2350535919d4540b1593486d3 (rama web/pt1-4-aprende). No acreditan QA, cierre de WP, integración protegida ni publicación. Esta enmienda prevalece sobre especificaciones anteriores incompatibles; conservar las referencias históricas.

## DEC-WEB-THEME-001 · Referencia temática Home

Dirección aprueba el sistema global claro, oscuro y automático. Home será la primera referencia visual del modo oscuro, preservando íntegramente el diseño claro aprobado, composición, identidad, copy, activos y navegación. Adaptar tokens, monograma negativo, iconos y degradados Hero; validar ambos idiomas, cinco viewports, contraste y persistencia entre Astro y Starlight. Candidato y aceptación visual pendientes. Véase Master Brief y Acceptance Criteria.

### DEC-WEB-THEME-001-IMP-001 · Revisión visual de referencia

El 2026-12-15 Dirección confirma funcionamiento favorable de Home tras el correctivo de contraste del Playground. Candidato `web/theme-001`, commit `21ad4d1fc0c559bc6105c637c4f1d4ca2d7f07b7`. Se adopta como referencia para extender la adaptación temática a Explora, Investiga y Aprende. Esta confirmación visual no acredita por sí sola QA integral, contraste WCAG, sincronización exhaustiva ni integración/publicación. Pendiente armonizar selector con Starlight y validar regresiones.

### DEC-WEB-THEME-001 · Consolidación de correctivos y no regresión · 2026-12-15

Playground: adaptar texto, encabezados, botones, estados activos, tablas, indicadores, tarjetas y superficies en oscuro, sin modificar lógica ni modo claro. Correctivo 21ad4d1fc0c559bc6105c637c4f1d4ca2d7f07b7; revisión favorable de Dirección registrada previamente.

Candidato temático `web/theme-001` en `0903c7ee020c4d89bb9d79cbf65ed7d9465a7747`. Mantener modo claro aprobado. Validación final pendiente; no implica integración ni publicación.


## DEC-WEB-STARLIGHT-003 · Revisión de Dirección 2026-12-17

Enmienda vigente que prevalece sobre instrucciones anteriores incompatibles, preservando su historial. Candidato acumulado `2d6bf4a6c277f9b55e26fdc24b5f3acc0029bb6c` (`web/starlight-003-visual-corrective`). Requisitos aprobados; QA visual y aceptación integrada pendientes. No autoriza publicación.

Home conserva su sección conceptual y orden. Títulos de los cuatro conceptos enlazan directamente a Starlight; tres TG y cuarto CV, peso 600 en candidato, sin subrayado en reposo y subrayado hover/foco. Aprende se diferencia por capacidades del lector; Starlight desarrolla el conocimiento. No duplicar la función editorial de Home en Aprende.


## DEC-WEB-STARLIGHT-003 · CTA Home a Mapa de oportunidades (2026-12-17)

En la sección «De la exploración a la práctica» / «From exploration to practice», después de las cinco áreas y su nota, incorporar CTA editorial centrado en terracota CV, sin subrayado en reposo, flecha derecha y foco visible. Copy ES: «Descubre el mapa de oportunidades»; EN: «Explore the opportunity map». Destinos `/library/research/opportunities/#_top` y `/en/library/research/opportunities/#_top`. Mantener composición y contenidos restantes. Candidato `3cb4ced47b991a4148bd8b08d6773f39978dae81`; compilación y QA visual pendientes.


## DEC-WEB-STARLIGHT-003 · Armonización de CTA Home (2026-12-17)

Decisión aprobada: «Aprende sus fundamentos» / «Learn their foundations» sustituye el CTA anterior de Cuatro conceptos que se complementan, conservando destino Aprende y acento TG. «Explora el mapa de oportunidades» / «Explore the opportunity map» sustituye el CTA anterior de De la exploración a la práctica, conservando destino Starlight y acento CV. Ambos sin subrayado en reposo, flecha derecha, subrayado del texto en hover/foco y foco visible. Esta decisión prevalece sobre formulaciones anteriores. Candidato `8e92c7bd297fbffb5a611a6b5d91d0eb5c05333a`; QA renderizada pendiente.

## Enmienda MOI-HOME-001 · Descubrimiento compacto de oportunidades
Dirección decide enriquecer Home sin sobrecargarla: bajo la constelación, tras seleccionar necesidad, desplegable inicialmente cerrado con títulos únicos de oportunidades relacionadas, consultados del mismo catálogo/motor. Sin fichas, filtros de ámbito ni caracterización en Home; CTA existente conserva necesidad hacia MOI Starlight. Al cambiar necesidad se actualiza lista y conserva apertura; al limpiar se oculta y cierra. ES/EN, details/summary nativos. Candidato cc1899d038aab4577b35ba762fa130d9d4b6511c. Mantener orden Home y detalle en Starlight. Regla editorial confirmada: capacidades TGCV, no antecedentes experimentales. Pendientes build, navegador y revisión humana.

## Enmienda MOI-HOME-002 · Selección contextual y divulgación progresiva
Dirección modifica MOI-HOME-001: Home incluye selector de ámbito; listado y contador solo con necesidad y ámbito seleccionados, nunca catálogo completo. CTA conserva ambos parámetros; selección parcial permite acceder al MOI con filtro parcial. Cambios de filtros actualizan listado, limpiar elimina ambos. Mismo motor, 30 combinaciones, ES/EN. Candidato cae358c103ece3a8314054fb3c3706310f5fa912. Además, correctivo Home Playground: «03 — Comprende el proceso» se convierte en details cerrado inicialmente, independiente de Método, fuentes y límites; conserva apertura durante render y cambio de idioma, reset cierra ambos. No modifica modelo científico. Pendientes check/build, pruebas de regresión Playground, navegador y revisión humana. 

## Enmienda MOI-HOME-003 · Experiencia integrada aprobada
Dirección aprueba alternativa B: Home presenta fichas enriquecidas compartidas dentro de «Explora tus oportunidades», cerrado inicialmente, únicamente con necesidad y ámbito seleccionados; Starlight conserva mapa y catálogo completo como exploración complementaria, no paso obligatorio. Sustituye listado de títulos de MOI-HOME-001/002. Mismo catálogo, motor, renderizador y CSS compartidos, sin duplicar contenido ni cambiar orden Home. CTA conserva filtros. Candidato bd8e5bfac012c547941ed28f2e35ccb3a9af939b. Pendientes compilación, revisión visual, regresiones y separación de datos internos del bundle público (ahora también Home). No publicación ni cambios main.

## Enmienda MOI-HOME-004 · Tarjetas compactas
Dirección simplifica MOI-HOME-003: en Home, exclusivamente título, aportación, problema y perspectiva TGCV, sin desplegables individuales ni caracterización, activos o brechas. Starlight conserva ficha completa. Renderizador compartido con modalidad compact/full; mismo catálogo, matching, idiomas y estilos. Se mantiene desplegable general condicionado a necesidad y ámbito y CTA con filtros. Candidato bae2b11df3eab8147705d2db27e9ed398493fa5c. Pendientes compilación, navegador y separación de datos internos del bundle público. 

## Enmienda MOI-HOME-005 · Diferenciación editorial
El desplegable Home se denomina «Oportunidades relacionadas» / «Related opportunities», sustituyendo «Explora tus oportunidades» / «Explore your opportunities». CTA «Explora el mapa de oportunidades» / «Explore the opportunity map» permanece intacto. Evita redundancia y distingue contenido de navegación. Candidato 4a16b0ed3185a8412a7ba28d5eb41e8e76d1154b. Sin cambios funcionales; revisión visual pendiente.

## Enmienda MOI-HOME-006 · Refinamiento visual
Centro TGCV transparente, texto bicolor TG/CV y descriptor; órbita y conexiones discretas, nodos con fondo tintado y contorno verde petróleo, selección/hover terracota con texto blanco. «Oportunidades relacionadas» / «Related opportunities» en negrita 700 y terracota, con variante clara para fondo oscuro. Conserva geometría, filtros, tarjetas y CTA. Candidato 7cea8bbbaf086902e8814b5f9c8cc3e33a1a4c47. Decisiones visuales delegadas, pendientes comprobación de contraste, solapamiento de líneas con centro transparente, responsive y navegador. No modifica copy ni modelo de datos.

## Enmienda MOI-HOME-007 · Legibilidad central
Dirección detecta solapamiento de líneas con wordmark y descriptor pequeño en MOI-HOME-006. Centro transparente conservado; inicio radial desplazado al 53% de cada radio; descriptor 0.95–1.1rem, peso 600, separación .55rem, ancho central 30%, móvil 1rem y ancho automático. Candidato 5b0735b6b6c548bc395521892c121b664768d936. Pendiente verificar ausencia de solapamiento en todas las disposiciones y ambos idiomas. Sin cambios funcionales ni de copy.

## Enmienda MOI-HOME-008 · Longitud de conexiones
Dirección solicita prolongar líneas tras MOI-HOME-007. Inicio radial al 39% en lugar de 53%; protección central mediante fondo del entorno (sin bloque cromático), ancho ajustado al contenido y máximo 30%, móvil transparente. Conserva tamaño descriptor. Candidato 26735dddd3b91f5e309fe8f16f460e08ef0f2e13. Pendiente verificar coincidencia del fondo con sección, longitud visible y ausencia de solapamiento en navegador. Sin cambios funcionales.

## Enmienda MOI-HOME-009 · Despliegue progresivo
Por solicitud de Dirección de reducir altura de múltiples tarjetas Home, se modifica MOI-HOME-004: primer nivel general «Oportunidades relacionadas», segundo nivel individual «Problema y perspectiva TGCV» / «Problem and TGCV perspective», cerrado inicialmente. Título y aportación siempre visibles dentro del primer nivel. Una tarjeta ampliada simultáneamente; selección nueva reconstruye tarjetas cerradas. Details/summary nativos. Starlight conserva modalidad completa. Candidato 868529d590e1e5b15b42b864486062bd2e8c01f2. Decisión de diseño delegada: acordeón exclusivo en vez de carrusel o columnas adicionales. Pendiente check/build y QA visual, teclado, cambio de filtros y ambos idiomas.

## Enmienda MOI-HOME-010 · Supresión de contadores Home
Dirección aprueba eliminar contadores de oportunidades en Home: constelación, respuesta, desplegable y tarjetas sin cantidades ni numeración. Se elimina «Oportunidades propuestas» / «Proposed opportunities» y precálculo de 30 combinaciones para conteo, así como atributos redundantes. El número de coincidencias no mide valor, relevancia ni madurez. Starlight conserva contadores funcionales sin interpretación de valor. Filtros, tarjetas, estados vacíos y CTA permanecen. Candidato 7334a5fc5afd0db5a870f5833e618d0de5562aa6. Se reduce espacio reservado a respuesta de 4 a 2rem; pendiente check/build y revisión visual ES/EN.

## Enmienda MOI-HOME-011 · Transparencia central en ambos temas
Dirección detecta fondo negro central en modo oscuro. Se sustituye fondo del centro por transparencia real en ambos temas y se protege el texto mediante máscara SVG de exclusión central (32×28 unidades sobre viewBox 100×100), conservando inicio radial al 39%. Sustituye la protección por fondo de MOI-HOME-008. Candidato 8d602e780b22f2bcb64bacee577d063158a2576b. Pendiente verificar longitud visible, legibilidad y ausencia de solapamiento ES/EN en navegador. Sin cambios funcionales ni de copy.

## MOI · Aceptación funcional del 18 de diciembre de 2026

Dirección acepta el prototipo bilingüe con las [cinco reservas de PROTO-08](MOI/MOI-PROTO-08-CLOSE-001.md). Esta enmienda prevalece sobre estados provisionales anteriores del MOI. La integración definitiva y el cierre editorial del catálogo quedan pendientes.

Home permite elegir necesidad y ámbito mediante la constelación y el selector. Conserva la máscara central y la interacción por teclado. Presenta oportunidades relacionadas sin contadores, con título y aportación visibles al desplegar el conjunto y un único detalle individual abierto. Al cambiar la selección se cierran los detalles.

Los parámetros válidos `need` y `area` conservan la selección al navegar, recargar y cambiar de idioma. La apertura de los desplegables no se serializa.


## MOI-INT-009 · Aceptación integrada (2026-12-18)

Dirección confirma 7/7 comprobaciones humanas de MOI-INT-008 y acepta el catálogo contextual: 83 correspondencias, 16 caracterizadas y 67 sin caracterizar con justificación contextual aprobada. Potencial y madurez corresponden al contexto exacto, sin herencia automática. «Sin caracterizar» es un estado válido, no un defecto. Esta decisión sustituye los estados anteriores de aceptación editorial pendiente, sin alterar los resultados históricos ni dar por resueltas reservas técnicas sin evidencia. Se conserva la experiencia bilingüe Home–Starlight y el copy aprobado. [Acta de Dirección](MOI/MOI-INT-009.md). SHA técnico exacto de INT-008 pendiente de vinculación; no implica publicación ni modificación de main.

## INC-WEB-INTEGRATION-001 · Aceptación y cierre (2026-12-18)

Dirección confirma en [candidato acumulativo](https://github.com/jcarmonabastida-pixel/TGCV/commit/38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5) Home con MOI integrado y Playground desplegable, conservando el diseño y correctivos aprobados, sin duplicar experiencias en Experimenta. [Acta](development/work-packages/EXEC-002/INC-WEB-INTEGRATION-001/README.md). La base MOI actualizada está incorporada en el candidato. Sin cambios de copy ni alteración de reservas de MOI-INT-009.

## Aceptación formal PT4.3 · 2026-12-18

[PT4.3-CLOSE-001](development/work-packages/EXEC-002/PT4.3-CLOSE-001.md) acepta y cierra el Playground integrado y desplegable en Home con reservas A8 (lector real y revisión experta), A9 (zoom real 400 % y dispositivos físicos), A10 (comprensión humana) y A13 (cinco participantes por idioma y rúbrica). No se declara realizadas estas evaluaciones ni certificación WCAG integral. Se mantienen los límites científicos y las reservas de MOI.


## Reconciliación normativa PT2.6-COPY-05 · 2026-12-19
Conservar footer cuatro áreas, identidad y responsive. Enlazar cuatro documentos legales ES/EN, licencias mediante enlaces de investigación/software. Mantener CTA Prueba el demostrador / Try the demonstrator con destino Experimenta operativo en producción. No cambiar composición Home.
Fuente: [PT2.6-DESIGN-001](development/work-packages/EXEC-002/PT2.6-DESIGN-001.md). Esta adenda prevalece sobre instrucciones incompatibles anteriores, sin alterar registros históricos ni autorizar publicación. DEC-WEB-PT2.6-PROD-F4.

## DEC-WEB-FOOTER-NAV-001 · Correctivo de navegación global (2026-12-19)

Dirección autoriza resolver la regresión observada durante la revisión de PT2.6: en el grupo «Descubre TGCV» / «Discover TGCV» del footer, las cinco entradas deben ser enlaces textuales nativos, no solo Conecta. Reutilizar la correspondencia de rutas ES/EN de la cabecera; conservar diseño, composición de cuatro áreas, distribución responsive, etiquetas, colores y comportamiento actual: sin botones, flechas ni subrayado permanente; subrayado y color de interacción en hover y foco visible. Aplicable también a Starlight, que reutiliza el footer global. No alterar CTA de las secciones de contenido ni activar contacto, Legal o licencias fuera de su disponibilidad aprobada.

Implementación [e75fb1b7](https://github.com/jcarmonabastida-pixel/TGCV/commit/e75fb1b73f08b39ae447a76bc4877f02c7897c0b); candidato con prueba de no regresión [897bb8db](https://github.com/jcarmonabastida-pixel/TGCV/commit/897bb8db81cfeef6b519501a90b525fb77009fa9). Validación focalizada pendiente, no se reabre el diseño ni se repite por defecto la batería completa. Véase IA, DEC-WEB-FOOTER-NAV-001, y [PT2.6-IMP-006](development/work-packages/EXEC-002/PT2.6-IMP-006.md).


**PT5.1 · Refinamiento final del Playground Home (2026-12-23):** Dirección solicita reducir densidad de la primera entrada y sección 02 y completar los escenarios de método. Mantener «De las posibilidades al valor» con entrada breve ES/EN («Abre nuevas posibilidades y comprueba por qué no todas contribuyen a construir valor»), identificación de experimento sintético y una sola explicación del permiso. Eliminar rótulo redundante y texto genérico de 02; instrucciones concisas en 01. Tras elegir perfil, mostrar signo, estimación e intervalo principal redondeados a tres decimales, interpretación breve y separación visual clara; preservar advertencia de intervalo que incluye cero y distinción continuidad/valor global. En «Método, fuentes y límites», mostrar los nueve perfiles documentados incluido «Sin error» (P1-F), contraste seleccionado y valores originales a seis decimales; conservar método estadístico, límites, parámetros del perfil seleccionado y fuente. No confundir contraste con escenario, ni presentar estadísticas sin perfil acreditado, con fuente inválida o en exploración libre. Catálogo, digest, motor, datos, modos, restauración y estados permanecen intactos. Candidato 2c804be8f07c9009b94cefa738b2078b9ec38c16 (seis archivos, un commit sobre 491fdb7a03af99a2ca43f6c503da2b4d2772d7bf); prueba aislada con catálogo y modelo reales, renderizado textual ES/EN y supresión en exploración libre PASS. E2E focalizado ajustado, no ejecutado; compilación privada y recepción visual pendientes, incluida la última revisión del demostrador. Sin promoción a integración/main ni lanzamiento de matriz acumulativa.


**Ajuste tipográfico de recepción (2026-12-23):** los párrafos directos de «Método, fuentes y límites» aprovechan el ancho interior del desplegable. Se elimina el límite de 80 caracteres de ancho solo en `[data-pg-method] > p` (max-width: none); el resto de desplegables conserva su medida, con adaptación móvil intacta. Candidato a66bba958ac354f17e61e32a521d91b535b9dd39: tres líneas de CSS sobre 2c804be8f07c9009b94cefa738b2078b9ec38c16, sin cambios de texto, datos, motor o interacción. Pendiente comprobar visualmente en la compilación privada; sin nueva matriz de pruebas ni promoción a integración/main.


**PT5.1 · MOI-PT5.1-REF-001 (2026-12-23):** Dirección aprueba la revisión contextual de las 16 oportunidades y la matriz ámbito × necesidad. Nuevo catálogo v0.2.2 (88 correspondencias: 64 directas, 24 complementarias, 16 caracterizadas y 72 sin caracterizar), revisión editorial v1.1. Se conservan las 83 correspondencias anteriores y sus clases, se precisan 12 justificaciones ES/EN y se añaden cinco relaciones directas: OP-12/A1/N2, OP-12/A2/N2, OP-16/A4/N6, OP-14/A5/N6 y OP-05/A5/N5. OP-14/A4/N6 permanece complementaria: la capacidad tecnológica habilita posibilidades, no garantiza valor. En Home y Starlight, cuando ambos filtros están completos, la tarjeta muestra la justificación del contexto exacto y tipo de relación; la contribución general se conserva en detalle, sin duplicar la justificación. No se modifican filtros, constelación, rutas, activos, caracterizaciones, reglas de no herencia, ni se presuponen resultados o aplicaciones acreditadas. Fuente canónica `06_WEB/MOI/MOI-CATALOG-DATA-v0.2.2.json`, aprobación `06_WEB/MOI/MOI-EDITORIAL-APPROVED-v1.1.json` y acta `06_WEB/MOI/MOI-PT5.1-REF-001.md` prevalecen para este corte sin reescribir hitos históricos. Candidato a20bfa289cfd72f15a2a99340a3aecbd71f4cb5b; proyección determinista PASS, contratos MOI 123/123 PASS y 120 renderizados aislados (30 combinaciones × ES/EN × compacto/completo) PASS. E2E focalizado preparado, no ejecutado; compilación privada y recepción humana pendientes. No se reabre el cierre anterior ni se modifica TRACK, integración, main o producción.


**Ajuste editorial de recepción (2026-12-23):** Dirección confirma «Todos los cambios se han hecho» y solicita únicamente ajustar la introducción de Playground. Sobre 01 — Explora las posibilidades, con separación vertical: título «Playground TGCV - Continuidad de admisión de un despliegue de servicio» / «TGCV Playground - Admission continuity in a service deployment», en terracota (token CV), negrita 700; descripción inferior a 0.95 rem: «Un servicio sin permiso no puede solicitar el despliegue. Con permiso puede solicitarlo. Que se ejecute y mejore la continuidad depende de lo que ocurra después. Más opciones no garantizan mayor Valor.» / «A service without permission cannot request deployment. With permission it can. Whether deployment takes place and improves continuity depends on what happens next. More options do not guarantee greater Value.» Se mantiene el epígrafe superior «De las posibilidades al valor» y la naturaleza sintética explicitada en Método, fuentes y límites. Candidato 1bf46997999980ee52a596d60a6f84c27e7b4e82 (tres archivos: componente, CSS y aserción focalizada actualizada; datos, motor, MOI, demostrador y demás páginas intactos). Confirmación humana de los correctivos previos registrada; pendiente comprobación visual del ajuste editorial y recepción formal. No nuevos runs, integración, main o producción.
