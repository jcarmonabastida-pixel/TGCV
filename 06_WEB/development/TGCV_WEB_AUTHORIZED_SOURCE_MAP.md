# TGCV — Mapa de fuentes autorizadas

## INC-WEB-INTEGRATION-001 · Aceptación y cierre (2026-12-18)

Para continuidad de implementación y QA acumulativa consultar el candidato [38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5](https://github.com/jcarmonabastida-pixel/TGCV/commit/38d5dbdbe0b5aa1088a90524e7b3612f17caa1f5) en `web/integration-current-001`, aceptado por Dirección en [acta](work-packages/EXEC-002/INC-WEB-INTEGRATION-001/README.md); no usar ramas obsoletas como base. La autoridad de los maestros Copy/Experience, corpus científico y manuscrito permanece separada. El Libro Parte I está validado con generación aislada y fuente `5861c6e4f302f49efa07b39ab5acf3c3c5cffc1f`; no se confunde preview con promoción o publicación.

## DEC-WEB-PT1.3-DESIGN-001 · Investiga

[Investigate Copy v1.0](../TGCV_WEB_INVESTIGATE_COPY_v1.0.md) y [Investigate Experience v1.0](../TGCV_WEB_INVESTIGATE_EXPERIENCE_v1.0.md) son las fuentes específicas de texto y experiencia. El [boceto v2](../design/investiga-v2/TGCV-Investiga-boceto-v2.html) fija la composición, subordinada a las reglas transversales. El [candidato](https://github.com/jcarmonabastida-pixel/TGCV/commit/8d5bacc713b8fa7097f48da3e82d1a112663291a) acredita implementación y Footer, sin autoridad editorial. Consultar [huellas de originales](../design/investiga-v2/SHA256SUMS). F3 controla el alcance científico. Elevar discrepancias a Dirección.

## Referencia vigente · 2026-12-14

Home y Explora ES/EN se consultan en [159b177f9438c742e297cf45b60be25d7cc4191a](https://github.com/jcarmonabastida-pixel/TGCV/commit/159b177f9438c742e297cf45b60be25d7cc4191a), rama `web/design-ref-001`. El [acta](TGCV_WEB_DEVELOPMENT_DECISION_REGISTER.md#aj-01-a-aj-05) sustituye las bases visuales previas. La autoridad científica permanece intacta.

## DEC-WEB-DESIGN-REF-001 · 2026-12-14

Base histórica accae751. AJ-02 y AJ-03 parten de ff73b0b1 según COR-001. Para AJ-01 a AJ-04 prevalecen las experiencias [Home 3.71](../TGCV_WEB_HOME_EXPERIENCE_v0.1.md) y [Explora 2.5](../TGCV_WEB_EXPLORE_EXPERIENCE_v2.0.md). Para AJ-05 rige exclusivamente el encabezado de integración de [Explora Copy 2.1](../TGCV_WEB_EXPLORE_COPY_v2.0.md). Los originales de diseño v2.9 conservan su valor histórico.

## DEC-WEB-TYPOGRAPHY-001

Para composición gobierna la línea base técnica. Las especificaciones de experiencia concretan las variantes. Copy conserva autoridad sobre los textos y 64f932df fija la referencia visual previa. [P1–P5](TGCV_WEB_TECHNICAL_BASELINE.md#dec-web-typography-001).

## 1. Para qué sirve

Antes de escribir código, contenido o una ficha científica hay que distinguir **qué fuente gobierna el significado**, **qué fuente describe el producto** y **qué activo demuestra que algo existe o funciona**. GitHub es la fuente versionada de autoridad, pero no todos los archivos tienen el mismo alcance ni todos los datos experimentales están almacenados en Git.

![Mapa de fuentes](figures/mapa-autoridad-fuentes.svg)

## 2. Autoridad por dominio

| Dominio | Fuente principal | Uso |
|---|---|---|
| Diseño y contenido público | Cinco maestros web de `06_WEB/` | Arquitectura de información, Home, identidad y copy |
| Desarrollo web | `06_WEB/development/` y `web/` | Planificación, contratos, código y pruebas |
| Fundamento científico | Core, gobernanza y matriz vigente | Conceptos, afirmaciones y límites |
| Libro y recursos didácticos | `strategy/transformational-value-learning` | Capítulos, glosario, figuras, objetivos y aprobación editorial |
| Evidencias científicas | Matriz → expediente → resultados y originales | Sustento y reproducibilidad |
| Experiencias interactivas | Código Full Chain, experimento de referencia, fuentes VALUE y especificaciones de Learning | Reutilización y diseño, según su estado |

Para la matriz científica se sigue en `main` el puntero `00_GOVERNANCE/EVIDENCE_TO_CLAIM_MATRIX_CURRENT_POINTER.md` y su procedimiento de actualización. No se usa una copia antigua de la rama web para justificar afirmaciones.

## 3. Fuentes de SP1–SP4

**SP1.** La Home Astro implementada y los cinco maestros web son la referencia. Los archivos de `06_WEB/archive/` aportan materiales para nuevas propuestas, pero no sustituyen los diseños aprobados.

**SP2.** El libro conserva su propia autoridad editorial. Su base de integración inicial es la Parte I completa, capítulos 1–6 ES/EN, acompañada por el glosario y los recursos aprobados. La PoC Starlight sirve para auditar herramientas, no para delimitar el libro. La sincronización no escribe en la rama editorial.

**SP3.** La matriz vigente identifica afirmaciones; expedientes, resultados y artefactos permiten comprobarlas. La localización de un archivo no acredita su integridad, permiso de publicación ni interpretación científica. [ST/EV v0.1](work-packages/PT3/pt3.3-contrato-st-ev.md) separa cita, localización, verificación y permiso por operación. La matriz conserva la autoridad científica y las reservas de [DEC-WEB-PT3.3-001](work-packages/EXEC-002/DEC-WEB-PT3.3-001.md) siguen vigentes.

**SP4.** El Playground se apoya en el experimento sintético de referencia; el demostrador requiere auditar Full Chain y las fuentes metodológicas VALUE. Value Explorer no tiene código ya implementado. Los exploradores del libro se basan en la [especificación editorial](https://github.com/jcarmonabastida-pixel/TGCV/blob/f6d7638d675eed11900fb6b4a56f28d9c254bcda/05_ASSETS/TRANSFORMATIONAL_VALUE/learning-resources/interactive/TV_INTERACTIVE_RESOURCES_SPECIFICATION.md), cuya revisión autorizada se fija por paquete.

## 4. Acceso, integración y distribución

Las fuentes se recuperan por rama, SHA y ruta. No se fusionan ramas completas para obtener unos pocos activos. Los materiales locales son una vía excepcional de recuperación, supervisada y en solo lectura; no constituyen permisos remotos para Codex.

TGCV es público, TGCV-Evidence sirve para custodias privadas autorizadas y TGCV-Exchange para transferencias temporales. Antes de trasladar archivos se comprueban procedencia, integridad, licencia, confidencialidad, destino y permiso específico. Una transferencia privada no equivale a publicación pública.

La web distribuye versiones seleccionadas y verificadas de evidencias; los originales científicos y editoriales no cambian de autoridad. El [registro de evidencias](TGCV_WEB_EVIDENCE_ARTIFACT_REGISTER.md) documenta cada paso.

La autoridad de planificación reside en Plan Maestro, Work Packages y decisiones aprobadas en GitHub. [Work Workflow](TGCV_WEB_WORK_WORKFLOW.md) y [contrato operativo Work–Codex](technical/TGCV_WEB_WORK_CODEX_CONTRACT.md) gobiernan el intercambio; Excel y CSV son previsiones versionadas, no fuentes de autorización.

## 5. Verificación y discrepancias

Si dos fuentes discrepan, se identifica cuál gobierna el ámbito, se conserva el original, se registra el conflicto y se solicita decisión antes de alterar un contenido aprobado. La información científica, editorial, de diseño y de implementación tiene autoridades distintas.

El [Source Inventory](TGCV_WEB_SOURCE_INVENTORY.md) recoge los activos localizados y la profundidad de su comprobación. Las referencias Git históricas de auditoría se conservan en el [Expediente histórico fijado](https://github.com/jcarmonabastida-pixel/TGCV/tree/7f95a7258652a67a48e35283284f59938e04cdfd/06_WEB/development); no deben confundirse con un SHA vigente sin relectura.


### Explora · 2026-12-13
Para PT1.2, [Experience v2.0](../TGCV_WEB_EXPLORE_EXPERIENCE_v2.0.md) y [Copy v2.0](../TGCV_WEB_EXPLORE_COPY_v2.0.md) son las referencias de implementación editorial/visual bajo P02 §13 y DEC-WEB-PT1.2-001. Los manuscritos archivados conservan su valor histórico; no se altera autoridad científica.
