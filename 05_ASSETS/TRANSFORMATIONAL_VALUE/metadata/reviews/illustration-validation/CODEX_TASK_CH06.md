# TV-ILLUSTRATION-VALIDATION-001 — Encargo editorial Codex Cloud · capítulo 6

## Objetivo

Aplicar el [procedimiento simplificado vigente](PROCEDURE.md) al capítulo 6 del libro Transformational Value: renderizar 66 SVG (TV-DIA-013–045), generar 33 parejas ES/EN, inspeccionar todas las figuras y preparar las correcciones editoriales necesarias. Reutilizar el trabajo técnico C01–C09, sin repetir acreditaciones de infraestructura.

## Ejecución

Reanudar preferentemente la tarea Cloud que produjo TV-ILLUSTRATION-CONSOLIDATION-001. Repositorio jcarmonabastida-pixel/TGCV, rama editorial strategy/transformational-value-learning. Verificar identidad Git, originales, ambos manuscritos y registro de contenidos. La base anterior 991f1514e407ea9cc2a9d2c8369d90eb8e096cd5 es admisible si los activos editoriales relevantes coinciden con la rama vigente; documentar la comparación. Preservar el candidato y evidencias existentes. Si es necesario recuperar el candidato, usar el ZIP del [commit exacto de Exchange](https://github.com/jcarmonabastida-pixel/TGCV-Exchange/commit/df98bc4fc22b3f808ab3d33e7deed622acb60169), tamaño 1501143 bytes, SHA-256 d8d6e11b519ffddcc958e3393ab4936feffb9f45b1aa37043d76543e2c4f4186; comprobar integridad antes de extraer. No usar el antiguo validate.py de GitHub como sustituto del candidato librsvg.

1. Reutilizar rsvg-convert 2.60.0, IBM Plex Sans oficial Regular/Medium/SemiBold y Pillow del entorno acreditado. Comprobar disponibilidad y resolución efectiva de pesos 400/500/600; repetir prueba focalizada solo si cambió el entorno o falta evidencia aplicable.
2. Ejecutar el validador candidato con capítulo 6, first-id 13 y last-id 45, según su RUNBOOK. Usar salida nueva, ancho de referencia 1440 px, 66 PNG individuales y 33 láminas sobre blanco. Comprobar conteos y errores.
3. Inspeccionar visualmente cada PNG y pareja: tipografía, legibilidad, recortes, solapamientos, contraste, conectores, exactitud conceptual y matemática, equivalencia ES/EN. Contrastar pies, ubicación y textos alternativos con ambos manuscritos. Registrar resultado por figura. Si no es posible inspeccionar imágenes, declarar ese control pendiente.
4. Preparar correcciones locales de defectos editoriales, sin cambiar conceptos aprobados, Core ni capítulos cerrados. Rerenderizar e inspeccionar las figuras afectadas y comprobar inventario final. Registrar cambios y hashes.
5. Entregar informe breve, manifiesto, diff de correcciones si existe y acceso a las láminas para revisión editorial. Conservar el script reutilizable. Usar TGCV-Exchange solo si es necesario y conforme a su política y autorización aplicable; no repetir transferencias ya acreditadas.

## Entrega y límites

Informar conteos reales, incidencias, correcciones, figuras pendientes y revisión Git. No declarar PASS visual sin inspección efectiva. No commit/push editorial de correcciones hasta su aceptación; no modificar main, activar Actions, desplegar, ampliar permisos ni usar TinyFish. La integración técnica previa del candidato y la prueba en runner hospedado no son requisitos de esta ejecución editorial. No cerrar control 5 hasta aceptación e integración verificadas.

Este encargo sustituye las etapas operativas anteriores. Los antecedentes se conservan en [la versión histórica](https://github.com/jcarmonabastida-pixel/TGCV/blob/5b95cbc0e7ba143ed2b484ce3800dd1b6c5a1b76/05_ASSETS/TRANSFORMATIONAL_VALUE/metadata/reviews/illustration-validation/CODEX_TASK_CH06.md) y en [el informe de consolidación](CONSOLIDATION_001_INDEPENDENT_REVIEW.md). La ejecución completa se inicia mediante el lanzamiento del encargo por Dirección en Codex Cloud; esta actualización documental no acredita su ejecución.
