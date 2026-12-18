# DEC-WEB-EXPERIMENTA-001 · Alcance de Experimenta
**Fecha:** 2026-12-18
**Estado** — Arquitectura consolidada por Dirección. PT1.5 en preparación. Véase la revisión v0.6.

## Decisiones de Dirección
1. El Playground reside en Home. No repetirlo en Experimenta ni crear una segunda instancia.
2. Experimenta se reserva al Demostrador Integrado TGCV, con espacio suficiente para una experiencia central y un área de trabajo amplia. No presentar TGCV Cross-Domain Demo como laboratorio autónomo en esta página.
3. Retirar la sección Aplicaciones, que respondía a la antigua unión Labs & Applications. La exploración de oportunidades de aplicación se resuelve en el MOI y se vincula a la investigación aplicada de TGCV. No duplicar el catálogo ni los filtros en Experimenta.
4. Full Chain y Value Explorer son piezas integradas dentro del Demostrador Integrado TGCV. No mostrarlas al público como experiencias autónomas.
5. Dirección plantea una reflexión específica sobre ValueLabOS, que aparece en el libro. Su ubicación, papel y eventual desarrollo permanecen abiertos; no asimilarlo al demostrador ni inferir disponibilidad operativa. La decisión de excluir una tarjeta independiente del primer boceto es provisional y no elimina ValueLabOS del libro ni de la arquitectura del ecosistema.

## Reconciliación normativa
Esta decisión prevalece sobre IA §29.7, Content Blueprint §20.5, los mapas y las tablas anteriores de Labs & Applications y las referencias incompatibles de PT1.5. Se conserva el historial sin hacer de los antiguos requisitos de catálogo y Aplicaciones condiciones de aceptación. PT1.5 se centra en la página contenedora ES/EN, accesibilidad, navegación e integración preparada; PT4.10 mantiene el montaje y PT4.11 la guía y aceptación funcional. Sin cambios en la WBS, en las autorizaciones F4, contenidos científicos, el MOI, Home, libro o publicación. Conservar los contratos del Demostrator Experience v0.3, particularmente §§6, 11, 50 y 62, y la separación TGCV–VALUE–ValueLabOS de TGCV-VALUE-IDENTITY-ARCH-001.

## Antecedentes de la revisión
El boceto v0.5 deberá materializar esta arquitectura sin duplicar la pantalla de entrada ni simular funcionalidades; Hero y área de demostración se coordinarán con el diseño F4. La reflexión sobre ValueLabOS no es una autorización de lanzamiento, una nueva línea prioritaria de ejecución ni una decisión de exclusión definitiva. No se altera el estatuto de ninguno de los 46 WP.

## Enmienda de Dirección · CTA de la guía de uso · 2026-12-18

Experimenta incluirá un acceso editorial inequívoco a la guía de uso específica del Demostrador Integrado TGCV, que se construirá en PT4.11 (Guía de uso técnico y acta funcional). Rotulación propuesta ES «Guía de uso del Demostrador →» / EN «Demonstrator user guide →», junto al título del demostrador, sin restar espacio al instrumento. Destinos Starlight ES/EN pendientes de definir y verificar en el WP correspondiente. Mostrar en el boceto estático como referencia de composición, sin destino simulado; habilitar el enlace real únicamente cuando la guía esté disponible. No se autoriza PT4.11 ni se modifica TRACK. El acceso a la guía se incorpora a los requisitos de diseño y aceptación de PT1.5/PT4.10, preservando la responsabilidad de PT4.11.

## Ajuste solicitado por Dirección · Hero y ancho de lectura · 2026-12-18

Dirección señala una incidencia con la imagen Hero del boceto y solicita aprovechar el ancho disponible del texto bajo el título. Solución candidata v0.4: recuperar el activo Hero depositado en GitHub (hero-experimenta-v0.1.webp, blob ebff6c25a1148169f1ddb810a9ee37027f4c4ec8), preservar la composición y evitar interferencia texto/fotografía; el párrafo Hero ocupará toda la columna textual sin límite adicional de caracteres. En la cabecera del demostrador, título y CTA guía en la primera fila, descripción en una segunda fila a todo el ancho útil; en móvil, apilado. El ajuste no acredita la aprobación de la imagen, QA renderizada ni aceptación de PT1.5. Los textos, contenido y tamaño del área protagonista no cambian.

