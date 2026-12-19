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
| 1. Arquitectura y alcance | Documentos, ubicación y relaciones | Propuesta documentada; aprobación sustantiva pendiente |
| 2. Auditoría técnica y jurídica | Titularidad, licencias existentes, servicios externos, almacenamiento y tratamiento efectivo | Dictamen provisional con reservas; no cerrada |
| 3. Decisiones de Dirección | Régimen de reutilización, titularidad y condiciones | DEC-01 propuesta; DEC-02 a DEC-05 pendientes |
| 4. Redacción ES/EN | Corpus y mapa de enlaces | Pendiente |
| 5. Implementación Astro | Páginas, footer y enlaces contextuales | Pendiente |
| 6. Validación y aceptación | Revisión editorial, jurídica, funcional y accesibilidad | Pendiente |
| 7. Cierre e integración | Documentación canónica y TRACK | Pendiente |

## 7. Decisión propuesta y límites

Aprobar la arquitectura de cuatro documentos legales bilingües, integrados en el footer global, con tratamiento diferenciado de licencias y sin habilitar todavía el contacto. La activación del contacto será una decisión independiente, una vez acreditadas condiciones jurídicas, técnicas y operativas, canal monitorizado, gestión, privacidad y seguridad.

No se determinan todavía titularidad jurídica, licencias concretas, tratamientos efectivos ni necesidad de consentimiento. No se modifican implementación, rama integrada, main ni TRACK; no se lanzan Actions ni se autoriza publicación. Siguiente bloque: auditoría técnica y jurídica, sujeto a aprobación de arquitectura.

## 8. Reconciliación transversal e índice vigente · 2026-12-19

Este índice y los estados actualizados de §6 sustituyen las referencias de avance iniciales; no alteran el alcance ni implican aprobación. El expediente especializado conserva autoridad sobre sus evidencias y reservas.

| Expediente | Alcance | Estado |
|---|---|---|
| [PT2.6-AUDIT-001](PT2.6-AUDIT-001.md) | Inspección e inventario estático AUDIT-002 | Ejecutado |
| [PT2.6-AUDIT-003](PT2.6-AUDIT-003.md) | Auditoría dinámica | Parcial; JSON e interacciones pendientes |
| [PT2.6-AUDIT-004](PT2.6-AUDIT-004.md) | Integridad acumulativa | Revisado con reservas |
| [PT2.6-AUDIT-005](PT2.6-AUDIT-005.md) | F4 y arquitectura de licencias | Propuesta y revisión prospectiva |
| [PT2.6-AUDIT-006](PT2.6-AUDIT-006.md) | Dependencias y cumplimiento | Inventario; avisos pendientes |
| [PT2.6-AUDIT-007](PT2.6-AUDIT-007.md) | Activos y derechos | Clasificación; acreditación pendiente |
| [PT2.6-AUDIT-008](PT2.6-AUDIT-008.md) | Alojamiento y privacidad | Proveedor y responsable pendientes |
| [PT2.6-AUDIT-009](PT2.6-AUDIT-009.md) | Dictamen consolidado | Provisional |
| [PT2.6-DEC-01](PT2.6-DEC-01.md) | Política de apertura | Pendiente aprobación expresa |

### Diagramas custodiados

| SVG | Expediente de origen |
|---|---|
| [PT2.6-LICENSING-ARCH-001](PT2.6-LICENSING-ARCH-001.svg) | [PT2.6-AUDIT-005](PT2.6-AUDIT-005.md) |
| [PT2.6-LICENSING-COMPLIANCE-001](PT2.6-LICENSING-COMPLIANCE-001.svg) | [PT2.6-AUDIT-006](PT2.6-AUDIT-006.md) |
| [PT2.6-RIGHTS-APPLICATION-001](PT2.6-RIGHTS-APPLICATION-001.svg) | [PT2.6-AUDIT-007](PT2.6-AUDIT-007.md) |
| [PT2.6-DATA-PROCESSING-001](PT2.6-DATA-PROCESSING-001.svg) | [PT2.6-AUDIT-008](PT2.6-AUDIT-008.md) |
| [PT2.6-LEGAL-GOVERNANCE-001](PT2.6-LEGAL-GOVERNANCE-001.svg) | [PT2.6-AUDIT-009](PT2.6-AUDIT-009.md) |
| [PT2.6-OPENNESS-VALUE-001](PT2.6-OPENNESS-VALUE-001.svg) | [PT2.6-DEC-01](PT2.6-DEC-01.md) |

