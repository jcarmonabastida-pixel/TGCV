# TGCV Web Investigate Experience v1.0

## DEC-WEB-CTA-EXPERIMENTA-001 · Enmienda definitiva aprobada (2026-12-18)

Los CTA de las secciones previas al footer de Home, Explora, Investiga y Aprende se expresan en imperativo (segunda persona del singular en ES), al igual que sus invitaciones descriptivas. Se conserva la equivalencia editorial y funcional EN. La etiqueta «Prueba el demostrador» / «Try the demonstrator» invita a la experiencia funcional y evita repetir Experimenta / Experiment. Correctivo aceptado y cerrado el 2026-12-18; incorporado a la referencia acumulativa `web/integration-current-001` en [1b1b848eaf6f4e06351708eec7837afca5ce30df](https://github.com/jcarmonabastida-pixel/TGCV/commit/1b1b848eaf6f4e06351708eec7837afca5ce30df). [Acta de decisión](development/work-packages/EXEC-002/DEC-WEB-CTA-EXPERIMENTA-001.md) y validación focalizada [50363986805](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50363986805) (243 PASS, 0 FAIL, 0 omisiones), más revisión visual conforme de Dirección. Prevalece sobre las referencias anteriores incompatibles; no acredita el motor, la guía ni la publicación.

Los tres CTA del cierre son «Accede al conocimiento →», «Prueba el demostrador →» y «Participa →» (EN: «Access knowledge →», «Try the demonstrator →», «Take part →»). Experimenta conserva su enlace localizado a `/experimenta/` o `/en/experiment/`; Conecta permanece pendiente. Se preservan las descripciones y destinos aprobados. En cada fila, los títulos se alinean arriba y los CTA se anclan al mismo nivel mediante descripciones de altura flexible; no igualar los textos artificialmente ni fijar alturas. En móvil se conserva la separación natural. Mantener la composición responsive, flecha, tratamiento editorial, foco visible y estados de navegación existentes.

## Lectura normativa consolidada · DEC-WEB-QA-RECON-001 · 2026-12-15

Dirección aprueba preservar el diseño revisado y distinguir requisitos vigentes de antecedentes. Las enmiendas aprobadas prevalecen únicamente en las materias que modifican; el resto de requisitos permanece aplicable. En particular, DEC-WEB-NAV-002 sustituye las disposiciones históricas sobre el desplegable global Aprende/Learn por un enlace directo ES/EN; no afecta a los controles documentales propios de Starlight. AJ-13 sustituye los destinos provisionales de Aprende en Home, Explora e Investiga por /aprende/ y /en/learn/. AJ-14 fija el título Home «De las posibilidades al valor» / «From possibilities to value» sin punto final. AJ-12 conserva foco visible y subrayado al hover/foco. Las referencias anteriores incompatibles se conservan exclusivamente como historial, no como requisitos de implementación o QA. No se modifican las restantes decisiones, composición, identidad, copy, cobertura ni puertas de aceptación. Véase [expediente de reconciliación](development/work-packages/EXEC-002/DEC-WEB-QA-RECON-001.md).

**Estado:** aprobado por Dirección (DEC-WEB-PT1.3-DESIGN-001), con enmienda DEC-WEB-DESIGN-REF-002.

## 1. Autoridad y referencias protegidas

- Base técnica Home y Explora: `159b177f9438c742e297cf45b60be25d7cc4191a`, rama `web/design-ref-001`.
- Consolidación documental: `bc965d2d462ad026c670209ee95b032746bf9675`.
- Master Brief 5.34; Home Experience 3.71; Explore Experience 2.5; Content Blueprint 9.11; IA 8.12. Aplicar Technical Baseline, Acceptance Criteria, P1–P5, DEC-WEB-DESIGN-REF-001 y COR-001, DEC-WEB-TYPOGRAPHY-001, DEC-WEB-RESPONSIVE-001 y sus correcciones vigentes.
- Referencia editorial y compositiva: `TGCV-Investiga-boceto-v2.html` y `TGCV_WEB_INVESTIGATE_COPY_v1.0.md`.
- Candidato visual y técnico a preservar: `8d5bacc713b8fa7097f48da3e82d1a112663291a`, árbol `7febc52586f588406274ee68e0566f848ff61c8c`.
- El Footer transversal del candidato, derivado del Footer de Home, se conserva íntegro; su aceptación integral no se presume.

La documentación transversal prevalece sobre el CSS del boceto. El candidato conserva las soluciones técnicas y visuales válidas; no es autoridad para cambiar el manuscrito. Ante conflicto entre documentos o decisiones, detener únicamente el cambio afectado y elevarlo a Dirección.

## 2. Propósito y experiencia

Home abre posibilidades; Explora desarrolla la perspectiva; Investiga profundiza en sus fundamentos, mecanismos, métodos y evidencias. La profundidad intelectual y visual no implica más densidad, tarjetas ni decoración. Los títulos enunciativos forman una secuencia narrativa. La landing Astro ofrece síntesis; Starlight alberga el desarrollo científico detallado.

## 3. Composición de referencia

| Bloque | Composición | Superficie de referencia | Elementos preservados |
|---|---|---|---|
| Hero | Texto e imagen lateral; apilado centrado | #F7F7F4 | Etiqueta, H1, párrafo, imagen de hoja integrada con degradado |
| Objeto | Texto y diagrama lateral | #EEF4F3 | Tres párrafos; configuraciones A/B |
| Mecanismos | Introducción de ancho útil y cinco elementos equivalentes | Blanco | 3 + 2 centrados, iconos, separadores finos |
| Métodos | Texto y diagrama lateral | #F7F7F4 | Ciclo de cuatro etapas y realimentación; invitación editorial |
| Evidencia | Introducción y cuatro elementos | #FBF5EE | Dos párrafos originales; iconos; invitación editorial |
| Programa | Introducción y tres elementos | Blanco | Dos párrafos; iconos |
| Continuidad | Cierre editorial en superficie suave | #EEF4F3 | Tres invitaciones aprobadas del boceto; verificar destinos IA |
| Footer | Componente común | Token de superficie del Footer | L1, descriptor, columnas, textos, destinos y medidas del candidato |

No introducir fondos individuales, tarjetas adicionales ni ornamentos. Conservar ritmo vertical, anchuras útiles, jerarquía, alineación y proporciones del candidato, salvo el reflujo natural por restauración del manuscrito. Los colores de la tabla son referencias del boceto; utilizar tokens efectivos compartidos, no duplicarlos ni redefinirlos localmente.

## 4. Identidad, tipografía y activos

Reutilizar Header, Footer, SiteLayout, Container, navegación e internacionalización existentes. IBM Plex Sans y escalas vigentes; TG #176B78, CV #9C542F, monograma L1 y descriptor compartidos. No copiar dimensiones aproximadas del HTML ni alterar componentes comunes para resolver necesidades locales. Mantener el estado activo de Investiga, el selector ES/EN y el menú accesible.

Hero: conservar `web/public/images/hero-investiga.webp` del candidato, hoja reconocible con intervención gráfica conceptual. No regenerar, recortar arbitrariamente ni sustituir. La identidad binaria con el pack original y su procedencia deberán acreditarse antes de aceptación definitiva. Imagen íntegra al apilar; texto alternativo según función y criterio accesible compartido.

Iconos: conservar los SVG efectivos del candidato y su escala, trazo, alineación y color. Mecanismos: búsqueda, red, bifurcación, capas, objetivo. Evidencia: libro, matraz, gráfico, búsqueda de límites. Programa: ciclo, inteligencia, objetivo. El significado no depende exclusivamente del color. Los iconos redundantes con texto son decorativos para tecnología asistiva. No sustituir por emojis o bibliotecas nuevas.

## 5. Diagramas

Configuraciones A/B: mismo sistema S, cuatro transformaciones T1–T4. A: T1/T2 accesibles; B: T1/T3/T4 accesibles. T2 deja de ser accesible; T3/T4 pasan a serlo. Líneas y nodos continuos/discontinuos distinguen accesibilidad; no representar expansión necesariamente monótona. Ejemplo conceptual, no resultado experimental. Preservar el SVG del candidato y equivalencia ES/EN.

Método: conceptos y fundamentos → formalización y modelos → hipótesis contrastables → experimentos y evaluación; realimentación hacia fundamentos. Preservar legibilidad, flechas, orden, descripción textual y localización. No convertirlo en una secuencia científica rígida ni en una afirmación de validación empírica.

## 6. Responsive y accesibilidad

Aplicar cortes generales 640/1024 px conforme a los operadores exactos de la implementación canónica; no inferirlos del boceto. Conservar el corte de Hero del candidato (verificar valor efectivo, referencia de diseño 768 px). Hero lateral con ancho suficiente, apilado centrado e imagen íntegra cuando corresponda. Secciones de desarrollo alineadas a la izquierda; diagramas adaptativos sin pérdida de contenido.

| Grupo | Escritorio | Tableta | Móvil |
|---|---|---|---|
| Cinco mecanismos | 3 + 2 centrados | 2 + 2 + 1 centrado | 1 columna |
| Cuatro ámbitos | 4 | 2 + 2 | 1 columna |
| Tres líneas / invitaciones | 3 | Conservar patrón compartido y centrado de elementos equivalentes; referencia boceto 2 + 1 | 1 columna |
| Footer | 4 proporcionadas | 2 | 1 |

No crear jerarquía implícita entre elementos equivalentes. Conservar ancho útil y márgenes móviles; no reducir artificialmente fuente. Aplicar criterios de foco visible, teclado, contraste, orden semántico, enlace de salto, zoom/reflujo, nombres accesibles, idioma y textos alternativos. No declarar conformidad WCAG completa por pruebas automatizadas.

## 7. Navegación y cierre

Hero sin CTA de desplazamiento inmediato. Mantener intención de profundización científica en secciones 4 y 5 y participación en el cierre. Los tres bloques Aprende, Experimenta y Conecta del boceto constituyen la referencia compositiva. Resolver con Dirección la correspondencia exacta con las dos acciones de IA 8.12 antes de cambiar el cierre del candidato. No crear destinos ficticios, enlaces rotos ni avisos temporales como contenido definitivo. Mantener rutas ES/EN existentes y Footer intacto.

## 8. Reconciliación delimitada

| Elemento | Decisión aprobada |
|---|---|
| Siete titulares y composición general | Preservar |
| Imagen de hoja, SVG e iconos | Preservar candidato |
| Párrafo experimental añadido | Eliminar conforme a Copy |
| Invitaciones interiores omitidas | Recuperar intención editorial; activar solo destinos válidos |
| Cierre de dos bloques del candidato | Restituir tres bloques aprobados del boceto; verificar destinos IA |
| Footer transversal | Preservar sin cambios |
| Home y Explora | Proteger contra regresiones |

## 9. Puerta de aceptación y no regresión

Antes de corregir: fijar SHA, árbol, inventario, capturas y resultados del candidato. Comparar después el diff y capturas ES/EN de 1440, 768 y 390 px, además de ambos lados de los cortes efectivos. Verificar que las únicas diferencias visuales de Investiga sean las derivadas del contenido reconciliado y el cierre expresamente autorizado. Comparar Home y Explora completas con el candidato, incluido Footer, y exigir identidad fuera de cambios autorizados. No modificar CSS compartido, identidad ni activos para ajustes editoriales.

Ejecutar pruebas proporcionadas, registrar resultados y limitaciones. Evidencia previa declarada: 20 unitarias, 36 WebKit, 84 comparaciones Footer, 18 regresiones exteriores al Footer. Chromium y Firefox pendientes; accesibilidad humana pendiente. No ejecutar Actions sin autorización. Mantener AJ-01–AJ-05 aprobados y A8/A9/A10/A13 abiertos. No cerrar PT1.3, integrar ni publicar por este documento.

## 10. Control documental

Tras aprobación de Dirección, persistir Copy y Experience reconciliados en rama documental, actualizar referencias cruzadas y registro de decisiones, verificar recuperación remota y fijar revisión exacta para Codex. Registrar toda desviación de contenido o diseño antes de implementarla. No confundir propuesta documental con aprobación o persistencia efectiva.

## DEC-WEB-DESIGN-REF-002 · Ajustes AJ-06–AJ-09 · 2026-12-15

Aprobados por Dirección tras revisión localhost. Esta enmienda prevalece sobre referencias anteriores incompatibles; conserva los bocetos históricos.

- AJ-06: retirar CTA de desplazamiento inmediato del Hero de Explora e Investiga en ES/EN; conservar los dos CTA de Home. En futuras páginas principales, usar CTA Hero solo cuando aporte navegación significativa.
- AJ-07: Hero Investiga integrado como Explora, fondo y degradado lateral en escritorio, apilado centrado y degradado vertical en móvil; preservar activo original, ajustar encuadre sin alterar el archivo. Aplicar este criterio a futuras páginas principales.
- AJ-08/AJ-09: cinco invitaciones de Investiga en TG #176B78, peso 600, flecha editorial. Mientras no existan destinos autorizados, texto no interactivo sin subrayado, href ni foco; al activar destinos reales, subrayado en hover/foco conforme al criterio común. No inventar destinos.
- Preservar restantes contenidos, diagramas, identidad, Header, Footer y Home. Candidato de ajuste `489da9fba9f8343225237cb1ccad962178d9d1fd`, rama `web/pt1-3-investiga`; revisión visual y pruebas proporcionadas pendientes. No implica cierre, integración o publicación. Sin Codex.


## DEC-WEB-DESIGN-REF-003 · Consolidación de ajustes PT1.4 · 2026-12-15

AJ-10 (ampliado): en Home, Explora, Investiga y Aprende, ES/EN, título y texto Hero deben quedar fuera de la zona fotográfica visible que interfiera con su lectura. En disposición horizontal, referencia técnica de texto hasta 46% e imagen 50%, degradado lateral; en móvil, apilado y degradado vertical conforme a cada diseño aprobado, imagen a ancho completo. Conservar activos, CTA propios de Home y ausencia de CTA redundantes en las otras páginas. El resultado visual prevalece sobre porcentajes CSS; aplicar a futuras páginas principales.

AJ-12: CTA de navegación editorial con texto y flecha sin subrayado en reposo; subrayado al hover/foco y foco visible. AJ-13: activar Aprende/Learn desde Home, Explora e Investiga hacia /aprende/ y /en/learn/ respectivamente; no habilitar destinos aún inexistentes ni enlaces conceptuales específicos sin ruta autorizada.

Estado: requisitos solicitados por Dirección y persistidos para prevenir regresiones; aceptación visual final pendiente. Candidatos técnicos sucesivos 5a55d60fef0d2c23d8d04dbb66419380410eaec3, 838ef4b159e77a3c014ac5bd8ddcbde15c41bc5a y 6e1415bf8b15c0d2350535919d4540b1593486d3 (rama web/pt1-4-aprende). No acreditan QA, cierre de WP, integración protegida ni publicación. Esta enmienda prevalece sobre especificaciones anteriores incompatibles; conservar las referencias históricas.

### DEC-WEB-THEME-001 · Consolidación de correctivos y no regresión · 2026-12-15

Investiga: superficies y separadores temáticos; en ResearchDiagram, etiquetas T1–T4 con color de texto y S con color de fondo sobre nodo TG luminoso; conservar líneas continuas/discontinuas, geometría y significado. Correctivo 0903c7ee020c4d89bb9d79cbf65ed7d9465a7747. Verificar legibilidad de ambas configuraciones ES/EN en escritorio/móvil.

Candidato temático `web/theme-001` en `0903c7ee020c4d89bb9d79cbf65ed7d9465a7747`. Mantener modo claro aprobado. Validación final pendiente; no implica integración ni publicación.


## DEC-WEB-STARLIGHT-003 · CTA Hero Investiga (2026-12-17)

Decisión aprobada: sustituir «Descubre la investigación» / «Explore the research» por «Conoce la investigación» / «Get to know the research», conservando flecha, estilo, posición y destino de la introducción de Investigación en Starlight ES/EN. Prevalece sobre copy anterior del CTA Hero. Candidato `33298f5fb3429af48699f4ab27467a8cac171de4`; QA renderizada pendiente.
