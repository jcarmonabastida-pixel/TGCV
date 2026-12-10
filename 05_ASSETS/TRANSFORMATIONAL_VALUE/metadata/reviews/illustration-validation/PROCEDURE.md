# TV-ILLUSTRATION-VALIDATION-001 — Procedimiento de validación de ilustraciones

Estado: aprobado por el propietario el 2026-12-10; preparación documental completada; ejecución pendiente. Aplicación inicial: capítulo 6 (TV-DIA-013–045, 66 SVG). Reutilizable por capítulo con rango explícito de identificadores.

## Modelo operativo

GitHub es la fuente de verdad. Codex Cloud realiza el ciclo editorial iterativo; GitHub Actions realiza la validación técnica reproducible y custodia de evidencias. No modificar main, activar workflows ni desplegar sin autorización específica.

```mermaid
flowchart TD
 A[GitHub: manuscritos y SVG originales] --> B[Codex Cloud: comprobar entorno y renderizar]
 B --> C[Inspección visual ES/EN y accesibilidad]
 C --> D{Defectos?}
 D -->|Sí| E[Corrección candidata]
 E --> B
 D -->|No| F[Informe y revisión del candidato]
 F --> G[Autorización e integración]
 G --> H[GitHub Actions: validación independiente]
 H --> I[Custodia de evidencias y cierre documentado]
```

## Identidad del checkout Cloud

Iniciar una tarea nueva seleccionando la rama de origen autorizada. El nombre local gestionado (por ejemplo, work) no es un criterio de rechazo por sí solo. Verificar identidad del repositorio, rama de origen seleccionada, igualdad exacta de HEAD con el SHA remoto autorizado y limpieza del índice y árbol de trabajo. Registrar ambos SHA. Si no se acredita la identidad, detenerse sin cambiar ramas, refspecs ni crear worktrees. El checkout anterior bloqueado queda intacto.

```mermaid
flowchart TD
 A[Nueva tarea: seleccionar rama de origen] --> B[Verificar repositorio, SHA remoto y HEAD]
 B --> C{Identidad exacta y árbol limpio?}
 C -->|Sí| D[Validar originales]
 C -->|No| E[BLOCKED: conservar checkout]
```

## Validación técnica

Ejecutar desde la raíz del repositorio:
```bash
python 05_ASSETS/TRANSFORMATIONAL_VALUE/metadata/reviews/illustration-validation/validate.py --chapter 6 --first-id 13 --last-id 45
```

Comprobar revisión Git, inventario, identidad de blobs, XML, renderizado, dimensiones de parejas y títulos/descripciones. Registrar versiones y fuente tipográfica efectiva. Inspeccionar cada PNG y pareja; comprobar recortes, solapamientos, contraste, conectores, exactitud matemática, equivalencia lingüística, ubicación, pies y textos alternativos. No inferir éxito visual del XML. Corregir únicamente defectos editoriales autorizados y repetir validación. Registrar hashes antes/después.

```mermaid
flowchart TD
 A[66 SVG originales] --> B[Identidad Git y XML]
 B --> C[Renderizado PNG]
 C --> D[66 PNG individuales]
 C --> E[33 láminas ES/EN]
 B --> F[Manifiesto SHA-256 y revisión]
 D --> G[Inspección editorial]
 E --> G
 F --> H[Control técnico y custodia]
 G --> I[Dictamen]
 H --> I
```

## Ejecución y custodia

Runner Ubuntu 24.04, máximo 10 minutos, permisos de contenido de solo lectura, checkout sin persistir credenciales. Plantilla manual inactiva; resolución provisional 1440 px, retención provisional 14 días. La activación manual puede exigir presencia del workflow en la rama predeterminada: no modificar main sin autorización. Acreditar recuperación efectiva de evidencias y tipografía IBM Plex Sans antes del cierre. La conservación duradera del informe y manifiesto debe quedar vinculada a la revisión Git; la retención temporal no equivale a custodia permanente.

## Secuencia y aceptación

1. Registrar autorización.
2. Preparar script.
3. Parametrizar capítulo y rango.
4. Preparar plantilla inactiva.
5. Revisar candidato y entorno.
6. Ejecutar Codex Cloud, revisar informe y autorizar integración; ejecutar GitHub Actions solo con autorización específica.
7. Recuperar y verificar evidencias.
8. Cerrar control 5 únicamente tras inspección efectiva, correcciones verificadas y dictamen técnico/editorial.

Etapas 1–4 realizadas; revisión preliminar realizada, ejecución y recuperación pendientes. No se acredita renderizado de ningún original en esta ejecución.

## Activos operativos

- [Script](validate.py)
- [Plantilla GitHub Actions](workflow.template.yml)
- [Encargo Codex Cloud capítulo 6](CODEX_TASK_CH06.md)
- [Registro de contenidos](../../content-registry.yml)