### Control de continuidad
Persistir cada propuesta, justificación, matriz y diagrama en expediente especializado; verificar remotamente; obtener aprobación expresa cuando corresponda; reconciliar decisiones aprobadas con registro general, Content Blueprint, Copy y Experience según impacto; actualizar progreso y TRACK por procedimiento canónico cuando proceda. No inferir aceptación de persistencia ni de avance conversacional. DEC-01 pendiente; DEC-02 selección de licencias, DEC-03 regímenes específicos, DEC-04 privacidad, DEC-05 participación. Mantener reservas de AUDIT-009, libro preview-only, contacto inactivo y revisión F4 antes de activación. Próximo hito: decisión expresa DEC-01. No se modifican implementación, TRACK, F4 ni main. Esta reconciliación verifica existencia y enlaces, no cotejo exhaustivo de conversaciones ni titularidad.

## Actualización de decisión · 2026-12-19
DEC-01 aprobada expresamente por Dirección; sustituye estados anteriores de pendiente de aprobación de DEC-01. DEC-02 en propuesta. Arquitectura general y reservas de auditoría conservan sus estados.

## DEC-02 · Propuesta presentada
[PT2.6-DEC-02](PT2.6-DEC-02.md): matriz de licencias por familias, CC BY 4.0 y Apache-2.0 como propuestas principales; pendiente aprobación expresa. DEC-03 a 05 pendientes.

## DEC-02 · Aprobación y continuidad
DEC-02 aprobada por Dirección el 2026-12-19; sustituye estado anterior pendiente. DEC-03 propuesta siguiente. No se aplican licencias todavía.

## DEC-03 · Propuesta presentada
[PT2.6-DEC-03](PT2.6-DEC-03.md) y [modelo de regímenes específicos](PT2.6-SPECIFIC-RIGHTS-001.svg): libro con régimen editorial propio, identidad separada, imágenes IA sujetas a derechos efectivos. Pendiente aprobación.

## DEC-03 · Aprobación
DEC-03 aprobada expresamente el 2026-12-19; sustituye estado pendiente. Próximo bloque DEC-04.

## DEC-04 · Propuesta presentada
[PT2.6-DEC-04](PT2.6-DEC-04.md) y [modelo privacidad desde diseño](PT2.6-PRIVACY-DESIGN-001.svg): minimización, procesamiento local, alojamiento evaluado y activación separada de participación. Pendiente aprobación y datos operativos.

## DEC-04 · Aprobación
DEC-04 aprobada expresamente el 2026-12-19; sustituye estado pendiente. Datos operativos pendientes. Próximo bloque DEC-05.

## DEC-05 · Propuesta presentada
[PT2.6-DEC-05](PT2.6-DEC-05.md) y [modelo gobernanza progresiva](PT2.6-PARTICIPATION-GOVERNANCE-001.svg): condiciones proporcionales, sin cesión automática, contacto inactivo hasta autorización separada. Pendiente aprobación.

## DEC-05 · Aprobación y cierre del bloque estratégico
DEC-05 aprobada expresamente el 2026-12-19. DEC-01 a DEC-05 aprobadas; bloque estratégico completado. Reservas de auditoría, aprobación sustantiva de arquitectura y datos operativos pendientes. Redacción condicional ES/EN siguiente; no publicación ni contacto.

