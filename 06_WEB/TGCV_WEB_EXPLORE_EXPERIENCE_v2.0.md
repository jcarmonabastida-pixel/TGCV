# TGCV — Explore Experience

## DEC-WEB-CTA-EXPERIMENTA-001 · Enmienda definitiva aprobada (2026-12-18)

Los CTA de las secciones previas al footer de Home, Explora, Investiga y Aprende se expresan en imperativo (segunda persona del singular en ES), al igual que sus invitaciones descriptivas. Se conserva la equivalencia editorial y funcional EN. La etiqueta «Prueba el demostrador» / «Try the demonstrator» invita a la experiencia funcional y evita repetir Experimenta / Experiment. Correctivo aceptado y cerrado el 2026-12-18; incorporado a la referencia acumulativa `web/integration-current-001` en [1b1b848eaf6f4e06351708eec7837afca5ce30df](https://github.com/jcarmonabastida-pixel/TGCV/commit/1b1b848eaf6f4e06351708eec7837afca5ce30df). [Acta de decisión](development/work-packages/EXEC-002/DEC-WEB-CTA-EXPERIMENTA-001.md) y validación focalizada [50363986805](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50363986805) (243 PASS, 0 FAIL, 0 omisiones), más revisión visual conforme de Dirección. Prevalece sobre las referencias anteriores incompatibles; no acredita el motor, la guía ni la publicación.

Explora: la invitación final «Experimenta →» / «Experiment →» enlaza a `/experimenta/` o `/en/experiment/`. La llamada bajo el diagrama A/B «Experimenta cómo cambian las posibilidades de transformación →» / «Experiment with how transformation possibilities change →» enlaza directamente al Demostrador Integrado de Experimenta, `/experimenta/#demonstrator` o `/en/experiment/#demonstrator`; el Playground introductorio permanece en Home, sin duplicar contenido. Se mantienen los tres CTA del cierre «Investiga →», «Aprende →» y «Experimenta →» (EN: «Investigate →», «Learn →», «Experiment →»), sin variar composición ni destinos.

## Lectura normativa consolidada · DEC-WEB-QA-RECON-001 · 2026-12-15

Dirección aprueba preservar el diseño revisado y distinguir requisitos vigentes de antecedentes. Las enmiendas aprobadas prevalecen únicamente en las materias que modifican; el resto de requisitos permanece aplicable. En particular, DEC-WEB-NAV-002 sustituye las disposiciones históricas sobre el desplegable global Aprende/Learn por un enlace directo ES/EN; no afecta a los controles documentales propios de Starlight. AJ-13 sustituye los destinos provisionales de Aprende en Home, Explora e Investiga por /aprende/ y /en/learn/. AJ-14 fija el título Home «De las posibilidades al valor» / «From possibilities to value» sin punto final. AJ-12 conserva foco visible y subrayado al hover/foco. Las referencias anteriores incompatibles se conservan exclusivamente como historial, no como requisitos de implementación o QA. No se modifican las restantes decisiones, composición, identidad, copy, cobertura ni puertas de aceptación. Véase [expediente de reconciliación](development/work-packages/EXEC-002/DEC-WEB-QA-RECON-001.md).
**Identifier:** TGCV-WEB-EXPLORE-001  
**Version:** 2.5 · 2026-12-14<br>
**Status:** Approved visual and technical reference. Full WP acceptance and publication remain pending.

## Referencia vigente · 2026-12-14

[Dirección approved AJ-04 and AJ-05](development/TGCV_WEB_DEVELOPMENT_DECISION_REGISTER.md#aj-01-a-aj-05). The bilingual implementation at 159b177f is the current visual and technical reference. PT1.2 acceptance and integration remain pending.

## DEC-WEB-DESIGN-REF-001 · 2026-12-14

AJ-04. Through 40rem, inset the rounded closing panel by the same 22px as the mobile page gutter. Keep centred content and three destinations. AJ-05. The integration heading follows [ES](TGCV_WEB_EXPLORE_COPY_v2.0.md#una-perspectiva-integrada-permite-orientar-la-transformación) and [EN](TGCV_WEB_EXPLORE_COPY_v2.0.md#an-integrated-perspective-enables-us-to-guide-transformation) in Copy 2.1. This heading supersedes the original v2.9 artwork. The remaining bilingual page follows accae751.

## DEC-WEB-TYPOGRAPHY-001

The accepted v2.9 design takes precedence over the historical mockup. Reserve the landscape area in the split hero. Release the short lead measure when stacked. Keep diagram geometry independent of prose width and adapt narrow labels to available space. [P1–P5](development/TGCV_WEB_TECHNICAL_BASELINE.md#dec-web-typography-001).

## DEC-WEB-RESPONSIVE-001 · 2026-12-14

The [approved v2.9 composition](design/explora-v2.9/TGCV-Explora-Experience-v2.9.md) and bilingual implementation at 4e69ed5e supersede the earlier mockup below. Keep the stacked, centred hero at 768px and below. Apply the [shared grid](development/TGCV_WEB_TECHNICAL_BASELINE.md) to the concept group and footer. Preserve diagram-specific reflow and reading order.

## 1. Purpose and authority
Explora extends Home through discovery of a new perspective: not only transforming systems, but changing the transformations within their reach. Audience: interested visitors and systems practitioners. Keep Home-like length, density, typography and shared layout. This specification and [Copy v2.1](TGCV_WEB_EXPLORE_COPY_v2.0.md) govern the page under Content Blueprint P02 §13 and DEC-WEB-PT1.2-001. Preserve the [2 December manuscripts](archive/2026-12-02_pre-five-menu-architecture/) and [4 December snapshots](archive/2026-12-04/) unchanged. Scientific meaning and evidence constraints remain authoritative.

## 2. Composition
Reference: full-page Spanish mockup approved by Dirección in the conversation of 13 December 2026 (image generation ID 5f32ba06-4e7a-4e65-a491-97433e18eb81). The image itself is not deposited by this commit; the following is its implementation contract. Reuse actual PT1.1 header/footer and identity from d82330cd8b396030c664c5fea8a5e271dba83463, not the mockup's inaccurate wordmark/descriptor. IBM Plex Sans, shared tokens TG #176B78, CV #9C542F, neutral surfaces, dark text. Desktop: generous horizontal margins, compact editorial rows with text left and diagrams right; restrained separators, no dense card grid. Hero split with a quiet landscape/path metaphor on the right, no implication of experimental evidence; asset provenance/licensing must be verified, or use an original equivalent illustration. Mobile: stack text before visual, retain comparison simultaneously where legible, otherwise stack without losing labels; no horizontal overflow. Keep navigation, language switching and focus behavior shared.

| Block | Composition and visual |
|---|---|
| 1 Hero | Explora label, headline, short paragraph and primary button linking to block 2; landscape/path motif. |
| 2 System | Pale neutral band, left copy, right SVG with system boundary and candidate T1–T4; solid accessible paths and dashed non-accessible path, explicit legend. |
| 3 Two environments | Left copy, two equal comparison panels A/B, same configuration migration and boundary assumptions; only required dependency available/absent differs. Show B after dependency becomes available as a small annotated state, not execution or success. |
| 4 Distinction | Four horizontal levels Accessibility → Execution → Outcome → Value, candidate shown before assessment; short caveat. Add a separate compact branching trajectory diagram across states and transformations, not a fifth stage. |
| 5 Possibilities | Left question and paragraph; right relational SVG linking elements/capabilities, relationships/dependencies, conditions/constraints. Preserve full required Blueprint question as accessible visible copy (short mockup title may precede it). |
| 6 Integration | Four compact concept groupings, subtle separators; distinguish perspective, established discipline, developing capability and complementary applied framework. TGCV is research programme, not TI itself. |
| Closing | Pale band, three text links Investiga, Aprende, Experimenta; only link to available destinations. Shared footer. |

## 3. Assets and interaction
Native SVG diagrams, localized labels, accessible names/descriptions, redundant status coding, readable at small widths. No new Playground, simulator, C10-S Direct Z integration or experiment execution. The migration is a bounded editorial illustration, not C10-S evidence. Required placement: immediately below the A/B migration comparison, a centered text link in the Home style, using the localized Copy label. Activate only when the corresponding demonstrator is available; until then omit the active link (no dead link). No fabricated results. A change in accessibility may open, close or reorganise possibilities; no autonomous change or automatic value implied.

## 4. Acceptance
ES/EN conceptual and visual equivalence; Home links, return, language switch; keyboard/focus, contrast, readable diagrams, responsive desktop/mobile; build and proportionate tests under GOV-003 N3. Retain PT1.1 ordinary QA reservations. One recoverable candidate and integrated return, with localhost instructions. No integration, deployment or PT1.3 authorization. Final visual acceptance follows implementation.


## DEC-WEB-HERO-001 · 2026-12-13
The mountain landscape with existing road and graphic extension of its trajectory is the approved Hero motif, not a generic substitute. Produce a standalone asset faithful to the approved mockup; asset and final visual acceptance pending. Apply the shared Hero family criterion in Master Brief v5.27.

## DEC-WEB-DESIGN-002 · 2026-12-14 — Estándar visual transversal aprobado

Dirección adopta Home v3 (`TGCV-Home-boceto-v3.html`) como referencia visual definitiva y Home y Explora conjuntamente como estándar de look & feel de TGCV Web, aplicable a todas sus páginas con adaptación a su función, incluidas las familias de navegación y contenidos. No es una plantilla rígida. Complementa DEC-WEB-HERO-001 y DEC-WEB-ID-002; prevalece sobre orientaciones visuales anteriores incompatibles, sin alterar la autoridad editorial o científica.

- Hero con una imagen representativa aprobada, integrada mediante transición gradual hacia el texto, composición responsive y legibilidad; preservar activos originales y sus condiciones de uso.
- IBM Plex Sans, titulares contundentes, jerarquía clara, mismo peso y tamaño en las dos frases del Hero de Home, diferenciadas por color corporativo.
- Composición compacta, aprovechamiento horizontal, espaciado proporcionado, transiciones naturales y fondos suaves selectivos; evitar repetición monótona, decoración redundante y tarjetas innecesarias.
- Iconografía SVG compartida; los cuatro conceptos de Home reutilizan exactamente layers, gear, brain y target de Explora (tres primeros TG, último CV).
- CTA editoriales con flecha a la derecha y subrayado en hover/foco; botones reservados para acciones principales. No activar destinos pendientes.
- Footer legible, identidad y descripción con mayor anchura (aproximadamente 40 % en escritorio), adaptación responsive. El Footer compartido reutiliza el componente Brand de la cabecera con L1 y el descriptor de la página en dos líneas (DEC-WEB-IDENTITY-003). Solo se adaptan escala y espaciado.
- Accesibilidad, contraste, teclado, foco, equivalencia ES/EN y recursos optimizados; diagramas funcionales, no evidencia científica por sí mismos.

Home: Hero #F7F7F4; ¿Por qué TGCV? #EEF4F3; Cuatro conceptos #FFFFFF; ¿Qué nuevas posibilidades pueden abrirse? #FBF5EE (arena suave); Ámbitos para descubrir oportunidades #FFFFFF; Descubre TGCV #EEF4F3; Footer #E9ECE9. Esta distribución es específica de Home; las demás páginas adaptan el lenguaje visual a su contenido.

**Invariancia editorial y funcional:** conservar literalmente textos, títulos, traducciones, imágenes aprobadas, orden de secciones, CTA y destinos, funcionalidades y arquitectura. Mantener texto y espacio previsto para Playground, sin anticipar integración experimental. El HTML es referencia visual, no sustituto de Astro ni de los recursos corporativos originales.

**Estado:** decisión estratégica aprobada y vigente desde 2026-12-14. Referencia de Explora: candidato `deacad3f44da93c361fee6663e0d7db1f929940e`. Custodia íntegra del HTML en TGCV-Evidence, manifiesto SHA-256, recuperación remota, implementación integrada Home ES/EN, capturas, pruebas proporcionadas e invariancia y seguimiento corresponden al mandato Codex ya autorizado. No se declaran realizados por este registro. Sin nuevo WP, reapertura PT1.1, integración protegida, publicación, despliegue ni inicio PT1.3. Aplicar GOV-003 y preservar reservas QA vigentes.

## DEC-WEB-DESIGN-REF-002 · Ajustes AJ-06–AJ-09 · 2026-12-15

Aprobados por Dirección tras revisión localhost. Esta enmienda prevalece sobre referencias anteriores incompatibles; conserva los bocetos históricos.

- AJ-06: retirar CTA de desplazamiento inmediato del Hero de Explora e Investiga en ES/EN; conservar los dos CTA de Home. En futuras páginas principales, usar CTA Hero solo cuando aporte navegación significativa.
- AJ-07: Hero Investiga integrado como Explora, fondo y degradado lateral en escritorio, apilado centrado y degradado vertical en móvil; preservar activo original, ajustar encuadre sin alterar el archivo. Aplicar este criterio a futuras páginas principales.
- AJ-08/AJ-09: cinco invitaciones de Investiga en TG #176B78, peso 600, flecha editorial. Mientras no existan destinos autorizados, texto no interactivo sin subrayado, href ni foco; al activar destinos reales, subrayado en hover/foco conforme al criterio común. No inventar destinos.
- Preservar restantes contenidos, diagramas, identidad, Header, Footer y Home. Candidato de ajuste `489da9fba9f8343225237cb1ccad962178d9d1fd`, rama `web/pt1-3-investiga`; revisión visual y pruebas proporcionadas pendientes. No implica cierre, integración o publicación. Sin Codex.


## DEC-WEB-DESIGN-REF-003 · Consolidación de ajustes PT1.4 · 2026-12-15

AJ-10 (ampliado): en Home, Explora, Investiga y Aprende, ES/EN, título y texto Hero deben quedar fuera de la zona fotográfica visible que interfiera con su lectura. En disposición horizontal, referencia técnica de texto hasta 46% e imagen 50%, degradado lateral; en móvil, apilado y degradado vertical conforme a cada diseño aprobado, imagen a ancho completo. Conservar activos, CTA propios de Home y ausencia de CTA redundantes en las otras páginas. El resultado visual prevalece sobre porcentajes CSS; aplicar a futuras páginas principales.

AJ-12: CTA de navegación editorial con texto y flecha sin subrayado en reposo; subrayado al hover/foco y foco visible. AJ-13: activar Aprende/Learn desde Home, Explora e Investiga hacia /aprende/ y /en/learn/ respectivamente; no habilitar destinos aún inexistentes ni enlaces conceptuales específicos sin ruta autorizada.

AJ-15 (identificador asignado para trazabilidad): Hero Explora con el mismo tratamiento que Investiga y Aprende: TG #176B78, IBM Plex Sans, peso 600, tamaño responsive, interlineado y espaciado equivalentes. Home conserva su título singular bicolor.

Estado: requisitos solicitados por Dirección y persistidos para prevenir regresiones; aceptación visual final pendiente. Candidatos técnicos sucesivos 5a55d60fef0d2c23d8d04dbb66419380410eaec3, 838ef4b159e77a3c014ac5bd8ddcbde15c41bc5a y 6e1415bf8b15c0d2350535919d4540b1593486d3 (rama web/pt1-4-aprende). No acreditan QA, cierre de WP, integración protegida ni publicación. Esta enmienda prevalece sobre especificaciones anteriores incompatibles; conservar las referencias históricas.

### DEC-WEB-THEME-001 · Consolidación de correctivos y no regresión · 2026-12-15

Explora: superficies TG/CV temáticas, SVG y etiquetas legibles, paneles de dependencias y estados diferenciados. Las cuatro tarjetas Accesibilidad/Ejecución/Resultado/Valor conservan composición y semántica; en oscuro las dos TG usan fondo #20363b y borde #638f95; las dos CV fondo #49362b y borde #a77a60, iconos CV mediante token temático. Correctivo 0ca8ca325ffb4dd5f7f13d7b8b9877e0487ec6ea. Verificar los cuatro bloques y diagramas en escritorio/móvil ES/EN.

Candidato temático `web/theme-001` en `0903c7ee020c4d89bb9d79cbf65ed7d9465a7747`. Mantener modo claro aprobado. Validación final pendiente; no implica integración ni publicación.

### PT1.7-COR-001 · Contraste temático Explora / Explore · 2026-12-19

Correctivo técnico de no regresión detectado en revisión transversal (run 50446520063): la leyenda «Transformación no accesible» y el enlace del cuarto concepto «Construcción de valor» (y equivalentes ingleses) deben utilizar el token de color CV temático existente `--color-cv`, no un literal terracota que prevalezca en oscuro. Mantener claro #9c542f; aplicar oscuro #e6ad89 sobre las superficies existentes #20363b y #20262c respectivamente. No modificar copy, semántica, enlaces, composición, iconografía o tema claro. Verificar contraste WCAG AA y equivalencia ES/EN, ambos temas, escritorio/tableta/móvil en los tres motores. Ratios calculadas 6,48:1 y 7,78:1; validación en navegador pendiente. Candidato 9977fccecfb4f0b35b4ec016628c33de3c71d5a2; expediente [PT1.7-REVIEW-001](development/work-packages/EXEC-002/PT1.7-REVIEW-001.md). Registro correctivo, no nueva aceptación de diseño ni autorización de publicación.


## DEC-WEB-CTA-EXPLORA-PT5.1-001 · 2026-12-22

Dirección autoriza rectificar únicamente el destino del CTA bajo el diagrama A/B en Explora: «Experimenta cómo cambian las posibilidades de transformación →» / «Experiment with how transformation possibilities change →» apunta ahora a `/experimenta/#demonstrator` / `/en/experiment/#demonstrator`, directamente al Demostrador Integrado TGCV ya aceptado. Sustituye la decisión anterior que enlazaba al Playground de Home; este último permanece intacto y diferenciado como experiencia introductoria. No cambian copy, estilo, ubicación, CTA de cierre ni rutas. [Candidato a92c9a1c](https://github.com/jcarmonabastida-pixel/TGCV/commit/a92c9a1cfe1c5bc5157e4cf37059fb9529c19379) integrado por fast-forward verificado desde 862830e9, dos archivos (componente ES/EN compartido y prueba E2E actualizada), sin nueva ejecución de QA. Verificación focalizada en la compilación privada PT5.1, pendiente de recepción. No se toca main, publicación ni gates.
