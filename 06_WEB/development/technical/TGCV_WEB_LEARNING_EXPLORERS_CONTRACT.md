# Contrato técnico de los exploradores conceptuales de Learning

El libro TRANSFORMATIONAL VALUE define el contenido y los objetivos didácticos. La web aporta la experiencia interactiva. Este contrato detalla los recursos identificados, sus dependencias, la arquitectura en cuatro capas, la equivalencia ES/EN y las pruebas funcionales previstas.

La base editorial del libro comprende la Parte I completa, capítulos 1–6, en español e inglés. El código de los exploradores no está implementado ni acreditado. Identificar un recurso o disponer de un prototipo descrito no significa que esté aprobado, ejecutado o publicado.

## Condición de inicio

Los exploradores constituyen la segunda etapa de F4. Su implementación requiere la integración aceptada de la Parte I completa ES/EN en Starlight (F2), además de las especificaciones y autorizaciones propias. No depende del cierre del Playground ni del demostrador.

## Arquitectura conceptual y catálogo

Learning (Aprende) integra el libro autónomo TRANSFORMATIONAL VALUE y materiales complementarios. Los exploradores permiten experimentar con escenarios hipotéticos controlados, respuesta inmediata, interpretación y límites explícitos; no repiten figuras ni sustituyen el libro o el demostrador científico. Otros materiales (ejercicios, guías, talleres, cursos) son posibilidades futuras, no compromisos de desarrollo ni cambios de navegación.

