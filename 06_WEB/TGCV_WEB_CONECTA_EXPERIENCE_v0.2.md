# TGCV Web · Conecta — Experience v0.2

**Estado:** diseño v0.2 conforme por Dirección el 2026-12-18, con autorización de implementación y persistencia limitada a `web/pt1-6-conecta-001` y `strategy/tgcv-web-master`. Candidato [0eb4b77bc59e775d823fcbb309ec447e342d004e](https://github.com/jcarmonabastida-pixel/TGCV/commit/0eb4b77bc59e775d823fcbb309ec447e342d004e). Revisión visual de la previsualización integrada conforme por Dirección el 2026-12-18 («Revisado. Conforme»). Se autoriza preparar el modo focalizado `conecta` y la reconciliación documental, candidato de QA [0ea1d0c0fc186d77f92b2ed9725d222ba45e028b](https://github.com/jcarmonabastida-pixel/TGCV/commit/0ea1d0c0fc186d77f92b2ed9725d222ba45e028b), con idéntico árbol web. [Aceptación definitiva y cierre PT1.6-CLOSE-001](development/work-packages/EXEC-002/PT1.6-CLOSE-001.md) el 2026-12-19, candidato [e7c7c3337795b68ace61e879ecf942b4b6499bc7](https://github.com/jcarmonabastida-pixel/TGCV/commit/e7c7c3337795b68ace61e879ecf942b4b6499bc7) integrado por fast-forward; 606 PASS consolidados, 0 fallos pendientes. Activación del canal, guía y publicación pendientes de sus autorizaciones.

## 1. Propósito y referencias

Conecta convierte la apertura a contribuciones y colaboración en un recorrido comprensible, sin inventar una comunidad organizada ni ofrecer vías no operativas. Es la última página principal bilingüe, dentro de la única aplicación Astro.

- Base técnica: [1b1b848eaf6f4e06351708eec7837afca5ce30df](https://github.com/jcarmonabastida-pixel/TGCV/commit/1b1b848eaf6f4e06351708eec7837afca5ce30df), rama web/integration-current-001.
- Autoridad documental: [Work Packages](https://github.com/jcarmonabastida-pixel/TGCV/blob/1224c383273c8e717a23a15854ed5265bd66f9a4/06_WEB/development/TGCV_WEB_WORK_PACKAGES.md), [Information Architecture §29.8](https://github.com/jcarmonabastida-pixel/TGCV/blob/1224c383273c8e717a23a15854ed5265bd66f9a4/06_WEB/TGCV_WEB_INFORMATION_ARCHITECTURE_v0.1.md), [Content Blueprint §20.6](https://github.com/jcarmonabastida-pixel/TGCV/blob/1224c383273c8e717a23a15854ed5265bd66f9a4/06_WEB/TGCV_WEB_CONTENT_BLUEPRINT_v0.1.md) y Master Brief.
- Copy v0.1 acompañante, en español e inglés. El boceto HTML independiente v0.2 y el módulo de copy del candidato utilizan su contenido aprobado.

## 2. Arquitectura y diseño

| Bloque | Función y composición |
|---|---|
| Hero | Etiqueta Conecta / Connect, titular, párrafo y CTA interno. Columna textual ~46%, imagen ~50%, transición desde superficie de papel; en móvil, bloques apilados. |
| Programa y principios | Explicar finalidad del programa y tres principios (rigor/transparencia, revisión/trazabilidad, apertura responsable). Dos columnas con separación sutil, no inventar órganos, equipos ni procedimientos institucionales. |
| Participación | Cuatro ámbitos: investigación, aplicación, desarrollo tecnológico, conocimiento/aprendizaje. Cuadrícula de cuatro columnas en escritorio, dos en tableta, una en móvil; líneas superiores TG/CV; icono lineal de 36 × 36 px en cada modalidad, sin fondo y en el color semántico de su encabezado; textos sin contenedores decorativos ni tarjetas de altura fija. |
| Cómo contribuir | Tres orientaciones: identificar, contextualizar y facilitar la valoración. No describir un proceso de admisión ya operativo. La guía detallada es PT2.5; hasta su validación no crear enlace vacío ni CTA aparentemente funcional. |
| Contacto | Sección integrada al final, título e invitación; formulario propuesto en columna derecha, apilado en móvil. No es un destino separado de navegación o footer. En el boceto está deshabilitado y se muestra el estado real. |
| Pie común | Reutilizar el footer aprobado de SiteLayout, sin un nuevo CTA de contacto autónomo. |

### Evolución de diseño propuesta

La [estrategia de activación y visión del ecosistema](TGCV_WEB_PARTICIPATION_ECOSYSTEM_v0.1.md) orienta una ampliación posterior de Conecta: explorar una representación navegable de cinco capacidades futuras, inspirada en la constelación de Home y conectada con Starlight, y entradas diferenciadas según motivación. La representación custodiada ES/EN es conceptual. Se conservan los cuatro ámbitos y su iconografía, la integración del contacto al final y el Hero aprobado. La composición, destinos y copy de los perfiles de demanda y apoyo están pendientes de revisión; el diseño PT1.6 aceptado y su implementación no cambian por esta orientación.

### Identidad visual

Tokens de la rama integrada: TG #176B78, CV #9C542F, fondos #F7F7F4, #FFFFFF, #EEF4F3 y #E9ECE9; tema oscuro según tokens.css. Tipografía IBM Plex Sans. Reutilizar Brand, Header, Footer y SiteLayout, sin introducir una identidad alternativa. En el boceto independiente se incluyen las imágenes del monograma existentes y las fuentes IBM Plex Sans regular y negrita; en implementación se emplearán los pesos y componentes oficiales.

Iconografía de participación (ES/EN idéntica): Investigación — lupa (search); Aplicación — red de relaciones (links); Desarrollo tecnológico — engranaje (gear); Conocimiento y aprendizaje — libro abierto (book). Reutilizar los trazos de `web/src/components/explore/Icon.astro`; se añade a este componente la forma book ya utilizada en Investiga, viewBox 0 0 24 24, trazo 1.8, sin relleno, no interactivos, aria-hidden="true" porque los títulos aportan todo el significado. Igual tamaño y posición relativa en las cuatro modalidades; conservar contraste en tema oscuro por currentColor. No añadir iconos a los principios, orientaciones de contribución ni formulario por el momento.

Hero aprobado DEC-WEB-HERO-001: **Posibilidades compartidas**, puente real con trazos conceptuales. Fuente exacta:

- [hero-conecta.webp](https://github.com/jcarmonabastida-pixel/TGCV/blob/6f214b56bc3c4f9b5a8c2be81d53a0082d1269a0/06_WEB/assets/TGCV-HERO-001/hero-conecta.webp), 1774 × 887 px.
- Blob Git: 80e999526422c5f89bb4db2b78f7baecb305a202.
- SHA-256 verificado: 85a1a80ed10a913ae19622813712b66b9ed79cc2ae428286b08857173d5d49d2.
- Misma imagen en ES/EN; decorativa en contexto del Hero (alt vacío). Evitar recortes que eliminen la metáfora de unión, degradados sobre la zona de lectura o texto integrado en la propia imagen.

## 3. Rutas y navegación

Implementadas en el candidato: /conecta/ y /en/connect/, con rutas localizadas y cambio de idioma directo. Se reemplaza simultáneamente el fallback a Home en ambos idiomas. Alcance de reconciliación:

- Header (incluidos estados activos y menú móvil).
- Home: «Conoce cómo participar» / «Find out how to participate» (verificado en home-content.ts del candidato integrado).
- Investiga y Aprende: «Participa» / «Take part».
- Footer común: activa Conecta/Connect; mantiene intactos los otros elementos del footer. Starlight hereda Header/Footer compartidos. Las demás páginas no añaden CTA ni alteran copy.
- Pruebas que actualmente comprueban fallback o navegación sin Conecta habilitada. Actualizarlas para acreditar el nuevo comportamiento, no eliminar aserciones útiles.

El CTA interno del Hero lleva a la sección de modalidades, con desplazamiento y foco coherentes con navegación accesible. Los títulos, descripciones y orden no se cambian al alternar tema. Mantener jerarquía H1 única y H2/H3 semántica. En el boceto no se intenta abrir las otras páginas del proyecto.

## 4. Formulario propuesto (activación pendiente)

Dirección ha indicado que se diseñe la estructura ahora, manteniendo pendiente su activación. Los campos propuestos son nombre (opcional), email de respuesta, motivo de contacto (consulta, investigación, aplicación, tecnología, conocimiento u otro), asunto y mensaje. No se piden datos de organización, teléfono, adjuntos ni registro de usuario.

Antes de habilitarlo:
- Identificar canal de recepción real y monitorizado, responsable y mecanismo de gestión.
- Determinar tratamiento, información de privacidad y condiciones con PT2.6. No inventar textos legales, consentimiento obligatorio ni identidad de responsable.
- Definir límites de longitud, validación en servidor, protección contra abuso, manejo seguro, estados de envío/error y accesibilidad; no prometer plazo de respuesta ni almacenar datos en el navegador.
- Verificar proceso completo con pruebas de envío, error y recepción real; autorización independiente.

El prototipo y el candidato técnico utilizan controles deshabilitados; el candidato no incluye elemento form, atributo action, nombres de campos ni botón submit. No hay recogida ni envío. El formulario no se presentará como operativo en la web hasta superar esta puerta. La guía detallada se activará tras PT2.5. Tanto la activación del formulario como la publicación de la web requieren decisiones posteriores.

## 5. Criterios de validación una vez implementado

1. Rutas ES/EN, paridad de contenido, selector de idioma, metadatos y enlaces entrantes correctos.
2. Header y footer compartidos, navegación por teclado y foco visible; un H1 y encabezados coherentes.
3. Hero original, recorte, contraste y distribución a 1440 × 900, 1152 × 900, 768 × 1024 y 390 × 844; además, validación panorámica 1920 × 1080 cuando proceda.
4. Tema claro/oscuro y matriz canónica Chromium/Firefox/WebKit; axe sobre las dos páginas. Alineación de CTA sin alturas fijas y sin desbordamientos.
5. Ausencia de envíos o enlaces muertos mientras las puertas de PT2.5/PT2.6 no estén satisfechas.
6. Regresión focalizada de Home, Investiga, Aprende, Conecta, navegación y Starlight donde corresponda sobre la referencia integrada, manteniendo preview del Libro ES/EN. No repetir pruebas ajenas sin justificación.
7. Recepción de resultados y aceptación visual/editorial por Dirección antes del cierre de PT1.6.

## 6. Fuera de alcance

No implementar backend de contacto, gestión de comunidad, alta de miembros, repositorio público, publicación, guía PT2.5 ni políticas PT2.6 en este borrador. Se preservan main, Libro y dependencias. La integración vigente incorpora el candidato aceptado y las modalidades focalizadas `conecta` y `conecta-limites`. Recepción técnica completada; publicación y activación funcional pendientes de decisiones separadas. Los campos propuestos no constituyen una definición de tratamiento de datos.
