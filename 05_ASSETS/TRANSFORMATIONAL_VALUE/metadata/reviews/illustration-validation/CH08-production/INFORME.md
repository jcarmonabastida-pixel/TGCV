# TV-ILLUSTRATION-CH08-PRODUCTION-001 — Candidato gráfico bilingüe

**Fecha:** 2026-12-30. **Dictamen:** producido, renderizado e inspeccionado para revisión de Dirección. No aprobación final de figuras ni integración canónica.

## Base y alcance

- Rama editorial `strategy/transformational-value-learning`. Texto v0.14 aceptado en `30165d64c6e2851b3c4af47a6a42128ec1397624`; autorización de producción verificada en `c70b56ad327c7a124db6ec8e03d71feb91185f8c`.
- Plan gráfico aprobado §§2.4.2–4 y procedimiento [TV-ILLUSTRATION-VALIDATION-001](../PROCEDURE.md). Seis conceptos únicos y seis parejas; 12 SVG originales, 12 PNG de 1440 px, seis láminas bilingües. 
- Registro canónico de 99 TV-DIA, máximo 099. Consulta de directorio canónico 099 respondió como directorio existente (no 404); consultas de las seis rutas TV-DIA-100–105 a la base devolvieron 404. No se dispuso de checkout Git completo ni listado recursivo del árbol; se verificaron los paths canónicos y el registro en la referencia autorizada. Se preserva la rama editorial sin reserva ni alta definitiva hasta la aceptación.
- Candidato v0.15 en rama de revisión separada: únicamente inserciones de presentación, pies, textos alternativos y frases de referencia a seis figuras por lengua; retirada de bloques y restauración de v0.14 recupera literalmente el texto aprobado. Seis nuevas entradas de diagramas en borrador. Sin modificación de glosario, fuentes, metodología, objetivos, ejercicio, síntesis o las 17 obligaciones heredadas.

## Verificación conceptual y visual

| Figura | Apartado | Identificador candidato | Resultado de revisión ES/EN |
|---|---|---|---|
| 8.1 | 8.2 | TV-DIA-100 | VCF y VSM distintos; arquitectura integradora provisional; un VSM y vistas, decisiones, intervención y resultados diferenciados; CCV/IVS separados. Corrección: se separó la etiqueta VCF–VSM del conector de vistas para evitar ambigüedad. |
| 8.2 | 8.4 | TV-DIA-101 | ALIGN separado, seis fases, A5 transversal incluyendo ALIGN, A3 evolutivo, A7 único, permiso explícito de ACT, alternativa de detención y aprendizaje sin ACT. Se ajustaron alcance textual de A5 y altura. |
| 8.3 | 8.5 | TV-DIA-102 | Dos estados de razonamiento hipotético; A5 y dependencias condicionales A2/A3/A4/A6; historial de todos los registros modificados; ninguna causalidad o autorización de ACT. |
| 8.4 | 8.6 | TV-DIA-103 | Cuatro actos en paralelo; A7 único, frontera propuesta/plan autorizado y permiso explícito; ACT habilitado no significa realizado. |
| 8.5 | 8.8 | TV-DIA-104 | Un A2 y una versión de referencia; soportes alternativos O/OR separados de consulta/captura; sin duplicados maestros. |
| 8.6 | 8.9 | TV-DIA-105 | Tres ámbitos con tarjetas equivalentes; puente abierto y soporte opcional, sin causalidad, con límite compartido. Corrección: se separó título EN del subtítulo y diferenciaron los trazos de relaciones. |

Todos los SVG tienen título, descripción, idioma, role=img, texto vectorial seleccionable, paleta TGCV, espacio blanco y etiquetas semánticas. Revisión visual de las seis láminas (ambas versiones por figura, 12 imágenes), dos pasadas de renderizado y reinspección de las tres parejas corregidas. No se observaron recortes, solapamientos, etiquetas ininteligibles o incompatibilidades semánticas residuales en la segunda inspección. No se afirma verificación de render del sitio publicado ni revisión independiente; la legibilidad contextual del formato final queda pendiente.

## Evidencia técnica

- Debian 13, librsvg 2.60.0 mediante API nativa `rsvg_handle_render_document`, Cairo para escritura PNG. No está instalado `rsvg-convert`; se reutiliza el mismo motor y método focalizado del CH07, no se afirma ejecución del CLI acreditado ni del workflow hospedado.
- Fuentes oficiales IBM Plex Sans procedentes del lote acreditado CH07; blobs Git verificados Regular `6ef8dd899da4c15af7bc42f58d8109e07d843a94`, Medium `d9c2edb7305d3ddfc948fe2967c162be2d7c8e7c`, SemiBold `691970511dddb58747bd244fbd92bb387a69847e`. Fontconfig aislado resuelve los tres pesos a los archivos oficiales; no se redistribuyen fuentes. 
- [Manifiesto de render](render-manifest.json), [metadatos](metadata.json), [ubicación y alt](placements.json), [productor](produce.py), [renderizador](render.py), [galería](GALERIA.md). Los scripts esperan directorios `fonts/`, `svg/`, `png/`, `sheets/` y configuración Fontconfig aislada del entorno. Las fuentes y configuración local no se redistribuyen; recuperar del lote acreditado. 
- Para comprobar manualmente el resultado, abrir [manuscrito ES](../../../../book/es/part-02-designing-value/ch-08-introduccion-a-value.md) y [manuscrito EN](../../../../book/en/part-02-designing-value/ch-08-introducing-value.md), o las láminas en la galería.
- Ningún cambio de main, activación de workflow, despliegue o cierre editorial. La aceptación de las figuras y disposición para integración quedan pendientes de Dirección.
