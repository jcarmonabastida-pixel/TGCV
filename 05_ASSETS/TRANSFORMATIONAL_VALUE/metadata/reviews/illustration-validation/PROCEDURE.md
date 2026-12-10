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

## Identidad y preparación del checkout Cloud

Autorizado el 2026-12-10: si no existe selector de rama, iniciar una tarea nueva limpia desde la rama predeterminada y recuperar explícitamente la referencia editorial autorizada. El nombre local no determina la identidad. Comprobar repositorio, integridad Git, índice y árbol limpios (incluidos no rastreados), SHA remoto y HEAD inicial. Si difieren, recuperar únicamente la referencia autorizada, verificar FETCH_HEAD y crear una rama local nueva con git switch --no-track -c, sin seguimiento remoto. Comprobar de nuevo SHA, limpieza y activos requeridos. Si HEAD ya coincide, no cambiar de rama. Los comandos concretos y las condiciones de parada figuran en [el encargo operativo](CODEX_TASK_CH06.md). No modificar refspecs, forzar cambios, limpiar, resetear, crear worktrees ni escribir referencias remotas. Preservar tareas bloqueadas. La preparación quedó acreditada según el informe Cloud del 2026-12-10: HEAD 991f1514e407ea9cc2a9d2c8369d90eb8e096cd5, rama local sin upstream, árbol limpio y 66 SVG presentes.

```mermaid
flowchart TD
 A[Nueva tarea limpia] --> B[Verificar identidad e integridad]
 B --> C{HEAD coincide con SHA autorizado?}
 C -->|Sí| F[Verificar activos y limpieza]
 C -->|No| D[Fetch explícito y verificar FETCH_HEAD]
 D --> E[Crear rama local sin seguimiento]
 E --> F
 F --> G[Validar originales]
 B -->|Fallo| H[BLOCKED]
 D -->|Fallo| H
 E -->|Fallo| H
 F -->|Fallo| H
```

## Preparación del entorno de renderizado

Autorización del propietario (2026-12-10): entorno virtual Python fuera del árbol editorial, CairoSVG 2.8.2, Pillow 11.3.0 y dependencias necesarias; IBM Plex Sans oficial en ámbito de usuario, con procedencia, versión y hashes registrados. Verificar pesos requeridos, resolución efectiva sin sustitución, imports, versiones y prueba PNG antes de validar. No ampliar permisos de red o sistema. Conservar la revisión base acreditada durante la ejecución; los commits posteriores exclusivamente documentales de autorización no obligan a cambiar el checkout. Si falla una condición, BLOCKED. Instalación de dependencias y fuente completada según informe Cloud; renderizado preliminar realizado, pero el control de pesos tipográficos falló. La validación completa sigue pendiente.

## Incidencia tipográfica del renderizador (2026-12-10)

Informe Cloud del 2026-12-10: checkout local tv-illustration-validation limpio en 991f1514e407ea9cc2a9d2c8369d90eb8e096cd5; Python 3.12.14, CairoSVG 2.8.2, Pillow 11.3.0, Cairo 1.18.4, imports y pip check PASS. IBM Plex Sans @ibm/plex-sans 2.0.0, SHA-256 del paquete 2d3fe0bd0261a1941562bf9b793436ca66d97e334759ca316178d1b84cd2cf59; fontconfig detecta Regular/Medium/SemiBold/Bold. PNG preliminar ES 6.1 a 1440x885 PASS técnico, pero traza real 400→Medium, 500→Medium, 600→Bold y prueba de glifos idénticos 400=500 y 600=700; BLOCKED por insuficiente fidelidad tipográfica. No se ha ejecutado validación de los 66 originales ni inspección bilingüe. Propuesta SIN AUTORIZAR: prueba aislada librsvg/rsvg-convert (Pango/Fontconfig), verificar 400/500/600 sobre archivos de fuente reales, comparación visual, integración candidata en validador y plantilla solo tras autorización. No aceptar CairoSVG como prueba final ni cerrar control 5.

La aceptación exige selección verificable de los pesos 400/500/600, no solo nombres de familias instaladas ni diferencias arbitrarias entre imágenes; comprobar soporte real del backend y artefactos generados. La prueba focalizada y la preparación candidata han sido autorizadas; la adopción definitiva sigue pendiente.

2026-12-10: owner explicitly authorized a focused rsvg-convert trial and candidate validator adaptation only if typography checks pass. Preserve base 991f1514e407ea9cc2a9d2c8369d90eb8e096cd5 and current isolated environment. Check availability; install only within existing permissions, no privileged installation or network expansion. Record renderer and dependency versions, actual font files and hashes for weights 400/500/600, distinct glyph raster tests, and render figure 6.1 ES/EN at width 1440; inspect dimensions, clipping and layout. If any gate fails, BLOCKED. If PASS, prepare candidate validator adaptation for 66 SVGs, preserving original, no commit/push; report diff and evidence before definitive adoption or GitHub Actions changes. No full validation or closure authorized by this trial.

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
