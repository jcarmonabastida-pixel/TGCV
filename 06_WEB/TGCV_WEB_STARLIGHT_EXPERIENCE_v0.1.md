# TGCV — Starlight Experience v0.1

## Consolidación vigente · PT2.2-COR-008-A · aceptación de diseño por Dirección · 2026-12-15

Referencia congelada: [c23bdea423d8045439df37242de631ab2f09cf0b](https://github.com/jcarmonabastida-pixel/TGCV/commit/c23bdea423d8045439df37242de631ab2f09cf0b), rama web/pt2-2-cor-008. Dirección da por bueno el diseño y AJ-18–22 tras revisiones sucesivas y comprobación real final ES escritorio y móvil 390×844. No reabrir diseño salvo defecto acreditado. Esta consolidación prevalece sobre estados de diseño pendientes y expectativas incompatibles anteriores, sin eliminar historial ni levantar puertas editoriales, técnicas o de publicación.

- AJ-16/17: identidad única, monograma bicolor en claro y negativo en oscuro; navegación global plana DEC-WEB-NAV-002, idioma equivalente, sin duplicación de identidad ni selector.
- Arquitectura: escritorio con dos filas de cabecera y tres columnas (árbol documental, lectura, índice contextual). Tableta/móvil con dos filas de cabecera y tercera banda visual intradocumental «En esta página»/«On this page» cuando el índice lateral se colapsa. Fila 1 identidad, idioma y navegación global (hamburguesa compacta); fila 2 Biblioteca/Library, apariencia, búsqueda y control del árbol documental cuando corresponda. Tres funciones independientes: navegación global, árbol documental, índice del documento. No confundir tercera banda con tercera fila de cabecera.
- AJ-18: lupa y texto juntos a la izquierda, atajo Ctrl+K a la derecha dentro del marco visual en tamaños amplios; atajo fuera del nombre accesible del botón, no interactivo, oculto en compacto cuando corresponde; conservar búsqueda nativa Pagefind, apertura por teclado, resultados del idioma activo, Escape y retorno del foco (RF-03/04). Separación lupa/texto <=16 CSS px en tamaños amplios según prueba vigente.
- AJ-19: índice oscuro legible, contraste de texto >=4.5:1; conservar estados activo/inactivo y foco. QA específico favorable; valores individuales pendientes de recuperación.
- AJ-20: descriptor en dos líneas a 360 y 390 px, sin recortes ni colisiones; monograma 32 px hasta 1024 px; hasta 352 px descriptor visualmente oculto con acceso semántico. Preservar identidad y tipografía.
- AJ-21: Claro/Oscuro/Automático y equivalentes EN, etiqueta completa, preferencia persistente única, automático sigue sistema, sin duplicación ni interferencia con controles.
- AJ-22: superficie cromática de fila corporativa móvil cubre margen útil derecho, sin desplazar controles ni invadir segunda fila; conservar composición aceptada, sin desbordamiento ni solapamiento.
- No regresión: preservar contenidos, figuras originales y variantes temáticas, jerarquía, títulos sin ordinales en Fundamentos, TG/CV semántico (COR-003), rutas y enlaces autorizados, footer, teclado/foco y navegación independiente RF-08. Mantener pruebas anteriores y añadir controles ante defectos acreditados; no relajar axe ni sustituir inspección humana por geometría.
- Matriz obligatoria: ES/EN, claro/oscuro y automático según control, 1440×900, 1152×900, 900×1152, 390×844, 360×800; Chromium/Firefox/WebKit. Mantener validación de tres tipos documentales prevista en PT2.1. Comprobar geometría real de elementos, cobertura de superficie respecto al viewport útil, ausencia de invasión de filas y reflujo. Build/preview para búsqueda real.

Evidencia: COR-006 144/144; reconciliación general previa 852 PASS/48 omisiones justificadas (run 49569394942, candidato anterior); COR-007 180/180 (49596342356); COR-008 198/198 (49608032173); COR-008-A 198/198, 66 por motor, cero fallos/omisiones, SHA exacto confirmado (run [49611215788](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/49611215788)). Aceptación de diseño no equivale a certificación WCAG, aceptación editorial del corpus ni cierre PT2.2. Pendientes comprobación humana EN final, recuperación de ratios y evidencias, regresión full del SHA congelado, custodia, integración autorizada y TRACK. No modificar main ni publicar por esta decisión.


## Lectura normativa consolidada · DEC-WEB-QA-RECON-001 · 2026-12-15

Dirección aprueba preservar el diseño revisado y distinguir requisitos vigentes de antecedentes. Las enmiendas aprobadas prevalecen únicamente en las materias que modifican; el resto de requisitos permanece aplicable. En particular, DEC-WEB-NAV-002 sustituye las disposiciones históricas sobre el desplegable global Aprende/Learn por un enlace directo ES/EN; no afecta a los controles documentales propios de Starlight. AJ-13 sustituye los destinos provisionales de Aprende en Home, Explora e Investiga por /aprende/ y /en/learn/. AJ-14 fija el título Home «De las posibilidades al valor» / «From possibilities to value» sin punto final. AJ-12 conserva foco visible y subrayado al hover/foco. Las referencias anteriores incompatibles se conservan exclusivamente como historial, no como requisitos de implementación o QA. No se modifican las restantes decisiones, composición, identidad, copy, cobertura ni puertas de aceptación. Véase [expediente de reconciliación](development/work-packages/EXEC-002/DEC-WEB-QA-RECON-001.md).

**Fecha:** 2026-12-15  
**Estado:** referencia de diseño aceptada por Dirección; implementación y aceptación técnica pendientes.  
**Decisión:** DEC-WEB-PT2.1-DESIGN-001  
**Referencia visual:** TGCV-Starlight-boceto-v0.1.html, revisado por Dirección.  
**Fuentes:** Information Architecture §29 y enmiendas vigentes; Master Brief; EXEC-003; Work Packages PT2.1–PT2.8; DEC-WEB-NAV-002, DEC-WEB-ICON-001, DEC-WEB-DESIGN-COLOR-001 y DEC-WEB-DESIGN-REF-003.

## 1. Propósito y alcance

Una plataforma Astro, dos familias de presentación. Starlight es la experiencia de lectura y consulta en profundidad, no una web independiente ni una segunda fuente editorial. Reutilizar la integración existente y sus versiones fijadas; no reinstalar ni actualizar dependencias sin necesidad justificada.

## 2. Identidad compartida

Reutilizar monograma L1 original, descriptor bilingüe en dos líneas, separador vertical, IBM Plex Sans y tokens corporativos. Cabecera y Footer comunes, adaptados mediante componentes compatibles. Cinco destinos principales planos: Explora / Investiga / Aprende / Experimenta / Conecta; Explore / Investigate / Learn / Experiment / Connect. Sin menú corporativo paralelo ni enlaces ficticios. Mantener el comportamiento de idioma y foco compartido. TG #176B78, CV #9C542F, blanco de lectura, mist #EEF4F3 para navegación contextual, sand #FBF5EE para notas pertinentes, texto neutro. Aplicar regla cromática de fundamentos y distinción entre iconos convencionales y diagramas conceptuales. No imponer Hero fotográfico a documentos de lectura.

## 3. Composición

Escritorio: cabecera global, barra izquierda de navegación documental, columna central blanca y barra derecha con índice del documento. Referencia del boceto: columnas laterales 270 y 220 px, contenido máximo 900 px incluyendo padding, texto base 16 px/1.65, H1 TG peso 600 tamaño fluido 28–40 px, separador corto 48 px, H2 24 px. Son referencias visuales, no dimensiones rígidas: priorizar legibilidad, espacio para fórmulas, tablas y diagramas y ausencia de desbordamiento. Mantener migas contextuales, jerarquía semántica y navegación anterior/siguiente según secuencia editorial real.

## 4. Navegación documental

Árbol agrupado por corpus, documento activo identificable visual y semánticamente. Fundamentos: cuatro conceptos; Investigación: arquitectura y contenidos según PT2.3; Libro: estructura editorial según PT2.4 y SP2-IE. Lecturas, guías, evidencias y legal se incorporan según sus paquetes y destinos autorizados. No duplicar definiciones ni crear enlaces a páginas inexistentes. Índice interno generado de encabezados reales. Búsqueda Starlight/Pagefind del corpus autorizado, con resultados y navegación accesibles y tratamiento ES/EN; no confundir filtrado de títulos del prototipo con búsqueda real. URLs estables, conservar prefijo de biblioteca previsto en IA §29.5; contrato exacto de rutas y correspondencias se comprobará antes de activar CTA. Selector de idioma conserva documento equivalente cuando existe, sin simular traducciones.

## 5. Responsive y accesibilidad

En escritorio amplio tres columnas; en tamaños intermedios reducir columnas sin perder acceso al índice; en móvil lectura de una columna, menú documental e índice accesibles mediante controles desplegables. Conservar acceso a navegación global también en móvil. La cabecera sticky del boceto es orientativa y no sustituye el comportamiento global aprobado; evitar ocultar foco o anclas. Validar 1440×900, 1152×900, 900×1152, 390×844 y 360×800 en ambos idiomas, tres tipos de documento. Teclado, salto a contenido, foco visible, estados expandidos, nombres accesibles, contraste, reflujo, zoom, lectura de tablas y diagramas. Enlaces editoriales sin subrayado en reposo cuando su identificación sea inequívoca; hover/foco subrayados; enlaces dentro de prosa claramente distinguibles. No declarar conformidad WCAG completa por pruebas automáticas.

## 6. Referencia de contenido y límites

Boceto: Pensamiento sistémico (extracto Learn Copy v1.0), Las posibilidades de transformación también cambian (extracto Investigate Copy v1.0), Valor Transformacional · Parte I (estructura, no manuscrito). No son corpus completos. El HTML representa navegación de tres ejemplos, selector ES/EN, índice, paginación y filtro local; cabecera y Footer simulados, otros fundamentos no navegables, índice oculto en tamaños intermedios y fuente dependiente del entorno. Estas limitaciones no son requisitos del producto. No publicar contenido provisional. Libro: Parte I completa aprobada, capítulos 1–6 ES/EN, síntesis, glosario e ilustraciones; sincronización unidireccional desde fuente editorial y publicación íntegra bilingüe, no parcial.

## 7. Aceptación y secuencia

PT2.1 implementará identidad y navegación sobre Starlight existente, con tres documentos de prueba delimitados, build y rutas comprobados, sin regresiones Astro. Verificar 30 combinaciones representativas (3 documentos × 2 idiomas × 5 viewports), navegación global y contextual, índice, búsqueda, idioma, anterior/siguiente y accesibilidad. Evidencias y aceptación visual de Dirección pendientes. PT2.2 y PT2.3 incorporan corpus de fundamentos e investigación; PT2.4 y SP2-IE integran libro posteriormente. Sin cierre de PT2.1, autorización de publicación, modificación de main ni despacho de Actions por esta decisión. Aplicar GOV-003: cero créditos adicionales, trabajo directo ChatGPT/GitHub y QA proporcionada.



## DEC-WEB-PT2.1-DESIGN-002 · AJ-16 y AJ-17 (2026-12-15)

Dirección confirma la corrección visual de ambos ajustes en el candidato [810661c8](https://github.com/jcarmonabastida-pixel/TGCV/commit/810661c81e2bec9ebaf3a59b50e12e75a589653b). AJ-16: una sola identidad corporativa en la cabecera global; la franja de herramientas Starlight conserva búsqueda y selector de tema sin repetir monograma ni descriptor. AJ-17: modo claro con monograma bicolor y texto oscuro; modo oscuro con monograma negativo original, fondo oscuro, descriptor, separador, navegación y controles con contraste adecuado. Modo automático sigue preferencia del sistema. Aplicar ES/EN y cinco viewports, comprobar foco y ausencia de regresiones en Astro. Confirmación visual de Dirección no equivale a matriz QA completa ni cierre PT2.1.


## DEC-WEB-PT2.1-NAV-001 · Arquitectura documental y contrato de rutas (2026-12-15)

Aprobado por Dirección. Starlight mantiene una biblioteca integrada en Astro, con seis corpus y segmentos técnicos comunes ES/EN. Prefijos ES: `/library/foundations/`, `/library/research/`, `/library/book/`, `/library/readings/`, `/library/guides/`, `/library/legal/`. EN añade `/en` al prefijo ES. Identificadores estables por documento, correspondencia bilingüe explícita, referencias cruzadas del mismo idioma y activación solo de destinos reales autorizados. No confundir rutas provisionales /library/preview/ con rutas definitivas.

- Fundamentos: pensamiento sistémico, ingeniería de sistemas, inteligencia transformacional, construcción de valor.
- Investigación: visión y posicionamiento, concepto y Core, evidencias y preguntas abiertas, impacto y transferencia, mapa de oportunidades, guía de investigación. Las fichas de evidencia pertenecen a este corpus, sin duplicación científica.
- Libro Valor Transformacional / Transformational Value: Parte I (capítulos 1–6, síntesis y reflexión), Partes II y III, anexos, glosario y referencias según fuente editorial aprobada. Integración privada progresiva, publicación pública íntegra bilingüe únicamente.
- Lecturas: artículos y publicaciones autorizados.
- Guías: contribución y demostrador, según sus paquetes.
- Información legal: condiciones, privacidad y licencias autorizadas.

Conexiones: Explora → Fundamentos; Investiga → Investigación y evidencias; Aprende → Fundamentos, Libro y Lecturas; Experimenta → Guías de experiencias; Conecta → Guía de contribución; Footer → Legal y licencias. Una fuente editorial por documento, menú ampliable, búsqueda del corpus autorizado. Validar correspondencia de rutas, enlaces, navegación, búsqueda y ausencia de destinos inexistentes en ambos idiomas. La aprobación no acredita implementación, QA, cierre PT2.1 ni publicación. Siguiente corpus PT2.2 conforme EXEC-003.


## PT2.2-COR-001 · Adaptación temática y terminología (2026-12-15)

Dirección autoriza una intervención agrupada para Fundamentos y la consolidación transversal de estos criterios para Investigación, Libro y demás corpus. Mantener claro, oscuro y automático. La identidad responde a la superficie efectiva: monograma bicolor y descriptor oscuro en superficies claras; monograma negativo original y descriptor claro en superficies oscuras. El footer compartido conserva su superficie clara mientras no se apruebe una variante oscura completa; no hereda el color de texto de la cabecera oscura.

Ilustraciones: preservar los SVG originales y su identidad binaria; generar variantes de presentación oscuras separadas, con idéntica geometría, textos, semántica y relaciones cromáticas TG/CV. Seleccionar según el tema activo de Starlight, no solo la preferencia del sistema. Paleta candidata: fondo #171B20, texto #E6E9EC, TG #83C9D0, CV #E6AD89, superficies TG #20363B y CV #3D2C24. Evitar inversión automática. Los símbolos originales pueden mantenerse sobre soporte neutro claro delimitado hasta acreditar una variante temática equivalente. Verificar contraste, legibilidad, tamaño, cambio de tema, ambos idiomas y cinco viewports; conservar texto alternativo y comprobar tecnologías de asistencia. Aplicar a nuevas ilustraciones mediante variantes derivadas trazables, sin alterar fuentes editoriales.

Terminología: primera mención ES «Inteligencia Transformacional (TI)»; EN «Transformational Intelligence (TI)». Evitar duplicación por traducción. Candidato de implementación [083c8d7e](https://github.com/jcarmonabastida-pixel/TGCV/commit/083c8d7ed659df9225e7ed5e98fb2dbf48943939): 26 variantes oscuras de Fundamentos, selección CSS, corrección de descriptor y redundancia ES. Pendiente de build, revisión visual y accesibilidad; no implica aceptación de PT2.2 ni publicación.


## PT2.2-COR-002 · Coherencia visual y editorial (2026-12-15)

Dirección autoriza sustituir las excepciones provisionales de COR-001: footer oscuro con monograma negativo original, descriptor y textos claros, y cuatro símbolos conceptuales con variantes oscuras derivadas, sin recuadro claro. Mantener originales, geometría, relaciones cromáticas y selección por tema activo; comprobar contraste, foco, iconos sociales, cambio de tema, ES/EN y cinco viewports. La web principal conserva su presentación aprobada.

Fundamentos presenta cuatro perspectivas complementarias para orientar las transformaciones de los sistemas, sin jerarquía ni secuencia obligatoria y distinguiendo disciplinas consolidadas de hipótesis de investigación. TGCV es el programa, no un quinto fundamento. Contextualizar cada diagrama antes de mostrarlo; en Pensamiento Sistémico introducir la red de agua desde el comienzo y relacionar PS-01, PS-02 y PS-03 con inventario/configuración, delimitación y regulación de presión. Mantener fuentes originales y ejemplos pertinentes de los demás conceptos. Aplicar también a Investigación y Libro cuando proceda.

Candidato [8333ea05](https://github.com/jcarmonabastida-pixel/TGCV/commit/8333ea05eb28b08ac88dbb35bf9d985d58f530b1). Pendiente de revisión integral de figuras, build, accesibilidad y aceptación visual/editorial; sin cierre ni publicación.


### Confirmación de Dirección · PT2.2-COR-002 (2026-12-15)

Dirección confirma los ajustes del correctivo («Corregidos») sobre el candidato 8333ea05. Se mantiene la revisión técnica y editorial integral pendiente, incluida la comprobación individual de diagramas restantes. No constituye cierre formal de PT2.2 ni autorización de publicación. Continuar PT2.3 conforme a EXEC-003.

## DEC-WEB-ILL-002 · Autoexplicación y consolidación de Fundamentos

Criterio transversal aprobado por Dirección (2026-12-15): toda ilustración conceptual de TGCV Web debe ser autoexplicativa. Desarrollar las siglas al introducirlas dentro de la propia figura o en una leyenda integrante y visible, conservando la denominación canónica (incluida la inglesa) y una explicación en el idioma de la versión. No depender exclusivamente del texto circundante. Aplicar a nuevas figuras y revisar las existentes antes de aceptación; preservar fuentes originales, equivalencia ES/EN, accesibilidad, legibilidad responsive y temas claro/oscuro. No alterar definiciones científicas ni convertir relaciones analíticas en causalidad demostrada.

Revisión editorial PT2.2: PS contextualiza red de agua, límites, regulación y realimentación, y amplía desde TV-CH-01 v1.20; IS contextualiza IS-01–03 y distingue plan, intento, modificación y evidencia conforme TV-CH-02 v0.6; TI contextualiza IT-01–03, cinco dimensiones candidatas y contraste controlado de información sobre posibilidades según TR-131; CV integra el caso ficticio de clínica v1.1 en el recorrido, elimina duplicación del ciclo y conserva ALIGN, seis fases VCF, VSM, Value Architecture, CCV e IVS exploratorio según VALUE lifecycle v0.4. Se amplía PT2.2-ILL-001 a 16 parejas: IS-04 actividades de ingeniería y realimentación; IT-04 tres distinciones analíticas sin flechas causales; CV-04 arquitectura VALUE con VSM y VCF desarrollados. 32 SVG claros y 32 oscuros. Candidato exacto 6897f7232222f57af10ff7146dbb50abfccacb72, rama web/pt2-1-starlight. Pendiente inspección visual, auditoría de siglas existentes, QA y aceptación integral; no cierre ni publicación.

## DEC-WEB-THEME-001 · Sistema temático global TGCV Web · 2026-12-15

Aprobado por Dirección. Extender claro, oscuro y automático a toda la plataforma Astro/Starlight, ES/EN, mediante una preferencia persistente única compatible con el contrato de Starlight; automático sigue el sistema operativo y sus cambios. Selector accesible y coherente, sin duplicación en Starlight; conservar elección al navegar, cambiar idioma y recargar; evitar destello de tema incorrecto. Centralizar tokens semánticos de superficies, texto, TG/CV, foco y bordes; preservar composición, copy, rutas y activos aprobados en claro. Oscuro: reutilizar monograma negativo, iconos y variantes SVG trazables; adaptar degradados Hero mediante CSS, conservar fotografías originales salvo necesidad justificada; no invertir automáticamente imágenes. Aplicar DEC-WEB-ILL-002 y criterios de contraste, teclado, foco, reflujo, accesibilidad y equivalencia bilingüe. Validar ambos temas y automático, persistencia y transición Astro/Starlight, cinco viewports, build y no regresión del claro. Extender a Experimenta, Conecta y experiencias interactivas desde su diseño; demostrador completo fuera de la estimación inicial. Correctivo transversal F1/PT2.1, sin nuevo WP ni reapertura administrativa de paquetes cerrados. Primero Home como referencia visual, después Explora, Investiga y Aprende; mantener avance editorial PT2.2/PT2.3 conforme EXEC-003 y GOV-003, sin créditos adicionales. Estimación preliminar no medida: 8–14 horas de agente. Aprobación del requisito y preparación/implementación del candidato, no aceptación visual, integración protegida, publicación ni despacho de Actions.

### PT2.2-COR-003 · Coherencia editorial y cromática · 2026-12-15

En Fundamentos ES/EN, título y separador de Construcción de Valor usan --color-cv en claro y oscuro; los otros tres conservan TG. Los encabezados de sección de los cuatro fundamentos no llevan numeración ordinal; preservar orden, contenido y numeración interna cuando tenga significado. Aplicar como criterio de regresión. Candidato `738c3ab94510c5984daed90fdb3cfd173c1c2055` en web/theme-001. Revisar visualmente y repetir comprobaciones afectadas, incluidos anclajes; no implica aceptación formal.

### PT2.2-QA-FINAL-001 · Revisión humana y cabecera responsive · 2026-12-15

Dirección confirma las nueve comprobaciones humanas favorables: contenido, ilustraciones, contraste claro/oscuro, identidad/navegación/footer, idioma, teclado/foco, escritorio, tablet y móvil. Candidato web/theme-001 `da0bd825df0569191341c118d7c602ac85b03403`. Cabecera documental: dos filas independientes, marca global única, búsqueda y apariencia nativas, menú documental diferenciado, altura coordinada mediante --sl-nav-height, monograma 32px hasta 1024px, descriptor visualmente oculto hasta 352px conservando acceso semántico. Preservar estos requisitos en regresiones. Candidatos intermedios 2b88df27 y 29894dae no aceptados visualmente. QA estática previa sobre 0903c7ee: 63 archivos sin diagnósticos, 20 pruebas unitarias PASS, 23 páginas compiladas, 8 rutas sin recursos/destinos ausentes; advertencias i18n, 404 y sitemap pendientes de infraestructura. Repetir controles afectados sobre candidato definitivo y completar QA de navegador; la confirmación humana no equivale a aceptación formal ni certificación WCAG.

## PT3.5-PILOT-COR-003 · Separación editorial y trazabilidad
Dirección aprueba separar lectura pública, consulta científica especializada y gobernanza interna. La ficha pública usa títulos descriptivos, resultados y límites, referencias científicas y enlaces autorizados; no muestra códigos administrativos, claims internos, permisos, hashes o coordenadas de matriz como contenido ordinario. Mantener correspondencia exacta en registro interno, sin pérdida de relaciones ni restricciones ST/EV. Identificadores científicos necesarios para citar pueden conservarse en referencias. No activar enlaces sin admisión. SVG: IBM Plex Sans, jerarquía, separación de etiquetas y flechas, equivalencia ES/EN y temas; inspección efectiva pendiente. Candidato NEXT2 v0.5 8d4204f25e8ca0350fa50a0eda874c24414986ea; build v0.4 favorable según retorno humano, revisión visual preliminar favorable con ajustes. No integración ni publicación. TRACK-007 pendiente.

## PT2.2-COR-007 · Autorización y candidato · 2026-12-15

Dirección aprueba AJ-18 (lupa, texto y atajo visualmente agrupados, semántica separada), AJ-19 (legibilidad del índice oscuro), AJ-20 (descriptor dos líneas a 360 px), AJ-21 (Automático completo), RF-03 (búsqueda Pagefind sobre build/preview), RF-04 (Escape y retorno del foco) y DOC-01 (deduplicación normativa). Revisión humana: cinco configuraciones favorables con observaciones; 7/9 controles funcionales PASS, incluidos los tres niveles de navegación móvil, que se preservan. RF-03/04 pendientes, no defectos acreditados. Base c38b2c7e74a8e4e4323e39555ee3affbc0bcc989; candidato [634c02a62a8885aad19fe5ad4ec12eece38a2eac](https://github.com/jcarmonabastida-pixel/TGCV/commit/634c02a62a8885aad19fe5ad4ec12eece38a2eac) rama web/pt2-2-cor-007. Cambios acotados a cabecera Starlight, CSS documental y pruebas foundations. Mantener pruebas originales; añadir búsqueda ES/EN, Escape/foco y capturas claro/oscuro en cinco tamaños. Verificación remota de contenido realizada; build, ejecución, contraste medido y aceptación visual pendientes. Sin modificación de main ni publicación.


## PT2.2-COR-008 · 2026-12-15
Dirección aprueba el correctivo integrado tras revisión real ES en cinco resoluciones. COR-007 QA-002 run 49596342356: 180/180 PASS, Firefox segundo intento. AJ-18: contenedor explícito del buscador, atajo visual fuera del nombre accesible. AJ-22: anchura de cabecera móvil y distribución de controles. Preservar AJ-20, identidad, contenidos y tres niveles de navegación. AJ-19 contraste mínimo 4.5:1 y AJ-21 Automático pendientes de comprobación; revisión EN pendiente. Candidato `web/pt2-2-cor-008` SHA `9fa4fb4c4d5906a832cbdc874095cc0114275bc1`. Mantener 180 pruebas previas y añadir 18 comprobaciones de aceptación. No integrar ni publicar antes de QA y aceptación humana. Custodia permanente pendiente.


### PT2.2-COR-008-A / QA-002 — 2026-12-15
Dirección aprobó el complemento AJ-18 (alineación lupa/texto) y AJ-22 (extensión cromática móvil sin desplazar controles). Candidato `c23bdea423d8045439df37242de631ab2f09cf0b`, run 49611215788: SHA confirmado en los tres motores, 66/66 cada uno, 198/198 PASS. Pruebas reforzadas de separación y cobertura superadas. Pendientes aceptación visual real, regresión general, custodia e integración.


## PT2.2-ACC-FINAL · Aceptación definitiva · 2026-12-16
Dirección confirma expresamente las seis comprobaciones humanas EN favorables: identidad y descriptor, composición del buscador, selector de tema, tres niveles de navegación, responsive y equivalencia ES/EN. Aceptación definitiva del diseño Starlight, candidato c23bdea423d8045439df37242de631ab2f09cf0b, incluidos AJ-18 a AJ-22. QA específica 198 PASS; regresión 906 PASS, 48 omisiones justificadas, cero fallos; custodia cerrada en TGCV-Evidence f1df7d5a2da3284fbfa8fded856021f2b7907243. No reabrir diseño salvo defecto acreditado. Pendientes integración técnica autorizada, cierre formal del paquete y sincronización TRACK; no autorización implícita de main.


## TRACK-RECON-F1-F2-001 · Resolución de Dirección · 2026-12-16
Dirección aprueba expresamente las cinco resoluciones: PT1.1 ratificado cerrado y reservas QA superadas actualizadas; PT1.2 Explora, PT1.3 Investiga, PT1.4 Aprende (revisión humana integral favorable confirmada) y PT2.1 Starlight aceptados y cerrados. PT2.2 permanece cerrado. Evidencia transversal: run 49621323934, 906 PASS, 48 omisiones justificadas, candidato c23bdea423d8045439df37242de631ab2f09cf0b, integración aislada 42293a00bb89e0652242d5ea16298ebd542c1c37. No atribuir suite específica inexistente a Aprende ni cobertura de tres corpus a Fundamentos. Validación específica de Investigación y Libro trasladada a PT2.3 y PT2.4; preservar limitaciones de accesibilidad no acreditadas, dependencias futuras y puertas de publicación. Autorizada sincronización agrupada TRACK; pendiente commit atómico y verificación visor. No modificar producto ni main.


## DEC-WEB-ILL-003 — Normalización transversal de contenidos visuales Starlight (2026-12-16)

Dirección confirma alcance transversal obligatorio: Fundamentos, Investigación, registro científico, Libro y cualquier contenido visual futuro de Starlight, ES/EN. Complementa DEC-WEB-ILL-002; no reabre administrativamente WP cerrados ni autoriza publicación. La declaración de IBM Plex Sans no acredita su renderizado: reutilizar la fuente canónica del proyecto, garantizar su disponibilidad efectiva en SVG en línea o independiente (fuente autocontenida cuando proceda), conservar texto editable y accesible, comprobar fuentes realmente utilizadas mediante navegador. No sustituir sistemáticamente texto por trazados. Seleccionar variantes por tema activo Starlight (claro/oscuro/auto), no exclusivamente prefers-color-scheme. Preservar originales, geometría, significado, relaciones TG/CV y equivalencia bilingüe; aplicar tokens temáticos vigentes, evitar inversión automática y fondos claros accidentales. Fotografías y originales editoriales se preservan; adaptar su soporte cuando proceda. Iconos, gráficos, diagramas, ilustraciones y visualizaciones interactivas quedan incluidos. Inventariar activos y mecanismos de carga, identificar excepciones justificadas, normalizar mediante infraestructura común y variantes trazables, verificar fuente efectiva, contraste, recortes, reflujo, accesibilidad y cambio de tema en cinco viewports y tres motores; conservar regresión del claro. Los 36 SVG PT2.3 son candidatos pendientes de corrección y aceptación; la galería previa no acredita adaptación interna. Ejecutar en rama aislada, coordinar F2/F3 y preservar fuentes del Libro, sin modificar main ni consumir créditos adicionales. No declarar PASS sin evidencia de navegador. Estado: requisito confirmado; implementación y QA pendientes.


## DEC-WEB-ILL-005 — Matemáticas y legibilidad transversal

Aplicar a todo Starlight ES/EN: remark-math 6.0.0, rehype-katex 7.0.1 y katex 0.16.22, con lockfile reproducible, HTML y MathML, tipografía matemática propia y texto editorial IBM Plex Sans. Usar delimitadores $...$ en línea y $$...$$ para ecuaciones independientes centradas; comprobar también tablas y glosarios. Ecuaciones largas con desplazamiento horizontal sin desbordar página. No mostrar código Mermaid como sustituto de una ilustración: utilizar representación gráfica equivalente, accesible y adaptada al tema. Tarjetas de una misma cuadrícula con dimensiones homogéneas; una columna en móvil. Tablas semánticas con anchuras legibles, sin ruptura arbitraria de palabras y desplazamiento horizontal contenido cuando sea necesario. Comprobar ambos idiomas, temas y cinco viewports canónicos. No declarar conformidad visual hasta comprobar navegador.


### DEC-WEB-ILL-005 — Adenda de legibilidad de tablas (2026-12-16)

Por indicación de Dirección, alinear a la izquierda encabezados y textos de celdas, incluidos párrafos y listas; desactivar la separación silábica automática (`hyphens: none`). Conservar anchuras legibles, desplazamiento horizontal contenido y centrado de ecuaciones independientes. Aplicación transversal Starlight ES/EN, ambos temas y todos los corpus. Implementación: `1f9e7e659ba183664b3fbf1d65ffdb3b14557430`; recuperación documental verificada, revisión visual pendiente. No altera el copy científico.


## PT2.3-DOC-FINAL-001 · Búsqueda y prevención de regresiones · 2026-12-16

Las páginas documentales destinadas a búsqueda deben estar indexadas por Pagefind en ambos idiomas; no usar pagefind: false salvo exclusión editorial explícita y justificada. La indexación en candidato QA no autoriza publicación. Comprobar generación del índice en build, acceso desde preview, apertura por teclado, Escape y restitución de foco, resultados de título conocido y navegación a ruta exacta del idioma. La incidencia COR-007 se debió a exclusión de ocho páginas de Fundamentos, no a ausencia del índice. Candidato e9457120b3104929e868af037a7da83af1b8ed8d, run 49850439059: 906 PASS (783 E2E, 123 accesibilidad), tres motores y tres perfiles. Ampliar cobertura a los otros tres conceptos y consultas genéricas; no inferir cobertura de cinco configuraciones visuales de todo el corpus ni certificación WCAG. Mantener DEC-WEB-ILL-004/005 y revisión humana pendiente.


### PT2.3-COR-VIS · Disposición final 2026-12-16

Dirección valida responsive de tarjetas a 1152 × 900. Adoptar columnas según ancho útil (mínimo 19rem limitado al 100% del contenedor), sin rupturas arbitrarias de títulos. Centrado de ecuaciones independientes preferente, no obligatorio; alineación izquierda aceptable. Dos intentos de centrado sin efecto visual retirados; preservar estilos matemáticos del candidato base. Candidato limpio 3448659b98ecce76335d16d9a649fc7b10ce3573; recuperación remota verificada. Pendiente QA técnica del nuevo SHA y restantes puertas editoriales y bibliográficas; no implica aceptación global ni actualización TRACK.


### PT2.3-COR-MATH-001 — normalización matemática (2026-12-16)

Dirección confirma el centrado visual en Concepto y Core ES (2467c6cdf083594672602dfde36bc4b4dcc83def). Las ecuaciones independientes deben usar delimitadores `$$` en líneas propias, con la expresión entre ellos; las fórmulas en línea conservan `$...$`. Remark-math y rehype-katex generan el bloque nativo KaTeX, sin nuevas sobrescrituras CSS. Este criterio sustituye la tolerancia provisional de alineación izquierda para ecuaciones independientes. Candidato bilingüe e14df024101622c1fbfcbfe78d41487a41b1067a; QA integrada y comprobación EN pendientes. No implica aceptación de PT2.3.


### Correctivo final de tablas e índice (2026-12-16)

Tablas: text-align:left, hyphens:none, saltos entre palabras y desplazamiento horizontal de tabla cuando proceda. Índice En esta página: etiquetas completas en varias líneas, sin truncamiento, ambos temas e idiomas. Regresión hyphens:auto detectada en revisión humana; candidato 39810aa369ab7517228ca49d9cc8eade2fbd3943. Verificación visual y QA pendientes.


Aclaración de Dirección (2026-12-16): índice lateral en oscuro validado; el recorte era de la captura, no de la interfaz. Se retira el correctivo de índice y se conserva exclusivamente el de tablas. Candidato 87f72ce820c13250579e1ffb3c4acbaa9920f1ed. La regla general de legibilidad permanece; no existe incidencia de navegación abierta por esta captura.

## DEC-WEB-STARLIGHT-003 · 2026-12-17

Patrón de portada común inspirado en Valor Transformacional: composición 58/42, recursos gráficos originales, secciones separadas, tarjetas homogéneas, IBM Plex Sans, tokens temáticos y una columna móvil. Fundamentos cuatro accesos; Investigación seis accesos existentes. Portada/Overview en árbol común. Validar visualmente gráficos, tema activo, navegación, Pagefind en build + preview, accesibilidad y regresiones. No implica reapertura administrativa de paquetes cerrados.

Decisión de Dirección: [DEC-WEB-STARLIGHT-003](DEC-WEB-STARLIGHT-003.md). Candidato técnico `web/pt2-4-f2-f3-integrated` SHA `1cd4f6991a4ffb4a08beac62b10b116ff4b9e592`. Enmienda limitada a estas materias; preservar el historial y demás requisitos. Implementación candidata, textos nuevos y composición sujetos a revisión; QA y aceptación pendientes. Sin autorización de publicación.


## DEC-WEB-STARLIGHT-003 · Revisión de Dirección 2026-12-17

Enmienda vigente que prevalece sobre instrucciones anteriores incompatibles, preservando su historial. Candidato acumulado `2d6bf4a6c277f9b55e26fdc24b5f3acc0029bb6c` (`web/starlight-003-visual-corrective`). Requisitos aprobados; QA visual y aceptación integrada pendientes. No autoriza publicación.

Introducción/Introduction sustituye Portada/Overview en los tres grupos Starlight. Fundamentos e Investigación comparten patrón splash del libro, adaptado a su función; Investigación utiliza seis iconos originales en Hero en lugar de V01. Iconos de Fundamentos sin fondo opaco en introducción y documentos, ambos temas. Suprimir CTA internos de salto Descubre los fundamentos/Explore the foundations y Descubre la investigación/Explore the research; conservar cuatro y seis accesos directos respectivamente. Fundamentos elimina también bloque Continúa explorando. Conservar CTA de entrada desde páginas principales. Retirar aviso editorial visible de los ocho documentos de Fundamentos, sin alterar reservas científicas ni estado administrativo. Compilación integrada debe generar staging del libro para el SHA técnico exacto, crear preview, build y comprobar Pagefind, rutas, temas, responsive y ausencia de CTA redundantes.


## DEC-WEB-STARLIGHT-003 · Enlaces editoriales de las introducciones (2026-12-17)

Estándar aprobado: enlaces editoriales de las introducciones de Fundamentos, Investigación y Valor Transformacional, ES/EN, sin subrayado en reposo, con flecha derecha visible y decorativa; en hover o foco se subraya únicamente el texto y el foco de teclado dispone de contorno visible. Colores TG/CV adaptados al tema claro/oscuro. Estilo CSS compartido, sin alterar enlaces ordinarios del corpus ni botones principales. Candidato técnico `254299b32671c89729e2d8e64083a34937ce463a`. Validación visual y compilación pendientes.


## DEC-WEB-STARLIGHT-003 · Posicionamiento de navegación (2026-12-17)

Los seis enlaces editoriales de la introducción de Investigación, ES/EN, deben llevar directamente al encabezado del documento de destino, sin desplazamiento manual adicional. Se conserva la ruta y se añade el fragmento `#_top` de Starlight, con margen de desplazamiento que compensa la cabecera fija. No se modifican textos ni composición. Verificar los doce enlaces, en escritorio y móvil, ambos temas, y ausencia de regresiones en Fundamentos y libro. Candidato `ee0d2364b8178c1529d727b49e7d86d60057deff`; compilación y comprobación en navegador pendientes.


## DEC-WEB-STARLIGHT-003 · Continuidad cromática (2026-12-17)

El título principal y su línea decorativa mantienen el acento semántico de la introducción de Investigación: Visión y posicionamiento, Concepto y Core, Evidencias y preguntas abiertas conservan verde TG; Impacto y transferencia, Mapa de oportunidades y Guía de investigación utilizan terracota CV (#9C542F en claro, #E6AD89 en oscuro), ES/EN. La selección se realiza por ruta exacta normalizada, sin modificar los documentos ni su jerarquía tipográfica. Candidato `1be7c97343a73fe93b4c1e7fbe27b72aac23ce4b`; compilación y QA visual pendientes.

## MOI · Aceptación funcional del 18 de diciembre de 2026

Dirección acepta el prototipo bilingüe con las [cinco reservas de PROTO-08](MOI/MOI-PROTO-08-CLOSE-001.md). Esta enmienda prevalece sobre estados provisionales anteriores del MOI. La integración definitiva y el cierre editorial del catálogo quedan pendientes.

Starlight mantiene el mapa de conexiones, las fichas completas y los contadores funcionales. El enlace individual abre la ficha mediante `op`. El retorno recupera el contexto. Las flechas decorativas no interceptan pulsaciones.

Los parámetros válidos `need` y `area` conservan la selección al navegar, recargar y cambiar de idioma. La apertura de los desplegables no se serializa.


## MOI-INT-009 · Aceptación integrada (2026-12-18)

Dirección confirma 7/7 comprobaciones humanas de MOI-INT-008 y acepta el catálogo contextual: 83 correspondencias, 16 caracterizadas y 67 sin caracterizar con justificación contextual aprobada. Potencial y madurez corresponden al contexto exacto, sin herencia automática. «Sin caracterizar» es un estado válido, no un defecto. Esta decisión sustituye los estados anteriores de aceptación editorial pendiente, sin alterar los resultados históricos ni dar por resueltas reservas técnicas sin evidencia. Se conserva la experiencia bilingüe Home–Starlight y el copy aprobado. [Acta de Dirección](MOI/MOI-INT-009.md). SHA técnico exacto de INT-008 pendiente de vinculación; no implica publicación ni modificación de main.

## INC-WEB-INTEGRATION-001 · Aceptación y cierre (2026-12-18)

Experiencia acumulativa Starlight aceptada sobre [38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5](https://github.com/jcarmonabastida-pixel/TGCV/commit/38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5) · [acta](development/work-packages/EXEC-002/INC-WEB-INTEGRATION-001/README.md): navegación, búsqueda, ilustraciones, tablas y fórmulas conservadas. Selector móvil de idioma con área mínima 26 × 26 CSS px; tablas de lectura con overflow reciben foco de teclado. Libro en preview aislada: filtrado del glosario y referencias por entradas editoriales generadas, preservando anclas, texto y vínculos públicos autorizados. MOI, Fundamentos e Investigación conservan sus decisiones y reservas previas. No publicar ni promover contenido por esta aceptación.

## Reconciliación normativa PT2.6-COPY-05 · 2026-12-19
Corpus legal documental sin Hero, índice accesible, tema claro/oscuro, tabla responsive e iconos de licencias según PT2.6-LICENSING-VISUAL-001. Footer compartido con web principal, equivalencia ES/EN, enlaces contextuales y búsqueda solo de contenido autorizado. No publicar borradores con marcadores.
Fuente: [PT2.6-DESIGN-001](development/work-packages/EXEC-002/PT2.6-DESIGN-001.md). Esta adenda prevalece sobre instrucciones incompatibles anteriores, sin alterar registros históricos ni autorizar publicación. DEC-WEB-PT2.6-PROD-F4.

## Reconciliación transversal · DEMO R6 / GUÍA / LECTURAS · 2026-12-22

**Vigencia y alcance.** Dirección autoriza la reconciliación de los documentos maestros con todo el conjunto de cambios del demostrador, la guía y las lecturas. R6 y guía, incluidos CTA y ajuste tipográfico, están aceptados, cerrados e integrados en `web/integration-current-001` @ `cc7a619746626fa142627fc7774f57032315dd12`. Lecturas: candidato `web/pt2-readings-001` @ `34d86d81d5975785d823502b1581a3adee21785e`, [QA focalizada PASS](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/51069794047), revisión editorial/visual y autorización de integración pendientes. No se convierte esta reconciliación en aceptación anticipada de Lecturas; no publicar ni modificar main. Esta adenda prevalece sobre previsiones incompatibles de los antecedentes, que se conservan como histórico.

- Guías/Guides incluye «Guía de uso del Demostrador TGCV» / «TGCV Demonstrator user guide» en `/library/guides/demonstrator/` y `/en/library/guides/demonstrator/`. Entrada real desde Experimenta y retorno «Vuelve al demostrador» / «Return to the demonstrator». Mantener lenguaje visual, selector de lengua, navegación de biblioteca, tema, fuente y búsqueda de corpus autorizados.
- Guía única para PT4.11 y PT2.7, con 7 capturas auténticas R6 por idioma, textos alternativos, cinco tablas semánticas por idioma con nombre accesible y foco por teclado para desplazamiento horizontal; recorridos Diamond, CLINIC-001 y caso propio, seis instrumentos, conservación/recuperación e interpretación. No incorporar controles de la aplicación a Starlight ni duplicar el demostrador.
- Lecturas se proyecta como sección editorial Astro independiente, no `/library/readings/` ni `/en/library/readings/` para la primera colección. La biblioteca queda para Fundamentos, Investigación, Libro, Guías y Legal según gates; no introducir Lecturas en sidebar de Starlight. La previsión anterior de seis corpus se corrige en ese alcance, sujeto a aceptación del candidato. No afirmar indexación Pagefind de Lecturas sin validación.

**Evidencias y límites:** R6 Q28 acumulado 18/18 y recuperación 9/9 mediante revalidación focalizada, sin atribuir PASS global a runs fallidos. Guía: [PASS 4/4](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/51061873011), SHA anterior a los dos ajustes visuales finales, que Dirección acepta mediante revisión humana. Lecturas: [PASS 4/4](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/51069794047) para escritorio/móvil ES/EN; no equivale a aprobación editorial. Mantener reservas científicas, accesibilidad humana y dispositivos físicos, custodia limitada de artefactos, infraestructura/derechos/producción y autorización de publicación. La guía explica almacenamiento local y recuperación; los accesos legales contextuales específicos desde la guía no están acreditados como enlaces propios en su markdown, por lo que conservar ese requisito anterior como comprobación de prepublicación PT5.1, sin afirmar que está satisfecho ni reabrir la aceptación funcional.

Fuentes: [acta R6 y cierre de F4](development/work-packages/EXEC-003/PT4.8/R2-FID-008-ACTA-ACEPTACION-R6.md) · [acta guía PT4.11/PT2.7](development/work-packages/EXEC-003/PT4.11/PT4.11-PT2.7-GUIA-001.md) · [propuesta Lecturas PT2.8](development/work-packages/EXEC-003/PT2.8/PT2.8-LECTURAS-001.md).


## DEC-WEB-LECTURAS-CLOSE-001 · 2026-12-22

Dirección considera conformes las lecturas, el estilo, la navegación y los metadatos, y condiciona la conformidad definitiva de la página a que la introducción de la portada aproveche el ancho útil de página. Se ejecuta exclusivamente ese cambio en [38f31802](https://github.com/jcarmonabastida-pixel/TGCV/commit/38f3180258319b301594fc4e8bcec35776d30b35): se elimina `max-width: 48rem` de `.index-heading` sin cambiar el límite de ancho de los artículos, el texto, las rutas, tarjetas, metadatos ni el resto de la web. Cotejo de diff: un archivo, una línea eliminada y sustituida por una, 0 commits divergentes. Condición documental satisfecha; Dirección autoriza integración definitiva. PASS de las cuatro pruebas de Lecturas ES/EN escritorio/móvil [run 51074994193](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/51074994193) corresponde al SHA 5901363ae43ab8fa5c08b7f8f540394496aa4126; no se atribuye ese PASS al ajuste CSS posterior ni se repiten pruebas automatizadas por el cambio tipográfico. Sin publicación ni main.

La primera colección de Lecturas independiente de Starlight queda aceptada; permanece vigente la separación expresa entre el corpus documental de Starlight y colección editorial Astro. Guía del demostrador y biblioteca se conservan.


## DEC-WEB-STARLIGHT-COR-001 · 2026-12-22

Dirección autoriza la segmentación contextual de experiencias documentales antes del cierre de PT2.8. Fundamentos e Investigación comparten Biblioteca; Valor Transformacional tiene navegación propia de Libro; Guías forman un contexto funcional; Legal es área institucional con navegación exclusiva y acceso por footer/contexto; Lecturas conserva su sección Astro independiente. Una aplicación Astro/Starlight y Pagefind compartido, conservación de rutas, idiomas, contenidos, fuente editorial y PREVIEW_ONLY. Sin levantar gate legal, habilitar contacto ni autorizar publicación. Paginación interna por contexto. En este corte se conserva el renderer Starlight para Legal sin migrar rutas/layout. Correctivo acotado pendiente de verificación y conformidad técnica. Diseño, diagrama y criterios: [PT2.8-STARLIGHT-COR-001](https://github.com/jcarmonabastida-pixel/TGCV/blob/strategy/tgcv-web-master/06_WEB/development/work-packages/EXEC-003/PT2.8/PT2.8-STARLIGHT-COR-001.md).


## DEC-WEB-STARLIGHT-COR-001-CLOSE · PT2.8-CLOSE-001 · 2026-12-22

Dirección confirma la navegación y el espacio legal en desarrollo y responde «Autorizado» a la aceptación del correctivo, integración definitiva, aceptación/cierre PT2.8 y F2 y sincronización TRACK. Candidata [862830e9](https://github.com/jcarmonabastida-pixel/TGCV/commit/862830e9b881dc13767c33edb1509bf907423f94) integrada en web/integration-current-001 por fast-forward verificado (1 commit, 5 archivos, 0 divergencias, 0/0 posterior). Seis contratos PASS, compilación local 108 páginas con Pagefind y MOI PASS; recepción humana favorable. Biblioteca, Libro, Guías y área Legal tienen navegación exclusiva según contexto (Fundamentos/Investigación juntos); Lecturas intacta. Se preservan rutas, búsqueda global, PREVIEW_ONLY y aislamiento legal. No se vuelve a ejecutar QA. F2/SP2 aceptado y cerrado con reservas; PT5.1 queda pendiente. Sin publicación ni main. [Acta de cierre](https://github.com/jcarmonabastida-pixel/TGCV/blob/strategy/tgcv-web-master/06_WEB/development/work-packages/EXEC-003/PT2.8/PT2.8-CLOSE-001.md).


**PT5.1 · MOI-PT5.1-REF-001 (2026-12-23):** Dirección aprueba la revisión contextual de las 16 oportunidades y la matriz ámbito × necesidad. Nuevo catálogo v0.2.2 (88 correspondencias: 64 directas, 24 complementarias, 16 caracterizadas y 72 sin caracterizar), revisión editorial v1.1. Se conservan las 83 correspondencias anteriores y sus clases, se precisan 12 justificaciones ES/EN y se añaden cinco relaciones directas: OP-12/A1/N2, OP-12/A2/N2, OP-16/A4/N6, OP-14/A5/N6 y OP-05/A5/N5. OP-14/A4/N6 permanece complementaria: la capacidad tecnológica habilita posibilidades, no garantiza valor. En Home y Starlight, cuando ambos filtros están completos, la tarjeta muestra la justificación del contexto exacto y tipo de relación; la contribución general se conserva en detalle, sin duplicar la justificación. No se modifican filtros, constelación, rutas, activos, caracterizaciones, reglas de no herencia, ni se presuponen resultados o aplicaciones acreditadas. Fuente canónica `06_WEB/MOI/MOI-CATALOG-DATA-v0.2.2.json`, aprobación `06_WEB/MOI/MOI-EDITORIAL-APPROVED-v1.1.json` y acta `06_WEB/MOI/MOI-PT5.1-REF-001.md` prevalecen para este corte sin reescribir hitos históricos. Candidato a20bfa289cfd72f15a2a99340a3aecbd71f4cb5b; proyección determinista PASS, contratos MOI 123/123 PASS y 120 renderizados aislados (30 combinaciones × ES/EN × compacto/completo) PASS. E2E focalizado preparado, no ejecutado; compilación privada y recepción humana pendientes. No se reabre el cierre anterior ni se modifica TRACK, integración, main o producción.

**PT5.1 · Reconciliación visual de la guía del Demostrador (2026-12-23):** durante la revisión final Dirección identifica el identificador interno de fuente visible en la captura clínica. Revisión de las 14 imágenes ES/EN: se mantienen las doce no afectadas por los refinamientos visibles en sus encuadres; se sustituyen únicamente `es-clinic-indicators.png` y `en-clinic-indicators.png` por recapturas auténticas del candidato `1bf46997999980ee52a596d60a6f84c27e7b4e82` (árbol web `4c140a382b0c8e1c3f49e56a66598feed7f11725`, Firefox 159.0, 1440×900). Se muestran «Datos de simulación clínica · v0.1» / «Clinical simulation data · v0.1» y el desplegable de referencias técnicas cerrado; se mantienen cifras, límites y CTA A5. Cotejo visual y SHA-256 PASS. Se actualizan nota de procedencia ES/EN y ubicación de la explicación de fuentes, sin alterar los recorridos. Nuevo candidato [6c49d688383d](https://github.com/jcarmonabastida-pixel/TGCV/commit/6c49d688383d261a28326a7bf6c71f5ff8550ad6); [manifiesto actualizado con identificación de origen por imagen](https://github.com/jcarmonabastida-pixel/TGCV/blob/6c49d688383d261a28326a7bf6c71f5ff8550ad6/qa/pt4-guide-001/captures-manifest.json). El manifiesto de aceptación R6 permanece recuperable en su commit histórico. No se repiten pruebas acumulativas, no se reabren PT4.11/PT2.7 ni se promueve a integración, main o producción. Pendiente comprobar la guía en la compilación privada del nuevo candidato y recepción formal PT5.1.

**PT5.1 · Recaptura definitiva de la guía bilingüe (2026-12-23):** Tras la conformidad visual de Dirección («El resultado es satisfactorio»), recepción del ZIP `TGCV-GUIA-FINAL.zip` generado localmente desde el candidato `3321be6a7b0bd86f583a92aab707f4df4282d9bb` (árbol web declarado por el guion `25efeec4b1719a8b2d60ceadf2e4c02298e1d507`, Firefox 159.0, viewport 1440×900). Las siete parejas reproducen entrada, Diamond, Explorar, Realizar, matriz clínica, indicadores clínicos y caso propio. Cotejo visual PASS; SHA-256 14/14 PASS y recuperación remota por identidad de blob 14/14 PASS. Se sustituyen las catorce imágenes, se actualizan las notas de procedencia ES/EN y el manifiesto [capturas](https://github.com/jcarmonabastida-pixel/TGCV/blob/b6271824efa56fc9713a01a1a984d9f1d902521f/qa/pt4-guide-001/captures-manifest.json) con referencia a evidencia histórica. Candidato [b6271824efa5](https://github.com/jcarmonabastida-pixel/TGCV/commit/b6271824efa56fc9713a01a1a984d9f1d902521f); diff acotado a 17 archivos: 14 PNG, dos guías y manifiesto. Sin cambios en el Demostrador aceptado, sin nueva matriz de pruebas, no se reabren PT4.11/PT2.7. Pendiente cotejo de guía publicada en compilación privada del nuevo candidato y recepción formal de Dirección; no promoción a integración/main, TRACK ni cierre PT5.1.


### PT5.1 · Guía de uso: capturas adaptadas al tema (2026-12-23)

Se incorpora el requisito de Dirección de mostrar capturas reales del Demostrador en el mismo tema de lectura de la guía, tanto ES como EN. Se mantienen las siete capturas claras de cada idioma y se añaden sus catorce equivalentes oscuras, obtenidas en Firefox 159.0 a 1440 × 900 sobre el candidato `b6271824efa56fc9713a01a1a984d9f1d902521f`. Las 14 sumas SHA-256 y dimensiones de las parejas fueron cotejadas; revisión visual de las 14 favorable. No se utilizan filtros ni imágenes recreadas. La selección se realiza mediante `data-theme` de Starlight y CSS acotado a las rutas de imágenes de la guía, sin modificar sus Markdown, atributos alt, capturas claras ni lógica del Demostrador. [Manifiesto oscuro](https://github.com/jcarmonabastida-pixel/TGCV/blob/766f526c17975f13880a4469a75f6b53644145c8/qa/pt4-guide-001/captures-manifest-dark.json); [candidato](https://github.com/jcarmonabastida-pixel/TGCV/commit/766f526c17975f13880a4469a75f6b53644145c8). Diff limitado a 14 PNG, CSS y manifiesto. Pendiente comprobar la alternancia real claro/oscuro en las dos guías en compilación privada y recibir aceptación expresa de Dirección. No se relanzan matrices acumulativas, no se reabren PT4.11/PT2.7, no se modifica TRACK ni se promueve a integración/main; PT5.1 permanece pendiente de recepción.


**PT5.1-R404-001 · Mantenimiento postcierre (2026-12-23):** Dirección solicita resolver la reserva de enlace 404. Excepción exclusiva de slug raíz 404 en el header Starlight: el selector dirige a Home ES/EN mediante `homeRoutes`; las páginas ordinarias conservan sus equivalencias. [Candidato 1781182c20b6317c3292edf1785756fc92e873e5](https://github.com/jcarmonabastida-pixel/TGCV/commit/1781182c20b6317c3292edf1785756fc92e873e5), un archivo; evaluación aislada 6/6 variantes 404 y 10/10 rutas ordinarias PASS. Pendiente comprobar HTML compilado y promoción a integración; no alterar el corte histórico, main, TRACK, gates legales/editoriales ni producción. [Expediente](https://github.com/jcarmonabastida-pixel/TGCV/blob/strategy/tgcv-web-master/06_WEB/development/work-packages/EXEC-003/PT5.1/PT5.1-R404-001.md).


**Resolución PT5.1-R404-001 (2026-12-23):** Dirección confirma expresamente el PASS del guion focalizado sobre HTML compilado del candidato `1781182c20b6317c3292edf1785756fc92e873e5`: ausencia del enlace inválido /en/404/, selector English desde 404 hacia /en/ existente y navegación ordinaria de la guía ES/EN conservada. Evidencia por confirmación humana del resultado informado, no ejecución independiente del build por este asistente. Integración fast-forward no forzada en `web/integration-current-001` desde `766f526c17975f13880a4469a75f6b53644145c8`: un commit, un archivo, 0 divergencias; identidad remota verificada 0/0. `main` permanece en `d717c36831c7a203ec7cdc15c79bc23351f36e63` (0/0). **Reserva 404 resuelta y mantenimiento cerrado.** Se conserva el corte histórico de PT5.1 y TRACK (46/46 WP cerrados; la reserva allí citada corresponde al momento de aceptación, queda resuelta por este expediente). No se reabre F5, no se repite matriz acumulativa, no se alteran otras reservas, Libro, contacto, legal ni autorización de publicación.
