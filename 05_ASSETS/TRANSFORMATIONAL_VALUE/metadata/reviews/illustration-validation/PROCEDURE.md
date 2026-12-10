# TV-ILLUSTRATION-VALIDATION-001 — Procedimiento de validación de ilustraciones

Estado: procedimiento ordinario simplificado por decisión de Dirección del 2026-12-10. Aplicable a todos los capítulos ES/EN. Primera aplicación pendiente: capítulo 6, TV-DIA-013–045 (66 SVG, 33 parejas). Control 5 abierto.

## Objetivo y modelo operativo

Garantizar calidad editorial, fidelidad tipográfica y equivalencia bilingüe de las ilustraciones. GitHub conserva los originales y resultados canónicos; Codex Cloud ejecuta el ciclo de renderizado y corrección. La validación hospedada mediante GitHub Actions es complementaria, no una puerta obligatoria para el cierre editorial.

```mermaid
flowchart TD
 A[Ilustraciones originales en GitHub] --> B[Renderizado en Codex Cloud]
 B --> C[Inspección visual y equivalencia ES/EN]
 C --> D{¿Hay defectos?}
 D -->|Sí| E[Corregir SVG]
 E --> B
 D -->|No| F[Integración editorial en GitHub]
 F --> G[Cierre del control editorial]
```

## Procedimiento ordinario

1. Identificar capítulo, rango de figuras, revisión Git y originales ES/EN. Comprobar inventario y checkout limpio de la referencia editorial autorizada.
2. Reutilizar el renderizador librsvg/rsvg-convert acreditado en el entorno aislado, con IBM Plex Sans oficial y pesos 400/500/600 efectivos. Comprobar disponibilidad, versiones, fuentes y una prueba focalizada cuando cambie el entorno. No usar CairoSVG como evidencia final de fidelidad tipográfica.
3. Renderizar todos los SVG a resolución controlada (referencia 1440 px de ancho), en salida nueva; generar PNG individuales y láminas ES/EN sobre blanco. Comprobar conteos, dimensiones y errores explícitos.
4. Inspeccionar todas las figuras y parejas: legibilidad, tipografía, recortes, solapamientos, contraste, conectores, exactitud conceptual y matemática, equivalencia lingüística, pies, ubicación y textos alternativos. No inferir aprobación visual de un PASS técnico.
5. Corregir defectos editoriales dentro del alcance autorizado y repetir renderizado e inspección de las figuras afectadas. Conservar identidad editorial y trazabilidad de cambios.
6. Integrar las correcciones aprobadas exclusivamente en la rama editorial; verificar lectura remota. Registrar informe breve, revisión Git, inventario, versiones, resultados por figura y correcciones. Conservar el script reutilizable. Cerrar control 5 solo tras inspección efectiva y aceptación editorial.

## Criterios de aceptación

| Control | Criterio |
|---|---|
| Originales | Inventario completo, identidad Git y XML válido |
| Renderizado | Sin errores ni sustitución tipográfica; conteos exactos |
| Calidad visual | Todas las figuras inspeccionadas y defectos resueltos |
| Equivalencia | Todas las parejas ES/EN contrastadas |
| Trazabilidad | Informe y manifiesto vinculados a la revisión Git |
| Cierre | Correcciones integradas y verificadas; dictamen editorial registrado |

## Límites y proporcionalidad

No repetir acreditaciones multiplataforma ni revisiones exhaustivas de infraestructura por capítulo si el entorno y el renderizador no cambian. Ante fallo real, resolverlo de forma focalizada y documentar la limitación. No ampliar permisos, modificar main, activar workflows ni desplegar sin autorización específica. GitHub Actions puede incorporarse posteriormente a la publicación automatizada del libro; su ejecución hospedada no condiciona el cierre editorial ordinario. TGCV-Exchange es canal privado temporal cuando sea necesario; no exigir transferencias redundantes. La custodia permanente externa es opcional y requiere autorización específica; el informe y manifiesto canónicos se conservan en TGCV.

## Aplicación inicial: capítulo 6

Reutilizar el candidato C01–C09 disponible en Codex Cloud, sin convertir su integración técnica previa en requisito para renderizar. El productor informó 25/25 regresiones PASS en Debian 13 y 25/25 en Ubuntu 24.04 aislado, librsvg 2.60.0 y pesos correctos; no se ha reejecutado independientemente ni acreditado runner hospedado. La revisión íntegra del código y su integración siguen pendientes; no afirmar que el script vigente en GitHub incorpora el candidato.

Pendientes: renderizar 66 SVG, generar 33 parejas, inspeccionar todas, corregir, integrar resultados aprobados y cerrar control 5. Esta actualización documental no constituye ejecución ni autorización adicional para activar Actions. La autorización previa de integración técnica controlada conserva sus límites; el encargo histórico no debe utilizarse sin adaptar su alcance al procedimiento vigente.

## Referencias y antecedentes

- [Autorización de integración C01–C09](INTEGRATION_C01_C09_AUTHORIZATION.md).
- [Revisión independiente de consolidación](CONSOLIDATION_001_INDEPENDENT_REVIEW.md).
- [Revisión V01–V10](V01_V10_INDEPENDENT_REVIEW.md).
- [Recepción focalizada](TRANSFER_001_INDEPENDENT_REVIEW.md).
- [Procedimiento anterior íntegro, historial de autorizaciones y evidencias](https://github.com/jcarmonabastida-pixel/TGCV/blob/7cfd469d9a0393dd76a8190b5318c17f1ef320d9/05_ASSETS/TRANSFORMATIONAL_VALUE/metadata/reviews/illustration-validation/PROCEDURE.md).
- [Script anterior a integración](validate.py), [plantilla inactiva opcional](workflow.template.yml), [encargo histórico capítulo 6](CODEX_TASK_CH06.md).

La presente versión sustituye el modelo operativo anterior; los antecedentes se conservan en Git y no constituyen puertas adicionales del procedimiento ordinario.
