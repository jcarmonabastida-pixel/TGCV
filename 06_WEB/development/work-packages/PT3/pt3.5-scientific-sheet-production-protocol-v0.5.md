# TGCV Scientific Sheet Production Protocol v0.2

2026-12-15 · PT3.5-CAT-REV-001. Procedimiento reutilizable derivado de NEXT2 y de ST/EV v0.2. Aplicable a fichas de investigación y, adaptando método y resultados, a fichas de afirmación. No sustituye autorización de producción, admisión ni publicación.

| Etapa | Trabajo | Entregable y criterio de paso |
|---|---|---|
| 1. Delimitación | Identificar sección, expediente, revisión, pregunta, familia, propósito y relaciones; resolver agrupaciones sin duplicar estudios | Ficha de alcance y correspondencia CAT/REL; identidad inequívoca o STOP de la parte afectada |
| 2. Contraste y admisión | Recuperar fuentes exactas; distinguir plan, ejecución, resultado, límites, integridad y permisos por recurso/operación; conservar reservas PT3.4 | Registro interno de fuentes y admisión; no promover menciones ni inferir respaldo o derechos |
| 3. Redacción ES/EN | Aplicar modelo NEXT2; explicar conceptos y resultados en lenguaje accesible, mantener precisión científica y equivalencia | Par completo con referencias internas exactas, resultados y límites contrastados |
| 4. Ilustraciones | Diseñar solo si aportan comprensión; separar explicación de datos; SVG ES/EN claro/oscuro, IBM Plex Sans, etiquetas legibles y sin solapes | Figuras, pies, textos alternativos y revisión visual; reutilización con contexto y trazabilidad |
| 5. Revisión | Contraste científico, editorial, bilingüe, trazabilidad y permisos; documentar discrepancias y resolver o delimitar reservas; QA técnica y humana sobre base F2 validada | Dictamen, correctivos y evidencias; no confundir revisión documental con reproducción independiente |
| 6. Admisión e incorporación | Dirección acepta alcance; manifiesto ST/EV exacto por idioma/revisión; navegación, enlaces y descargas solo autorizados; integración PT3.6 y revisión PT3.7 según mandato | Ficha admitida, registro canónico, evidencias custodiadas y TRACK regenerado por procedimiento canónico |

## Estructura editorial
Identificación y alcance; ¿Qué se investiga?; contexto y explicación conceptual; hallazgo principal; diseño experimental; resultados; comprobaciones complementarias si proceden; ¿Qué queda abierto?; relación con investigación TGCV; referencias y materiales científicos. Adaptar a estudios teóricos, metodológicos o no ejecutados sin inventar resultados. Separar lectura pública, consulta especializada y gobernanza interna. No mostrar códigos administrativos ordinarios. Mantener identificadores científicos necesarios para citar.

## Prioridad y concurrencia
Consultar catálogo v0.2 y matriz v0.2. Prioridad editorial se basa en contribución al hilo científico y divulgativo, no en fuerza probatoria por sí sola. Preparar en paralelo cuando sea viable; una reserva bloquea solo el uso afectado, no autoriza eludirla. No iniciar correctivos paralelos de infraestructura F2. NEXT2 v0.6 redacciones aprobadas; incorporación efectiva y QA pendientes. Dirección conserva aceptación y autorizaciones. No se altera evidencia científica original.

## Modelo operativo escalable por lotes

Dirección solicita adoptar el modelo escalable y su diagrama. NEXT2 es el piloto de referencia; no repetir su ciclo de aprendizaje por ficha. Unidad de planificación y aceptación: lote; unidad de rigor científico, trazabilidad y admisión: ficha/recurso. Conservar íntegramente los criterios de paso anteriores.

```mermaid
flowchart TD
    A["Modelo común NEXT2: plantilla, criterios científicos, identidad visual y procedimiento"] --> B["Preparación conjunta de fuentes: contraste, permisos y relaciones"]
    B --> C1["Investigación A: ES/EN e ilustraciones"]
    B --> C2["Investigación B: ES/EN e ilustraciones"]
    B --> C3["Investigación C: ES/EN e ilustraciones"]
    C1 --> D["Validación conjunta del lote: científica, editorial, visual y técnica"]
    C2 --> D
    C3 --> D
    D --> E{"Dictamen por ficha"}
    E -->|Admisible| F["Aceptación conjunta por Dirección"]
    E -->|Correctivo| G["Corrección delimitada y revalidación"]
    G --> D
    E -->|Reserva impeditiva| H["Segregar ficha o recurso afectado; registrar STOP"]
    F --> I["Incorporación autorizada, persistencia, trazabilidad y TRACK"]
```

