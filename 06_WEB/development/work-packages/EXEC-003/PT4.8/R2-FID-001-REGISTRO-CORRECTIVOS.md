# R2-FID-001 — Registro acumulativo de fidelidad al diseño del Demostrador Integrado TGCV

**Versión:** 0.1 · 2026-12-19  
**Estado:** registro de revisión abierto; 2/6 lotes revisados preliminarmente, 16 propuestas identificadas, ninguna implementada ni aceptada como entregable.  
**Ámbito:** PT4.7 / PT4.9 / PT4.10. PT4.11 conserva aceptación funcional.  
**Finalidad:** no perder hallazgos durante la revisión de Dirección y preparar un único mandato correctivo, trazable, priorizado y económicamente acotado. Este documento no es todavía el mandato de ejecución.

## 1. Referencias y corte inmutable

- Diseño y mandato v0.6: `b8aef4232a40bc27c0d13649aa9d4350ec44d74b`, carpeta `06_WEB/development/work-packages/EXEC-003/PT4.8/`: [Experience §§10–34, 36–46, 48–61, 64–79](https://github.com/jcarmonabastida-pixel/TGCV/blob/b8aef4232a40bc27c0d13649aa9d4350ec44d74b/06_WEB/development/work-packages/EXEC-003/PT4.8/TGCV_WEB_DEMONSTRATOR_EXPERIENCE.md), sistema-visual.md, recorrido-value.md, instrumentos.md y diagramas originales. El diseño autorizado prevalece sobre la solución provisional del candidato.
- Base técnica `6bf4f7639a2c7d01780dc3b5b54bf7dd232f06ee`; rama candidata `web/pt4-demostrador-integrado-v06`.
- SHA probado `72bc8f497c3c15d992c6c64c53c676d42ba892e2`; entrega `34f9af293c731b0afbe52075dbf9a15663e7344a` (mismo árbol web). [Presentación implementada](https://github.com/jcarmonabastida-pixel/TGCV/blob/72bc8f497c3c15d992c6c64c53c676d42ba892e2/web/src/lib/demonstrator/presentation.mjs); coordinador y Store correspondientes al mismo SHA.
- [Expediente de recepción y matrices](https://github.com/jcarmonabastida-pixel/TGCV/blob/34f9af293c731b0afbe52075dbf9a15663e7344a/qa/pt4-i0/recepcion/README.md); [run 50516583806](https://github.com/jcarmonabastida-pixel/TGCV/actions/runs/50516583806). PASS individual: 26/254 requisitos, 20/40 capacidades, 20/32 grupos QA; FC10 diferida. No equivalen a fidelidad integral.
- Evidencia humana inicial: siete capturas aportadas por Dirección el 19-12-2026 (17:39–17:42 en nombres de imagen): image(20261219-173922).webp, image(20261219-174005).webp, image(20261219-174027).webp, image(20261219-174053).webp, image(20261219-174125).webp, image(20261219-174152).webp, image(20261219-174211).webp. Referencia a la revisión conversacional; binarios no custodiados aquí. El cotejo individual de las composiciones SVG originales queda pendiente.

## 2. Reglas de mantenimiento

- Conservar identificadores estables `FID-xx-Cyy`, fuente canónica, hallazgo, correctivo, comprobación y estado. Añadir evidencia concreta por ID a medida que se revise cada lote. Ningún correctivo se considera ejecutado por figurar aquí.
- Estados: PROPUESTO, CONSOLIDADO, DIFERIDO (justificado), EN EJECUCIÓN, QA PASS/FAIL, VALIDADO HUMANO. Propuestas de los lotes iniciales: PROPUESTO, con acuerdo de Dirección para continuar la revisión, no autorización individual de ejecución.
- Mantener un documento único en esta ruta; actualizarlo al cerrar cada lote. No eliminar antecedentes al deduplicar: vincular IDs absorbidos con el correctivo consolidado. Separar visualización, interacción, semántica y evidencia QA.
- Antes de emitir mandato: confrontar restantes composiciones y requisitos por ID, deduplicar, ordenar dependencias y establecer criterios de aceptación objetivos/humanos, estimar esfuerzo y revisar saldo observable. Una única entrega acumulativa con incrementos técnicos verificables y QA focalizada, sin compra automática.
- No reimplementar motor, dominio, coordinador, Store o persistencia cuando la desviación pueda resolverse en presentación; si se necesita cambio semántico, explicitar pruebas y elevar conflicto. Conservar perfil 3 exhaustivo, replay 1/2, distinción simulación/realización, trazabilidad y reservas vigentes. No alterar otros productos web, Playground, TRACK o main; no publicar ni aceptar WP por esta revisión. La reconciliación documental R1 sigue siendo independiente.

## 3. FID-01 — Navegación y organización espacial

Fuentes: Experience §§10–19, §§66–67. Evidencia: revisión humana inicial y composición actual del candidato (cabecera extensa, instrumentos en botones horizontales, área de trabajo subordinada a bloques de configuración, rejilla de dos columnas y apilado móvil). No se concluye fallo funcional del motor. Estado del lote: revisión preliminar completada.

| ID | Hallazgo / correctivo propuesto | Comprobación esperada |
|---|---|---|
| FID-01-C01 | Reorganizar las seis regiones canónicas: cabecera global, caso/sesión, orientación VALUE, instrumentos laterales, área dominante de trabajo y contexto plegable. | Identificar las seis regiones en escritorio; trabajo visible y dominante sin scroll innecesario. |
| FID-01-C02 | Compactar cabecera y caso/sesión; separar datos necesarios de detalles del expediente. | Información de sesión y acciones esenciales accesibles; menos altura inicial sin pérdida de información. |
| FID-01-C03 | Diferenciar navegación metodológica de acceso a instrumentos y de las operaciones propias de cada instrumento. | Cambio libre de fase e instrumento, indicador activo inequívoco, sin alterar artefactos ni autorizar decisiones por navegar. |
| FID-01-C04 | Materializar las tres composiciones canónicas: visual dominante, comparación simultánea y documental. | Captura y tarea verificable de cada composición; adaptación del área de trabajo según actividad. |
| FID-01-C05 | Hacer plegables los paneles secundarios y evitar presentar todo a la vez. | Apertura/cierre accesible, estado preservado, área principal recupera espacio. |
| FID-01-C06 | Contextualizar expediente, evidencias, diagnósticos y estado según caso, instrumento y actividad. | Contexto relevante a la actividad, detalles disponibles sin dominar la interacción. |
| FID-01-C07 | Integrar profundidad progresiva y modos guiado/libre en la disposición espacial. | Cambiar profundidad/modo no pierde estado; controles técnicos no distraen en profundidad inicial. |
| FID-01-C08 | Rediseñar adaptación tablet/móvil, evitando simple apilado indiscriminado. | Navegación y área de trabajo utilizables, paneles accesibles, sin overflow horizontal de página ni pérdida funcional; verificación ES/EN y temas. |

## 4. FID-02 — VALUE, orientación y profundidad

Fuentes: Experience §§5–8 y §§21–34; recorrido-value.md. Evidencia: el candidato incluye fases, orientación y puertas; la presentación examinada mantiene buena parte del contenido de instrumento independiente de fase/profundidad y presenta edición genérica de artefactos. Hay que verificar las tareas asociadas, no inferir ausencia de capacidades del dominio. Estado del lote: revisión preliminar completada.

| ID | Hallazgo / correctivo propuesto | Comprobación esperada |
|---|---|---|
| FID-02-C01 | Materializar experiencias específicas de ALIGN y las seis fases SENSE, CONNECT, DESIGN, DECIDE, ACT, LEARN; no solo cambiar título/pregunta. | Cada fase presenta su objetivo, actividad, información, resultado y continuidad pertinentes; una tarea comprobable por fase. |
| FID-02-C02 | Aplicar gramática pedagógica común del recorrido: orientación, acción, resultado, reflexión y continuidad, según diseño. | El usuario entiende qué hace, por qué, qué ha obtenido y siguiente paso posible, sin imponer secuencia lineal. |
| FID-02-C03 | Vincular sugerencias de instrumentos a la matriz fase–instrumento autorizada, manteniendo acceso libre. | Sugerencias correctas según fase, posibilidad de cambiar instrumento y continuidad de sesión. |
| FID-02-C04 | Convertir los tres niveles de profundidad en diferencias reales de exposición y operación, no simples etiquetas. | Comparación de los tres niveles en mismo caso con estado y resultados preservados; detalle técnico accesible progresivamente. |
| FID-02-C05 | Hacer visible A5 como evidencia transversal contextual; relacionar con artefactos y decisiones en lugar de editor indiferenciado. | Evidencia vinculable, visible desde fases pertinentes y trazable a su procedencia; no duplicar ni inventar evidencia. |
| FID-02-C06 | Diferenciar navegación, revisión de puertas G0–G6, decisión y autorización. | Navegar o revisar no cambia automáticamente decisión, estado ni permisos; pruebas de transición y casos adversariales. |
| FID-02-C07 | Reforzar distinción comunicativa y operativa entre simulación, planificación y realización efectiva, especialmente en ACT. | Simulación sin autorización real; registro de realización efectiva únicamente tras autorización explícita; estados y resultados inequívocos. |
| FID-02-C08 | Materializar experiencia de aprendizaje, revisión de hipótesis/decisiones y renovación del ciclo en LEARN. | Mostrar continuidad y nueva revisión sin sobrescribir historial; aprendizaje soportado por evidencia, sin inferir automáticamente valor ni causalidad. |

## 5. Lotes siguientes

| Lote | Ámbito | Estado |
|---|---|---|
| FID-01 | Navegación y espacio de trabajo | Revisado preliminarmente; 8 propuestas |
| FID-02 | VALUE y profundidad progresiva | Revisado preliminarmente; 8 propuestas |
| FID-03 | Seis instrumentos y visualizaciones | Pendiente |
| FID-04 | Full Chain | Pendiente |
| FID-05 | Diamond, CLINIC-001 y casos propios | Pendiente |
| FID-06 | Sistema visual, copy, ES/EN, responsive, accesibilidad | Pendiente |

## 6. Cierre del registro y control de recursos

Pendiente hasta completar los seis lotes: matriz consolidada de correctivos con prioridades y dependencias, vínculos a los 254 requisitos/40 capacidades/Q01–Q32, selección de pruebas y revisión humana; recuperación y custodia de artefactos temporales de QA cuando corresponda. Ningún PASS nuevo se declara aquí. El presupuesto autorizado original es el único paquete de 500 créditos/20 EUR; el saldo efectivo no es observable en el expediente. No presumir nueva disponibilidad ni autorizar recargas. El esfuerzo Alto y velocidad estándar son la configuración comunicada por Dirección durante la ejecución original; cualquier nueva ejecución queda sujeta al mandato consolidado y disponibilidad confirmada.

## 7. Historial

- v0.1 — 2026-12-19: apertura a petición de Dirección; persistencia acumulativa de FID-01 y FID-02 (16 propuestas). FID-03–06 pendientes. Sin intervención en código, candidato, QA, TRACK ni estados WP.