## Bloque 4 · Plan de redacción
[PT2.6-COPY-PLAN-001](PT2.6-COPY-PLAN-001.md): propuesta de secuencia de redacción condicional ES/EN; arquitectura pendiente de aprobación sustantiva y reservas vigentes.

## Diagrama complementario de integración · Bloque 4
![Arquitectura de integración del corpus legal TGCV](PT2.6-LEGAL-INTEGRATION-001.svg)

Custodia compartida con [PT2.6-COPY-PLAN-001](PT2.6-COPY-PLAN-001.md). Complementa el mapa conceptual original sin sustituirlo ni modificar su estado de aprobación.

## Aprobación de arquitectura · 2026-12-19
Dirección aprueba cuatro documentos legales bilingües, footer global y enlaces contextuales, y orden de redacción COPY-PLAN-001. Bloque 1 cerrado; bloque 4 autorizado para redacción condicional. Reservas de auditoría y publicación vigentes.

## COPY-01 · Candidato editorial
[Licencias y reutilización ES/EN](PT2.6-COPY-01.md), v0.1, pendiente de aprobación y revisión jurídica; no concede licencias ni autoriza publicación.

## Propuesta visual de licencias · custodia
[Especificación e inventario de iconos](PT2.6-LICENSING-VISUAL-001/README.md).

![Resumen visual ES](PT2.6-LICENSING-VISUAL-001/summary-es.svg)

[Resumen EN](PT2.6-LICENSING-VISUAL-001/summary-en.svg). Ocho iconos SVG independientes, recreados conceptualmente; pendiente aprobación y validación visual. No implementación.

## COPY-01 · Aprobación
Dirección aprueba contenido ES/EN, resumen visual e integración posterior el 2026-12-19. Próximo COPY-02. Reconciliación de maestros y reservas de publicación pendientes.

## COPY-02 · Candidato editorial
[Aviso legal y condiciones de uso ES/EN](PT2.6-COPY-02.md), v0.1 pendiente de aprobación editorial, datos del titular y revisión jurídica. Sin publicación.

## COPY-02 · Aprobación
Aprobado el 2026-12-19, con reservas institucionales y jurídicas. Próximo COPY-03.

## COPY-03 · Candidato editorial
[Privacidad ES/EN](PT2.6-COPY-03.md), v0.1 pendiente de aprobación editorial, datos operativos y revisión jurídica. Sin publicación.

## COPY-03 · Aprobación
Aprobado el 2026-12-19, con reservas operativas y jurídicas. Matriz interna custodiada en COPY-03. Próximo COPY-04.

## COPY-04 · Candidato editorial
[Cookies y almacenamiento ES/EN](PT2.6-COPY-04.md), v0.1, incluye tabla pública y matriz interna; pendiente aprobación, auditoría dinámica y revisión jurídica. Sin publicación.

## Correctivo transversal de Dirección · 2026-12-19
La salida a producción de TGCV Web requiere el Demostrador Integrado TGCV implementado y operativo. El corpus público ES/EN se redacta en presente desde esa versión objetivo; no describirlo como experiencia futura. Las afirmaciones de funcionamiento, licencias y privacidad quedan condicionadas a la verificación de F4 y del despliegue final. Los estados históricos y controles internos mantienen el estado real de desarrollo. Aplicar también a Blueprint, Copy, Experience, guía y demás contenidos públicos durante reconciliación. No autoriza publicación ni activa contacto.

## COPY-04 · Aprobación
Aprobado el 2026-12-19. Cuatro documentos editoriales aprobados; reconciliación COPY-05 pendiente. Condición de producción F4:

![Condición de producción](PT2.6-PRODUCTION-GATE-001.svg)

## COPY-05 · Reconciliación en curso
[Expediente COPY-05](PT2.6-COPY-05.md): once adendas verificadas, recepción parcial. Pendientes barrido de copy activo, F4, progreso y matriz de rutas. No cierre.