Las tres ramas ilustran concurrencia, no un límite fijo de trabajadores ni una garantía de ejecución simultánea. El tamaño del lote depende de fuentes, complejidad, recursos y restricciones.

| Actividad | Organización |
|---|---|
| Recuperación de fuentes | Conjunta por lote, revisiones exactas |
| Contraste documental | Concurrente, registro individual de fuentes y permisos |
| Redacción científica y traducción | Individualizada y concurrente, par ES/EN |
| Ilustraciones | Biblioteca gráfica reutilizable, con contexto, revisión y trazabilidad |
| Generación Starlight | Plantilla común automatizable, sin afirmar automatización ya implementada |
| Pruebas técnicas | Conjuntas por lote sobre base F2 validada |
| Revisión científica | Individualizada dentro del lote |
| Aceptación | Conjunta por Dirección, excepciones individualizadas |
| Persistencia | Integrada por lote, recuperación remota verificada y TRACK canónico |

## Plan de lotes

| Lote | Propósito | Secciones | Páginas ES/EN potenciales |
|---|---|---:|---:|
| 1 | Fundamentos estructurales y causales: Rust, KGFS, C10-S | 3 | 6 |
| 2 | Operacionalización y transferencia | 6 | 12 |
| 3 | Inteligencia Transformacional | 5 | 10 |
| 4 | Investigación empírica y límites | 6 | 12 |
| 5 | Identificación causal y valor | 4 | 8 |
| 6 | Ampliación y cobertura | 7 | 14 |
| Total | | 31 | 62 |

Las 16 afirmaciones (32 páginas potenciales) se preparan por bloques temáticos, reutilizando contenidos e ilustraciones de investigaciones admitidas. Total máximo de planificación bajo correspondencia individual: 94 páginas; agrupación definitiva pendiente. NEXT2 ya producido: incorporar redacciones aprobadas v0.6 y resolver aceptación técnica, no rehacerlo.

## Gestión y control

Preparar expediente integrado por lote: alcance, matriz de fuentes y permisos, correspondencia CAT/REL, pares ES/EN, figuras y registro de reutilización, resultados de revisión por ficha, excepciones, evidencias QA, propuesta de aceptación y referencias Git. Dirección interviene en aceptación conjunta, decisiones científicas relevantes y excepciones, no en cada microetapa. Codex y ChatGPT se coordinan conforme a gobernanza vigente; concurrencia real condicionada a capacidad disponible, sin gasto adicional implícito. No duplicar correctivos F2. No omitir controles ni convertir reservas en autorizaciones. Un STOP individual no paraliza otras fichas admisibles; conservarlo y no publicar la parte afectada. La aceptación editorial no equivale a integración/publicación. No modificar main ni ejecutar Actions sin autorización aplicable.

Primer lote propuesto: PT3.5-LOT-01 (Rust Omega, KGFS, C10-S), seis páginas potenciales y expediente integrado. Medir rendimiento efectivo antes de fijar estimaciones de productividad. Esta actualización no inicia producción ni autoriza publicación. TRACK pendiente de regeneración canónica.


## Terminología pública y autonomía gráfica
Priorizar conceptos TGCV y lenguaje comprensible; reservar códigos internos de experimentos e indicadores para trazabilidad. Explicar operacionalizaciones y límites específicos en metodología, sin ampliar el alcance de evidencia. Aplicar ES/EN. Separar rótulos de conectores y verificar las cuatro variantes gráficas en navegador.


## Correctivo transversal LOT-02 COR-003

Cada figura debe aportar comprensión adicional: explicar relaciones, mecanismos, diferencias o evolución; evitar barras de una sola categoría que repiten un dato. Los ejemplos conceptuales se identifican como tales y se distinguen de observaciones medidas. Revisar legibilidad, autonomía, equivalencia ES/EN y temas claro/oscuro. Las referencias dirigidas al lector usan títulos descriptivos identificados como tales o títulos bibliográficos comprobados, tipo de fuente y enlaces únicamente autorizados. Los códigos de expediente, rutas, revisiones y hashes quedan en el registro interno de trazabilidad. No inventar títulos oficiales, autores, fechas ni enlaces. La revisión de cada lote comprueba estas reglas antes de aceptación.


## Control obligatorio de Copy visible
Antes de presentar cada lote, revisar texto, títulos, referencias, leyendas, alt y texto SVG de todas las fichas acumuladas. Excluir códigos internos de estudios, claims, expedientes y ejecuciones del contenido visible; conservarlos en rutas técnicas y trazabilidad. Corregir primero o conjuntamente el Copy canónico y el candidato, verificar ambos desde GitHub. COR-002: seis MDX v0.4; LOT-01 c10s ES/EN v0.5. No confundir siglas científicas explicadas con identificadores internos.
