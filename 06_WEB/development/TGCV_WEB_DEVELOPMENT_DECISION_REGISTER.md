# TGCV — Registro de decisiones de desarrollo

## DEC-SP4-INTEGRATED-001 — Demostrador integrado TGCV

**Estado:** aprobada y confirmada por la dirección. **Fuente:** Plan maestro TGCV, páginas 110–112. Prevalece sobre cualquier formulación anterior que proponga dos aplicaciones o derive requisitos del caso clínico.

El demostrador TGCV será único e integrado desde el diseño. Full Chain proporciona el motor del sistema modelado, espacio de transformaciones accesibles, exploración y selección de trayectorias y restantes operaciones TGCV. VALUE estructura el recorrido por sus fases y habilita interacciones de contexto, propósito, criterios de valor, evaluación de alternativas y decisiones. Value Explorer no es un segundo motor ni aplicación. El caso clínico queda excluido como fuente de requisitos. Diseñar conjuntamente interfaz, flujo, estado compartido y trazabilidad antes de desarrollar nuevas interacciones. La correspondencia exacta de fases VALUE y operaciones TGCV y el reparto de cálculos requieren diseño funcional posterior basado en fuentes canónicas. Preservar Python y verificar equivalencia antes de evolución. Playground introductorio diferenciado.

La especificación conceptual completa, diagrama, responsabilidades, tabla de arquitectura y continuidad Home–Playground–Experimenta–Starlight se mantienen en la sección 6.2 del [Development Master Plan](TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md). Esta decisión no aprueba una arquitectura técnica definitiva ni una correspondencia exacta de fases, ni acredita implementación. Aplicar a paquetes, fuentes, instrucciones Codex, aceptación y seguimiento.

## DEC-SP2-EDITORIAL-001 — Independencia editorial e integración continua

Estado: aprobada explícitamente por dirección (página 37). Identificador asignado para trazabilidad documental.

- Una única fuente editorial canónica para cada capítulo.
- Un único proyecto Astro para toda la web.
- Integración de contenidos reproducible y versionada.
- Preservación íntegra del contenido editorial aprobado.
- Evolución independiente del libro y de la web.
- Sincronización de capítulos, traducciones, figuras, glosarios y referencias.
- Separación entre integración técnica y autorización de publicación.

| Identificador | Paquete | Objetivo |
|---|---|---|
| SP2-IE.1 | Contrato de integración editorial | Definir el contrato de integración editorial |
| SP2-IE.2 | Mecanismo reproducible de sincronización | Construir el mecanismo de sincronización |
| SP2-IE.3 | Integración de capítulos y recursos aprobados | Integrar los capítulos y recursos ya aprobados |
| SP2-IE.4 | Validación de fidelidad editorial y visual | Validar la fidelidad editorial y visual |
| SP2-IE.5 | Procedimiento permanente de actualización | Establecer el procedimiento de actualización continua |

SP2-IE.5 establece una capacidad permanente, no una tarea que termine con la primera versión de la web.

1. Identificar capítulos nuevos o actualizados en la rama editorial.
2. Comprobar su estado de aprobación.
3. Recuperar los contenidos y recursos asociados a una referencia Git concreta.
4. Adaptar automáticamente rutas, referencias, metadatos y formatos técnicos cuando sea necesario.
5. Actualizar la navegación y los índices de Starlight.
6. Validar que no se ha alterado el contenido editorial aprobado.
7. Generar un informe de cambios y solicitar aceptación antes de consolidar.

Revisar los mecanismos de preparación de contenidos de la PoC Starlight del libro antes de elegir tecnología. No asumir que hay que crear una herramienta nueva. La sincronización es unidireccional desde strategy/transformational-value-learning hacia la representación derivada en Astro; las correcciones editoriales se realizan en la fuente original y se sincronizan después de aprobarse. No fusionar ramas editoriales completas. Integrar no autoriza publicar.

Propagar a Development Master Plan, Work Packages, Authorized Source Map, AGENTS.md raíz y web, Codex Workflow, Technical Baseline, criterios de aceptación editorial y Learning Master Architecture. Actualizar este último en la rama editorial correspondiente en PT0.7. Tecnología concreta pendiente de auditoría PoC.
