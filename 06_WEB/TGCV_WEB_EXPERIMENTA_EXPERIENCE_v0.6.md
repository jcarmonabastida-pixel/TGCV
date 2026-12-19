# TGCV Web · Experimenta Experience v0.6
Fecha: 2026-12-18
Estado — Arquitectura y dos ajustes ES aceptados por Dirección. Traducción EN propuesta. Validación visual pendiente.

## Referencias normativas
DEC-WEB-EXPERIMENTA-001 (incluido correctivo v0.6); DEC-WEB-HERO-001; Demostrator Experience v0.3 §§6, 11, 50, 62; TGCV-VALUE-IDENTITY-ARCH-001. Referencia de composición: TGCV-Experimenta-boceto-v0.6.html. Copy asociado: TGCV_WEB_EXPERIMENTA_COPY_v0.6.md.

## Arquitectura
Página principal bilingüe, con cabecera y pie comunes, navegación Explora / Investiga / Aprende / Experimenta / Conecta, selector ES/EN y tema claro/oscuro. Experimenta activo. Un único espacio protagonista: Demostrador Integrado TGCV. No duplicar Playground (Home), aplicaciones (MOI), Cross-Domain Demo, Full Chain o Value Explorer como instrumentos autónomos. ValueLabOS queda sujeto a reflexión específica, sin exclusión definitiva del ecosistema.

## Hero
Título y párrafo según Copy. Imagen aprobada: 06_WEB/assets/TGCV-HERO-001/hero-experimenta.webp, commit 6f214b56bc3c4f9b5a8c2be81d53a0082d1269a0, blob 9185572a1c895de26cc7482c2f1c13e39bec41f0. Motivo Configuraciones alternativas; original 1774 × 887. Misma imagen en ES/EN; no usar activo provisional v0.1. Columna textual 46%, imagen 50%, degradado desde superficie de papel; párrafo a todo el ancho textual. En móvil hasta 48rem, texto e imagen apilados, imagen a ancho completo y degradado vertical. Validar recorte, legibilidad y contraste en ambos temas.

## Demostrador
Título y CTA guía en primera fila; descripción a todo el ancho en segunda fila; apilado en móvil. CTA editorial con flecha, destino Starlight ES/EN pendiente PT4.11, no simular enlace operativo. Área de montaje a todo el ancho útil, altura mínima de referencia clamp(470px,64vh,650px) en escritorio; adaptación al contenido en móvil. Entrada de referencia con tres opciones: Diamond (computacional), ejemplo ficticio (metodológica), espacio libre. Tres columnas en escritorio, una en móvil. No duplicar la entrada real al montar el demostrador ni simular funcionalidades. Mantener advertencia didáctica y distinción entre resultado computacional y evidencia empírica. La nota de boceto no es copy público definitivo.

## Identidad y controles
IBM Plex Sans; TG #176B78 y CV #9C542F en claro; variantes accesibles en oscuro; monograma L1 y pie común. Conservar foco visible, teclado, equivalencia ES/EN, adaptación móvil/tablet/escritorio y movimiento reducido. El boceto no acredita QA funcional, accesibilidad ni navegación real.

## Responsabilidades y aceptación
PT1.5: contenedor ES/EN, navegación, accesibilidad y preparación de integración. PT4.10: montaje real; PT4.11: guía y aceptación funcional. Validar visualmente Hero original, recortes, ancho editorial, espacio protagonista, CTA, temas, idiomas y ausencia de duplicidades. Validación visual pendiente. Sin cambios en TRACK, WBS, main ni publicación.



## Revisión v0.6 · 2026-12-18

Dirección consolida la arquitectura de v0.5 y aprueba dos cambios de redacción. El Hero relaciona las posibilidades de transformación con las oportunidades de construir valor. La introducción explica cómo combinar TGCV y VALUE para explorar, evaluar y fundamentar decisiones. Se conserva la entrada única con tres opciones y el Hero original.

Referencias vigentes · [Boceto](design/experimenta-v0.6/TGCV-Experimenta-boceto-v0.6.html) · [Experience](TGCV_WEB_EXPERIMENTA_EXPERIENCE_v0.6.md) · [Copy](TGCV_WEB_EXPERIMENTA_COPY_v0.6.md).

Se avanza con el contenedor bilingüe PT1.5. Quedan pendientes las pruebas de integración, la revisión visual y la aceptación del paquete. PT4.10 mantiene el montaje y PT4.11 la guía y la aceptación funcional.

## INC-WEB-INTEGRATION-001 · Aceptación y cierre (2026-12-18)

El contenedor ES/EN integrado sobre [38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5](https://github.com/jcarmonabastida-pixel/TGCV/commit/38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5) supera QA integral y revisión humana de Hero, composición y espacio protagonista; [acta](development/work-packages/EXEC-002/INC-WEB-INTEGRATION-001/README.md). Hero original verificado por blob `9185572a1c895de26cc7482c2f1c13e39bec41f0`. La revisión visual/integración pendiente de esta versión se considera satisfecha dentro del alcance de la incidencia; el cierre formal PT1.5 sigue pendiente. PT4.10 conserva el montaje real y PT4.11 la guía y aceptación funcional; no hay CTA con destino simulado ni ejecución del demostrador acreditada.

## Aceptación formal PT1.5 · 2026-12-18

Por autorización expresa de Dirección, [PT1.5-CLOSE-001](development/work-packages/EXEC-002/PT1.5-CLOSE-001.md) acepta y cierra el alcance de Experimenta ES/EN, incluyendo arquitectura, copy y Hero custodiado v0.6. Supera los estados históricos pendientes de validación/aceptación dentro de este alcance. PT4.10 y PT4.11 conservan su alcance independiente; no activa publicación ni enlace simulado.


## Reconciliación normativa PT2.6-COPY-05 · 2026-12-19
Producción exige montaje real PT4.10, guía PT4.11 y aceptación funcional. Integrar footer legal común y acceso contextual a privacidad/almacenamiento y licencias desde la guía; sin duplicar entrada.
Fuente editorial: [corpus legal aprobado](development/work-packages/EXEC-002/PT2.6-DESIGN-001.md). Condición de producción DEC-WEB-PT2.6-PROD-F4. Esta adenda prevalece sobre instrucciones incompatibles anteriores, sin alterar registros históricos ni autorizar publicación.