## Arquitectura de integración legal aprobada
2026-12-19: [PT2.6-ROUTES-001](PT2.6-ROUTES-001.md) aprobado, incluido [diagrama contextual](PT2.6-CONTEXTUAL-LINKS-001.svg). Validaciones pendientes; no publicación.

## Aceptación de Dirección · 2026-12-19
Bloque 4 aceptado y cerrado documentalmente. COPY-05 aceptado. Próximo bloque 5: implementación ES/EN sobre rama candidata derivada de web/integration-current-001. Producción condicionada a F4 operativo y resolución de reservas.

## Bloque 5 · Inicio
[PT2.6-IMP-001](PT2.6-IMP-001.md): rama web/pt2-6-legal-001 creada y verificada, plan de seis unidades custodiado. Próximo IMP-002.

## IMP-002 · Corpus incorporado
[PT2.6-IMP-002](PT2.6-IMP-002.md): ocho fuentes ES/EN verificadas, draft:true por reservas. Build pendiente; próximo IMP-003.

## IMP-003 · Integración visual
[PT2.6-IMP-003](PT2.6-IMP-003.md): resumen visual ES/EN, iconos, anclas y tablas implementados en fuentes, verificados remotamente. Validación visual y build pendientes. Próximo IMP-004.

## IMP-004 · Navegación legal
[PT2.6-IMP-004](PT2.6-IMP-004.md): integración parcial, pendiente guía contribución y validación de control de disponibilidad. No cierre.

## Consolidación IMP-004 · 2026-12-19
IMP-004 completado en fuente tras consolidar disponibilidad y guía contribución; validación pendiente IMP-006. Próximo IMP-005.

## IMP-005 · Infraestructura de licencias
[PT2.6-IMP-005](PT2.6-IMP-005.md) en curso. Infraestructura y colector de avisos custodiados, ejecución y revisión pendientes. [Diagrama disponibilidad legal](PT2.6-LEGAL-AVAILABILITY-001.svg) custodiado.

## Consolidación avisos prioritarios
IMP-005: cuatro avisos prioritarios incorporados; inventario y control de hashes actualizados. Pendiente automatización y ejecución.

## Automatización auditoría licencias
Workflow manual .github/workflows/tgcv-web-license-audit.yml commit 772b9947750ff03843fbdaeb71315f3ded777652; script web/licensing/audit-distribution.mjs commit 8bf1315460846703223aa2292a75487f993d1afe. Lectura remota verificada. Build único, inventario dist, hashes avisos, detección cabecera WASM y candidatos comprimidos, prueba bloqueo esperado y artefacto. No atribuye automáticamente bundles ni dependencias WASM. Pendiente dispatch y revisión; no conectado a publicación. No cierre ni main.

## Matriz de reservas propuesta
Véase [PT2.6-RESERVES-001](PT2.6-RESERVES-001.md). Pendiente aprobación explícita de Dirección; sin cierre ni modificación del gate.

## Diagrama de aceptación progresiva

![Arquitectura de aceptación progresiva PT2.6](PT2.6-PROGRESSIVE-ACCEPTANCE-001.svg)

Fuente canónica: [SVG](PT2.6-PROGRESSIVE-ACCEPTANCE-001.svg). Representa la propuesta de puertas y reservas de PT2.6-RESERVES-001; su custodia no implica aprobación, cierre ni autorización de producción.

## Decisión de Dirección — 2026-12-19
Aprobación expresa de la matriz y arquitectura de aceptación progresiva. IMP-005 aceptado y cerrado técnicamente con reservas R02–R09 trasladadas a sus hitos; R01 resuelta por run 50441999808. Autorizado inicio IMP-006. Sin autorización de publicación, activación de contacto ni modificación de main. TRACK pendiente de reconciliación canónica al cierre correspondiente.