## Correctivo v0.5 · Identidad del Hero · 2026-12-18

Dirección identifica como incorrecta la imagen del boceto v0.4. La referencia de activo de dicho ajuste queda expresamente sustituida por la familia visual aprobada DEC-WEB-HERO-001, custodiada en el commit `6f214b56bc3c4f9b5a8c2be81d53a0082d1269a0`, directorio `06_WEB/assets/TGCV-HERO-001/`. Para Experimenta se utilizará `hero-experimenta.webp` (blob Git `9185572a1c895de26cc7482c2f1c13e39bec41f0`), motivo «Configuraciones alternativas», original PNG de 1774 × 887 px. Referencia: [README de custodia](https://github.com/jcarmonabastida-pixel/TGCV/blob/6f214b56bc3c4f9b5a8c2be81d53a0082d1269a0/06_WEB/assets/TGCV-HERO-001/README.md).

El boceto autocontenido `TGCV-Experimenta-boceto-v0.5.html` sustituye la imagen en ES y EN; conserva copy, composición, ancho editorial, CTA de guía, área del demostrador, identidad, temas y responsive de v0.4. No regenerar la imagen ni reutilizar el activo provisional v0.1. La revisión visual del boceto v0.5 sigue pendiente. Esta enmienda no constituye aceptación de PT1.5, autorización de implementación, publicación ni cambio de TRACK.


## Custodia del boceto · 2026-12-18

El [HTML bilingüe v0.5](https://github.com/jcarmonabastida-pixel/TGCV/blob/0bd595fef3a5c446409caa197b7dda1933ece0ac/06_WEB/design/experimenta-v0.5/TGCV-Experimenta-boceto-v0.5.html) se recuperó del commit de custodia y coincide íntegramente con el archivo de referencia (263 475 bytes, SHA-256 `4bda9098119ded56ab5b68262216693ec525eab005545c251d49a1cf4ef6b048`). Ambas versiones incorporan el mismo WebP aprobado. Véanse [Experience](TGCV_WEB_EXPERIMENTA_EXPERIENCE_v0.5.md) y [Copy ES/EN](TGCV_WEB_EXPERIMENTA_COPY_v0.5.md).

## Revisión v0.6 · 2026-12-18

Dirección consolida la arquitectura de v0.5 y aprueba dos cambios de redacción. El Hero relaciona las posibilidades de transformación con las oportunidades de construir valor. La introducción explica cómo combinar TGCV y VALUE para explorar, evaluar y fundamentar decisiones. Se conserva la entrada única con tres opciones y el Hero original.

Referencias vigentes · [Boceto](design/experimenta-v0.6/TGCV-Experimenta-boceto-v0.6.html) · [Experience](TGCV_WEB_EXPERIMENTA_EXPERIENCE_v0.6.md) · [Copy](TGCV_WEB_EXPERIMENTA_COPY_v0.6.md).

Se avanza con el contenedor bilingüe PT1.5. Quedan pendientes las pruebas de integración, la revisión visual y la aceptación del paquete. PT4.10 mantiene el montaje y PT4.11 la guía y la aceptación funcional.

## INC-WEB-INTEGRATION-001 · Aceptación y cierre (2026-12-18)

El contenedor bilingüe, Hero custodiado y arquitectura v0.6 han sido revisados favorablemente por Dirección sobre [38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5](https://github.com/jcarmonabastida-pixel/TGCV/commit/38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5); [acta](development/work-packages/EXEC-002/INC-WEB-INTEGRATION-001/README.md). La incidencia de integración está cerrada; aceptación formal PT1.5 y trabajos PT4.10/PT4.11 permanecen diferenciados. No activa publicación ni guía inexistente.

## Aceptación formal PT1.5 · 2026-12-18

Por autorización expresa de Dirección, [PT1.5-CLOSE-001](development/work-packages/EXEC-002/PT1.5-CLOSE-001.md) acepta y cierra el alcance de Experimenta ES/EN, incluyendo arquitectura, copy y Hero custodiado v0.6. Supera los estados históricos pendientes de validación/aceptación dentro de este alcance. PT4.10 y PT4.11 conservan su alcance independiente; no activa publicación ni enlace simulado.

