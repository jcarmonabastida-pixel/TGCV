# TGCV Web · Learn Experience v0.1

## DEC-WEB-CTA-EXPERIMENTA-001 · Enmienda definitiva aprobada (2026-12-18)

Los CTA de las secciones previas al footer de Home, Explora, Investiga y Aprende se expresan en imperativo (segunda persona del singular en ES), al igual que sus invitaciones descriptivas. Se conserva la equivalencia editorial y funcional EN. La etiqueta «Prueba el demostrador» / «Try the demonstrator» invita a la experiencia funcional y evita repetir Experimenta / Experiment. Correctivo aceptado y cerrado el 2026-12-18; incorporado a la referencia acumulativa `web/integration-current-001` en [1b1b848eaf6f4e06351708eec7837afca5ce30df](https://github.com/jcarmonabastida-pixel/TGCV/commit/1b1b848eaf6f4e06351708eec7837afca5ce30df). [Acta de decisión](development/work-packages/EXEC-002/DEC-WEB-CTA-EXPERIMENTA-001.md) y validación focalizada [50363986805](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50363986805) (243 PASS, 0 FAIL, 0 omisiones), más revisión visual conforme de Dirección. Prevalece sobre las referencias anteriores incompatibles; no acredita el motor, la guía ni la publicación.

Los tres CTA del cierre son «Explora la investigación →», «Prueba el demostrador →» y «Participa →» (EN: «Explore the research →», «Try the demonstrator →», «Take part →»). Experimenta conserva su enlace localizado a `/experimenta/` o `/en/experiment/`; Conecta permanece pendiente. Se preservan las descripciones y destinos aprobados. En cada fila, los títulos se alinean arriba y los CTA se anclan al mismo nivel mediante descripciones de altura flexible; no igualar los textos artificialmente ni fijar alturas. En móvil se conserva la separación natural. Mantener la composición responsive, flecha, tratamiento editorial, foco visible y estados de navegación existentes. Los CTA del cierre tienen tamaño de fuente de 1rem (16 px al tamaño raíz habitual), como los cierres de Explora e Investiga; no heredan los 1,0625rem de la sección. Los restantes CTA de Aprende conservan su tratamiento.

Estado: borrador de diseño; arquitectura de navegación aprobada mediante DEC-WEB-NAV-002. No constituye aprobación del Copy ni del boceto visual.

Fuente: Information Architecture §29.6, Content Blueprint §20.4, Master Brief y EXEC-003.


## DEC-WEB-NAV-002 · Unificación de la navegación principal · 2026-12-15

**Estado: aprobada por Dirección.** Esta decisión prevalece sobre las disposiciones anteriores incompatibles relativas al menú desplegable de Aprende/Learn.

- Navegación principal plana, cinco destinos equivalentes: Explora / Investiga / Aprende / Experimenta / Conecta; EN: Explore / Investigate / Learn / Experiment / Connect.
- Aprende/Learn es una única página de entrada Astro, sin submenú ni desplegable en Header, escritorio o móvil, ES/EN. Mantiene Fundamentos, Cursos y guías y Lecturas como secciones de contenido, no como opciones del menú principal.
- Los contenidos de detalle se organizan en Starlight integrado en el mismo proyecto Astro: cuatro fundamentos, libro y futuras guías, artículos y publicaciones. Conservar navegación contextual, jerarquía, equivalencia bilingüe y URLs estables; activar únicamente destinos reales autorizados.
- Conservar identidad, Footer, accesibilidad, selector de idioma y comportamiento responsive. Revisar enlaces de Home y demás páginas afectados; no eliminar destinos de detalle por retirar el desplegable.
- Implementación del Header común y página Aprende durante PT1.4, conforme a EXEC-003 y DEC-WEB-GOV-003. Validar navegación ES/EN, escritorio/móvil, teclado, foco, estado activo y ausencia de regresiones. No implica autorización de publicación ni altera el contrato de publicación íntegra bilingüe del libro; Parte I en candidata privada.
- Learn Experience deberá incorporar esta decisión. La propuesta de Copy, composición e imagen Hero permanece pendiente de aprobación específica.

## Propuesta de composición pendiente de aprobación

Hero integrado sin CTA redundante; Fundamentos (cuatro bloques); Cursos y guías (libro); Lecturas; Continúa aprendiendo (tres invitaciones); Footer común. Aplicar lenguaje visual y criterios responsive de Explora e Investiga. Imagen Hero y Copy ES/EN pendientes de aprobación.

## DEC-WEB-ICON-001 · Dos familias de iconografía TGCV · 2026-12-15

**Aprobada por Dirección.** Se distinguen dos niveles complementarios de lenguaje visual:

- **Iconografía convencional — identificar y reconocer.** Mantener los iconos actualmente aprobados en Home, Explora e Investiga y reutilizar exactamente esa familia en Aprende y las restantes páginas principales cuando corresponda. No sustituirlos por los SVG históricos ni rediseñar los componentes ya aceptados.
- **Iconografía conceptual propia TGCV — comprender y explicar.** Conservar los cuatro SVG originales de Pensamiento sistémico, Ingeniería de sistemas, Inteligencia transformacional y Construcción de valor como activos didácticos. Su uso preferente corresponde a los fundamentos de detalle en Starlight, el libro, contenidos científicos y experiencias guiadas cuando resulte pertinente. No implica sustituir ilustraciones editoriales ya aprobadas.
- Los originales representan relaciones, estructuras, apertura de posibilidades y convergencia hacia configuraciones de valor. Constituyen una base potencial para una gramática visual propia, cuyo desarrollo futuro no queda autorizado automáticamente por esta decisión.
- Preservar geometrías, paleta y trazabilidad de los originales. Referencia técnica recuperada: commit 87b2344cd91603eb011cb85e8181f5ad68eb703a, directorio web/public/icons/, archivos systems-thinking.svg, systems-engineering.svg, transformational-intelligence.svg y value-construction.svg. Esta referencia identifica la familia conceptual, no los iconos convencionales actualmente renderizados.
- Aprende v0.4 deberá reutilizar la iconografía convencional efectiva de Home, comprobando los componentes renderizados y no únicamente los nombres de archivos. Mantener el resto de ajustes de v0.3. La aprobación de esta distinción no equivale a aceptación del boceto completo ni autoriza integración o publicación.

## DEC-WEB-PT1.4-DESIGN-001 · Aceptación de referencia visual · 2026-12-15

Dirección acepta el boceto TGCV-Aprende-boceto-v0.6.html como referencia de contenido y composición, subordinada a Master Brief, Information Architecture, Content Blueprint, criterios de aceptación y sistema de diseño vigente. No se autoriza copiar Header/Footer ilustrativos: reutilizar componentes transversales reales; única modificación de Header autorizada: DEC-WEB-NAV-002. Reutilizar Icon.astro (layers, gear, brain, target) conforme a DEC-WEB-ICON-001. Mantener tokens, IBM Plex Sans, identidad L1, anchuras, márgenes, separadores de paleta, CTA, foco, semántica y comportamiento responsive de las páginas anteriores. Hero integrado con degradados y ancho completo móvil, sin CTA redundante. Cubiertas vectoriales equivalentes ES/EN: VALOR TRANSFORMACIONAL — Comprender, diseñar y materializar el valor en sistemas cambiantes; TRANSFORMATIONAL VALUE — Understanding, Designing and Realizing Value in Changing Systems. Fundamentos 4/2/1 columnas, cierre 3/2+1/1; enlaces únicamente a destinos reales. Validar build y pruebas dirigidas de Aprende ES/EN, navegación transversal, Footer común y regresiones de Home, Explora e Investiga en escritorio/tablet/móvil, teclado y accesibilidad; revisión humana y QA hospedada proporcionada antes de aceptación integral. No modificar main, integrar ni publicar sin autorización. Implementación directa ChatGPT/GitHub conforme a EXEC-003, sin Codex. El boceto binario/HTML y Copy literal deberán depositarse y verificarse antes de fijar el candidato de implementación; esta acta no acredita su depósito ni pruebas ejecutadas.

### DEC-WEB-PT1.4-DESIGN-001 · Revisión v0.7 aprobada (2026-12-15)

Dirección aprueba TGCV-Aprende-boceto-v0.7.html, que sustituye a v0.6 como referencia visual de PT1.4. En ES/EN, el icono target de Construcción de Valor utiliza --color-cv (#9C542F); layers, gear y brain mantienen --color-tg (#176B78). Cursos y guías / Courses and guides utiliza exclusivamente la superficie canónica --color-sand (#FBF5EE), comprobada en web/src/styles/tokens.css de 87b2344cd91603eb011cb85e8181f5ad68eb703a. No introducir nuevos tokens ni alterar otras páginas. Mantener todas las condiciones de DEC-WEB-PT1.4-DESIGN-001 y comprobar ambos ajustes en la revisión visual ES/EN y responsive. La aprobación no acredita depósito del HTML, implementación ni QA.

## DEC-WEB-DESIGN-COLOR-001 · Regla cromática transversal de los fundamentos (2026-12-15)

Dirección aprueba la regla transversal ES/EN para Home, Explora, Investiga, Aprende y futuras páginas que presenten los cuatro fundamentos: separador, icono, título y CTA específicamente asociados a Construcción de Valor / Value Construction utilizarán el token --color-cv (#9C542F); los elementos equivalentes de los otros tres fundamentos utilizarán --color-tg (#176B78). Los textos descriptivos conservan los tokens neutros de lectura. La regla no obliga a añadir elementos inexistentes ni cambia CTA generales, Header, Footer o enlaces no asociados al concepto. Mantener contraste, foco visible, estados hover/focus y subrayado de enlaces activos; no depender exclusivamente del color para transmitir significado. SVG compartidos deben heredar currentColor o aplicar el token correspondiente sin trazos verdes fijos que anulen la regla. Comprobar estilos computados ES/EN, responsive y regresiones de las páginas afectadas. Aprende v0.9 incorpora esta corrección sobre v0.7; su comprobación visual y depósito siguen pendientes. Esta decisión documental no acredita cambios de producción ni autoriza integración o publicación.


## DEC-WEB-DESIGN-REF-003 · Consolidación de ajustes PT1.4 · 2026-12-15

AJ-10 (ampliado): en Home, Explora, Investiga y Aprende, ES/EN, título y texto Hero deben quedar fuera de la zona fotográfica visible que interfiera con su lectura. En disposición horizontal, referencia técnica de texto hasta 46% e imagen 50%, degradado lateral; en móvil, apilado y degradado vertical conforme a cada diseño aprobado, imagen a ancho completo. Conservar activos, CTA propios de Home y ausencia de CTA redundantes en las otras páginas. El resultado visual prevalece sobre porcentajes CSS; aplicar a futuras páginas principales.

AJ-11 (ampliado): los cuatro separadores de Fundamentos de Aprende ocupan el ancho completo de cada tarjeta en 4×1, 2×2 y 1×4, en ES/EN y cualquier viewport. Tres TG y cuarto CV, según DEC-WEB-DESIGN-COLOR-001. No extender automáticamente a otros tipos de separador.

AJ-12: CTA de navegación editorial con texto y flecha sin subrayado en reposo; subrayado al hover/foco y foco visible. AJ-13: activar Aprende/Learn desde Home, Explora e Investiga hacia /aprende/ y /en/learn/ respectivamente; no habilitar destinos aún inexistentes ni enlaces conceptuales específicos sin ruta autorizada.

Validación exigida: matriz 4 páginas × 2 idiomas × 5 viewports (1440×900, 1152×900, 900×1152, 390×844, 360×800), 40 comprobaciones Hero con capturas y resultado individual. Verificar ausencia de interferencia visual, legibilidad, reflujo y no regresión; separadores Aprende a ancho completo y colores computados; CTA reales ES/EN, sin subrayado en reposo, hover/foco y teclado; equivalencia tipográfica de h2 Home y Hero Explora; conservar Header/Footer y contenido restante. Registrar fallos y repetir controles afectados. No declarar PASS sin evidencia renderizada.

Estado: requisitos solicitados por Dirección y persistidos para prevenir regresiones; aceptación visual final pendiente. Candidatos técnicos sucesivos 5a55d60fef0d2c23d8d04dbb66419380410eaec3, 838ef4b159e77a3c014ac5bd8ddcbde15c41bc5a y 6e1415bf8b15c0d2350535919d4540b1593486d3 (rama web/pt1-4-aprende). No acreditan QA, cierre de WP, integración protegida ni publicación. Esta enmienda prevalece sobre especificaciones anteriores incompatibles; conservar las referencias históricas.

### DEC-WEB-THEME-001 · Consolidación de correctivos y no regresión · 2026-12-15

Aprende: superficies y textos mediante tokens temáticos; portada original del libro preservada, contorno oscuro #53636b con separación de 2px. Hero original y máscara conservados. Verificar ES/EN y responsive.

Candidato temático `web/theme-001` en `0903c7ee020c4d89bb9d79cbf65ed7d9465a7747`. Mantener modo claro aprobado. Validación final pendiente; no implica integración ni publicación.


## DEC-WEB-STARLIGHT-003 · Revisión de Dirección 2026-12-17

Enmienda vigente que prevalece sobre instrucciones anteriores incompatibles, preservando su historial. Candidato acumulado `2d6bf4a6c277f9b55e26fdc24b5f3acc0029bb6c` (`web/starlight-003-visual-corrective`). Requisitos aprobados; QA visual y aceptación integrada pendientes. No autoriza publicación.

Aprende/Learn: sección «Fundamentos» / «Foundations». Introducción ES: «Aprende a comprender los sistemas, diseñar sus transformaciones, explorar nuevas posibilidades y construir valor.» EN: «Learn to understand systems, design their transformations, explore new possibilities and build value.»

| Título ES / EN | Descripción ES | Descripción EN | Concepto |
|---|---|---|---|
| Comprender sistemas / Understand systems | Identifica relaciones, interdependencias y dinámicas para comprender situaciones complejas. | Identify relationships, interdependencies and dynamics to understand complex situations. | Pensamiento Sistémico / Systems Thinking |
| Diseñar transformaciones / Design transformations | Aprende a estructurar problemas, definir requisitos y diseñar intervenciones sobre sistemas. | Learn to structure problems, define requirements and design interventions in systems. | Ingeniería de Sistemas / Systems Engineering |
| Explorar posibilidades / Explore possibilities | Comprende cómo identificar, evaluar y ampliar las posibilidades de transformación. | Understand how to identify, evaluate and expand transformation possibilities. | Inteligencia Transformacional / Transformational Intelligence |
| Construir valor / Build value | Aprende a conectar oportunidades, conocimientos y decisiones con resultados valiosos. | Learn to connect opportunities, knowledge and decisions with valuable outcomes. | Construcción de Valor / Value Construction |

Títulos enlazados a documentos individuales; denominación conceptual secundaria; iconos originales, tres TG y cuarto CV, sin subrayado permanente, hover/foco visible. Eliminar Aprende más/Learn more; conservar único CTA general Descubre los fundamentos/Explore the foundations. Resto de Aprende intacto.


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


## DEC-WEB-STARLIGHT-003 · Progresión narrativa Home–Aprende–Fundamentos (2026-12-17)

Decisión aprobada: mantener en Home «Aprende sus fundamentos» / «Learn their foundations» y sustituir el CTA general de Aprende por «Profundiza en los fundamentos» / «Explore the foundations in depth», con flecha derecha y destino existente `/library/foundations/` o `/en/library/foundations/`. Se conserva composición y estilo. Esta decisión prevalece sobre copy anterior del CTA general. Candidato `668ac7ae511cb667ac9fafad845cd5396e9fb8c1`; QA renderizada pendiente.

## Reconciliación transversal · DEMO R6 / GUÍA / LECTURAS · 2026-12-22

**Vigencia y alcance.** Dirección autoriza la reconciliación de los documentos maestros con todo el conjunto de cambios del demostrador, la guía y las lecturas. R6 y guía, incluidos CTA y ajuste tipográfico, están aceptados, cerrados e integrados en `web/integration-current-001` @ `cc7a619746626fa142627fc7774f57032315dd12`. Lecturas: candidato `web/pt2-readings-001` @ `34d86d81d5975785d823502b1581a3adee21785e`, [QA focalizada PASS](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/51069794047), revisión editorial/visual y autorización de integración pendientes. No se convierte esta reconciliación en aceptación anticipada de Lecturas; no publicar ni modificar main. Esta adenda prevalece sobre previsiones incompatibles de los antecedentes, que se conservan como histórico.

- Aprende/Learn conserva la navegación principal sin desplegable ni nuevo elemento global; junto a los bloques Fundamentos y Cursos y guías, Lecturas muestra tres reseñas enlazadas y el CTA existente «Explora las lecturas →» / «Explore readings →», ahora real en el candidato.
- Colección editorial independiente de Starlight, sin nuevo motor de blog ni dependencias. Índice y artículos Astro con SiteLayout, cabecera/pie comunes, tema, selector de idioma por artículo equivalente, migas de navegación, títulos y resúmenes; cada artículo tiene entradilla, tres secciones, enlaces de profundización y otras lecturas. Columna de lectura aprox. 70 caracteres, retícula de tres teasers en escritorio y una columna en compacto; sin fechas de publicación, atribuciones, comentarios, suscripciones o CMS inventados. No imponer taxonomía o periodicidad futura.
- Lecturas no constituye un corpus documental Starlight ni un elemento de su árbol lateral; se abandona como destino efectivo la previsión `/library/readings/` y `/en/library/readings/` para esta colección. No prometer resultados en Pagefind sin comprobarlos. Enlaces al corpus autorizado del mismo idioma.
- Fuente editorial única propuesta: [readings-content.ts](https://github.com/jcarmonabastida-pixel/TGCV/blob/34d86d81d5975785d823502b1581a3adee21785e/web/src/lib/readings-content.ts). La ampliación futura añade pares ES/EN con slug localizado, título, resumen, entradilla, secciones y enlaces revisados; conservar rutas estables, equivalencia de traducción y reservas científicas. No convertir textos divulgativos en evidencia ni licenciar automáticamente contenidos sin derechos acreditados.

Se mantienen Hero, cuatro Fundamentos y CTA general, libro, bloque final y pie comunes. El enlace de Experimenta sigue llevando al demostrador único aceptado, no a otra copia. Corresponde a revisión PT2.8, no reabrir PT1.4.

Fuentes: [acta R6 y cierre de F4](development/work-packages/EXEC-003/PT4.8/R2-FID-008-ACTA-ACEPTACION-R6.md) · [acta guía PT4.11/PT2.7](development/work-packages/EXEC-003/PT4.11/PT4.11-PT2.7-GUIA-001.md) · [propuesta Lecturas PT2.8](development/work-packages/EXEC-003/PT2.8/PT2.8-LECTURAS-001.md).


## Refinamiento de Lecturas · 2026-12-22

Dirección considera favorable el estilo de las Lecturas y solicita metadatos editoriales habituales. Componente reutilizable bajo cada resumen en Aprende, portada de Lecturas y lecturas relacionadas; bajo título de artículo individual. Tipo de contenido, fecha de edición real y minutos de lectura estimados; flex wrap y tipografía auxiliar, fecha semántica HTML time datetime, sin autorías ni fechas de publicación ficticias. Los futuros artículos podrán registrar autor y fecha de publicación si están acreditados. No incorporar filtros, etiquetas navegables vacías ni dependencias. Se amplía la introducción a reflexiones, casos de uso, aplicaciones, experimentos y novedades; arquitectura y estilo aprobados sin alterar.

Candidato [5901363a](https://github.com/jcarmonabastida-pixel/TGCV/commit/5901363ae43ab8fa5c08b7f8f540394496aa4126); pendiente de revisión final e integración; no publicación.


## DEC-WEB-LECTURAS-CLOSE-001 · 2026-12-22

Dirección considera conformes las lecturas, el estilo, la navegación y los metadatos, y condiciona la conformidad definitiva de la página a que la introducción de la portada aproveche el ancho útil de página. Se ejecuta exclusivamente ese cambio en [38f31802](https://github.com/jcarmonabastida-pixel/TGCV/commit/38f3180258319b301594fc4e8bcec35776d30b35): se elimina `max-width: 48rem` de `.index-heading` sin cambiar el límite de ancho de los artículos, el texto, las rutas, tarjetas, metadatos ni el resto de la web. Cotejo de diff: un archivo, una línea eliminada y sustituida por una, 0 commits divergentes. Condición documental satisfecha; Dirección autoriza integración definitiva. PASS de las cuatro pruebas de Lecturas ES/EN escritorio/móvil [run 51074994193](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/51074994193) corresponde al SHA 5901363ae43ab8fa5c08b7f8f540394496aa4126; no se atribuye ese PASS al ajuste CSS posterior ni se repiten pruebas automatizadas por el cambio tipográfico. Sin publicación ni main.

La introducción del índice editorial de Lecturas ES/EN ocupa todo el ancho interior disponible de .readings, con reflujo natural en móvil y tableta; no fijar nuevamente un máximo de 48rem en el índice ni extender esa modificación al ancho de lectura aprox. 70ch de los artículos. Conservar diseño, metadatos y cabecera/pie comunes.
