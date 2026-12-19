# BE-12 · Contrato de sincronización v0.1

Estado: alternativa B seleccionada por Dirección y mandato autorizado en PT2.4-IMPL-001; mecanismo y procedimiento aceptados con reservas en [SP2-IE-CLOSE-002](../development/work-packages/SP2/SP2-IE-CLOSE-002.md). Alcance PREVIEW_ONLY, sin promoción ni publicación; IE.4 pendiente.

## Entradas y autoridad
Fuente única strategy/transformational-value-learning, revisión inicial 5861c6e4f302f49efa07b39ab5acf3c3c5cffc1f, raíz 05_ASSETS/TRANSFORMATIONAL_VALUE. Admitir mediante lista explícita de IDs, revisiones y actas; 12 capítulos ES/EN, dos síntesis, 86 términos, 178 SVG; bibliografía sujeta a BE-10. No admitir borradores por presencia en árbol. Contrastar permisos y fuente técnica exacta. PoC excluida como fuente.
## Operación
1. Recuperar revisión exacta en lectura; comprobar identidad, autorización, pares y rutas seguras. STOP ante discrepancias.
2. Inventariar fuentes, referencias, activos y dependencias directas/inversas. Resolver IDs y anclajes BE-02/08/09/10; no inventar destinos.
3. Generar en staging aislado mediante reglas versionadas y parser estructurado; preservar texto, numeración, énfasis, fórmulas, datos, pies, reservas, ejercicios y soluciones. Adaptar únicamente representación, frontmatter, componentes, enlaces y SVG temáticos. No IA ni escritura editorial.
4. Generar índices, glosario y bibliografía admitida; activar exploradores solo aceptados y disponibles. Separar componentes de derivados. Detectar altas, bajas autorizadas, renombrados y dependencias inversas. No borrar archivos ajenos al inventario gestionado.
5. Validar staging íntegro antes de promover a rama aislada. Ante STOP no promover; conservar diagnóstico. Comparar generación completa e incremental, segunda ejecución y hashes. Metadatos de ejecución fuera de resultados deterministas.
6. Persistir derivados y manifiesto, recuperar commit exacto y verificar. QA integrado y aceptación de Dirección separados de publicación.
7. F5 transfiere selectivamente versión autorizada, sin acceso editorial durante build de producción; comprobar integridad, licencias, despliegue y restauración.
## Mantenimiento
Cambios conceptuales en origen editorial; presentación en componentes/reglas web; nunca editar derivados manualmente. Actualización incremental calcula cierre transitivo de dependencias, incluida búsqueda e índices; si no puede demostrar cobertura, regeneración completa. Nuevas partes por registro autorizado, no por número fijo. Conservar anclajes y registrar redirecciones si se aprueban cambios. GitHub Actions preferente; nombres Book Sync, Book Validation, Web Release lógicos. Sin publicación automática. Sin nuevos WP ni gasto adicional.
## Evidencias
Manifiesto JSON, matriz de validación, informe de diferencias, hashes y commits, resultados de build/QA, aceptación y manifiesto de release separado. El esquema es propuesta, no prueba de ejecución. Contrastar rutas físicas y workflows con candidato real. Aplicar SP2-IE.1–5 y Plan Maestro D-ARQ-01–05.

## Procedimiento de mantenimiento · REC-003

[Procedimiento permanente vigente](BE-12-update-procedure.md), [dictamen REC-003-RESULT](../development/work-packages/SP2/SP2-IE-REC-003-RESULT.md) y [cierre aceptado IE.2/IE.5](../development/work-packages/SP2/SP2-IE-CLOSE-002.md). Implementación validada e integrada al SHA 9411cc0fc454e60a597cbf3abd3ce16976698d6c, con reservas de fixtures, rendimiento y fallback conservador; no modifica las puertas ni certifica los controles pendientes de IE.4.
