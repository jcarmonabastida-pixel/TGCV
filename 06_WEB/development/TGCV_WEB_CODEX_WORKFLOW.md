# TGCV — Procedimiento de desarrollo con Codex

Aplicar [DEC-WEB-GOV-003](TGCV_WEB_DEVELOPMENT_DECISION_REGISTER.md) sobre las instrucciones anteriores. N1 requiere comprobación focalizada y N2 añade regresión del componente. En N3 implementar, probar, corregir, documentar y actualizar el seguimiento sin permisos intermedios dentro del alcance. Persistir candidatos en ramas autorizadas y verificar su recuperación antes de entregar. Usar solo QA aprobada. Resolver obstáculos ordinarios y escalar riesgos materiales, permisos, gasto o bloqueos irresolubles. N4 (cambios relevantes) y N5 (integración definitiva, publicación y despliegue) requieren autorización expresa.

**Restricción económica vigente (15-12-2026):** aplicar la ampliación de [DEC-WEB-GOV-003](TGCV_WEB_DEVELOPMENT_DECISION_REGISTER.md#ampliación-vinculante-de-dec-web-gov-003--2026-12-15--aprobada-por-dirección). Cero créditos adicionales por 30 días; cuota incluida únicamente. Antes de admitir una tarea, comprobar alternativa ChatGPT, necesidad, agrupación, contexto y proporcionalidad. Clasificar C0–C3 independientemente de N1–N5; C3 requiere autorización específica. Usar pruebas focalizadas y QA consolidada autorizada, sin reintentos indiscriminados. Agrupar retornos y actualizaciones administrativas por hitos, preservando estados materiales. Si se agota la cuota, suspender lo dependiente de Codex y continuar lo independiente. ChatGPT realiza persistencia documental directa cuando sea viable.

## 1. Función y responsabilidades

Este procedimiento convierte los paquetes aprobados en cambios verificables de la web. Codex Cloud es el entorno principal de ingeniería. GitHub conserva la fuente versionada y GitHub Actions permite ejecutar las pruebas de navegador. La revisión humana interpreta los informes, determina las correcciones necesarias y confirma la aceptación.

![Arquitectura de instrucciones](figures/arquitectura-instrucciones-codex.svg)

| Participante | Responsabilidad |
|---|---|
| Dirección | Alcance, decisiones, autorizaciones y aceptación |
| ChatGPT Work | Apoyo auxiliar a Dirección en planificación, análisis y seguimiento |
| Codex Cloud | Análisis, implementación, pruebas técnicas, diagnóstico y corrección |
| GitHub | Referencias, código, documentación y trazabilidad |
| GitHub Actions | E2E, responsive y accesibilidad del candidato autorizado |
| Revisor humano | Comprobación de informes, comunicación de fallos y conformidad |

Dirección coordina directamente a Codex. El modelo de gestión y LB0 se definen en §§7.1 y 8.1 del Plan Maestro; LB0 está establecido y PT0 cerrado.

El proceso no activa el corrector autónomo. Tampoco presupone navegación Playwright dentro del ejecutor de Codex Cloud.

## 2. Inicio de un paquete

Antes de trabajar se recuperan desde GitHub la ficha autorizada, el Plan Maestro, los AGENTS pertinentes, las fuentes y los criterios de aceptación. Se verifica el repositorio, la referencia de integración y el estado del checkout. Se contrasta la referencia con el manifiesto LB0 y la planificación vigente, sin restaurar ni alterar la línea base. La ficha identifica ID, predecesores, rama, SHA, archivos exclusivos, interfaces, entregables, pruebas, límites y condiciones de integración. Una divergencia o modificación ajena se conserva y se comunica, no se elimina automáticamente.

El [Initial Prompt](TGCV_WEB_CODEX_INITIAL_PROMPT.md) es distinto de un paquete de implementación: sirve para realizar el diagnóstico inicial de solo lectura, después de aceptar PT0 y autorizar expresamente el diagnóstico, antes de PT1.1, PT3.1 y PT4.1. No instala dependencias, no modifica archivos ni ejecuta workflows.

## 3. Ciclo de ingeniería

```mermaid
flowchart TD
 A[Dirección: planificación y ficha] --> B[Dirección: autorización y fuentes]
 B --> C[Codex: rama, SHA, alcance y diseño]
 C --> D[Implementación concurrente delimitada]
 D --> E[Validación técnica y unitarias]
 E --> F[GitHub: candidato SHA autorizado]
 F --> G[Actions: navegadores y accesibilidad]
 G --> H[Revisión humana]
 H -->|fallos| D
 H -->|aceptado| I[Consolidación y aceptación]
 I --> J[Dirección: seguimiento y replanificación]
 J --> A
```

En la práctica, el ciclo integra planificación, autorización, asignación técnica, ejecución, validación, aceptación y seguimiento. Cada paso deja una salida contrastable y no transforma una autorización de desarrollo en autorización de push, dispatch o publicación.

Las correcciones dentro del alcance autorizado pueden realizarse en Codex. Cambiar arquitectura, fuentes científicas, diseño editorial aprobado, dependencias o alcance requiere una decisión nueva.

## 4. Desarrollo y pruebas

Los paquetes autorizados pueden avanzar concurrentemente conforme al Plan Maestro. Cada línea fija rama, base, responsables de archivos y contratos compartidos; las modificaciones transversales se coordinan antes de integrar. Se revisan conflictos, compatibilidad y pruebas de regresión sobre el candidato integrado. F1, F3 y F4 etapa 1 no requieren esperar sus cierres mutuos; F2 comienza al disponer de infraestructura Starlight; F4 etapa 2 espera la integración aceptada de la Parte I en Starlight. Cada autorización y aceptación conserva su alcance. No se asigna simultáneamente el mismo archivo o entregable a dos encargos; un responsable coordina cambios compartidos. Ante solapamiento o dependencia incumplida, detener el trabajo afectado y resolver la asignación.

Codex utiliza el proyecto `web/`, el lockfile existente y las versiones de referencia. Para paquetes de implementación, `npm run validate` comprueba tipos, lint, formato, unitarias y compilación. No incluye E2E ni accesibilidad.

Cuando el paquete requiere pruebas de navegador, se prepara un candidato identificado por SHA y se comprueba el workflow y la suite disponibles. Solo después de la autorización aplicable se ejecutan las pruebas en Actions. El [contrato de navegadores](technical/TGCV_WEB_BROWSER_VALIDATION_CONTRACT.md) define motores, dimensiones, aislamiento y custodia.

El revisor recupera resultados y artefactos, diferencia PASS, FAIL, BLOCKED y NOT RUN, verifica las exclusiones y traslada los fallos a Codex. Cada corrección debe conservar el alcance, el diseño aprobado y las pruebas existentes. PT1.1 incluye obligatoriamente la corrección semántica ARIA del selector de idioma y su revalidación en los tres motores y tamaños. Las revalidaciones se solicitan conforme a la autorización vigente; no se presumen automáticas.

## 5. Fuentes editoriales y científicas

Los contenidos de TRANSFORMATIONAL VALUE se integran de manera unidireccional desde la rama editorial aprobada. La web puede adaptar rutas, navegación y formato, pero no reescribir capítulos ni redefinir sus conceptos. Los exploradores didácticos se implementan sobre especificaciones editoriales aceptadas y se verifican en ambos idiomas.

La investigación y las fichas públicas utilizan la matriz científica vigente, expedientes y originales comprobados. Los prototipos, ensayos sintéticos y afirmaciones científicas deben permanecer diferenciados. No se reejecutan experimentos cerrados sin mandato específico.

## 6. Escrituras, evidencias y continuidad

La rama `strategy/tgcv-web-master` es la referencia de integración, no una invitación a desarrollar directamente sobre ella. Cada paquete utiliza la rama y el alcance autorizados. No se modifica `main` ni se publican activos o despliegues sin aprobación expresa.

Antes de un push autorizado se aplican los controles de contenido público, seguridad y disparadores. Una lectura administrativa denegada por visibilidad se trata conforme al [protocolo específico](technical/TGCV_WEB_GIT_CONTINUITY_PROTOCOL.md); los fallos de protección real siguen siendo bloqueantes.

La evidencia de pruebas conserva referencia del candidato, run, intento, cobertura, exclusiones e integridad. Los archivos restringidos se transfieren solo por canales aprobados. Tras cada consolidación se relee el commit remoto y se actualizan los maestros afectados, sin introducir una cronología de operaciones en sus secciones explicativas.

## 7. Cierre

Un paquete queda preparado para aceptación cuando tiene entregables verificables, pruebas aplicables ejecutadas, limitaciones explícitas y documentación coherente. La decisión corresponde a Dirección. La aceptación de un paquete no certifica el producto completo, ni equivale a F5 ni a publicación.

El retorno a la planificación incluye ID, SHA, entregables, evidencias, estado de aceptación, incidencias, dependencias desbloqueadas, esfuerzo real conocido, tiempo de agente, duración de calendario, costes disponibles y estimación restante. Registrar desconocidos como tales; actualizar previsiones sin alterar autorizaciones. Aplicar el [contrato operativo Work–Codex](technical/TGCV_WEB_WORK_CODEX_CONTRACT.md) para admisión y retorno; [Work Workflow](TGCV_WEB_WORK_WORKFLOW.md) describe el apoyo auxiliar a Dirección. El acuse no es aceptación. Registrar versión, huella, sesión e intento; no admitir divergencias de SHA ni alcance. Los cambios de interfaz bloquean consumidores afectados, no otras líneas.

El [seguimiento](TGCV_WEB_DEVELOPMENT_PROGRESS.md) muestra qué está abierto. El [registro de decisiones](TGCV_WEB_DEVELOPMENT_DECISION_REGISTER.md) contiene el estado normativo. Los episodios anteriores a la arquitectura vigente se consultan en el [Expediente histórico fijado](https://github.com/jcarmonabastida-pixel/TGCV/tree/7f95a7258652a67a48e35283284f59938e04cdfd/06_WEB/development).

### Seguimiento del retorno

Aplicar [DEC-WEB-TRACK-007](work-packages/TRACK-002/DEC-WEB-TRACK-007.md) al inicio acreditado y a cada cambio posterior. Entregar a Dirección el paquete, la fuente, el estado anterior y resultante, la siguiente actuación y las reservas. Si el encargo solo admite trabajo local, remitir esos datos sin escribir en remoto. Quien consolida verifica el corte y comunica cualquier divergencia.

## 8. QA asíncrona · DEC-WEB-GOV-004 (2026-12-22)

Aplicar [DEC-WEB-GOV-004](TGCV_WEB_DEVELOPMENT_DECISION_REGISTER.md#dec-web-gov-004--validación-asíncrona-y-separación-de-consumo--2026-12-22--aprobada-por-dirección). Tras preparar, persistir y verificar el candidato y despachar las pruebas autorizadas, Codex entrega SHA, rama, workflow/modo/perfiles, IDs/enlaces de runs, intento, alcance, oráculos y siguiente tarea; termina o suspende la sesión activa sin esperar ni sondear Actions. GitHub Actions sigue ejecutándose; Dirección asume seguimiento, artefactos, clasificación de resultados y relanzamientos autorizados. Codex se reactiva exclusivamente para diagnóstico/corrección técnica material y consolidación necesaria, con pruebas focalizadas y sin alterar los oráculos. No repetir full ni capturas/logs por rutina. Presupuestar separadamente implementación y validación; preservar reserva y techo, registrar consumo medido/desconocido y detenerse ante riesgo material. Esta regla explicita el relevo entre F/G/H del ciclo de §3 y prevalece sobre cualquier interpretación de ejecución síncrona de §§4/7; mantiene controles N1–N5/C0–C3, garantías y aceptación de Dirección.