Fuente editorial única: [especificación canónica de recursos interactivos](https://github.com/jcarmonabastida-pixel/TGCV/blob/f6d7638d675eed11900fb6b4a56f28d9c254bcda/05_ASSETS/TRANSFORMATIONAL_VALUE/learning-resources/interactive/TV_INTERACTIVE_RESOURCES_SPECIFICATION.md), rama strategy/transformational-value-learning, ruta 05_ASSETS/TRANSFORMATIONAL_VALUE/learning-resources/interactive/TV_INTERACTIVE_RESOURCES_SPECIFICATION.md. Learning Master Architecture §5.6 gobierna la arquitectura conceptual. Cada paquete fijará una revisión editorial autorizada.

| ID documental | Recurso ES / EN | Capítulo / OA / figuras | Objetivo |
|---|---|---|---|
| TV-CE-001 | Explorador contrafactual / Counterfactual Explorer | 6.5 / OA6.4 / 6.14 | Distinguir cambio observado y efecto causal hipotético |
| TV-CE-002 | Explorador de posibilidades y valor / Possibilities and Value Explorer | 6.6 / OA6.5 / 6.15–6.18 | Independencia entre cambio estructural y consecuencias económicas |
| TV-CE-003 | Explorador de distribución y mejora de Pareto / Distribution and Pareto Improvement Explorer | 6.7 / OA6.6 / 6.22–6.24 | Distinguir mejora agregada, individual y de Pareto |

```mermaid
flowchart TD
 L[Learning / Aprende] --> B[Libro autónomo]
 L --> M[Materiales complementarios]
 M --> E[Exploradores conceptuales]
 B -. objetivos y referencias .-> E
 E --> C1[CE-001 Contrafactual]
 E --> C2[CE-002 Posibilidades y valor]
 E --> C3[CE-003 Distribución y Pareto]
 M -. futuro .-> F[Ejercicios, guías, talleres y cursos]
```

## Estado editorial y técnico

| Estado | CE-001 | CE-002 | CE-003 |
|---|---|---|---|
| Identificado y especificado | Sí | Sí | Sí |
| Prototipo descrito | Sí | Sí | Sí |
| Prototipo ejecutable recuperado | No acreditado | No acreditado | No acreditado |
| Aprobación editorial integral | Pendiente acreditar | Pendiente acreditar | Pendiente acreditar |
| Implementación web | No acreditada | No acreditada | No acreditada |
| Verificación funcional y ES/EN | Pendiente | Pendiente | Pendiente |
| Publicación | No acreditada | No acreditada | No acreditada |

La expansión a ocho posibilidades de CE-002 tiene aprobación previa según el texto aportado; no implica aprobación integral. Tres recursos recuperados, cero implementaciones o aceptaciones acreditadas; catálogo global pendiente. Identificado = localizado y vinculado; especificado = objetivos y comportamiento definidos; aprobado = decisión registrada; prototipado = representación funcional acreditada; implementado = código versionado integrado; verificado = pruebas y evidencias recuperables; publicado = distribución autorizada. No confundir estados.

## Activos y reutilización

| Activo editorial | Uso / estado |
|---|---|
| Learning Master Architecture y especificación canónica | Localizados; autoridad conceptual y funcional |
| Capítulo 6 ES/EN, OA6.4–OA6.6, figuras 6.14–6.24 seleccionadas | Referencias identificadas; aceptación individual no comprobada en esta revisión |
| Prototipos del apartado 2.4.5 | Comportamiento descrito; código no recuperado |
| Glosario y notas de investigación | Terminología y contexto; seleccionar fuentes aprobadas |
| PoC Learning/Starlight | Localizada en inventario; auditar preparación y sincronización antes de elegir mecanismo |

| Código e infraestructura web | Reutilización candidata |
|---|---|
| web/src/styles/tokens.css, global.css | Sistema de diseño |
| web/src/components/layout/Container.astro, Section.astro, Header.astro, Footer.astro | Contenedores, identidad y navegación |
| web/src/content.config.ts | Contenidos |
| web/src/components/home/NewPossibilities.astro | Referencia visual, no motor |
| Astro/Starlight | Plataforma única |
| Vitest, Playwright, axe-core | Validación lógica, E2E, responsive y accesibilidad |

Árbol web inspeccionado en 1232fc5a0751392b6ca7dcdb1ba78202e19f5b2f; compatibilidad efectiva pendiente. Playground y Full Chain pueden aportar patrones o componentes visuales genéricos previa auditoría; no imponer su motor a modelos didácticos deterministas. Value Explorer no tiene código implementado según inventario; demostrador integrado diferenciado; ValueLabOS no es dependencia. No crear un segundo motor científico.

## Estrategia integrada SP2/SP4 y dependencias

SP2 conserva autoridad editorial, objetivos, aprobación y fidelidad; SP4 diseña, implementa, integra y verifica. Reutilizar paquetes vigentes, sin renumerar ni ampliar el catálogo aprobado. SP4-LR.1–LR.4 siguen provisionales. La recuperación del catálogo y la aprobación editorial son condiciones de diseño antes de implementar.

| Paquete existente | Entregable necesario |
|---|---|
| PT1.1 | Infraestructura, identidad, componentes comunes |
| PT1.4 | Entrada Aprende y conexión Starlight |
| PT2.1 | Arquitectura y navegación Starlight |
| PT2.4 | Capítulos, objetivos, figuras y referencias aprobadas |
| SP2-IE.1 | Contrato editorial |
| SP2-IE.2 | Sincronización reproducible |
| SP2-IE.3 | Incorporación de contenidos aprobados |
| SP2-IE.4 | Fidelidad editorial y visual |
| SP2-IE.5 | Actualización permanente |
| SP4-LR.1 | Recuperar catálogo, fuentes, estado y carencias |
| SP4-LR.2 | Diseño funcional/técnico y aceptación acordada |
| SP4-LR.3 | Implementación autorizada Astro/Starlight |
| SP4-LR.4 | Validación, aceptación e integración |
| F5 | Aceptación integrada; publicación separadamente autorizada |

```mermaid
flowchart TD
 subgraph SP2[SP2 · autoridad editorial]
 A[PT2.4 Libro y objetivos]
 B[SP2-IE.1–IE.5 Contrato y sincronización]
 end
 A --> C[Especificaciones aprobadas ES/EN]
 B --> C
 subgraph SP4[SP4 · desarrollo técnico]
 D[LR.1 Recuperar catálogo] --> E[LR.2 Diseñar]
 E --> F[LR.3 Implementar] --> G[LR.4 Verificar y aceptar]
 end
 C --> D
 G --> H[F5 Aceptación integrada]
```

No exigir completar el demostrador para desarrollar exploradores con dependencias propias resueltas; PT2.7 depende de la aceptación del demostrador, no de todos los exploradores. Aplicar modelo Cloud-first de siete pasos y paquete autorizado como unidad de trabajo.

## Arquitectura técnica prevista

Un único Astro con Starlight para contenidos detallados, páginas didácticas enlazadas al libro, componentes interactivos compartidos y lógica determinista sin servidor obligatorio. Evaluar Astro/TypeScript ligero; hidratación, rutas y frameworks adicionales pendientes de diseño, sin nuevas dependencias autorizadas.

```mermaid
flowchart TD
 A[Astro · identidad, navegación, diseño] --> S[Starlight · contenidos ES/EN, índices, búsqueda]
 S --> B[Libro · capítulos y referencias]
 S --> R[Recursos complementarios · páginas didácticas]
 B <-.-> R
 R --> C[Componentes comunes · controles, resultados, interpretación]
 C --> E1[CE-001]
 C --> E2[CE-002]
 C --> E3[CE-003]
```

Estructura común: identificación y descripción, objetivo didáctico, contexto, instrucciones, escenario inicial, controles, representación, interpretación dinámica, limitaciones, restablecimiento y enlace al apartado del mismo idioma.

| Capa | Responsabilidad |
|---|---|
| Editorial | Textos, objetivos, instrucciones, advertencias, referencias |
| Lógica | Cálculos, entradas válidas, invariantes y clasificación; independiente de idioma e interfaz |
| Presentación | Controles, diagramas, tablas y mensajes |
| Integración | Rutas, idiomas, navegación, estilos, pruebas |

## Requisitos transversales

ES/EN: versiones completas y equivalentes en objetivos, alcance, variables, límites, pasos, escenarios, mensajes dinámicos, etiquetas accesibles y referencias del mismo idioma. Lógica única; formato regional de cifras y moneda sin alterar valores internos. No publicar una lengua incompleta como sustituto de la otra.

Accesibilidad: objetivo propuesto WCAG 2.2 AA sujeto a reconciliación general; teclado completo, orden y foco visible, nombres/valores/unidades accesibles, alternativa de entrada precisa cuando necesaria, resultados textuales, anuncios dinámicos no excesivos, significado no exclusivo del color, contraste, reset predecible, alternativas a gráficos, ampliación de texto y reducción de movimiento.

Responsive: escritorio/tableta/móvil, sin scroll horizontal general, controles táctiles, textos legibles, gráficos y tablas adaptables, orden lógico conservado, ampliación accesible de figuras cuando necesaria y compatibilidad con navegación Starlight.

```mermaid
flowchart LR
 D[Escritorio: controles y resultados simultáneos]
 T[Tableta: composición adaptable]
 M[Móvil: secuencia vertical y controles táctiles]
 D --- T --- M
```

## Pruebas de aceptación

La especificación editorial enlazada gobierna variables y cálculos; la siguiente matriz es el contrato de aceptación derivado, no evidencia ejecutada.

| ID | Entrada | Esperado |
|---|---|---|
| CE1-T01 | Contrafactual 90.000 | 8.000 EUR |
| CE1-T02 | 82.000 | 0 |
| CE1-T03 | 70.000 | −12.000 |
| CE1-T04 | 110.000 | 28.000 |
| CE1-T05 | Cualquier entrada válida | Ahorro observado 18.000 constante |
| CE2-T01 | Expansión; 12.000/20.000 | +3; −8.000 EUR |
| CE2-T02 | Contracción; 20.000/12.000 | −2; +8.000 EUR |
| CE2-T03 | Reconfiguración; importes iguales | Cardinalidad y balance sin cambio |
| CE2-T04 | 30.000/0 | +30.000 |
| CE2-T05 | 0/30.000 | −30.000 |
| CE2-T06 | Cambiar estructura | Balance inalterado |
| CE2-T07 | Cambiar economía | Espacio inalterado |
| CE2-T08 | Reconfiguración | Dos sustituciones |
| CE3-T01 | (90,30), t=0 | Mejora agregada, no Pareto |
| CE3-T02 | (90,30), t=10 | (80,40), Pareto |
| CE3-T03 | (40,40), t=0 | Sin mejora estricta |
| CE3-T04 | (30,30), t=0 | Pérdida agregada |
| CE3-T05 | (90,30), t=50 | (40,80), Pareto |
| CE3-T06 | (90,30), t=55 | (35,85), no Pareto |
| CE3-T07 | (90,30), t=90 | (0,120), total conservado |
| CE3-T08 | (40,40), t=5 | (35,45), sin mejora agregada ni Pareto |
| CE3-T09 | Cambiar resultado individual | Transferencia vuelve a cero |

Añadir límites, entradas inválidas, pasos, reset y conservación de invariantes. Vitest para lógica; Playwright para controles, navegación, responsive y Chromium/Firefox/WebKit; axe-core y revisión manual con teclado/lector de pantalla; paridad ES/EN automatizada y editorial; build Astro/Starlight y revisión didáctica SP2. Aplicar workflow general, custodia y aceptación por paquete. Ninguna prueba de exploradores ejecutada en esta consolidación.

## Sincronización y mantenimiento

```mermaid
flowchart TD
 A[Rama editorial · fuente canónica] --> B[SP2-IE · selección, revisión Git e integridad]
 B --> C[SP4 · representación web derivada]
 C --> D[Validación editorial y técnica]
 D --> E[Aceptación y publicación autorizada]
```

Sin escritura inversa sobre el libro ni fusión completa de ramas. Registro por recurso: ID, versión, capítulo, OA, fuentes ES/EN, commit editorial, aprobación, código asociado, pruebas y evidencias. Cambios conceptuales en fuente editorial aprobada; correcciones técnicas web sin alterar significado. Revalidar al sincronizar; publicación separada.

## Carencias y puerta de avance

| ID | Carencia / resolución |
|---|---|
| GAP-LR-001 | Catálogo global no acreditado; recuperar registros de capítulos |
| GAP-LR-002 | Persistencia original de 2.4.5 no acreditada; nueva especificación consolidada, recuperar evidencia original |
| GAP-LR-003 | Código ejecutable de prototipos no recuperado; determinar disponibilidad |
| GAP-LR-004 | Aprobación editorial integral pendiente de acreditar |
| GAP-LR-005 | Textos completos de interfaz ES/EN pendientes |
| GAP-LR-006 | Confirmar inicial/reset CE-002: expansión, 12.000/20.000 |
| GAP-LR-007 | Definir incremento de transferencia CE-003 |
| GAP-LR-008 | Rutas definitivas pendientes de diseño |
| GAP-LR-009 | Reutilización efectiva pendiente de auditoría |
| GAP-LR-010 | Evidencias de aceptación técnica pendientes de desarrollo autorizado |

Ubicación canónica editorial ya creada: learning-resources/interactive/TV_INTERACTIVE_RESOURCES_SPECIFICATION.md. Source Inventory registra recuperación parcial y Work Packages conserva alcance y puertas. No inventar recursos ni declarar cierre LR.1, iniciar LR.2/LR.3 o publicar por esta consolidación.

## Autoridad, vigencia y mantenimiento

SP2 es responsable de la fidelidad editorial y de la sincronización con el libro; SP4 diseña e implementa la interacción y sus pruebas. Los cambios conceptuales se realizan en la rama editorial y se importan de forma reproducible. Una corrección de código nunca debe modificar el sentido científico o didáctico.

Este documento es una especificación de diseño y aceptación, no una aprobación de implementación ni una evidencia de ejecución.
