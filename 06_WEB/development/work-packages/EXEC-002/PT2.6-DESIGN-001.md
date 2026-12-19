# PT2.6-DESIGN-001 · Arquitectura del corpus legal ES/EN y mapa de enlaces

**Fecha:** 2026-12-19. **Estado:** propuesta de arquitectura presentada a Dirección; persistencia autorizada, aprobación sustantiva pendiente. No constituye texto legal definitivo ni autorización de publicación o activación del contacto.

## 1. Objeto y antecedentes

El corpus legal debe responder a la naturaleza científica, tecnológica, divulgativa y colaborativa de TGCV y a su posible evolución, no limitarse a textos genéricos. Alcance conforme al [catálogo de WP](../../TGCV_WEB_WORK_PACKAGES.md), [Conecta Copy v0.3](../../../TGCV_WEB_CONECTA_COPY_v0.3.md) y [estrategia de participación](../../../TGCV_WEB_PARTICIPATION_ECOSYSTEM_v0.1.md). PT2.5 aceptado, cerrado e integrado; TRACK sincronizado en 836b81beb47821e85ecf136780b3db9948485e87.

## 2. Arquitectura y mapa conceptual de enlaces

```mermaid
flowchart TD
    F["TGCV · Footer global<br/>Acceso permanente desde toda la web · ES/EN"]
    F --> A["Aviso legal<br/>Titularidad y condiciones de uso"]
    F --> P["Privacidad<br/>Datos personales y derechos"]
    F --> L["Licencias y reutilización<br/>Investigación, contenidos y software"]
    F --> C["Cookies y almacenamiento<br/>Tecnologías y preferencias"]
    K["Conecta · Contacto<br/>Inactivo"] -. Enlace contextual .-> P
    K -. Condiciones aplicables .-> A
```

Cuatro documentos bilingües accesibles desde el footer global, incluido Starlight. Conecta incorpora enlaces contextuales a privacidad y condiciones aplicables, sin activar contacto. Las rutas definitivas y equivalencias ES/EN se concretarán en el mapa de enlaces durante la implementación.

## 3. Contenido de los documentos

| Documento | Contenido principal |
|---|---|
| Aviso legal | Titularidad, finalidad, condiciones de uso, responsabilidad, propiedad intelectual y enlaces externos. |
| Privacidad | Responsable, tratamientos efectivos, finalidades, bases jurídicas, conservación, destinatarios y derechos. |
| Licencias y reutilización | Régimen diferenciado de publicaciones científicas, datos, libro, contenidos web, ilustraciones y código fuente. |
| Cookies y almacenamiento | Inventario de tecnologías efectivamente utilizadas, finalidad y mecanismos de consentimiento cuando procedan. |

La página de licencias tendrá especial relevancia por su relación con la investigación abierta y la reproducibilidad.

## 4. Tratamiento diferenciado de activos

| Activo | Criterio propuesto |
|---|---|
| Publicaciones científicas | Respetar la licencia de cada publicación. |
| Datos y evidencias | Condiciones específicas de cada conjunto de datos. |
| Libro | Régimen editorial propio. |
| Contenidos web | Licencia editorial expresamente aprobada. |
| Ilustraciones y diagramas | Identificar titularidad y permisos de reutilización. |
| Software y demostradores | Licencias de los repositorios y componentes correspondientes. |
| Identidad visual TGCV | Tratamiento separado de las licencias abiertas. |
| Recursos de terceros | Respetar sus condiciones originales. |

No aplicar indiscriminadamente una licencia única: apertura científica no equivale a libre reutilización de todos los activos. Las licencias concretas y titularidad requieren auditoría y decisión expresa.

## 5. Integración visual y editorial

- Layout general de la web sin Hero fotográfico.
- Cabecera, footer, identidad y selector de idioma conservados.
- Índice interno para documentos extensos.
- Fecha de vigencia y actualización.
- Accesibilidad desde todas las páginas, incluido Starlight.
- Sin sexta entrada de navegación principal ni mezcla con el corpus científico.

## 6. Plan de ejecución

| Bloque | Alcance | Estado |
|---|---|---|
| 1. Arquitectura y alcance | Documentos, ubicación y relaciones | En revisión |
| 2. Auditoría técnica y jurídica | Titularidad, licencias existentes, servicios externos, almacenamiento y tratamiento efectivo | Pendiente |
| 3. Decisiones de Dirección | Régimen de reutilización, titularidad y condiciones | Pendiente |
| 4. Redacción ES/EN | Corpus y mapa de enlaces | Pendiente |
| 5. Implementación Astro | Páginas, footer y enlaces contextuales | Pendiente |
| 6. Validación y aceptación | Revisión editorial, jurídica, funcional y accesibilidad | Pendiente |
| 7. Cierre e integración | Documentación canónica y TRACK | Pendiente |

## 7. Decisión propuesta y límites

Aprobar la arquitectura de cuatro documentos legales bilingües, integrados en el footer global, con tratamiento diferenciado de licencias y sin habilitar todavía el contacto. La activación del contacto será una decisión independiente, una vez acreditadas condiciones jurídicas, técnicas y operativas, canal monitorizado, gestión, privacidad y seguridad.

No se determinan todavía titularidad jurídica, licencias concretas, tratamientos efectivos ni necesidad de consentimiento. No se modifican implementación, rama integrada, main ni TRACK; no se lanzan Actions ni se autoriza publicación. Siguiente bloque: auditoría técnica y jurídica, sujeto a aprobación de arquitectura.
