# TGCV — Prompt inicial de reconocimiento de la web

## Finalidad

Este encargo permite a Codex Cloud comprender el estado real de TGCV Web antes de iniciar su desarrollo concurrente. Su objetivo es establecer una visión contrastada de la arquitectura, los componentes reutilizables, las fuentes editoriales y científicas, las experiencias interactivas, la infraestructura de validación y las dependencias entre paquetes.

**Es un diagnóstico de solo lectura**, previo a PT1.1, PT3.1 y PT4.1. Se ejecuta únicamente tras la aceptación formal de PT0 y la autorización expresa de Dirección. El resultado debe permitir a las sesiones sucesoras continuar desde GitHub, sin depender de conversaciones anteriores.

## Contexto del proyecto

TGCV Web es una aplicación Astro con Starlight para descubrimiento, investigación, aprendizaje, evidencias científicas y experiencias interactivas. Su navegación principal es Explora, Investiga, Aprende, Experimenta y Conecta. La Home española implementada es la referencia visual; Home EN y las demás páginas están pendientes de trabajo autorizado.

La ingeniería se realiza en Codex Cloud. GitHub es fuente de verdad y las pruebas E2E/accesibilidad se ejecutan en GitHub Actions mediante autorización específica. Los informes vuelven a Codex por revisión humana. El circuito de corrección autónoma está congelado y no condiciona F1.

Antes del diagnóstico, comprobar la aceptación formal de PT0, la autorización del encargo, la planificación vigente y el manifiesto de LB0 de PT0-TRANS-07. Contrastar la referencia autorizada del checkout con LB0 y explicar divergencias; no restaurar ni modificar referencias. Si falta una condición de inicio, detenerse y comunicarla.

Consultar [Work Workflow](TGCV_WEB_WORK_WORKFLOW.md) y [contrato operativo Work–Codex](technical/TGCV_WEB_WORK_CODEX_CONTRACT.md). El diagnóstico devuelve datos de planificación, no un candidato de implementación; registrar la revisión de ficha y el SHA admitido, y declarar sin candidato. No iniciar encargos sucesores.

## Reglas de la tarea

No instalar paquetes, ejecutar builds o tests, modificar archivos, crear ramas, cambiar permisos, abrir servicios o disparar Actions. No utilizar `main` como rama de desarrollo ni tocar materiales científicos o editoriales. Si un acceso no está disponible, registrar la carencia y continuar con la parte verificable.

Leer y aplicar `AGENTS.md` del repositorio y `web/AGENTS.md`, así como [Master Plan](TGCV_WEB_DEVELOPMENT_MASTER_PLAN.md), [Work Packages](TGCV_WEB_WORK_PACKAGES.md), [Codex Workflow](TGCV_WEB_CODEX_WORKFLOW.md), [Technical Baseline](TGCV_WEB_TECHNICAL_BASELINE.md), [Acceptance Criteria](TGCV_WEB_ACCEPTANCE_CRITERIA.md) y [Authorized Source Map](TGCV_WEB_AUTHORIZED_SOURCE_MAP.md).

## Reconocimiento solicitado

1. **Repositorio y configuración.** Identificar rama, SHA, cambios presentes, scripts de `web/package.json`, dependencias y configuración Astro/Starlight. Distinguir declaración de ejecución acreditada.
2. **Diseño y navegación.** Localizar los componentes y tokens de la Home, el menú, el selector de idioma y las rutas existentes. Compararlos con los cinco maestros de producto sin proponer una modificación no aprobada.
3. **Libro y Learning.** Identificar la fuente editorial canónica y la Parte I completa ES/EN, la PoC Starlight y los recursos interactivos especificados. Separar contenido aprobado, prototipo descrito y código verificado.
4. **Investigación y evidencias.** Localizar el puntero vigente de la matriz científica en `main`, los expedientes y el registro de artefactos. No usar copias históricas como fuente científica vigente.
5. **Experiencias interactivas.** Inventariar Playground, Full Chain, fuentes metodológicas VALUE y exploradores del libro. **No suponer que Value Explorer está implementado** ni confundir una especificación con un motor ejecutable.
6. **Pruebas y publicación.** Identificar el workflow de navegador realmente disponible, las suites E2E/axe, su cobertura y posibles carencias. Confirmar el procedimiento de realimentación humana, sin ejecutar nada. Revisar también el modelo de publicación selectiva y las dependencias institucionales aún pendientes.

En cada punto indicar qué se ha comprobado directamente, qué procede de documentación y qué está pendiente.

## Planificación concurrente

Contrastar EXEC-001 v0.1 y las tres fichas iniciales, si están disponibles y autorizadas, con el estado real del repositorio. Informar discrepancias sin modificar la planificación. Identificar dependencias y oportunidades de trabajo independiente para F1, F3 y F4 etapa 1 (Playground y demostrador), así como la infraestructura necesaria para F2. F4 etapa 2 (exploradores) espera la integración aceptada de Parte I en Starlight. Proponer paquetes delimitados sin iniciarlos.

Consultar la WBS, dependencias, cronograma y asignaciones vigentes identificados en GitHub. F2 comienza cuando dispone de infraestructura Starlight, sin esperar al cierre de F1. Identificar archivos compartidos, interfaces, posibles conflictos y entregables que habilitan otros paquetes. Reconocer la corrección obligatoria de `aria-prohibited-attr` del selector de idioma en PT1.1, sin implementarla en este diagnóstico.

## Entregable

Redactar un informe breve y estructurado con: estado del repositorio, arquitectura y componentes reutilizables, fuentes y versiones, estado de los cuatro subproyectos, riesgos y carencias, pruebas disponibles y valoración de la preparación de los tres primeros paquetes ejecutables. Incluir rutas, SHA y referencias contrastables, junto con un diagrama de dependencias si aclara la continuidad.

Incluir una tabla reutilizable por Work con ID de paquete, predecesores, entregables, archivos/componentes, riesgos, estimación preliminar (o desconocida), referencias y condiciones de aceptación. Distinguir planificación de autorización y hechos de propuestas.

Registrar, cuando sean observables, el canal real de recepción y retorno, identificador de sesión, revisión del encargo, SHA, tiempos y limitaciones. Estos datos permiten al coordinador evaluar la comunicación Work–Codex conforme al Work Workflow; no corresponde a Codex decidir la adopción de Work ni inferir automatización por la mera disponibilidad de GitHub.

No reabrir PT0, no iniciar PT1.1, PT3.1 ni PT4.1, no modificar los maestros y no publicar el diagnóstico sin autorización. Presentar resultados para revisión de Dirección y detener la tarea.
